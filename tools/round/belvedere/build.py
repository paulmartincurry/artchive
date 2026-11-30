import json,re,sys,os
from PIL import Image
os.chdir('/home/claude/r73'); exec(open('ann.py').read()); sys.path.insert(0,'.'); from parse import rec
APPLY='--apply' in sys.argv
ids=json.load(open('picks1.json')); POOL={p['id']:p for p in json.load(open('pool.json'))}
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
NAMES={'Lucas Cranach d. Ä.':'Lucas Cranach the Elder','Pierre Auguste Renoir':'Auguste Renoir','Jacques Louis David':'Jacques-Louis David','Jean-Baptiste Camille Corot':'Jean-Baptiste-Camille Corot',
 'Boris Michajlovič Kustodiev':'Boris Kustodiev','Károly Markó d. Ä.':'Károly Markó the Elder','François Pascal Simon Gérard':'François Gérard','Octave Nicolas François Tassaert':'Octave Tassaert','Martin van Meytens d. J.':'Martin van Meytens the Younger'}
REG={'Gogh':'Netherlands','Monet':'France','Renoir':'France','Cézanne':'France','Corot':'France','Courbet':'France','Daumier':'France','David':'France','Gérard':'France','Tassaert':'France','Munch':'Norway','Hodler':'Switzerland','Böcklin':'Switzerland','Segantini':'Italy','Kustodiev':'Russia','Hamdi':'Ottoman Empire','Cranach':'Germany','Kirchner':'Germany','Slevogt':'Germany','Hettner':'Germany','Busch':'Germany','Jawlensky':'Germany','Kauffmann':'Austria','Cavalucci':'Italy','Kars':'France','Canella':'Italy (Venice)','Andrea':'Italy (Venice)','Markó':'Italy','Fiedler':'Egypt','Lebiedzki':'North Africa'}
DEATH={'Klimt':1918,'Schiele':1918,'Gerstl':1908,'Jawlensky':1941,'Kirchner':1938,'Kolig':1950,'Faistauer':1930,'Kars':1945,'Hettner':1931,'Ludwig Ferdinand Graf':1932,'Harlfinger':1954,'Zimpel':1925,'Kustodiev':1927,'Zoff':1927,'Engelhart':1941,'Slevogt':1932,'Moll':1945,'Planckh':1941,'Wiegele':1944,'Thöny':1949,'Gamerith':1949,'Egger':1934,'Quincy Adams':1933,'Munch':1944,'Hodler':1918,'Moser':1918,'Kurzweil':1916,'Hamdi':1910,'Matsch':1942,'Otto Friedrich':1943,'Zerlacher':1923}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
for k in sorted(A):
    i=ids[k]; r=rec(i); subj,mood,see,tags,score=A[k]
    raw=r['creator']; artist=NAMES.get(raw,raw)
    if raw.startswith('Unbekannt'): artist='Maker unknown'
    t=r['title'].strip(); dl0=r['date'].strip()
    dl=re.sub(r'(\d{4})\s*[/–-]\s*(\d{4})',r'\1–\2',dl0);  dl=re.sub(r'(\d{4})/(\d{2})\b',r'\1–\2',dl); dl=re.sub(r'^um ','c. ',dl); dl=re.sub(r'^nach ','after ',dl); dl=re.sub(r'^vor ','before ',dl); dl=dl.replace('um ','c. ')
    dl=dl.replace(' (?)','')
    if dl=='vor dem Sommer 1907': dl='before summer 1907'
    if dl=='wohl 1575–1580': dl='probably 1575–1580'
    ys=[int(y) for y in re.findall(r'1\d{3}',dl)]; assert ys and max(ys)<=1930,(i,dl0); y0=(ys[0]+ys[-1])//2
    if key(t,artist) in have: t=f"{t}, {dl}"
    if key(t,artist) in have: t=f"{t} ({i})"
    assert key(t,artist) not in have,(i,t); have.add(key(t,artist))
    img=f'https://sammlung.belvedere.at/internal/media/dispatcher/{i}/full'
    src=POOL[i]['src']; inv=(r['inv'] or [''])[0]
    reg=next((v for kk,v in REG.items() if kk in raw),'Austria')
    W,H=Image.open(f'big/{i}.jpg').size
    n0+=1; vid=f'VAULT-{n0}'
    rec_={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':'','mediumBlank':True,
      'subjectShort':subj,'emotionShort':mood,'macroRegion':'Europe','macroMedium':'Painting','sourceUrl':src,'museum':'Belvedere, Vienna','note':'','noteSource':src,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' belvedere vienna').replace('maker unknown ','')[:400],'isSeed':True,'audit':'verified','grow':'belvedere',
      'rights':'Belvedere, Vienna: Open Content (CC0 on the museum\'s own page; CC BY-SA 4.0 as given on Europeana). Free to use with credit.','photoCredit':'Belvedere, Vienna (CC BY-SA 4.0)',
      'rightsTier':'free','labelOnly':True,'seeText':see,'imageUrl':img,'highResUrl':img,'ar':round(W/H,3)}
    if r['ext']: rec_['dimensions']=r['ext'].replace(' × ',' × ')
    note=(f"Belvedere round, 29 Nov 2026. Title, maker, date, medium and size from the Belvedere's own record as delivered to Europeana (record {POOL[i]['eid']}; Belvedere inventory {inv}). "
          f"The Belvedere's Open Content page says images of its works no longer in copyright are public domain under CC0; Europeana gives these records as CC BY-SA 4.0, so the credit is carried to be safe. "
          f"The record is in German, so the title is the holder's German and no medium is shown (the record gives: {r['medium']}). ")
    if dl!=dl0: note+=f"Holder's date line: {dl0}. "
    if len(ys)>1 or dl.startswith(('c.','before','after','probably')): note+=f"The year used for the timeline ({y0}) is a rough placing. "
    if raw!=artist: note+=f"Maker as the record gives it: {raw}. "
    dd=next((v for kk,v in DEATH.items() if kk in raw),None)
    if dd and dd>1930: note+=f"{artist} died in {dd}; the work is dated {dl} and the free tier rests on the Belvedere's open-content mark and the date. Take down at once if a rights holder asks. "
    if r['prov']: note+="Provenance in the record: "+' / '.join(r['prov'])[:300]+". "
    rec_['auditNote']=note+"Image looked at in the holder's own file (1,123 px; the larger download sits behind the Belvedere's form and was not used)."
    d.append(rec_); added.append((vid,t[:36],artist[:22],dl,dd)); desc.append({'id':vid,'d':see})
    if APPLY: v=Image.open(f'big/{i}.jpg').convert('RGB'); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added if x[4]]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/belv.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
