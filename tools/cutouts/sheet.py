import json,sys,os,io,urllib.request,cv2,numpy as np
from PIL import Image,ImageDraw
D='/home/claude/cut2/'
raw=json.load(open(D+'cuts_raw.json'));pool={p['id']:p['u'] for p in json.load(open(D+'pool.json'))}
def thumb(i):
    for f in (D+'sm/'+i+'.jpg',D+'th/'+i+'.jpg'):
        if os.path.exists(f): return Image.open(f).convert('RGB')
    u=pool[i]
    if u.startswith('images/'): u='https://www.paulmartincurry.com/artchive/'+u
    r=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'artchive-cut/1.0'}),timeout=40).read()
    im=Image.open(io.BytesIO(r)).convert('RGB');im.thumbnail((200,200));im.save(D+'th/'+i+'.jpg');return im
ids=[i for i,v in raw.items() if v['ok']==int(sys.argv[2] if len(sys.argv)>2 else 1)]
a=int(sys.argv[1]);ids=ids[a:a+48]
S=200;sheet=Image.new('RGB',(8*S,6*(S+14)),(70,70,70));dr=ImageDraw.Draw(sheet)
for k,i in enumerate(ids):
    try: im=thumb(i)
    except Exception as e: print('x',i,e);continue
    w,h=im.size;m=Image.new('L',(w,h),0);md=ImageDraw.Draw(m)
    # evenodd via xor of polygons
    acc=np.zeros((h,w),np.uint8)
    for p in raw[i]['p']:
        t=Image.new('L',(w,h),0);ImageDraw.Draw(t).polygon([(p[j]*w/1000,p[j+1]*h/1000) for j in range(0,len(p),2)],fill=1);acc^=np.array(t)
    m=Image.fromarray(acc*255)
    bg=Image.new('RGB',(w,h),(128,128,128));bg.paste(im,(0,0),m)
    x=(k%8)*S;y=(k//8)*(S+14);sheet.paste(bg,(x+(S-w)//2,y+(S-h)//2))
    dr.text((x+3,y+S),f'{k} {i}',fill=(255,255,255))
sheet.save(sys.argv[3] if len(sys.argv)>3 else D+'sheets/ok.jpg',quality=80)
