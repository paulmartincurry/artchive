import json,sys,time,urllib.parse,urllib.request
UA='ArtchiveBuild/1.0 (https://www.paulmartincurry.com/artchive/; movement tags)'
def q(sp,tries=4):
    for t in range(tries):
        try:
            r=urllib.request.Request('https://query.wikidata.org/sparql',data=urllib.parse.urlencode({'query':sp}).encode(),headers={'Accept':'application/sparql-results+json','User-Agent':UA})
            d=json.load(urllib.request.urlopen(r,timeout=170)); return [{k:v['value'] for k,v in b.items()} for b in d['results']['bindings']]
        except Exception as e: print('retry',t,str(e)[:80],file=sys.stderr); time.sleep(15*(t+1))
    return []
out={}
for name in ['mq','wq']:
    ids=json.load(open(f'/tmp/{name}.json'))
    for i in range(0,len(ids),200):
        vals=' '.join('wd:'+x for x in ids[i:i+200])
        rows=q(f'SELECT ?i ?m ?l WHERE {{ VALUES ?i {{ {vals} }} ?i wdt:P135 ?m. OPTIONAL {{ ?m rdfs:label ?l FILTER(lang(?l)="en") }} }}')
        for r in rows: out.setdefault(r['i'].rsplit('/',1)[-1],[]).append((r['m'].rsplit('/',1)[-1],r.get('l','')))
        print(name,i,len(rows),file=sys.stderr); time.sleep(1.5)
json.dump(out,open('p135.json','w'),ensure_ascii=False)
print(len(out))
