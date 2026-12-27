"""Build a JP-based localization ROM from an Alpha 04 JSON edit list."""
from argparse import ArgumentParser
from collections import defaultdict
import json
from pathlib import Path
import re
import unicodedata

import bahamut as b
from event_script import cross_reference
from event_text import FF_CODE, parse_bank, rewrite_archive
import french_font
from resource_audit import CREDITS, credit_rows, validate_credit_reviews

BREAK = b"\xff\x21"
TOKEN = re.compile(r"(<(?:FF[\dA-F]{2}|[\dA-F]{2})>|\n)", re.ASCII | re.IGNORECASE)
LEGACY = {char: value[0] for char, value in b.GLYPHS.items()}
PUNCT = {"’": "’", "«": "“", "»": "”", "…": "…"}


def encode(text, allow_single_controls, glyphs=LEGACY):
    encoded = bytearray()
    accented = False
    for part in TOKEN.split(unicodedata.normalize("NFC", text.replace("\r\n", "\n"))):
        if part == "\n":
            encoded.extend(BREAK)
            continue
        if TOKEN.fullmatch(part):
            token = bytes.fromhex(part[1:-1])
            if not (len(token) == 2 and token[0] == 0xff and token[1]
                    or allow_single_controls and len(token) == 1 and 0 < token[0] < 0x20):
                raise ValueError(f"Code de contrôle invalide {part}")
            encoded.extend(token)
            continue
        for char in part:
            if char in glyphs:
                encoded.extend(glyphs[char].to_bytes(2, "big"))
                accented = True
                continue
            if char in "<>":
                raise ValueError("Syntaxe de marqueur incorrecte")
            if char in PUNCT:
                fullwidth = PUNCT[char]
            elif char in " \u00a0\u202f":
                fullwidth = "　"
            elif "!" <= char <= "~":
                fullwidth = chr(ord(char) + 0xfee0)
            else:
                raise ValueError(f"Caractère non pris en charge {char!r}")
            encoded.extend(fullwidth.encode("cp932"))
    return bytes(encoded), accented


def rewrite_dtx(data, changes):
    if not changes:
        return data
    table = b.Dtx(data)
    output = bytearray(data)
    new_offsets = {}
    for slot, raw in sorted(changes.items()):
        if not 0 <= slot < table.slots or b"\0" in raw:
            raise ValueError(f"Slot ou texte DTX invalide {slot}")
        if table.raw(slot) == raw:
            continue
        key = (table.offsets[slot], raw)
        if key not in new_offsets:
            # Preserve the entire old pool, including suffix aliases and opaque bytes.
            output.extend(b"\0" * ((table.pool - len(output)) % 2))
            new_offsets[key] = len(output) - table.pool
            output.extend(raw + b"\0\0")
        b.set_u32(output, table.table + 4 * slot, new_offsets[key])
    return bytes(output)


def edit_index(rom):
    index = {}
    for path in sorted(rom.ids):
        if path.endswith(".dtx"):
            table = b.Dtx(rom.file(path))
            for slot in range(table.slots):
                index[b.dtx_id(path, table, slot)] = (path, slot, table.raw(slot))
    for key, _, data in b.dpk(rom.file(b.EVENT)):
        for message in parse_bank(data).messages:
            for slot, field in enumerate(message.fields):
                address = (message.identifier, slot)
                index[f"{b.EVENT}/{key:08x}/{message.identifier}/{slot}"] = (
                    b.EVENT, (key, address), field.raw)
    for slot, column, offset, _, raw, _ in credit_rows(rom.file(CREDITS)):
        index[f"{CREDITS}/{slot}/{column}"] = (CREDITS, offset, raw)
    return index


def build(rom, document, output):
    if b.sha(rom.data) != b.JP:
        raise ValueError("La reconstruction exige la base japonaise identifiée")
    if not isinstance(document, dict) or document.get("schema") != 1 or not isinstance(document.get("edits"), list):
        raise ValueError("Le manifeste exige schema=1 et une liste edits")
    profile = document.get("font", "fr-legacy")
    if profile not in ("fr-legacy", "fr-complete"):
        raise ValueError(f"Profil de police inconnu: {profile}")
    validate_credit_reviews(rom, document)
    glyphs = french_font.CODES if profile == "fr-complete" else LEGACY
    original_font = rom.file(b.FONT)
    build_font = french_font.package if profile == "fr-complete" else b.font_package
    patched_font = None
    index = edit_index(rom)
    by_dtx = defaultdict(dict)
    by_bank = defaultdict(dict)
    by_credit = {}
    seen = set()
    changed = []
    for row in document["edits"]:
        if not isinstance(row, dict) or not isinstance(row.get("id"), str) or not isinstance(row.get("fr"), str):
            raise ValueError("Une édition exige les champs texte id et fr")
        identifier = row["id"]
        if identifier in seen or identifier not in index:
            raise ValueError(f"Identifiant inconnu ou répété: {identifier}")
        seen.add(identifier)
        path, address, original = index[identifier]
        if "brut_hex" in row and row["brut_hex"] != original.hex():
            raise ValueError(f"Texte source divergent: {identifier}")
        find = (FF_CODE if path == b.EVENT else b.CONTROL).findall
        try:
            raw, accented = encode(row["fr"], allow_single_controls=path != b.EVENT, glyphs=glyphs)
        except ValueError as exc:
            raise ValueError(f"{identifier}: {exc}") from exc
        original_controls = [code for code in find(original) if code != BREAK]
        new_controls = [code for code in find(raw) if code != BREAK]
        if row.get("autoriser_suppression_ff20") is True:
            original_controls = [code for code in original_controls if code != b"\xff\x20"]
            new_controls = [code for code in new_controls if code != b"\xff\x20"]
        if original_controls != new_controls:
            raise ValueError(f"Séquence des codes de contrôle modifiée: {identifier}")
        if raw == original:
            continue
        if path == b.EVENT:
            key, field = address
            by_bank[key][field] = raw
        elif path == CREDITS:
            if len(raw) >= 0x100:
                raise ValueError(f"{identifier}: crédit trop long pour 255 octets")
            by_credit[address] = raw
        else:
            by_dtx[path][address] = raw
        if accented and patched_font is None:
            patched_font = build_font(original_font)
        changed.append((identifier, original, raw, row.get("limite_px"), row.get("nftr", 1), row.get("limite_lignes")))
    replacements = {path: rewrite_dtx(rom.file(path), slots) for path, slots in sorted(by_dtx.items())}
    if by_credit:
        credit = bytearray(rom.file(CREDITS))
        for offset, raw in by_credit.items():
            old = credit[offset:offset + 0x100]
            terminator = old.index(0)
            if any(old[terminator + 1:]):
                raise ValueError("Résidu opaque non nul après un crédit")
            credit[offset:offset + 0x100] = raw + bytes(0x100 - len(raw))
        replacements[CREDITS] = bytes(credit)
    if patched_font is not None:
        replacements[b.FONT] = patched_font
    available = {key: font for key, _, font in b.dpk(patched_font or original_font)}
    rendered = []
    for identifier, original, raw, limit, font_id, line_limit in changed:
        if type(font_id) is not int or font_id not in available:
            raise ValueError(f"{identifier}: identifiant NFTR inconnu")
        lines = french_font.measure(available[font_id], raw, conservative=profile == "fr-complete")
        if line_limit is not None:
            if type(line_limit) is not int or line_limit <= 0:
                raise ValueError(f"{identifier}: limite_lignes doit être un entier positif")
            if len(lines) > line_limit:
                raise ValueError(f"{identifier}: {len(lines)} lignes dépassent la limite {line_limit}")
        if limit is not None:
            if type(limit) is not int or limit <= 0:
                raise ValueError(f"{identifier}: limite_px doit être un entier positif")
            if None in lines or max(lines) > limit:
                raise ValueError(f"{identifier}: largeurs {lines} impossibles sous la limite {limit} px")
        rendered.append(dict(id=identifier, octets_jp=len(original), octets_fr=len(raw),
                             nftr=font_id, largeurs_px=lines, limite_px=limit,
                             limite_lignes=line_limit))
    if by_bank:
        event = rewrite_archive(rom.file(b.EVENT), by_bank)
        cross_reference(rom, text_archive=event)
        replacements[b.EVENT] = event
    b.write_resources(rom, output, replacements)
    result = b.Rom(output)
    return dict(sha256=b.sha(result.data), crc32=result.inventory()["crc32"],
                ressources=[dict(fichier=name, ancien=len(rom.file(name)), nouveau=len(payload))
                             for name, payload in replacements.items()], editions=rendered)


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("jp", "manifest", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    try:
        document = json.loads(args.manifest.read_text(encoding="utf-8-sig"))
        report = build(b.Rom(args.jp), document, args.output)
    except (ValueError, OSError) as exc:
        parser.exit(1, f"{exc}\n")
    print(json.dumps(report, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
