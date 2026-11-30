import json,re,sys,os
from PIL import Image
os.chdir('/home/claude/r77'); exec(open('ann2.py').read())
APPLY='--apply' in sys.argv
D=json.load(open('order.json'));POOL={p['id']:p for p in D['pool']}
RECS={o['id']:o for o in json.load(open('recs3.json'))}
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
NAMES={'Hans Baldung gen. Grien':'Hans Baldung Grien','Lucas Cranach d. Ä.':'Lucas Cranach the Elder','Lucas Cranach d. J.':'Lucas Cranach the Younger','Raffael':'Raphael',
 'Tiziano Vecellio, gen. Tizian':'Titian','Rembrandt (Harmensz. van Rijn)':'Rembrandt van Rijn','Diego Rodríguez de Silva y Velázquez':'Diego Velázquez',
 'Joseph Mallord William Turner':'J. M. W. Turner','Bartolomé Esteban Murillo':'Bartolomé Esteban Murillo','Dieric Bouts d. Ä.':'Dieric Bouts','Hans Rottenhammer d. Ä.':'Hans Rottenhammer',
 'James Sidney Ensor':'James Ensor','Pieter Bruegel d. Ä.':'Pieter Bruegel the Elder','Jan Brueghel d. Ä.':'Jan Brueghel the Elder','Hans Holbein d. Ä.':'Hans Holbein the Elder',
 'Hans Holbein d. J.':'Hans Holbein the Younger','Jan Gossaert gen. Mabuse':'Jan Gossaert','Meister des Marienlebens':'Master of the Life of the Virgin','Pierre-Auguste Renoir':'Auguste Renoir','Henri Edmond Cross':'Henri-Edmond Cross','Francisco José de Goya y Lucientes':'Francisco de Goya','Jean-Baptiste Siméon Chardin':'Jean-Baptiste-Siméon Chardin'}
PAREN={'El Greco':'El Greco','Matthias Grünewald':'Matthias Grünewald','Claude Lorrain':'Claude Lorrain','Giovanni Antonio Canal':'Canaletto','Jacopo Tintoretto':'Jacopo Tintoretto',
 'Il Sodoma':'Il Sodoma','Masolino':'Masolino','Cima da Conegliano':'Cima da Conegliano','Francesco Francia':'Francesco Francia','Jacopo Negretti':'Palma Vecchio','Guido Reni':'Guido Reni','Peter Candid':'Peter Candid','Paolo Veronese':'Paolo Veronese','Fra Carnevale':'Fra Carnevale','Francisco de Zurbarán':'Francisco de Zurbarán','Giovanni Antonio Canal':'Canaletto'}
REG={'Altdeutsche Malerei':'Germany','Deutsche Malerei':'Germany','Italienische Malerei':'Italy','Flaemische Malerei':'Flanders','Hollaendische Malerei':'Netherlands','Franzoesische Malerei':'France','Altniederlaendische Malerei':'Netherlands','Spanische Malerei':'Spain'}
MOD={'Gogh':'France','Cézanne':'France','Monet':'France','Manet':'France','Degas':'France','Gauguin':'French Polynesia','Delaunay':'France','Léger':'France','Gris':'France','Matisse':'France','Girieud':'France','Daumier':'France','Delacroix':'France','Ensor':'Belgium','Thorn-Prikker':'Germany','Klimt':'Austria','Schiele':'Austria','Hodler':'Switzerland','Segantini':'Switzerland','Jawlensky':'Germany','Munch':'Norway','Signac':'France','Cross':'France','Manguin':'France','Renoir':'France','Courbet':'France','Turner':'Belgium','Gainsborough':'England','Kandinsky':'Germany','Klee':'Germany'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
def ndate(x):
    x=x.replace('\n',' ').strip()
    x=re.sub(r'\s*\(zugeschrieben\)','',x)
    x={'ca. 1303/06 vor 1312/13':'c. 1303–06','1470er/80er Jahre':'1470s–80s','um 1500 bzw. 1506/07':'c. 1500 or 1506–07','1580 und 1595':'1580 and 1595'}.get(x,x)
    x=re.sub(r'^um ','c. ',x); x=re.sub(r'^ca\. ','c. ',x); x=re.sub(r'^wohl ','probably ',x); x=re.sub(r'^kurz nach ','shortly after ',x); x=re.sub(r'^nach ','after ',x)
    x=re.sub(r'(\d{4})\s*-\s*(\d{2,4})\b',r'\1–\2',x); x=re.sub(r'(\d{4})/(\d{2,4})\b',r'\1–\2',x)
    return x
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
os.makedirs('/home/claude/artchive/images/pinakothek',exist_ok=True)
for i in sorted(A):
    o=RECS[i]; p=POOL[i]; subj,mood,gloss,see,score=A[i]
    raw=o['m']; artist=NAMES.get(raw)
    if not artist:
        artist=next((v for k,v in PAREN.items() if raw.startswith(k)),raw)
    att=o['att'].strip()
    if att=='(zugeschrieben)': artist='Attributed to '+artist
    elif att=='(und Werkstatt)': artist=artist+' and workshop'
    elif att=='mit Jan Wildens': artist=artist+' with Jan Wildens'
    if re.match(r'^(Bayerisch|Kölnisch|Tirol|Florentinisch)',raw): artist='Maker unknown'
    t=o['t'].split('\n')[0].strip()
    dl0=o['date']; dl=ndate(dl0)
    ys=[int(y) for y in re.findall(r'1[2-9]\d\d',dl)]; y0=(ys[0]+ys[-1])//2
    if key(t,artist) in have: t=f"{t}, {dl}"
    if key(t,artist) in have: t=f"{t} ({o['inv']})"
    assert key(t,artist) not in have,(i,t); have.add(key(t,artist))
    reg='Austria' if raw.startswith('Tirol') else REG.get(p['dep']) or next((v for k,v in MOD.items() if k in raw),'Germany')
    im=Image.open(f'big/{i}.jpg').convert('RGB'); W,H=im.size
    url=f'https://www.paulmartincurry.com/artchive/images/pinakothek/{i}.jpg'
    museum=o['stock'].replace('Bayerische Staatsgemäldesammlungen – ','').replace(' München',', Munich')
    museum=museum if museum and museum!='Bayerische Staatsgemäldesammlungen' else 'Bayerische Staatsgemäldesammlungen, Munich'
    if 'Munich' in museum and 'Staatsgemälde' not in museum: museum+=' (Bayerische Staatsgemäldesammlungen)'
    n0+=1; vid=f'VAULT-{n0}'
    rec_={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'region':reg,'medium':'','mediumBlank':True,
      'subjectShort':subj,'emotionShort':mood,'sourceUrl':o['url'],'museum':museum,'note':'','noteSource':o['url'],'noteRev':4,'iconicScore':score,
      'searchTags':(gloss+' '+artist.lower()+' '+t.lower()+' pinakothek munich').replace('maker unknown ','')[:400],'isSeed':True,'audit':'verified','grow':'pinakothek',
      'rights':'Bayerische Staatsgemäldesammlungen: CC BY-SA 4.0 (the holder\'s licence on the work\'s page). Free to use with credit.','photoCredit':'© Bayerische Staatsgemäldesammlungen (CC BY-SA 4.0)',
      'rightsTier':'free','labelOnly':True,'seeText':see,'imageUrl':url,'highResUrl':o['dl'],'ar':round(W/H,3),'macroMedium':'Painting'}
    if o['dims']: rec_['dimensions']=o['dims'].replace(' x ',' × ').replace(',','.')
    note=(f"Pinakothek round II, 30 Nov 2026 (from the first round's leftover pool). Title, maker, date, technique and size from the Bayerische Staatsgemäldesammlungen's own online collection (work page {o['url']}; inventory {o['inv']}); the page marks the image CC BY-SA 4.0, and the holder asks for the credit \"© Bayerische Staatsgemäldesammlungen\" with a link to the source. "
          f"The record is in German, so the title is the holder's and no medium is shown (the record gives: {o['mat']}). ")
    if dl!=dl0: note+=f"Holder's date line: {dl0.strip()}. "
    if raw!=artist: note+=f"Maker as the record gives it: {raw}{(' '+att) if att else ''}. "
    if o['died'] and int(o['died'])>1930: note+=f"{artist} died in {o['died']}; the work is dated {dl} and the free tier rests on the holder's licence and the date. Take down at once if a rights holder asks. "
    if o['acq']: note+=f"Acquisition as the record gives it: {o['acq'][:200]}. "
    if '\n' in o['t']: note+=f"The record's full title adds: {o['t'].split(chr(10),1)[1][:150]}. "
    rec_['auditNote']=note+"Image: the holder's download file, hosted here at 1,600 px; the full file is the highResUrl."
    d.append(rec_); added.append((vid,t[:36],artist[:26],dl,reg)); desc.append({'id':vid,'d':see})
    if APPLY:
        im.save(f'/home/claude/artchive/images/pinakothek/{i}.jpg',quality=85)
        v=im.copy(); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); print(sorted(set(x[2] for x in added)))
import collections; print(collections.Counter(x[4] for x in added))
for x in added:
    if x[2] in ('Maker unknown',) or 'ttributed' in x[2] or 'workshop' in x[2] or '(' in x[2]: print(' ',x)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/pk2.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
