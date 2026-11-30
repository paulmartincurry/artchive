import json,re,os,urllib.request,concurrent.futures as cf,collections,numpy as np
from PIL import Image,ImageDraw
a=json.load(open('all.json'))
P=[]
for x in a:
    if x.get('genre')!='Malerei' or not x.get('image') or 'CC-BY-SA' not in x['image']['url']: continue
    att=' '.join(ar.get('attribution','') for ar in x.get('artists',[]))
    if re.search(r'Kopie|nach|Nachfolger|Nachahmer|Fälschung',att,re.I): continue
    ys=[int(y) for y in re.findall(r'1[2-9]\d\d',x.get('date') or '')]
    if not ys or max(ys)>1930 or max(ys)-min(ys)>40: continue
    m=(x.get('artistInfo') or {}).get('fullName','?')
    if re.search(r'^(Deutsch|Niederländisch|Italienisch|Flämisch|Französisch|Unbekannt|Münchner)',m): pass
    P.append(dict(id=x['id'],t=x['title'],m=m,att=att,date=x['date'],th=x['image']['url'],url=x['url'],ar=x['image'].get('aspectRatio'),dep=x.get('department'),loc=x.get('locationCode'),room=x.get('room','')))
os.makedirs('th',exist_ok=True)
def g(p):
    f=f"th/{p['id']}.jpg"
    if os.path.exists(f) and os.path.getsize(f)>1500: return 1
    try: open(f,'wb').write(urllib.request.urlopen(p['th'],timeout=60).read()); return 1
    except Exception: return 0
with cf.ThreadPoolExecutor(8) as ex: ok=sum(ex.map(g,P))
sc=[]
for p in P:
    try:
        im=Image.open(f"th/{p['id']}.jpg").convert('RGB'); im.thumbnail((96,96)); A=np.asarray(im).astype(float)
        r,gg,b=A[...,0],A[...,1],A[...,2]; rg=r-gg; yb=0.5*(r+gg)-b
        col=np.sqrt(rg.std()**2+yb.std()**2)+0.3*np.sqrt(rg.mean()**2+yb.mean()**2)
        s=col+0.5*A.mean(axis=2).std()-(30 if A.mean()<45 else 0)+ (15 if p['room'] and 'Depot' not in p['room'] else 0)
    except Exception: continue
    sc.append((s,p['id']))
sc.sort(reverse=True); per=collections.Counter(); order=[]; PK={p['id']:p for p in P}
for s,i in sc:
    m=PK[i]['m']
    if per[m]>=int(os.environ.get('CAP','12')): continue
    per[m]+=1; order.append(i)
order=order[:int(os.environ.get('LIM','1152'))]
json.dump({'pool':P,'order':order},open('order.json','w'),ensure_ascii=False)
C,R,T=12,8,150
for n in range(0,len(order),C*R):
    sh=Image.new('RGB',(C*T,R*(T+14)),(30,30,30)); d=ImageDraw.Draw(sh)
    for j,i in enumerate(order[n:n+C*R]):
        im=Image.open(f'th/{i}.jpg').convert('RGB'); im.thumbnail((T-4,T-4))
        x0=(j%C)*T; y0=(j//C)*(T+14); sh.paste(im,(x0+2,y0+2)); d.text((x0+2,y0+T),str(n+j),fill=(255,255,0))
    sh.save(f'sh_{n//(C*R):02d}.jpg',quality=80)
print(len(P),ok,len(order))
