import json,sys
sys.path.insert(0,'/home/claude/w10')
import importlib.util as _u;_s=_u.spec_from_file_location('w10put','/home/claude/w10/put.py');_m=_u.module_from_spec(_s);_s.loader.exec_module(_m);puth,skip,WW=_m.puth,_m.skip,_m.WW
import re
def P(b,N):
    # normalise: check evidence exists after whitespace collapse; replace by exact source span
    out={}
    for k,(n,ev) in N.items():
        t=open(f'src/{k}.m.txt').read()
        fixed=[]
        for e in ev:
            if e in t: fixed.append(e); continue
            pat=r'\s+'.join(re.escape(x) for x in e.split())
            m=re.search(pat,t)
            if not m: raise SystemExit(f'{k}: not found: {e[:60]}')
            fixed.append(m.group(0))
        out[k]=(n,fixed)
    puth(b,out)
