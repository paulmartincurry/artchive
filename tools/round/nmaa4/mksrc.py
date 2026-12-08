import json,re,os,html
RD='/home/claude/r185'; OUT='/home/claude/r186/src'; os.makedirs(OUT,exist_ok=True)
R=json.load(open(f'{RD}/nmaa.json')); IX={x['content']:i for i,r in enumerate(R) for x in r['content']['freetext'].get('identifier',[])}
s=open('/home/claude/artchive/data/works.js').read(); d=json.loads(s[s.index('['):s.rindex(']')+1])
for w in d:
    if w.get('grow')!='nmaa4': continue
    acc=re.search(r'object/([^/]+)/',w['sourceUrl']).group(1)
    k=IX[acc]
    ft=R[k]['content']['freetext']
    clean=lambda t: html.unescape(re.sub(r'<.*?>','',t)).strip()
    txt='\n\n'.join(f"{x['label']}: {clean(x['content'])}" for f in ('notes',) for x in ft.get(f,[]))
    m='\n'.join([f"Title: {w['title']}"]+[f"{x['label']}: {clean(x['content'])}" for f in ('name','date','physicalDescription','place','creditLine','objectType') for x in ft.get(f,[])])
    open(f'{OUT}/{w["id"]}.txt','w').write(txt); open(f'{OUT}/{w["id"]}.m.txt','w').write(m)
    print(w['id'],len(txt))
