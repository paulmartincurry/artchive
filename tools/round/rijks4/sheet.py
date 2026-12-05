import json,sys
from PIL import Image,ImageDraw
ids=json.load(open(sys.argv[1])); out=sys.argv[2]
W,H=8,6; cw,ch=240,240
im=Image.new('RGB',(W*cw,H*ch),(20,20,20)); d=ImageDraw.Draw(im)
for k,i in enumerate(ids[:W*H]):
    try: t=Image.open(f'th/{i}.jpg').convert('RGB'); t.thumbnail((cw-6,ch-24))
    except Exception: continue
    x,y=(k%W)*cw,(k//W)*ch; im.paste(t,(x+3,y+3)); d.text((x+4,y+ch-18),str(k),fill=(255,255,0))
im.save(out,quality=80)
