#!/usr/bin/env python3
"""Split data/works.js (the master record, too big for one git file) into
data/works/<bucket>.jsonl, one record per line, plus order.json.
Run before every commit. tools/works_join.py rebuilds data/works.js.
Buckets are by id (VAULT-0xxxx in thousands of 2,500; LIT likewise), so a
round only touches the last bucket or two and git diffs are per record."""
import json,os,re,sys,hashlib
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src=open(R+'/data/works.js',encoding='utf-8').read()
a=src.index('['); z=src.rindex(']'); PRE=src[:a+1]; SUF=src[z:]
W=json.loads(src[a:z+1])
assert PRE+','.join(json.dumps(w,ensure_ascii=False,separators=(',',':')) for w in W)+SUF==src,'works.js is not in the compact form; split would not round-trip'
def bucket(i):
    m=re.match(r'([A-Z]+)-0*(\d+)',i); return '%s-%05d'%(m.group(1).lower(),int(m.group(2))//2500*2500) if m else 'other'
B={}
for w in W: B.setdefault(bucket(w['id']),[]).append(json.dumps(w,ensure_ascii=False,separators=(',',':')))
D=R+'/data/works'; os.makedirs(D,exist_ok=True)
# Guard (14 Dec 2026): a thread with a stale data/works.js (joined before another round merged) once rebuilt and split,
# and took 372 works off the site. Refuse to drop works the parts hold unless they were cut to data/removed.json
# or --allow-drop is given. If this stops you after a pull or merge: python3 tools/works_join.py --force (when you
# have no edits of your own in works.js), then redo your change.
if os.path.exists(D+'/order.json') and '--allow-drop' not in sys.argv:
    try: gone=set(json.load(open(D+'/order.json'))['order'])-{w['id'] for w in W}
    except Exception: gone=set()
    if gone:
        try:
            rm=json.load(open(R+'/data/removed.json',encoding='utf-8')); rm=rm if isinstance(rm,list) else list(rm.values()) if isinstance(rm,dict) else []
            gone-={x.get('id') for x in rm if isinstance(x,dict)}
        except Exception: pass
    if gone: sys.exit('works_split: data/works.js lacks %d works that data/works/ holds (e.g. %s). Is works.js stale after a pull or merge? Join with tools/works_join.py --force and redo your change, or pass --allow-drop if the cut is meant.'%(len(gone),', '.join(sorted(gone)[:5])))
keep=set()
for b,L in B.items():
    p=f'{D}/{b}.jsonl'; keep.add(b+'.jsonl'); t='\n'.join(L)+'\n'
    if not os.path.exists(p) or open(p,encoding='utf-8').read()!=t: open(p,'w',encoding='utf-8').write(t)
for f in os.listdir(D):
    if f.endswith('.jsonl') and f not in keep: os.remove(f'{D}/{f}')
json.dump({'pre':PRE,'suf':SUF,'count':len(W),'sha256':hashlib.sha256(src.encode()).hexdigest(),'order':[w['id'] for w in W]},open(D+'/order.json','w'),separators=(',',':'))
print('split',len(W),'works into',len(B),'files')
