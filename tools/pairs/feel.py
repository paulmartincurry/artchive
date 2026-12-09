"""Hidden feeling fingerprint for every work (art and writing). Never displayed.
Inputs: tools/search/cache/clip.bin (art pictures, CLIP), cache/cliptxt.bin (writing pull quotes, CLIP text),
data/vec.bin (bge meaning vectors for every work), cache/anchors_emb.json (from feel_embed.mjs).
Each feeling, dial and motif is scored against its anchor phrases, z-scored within art and within writing
separately (so a picture's dread and a line's dread mean the same thing), and the two views averaged.
Writes cache/feel.npz (ids, F feelings, D dials, M motifs as float16, plus names). Run from tools/pairs."""
import json, numpy as np
A = json.load(open('anchors.json')); E = json.load(open('cache/anchors_emb.json'))
ph = E['phrases']
FK, MK, DK = list(A['feelings']), list(A['motifs']), list(A['dials'])
def load(b, ids, d):
    X = np.fromfile(b, np.int8).reshape(len(ids), d).astype(np.float32)
    return X / (np.linalg.norm(X, axis=1, keepdims=True) + 1e-9)
cid = json.load(open('../search/cache/clip_ids.json')); CI = load('../search/cache/clip.bin', cid, 512)
tid = json.load(open('cache/cliptxt_ids.json')); CT = load('cache/cliptxt.bin', tid, 512)
vid = json.load(open('../../data/similar.json'))['ids']; V = load('../../data/vec.bin', vid, 384)
vix = {k: i for i, k in enumerate(vid)}
P_img, P_txt, P_bge = (np.array(E[k], np.float32) for k in ('clipImg', 'clipTxt', 'bge'))
def keyscores(S, kind, keys):
    out = np.zeros((S.shape[0], len(keys)), np.float32)
    for j, k in enumerate(keys):
        cols = [i for i, t in enumerate(ph) if t[0] == kind and t[1] == k]
        out[:, j] = S[:, cols].mean(1)
    return out
def dials(S):
    out = np.zeros((S.shape[0], len(DK)), np.float32)
    for j, k in enumerate(DK):
        p = [i for i, t in enumerate(ph) if t[0] == 'd+' and t[1] == k]; n = [i for i, t in enumerate(ph) if t[0] == 'd-' and t[1] == k]
        out[:, j] = S[:, p].mean(1) - S[:, n].mean(1)
    return out
z = lambda X: (X - X.mean(0)) / (X.std(0) + 1e-9)
def view(X, P):
    S = X @ P.T
    # remove the shared "how artwork-like is this" offset per work before scoring feelings
    return z(keyscores(S, 'f', FK) - keyscores(S, 'f', FK).mean(1, keepdims=True)), z(dials(S)), z(keyscores(S, 'm', MK) - keyscores(S, 'm', MK).mean(1, keepdims=True))
def combine(ids, X, P, wclip):
    B = V[[vix[i] for i in ids]]
    a, b = view(X, P), view(B, P_bge)
    return [z(wclip * x + (1 - wclip) * y) for x, y in zip(a, b)]
Fa, Da, Ma = combine(cid, CI, P_img, 0.6)
Fw, Dw, Mw = combine(tid, CT, P_txt, 0.5)
ids = cid + tid
np.savez_compressed('cache/feel.npz', ids=np.array(ids), F=np.vstack([Fa, Fw]).astype(np.float16), D=np.vstack([Da, Dw]).astype(np.float16),
    M=np.vstack([Ma, Mw]).astype(np.float16), FK=FK, MK=MK, DK=DK, nart=len(cid))
print('art', len(cid), 'writing', len(tid))
