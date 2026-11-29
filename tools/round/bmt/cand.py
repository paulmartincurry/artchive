import json,colorsys
from PIL import Image, ImageDraw
d=json.load(open('list.json'))
def score(k):
    try: im=Image.open(f'th/{k}.jpg').convert('RGB').resize((40,40))
    except Exception: return None
    px=list(im.getdata()); s=0; pale=0
    for r,g,b in px:
        h,ss,vv=colorsys.rgb_to_hsv(r/255,g/255,b/255); s+=ss*vv; pale+= (vv>0.8 and ss<0.2)
    return s/1600, pale/1600
G={'o':[], 'w':[], 'p':[]}
for k,v in d.items():
    sc=score(k)
    if not sc: continue
    g='o' if '1724' in v['cats'] else 'w' if '1205' in v['cats'] else 'p'
    if sc[1]>0.45: continue   # mostly bare paper
    G[g].append((sc[0],k))
out=[]
for g,frac in (('o',0.65),('w',0.3),('p',0.4)):
    x=sorted(G[g],reverse=True); out+=[(k,g) for s,k in x[:int(len(x)*frac)]]
json.dump(out,open('cand.json','w')); print({g:len(G[g]) for g in G},len(out))
N=80
for s in range(0,len(out),N):
    sh=Image.new('RGB',(10*170,8*150),(20,20,20)); dr=ImageDraw.Draw(sh)
    for j,(k,g) in enumerate(out[s:s+N]):
        im=Image.open(f'th/{k}.jpg').convert('RGB'); im.thumbnail((166,132))
        x=(j%10)*170+2; y=(j//10)*150+2; sh.paste(im,(x+(166-im.width)//2,y)); dr.text((x+2,y+135),f'{s+j} {g}',fill=(230,230,230))
    sh.save(f'c_{s:04d}.jpg',quality=78)
