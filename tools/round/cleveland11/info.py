import json,sys,re
rk=json.load(open('/home/claude/r138/rk.json'))
pool={p['id']:p for p in json.load(open('/home/claude/r100/pool.json'))}
W=json.load(open('/home/claude/artchive/data/site.js.ids.json')) if False else None
used=set(json.load(open('/home/claude/r138/pickids.json')))|set(json.load(open('/home/claude/r139/pickids.json')))|set(json.load(open('/home/claude/r141/pickids.json')))
import subprocess
src=open('/home/claude/artchive/data/works.js').read()
accs=set(re.findall(r'clevelandart\.org/art/([0-9A-Za-z.]+)',src))
pre=set('.'.join(a.split('.')[:2]) for a in accs)
for a in sys.argv[1:]:
    i=int(a); pid=rk[i]; p=pool[pid]
    acc=p['acc']; par='.'.join(acc.split('.')[:2])
    fl=('USED ' if pid in used else '')+('ONSITE ' if acc in accs else '')+('PAIR? ' if par in pre else '')
    cr='; '.join(c.get('description','') for c in (p.get('creators') or []))[:60]
    print(i,pid,acc,fl,'|',p['title'][:70],'|',p['date'],'|',cr,'| d',len(p.get('desc') or ''),'dyk',len(p.get('dyk') or ''))
