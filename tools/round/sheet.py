import json,sys
from PIL import Image,ImageDraw
ids=json.load(open(sys.argv[1])); a=int(sys.argv[2]); b=int(sys.argv[3]); out=sys.argv[4]
ids=ids[a:b]; cols=8; cell=200; rows=(len(ids)+cols-1)//cols
S=Image.new('RGB',(cols*cell,rows*cell),(18,18,18)); d=ImageDraw.Draw(S)
for k,pid in enumerate(ids):
    try: im=Image.open(f'th/{pid}.jpg').convert('RGB')
    except Exception: continue
    im.thumbnail((cell-6,cell-18)); S.paste(im,((k%cols)*cell+(cell-im.size[0])//2,(k//cols)*cell+16)); d.text(((k%cols)*cell+4,(k//cols)*cell+2),f'{a+k}',fill=(255,255,0))
S.save(out,quality=80)
