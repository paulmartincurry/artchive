# Thin-countries round five (14 Dec 2026): Africa and the Middle East, objects from the Metropolitan Museum of Art's Open Access records for countries the site holds little from.
# Inputs beside this file: obj.json (API records), order.json (sheet order), ann.txt (index into order.json), img/<objectID>.jpg
import json,re,sys,os
from collections import Counter
from PIL import Image
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
O=json.load(open('obj.json')); order=json.load(open('order.json'))
A=[l.split('|') for l in open('ann.txt',encoding='utf8').read().split('\n') if l.strip()]
SUBJ={'MG':'Mirrors & Gardens','GD':'Gods & Cosmos','DB':'Demons & Beasts','SS':'Sea & Storms','SD':'Skulls & Death','RW':'Rebellion & War','BD':'Blades & Duels'}
SC=('Sculpture & Metalwork','3D Totem & Silhouette'); CR=('Craft & Object','3D Totem & Silhouette'); TX=('Diagram, Cyanotype & Textile','Full-Bleed Color')
PEOPLE={'"Master of Ogol"':'Master of Ogol',"Muhammad bin Ahmad bin 'Abd Al-Rahman Al-Riyahi":"Muhammad bin Ahmad bin 'Abd Al-Rahman Al-Riyahi"}
def MM(o):
    dp,c,n=o['department'],o.get('classification') or '',o.get('objectName') or ''
    if n=='Painting': return ('Painting','Full-Bleed Color')
    if c=='Codices': return ('Scroll & Paper','Full-Bleed Color')
    if 'Tiles' in c or c in('Ivories and Bone','Glass','Ceramics') : return CR
    if n=="Doll's Dress": return TX
    if c=='Paintings': return ('Scroll & Paper','Full-Bleed Color')
    if n=='Doily' or 'Costume' in c or 'Textile' in c: return TX
    if dp=='Arms and Armor': return SC if re.search('Sword|Helmet',c) else CR
    if dp=='Musical Instruments' or c in('Furniture','Ivories','Lacquer','Ceramics') or 'Containers' in c or 'Vessels' in c: return CR
    return SC
def MR(r,y):
    return 'Near East & South Asia' if re.search('Palestine|Israel|Lebanon|Yemen|Saudi|Turkey|Iran|Iraq|Syria|Azerbaijan',r) else 'Africa, Oceania & Indigenous Americas'
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<1920 else '1920–Now'
YFIX={451068:1900}
DLFIX={451068:'19th–20th century'}
have={(w.get('sourceUrl') or '') for w in d}
nid=max(int(w['id'].split('-')[1]) for w in d if w['id'].startswith('VAULT'))+1
nk=lambda t,a_: re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a_.lower())
KEYS={nk(w['title'],w.get('artist') or '') for w in d}
art=lambda o: PEOPLE.get(o.get('artistDisplayName') or '','Maker unknown')
BT=Counter(nk(O[str(order[int(l[0])])]['title'],art(O[str(order[int(l[0])])])) for l in A)
out=[];notes={};os.makedirs('w/src',exist_ok=True);os.makedirs('w/notes',exist_ok=True)
for l in A:
    i,sj,emo,score,reg,see,tags,note,fr=l; oid=order[int(i)]; o=O[str(oid)]
    url=f'https://www.metmuseum.org/art/collection/search/{oid}'
    assert url not in have,oid
    assert o['isPublicDomain'],oid
    artist=art(o); e,la=o.get('objectBeginDate'),o.get('objectEndDate'); y=int(round((e+la)/2))
    y=YFIX.get(oid,y)
    mm,gf=MM(o); im=Image.open(f'img/{oid}.jpg'); vid=f'VAULT-{nid}'; nid+=1
    title=re.sub(r'\s+',' ',o['title']).strip(); dl=DLFIX.get(oid,re.sub(r'\s+',' ',o['objectDate']).strip()); dim=re.sub(r'\s+',' ',o.get('dimensions') or '').strip()
    w={'id':vid,'itemType':'art','title':title,'artist':artist,'dateLabel':dl,'yearNum':y,'eraBucket':era(y),'graphicForm':gf,'craftSpec':'','region':reg,
       'medium':o.get('medium') or '','subjectShort':SUBJ[sj],'emotionShort':emo,'macroRegion':MR(reg,y),'macroMedium':mm,
       'imageUrl':o['primaryImageSmall'],'highResUrl':o['primaryImage'],'sourceUrl':url,'museum':'The Metropolitan Museum of Art, New York',
       'iconicScore':int(score),'searchTags':f"{tags}, {artist.lower() if artist!='Maker unknown' else ''} {title.lower()} metropolitan museum".replace('  ',' '),'isSeed':True,'audit':'verified','grow':'countries5',
       'rights':'Public domain (The Metropolitan Museum of Art, Open Access, CC0). Free to use.','rightsTier':'free','seeText':see,'labelOnly':True,'ar':round(im.width/im.height,3)}
    if dim: w['dimensions']=dim
    extra=[x for x in [('Culture: '+o['culture']) if o.get('culture') else '',('Period: '+o['period']) if o.get('period') else '',("Maker line in the record: "+o['artistDisplayName']) if o.get('artistDisplayName') and artist=='Maker unknown' else '',("The record spells the maker "+o['artistDisplayName']) if artist!='Maker unknown' and artist!=o.get('artistDisplayName') else ''] if x]
    w['auditNote']=(f"Thin-countries round five, 14 Dec 2026: chosen by eye from the Metropolitan Museum of Art's Open Access records for countries the site holds little from. Title, date, medium and size from the museum's record ({o['accessionNumber']}, marked public domain, CC0). "+'. '.join(extra)+('. ' if extra else '')+f"Credit line: {o.get('creditLine') or ''}."
        +(f" The year used for the timeline ({y}) is a rough placing within that date." if (e!=la or str(y) not in dl) else '')+" Image looked at in the holder's own file.")
    k0=nk(title,artist)
    if artist=='Maker unknown' and (k0 in KEYS or BT[k0]>1):
        w['titleOriginal']=title; w['title']=f"{title}, {dl}"
        if nk(w['title'],artist) in KEYS:
            m=re.search(r'\(([0-9.]+) (?:[x×] [0-9. x×]+)?cm\)',dim); w['title']+=f", {m.group(1)} cm"
        w['auditNote']+=" The holder's title is \""+title+"\"; the date was added after a comma so the site does not fold it into another work of the same name."
    assert nk(w['title'],artist) not in KEYS,(i,w['title']); KEYS.add(nk(w['title'],artist))
    out.append(w)
    src='. '.join(str(x) for x in [title,dl,o.get('culture'),o.get('period'),o.get('dynasty'),o.get('medium'),dim,o.get('creditLine'),o.get('artistDisplayName'),o.get('artistDisplayBio'),o.get('country'),o.get('region'),o.get('subregion'),o.get('locale'),o.get('objectName'),o.get('classification')] if x)
    open(f'w/src/{vid}.txt','w',encoding='utf8').write(src)
    t=re.sub(r'\s+',' ',src); ev=[]
    TOK={'@c':o.get('culture'),'@m':o.get('medium'),'@d':dl,'@t':title,'@k':o.get('country'),'@a':o.get('artistDisplayName')}
    for x in fr.split(';;'):
        x=x.strip(); x=TOK.get(x,x) or 'NOTOKEN'; x=re.sub(r'\s+',' ',x).strip()
        if x not in t: print('MISSING',i,oid,'|',x,'||',t[:300]); continue
        ev.append(x)
    if len(note.split())>70: print('LONG',i,len(note.split()))
    for sn in re.split(r'(?<=[.!?])\s',note):
        if len(sn.split())>27: print('SENT',i,len(sn.split()),sn[:50])
    notes[vid]={'note':note.strip(),'ev':ev,'src':url}
    if APPLY:
        t5=im.convert('RGB'); t5.thumbnail((500,500)); t5.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
json.dump(notes,open('w/notes/m.json','w'),ensure_ascii=False,indent=1)
json.dump([(w['id'],w['title'],w['artist'],w['dateLabel'],w['yearNum'],w['region'],w['macroRegion'],w['macroMedium']) for w in out],open('dry.json','w'),ensure_ascii=False,indent=0)
print(len(out),out[0]['id'],out[-1]['id'])
if APPLY:
    d+=out; open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:]); print('written')
