import json
from PIL import Image,ImageDraw,ImageFont
P={p['id']:p for p in json.load(open('pool.json'))};C=json.load(open('cand.json'))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20,layout_engine=ImageFont.Layout.BASIC);g=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12,layout_engine=ImageFont.Layout.BASIC)
S=360;per=20;Cc=5
for k in range(0,len(C),per):
  ch=C[k:k+per];im=Image.new('RGB',(Cc*S,((len(ch)+Cc-1)//Cc)*(S+30)),'black');d=ImageDraw.Draw(im)
  for j,i in enumerate(ch):
    t=Image.open(f'th/{i}.jpg');t.thumbnail((S-6,S-6));x,y=(j%Cc)*S,(j//Cc)*(S+30)
    im.paste(t,(x+(S-t.width)//2,y+(S-t.height)//2));d.text((x+4,y+2),str(k+j),fill='yellow',font=f,stroke_width=2,stroke_fill='black')
    d.text((x+4,y+S+2),P[i]['title'][:55].encode('ascii','replace').decode(),fill='white',font=g);d.text((x+4,y+S+15),((P[i]['date'] or '')[:30]+' '+(P[i]['creators'][0]['description'][:30] if P[i]['creators'] else '')).encode('ascii','replace').decode(),fill='#aaa',font=g)
  im.save(f'b{k//per}.jpg',quality=82)
