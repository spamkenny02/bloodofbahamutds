"""Blood of Bahamut diagnostics. Python 3.10+, standard library only."""
import argparse
import csv
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import struct
import zipfile
import zlib

JP = "9346f91a85eee01ea10e4ca807c69740b82f378692da273f27895c06ae750319"
EN = "ff5c9f1e02ad7da3b8ba7b320e28edd267c761ff073c60b39c0269851d5ceda5"
FONT = "data/font.dpk"
MENU = "data/text/txt_menu.dtx"
EVENT = "data/event/event_txt.dpk"
TEST_SLOT = 231
GLYPHS = {"É": (0x825a, "E", "acute"), "à": (0x825b, "a", "grave"),
          "é": (0x825c, "e", "acute")}
CONTROL = re.compile(rb"\xff[^\0]|[\x01-\x1f]")


def u32(data, offset):
    return struct.unpack_from("<I", data, offset)[0]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_rom(path):
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as archive:
            members = [i for i in archive.infolist() if i.filename.lower().endswith(".nds")]
            if len(members) != 1 or members[0].file_size != 0x4000000:
                raise ValueError("ZIP: expected one 64 MiB .nds image")
            return archive.read(members[0]), members[0].filename
    return path.read_bytes(), path.name


class Rom:
    def __init__(self, path):
        self.data, self.member = read_rom(path)
        if self.data[12:16] != b"CYJJ" or len(self.data) != 0x4000000:
            raise ValueError("Expected CYJJ, 64 MiB")
        self.fnt, fnt_size, self.fat, fat_size = struct.unpack_from("<4I", self.data, 0x40)
        fnt = self.data[self.fnt:self.fnt + fnt_size]
        self.ranges = list(struct.iter_unpack("<II", self.data[self.fat:self.fat + fat_size]))
        self.names = {}

        def directory(did, prefix):
            offset, fid, _ = struct.unpack_from("<IHH", fnt, (did & 0xFFF) * 8)
            while size := fnt[offset]:
                offset += 1
                length = size & 127
                name = fnt[offset:offset + length].decode("ascii")
                offset += length
                if name in (".", "..") or any(c in name for c in "/\\:"):
                    raise ValueError("Unsupported NitroFS path")
                if size & 128:
                    directory(struct.unpack_from("<H", fnt, offset)[0], prefix + name + "/")
                    offset += 2
                else:
                    self.names[fid] = prefix + name
                    fid += 1

        directory(0xF000, "")
        for fid, (start, end) in enumerate(self.ranges):
            if not 0 <= start <= end <= len(self.data):
                raise ValueError(f"FAT {fid}: invalid interval")
        self.ids = {name: fid for fid, name in self.names.items()}

    def file(self, name):
        start, end = self.ranges[self.ids[name]]
        return self.data[start:end]

    def inventory(self):
        sections = {}
        for label, off in (("ARM9", 0x20), ("ARM7", 0x30)):
            start, entry, ram, size = struct.unpack_from("<4I", self.data, off)
            sections[label] = dict(start=start, entry=entry, ram=ram, size=size,
                                   sha256=sha(self.data[start:start + size]))
        for label, off in (("FNT", 0x40), ("FAT", 0x48), ("OV9", 0x50), ("OV7", 0x58)):
            start, size = struct.unpack_from("<II", self.data, off)
            sections[label] = dict(start=start, size=size, sha256=sha(self.data[start:start + size]))
            if label.startswith("OV"):
                sections[label]["entries"] = [
                    dict(zip(("overlay_id", "ram", "ram_size", "bss_size", "static_start",
                              "static_end", "file_id", "flags"), row))
                    for row in struct.iter_unpack("<8I", self.data[start:start + size])
                ]
        return dict(member=self.member, size=len(self.data), code="CYJJ",
                    revision=self.data[0x1e], sha256=sha(self.data),
                    sha1=hashlib.sha1(self.data).hexdigest(),
                    md5=hashlib.md5(self.data).hexdigest(),
                    crc32=f"{zlib.crc32(self.data):08X}", sections=sections)

    def map(self):
        for fid, (start, end) in enumerate(self.ranges):
            data = self.data[start:end]
            yield dict(id=fid, path=self.names.get(fid, f"_overlays/{fid:03}.bin"),
                       start=start, end=end, size=end - start, magic=data[:8].hex(),
                       sha256=sha(data))


class Dtx:
    def __init__(self, data):
        self.data = data
        count, self.slots = struct.unpack_from("<II", data)
        self.table = 8 + 8 * count
        self.pool = self.table + 4 * self.slots
        if self.pool > len(data):
            raise ValueError("Invalid DTX table size")
        self.refs = {}
        for key, fields, first in struct.iter_unpack("<IB3s", data[8:self.table]):
            first = int.from_bytes(first, "little")
            for field in range(fields):
                self.refs.setdefault(first + field, []).append((key, field))
        self.offsets = [row[0] for row in struct.iter_unpack("<I", data[self.table:self.pool])]
        if any(o >= len(data) - self.pool for o in self.offsets):
            raise ValueError("DTX pointer outside text pool")

    def raw(self, slot):
        start = self.pool + self.offsets[slot]
        return self.data[start:self.data.index(0, start)]

    def replace_in_slot(self, slot, replacement):
        old = self.raw(slot)
        if b"\0" in replacement or len(replacement) > len(old):
            raise ValueError("Replacement exceeds the original byte span")
        if CONTROL.findall(old) != CONTROL.findall(replacement):
            raise ValueError("Control code sequence changed")
        start = self.pool + self.offsets[slot]
        for index, offset in enumerate(self.offsets):
            if index != slot and offset < self.offsets[slot] + len(old) + 1:
                if offset + len(self.raw(index)) >= self.offsets[slot]:
                    raise ValueError("Replacement would affect a shared string")
        return (self.data[:start] + replacement + b"\0" * (len(old) - len(replacement))
                + self.data[start + len(old):])


def dpk(data):
    end_of_table = 4 + 12 * u32(data, 0)
    if end_of_table > len(data):
        raise ValueError("Invalid DPK table size")
    for key, start, size in struct.iter_unpack("<III", data[4:end_of_table]):
        if not (end_of_table <= start <= start + size <= len(data)):
            raise ValueError(f"Invalid DPK member {key:08X}")
        yield key, start, data[start:start + size]


def sample_event(rom):
    """Read two inspected event members using their verified table boundaries."""
    layout = {0x11f0e92b: 0x90, 0x11f0e92c: 0x108}
    for key, start, data in dpk(rom.file(EVENT)):
        if key not in layout:
            continue
        table = layout[key]
        line_id, *pointers, _, _ = struct.unpack_from("<5I", data, table)
        pool = table + 20
        if sorted(pointers) != pointers or pointers[0] != 0:
            raise ValueError(f"Unexpected sample layout {key:08X}")
        for slot, pointer in enumerate(pointers):
            begin = pool + pointer
            end = data.index(b"\0\0", begin)
            if (end - begin) % 2:
                end += 1
            yield dict(id=f"{EVENT}/{key:08x}/{line_id}/{slot}", offset_fichier=start + begin,
                       offset_pointeur_fichier=start + table + 4 + 4 * slot,
                       raw=data[begin:end])

def decode(raw):
    return raw.decode("cp932", "backslashreplace")


def catalog(jp, en):
    for path in sorted(jp.ids):
        if not path.endswith(".dtx"):
            continue
        src, ref = Dtx(jp.file(path)), Dtx(en.file(path))
        same_table = src.data[:src.table] == ref.data[:ref.table]
        for slot in range(src.slots):
            raw = src.raw(slot)
            keys = src.refs.get(slot, [])
            suffix = f"{keys[0][0]:08x}/{keys[0][1]}" if len(keys) == 1 else f"slot/{slot}"
            yield dict(id=f"{path}/{suffix}", fichier=path, slot=slot,
                       offset_fichier=src.pool + src.offsets[slot],
                       offset_pointeur_fichier=src.table + 4 * slot,
                       cles=keys, jp=decode(raw), en=decode(ref.raw(slot)) if same_table else None,
                       fr=None, contexte=PurePosixPath(path).stem,
                       codes_candidats=[c.hex() for c in CONTROL.findall(raw)],
                       brut_hex=raw.hex(), limite_octets_sur_place=len(raw),
                       limite_affichage_px=None, traduction="à faire", validation="à faire")


def align(value, step):
    return (value + step - 1) & -step


def sections_nftr(data):
    end = u32(data, 8)
    offset = 16
    while offset < end:
        size = u32(data, offset + 4)
        if size < 8 or offset + size > end:
            raise ValueError("Invalid NFTR block")
        yield offset, data[offset:offset + size]
        offset += size


def set_u32(data, offset, value):
    struct.pack_into("<I", data, offset, value)


def add_glyphs(nftr):
    """Add three original 11x12 bitmaps, leaving the old glyph indices intact."""
    blocks = list(sections_nftr(nftr))
    finf, image, widths = [bytearray(block) for _, block in blocks[:3]]
    if nftr[:4] != b"RTFN" or image[8:16] != bytes.fromhex("0b0c21000b0c0200"):
        raise ValueError("Unsupported NFTR glyph format")
    first, last = struct.unpack_from("<HH", widths, 8)
    if first != 0 or last != 1892:
        raise ValueError("Unexpected width table")
    patterns = {
        "É": ["    ##", "   ##", "", " #####", " #", " #", " ####",
              " #", " #", " #", " #####", ""],
        "à": ["", "  ##", "   ##", "", "", "  ###", "     #",
              "  ####", " #   #", " #   #", "  ####", ""],
        "é": ["", "   ##", "  ##", "", "", "  ###", " #   #",
              " #####", " #", " #", "  ####", ""],
    }
    total = last + 1
    del image[16 + 33 * total:]
    del widths[16 + 3 * total:]
    for char in GLYPHS:
        pixels = [2 if x == "#" else 0 for row in patterns[char] for x in row.ljust(11)]
        image.extend(sum(pixels[i + n] << (6 - 2 * n) for n in range(4))
                     for i in range(0, 132, 4))
        widths.extend((0, 6, 7))
    struct.pack_into("<H", widths, 10, last + len(GLYPHS))
    for block in (image, widths):
        block.extend(b"\0" * (align(len(block), 4) - len(block)))
        set_u32(block, 4, len(block))

    maps = [bytearray(block) for _, block in blocks[3:]]
    target_map = next(block for block in maps if block[8:14] == bytes.fromhex("4f82d6830100"))
    for index, (code, _, _) in enumerate(GLYPHS.values(), total):
        address = 20 + 2 * (code - 0x824f)
        if target_map[address:address + 2] != b"\xff\xff":
            raise ValueError("Glyph code already exists")
        struct.pack_into("<H", target_map, address, index)

    new_offsets = [16]
    for block in (finf, image, widths, *maps):
        new_offsets.append(new_offsets[-1] + len(block))
    mapping = dict(zip((off + 8 for off, _ in blocks), (off + 8 for off in new_offsets)))
    for off in (16, 20, 24):
        set_u32(finf, off, mapping[u32(finf, off)])
    for block in maps:
        nxt = u32(block, 16)
        if nxt:
            set_u32(block, 16, mapping[nxt])
    body = b"".join([finf, image, widths, *maps])
    header = bytearray(nftr[:16])
    set_u32(header, 8, 16 + len(body))
    struct.pack_into("<H", header, 14, len(blocks))
    return bytes(header) + body


def font_package(data):
    members = list(dpk(data))
    header = bytearray(data[:members[0][1]])
    body = bytearray()
    for i, (key, _, font) in enumerate(members):
        if key == 1:
            font = add_glyphs(font)
            font += b"\xee" * (align(len(font), 16) - len(font))
        struct.pack_into("<III", header, 4 + i * 12, key, len(header) + len(body), len(font))
        body.extend(font)
    return header + body


def build_test(rom, output, translation):
    if sha(rom.data) != JP:
        raise ValueError("Test requires the identified Japanese base")
    lines = translation.splitlines()
    if len(lines) != 4 or any(not line or len(line) > 18 for line in lines):
        raise ValueError("Expected four short lines")
    text = b"\xff!".join(b"".join(
        GLYPHS[char][0].to_bytes(2, "big") if char in GLYPHS else ("　" if char == " " else chr(ord(char) + 0xfee0)).encode("cp932")
        for char in line) for line in lines)
    menu = Dtx(rom.file(MENU)).replace_in_slot(TEST_SLOT, text)
    font = font_package(rom.file(FONT))
    result = bytearray(rom.data)
    for name, payload in ((MENU, menu), (FONT, font)):
        fid = rom.ids[name]
        start, end = rom.ranges[fid]
        if len(payload) > end - start:
            # Append in the verified uniform tail. All original file offsets stay fixed.
            start = align(u32(rom.data, 0x80), 0x200)
            tail = rom.data[start:]
            if not tail or len(tail) < len(payload) or tail != tail[:1] * len(tail):
                raise ValueError("ROM tail not available")
            set_u32(result, 0x80, start + len(payload))
        result[start:start + len(payload)] = payload
        struct.pack_into("<II", result, rom.fat + fid * 8, start, start + len(payload))
    crc = 0xFFFF
    for byte in result[:0x15e]:
        crc ^= byte
        for _ in range(8):
            crc = (crc >> 1) ^ (0xA001 if crc & 1 else 0)
    struct.pack_into("<H", result, 0x15e, crc)
    with output.open("xb") as stream:
        stream.write(result)


def json_out(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    survey = sub.add_parser("survey")
    for arg in ("jp", "en", "output"):
        survey.add_argument(arg, type=Path)
    extract = sub.add_parser("extract")
    extract.add_argument("rom", type=Path)
    extract.add_argument("output", type=Path)
    test = sub.add_parser("build-test")
    for arg in ("jp", "translation", "output"):
        test.add_argument(arg, type=Path)
    args = parser.parse_args()
    if args.action == "build-test":
        build_test(Rom(args.jp), args.output, args.translation.read_text(encoding="utf-8-sig"))
    elif args.action == "extract":
        rom = Rom(args.rom)
        args.output.mkdir(parents=True, exist_ok=False)
        for row in rom.map():
            target = args.output / row["path"]
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(rom.data[row["start"]:row["end"]])
        for name in ("ARM9", "ARM7"):
            section = rom.inventory()["sections"][name]
            start = section["start"]
            (args.output / f"{name}.bin").write_bytes(rom.data[start:start + section["size"]])
    else:
        jp, en = Rom(args.jp), Rom(args.en)
        if (sha(jp.data), sha(en.data)) != (JP, EN):
            raise ValueError("Unexpected JP or EN image")
        args.output.mkdir(parents=True, exist_ok=True)
        for lang, rom in (("jp", jp), ("en", en)):
            rows = list(rom.map())
            with (args.output / f"nitrofs-{lang}.csv").open("w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(file, fieldnames=rows[0].keys())
                writer.writeheader()
                writer.writerows(rows)
            json_out(args.output / f"rom-{lang}.json", rom.inventory())
            json_out(args.output / f"event-dpk-{lang}.json", [
                dict(key=f"{key:08x}", offset=start, size=len(data), sha256=sha(data))
                for key, start, data in dpk(rom.file(EVENT))
            ])
        json_out(args.output / "dtx.json", list(catalog(jp, en)))
        english = {row["id"]: row["raw"] for row in sample_event(en)}
        result = []
        for row in sample_event(jp):
            raw = row.pop("raw")
            result.append(dict(**row, fichier=EVENT, jp=decode(raw),
                               en=decode(english[row["id"]]), fr=None,
                               contexte="événement, échantillon",
                               codes_candidats=[c.hex() for c in CONTROL.findall(raw)],
                               brut_hex=raw.hex(), limite_affichage_px=None,
                               traduction="à faire", validation="à faire"))
        json_out(args.output / "event-sample.json", result)


if __name__ == "__main__":
    main()
