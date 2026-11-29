import json,re,sys,os,html
from PIL import Image
sys.path.insert(0,'/home/claude/r67'); from ann import *
APPLY='--apply' in sys.argv
os.chdir('/home/claude/r67')
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
R=json.load(open('rec.json')); PG=json.load(open('pages.json'))
IDS=[i for i in json.load(open('final.json')) if i not in ('1410406','1389326')]
B={'1545731':[0.095,0.065,0.905,0.945],'1539251':[0.035,0.068,0.955,0.826]}
MAP={'Francisco José de Goya y Lucientes':'Francisco de Goya','Pierre-Auguste Renoir':'Auguste Renoir','James Abbott McNeill Whistler':'James McNeill Whistler',
 'Matteo di Giovanni di Bartolo':'Matteo di Giovanni','Unknown':'Maker unknown'}
CUL=[('Diné','United States (Diné / Navajo)','Africa, Oceania & Indigenous Americas'),('Parsee','China (for the Parsi community)','East & Inner Asia'),
 ('Central Asian','Central Asia','East & Inner Asia'),('Indian','India','Near East & South Asia'),('Persian','Iran','Near East & South Asia'),('Iran','Iran','Near East & South Asia'),
 ('Turkish','Turkey (Ottoman Empire)','Near East & South Asia'),('Japan','Japan','East & Inner Asia'),('Chin','China','East & Inner Asia'),('Byzantine','Byzantine tradition','Europe'),
 ('American','United States','Americas'),('British','England','Europe'),('English','England','Europe'),('French','France','Europe'),('Italian','Italy','Europe'),('Dutch','Netherlands','Europe'),
 ('Flemish','Flanders','Europe'),('Spanish','Spain','Europe'),('German','Germany','Europe'),('Austrian','Austria','Europe'),('Belgian','Belgium','Europe'),('Netherlandish','Netherlands','Europe'),('Iráklion','Crete','Europe')]
RX={'1532221':('United States','Americas'),'1190686':('Crete (Venetian)','Europe'),'1328021':('India or Iran','Near East & South Asia'),'1538786':('Jerusalem','Near East & South Asia'),'1539276':('Morocco','Africa, Oceania & Indigenous Americas'),
 '1539226':('Italy (Venice)','Europe'),'1593811':('Italy (Florence)','Europe'),'1539281':('Switzerland','Europe'),'1538676':('England (London)','Europe'),'1263476':('Austria','Europe'),'1279341':('Germany','Europe'),'1522691':('Germany','Europe')}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
def latin(x): return not re.search(r'[֐-ࣿ　-鿿]',x)
have={key(w['title'],w['artist']) for w in d}
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]
os.makedirs('/home/claude/vis/img',exist_ok=True); os.makedirs('/home/claude/artchive/images/crops',exist_ok=True)
for k in IDS:
    subj,mood,see,tags,score=A[int(k)]
    r=R[k]; w=r['api']; tb=r['tomb']; assert r['pd'],k
    mk=[m for m in w['makers'] if (m.get('role') or '') not in ('textile manufacturer',)] or w['makers']
    assert not any(m.get('attribution_type') for m in w['makers']),k
    n0=re.sub(r'\s+',' ',''.join(ch for ch in mk[0]['name'] if latin(ch))).strip()
    artist=MAP.get(n0,n0)
    years=' '.join(m.get('years') or '' for m in mk); ys=[int(x) for x in re.findall(r'\b(1[0-9]{3})\b',years)]; dy=max(ys) if ys and artist!='Maker unknown' else 0
    t0=html.unescape(w['title']).strip(); t=t0
    t=re.sub(r'^Title in red:\s*','',t)
    t=re.sub(r'\s*\([^)]*[֐-ࣿ][^)]*\)','',t)        # transliteration + Persian script in brackets
    t=re.sub(r'[֐-ࣿ]+','',t)
    t=re.split(r';\s*(?:Leaf|leaf|a manuscript|Shahnameh|from a)',t)[0]
    t=re.sub(r'\s+',' ',t).strip(' ;,')
    if t[0].islower(): t=t[0].upper()+t[1:]
    yf,yt=int(w.get('datingYearFrom') or 0),int(w.get('datingYearTo') or 0)
    di=next((j for j,x in enumerate(tb) if re.search(r'\d cm|cm \(|inches',x)),len(tb))
    dls=[re.search(r',\s*([^,]*\d{3,4}s?[^,]*)$',x).group(1).strip() for x in tb[1:max(di-1,1)] if re.search(r',\s*([^,]*\d{3,4}s?[^,]*)$',x)]
    if dls: dl0=dls[-1]
    elif yf and yt:
        dl0=str(yf) if yf==yt else (f'{yf}s' if yf%100==0 and yt==yf+99 else f'{yf}–{yt}')
    else: raise SystemExit(f'no date {k}')
    dl=re.sub(r'^ca\.\s*','c. ',dl0); dl=re.sub(r'(\d)\s*-\s*(\d)',r'\1–\2',dl); dl=re.sub(r'(\ds)-(\w)',r'\1–\2',dl); dl=dl.replace('ca.','c.').replace(' - ','–').replace('c.1','c. 1')
    yy=[int(x) for x in re.findall(r'(?<!\d)(1[0-9]{3})(?!\d)',dl)]
    m100=re.match(r'^(?:(early|mid|late|second half of)\s*)?(1[0-9])00s',dl.replace('early to mid-','early ').replace('-',' ').replace('Mid ','mid ').replace('mid ','mid '))
    if 's–' in dl and yf and yt: y0=(yf+yt)//2
    elif yy and len(yy)==1 and not dl.endswith('s'): y0=yy[0]
    elif yy and len(yy)>=2: y0=(yy[0]+yy[1])//2
    elif yf and yt: y0=(yf+yt)//2
    elif yy and dl.endswith('s'): y0=yy[0]+(50 if yy[0]%100==0 else 5)
    else: raise SystemExit(f'date? {k} {dl} {yf} {yt}')
    rough=not (len(yy)==1 and not dl.endswith('s'))
    assert 1000<y0<=1930 and max(yy+[yt])<=1930,(k,dl,yf,yt)
    if key(t,artist) in have and re.fullmatch(r'\d{4}',dl): t=f'{t}, {dl}'
    acc=w['objectNumber']
    if key(t,artist) in have: t=f'{t}, {acc}'
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    med=tb[di-1] if 2<=di<len(tb) and latin(tb[di-1]) and not tb[di-1].startswith(',') else ', '.join(w.get('medium') or [])
    if not tb: med=', '.join(w.get('medium') or [])
    dim=(w.get('dimensions') or '').strip()
    cul=(w.get('culture') or '')+' '+(tb[0] if tb else '')+' '+(w.get('place') or '')+' '+' '.join(x for m in mk for x in (m.get('nationality') or []))+' '+(mk[0].get('years') or '')
    if k in RX: reg,mr=RX[k]
    else:
        hit=next((c for c in CUL if c[0] in cul),None) or (print('NOREG',k,cul) or ('','?','?')); reg,mr=hit[1],hit[2]
    ty=' '.join(w.get('type') or [])
    if re.search(r'Textile|Costume|Fiber',ty): mm='Diagram, Cyanotype & Textile'
    elif 'Painting' in ty and not re.search(r'India|Iran|Turkey',reg): mm='Painting'
    else: mm='Scroll & Paper'
    scr,hi=r['scr'],r['hi']; thumb=PG[k]['ims'][0]['prev']
    im=Image.open(f'scr/{k}.jpg'); W_,H_=im.size; box=B.get(k)
    n+=1; vid=f'VAULT-{n}'; url=w.get('url') or f'https://risdmuseum.org/art-design/collection/{k}'
    if box:
        hp=Image.open(f'hi/{k}.jpg'); HW,HH=hp.size; x0,y0b,x1,y1=box
        c=hp.crop((int(x0*HW),int(y0b*HH),int(x1*HW),int(y1*HH))); ar=round(c.size[0]/c.size[1],3)
        local=f'images/crops/risd_{k}.jpg'
        if APPLY: c2=c.copy(); c2.thumbnail((1600,1600)); c2.convert('RGB').save('/home/claude/artchive/'+local,quality=86)
        img=big=local; vimg=c
    else:
        ar=round(W_/H_,3); img,big=scr,hi; vimg=im
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mr,'macroMedium':mm,
      'sourceUrl':url,'museum':'RISD Museum, Providence','note':'','noteSource':url,'noteRev':4,'iconicScore':score,'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' risd museum providence')[:400],'isSeed':True,'audit':'verified','grow':'risd',
      'rights':'Public domain (RISD Museum, CC0). Free to use.','photoCredit':'Courtesy of the RISD Museum, Providence, RI','rightsTier':'free','labelOnly':True,'seeText':see,'ar':ar,'imageUrl':img,'highResUrl':big}
    if not box: rec['thumbUrl']=thumb
    if dim: rec['dimensions']=dim
    if not med: rec['mediumBlank']=True
    if box: rec['crop']=box; rec['rawImageUrl']=scr; rec['rawHighResUrl']=hi
    note=f"RISD round, 29 Nov 2026. Title, maker, date, medium and size from the museum's record ({acc}); its image download page marks the object Public Domain under a CC0 1.0 dedication, and the museum's image page says public-domain images may be used for any purpose, with the credit line shown."
    if artist=='Maker unknown' and (w.get('culture') or ''): note+=f" The museum gives the maker as unknown, culture {w['culture']}."
    elif n0!=mk[0]['name'] or artist!=n0: note+=f" Maker as the museum gives it: {mk[0]['name']}."
    if t!=t0: note+=f" Holder's title as given: {t0}."
    if len(tb)>=2 and tb[1].rsplit(',',1)[0].strip()!=t0 and ';' in tb[1]: note+=f" The tombstone also gives: {tb[1]}."
    if dl!=dl0: note+=f" Holder's date line: {dl0}."
    if not tb: note+=f" The download page gives no tombstone; the date is written from the record's year range ({yf}–{yt})."
    if rough: note+=f" The year used for the timeline ({y0}) is a rough placing within that date."
    if box: note+=f" Cropped to the work (the {'frame' if k=='1545731' else 'colour bar and backing'} in the museum's photograph is trimmed off); the crop is hosted in the archive, and the uncropped files are kept."
    if dy>1930: note+=f" The maker's dates on the record run to {dy}; the free tier rests on the museum's CC0 mark and the work's date. Take down at once if a rights holder asks."
    rec['auditNote']=note+" Image looked at on a contact sheet."
    if os.environ.get('DBG') and k in os.environ['DBG'].split(','): print('DBG',k,repr(med),repr(dl),tb)
    d.append(rec); added.append((vid,k,t[:44],artist[:22],dl,y0,mm[:6],reg[:16],mr[:6],dy if dy>1930 else '',W_,H_)); desc.append({'id':vid,'d':see})
    if APPLY:
        v=vimg.convert('RGB').copy(); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=85)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    open('/home/claude/vis/desc/risd.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
