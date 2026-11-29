import json,sys,os
sys.path.insert(0,'/home/claude/r59'); from ann import *
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
fin=json.load(open('fin.json')); os.makedirs('out',exist_ok=True); H={}
for k in sorted(A):
    key=fin[k]; im=Image.open(f'full/{key}.jpg').convert('RGB'); W,Hh=im.size
    if k in CROP:
        x0,y0,x1,y1=CROP[k]; im=im.crop((int(W*x0),int(Hh*y0),int(W*x1),int(Hh*y1)))
    cw,ch=im.size; im.thumbnail((1600,1600)); im.save(f'out/{key[6:]}.jpg',quality=84,optimize=True)
    H[key]={'full':[W,Hh],'crop':[cw,ch],'out':list(im.size)}
json.dump(H,open('host.json','w')); print(len(H), sum(os.path.getsize('out/'+f) for f in os.listdir('out'))//1024,'KB', min(min(v['crop']) for v in H.values()))
from PIL import ImageDraw
ks=sorted(A)
for s in range(0,len(ks),48):
    S=Image.new('RGB',(8*200,6*200),(60,0,60)); d=ImageDraw.Draw(S)
    for n,k in enumerate(ks[s:s+48]):
        im=Image.open(f'out/{fin[k][6:]}.jpg'); im.thumbnail((192,180)); S.paste(im,((n%8)*200+4,(n//8)*200+16)); d.text(((n%8)*200+3,(n//8)*200+2),str(k),fill=(255,255,0))
    S.save(f'f_{s}.jpg',quality=85)
