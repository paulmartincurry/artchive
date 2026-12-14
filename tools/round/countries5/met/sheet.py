import sys,json
from PIL import Image,ImageDraw
def sheet(items,out,cols=6,cell=250,lab=18):
    rows=(len(items)+cols-1)//cols
    S=Image.new('RGB',(cols*cell,rows*(cell+lab)),(20,20,20)); D=ImageDraw.Draw(S)
    for i,(label,path) in enumerate(items):
        x=(i%cols)*cell; y=(i//cols)*(cell+lab)
        try:
            im=Image.open(path).convert('RGB'); im.thumbnail((cell-6,cell-6)); S.paste(im,(x+(cell-im.width)//2,y+lab+(cell-im.height)//2))
        except Exception as e: D.text((x+4,y+40),'ERR',fill=(255,0,0))
        D.text((x+4,y+3),label[:38],fill=(255,255,120))
    S.save(out,quality=85)
