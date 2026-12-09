import json,os,sys
a,b=int(sys.argv[1]),int(sys.argv[2])
ids=json.load(open('ids.json'))
s=open('/home/claude/artchive/data/works.js').read(); W={w['id']:w for w in json.loads(s[s.index('['):s.rindex(']')+1])}
for v,m in ids[a:b]:
    if not os.path.exists(f'src/{v}.txt'): print('##',v,'NOT LOADED'); continue
    w=W[v]; L=open(f'src/{v}.txt').read(); P=open(f'src/{v}.prov.txt').read()
    if P.startswith('$'): P=''
    print(f"## {v} | {w['title']} | {w['artist']} | {w['dateLabel']}\nL: {L}\nP: {P[:300]}")
