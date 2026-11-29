import json,sys
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
fin=json.load(open('fin.json')); idx=[int(x) for x in sys.argv[2:]]
W=520;cols=3;rows=(len(idx)+cols-1)//cols
S=Image.new('RGB',(cols*(W+20),rows*(W+30)),(60,0,60));d=ImageDraw.Draw(S)
for n,i in enumerate(idx):
    im=Image.open(f'full/{fin[i]}.jpg').convert('RGB');im.thumbnail((W,W))
    x0=(n%cols)*(W+20);y0=(n//cols)*(W+30)+14
    S.paste(im,(x0,y0));w,h=im.size
    for t in range(1,10):
        c=(255,255,0) if t==5 else (0,255,255)
        d.line([x0+w*t/10,y0,x0+w*t/10,y0+h],fill=c);d.line([x0,y0+h*t/10,x0+w,y0+h*t/10],fill=c)
    d.text((x0+2,y0-13),f'{i} {w}x{h}',fill=(255,255,0))
S.save(sys.argv[1],quality=88)
