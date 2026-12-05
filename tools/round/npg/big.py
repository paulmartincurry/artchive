import json
from PIL import Image,ImageDraw,ImageFont
P={p['k']:p for p in json.load(open('pool1.json'))};C=json.load(open('picks.json'))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20);g=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
S=360;per=20;Cc=5
for k in range(0,len(C),per):
  ch=C[k:k+per];im=Image.new('RGB',(Cc*S,((len(ch)+Cc-1)//Cc)*(S+30)),'black');d=ImageDraw.Draw(im)
  for j,i in enumerate(ch):
    t=Image.open(f'm800/{i}.jpg');t.thumbnail((S-6,S-6));x,y=(j%Cc)*S,(j//Cc)*(S+30)
    im.paste(t,(x+(S-t.width)//2,y+(S-t.height)//2));d.text((x+4,y+2),str(k+j),fill='yellow',font=f,stroke_width=2,stroke_fill='black')
    p=P[i];d.text((x+4,y+S+2),p['t'][:55].encode('ascii','replace').decode(),fill='white',font=g);d.text((x+4,y+S+15),(p['dl'][:28]+' '+p['nm'][:30]+f" L{p['lab']}").encode('ascii','replace').decode(),fill='#aaa',font=g)
  im.save(f'b{k//per}.jpg',quality=82)
print((len(C)+per-1)//per)
