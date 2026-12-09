import json, random, numpy as np, lanes as L
random.seed(7); np.random.seed(7)
s = open('../../data/works.js', encoding='utf-8').read(); W = {w['id']: w for w in json.loads(s[s.index('['):s.rindex(']') + 1])}
IDS = L.IDS
def yr(w):
    try: return float(w.get('yearNum'))
    except: return np.nan
years = np.array([yr(W[i]) for i in IDS]); places = np.array([W[i].get('place') or '' for i in IDS])
img = lambda w: w.get('smallImageUrl') or w.get('thumbUrl') or w.get('imageUrl')
art = [i for i in range(L.NART) if (W[IDS[i]].get('taste') or 0) >= 60 and img(W[IDS[i]])]
lit = [i for i in range(L.NART, len(IDS)) if (W[IDS[i]].get('fame') or 0) >= 60 and len(W[IDS[i]].get('hook') or '') < 260]
good = set(art) | set(lit)
out, used = [], set()
def add(i, lane):
    J, sc = L.scores(i, lane, years, places)
    order = [J[k] for k in np.argsort(-sc) if sc[k] > -9 and J[k] in good and J[k] not in used
             and W[IDS[J[k]]].get('artist') != W[IDS[i]].get('artist')][:5]
    if not order: return False
    j = random.choice(order); a, w = (i, j) if i < L.NART else (j, i)
    used.update([i, j]); out.append(dict(lane=lane, art=IDS[a], lit=IDS[w])); return True
for lane in ['echo', 'mood', 'clash', 'moment', 'chance']:
    n = 0
    sa, sl = random.sample(art, 80), random.sample(lit, 80)
    for k in range(80):
        if n >= 8: break
        for seed in (sa[k], sl[k]):
            if n < 8 and seed not in used: n += add(seed, lane)
pairs = json.load(open('../../data/pairs.json')); ctl = [k for k in pairs if k.startswith('LIT') and k in W and (W[k].get('fame') or 0) >= 60]
for k in [k for k in random.sample(ctl, 30) if L.IDS.index(k) not in used and pairs[k][0] in W][:6]: out.append(dict(lane='control', art=pairs[k][0], lit=k))
random.shuffle(out)
def card(p):
    a, w = W[p['art']], W[p['lit']]
    return dict(lane=p['lane'], art=p['art'], lit=p['lit'], img=img(a), at=a.get('title'), am=a.get('artist'), ay=a.get('year') or a.get('date'),
                q=w.get('hook'), wt=w.get('title'), wm=w.get('artist'), tr=w.get('translator'))
json.dump([card(p) for p in out], open('cache/sheet1.json', 'w'), ensure_ascii=False, indent=0)
from collections import Counter; print(len(out), Counter(p['lane'] for p in out))
for p in out[:46]: print(p['lane'][:6], '|', W[p['art']]['title'][:40], '<>', (W[p['lit']].get('hook') or '')[:70].replace('\n', ' / '))
