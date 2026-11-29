import json,re,sys,os,urllib.request
sys.path.insert(0,'/home/claude/r60'); from ann import *
from PIL import Image
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
pool=json.load(open('pool.json')); keep=json.load(open('keep.json'))
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
NAME={'Ivan Aivazovski':'Ivan Aivazovsky'}
SUP=['canvas','paper','cardboard','wood','panel']
def medium(o):
    m=[(x.get('en') or '').strip() for x in o.get('materials') or []]; m=[x for x in m if x]
    sup=[x for x in m if x in SUP]; med=[x for x in m if x not in SUP]
    if med and sup: return (' and '.join([', '.join(med[:-1]),med[-1]]) if len(med)>1 else med[0]).capitalize()+' on '+sup[0]
    if med: return ', '.join(med).capitalize()
    return ''
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]
B='https://kokoelma.kansallisgalleria.fi'
for k in sorted(A):
    K=keep[k]; o=pool[K]['o']; m=pool[K]['m']; subj,mood,see,tags=A[k]; p=o['people'][0]
    artist=f"{p['firstName']} {p['familyName']}".strip(); artist=NAME.get(artist,artist)
    tt=o.get('title') or {}; t=(tt.get('en') or '').strip(); fi=(tt.get('fi') or '').strip()
    noen=not t
    if noen: t=fi
    t=re.sub(r'\s+;\s+.*$','',t)
    y0=o.get('yearFrom'); y1=o.get('yearTo'); assert y0,(k,t)
    dl=f'{y0}–{y1}' if y1 and y1!=y0 else str(y0); yr=y0
    if key(t,artist) in have: t=f'{t}, {y0}'
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    med=medium(o); ms=(o.get('dimensions') or [{}])[0].get('measurements') or []
    org=o.get('responsibleOrganisation') or ''
    mus='Sinebrychoff Art Museum, Helsinki' if 'Sinebrychoff' in org else 'Ateneum Art Museum, Helsinki' if 'Ateneum' in org else 'Finnish National Gallery, Helsinki'
    url=f'https://www.kansallisgalleria.fi/en/object/{K}'; W,H=m['width'],m['height']
    paper=any(x in med for x in ('paper','cardboard')) and 'Oil' not in med
    kind='Scroll & Paper' if paper else 'Painting'
    n+=1; vid=f'VAULT-{n}'; reg=REG.get(k,'Finland')
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':yr,'eraBucket':era(yr),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':'Europe','macroMedium':kind,
      'sourceUrl':url,'museum':mus,'note':'','noteSource':url,'noteRev':4,'iconicScore':SCORE.get(k,225),'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"]','',t).lower()+' finnish national gallery ateneum finland nordic')[:400],'isSeed':True,'audit':'verified','grow':'fng',
      'rights':'CC0 (Finnish National Gallery). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'ar':round(W/H,3),
      'imageUrl':B+m['jpg']['1000'],'highResUrl':B+m['jpg']['4000' if max(W,H)>2400 else '2000']}
    if not med: rec['mediumBlank']=True
    if len(ms)>=2: rec['dimensions']=f'{ms[0]:g} × {ms[1]:g} cm'
    note=f"Finnish National Gallery round, 29 Nov 2026. Title, maker, date, materials and size from the gallery's open data package ({o.get('inventoryNumber')}); the image is marked CC0 in the data and Copyright Free on the object page. Holder's titles: {fi} / {tt.get('en') or '(no English title)'}."
    if noen: note+=" The holder gives no English title, so the Finnish one is shown."
    if med: note+=" The medium line is put together from the holder's list of materials."
    if (p.get('deathYear') or 0)>1930: note+=f" The maker died in {p['deathYear']}; the free tier rests on the holder's CC0 mark alone. Take down at once if a rights holder asks."
    rec['auditNote']=note+" Image looked at on a contact sheet."
    d.append(rec); added.append((vid,k,t[:46],artist[:24],dl,med[:34],rec.get('dimensions'),mus[:8],W,H)); desc.append({'id':vid,'d':see})
    if APPLY:
        im=Image.open(f'l/{K}.jpg').convert('RGB'); im.thumbnail((500,500)); im.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    open('/home/claude/vis/desc/fng.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
