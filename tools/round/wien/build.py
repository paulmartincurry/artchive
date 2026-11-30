import json,re,sys,os
from PIL import Image
os.chdir('/home/claude/r82'); exec(open('ann.py').read())
APPLY='--apply' in sys.argv
R={o['id']:o for o in json.load(open('recs.json'))}; C=json.load(open('crops.json')); PK=json.load(open('picks.json'))
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
NAMES={'Koloman (Kolo) Moser':'Koloman Moser','Carlo Maratti (Maratta)':'Carlo Maratta','(Hans) Gustav Dittenberger von Dittenberg':'Gustav Dittenberger','Franz Scheyerer (Scheurer)':'Franz Scheyerer','Ludwig Ferdinand Schnorr von Carolsfeld':'Ludwig Ferdinand Schnorr von Carolsfeld'}
REG={'859127':'Italy'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); desc=[]; os.makedirs('/home/claude/artchive/images/wien',exist_ok=True)
for i in PK:
    o=R[i]; subj,mood,gloss,see,score=A[i]
    raw,role=o['people'][0]; m=re.match(r'(.*?)\s*\((\d{4})—(\d{4})\)',raw); nm,dy=(m.group(1),int(m.group(3))) if m else (raw,0)
    artist=NAMES.get(nm,nm)
    t=o['title']
    dl0=re.sub(r'\s+',' ',o['date']).strip(); dl=re.sub(r'^around ','c. ',dl0).replace(' – ','–').replace(' - ','–')
    ys=[int(y) for y in re.findall(r'\d{4}',dl)]; y0=(ys[0]+ys[-1])//2; assert max(ys)<=1930,i
    if key(t,artist) in have: t=f'{t}, {ys[0]}'
    assert key(t,artist) not in have,(i,t); have.add(key(t,artist))
    tech=[x for x in o['tech']]; mat=o['mat']
    if tech and re.match(r'^[a-z ]+$',tech[0]): md=tech[0][0].upper()+tech[0][1:]; md=md if ' on ' in md or not mat else md+' on '+mat[-1]
    elif 'oil paint' in mat: md='Oil on '+[x for x in mat if x!='oil paint'][0]
    else: md=''
    dim=''
    for x in o['dims']:
        mm=re.search(r'(Bildmaß|Höhe×Breite|^)\s*([\d,]+)×([\d,]+) cm',x)
        if mm and 'Rahmen' not in x: dim=f"{mm.group(2)} × {mm.group(3)} cm".replace(',','.'); break
    big=Image.open(f'big/{i}.jpg').convert('RGB'); W,H=big.size
    if i in C:
        b=C[i]; big=big.crop((int(b[0]*W),int(b[1]*H),int(b[2]*W),int(b[3]*H)))
    hv=big.copy(); hv.thumbnail((1600,1600))
    url=f'https://www.paulmartincurry.com/artchive/images/wien/{i}.jpg'; src=f'https://sammlung.wienmuseum.at/en/object/{i}/'
    full=f"https://sammlung.wienmuseum.at/images/objects/{i}/{o['img']}_full.jpg"
    n0+=1; vid=f'VAULT-{n0}'
    lic='CC0' if o['lic']=='CC0' else 'CC BY 4.0'
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':REG.get(i,'Austria (Vienna)'),'medium':md,
      'subjectShort':subj,'emotionShort':mood,'macroRegion':'Europe','macroMedium':'Painting','sourceUrl':src,'museum':'Wien Museum, Vienna','note':'','noteSource':src,'noteRev':4,'iconicScore':score,
      'searchTags':(gloss+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' wien museum vienna')[:400],'isSeed':True,'audit':'verified','grow':'wien',
      'rights':f'Wien Museum: {lic} (the holder\'s licence on the object page). Free to use'+(' with credit.' if lic!='CC0' else '.'),'rightsTier':'free','labelOnly':True,'seeText':see,
      'imageUrl':url,'highResUrl':full,'ar':round(hv.width/hv.height,3)}
    if lic!='CC0': rec['photoCredit']=f"CC BY 4.0 Wien Museum, photo: {o['photo']}" if o['photo'] else 'CC BY 4.0 Wien Museum'
    if dim: rec['dimensions']=dim
    if not md: rec['mediumBlank']=True
    note=(f"Wien Museum round, 30 Nov 2026. Title, maker, date, technique and size from the Wien Museum's own online collection (object {i}, inventory {o['inv']}), read from the object page; the listing came from the collection's own search (paintings, Open Content) in Paul's Chrome. "
          f"The page releases the image under {lic}"+(", asking for the caption “CC BY 4.0 Wien Museum” with author and photographer" if lic!='CC0' else '')+". Titles are the holder's German. ")
    if dl!=dl0: note+=f"Holder's date line: {dl0}. "
    if len(ys)>1 or 'c.' in dl: note+=f"The year used for the timeline ({y0}) is a rough placing within that date. "
    if raw!=artist: note+=f"Maker as the record gives it: {raw}. "
    if dy>1930: note+=f"{artist} died in {dy}; the work is dated {dl} and the free tier rests on the holder's licence and the date. Take down at once if a rights holder asks. "
    if i in C: note+="Cropped to the painting (frame, backdrop and colour bar of the museum's photograph removed); the hosted copy is 1,600 px, the museum's full file is the highResUrl. "
    else: note+="The hosted copy is 1,600 px; the museum's full file is the highResUrl. "
    if not md and o['tech']: note+=f"The record's technique is given only in German ({o['tech'][0]}), so no medium is shown. "
    rec['auditNote']=note+"Image looked at on a contact sheet."
    d.append(rec); desc.append({'id':vid,'d':see}); print(vid,i,t[:34],'|',artist[:22],'|',dl,'|',md,'|',dim)
    if APPLY:
        hv.save(f'/home/claude/artchive/images/wien/{i}.jpg',quality=86)
        v=hv.copy(); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/wien.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
