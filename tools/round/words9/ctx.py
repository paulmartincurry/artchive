import sys,re; sys.path.insert(0,'/home/claude/r96'); from lib import *
id,ph=sys.argv[1],sys.argv[2]; n=int(sys.argv[3]) if len(sys.argv)>3 else 0; w=int(sys.argv[4]) if len(sys.argv)>4 else 1500
P=paras(load(id)); q=norm(ph)
for i,p in enumerate(P):
    if q in norm(p):
        for j in range(i,min(len(P),i+n+1)): print(f'[{j}]',re.sub(r'\s+',' ',P[j]).strip()[:w])
        print('---'); break
