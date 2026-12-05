import json,urllib.request,concurrent.futures as cf
exec(open('ann.py').read()); F=json.load(open('final.json'))
def get(u):
    r=urllib.request.Request(u,headers={'Accept':'application/ld+json'}); return json.load(urllib.request.urlopen(r,timeout=60))
def one(k):
    j=get('https://id.rijksmuseum.nl/'+F[k]); prod=j.get('produced_by') or {}
    pl=[]
    for p in (prod.get('part') or [prod]):
        for t in p.get('took_place_at',[]):
            N=t.get('notation',[]); N=N if isinstance(N,list) else [N]; en=[x['@value'] for x in N if isinstance(x,dict) and x.get('@language')=='en'] or [x for x in N if isinstance(x,str)]
            if en and en[0] not in pl: pl.append(en[0])
    return k,pl
with cf.ThreadPoolExecutor(6) as ex: out=dict(ex.map(one,A))
json.dump(out,open('places.json','w'),ensure_ascii=False)
for k in A: print(k,A[k][2],out[k],A[k][0][:40])
