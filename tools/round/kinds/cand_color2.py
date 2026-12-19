import json, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src import *
R = 'color2'; D = f'{WORK}/{R}'; os.makedirs(D + '/th', exist_ok=True)
cats = ['Autochromes in the musée départemental Albert-Kahn', 'Autochromes by Auguste Léon', 'Autochromes by Frédéric Gadmer', 'Autochromes by Georges Chevalier', 'Autochromes by Stéphane Passet',
        'Autochromes of Algeria in the musée départemental Albert-Kahn', 'Autochromes in the Rijksmuseum Amsterdam', 'Autochromes by Auguste and Louis Lumière', 'Autochromes by Jules Gervais-Courtellemont',
        'Autochromes by Léon Gimpel', 'Autochromes by Olive Edis', 'Autochromes by Herbert Ponting', 'Autochromes by Arnold Genthe', 'Autochromes by Frank Eugene', 'Autochromes by Gabriel Veyre',
        'Autochromes by Eugène Trutat', 'Autochromes by Hanna Marie Resvoll-Holmsen', 'Autochromes by Alfred Stieglitz', 'Autochromes by Franklin Price Knott', 'Autochromes by Charles C. Zoller', 'Autochromes of Russia', 'Paris on autochromes']
C = []; seen = set()
for c in cats:
    try: fs = c_cat(c, maxp=6)
    except Exception as e: print('fail', c, e); continue
    print(c, len(fs), flush=True)
    for f in fs:
        if f in seen or not re.search(r'\.(jpe?g|png|tiff?)$', f, re.I): continue
        seen.add(f); C.append(dict(k=f'C{len(C)}', src='C', t=f[:70], f=f, cat=c))
json.dump(C, open(f'{D}/cand.json', 'w'), indent=0); print(len(C), flush=True)
for c in C:
    p = f"{D}/th/{c['k']}.jpg"
    if not os.path.exists(p):
        try: c_thumb(c['f'], p, 330)
        except Exception as e: print('thumb fail', c['k'], e, flush=True)
print('done', flush=True)
