import json,sys
from PIL import Image,ImageDraw
ids=json.load(open('final.json')); a,b=int(sys.argv[1]),int(sys.argv[2]); ids=ids[a:b]
W=400; cols=4; rows=(len(ids)+cols-1)//cols
S=Image.new('RGB',(cols*W,rows*(W+16)),(30,30,30)); d=ImageDraw.Draw(S)
for n,i in enumerate(ids):
    im=Image.open(f'm800/{i}.jpg').convert('RGB'); im.thumbnail((W-8,W-8))
    x=(n%cols)*W; y=(n//cols)*(W+16)
    S.paste(im,(x+4,y+16)); d.text((x+4,y+2),f'{a+n} {i}',fill=(255,255,0))
S.save(sys.argv[3],quality=85)
