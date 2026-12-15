# Thin-countries lap two, round six (15 Dec 2026): thin countries from the Minneapolis Institute of Art's search API.
# Inputs beside this file: mia.json (the API records looked at), order.json (sheet index -> MIA id), ann.txt, ../m800/<id>.jpg
import json,re,sys,os,html
from PIL import Image
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
M={r['id']:r for r in json.load(open('../mia.json'))}; O=json.load(open('../morder.json'))
A=[l.split('|') for l in open('ann.txt',encoding='utf8').read().split('\n') if l.strip()]
SUBJ={'MG':'Mirrors & Gardens','GD':'Gods & Cosmos','DB':'Demons & Beasts','SS':'Sea & Storms','SD':'Skulls & Death','RW':'Rebellion & War','BD':'Blades & Duels'}
clean=lambda t: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t or ''))).strip()
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def MR(r):
    if re.search('Yemen|Azerbaijan|Bangladesh',r): return 'Near East & South Asia'
    if re.search('Laos|Thailand|Mongolia|Taiwan',r): return 'East & Inner Asia'
    if re.search('Bulgaria|Albania',r): return 'Europe'
    return 'Africa, Oceania & Indigenous Americas'
# a rough year for the timeline where the holder dates by century or not at all
YR={None:1925,'20th century':1925,'early 20th century':1910,'mid 20th century':1950,'19th century':1850,'19th-20th century':1900,'late 19th century':1885,'first quarter 20th century':1912,
 'second quarter 20th century':1937,'second quarter of 20th century':1937,'c. 1950':1950,'1940–50':1945,'1930s':1935,'before 1930s':1925,'1920s–30s':1930,'mid 19th century':1850,'18th century':1750,
 '17th century':1650,'15th century':1450,'11th century':1050,'12–13th century':1200,'8th century':750,'400 BCE':-400,'c. 1900':1900,'c. 1890':1890,'1870':1870,'c. 1910–1920':1915,'c. 1930':1930,
 'late 1800s':1885,'mid to late 19th century':1870,'first half of 20th century':1925,'early–mid 20th century':1925,'late 19th–early 20th century':1900}
def dlabel(dd):
    if not dd: return 'Undated'
    dd=dd.replace('19th-20th','19th–20th').replace('12–13th century','12th–13th century')
    return dd if dd.startswith('c.') or dd[0].isdigit() else dd[0].upper()+dd[1:]
def dims(v):
    t=v.get('dimension') or ''; m=re.search(r'\(([\d.]+ ?[×x] ?[\d.]+(?: ?[×x] ?[\d.]+)? ?cm)\)',t)
    return re.sub(r'\s*[×x]\s*',' × ',m.group(1)).replace('cm',' cm').replace('  ',' ') if m else None
def macro(v):
    cl=(v.get('classification') or '')+' '+(v.get('object_name') or '')
    if re.search('Textile|Clothing|Costume|Needlework',cl): return 'Diagram, Cyanotype & Textile','Full-Bleed Color'
    return 'Sculpture & Metalwork','3D Totem & Silhouette'
TITLE={106016:'Head covering, shell fringe',106015:'Head covering'}
have={(w.get('sourceUrl') or '').rstrip('/').split('/')[-1] for w in d if 'artsmia' in (w.get('sourceUrl') or '')}
nid=max(int(w['id'].split('-')[1]) for w in d if w['id'].startswith('VAULT'))+1
nk=lambda t,a_: re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a_.lower())
KEYS={nk(w['title'],w.get('artist') or '') for w in d}
out=[];notes={};desc=[];os.makedirs('w/src',exist_ok=True);os.makedirs('w/notes',exist_ok=True)
for l in A:
    i,sj,emo,score,reg,see,tags,note,fr=l; mid=int(O[int(i)]); v=M[mid]
    assert str(mid) not in have,mid; assert v['rights_type']=='Public Domain',mid
    dd=v.get('dated'); assert dd in YR,(i,dd); y=YR[dd]
    artist='The Family of Sy Vang' if mid==24051 else 'Maker unknown'
    t0=clean(v['title']); t=TITLE.get(mid,t0)
    cul=v.get('culture') or ''
    if nk(t,artist) in KEYS or sum(1 for x in A if clean(M[int(O[int(x[0])])]['title'])==t0)>1 and mid not in TITLE:
        place=re.sub(r'^probably |\s*\(\?\)','',cul) or reg.split(' (')[0]
        t=f"{t}, {place}"
        if nk(t,artist) in KEYS: t=f"{t}, {dlabel(dd).lower() if dd else v['accession_number']}"
        if nk(t,artist) in KEYS: t=f"{t0}, {place}, {v['accession_number']}"
    assert nk(t,artist) not in KEYS,(i,t); KEYS.add(nk(t,artist))
    mm,gf=macro(v); im=Image.open(f'../m800/{mid}.jpg'); vid=f'VAULT-{nid}'; nid+=1
    host=open(f'../m800/{mid}.jpg.host').read().strip()
    med=clean(v.get('medium')); med=med[0].upper()+med[1:] if med else ''
    url=f'https://collections.artsmia.org/art/{mid}'
    w={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dlabel(dd),'yearNum':y,'eraBucket':era(y),'graphicForm':gf,'craftSpec':'','region':reg,
       'medium':med,'subjectShort':SUBJ[sj],'emotionShort':emo,'macroRegion':MR(reg),'macroMedium':mm,
       'imageUrl':f'https://{host}.api.artsmia.org/800/{mid}.jpg','highResUrl':f'https://{host}.api.artsmia.org/full/{mid}.jpg','sourceUrl':url,'museum':'Minneapolis Institute of Art',
       'iconicScore':int(score),'searchTags':(f"{tags}, {t.lower()} minneapolis institute of art")[:400],'isSeed':True,'audit':'verified','grow':'countries6',
       'rights':'Public domain (Minneapolis Institute of Art). Free to use.','rightsTier':'free','seeText':see,'labelOnly':True,'ar':round(im.width/im.height,3)}
    dm=dims(v)
    if dm: w['dimensions']=dm
    if not med: w['mediumBlank']=True
    if t!=t0: w['titleOriginal']=t0
    w['auditNote']=(f"Thin-countries lap two, round six, 15 Dec 2026: chosen by eye from the Minneapolis Institute of Art's records for countries the site holds little or nothing from. Title, date, medium and size from the museum's own record ({v['accession_number']}; {v.get('creditline') or ''}); the museum marks the image Public Domain, and the free tier rests on that mark: take down at once if a rights holder asks. "
        f"Holder's maker line: {v.get('artist')}{' ('+v['life_date']+')' if v.get('life_date') else ''}. Holder's culture: {cul or 'none given'}. Holder's country: {v.get('country')}."
        +(" The holder gives no date; the year used for the timeline is a rough placing." if not dd else f" The year used for the timeline ({y}) is a rough placing within the holder's date." if str(abs(y)) not in dd else '')
        +(f" The holder's title is \"{t0}\"; a place, date or number was added after a comma so the site does not fold it into another work of the same name." if t!=t0 and mid not in TITLE else '')
        +(f" The holder's title is \"{t0}\" (its spelling); corrected here." if mid in TITLE else '')
        +" Image looked at on a contact sheet and again larger.")
    out.append(w); desc.append({'id':vid,'d':see})
    src=clean(v.get('text'))+'\n\n'+f"Title: {t0}. Date: {dd}. Medium: {clean(v.get('medium'))}. Culture: {cul}. Country: {v.get('country')}. Maker: {v.get('artist')} ({v.get('life_date')}). Size: {v.get('dimension')}."
    open(f'w/src/{vid}.txt','w',encoding='utf8').write(src)
    tt=re.sub(r'\s+',' ',src); ev=[]
    for x in fr.split(';;'):
        x=re.sub(r'\s+',' ',x).strip(); p=tt.find(x)
        if p<0: print('MISSING',i,mid,x); continue
        m=re.match(r'.*?[.!?](?=\s|$)',tt[p+len(x)-1:]); ev.append(tt[p:p+len(x)-1+(m.end() if m else 0)][:400])
    if len(note.split())>66: print('LONG',i,len(note.split()))
    for sn in re.split(r'(?<=[.!?])\s',note):
        if len(sn.split())>26: print('SENT',i,len(sn.split()),sn[:50])
    notes[vid]={'note':note.strip(),'ev':ev,'src':url}
    if APPLY:
        t5=im.convert('RGB'); t5.thumbnail((500,500)); t5.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
json.dump(notes,open('w/notes/m.json','w'),ensure_ascii=False,indent=1)
json.dump([(w['id'],w['title'],w['artist'],w['dateLabel'],w['yearNum'],w['region'],w['macroMedium'],w.get('dimensions')) for w in out],open('dry.json','w'),ensure_ascii=False,indent=0)
print(len(out),out[0]['id'],out[-1]['id'])
if APPLY:
    d+=out; open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    with open('/home/claude/vis/desc/countries6.jsonl','a') as f:
        for x in desc: f.write(json.dumps(x,ensure_ascii=False)+'\n')
    print('written')
