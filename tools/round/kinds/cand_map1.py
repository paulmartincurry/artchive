import json, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src import *
R = 'map1'; D = f'{WORK}/{R}'; os.makedirs(D + '/th', exist_ok=True)
QS = ['Serio-comic war map 1877', 'Angling in troubled waters map 1899', 'Humorous diplomatic atlas 1904', 'Bünting clover leaf map', 'Asia Pegasus Bünting', 'Europa Prima Pars Terrae in Forma Virginis',
      'Leo Belgicus Visscher', 'Septentrionalium Terrarum Mercator', 'Typus Orbis Terrarum Ortelius', 'Bernard Sleigh Fairyland map', 'Hadol carte Europe 1870', 'satirical map Europe', 'L\'Europe animale 1882',
      'Hodder Pictorial map', 'Carte de la Fraternite Europeenne', 'Opicinus de Canistris', 'Mercator world map 1569', 'Blaeu world map Nova totius terrarum', 'Theatrum Orbis Terrarum Ortelius', 'Map of the land of Cockaigne', 'Schlaraffenland Homann']
C = []; seen = set()
for q in QS:
    try: fs = c_search(q, 20)
    except Exception as e: print(q, e, flush=True); continue
    for f in fs:
        if f in seen or not re.search(r'\.(jpe?g|png|tiff?)$', f, re.I) or re.search(r'cropped|crop\)|head|quarters|Lower|Upper|PikiWiki|-ar\.png', f): continue
        seen.add(f); C.append(dict(k=f'MP{len(C)}', src='C', t=f[:70], f=f))
    print(q, len(C), flush=True)
json.dump(C, open(f'{D}/cand.json', 'w'), indent=0)
for c in C:
    p = f"{D}/th/{c['k']}.jpg"
    if not os.path.exists(p):
        try: c_thumb(c['f'], p, 330)
        except Exception as e: print('thumb fail', c['k'], e, flush=True)
print('done', flush=True)
