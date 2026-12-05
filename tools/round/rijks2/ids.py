import json,urllib.parse,urllib.request,time,sys
T=["kimono","fan","textile","netsuke","lacquer","stained glass","ship model","tapestry","carpet","clock","mask","costume","dress","pendant","jar","figure","tile","vase","glass","jug","bowl","dish","box"]
out={}
def get(u):
    for i in range(4):
        try: return json.load(urllib.request.urlopen(u,timeout=60))
        except Exception as e: time.sleep(5)
for t in T:
    u="https://data.rijksmuseum.nl/search/collection?"+urllib.parse.urlencode({'type':t,'imageAvailable':'true'})
    n=0
    while u and n<1300:
        j=get(u) or {}
        for x in j.get('orderedItems',[]): out.setdefault(x['id'].rsplit('/',1)[-1],t); n+=1
        u=(j.get('next') or {}).get('id')
    print(t,n,flush=True)
json.dump(out,open('ids.json','w'))
print(len(out))
