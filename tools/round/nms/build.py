import json,re,sys,os,hashlib,urllib.parse
sys.path.insert(0,'/home/claude/r64'); from ann import *
from PIL import Image
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
F=json.load(open('final.json')); BIG=json.load(open('big.json'))
SKIP={'k115'}
MAP={'Pierre-Auguste Renoir':'Auguste Renoir','Rembrandt':'Rembrandt van Rijn','Lucas Cranach (I)':'Lucas Cranach the Elder','Jean Auguste Dominique Ingres':'Jean-Auguste-Dominique Ingres','Francisco de Goya y Lucientes':'Francisco de Goya','Jan Brueghel (I)':'Jan Brueghel the Elder','Jan van Kessel (I)':'Jan van Kessel the Elder','Johan Christian Clausen Dahl':'Johan Christian Dahl','Laurits Andersen Ring':'L. A. Ring','Peder Severin Krøyer':'P. S. Krøyer'}
REG={'France':['Auguste Renoir','Paul Cézanne','Alfred Sisley','Antoine Watteau','Nicolas Lancret','François Boucher','Jean Siméon Chardin','Jean-Baptiste Oudry','Eugène Delacroix','Rosa Bonheur','Jean-Auguste-Dominique Ingres','Jean-Maxime Claude','Jan Verkade'],
 'Netherlands':['Rembrandt van Rijn','Matthias Stom','Balthasar van der Ast','Paulus Bor'],'Flanders':['Jacob Jordaens','Jan Brueghel the Elder','Jan van Kessel the Elder','Joachim Beuckelaer'],
 'Germany':['Lucas Cranach the Elder','Abraham Schöpfer','Hans Thoma'],'Italy':['Bernardino Mei'],'Spain':['Francisco de Goya'],'Finland':['Akseli Gallen-Kallela'],
 'Denmark':['Vilhelm Hammershøi','P. S. Krøyer','L. A. Ring','Viggo Johansen','Johan Rohde'],'Norway':['Peter Nicolai Arbo','Harald Sohlberg','Johan Christian Dahl']}
R2={a:r for r,l in REG.items() for a in l}
RX={'k274':'French Polynesia','r88':'France','k18':'Turkey (Constantinople)','k48':'Norway (Lofoten)','k54':'Norway (Lofoten)','k234':'Italy (Naples)','k254':'Norway','r417':'Germany (Tönning)'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
def med(m):
    x=m['medium']; e=re.search(r'\{\{en\|(?:1=)?([^{}]*)\}\}',x,re.I)
    if e: return e.group(1).strip().split('. ')[0].rstrip('.')
    t=re.search(r'\{\{Technique\|([^|{}]+)\|(?:on=)?([^|{}]+)',x,re.I)
    if t: return f'{t.group(1).strip().capitalize()} on {t.group(2).strip().lower()}'
    o=re.search(r'\{\{((?:oil|tempera|watercolou?r|pastel|gouache)[^{}|]*)\}\}',x,re.I)
    if o: return o.group(1).strip().capitalize()
    return ''
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]
for k,(subj,mood,see,tags,score) in A.items():
    if k in SKIP: continue
    m=F[k]; assert 'PD-Nationalmuseum' in open(f"raw/{m['h']}.txt",encoding='utf8',errors='ignore').read() or 'Nationalmuseum Stockholm cooperation project' in open(f"raw/{m['h']}.txt",encoding='utf8',errors='ignore').read(),k
    fn=m['file'][5:]
    a0=m['artist'] or re.search(r'\(([^()]+)\) - Nationalmuseum',fn.replace('_',' ')).group(1); artist=MAP.get(a0,a0)
    t0=m['title'] or m['wd'].get('label') or m['sv']; assert t0,k; t=t0.strip()
    y0=m['y']; dl=m['dl']
    if key(t,artist) in have: t=f'{t}, {y0}'
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    md=med(m); sv=re.search(r'\{\{sv\|(?:1=)?([^{}]*)\}\}',m['medium']); sv=sv.group(1).strip() if sv else ''
    paper=bool(re.search(r'(?i)watercol|pastel|gouache|akvarell|pastell|kol,|gouache',md+' '+sv))
    reg=RX.get(k) or R2.get(artist,'Sweden')
    mr='Near East & South Asia' if 'Turkey' in reg else 'Europe'
    im=Image.open(f"l/{m['h']}.jpg"); enc=urllib.parse.quote(fn); hx=hashlib.md5(fn.encode()).hexdigest()
    pre='lossy-page1-' if fn.lower().endswith(('.tif','.tiff')) else ''; suf='.jpg' if pre else ''
    base=f'https://upload.wikimedia.org/wikipedia/commons/thumb/{hx[0]}/{hx[:2]}/{enc}/'
    img=f'{base}{pre}960px-{enc}{suf}'; big=BIG[k].replace('https://thumb.wikimedia.org/','https://upload.wikimedia.org/')
    n+=1; vid=f'VAULT-{n}'; url=f"https://collection.nationalmuseum.se/eMP/eMuseumPlus?service=ExternalInterface&module=collection&objectId={m['nmid']}&viewType=detailView"
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':md,'subjectShort':subj,'emotionShort':mood,'macroRegion':mr,'macroMedium':'Scroll & Paper' if paper else 'Painting',
      'sourceUrl':url,'museum':'Nationalmuseum, Stockholm','note':'','noteSource':'https://commons.wikimedia.org/wiki/File:'+enc,'noteRev':4,'iconicScore':score,'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' nationalmuseum stockholm')[:400],'isSeed':True,'audit':'verified','grow':'nms',
      'rights':'Public domain (Nationalmuseum, Stockholm). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'ar':round(im.width/im.height,3),'imageUrl':img,'highResUrl':big}
    if m['w'] and m['hh']: rec['dimensions']=f"{m['hh']} × {m['w']} cm"
    if not md: rec['mediumBlank']=True
    acc=m['acc'] or (m['wd'].get('inv') or [''])[0]
    note=f"Nationalmuseum round, 29 Nov 2026. Title, maker, medium and size from the Wikimedia Commons record the Nationalmuseum supplied for its file ({fn.replace('_',' ')}; {acc}), which carries the museum's public-domain tag; the museum's Images page says these files are public domain and free to use however you like."
    note+=(' '+m['dsrc'][0].upper()+m['dsrc'][1:]+'.') if m['dsrc'] else " Date from the same record."
    if not m['title']: note+=" The Commons record carries no title field; the title is the English label of the work's Wikidata record, which the same file links."
    if not m['artist']: note+=" The maker is as the museum's file name gives it."
    if artist!=a0: note+=f" Maker as the record gives it: {a0}."
    if not md and sv: note+=f" The record gives the medium only in Swedish ({sv}), so no medium is shown."
    if t!=t0.strip(): note+=f" Holder's title as given: {t0.strip()} (the year is added because another work here shares the title)."
    if m['dy']>1930: note+=f" The maker died in {m['dy']}; the free tier rests on the museum's public-domain release and the work's date. Take down at once if a rights holder asks."
    if k=='k283':
        rec['rawImageUrl'],rec['rawHighResUrl']=img,big; rec['imageUrl']=rec['highResUrl']='images/crops/nm_17581.jpg'; note+=" Cropped to the painting: the white border of the museum's file is trimmed off; the copy is hosted on the site."
    rec['auditNote']=note+" The picture is Commons' rendering of the museum's TIFF (960 px on the wall, 1,920 px as the full-size file); the original file is on Commons. Image looked at on a contact sheet."
    d.append(rec); added.append((vid,k,t[:44],artist[:22],dl,md[:22],reg[:12],rec.get('dimensions','')))
    desc.append({'id':vid,'d':see})
    if APPLY:
        src=f"big/{m['h']}.jpg" if os.path.exists(f"big/{m['h']}.jpg") else f"l/{m['h']}.jpg"
        im2=Image.open('/home/claude/artchive/images/crops/nm_17581.jpg' if k=='k283' else src).convert('RGB'); 
        if k=='k283': rec['ar']=round(im2.width/im2.height,3)
        im2.thumbnail((500,500)); im2.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    open('/home/claude/vis/desc/nms.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
