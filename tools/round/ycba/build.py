import json,re,sys
sys.path.insert(0,'/home/claude/r61'); from ann import *
from PIL import Image
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
pool=json.load(open('pool.json')); M=json.load(open('man.json')); F=json.load(open('final.json'))
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
NAME={'Joseph Mallord William Turner':'J. M. W. Turner','Sir John Everett Millais':'John Everett Millais','Sir Edwin Henry Landseer':'Sir Edwin Landseer','Sir Lawrence Alma-Tadema':'Lawrence Alma-Tadema','John Frederick Herring':'John Frederick Herring, Sr.','Henry Fuseli':'Henry Fuseli (Johann Heinrich Füssli)','Jakob Bogda´ny':'Jakob Bogdány'}
MACRO={'India':'Near East & South Asia','Turkey':'Near East & South Asia','Caribbean':'Americas'}
REG={k:v for k,v in REGION.items() if k in ('872','306','307','835','607','54265','585','1416')}
CROP={'38462':(3,2,94,96)}
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]
for k in F:
    v=pool[k]; m=M[k]; subj,mood,see,tags=A[k]; md=m['md']
    a0=v['auth_author_display_ss'][0]; artist=NAME.get(a0,a0)
    t=md['Title'][0].strip(); lab=m['label']; i=lab.rfind(t); assert i>=0,(k,lab)
    dl=lab[i+len(t):].lstrip(', ').strip(); assert dl and re.search(r'\d{4}',dl),(k,lab)
    dl=dl.replace(' to ','–'); dl=re.sub(r'^between (\d{4}) and (\d{4})$',r'\1–\2',dl); t=t.replace(' -- ',' – ').replace('--',' – '); dl=dl[0].upper()+dl[1:] if dl.startswith('exhibited') else dl
    y0=v['earliestDate_i']; y1=int(v['latestDate_ss'][0]); yr=(y0+y1)//2 if y1-y0<=12 else y0
    t=t.strip('"“”')
    if key(t,artist) in have: t=f'{t}, {yr}'
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    med=md.get('Medium',[''])[0].strip(); med=med[0].upper()+med[1:] if med else ''
    dim=md.get('Physical Description',[''])[0]; mm=re.search(r'\(([\d.]+) [×x] ([\d.]+) cm\)',dim)
    W,H=m['w'],m['h']; svc=m['svc']; url=f'https://collections.britishart.yale.edu/catalog/tms:{k}'
    reg=REG.get(k,'England'); n+=1; vid=f'VAULT-{n}'
    region='full'
    if k in CROP:
        x,y,w,h=CROP[k]; region=f'pct:{x},{y},{w},{h}'; W,H=W*w/100,H*h/100
    paper=bool(re.search(r'watercolor|pen and|chalk|pencil',med,re.I)) and 'oil' not in med.lower()
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':yr,'eraBucket':era(yr),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':MACRO.get(reg,'Europe'),'macroMedium':'Scroll & Paper' if paper else 'Painting',
      'sourceUrl':url,'museum':'Yale Center for British Art, New Haven','note':'','noteSource':url,'noteRev':4,'iconicScore':SCORE.get(k,225),'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"]','',t).lower()+' british art yale center for british art')[:400],'isSeed':True,'audit':'verified','grow':'ycba',
      'rights':'Public domain (Yale Center for British Art, open access). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'ar':round(W/H,3),
      'imageUrl':f'{svc}/{region}/1200,/0/default.jpg','highResUrl':f'{svc}/{region}/full/0/default.jpg'}
    if mm: rec['dimensions']=f'{mm.group(1)} × {mm.group(2)} cm'
    if k in CROP: rec['crop']=[CROP[k][0]/100,CROP[k][1]/100,(CROP[k][0]+CROP[k][2])/100,(CROP[k][1]+CROP[k][3])/100]; rec['rawImageUrl']=f'{svc}/full/1200,/0/default.jpg'; rec['rawHighResUrl']=f'{svc}/full/full/0/default.jpg'
    note=f"Yale Center for British Art round, 29 Nov 2026. Title, maker, date, medium and size from the Center's own record and IIIF manifest ({md.get('Call Number',['?'])[0]}; {md.get('Credit Line',[''])[0]}); the record marks the work Public Domain and Free to Use. The image is the Center's own, served from Yale's IIIF server ({m['canvas']})."
    if md['Title'][0].strip()!=t: note+=f" Holder's title as given: {md['Title'][0].strip()}."
    if a0!=artist: note+=f" The holder gives the maker as {a0}."
    if y1!=y0: note+=f" The record's date range is {y0} to {y1}; the year used for sorting is a placing within it."
    if k in CROP: note+=" Cropped to the picture: the edge of the mount is trimmed off."
    dy=int(v.get('author_latestDate_ss',['0'])[0] or 0)
    if dy>1930: note+=f" The maker died in {dy}; the free tier rests on the holder's Public Domain mark alone. Take down at once if a rights holder asks."
    rec['auditNote']=note+" Image looked at on a contact sheet."
    d.append(rec); added.append((vid,k,t[:44],artist[:22],dl,med[:26],rec.get('dimensions'),reg[:6],dy if dy>1930 else '')); desc.append({'id':vid,'d':see})
    if APPLY:
        im=Image.open(f'l/{k}.jpg').convert('RGB')
        if k in CROP:
            x,y,w,h=CROP[k]; im=im.crop((im.width*x//100,im.height*y//100,im.width*(x+w)//100,im.height*(y+h)//100))
        im.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    open('/home/claude/vis/desc/ycba.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
