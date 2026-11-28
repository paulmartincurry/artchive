import json,sys,os,urllib.request,time
sys.path.insert(0,'.'); from ann import *
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
keep=json.load(open('keep.json')); T=json.load(open('trim.json')); H={}
os.makedirs('full',exist_ok=True); os.makedirs('fin',exist_ok=True)
todo=[]
for n in sorted(A):
    i=keep[n]; w,h=T[i]['size']; b=list(CROP.get(n) or T[i]['box'])
    area=(b[2]-b[0])*(b[3]-b[1]); crop=area<0.94
    if not crop: b=[0,0,1,1]
    cw,ch=w*(b[2]-b[0]),h*(b[3]-b[1])
    host=crop or min(cw,ch)<430
    H[i]={'n':n,'box':b,'crop':crop,'host':host}
    if host: todo.append(i)
print(len(todo),'to host')
for i in todo:
    fn=f'full/{i}.jpg'
    if not os.path.exists(fn):
        for t in range(3):
            try: open(fn,'wb').write(urllib.request.urlopen(urllib.request.Request(f'https://1.api.artsmia.org/full/{i}.jpg',headers={'User-Agent':'artchive-curation (paulmartincurry.com/artchive)'}),timeout=180).read()); break
            except Exception as e: print('retry',i,e); time.sleep(5)
    time.sleep(0.5)
for n in sorted(A):
    i=keep[n]; h=H[i]
    src=f'full/{i}.jpg' if (h['host'] and os.path.getsize(f'full/{i}.jpg')>1000) else f'm800/{i}.jpg'
    h['full']=os.path.exists(f'full/{i}.jpg') and os.path.getsize(f'full/{i}.jpg')>1000
    im=Image.open(src).convert('RGB'); W,Hh=im.size; b=h['box']
    im=im.crop((int(b[0]*W),int(b[1]*Hh),int(b[2]*W),int(b[3]*Hh)))
    if h['host']: im.thumbnail((1600,1600))
    im.save(f'fin/{i}.jpg',quality=88); h['size']=list(im.size)
json.dump(H,open('host.json','w')); print('done')
