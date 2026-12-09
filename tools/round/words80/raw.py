import sys,re
sys.path.insert(0,'/home/claude/artchive/tools/round/words78'); import ob
from lib import norm
L=ob.L
for a in sys.argv[1:]:
    k=[i for i,l in enumerate(L) if norm(l).startswith(norm(a))][0]
    h=k
    while not re.match(r'\s*_\d+_?\._?',L[h]): h-=1
    r=ob.info(a)
    e=k; c=0
    while c<r['n']+3 and e<len(L):
        if L[e].strip(): c+=1
        e+=1
    print('=====',a); print('\n'.join(L[max(h-6,0):e]))
