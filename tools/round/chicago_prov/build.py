# Chicago provenance re-pull, 30 Nov 2026. Run from anywhere; reads /home/claude/r83.
import json,re,sys,os
from PIL import Image
RD='/home/claude/r83'; exec(open(RD+'/ann.py').read())
APPLY='--apply' in sys.argv
ids=json.load(open(f'{RD}/final_ids.json')); P0={r['id']:r for r in json.load(open(f'{RD}/pool3.json'))}
DROP=set(json.load(open(f'{RD}/drop.json'))) if os.path.exists(f'{RD}/drop.json') else set()
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
srcs={w.get('sourceUrl','').rstrip('/').split('/')[-1] for w in d if 'artic.edu' in w.get('sourceUrl','')}
E='East & Inner Asia'; S_='Near East & South Asia'; A_='Africa, Oceania & Indigenous Americas'; M_='Americas'; U='Europe'
REG=[(r'Thai Market','China (for Thailand)',E),(r'Korea','Korea',E),(r'Mongolia','Mongolia',E),(r'Myanmar|Burma','Myanmar',E),(r'Java','Indonesia (Java)',E),
 (r'Cambodia','Cambodia or Thailand (Angkor)',E),(r'Japan','Japan',E),(r'Steppe|Inner Mongolia','Northern China or the Eurasian steppes',E),(r'China','China',E),
 (r'Nepal|Kathmandu','Nepal',S_),(r'Madhya Pradesh','India (Madhya Pradesh)',S_),(r'Rajasthan','India (Rajasthan)',S_),(r'Karnataka','India (Karnataka)',S_),(r'Andhra','India (Andhra Pradesh)',S_),(r'India','India',S_),
 (r'Central Asia','Eastern Iran or Central Asia',S_),(r'Iran','Iran',S_),(r'Syria','Syria (Byzantine)',S_),
 (r'Phoenician','Phoenicia or Carthage',A_),(r'Fayum','Egypt (Roman, Fayum)',A_),(r'Egyptian','Egypt',A_),(r'Morocco','Morocco',A_),(r'Ethiopia','Ethiopia',A_),(r'Mali','Mali (Bankoni)',A_),
 (r'Congo','Republic of the Congo (Vili)',A_),(r'Yoruba','Nigeria (Yoruba)',A_),
 (r'Moche','Peru (Moche)',M_),(r'Nazca','Peru (Nasca)',M_),(r'Paracas','Peru (Paracas)',M_),(r'Tiwanaku-Wari','Peru or Bolivia (Tiwanaku-Wari)',M_),(r'Tiwanaku','Peru (Tiwanaku)',M_),
 (r'Inca','Peru (Inka)',M_),(r'Chimú','Peru (Chimú)',M_),(r'Chavín','Peru (Chavín)',M_),(r'Coclé','Panama (Coclé)',M_),(r'Veraguas','Panama (Veraguas)',M_),
 (r'Teotihuacan','Mexico (Teotihuacan)',M_),(r'Mexica|Aztec','Mexico (Aztec)',M_),(r'Maya','Maya (Mexico and Central America)',M_),(r'Veracruz|Totonac','Mexico (Veracruz)',M_),
 (r'Nayarit','Mexico (Nayarit)',M_),(r'Colima|Jalisco','Mexico (West Mexico)',M_),(r'Talavera','Mexico (Puebla)',M_),(r'Acoma','New Mexico (Acoma Pueblo)',M_),(r'New Mexico','New Mexico',M_),
 (r'Arizona','Arizona (Ancestral Pueblo)',M_),(r'Pomo|Yokuts|California','California',M_),
 (r'Etruscan','Etruria',U),(r'Cypriot','Cyprus',U),(r'Apulia|Tarentum|Campania','Southern Italy (Greek)',U),(r'Boeotia','Greece (Boeotia)',U),(r'Rhodes','Greece (Rhodes)',U),
 (r'Athens|Greek','Greece (Attic)',U),(r'Roman','Roman Empire',U)]
def region(p):
    c=(p['artist_display'] or '')+' '+(p.get('place_of_origin') or '')
    for rx,r,m in REG:
        if re.search(rx,c): return r,m
    raise Exception((p['id'],c))
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def maker(p):
    f=(p['artist_display'] or '').split('\n')[0]
    if re.match(r'(Kitagawa|Totoya|Nakabayashi|Attributed|Probably by)',f):
        f=re.sub(r'[　-鿿]+','',f).strip()
        return f[0].upper()+f[1:]
    if f.startswith('Aj Maxam'): return 'Aj Maxam'
    return 'Maker unknown'
SCULPT={'Sculpture','Funerary Object','Mask','Religious/Ritual Object','Metalwork','Costume and Accessories'}
def macro(t): return 'Print & Woodcut' if t=='Print' else 'Painting' if t=='Painting' else 'Sculpture & Metalwork'
n0=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[];desc=[]
for i in ids:
    if i in DROP: continue
    p=P0[i]; subj,mood,see,tags,score=A[i]
    assert str(i) not in srcs,i
    t=re.sub(r'\s+',' ',re.sub(r'[　-鿿（）。，、]+','',p['title'])).strip(); artist=maker(p)
    acc=p['main_reference_number']
    if key(t,artist) in have: t=f'{t}, {acc}'
    assert key(t,artist) not in have,(i,t); have.add(key(t,artist))
    y0,y1=int(p['date_start']),int(p['date_end']); assert y1<=1930,i; ym=(y0+y1)//2
    reg,mac=region(p); dl=re.sub(r'\s+',' ',p['date_display']).strip()
    n0+=1; vid=f'VAULT-{n0}'; url=f'https://www.artic.edu/artworks/{i}'; iid=p['image_id']
    mm=macro(p['artwork_type_title'])
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':ym,'eraBucket':era(ym),'graphicForm':'3D Totem & Silhouette' if mm.startswith('Sculpture') else 'Full-Bleed Color','craftSpec':'',
      'region':reg,'medium':re.sub(r'\s+',' ',p['medium_display'] or '').strip(),'subjectShort':subj,'emotionShort':mood,'macroRegion':mac,'macroMedium':mm,
      'imageUrl':f'https://www.artic.edu/iiif/2/{iid}/full/843,/0/default.jpg','highResUrl':f'https://www.artic.edu/iiif/2/{iid}/full/max/0/default.jpg',
      'sourceUrl':url,'museum':'Art Institute of Chicago','note':'','noteSource':url,'noteRev':4,'iconicScore':score,
      'searchTags':(tags+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' art institute of chicago')[:400],'isSeed':True,'audit':'verified','grow':'provenance',
      'rights':'Public domain (Art Institute of Chicago). Free to use.','rightsTier':'free','labelOnly':True,'seeText':see}
    if p.get('dimensions'): rec['dimensions']=p['dimensions'].split(';')[0].strip()
    if not rec['medium']: rec['mediumBlank']=True
    prov=re.sub(r'\s+',' ',p.get('provenance_text') or 'none given').strip()
    note=(f"Provenance re-pull, 30 Nov 2026 (Paul's call the same day: a work a reputable museum owns, shows and releases free can come in, including colonial-era seizures and antiquities without early paperwork; "
          f"returned, seized or criminal-case objects stay out). Title, date, medium, size and place from the Art Institute of Chicago's own record ({acc}); image marked public domain by the museum; "
          f"{'on view in '+p['gallery_title'] if p.get('is_on_view') and p.get('gallery_title') else 'department '+p['department_title']}. Holder's artist line: {re.sub(r'\s+',' ',p['artist_display'] or '')}. "
          f"Credit: {p.get('credit_line') or ''}. Holder's provenance: {prov[:900]}.")
    if y0!=y1: note+=f" The year used for the timeline ({ym}) is a rough placing within that date."
    rec['auditNote']=note+" Image looked at on a contact sheet from the holder's IIIF file."
    im=Image.open(f"{RD}/th/{i}.jpg").convert('RGB'); rec['ar']=round(im.size[0]/im.size[1],3)
    d.append(rec); added.append((vid,i,t[:40],reg,artist[:25])); desc.append({'id':vid,'d':see})
    if APPLY:
        v=im.copy(); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=90)
print(len(added)); [print(' ',x) for x in added]; print(n0)
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/chiprov.jsonl','w').write('\n'.join(json.dumps(x,ensure_ascii=False) for x in desc)); print('APPLIED')
