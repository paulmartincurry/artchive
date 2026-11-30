# Met provenance re-pull (30 Nov 2026). Reads /home/claude/r91 (picks.json, full.json, final.json, prov.json, th/).
import json,re,sys,os,html
from PIL import Image
RD='/home/claude/r91'; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ann.py')).read())
APPLY='--apply' in sys.argv
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
C={int(k):v for k,v in json.load(open(RD+'/full.json')).items()}
FIN=json.load(open(RD+'/final.json'))   # list of objectIDs
PROV={int(k):v for k,v in json.load(open(RD+'/prov.json')).items()} if os.path.exists(RD+'/prov.json') else {}
NOPROV={38146,247008,249414,254801,254923}
NOTE=json.load(open(RD+'/notes.json')) if os.path.exists(RD+'/notes.json') else {}
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}; srcs={w.get('sourceUrl') for w in d}
NE='Near East & South Asia'; EA='East & Inner Asia'; AF='Africa, Oceania & Indigenous Americas'; AM='Americas'; EU='Europe'
def region(o):
    dep=o['department']; cul=(o['culture'] or '').strip(); cty=(o['country'] or '').strip()
    if dep=='The Michael C. Rockefeller Wing':
        m={'Moche':'Peru (Moche)','Tiwanaku':'Bolivia (Tiwanaku)','Nasca':'Peru (Nasca)','Nayarit':'Mexico (Nayarit)','Taíno':'Caribbean (Taíno)','Initial Style':'Colombia','Classic Veracruz':'Mexico (Veracruz)','Owo-Yoruba peoples':'Nigeria (Owo, Yoruba)','Chiriquí':'Panama (Chiriquí)','Quimbaya':'Colombia (Quimbaya)','Wari':'Peru (Wari)','Maya':'Guatemala (Maya)'}[cul]
        return m, (AF if 'Nigeria' in m else AM)
    if dep=='Egyptian Art': return 'Egypt',AF
    if dep=='Greek and Roman Art':
        if 'Roman' in cul: return 'Italy (Roman)',EU
        if 'Etruscan' in cul: return 'Italy (Etruscan)',EU
        if 'Cypriot' in cul: return 'Cyprus',EU
        if 'South Italian' in cul: return 'Italy (Greek South Italy)',EU
        if 'Attic' in cul: return 'Greece (Attic)',EU
        return 'Greece',EU
    if dep=='Ancient West Asian Art':
        m={'Achaemenid':'Iran (Achaemenid)','Parthian or Kushan':'Iran or Central Asia','Parthian':'Iran (Parthian)','Assyrian':'Iraq (Assyrian)','Elamite':'Iran (Elam)','Hittite':'Turkey (Hittite)','Sasanian':'Iran (Sasanian)','Scythian':'Ukraine or Russia (Scythian)','Neo-Sumerian':'Iraq (Sumer)','Bactria-Margiana Archaeological Complex':'Central Asia (Bactria-Margiana)'}.get(cul,'Western Asia')
        return m,NE
    c=cul or cty
    if dep=='Islamic Art' and not cul and cty: c=cty
    c=re.sub(r'^present-day ','',c)
    if re.search(r'China|Korea|Japan|Tibet|Mongolia|Vietnam|Cambodia|Indonesia|Central Asia',c): return c,EA
    if 'Spain' in c: return 'Spain',EU
    return c,NE
n=max(int(w['id'][6:]) for w in d if w['id'].startswith('VAULT-')); added=[]; desc=[]
for oid in FIN:
    o=C[oid]; subj,mood,see,tags,score=A[oid]
    src=f'https://www.metmuseum.org/art/collection/search/{oid}'; assert src not in srcs,oid
    t0=html.unescape(o['title']).strip(); t=re.sub(r'\s+',' ',t0)
    arts=[html.unescape(c['name']) for c in (o.get('constituents') or []) if c.get('role')=='Artist']
    arts=[a for a in arts if not re.search(r'artist\(s\)|Unidentified artist|^\w+ artist$',a)]
    def clean(a): a=re.sub(r'^(Painting by|Painted by) ','',a); a=re.sub(r'^Painting attributed to ','Attributed to ',a); return a
    if arts:
        a=[clean(x) for x in arts]
        if oid==255154: a=['Signed by Andokides (potter); attributed to the Andokides Painter and the Lysippides Painter']
        artist=' and '.join(a) if len(a)<3 else a[0]
        artist=re.sub(r' and Attributed to the ',' and the ',artist)
    elif oid==454611: artist="'Abd al-Qadir Hisari"
    else: artist='Maker unknown'
    reg,mr=region(o)
    dl=html.unescape(o['objectDate']).strip(); dl=re.sub(r'^ca\.\s*','c. ',dl).replace('B.C.','BCE')
    dl=re.sub(r'^recto: (dated |ca\. )?([^;]+);.*$',lambda m:('c. ' if m.group(1)=='ca. ' else '')+m.group(2),dl)
    yb,ye=int(o['objectBeginDate']),int(o['objectEndDate']); y0=(yb+ye)//2
    y0={446642:1575,451270:1627,451286:1645}.get(oid,y0); assert ye<=1930,(oid,dl)
    if key(t,artist) in have: t=f"{t}, {o['accessionNumber']}"
    assert key(t,artist) not in have,(oid,t); have.add(key(t,artist))
    med=html.unescape(o['medium'] or '').strip(); med=med[:1].upper()+med[1:]
    dim=re.split(r'\r?\n',html.unescape(o['dimensions'] or '').strip())[0]
    cl=(o['classification'] or '')+' '+(o['objectName'] or '')
    if re.search(r'Painting|Manuscript|Codices|Album|Print|Drawing|Scroll',cl,re.I) or re.search(r'on (paper|silk|cloth|cotton)|watercolor|fresco|distemper',med,re.I): mm='Painting' if re.search(r'distemper|fresco|hanging scroll|handscroll|fusuma|cloth|cotton',med,re.I) and not re.search(r'paper',med,re.I) else 'Scroll & Paper'
    elif re.search(r'Textile|Carpet|Rug|Costume|kesi|silk tapestry|Robe|Kosode|Palampore|Pichhwai|Applique',cl+' '+t+' '+med,re.I): mm='Diagram, Cyanotype & Textile'
    else: mm='Sculpture & Metalwork'
    url=o['primaryImageSmall']; hi=o['primaryImage'] or url
    im=Image.open(f'{RD}/th/{oid}.jpg'); ar=round(im.size[0]/im.size[1],3)
    n+=1; vid=f'VAULT-{n}'
    rec={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':dl,'yearNum':y0,'eraBucket':era(y0),'graphicForm':'Full-Bleed Color','craftSpec':'','region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mr,'macroMedium':mm,
      'sourceUrl':src,'museum':'The Metropolitan Museum of Art, New York','note':NOTE.get(str(oid),''),'noteSource':src,'noteRev':4,'iconicScore':score,'searchTags':(tags+' '+re.sub(r'[()“”"\[\]]','',t).lower()+' metropolitan museum met')[:400],'isSeed':True,'audit':'verified','grow':'provenance',
      'rights':'Public domain (The Metropolitan Museum of Art, Open Access, CC0). Free to use.','rightsTier':'free','seeText':see,'ar':ar,'imageUrl':url,'highResUrl':hi}
    if not rec['note']: rec['labelOnly']=True
    if dim: rec['dimensions']=dim
    if not med: rec['mediumBlank']=True
    note=(f"Provenance re-pull, 30 Nov 2026 (Paul's provenance policy of 30 Nov: a museum-owned, shown, freely released work comes in without early paperwork unless returned, seized or in a criminal case). "
          f"Title, maker, date, medium and size from the Met's collection API (object {oid}, accession {o['accessionNumber']}, a Met highlight, isPublicDomain true: Open Access, CC0). "
          +(f"Provenance read on the Met's object page in Paul's Chrome (30 Nov 2026) and screened for the dealers and cases named in the policy: no hits; the full text is on the page, not copied here. " if oid not in NOPROV else "The Met's object page publishes no provenance for this work (read 30 Nov 2026); it is the Met's, on its own record and credit line. "))
    if artist=='Maker unknown':
        cs='; '.join(html.unescape(c['name'])+' ('+c.get('role','')+')' for c in (o.get('constituents') or []))
        note+=f"The record names no painter or maker{(' (it lists '+cs+')') if cs else ''}; culture on the record: {o['culture'] or o['country'] or o['department']}."
    if ye-yb>60 or not re.fullmatch(r'(c\. )?\d{3,4}',dl): note+=f" The year used for the timeline ({y0}) is a rough placing within that date."
    if t!=t0: note+=f" Holder's title as given: {t0}."
    rec['auditNote']=note+" Image looked at in the Met's own file."
    d.append(rec); added.append((vid,oid,t[:38],artist[:22],dl[:22],y0,mm[:6],reg[:14],mr[:6])); desc.append({'id':vid,'d':see})
    if APPLY:
        v=im.convert('RGB'); v.thumbnail((500,500)); v.save(f'/home/claude/vis/img/{vid}.jpg',quality=88)
print(len(added)); [print(' ',x_) for x_ in added]
if APPLY:
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    open('/home/claude/vis/desc/met_prov.jsonl','w').write('\n'.join(json.dumps(x_,ensure_ascii=False) for x_ in desc)); print('APPLIED')
