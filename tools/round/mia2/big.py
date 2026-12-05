import json,sys
from PIL import Image,ImageDraw,ImageFont
ids=[int(x) for x in sys.argv[2].split(',')]
W,H=300,300;cols=6;rows=(len(ids)+cols-1)//cols
S=Image.new('RGB',(cols*W,rows*H));d=ImageDraw.Draw(S)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',20,layout_engine=ImageFont.Layout.BASIC)
for k,i in enumerate(ids):
  try:
    im=Image.open(f'th/{i}.jpg').convert('RGB');im.thumbnail((W-6,H-6))
    S.paste(im,((k%cols)*W+3,(k//cols)*H+3))
  except Exception as e: pass
  d.text(((k%cols)*W+5,(k//cols)*H+3),str(i),fill='yellow',font=f)
S.save(sys.argv[1],quality=85)
