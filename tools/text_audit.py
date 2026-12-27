"""Bounded read-only audit of raw resources, DPK/NARC/LZ10 and executable overlays."""
import argparse,json,re,struct
from collections import Counter
from pathlib import Path
import bahamut as b
from resource_audit import lz10
JAP=re.compile('[ぁ-ゖァ-ヺ一-龯]')
ASCII=re.compile(rb'[ -~]{5,}')

def scan(data):
    rows=[]
    for match in ASCII.finditer(data):
        raw=match.group();text=raw.decode('ascii')
        if sum(c.isalpha() for c in text)>=4:
            rows.append(dict(offset=match.start(),encodage='ascii',octets=len(raw),sha256=b.sha(raw),statut='candidat_non_confirme',texte=text))
    # Null-delimited CP932 runs; binary bytes may still yield false positives.
    pos=0
    for raw in data.split(bytes(1)):
        if 4<=len(raw)<=512:
            try:text=raw.decode('cp932')
            except UnicodeDecodeError:text=''
            if len(JAP.findall(text))>=2 and all(c.isprintable() or c in '\r\n\t' for c in text):
                rows.append(dict(offset=pos,encodage='cp932',octets=len(raw),sha256=b.sha(raw),statut='candidat_non_confirme',texte=text))
        pos+=len(raw)+1
    return rows

def narc(data):
    if data[:4]!=b'NARC':raise ValueError('Pas NARC')
    size=b.u32(data,8);header,count=struct.unpack_from('<HH',data,12)
    if not 16<=header<=size<=len(data):raise ValueError('Bornes NARC')
    blocks={};pos=header
    for _ in range(count):
        length=b.u32(data,pos+4)
        if length<8 or pos+length>size:raise ValueError('Bloc NARC')
        blocks[data[pos:pos+4]]=data[pos:pos+length];pos+=length
    fat=blocks[b'BTAF'];images=blocks[b'GMIF'][8:];n=struct.unpack_from('<H',fat,8)[0]
    for i in range(n):
        start,end=struct.unpack_from('<II',fat,12+8*i)
        if not 0<=start<=end<=len(images):raise ValueError('Membre NARC')
        yield str(i),images[start:end]

def audit(rom):
    inventory=[];candidates=[];budget=[0]
    def visit(name,data,depth=0,compressed=False):
        if depth>5 or budget[0]+len(data)>256*1024*1024:
            inventory.append(dict(id=name,statut='limite_audit',taille=len(data)));return
        budget[0]+=len(data)
        row=dict(id=name,taille=len(data),sha256=b.sha(data),profondeur=depth,conteneur=None)
        inventory.append(row)
        if name.endswith('.dtx') or name.endswith('/event_txt.dpk') or name.endswith('/credit.bst'):
            row['statut']='texte_indexe_catalogue';return
        if name.endswith('/font.dpk') or name.endswith('.sdat'):
            row['statut']='police_ou_son_non_scannes';return
        children=[]
        try:
            if name.endswith('.dpk'):
                row['conteneur']='DPK';children=[(f'{key:08x}',raw) for key,_,raw in b.dpk(data)]
            elif data[:4]==b'NARC':row['conteneur']='NARC';children=list(narc(data))
            elif data[:1]==bytes((0x10,)):
                raw,used=lz10(data);row['conteneur']='LZ10';children=[('decompresse',raw)]
        except (ValueError,KeyError,struct.error) as exc:row['erreur']=str(exc)
        if children:
            row['statut']='conteneur_parcouru'
            for key,raw in children:visit(name+'/'+key,raw,depth+1)
        else:
            row['statut']='scanne_heuristique';found=scan(data);row['candidats']=len(found)
            candidates.extend(dict(ressource=name,**item) for item in found)
    for item in rom.map():visit(item['path'],rom.data[item['start']:item['end']])
    inv=rom.inventory()
    for label in ('ARM9','ARM7'):
        part=inv['sections'][label];visit(label,rom.data[part['start']:part['start']+part['size']])
    overlay=[]
    try:
        from ndspy.codeCompression import decompress
        for item in inv['sections']['OV9']['entries']:
            fid=item['file_id'];start,end=rom.ranges[fid];raw=rom.data[start:end]
            decoded=decompress(raw) if item['flags']>>24&1 else raw
            overlay.append(dict(id=item['overlay_id'],fichier=fid,taille_compressee=len(raw),taille_decompressee=len(decoded),taille_ram=item['ram_size'],taille_conforme=len(decoded)==item['ram_size']))
            visit(f'OV9-decompresse/{fid}',decoded)
    except ImportError:overlay.append(dict(statut='ndspy_manquant_overlays_non_decompresses'))
    banner=rom.file('etc/sumicon.bnr')
    for language,offset in enumerate(range(0x240,len(banner),0x100)):
        text=banner[offset:offset+0x100].decode('utf-16le').split(chr(0))[0]
        candidates.append(dict(ressource='etc/sumicon.bnr',offset=offset,encodage='utf16le',statut='titre_banniere_identifie',texte=text,langue=language))
    return dict(schema=1,base_jp=b.sha(rom.data),couverture_complete=False,ressources=inventory,candidats=candidates,overlays=overlay,limites=['Heuristiques sans OCR : faux positifs et faux négatifs possibles','CP932 uniquement entre NUL, chaînes sans terminaison et UTF16 hors bannière non couvertes','Images parcourues comme octets, aucun texte dessiné reconnu','Conteneurs opaques et profondeur limitée restent à analyser'])

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('jp',type=Path);p.add_argument('output',type=Path);a=p.parse_args();rom=b.Rom(a.jp)
    if b.sha(rom.data)!=b.JP:p.error('Base JP incorrecte')
    result=audit(rom)
    with a.output.open('x',encoding='utf-8') as f:json.dump(result,f,ensure_ascii=False,indent=2)
    print(len(result['ressources']),'ressources',len(result['candidats']),'candidats',result['overlays'])
