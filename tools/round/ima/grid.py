import json,sys,subprocess,os
from PIL import Image,ImageDraw
D=json.load(open('det.json')); ids=sys.argv[2:]; os.makedirs('g',exist_ok=True)
N=3; C=600
for s in range(0,len(ids),9):
    sh=Image.new('RGB',(N*C,N*C),(60,60,60)); 
    for j,k in enumerate(ids[s:s+9]):
        im_=D[k]['images'][0]; f=f'g/{k}.jpg'
        if not os.path.exists(f): subprocess.run(['curl','-s','-m','60','-o',f,im_['iiif_url']+'/full/%5E!1000,1000/0/default.jpg'])
        im=Image.open(f).convert('RGB'); im.thumbnail((C-40,C-40)); d=ImageDraw.Draw(im); w,h=im.size
        for t in range(1,20):
            col=(255,0,0) if t%2==0 else (255,255,0)
            d.line([(w*t/20,0),(w*t/20,h)],fill=col,width=1); d.line([(0,h*t/20),(w,h*t/20)],fill=col,width=1)
        x=(j%N)*C+20; y=(j//N)*C+24; sh.paste(im,(x,y)); ImageDraw.Draw(sh).text((x,y-14),f'{k} {w}x{h}',fill=(255,255,255))
    sh.save(f'{sys.argv[1]}_{s}.jpg',quality=85)
