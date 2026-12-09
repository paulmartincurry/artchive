import sys,json,re
sys.path.insert(0,'/home/claude/r96'); from lib import *
W=int(sys.argv[2]) if len(sys.argv)>2 else 420
for gid,ph in json.load(open(sys.argv[1])):
    try: P=paras(load(gid))
    except Exception as e: print(gid,'NOFILE'); continue
    q=norm(ph); h=[(i,p) for i,p in enumerate(P) if q in norm(p)]
    if not h: print(f'## {gid} "{ph}" NONE'); continue
    for i,p in h[:2]:
        t=re.sub(r'\s+',' ',p).strip(); print(f'## {gid} [{i}] len {len(t)} :: {t[:W]}{" … "+t[-140:] if len(t)>W+140 else ""}')
