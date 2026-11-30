# Getty antiquities provenance re-pull, 30 Nov 2026. Reads /home/claude/r85 (Linked Art records of every antiquity on view at the Villa).
import json,re,sys,os
from PIL import Image
RD='/home/claude/r85'; exec(open(RD+'/ann.py').read())
APPLY='--apply' in sys.argv
Rr={r['id']:r for r in json.load(open(f'{RD}/pool.json'))}; ids=json.load(open(f'{RD}/final.json'))
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
U='Europe'; N='Near East & South Asia'; A_='Africa, Oceania & Indigenous Americas'
def region(c):
    if re.search(r'Romano-Egyptian',c): return 'Egypt (Roman)',A_
    if re.search(r'Bactrian',c): return 'Bactria (Central Asia)',N
    if re.search(r'Anatolian',c): return 'Anatolia',N
    if re.search(r'Etrusc',c): return 'Etruria',U
    if re.search(r'Italic',c): return 'Italy',U
    if re.search(r'Gallo-Roman',c): return 'Gaul (Roman)',U
    if re.search(r'Cycladic',c): return 'Cyclades',U
    if re.search(r'South Italian|Sicilian|Campanian',c): return 'Southern Italy (Greek)',U
    if re.search(r'East Greek',c): return 'East Greece',U
    if re.search(r'Roman',c): return 'Roman Empire',U
    if re.search(r'Attic',c): return 'Greece (Attic)',U
    if re.search(r'Lakonian',c): return 'Greece (Lakonia)',U
    if re.search(r'Mycenaean',c): return 'Greece (Mycenaean)',U
    return 'Greece',U
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650'
def fdate(t): t=t.replace('B.C.','BCE').replace('A.D. ','').replace(' A.D.',' CE'); return re.sub(r'^about ','c. ',t)
GF={'Painting':'Full-Bleed Color'}
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
for i in ids:
    r=Rr[i]; subj,mood,see,tags,score=A[r['acc']]
    t=re.sub(r'\s+',' ',r['title']).strip(); mk=[m for m in r['makers'] if m and m!='Unknown']
    artist=('Attributed to '+mk[0]) if mk and re.search(r'Painter|Group',mk[0]) else (mk[0] if mk else 'Maker unknown')
    if r['acc']=='78.AA.61': artist='Maker unknown (restored by Lambert-Sigisbert Adam)'
    if key(t,artist) in have: t=f"{t}, {r['acc']}"
    assert key(t,artist) not in have,(i,t); have.add(key(t,artist))
    y0=int(re.match(r'(-?\d+)-',r['b']).group(1)); y1=int(re.match(r'(-?\d+)-',r['e']).group(1)); ym=(y0+y1)//2
    if r['acc']=='78.AA.61': ym=175
    reg,mac=region(' '.join(r['culture'])); dl=fdate(r['disp'] or f'{y0}–{y1}')
    n0+=1; vid=f'VAULT-{n0}'; img=r['img']; url=r['home']
    paint=r['acc'][3:5] in ('AP','AG','AH')
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'Full-Bleed Color' if paint else '3D Totem & Silhouette','craftSpec':'',
      'region':reg,'medium':(r['medium'] or [''])[0],'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':'Painting' if r['acc'][3:5] in ('AP','AG') else 'Sculpture & Metalwork',
      'imageUrl':img.replace('/full/full/','/full/1200,/'),'highResUrl':img,'sourceUrl':url,'museum':'J. Paul Getty Museum, Los Angeles','note':'','noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' getty villa')[:400],'isSeed':True,'audit':'verified','grow':'provenance',
      'rights':'Public domain (Getty Open Content). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    if r['dims']:
        m=re.search(r'([\d.]+ ?× ?[\d.]+(?: ?× ?[\d.]+)? cm|[\d.]+ cm)',r['dims'][0]); 
        if m: rec['dimensions']=m.group(1)
    if not rec['medium']: rec['mediumBlank']=True
    prov=re.sub(r'Provenance Acquisition for [^)]*\) ','',r['prov'])
    note=(f"Provenance re-pull, 30 Nov 2026 (Paul's call the same day: a work a reputable museum owns, shows and releases free can come in, including antiquities without early paperwork; "
          f"returned, seized or criminal-case objects stay out). Title, date, culture, medium and size from the J. Paul Getty Museum's own record ({r['acc']}) via its Linked Art data; image released as Open Content (No Copyright, metadata CC0); "
          f"on view ({r['loc']}). Culture as the record gives it: {', '.join(r['culture'])}. Holder's maker line: {', '.join(r['makers']) or 'none'}. Holder's provenance: {prov[:800] or 'none given'}. "
          f"Every Villa antiquity whose provenance or citations name Symes, Medici, Hecht, Becchina, Aboutaam or Tchacos was left out, as was the Victorious Youth (77.AB.30), which an Italian court has ordered confiscated.")
    if y0!=y1: note+=f" The year used for the timeline ({ym}) is a rough placing within that date."
    rec['auditNote']=note+" Image looked at on a contact sheet."
    im=Image.open(f'{RD}/th/{i}.jpg').convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,t[:40],artist[:20],dl,ym,reg)); desc.append({'id':vid,'d':see})
    if APPLY:
        v=im.copy(); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added[:200]]; print(n0)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/gettyprov.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
