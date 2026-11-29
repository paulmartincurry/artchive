import json,re,sys,os,urllib.parse,html
from PIL import Image
os.chdir('/home/claude/r70'); exec(open('ann.py').read())
APPLY='--apply' in sys.argv
DROP={1,15,54,55,92,95,121,177,180,191,228,255,259,264,266}
for i_ in DROP: A.pop(i_,None)
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
K=json.load(open('keep1.json')); PO={x['id']:x for x in json.load(open('pool.json'))}; M=json.load(open('meta.json'))
GAL={'SNG':('Slovak National Gallery, Bratislava','Slovenská národná galéria'),'VSG':('East Slovak Gallery, Košice','Východoslovenská galéria'),'GNZ':('Ernest Zmeták Art Gallery, Nové Zámky','Galéria umenia Ernesta Zmetáka'),
 'OGD':('Orava Gallery, Dolný Kubín','Oravská galéria'),'GUS':('Spiš Artists’ Gallery, Spišská Nová Ves','Galéria umelcov Spiša'),'GPB':('Peter Michal Bohúň Gallery, Liptovský Mikuláš','Liptovská galéria Petra Michala Bohúňa')}
HU={'Vilmos Aba-Novák','Karol Marko ml.','János Vaszary','Károly Gyurkovics','Károly Kernstok','Gyula Benczúr','Ladislav Pataky','Béla Iványi-Grünwald','Árpád Feszty','Alexander Brodszky'}
CZ={'Jindřich Tomec','Joža Úprka','Antoš Frolka','Alois Kalvoda','Antonín Procházka','Jan Preisler','Emil Pacovský','Rudolf Kremlička','Bohumil Hanák','Bohuslav Kozák'}
FOR={'Julius von Blaas':'Austria','August von Pettenkofen':'Austria','Sigmund Ferdinand von Perger':'Austria','Giovanni Battista Piazzetta':'Italy (Venice)',"Bonifacio de' Pitati":'Italy (Venice)','Giuseppe Vermiglio':'Italy',
 'Cesare Gennari':'Italy (Bologna)','Lorenzo Lippi':'Italy (Florence)','Domenico Fetti':'Italy','Francesco Boneri':'Italy','Albert Bouts':'Flanders','Joachim Beuckelaer':'Flanders','Hans von Aachen':'Germany','Georg Karl Urlaub':'Germany',
 'Henry Raeburn':'Scotland','Wincenty Chrząstkiewicz':'Poland','Taliansky maliar':'Italy','Taliansky maliar zo 17. storočia':'Italy','Nemecký maliar':'Germany','Nemecký maliar z 1. polovice 18. storočia':'Germany',
 'Juhonemecký maliar z 1. polovice 16. storočia':'Germany (south)','Antverpský maliar':'Flanders (Antwerp)','Nizozemský maliar':'Netherlands','Francúzsky - španielsky caravaggista':'France or Spain',
 'Viedenský maliar':'Austria (Vienna)','Stredoeurópsky (viedenský) maliar pastelov':'Austria (Vienna)','Rakúsky maliar z 1. polovice 19. storočia':'Austria','Podunajský maliar z roku 1519':'Danube region',
 'Západoeurópsky maliar okolo roku 1600':'Western Europe','Západoeurópsky maliar z 2. tretiny 19. storočia':'Western Europe','Viedenský alebo bratislavský maliar z 1. polovice 15. storočia':'Vienna or Bratislava',
 'Taliansky maliar okolo polovice 17. storočia':'Italy','Severotaliansky maliar z 18. storočia':'Italy (north)','Taliansky maliar z 15. - 16. storočia':'Italy'}
KEEPNAME={'Okoličiansky majster','Majster Martin'}
def anon(a): return a not in KEEPNAME and bool(re.search(r'maliar|autor|miniaturista|caravaggista|ikonopisec',a))
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
def fmt_date(dating,e,l):
    seg=dating.split(',')[-1].strip()
    if not re.search(r'\d{3,4}',seg) or re.search(r'storoč',seg):
        return (f'{e}' if e==l else f'{e}–{l}')
    seg=seg.replace('/', '–').replace(' - ','–').replace('-','–')
    m=re.fullmatch(r'(\d{4}(?:–\d{4})?) okolo',seg)
    if m: return 'c. '+m.group(1)
    m=re.fullmatch(r'okolo (\d{4}(?:–\d{4})?)',seg)
    if m: return 'c. '+m.group(1)
    m=re.fullmatch(r'pred (\d{4})',seg)
    if m: return 'before '+m.group(1)
    m=re.fullmatch(r'(\d{4}) po',seg)
    if m: return 'after '+m.group(1)
    m=re.fullmatch(r'(\d{4})–(\d{4})',seg)
    if m and m.group(1)==m.group(2): return m.group(1)
    if m and int(m.group(1))>int(m.group(2)): return f'{e}–{l}' if e!=l else f'{e}'
    if re.fullmatch(r'\d{4}(–\d{4})?',seg): return seg
    return None
def meas(x):
    if not x: return ''
    h=re.search(r'výška ([\d.]+) cm',x); w=re.search(r'šírka ([\d.]+) cm',x)
    if not(h and w): return ''
    f=lambda v: (v[:-2] if v.endswith('.0') else v)
    return f'{f(h.group(1))} × {f(w.group(1))} cm'
SK=re.compile(r'[áäčďéíĺľňóôŕšťúýž]')
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]
for i in sorted(A):
    id=K[i]; p=PO[id]; m=M[id]; subj,mood,see,tags,score=A[i]
    a0_=p['authors_formatted'][0]
    names=[x['name_formatted'] for x in p['authors']]
    if all(anon(x) for x in names): artist='Maker unknown'
    else: artist=' and '.join(x for x in names if not anon(x))
    pt=m['pagetitle'].split('|')[0].strip()
    t0=p['title']
    t=pt.split(' – ',1)[1].strip() if ' – ' in pt and not pt.startswith('ERROR') else t0
    dl=fmt_date(p['dating'],*sorted([p['date_earliest'],p['date_latest']]))
    assert dl,(i,id,p['dating'])
    e,l=sorted([p['date_earliest'],p['date_latest']]); y0=(e+l)//2
    assert l<=1930,(id,l)
    mat,tec=m['material'],m['technique']
    if mat and tec and not SK.search(mat+tec): med=f'{tec[0].upper()+tec[1:]} on {mat}'
    else: med=''
    dim=meas(m['meas'] or (p['measurement'][0] if p['measurement'] else ''))
    gk=id.split(':')[1].split('.')[0]; museum,museum_sk=GAL[gk]
    if a0_ in FOR or (artist in FOR): reg=FOR.get(a0_) or FOR[artist]
    elif artist in HU or a0_ in HU: reg='Hungary'
    elif artist in CZ or a0_ in CZ: reg='Czech lands'
    elif artist=='Maker unknown' and re.search(r'Stredoeur',a0_): reg='Central Europe'
    else: reg='Slovakia'
    if key(t,artist) in have and re.fullmatch(r'\d{4}',dl): t=f'{t}, {dl}'
    if key(t,artist) in have: t=f'{t}, {p["identifier"]}'
    assert key(t,artist) not in have,(id,t); have.add(key(t,artist))
    path=p['images'][0]; q=urllib.parse.quote(path,safe='')
    img=f'https://img.webumenia.sk/preview/?path={q}&size=800'; th=f'https://img.webumenia.sk/preview/?path={q}&size=400'
    src=f'https://www.webumenia.sk/dielo/{id}'
    v=Image.open(f'th/{id.replace(":","_")}.jpg'); ar=round(v.size[0]/v.size[1],3)
    n+=1; vid=f'VAULT-{n}'
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,
      'macroRegion':'Europe','macroMedium':'Painting','sourceUrl':src,'museum':museum,'note':'','noteSource':src,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' '+museum.lower()+' web umenia').replace('maker unknown ','')[:400],'isSeed':True,'audit':'verified','grow':'webumenia',
      'rights':f'Public domain ({museum.split(",")[0]}, via Web umenia). Free to use with credit.','photoCredit':f'{museum.split(",")[0]}, webumenia.sk','rightsTier':'free','labelOnly':True,'seeText':see,'ar':ar,
      'imageUrl':img,'thumbUrl':th,'highResUrl':src+'/stiahnut'}
    if dim: rec['dimensions']=dim
    if not med: rec['mediumBlank']=True
    note=(f"Slovak round, 29 Nov 2026. Title, maker, date, medium and size from the holder's record on Web umenia, the shared catalogue of Slovak galleries ({p['identifier']}, {museum_sk}); the item page marks the reproduction public domain, and Web umenia's information page says public-domain reproductions may be downloaded for personal and commercial use, credited with artist, title, owner and webumenia.sk, and asks to be told in advance of commercial use (this site is not commercial).")
    if t!=t0: note+=f" Slovak title: {t0}."
    if artist=='Maker unknown': note+=f" The holder's maker label: {'; '.join(names)}."
    if not med: note+=f" The record gives the medium only in Slovak ({mat or ''}{', '+tec if tec else ''}); no medium is shown."
    if p['dating']!=dl: note+=f" Holder's date line: {p['dating']}."
    if e!=l: note+=f" The year used for the timeline ({y0}) is a rough placing within that date."
    late=[(r[0],r[2]) for r in m['auth'] if r[2] and int(r[2][-4:])>1930]
    for nm,dd in late: note+=f" {nm.split(', ')[1]+' '+nm.split(', ')[0] if ', ' in nm else nm} died in {dd[-4:]}; the work is dated {dl} and the free tier rests on the holder's public-domain mark and the date. Take down at once if a rights holder asks."
    if i==112: note+=" The record names the maker both as an unknown author and as the Master of Okoličné (Okoličiansky majster)."
    rec['auditNote']=note+" Image looked at in the holder's own file."
    d.append(rec); added.append((vid,id,t[:38],artist[:22],dl,reg[:14],med[:22],museum[:12])); desc.append({'id':vid,'d':see})
    if APPLY:
        v=v.convert('RGB'); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/webumenia.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
