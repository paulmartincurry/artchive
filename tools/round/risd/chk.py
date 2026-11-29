import json,sys,os,urllib.request
from PIL import Image,ImageDraw
p=json.load(open('pool.json'));pg=json.load(open('pages.json'))
ids=[]
for t in open('picks1.txt').read().split():
    if t not in ids: ids.append(t)
for i in ids:
    f=f'th/{i}.jpg'
    if not os.path.exists(f):
        u=pg[i]['ims'][0]['prev'];urllib.request.urlretrieve(u,f)
json.dump(ids,open('picks1.json','w'))
C=380;H=430
for s in range(0,len(ids),20):
    im=Image.new('RGB',(C*5,H*4),(30,30,30));d=ImageDraw.Draw(im)
    for j,i in enumerate(ids[s:s+20]):
        t=Image.open(f'th/{i}.jpg').convert('RGB');t.thumbnail((C-8,H-40))
        x=(j%5)*C;y=(j//5)*H;im.paste(t,(x+4,y+4))
        w=p[i];m=(w.get('primaryMaker') or '');m=m if isinstance(m,str) else m.get('name','')
        d.text((x+4,y+H-34),f"{i} {m[:30]}",fill='white');d.text((x+4,y+H-20),(w.get('title') or '')[:52],fill=(200,200,200))
    im.save(f'c_{s:03d}.jpg',quality=82)
print(len(ids))
