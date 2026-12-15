import json,re,urllib.request,os,time
from PIL import Image,ImageDraw
UA={'User-Agent':'art-archive-research/1.0 (python-urllib)'}
D={}
for f in ['si_Haiti_Cuba.json','si_TrinidadandTobago_WestIndies.json']: D.update(json.load(open(f)))
def ft(c,k): return '; '.join(x.get('content','') for x in (c.get('freetext') or {}).get(k,[]))
KEEP=['Haiti','Cuba','Jamaica','Puerto Rico','Dominican Republic','Barbados','Bahamas','West Indies','Martinique','Guadeloupe','Saint Lucia','Guyana','Suriname','Greenland','Costa Rica','El Salvador','Honduras','Guatemala','Panama','Nicaragua','Luxembourg','Malta','Croatia','Serbia','Bosnia','Macedonia','Moldova','Albania','Paraguay','Estonia','Bulgaria','Romania','Cyprus','Yemen','Sudan','Uganda']
BAD=r'pamphlet|books|newspaper|flier|fliers|forms|document|indenture|bills of sale|medal|luggage|buttons \(info|invoice|schedule|political poster|letters|uniform|Jacket|Cap$|banners|specimen|Photographic Negative|optical'
seen=set();C=[]
for c in KEEP:
    for x in D.get(c,[]):
        co=x['content'];d=co['descriptiveNonRepeating']
        if x['id'] in seen: continue
        ot=ft(co,'objectType'); dt=ft(co,'date')
        if re.search(BAD,ot,re.I): continue
        ys=[int(y) for y in re.findall(r'(1[5-9]\d\d|20\d\d)',dt)]
        if ys and max(ys)>1930: continue
        m=[m for m in ((d.get('online_media') or {}).get('media') or []) if m.get('type')=='Images']
        if not m: continue
        seen.add(x['id']); C.append({'c':c,'id':x['id'],'title':x.get('title',''),'name':ft(co,'name'),'date':dt,'type':ot,'unit':d.get('unit_code'),'img':m[0].get('content'),'idsId':m[0].get('idsId'),'usage':(m[0].get('usage') or {}).get('access'),'n':len(m)})
print(len(C)); json.dump(C,open('cand.json','w'),ensure_ascii=False)
os.makedirs('th',exist_ok=True);ok=0
for k,x in enumerate(C):
    p=f'th/{k}.jpg'
    if os.path.exists(p): ok+=1; continue
    u=x['img']+('&' if '?' in x['img'] else '?')+'max=400'
    try:
        b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
        if len(b)>1500: open(p,'wb').write(b); ok+=1
    except Exception as e: print(k,str(e)[:50])
    time.sleep(0.2)
print(ok)
os.makedirs('sh',exist_ok=True);N=35;T=200
K=[k for k in range(len(C)) if os.path.exists(f'th/{k}.jpg')]
for p in range(0,len(K),N):
    sh=Image.new('RGB',(7*T,5*(T+16)),'#222');d=ImageDraw.Draw(sh)
    for j,k in enumerate(K[p:p+N]):
        try: im=Image.open(f'th/{k}.jpg').convert('RGB')
        except Exception: continue
        im.thumbnail((T-4,T-4));x,y=(j%7)*T,(j//7)*(T+16);sh.paste(im,(x+(T-im.width)//2,y+16+(T-im.height)//2))
        d.text((x+3,y+2),f"{k} {C[k]['c'][:9]} {C[k]['date'][:14]}",fill='#ff6')
    sh.save(f'sh/{p//N:02d}.jpg',quality=80)
print(len(K))
