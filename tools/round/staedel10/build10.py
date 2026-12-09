import json,re,sys,os
from PIL import Image
os.chdir('/home/claude/r175'); exec(open('/home/claude/artchive/tools/round/staedel10/ann10.py').read()); EX=set()
pass
APPLY='--apply' in sys.argv
P={p['oid']:p for p in json.load(open('order.json'))['pool']}; DL=json.load(open('dl10.json'))
o=[i for i in A if i not in EX and 'succession' not in P[i]['actor']]
PATH='/home/claude/artchive/data/works.js'; s=open(PATH,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
NAMES={'Charles François Daubigny':'Charles-François Daubigny','Giovanni Battista Cima da Conegliano':'Cima da Conegliano','Guercino (Giovanni Francesco Barbieri)':'Guercino',
 'Mathis Gothart Nithart called Grünewald':'Matthias Grünewald','Pompeo Girolamo Batoni':'Pompeo Batoni','Rembrandt Harmensz. van Rijn':'Rembrandt van Rijn','Tintoretto':'Jacopo Tintoretto',
 'Jan Cornelisz. Verspronck':'Johannes Cornelisz Verspronck','Master of the St Bartholomew Altar':'Master of the Saint Bartholomew Altar',
 'Giovanni Battista Crespi called Il Cerano':'Cerano (Giovanni Battista Crespi)','Monogrammist AVD oder ADV':'Monogrammist AVD or ADV','Fra Battista Spagnoli ? painter':'Fra Battista Spagnoli','Girolamo da Carpi ? painter':'Girolamo da Carpi'}
ANON=('German, 16th century','Upper Rhine, 15th century','Venetian, 15th century','German, 15th century','Unknown, 18th century','Tyrolean, 15th century','Middle Rhine, 15th century','Upper Rhine, 14th century','Bolognese, 14th century','German, 18th century','German, 19th century','Master of the Middle Rhine ca.','Rhenish Master','Frankfurt Master','Nuremberg Master ca.','Franconian-Swabian Master','Sienese Master','Bruges (?) Master','Umbrian Master','Flemish Master','Dutch Master','Italian Master','French Master','North Netherlandish Master')
REG=[('Germany',r'Fohr.*Heilbronn'),('Italy',r'Reiffenstein.*Saint Mark'),('Russia',r'Malevich|Rauch.*Russian'),('Germany',r'Rottmann.*Turkish'),('United States',r'Jacksonville'),('Indonesia',r'Java'),('France',r'Lismann|Raffet|Le Brun|Guilhem'),('Italy',r'Klinger.*Siena|Rauch|Ramboux|Hessemer.*Assisi|Venetian'),('Netherlands',r'Dusart|Ulhoorn|Fargue|Moucheron|Gogh'),('Indonesia',r'Hauck.*(Papandajan|Java)'),('Palestine',r'Hauck.*Jerusalem'),('Italy',r'Ramberg'),('Switzerland',r'Gout|Lincker'),('Netherlands',r'Gutmann'),('Egypt',r'Hessemer.*(Cairo|Thebes|Egyptian|Kings|Geometric|Hieroglyph)|Hauck.*Cairo'),('Greece',r'Rottmann'),('Norway',r'Munch'),('Switzerland',r'Vallotton'),('Poland',r'Zak'),('England',r'Mary Ellen Best'),('Italy',r'Goethe|Kniep|Fohr|Fries|Géricault|Clovio|Bolognese|Koch.*Rome|Reiffenstein.*Venice|Hessemer.*Piacenza'),('France',r'Linck|Bonnard|Monet|Gillot|Delacroix|Cézanne|Gauguin|Redon|Léger|Meryon|Bourgeois'),('Netherlands',r'Troost|Hendriks|Roedig|Dalens|Ostade|Huysum|Kok|Henstenburgh'),('Italy',r'Martino|Garofalo|Starnina|Badalocchio|Moretto|Primaticcio|Cima|Fei|Batoni|Orlandi|Stanzione|Macrino|Sassoferrato|Aspertini|Barnaba|Meo da|Cerano|dal Ponte|Perugino|Tiepolo|Crespi|Parmigianino|Carpi|Tintoretto|Reni|Raphael|Saliba|Guardi|Lorenzetti|Casentino|Carpaccio|Guercino|Moroni|Sienese|Spagnoli'),
 ('Flanders',r'Jordaens|Cleve|Goes|Bruges|Massys|Brouwer|Teniers|Groote'),
 ('Netherlands',r'Both|Heyden|Fabritius|Goltzius|Cuyp|Heem|Walscapelle|Verspronck|Borch|Codde|Berckheyde|Steen|Bloemaert|Hals|Maes|Aertsen|Ring|Weenix|Mignon|Slabbaert|Rembrandt|Monogrammist'),
 ('Spain',r'Jacomart|Ribera|Covarrubias'),('France',r'Claude|La Hire|Nattier|Pater|Hubert Robert|Daubigny|Moreau|Sérusier|Monticelli'),
 ('Belgium',r'Khnopff|Evenepoel|Meunier'),('Denmark',r'Hammershøi'),('Finland',r'Schjerfbeck'),('Austria',r'Waldmüller'),('England',r'Cameron')]
def region(m,t):
    for r,pat in REG:
        if re.search(pat,m+' '+t): return r
    return 'Germany'
REGX0={'13430z':'Argentina (Tierra del Fuego)','sg516z':'Poland','sg518z':'Poland','1102z':'France','2842z':'Netherlands','16733z':'Italy (Rome)','13142z':'Italy (Venice)','1453z':'Austria','2849z':'Netherlands','1327z':'Switzerland','7207z':'Austria (Tyrol)'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
def ndate(x):
    x=re.sub(r'^ca\. ','c. ',x.strip()); x=x.replace(' - ca. ','–').replace(' - ','–')
    x=x.replace('ca. 1616 (ca. 1646–1650)','c. 1616 (finished c. 1646–50)')
    x=x.replace('August 17, 1882–August 18, 1882','17–18 August 1882')
    return x
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
for i in o:
    p=P[i]; subj,mood,gloss,see,score=A[i]
    nm,role=(p['actor'].split(';')+[''])[:2]; nm=nm.strip(); role=role.strip()
    if '?' in nm: nm=nm.split('?')[0].strip(); role='attributed painter'
    artist=NAMES.get(nm,nm)
    if nm.startswith(ANON): artist='Maker unknown'
    elif role=='workshop painter': artist='Workshop of '+artist
    elif role=='and workshop painter': artist=artist+' and workshop'
    elif role in('attributed painter','attributed draughtsman'): artist='Attributed to '+artist
    elif role.startswith('circle'): artist='Circle of '+artist
    if i in AO: artist=AO[i]
    t=p['t_en'].replace('\n',' ').strip(); t=re.sub(r'\s+',' ',t).replace('Saintt','Saint'); tor=None
    if i in TT:
        en,br=TT[i]; tor=p['t_en'] if br else None; t=f'{en} ({br})' if br else en
    dl0=p['date']; dl=ndate(dl0)
    ys=[int(y) for y in re.findall(r'1[2-9]\d\d',dl)]; y0=(ys[0]+ys[-1])//2 if len(ys)<3 else ys[0]
    if y0>1930: print('LATE',i,t); continue
    if key(t,artist) in have: t=f"{t}, {dl}"
    assert key(t,artist) not in have,(i,t); have.add(key(t,artist))
    im=Image.open(f'big/{i}.jpg').convert('RGB'); W,H=im.size
    dims=re.sub(r'^[^:]*:\s*','',p['dims']); dims=re.match(r'([\d.]+ x [\d.]+(?: x [\d.]+)? cm)',dims)
    link=DL.get(i,'').split('/download')[0] or 'https://sammlung.staedelmuseum.de/en'
    med=MD.get(i,p['mat'].strip())
    if not med:
        mm=re.search(r'Physical Description: (.*)',open(f'src/{i}.txt').read())
        if mm: med=mm.group(1).strip()
    n0+=1; vid=f'VAULT-{n0}'
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'region':REGX.get(i,REGX0.get(i,region(nm,t))),'medium':med,
      'subjectShort':subj,'emotionShort':mood,'sourceUrl':link,'museum':'Städel Museum, Frankfurt am Main','note':'','noteSource':link,'noteRev':4,'iconicScore':score,
      'searchTags':(gloss+' '+artist.lower()+' '+t.lower()+' städel staedel frankfurt').replace('maker unknown ','')[:400],'isSeed':True,'audit':'verified','grow':'staedel10',
      'rights':'Städel Museum: CC BY-SA 4.0 for the photograph (the record marks the work Public Domain). Free to use with credit.','photoCredit':'CC BY-SA 4.0 Städel Museum, Frankfurt am Main',
      'rightsTier':'free','labelOnly':True,'seeText':see,'imageUrl':p['th'],'thumbUrl':p['th'].replace('thumb-xl','thumb-lg'),'highResUrl':DL.get(i) or p['th'],'ar':round(W/H,3),
      'macroMedium':{'painting (artwork)':'Painting','drawing':'Drawing & Watercolour','art print':'Print','sculpture':'Sculpture','photograph':'Photograph'}.get(p['type'],'Painting')}
    if tor: rec['titleOriginal']=tor
    if not med: rec['mediumBlank']=True
    if dims: rec['dimensions']=dims.group(1).replace(' x ',' × ')
    note=(f"Städel round ten (prints and drawings), 8 Dec 2026. Title, maker, date, medium and size from the Städel Museum's own records (its OAI-PMH LIDO feed and work page {link}; inventory {p['inv']}). "
          "The record marks the work Public Domain Mark 1.0; the museum's image licence is CC BY-SA 4.0 with the credit \"CC BY-SA 4.0 Städel Museum, Frankfurt am Main\". ")
    if tor: note+=f"Holder's title: {tor}. English title by Claude, from the holder's German."+' '
    if dl!=dl0: note+=f"Holder's date line: {dl0}. "
    if p['actor'].split(';')[0]!=artist or role not in('painter','draughtsman','artist','sculptor (male)','photographer','printmaker','draughtswoman','painter (female)'): note+=f"Maker as the record gives it: {p['actor']}. "
    if p['death'] and int(p['death'])>1930: note+=f"{artist} died in {p['death']}; the work is dated {dl} and the free tier rests on the holder's mark and the date. Take down at once if a rights holder asks. "
    if p['acq']: note+=f"Acquisition as the record gives it: {p['acq'][:200]}. "
    rec['auditNote']=note+"Image: the museum's 1,024 px screen file; highResUrl is its download link (full PNG)."
    d.append(rec); added.append((vid,t[:36],artist[:28],dl,rec['region'])); desc.append({'id':vid,'d':see})
    if APPLY:
        v=im.copy(); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added))
import collections; print(collections.Counter(x[4] for x in added))
for x in added:
    print(x)
for x in []:
    if x[2]=='Maker unknown' or 'ttrib' in x[2] or 'orkshop' in x[2]: print(' ',x)
if APPLY:
    open(PATH,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/staedel10.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
