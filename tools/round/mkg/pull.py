import json,urllib.request,urllib.parse,time,sys
prov,out_f=sys.argv[1],sys.argv[2]
out=[];cur='*'
while cur:
    q={'wskey':'api2demo','query':'*','qf':[f'DATA_PROVIDER:"{prov}"','TYPE:IMAGE'],'reusability':'open','rows':100,'cursor':cur,'profile':'rich'}
    u='https://api.europeana.eu/record/v2/search.json?'+urllib.parse.urlencode(q,doseq=True)
    for t in range(4):
        try: d=json.load(urllib.request.urlopen(u,timeout=120)); break
        except Exception as e: time.sleep(5)
    out+=d.get('items',[]); cur=d.get('nextCursor'); time.sleep(0.4)
    if not d.get('items'): break
json.dump(out,open(out_f,'w'),ensure_ascii=False); print(prov,len(out))
