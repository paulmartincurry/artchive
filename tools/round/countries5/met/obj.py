import json,urllib.request,time,os
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
R=json.load(open('ids.json'));have=set(json.load(open('have.json')))
O=json.load(open('obj.json')) if os.path.exists('obj.json') else {}
K=['objectID','title','objectDate','objectBeginDate','objectEndDate','culture','period','medium','classification','department','primaryImage','primaryImageSmall','isHighlight','country','region','artistDisplayName','artistDisplayBio','dimensions','creditLine','objectURL','objectName','isPublicDomain','accessionNumber','tags']
n=0
for c,ids in R.items():
    for i in ids:
        if str(i) in have or str(i) in O: continue
        for a in range(3):
            try:
                j=json.loads(urllib.request.urlopen(urllib.request.Request(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}',headers=UA),timeout=40).read())
                d={k:j.get(k) for k in K}; d['c']=c; O[str(i)]=d; break
            except Exception as e:
                code=getattr(e,'code',0)
                if code==404: O[str(i)]={'c':c,'gone':1}; break
                print('err',i,e,flush=True); time.sleep(15)
        n+=1
        if n%50==0: json.dump(O,open('obj.json','w')); print(n,flush=True)
        time.sleep(0.4)
json.dump(O,open('obj.json','w')); print('ODONE',len(O))
