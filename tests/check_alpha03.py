"""Verify the Alpha 03 prototype and companion data on both supplied bases."""
import argparse
from pathlib import Path
import struct
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))

from bahamut import EVENT, FONT, MENU, JP, EN, Rom, dpk, sha
from event_probe import KEY, MESSAGE, build
from event_script import SCRIPT, cross_reference
from event_text import FF_CODE, parse_bank
from resource_audit import inventory


def check(jp, en, result):
    assert (sha(jp.data), sha(en.data)) == (JP, EN)
    assert jp.file(SCRIPT) == en.file(SCRIPT) == result.file(SCRIPT)
    refs, layout = cross_reference(jp)
    assert len(refs) == 1245 and len(layout) == 257
    assert len({ref["offset_script_rom"] for ref in refs}) == len(refs)
    for ref in refs:
        opcode, identifier = struct.unpack_from("<II", jp.data, ref["offset_script_rom"])
        assert (opcode, identifier) == (0x10, ref["message"])

    credits, audit = inventory(jp, en)
    assert len(credits) == 788
    assert audit["credits_champs_jp_non_vides"] == 280
    assert audit["credits_champs_en_non_vides"] == 281
    assert len(audit["graphismes"]) == 14
    assert sum(row["modifie"] for row in audit["graphismes"]) == 12
    assert audit["banniere"]["identique_a_nitrofs"]

    assert {a["path"] for a, b in zip(jp.map(), result.map())
            if a["sha256"] != b["sha256"]} == {MENU, FONT, EVENT}
    before = {key: data for key, _, data in dpk(jp.file(EVENT))}
    after = {key: data for key, _, data in dpk(result.file(EVENT))}
    assert before.keys() == after.keys()
    assert [key for key, data in before.items() if data != after[key]] == [KEY]
    old = parse_bank(before[KEY])
    new = parse_bank(after[KEY])
    assert before[KEY][:old.index_end] == after[KEY][:new.index_end]
    assert len(after[KEY]) > len(before[KEY])
    differences = []
    for src, dst in zip(old.messages, new.messages, strict=True):
        assert (src.identifier, src.metadata) == (dst.identifier, dst.metadata)
        for i, (a, b) in enumerate(zip(src.fields, dst.fields)):
            if a.raw != b.raw:
                differences.append((src.identifier, i))
                assert len(b.raw) > len(a.raw)
                assert FF_CODE.findall(b.raw) == [b"\xff\x11", b"\xff\x21", b"\xff\x1f"]
    assert differences == [(MESSAGE, 1)]
    assert len(cross_reference(result)[0]) == len(refs)
    directory = Path(__file__).resolve().parents[1] / "translations"
    with tempfile.TemporaryDirectory() as temp:
        rebuilt = Path(temp) / "repeat.nds"
        build(jp, directory / "essai.txt", directory / "sonde-evenement.txt", rebuilt)
        assert sha(rebuilt.read_bytes()) == sha(result.data)
    print("OK: 1 245 références, ressources graphiques, dialogue agrandi et reconstruction")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("jp", "en", "result"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    check(Rom(args.jp), Rom(args.en), Rom(args.result))
