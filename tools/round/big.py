import json,sys
from PIL import Image,ImageDraw
keep=json.load(open('keep.json')); T=json.load(open('trim.json')); a=int(sys.argv[1]); cols=5; cell=320; ids=keep[a:a+15]
S=Image.new('RGB',(cols*cell,3*cell),(18,18,18)); d=ImageDraw.Draw(S)
for k,i in enumerate(ids):
    im=Image.open(f'm800/{i}.jpg').convert('RGB'); w,h=im.size; b=T[i]['box']; im=im.crop((int(b[0]*w),int(b[1]*h),int(b[2]*w),int(b[3]*h))); im.thumbnail((cell-6,cell-18))
    S.paste(im,((k%cols)*cell+(cell-im.size[0])//2,(k//cols)*cell+16)); d.text(((k%cols)*cell+4,(k//cols)*cell+2),f'{a+k}',fill=(255,255,0))
S.save(f'b_{a}.jpg',quality=82)
