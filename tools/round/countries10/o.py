import json,urllib.request,time,os,re
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
S=json.load(open('s.json'))
s=open('/home/user/artchive/data/works.js').read()
have=set(re.findall(r'metmuseum\.org/art/collection/search/(\d+)',s))
R={};n=0
for p,ids in S.items():
    for i in ids:
        if str(i) in have: R.setdefault(p,[]).append((i,'HAVE'));continue
        f=f'obj/{i}.json'
        if not os.path.exists(f):
            for t in range(4):
                try:
                    d=urllib.request.urlopen(urllib.request.Request(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}',headers=UA),timeout=40).read();open(f,'wb').write(d);break
                except Exception as e:
                    if getattr(e,'code',0)==404: open(f,'w').write('{}');break
                    time.sleep(8)
            time.sleep(0.4)
        if not os.path.exists(f): continue
        o=json.load(open(f))
        R.setdefault(p,[]).append((i,'PD' if o.get('isPublicDomain') and o.get('primaryImage') else 'no'))
import collections
for p,v in R.items(): print(p,dict(collections.Counter(x[1] for x in v)))
json.dump(R,open('r.json','w'))
