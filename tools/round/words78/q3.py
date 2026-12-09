import sys,json,re
sys.path.insert(0,'/home/claude/r96'); from lib import *
for gid,idx,ph,b,a in json.load(open(sys.argv[1])):
    P=paras(load(gid)); t=re.sub(r'\s+',' ',P[idx]).strip()
    S=re.split(r'(?<=[.!?;:])\s+',t); q=norm(ph)
    k=[i for i,s in enumerate(S) if q in norm(s)]
    if not k:
        j=norm(t).find(q); print(gid,idx,'PHRASE SPANS' if j>=0 else 'NOPHRASE',len(S)); k=[0]
    k=k[0]; print(f'## {gid} [{idx}] n={len(S)} k={k}: '+' | '.join(S[max(0,k-b):k+a+1]))
