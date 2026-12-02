import re
import json,os,sys
lab={w['id']:w for w in json.load(open('lab.json'))}
done=set(json.load(open('done.json'))) if os.path.exists('done.json') else set()
L=[]
for f in os.listdir('cen/src'):
    if f.endswith('.m.txt') and os.path.getsize('cen/src/'+f)>150:
        i=f[:-6]
        tx=open('cen/src/'+f).read()
        if 'Margolies' in tx and not re.search(r'Photograph shows|demolished|Date based',tx): continue
        if i in lab and i not in done and not re.search(r'penning|Voorzijde|Keerzijde|For the latest information about this object|^This work is on display[^.]*\.\s*$',tx): L.append(lab[i])
L.sort(key=lambda w:-int(w.get('taste') or 0))
a,b=int(sys.argv[1]),int(sys.argv[2])
for w in L[a:b]:
    t=open(f"cen/src/{w['id']}.m.txt").read()
    lang=open(f"cen/src/{w['id']}.lang").read().strip() if os.path.exists(f"cen/src/{w['id']}.lang") else '?'
    print(f"## {w['id']} | {w['title']} | {w['artist']} | {w['dateLabel']} | {w['museum']} | {lang}\n{t[:1500]}\n")
print(len(L))
