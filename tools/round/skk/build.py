import json,re,sys,os
from PIL import Image
os.chdir('/home/claude/r72'); exec(open('ann.py').read()); A.pop(41,None); A.pop(77,None)
APPLY='--apply' in sys.argv
ids=json.load(open('picks.json')); REC={r['imdasid']:r for r in json.load(open('all.json'))}; POOL={p['id']:p for p in json.load(open('pool.json'))}
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
NAMES={'Lucas Cranach der Ältere':'Lucas Cranach the Elder','Hans Baldung':'Hans Baldung Grien','Claude Gellée gen. Lorrain':'Claude Lorrain','Camille Corot':'Jean-Baptiste-Camille Corot',
 'Alexej Jawlensky':'Alexej von Jawlensky','Hans Burgkmair d. Ä.':'Hans Burgkmair the Elder','Jean Etienne Liotard':'Jean-Étienne Liotard','Joseph Vernet':'Claude-Joseph Vernet',
 'Aelbrecht Bouts':'Albert Bouts','Rembrandt Harmensz. van Rijn':'Rembrandt van Rijn','Pieter Pietersz. Lastman':'Pieter Lastman','Charles Cottet (1863)':'Charles Cottet','Karl Blechen':'Carl Blechen'}
UNK=re.compile(r'^(Ober|Mittel|Nieder|Süd|Ober)?(rheinischer|deutscher|Deutscher|Süddeutscher|Schwäbischer|Böhmischer)\b|^Süddeutscher|^Deutscher Meister|^Oberrheinischer|^Mittelrheinischer')
REG={'Rubens':'Flanders','Jordaens':'Flanders','Rombouts':'Flanders','Bouts':'Flanders','Hooch':'Netherlands','Heyden':'Netherlands','Hoogstraten':'Netherlands','Lastman':'Netherlands','Goltzius':'Netherlands',
 'Carpaccio':'Italy (Venice)','Tiepolo':'Italy (Venice)','Liotard':'Switzerland','Neufchatel':'Germany','Gris':'France','Delaunay':'France','Sisley':'France','Pissarro':'France','Corot':'France','Courbet':'France',
 'Daumier':'France','Delacroix':'France','Degas':'France','Renoir':'France','Cézanne':'France','Vuillard':'France','Fantin':'France','Cottet':'France','Volaire':'France','Vernet':'France','Lorrain':'Italy (Rome)',
 'Kandinsky':'Germany','Jawlensky':'Germany','Böcklin':'Switzerland','Koch':'Austria'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
for k in sorted(A):
    i=ids[k]; r=REC[i]; subj,mood,see,tags,score=A[k]
    ps=[p for p in r['person'] if p.get('role')=='Künstler*in']; raw=' / '.join(p['anzeigename'] for p in ps)
    nm=re.sub(r'\s*\(\d{4}\)$','',ps[0]['anzeigename']); unk=bool(UNK.search(nm))
    artist='Maker unknown' if unk else NAMES.get(ps[0]['anzeigename'],NAMES.get(nm,nm))
    t0=r['titel'].strip(); t=t0.replace('Halbfigut','Halbfigur')
    dl0=(r.get('entstehungszeit') or '').strip(); s_,e_=int(r['anfang']),int(r['ende'])
    dl=re.sub(r'(\d{4})\s*[/-]\s*(\d{4})',r'\1–\2',dl0)
    dl=re.sub(r'^um ','c. ',dl); dl=re.sub(r'^nach ','after ',dl)
    assert re.fullmatch(r'(c\. |after )?\d{4}(–\d{4})?',dl),(i,dl0)
    assert e_<=1930
    y0=(s_+e_)//2
    tec=', '.join(x['term'] for x in r.get('technik',[])); mat=', '.join(x['term'] for x in r.get('material',[]))
    if key(t,artist) in have: t=f"{t}, {r['inventarnummer']}"
    assert key(t,artist) not in have,(i,t); have.add(key(t,artist))
    b=sorted(r['bilder'],key=lambda x:int(x.get('position',0)))[0]; u=b['uuid']; W,H=int(b['width']),int(b['height'])
    base=f'https://expodelivery.bsz-bw.de/iiif/2/skk_{u}'
    region='full'; ar=W/H
    if k in CROPS:
        c=CROPS[k]; region='pct:%.2f,%.2f,%.2f,%.2f'%(c[0]*100,c[1]*100,(c[2]-c[0])*100,(c[3]-c[1])*100); ar=ar*(c[2]-c[0])/(c[3]-c[1])
    img=f'{base}/{region}/1200,/0/default.jpg'; big=f'{base}/{region}/max/0/default.jpg'; th=f'{base}/{region}/500,/0/default.jpg'
    src=f'https://www.kunsthalle-karlsruhe.de/kunstwerke/-//{i}/'
    reg=next((v for kk,v in REG.items() if kk in nm),'Germany')
    n0+=1; vid=f'VAULT-{n0}'
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':'','mediumBlank':True,
      'subjectShort':subj,'emotionShort':mood,'macroRegion':'Europe','macroMedium':'Painting','sourceUrl':src,'museum':'Staatliche Kunsthalle Karlsruhe','note':'','noteSource':src,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' kunsthalle karlsruhe').replace('maker unknown ','')[:400],'isSeed':True,'audit':'verified','grow':'skk',
      'rights':'Public domain (Staatliche Kunsthalle Karlsruhe, CC0 / Public Domain Mark). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'imageUrl':img,'highResUrl':big,'thumbUrl':th,'ar':round(ar,3)}
    if k in CROPS: rec.update({'rawImageUrl':f'{base}/full/1200,/0/default.jpg','rawHighResUrl':f'{base}/full/max/0/default.jpg','crop':CROPS[k]})
    note=(f"Karlsruhe round, 29 Nov 2026. Title, maker and date from the Staatliche Kunsthalle Karlsruhe's own collection data (the expo.bsz-bw.de service behind its online collection; record {i}, inventory {r['inventarnummer']}), "
          f"which marks the work \"Kein Urheberrechtsschutz bzw. Public Domain Mark 1.0\" and the image Public Domain; the museum's CC0 page says images of works no longer in copyright are free for any use. "
          f"The record is in German only, so the title is the holder's German and no medium is shown")
    if tec or mat: note+=f" (the record gives: {tec}{'; ' if tec and mat else ''}{mat})"
    note+=". "
    if dl!=dl0: note+=f"Holder's date line: {dl0}. "
    if e_>s_: note+=f"The year used for the timeline ({y0}) is a rough placing within that date. "
    if t!=t0: note+=f"Holder's title as given: {t0} (a typing slip corrected). "
    if raw!=artist: note+=f"Maker as the record gives it: {raw}. "
    _m=re.findall(r'\d{4}',ps[0].get('sterbedatum','')); dd=_m[-1] if _m else ''
    if dd.isdigit() and int(dd)>1930: note+=f"{artist} died in {dd}; the work is dated {dl} and the free tier rests on the museum's public-domain mark and the date. Take down at once if a rights holder asks. "
    if k in CROPS: note+="Cropped by IIIF region to the painting (a frame or scan edge removed); the uncropped addresses are kept. "
    rec['auditNote']=note+"Image looked at in the holder's own file."
    d.append(rec); added.append((vid,t[:40],artist[:24],dl,dd)); desc.append({'id':vid,'d':see})
    if APPLY:
        v=Image.open(f'big/{i}.jpg').convert('RGB')
        if k in CROPS: c=CROPS[k]; w,h=v.size; v=v.crop((int(c[0]*w),int(c[1]*h),int(c[2]*w),int(c[3]*h)))
        v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/skk.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
