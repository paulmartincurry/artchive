import json,glob,collections,re,urllib.parse,hashlib
have=set(json.load(open('have_files.json')))
t=open('/home/claude/artchive/data/works.js').read();W=json.loads(t[t.index('['):t.rindex(']')+1])
def nk(s): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',s or '').lower())
havekey={nk(w['title'])+'|'+nk(w['artist']) for w in W}
byartist=collections.Counter(nk(w['artist']) for w in W)
QUOTA=dict(Portugal=55,Spain=70,Russia=85,Czechia=40,Hungary=50,Norway=40,Ireland=40,Canada=45,Australia=45,Brazil=50,Argentina=30,Uruguay=20,Mexico=30,Venezuela=15,Chile=14,Peru=15,Cuba=10,Philippines=10,Georgia=16,Greece=30,Estonia=24,Latvia=10,Bulgaria=10,Romania=20,Croatia=10,Serbia=6,NewZealand=30,Korea=20,Iran=14,India=12,Colombia=5,SouthAfrica=5,Turkey=15)
CAP=dict(default=6)
out=[];seenq=set()
for name,q in QUOTA.items():
    try: R=json.load(open(f'q/{name}.json'))
    except: continue
    ws={}
    for r in R:
        k=r['w']['value'].split('/')[-1]
        d=ws.setdefault(k,dict(q=k,c=name,title=r.get('wLabel',{}).get('value',''),artist=r['crLabel']['value'],crq=r['cr']['value'].split('/')[-1],death=r['death']['value'][:4],sl=int(r['sl']['value']),img=urllib.parse.unquote(r['img']['value'].split('FilePath/')[-1]).replace(' ','_'),coll=set(),inc=r.get('inc',{}).get('value','')[:5]))
        if 'collLabel' in r: d['coll'].add(r['collLabel']['value'])
    L=[d for d in ws.values() if d['q'] not in seenq and d['img'] not in have and nk(d['title'])+'|'+nk(d['artist']) not in havekey and not re.fullmatch(r'Q\d+',d['title']) and d['img'].lower().endswith(('.jpg','.jpeg','.png','.tif','.tiff'))]
    L.sort(key=lambda d:-d['sl'])
    per=collections.Counter(); pick=[]
    cap=6 if len(set(d['artist'] for d in L))>8 else 10
    for d in L:
        if per[d['artist']]>=cap: continue
        per[d['artist']]+=1; pick.append(d)
        if len(pick)>=q: break
    for d in pick: seenq.add(d['q']); d['coll']=sorted(d['coll']); d['onsite']=byartist[nk(d['artist'])]
    print(name,len(L),len(pick),'minSL',pick[-1]['sl'] if pick else '-', collections.Counter(d['artist'] for d in pick).most_common(6))
    out+=pick
for i,d in enumerate(out): d['k']=f'c{i:03d}'
json.dump(out,open('cand.json','w'),ensure_ascii=False,indent=0); print(len(out))
