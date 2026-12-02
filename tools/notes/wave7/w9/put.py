import json,sys,os,urllib.parse
sys.path.insert(0,'/home/claude/w8')
from mlib import clean
lab={w['id']:w for w in json.load(open('/home/claude/w8/lab2.json'))}
D='/home/claude/w8/done.json'
def wurl(t): return 'https://en.wikipedia.org/wiki/'+urllib.parse.quote(t.replace(' ','_'))
def prep(ids):
    for i in ids:
        t=lab[i]['makerWiki']; open(f'src/{i}.txt','w').write(clean(open('/home/claude/w8/mk/'+t.replace('/','_')+'.wt').read()))
def put(b,N):
    prep(N.keys()); out={}
    for k,(n,ev,*s) in N.items():
        out[k]={'note':n,'ev':ev,'src':s[0] if s else wurl(lab[k]['makerWiki'])}
    json.dump(out,open(f'notes/{b}.json','w'),ensure_ascii=False,indent=1)
    skip(list(N))
def skip(ids):
    d=json.load(open(D)); d=list(set(d)|set(ids)); json.dump(d,open(D,'w'))
_s=open('/home/claude/artchive/data/works.js').read();WW={w['id']:w for w in json.loads(_s[_s.index('['):_s.rindex(']')+1])}
def putn(b,N):
    out={}
    for k,(n,ev) in N.items(): out[k]={'note':n,'ev':ev,'src':WW[k]['sourceUrl']}
    json.dump(out,open(f'notes/{b}.json','w'),ensure_ascii=False,indent=1); skip(list(N))
