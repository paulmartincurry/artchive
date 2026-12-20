import json, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src import *
R = 'make1'; D = f'{WORK}/{R}'
C = json.load(open(f'{D}/cand.json')); seen = {c['f'] for c in C}
for q in ['Encyclopédie Papetterie', 'Encyclopédie Epinglier', 'Encyclopédie Glaces planche', 'Encyclopédie Forges planche', 'Encyclopédie Imprimerie planche', 'Diderot Encyclopédie plate', 'Encyclopedie volume 3', 'Encyclopedie volume 4', 'Encyclopedie volume 5']:
    for f in c_search(q, 60):
        if f in seen or not re.search(r'\.(jpe?g|png|tiff?)$', f, re.I) or 'méthodique' in f or 'Fremy' in f: continue
        seen.add(f); C.append(dict(k=f'EN{len(C)}', src='C', t=f[:70], f=f))
    print(q, len(C), flush=True)
json.dump(C, open(f'{D}/cand.json', 'w'), indent=0)
for c in C:
    p = f"{D}/th/{c['k']}.jpg"
    if not os.path.exists(p):
        try: c_thumb(c['f'], p, 330)
        except Exception as e: print('thumb fail', c['k'], e, flush=True)
print('done', flush=True)
