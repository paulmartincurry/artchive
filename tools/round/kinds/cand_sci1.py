import json, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src import *
R = 'sci1'; D = f'{WORK}/{R}'; os.makedirs(D + '/th', exist_ok=True)
fs = []
for q in ['Arthur Harry Church floral', 'flower cross section Church 1908', 'Types of floral mechanism']:
    fs += [('CH', f) for f in c_search(q, 60)]
for q in ['Wilson Bentley snowflake', 'Bentley snowflake photomicrograph', 'Bentley Snowflake']:
    fs += [('BE', f) for f in c_search(q, 60)]
for q in ['Santiago Ramón y Cajal drawing', 'Cajal Instituto Cajal dibujo', 'Cajal neuron drawing']:
    fs += [('CA', f) for f in c_search(q, 60)]
fs += [('MI', f) for f in c_cat("Adolphe Millot's illustrations for Nouveau Larousse illustré", 4)]
C = []; seen = set()
for g, f in fs:
    if f in seen or not re.search(r'\.(jpe?g|png|tiff?)$', f, re.I): continue
    seen.add(f); C.append(dict(k=f'{g}{len(C)}', src='C', t=f[:70], f=f))
json.dump(C, open(f'{D}/cand.json', 'w'), indent=0); print(len(C), flush=True)
for c in C:
    p = f"{D}/th/{c['k']}.jpg"
    if not os.path.exists(p):
        try: c_thumb(c['f'], p, 330)
        except Exception as e: print('thumb fail', c['k'], e, flush=True)
print('done', flush=True)
