import json,urllib.request,time,os
P=[0,2,3,4,5,6,7,9,10,11,12,14,16,21,22,23,26,27,28,29,194,195,197,31,213,225,227,231,230,245,270,253,224,248,282,277,309,312,313,314,317,319,320,324,325,331,338,340,344,347,350,358,367,369,373,375,377,382,390,418,424,425,426,430,433,434,435,436,437]
sel=json.load(open('sel.json'));F=json.load(open('full.json')) if os.path.exists('full.json') else {}
for i in P:
    o=sel[i]
    if str(i) in F: continue
    F[str(i)]=json.loads(urllib.request.urlopen(urllib.request.Request(f"https://openaccess-api.clevelandart.org/api/artworks/{o['id']}",headers={'User-Agent':'art-archive-research/1.0 (python-urllib)'}),timeout=60).read())['data']
    json.dump(F,open('full.json','w')); time.sleep(0.5)
import re,html
clean=lambda t: re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',t or ''))).strip()
for i in P:
    o=F[str(i)]
    print(f"## {i} | {o['title']} | {o['creation_date']} | {(o.get('culture') or [''])[0]} | {o.get('technique')} | {o['type']} | {o.get('measurements')}")
    for k in ('description','did_you_know'):
        if o.get(k): print('  ',k[:4]+':',clean(o[k]))
