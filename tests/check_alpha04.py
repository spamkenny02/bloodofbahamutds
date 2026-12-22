"""Verify the Alpha 04 lot builder, opaque data, aliases, and rejection paths."""
from argparse import ArgumentParser
import copy
import json
from pathlib import Path
import struct
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

import bahamut as b
from build_localization import build, rewrite_dtx
from event_script import SCRIPT, cross_reference
from event_text import parse_bank


def assert_rejected(rom, manifest, output):
    try:
        build(rom, manifest, output)
    except ValueError:
        assert not output.exists()
    else:
        raise AssertionError("Invalid manifest was accepted")


def check(jp, rom):
    root = Path(__file__).resolve().parents[1]
    fixture = json.loads((root / "translations/alpha-04.json").read_text(encoding="utf-8-sig"))
    assert {a["path"] for a, z in zip(jp.map(), rom.map()) if a["sha256"] != z["sha256"]} == {
        b.MENU, b.FONT, b.EVENT}
    old, new = map(b.Dtx, (jp.file(b.MENU), rom.file(b.MENU)))
    assert old.data[:old.table] == new.data[:new.table]
    assert new.data[new.pool:len(old.data)] == old.data[old.pool:]
    assert new.offsets[b.TEST_SLOT] == len(old.data) - old.pool
    assert [i for i in range(old.slots) if old.raw(i) != new.raw(i)] == [b.TEST_SLOT]
    assert len(new.raw(b.TEST_SLOT)) == 144
    assert b.CONTROL.findall(new.raw(b.TEST_SLOT)) == b.CONTROL.findall(old.raw(b.TEST_SLOT))

    old_events, new_events = [{key: data for key, _, data in b.dpk(image.file(b.EVENT))}
                              for image in (jp, rom)]
    assert old_events.keys() == new_events.keys()
    key = 0x11f0e929
    assert [k for k in old_events if old_events[k] != new_events[k]] == [key]
    before, after = map(parse_bank, (old_events[key], new_events[key]))
    assert after.messages[0].fields[1].raw != before.messages[0].fields[1].raw
    assert [f.raw for m in after.messages[1:] for f in m.fields] == [
        f.raw for m in before.messages[1:] for f in m.fields]
    assert jp.file(SCRIPT) == rom.file(SCRIPT)
    assert len(cross_reference(rom)[0]) == 1245

    # Two equal pointers and one suffix pointer, plus an opaque tail.
    example = struct.pack("<5I", 0, 3, 0, 0, 2) + b"ABCD\0opaque"
    changed = b.Dtx(rewrite_dtx(example, {0: b"A longer test", 2: b"Short"}))
    assert [changed.raw(i) for i in range(3)] == [b"A longer test", b"ABCD", b"Short"]
    assert changed.data[20:len(example)] == example[20:]
    unshared = b.Dtx(rewrite_dtx(example, {0: b"Same", 1: b"Same"}))
    assert unshared.offsets[0] == unshared.offsets[1] != 0

    with tempfile.TemporaryDirectory() as directory:
        folder = Path(directory)
        exact = folder / "exact.nds"
        build(jp, dict(schema=1, edits=[]), exact)
        assert exact.read_bytes() == jp.data
        repeat = folder / "repeat.nds"
        build(jp, fixture, repeat)
        assert repeat.read_bytes() == rom.data
        try:
            build(jp, fixture, repeat)
        except FileExistsError:
            assert repeat.read_bytes() == rom.data
        else:
            raise AssertionError("Existing output was overwritten")
        for mutation in (
            {"fr": "une ligne sans les codes requis"},
            {"fr": "<FF11>Forêt<FF1F>"},
            {"fr": "<FF11>Texte<FF1F>", "brut_hex": "00"},
            {"id": "missing"},
        ):
            invalid = copy.deepcopy(fixture)
            invalid["edits"][1].update(mutation)
            assert_rejected(jp, invalid, folder / "invalid.nds")
        duplicate = dict(schema=1, edits=fixture["edits"] * 2)
        assert_rejected(jp, duplicate, folder / "invalid.nds")
    print("OK: aller-retour sans édition, DTX et DPK agrandis, alias et refus des entrées invalides")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("jp", type=Path)
    parser.add_argument("rom", type=Path)
    args = parser.parse_args()
    check(b.Rom(args.jp), b.Rom(args.rom))
