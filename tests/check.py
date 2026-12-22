"""Run from the project root with JP, EN and rebuilt ROM or ZIP paths."""
import hashlib
from pathlib import Path
import struct
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import bahamut as b


def check(jp_path, en_path, test_path):
    jp, en, test = map(b.Rom, (jp_path, en_path, test_path))
    assert (b.sha(jp.data), b.sha(en.data)) == (b.JP, b.EN)
    assert len(jp.names) == 153 and len(jp.ranges) == 156
    assert len(list(b.dpk(jp.file(b.EVENT)))) == 257
    rows = list(b.catalog(jp, en))
    assert len(rows) == len({row["id"] for row in rows}) == 4364
    assert all(row["en"] is not None for row in rows)
    assert len(list(b.sample_event(jp))) == len(list(b.sample_event(en))) == 4

    changes = {x["path"] for x, y in zip(jp.map(), test.map()) if x["sha256"] != y["sha256"]}
    assert changes == {b.FONT, b.MENU}
    for section in ("ARM9", "ARM7", "OV9", "OV7", "FNT"):
        assert jp.inventory()["sections"][section] == test.inventory()["sections"][section]
    old = b.Dtx(jp.file(b.MENU))
    new = b.Dtx(test.file(b.MENU))
    assert old.offsets == new.offsets
    assert [i for i in range(old.slots) if old.raw(i) != new.raw(i)] == [b.TEST_SLOT]
    assert b.CONTROL.findall(new.raw(b.TEST_SLOT)) == [b"\xff!"] * 3

    orig, edited = list(b.dpk(jp.file(b.FONT))), list(b.dpk(test.file(b.FONT)))
    assert [(k, b.sha(x)) for k, _, x in orig[1:]] == [(k, b.sha(x)) for k, _, x in edited[1:]]
    before = list(b.sections_nftr(orig[0][2]))
    after = list(b.sections_nftr(edited[0][2]))
    assert len(before) == len(after)
    assert before[1][1][16:16 + 1893 * 33] == after[1][1][16:16 + 1893 * 33]
    target = next(x for _, x in after if x[:4] == b"PAMC" and x[8:14].hex() == "4f82d6830100")
    for idx, (code, _, _) in enumerate(b.GLYPHS.values(), 1893):
        assert struct.unpack_from("<H", target, 20 + 2 * (code - 0x824f))[0] == idx
    text_path = Path(__file__).resolve().parents[1] / "translations" / "essai.txt"
    with tempfile.TemporaryDirectory() as temp:
        rebuilt = Path(temp) / "repeat.nds"
        b.build_test(jp, rebuilt, text_path.read_text(encoding="utf-8-sig"))
        assert hashlib.file_digest(rebuilt.open("rb"), "sha256").hexdigest() == b.sha(test.data)
    print("OK: inventaire, DTX, DPK, NFTR, contrôles et reconstruction déterministe")


if __name__ == "__main__":
    check(*map(Path, sys.argv[1:]))
