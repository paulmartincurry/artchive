import sys,re,json
sys.path.insert(0,'/home/claude/r96'); from lib import *
sys.path.insert(0,'/home/claude/artchive/tools/round/words78'); import ob
L=ob.L
s=open('/home/claude/artchive/data/works.js').read(); d=json.loads(s[s.index('['):s.rindex(']')+1])
T=[(w['id'],norm((w.get('hook') or '')+' '+(w.get('fullText') or '')+' '+(w.get('olderText') or ''))) for w in d if w['id'].startswith('LIT')]
for a in open('picks.txt').read().split('\n'):
    a=a.strip()
    if not a: continue
    st=[k for k,l in enumerate(L) if norm(l).startswith(norm(a))]
    if not st: print('NOTFOUND',a); continue
    r=ob.info(a); k=st[0]
    body=[x.strip() for x in L[k:k+400] if x.strip()][:r['n']]
    probes=[x for x in body[1:4]+body[-2:] if len(norm(x))>18]
    on=set()
    for p in probes:
        for i,t in T:
            if norm(p) in t: on.add(i)
    print(('ONSITE '+','.join(sorted(on))+' ' if on else '')+f"{r['title'][:38]} | {r['sub'][:1]} | {r['author'][:20]} | {r['dates']} | {r['n']} | st{len(st)} | A: {L[k].strip()[:40]} | L: {r['last'][:50]}")
