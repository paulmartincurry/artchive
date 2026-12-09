import sys,json,re
sys.path.insert(0,'/home/claude/r96'); from lib import *
for gid,ph,*w in json.load(open(sys.argv[1])):
    P=paras(load(gid)); q=norm(ph); h=[(i,p) for i,p in enumerate(P) if q in norm(p)]
    if not h: print('##',gid,ph,'NONE'); continue
    i,p=h[0]; t=re.sub(r'\s+',' ',p).strip(); W=w[0] if w else 700
    k=t.lower().find(ph.lower()[:25]); k=max(0,k)
    a=max(0,k-W//2) if len(t)>2*W else 0
    print(f'## {gid} [{i}] ({len(t)}) @{k}: {t[a:a+2*W] if len(t)>2*W else t}')
    if len(w)>1:
        for j in range(1,w[1]+1): print('   +',re.sub(r'\s+',' ',P[i+j]).strip()[:600])
