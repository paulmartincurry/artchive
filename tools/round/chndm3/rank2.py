import json,numpy as np
from PIL import Image
from collections import defaultdict
P=json.load(open('poolA.json'))+json.load(open('poolD.json'))
WALL={'Wallcoverings','Sidewall','Frieze','Border','Ceiling paper','Sidewall - sample','wallpaper designs','Wall facing','Tile wall facing','Bandbox','Box of stereoscopic views','Lantern slide'}
G=defaultdict(list)
for p in P:
    if WALL & set(p['ty']) or 'wallpaper' in p['t'].lower() or 'sidewall' in p['t'].lower(): continue
    try: im=Image.open(f"th/{p['k']}.jpg").convert('RGB'); im.thumbnail((100,100))
    except Exception: continue
    a=np.asarray(im.convert('HSV')).reshape(-1,3)/255.
    h,s,v=a[:,0],a[:,1],a[:,2]
    col=(s>0.35)&(v>0.25)
    warm=col&(h>0.04)&(h<0.17)
    cool=col&~((h>0.04)&(h<0.17))
    pale=((s<0.18)&(v>0.7)).mean()
    p['sc']=float(cool.mean()*1.3+warm.mean()*0.5+(s*v).mean()-0.5*pale)
    g='D' if ('Drawing' in p['ty'] or 'drawing' in p['ty']) else (p['ty'][0] if p['ty'] else '?')
    G[g].append(p)
for g in G: G[g].sort(key=lambda p:-p['sc'])
R=[];i=0
gs=sorted(G,key=lambda g:-len(G[g]))
while len(R)<1500:
    added=0
    for g in gs:
        if i<len(G[g]) and G[g][i]['sc']>0.12: R.append(G[g][i]); added+=1
    i+=1
    if not added and i>400: break
print(len(R),{g:len(G[g]) for g in gs[:15]})
json.dump(R,open('rk2.json','w')); json.dump([p['k'] for p in R],open('order2.json','w'))
