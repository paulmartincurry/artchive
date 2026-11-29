import json,numpy as np
from PIL import Image
F=json.load(open('final.json'))
MAN={'3458':(0.085,0.03,0.975,0.975),'3435':(0.02,0.03,0.98,0.945),'6863':(0.035,0.02,0.965,0.985),'3112':(0.035,0.02,0.965,0.985),'3949':(0.03,0.02,0.97,0.985),'22044':(0.03,0.035,0.97,0.965),'6754':(0.02,0.025,0.98,0.975)}
def auto(im):
    a=np.asarray(im.convert('L').resize((400,int(400*im.height/im.width))),dtype=np.float32); h,w=a.shape
    def edge(vals):
        n=0
        for v in vals:
            if (v.mean()<28 or v.mean()>238) and v.std()<14: n+=1
            else: break
        return n
    t=edge(a[i] for i in range(h//6)); b=edge(a[h-1-i] for i in range(h//6)); l=edge(a[:,i] for i in range(w//6)); r=edge(a[:,w-1-i] for i in range(w//6))
    return (l/w,t/h,1-r/w,1-b/h)
out={}
for k in F:
    im=Image.open(f'full/{k}.jpg').convert('RGB'); box=MAN.get(k) or auto(im)
    if box!=(0,0,1,1) and (box[0]>0.004 or box[1]>0.004 or box[2]<0.996 or box[3]<0.996):
        im=im.crop((int(im.width*box[0]),int(im.height*box[1]),int(im.width*box[2]),int(im.height*box[3]))); out[k]={'crop':[round(x,3) for x in box]}
    else: out[k]={}
    im.thumbnail((1600,1600)); im.save(f'host/{k}.jpg',quality=88,optimize=True); out[k].update(w=im.width,h=im.height)
json.dump(out,open('host.json','w')); print({k:v['crop'] for k,v in out.items() if 'crop' in v})
import os; print(sum(os.path.getsize('host/'+f) for f in os.listdir('host'))//1e6,'MB')
sh=Image.new('RGB',(7*250,262),(60,0,60))
for j,k in enumerate(['3458','3435','6863','3112','3949','22044','6754']):
    im=Image.open(f'host/{k}.jpg'); im.thumbnail((246,256)); sh.paste(im,(j*250+2,2))
sh.save('chk.jpg',quality=85)
