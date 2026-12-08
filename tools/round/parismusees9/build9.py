import json,re,sys,os,glob
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
os.chdir('/home/claude/r95'); exec(open('ann9.py').read()); A=A3; CROP=CROP3; N={}
if os.path.exists('notes10.py'): exec(open('notes10.py').read()); N.update(N4); EV=json.load(open('/home/claude/artchive/data/parismusees-notes.json'))
APPLY='--apply' in sys.argv
AC=dict(CROP)
PK=[k for k in A3 if os.path.exists(f'obj/{k}.json')]
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
HAVE_SRC={w['sourceUrl']:w for w in d if str(w.get('grow','')).startswith('parismusees')}
B='https://www.parismuseescollections.paris.fr'
MUS={'Musée Cernuschi, musée des Arts de l’Asie de la Ville de Paris':('Musée Cernuschi – Musée des Arts de l\'Asie de la Ville de Paris','Musée Cernuschi'),'Musée Cognacq-Jay, le goût du XVIIIe':('Musée Cognacq-Jay, Paris','Musée Cognacq-Jay'),'Maison de Victor Hugo - Hauteville House':('Maison de Victor Hugo – Hauteville House, Paris','Maison de Victor Hugo'),
     'Musée Carnavalet, Histoire de Paris':('Musée Carnavalet – Histoire de Paris','Musée Carnavalet – Histoire de Paris'),
     'Petit Palais, musée des Beaux-arts de la Ville de Paris':('Petit Palais – Musée des Beaux-Arts de la Ville de Paris','Petit Palais'),
     'Musée Cernuschi, musée des Arts de l\'Asie de la Ville de Paris':('Musée Cernuschi – Musée des Arts de l\'Asie de la Ville de Paris','Musée Cernuschi'),
     'Palais Galliera, musée de la Mode de la Ville de Paris':('Palais Galliera – Musée de la Mode de la Ville de Paris','Palais Galliera'),
     'Musée de la Vie romantique':('Musée de la Vie romantique, Paris','Musée de la Vie romantique'),
     'Musée Cognacq-Jay, musée du XVIIIe siècle de la Ville de Paris':('Musée Cognacq-Jay, Paris','Musée Cognacq-Jay')}
NAMES={'Rembrandt (Rembrandt Harmensz Van Rijn, dit)':'Rembrandt van Rijn','Il Canaletto':'Canaletto','Van Ruisdael, Jacob Isaacksz':'Jacob van Ruisdael','Tiepolo, Giambattista':'Giovanni Battista Tiepolo','Greuze, Jean-Baptiste':'Jean-Baptiste Greuze','Gérard, François, baron':'François Gérard','Mostaert, Jan':'Jan Mostaert','Maître du retable de saint-Barthélémy':'Master of the Saint Bartholomew Altarpiece','Yoshida , Hiroshi 吉田博':'Yoshida Hiroshi','Wen, Zhengming 文徵明':'Wen Zhengming','Gao, Gu 高濲':'Gao Gu','Arita (centre de production céramique)':'Maker unknown','Cima Da Conegliano, Giovanni-Battista':'Cima da Conegliano','Delorme, Pierre Claude François (dit Pierre Delorme)':'Pierre Delorme','Renan, Ary Ernest':'Ary Renan','Neumont, Maurice Louis Henri':'Maurice Neumont','Scheffer, Ary':'Ary Scheffer','Desirant':'Desirant','Hugo, Victor':'Victor Hugo','Ingres, Jean-Auguste-Dominique':'Jean-Auguste-Dominique Ingres','Delacroix, Eugène':'Eugène Delacroix',
 'Tiepolo, Giambattista':'Giovanni Battista Tiepolo','Daumier, Honoré':'Honoré Daumier','Hobbema, Meindert':'Meindert Hobbema',
 'Steinlen, Théophile Alexandre':'Théophile Alexandre Steinlen','Chéret, Jules':'Jules Chéret','Monticelli, Adolphe':'Adolphe Monticelli',
 'Granet, François Marius':'François Marius Granet','Le Sidaner, Henri':'Henri Le Sidaner','Raffaëlli, Jean-François':'Jean-François Raffaëlli',
 'Cazin, Jean-Charles':'Jean-Charles Cazin','Schnetz, Jean-Victor':'Victor Schnetz','Michel, Georges':'Georges Michel','Robert, Hubert':'Hubert Robert',
 'Gros, Antoine':'Antoine-Jean Gros','Sickert, Walter Richard':'Walter Sickert','Frederic, Léon':'Léon Frédéric','Roll, Alfred Philippe':'Alfred Roll',
 'Aman-Jean, Edmond':'Edmond Aman-Jean','Misti':'Misti (Ferdinand Mifliez)','Avy, Marius':'Marius Avy','Pirou, Eugène':'Eugène Pirou','Imprimerie Emile Lévy (Paris)':'Imprimerie Émile Lévy','Corot, Camille':'Jean-Baptiste-Camille Corot','Van Everdingen, Allart':'Allart van Everdingen','Bega, Cornelis Pietersz.':'Cornelis Bega','Puvis de Chavannes, Pierre-Cécile':'Pierre Puvis de Chavannes','Ménard, Emile René':'Émile-René Ménard','Diaz de la Pena, Narcisse':'Narcisse Díaz de la Peña',"Vien, Joseph-Marie (l'Aîné)":'Joseph-Marie Vien','Imprimerie Charles Lévy (Paris)':'Imprimerie Charles Lévy','Pal, Jean (dit Jean Paléologue)':'Jean de Paléologue (Pal)','Meunier, Georges Henri Jean Isidore (dit Marc Henry Meunier)':'Georges Meunier','Chenavard, Paul Marc Joseph':'Paul Chenavard'}
SCHOOL={'Palekh':('Russia (Palekh)','Palekh school'),'Russie du Nord':('Russia','Northern Russian school'),'Bulgarie':('Bulgaria','Bulgarian school'),'Palais des Tsars':('Russia (Moscow)','Tsars\' Palace school'),'Grèce, École de':('Greece','Greek school'),'Ecole crétoise':('Greece (Crete)','Cretan school'),'Russie centrale':('Russia','Central Russian school'),
 'Novgorod':('Russia (Novgorod)','Novgorod school'),'Pskov':('Russia (Pskov)','Pskov school')}
REG={'185314':'Italy','185315':'Italy','185383':'Netherlands','185318':'England','185384':'Italy','228232':'Netherlands','228228':'Germany','185374':'Netherlands','228235':'Italy','214869':'France','223181':'Italy','223197':'Netherlands','223199':'Netherlands','226843':'Flanders','1022873':'England','1022875':'Belgium'}
MED=[('Peinture à l\'huile','oil'),('Huile','oil'),('Plume (arts graphiques)','pen'),('Encre brune','brown ink'),('Lavis d\'encre','ink wash'),('Lavis','wash'),('Encre','ink'),
 ('Crayon','pencil'),('Fusain','charcoal'),('Pinceau','brush'),('Barbes de plume','feather barbs'),('Gratté','scraping'),('Gouache','gouache'),('Aquarelle','watercolour'),
 ('Lithographie','lithograph'),('Estampe en couleurs','colour print'),('Pochoir','stencil'),('Tempera','tempera'),('Détrempe','tempera'),('Feuille d\'or','gold leaf'),('Or','gold'),
 ('Pastel','pastel'),('Sanguine','red chalk'),('Craie','chalk'),('Vernis','varnish'),('Graphite','graphite'),('Papier vélin','wove paper'),('Papier vergé','laid paper'),('Papier','paper'),
 ('Carton','board'),('Toile (matériau)','canvas'),('Toile (armure)','canvas'),('Textile = étoffe','fabric'),('Frotté','rubbing'),('Toile','canvas'),('Bois (matériau)','wood'),('Bois','wood'),('Panneau','panel'),('Gesso','gesso'),('Plâtre','plaster'),('Cuivre','copper'),('Levkas','gesso')]
SUP={'fabric','wove paper','laid paper','paper','board','canvas','wood','panel','copper'}
def medium(raw,mus):
    m=raw.replace(mus,'').strip(); parts=[x.strip() for x in m.split(',') if x.strip()]; tech=[];sup=[];unk=[]
    for p in parts:
        for fr,en in MED:
            if p==fr or p.lower()==fr.lower(): (sup if en in SUP else tech).append(en); break
        else: unk.append(p)
    ORD=['oil','tempera','gold leaf','gold','pen','brush','feather barbs','ink','brown ink','ink wash','wash','watercolour','gouache','pastel','red chalk','chalk','pencil','graphite','charcoal','stencil','rubbing','scraping','varnish','lithograph','colour print','gesso','plaster']
    tech=sorted(dict.fromkeys(tech),key=lambda t:ORD.index(t) if t in ORD else 99); sup=list(dict.fromkeys(sup))
    if 'ink' in tech and 'brown ink' in tech: tech.remove('ink')
    if not tech and not sup: return '',unk
    t=', '.join(tech); t=re.sub(r', ([^,]*)$',r' and \1',t)
    if tech==['lithograph']: t='Lithograph'
    if tech==['lithograph','colour print'] or tech==['colour print','lithograph']: t='Colour lithograph'
    out=(t[0].upper()+t[1:]) if t else ''
    if sup: out=(out+' on ' if out else '')+sup[-1]; out=out[0].upper()+out[1:]
    return out,unk
MON={'01':'January','02':'February','03':'March','04':'April','05':'May','06':'June','07':'July','08':'August','09':'September','10':'October','11':'November','12':'December'}
QU={'1er':'first','2e':'second','3e':'third','4e':'fourth'}
def date(o):
    x=re.sub(r'\s+',' ',o['field-date-production']).strip(); x=x.replace('—','–').replace(' – ','–')
    m=re.fullmatch(r'(\d\d)–(\d\d)–(\d{4})',x)
    if m: return f"{int(m.group(1))} {MON[m.group(2)]} {m.group(3)}",[int(m.group(3))]
    x=re.sub(r'(\d\d)–(\d\d)–(\d{4})',r'\3',x)
    ys=[int(y) for y in re.findall(r'\d{4}',x)]
    if not ys and x.startswith('Entre'): ys=[int(y) for y in re.findall(r'-?\d{3,4}',x)]
    if ys:
        if re.match(r'^En \d{4}$',x): return str(ys[0]),ys
        if x.startswith('Vers'): return 'c. '+'–'.join(map(str,dict.fromkeys(ys))),ys
        if x.startswith('Entre') and len(set(ys))==1: return str(ys[0]),ys
        if x.startswith('Entre'): return f'{ys[0]}–{ys[-1]}',ys
        if x.startswith('Avant'): return f'Before {ys[0]}',ys
        if x.startswith('Après'): return f'After {ys[0]}',ys
        if x.startswith('Fin') and len(ys)==2: return f'{ys[0]}–{ys[1]}',ys
        if x.startswith('Fin'): return f'Late {ys[0]}',ys
        if x.startswith('Début'): return f'Early {ys[0]}',ys
        return x,ys
    c=o.get('field-oeuvre-siecle','')
    m=re.match(r'(1er|2e|3e|4e) quart du (\d+)e siècle',c)
    if m: n=int(m.group(2)); return f'{QU[m.group(1)]} quarter of the {n}th century'.capitalize(),[ (n-1)*100+ {'1er':12,'2e':37,'3e':62,'4e':87}[m.group(1)] ]
    m=re.match(r'(1ère|2e) moitié du (\d+)e siècle',c)
    if m: n=int(m.group(2)); return f"{'First' if m.group(1)=='1ère' else 'Second'} half of the {n}th century",[(n-1)*100+(25 if m.group(1)=='1ère' else 75)]
    m=re.match(r'(\d+)e siècle',c)
    if m: n=int(m.group(1)); return f'{n}th century',[(n-1)*100+50]
    return '',[]
def maker(o):
    a=o['field-oeuvre-auteurs']; first=a.split(';')[0]
    first=re.sub(r'\s*,\s*(dessinateur-lithographe|céramiste|dessinateur|peintre|auteur|graveur|imprimeur|photographe|lithographe|affichiste)\s*$','',first.strip())
    att=first.startswith('Attribué à ')
    if att: first=first[len('Attribué à '):]
    dy=0; m=re.search(r'\(([^()]*\d{4}[^()]*)\)\s*$',first)
    if m:
        ys=re.findall(r'\d{4}',m.group(1)); dy=int(ys[-1]) if (len(ys)>1 or 'après' in m.group(1)) else 0; first=first[:m.start()].strip()
    for k,(reg,lab) in SCHOOL.items():
        if first.startswith(k): return 'Maker unknown',0,reg,lab
    if first.startswith('Anonyme') or first.startswith('Inconnu') or first.startswith('Arita'): return 'Maker unknown',0,None,'Anonyme'
    first=re.sub(r'\s*\(.*?dit\)','',first).strip() if first.startswith('Misti') else first
    nm=NAMES.get(first)
    if first.startswith('Rembrandt'): nm='Rembrandt van Rijn'
    if re.search(r'[\u3040-\u9fff]',first) and ',' in first and not nm:
        sur,given=first.split(',',1); given=re.sub(r'\s*\(.*$','',re.sub(r'[\u3040-\u9fff]','',given)).strip(); nm=f'{sur.strip()} {given}' if R3.get(PKCUR[0])=='China' else f'{given} {sur.strip()}'
    if not nm:
        if ',' in first: sur,fn=[t.strip() for t in first.split(',',1)]; fn=re.sub(r'\s*\(.*\)','',fn); nm=f'{fn} {sur}'
        else: nm=first
    return ('Attributed to '+nm if att else nm),dy,None,a
def dims(t):
    m=re.search(r'Hauteur : ([\d.]+) cm Largeur : ([\d.]+) cm',t)
    return f'{m.group(1)} × {m.group(2)} cm' if m else ''
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
PKCUR=[None]
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); desc=[]; os.makedirs('/home/claude/artchive/images/parismusees',exist_ok=True); miss=[]
for i in PK:
    if i not in A or not os.path.exists(f'obj/{i}.json') or not os.path.exists(f'raw/{i}.jpg'): miss.append(i); continue
    o=json.load(open(f'obj/{i}.json')); subj,mood,ten,gloss,see,score=A[i]; PKCUR[0]=i
    if B+o['url'] in HAVE_SRC:
        w=HAVE_SRC[B+o['url']]
        if i in N and not (w.get('note') or '').strip():
            nt,ev=N[i]; txt=' '.join(str(v) for v in o.values())
            for e in ev: assert e in txt,(i,e)
            w['note']=nt; w.pop('labelOnly',None); w['noteSource']=w['sourceUrl']; w['noteRev']=4
            w['auditNote']+=" Note written in English from the holder's French (5 Dec 2026); the French sentences are kept as evidence in data/parismusees-notes.json."
            EV.append({'id':w['id'],'node':i,'note':nt,'evidence':ev,'src':w['sourceUrl']}); print('NOTE',w['id'],w['title'][:40])
        continue
    if not o['cc0']: print('NOT CC0',i); continue
    for mk in MUS:
        if o['field-musee'].startswith(mk): o['field-musee']=mk
    o['field-materiaux-technique']=re.split(r'https?://|Indexation',o['field-materiaux-technique'])[0]
    mus,short=MUS[o['field-musee']]
    artist,dy,reg,mraw=maker(o)
    dl,ys=date(o); assert ys,(i,'no date'); y0=(min(ys)+max(ys))//2; assert max(ys)<=1930,(i,dl)
    hold=re.sub(r'\s+',' ',o['title']).strip().strip('"').strip()
    mm_=re.search(r'\s*\(([^()]*(?:\([^()]*\)[^()]*)*)\)$',ten or '')
    if mm_ and re.sub(r'\W','',mm_.group(1).lower().replace('’',"'"))[:12]==re.sub(r'\W','',hold.lower().replace('’',"'"))[:12]: ten=ten[:mm_.start()]
    if o.get('field-denominations','').startswith('Affiche'): t=ten
    elif ten and ten.strip('"').lower()!=hold.lower(): t=f"{ten} ({re.sub(r'\s*\((.*?)\)', r', \1', hold)})"
    else: t=hold
    if key(t,artist) in have: t=f'{t}, {ys[0]}'
    assert key(t,artist) not in have,(i,t); have.add(key(t,artist))
    md,unk=medium(o['field-materiaux-technique'],o['field-musee'])
    if i in MED3: md,unk=MED3[i],[]
    dim=dims(o['field-oeuvre-dimensions'])
    inv=re.sub(r'\s*Voir les informations.*','',o['field-oeuvre-num-inventaire']).strip()
    big=Image.open(f'raw/{i}.jpg').convert('RGB'); W,H=big.size
    if i in AC: b=AC[i]; big=big.crop((int(b[0]*W),int(b[1]*H),int(b[2]*W),int(b[3]*H)))
    hv=big.copy(); hv.thumbnail((1600,1600))
    url=f'https://www.paulmartincurry.com/artchive/images/parismusees/{i}.jpg'; src=B+o['url']
    full=B+'/sites/default/files/'+o['imgs'][0]
    n0+=1; vid=f'VAULT-{n0}'
    den=o.get('field-denominations','')
    mm=M3.get(i) or ('Poster' if den.startswith('Affiche') else 'Painting' if den.startswith('Peinture') or re.search(r'oil|tempera',md,re.I) else 'Drawing')
    region=R3.get(i) or reg or REG.get(i,'France (Paris)' if 'Carnavalet' in mus or den.startswith('Affiche') else 'France')
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':region,'medium':md,
      'subjectShort':subj,'emotionShort':mood,'macroRegion':('East & Inner Asia' if i in R3 else 'Europe'),'macroMedium':mm,'sourceUrl':src,'museum':mus,'note':'','noteSource':src,'noteRev':4,'iconicScore':score,
      'searchTags':(gloss+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' paris musées '+short.lower())[:400],'isSeed':True,'audit':'verified','grow':'parismusees9',
      'rights':'Paris Musées: CC0 (the holder\'s mark on the object page). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see,
      'photoCredit':f'CC0 Paris Musées / {short}','imageUrl':url,'highResUrl':full,'ar':round(hv.width/hv.height,3)}
    if t!=hold and not den.startswith('Affiche'): rec['titleOriginal']=hold
    if dim: rec['dimensions']=dim
    if not md: rec['mediumBlank']=True
    note=(f"Paris Musées round nine, 8 Dec 2026 (the run to 20,000): the Palais Galliera, the city's fashion museum, taken for the first time: dresses, accessories and fashion drawings picked by eye from a fresh crawl of the public collection site. Title, maker, date, technique, size and inventory number ({inv}) from the holder's own object page on parismuseescollections.paris.fr, which marks the image CC0 and asks for the credit “CC0 Paris Musées / {short}”. "
          f"Holder's title: {hold}. Holder's maker line: {mraw}. Holder's date line: {o['field-date-production'] or o.get('field-oeuvre-siecle','')}. ")
    if den.startswith('Affiche'): note+="Poster title is the poster's own text, tidied (line breaks as commas or colons); not translated. "
    elif t!=hold: note+="English title is Claude's translation, the holder's French kept in brackets and in titleOriginal. "
    if md: note+=f"Medium translated from the holder's French ({o['field-materiaux-technique'].replace(o['field-musee'],'').strip()}). "
    if unk: note+=f"Untranslated terms left out of the medium: {', '.join(unk)}. "
    if len(ys)>1 or 'c.' in dl or not re.search(r'\d{4}',o['field-date-production']): note+=f"The year used for the timeline ({y0}) is a rough placing within that date. "
    if dy>1930: note+=f"{artist} died in {dy}; the work is dated {dl} and the free tier rests on the holder's CC0 mark and the date. Take down at once if a rights holder asks. "
    if artist!='Maker unknown' and not dy: note+="The holder's record gives no death date for the maker. "
    if i in FLAG: note+=f"{FLAG[i]}; the work is dated {dl} and the free tier rests on the holder's CC0 mark and the date. Take down at once if a rights holder asks. "
    if M3.get(i)=='Textile' and re.match(r'(Corsage|Jupe|Ceinture)',hold): note+="The holder catalogues the dress in parts; this is the record for one part, and its photograph shows the dress assembled. "
    if i in OV and OV[i].get('artist')=='Madeleine & Madeleine': note+="Maker given as the couture house whose stamp the record transcribes; the draughtsman is not named. "
    if i in AC: note+="Trimmed to the work (scan backdrop or mount removed). "
    note+="The hosted copy is 1,600 px, cut from the holder's full file (the highResUrl)."
    if i in N:
        nt,ev=N[i]; txt=re.sub(r'\s+',' ',' '.join(str(v) for v in o.values()))
        for e in ev: assert re.sub(r'\s+',' ',e) in txt,(i,e)
        rec['note']=nt; rec.pop('labelOnly'); EV.append({'id':vid,'node':i,'note':nt,'evidence':ev,'src':src})
        note+="Note written in English from the holder's French; the French sentences are kept as evidence in data/parismusees-notes.json. "
    rec['auditNote']=note+" Image looked at on a contact sheet."
    if i in OV: rec.update(OV[i]); rec['eraBucket']=era(rec['yearNum'])
    d.append(rec); desc.append({'id':vid,'d':see}); print(vid,i,t[:40],'|',artist[:24],'|',dl,'|',md,'|',dim)
    if APPLY:
        hv.save(f'/home/claude/artchive/images/parismusees/{i}.jpg',quality=86)
        v=hv.copy(); v.thumbnail((500,500)); os.makedirs('/home/claude/vis/img',exist_ok=True); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print('missing',len(miss),miss)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    json.dump(EV,open('/home/claude/artchive/data/parismusees-notes.json','w'),ensure_ascii=False,indent=1)
    os.makedirs('/home/claude/vis/desc',exist_ok=True)
    open('/home/claude/vis/desc/parismusees9.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
