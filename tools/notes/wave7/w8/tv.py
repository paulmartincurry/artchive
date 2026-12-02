import json,sys,re
sys.argv+=['0','20']
from mlib import clean,sents
lab=[w for w in json.load(open('lab2.json')) if w.get('tHits')]
done=set(json.load(open('done.json')))
lab=[w for w in lab if w['id'] not in done]
lab.sort(key=lambda w:-(w.get('taste') or 0))
a,b=int(sys.argv[1]),int(sys.argv[2])
print(len(lab),'left')
C={}
for w in lab[a:b]:
    t=w['makerWiki']
    if t not in C: C[t]=sents(clean(open('mk/'+t.replace('/','_')+'.wt').read()))
    S=C[t]
    print(f"## {w['id']} | {w['title']} | {w['artist']} | {w['dateLabel']} | {w['museum']} | wiki:{t}")
    for i in w['tHits'][:4]:
        print('  -',' '.join(S[max(0,i-1):i+2])[:700])
