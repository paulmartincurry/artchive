import json, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src import *
R = 'ink1'; D = f'{WORK}/{R}'; os.makedirs(D + '/th', exist_ok=True)
C = []; seen = set()
def add(g, fs):
    for f in fs:
        if f in seen or not re.search(r'\.(jpe?g|png|tiff?)$', f, re.I): continue
        seen.add(f); C.append(dict(k=f'{g}{len(C)}', src='C', t=f[:70], f=f))
for g, cat in [('RO', 'Rorschach test'), ('RO', 'Rorschach inkblots'), ('KE', 'Kleksographien'), ('CZ', 'A New Method of Assisting the Invention in Drawing Original Compositions of Landscape')]:
    try: add(g, c_cat(cat, 2))
    except Exception as e: print(cat, e, flush=True)
    print(cat, len(C), flush=True)
for g, q in [('RO', 'Rorschach blot card'), ('KE', 'Justinus Kerner Kleksographien'), ('CZ', 'Alexander Cozens blot'), ('CZ', 'Alexander Cozens New Method landscape'), ('CZ', 'Alexander Cozens'), ('BL', 'blotto inkblot 19th century'), ('BL', 'Gobolinks')]:
    try: add(g, c_search(q, 40))
    except Exception as e: print(q, e, flush=True)
    print(q, len(C), flush=True)
json.dump(C, open(f'{D}/cand.json', 'w'), indent=0)
for c in C:
    p = f"{D}/th/{c['k']}.jpg"
    if not os.path.exists(p):
        try: c_thumb(c['f'], p, 330)
        except Exception as e: print('thumb fail', c['k'], e, flush=True)
print('done', flush=True)
