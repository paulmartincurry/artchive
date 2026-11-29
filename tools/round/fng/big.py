import json,sys
from PIL import Image,ImageDraw
keep=json.load(open('keep.json')); a=int(sys.argv[1]); b=int(sys.argv[2]); cols=6; cell=266
ids=keep[a:b]; rows=(len(ids)+cols-1)//cols
S=Image.new('RGB',(cols*cell,rows*cell),(60,0,60)); d=ImageDraw.Draw(S)
for n,k in enumerate(ids):
    try: im=Image.open(f'l/{k}.jpg').convert('RGB')
    except Exception: continue
    im.thumbnail((cell-8,cell-18)); S.paste(im,((n%cols)*cell+4,(n//cols)*cell+15)); d.text(((n%cols)*cell+3,(n//cols)*cell+2),str(a+n),fill=(255,255,0))
S.save(f'b_{a}.jpg',quality=85)
