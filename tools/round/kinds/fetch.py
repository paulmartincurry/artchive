"""python3 fetch.py <round> KEY KEY ...  : writes <round>/picks.json, raw/<key>.txt, ii.json and WORK/<round>/big/<key>.jpg (800 px)."""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from src import *
R = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__)) + '/' + R; D = f'{WORK}/{R}'
os.makedirs(HERE + '/raw', exist_ok=True)
C = {c['k']: c for c in json.load(open(f'{D}/cand.json'))}
pf = HERE + '/picks.json'; picks = json.load(open(pf)) if os.path.exists(pf) else {}
iif = HERE + '/ii.json'; ii = json.load(open(iif)) if os.path.exists(iif) else {}
keys = sys.argv[2:] or list(picks)
def flat(x, pre=''):
    out = []
    if isinstance(x, dict):
        for k, v in x.items(): out += flat(v, f'{pre}{k}.')
    elif isinstance(x, list):
        for v in x: out += flat(v, pre)
    elif x not in (None, ''): out.append(f'{pre[:-1]}: {x}')
    return out
for k in keys:
    c = C[k]; p = {kk: c[kk] for kk in ('src', 'f', 'id') if kk in c}; picks[k] = p
    rf = f'{HERE}/raw/{k}.txt'
    if c['src'] == 'C':
        if k not in ii or not os.path.exists(rf):
            raw, w, h = c_page(c['f']); open(rf, 'w').write(raw)
            o, t = c_urls(c['f'], w); ii[k] = {'url': o, 'thumb': t, 'w': w, 'h': h}
        c_thumb(c['f'], f'{D}/big/{k}.jpg', 800)
    elif c['src'] == 'L':
        it = loc_item(c['id']); open(rf, 'w').write('\n'.join(flat(it.get('item', {}))) + '\n' + '\n'.join(flat(it.get('resources', []), 'resource.')))
        res = it['resources'][0]; ii[k] = {'v': res.get('large'), 'r': res.get('medium'), 'svc': res.get('url')}
        save(res.get('large'), f'{D}/big/{k}.jpg', ua=False)
    elif c['src'] == 'M':
        j = met_obj(c['id']); open(rf, 'w').write('\n'.join(flat(j)))
        save(j['primaryImageSmall'].replace(' ', '%20'), f'{D}/big/{k}.jpg', ua=False)
    print(k, ii.get(k, {}).get('w', ''), flush=True)
json.dump(picks, open(pf, 'w'), indent=0, ensure_ascii=False); json.dump(ii, open(iif, 'w'), indent=0)
