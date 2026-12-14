import json,time,urllib.request,urllib.parse,os
from sq import run
C=[d for d in json.load(open('cand2.json')) if d['pd']]
Q=sorted({d['q'] for d in C}); W=json.load(open('wd.json')) if os.path.exists('wd.json') else {}
for s in range(0,len(Q),80):
    b=[q for q in Q[s:s+80] if q not in W]
    if not b: continue
    q='''SELECT ?w ?wLabel ?crLabel ?death ?inc ?incp ?earliest ?latest ?circa ?matLabel ?collLabel ?locLabel WHERE { VALUES ?w { %s }
 OPTIONAL{?w wdt:P170 ?cr. OPTIONAL{?cr wdt:P570 ?death}}
 OPTIONAL{?w p:P571 ?st. ?st psv:P571 ?v. ?v wikibase:timeValue ?inc; wikibase:timePrecision ?incp. OPTIONAL{?st pq:P1319 ?earliest} OPTIONAL{?st pq:P1326 ?latest} OPTIONAL{?st pq:P1480 ?circa}}
 OPTIONAL{?w wdt:P186 ?mat} OPTIONAL{?w wdt:P195 ?coll} OPTIONAL{?w wdt:P276 ?loc}
 SERVICE wikibase:label{bd:serviceParam wikibase:language "en".} }'''%' '.join('wd:'+x for x in b)
    if not run(q,'_wd.json'): break
    for r in json.load(open('_wd.json')):
        k=r['w']['value'].rsplit('/',1)[1]; e=W.setdefault(k,{})
        for f,v in r.items():
            if f=='w': continue
            v=v['value']
            if f=='circa': v='1'
            if v not in e.setdefault(f,[]): e[f].append(v)
    for x in b: W.setdefault(x,{})
    json.dump(W,open('wd.json','w'),ensure_ascii=False); time.sleep(3)
print(len(W))
# sizes
S=json.load(open('sizes.json')) if os.path.exists('sizes.json') else {}
F=[d['img'].replace('_',' ') for d in C if d['img'].replace('_',' ') not in S]
for s in range(0,len(F),40):
    b=F[s:s+40]
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode({'action':'query','titles':'|'.join('File:'+x for x in b),'prop':'imageinfo','iiprop':'size','format':'json'})
    try:
        j=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'art-archive-research/1.0 (python-urllib)'}),timeout=60).read())
    except Exception as e: print('err',e); time.sleep(70); continue
    nm={n['to']:n['from'] for n in j['query'].get('normalized',[])}
    for p in j['query']['pages'].values():
        t=p['title']; t0=nm.get(t,t)[5:]
        if 'imageinfo' in p: S[t0]=f"{p['imageinfo'][0]['width']}x{p['imageinfo'][0]['height']}"
    json.dump(S,open('sizes.json','w'),ensure_ascii=False); time.sleep(6)
print(len(S),len(F))
