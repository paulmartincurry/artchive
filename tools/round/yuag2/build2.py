import json,re,sys,os
sys.path.insert(0,'/home/claude/r152'); from ann import A,DROP
from PIL import Image
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
M=json.load(open('meta.json')); B=json.load(open('boxes.json'))
NM={'Titian (Tiziano Vecellio)':'Titian','Guercino (Giovanni Francesco Barbieri)':'Guercino','Alessandro Filipepi, called Botticelli':'Sandro Botticelli','Pontormo (Jacopo Carucci)':'Pontormo',
 'Bernardino di Betto, called Pinturicchio':'Pinturicchio','Andrea di Cione (called Orcagna)':'Orcagna (Andrea di Cione)','Andrea di Cione (Orcagna)':'Orcagna (Andrea di Cione)','Francesco Raibolini':'Francesco Francia',
 'Sir John Everett Millais':'John Everett Millais','Henry Siddons Mowbray':'H. Siddons Mowbray','Peter Strüb the Younger (Master of Messkirch)':'Peter Strüb the Younger (Master of Messkirch)',
 'Andrea del Verrocchio  (?)':'Andrea del Verrocchio (?)','François-Marius Granet':'François-Marius Granet',"Pierre-Paul Prud'hon":"Pierre-Paul Prud'hon"}
REG={'Italian':'Italy','American':'United States','French':'France','German':'Germany','Dutch':'Netherlands','Flemish':'Flanders','Netherlandish':'Netherlands','British':'England','Chinese':'China','Japanese':'Japan','Indian':'India',
 'Afghani':'Afghanistan (Herat)','Spanish':'Spain','Hispano-Flemish':'Spain','Roman':'Jordan (Gerasa)','Syrian':'Syria (Dura-Europos)','Egyptian':'Egypt (Roman)','Iranian/Persian':'Iran'}
YR={'18th century':1750,'early 19th century':1810,'late 16th–17th century':1600,'2nd century A.D.':150,'2nd century  A.D.':150,'ca. A.D. 210':210,'late 2nd–early 3rd century A.D':200,'late 2nd–early 3rd century A.D.':200,'17th century':1650,'late 17th–early 18th century':1700}
RX={183992:'United States',359:'Italy',59299:'Jamaica',57774:'United States'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
def maker(cr):
    names=[];after='';dy=0
    for part in cr.split(';'):
        mm=re.match(r'^\s*([^:]+):\s*(.*)$',part.strip())
        if not mm: continue
        role,rest=mm.group(1).strip(),mm.group(2).strip()
        if 'formerly' in role or role in ('Subject','Honorand'): continue
        nm=None
        for k2,v2 in NM.items():
            if rest.startswith(k2): nm=v2; tail=rest[len(k2):]; break
        if nm is None:
            nm=re.split(r'\s+\(',rest)[0].strip(); tail=rest[len(nm):]
        nm=nm.rstrip(', ')
        ys=[int(y) for y in re.findall(r'\b(1\d{3})\b',tail)]
        if 'copy after' in role: after=nm; continue
        if re.match(r'^Unknown',nm): nm='Maker unknown'
        names.append(nm)
        if len(ys)>=2: dy=max(dy,ys[-1])
    art=' and '.join(names) if names else 'Maker unknown'
    if after: art=f'{art}, after {after}'
    return art,dy
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]; idmap={}
for k,(subj,mood,see,tags,score) in A.items():
    if k in DROP: continue
    m=M[str(k)]; md=m['md']; g=lambda x:(md.get(x) or [''])[0].strip()
    assert 'public domain' in g('Copyright Statement').lower(),k
    on=g('Object Number'); assert not on.startswith('IL'),k
    cr=g('Creator(s)'); artist,dy=maker(cr)
    t0=g('Title'); t=t0
    dl=g('Date'); dl0=dl; dl=re.sub(r'\bca\.\s*','c. ',dl).strip(); dl=re.sub(r'(\d)-(\d)',r'\1–\2',dl); dl=re.sub(r'\s+',' ',dl)
    yy=[int(x) for x in re.findall(r'\b(1[0-9]{3})\b',dl)]; y0=yy[0] if yy else YR[dl0.strip()]
    assert max(yy or [y0])<=1930,(k,dl)
    if key(t,artist) in have and yy: t=f'{t}, {y0}'
    if key(t,artist) in have: t=f"{t0}, {on}"
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    med=g('Medium'); cul=g('Culture').strip(); cl=g('Classification')
    dm=re.search(r'\(?([\d.]+) × ([\d.]+)(?: × [\d.]+)? cm',g('Dimensions')); dim=f'{dm.group(1)} × {dm.group(2)} cm' if dm else ''
    reg=RX.get(k) or (REG.get(re.split(r'[,\s]',cul)[0]) if cul else None)
    if not reg:
        par=re.search(r'\((?:[^()]*)\)',cr); reg=REG.get((par.group(0)[1:].split(',')[0] if par else '').strip())
    assert reg,(k,cul,cr)
    mr='East & Inner Asia' if reg in ('China','Japan') else 'Near East & South Asia' if reg in ('India','Afghanistan (Herat)','Iran','Syria (Dura-Europos)','Jordan (Gerasa)') else 'Africa, Oceania & Indigenous Americas' if reg.startswith('Egypt') else 'Americas' if reg in ('United States','Jamaica') else 'Europe'
    ml=med.lower()
    mm='Scroll & Paper' if ('paper' in ml and 'canvas' not in ml and 'panel' not in ml) or 'silk' in ml else 'Sculpture' if cl=='Mosaic' else 'Painting'
    svc=m['svc']; box=B.get(str(k)); W_,H_=m['w'],m['h']
    if box:
        x0,y0b,x1,y1=box; regn=f'pct:{x0*100:.2f},{y0b*100:.2f},{(x1-x0)*100:.2f},{(y1-y0b)*100:.2f}'; ar=round(((x1-x0)*W_)/((y1-y0b)*H_),3)
    else: regn='full'; ar=round(W_/H_,3)
    img=f'{svc}/{regn}/1200,/0/default.jpg'; big=f'{svc}/{regn}/full/0/default.jpg'
    n+=1; vid=f'VAULT-{n}'; url=f'https://artgallery.yale.edu/collections/objects/{k}'; idmap[vid]=k
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mr,'macroMedium':mm,
      'sourceUrl':url,'museum':'Yale University Art Gallery, New Haven','note':'','noteSource':url,'noteRev':4,'iconicScore':score,'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' yale university art gallery')[:400],'isSeed':True,'audit':'verified','grow':'yuag2',
      'rights':'Public domain (Yale University Art Gallery). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'ar':ar,'imageUrl':img,'highResUrl':big,'thumbUrl':f'{svc}/{regn}/500,/0/default.jpg'}
    if dim: rec['dimensions']=dim
    if box: rec['crop']=box; rec['rawImageUrl']=f'{svc}/full/1200,/0/default.jpg'; rec['rawHighResUrl']=f'{svc}/full/full/0/default.jpg'
    note=f"Yale University Art Gallery round two, 6 Dec 2026. Title, maker, date, medium and size from the Gallery's record ({on}), whose copyright statement reads Public domain; the Gallery's Using Images page says images of works believed to be in the public domain may be used by anyone without application, authorization or fees under Yale's Open-Access Policy. Maker line as the Gallery gives it: {cr}."
    if artist=='Maker unknown' and cul: note+=f" The Gallery gives the culture as {cul}."
    if t!=t0: note+=f" Holder's title as given: {t0} (the year or the Gallery's object number is added because another work here shares the title)."
    if not yy: note+=f" The Gallery dates it only as {dl}; the year used for the timeline ({y0}) is a rough placing."
    if len(yy)>=2 and yy[-1]-yy[0]>40: note+=" The date range is the painter's documented working span on the picture, as the Gallery gives it."
    if box: note+=" Cropped to the work by a IIIF region: the backdrop or frame in the Gallery's photograph is trimmed off; the uncropped addresses are kept."
    if dy>1930: note+=f" The maker died in {dy}; the free tier rests on the Gallery's public-domain statement and the work's date. Take down at once if a rights holder asks."
    rec['auditNote']=note+" Image looked at on a contact sheet."
    d.append(rec); added.append((vid,k,t[:40],artist[:28],dl,y0,mm[:6],reg[:14],mr[:6])); desc.append({'id':vid,'d':see})
    if APPLY:
        im=Image.open(f'l/{k}.jpg').convert('RGB')
        if box: W,H=im.size; im=im.crop((int(box[0]*W),int(box[1]*H),int(box[2]*W),int(box[3]*H)))
        im.thumbnail((500,500)); im.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
print(len(added)); [print(' ',x) for x in added]
json.dump(idmap,open('idmap.json','w'))
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    os.makedirs('/home/claude/vis/desc',exist_ok=True)
    open('/home/claude/vis/desc/yuag2.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
