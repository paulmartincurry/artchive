import json,urllib.request,urllib.parse,time
out=[];cur='*'
while cur:
    q={'wskey':'api2demo','query':'*','qf':['DATA_PROVIDER:"Austrian Gallery Belvedere"','TYPE:IMAGE'],'reusability':'open','rows':100,'cursor':cur,'profile':'rich'}
    u='https://api.europeana.eu/record/v2/search.json?'+urllib.parse.urlencode(q,doseq=True)
    d=json.load(urllib.request.urlopen(u,timeout=120)); out+=d.get('items',[]); cur=d.get('nextCursor'); print(len(out),flush=True); time.sleep(0.5)
    if not d.get('items'): break
json.dump(out,open('all.json','w'),ensure_ascii=False)
