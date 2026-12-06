import json,sys
from PIL import Image,ImageDraw
r=json.load(open('rank.json')); a,b=int(sys.argv[1]),int(sys.argv[2])
P={x['id']:x for x in json.load(open('cand.json'))}
ids=r[a:b]; W,H=220,220; cols=8
for k in range(0,len(ids),48):
  ch=ids[k:k+48]; im=Image.new('RGB',(cols*W,((len(ch)+cols-1)//cols)*H))
  d=ImageDraw.Draw(im)
  for j,i in enumerate(ch):
    try: t=Image.open(f'th/{i}.jpg').convert('RGB'); t.thumbnail((W-6,H-24))
    except: continue
    x,y=(j%cols)*W,(j//cols)*H; im.paste(t,(x+3,y+20)); d.text((x+3,y+3),f"{a+k+j} {P[i]['artwork_type_title'][:14]}",fill=(255,255,0))
  im.save(f's{a+k}.jpg',quality=80)
