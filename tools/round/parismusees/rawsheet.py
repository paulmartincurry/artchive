import sys,glob,json
from PIL import Image,ImageDraw
fs=sys.argv[2:] or sorted(glob.glob('raw/*.jpg'))
cols=6;W=300
ims=[]
for f in fs:
    im=Image.open(f).convert('RGB'); im.thumbnail((W,W)); ims.append((f.split('/')[-1][:-4],im))
rows=(len(ims)+cols-1)//cols
S=Image.new('RGB',(cols*W,rows*(W+18)),'black'); d=ImageDraw.Draw(S)
for k,(n,im) in enumerate(ims):
    x=(k%cols)*W;y=(k//cols)*(W+18); S.paste(im,(x+(W-im.width)//2,y+(W-im.height)//2)); d.text((x+4,y+W+2),n,fill='white')
S.save(sys.argv[1],quality=85)
