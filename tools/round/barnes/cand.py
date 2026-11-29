import json,colorsys
from PIL import Image, ImageDraw
P=json.load(open('pool.json'))
def sat(k):
    try: im=Image.open(f'th/{k}.jpg').convert('RGB').resize((40,40))
    except Exception: return -1
    return sum(colorsys.rgb_to_hsv(r/255,g/255,b/255)[1]*max(r,g,b)/255 for r,g,b in im.getdata())/1600
BIG={'Pierre-Auguste Renoir':45,'William Glackens':16,'Charles Demuth':16,'Jules Pascin':8,'Unidentified artist':40,'Unidentified Maker':20}
by={}
for k,v in P.items():
    if int(v.get('endDate') or 0)>1930: continue
    by.setdefault(v['people'],[]).append((sat(k),k))
out=[]
order=sorted(by,key=lambda a:(a in BIG, a))
for a in order:
    x=sorted(by[a],reverse=True)
    if a in BIG: x=x[:BIG[a]]
    out+=[k for s,k in x if s>=0]
json.dump(out,open('cand.json','w')); print(len(out))
N=70
for s in range(0,len(out),N):
    sh=Image.new('RGB',(10*172,7*172),(20,20,20)); d=ImageDraw.Draw(sh)
    for j,k in enumerate(out[s:s+N]):
        im=Image.open(f'th/{k}.jpg').convert('RGB'); im.thumbnail((168,150)); v=P[k]
        x=(j%10)*172+2; y=(j//10)*172+2; sh.paste(im,(x+(168-im.width)//2,y)); d.text((x+2,y+154),f"{s+j} {v['people'].split()[-1][:11]} {v.get('endDate','')}",fill=(230,230,230))
    sh.save(f'c_{s:04d}.jpg',quality=78)
