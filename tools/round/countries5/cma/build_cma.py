# Thin-countries round five (14 Dec 2026): Africa and the Middle East from the Cleveland Museum of Art's open-access records.
# Inputs beside this file: sel.json (the API records looked at), full.json (each chosen record in full), ann.txt, img/
import json,re,sys,os,html,urllib.request
from PIL import Image
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
sel=json.load(open('sel.json'))
A=[l.split('|') for l in open('ann.txt',encoding='utf8').read().split('\n') if l.strip()]
F=json.load(open('full.json'))
def MR(r):
    return 'Near East & South Asia' if re.search('Palestine|Jericho|Israel|Lebanon|Yemen|Saudi|Turkey|Iran|Iraq|Syria|Azerbaijan',r) else 'Africa, Oceania & Indigenous Americas'
SUBJ={'MG':'Mirrors & Gardens','GD':'Gods & Cosmos','DB':'Demons & Beasts','SS':'Sea & Storms','SD':'Skulls & Death','RW':'Rebellion & War','BD':'Blades & Duels'}
MM={'Arms and Armor':('Sculpture & Metalwork','3D Totem & Silhouette'),'Jewelry':('Sculpture & Metalwork','3D Totem & Silhouette'),'Photograph':('Photograph & Film','Full-Bleed Color'),'Manuscript':('Scroll & Paper','Full-Bleed Color'),'Painting':('Painting','Full-Bleed Color'),'Calligraphy':('Scroll & Paper','Full-Bleed Color'),'Textile':('Diagram, Cyanotype & Textile','Full-Bleed Color'),'Garment':('Diagram, Cyanotype & Textile','Full-Bleed Color'),'Sculpture':('Sculpture & Metalwork','3D Totem & Silhouette'),'Metalwork':('Sculpture & Metalwork','3D Totem & Silhouette')}
clean=lambda t: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t or ''))).strip()
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<1920 else '1920–Now'
def region(c):
    c=c or ''
    for k,v in [('Joseon','Korea (Joseon dynasty)'),('Goryeo','Korea (Goryeo dynasty)'),('Unified Silla','Korea (Unified Silla)'),('Three Kingdoms','Korea (Three Kingdoms)')]:
        if k in c: return v
    return 'Korea'
have={(w.get('sourceUrl') or '') for w in d}
nid=max(int(w['id'].split('-')[1]) for w in d if w['id'].startswith('VAULT'))+1
nk=lambda t,a_: re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a_.lower())
KEYS={nk(w['title'],w.get('artist') or '') for w in d}
from collections import Counter
BT=Counter(nk(F[str(int(l[0]))]['title'],'Maker unknown') for l in A)
out=[];notes={};os.makedirs('w/src',exist_ok=True);os.makedirs('w/notes',exist_ok=True)
for l in A:
    i,sj,emo,score,reg,see,tags,note,fr=l; o=F[str(int(i))]; acc=o['accession_number']
    url=f'https://clevelandart.org/art/{acc}'
    assert url not in have,acc
    cr=[re.sub(r'\s*\((?:Korean|Japanese|Chinese)[^)]*\)\s*$','',c['description']).strip() for c in o.get('creators',[])]
    cr=[re.sub(r'\s*\([^)]*\)$','',c) for c in cr]
    artist=' and '.join(cr) if cr else 'Maker unknown'
    e,la=o.get('creation_date_earliest'),o.get('creation_date_latest'); y=int(round(((e or la)+(la or e))/2))
    mm,gf=MM.get(o['type'],('Craft & Object','3D Totem & Silhouette'))
    im=Image.open(f'img/{int(i):03d}.jpg'); vid=f'VAULT-{nid}'; nid+=1
    cul=(o.get('culture') or [''])[0]
    prov='; '.join(clean(p.get('description','')) for p in (o.get('provenance') or []) if p.get('description'))
    dim=clean(o.get('measurements') or '')
    w={'id':vid,'itemType':'art','title':o['title'],'artist':artist,'dateLabel':o['creation_date'],'yearNum':y,'eraBucket':era(y),'graphicForm':gf,'craftSpec':'','region':reg,
       'medium':o.get('technique') or '','subjectShort':SUBJ[sj],'emotionShort':emo,'macroRegion':MR(reg),'macroMedium':mm,
       'imageUrl':o['images']['web']['url'],'highResUrl':(o['images'].get('print') or o['images'].get('full') or o['images']['web'])['url'],'sourceUrl':url,'museum':'Cleveland Museum of Art',
       'iconicScore':int(score),'searchTags':f"{tags}, {artist.lower() if cr else ''} {o['title'].lower()} cleveland".replace('  ',' '),'isSeed':True,'audit':'verified','grow':'countries5',
       'rights':'Public domain. Free to use.','rightsTier':'free','seeText':see,'labelOnly':True,'ar':round(im.width/im.height,3)}
    if dim: w['dimensions']=dim
    w['auditNote']=(f"Thin-countries round five, 14 Dec 2026: chosen by eye from the Cleveland Museum of Art's open-access records for countries the site holds little from. Title, maker, date, medium and size from the museum's record ({acc}, CC0). Culture as the record gives it: {cul}. Holder's type: {o['type']}."
        +(f" Holder's provenance: {prov[:400]}." if prov else '')+(f" The year used for the timeline ({y}) is a rough placing within that date." if (e!=la or not str(y) in o['creation_date']) else '')+" Image looked at in the holder's own file.")
    k0=nk(w['title'],artist)
    if artist=='Maker unknown' and (k0 in KEYS or BT[k0]>1):
        w['titleOriginal']=w['title']; w['title']=f"{o['title']}, {o['creation_date'].split(' (')[0]}"
        if nk(w['title'],artist) in KEYS:
            m=re.search(r'([0-9.]+) (?:x [0-9. x]+)?cm',dim); w['title']+=f", {m.group(1)} cm"
        w['auditNote']+=" The holder's title is \""+o['title']+"\"; the date was added after a comma so the site does not fold it into another work of the same name."
    assert nk(w['title'],artist) not in KEYS,(i,w['title']); KEYS.add(nk(w['title'],artist))
    out.append(w)
    src=clean(o.get('description'))+'\n\n'+clean(o.get('did_you_know'))+'\n\n'+clean(o.get('tombstone'))+'\n\n'+o['title']+'. '+'; '.join(o.get('culture') or [])+'. '+(o.get('technique') or '')+'. '+clean(o.get('measurements') or '')
    open(f'w/src/{vid}.txt','w',encoding='utf8').write(src)
    t=re.sub(r'\s+',' ',src); ev=[]
    for x in fr.split(';;'):
        x=re.sub(r'\s+',' ',x).strip(); p=t.find(x)
        if p<0: print('MISSING',i,acc,x); continue
        m=re.match(r'.*?[.!?](?=\s|$)',t[p+len(x)-1:]); ev.append(t[p:p+len(x)-1+(m.end() if m else 0)][:400])
    if len(note.split())>70: print('LONG',i,len(note.split()))
    for sn in re.split(r'(?<=[.!?])\s',note):
        if len(sn.split())>27: print('SENT',i,len(sn.split()),sn[:50])
    notes[vid]={'note':note.strip(),'ev':ev,'src':url}
    if APPLY:
        t5=im.convert('RGB'); t5.thumbnail((500,500)); t5.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
json.dump(notes,open('w/notes/c.json','w'),ensure_ascii=False,indent=1)
json.dump([(w['id'],w['title'],w['auditNote'][-60:],w['artist'],w['dateLabel'],w['yearNum'],w['region'],w['macroMedium']) for w in out],open('dry.json','w'),ensure_ascii=False,indent=0)
print(len(out),out[0]['id'],out[-1]['id'])
if APPLY:
    d+=out; open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:]); print('written')
