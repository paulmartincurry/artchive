import json, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src import *
R = sys.argv[1]; D = f'{WORK}/{R}'; os.makedirs(D + '/th', exist_ok=True)
Q = json.loads(sys.argv[2])
C = []; seen = set()
for g, q in Q:
    try: fs = c_search(q, 50) if not q.startswith('Category:') else c_cat(q[9:], 2)
    except Exception as e: print(q, e, flush=True); continue
    for f in fs:
        if f in seen or not re.search(r'\.(jpe?g|png|tiff?)$', f, re.I): continue
        seen.add(f); C.append(dict(k=f'{g}{len(C)}', src='C', t=f[:70], f=f))
    print(q, len(C), flush=True)
json.dump(C, open(f'{D}/cand.json', 'w'), indent=0)
for c in C:
    p = f"{D}/th/{c['k']}.jpg"
    if not os.path.exists(p):
        try: c_thumb(c['f'], p, 330)
        except Exception as e: print('thumb fail', c['k'], flush=True)
print('done', flush=True)
