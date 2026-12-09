import sys,re,json
sys.path.insert(0,'/home/claude/r96'); from lib import *
sys.path.insert(0,'/home/claude/artchive/tools/round/words78'); import ob
L=ob.L
s=open('/home/claude/artchive/data/works.js').read(); d=json.loads(s[s.index('['):s.rindex(']')+1])
T=[(w['id'],norm((w.get('hook') or '')+' '+(w.get('fullText') or '')+' '+(w.get('olderText') or ''))) for w in d if w['id'].startswith('LIT')]
TT=' '.join(t for _,t in T)
out=[]
heads=[k for k,l in enumerate(L) if re.match(r'\s*_\d+_?\._? _',l)]
for h in heads:
    k=h+1
    # first verse line: first nonblank line after heading that isn't a subtitle (indented more?) take first nonblank after a blank
    while k<len(L) and L[k].strip(): k+=1
    while k<len(L) and not L[k].strip(): k+=1
    a=L[k].strip()
    if len(norm(a))<8: continue
    try: r=ob.info(a)
    except Exception as e: continue
    if not r: continue
    on = norm(a) in TT
    out.append(dict(num=L[h].strip(),a=a,author=r['author'],dates=r['dates'],n=r['n'],last=r['last'],on=on,title=r['title']))
json.dump(out,open('all.json','w'),ensure_ascii=False,indent=0)
print(len(out),sum(1 for o in out if o['on']))
