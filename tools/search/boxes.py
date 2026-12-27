"""Find where each listed thing sits in its picture: OWLv2 (free, CPU) over a work's own seeObjs. Step before boxes_build.py.
usage: python3 tools/search/boxes.py <grow or ids.json> out.jsonl      (about 7 works a minute per process; safe to stop and rerun)
A new round: run this once its seeObjs are in works.js, copy out.jsonl to /mnt/project-files/object-pass/boxes/, then
  boxes_build.py b0.jsonl b1.jsonl w6_c0.jsonl w6_c1.jsonl <each later round's file>   (it writes boxes.json from scratch)
Needs torch and torchvision from the same CPU index (download.pytorch.org/whl/cpu), transformers, scipy and pillow.
Pictures come from our own screen copies (files.openartchive.com), so mirror.py screen has to have run first.
"""
import json,sys,os,time,io,urllib.request,torch
from PIL import Image
from transformers import Owlv2Processor, Owlv2ForObjectDetection, OwlViTProcessor, OwlViTForObjectDetection
torch.set_num_threads(int(os.environ.get('T','4')))
M=sys.argv[3] if len(sys.argv)>3 else 'google/owlv2-base-patch16-ensemble'
if 'owlv2' in M: P=Owlv2Processor.from_pretrained(M); Mod=Owlv2ForObjectDetection.from_pretrained(M).eval()
else: P=OwlViTProcessor.from_pretrained(M); Mod=OwlViTForObjectDetection.from_pretrained(M).eval()
SCENE={'sky','sea','water','grass','ground','wall','floor','landscape','field','hill','mountain','cloud','river','lake','ocean','forest','street','road','city','room','interior','snow','rain','fog','mist','sunlight','sunset','night','darkness','paper','canvas','inscription','calligraphy','signature','seal','border','text','pattern','background'}
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
t=open(os.path.join(ROOT,'data','works.js')).read(); W={w['id']:w for w in json.loads(t[t.index('['):t.rindex(']')+1])}
ids=json.load(open(sys.argv[1])) if sys.argv[1].endswith('.json') else [i for i,w in W.items() if w.get('grow')==sys.argv[1]]; out=sys.argv[2]
done=set()
if os.path.exists(out): done={json.loads(l)['id'] for l in open(out)}
def pic(i):
    r=urllib.request.Request(f'https://files.openartchive.com/screen/{i}.webp',headers={'User-Agent':'Mozilla/5.0'})
    for k in range(4):
        try: im=Image.open(io.BytesIO(urllib.request.urlopen(r,timeout=40).read())).convert('RGB'); im.thumbnail((1200,1200)); return im
        except Exception as e: err=e
    print('no picture',i,err)
f=open(out,'a')
for i in ids:
    if i in done: continue
    objs=[o for o in (W.get(i,{}).get('seeObjs') or []) if o not in SCENE]
    if not objs: continue
    t0=time.time(); im=pic(i)
    if not im: continue
    w,h=im.size
    q=[f'a photo of a {o}' for o in objs]
    with torch.no_grad():
        inp=P(text=[q],images=im,return_tensors='pt'); o=Mod(**inp)
    s=max(w,h)  # owlv2 pads to square
    tgt=torch.tensor([[s,s]]) if 'owlv2' in M else torch.tensor([[h,w]])
    r=P.post_process_object_detection(o,threshold=0.05,target_sizes=tgt)[0] if hasattr(P,'post_process_object_detection') else P.image_processor.post_process_object_detection(o,threshold=0.05,target_sizes=tgt)[0]
    best={}
    for sc,lab,b in zip(r['scores'].tolist(),r['labels'].tolist(),r['boxes'].tolist()):
        n=objs[lab]; x0,y0,x1,y1=[max(0,v) for v in b]; x1=min(x1,w); y1=min(y1,h)
        bx=[round(x0/w,3),round(y0/h,3),round(x1/w,3),round(y1/h,3)]
        if bx[2]-bx[0]<0.02 or bx[3]-bx[1]<0.02: continue
        best.setdefault(n,[]).append([round(sc,3)]+bx)
    for n in best: best[n]=sorted(best[n],reverse=True)[:3]
    f.write(json.dumps({'id':i,'b':best,'sec':round(time.time()-t0,1)})+'\n'); f.flush()
