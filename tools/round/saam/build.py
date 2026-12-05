# SAAM round, 5 Dec 2026. Smithsonian American Art Museum CC0 paintings, quilts and rugs with curator labels. Reads /home/claude/r106.
import json,re,sys,unicodedata
from PIL import Image
RD='/home/claude/r106'; exec(open(RD+'/ann.py').read())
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
REG={1753:('England',U),2704:('Italy',U),546:('Italy',U),2951:('Italy',U),2087:('India',S_),113:('Morocco',A_),2989:('Morocco',A_),2888:('Ecuador',Am),
 194:('Gibraltar',U),1924:('Palestine',S_),447:('France',U),1220:('France',U),2338:('France',U),2438:('France',U),2850:('France',U),2664:('Spain',U),
 431:('Greece',U),2707:('North Africa',A_),2742:('England',U),2398:('France',U),1789:('Italy',U)}
TITLEFIX={2888:'Cotopaxi, 1855'}
NAMEFIX={'Pierre Cecile Puvis De Chavannes':'Pierre Puvis de Chavannes','Emanuel Gottlieb Leutze':'Emanuel Leutze','John F. Peto':'John Frederick Peto'}
YM={1924:1899}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def year(t):
    ys=[int(y) for y in re.findall(r'\b1[0-9]{3}\b',t)]
    return (min(ys)+max(ys))//2 if ys else None
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[];srcs={}
for k in F:
    p=C[k]; r=R[p['id']]['content']; ft=r['freetext']; dn=r['descriptiveNonRepeating']
    subj,mood,see,tags,score=A[k]
    t=TITLEFIX.get(k) or re.sub(r'\s+',' ',dn['title']['content']).strip().replace("''",'“',1).replace("''",'”',1)
    raw=' | '.join(x['content'] for x in ft.get('name',[]))
    nm=raw.split(' | ')[0]; nm=re.sub(r',\s*(born|active|n\.d\.|Scottish|French|American|English|German|Grand).*','',nm).strip()
    if nm.startswith('Unidentified'): artist='Maker unknown'
    else: nm=NAMEFIX.get(nm,nm); artist=SITE.get(fold(nm),nm)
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
    n0+=1; vid=f'VAULT-{n0}'; url=dn.get('record_link') or ''
    img=p['img']
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'Full-Bleed Color','craftSpec':'',
      'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':'Diagram, Cyanotype & Textile' if tex else 'Painting',
      'imageUrl':img+'&max=1200','highResUrl':img,'sourceUrl':url,'museum':'Smithsonian American Art Museum, Washington','note':'','noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"‘’\[\]]','',t).lower()+' smithsonian american art museum')[:400],'isSeed':True,'audit':'verified','grow':'saam',
      'rights':'Public domain (Smithsonian Open Access, CC0). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    m=re.search(r'\(([\d. x]+) cm',dim)
    if m: rec['dimensions']=m.group(1).strip().replace(' x ',' × ')+' cm'
    if not med: rec['mediumBlank']=True
    note=(f"SAAM round, 5 Dec 2026 (run to 20,000). Title, maker, date, medium and size from the Smithsonian American Art Museum's own record ({acc}) via the Smithsonian Open Access API; "
          f"image marked CC0. Holder's maker line: {raw or 'none'}.")
    if died and int(died[0])>1930: note+=f" The maker died in {died[0]}; the work is dated 1930 or earlier and the free tier rests on the Smithsonian's CC0 release and the date: take down at once if a rights holder asks."
    if ym!=int(re.findall(r'\d{4}',dl)[0]): note+=f" The year used for the timeline ({ym}) is a rough placing within that date."
    rec['auditNote']=note+" Image looked at on a contact sheet and again larger."
    im=Image.open(f'{RD}/m800/{k}.jpg').convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,t[:38],artist[:24],dl,ym,reg)); desc.append({'id':vid,'d':see})
    srcs[vid]=' '.join(x['content'] for x in ft.get('notes',[]))
    if APPLY:
        v2=im.copy(); v2.thumbnail((500,500)); v2.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/saam.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc))
    json.dump(srcs,open(f'{RD}/srcs.json','w'),ensure_ascii=False); print('APPLIED')
