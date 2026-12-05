import json,sys
from PIL import Image,ImageDraw,ImageFont
O=json.load(open(sys.argv[1]));n=int(sys.argv[2]);per=48;C=8;S=220
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
for k in range(0,len(O),per):
  ch=O[k:k+per];im=Image.new('RGB',(C*S,((len(ch)+C-1)//C)*S),'black');d=ImageDraw.Draw(im)
  for j,i in enumerate(ch):
    t=Image.open(f'th/{i}.jpg');t.thumbnail((S-6,S-6));x,y=(j%C)*S,(j//C)*S
    im.paste(t,(x+(S-t.width)//2,y+(S-t.height)//2));d.text((x+4,y+2),str(k+j),fill='yellow',font=f,stroke_width=2,stroke_fill='black')
  im.save(f's{k//per}.jpg',quality=80)
print((len(O)+per-1)//per)
