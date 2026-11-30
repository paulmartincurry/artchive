import json,sys
from PIL import Image,ImageDraw
recs=json.load(open(sys.argv[1])); d=sys.argv[2]; out=sys.argv[3]; drop=set(sys.argv[4].split(',')) if len(sys.argv)>4 else set()
R=[o for o in recs if str(o['k']) not in drop]
C,T=10,230
rows=(len(R)+C-1)//C
sh=Image.new('RGB',(C*T,rows*(T+16)),(30,30,30)); dr=ImageDraw.Draw(sh)
for i,o in enumerate(R):
    im=Image.open(f"{d}/{o['k']}.jpg").convert('RGB'); im.thumbnail((T-6,T-6))
    x=(i%C)*T; y=(i//C)*(T+16); sh.paste(im,(x+3,y+3)); dr.text((x+3,y+T),f"{o['k']}",fill=(255,255,0))
sh.save(out,quality=80); print(len(R))
