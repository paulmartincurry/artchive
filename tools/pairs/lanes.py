"""Lane scoring for the diptych, from cache/feel.npz and data/vec.bin. Used by sheet.py now; the browser
version will follow the same formulas once Paul's scores tune the weights (weights in W below)."""
import json, numpy as np
d = np.load('cache/feel.npz'); IDS = [str(x) for x in d['ids']]; NART = int(d['nart'])
F = d['F'].astype(np.float32); D = d['D'].astype(np.float32); M = d['M'].astype(np.float32)
DK = list(d['DK']); VAL, ARO, DOM = DK.index('valence'), DK.index('arousal'), DK.index('dominance')
FD = np.hstack([F, 1.5 * D]); FD /= np.linalg.norm(FD, axis=1, keepdims=True) + 1e-9
Mn = M / (np.linalg.norm(M, axis=1, keepdims=True) + 1e-9)
vid = json.load(open('../../data/similar.json'))['ids']; vix = {k: i for i, k in enumerate(vid)}
V = np.fromfile('../../data/vec.bin', np.int8).reshape(len(vid), -1).astype(np.float32); V /= np.linalg.norm(V, axis=1, keepdims=True) + 1e-9
B = V[[vix[i] for i in IDS]]
W = dict(echo=(0.5, 0.5), mood=(1.0, 0.6), clash=(0.5, 0.5, 0.2))
def other(i): return np.arange(NART, len(IDS)) if i < NART else np.arange(NART)
def scores(i, lane, years=None, places=None):
    J = other(i); feel = FD[J] @ FD[i]; mot = Mn[J] @ Mn[i]; mean = B[J] @ B[i]
    zz = lambda x: (x - x.mean()) / (x.std() + 1e-9)
    if lane == 'echo':
        s = W['echo'][0] * zz(mot) + W['echo'][1] * zz(mean)
        # Paul, 9 Dec 2026: Same moment folded into Echo. A small lift for works made within 15 years of each other,
        # enough to break a near tie, never enough to beat a much better echo.
        if years is not None:
            dy = np.abs(years[J] - years[i]); s = s + np.where(np.isfinite(dy) & (dy <= 15), 0.35 * (1 - dy / 30), 0)
        return J, s
    if lane == 'mood': return J, W['mood'][0] * feel - W['mood'][1] * np.maximum(0, mot)
    if lane == 'clash':
        vv = D[J, VAL] * D[i, VAL]; ok = (vv < 0) & (np.abs(D[J, VAL]) > .5) & (abs(D[i, VAL]) > .5)
        s = W['clash'][0] * mot + W['clash'][1] * np.clip(-vv, 0, 3) / 3 - W['clash'][2] * np.abs(D[J, ARO] - D[i, ARO]) / 3
        return J, np.where(ok, s, -9)
    if lane == 'moment':
        dy = np.abs(years[J] - years[i]); same = (places[J] == places[i])
        # tuned on Paul's sheet1: same-year pairs with no shared feeling were the misses, so a feeling floor (top 20%)
        floor = np.quantile(feel, .8)
        return J, np.where((dy <= 15) & (feel >= floor), feel + 0.15 * same + 0.1 * (1 - dy / 15), -9)
    if lane == 'chance':
        # tuned: chance must still clear the top 15% on feeling; random within that
        floor = np.quantile(feel, .85)
        return J, np.where(feel >= floor, np.random.rand(len(J)), -9)
