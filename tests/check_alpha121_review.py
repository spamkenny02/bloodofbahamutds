"""Verify reviewed credits, preserved attribution, and revised material labels."""
import copy
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'tools'))
import bahamut as b
from build_localization import edit_index
from resource_audit import CREDITS, credit_rows, validate_credit_reviews
from translation_workspace import compile_catalog, export


def check(jp_path, en_path, target_path):
    root = Path(__file__).resolve().parents[1]
    jp, en, target = map(b.Rom, map(Path, (jp_path, en_path, target_path)))
    old = json.loads((root/'translations/alpha-120.json').read_text(encoding='utf-8'))
    doc = json.loads((root/'translations/alpha-121.json').read_text(encoding='utf-8'))
    before = export(jp, en, old)
    expected = {r['id'] for r in before['entrees'] if r['statut'] == 'credit_non_traduit_a_revoir'}
    reviews = validate_credit_reviews(jp, doc)
    assert len(reviews) == 192 and reviews.keys() == expected
    kept = {key for key, row in reviews.items() if row['decision'] == 'conserver_source'}
    translated = reviews.keys() - kept
    assert len(kept) == 188
    assert translated == {f'{CREDITS}/{slot}/0' for slot in (186,215,347,392)}
    source, result = edit_index(jp), edit_index(target)
    assert all(source[key][2] == result[key][2] for key in kept)
    assert sum(row['reference_en_differente'] for row in reviews.values()) == 10
    assert all(result[key][2] == source[key][2] for key, row in reviews.items() if row['reference_en_differente'])
    left = list(credit_rows(jp.file(CREDITS)))
    right = list(credit_rows(target.file(CREDITS)))
    assert len(left) == len(right) == 788
    assert len(jp.file(CREDITS)) == len(target.file(CREDITS))
    assert all(a[:4] == z[:4] and not any(z[5]) for a,z in zip(left,right))
    for path in ('data/credit/credit.bsc','data/ui/credit/credit.dcg'):
        assert jp.file(path) == target.file(path)
    catalog = export(jp, en, doc)
    assert sum(row['statut'] == 'credit_revu_conserve' for row in catalog['entrees']) == 188
    assert not any(row['statut'] in ('à traduire', 'credit_non_traduit_a_revoir') for row in catalog['entrees'])
    compiled = compile_catalog(jp, catalog)
    assert compiled['credits_revus'] == doc['credits_revus']
    old110 = {row['id'] for row in json.loads((root/'translations/alpha-110.json').read_text(encoding='utf-8'))['edits']}
    materials = [row for row in doc['edits'] if row['id'].startswith('data/text/txt_item.dtx/') and row['id'] not in old110]
    assert len(materials) == 164
    for row in materials:
        assert row['limite_lignes'] == (1 if row['id'].endswith('/0') else 4)
        assert row['limite_px'] == 195
        assert not re.search('[\u3040-\u30ff\u3400-\u9fff]', row['fr'])
        if row['id'].endswith('/0'):
            assert '\n' not in row['fr']
    for mutation in ('source', 'duplicate', 'conflict', 'missing_translation', 'unknown_decision'):
        invalid = copy.deepcopy(catalog)
        if mutation == 'source':
            invalid['credits_revus'][0]['source_sha256'] = '0'*64
        elif mutation == 'duplicate':
            invalid['credits_revus'].append(invalid['credits_revus'][0])
        elif mutation == 'conflict':
            row = next(row for row in invalid['entrees'] if row['id'] in kept)
            row['fr'] = 'Nom remplacé'
        elif mutation == 'missing_translation':
            row = next(row for row in invalid['entrees'] if row['id'] in translated)
            row['fr'] = None
        else:
            invalid['credits_revus'][0]['decision'] = 'ignorer'
        try:
            compile_catalog(jp, invalid)
        except ValueError:
            pass
        else:
            raise AssertionError(f'Invalid credit review accepted: {mutation}')
    print('OK Alpha 121: 192 crédits relus, 188 conservés, 4 mentions traduites, attributions JP et 164 champs objets vérifiés ; sources et décisions incohérentes refusées.')


if __name__ == '__main__':
    check(*sys.argv[1:])
