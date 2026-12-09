import sys,re
sys.path.insert(0,'/home/claude/r96'); from lib import *
def scan(i,a,gap=2):
    L=load(i).split('\n'); st=[k for k,l in enumerate(L) if norm(l).startswith(norm(a))]
    print('#####',i,a,len(st))
    for n,k in enumerate(st,1):
        p=k-1
        while p>0 and not L[p].strip(): p-=1
        e=k; b=0; j=k
        while j<len(L)-1 and j<k+140:
            j+=1
            if L[j].strip(): e=j; b=0
            else:
                b+=1
                if b>=gap: break
        q=j
        while q<len(L)-1 and not L[q].strip(): q+=1
        nb=sum(1 for x in L[k:e+1] if x.strip())
        print(f'  sn={n} prev[{L[p].strip()[:40]}] lines={nb} last[{L[e].strip()[:60]}] next[{L[q].strip()[:40]}]')
import json
for i,a in json.load(open(sys.argv[1])): scan(i,a,int(sys.argv[2]) if len(sys.argv)>2 else 2)
