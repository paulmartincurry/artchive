import json,os,sys,re,urllib.request,urllib.parse,concurrent.futures as cf,collections,numpy as np
from PIL import Image,ImageDraw
src,tag=sys.argv[1],sys.argv[2]   # holder json, short tag
excl=re.compile(sys.argv[3],re.I) if len(sys.argv)>3 and sys.argv[3] else None
a=json.load(open(src))
P=[]
for k,x in enumerate(a):
    if not x.get('edmIsShownBy'): continue
    types=' '.join(sum((v for v in x.get('dcTypeLangAware',{}).values()),[]))
    if excl and excl.search(types+' '+x['title'][0]): continue
    inc=os.environ.get('INC')
    if inc and not re.search(inc,types,re.I): continue
    y=(x.get('year') or [''])[0]
    if y.isdigit() and int(y)>1930: continue
    P.append(dict(k=k,eid=x['id'],t=x['title'][0],m=(x.get('dcCreator') or ['?'])[0],u=x['edmIsShownBy'][0],y=y,types=types))
os.makedirs(f'th_{tag}',exist_ok=True)
def g(p):
    f=f"th_{tag}/{p['k']}.jpg"
    if os.path.exists(f) and os.path.getsize(f)>1500: return 1
    try:
        u='https://api.europeana.eu/thumbnail/v2/url.json?'+urllib.parse.urlencode({'uri':p['u'],'type':'IMAGE','size':'w200'})
        open(f,'wb').write(urllib.request.urlopen(u,timeout=60).read()); return 1
    except Exception: return 0
with cf.ThreadPoolExecutor(8) as ex: ok=sum(ex.map(g,P))
sc=[]
for p in P:
    f=f"th_{tag}/{p['k']}.jpg"
    try:
        im=Image.open(f).convert('RGB'); im.thumbnail((96,96)); A=np.asarray(im).astype(float)
        if min(im.size)<20: continue
        r,gg,b=A[...,0],A[...,1],A[...,2]; rg=r-gg; yb=0.5*(r+gg)-b
        col=np.sqrt(rg.std()**2+yb.std()**2)+0.3*np.sqrt(rg.mean()**2+yb.mean()**2)
        s=col+0.5*A.mean(axis=2).std()-(30 if A.mean()<45 else 0)
    except Exception: continue
    sc.append((s,p['k']))
sc.sort(reverse=True)
cap=int(os.environ.get('CAP','25')); per=collections.Counter(); order=[]
PK={p['k']:p for p in P}
for s,k in sc:
    m=PK[k]['m']
    if per[m]>=cap: continue
    per[m]+=1; order.append(k)
lim=int(os.environ.get('LIM','2000')); order=order[:lim]
json.dump({'pool':P,'order':order},open(f'{tag}_order.json','w'),ensure_ascii=False)
C,R,T=12,8,150
for n in range(0,len(order),C*R):
    sh=Image.new('RGB',(C*T,R*(T+14)),(30,30,30)); d=ImageDraw.Draw(sh)
    for j,k in enumerate(order[n:n+C*R]):
        im=Image.open(f'th_{tag}/{k}.jpg').convert('RGB'); im.thumbnail((T-4,T-4))
        x0=(j%C)*T; y0=(j//C)*(T+14); sh.paste(im,(x0+2,y0+2)); d.text((x0+2,y0+T),str(n+j),fill=(255,255,0))
    sh.save(f'sh_{tag}_{n//(C*R):02d}.jpg',quality=80)
print(len(P),ok,len(order))
