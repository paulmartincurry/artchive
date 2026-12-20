import json, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src import *
R = 'comic1'; D = f'{WORK}/{R}'; os.makedirs(D + '/th', exist_ok=True)
fs = []
for g, cat in [('NE', 'Little Nemo in Slumberland'), ('NE', 'Little Nemo'), ('RF', 'Dream of the Rarebit Fiend'), ('KK', 'Krazy Kat'), ('MM', 'Max und Moritz'), ('TO', 'Rodolphe Töpffer'), ('YK', 'The Yellow Kid'), ('BB', 'Buster Brown')]:
    try:
        fs += [(g, f) for f in c_cat(cat, 4)]
        for s in c_subcats(cat)[:8]: fs += [(g, f) for f in c_cat(s, 2)]
    except Exception as e: print(cat, e, flush=True)
    print(cat, len(fs), flush=True)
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
