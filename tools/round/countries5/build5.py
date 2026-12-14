# Thin-countries round five (14 Dec 2026): paintings from the Middle East, the Caucasus and South Africa. Wikidata and Commons.
# Inputs beside this file: cand2.json, wd.json, sizes.json, raw/, ann.txt, th/ (500 px Commons thumbnails)
import json,re,sys,os,hashlib,urllib.parse,shutil
from chk import C,W,S,date as date0
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
A={int(l.split('|')[0]):l.rstrip('\n').split('|') for l in open('ann.txt',encoding='utf8') if l.strip()}
TRIM={}
CX={}
DROP={23:"dated only to the 1930s and the maker died in 1952, so it may still be in copyright in the United States",64:'file too small for an upright picture (567 x 1000); wait for a bigger one',69:'file too small (1000 x 556); wait for a bigger one'}
# label, year, where the date comes from
DATEFIX={55:('early 18th century',1715,"Wikidata gives the 1700s at century precision and the Commons file page says early 18th century; Levni died in 1732"),
 60:('by 1910',1905,"Wikidata says 1876, while the Sakıp Sabancı Museum's record on the Commons file page says 1910, the year the maker died; shown as by 1910, and the timeline year is a rough placing"),
 61:('by 1910',1905,"the only date on record is 1910, the year the maker died, which the same museum record gives for several of his works; shown as by 1910, and the timeline year is a rough placing"),
 62:('by 1910',1905,"the only date on record is 1910, the year the maker died, which the same museum record gives for several of his works; shown as by 1910, and the timeline year is a rough placing")}
FX={}
SUBJ={'MG':'Mirrors & Gardens','GD':'Gods & Cosmos','DB':'Demons & Beasts','SS':'Sea & Storms','SD':'Skulls & Death','RW':'Rebellion & War','BD':'Blades & Duels'}
TAGFIX={}; SEEFIX={}
T={14:('Portrait of Nasir al-Din Shah Qajar',None),17:('Jalal al-Din Mirza, Son of Fath-Ali Shah Qajar',None),21:('Portrait of Mohamed Darouich al Allousi',None),0:("Women's Wedding (Qadın toyu)",None),5:('The Fortune Teller',None),8:('Self-Portrait',None),15:('Portrait of Ardashir Mirza, Governor of Tehran',"Portrait d'Ardashir Mirza, gouverneur de Téhéran"),20:('Portrait of Muhammad Shah Qajar',None),
 40:('Royal Visit, 1925',None),42:('City Hall, Cape Town, 1917',None),54:('Enthronement Ceremony of Selim III',None),55:('Posthumous Portrait of Sultan Mustafa II',None),57:('Reciting the Quran (Kur’an Tilaveti)',None),
 58:('Persian Carpet Dealer on the Street',None),59:("Girl Reciting the Qur'an",None),61:('Portrait of Naile Hanım (Naile Hanım Portresi)',None),62:('Public Scribe (Arzuhalci)',None)}
ART={}
HM={'National Art Museum of Azerbaijan':'National Art Museum of Azerbaijan, Baku','Mathaf':'Mathaf: Arab Museum of Modern Art, Doha','Golestan Palace':'Golestan Palace, Tehran','Malek National Library and Museum':'Malek National Library and Museum, Tehran',
 'Department of Islamic Arts of the Louvre':'Musée du Louvre, Paris','Arthur M. Sackler Gallery':'Arthur M. Sackler Gallery, Smithsonian, Washington','South African National Gallery':'Iziko South African National Gallery, Cape Town',
 'Topkapı Palace Museum':'Topkapı Palace Museum, Istanbul','Sakıp Sabancı Museum':'Sakıp Sabancı Museum, Istanbul','Alte Nationalgalerie':'Alte Nationalgalerie, Berlin','Islamic Arts Museum Malaysia':'Islamic Arts Museum Malaysia, Kuala Lumpur'}
HX={60:'Sakıp Sabancı Museum, Istanbul',20:'Musée du Louvre, Paris',54:'Topkapı Palace Museum, Istanbul'}
SAME=set('Mostazafan Foundation|Najd Collection'.split('|'))
MX={1:'Watercolour',24:'Oil on glass',40:'Oil on canvas',42:'Oil on canvas',57:'Oil on canvas',60:'Oil on canvas',61:'Oil on canvas',62:'Oil on canvas'}
PAPER={0,1,14,15,55}
def date(k):
    i=int(k[1:])
    if i in DATEFIX: return DATEFIX[i][0],DATEFIX[i][1],'fix'
    return date0(k)
def MRF(reg): return 'Africa, Oceania & Indigenous Americas' if reg in('Egypt','South Africa') else 'Near East & South Asia'
SMALLW={'a','an','the','of','in','on','at','to','and','from','with','by','for','near','de','du','la','le','à','as'}
def tcase(t):
    w=t.split(' ')
    return ' '.join(x if (i and x.lower() in SMALLW) or not x[:1].islower() else x[:1].upper()+x[1:] for i,x in enumerate(w))
def med(i,w):
    if i in MX: return MX[i]
    m=set(w.get('matLabel') or [])
    sup=next((v for k,v in (('canvas','canvas'),('panel','panel'),('copper','copper'),('wood','wood'),('cardboard','cardboard'),('paperboard','cardboard'),('plywood','plywood'),('paper','paper')) if k in m),None)
    for k,v in (('oil paint','Oil'),('watercolor paint','Watercolour'),('pastel','Pastel'),('tempera','Tempera'),('gouache paint','Gouache')):
        if k in m and sup: return f'{v} on {sup}'
    return ''
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]; man=[]; held=[]; trimmed=[]
for i in sorted(A):
    k='e%03d'%i; c=C[k]; w=W[c['q']]; an=A[i]; reg=CX.get(i,c['c'])
    if int(an[3])<TRIM.get(reg,0): trimmed.append((i,c['artist'],c['title'],reg)); continue
    fn=c['img']; sz=S[fn.replace('_',' ')]; fxtag=None
    if i in FX: fn,sz,fxtag=FX[i]; fn=fn.replace(' ','_')
    W0,H0=[int(x) for x in sz.split('x')]
    if i in DROP: held.append((i,c['artist'],c['title'],DROP[i])); continue
    if max(W0,H0)<700: held.append((i,c['artist'],c['title'],f'file too small ({sz})')); continue
    subj,mood,score,see,tags=SUBJ[an[1]],an[2],int(an[3]),an[4].strip(),an[5].strip()
    if i in TAGFIX: assert TAGFIX[i][0] in tags,(i,tags); tags=tags.replace(*TAGFIX[i])
    if i in SEEFIX: assert SEEFIX[i][0] in see,(i,see); see=see.replace(*SEEFIX[i])
    a0='; '.join(w.get('crLabel') or [c['artist']]); artist=ART.get(a0,a0); assert not re.match(r'Q\d+$',artist),(i,artist)
    t0=c['title'].strip(); t,orig=T.get(i,(tcase(t0),None)); t=t if i in T else t.rstrip('.')
    dt=date(k); assert dt,i; dl,y0,dsrc=dt
    if y0>1930: held.append((i,c['artist'],c['title'],'dated after 1930')); continue
    if key(t,artist) in have: t=f'{t}, {y0}'
    assert key(t,artist) not in have,(i,t,artist); have.add(key(t,artist))
    mr=MRF(reg)
    hs=[x for x in (w.get('collLabel') or []) if not x.startswith('http') and not re.match(r'Q\d+$',x)]
    h0=hs[0] if hs else ''
    if h0=='National Gallery' and any(x.startswith('Tate') for x in hs): h0='Tate'
    mus=HX[i] if i in HX else HM[h0] if h0 in HM else h0 if h0 in SAME else ''
    if h0 and h0 not in HM and h0 not in SAME and i not in HX: print('NOHOLDERMAP',i,hs)
    if h0=='National Gallery': print('NG',i,artist,t,hs)
    md=med(i,w)
    enc=urllib.parse.quote(fn); hx=hashlib.md5(fn.encode()).hexdigest()
    pre='lossy-page1-' if fn.lower().endswith(('.tif','.tiff')) else ''; suf='.jpg' if pre else ''
    big=f'https://upload.wikimedia.org/wikipedia/commons/{hx[0]}/{hx[:2]}/{enc}'
    img=f'https://upload.wikimedia.org/wikipedia/commons/thumb/{hx[0]}/{hx[:2]}/{enc}/{pre}960px-{enc}{suf}' if (W0>960 or pre) else big
    n+=1; vid=f'VAULT-{n}'; page='https://commons.wikimedia.org/wiki/File:'+enc
    st=(tags+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' '+mus.lower()+' '+reg.lower())[:400]
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':md,'subjectShort':subj,'emotionShort':mood,'macroRegion':mr,
      'macroMedium':'Scroll & Paper' if i in PAPER else 'Painting','sourceUrl':page,'museum':mus,'note':'','noteSource':page,'noteRev':4,'iconicScore':score,'searchTags':st,'isSeed':True,'audit':'verified','grow':'countries5',
      'rights':'Public domain. Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,'ar':round(W0/H0,3),'imageUrl':img,'highResUrl':big}
    if orig: rec['titleOriginal']=orig
    if not md: rec['mediumBlank']=True
    pdt=fxtag or ', '.join(x for x in c['tags'] if x.startswith(('pd','licensed-pd','cc0','cc-zero','museu'))) or ', '.join(c['tags'])
    note=f"Thin-countries round five, 14 Dec 2026. Title, maker"+(', medium' if md else '')+(' and holder' if mus else '')+f" from the work's Wikidata record ({c['q']}) and its Wikimedia Commons file ({fn.replace('_',' ')}), which carries a public-domain tag ({pdt})."
    if i in FX: note+=f" Wikidata's own picture ({c['img'].replace('_',' ')}) is small, so a larger Commons file of the same painting is used."
    note+=" Date from the Commons file page." if dsrc=='commons' else f" Date: {DATEFIX[i][2]}." if dsrc=='fix' else " Date from the Wikidata record."
    if t!=t0: note+=f" Wikidata's title: {t0}."+(" The English is Claude's translation." if orig else '')
    if artist!=a0: note+=f" Maker as Wikidata gives it: {a0}."
    if i in CX: note+=f" Filed under {reg}; the candidate list had the maker under {c['c']}."
    if not mus: note+=" No public holder is shown: the record gives a private or unknown collection."
    dy=max(int(x[:4]) for x in w['death']) if w.get('death') else None
    if dy and dy>1925: note+=f" The maker died in {dy}."
    note+=" Size is left off because Wikidata gives it without a dependable unit."
    note+=f" The picture is Commons' 960 px rendering and the full-size link is the original file ({W0:,} × {H0:,} px)." if img!=big else f" The picture is the original Commons file ({W0:,} × {H0:,} px)."
    rec['auditNote']=note+" Image looked at on a contact sheet of Commons thumbnails."
    d.append(rec); added.append((vid,i,t[:50],artist[:24],dl,md[:18],reg[:9],mus[:30])); desc.append({'id':vid,'d':see}); man.append({'id':vid,'idx':i,'key':k,'q':c['q'],'file':fn,'artist':artist,'title':t,'country':reg})
    if APPLY: shutil.copy(f'alt/{i}.jpg' if i in FX else f'th/{k}.jpg',f'/home/claude/vis/img/{vid}.jpg')
import collections
print(len(added),'held',len(held),'trimmed',len(trimmed),collections.Counter(x[6] for x in added).most_common())
if '-v' in sys.argv: [print(' ',*x,sep=' | ') for x in added]
json.dump(held,open('held.json','w'),ensure_ascii=False,indent=0); json.dump(trimmed,open('trimmed.json','w'),ensure_ascii=False,indent=0)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    open('/home/claude/vis/desc/countries5p.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc))
    json.dump(man,open('manifest.json','w'),ensure_ascii=False); print('APPLIED')
