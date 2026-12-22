"""Verify characters, every original NFTR glyph, and the reconstructed test ROM."""
from argparse import ArgumentParser
import copy
import json
from pathlib import Path
import struct
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import bahamut as b
from build_localization import build, edit_index, encode
import french_font as f
from resource_audit import CREDITS, credit_rows


def in_game_codes(raw):
    i = 0
    while i < len(raw):
        first = raw[i]
        length = 2 if first == 0xff or 0x81 <= first <= 0x9f or 0xe0 <= first <= 0xfc else 1
        yield int.from_bytes(raw[i:i + length], "big")
        i += length


def check(jp, rom):
    assert set(f.CODES) == set(f.LOWER + f.UPPER)
    assert len(set(f.CODES.values())) == 36
    for code in f.CODES.values():
        try:
            code.to_bytes(2, "big").decode("cp932")
        except UnicodeDecodeError:
            continue
        raise AssertionError(f"Code source CP932 déjà affecté: 0x{code:X}")

    messages = [row[2] for row in edit_index(jp).values()]
    messages.extend(row[4] for row in credit_rows(jp.file(CREDITS)))
    observed = {code for raw in messages for code in in_game_codes(raw)}
    assert observed.isdisjoint(f.CODES.values())
    original, edited = jp.file(b.FONT), rom.file(b.FONT)
    assert edited == f.package(original)
    for (key, _, before), (new_key, _, after) in zip(b.dpk(original), b.dpk(edited), strict=True):
        assert key == new_key
        old_map, old_widths = f.font_tables(before)
        new_map, new_widths = f.font_tables(after)
        assert all(new_map[code] == index for code, index in old_map.items())
        assert all(new_widths[index] == width for index, width in old_widths.items())
        old_cell = next(x for _, x in b.sections_nftr(before) if x[:4] == b"PLGC")
        new_cell = next(x for _, x in b.sections_nftr(after) if x[:4] == b"PLGC")
        size = struct.unpack_from("<H", old_cell, 10)[0]
        trim = 16 + (max(old_widths) + 1) * size
        assert old_cell[16:trim] == new_cell[16:trim]
        assert len(new_map) == len(old_map) + 36
        bitmaps = set()
        for code in f.CODES.values():
            glyph = new_map[code]
            start = 16 + size * glyph
            raw = new_cell[start:start + size]
            assert len(raw) == size and any(raw)
            bitmaps.add(raw)
        assert len(bitmaps) == 36

    directory = Path(__file__).resolve().parents[1] / "translations"
    fixture = json.loads((directory / "alpha-05.json").read_text(encoding="utf-8-sig"))
    assert encode("e\u0301", False, f.CODES) == encode("é", False, f.CODES)
    assert encode("A\u202fB", False, f.CODES) == encode("A B", False, f.CODES)
    with tempfile.TemporaryDirectory() as work:
        result = Path(work) / "repeat.nds"
        report = build(jp, fixture, result)
        assert result.read_bytes() == rom.data
        assert [x["largeurs_px"] for x in report["editions"]] == [
            [111, 157, 94, 109], [141, 147, 158], [131, 107]]
        panel = json.loads((directory / "glyphes-alpha-05.json").read_text(encoding="utf-8-sig"))
        panel_report = build(jp, panel, Path(work) / "panel.nds")
        assert all(row["largeurs_px"] == [123] * 4 for row in panel_report["editions"])
        rejected = Path(work) / "reject.nds"
        for change in ({"limite_px": 100}, {"fr": "Ω"}, {"fr": "<FF11>Texte<FF51><FF1F>"}):
            invalid = copy.deepcopy(fixture)
            invalid["edits"][0].update(change)
            try:
                build(jp, invalid, rejected)
            except ValueError:
                assert not rejected.exists()
            else:
                raise AssertionError("Une édition invalide a été acceptée")
    print("OK: 36 glyphes distincts dans trois NFTR, anciens bitmaps intacts et limites de largeur")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("jp", type=Path)
    parser.add_argument("rom", type=Path)
    args = parser.parse_args()
    check(b.Rom(args.jp), b.Rom(args.rom))
