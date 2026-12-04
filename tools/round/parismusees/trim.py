import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
def box(im,tol=14,frac=0.97):
    a=np.asarray(im.convert('RGB').resize((400,int(400*im.height/im.width))),dtype=float)
    H,W,_=a.shape
    bg=np.median(np.concatenate([a[:3].reshape(-1,3),a[-3:].reshape(-1,3),a[:,:3].reshape(-1,3),a[:,-3:].reshape(-1,3)]),axis=0)
    m=(np.abs(a-bg).max(axis=2)<tol)
    rows=m.mean(axis=1); cols=m.mean(axis=0)
    def edge(v):
        i=0
        while i<len(v)//4 and v[i]>frac: i+=1
        return i
    t=edge(rows); b=len(rows)-edge(rows[::-1]); l=edge(cols); r=len(cols)-edge(cols[::-1])
    return [l/W,t/H,r/W,b/H]
if __name__=='__main__':
    import sys,json,glob
    out={}
    for f in sys.argv[1:]:
        bx=box(Image.open(f)); k=f.split('/')[-1][:-4]
        if bx[0]>0.004 or bx[1]>0.004 or bx[2]<0.996 or bx[3]<0.996:
            out[k]=[round(max(0,bx[0]-0.002),4),round(max(0,bx[1]-0.002),4),round(min(1,bx[2]+0.002),4),round(min(1,bx[3]+0.002),4)]
    print(json.dumps(out,indent=0))
