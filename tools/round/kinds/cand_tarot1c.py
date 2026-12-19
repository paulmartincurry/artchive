import json, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src import *
R = 'tarot1'; D = f'{WORK}/{R}'
C = json.load(open(f'{D}/cand.json')); C = [c for c in C if c['src'] == 'M']; n = 0
seen = set()
fs = []
for cat in ['Sola-Busca tarot cards in the Albertina', 'Rider-Waite tarot deck (Yale University)', 'Rider-Waite tarot deck (Roses & Lilies)']:
    x = c_cat(cat, maxp=4); print(cat, len(x)); fs += [(f, cat) for f in x]
for q in ['GDUT Sola-Busca', 'Carte du tarot Sola-Busca']:
    x = [f for f in c_search(q, 60) if 'GDUT' in f]; print(q, len(x)); fs += [(f, q) for f in x]
for f, cat in fs:
    if f in seen or not re.search(r'\.(jpe?g|png|tiff?)$', f, re.I): continue
    seen.add(f); C.append(dict(k=f'C{n}', src='C', t=f[:80], f=f, cat=cat)); n += 1
json.dump(C, open(f'{D}/cand.json', 'w'), indent=0); print(n)
for c in C:
    if c['src'] != 'C': continue
    p = f"{D}/th/{c['k']}.jpg"
    if not os.path.exists(p):
        try: c_thumb(c['f'], p, 330)
        except Exception as e: print('thumb fail', c['k'], e)
print('done')
