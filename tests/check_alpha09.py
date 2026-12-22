"""Verify the cumulative movement and attack tutorial translations."""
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
    document = json.loads((root / "translations/alpha-09.json").read_text(encoding="utf-8-sig"))
    index = edit_index(jp)
    assert len(document["edits"]) == 57
    added = document["edits"][-6:]
    assert all(row["brut_hex"] == index[row["id"]][2].hex() for row in added)
    changed = {before["path"] for before, after in zip(jp.map(), rom.map())
               if before["sha256"] != after["sha256"]}
    assert changed == {b.FONT, b.MENU, b.EVENT}
    with tempfile.TemporaryDirectory() as directory:
        repeat = Path(directory) / "repeat.nds"
        report = build(jp, document, repeat)
        assert repeat.read_bytes() == rom.data
        assert len(report["editions"]) == 57
        for index in (1, 3, 4, 5):
            row = report["editions"][-6 + index]
            assert row["limite_px"] == 200
            assert max(row["largeurs_px"]) <= 200
    print("OK: 6 sources de tutoriel, contrôles préservés et 4 limites à 200 px")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: check_alpha09.py JP.nds FR.nds")
    check(*sys.argv[1:])
