"""Export all indexed text families together and compile reviewed French rows."""
import argparse, json, unicodedata, re
from collections import Counter
from pathlib import Path
import bahamut as b
from build_localization import edit_index
from event_text import inventory as events, decode_field
from resource_audit import inventory as resources, CREDITS, validate_credit_reviews
from event_script import cross_reference

def export(jp, en, manifest):
    if b.sha(jp.data)!=b.JP or b.sha(en.data)!=b.EN: raise ValueError('Bases JP/EN non identifiées')
    translated={r['id']:r for r in manifest['edits']}
    reviewed=validate_credit_reviews(jp,manifest)
    rows=list(b.catalog(jp,en)); event_rows,_,_=events(jp,en); credits,_=resources(jp,en)
    rows+=event_rows+credits
    source=edit_index(jp); refs,_=cross_reference(jp)
    links={field['id']:dict(banque=ref['cle'],message=ref['message'],groupe=ref['groupe'],commande=ref['commande_ordinal']) for ref in refs for field in ref['champs']}
    for row in rows:
        identifier=row['id'];path,address,raw=source[identifier]
        row['jp']=decode_field(raw)
        if path.endswith('.dtx'):
            ref=b.Dtx(en.file(path));row['en']=decode_field(ref.raw(address))
        row['famille']='credit' if path==CREDITS else 'evenement' if path==b.EVENT else 'dtx'
        row['reinsertable']=True;row['fr']=translated.get(identifier,{}).get('fr')
        row['validation']='non observé sur ce build'
        row['statut']='traduit' if row['fr'] is not None else 'à traduire' if decode_field(raw).strip() else 'vide_ou_espace'
        if row['fr'] is None and row['statut'] != 'vide_ou_espace':
            visible=re.sub(r'<[0-9A-F]{2,4}>','',row['jp']).strip()
            if not visible:row['statut']='controle_seul_conserve'
            elif path=='data/text/txt_input.dtx':row['statut']='clavier_japonais_conserve'
            elif path==CREDITS:row['statut']='credit_non_traduit_a_revoir'
        if identifier in reviewed:
            row['relecture_credit']=reviewed[identifier]['decision']
            row['validation']='crédit relu depuis la source ; affichage non vérifié'
            if reviewed[identifier]['decision']=='conserver_source':row['statut']='credit_revu_conserve'
        row['reference_script']=links.get(identifier)
        row['limite_octets']=255 if path==CREDITS else None
        for key in ('limite_px','limite_lignes','nftr'):
            row[key]=translated.get(identifier,{}).get(key)
        row['source_sha256']=b.sha(raw)
        row['groupe_doublon']=b.sha(raw)
    assert len(rows)==len(source)==len({r['id'] for r in rows})
    result=dict(schema=1,base_jp=b.JP,base_en=b.EN,font='fr-complete',couverture_complete=False,entrees=rows)
    if reviewed:result['credits_revus']=manifest['credits_revus']
    return result

def compile_catalog(jp, catalog):
    if catalog.get('schema')!=1 or catalog.get('base_jp')!=b.JP: raise ValueError('Catalogue ou base invalide')
    source=edit_index(jp);seen=set();edits=[]
    for row in catalog['entrees']:
        identifier=row['id']
        if identifier in seen or identifier not in source: raise ValueError('Identifiant inconnu ou répété')
        seen.add(identifier)
        raw=source[identifier][2]
        if row['brut_hex']!=raw.hex() or row['source_sha256']!=b.sha(raw): raise ValueError('Source divergente')
        if row.get('fr') is None: continue
        if not isinstance(row['fr'],str): raise ValueError('FR doit être du texte')
        edit=dict(id=identifier,fr=row['fr'],brut_hex=raw.hex())
        for key in ('limite_px','limite_lignes','nftr'):
            if row.get(key) is not None:edit[key]=row[key]
        edits.append(edit)
    if seen!=source.keys():raise ValueError('Catalogue incomplet ou entrées supprimées')
    result=dict(schema=1,font='fr-complete',edits=edits)
    if 'credits_revus' in catalog:
        result['credits_revus']=catalog['credits_revus']
        validate_credit_reviews(jp,result)
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='action',required=True)
    a=sub.add_parser('export')
    for name in ('jp','en','manifest','output'):a.add_argument(name,type=Path)
    a=sub.add_parser('compile')
    for name in ('jp','catalog','output'):a.add_argument(name,type=Path)
    args=p.parse_args();jp=b.Rom(args.jp)
    if b.sha(jp.data)!=b.JP:p.error('Base JP incorrecte')
    if args.action=='export':result=export(jp,b.Rom(args.en),json.loads(args.manifest.read_text(encoding='utf-8-sig')))
    else:result=compile_catalog(jp,json.loads(args.catalog.read_text(encoding='utf-8-sig')))
    with args.output.open('x',encoding='utf-8') as f:json.dump(result,f,ensure_ascii=False,indent=2)
    print(len(result.get('entrees',result.get('edits',[]))),'entrées')

if __name__=='__main__':main()
