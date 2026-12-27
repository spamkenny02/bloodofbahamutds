"""Verify unified catalog round-trip, source locks and fixed-field credit safety."""
import copy,json,sys,tempfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tools'))
import bahamut as b
from translation_workspace import export,compile_catalog
from build_localization import build
from resource_audit import CREDITS,credit_rows
from build_localization import encode
import french_font

def check(jp_path,en_path,target_path,version=30):
    root=Path(__file__).resolve().parents[1];jp,en,target=map(b.Rom,map(Path,(jp_path,en_path,target_path)))
    manifest=json.loads((root/f'translations/alpha-{version}.json').read_text(encoding='utf-8'))
    catalog=export(jp,en,manifest)
    assert len(catalog['entrees'])==7642
    assert len({r['id'] for r in catalog['entrees']})==7642
    compiled=compile_catalog(jp,catalog)
    assert {r['id']:r for r in compiled['edits']}=={r['id']:r for r in manifest['edits']}
    assert compiled.get('credits_revus',[])==manifest.get('credits_revus',[])
    before=list(credit_rows(jp.file(CREDITS)));after=list(credit_rows(target.file(CREDITS)))
    assert len(jp.file(CREDITS))==len(target.file(CREDITS))
    assert all(a[:4]==z[:4] for a,z in zip(before,after))
    source_credits={f'{CREDITS}/{slot}/{col}':raw for slot,col,_,_,raw,_ in before}
    expected_credit_changes=sum(encode(row['fr'],True,french_font.CODES)[0]!=source_credits[row['id']]
                                for row in manifest['edits'] if row['id'].startswith(CREDITS+'/'))
    assert sum(a[4]!=z[4] for a,z in zip(before,after))==expected_credit_changes
    with tempfile.TemporaryDirectory() as tmp:
        out=Path(tmp)/'roundtrip.nds';build(jp,compiled,out);assert out.read_bytes()==target.data
        for mutation in ('duplicate','missing','source'):
            invalid=copy.deepcopy(catalog)
            if mutation=='duplicate':invalid['entrees'].append(invalid['entrees'][0])
            elif mutation=='missing':invalid['entrees'].pop()
            else:invalid['entrees'][0]['source_sha256']='0'*64
            try:compile_catalog(jp,invalid)
            except ValueError:pass
            else:raise AssertionError('Catalogue invalide accepté')
        invalid=copy.deepcopy(manifest)
        row=next(r for r in invalid['edits'] if r['id'].startswith(CREDITS));row['fr']='<FF17>'+('A'*128)
        rejected=Path(tmp)/'reject.nds'
        try:build(jp,invalid,rejected)
        except ValueError as exc:assert '255 octets' in str(exc) and not rejected.exists()
        else:raise AssertionError('Débordement de crédit accepté')
    print(f'OK Alpha {version}: 7642 sources, catalogue -> manifeste -> ROM identiques, crédits et rejets')

if __name__=='__main__':
    check(*sys.argv[1:4],version=int(sys.argv[4]) if len(sys.argv)>4 else 30)
