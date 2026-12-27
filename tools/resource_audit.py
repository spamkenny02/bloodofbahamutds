"""Inventory credits and the graphical resources that differ in EN 1.07."""
import struct

from bahamut import dpk, sha, u32
from event_text import decode_field

CREDITS = "data/text/credit.bst"
UI_DPKS = ("data/ui/ui_eve/ui_eve.dpk", "data/ui/ui_nam/ui_nam_narc.dpk",
           "data/ui/ui_nam/ui_nam_ncg.dpk")
CREDIT_LINKS = ("data/credit/credit.bsc", "data/ui/credit/credit.dcg")


def validate_credit_reviews(rom, document):
    """Lock reviewed credits to their source without counting preserved names as translations."""
    reviews = document.get('credits_revus', [])
    if not isinstance(reviews, list):
        raise ValueError('credits_revus doit être une liste')
    if not reviews:
        return {}
    source = {f'{CREDITS}/{slot}/{col}': raw
              for slot, col, _, _, raw, _ in credit_rows(rom.file(CREDITS))}
    edits = {row['id']: row for row in document.get('edits', [])}
    result = {}
    for row in reviews:
        if not isinstance(row, dict):
            raise ValueError('Un crédit relu doit être un objet')
        identifier = row.get('id')
        if identifier in result or identifier not in source:
            raise ValueError('Crédit relu inconnu ou répété')
        raw = source[identifier]
        if row.get('brut_hex') != raw.hex() or row.get('source_sha256') != sha(raw):
            raise ValueError('Source du crédit relu divergente')
        decision = row.get('decision')
        if decision == 'conserver_source':
            if identifier in edits:
                raise ValueError('Un crédit conservé ne doit pas être édité')
        elif decision == 'traduire':
            if identifier not in edits or edits[identifier]['fr'] != row.get('texte_revu'):
                raise ValueError('Traduction du crédit relu divergente')
        else:
            raise ValueError('Décision de relecture de crédit inconnue')
        result[identifier] = row
    return result


def credit_rows(data):
    count = u32(data, 0)
    if 4 + 0x210 * count != len(data):
        raise ValueError("Taille de la table des crédits incohérente")
    for slot in range(count):
        start = 4 + slot * 0x210
        metadata = struct.unpack_from("<4I", data, start)
        for column in range(2):
            offset = start + 0x10 + 0x100 * column
            block = data[offset:offset + 0x100]
            raw, terminator, residue = block.partition(b"\0")
            if not terminator:
                raise ValueError("Champ de crédit sans terminaison")
            yield slot, column, offset, metadata, raw, residue


def lz10(data, max_output=16 * 1024 * 1024):
    if len(data) < 4 or data[0] != 0x10:
        raise ValueError("Signature LZ10 absente")
    size = int.from_bytes(data[1:4], "little")
    if not 0 < size <= max_output:
        raise ValueError("Taille LZ10 invalide")
    result = bytearray()
    position = 4
    while len(result) < size:
        if position >= len(data):
            raise ValueError("Bloc LZ10 tronqué")
        flags = data[position]
        position += 1
        for bit in range(7, -1, -1):
            if len(result) == size:
                break
            compressed = flags & (1 << bit)
            if position + (2 if compressed else 1) > len(data):
                raise ValueError("Commande LZ10 tronquée")
            if compressed:
                first, second = data[position:position + 2]
                position += 2
                length = (first >> 4) + 3
                distance = ((first & 15) << 8) + second + 1
                if distance > len(result) or len(result) + length > size:
                    raise ValueError("Copie LZ10 hors limites")
                for _ in range(length):
                    result.append(result[-distance])
            else:
                result.append(data[position])
                position += 1
    return bytes(result), position


def identify(payload):
    if payload[:4] == b"NARC":
        size = u32(payload, 8)
        return dict(signature="NARC", taille_declaree=size)
    if payload[:1] == b"\x10":
        raw, consumed = lz10(payload)
        return dict(signature="LZ10", signature_decompressee=raw[:4].decode("ascii"),
                    taille_decompressee=len(raw), octets_lus=consumed, sha256_decompresse=sha(raw))
    return dict(signature_hex=payload[:8].hex())


def inventory(jp, en):
    credits = []
    for left, right in zip(credit_rows(jp.file(CREDITS)), credit_rows(en.file(CREDITS)), strict=True):
        slot, col, offset, meta, raw, residue = left
        assert (slot, col, offset) == right[:3]
        credits.append(dict(id=f"{CREDITS}/{slot}/{col}", fiche=slot, colonne=col,
                            offset_fichier=offset, jp=decode_field(raw),
                            en=decode_field(right[4]), brut_hex=raw.hex(),
                            brut_en_hex=right[4].hex(), metadonnees=list(meta),
                            metadonnees_en=list(right[3]), fr=None,
                            queue_non_nulle_jp=bool(any(residue)),
                            queue_non_nulle_en=bool(any(right[5]))))
    graphics = []
    for name in UI_DPKS:
        left, right = [{key: (offset, x) for key, offset, x in dpk(rom.file(name))}
                       for rom in (jp, en)]
        if left.keys() != right.keys():
            raise ValueError("Clés graphiques JP/EN différentes")
        for key, (offset, source) in left.items():
            en_offset, other = right[key]
            graphics.append(dict(fichier=name, cle=f"{key:08x}", modifie=source != other,
                                 jp=dict(offset=offset, taille=len(source), **identify(source)),
                                 en=dict(offset=en_offset, taille=len(other), **identify(other))))
    banner = jp.file("etc/sumicon.bnr")
    base = u32(jp.data, 0x68)
    banners = {
        "offset_rom_jp": base,
        "identique_a_nitrofs": jp.data[base:base + len(banner)] == banner,
        "identique_en": en.data[base:base + len(banner)] == banner,
        "version": struct.unpack_from("<H", banner)[0],
        "champs_utf16le": len(range(0x240, len(banner), 0x100)),
        "titres_distincts": len({banner[p:p + 0x100].decode("utf-16le").split("\0")[0]
                               for p in range(0x240, len(banner), 0x100)}),
    }
    linked = [dict(fichier=name, taille=len(jp.file(name)), identique=jp.file(name) == en.file(name))
              for name in CREDIT_LINKS]
    return credits, dict(graphismes=graphics, banniere=banners, ressources_credits=linked,
                          credits_fiches=len(credits) // 2,
                          credits_champs_jp_non_vides=sum(bool(r["brut_hex"]) for r in credits),
                          credits_champs_en_non_vides=sum(bool(r["brut_en_hex"]) for r in credits))
