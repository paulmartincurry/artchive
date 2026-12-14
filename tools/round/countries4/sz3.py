import json,time,urllib.request,urllib.parse,re
C={d['k']:d for d in json.load(open('cand2.json'))}; S=json.load(open('sizes.json'))
A=[int(l.split('|')[0]) for l in open('ann.txt') if l.strip()]
F=[C['e%03d'%i]['img'].replace('_',' ') for i in A]; F=[f for f in F if f not in S]
for f in F:
    u='https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(f.replace(' ','_'))
    try:
        h=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'art-archive-research/1.0 (python-urllib)'}),timeout=60).read().decode('utf8','replace')
        m=re.search(r'([0-9,]+) × ([0-9,]+) pixels, file size',h)
        if m: S[f]=m.group(1).replace(',','')+'x'+m.group(2).replace(',','')
        else: print('nomatch',f,flush=True)
    except Exception as e: print('err',f,e,flush=True); time.sleep(20)
    json.dump(S,open('sizes.json','w'),ensure_ascii=False); time.sleep(2)
print('left',len([f for f in F if f not in S]))
