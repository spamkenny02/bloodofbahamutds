"""Verify the Alpha 06 menu batch against the Japanese source image."""
import json
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import bahamut as b
from build_localization import build, edit_index


def check(jp_path, rom_path):
    root = Path(__file__).resolve().parents[1]
    jp, rom = b.Rom(Path(jp_path)), b.Rom(Path(rom_path))
    document = json.loads((root / "translations/alpha-06.json").read_text(encoding="utf-8-sig"))
    index = edit_index(jp)
    assert document["font"] == "fr-complete"
    assert len(document["edits"]) == 26
    checked = [row for row in document["edits"] if "brut_hex" in row]
    assert len(checked) == 23
    assert all(row["brut_hex"] == index[row["id"]][2].hex() for row in checked)
    changed = [before["path"] for before, after in zip(jp.map(), rom.map())
               if before["sha256"] != after["sha256"]]
    assert set(changed) == {b.FONT, b.MENU, b.EVENT}
    old_fonts = {key: data for key, _, data in b.dpk(jp.file(b.FONT))}
    new_fonts = {key: data for key, _, data in b.dpk(rom.file(b.FONT))}
    assert [key for key in old_fonts if old_fonts[key] != new_fonts[key]] == [1, 2, 3]
    with tempfile.TemporaryDirectory() as directory:
        repeat = Path(directory) / "repeat.nds"
        report = build(jp, document, repeat)
        assert repeat.read_bytes() == rom.data
        assert len(report["editions"]) == 26
        assert all(row["largeurs_px"] and None not in row["largeurs_px"]
                   for row in report["editions"])
    print("OK: 23 libellés, sources JP vérifiées, trois NFTR, reconstruction déterministe")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: check_alpha06.py JP.nds FR.nds")
    check(*sys.argv[1:])
