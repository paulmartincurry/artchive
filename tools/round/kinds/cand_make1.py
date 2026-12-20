import json, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src import *
R = 'make1'; D = f'{WORK}/{R}'; os.makedirs(D + '/th', exist_ok=True)
fs = []
for g, cat in [('AG', 'Illustrations from De re metallica (1556)'), ('AG', 'Illustrations from De re metallica (1556) png'), ('RA', 'Agostino Ramelli')]:
    try: fs += [(g, f) for f in c_cat(cat, 2)]
    except Exception as e: print(cat, e, flush=True)
    print(cat, len(fs), flush=True)
for g, q in [('RA', 'Le diverse et artificiose machine Ramelli DPLA'), ('EN', 'Illustrations de Encyclopédie ou dictionnaire raisonné Tome des planches btv1b'), ('EN', 'Planche encyclopédie'), ('EN', 'Encyclopédie Diderot Ed1 Pl')]:
    try: fs += [(g, f) for f in c_search(q, 80)]
    except Exception as e: print(q, e, flush=True)
    print(q, len(fs), flush=True)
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
