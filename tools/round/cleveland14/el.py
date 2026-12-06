import json,re,sys
from PIL import Image,ImageDraw,ImageFont
rk=json.load(open('/home/claude/r138/rk.json'))
pool={p['id']:p for p in json.load(open('/home/claude/r100/pool.json'))}
used=set()
for r in ('r138','r139','r141','r142','r143','r144','r145'): used|=set(json.load(open(f'/home/claude/{r}/pickids.json')))
src=open('/home/claude/artchive/data/works.js').read()
accs=set(re.findall(r'clevelandart\.org/art/([0-9A-Za-z.]+)',src))
pre=set('.'.join(a.split('.')[:2]) for a in accs)
skipacc=('1962.279','1998.78','1964.150','1973.70','1958.206','1983.3','1980.238','1976.62','2015.86','2003.113','1952.296','1969.127','1983.19','1948.124','1976.95','1972.10','1976.11','1960.193')
a,b=int(sys.argv[1]),int(sys.argv[2])
el=[]
for i in range(a,b):
  p=pool[rk[i]];acc=p['acc'];par='.'.join(acc.split('.')[:2])
  if rk[i] in used or acc in accs or par in pre or par in skipacc: continue
  el.append(i)
print(len(el))
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18)
for k in range(0,len(el),48):
  S=Image.new('RGB',(8*220,6*220));d=ImageDraw.Draw(S)
  for j,i in enumerate(el[k:k+48]):
    try: im=Image.open(f'/home/claude/r138/th/{rk[i]}.jpg').convert('RGB')
    except Exception: continue
    im.thumbnail((214,214));x,y=(j%8)*220,(j//8)*220;S.paste(im,(x+(220-im.width)//2,y+(220-im.height)//2))
    d.text((x+3,y+2),str(i),fill='yellow',font=font,stroke_width=2,stroke_fill='black')
  S.save(f'e{a}_{k//48}.jpg',quality=80)
