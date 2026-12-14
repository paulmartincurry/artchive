import json,urllib.request,urllib.parse,time,os,ssl
ctx=ssl.create_default_context(cafile=os.path.expanduser('~/.ccr/ca-bundle.crt'))
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)','Accept':'application/sparql-results+json'}
def sp(q):
    for a in range(4):
        try:
            r=urllib.request.urlopen(urllib.request.Request('https://query.wikidata.org/sparql',data=urllib.parse.urlencode({'query':q,'format':'json'}).encode(),headers=UA),timeout=90,context=ctx).read().decode()
            return json.loads(r)['results']['bindings']
        except Exception as e: print('retry',e,getattr(e,'read',lambda:b'')()[:300],flush=True); time.sleep(20*(a+1))
M=json.load(open('../manifest.json'))
s=open('/home/claude/artchive/data/works.js').read(); W={w['id']:w for w in json.loads(s[s.index('['):s.rindex(']')+1])}
o={m['id']:{'q':m['q'],'mq':'','work':{},'maker':{},'title':W[m['id']]['title'],'artist':W[m['id']]['artist'],'date':W[m['id']].get('date') or W[m['id']].get('year') or '','museum':W[m['id']].get('museum',''),'country':m['country']} for m in M}
byq={v['q']:k for k,v in o.items()}
qs=list(byq)
def lang(u): return u.split('//')[1].split('.')[0]
for i in range(0,len(qs),45):
    b=sp('SELECT ?w ?m ?a WHERE { VALUES ?w {%s} OPTIONAL{?w wdt:P170 ?m} OPTIONAL{?a schema:about ?w. FILTER(CONTAINS(STR(?a),".wikipedia.org/"))} }'%' '.join('wd:'+q for q in qs[i:i+45]))
    for r in b:
        v=o[byq[r['w']['value'].split('/')[-1]]]
        if 'm' in r and not v['mq']: v['mq']=r['m']['value'].split('/')[-1]
        if 'a' in r: v['work'][lang(r['a']['value'])]=r['a']['value']
    time.sleep(3)
ms=sorted({v['mq'] for v in o.values() if v['mq'].startswith('Q')}); mc={m:{} for m in ms}
for i in range(0,len(ms),40):
    b=sp('SELECT ?m ?a WHERE { VALUES ?m {%s} ?a schema:about ?m. FILTER(CONTAINS(STR(?a),".wikipedia.org/")) }'%' '.join('wd:'+q for q in ms[i:i+40]))
    for r in b: mc[r['m']['value'].split('/')[-1]][lang(r['a']['value'])]=r['a']['value']
    time.sleep(3)
for v in o.values(): v['maker']=mc.get(v['mq'],{})
json.dump(o,open('sl.json','w'),ensure_ascii=False,indent=0)
import collections
print(len(o),len(ms),collections.Counter((bool(v['work']),bool(v['maker'])) for v in o.values()))
