"""Check cumulative retention, exact edits, preserved data and line-limit rejection."""
import copy
import json
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import bahamut as b
import french_font as f
from build_localization import build, edit_index, encode
from event_script import cross_reference
from resource_audit import CREDITS, credit_rows


COUNTS = {12:94, 13:114, 14:134, 15:152, 16:164, 17:179, 18:192, 19:209, 20:231,21:243,22:249,23:261,24:271,25:282,26:300,27:311,28:321,29:335,30:349,31:416,32:482,33:562,34:642,35:728,36:763,37:884,38:912,39:933,40:942,41:997,42:1052,43:1104,44:1156,45:1206,46:1242,47:1276,48:1340,49:1350,50:1360,51:1371,52:1381,53:1431,54:1481,55:1509,56:1537,57:1557,58:1577,59:1593,60:1609,61:1645,62:1679,63:1690,64:1701,65:1711,66:1743,67:1775,68:1807,69:1839,70:1871,71:1893,72:1919,73:1945,74:1971,75:1995,76:2025,77:2053,78:2081,79:2111,80:2159,81:2185,82:2199,83:2211,84:2221,85:2237,86:2245,87:2257,88:2283,89:2313,90:2329,91:2347,92:2367,93:2385,94:2401,95:2417,96:2447,97:2465,98:2483,99:2515,100:2549,101:2569,102:2587,103:2603,104:2619,105:2637,106:2659,107:2687,108:2717,109:2739,110:2763,111:3003,112:3243,113:3483,114:3722,115:3962,116:4202,117:4441,118:4681,119:4921,120:5160,121:5164}

def source_path(identifier):
    return identifier.rsplit('/', 2)[0]

def check(version, jp_path, result_path):
    root = Path(__file__).resolve().parents[1]
    jp, result = b.Rom(Path(jp_path)), b.Rom(Path(result_path))
    doc = json.loads((root/f'translations/alpha-{version:02}.json').read_text(encoding='utf-8-sig'))
    previous = json.loads((root/f'translations/alpha-{version-1:02}.json').read_text(encoding='utf-8-sig'))
    edits = {r['id']: r for r in doc['edits']}
    assert len(edits) == len(doc['edits']) == COUNTS[version]
    assert {r['id'] for r in previous['edits']} <= edits.keys()
    if version == 121:
        corrections = {row['id']: row for row in json.loads((root/'reports/corrections-alpha-121.json').read_text(encoding='utf-8'))}
        assert all(edits[row['id']] == row for row in previous['edits'] if row['id'] not in corrections)
        assert {row['id'] for row in previous['edits'] if edits[row['id']] != row} == set(corrections) & {row['id'] for row in previous['edits']}
        for identifier, change in corrections.items():
            assert edits[identifier]['fr'] == change['nouveau']
            old = next((row for row in previous['edits'] if row['id'] == identifier), None)
            assert (old['fr'] if old else None) == change['ancien']
    else:
        assert all(edits[row['id']] == row for row in previous['edits'])
    added = [row for row in doc['edits'] if row['id'] not in {old['id'] for old in previous['edits']}]
    assert len(added) == COUNTS[version] - COUNTS[version-1]
    if version == 121:
        assert all(row['id'].startswith(CREDITS+'/') and row.get('limite_px') == 195 and row.get('limite_lignes') == 1 for row in added)
    elif version >= 111:
        assert all(row.get('limite_px') in (None,195) and row.get('limite_lignes') is None for row in added)
    else:
        assert all(row.get('limite_px') in (None,195) and row['limite_lignes'] == (6 if version >= 63 and source_path(row['id']) == 'data/text/txt_tutorial.dtx' else 4) for row in added)
    source, target = edit_index(jp), edit_index(result)
    assert source.keys() == target.keys()
    assert sum(r['id'].startswith(b.EVENT) for r in doc['edits']) == (1516 if version==121 else (39 + max(0, COUNTS[version]-2763-920)) if version>=111 else 39 if version>=39 else 18)
    for identifier, (_, _, raw) in source.items():
        if identifier in edits:
            row = edits[identifier]
            assert row['brut_hex'] == raw.hex()
            expected, _ = encode(row['fr'], not identifier.startswith(b.EVENT), f.CODES)
            assert target[identifier][2] == expected
        else:
            assert target[identifier][2] == raw
    assert {a['path'] for a, z in zip(jp.map(), result.map())
            if a['sha256'] != z['sha256']} == ({b.FONT} | {source[row['id']][0] for row in doc['edits']})
    for section in ('ARM9', 'ARM7', 'OV9', 'OV7', 'FNT'):
        assert jp.inventory()['sections'][section] == result.inventory()['sections'][section]
    assert len(cross_reference(result)[0]) == 1245
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        report = build(jp, doc, folder/'repeat.nds')
        assert (folder/'repeat.nds').read_bytes() == result.data
        for row in report['editions']:
            if row['id'].startswith(b.EVENT) and row['id'] in {old['id'] for old in previous['edits'] if old.get('limite_lignes') == 4}:
                assert row['limite_lignes'] == 4
                assert len(row['largeurs_px']) <= 4
        invalid = copy.deepcopy(doc)
        invalid['edits'][2]['fr'] = '<FF11>Un\ndeux\ntrois\nquatre\ncinq<FF1F>'
        rejected = folder/'rejected.nds'
        try:
            build(jp, invalid, rejected)
        except ValueError as exc:
            assert 'lignes dépassent' in str(exc)
            assert not rejected.exists()
        else:
            raise AssertionError('A five-line dialogue was accepted')
        for bad in (0, -1, True, '4'):
            invalid = copy.deepcopy(doc)
            invalid['edits'][2]['limite_lignes'] = bad
            try:
                build(jp, invalid, rejected)
            except ValueError as exc:
                assert 'entier positif' in str(exc)
                assert not rejected.exists()
            else:
                raise AssertionError('Invalid line limit was accepted')
    print(f'OK Alpha {version:02}: {len(edits)} textes exacts, cumul conservé, champs et contrôles préservés')


if __name__ == '__main__':
    if len(sys.argv) != 4:
        raise SystemExit('usage: check_release.py VERSION JP.nds FR.nds')
    check(int(sys.argv[1]), *sys.argv[2:])
