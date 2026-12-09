# CHNDM round five, 9 Dec 2026. Cooper Hewitt CC0 records with curator descriptions, from a fresh pull. Reads /home/claude/r187.
import json,re,sys
from PIL import Image
RD='/home/claude/r187'; exec(open(RD+'/ann5.py').read())
APPLY='--apply' in sys.argv
DROP=set(json.load(open(f'{RD}/drop5.json'))) if __import__('os').path.exists(f'{RD}/drop4.json') else set()
F=[k for k in json.load(open(f'{RD}/keep5.json')) if k not in DROP]
C={p['k']:p for p in json.load(open(f'{RD}/rk2.json'))}; RR={int(k):v for k,v in json.load(open(f'{RD}/ch5.json')).items()}
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
SITE={'unknown':'Maker unknown','metaale pot [de] (the metal pot factory)':'De Metaale Pot factory','grieksche a [de] (the greek a factory)':'De Grieksche A factory','petitpierre freres':'Petitpierre Frères','frederic edwin church':'Frederic Edwin Church','winslow homer':'Winslow Homer','suzuki harunobu':'Suzuki Harunobu'}
ROLES=('Artist','Designer','Embroiderer','Attributed to','Style of','Maker','Ceramist','Embroiderer','Manufacturer','Producer')
TITLEFIX={45464:"The Queen's Sitting Room at Buckingham Palace (Salon Particulier de la Reine au Palais de Buckingham)"}
AO={18076:'Studio of John La Farge',52078:'Circle of Jean-Jacques Lequeu',31714:'Joseph Nash',33682:'Joseph Nash'}
NODIED={18016}
E_='Europe'
RO={38981:('Iran','Near East & South Asia'),7898:('England (Hertfordshire)',E_),31714:('England (Oxford)',E_),53312:('France (Normandy)',E_),36340:('Transylvania',E_),135:('Russia',E_),45464:('England (London)',E_),14765:('Northern Europe',E_),23306:('Russia',E_),20614:('England (London)',E_),33682:('England (Cheshire)',E_),9890:('Ecuador','Americas'),9664:('England (Hertfordshire)',E_)}
PLO={3700:'England or USA'}
REG={'England or USA':'England or United States','Ottoman Empire (present day Jordan)':'Petra, Jordan','USA':'United States','England and Germany':'England','probably England':'England','Ireland and USA':'Ireland','Germany, Austria, or Switzerland':'Alps','USA or Europe':'United States'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def year(t):
    ys=[int(y) for y in re.findall(r'(?<!\d)(1[0-9]{3})(?!\d)',t)]
    if not ys: return None
    if len(ys)==2 and ys[1]<ys[0]: ys[1]=ys[0]//100*100+ys[1]
    m=re.search(r'(1[0-9]{3})\s*[–-]\s*(\d{2})(?!\d)',t)
    if m: ys=[int(m.group(1)),int(m.group(1)[:2]+m.group(2))]
    return (min(ys)+max(ys))//2
def macro(ty,t,med):
    t2=(t+' '+med).lower()
    if 'lacquer' in t2: return 'Craft & Object'
    if 'Stained Glass' in ty or 'panel' in t.lower() and 'glass' in t2: return 'Craft & Object'
    if 'oil' in t2 and ty & {'Drawing','Painting'}: return 'Painting'
    if ty & {'Wallcoverings','Sidewall','Border','Frieze','Wallpaper','dado','Textile','Gloves','Sampler','Embroidered picture','Window shade'} or 'wallpaper' in t2 or 'silk' in t2 or 'linen' in t2 or 'cotton' in t2 or 'wool' in t2: return 'Diagram, Cyanotype & Textile'
    if ty & {'Poster'}: return 'Poster & Graphic'
    if ty & {'Print'} or 'woodblock' in t2: return 'Print & Woodcut'
    if ty & {'Drawing'} or 'paper' in t2 or 'board' in t2: return 'Painting' if 'oil' in t2 else 'Drawing'
    return 'Craft & Object'
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[];srcs={}
for k in F:
    p=C[k]; r=RR[k]['content']; ft=r['freetext']; dn=r['descriptiveNonRepeating']
    subj,mood,see,tags,score=A[k]
    raw_t=re.sub(r'<.*?>','',dn['title']['content']).strip()
    t=TITLEFIX.get(k) or raw_t; t=t[0].upper()+t[1:]
    names=[(x['label'],x['content']) for x in ft.get('name',[])]
    rawn=' | '.join(f'{l}: {c}' for l,c in names)
    mk=next(((l,c) for l,c in names if l in ROLES),None)
    died=None
    if not mk: artist='Maker unknown'
    else:
        l,c=mk; nm=c.split(',')[0].strip(); nm=SITE.get(nm.lower(),nm)
        artist=(l+' '+nm) if l in ('Attributed to','Style of') else nm
        if l in ('Artist','Designer','Embroiderer','Attributed to','Maker','Ceramist','Embroiderer'):
            yy=re.findall(r'\b(1[0-9]{3})\b',c)
            if len(yy)>=2 and int(yy[-1])>1930: died=yy[-1]
    artist=AO.get(k,artist)
    if k in NODIED: died=None
    acc=p['acc']
    if key(t,artist) in have: t=f"{t}, {acc}"
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    dates=[x['content'] for x in ft.get('date',[])]; dl=dates[0].strip()
    dl=re.sub(r'\s*[–-]\s*','–',re.sub(r'\bca\.\s*','c. ',dl)); dl=dl if dl.startswith('c. ') else dl[0].upper()+dl[1:]
    ym=year(dates[0]); assert ym and ym<=1930,(k,dl)
    places=[x['content'] for x in ft.get('place',[])]
    pl=places[-1] if places else ''
    if k in PLO: pl=PLO[k]
    reg=REG.get(pl) or (re.sub(r'.*,\s*','',pl.replace(', USA','').replace(', Europe','')) if ', USA' not in pl else pl.split(',')[-2].strip()) or 'United States'
    reg=reg.replace('present-day ','')
    cty=pl.lower()
    mac=('Americas' if re.search(r'\busa\b|ecuador|colombia|jamaica|canada|south america|mexico|imagined',cty) else 'Near East & South Asia' if re.search(r'syria|jordan|israel|middle east|india|kashmir',cty) else 'East & Inner Asia' if re.search(r'japan|china',cty) else 'Europe')
    reg,mac=RO.get(k,(reg,mac))
    med=' '.join(x['content'] for x in ft.get('physicalDescription',[]) if x['label']=='Medium').strip(); med=med[0].upper()+med[1:] if med else ''
    dims=[x['content'] for x in ft.get('physicalDescription',[]) if x['label']=='Dimensions']
    ty={x['content'] for x in ft.get('objectType',[])}
    n0+=1; vid=f'VAULT-{n0}'; url=dn.get('record_link') or f'https://collection.cooperhewitt.org/objects/{p["id"]}/'
    img=p['img']
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'Full-Bleed Color','craftSpec':'',
      'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':macro(ty,t,med),
      'imageUrl':img+'&max=1200','highResUrl':img,'sourceUrl':url,'museum':'Cooper Hewitt, Smithsonian Design Museum, New York','note':'','noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"‘’\[\]]','',t).lower()+' cooper hewitt smithsonian design museum')[:400],'isSeed':True,'audit':'verified','grow':'chndm5',
      'rights':'Public domain (Smithsonian Open Access, CC0). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    if dims:
        m=re.search(r'([\d.]+\s*[×x]\s*[\d.]+(?:\s*[×x]\s*[\d.]+)?)\s*cm',dims[0])
        if m: rec['dimensions']=re.sub(r'\s*[×x]\s*',' × ',m.group(1))+' cm'
    if not med: rec['mediumBlank']=True
    note=(f"CHNDM round five, 9 Dec 2026 (run to 20,000). Title, maker, date, medium and size from Cooper Hewitt's own record ({acc}) via the Smithsonian Open Access API; image marked CC0. Holder's title: {raw_t}. Holder's names: {rawn or 'none'}. Holder's date: {' | '.join(dates)}.")
    if mk is None and names: note+=" The holder names no maker (only a client, subject or distributor), so the label says Maker unknown."
    if k in TITLEFIX: note+=" Title tidied from the holder's."
    if died: note+=f" The maker died in {died}; the work is dated 1930 or earlier and the free tier rests on the Smithsonian's CC0 release and the date: take down at once if a rights holder asks."
    if re.search(r'–|possibly|probably',dl): note+=f" The year used for the timeline ({ym}) is a rough placing within that date."
    rec['auditNote']=note+" Image looked at on a contact sheet and again larger; CLIP check against the whole site."
    im=Image.open(f'{RD}/m10/{k}.jpg').convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,t[:40],artist[:28],dl,ym,reg,mac,rec['macroMedium'])); desc.append({'id':vid,'d':see})
    srcs[vid]='\n'.join(f"{x['label']}: {x['content']}" for x in ft.get('notes',[]) if x['label'] in ('Description','Label','Provenance','Inscription','Marks','Markings','Exhibition Label','Gallery Label','Credit Line'))+'\n'+'\n'.join(f"{l}: {c}" for l,c in names)+'\n'+'\n'.join(f"{x['label']}: {x['content']}" for x in ft.get('physicalDescription',[]))+'\nDate: '+' | '.join(dates)+'\n'+'\n'.join(x['content'] for x in ft.get('creditLine',[]))
    if APPLY:
        v2=im.copy(); v2.thumbnail((500,500)); v2.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/chndm5.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc))
    json.dump(srcs,open(f'{RD}/srcs5.json','w'),ensure_ascii=False); print('APPLIED')
