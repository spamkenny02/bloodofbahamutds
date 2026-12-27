"""French glyphs and NFTR metrics for the three fonts in the JP DPK."""
import argparse
from dataclasses import dataclass
import json
from pathlib import Path
import struct
import unicodedata

import bahamut as b

LOWER = "àâäæçéèêëîïôöœùûüÿ"
UPPER = "ÀÂÄÆÇÉÈÊËÎÏÔÖŒÙÛÜŸ"
SPARE = (0x8259, *range(0x825d, 0x8260), *range(0x827a, 0x827f), 0x8280,
         *range(0x829b, 0x829f), *range(0x82f2, 0x82fd), *range(0x8397, 0x839f))
LEGACY = {char: value[0] for char, value in b.GLYPHS.items()}
CODES = {**LEGACY, **dict(zip((c for c in LOWER + UPPER if c not in LEGACY), SPARE, strict=True))}
# Original bitmap drawings, each row uses a single display pixel per symbol.
BASES = {
    "a": "...../...../.###./....#/.####/#...#/.####",
    "c": "...../...../.####/#..../#..../#..../.####",
    "e": "...../...../.###./#...#/#####/#..../.####",
    "i": "...../...../.##../..#../..#../..#../.###.",
    "o": "...../...../.###./#...#/#...#/#...#/.###.",
    "u": "...../...../#...#/#...#/#...#/#...#/.####",
    "y": "...../...../#...#/#...#/#...#/.####/....#/...#./###..",
    "A": ".###./#...#/#...#/#####/#...#/#...#/#...#",
    "C": ".####/#..../#..../#..../#..../#..../.####",
    "E": "#####/#..../#..../####./#..../#..../#####",
    "I": ".###./..#../..#../..#../..#../..#../.###.",
    "O": ".###./#...#/#...#/#...#/#...#/#...#/.###.",
    "U": "#...#/#...#/#...#/#...#/#...#/#...#/.###.",
    "Y": "#...#/#...#/.#.#./..#../..#../..#../..#..",
    "æ": "........./........./.###.###./....#...#/.########/#...#..../.###.####",
    "œ": "........./........./.###.###./#...#...#/#...#####/#...#..../.###.####",
    "Æ": ".########/#...#..../#...#..../########./#...#..../#...#..../#...#####",
    "Œ": ".###.####/#...#..../#...#..../#...####./#...#..../#...#..../.###.####",
}
MARKS = {"\u0300": (".#...", "..#.."), "\u0301": ("...#.", "..#.."),
         "\u0302": ("..#..", ".#.#."), "\u0308": (".#.#.", ".....")}


@dataclass(frozen=True)
class Width:
    left: int
    ink: int
    advance: int


def decode_map(block):
    first, last, kind = struct.unpack_from("<3H", block, 8)
    if kind == 0:
        base = struct.unpack_from("<H", block, 20)[0]
        return {code: base + code - first for code in range(first, last + 1)}
    if kind == 1:
        values = struct.unpack_from(f"<{last-first+1}H", block, 20)
        return {code: glyph for code, glyph in enumerate(values, first) if glyph != 0xffff}
    if kind == 2:
        count = struct.unpack_from("<H", block, 20)[0]
        return dict(struct.iter_unpack("<HH", block[22:22 + 4 * count]))
    raise ValueError(f"Type CMAP inconnu {kind}")


def font_tables(data):
    glyphs = {}
    widths = {}
    for _, block in b.sections_nftr(data):
        if block[:4] == b"PAMC":
            glyphs.update(decode_map(block))
        if block[:4] == b"HDWC":
            first, last = struct.unpack_from("<HH", block, 8)
            widths.update({i: Width(*struct.unpack_from("<bBB", block, 16 + 3 * (i - first)))
                           for i in range(first, last + 1)})
    return glyphs, widths


def draw(char, width, height, size):
    base, *marks = unicodedata.normalize("NFD", char)
    graphic = BASES[base].split("/")
    ink = len(graphic[0]) + 1
    # Keep one pixel of side bearing, and raise the 12-pixel drawings in the taller font.
    rows = ["" for _ in range(height)]
    shift_y = height - 12
    start = 3 + shift_y
    rows[start:start + len(graphic)] = ["." + row for row in graphic]
    if marks:
        if marks[0] == "\u0327":
            rows[10 + shift_y:12 + shift_y] = ["...#", "..#"]
        else:
            top = start if base.isupper() else start + 2
            rows[top - 3:top - 1] = ["." + row for row in MARKS[marks[0]]]
    pixels = [2 if ch == "#" else 0 for row in rows for ch in row.ljust(width, ".")]
    if len(pixels) != width * height or ink >= width:
        raise ValueError("Bitmap trop grand pour la cellule NFTR")
    # Bake the 1-pixel 8-neighbor outline (value 1) directly into the 2bpp NFTR
    # bitmap, matching every native glyph in the three fonts.
    outlined = list(pixels)
    for y in range(height):
        for x in range(width):
            if pixels[y * width + x] == 2:
                continue
            for dy in (-1, 0, 1):
                ny = y + dy
                if not 0 <= ny < height:
                    continue
                for dx in (-1, 0, 1):
                    nx = x + dx
                    if 0 <= nx < width and pixels[ny * width + nx] == 2:
                        outlined[y * width + x] = 1
                        break
                else:
                    continue
                break
    pixels = outlined
    pixels.extend([0] * ((-len(pixels)) % 4))
    packed = bytes(sum(pixels[i + x] << (6 - 2 * x) for x in range(4))
                   for i in range(0, len(pixels), 4))
    if len(packed) != size:
        raise ValueError("Encodage de cellule NFTR incompatible")
    return packed, bytes((0, ink, ink + 1))


# Lower the overly tall native fullwidth 'a' (0x8281) in NFTR key=1 from rows
# 3..9 to rows 5..9 so it aligns cleanly with the x-height of c/e/m/n/o/s/u/x.
# Original width/advance (0, 8, 8) is preserved so no text layout shifts.
LOWER_A_KEY1 = (
    "...........",
    "...........",
    "...........",
    "...........",
    ".------....",
    "--####--...",
    "-----##-...",
    "--#####-...",
    "-#---##-...",
    "--#####-...",
    ".-------...",
    "...........",
)


def pack_ascii_glyph(rows, width, height, size):
    palette = {".": 0, "-": 1, "#": 2}
    pixels = [palette[ch] for row in rows for ch in row.ljust(width, ".")]
    if len(pixels) != width * height:
        raise ValueError("Bitmap incompatible avec la cellule NFTR")
    pixels.extend([0] * ((-len(pixels)) % 4))
    packed = bytes(sum(pixels[i + x] << (6 - 2 * x) for x in range(4))
                   for i in range(0, len(pixels), 4))
    if len(packed) != size:
        raise ValueError("Encodage de cellule NFTR incompatible")
    return packed


def patch_nftr(data, key=None):
    blocks = list(b.sections_nftr(data))
    finf, bitmap, metrics = [bytearray(block) for _, block in blocks[:3]]
    if data[:4] != b"RTFN" or [blk[:4] for blk in (finf, bitmap, metrics)] != [b"FNIF", b"PLGC", b"HDWC"]:
        raise ValueError("En-tête NFTR inattendu")
    width, height, size = struct.unpack_from("<BBH", bitmap, 8)
    first, last = struct.unpack_from("<HH", metrics, 8)
    if first != 0 or bitmap[14] != 2 or bitmap[15] != 0:
        raise ValueError("Disposition des glyphes inattendue")
    known, _ = font_tables(data)
    if not known.keys().isdisjoint(CODES.values()):
        raise ValueError("Un code français correspond déjà à un glyphe")
    total = last + 1
    del bitmap[16 + total * size:]
    del metrics[16 + total * 3:]
    if key == 1 and 0x8281 in known and (width, height) == (11, 12):
        gid_a = known[0x8281]
        start_a = 16 + gid_a * size
        bitmap[start_a:start_a + size] = pack_ascii_glyph(LOWER_A_KEY1, width, height, size)
    maps = [bytearray(block) for _, block in blocks[3:]]
    scan = maps[-1]
    if struct.unpack_from("<HHH", scan, 8) != (0, 0xffff, 2):
        raise ValueError("Table de recherche NFTR inattendue")
    additions = decode_map(scan)
    for index, (char, code) in enumerate(CODES.items(), total):
        glyph, advance = draw(char, width, height, size)
        bitmap.extend(glyph)
        metrics.extend(advance)
        for cmap in maps[:-1]:
            low, high, kind = struct.unpack_from("<3H", cmap, 8)
            if low <= code <= high:
                if kind != 1:
                    raise ValueError("Plage réservée hors CMAP de type 1")
                struct.pack_into("<H", cmap, 20 + 2 * (code - low), index)
                break
        else:
            additions[code] = index
    struct.pack_into("<H", metrics, 10, last + len(CODES))
    scan = scan[:20] + struct.pack("<H", len(additions)) + b"".join(
        struct.pack("<HH", code, gid) for code, gid in sorted(additions.items()))
    for block in (bitmap, metrics, scan):
        block.extend(b"\0" * ((-len(block)) % 4))
        b.set_u32(block, 4, len(block))
    return b.rebuild_nftr(data, blocks, [finf, bitmap, metrics, *maps[:-1], scan])


def package(data):
    members = list(b.dpk(data))
    header = bytearray(data[:members[0][1]])
    output = bytearray()
    for i, (key, _, font) in enumerate(members):
        raw = patch_nftr(font, key=key)
        raw += b"\xee" * ((-len(raw)) % 16)
        struct.pack_into("<III", header, 4 + 12 * i, key, len(header) + len(output), len(raw))
        output.extend(raw)
    return bytes(header + output)


def measure(data, raw, conservative=False):
    """Return each line's ink/advance extent in pixels; None marks unknown expansion."""
    glyphs, widths = font_tables(data)
    result = []
    pen = right = 0
    known = True
    position = 0
    while position < len(raw):
        first = raw[position]
        length = 2 if first == 0xff or 0x81 <= first <= 0x9f or 0xe0 <= first <= 0xfc else 1
        token = raw[position:position + length]
        position += length
        if token == b"\xff\x21":
            result.append(max(pen, right) if known else None)
            pen = right = 0
            known = True
        elif first == 0xff or first < 0x20:
            known &= token in (b"\xff\x11", b"\xff\x16", b"\xff\x17", b"\xff\x1f")
        else:
            code = int.from_bytes(token, "big")
            if code not in glyphs:
                if conservative:
                    raise ValueError(f"Glyphe 0x{code:04X} absent de la police")
                known = False
                continue
            metric = widths[glyphs[code]]
            right = max(right, pen + metric.left + metric.ink)
            pen += metric.advance
    result.append(max(pen, right) if known else None)
    return result


def describe(original, patched):
    results = []
    for (key, _, old), (new_key, _, new) in zip(b.dpk(original), b.dpk(patched), strict=True):
        if key != new_key:
            raise ValueError("Clés de polices incompatibles")
        before, _ = font_tables(old)
        glyphs, widths = font_tables(new)
        results.append(dict(id=key, octets_jp=len(old), octets_fr=len(new),
                            codes_jp=len(before), codes_fr=len(glyphs),
                            caracteres=[dict(caractere=char, code=f"{code:04x}", index=glyphs[code],
                                             largeur_px=widths[glyphs[code]].advance)
                                        for char, code in CODES.items()]))
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jp", type=Path)
    args = parser.parse_args()
    rom = b.Rom(args.jp)
    if b.sha(rom.data) != b.JP:
        parser.exit(1, "La ROM source ne correspond pas à la base JP identifiée.\n")
    original = rom.file(b.FONT)
    print(json.dumps(describe(original, package(original)), ensure_ascii=True, indent=2))
