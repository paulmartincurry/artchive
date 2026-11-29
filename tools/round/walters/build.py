import json,re,sys,os,csv
from PIL import Image
sys.path.insert(0,'/home/claude/r68'); exec(open('/home/claude/r68/ann.py').read())
APPLY='--apply' in sys.argv
os.chdir('/home/claude/r68')
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
W='/home/claude/waltersartmuseum/api-thewalters-org/'
R={x['AccessionNumber']:x for x in csv.DictReader(open(W+'art.csv',encoding='utf-8'))}
CR={x['id']:x for x in csv.DictReader(open(W+'creators.csv',encoding='utf-8'))}
MED={x['AccessionNumber']:x for x in csv.DictReader(open(W+'media.csv',encoding='utf-8')) if x.get('IsPrimary')=='1'}
FIN=json.load(open('final.json')); CROP=json.load(open('crops.json')); Q=json.load(open('q.json'))
FILE=json.load(open('files.json'))
DROPLATE=set(json.load(open('droplate.json'))) if os.path.exists('droplate.json') else set()
# maker overrides: painter where the record names one beside the text's author or scribe; '' = maker unknown
MK={'W.624.98A':'Dharmadasa','W.624.59A':'Sanwalah','W.624.42A':'Husayn Naqqash','W.539.68R':"T'oros Roslin",'W.539.23R':"T'oros Roslin",'W.539.8R':"T'oros Roslin",
 'W.624.153B':'','W.624.139A':'','W.624.66B':'','W.602.216A':'','W.602.278B':'','W.596.7A':'','W.596.29B':'','W.596.22B':'','W.596.16A':'','W.596.21B':'',
 'W.692':'','W.684':'','W.658.56A':'','W.658.185B':'','W.610.47A':'','W.592.85B':'','W.644.116A':'','W.750':'','W.675':'','W.4.90V':'','W.538.5R':'','W.17.9R':'','W.34.29R':'',
 'W.650.22B':'','W.648.75B':'','W.629.41A':'','W.593.38B':'','W.606.56A':'','W.611.32B':'','W.601.157A':'','W.659.9B':'','W.666.27A':'','W.649.13A':"Muhammad `Ali Naqqash Mashhadi",'W.613.26B':'Dharm Das','F.329':'Chokha','44.97':'Mosan workshop','82.25':'Kawashima Jimbei II (workshop)','44.589':'Louis Comfort Tiffany','37.2010':'Hieronymus Francken II and Jan Brueghel the Elder'}
NAMEMAP={'Sir Lawrence Alma-Tadema, R.A., O.M.':'Lawrence Alma-Tadema','Edouard Manet':'Édouard Manet','Joseph Mallord William Turner':'J. M. W. Turner','El Greco (Domenikos Theotokopoulos)':'El Greco',
 'Lucas Cranach the elder':'Lucas Cranach the Elder','Jacob Jordaens the elder':'Jacob Jordaens'}
CULT=['Indian','Iranian','Persian','Thai','Chinese','Japanese','Korean','Russian','Greek','French','German','English','Flemish','Spanish','Italian','Islamic','Armenian','Venetian','Byzantine','Turkish','Ottoman','Langobardic','Netherlandish']
PERW=r'period|dynasty|Renaissance|Baroque|Medieval|Modern|Gothic|Romanesque|Mughal|Timurid|Safavid|Qajar|Ottoman|Edo|Meiji|Ming|Qing|Rattanakosin|Joseon|Centuries|Solomonic|Gondarine|Turkman|Shaybanid|Carolingian|Byzantine|Ilkhanid|Mamluk'
def strip_tail(t):
    while t.endswith(')'):
        dep=0
        for i in range(len(t)-1,-1,-1):
            dep+= t[i]==')'; dep-= t[i]=='('
            if dep==0: break
        inner=t[i+1:-1]
        if re.search(PERW,inner) or ';' in inner: t=t[:i].rstrip()
        else: break
    return t
def clean_date(t):
    t=strip_tail(t)
    t=re.sub(r'[^/;:\-–]*?\bA[HM]/AD\s+','',t)
    t=re.sub(r'[^/;:\-–]*?\bAH/([^;]*?)\s+AD\b',r'\1',t); t=re.sub(r':(?=\S)',': ',t)
    t=re.sub(r'^ca\.\s*','c. ',t).replace('ca.','c.'); t=re.sub(r'(\d)\s*-\s*(\d)',r'\1–\2',t); t=t.replace('c.1','c. 1')
    t=re.sub(r'century\s*-\s*','century–',t); t=t.replace('mid-','mid ')
    return t.strip()
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
NAT={'French':('France','Europe'),'Italian':('Italy','Europe'),'British':('England','Europe'),'English':('England','Europe'),'American':('United States','Americas'),'Flemish':('Flanders','Europe'),
 'Dutch':('Netherlands','Europe'),'German':('Germany','Europe'),'Spanish':('Spain','Europe'),'Belgian':('Belgium','Europe'),'Russian':('Russia','Europe'),'Greek':('Greece (Crete)','Europe'),
 'Japanese':('Japan','East & Inner Asia'),'Chinese':('China','East & Inner Asia'),'Indian':('India','Near East & South Asia'),'Persian':('Iran','Near East & South Asia'),'Iranian':('Iran','Near East & South Asia'),
 'Thai':('Thailand','East & Inner Asia'),'Armenian':('Armenia (Cilicia)','Near East & South Asia'),'Ottoman':('Turkey (Ottoman Empire)','Near East & South Asia'),'Turkish':('Turkey (Ottoman Empire)','Near East & South Asia'),
 'Netherlandish':('Netherlands','Europe'),'Venetian':('Italy (Venice)','Europe'),'Langobardic':('Italy (Lombard)','Europe'),'Mosan':('Meuse valley','Europe'),'Byzantine':('Byzantine tradition','Europe')}
RX={'37.316':('India (Agra)','Near East & South Asia'),'37.193':('Syria (Damascus)','Near East & South Asia'),'37.84':('Syria','Near East & South Asia'),'37.883':('France','Europe'),
 'W.539.68R':('Armenia (Cilicia)','Near East & South Asia'),'W.539.23R':('Armenia (Cilicia)','Near East & South Asia'),'W.539.8R':('Armenia (Cilicia)','Near East & South Asia'),'W.538.5R':('Armenia','Near East & South Asia'),
 'W.658.56A':('Turkey (Ottoman Empire)','Near East & South Asia'),'W.658.185B':('Turkey (Ottoman Empire)','Near East & South Asia'),'W.666.27A':('Turkey (Ottoman Empire)','Near East & South Asia'),'W.659.9B':('Turkey (Ottoman Empire)','Near East & South Asia'),
 'W.592.85B':('Egypt or Syria','Near East & South Asia'),'W.750':('Iraq or Syria','Near East & South Asia'),'W.675':('Iraq or Syria','Near East & South Asia'),'W.923':('Italy','Europe'),
 'W.4.90V':('Germany','Europe'),'W.17.9R':('France or Spain','Europe'),'W.34.29R':('England','Europe'),'W.106.8R':('England (Oxford)','Europe'),'W.106.4R':('England (Oxford)','Europe'),'W.109.27V':('France','Europe'),
 'W.168.52V':('Netherlands (Utrecht)','Europe'),'W.322.215R':('Italy (Venice)','Europe'),'44.255':('Italy (Lombard)','Europe'),'44.97':('Meuse valley','Europe'),'37.2629':('England','Europe'),'37.2772':('United States','Americas'),'37.2766':('United States (Boston)','Americas'),'F.329':('India (Rajasthan)','Near East & South Asia'),'37.629':('Greece','Europe')}
added=[];desc=[]; n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-'))
os.makedirs('/home/claude/vis/img',exist_ok=True)
for acc in FIN:
    if acc in DROPLATE: continue
    x=R[acc]; subj,mood,see,tags,score=A[acc]
    t0=x['Title'].replace('""','"').strip(); t=t0
    ids=[i for i in x['Creators'].split('|') if i]; names=[(CR.get(i) or {}).get('name','') for i in ids]
    if acc in MK: artist=MK[acc] or 'Maker unknown'
    else:
        nm=names[0] if names else ''
        artist='Maker unknown' if (not nm or nm in CULT or ';' in nm) else NAMEMAP.get(nm,nm)
    q=Q.get(acc,'')
    natm=q if q in NAT else None
    cul=x['Culture']+' '+' '.join(names)+' '+x['CollectionID']
    if acc in RX: reg,mr=RX[acc]
    elif natm: reg,mr=NAT[natm]
    else:
        hit=next((NAT[k] for k in NAT if k in cul),None)
        if not hit:
            if 'Mughal' in x['DateText'] or 'Indian' in q: hit=NAT['Indian']
            elif re.search(r'Safavid|Timurid|Qajar|AH',x['DateText']): hit=NAT['Iranian']
            elif acc.startswith('2010.12') or acc.startswith('35.26'): hit=NAT['Thai']
            elif acc.startswith('35.168') or acc.startswith('35.17') or acc.startswith('35.30'): hit=NAT['Japanese']
            elif acc.startswith('35.'): hit=NAT['Chinese']
        if not hit: print('NOREG',acc,cul,q[:80]); hit=('','?')
        reg,mr=hit
    yb,ye=int(x['DateBeginYear'] or 0),int(x['DateEndYear'] or 0)
    dl0=x['DateText'].strip(); dl=clean_date(dl0); _unused=re.sub(r'\s*\((?:Renaissance|Baroque|Medieval|Late Medieval|Early Modern|High Renaissance|Early Renaissance|Gothic|Romanesque|Mughal|Timurid|Safavid|Qajar|Ottoman|Edo|Meiji[^)]*|Edo-Meiji|Ming|Qing[^)]*|Rattanakosin|Modern|late Baroque|Early Medieval|Joseon[^)]*|18th and 19th Centuries)\)\s*$','',dl0)
    dl=re.sub(r'^ca\.\s*','c. ',dl).replace('ca.','c.'); dl=re.sub(r'(\d)\s*-\s*(\d)',r'\1–\2',dl); dl=dl.replace('c.1','c. 1')
    if not dl or not yb: raise SystemExit(f'no date {acc} {dl0}')
    y0=(yb+ye)//2 if ye else yb
    yy=[int(v) for v in re.findall(r'(?<!\d)(1[0-9]{3})(?!\d)',dl)]
    if acc=='W.683': y0=1590
    elif yy and not re.search(r'century|before|after',dl): y0=(yy[0]+yy[1])//2 if len(yy)>1 else yy[0]
    assert 600<y0<=1930 and max(yb,ye)<=1930,(acc,dl0,yb,ye)
    rough=not re.fullmatch(r'(c\. )?\d{4}',dl)
    if key(t,artist) in have and re.fullmatch(r'\d{4}',dl): t=f'{t}, {dl}'
    if key(t,artist) in have: t=f'{t}, {acc}'
    assert key(t,artist) not in have,(acc,t); have.add(key(t,artist))
    med=x['Medium'].strip(); med=med[0].upper()+med[1:] if med else ''
    dim=x['Dimensions'].strip()
    if acc.startswith('37.') or acc in ('35.301','35.104C','35.104G','35.37','35.266','35.265','35.267') or acc.startswith('2010.'): mm='Painting'
    elif acc.startswith(('44.','43.','67.','46.')): mm='Sculpture & Metalwork'
    elif acc=='82.25': mm='Diagram, Cyanotype & Textile'
    else: mm='Scroll & Paper'
    f=FILE[acc]; url='https://art.thewalters.org/images/art/'+f
    cw,ch=CROP[acc]; ar=round(cw/ch,3)
    n+=1; vid=f'VAULT-{n}'; src=f'https://art.thewalters.org/object/{acc}/'
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mr,'macroMedium':mm,
      'sourceUrl':src,'museum':'Walters Art Museum, Baltimore','note':'','noteSource':src,'noteRev':4,'iconicScore':score,'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' walters art museum baltimore')[:400],'isSeed':True,'audit':'verified','grow':'walters',
      'rights':'Public domain (Walters Art Museum, CC0). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'ar':ar,'imageUrl':url,'highResUrl':url}
    if dim: rec['dimensions']=dim
    if not med: rec['mediumBlank']=True
    note=f"Walters round, 29 Nov 2026. Title, maker, date, medium and size from the museum's open-data record ({acc}, github.com/WaltersArtMuseum/api-thewalters-org); the object page carries the museum's Creative Commons Zero mark, and the museum's rights page says it has adopted CC0 for its digital images for any use. Provenance on the record: {x['Provenance'][:300].strip()}"
    allnames='; '.join(n_ for n_ in names if n_)
    if artist=='Maker unknown':
        note+=f" The record names no painter{(' (it names '+allnames+', the text’s author, scribe or a culture label)') if allnames else ''}; culture on the record: {x['Culture'] or x['CollectionID']}."
    elif artist!=(names[0] if names else artist): note+=f" Maker as the record gives it: {allnames}."
    if t!=t0: note+=f" Holder's title as given: {t0}."
    if dl!=dl0: note+=f" Holder's date line: {dl0}."
    if rough: note+=f" The year used for the timeline ({y0}) is a rough placing within that date."
    if acc in ('82.25',): note+=" The record gives the maker as the workshop of Kawashima Jimbei II, the Kyoto weaving firm that made it."
    if acc=='44.97': note+=" The record gives the maker as a Mosan workshop (workshop of Godefroid de Huy); medieval enamels are credited to workshops."
    if re.search(r'Tiffany',artist): note+=" Tiffany died in 1933; the work is dated 1900–1902 and the free tier rests on the museum's CC0 mark and the date. Take down at once if a rights holder asks."
    if acc.startswith('W.') and acc[2:3] in '0123456789' and not acc.startswith(('W.4.','W.17','W.34','W.1')): pass
    rec['auditNote']=note+" Image looked at in the museum's own file."
    d.append(rec); added.append((vid,acc,t[:40],artist[:24],dl,y0,mm[:6],reg[:16],mr[:6],ar)); desc.append({'id':vid,'d':see})
    if APPLY:
        v=Image.open(f'crops/{acc}.png').convert('RGB'); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
print(len(added)); [print(' ',x_) for x_ in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/walters.jsonl','w').write('\n'.join(json.dumps(x_,ensure_ascii=False) for x_ in desc)); print('APPLIED')
