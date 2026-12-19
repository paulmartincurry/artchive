import json, os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src import *
R = 'cut1'; D = f'{WORK}/{R}'; os.makedirs(D + '/th', exist_ok=True)
C = []; seen = set()
for q in ['silhouette', 'cut paper', 'papercut', 'Scherenschnitt', 'Edouart', 'scissor cut', 'découpage', 'cut-paper', 'paper cutout', 'kirigami', 'wycinanki', 'jianzhi', 'papel picado', 'fraktur cut', 'valentine cut paper']:
    try: ids = met_search(q, 200)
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
# Commons
C2 = []
for g, q in [('CA', 'Hans Christian Andersen paper cut'), ('CR', 'Philipp Otto Runge Scherenschnitt'), ('CH', 'Johann Jakob Hauswirth Scherenschnitt'), ('CE', 'Auguste Edouart silhouette'), ('CM', 'Matisse papier découpé 1920s'), ('CC', 'Chinese paper cut 19th century')]:
    try: fs = c_search(q, 40)
    except Exception as e: print(q, e); continue
    for f in fs:
        if not re.search(r'\.(jpe?g|png|tiff?)$', f, re.I) or any(c.get('f') == f for c in C2): continue
        C2.append(dict(k=f'{g}{len(C) + len(C2)}', src='C', t=f[:70], f=f))
    print(q, len(C2), flush=True)
C += C2; json.dump(C, open(f'{D}/cand.json', 'w'), indent=0)
for c in C2:
    p = f"{D}/th/{c['k']}.jpg"
    if not os.path.exists(p):
        try: c_thumb(c['f'], p, 330)
        except Exception: pass
print('done2')
