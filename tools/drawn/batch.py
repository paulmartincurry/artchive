import json, os, io, time, sys, urllib.request, numpy as np
from PIL import Image
from run import s
Q=json.load(open('queue.json')); OUT='/home/user/artchive/images/drawn'; os.makedirs(OUT,exist_ok=True)
done=json.load(open('done.json')) if os.path.exists('done.json') else {}
UA={'User-Agent':'ArtchiveLineDrawings/1.0 (https://www.paulmartincurry.com/artchive/)'}
last={}
def get(u):
    if not u.startswith('http'): return open('/home/user/artchive/'+u.split('?')[0],'rb').read()
    if 'paulmartincurry.com/artchive/' in u: return open('/home/user/artchive/'+u.split('/artchive/')[1].split('?')[0],'rb').read()
    h=u.split('/')[2]; gap=9 if 'wikimedia' in h else 0.8
    w=last.get(h,0)+gap-time.time()
    if w>0: time.sleep(w)
    last[h]=time.time()
    if 'wikimedia' in h:
        import subprocess
        r=subprocess.run(['curl','-sf','--max-time','40','-A',UA['User-Agent'],u],capture_output=True)
        if r.returncode: raise Exception('curl %d'%r.returncode)
        return r.stdout
    return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
lim=int(sys.argv[1]) if len(sys.argv)>1 else len(Q)
for q in sorted(Q[:lim],key=lambda x:'wikimedia' in x['u']):
    i=q['id']
    if i in done or q['b'] or not q['u']: continue
    try:
        im=Image.open(io.BytesIO(get(q['u']))).convert('RGB')
        w,h=im.size; k=min(1,1000/max(w,h)); W=max(8,int(w*k)//8*8); H=max(8,int(h*k)//8*8)
        a=np.asarray(im.resize((W,H),Image.LANCZOS),dtype=np.float32)/255.
        o=s.run(None,{'input':a.transpose(2,0,1)[None]})[0][0,0]
        Image.fromarray((o>0.6).astype('uint8')*255).convert('1').save(f'{OUT}/{i}.png',optimize=True)
        done[i]=[W,H]
    except Exception as e:
        done[i]='err:'+str(e)[:80]
    if len(done)%10==0: json.dump(done,open('done.json','w'))
json.dump(done,open('done.json','w'))
print('ok',sum(1 for v in done.values() if isinstance(v,list)),'err',sum(1 for v in done.values() if isinstance(v,str)))
