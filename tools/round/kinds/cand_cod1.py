import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src import *
R = 'cod1'; D = f'{WORK}/{R}'; os.makedirs(D + '/th', exist_ok=True)
C = []; seen = set()
for q in ['illuminated manuscript', 'manuscript leaf', 'book of hours', 'Shahnama', 'Quran', 'codex', 'antiphonary', 'gospel book', 'psalter', 'Beatus']:
    try: ids = met_search(q, 200, isHighlight='true')
    except Exception as e: print('fail', q, e); continue
    print(q, len(ids), flush=True)
    for i in ids:
        if i in seen: continue
        seen.add(i)
        try: j = met_obj(i)
        except Exception: continue
        if not j.get('isPublicDomain') or not j.get('primaryImageSmall'): continue
        C.append(dict(k=f'M{len(C)}', src='M', id=i, t=(j['title'] + ' | ' + (j.get('artistDisplayName') or '') + ' | ' + (j.get('objectDate') or ''))[:110], th=j['primaryImageSmall']))
json.dump(C, open(f'{D}/cand.json', 'w'), indent=0); print(len(C), flush=True)
for c in C:
    p = f"{D}/th/{c['k']}.jpg"
    if not os.path.exists(p):
        try: save(c['th'].replace(' ', '%20'), p, ua=False)
        except Exception as e: print('th fail', c['k'])
print('done')
