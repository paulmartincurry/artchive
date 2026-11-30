"""CLIP dedupe of the new works in <vis>/img against the whole site. Run after embed.mjs.
python3 tools/round/dedupe.py [threshold]"""
import json,sys,os,numpy as np
th=float(sys.argv[1]) if len(sys.argv)>1 else 0.92
C='/home/claude/artchive/tools/search/cache'
ids=json.load(open(f'{C}/clip_ids.json')); q=np.frombuffer(open(f'{C}/clip.bin','rb').read(),dtype=np.int8).reshape(-1,512).astype(np.float32)/127
q/=np.linalg.norm(q,axis=1,keepdims=True)+1e-9
emb=json.load(open('/home/claude/vis/emb.json'))
new=sorted(f[:-4] for f in os.listdir('/home/claude/vis/img') if f.endswith('.jpg'))
s=open('/home/claude/artchive/data/works.js').read(); W={w['id']:w for w in json.loads(s[s.index('['):s.rindex(']')+1])}
newset=set(new); keep=[i for i,x in enumerate(ids) if x not in newset]
Q=q[keep]; K=[ids[i] for i in keep]
V=np.array([emb[i] for i in new],dtype=np.float32); V/=np.linalg.norm(V,axis=1,keepdims=True)
S=V@Q.T; Sn=V@V.T; np.fill_diagonal(Sn,0)
for j,i in enumerate(new):
    k=int(S[j].argmax())
    if S[j,k]>=th: print(f'{S[j,k]:.3f} {i} {W[i]["title"][:40]} | {K[k]} {W.get(K[k],{}).get("title","?")[:40]} ({W.get(K[k],{}).get("artist","?")[:20]})')
    m=int(Sn[j].argmax())
    if Sn[j,m]>=0.95 and j<m: print(f'  within {Sn[j,m]:.3f} {i} / {new[m]}')
print('max',float(S.max()))
