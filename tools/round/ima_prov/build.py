# Newfields provenance re-pull, 30 Nov 2026. Reads /home/claude/r87 (det.json from the museum's object pages, final.json).
import json,re,sys,os
from PIL import Image
exec(open('/home/claude/artchive/tools/round/ima_prov/ann.py').read())
APPLY='--apply' in sys.argv; RD='/home/claude/r87'
D=json.load(open(f'{RD}/det.json')); PL={x['artwork_id']:x for x in json.load(open('/home/claude/r66/pool.json'))}; ids=json.load(open(f'{RD}/final.json'))
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
E='East & Inner Asia'; S_='Near East & South Asia'; A_='Africa, Oceania & Indigenous Americas'; U='Europe'; M_='Americas'
RG={'China':('China',E),'Japan':('Japan',E),'Cambodia':('Cambodia (Khmer)',E),'Tibet':('Tibet',E),'India':('India',S_),'Pakistan':('Pakistan (Gandhara)',S_),'Iran':('Iran',S_),
    'Egypt':('Egypt',A_),'Nigeria':('Nigeria (Benin Kingdom)',A_),'Mexico':('Mexico',M_),'Guatemala':('Guatemala (Maya)',M_),'Panama':('Panama',M_),'Peru':('Peru',M_),'Ecuador':('Colombia (Muisca)',M_),
    'Spain':('Spain',U),'Italy':('Italy',U),'Greece':('Greece',U),'Cyprus':('Cyprus',U)}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920'
NOTE={'40372':'The head was taken in the British attack on Benin City in February 1897. It then passed through the English dealer W. D. Webster, the Pitt-Rivers Museum at Farnham in Dorset and the Paris dealer Charles Ratton, and was given to the Indianapolis Museum of Art in 1989.',
      '41113':'The figure belonged to Kofukuji in Nara before it came to the Palo Alto dealer Harry C. Nail; the museum bought it in 1959.'}
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
for k in ids:
    m=D[k]; assert m['rights']==['Public Domain'] and m['can_download'],k
    subj,mood,see,tags,score=A[k]
    t=re.sub(r'\s+',' ',m['title']).strip(); t=t[0].upper()+t[1:]
    cr=[c for c in (m.get('creators') or []) if c['party']['full_name']!='Unknown']
    artist=cr[0]['party']['full_name'] if cr else 'Maker unknown'
    if key(t,artist) in have: t=f"{t}, {m['accession_number']}"
    assert key(t,artist) not in have,(k,t); have.add(key(t,artist))
    y0=m['date_created_earliest'] if m['date_created_earliest'] is not None else PL[k]['date_created_earliest']; y1=m['date_created_latest'] if m['date_created_latest'] is not None else PL[k]['date_created_latest']; y0=y1 if y0 is None else y0; ym=(y0+y1)//2; assert y1<=1930
    dl=(m.get('date_created') or f'{y0}–{y1}').replace('B.C.E.','BCE').replace('C.E.','CE').replace('about ','c. '); dl=re.sub(r'(\w)\s*-\s*(\w)',r'\1–\2',dl); dl=dl[0].upper()+dl[1:]
    if 'BCE' in dl and ' CE' not in dl.replace('BCE','') and ym>0: ym=-ym
    if k=='32830': ym=75
    mm_=re.search(r'(\d+) BCE–(\d+) CE',dl)
    if mm_: ym=(int(mm_.group(2))-int(mm_.group(1)))//2
    loc=[c.get('country') for c in m.get('creation_locations') or [] if c.get('country')]
    cul=' '.join(str(c.get('culture') or c.get('nationality') or '') for c in m.get('cultures') or [])
    ctry=loc[0] if loc else {'Greek':'Greece','Japanese':'Japan','Egyptian':'Egypt','Majiayao':'China'}.get(cul.split()[0] if cul else '', 'China')
    reg,mac=RG[ctry]
    if k=='31789': reg,mac='Southern Italy (Canosa)',U
    if 'Moche' in cul: reg='Peru (Moche)'
    if 'Nazca' in cul: reg='Peru (Nasca)'
    if 'Chimú' in cul: reg='Peru (Chimú)'
    if 'Colima' in cul: reg='Mexico (Colima)'
    if 'Mixtec' in cul: reg='Mexico (Mixtec)'
    if 'Teotihuac' in cul: reg='Mexico (Teotihuacan)'
    med=(m.get('medium_support') or '').strip(); med=med[0].upper()+med[1:] if med else ''
    tex=bool(re.search(r'cotton|wool|camelid|feather',med,re.I)); fresco='fresco' in med
    mm='Painting' if fresco else 'Diagram, Cyanotype & Textile' if tex else 'Sculpture & Metalwork'
    im=m['images'][0]; svc=im['iiif_url']; W_,H_=im['width'],im['height']
    img=f"{svc}/full/{'1200,' if W_>=1200 else 'max'}/0/default.jpg"; big=f'{svc}/full/max/0/default.jpg'
    n0+=1; vid=f'VAULT-{n0}'; url=f'https://collections.discovernewfields.org/art/artwork/{k}'
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'Full-Bleed Color' if mm!='Sculpture & Metalwork' else '3D Totem & Silhouette','craftSpec':'',
      'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':mm,'imageUrl':img,'highResUrl':big,
      'sourceUrl':url,'museum':'Indianapolis Museum of Art at Newfields','note':NOTE.get(k,''),'noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' indianapolis museum of art newfields')[:400],'isSeed':True,'audit':'verified','grow':'provenance',
      'rights':'Public domain (Indianapolis Museum of Art at Newfields, Open Access). Free to use.','photoCredit':'Courtesy of the Indianapolis Museum of Art at Newfields','rightsTier':'free','labelOnly':not NOTE.get(k),'seeText':see,'ar':round(W_/H_,3)}
    if m.get('converted_dimensions'): rec['dimensions']=m['converted_dimensions']
    if not med: rec['mediumBlank']=True
    prov=re.sub(r'\s+',' ',m.get('provenance') or 'none given').strip()
    note=(f"Provenance re-pull, 30 Nov 2026 (Paul's call the same day: a work a reputable museum owns, shows and releases free can come in, including colonial-era seizures and antiquities without early paperwork; "
          f"returned, seized or criminal-case objects stay out). Title, date, medium and size from the Newfields record ({m['accession_number']}; {m.get('credit_line') or ''}); rights Public Domain, download allowed. "
          f"Holder's culture: {cul or 'not given'}. Holder's provenance: {prov[:900]}.")
    if k in ('41072','41074'): note+=" Master of San Baudelio de Berlanga, as the holder gives the maker."
    if y0!=y1: note+=f" The year used for the timeline ({ym}) is a rough placing within that date."
    if k in NOTE: note+=" The note states how the work left its home, from the holder's own provenance."
    rec['auditNote']=note+" Image looked at on a contact sheet."
    th=Image.open(f'{RD}/th/{k}.jpg').convert('RGB')
    d.append(rec); added.append((vid,t[:40],artist[:20],dl,ym,reg)); desc.append({'id':vid,'d':see})
    if APPLY:
        v=th.copy(); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/imaprov.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
