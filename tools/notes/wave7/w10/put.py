import json,sys
sys.path.insert(0,'/home/claude/w9')
D='/home/claude/w8/done.json'
_s=open('/home/claude/artchive/data/works.js').read();WW={w['id']:w for w in json.loads(_s[_s.index('['):_s.rindex(']')+1])}
def skip(ids):
    d=json.load(open(D)); d=list(set(d)|set(ids)); json.dump(d,open(D,'w'))
def puth(b,N):
    out={k:{'note':n,'ev':ev,'src':WW[k]['sourceUrl']} for k,(n,ev) in N.items()}
    json.dump(out,open(f'notes/{b}.json','w'),ensure_ascii=False,indent=1); skip(list(N))
