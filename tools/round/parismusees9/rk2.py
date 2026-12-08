import json,sys,os,re,statistics as st
from PIL import Image
tg=set(sys.argv[2].split(',')); out=sys.argv[1]
s=open('/home/claude/artchive/data/works.js',encoding='utf8').read()
have=set(re.findall(r'parismuseescollections\.paris\.fr(/fr/[^"#?]+)',s))
res=[];seen=set()
for l in open('tiles.jsonl'):
    r=json.loads(l)
    if r['target'] not in tg or r['node'] in seen or r['url'] in have: continue
    seen.add(r['node']); fn=f'th/{r["node"]}.jpg'
    if not os.path.exists(fn): continue
    try: im=Image.open(fn).convert('RGB')
    except Exception: continue
    im.thumbnail((100,100)); px=list(im.getdata())
    rg=[abs(p[0]-p[1]) for p in px]; yb=[abs((p[0]+p[1])/2-p[2]) for p in px]
    r['score']=(st.pstdev(rg)**2+st.pstdev(yb)**2)**.5+.3*(st.mean(rg)**2+st.mean(yb)**2)**.5
    res.append(r)
res.sort(key=lambda r:-r['score']); json.dump(res,open(out,'w'),ensure_ascii=False); print(len(res))
