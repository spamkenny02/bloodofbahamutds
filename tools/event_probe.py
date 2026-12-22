"""Build the single-message Alpha 03 event probe from the verified JP base."""
import argparse
from pathlib import Path
import struct
import tempfile

import bahamut as b
from event_script import cross_reference
from event_text import END, FILL, FF_CODE, parse_bank

KEY = 0x11f0e929
MESSAGE = 2


def encode_line(text):
    return b"".join(b.GLYPHS[char][0].to_bytes(2, "big") if char in b.GLYPHS else
                    ("　" if char == " " else chr(ord(char) + 0xfee0)).encode("cp932")
                    for char in text)


def replace_event_field(bank_data, identifier, slot, replacement):
    bank = parse_bank(bank_data)
    fields = [field for msg in bank.messages for field in msg.fields]
    target = next(msg.fields[slot] for msg in bank.messages if msg.identifier == identifier)
    if replacement.count(b"\0"):
        raise ValueError("Nul interdit dans le texte de la sonde")
    header = bytearray(bank_data[:bank.pool_start])
    pool = bytearray()
    remapped = {}
    for field in sorted(fields, key=lambda field: field.start):
        if field.start not in remapped:
            remapped[field.start] = len(pool)
            raw = replacement if field.start == target.start else field.raw
            pool.extend(raw + END + b"\0" * field.extra_zeros)
        b.set_u32(header, field.pointer, remapped[field.start])
    total = len(header) + len(pool)
    return bytes(header + pool) + FILL * (b.align(total, 16) - total)


def replace_member(archive, target, payload):
    entries = list(b.dpk(archive))
    header = bytearray(archive[:entries[0][1]])
    output = bytearray()
    for i, (key, offset, old) in enumerate(entries):
        data = payload if key == target else old
        struct.pack_into("<III", header, 4 + 12 * i, key, len(header) + len(output), len(data))
        output.extend(data)
        next_start = entries[i+1][1] if i+1 < len(entries) else len(archive)
        output.extend(archive[offset + len(old):next_start])
    return bytes(header + output)


def build(jp, menu_path, event_path, output):
    if b.sha(jp.data) != b.JP:
        raise ValueError("Le test nécessite la base japonaise identifiée")
    refs, _ = cross_reference(jp)
    assert any(r["cle"] == f"{KEY:08x}" and r["message"] == MESSAGE for r in refs)
    lines = event_path.read_text(encoding="utf-8-sig").splitlines()
    if len(lines) != 2 or any(not line or len(line) > 22 for line in lines):
        raise ValueError("La sonde attend deux lignes de 22 caractères au plus")
    archive = jp.file(b.EVENT)
    original = next(data for key, _, data in b.dpk(archive) if key == KEY)
    source = next(msg.fields[1].raw for msg in parse_bank(original).messages
                  if msg.identifier == MESSAGE)
    replacement = b"\xff\x11" + b"\xff\x21".join(map(encode_line, lines)) + b"\xff\x1f"
    if FF_CODE.findall(source) != [b"\xff\x11", b"\xff\x1f"] or len(replacement) <= len(source):
        raise ValueError("La sonde doit conserver FF11 et FF1F et agrandir la chaîne")
    edited = replace_event_field(original, MESSAGE, 1, replacement)
    with tempfile.TemporaryDirectory() as temp:
        base = Path(temp) / "menu.nds"
        b.build_test(jp, base, menu_path.read_text(encoding="utf-8-sig"))
        menu_and_font = b.Rom(base)
    b.write_resources(jp, output, {b.MENU: menu_and_font.file(b.MENU),
                                  b.FONT: menu_and_font.file(b.FONT),
                                  b.EVENT: replace_member(archive, KEY, edited)})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("jp", "menu", "evenement", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    build(b.Rom(args.jp), args.menu, args.evenement, args.output)
