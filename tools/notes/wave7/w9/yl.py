import json,sys,re
sys.path.insert(0,'/home/claude/w8')
from mlib import clean,sents
d=json.load(open('/home/claude/w8/lab2.json')); done=set(json.load(open('/home/claude/w8/done.json')))
s=open('/home/claude/artchive/data/works.js').read(); W={w['id']:w for w in json.loads(s[s.index('['):s.rindex(']')+1])}
c=[w for w in d if not (w.get('dateLabel') or '').startswith('c') and w.get('yHits') and w['id'] not in done and not (W.get(w['id'],{}).get('note') or '').strip()]
c.sort(key=lambda w:-(w.get('taste') or 0))
a,b=int(sys.argv[1]),int(sys.argv[2]); C={}
print(len(c))
for w in c[a:b]:
    t=w['makerWiki']
    if t not in C: C[t]=sents(clean(open('/home/claude/w8/mk/'+t.replace('/','_')+'.wt').read()))
    S=C[t]
    print('##',w['id'],'|',w['title'][:90],'|',w['artist'],'|',w['dateLabel'],'|',(w['medium'] or '')[:60],'|',t)
    for i in w['yHits'][:3]: print('   -',re.sub(r'\s+',' ',S[i])[:190])
