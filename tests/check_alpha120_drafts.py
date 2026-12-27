"""Check the Alpha 120 draft scope independently of its batch preparation."""
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import bahamut as b
import french_font as f
from build_localization import edit_index, encode
from event_text import FF_CODE
from translation_workspace import export


def check(jp_path, en_path):
    root = Path(__file__).resolve().parents[1]
    old = json.loads((root / 'translations/alpha-110.json').read_text(encoding='utf-8'))
    new = json.loads((root / 'translations/alpha-120.json').read_text(encoding='utf-8'))
    jp = b.Rom(Path(jp_path))
    catalog = export(jp, b.Rom(Path(en_path)), old)
    remaining = {r['id'] for r in catalog['entrees'] if r['statut'] == 'à traduire'}
    previous = {r['id']: r for r in old['edits']}
    edits = {r['id']: r for r in new['edits']}
    assert len(edits) == len(new['edits']) == 5160
    assert len(remaining) == 2397
    assert edits.keys() - previous.keys() == remaining
    assert all(edits[k] == v for k, v in previous.items())
    source = edit_index(jp)
    unknown_height = []
    for identifier in remaining:
        row = edits[identifier]
        assert row['fr'].strip()
        assert not re.search('[\u3040-\u30ff\u3400-\u9fff]', row['fr']), identifier
        raw, _ = encode(row['fr'], not identifier.startswith(b.EVENT), f.CODES)
        original = source[identifier][2]
        assert row['brut_hex'] == original.hex()
        find = (FF_CODE if identifier.startswith(b.EVENT) else b.CONTROL).findall
        assert [x for x in find(original) if x != b'\xff\x21'] == [x for x in find(raw) if x != b'\xff\x21'], identifier
        if row.get('limite_lignes') is None:
            unknown_height.append(identifier)
    print(f'OK Alpha 120: {len(remaining)} entrées restantes couvertes, sources et contrôles exacts, aucun résidu japonais; {len(unknown_height)} hauteurs non validées.')


if __name__ == '__main__':
    check(*sys.argv[1:])
