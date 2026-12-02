import json,sys,os
lab={w['id']:w for w in json.load(open('/home/claude/w8/lab.json'))}
def put(b,N,wd='/home/claude/w8/h'):
    out={}
    for k,(n,ev,*s) in N.items():
        out[k]={'note':n,'ev':ev,'src':s[0] if s else lab[k]['sourceUrl']}
    json.dump(out,open(f'{wd}/notes/{b}.json','w'),ensure_ascii=False,indent=1)
    d=set(json.load(open('/home/claude/w8/done.json'))) if os.path.exists('/home/claude/w8/done.json') else set()
    json.dump(sorted(d|set(N)),open('/home/claude/w8/done.json','w'))
def skip(ids):
    d=set(json.load(open('/home/claude/w8/done.json'))) if os.path.exists('/home/claude/w8/done.json') else set()
    json.dump(sorted(d|set(ids)),open('/home/claude/w8/done.json','w'))
