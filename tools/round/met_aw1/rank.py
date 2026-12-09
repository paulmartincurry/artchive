import json,os,re,statistics as st
from PIL import Image,ImageDraw
f=json.load(open('/home/claude/artchive/tools/taste/fame.json'))
WN={w['id']:w['n'] for w in f['works']}; MN={m['id']:m['n'] for m in f['makers']}
R=[]
for fn in os.listdir('obj'):
    o=json.load(open('obj/'+fn)); i=o['objectID']
    if not(o.get('isPublicDomain') and o.get('primaryImageSmall') and int(o.get('objectEndDate') or 9999)<=1930 and os.path.exists(f'th/{i}.jpg')): continue
    if o['classification']=='Frames': continue
    try: im=Image.open(f'th/{i}.jpg').convert('RGB')
    except Exception: continue
    w,h=im.size; im.thumbnail((80,80)); px=list(im.getdata())
    rg=[abs(p[0]-p[1]) for p in px]; yb=[abs((p[0]+p[1])/2-p[2]) for p in px]
    col=(st.pstdev(rg)**2+st.pstdev(yb)**2)**.5+.3*(st.mean(rg)**2+st.mean(yb)**2)**.5
    lum=st.mean(sum(p)/3 for p in px)
    wq=(o.get('objectWikidata_URL') or '').split('/')[-1]; aq=(o.get('artistWikidata_URL') or '').split('/')[-1]
    wn=WN.get(wq,0); mn=MN.get(aq,0)
    sc=wn*4+(25 if o['isHighlight'] else 0)+min(mn,120)*.35+col*.5-(8 if lum<45 else 0)
    R.append(dict(id=i,sc=round(sc,1),wn=wn,mn=mn,col=round(col,1),hl=o['isHighlight'],t=o['title'],a=o['artistDisplayName'],pre=o.get('artistPrefix',''),d=o['objectDate'],w=w,h=h,cl=o['classification']))
R.sort(key=lambda r:-r['sc']); json.dump(R,open('rk.json','w'),ensure_ascii=False); print(len(R))
import sys
for s0 in range(0,int(sys.argv[1]),60):
    W=Image.new('RGB',(10*190,6*212),'black'); dr=ImageDraw.Draw(W)
    for k,r in enumerate(R[s0:s0+60]):
        im=Image.open(f'th/{r["id"]}.jpg').convert('RGB'); im.thumbnail((186,186)); x,y=(k%10)*190,(k//10)*212; W.paste(im,(x+2,y+2))
        dr.text((x+3,y+188),f'{s0+k} {(r["pre"]+" " if r["pre"] else "")+r["a"].split("(")[0].strip()[-20:]}',fill='yellow' if r['pre'] else 'white'); dr.text((x+3,y+199),r['t'][:30],fill='#aaa')
    W.save(f's{s0:04d}.jpg',quality=78)
