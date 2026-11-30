import json,re,sys,os
from PIL import Image
os.chdir('/home/claude/r78'); exec(open('ann.py').read())
APPLY='--apply' in sys.argv
P={p['oid']:p for p in json.load(open('order.json'))['pool']}; DL=json.load(open('dl.json'))
o=[i for i in json.load(open('picks.json')) if i not in EX and 'succession' not in P[i]['actor']]
PATH='/home/claude/artchive/data/works.js'; s=open(PATH,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
NAMES={'Canaletto (Giovanni Antonio Canal)':'Canaletto','Jean-Baptiste Siméon Chardin':'Jean Siméon Chardin','Jean-Antoine Watteau':'Antoine Watteau',
 'Jacob Isaacksz. van Ruisdael':'Jacob van Ruisdael','Jacopo Palma il Vecchio':'Palma Vecchio','Dieric Bouts the Elder':'Dieric Bouts','Johann Heinrich Wilhelm Tischbein':'Wilhelm Tischbein',
 'Johan Christian Clausen Dahl':'Johan Christian Dahl','Neroccio di Bartolomeo di Benedetto de\' Landi':'Neroccio de\' Landi'}
ANON=('Strasbourg Master','Upper Rhenish Master','Venetian Master')
REG=[('Italy',r'Lorenzetti|Bellini|Rosso|Bronzino|Bulgarini|Martino di|Tiepolo|Catena|Gentile|Meloni|Botticelli|Neroccio|Crivelli|Titian|Mantegna|Fra Angelico|Giordano|Palma|Veneto|Canaletto|Venetian|Segantini'),
 ('Netherlands',r'Bouts|Goes|David|Memling|Christus|Weyden|Eyck|Flémalle|Brueghel|Baburen|Savery|Brouwer|Schalcken|Heem|Ruysch|Hals|Ruisdael|Bosch|Cleve'),
 ('France',r'Vallotton|Chabaud|Matisse|Redon|Robert|Rousseau|Corot|Delacroix|Renoir|Bonnard|Puvis|Monet|Sisley|Courbet|Manet|Degas|Watteau|Chardin|Cézanne|Doré'),
 ('Spain',r'Velázquez|Murillo'),('Belgium',r'Ensor'),('Norway',r'Munch'),('Switzerland',r'Hodler|Böcklin'),('Italy',r'Pidoll|Klinger|Koch|Fohr|Morgenstern|Veit|Blechen|Tischbein|Dahl')]
def region(m,t):
    if 'Dahl' in m: return 'Italy'
    for r,pat in REG:
        if re.search(pat,m): return r
    return 'Germany'
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
def ndate(x):
    x=re.sub(r'^ca\. ','c. ',x.strip()); x=x.replace(' - ca. ','–').replace(' - ','–')
    x=x.replace('ca. 1616 (ca. 1646–1650)','c. 1616 (finished c. 1646–50)')
    return x
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
for i in o:
    p=P[i]; subj,mood,gloss,see,score=A[i]
    nm,role=(p['actor'].split(';')+[''])[:2]; nm=nm.strip(); role=role.strip()
    artist=NAMES.get(nm,nm)
    if nm.startswith(ANON): artist='Maker unknown'
    elif role=='workshop painter': artist='Workshop of '+artist
    elif role=='and workshop painter': artist=artist+' and workshop'
    elif role=='attributed painter': artist='Attributed to '+artist
    t=p['t_en'].replace('\n',' ').strip(); t=re.sub(r'\s+',' ',t)
    dl0=p['date']; dl=ndate(dl0)
    ys=[int(y) for y in re.findall(r'1[2-9]\d\d',dl)]; y0=(ys[0]+ys[-1])//2 if len(ys)<3 else ys[0]
    if y0>1930: print('LATE',i,t); continue
    if key(t,artist) in have: t=f"{t}, {dl}"
    assert key(t,artist) not in have,(i,t); have.add(key(t,artist))
    im=Image.open(f'big/{i}.jpg').convert('RGB'); W,H=im.size
    dims=re.sub(r'^[^:]*:\s*','',p['dims']); dims=re.match(r'([\d.]+ x [\d.]+(?: x [\d.]+)? cm)',dims)
    link=DL.get(i,'').split('/download')[0] or 'https://sammlung.staedelmuseum.de/en'
    med=p['mat'].strip()
    n0+=1; vid=f'VAULT-{n0}'
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'region':region(nm,t),'medium':med,
      'subjectShort':subj,'emotionShort':mood,'sourceUrl':link,'museum':'Städel Museum, Frankfurt am Main','note':'','noteSource':link,'noteRev':4,'iconicScore':score,
      'searchTags':(gloss+' '+artist.lower()+' '+t.lower()+' städel staedel frankfurt').replace('maker unknown ','')[:400],'isSeed':True,'audit':'verified','grow':'staedel',
      'rights':'Städel Museum: CC BY-SA 4.0 for the photograph (the record marks the work Public Domain). Free to use with credit.','photoCredit':'CC BY-SA 4.0 Städel Museum, Frankfurt am Main',
      'rightsTier':'free','labelOnly':True,'seeText':see,'imageUrl':p['th'],'thumbUrl':p['th'].replace('thumb-xl','thumb-lg'),'highResUrl':DL.get(i) or p['th'],'ar':round(W/H,3),
      'macroMedium':'Painting' if 'painting' in p['type'] else 'Drawing & Watercolour'}
    if not med: rec['mediumBlank']=True
    if dims: rec['dimensions']=dims.group(1).replace(' x ',' × ')
    note=(f"Städel round, 30 Nov 2026. Title, maker, date, medium and size from the Städel Museum's own records (its OAI-PMH LIDO feed and work page {link}; inventory {p['inv']}). "
          "The record marks the work Public Domain Mark 1.0; the museum's image licence is CC BY-SA 4.0 with the credit \"CC BY-SA 4.0 Städel Museum, Frankfurt am Main\". ")
    if dl!=dl0: note+=f"Holder's date line: {dl0}. "
    if p['actor'].split(';')[0]!=artist or role not in('painter','draughtsman'): note+=f"Maker as the record gives it: {p['actor']}. "
    if p['death'] and int(p['death'])>1930: note+=f"{artist} died in {p['death']}; the work is dated {dl} and the free tier rests on the holder's mark and the date. Take down at once if a rights holder asks. "
    if p['acq']: note+=f"Acquisition as the record gives it: {p['acq'][:200]}. "
    rec['auditNote']=note+"Image: the museum's 1,024 px screen file; highResUrl is its download link (full PNG)."
    d.append(rec); added.append((vid,t[:36],artist[:28],dl,rec['region'])); desc.append({'id':vid,'d':see})
    if APPLY:
        v=im.copy(); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added))
import collections; print(collections.Counter(x[4] for x in added))
for x in added:
    if x[2]=='Maker unknown' or 'ttrib' in x[2] or 'orkshop' in x[2]: print(' ',x)
if APPLY:
    open(PATH,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/staedel.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
