# HMSG round, 6 Dec 2026. Hirshhorn Museum and Sculpture Garden CC0 works dated by 1930. Reads /home/claude/r155.
import json,re,sys,unicodedata
from PIL import Image
RD='/home/claude/r155'; exec(open(RD+'/ann.py').read())
APPLY='--apply' in sys.argv
F=json.load(open(f'{RD}/final.json')); D=json.load(open(f'{RD}/hm_keep.json'))
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
def fold(x): return re.sub(r'[^a-z]','',unicodedata.normalize('NFKD',x).encode('ascii','ignore').decode().lower())
SITE={}
for w in d:
    if w['itemType']=='art': SITE.setdefault(fold(w['artist']),w['artist'])
U='Europe'; Am='Americas'; NE='Near East & South Asia'; OC='Africa, Oceania & Indigenous Americas'
REG={7:('Samoa',OC),27:('Italy',U),36:('England',U),106:('England',U),277:('England',U),358:('England',U),218:('France',U),331:('Austria',U),336:('France',U),
 361:('Italy',U),350:('France',U),261:('France',U),307:('France',U),416:('Italy',U),62:('France',U),74:('France',U),103:('France',U),316:('France',U),394:('France',U),
 14:('France',U),17:('Italy',U),80:('France',U),109:('France',U),124:('France',U),195:('France',U),270:('France',U),296:('Italy',U),359:('France',U),363:('France',U),
 385:('France',U),389:('France',U),410:('France',U),198:('France',U),173:('Spain',U),369:('Jamaica',Am)}
DATEFIX={9:'1900',74:'1875–79',319:'1897–1910'}
NAMES={'George Wesley Bellows':'George Bellows','Arthur Bowen Davies':'Arthur B. Davies','Alfred Henry Maurer':'Alfred H. Maurer','Ralph A. Blakelock':'Ralph Albert Blakelock','Jean-Louis-Ernest Meissonier':'Ernest Meissonier','Oscar Bluemner':'Oscar F. Bluemner','Arthur B. Carles':'Arthur Beecher Carles'}
TITLEFIX={42:'Untitled (Harbour)',112:'Untitled (River with Boat)',264:'Untitled (Red Barn)'}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def year(t):
    t=re.sub(r'/cast.*','',t); ys=[int(y) for y in re.findall(r'1[0-9]{3}',t)]
    return (min(ys)+max(ys))//2 if ys else None
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[];srcs={}
for k in F:
    r=D[k]['content']; ft=r['freetext']; dn=r['descriptiveNonRepeating']
    subj,mood,see,tags,score=A[k]
    raw_t=dn['title']['content'].strip(); t=TITLEFIX.get(k) or raw_t
    raw=' | '.join(x['content'] for x in ft.get('name',[]))
    nm=raw.split(' | ')[0].split(',')[0].strip(); nm=NAMES.get(nm,nm); artist=SITE.get(fold(nm),nm)
    yy=re.findall(r'(1[0-9]{3})',raw.split(' | ')[0]); died=yy[-1] if len(yy)>=2 else None
    acc=' '.join(x['content'] for x in ft.get('identifier',[]))
    if key(t,artist) in have: t=f"{t}, {acc}"
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    rd=' '.join(x['content'] for x in ft.get('date',[])); dl=DATEFIX.get(k) or re.sub(r'[()*]','',rd).strip()
    dl=re.sub(r'(\d{4})-(\d{4})',r'\1–\2',dl).replace('c. ','c. ')
    ym={31:1909}.get(k) or year(dl); assert ym and ym<=1930,(k,dl)
    reg,mac=REG.get(k,('United States',Am))
    med=' '.join(x['content'] for x in ft.get('physicalDescription',[]) if x.get('label')=='Medium').strip(); med=med[0].upper()+med[1:] if med else ''
    dim=' '.join(x['content'] for x in ft.get('physicalDescription',[]) if x.get('label')=='Dimensions')
    ty=' '.join(x['content'] for x in ft.get('objectType',[]))
    mm='Craft & Object' if k==258 else 'Sculpture' if 'Sculpture' in ty else 'Photograph & Film' if 'Photograph' in ty else 'Painting' if ('Painting' in ty or 'oil' in med.lower()) else 'Drawing'
    n0+=1; vid=f'VAULT-{n0}'; url=dn.get('record_link') or dn.get('guid','')
    img=dn['online_media']['media'][0]['content']
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'Full-Bleed Color','craftSpec':'',
      'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':mm,
      'imageUrl':img+'&max=1200','highResUrl':img,'sourceUrl':url,'museum':'Hirshhorn Museum and Sculpture Garden, Washington','note':'','noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"‘’\[\]]','',t).lower()+' hirshhorn smithsonian')[:400],'isSeed':True,'audit':'verified','grow':'hmsg',
      'rights':'Public domain (Smithsonian Open Access, CC0). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    m=re.search(r'\(([\d. ×x]+) cm',dim)
    if m: rec['dimensions']=re.sub(r'\s*[×x]\s*',' × ',m.group(1).strip())+' cm'
    if not med: rec['mediumBlank']=True
    note=(f"HMSG round, 6 Dec 2026 (run to 20,000). Title, maker, date, medium and size from the Hirshhorn Museum and Sculpture Garden's own record ({acc}) via the Smithsonian Open Access API; image marked CC0. Holder's title: {raw_t}. Holder's date: {rd}. Holder's maker line: {raw or 'none'}.")
    if died and int(died)>1930: note+=f" The maker died in {died}; the work is dated 1930 or earlier and the free tier rests on the Smithsonian's CC0 release and the date: take down at once if a rights holder asks."
    if k in TITLEFIX: note+=" The holder titles it (Untitled); the bracketed words are added to tell it from his other untitled sheets."
    rec['auditNote']=note+" Image looked at on a contact sheet and again larger."
    im=Image.open(f'{RD}/m800/{k}.jpg').convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,t[:38],artist[:24],dl,ym,reg,mm)); desc.append({'id':vid,'d':see})
    srcs[vid]='Title: '+raw_t+'\n'+'\n'.join(f"{x['label']}: {x['content']}" for x in ft.get('notes',[]) if x['label'] not in ('Content Statement','Image Requests'))+'\n'+'\n'.join(f"{x['label']}: {x['content']}" for x in ft.get('name',[]))+'\n'+'\n'.join(f"{x['label']}: {x['content']}" for x in ft.get('physicalDescription',[]))+'\nDate: '+rd+'\n'+'\n'.join(x['content'] for x in ft.get('creditLine',[]))
    if APPLY:
        v2=im.copy(); v2.thumbnail((500,500)); v2.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/hmsg.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc))
    json.dump(srcs,open(f'{RD}/srcs.json','w'),ensure_ascii=False); print('APPLIED')
