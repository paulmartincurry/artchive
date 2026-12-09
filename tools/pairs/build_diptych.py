"""Writes data/diptych.json: for every work, ten candidates per lane from the other side (art -> writing,
writing -> art), using lanes.py (weights tuned on Paul's sheet1, tools/pairs/ratings.json). The site loads it
only when a diptych is opened. Never shown as text: it only decides which two works sit side by side."""
import json, numpy as np, lanes as L
np.random.seed(11)
s = open('../../data/works.js', encoding='utf-8').read(); W = {w['id']: w for w in json.loads(s[s.index('['):s.rindex(']') + 1])}
IDS = [i for i in L.IDS]; N = len(IDS)
ok = np.array([i in W for i in IDS])
def yr(w):
    try: return float(w.get('yearNum'))
    except: return np.nan
years = np.array([yr(W[i]) if i in W else np.nan for i in IDS]); places = np.array([(W[i].get('place') or '') if i in W else '' for i in IDS])
maker = np.array([((W[i].get('artist') or '').strip().lower()) if i in W else '' for i in IDS])
q = np.array([((W[i].get('taste') if j < L.NART else W[i].get('fame')) or 30) if i in W else 0 for j, i in enumerate(IDS)], np.float32) / 100
q[~ok] = 0
# Paul, 9 Dec 2026: plain, concrete lines read easiest beside a picture; Echo is what most people want.
import re
ARCH = set('thee thou thy thine ye hath doth dost art wilt shalt hast canst ere oer o\'er nay yea hither thither whence wherefore betwixt amongst whilst methinks perchance thence alas twas tis ’tis \'tis lo behold oft'.split())
ABS = set('soul spirit eternal infinite truth virtue essence being existence divine reason nature universal absolute heaven god thought mind wisdom'.split())
plain = np.ones(N, np.float32)
for j in range(L.NART, N):
    if not ok[j]: continue
    w = re.findall(r"[a-z’']+", (W[IDS[j]].get('hook') or '').lower())
    if not w: continue
    a = sum(t in ARCH or t.endswith('eth') and len(t) > 5 or t.endswith('est') and len(t) > 6 for t in w) / len(w)
    b = sum(t in ABS for t in w) / len(w)
    conc = float(np.clip(L.M[j].max(), 0, 3)) / 3          # strongest motif: how much the line names a thing
    plain[j] = np.clip(1 - 6 * a - 3 * b + 0.3 * conc, 0.2, 1.3)
LANES = ['echo', 'clash', 'mood', 'chance']   # order shown; Echo first (Paul); Same moment folded into Echo 9 Dec 2026
K = 10; out = np.full((N, len(LANES), K), 65535, np.uint16)
for i in range(N):
    if not ok[i]: continue
    for li, lane in enumerate(LANES):
        J, sc = L.scores(i, lane, years, places)
        sc = sc.astype(np.float32).copy()
        bad = (~ok[J]) | ((maker[J] == maker[i]) & (maker[i] != '') & ~np.char.startswith(maker[i], 'maker unknown'))
        sc[bad] = -99
        if lane != 'chance': sc = sc + (0.25 * q[J] + 0.4 * (plain[J] - 1)) * (sc > -9)   # small lift for the works people know (Paul's hits leaned famous)
        top = np.argpartition(-sc, K)[:K]; top = top[np.argsort(-sc[top])]; top = top[sc[top] > -9]
        out[i, li, :len(top)] = J[top]
    if i % 2000 == 0: print(i, flush=True)
nc = [i for i in IDS if i in W and re.search(r'non-?commercial|BY-NC', str(W[i].get('license') or ''), re.I)]
res = {'v': 1, 'lanes': LANES, 'ids': IDS, 'nc': nc,
       'p': [[[int(x) for x in out[i, l] if x != 65535] for l in range(len(LANES))] for i in range(N)]}
json.dump(res, open('../../data/diptych.json', 'w'), separators=(',', ':'))
print('done', N, 'nc', len(nc))
