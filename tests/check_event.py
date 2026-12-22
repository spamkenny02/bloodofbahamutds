"""Audit catalog addresses and independently rebuild every unedited bank."""
from pathlib import Path
import struct
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from bahamut import EVENT, Rom, dpk
from event_text import inventory, parse_bank


def check_event(jp, en):
    rows, layout, summary = inventory(jp, en)
    assert (summary["membres"], summary["membres_vides"]) == (257, 7)
    assert (summary["messages"], summary["champs"]) == (1245, 2490)
    assert summary["champs_en_vides_avec_remplissage"] == 2
    assert len({r["id"] for r in rows}) == len(rows)
    assert len({r["offset_pointeur_fichier"] for r in rows}) == len(rows)

    checks = [
        (jp, "offset_jp", "taille_jp", "debut_textes_jp", "bourrage_jp",
         "offset_fichier", "offset_pointeur_fichier", "brut_hex", "zeros_supplementaires_jp"),
        (en, "offset_en", "taille_en", "debut_textes_en", "bourrage_en",
         "offset_en", "offset_pointeur_en", "brut_en_hex", "zeros_supplementaires_en"),
    ]
    for rom, base_key, size_key, pool_key, padding_key, offset_key, pointer_key, raw_key, zeros_key in checks:
        archive = rom.file(EVENT)
        scripts = {key for key, _, _ in dpk(rom.file("data/event/event.dpk"))}
        assert scripts == {int(member["cle"], 16) for member in layout}
        for member in layout:
            base = member[base_key]
            size = member[size_key]
            pool = base + member[pool_key]
            left = base + member["fin_index"]
            fields = sorted((r for r in rows if r["cle_membre"] == member["cle"]),
                            key=lambda r: r[offset_key])
            # Form the pool from the catalog in physical order, with all original padding.
            rebuilt_pool = bytearray()
            rebuilt_table = bytearray(member["messages"] * 20)
            for field in fields:
                actual = field[offset_key] - pool
                assert len(rebuilt_pool) == actual
                rebuilt_pool += bytes.fromhex(field[raw_key]) + b"\0" * (2 + field[zeros_key])
                pointer = field[pointer_key] - left
                row_start = pointer - 4 * (field["slot"] + 1)
                struct.pack_into("<I", rebuilt_table, row_start, field["message"])
                struct.pack_into("<I", rebuilt_table, pointer, actual)
                struct.pack_into("<II", rebuilt_table, row_start + 12, *field["metadonnees"])
            rebuilt = rebuilt_table + rebuilt_pool + b"\xee" * member[padding_key]
            assert rebuilt == archive[left:base + size], (rom.member, member["cle"])

    # Locate the same two known members as Alpha 01 without per-member offsets.
    by_key = {member["cle"]: member["fin_index"] for member in layout}
    assert by_key["11f0e92b"] == 0x90 and by_key["11f0e92c"] == 0x108

    first_nonempty = next(data for _, _, data in dpk(jp.file(EVENT)) if len(data) > 16)
    changed = bytearray(first_nonempty)
    bank = parse_bank(changed)
    struct.pack_into("<I", changed, bank.messages[0].fields[1].pointer, len(changed))
    try:
        parse_bank(changed)
    except ValueError:
        pass
    else:
        raise AssertionError("Corrupt out-of-range pointer was accepted")

    print("OK: 514 banques JP/EN, pointeurs et reconstruction des tables et blocs de texte")


if __name__ == "__main__":
    check_event(*map(lambda arg: Rom(Path(arg)), sys.argv[1:]))
