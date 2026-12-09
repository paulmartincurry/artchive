import json,re,os
_s=open('/home/claude/artchive/data/works.js').read();WW={w['id']:w for w in json.loads(_s[_s.index('['):_s.rindex(']')+1])}
sq=lambda s: re.sub(r'\s+',' ',s).strip()
def put(b,N):
    out={};bad=0
    for k,(n,ev) in N.items():
        L=sq(open(f'src/{k}.txt').read()); P=sq(open(f'src/{k}.prov.txt').read()); E=[]
        for e in ev:
            if e.startswith('='):
                e=sq(e[1:]); 
                if e not in P and e not in L: print('MISS',k,e[:50]); bad+=1
                E.append(e); continue
            e=sq(e); i=L.find(e)
            if i<0: print('MISS',k,e[:50]); bad+=1; continue
            m=re.search(r'[.!?][”"\')]*(?=\s|$)',L[i+len(e):]); E.append(L[i:i+len(e)+(m.end() if m else len(L))])
        out[k]={'note':n,'ev':E,'src':WW[k]['sourceUrl']}
    json.dump(out,open(f'notes/{b}.json','w'),ensure_ascii=False,indent=1); print(b,len(out),'bad',bad)
