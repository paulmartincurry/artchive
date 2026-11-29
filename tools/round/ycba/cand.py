import json,colorsys
from PIL import Image, ImageDraw
P=json.load(open('pool.json'))
PRI=['literary theme','religious and mythological subject','historical subject','military art','still life','botanical subject','marine art','animal art','cityscape','architectural subject','landscape','genre subject','sporting art','figure study']
def score(k):
    try: im=Image.open(f'th/{k}.jpg').convert('RGB').resize((48,48))
    except Exception: return None
    s=0;v=0
    for r,g,b in im.getdata():
        h,ss,vv=colorsys.rgb_to_hsv(r/255,g/255,b/255); s+=ss*vv; v+=vv
    return s/2304, v/2304
C=[]
for k,v in P.items():
    if v.get('attrib_qual_ss',['--'])[0]!='--' or v.get('author_suffix_ss',['--'])[0]!='--': continue
    a=v.get('auth_author_display_ss',['unknown artist'])[0]
    if 'unknown' in a.lower(): continue
    g=v.get('genre_name_ss',[])
    y=v.get('earliestDate_i')
    if not y or (v.get('latestDate_ss') and int(v['latestDate_ss'][0])>1930): continue
    if int(v['latestDate_ss'][0])-y>25: continue
    gs=[x for x in g if x!='portrait']
    if not gs: continue
    sc=score(k)
    if not sc: continue
    p=min(PRI.index(x) if x in PRI else 99 for x in gs)
    C.append(dict(k=k,p=p,s=sc[0],v=sc[1],a=a,t=v['title_ss'][0],y=y))
# drop dullest 40% within low-priority groups
out=[]
for p in sorted(set(c['p'] for c in C)):
    grp=sorted([c for c in C if c['p']==p],key=lambda c:-c['s'])
    if p>=6: grp=grp[:int(len(grp)*0.6)+1]
    out+=grp
json.dump(out,open('cand.json','w')); print(len(C),len(out))
N=60
for s in range(0,len(out),N):
    sh=Image.new('RGB',(10*172,6*172),(20,20,20)); d=ImageDraw.Draw(sh)
    for j,c in enumerate(out[s:s+N]):
        im=Image.open(f"th/{c['k']}.jpg").convert('RGB'); im.thumbnail((168,150))
        x=(j%10)*172+2; y=(j//10)*172+2; sh.paste(im,(x+(168-im.width)//2,y))
        d.text((x+2,y+154),f"{s+j} {c['a'].split()[-1][:12]} {c['y']}",fill=(230,230,230))
    sh.save(f'c_{s:04d}.jpg',quality=80)
