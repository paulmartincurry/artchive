import json,csv,sys,re,html
L=json.load(open('ngaprov.json'))
done=set(json.load(open('/home/claude/w8/done.json')))
P={r['objectid']:r for r in csv.DictReader(open('/root/src/nga/data/objects.csv',encoding='utf-8'))}
s=open('/home/claude/artchive/data/works.js').read();W={w['id']:w for w in json.loads(s[s.index('['):s.rindex(']')+1])}
L=[x for x in L if x[1] not in done and not (W[x[1]].get('note') or '').strip()]
a,b=int(sys.argv[1]),int(sys.argv[2]); print(len(L),'left')
def cl(t): return re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',html.unescape(t))).strip()
for t,i,o,n in L[a:b]:
    w=W[i];pt=cl(P[o]['provenancetext'])
    open(f'src/{i}.prov.txt','w').write(pt)
    print(f"## {i} | {w['title']} | {w['artist']} | {w.get('dateLabel')}\n  {pt[:int(sys.argv[3]) if len(sys.argv)>3 else 900]}")
