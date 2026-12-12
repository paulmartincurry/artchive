import onnxruntime as ort, numpy as np, sys, time
from PIL import Image
s=ort.InferenceSession('model.onnx',providers=['CPUExecutionProvider'])
def draw(path,L=1000):
    im=Image.open(path).convert('RGB'); w,h=im.size; k=min(1,L/max(w,h)); W=int(w*k)//8*8; H=int(h*k)//8*8
    a=np.asarray(im.resize((W,H),Image.LANCZOS),dtype=np.float32)/255.
    t=time.time(); o=s.run(None,{'input':a.transpose(2,0,1)[None]})[0][0,0]
    return o,time.time()-t
if __name__=='__main__':
    for p in sys.argv[1:]:
        o,dt=draw(p); print(p,o.shape,o.min(),o.max(),round(dt,2))
        Image.fromarray((np.clip(o,0,1)*255).astype('uint8')).save('/tmp/vec/m_'+p.split('/')[-1].replace('.jpg','.png'))
