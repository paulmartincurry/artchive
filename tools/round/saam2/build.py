# SAAM round two, 8 Dec 2026. Smithsonian American Art Museum CC0 paintings, sculpture and objects with curator labels. Reads /home/claude/r184.
import json,re,sys,unicodedata
from PIL import Image
RD='/home/claude/r184'; exec(open(RD+'/ann.py').read())
APPLY='--apply' in sys.argv
F=json.load(open(f'{RD}/final.json')); C={p['k']:p for p in json.load(open(f'{RD}/pool2.json'))}
R={r['content']['descriptiveNonRepeating'].get('record_ID'):r for r in json.load(open(f'{RD}/saam.json'))}
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
def fold(x): return re.sub(r'[^a-z]','',unicodedata.normalize('NFKD',x).encode('ascii','ignore').decode().lower())
SITE={}
for w in d:
    if w['itemType']=='art': SITE.setdefault(fold(w['artist']),w['artist'])
U='Europe'; Am='Americas'; S_='Near East & South Asia'; A_='Africa, Oceania & Indigenous Americas'
REG={'1989.56':('Morocco',A_),'1983.95.209':('Morocco',A_),'1968.120.2':('Mexico',Am),'1991.2':('Egypt',A_),'1974.69.6':('Italy',U),'1974.69.10':('France',U),
 '1980.25':('Italy',U),'1929.8.479':('Italy',U),'1983.90.203':('France',U),'1961.5.2':('Italy',U),'1968.120.1':('Italy',U)}
TITLEFIX={}
NAMEFIX={'Urbino Workshop':'Urbino workshop, attributed to Orazio Fontana','Jose Villegas Y Cordero':'José Villegas Cordero','Pierre Cecile Puvis De Chavannes':'Pierre Puvis de Chavannes','Emanuel Gottlieb Leutze':'Emanuel Leutze','John F. Peto':'John Frederick Peto'}
YM={'1991.2':1845,'1986.65.335A-B':1870,'1983.90.203':1835}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def year(t):
    ys=[int(y) for y in re.findall(r'\b1[0-9]{3}\b',t)]
    return (min(ys)+max(ys))//2 if ys else None
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[];srcs={}
for k in F:
    p=C[k]; r=R[p['rid']]['content']; ft=r['freetext']; dn=r['descriptiveNonRepeating']
    subj,mood,see,tags,score=A[k]
    t=TITLEFIX.get(k) or re.sub(r'\s+',' ',dn['title']['content']).strip().replace("''",'“',1).replace("''",'”',1)
    raw=' | '.join(x['content'] for x in ft.get('name',[]))
    nm=raw.split(' | ')[0]; lab=(ft.get('name') or [{}])[0].get('label',''); nm=re.sub(r',\s*(born|active|n\.d\.|Scottish|Spanish|French|American|English|German|Grand).*','',nm).strip()
    if nm.startswith('Unidentified'): artist='Maker unknown'
    else: nm=NAMEFIX.get(nm,nm); artist=SITE.get(fold(nm),nm)
    if lab.lower().startswith('attributed'): artist='Attributed to '+artist
    died=re.findall(r'died[^|]*?(\d{4})',raw.split(' | ')[0])
    if key(t,artist) in have: t=f"{t}, {p['acc'].split()[-1]}"
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    dl=' | '.join(x['content'] for x in ft.get('date',[])).split(' | ')[0]; dl=dl.replace('ca. ','c. ').replace('-','–'); dl=dl[0].upper()+dl[1:] if not dl.startswith('c. ') else dl
    ym=YM.get(k) or year(dl); assert ym and ym<=1930,(k,dl)
    reg,mac=REG.get(k,('United States',Am))
    acc=' '.join(x['content'] for x in ft.get('identifier',[]) if x.get('label')=='Object number')
    med=' '.join(x['content'] for x in ft.get('physicalDescription',[]) if x.get('label')=='Medium').strip(); med=med[0].upper()+med[1:] if med else ''
    dim=' '.join(x['content'] for x in ft.get('physicalDescription',[]) if x.get('label')=='Dimensions')
    types=[x['content'] for x in ft.get('objectType',[])]
    tex=any('Fiber' in x or 'Quilt' in x for x in types) or re.search(r'quilt|rug|textile|banner|sampler',t,re.I)
    MAC='Diagram, Cyanotype & Textile' if tex else 'Sculpture' if re.search(r'plaster|bronze|carved|wood with|metal,|maiolica|glass window',med,re.I) else 'Photograph & Film' if 'albumen' in med else 'Painting'
    n0+=1; vid=f'VAULT-{n0}'; url=dn.get('record_link') or ''
    img=p['img']
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'Full-Bleed Color','craftSpec':'',
      'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':MAC,
      'imageUrl':img+'&max=1200','highResUrl':img,'sourceUrl':url,'museum':'Smithsonian American Art Museum, Washington','note':'','noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"‘’\[\]]','',t).lower()+' smithsonian american art museum')[:400],'isSeed':True,'audit':'verified','grow':'saam2',
      'rights':'Public domain (Smithsonian Open Access, CC0). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    m=re.search(r'\(([\d. x]+) cm',dim)
    if m: rec['dimensions']=m.group(1).strip().replace(' x ',' × ')+' cm'
    if not med: rec['mediumBlank']=True
    note=(f"SAAM round two, 8 Dec 2026 (run to 20,000). Title, maker, date, medium and size from the Smithsonian American Art Museum's own record ({acc}) via the Smithsonian Open Access API; "
          f"image marked CC0. Holder's maker line: {raw or 'none'}.")
    if died and int(died[0])>1930: note+=f" The maker died in {died[0]}; the work is dated 1930 or earlier and the free tier rests on the Smithsonian's CC0 release and the date: take down at once if a rights holder asks."
    if ym!=int(re.findall(r'\d{4}',dl)[0]): note+=f" The year used for the timeline ({ym}) is a rough placing within that date."
    rec['auditNote']=note+" Image looked at on a contact sheet and again larger."+(" The holder dates it 'after 1844'; 1845 is used for the timeline." if k=='1991.2' else "")+""
    im=Image.open(f'{RD}/m800/{k}.jpg').convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,t[:38],artist[:24],dl,ym,reg)); desc.append({'id':vid,'d':see})
    srcs[vid]=' '.join(x['content'] for x in ft.get('notes',[]))
    if APPLY:
        v2=im.copy(); v2.thumbnail((500,500)); v2.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/saam2.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc))
    json.dump(srcs,open(f'{RD}/srcs.json','w'),ensure_ascii=False); print('APPLIED')
