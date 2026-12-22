"""Verify cumulative Alpha 07 mission UI edits against the Japanese image."""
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
    document = json.loads((root / "translations/alpha-07.json").read_text(encoding="utf-8-sig"))
    index = edit_index(jp)
    assert document["font"] == "fr-complete"
    assert len(document["edits"]) == 46
    added = document["edits"][26:]
    assert len(added) == 20
    assert all(row.get("brut_hex") == index[row["id"]][2].hex() for row in added)
    assert len({row["id"] for row in document["edits"]}) == 46
    changed = {before["path"] for before, after in zip(jp.map(), rom.map())
               if before["sha256"] != after["sha256"]}
    assert changed == {b.FONT, b.MENU, b.EVENT}
    with tempfile.TemporaryDirectory() as directory:
        repeat = Path(directory) / "repeat.nds"
        report = build(jp, document, repeat)
        assert repeat.read_bytes() == rom.data
        assert len(report["editions"]) == 46
        assert report["editions"][27]["largeurs_px"] == [117, 142]
    print("OK: 20 nouvelles entrées source vérifiées, 46 cumulées, reconstruction déterministe")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: check_alpha07.py JP.nds FR.nds")
    check(*sys.argv[1:])
