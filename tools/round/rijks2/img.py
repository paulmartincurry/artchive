import json,time,urllib.request,concurrent.futures as cf,os,re
site=set(json.load(open('site_acc.json')))
def get(u):
    for i in range(4):
        try:
            r=urllib.request.Request(u,headers={'Accept':'application/ld+json'})
            return json.load(urllib.request.urlopen(r,timeout=60))
        except Exception: time.sleep(4)
R=[json.loads(l) for l in open('recs.jsonl')]
def yr(s):
    m=re.match(r'(-?\d{1,4})',s or ''); return int(m.group(1)) if m else None
C=[]
for r in R:
    e=yr(r['end'])
    if e is None or e>1930: continue
    if r['acc'] in site: continue
    b=yr(r['beg'])
    if b is not None and e-b>150: continue
    if any(re.search(r'\b(copy|after|imitat|naar|kopie)\b',x,re.I) for x in r['prodrefs']): continue
    C.append(r)
print('cand',len(C))
done={}
if os.path.exists('imgs.json'): done=json.load(open('imgs.json'))
def one(r):
    for s in r['shows']:
        v=get(s) or {}
        for do in v.get('digitally_shown_by',[]):
            d=get(do['id']) or {}
            for ap in d.get('access_point',[]):
                return r['id'],ap.get('id','')
    return r['id'],''
todo=[r for r in C if r['id'] not in done]
with cf.ThreadPoolExecutor(6) as ex:
    for k,(i,u) in enumerate(ex.map(one,todo)):
        done[i]=u
        if k%300==0: print(k,flush=True); json.dump(done,open('imgs.json','w'))
json.dump(done,open('imgs.json','w'))
json.dump([r['id'] for r in C],open('cand.json','w'))
