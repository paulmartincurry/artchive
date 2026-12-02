import sys,os,json; sys.path.insert(0,'.'); from lab import A
W={w['id']:w for w in A}
host=sys.argv[1]; a,b=int(sys.argv[2]),int(sys.argv[3]); mn=int(sys.argv[4]) if len(sys.argv)>4 else 150
done=set(json.load(open('/home/claude/w8/done.json'))) if os.path.exists('/home/claude/w8/done.json') else set()
xs=[w for w in A if host in (w.get('sourceUrl') or '') and w.get('itemType')=='art' and not (w.get('note') or '').strip() and w['id'] not in done
    and os.path.exists(f"src/{w['id']}.m.txt") and len(open(f"src/{w['id']}.m.txt").read())>mn]
xs.sort(key=lambda w:-(w.get('taste') or 0)); print(len(xs))
for w in xs[a:b]:
    print(f"\n### {w['id']} | {w['title']} | {w['artist']} | {w.get('dateLabel')} | {w.get('medium','')}")
    print(open(f"src/{w['id']}.m.txt").read()[:1500])
