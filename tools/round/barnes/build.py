import json,re,sys,os
sys.path.insert(0,'/home/claude/r63'); from ann import *
from PIL import Image
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
R=json.load(open('pool.json'))
MAP={'Alfred Maurer':'Alfred H. Maurer','Arthur Davies':'Arthur B. Davies','Chaim Soutine':'Chaïm Soutine','Hans Baldung':'Hans Baldung Grien','Henri Cross':'Henri-Edmond Cross','Pierre-Auguste Renoir':'Auguste Renoir','Unidentified Maker':'Maker unknown','Unidentified artist':'Maker unknown'}
US={'Ernest Lawson','Alfred H. Maurer','Arthur B. Davies','Charles Prendergast','Maurice Prendergast','Jerome Myers','Johann Eyer','John Kane','José Aragon','José Raphael Aragon','Pedro Fresquis','Marsden Hartley','Samuel Slank','Charles Demuth'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
YEAR={'5734':1750,'6593':1200,'6596':1390,'6589':1250,'3577':1892,'6076':1865}
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]
for k,(subj,mood,see,tags,score) in A.items():
    r=R[k]; assert int(r['objRightsTypeId']) in (4,7,8,10),k
    artist=MAP.get(r['people'],r['people']); dy=int(r.get('deathDate') or 0)
    t0=r['title'].strip(); dl=r['displayDate'].strip(); dl=dl[0].lower()+dl[1:] if dl[:7] in('Between',) else dl
    dl=re.sub(r'(\d)-(\d)',r'\1–\2',dl)
    ys=[int(x) for x in re.findall(r'\b(1[0-9]{3})\b',dl)]; y0=YEAR.get(k) or (ys[0] if ys else None); assert y0 and max(ys or [y0])<=1930,(k,dl)
    t=t0
    if key(t,artist) in have: t=f'{t}, {y0}'
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    med=r['medium'].strip(); cl=r['classification']; cul=r.get('culture') or ''
    m=re.search(r'\(([\d.]+) [x×] ([\d.]+) cm\)',r.get('dimensions') or ''); dim=f'{m.group(1)} × {m.group(2)} cm' if m else ''
    if cul=='Navajo': reg,mr='United States (Diné / Navajo)','Africa, Oceania & Indigenous Americas'
    elif artist in US or 'American' in cul: reg,mr='United States','Americas'
    elif 'English' in cul: reg,mr='England','Europe'
    elif cul=='German' or artist=='Hans Baldung Grien': reg,mr='Germany','Europe'
    elif artist in('Canaletto','Gherardo Starnina'): reg,mr='Italy','Europe'
    elif artist=='Paul Gauguin' and k=='5677': reg,mr='French Polynesia (Tahiti)','Europe'
    elif artist=='Henri Matisse' and k in('6969','5780'): reg,mr=('Morocco (Tangier)' if k=='6969' else 'France'),'Europe'
    else: reg,mr='France','Europe'
    mm='Diagram, Cyanotype & Textile' if cl=='Textiles' else 'Scroll & Paper' if (cl!='Paintings' or re.search(r'pastel|watercolor|gouache|paper\b',med,re.I)) else 'Painting'
    im=Image.open(f'l/{k}.jpg'); n+=1; vid=f'VAULT-{n}'; url=f'https://collection.barnesfoundation.org/objects/{k}'
    base='https://d2r83x5xt28klo.cloudfront.net'
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mr,'macroMedium':mm,
      'sourceUrl':url,'museum':'Barnes Foundation, Philadelphia','note':'','noteSource':url,'noteRev':4,'iconicScore':score,'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' barnes foundation')[:400],'isSeed':True,'audit':'verified','grow':'barnes',
      'rights':'Public domain (Barnes Foundation). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'ar':round(im.width/im.height,3),
      'imageUrl':f"{base}/{k}_{r['imageSecret']}_b.jpg",'highResUrl':f"{base}/{k}_{r['imageOriginalSecret']}_o.jpg"}
    if dim: rec['dimensions']=dim
    note=f"Barnes Foundation round, 29 Nov 2026. Title, maker, date, medium and size from the Barnes's online collection record ({r['invno']}), which marks the work Public Domain; the Barnes's Open Access page says it believes such works free of known copyright restrictions and offers the image for any use, commercial or not."
    if artist!=r['people']: note+=f" Maker as the Barnes gives it: {r['people']}."
    if cul and artist=='Maker unknown': note+=f" The Barnes gives the culture as {cul}."
    if t!=t0: note+=f" Holder's title as given: {t0} (the year is added because another work here shares the title)."
    if k in YEAR: note+=f" The year used for the timeline ({y0}) is a rough placing from the holder's date line."
    if dy>1930: note+=f" The maker died in {dy}; the free tier rests on the Barnes's Public Domain mark alone. Take down at once if a rights holder asks."
    if dy==0 and artist!='Maker unknown': note+=" The maker's dates are not on record."
    rec['auditNote']=note+" Image looked at on a contact sheet."
    d.append(rec); added.append((vid,k,t[:50],artist[:22],dl,y0,mm[:8],reg[:14],dim)); desc.append({'id':vid,'d':see})
    if APPLY:
        im=im.convert('RGB'); im.thumbnail((500,500)); im.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    open('/home/claude/vis/desc/barnes.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
