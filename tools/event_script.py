"""Cross-reference text bank messages with script command 0x10."""
from collections import Counter
import struct

from bahamut import EVENT, dpk
from event_text import parse_bank

SCRIPT = "data/event/event.dpk"
COMMAND = struct.Struct("<17I")
SECTION_STRIDES = (12, 12, 68, 12, 12, 68)
HEADER_VERSION = 20060816


def parse_script(data):
    if len(data) < 0x7c or struct.unpack_from("<I", data, 0x40)[0] != HEADER_VERSION:
        raise ValueError("En-tête de script inconnu")
    counts = struct.unpack_from("<7I", data, 0x44)
    offsets = struct.unpack_from("<7I", data, 0x60)
    if offsets[0] != 0x7c or offsets[-1] > len(data):
        raise ValueError("Bornes de sections invalides")
    for start, end, size, count in zip(offsets, offsets[1:], SECTION_STRIDES, counts):
        if end - start != size * count:
            raise ValueError("Taille de section incompatible avec son compteur")
    tail = data[offsets[-1]:]
    if len(tail) > 15 or tail != b"\xee" * len(tail):
        raise ValueError("Bourrage de script invalide")
    return counts, offsets


def cross_reference(rom, text_archive=None):
    archive_base, _ = rom.ranges[rom.ids[SCRIPT]]
    scripts = {key: (start, data) for key, start, data in dpk(rom.file(SCRIPT))}
    results = []
    banks = []
    archive = rom.file(EVENT) if text_archive is None else text_archive
    for key, text_start, text in dpk(archive):
        script_start, script = scripts.pop(key)
        bank = parse_bank(text)
        counts, offsets = parse_script(script)
        groups_start, index_start, commands_start, commands_end = offsets[:4]
        if script[index_start:commands_start] != text[:bank.index_end]:
            raise ValueError(f"Index script/texte divergent pour {key:08X}")
        if counts[-1] != len(bank.messages):
            raise ValueError(f"Compteur de fiches divergent pour {key:08X}")
        index = list(struct.iter_unpack("<III", script[index_start:commands_start]))
        groups = list(struct.iter_unpack("<III", script[groups_start:index_start]))
        commands = list(COMMAND.iter_unpack(script[commands_start:commands_end]))
        coverage = [j for _, first, count in groups for j in range(first, first + count)]
        if coverage != list(range(len(index))) or sum(row[2] for row in index) != len(commands):
            raise ValueError(f"Couverture d’index incohérente pour {key:08X}")
        contexts = {}
        for group_id, begin, length in groups:
            for ordinal in range(begin, begin + length):
                label, first, quantity = index[ordinal]
                for command in range(first, first + quantity):
                    contexts[command] = (group_id, label, ordinal)
        messages = {message.identifier: message for message in bank.messages}
        seen = Counter()
        for ordinal, params in enumerate(commands):
            opcode, identifier = params[:2]
            if opcode != 0x10:
                continue
            message = messages.get(identifier)
            if message is None or params[9:11] != message.metadata:
                raise ValueError(f"Commande 0x10 sans correspondance exacte {key:08X}/{identifier}")
            group, label, index_ordinal = contexts[ordinal]
            offset = script_start + commands_start + ordinal * COMMAND.size
            seen[identifier] += 1
            results.append(dict(cle=f"{key:08x}", message=identifier, opcode="10",
                                groupe=group, etiquette=label, index_ordinal=index_ordinal,
                                commande_ordinal=ordinal, offset_script_dpk=offset,
                                offset_script_rom=archive_base + offset,
                                offset_id_script_rom=archive_base + offset + 4,
                                offset_index_script_dpk=script_start + index_start + 12 * index_ordinal,
                                arguments_opaques=list(params[2:]),
                                champs=[dict(id=f"{EVENT}/{key:08x}/{identifier}/{i}",
                                             offset_texte_dpk=text_start + field.start,
                                             offset_pointeur_dpk=text_start + field.pointer)
                                        for i, field in enumerate(message.fields)]))
        if seen != Counter(messages.keys()):
            raise ValueError(f"Références de messages manquantes ou multiples {key:08X}")
        banks.append(dict(cle=f"{key:08x}", offset_script_dpk=script_start,
                          offset_texte_dpk=text_start, compteurs=list(counts),
                          sections=list(offsets)))
    if scripts:
        raise ValueError("Scripts sans banque de texte")
    return results, banks
