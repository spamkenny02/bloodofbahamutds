"""Verify the cumulative narrative excerpt and its control codes."""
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
    document = json.loads((root / "translations/alpha-08.json").read_text(encoding="utf-8-sig"))
    index = edit_index(jp)
    assert len(document["edits"]) == 51
    added = document["edits"][-5:]
    assert all(row["brut_hex"] == index[row["id"]][2].hex() for row in added)
    changed = {before["path"] for before, after in zip(jp.map(), rom.map())
               if before["sha256"] != after["sha256"]}
    assert changed == {b.FONT, b.MENU, b.EVENT}
    with tempfile.TemporaryDirectory() as directory:
        repeat = Path(directory) / "repeat.nds"
        report = build(jp, document, repeat)
        assert repeat.read_bytes() == rom.data
        assert len(report["editions"]) == 51
        for row in report["editions"][-5:-1]:
            assert row["limite_px"] == 200
            assert max(row["largeurs_px"]) <= 200
        assert report["editions"][-1]["largeurs_px"] == [None]
        assert report["editions"][-1]["limite_px"] is None
    print("OK: 5 répliques vérifiées, 4 limites à 200 px, marqueur de nom non mesurable signalé")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: check_alpha08.py JP.nds FR.nds")
    check(*sys.argv[1:])
