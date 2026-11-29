import json,re,sys,os,subprocess
sys.path.insert(0,'/home/claude/r66'); from ann import *
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
D=json.load(open('det.json')); ALT={int(k):v for k,v in json.load(open('alt.json')).items()}
for k in (40208,57243,58551,58411): A.pop(k,None)
B={50284:[0.05,0.05,0.955,0.94],69983:[0.17,0.105,0.855,0.945],71598:[0.105,0.05,0.9,0.97],71604:[0.115,0.135,0.915,0.885],71646:[0.125,0.085,0.885,0.95],
 78746:[0.105,0.02,0.915,0.972],79481:[0.105,0.16,0.9,0.85],77671:[0.05,0.13,0.95,0.84],95442:[0.012,0.03,0.988,0.965],70010:[0.0,0.045,1.0,0.955],16354:[0.01,0.03,0.99,0.97],
 50288:[0.02,0.055,0.985,0.945],50293:[0.005,0.03,0.995,0.975],50296:[0.02,0.055,0.975,0.945],42064:[0.03,0.04,0.97,0.945],54888:[0.09,0.105,0.91,0.885],41967:[0.06,0.07,0.97,0.95],
 80018:[0.02,0.03,0.98,0.96],81921:[0.05,0.04,0.955,0.955],80485:[0.015,0.02,0.985,0.975],79200:[0.015,0.02,0.985,0.98],59959:[0.012,0.02,0.985,0.975],46738:[0.085,0.035,0.972,0.94],78745:[0.0,0.0,1.0,0.9]}
if os.path.exists('boxes.json'): B.update({int(k):v for k,v in json.load(open('boxes.json')).items()})
MAP={'Abbott H. Thayer':'Abbott Handerson Thayer','Andrea I Appiani':'Andrea Appiani','Arthur W. Dow':'Arthur Wesley Dow','Charles M. Russell':'Charles Marion Russell','Edouard Vuillard':'Édouard Vuillard',
 'Frederic E. Church':'Frederic Edwin Church','George B. Luks':'George Luks','Georges P. Seurat':'Georges Seurat','Henri E. Cross':'Henri-Edmond Cross','Henry G. Dearth':'Henry Golden Dearth','Henry Moret':'Henri Moret',
 'Jacob C. van Oostsanen':'Jacob Cornelisz van Oostsanen','Jan M. Molenaer':'Jan Miense Molenaer','Jean-Antoine Watteau':'Antoine Watteau','John F. Lewis':'John Frederick Lewis','John H. Twachtman':'John Henry Twachtman',
 'John S. Sargent':'John Singer Sargent','Joseph Mallord William Turner':'J. M. W. Turner','Julia M. Cameron':'Julia Margaret Cameron','Julian A. Weir':'Julian Alden Weir','Lucas Cranach, the elder':'Lucas Cranach the Elder',
 'Maurice B. Prendergast':'Maurice Prendergast',"Neroccio di Bartolomeo de' Landi":"Neroccio de' Landi",'Pierre A. Renoir':'Auguste Renoir','Robert W. Vonnoh':'Robert William Vonnoh','William M. Paxton':'William McGregor Paxton',
 'Paul Cezanne':'Paul Cézanne','Hans Baldung':'Hans Baldung Grien','Jan v. Bijlert':'Jan van Bijlert','Unknown':'Maker unknown'}
CTRY={'United States':('United States','Americas'),'France':('France','Europe'),'England':('England','Europe'),'Scotland':('Scotland','Europe'),'Italy':('Italy','Europe'),'Germany':('Germany','Europe'),'Netherlands':('Netherlands','Europe'),'The Netherlands':('Netherlands','Europe'),'Holland':('Netherlands','Europe'),
 'Belgium':('Belgium','Europe'),'Flanders':('Flanders','Europe'),'Spain':('Spain','Europe'),'Russia':('Russia','Europe'),'China':('China','East & Inner Asia'),'Japan':('Japan','East & Inner Asia'),'India':('India','Near East & South Asia'),
 'Egypt':('Egypt','Africa, Oceania & Indigenous Americas'),'Mexico':('Mexico','Americas'),'Iran':('Iran','Near East & South Asia'),'Tajikistan':('Tajikistan','East & Inner Asia'),'Uzbekistan':('Uzbekistan','East & Inner Asia'),'Turkmenistan':('Turkmenistan','East & Inner Asia'),'Portugal':('Portugal, Spain or Italy','Europe')}
RX={60805:'United States',82037:'France',9535:'Greece (Corfu)',57206:'Greece (Corfu)',78713:'Egypt (Philae)',55985:'Italy (Venice)',76701:'Italy (Venice)',41561:'Switzerland',41565:'Switzerland',76703:'France',23731:'Germany',33477:'France',
 41967:'France',81921:'France',79481:'Japan',57210:'France',77659:'Italy',37049:'Germany or the Netherlands',41180:'Germany or Austria'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
def clean(n): return re.sub(r'\s+',' ',re.sub(r'[^\x00-ɏ]','',n)).strip()
have={key(w['title'],w['artist']) for w in d}
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]
os.makedirs('/home/claude/vis/img',exist_ok=True)
for k,(subj,mood,see,tags,score) in A.items():
    m=D[str(k)]; assert m['rights']==['Public Domain'] and m['can_download'],k
    cr=m['creators']; assert not any(c.get('attribution') for c in cr),k
    arts=[c for c in cr if (c['role'] or 'Artist') in ('Artist','Designer','Librarian')] or cr
    names=[clean(c['party']['full_name']) for c in arts]
    if k==48909: artist='Charles Willson Peale and Charles Peale Polk'
    elif names: artist=MAP.get(names[0],names[0])
    else: artist='Maker unknown'
    dys=[int(x) for c in arts for x in re.findall(r'\d{4}',c['party'].get('death_date') or '')]; dy=max(dys) if dys else 0
    t0=m['title'].strip(); t=t0
    fm=re.match(r'^\((\d of 8 pages)\) (8 leaf album of flowers)(.*)$',t0)
    if fm: t=f'{fm.group(2)[0].upper()+fm.group(2)[1:]}: {fm.group(1)}{fm.group(3)}'
    t=t.strip('"') if k==58551 else t
    if t[0].islower(): t=t[0].upper()+t[1:]
    dl0=m['date_created'].strip(); dl=re.sub(r'^about\s*','c. ',dl0); dl=re.sub(r'(\d)\s*-\s*(\d)',r'\1–\2',dl); dl=dl.replace("'s",'s').replace('about','c. ').replace('c.  ','c. ')
    e,l=m['date_created_earliest'],m['date_created_latest']; yy=[int(x) for x in re.findall(r'\b(1[0-9]{3})\b',dl)]
    y0=yy[0] if yy else ((e+l)//2 if e and l else (e or l)); assert y0 and max(yy+[l or 0])<=1930,(k,dl,e,l)
    if e and yy and yy[0]<e: y0=e
    if key(t,artist) in have and re.fullmatch(r'\d{4}',dl): t=f'{t}, {dl}'
    if key(t,artist) in have: t=f"{t}, {m['accession_number']}"
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    med=(m['medium_support'] or '').strip(); dim=(m['converted_dimensions'] or '').split('\n')[0].strip()
    cs=[x.get('country') for x in m['creation_locations'] if x.get('country')]
    if k in RX: reg=RX[k]
    else: assert cs and cs[0] in CTRY,(k,cs); reg=CTRY[cs[0]][0]
    base=re.split(r' \(| or ',reg)[0]; mr={'Greece':'Europe','Switzerland':'Europe','Egypt':'Africa, Oceania & Indigenous Americas'}.get(base) or (CTRY.get(base) or CTRY.get(cs[0] if cs else '') or (None,'Europe'))[1]
    dep=m['department']['name']; ot=' '.join(m['object_types'] or []).lower(); ml=med.lower()
    if dep.startswith('Textile'): mm='Diagram, Cyanotype & Textile'
    elif dep=='Decorative Arts' or k in (23199,25660,33484): mm='Sculpture & Metalwork'
    elif k in (71965,56896): mm='Photograph & Film'
    elif re.search(r'lithograph|woodblock|engraving|linocut|\betching',ml) and 'watercolor on' not in ml: mm='Print & Woodcut'
    elif dep.startswith('Prints') or k in (39026,50386,50387,50391): mm='Scroll & Paper'
    else: mm='Painting'
    i=ALT.get(k,0); im=m['images'][i]; svc=im['iiif_url']; W_,H_=im['width'],im['height']; box=B.get(k)
    if box:
        x0,y0b,x1,y1=box; regn=f'pct:{x0*100:.2f},{y0b*100:.2f},{(x1-x0)*100:.2f},{(y1-y0b)*100:.2f}'; rw=(x1-x0)*W_; ar=round(rw/((y1-y0b)*H_),3)
    else: regn='full'; rw=W_; ar=round(W_/H_,3)
    size='1200,' if rw>=1200 else 'max'
    img=f'{svc}/{regn}/{size}/0/default.jpg'; big=f'{svc}/{regn}/max/0/default.jpg'
    n+=1; vid=f'VAULT-{n}'; url=f'https://collections.discovernewfields.org/art/artwork/{k}'
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mr,'macroMedium':mm,
      'sourceUrl':url,'museum':'Indianapolis Museum of Art at Newfields','note':'','noteSource':url,'noteRev':4,'iconicScore':score,'searchTags':(tags+' '+artist.lower()+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' indianapolis museum of art newfields')[:400],'isSeed':True,'audit':'verified','grow':'ima',
      'rights':'Public domain (Indianapolis Museum of Art at Newfields, Open Access). Free to use.','photoCredit':'Courtesy of the Indianapolis Museum of Art at Newfields','rightsTier':'free','labelOnly':True,'seeText':see,'ar':ar,'imageUrl':img,'highResUrl':big}
    if dim: rec['dimensions']=dim
    if not med: rec['mediumBlank']=True
    if box: rec['crop']=box; rec['rawImageUrl']=f"{svc}/full/{'1200,' if W_>=1200 else 'max'}/0/default.jpg"; rec['rawHighResUrl']=f'{svc}/full/max/0/default.jpg'
    acc=m['accession_number']
    note=f"Newfields round, 29 Nov 2026. Title, maker, date, medium and size from the museum's record ({acc}), which marks the work Public Domain and offers the image for download under its Open Access program; the museum's Licensing Resources page says there are no restrictions or conditions on the use of those files and gives the credit line shown."
    full=[f"{clean(c['party']['full_name'])} ({(c['role'] or 'maker').lower()})" for c in cr]
    if len(cr)>1 or (names and artist!=names[0]): note+=f" Makers as the museum gives them: {'; '.join(full)}."
    if not cr and m['cultures']:
        cu=[x.get('culture') or x.get('nationality') for x in m['cultures']]; note+=f" The museum names no maker; it gives the culture as {', '.join(c for c in cu if c)}."
    if t!=t0: note+=f" Holder's title as given: {t0}."
    if dl!=dl0: note+=f" Holder's date line: {dl0}."
    if not yy: note+=f" The museum gives no single year; the year used for the timeline ({y0}) is a rough placing within its range ({e}–{l})."
    if len(cs)>1 and k not in RX: note+=f" The museum lists more than one possible place of making: {', '.join(cs)}."
    if i: note+=" The image is the larger of the museum's files of the same view."
    if box: note+=" Cropped to the work by a IIIF region: the mount, frame or margin in the museum's photograph is trimmed off; the uncropped addresses are kept."
    if dy>1930: note+=f" The maker died in {dy}; the free tier rests on the museum's Public Domain mark and the work's date. Take down at once if a rights holder asks."
    rec['auditNote']=note+" Image looked at on a contact sheet."
    d.append(rec); added.append((vid,k,t[:42],artist[:24],dl,y0,mm[:6],reg[:14],mr[:6],dy if dy>1930 else '',size)); desc.append({'id':vid,'d':see})
    if APPLY:
        p=f'/home/claude/vis/img/{vid}.jpg'
        subprocess.run(['curl','-s','-m','90','-o',p,f"{svc}/{regn}/{'%5E!500,500' if False else '!500,500'}/0/default.jpg"])
        assert os.path.getsize(p)>3000,(k,p)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    open('/home/claude/vis/desc/ima.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
