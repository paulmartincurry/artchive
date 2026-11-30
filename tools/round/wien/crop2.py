import json,numpy as np,sys
from PIL import Image,ImageDraw
exec(open('crop.py').read().split('out={}')[0])
def run(i,passes,frac=0.18):
    im=Image.open(f'big/{i}.jpg').convert('RGB'); im.thumbnail((900,900)); a=np.asarray(im).astype(float); H0,W0,_=a.shape
    x0,y0,x1,y1=0,0,W0,H0
    for p in range(passes):
        sub=a[y0:y1,x0:x1]; b=once(sub,frac)
        if b==[0,0,sub.shape[1],sub.shape[0]]: break
        x0,y0,x1,y1=x0+b[0],y0+b[1],x0+b[2],y0+b[3]
    return [round(x0/W0,4),round(y0/H0,4),round(x1/W0,4),round(y1/H0,4)],im
L=['202769','556493','179769','81727','1477','42529','179807','84593','1469']
T_=180; sh=Image.new('RGB',(4*T_,len(L)*(T_+14)),(60,60,60)); d=ImageDraw.Draw(sh); V={}
for r,i in enumerate(L):
    for c,p in enumerate([0,1,2,4]):
        b,im=run(i,p); V[f'{i}:{p}']=b; W,H=im.size; cimg=im.crop((int(b[0]*W),int(b[1]*H),int(b[2]*W),int(b[3]*H))); cimg.thumbnail((T_-4,T_-4)); sh.paste(cimg,(c*T_+2,r*(T_+14)+2)); d.text((c*T_+2,r*(T_+14)+T_),f'{i} p{p}',fill=(255,255,0))
sh.save('cv.jpg'); json.dump(V,open('cv.json','w'))
