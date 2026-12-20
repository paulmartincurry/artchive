import json, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src import *
R = 'pat1'; D = f'{WORK}/{R}'; os.makedirs(D + '/th', exist_ok=True)
A = json.load(open(f'{WORK}/patcats.json'))
U = A['US National Archives series: Utility Patent Drawings, 1837 - 1911'] + A['US National Archives series: Utility Patent Drawings']
fs = [f for f in U if ' NARA ' in f and not re.search(r'\(page (?!1\))', f)]
fs += A['US National Archives series: Design Patent Drawings, 1842 - 1877'] + A['Aviation patent drawings'] + A['Design patents'] + A['US National Archives series: Restored Patent Drawings, 1837 - 1847']
C = []; seen = set()
for f in fs:
    if f in seen or not re.search(r'\.(jpe?g|png|tiff?)$', f, re.I): continue
    seen.add(f); C.append(dict(k=f'C{len(C)}', src='C', t=f[:70], f=f))
json.dump(C, open(f'{D}/cand.json', 'w'), indent=0); print(len(C), flush=True)
for c in C:
    p = f"{D}/th/{c['k']}.jpg"
    if not os.path.exists(p):
        try: c_thumb(c['f'], p, 330)
        except Exception as e: print('thumb fail', c['k'], e, flush=True)
print('done', flush=True)
