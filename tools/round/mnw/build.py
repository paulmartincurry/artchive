import json,re,sys,os,subprocess
from PIL import Image
os.chdir('/home/claude/r71'); exec(open('ann.py').read()); A.pop(140,None)
for _k in (103,178): A.pop(_k,None)
APPLY='--apply' in sys.argv
ids=json.load(open('picks.json')); POOL={x['id']:x for x in json.load(open('pool.json'))}; CROPS={int(k):v for k,v in json.load(open('crops.json')).items()}
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
FOR={'Sérusier':'France','Vernet':'France','Ingres':'France','Gérard':'France','Gomier':'France','Schöpfer':'Germany','Schäufelein':'Germany','Bruyn':'Germany','Baegert':'Germany','Stuck':'Germany',
 'Cima da Conegliano':'Italy (Venice)','Pinturicchio':'Italy','Heem':'Netherlands','Heemskerck':'Netherlands','Lint':'Flanders','Coecke van Aelst':'Flanders','Calame':'Switzerland'}
NAMEFIX={'Ingres, Jean-Auguste-Dominique':'Jean-Auguste-Dominique Ingres','Cima da Conegliano, Giovanni Battista':'Cima da Conegliano','Pinturicchio, Bernardino':'Pinturicchio','Heem, Jan Davidsz. de':'Jan Davidsz. de Heem',
 'Heemskerck, Maarten van':'Maarten van Heemskerck','Lint, Peter van':'Peter van Lint','Coecke van Aelst, Pieter':'Pieter Coecke van Aelst','Stuck, Franz von':'Franz von Stuck','Sérusier, Paul':'Paul Sérusier',
 'Vernet, Horace':'Horace Vernet','Witkiewicz, Stanisław Ignacy':'Stanisław Ignacy Witkiewicz (Witkacy)','Bruyn, Bartholomäus':'Bartholomäus Bruyn the Elder','Schöpfer, Hans st.':'Hans Schöpfer the Elder',
 'Lampi Franciszek Ksawery':'Franciszek Ksawery Lampi','Wywiórski, Michał Gorstkin-':'Michał Gorstkin-Wywiórski','Julian Fałat':'Julian Fałat','Rousseau, Henri-Émilien':'Henri-Émilien Rousseau'}
def name(raw):
    base=re.sub(r'\s*\(.*$','',raw).strip()
    if base in NAMEFIX: return NAMEFIX[base]
    if ', ' in base: sur,fn=base.split(', ',1); return f'{fn} {sur}'
    return base
def death(raw):
    m=re.search(r'\((.*)\)',raw); 
    if not m: return None
    ys=re.findall(r'1\d{3}',m.group(1)); return int(ys[-1]) if len(ys)>=2 else None
def fdate(t):
    t=re.sub(r'\s+',' ',t.strip()); t=re.sub(r'\bok\.\s*','c. ',t); t=re.sub(r'\bca\s+','c. ',t); t=re.sub(r'^przed ','before ',t); t=re.sub(r'^po ','after ',t)
    t=re.sub(r'(\d)\s*-\s*(c\. )?(\d)',lambda m:m.group(1)+'–'+(m.group(2) or '')+m.group(3),t)
    return t
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
os.makedirs('/home/claude/artchive/images/crops',exist_ok=True); os.makedirs('org',exist_ok=True)
for k in sorted(A):
    i=ids[k]; subj,mood,see,tags,score=A[k]
    pl=json.load(open(f'obj/{i}.json'))['data']; en=json.load(open(f'objen/{i}.json'))['data']
    au=[x for x in en['authors']]; raw=au[0]['name']
    artist=name(raw)
    t0=en['title'].strip(); t=t0.replace('Horesback','Horseback'); tpl=pl['title'].strip()
    dl0=en['createDates'][0]['name']; dl=fdate(dl0)
    ys=[int(y) for y in re.findall(r'1\d{3}',dl)]; assert ys,(i,dl0)
    y0=(ys[0]+ys[-1])//2; assert max(ys)<=1930,(i,dl0)
    tec=' / '.join(x['name'] for x in en['techniques']); mat=' / '.join(x['name'] for x in en['materials'])
    med=(tec[0].upper()+tec[1:]+(' on '+mat if mat else '')) if tec else ''
    dim=re.sub(r';\s*framed.*$','',en.get('dimensionText') or '').replace('painting: ','').strip()
    inv=POOL[i].get('inventoryNumber') or ''
    sur=re.sub(r'\s*\(.*$','',raw).split(',')[0].strip()
    reg=next((v for kk,v in FOR.items() if kk in raw),'Poland')
    if key(t,artist) in have and re.fullmatch(r'\d{4}',dl): t=f'{t}, {dl}'
    if key(t,artist) in have: t=f'{t}, {inv}'
    assert key(t,artist) not in have,(i,t); have.add(key(t,artist))
    im=POOL[i]['image']; fp=im['filePath']; ext=im['extension']
    big=f'https://cyfrowe-cdn.mnw.art.pl/upload/cache/multimedia_big/{fp}.{ext}'; org=f'https://cyfrowe-cdn.mnw.art.pl/upload/multimedia/{fp}.{ext}'
    src=f'https://cyfrowe.mnw.art.pl/en/catalog/{i}'
    n0+=1; vid=f'VAULT-{n0}'
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,
      'macroRegion':'Europe','macroMedium':'Painting','sourceUrl':src,'museum':'National Museum in Warsaw','note':'','noteSource':src,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' national museum in warsaw').replace('maker unknown ','')[:400],'isSeed':True,'audit':'verified','grow':'mnw',
      'rights':'Public domain (National Museum in Warsaw, Public Domain Mark). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'imageUrl':big,'highResUrl':org}
    if dim: rec['dimensions']=dim
    if not med: rec['mediumBlank']=True
    vimg=Image.open(f'big/{i}.jpg').convert('RGB')
    if k in CROPS:
        b=CROPS[k]; of=f'org/{i}.{ext}'
        if APPLY and not os.path.exists(of): subprocess.run(['curl','-s','-o',of,org])
        if APPLY:
            o=Image.open(of).convert('RGB'); W,H=o.size; c=o.crop((int(b[0]*W),int(b[1]*H),int(b[2]*W),int(b[3]*H))); c.thumbnail((1600,1600))
            c.save(f'/home/claude/artchive/images/crops/mnw_{i}.jpg',quality=88)
        W,H=vimg.size; vimg=vimg.crop((int(b[0]*W),int(b[1]*H),int(b[2]*W),int(b[3]*H)))
        rec.update({'rawImageUrl':big,'rawHighResUrl':org,'crop':b,'imageUrl':f'images/crops/mnw_{i}.jpg','highResUrl':f'images/crops/mnw_{i}.jpg'})
    rec['ar']=round(vimg.size[0]/vimg.size[1],3)
    note=(f"Warsaw round, 29 Nov 2026. Title, maker, date, medium and size from the National Museum in Warsaw's own catalogue (Cyfrowe MNW, object {i}, inventory {inv}), read in English through its API; "
          f"the record marks the image Public domain (the Public Domain Mark). The site's own terms page could not be read from the sandbox, so the free tier rests on that per-object mark.")
    if tpl!=t0: note+=f" Polish title: {tpl}."
    if t!=t0: note+=f" Holder's title as given: {t0}."
    if dl!=dl0: note+=f" Holder's date line: {dl0}."
    if len(ys)>1 or 'c.' in dl or 'before' in dl or 'after' in dl: note+=f" The year used for the timeline ({y0}) is a rough placing within that date."
    note+=f" Maker as the record gives it: {raw}."
    dd=death(raw)
    if dd and dd>1930: note+=f" {artist} died in {dd}; the work is dated {dl} and the free tier rests on the museum's public-domain mark and the date. Take down at once if a rights holder asks."
    if str(inv).startswith('Dep'): note+=" The inventory number marks a deposit (a loan to the museum), not an accession."
    if k in CROPS: note+=" Cropped to the painting (frame or scan edge removed); the uncropped files are kept in rawImageUrl and rawHighResUrl."
    rec['auditNote']=note+" Image looked at in the holder's own file."
    d.append(rec); added.append((vid,i,t[:36],artist[:24],dl,med[:22],'C' if k in CROPS else '')); desc.append({'id':vid,'d':see})
    if APPLY: v=vimg.copy(); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/mnw.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
