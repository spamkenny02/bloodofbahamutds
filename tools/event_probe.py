"""Build the single-message Alpha 03 event probe from the verified JP base."""
import argparse
from pathlib import Path
import tempfile

import bahamut as b
from event_script import cross_reference
from event_text import FF_CODE, parse_bank, rewrite_archive

KEY = 0x11f0e929
MESSAGE = 2


def encode_line(text):
    return b"".join(b.GLYPHS[char][0].to_bytes(2, "big") if char in b.GLYPHS else
                    ("　" if char == " " else chr(ord(char) + 0xfee0)).encode("cp932")
                    for char in text)


def build(jp, menu_path, event_path, output):
    if b.sha(jp.data) != b.JP:
        raise ValueError("Le test nécessite la base japonaise identifiée")
    refs, _ = cross_reference(jp)
    assert any(r["cle"] == f"{KEY:08x}" and r["message"] == MESSAGE for r in refs)
    lines = event_path.read_text(encoding="utf-8-sig").splitlines()
    if len(lines) != 2 or any(not line or len(line) > 22 for line in lines):
        raise ValueError("La sonde attend deux lignes de 22 caractères au plus")
    archive = jp.file(b.EVENT)
    original = next(data for key, _, data in b.dpk(archive) if key == KEY)
    source = next(msg.fields[1].raw for msg in parse_bank(original).messages
                  if msg.identifier == MESSAGE)
    replacement = b"\xff\x11" + b"\xff\x21".join(map(encode_line, lines)) + b"\xff\x1f"
    if FF_CODE.findall(source) != [b"\xff\x11", b"\xff\x1f"] or len(replacement) <= len(source):
        raise ValueError("La sonde doit conserver FF11 et FF1F et agrandir la chaîne")
    with tempfile.TemporaryDirectory() as temp:
        base = Path(temp) / "menu.nds"
        b.build_test(jp, base, menu_path.read_text(encoding="utf-8-sig"))
        menu_and_font = b.Rom(base)
    b.write_resources(jp, output, {b.MENU: menu_and_font.file(b.MENU),
                                  b.FONT: menu_and_font.file(b.FONT),
                                  b.EVENT: rewrite_archive(archive, {KEY: {(MESSAGE, 1): replacement}})})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("jp", "menu", "evenement", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    build(b.Rom(args.jp), args.menu, args.evenement, args.output)
