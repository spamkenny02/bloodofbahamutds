"""Parse and compare the indexed text banks inside event_txt.dpk."""
from collections import Counter
from dataclasses import dataclass
import re
import struct

from bahamut import EVENT, dpk

COMMAND = struct.Struct("<III")
MESSAGE = struct.Struct("<IIIII")
END = b"\0\0"
FILL = b"\xee"
FF_CODE = re.compile(rb"\xff[^\0]")
JAPANESE_RUN = re.compile(r"[ぁ-ゖァ-ヺ一-龯]{2,}")


@dataclass(frozen=True)
class Field:
    pointer: int
    start: int
    raw: bytes
    extra_zeros: int = 0


@dataclass(frozen=True)
class Message:
    identifier: int
    metadata: tuple[int, int]
    fields: tuple[Field, Field]


@dataclass(frozen=True)
class TextBank:
    index_end: int
    pool_start: int
    padding: int
    messages: tuple[Message, ...]


def index_boundary(data):
    """The middle word advances by the previous record's third word."""
    expected = 0
    position = 0
    while position + COMMAND.size <= len(data):
        _, slot, advance = COMMAND.unpack_from(data, position)
        if slot != expected:
            break
        expected += advance
        position += COMMAND.size
    return position


def read_pool(data, rows, pool, body_end):
    offsets = sorted({offset for _, left, right, _, _ in rows for offset in (left, right)})
    if offsets[0] != 0 or pool + offsets[-1] + len(END) > body_end:
        return None
    by_offset = {}
    starts = [pool + offset for offset in offsets]
    for start, end in zip(starts, (*starts[1:], body_end)):
        span = data[start:end]
        if len(span) < len(END) or not span.endswith(END):
            return None
        raw = span[:-len(END)]
        extra_zeros = 0
        if raw == END:
            # The English image has two four-byte spans for empty fields.
            raw = b""
            extra_zeros = len(END)
        if b"\0" in raw:
            return None
        by_offset[start - pool] = (raw, extra_zeros)
    return by_offset


def parse_bank(data):
    index_end = index_boundary(data)
    if not index_end or COMMAND.unpack_from(data)[:2] != (1, 0):
        raise ValueError("Préfixe de banque inconnu")
    body_end = len(data.rstrip(FILL))
    padding = len(data) - body_end
    if padding > 15 or body_end < index_end:
        raise ValueError("Bourrage de banque invalide")
    if body_end == index_end:
        return TextBank(index_end, index_end, padding, ())

    rows = []
    identifiers = set()
    solutions = []
    for address in range(index_end, body_end - MESSAGE.size + 1, MESSAGE.size):
        row = MESSAGE.unpack_from(data, address)
        identifier, first, second, _, _ = row
        pool = address + MESSAGE.size
        if identifier in identifiers or not 0 <= first <= second < body_end - pool:
            break
        identifiers.add(identifier)
        rows.append(row)
        spans = read_pool(data, rows, pool, body_end)
        if spans is not None:
            solutions.append((pool, tuple(rows), spans))
    if len(solutions) != 1:
        raise ValueError(f"{len(solutions)} découpages valides pour cette banque")
    pool, table, spans = solutions[0]

    messages = []
    for ordinal, (identifier, first, second, meta1, meta2) in enumerate(table):
        pointer = index_end + ordinal * MESSAGE.size + 4
        field_a = Field(pointer, pool + first, *spans[first])
        field_b = Field(pointer + 4, pool + second, *spans[second])
        messages.append(Message(identifier, (meta1, meta2), (field_a, field_b)))
    return TextBank(index_end, pool, padding, tuple(messages))


def decode_field(raw):
    parts = []
    start = 0
    for match in FF_CODE.finditer(raw):
        parts.append(raw[start:match.start()].decode("cp932", "backslashreplace"))
        parts.append(f"<{match[0].hex().upper()}>")
        start = match.end()
    parts.append(raw[start:].decode("cp932", "backslashreplace"))
    return "".join(parts)


def inventory(jp, en):
    def members(rom):
        result = {}
        for key, base, data in dpk(rom.file(EVENT)):
            if key in result:
                raise ValueError(f"Clé DPK dupliquée {key:08X}")
            try:
                result[key] = (base, data, parse_bank(data))
            except ValueError as exc:
                raise ValueError(f"Banque {key:08X}, {rom.member}: {exc}") from exc
        return result

    left, right = members(jp), members(en)
    if left.keys() != right.keys():
        raise ValueError("Clés JP/EN différentes")
    rows = []
    maps = []
    for key, (base, source, src) in left.items():
        en_base, reference, ref = right[key]
        if source[:src.index_end] != reference[:ref.index_end]:
            raise ValueError(f"Préfixe JP/EN divergent dans {key:08X}")
        by_id = {msg.identifier: msg for msg in ref.messages}
        if {msg.identifier for msg in src.messages} != by_id.keys():
            raise ValueError(f"Identifiants JP/EN divergents dans {key:08X}")
        maps.append(dict(cle=f"{key:08x}", offset_jp=base, offset_en=en_base,
                         taille_jp=len(source), taille_en=len(reference),
                         fin_index=src.index_end, debut_textes_jp=src.pool_start,
                         debut_textes_en=ref.pool_start, bourrage_jp=src.padding,
                         bourrage_en=ref.padding, messages=len(src.messages)))
        for msg in src.messages:
            other = by_id[msg.identifier]
            if msg.metadata != other.metadata:
                raise ValueError(f"Métadonnées JP/EN divergentes dans {key:08X}/{msg.identifier}")
            for slot, (field, english) in enumerate(zip(msg.fields, other.fields)):
                en_text = decode_field(english.raw)
                flags = []
                if JAPANESE_RUN.search(en_text):
                    flags.append("suite_japonaise_en")
                if english.extra_zeros:
                    flags.append("champ_en_vide_avec_remplissage")
                rows.append(dict(id=f"{EVENT}/{key:08x}/{msg.identifier}/{slot}",
                                 fichier=EVENT, cle_membre=f"{key:08x}", message=msg.identifier,
                                 slot=slot, contexte="champ A" if slot == 0 else "champ B",
                                 offset_fichier=base + field.start,
                                 offset_pointeur_fichier=base + field.pointer,
                                 offset_en=en_base + english.start,
                                 offset_pointeur_en=en_base + english.pointer,
                                 metadonnees=list(msg.metadata),
                                 jp=decode_field(field.raw), en=en_text, fr=None,
                                 brut_hex=field.raw.hex(), brut_en_hex=english.raw.hex(),
                                 codes_candidats=[c.hex() for c in FF_CODE.findall(field.raw)],
                                 codes_en=[c.hex() for c in FF_CODE.findall(english.raw)],
                                 zeros_supplementaires_jp=field.extra_zeros,
                                 zeros_supplementaires_en=english.extra_zeros,
                                 anomalies=flags, limite_affichage_px=None,
                                 traduction="à faire", validation="à faire"))

    histogram = Counter(code for row in rows for code in row["codes_candidats"])
    summary = dict(membres=len(maps), membres_vides=sum(not row["messages"] for row in maps),
                   messages=sum(row["messages"] for row in maps), champs=len(rows),
                   champs_identiques=sum(row["brut_hex"] == row["brut_en_hex"] for row in rows),
                   champs_en_vides_avec_remplissage=sum(bool(row["zeros_supplementaires_en"])
                                                         for row in rows),
                   champs_avec_suite_japonaise_en=sum("suite_japonaise_en" in row["anomalies"]
                                                      for row in rows),
                   codes_jp=dict(sorted(histogram.items())))
    return rows, maps, summary
