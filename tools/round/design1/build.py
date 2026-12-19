# Design collection, round one: WPA posters from the Library of Congress (19 Dec 2026).
# 835 posters of the Work Projects Administration Poster Collection not yet on the site were looked at on contact
# sheets; the picks are in N1..N3.py as idx: (title, note, tags). idx is the row of recs.json (records fetched from
# https://www.loc.gov/pictures/item/<pk>/?fo=json, kept whole in raw/). crops.json holds the sheet's box inside the
# Library's scan (fractions), found by tools in the sandbox and checked by eye.
# Images: the Library's IIIF server. Most masters only serve full size, so imageUrl is the 1,024 px service copy
# cut to the sheet (or the master scaled to 1,200 px where the server allows it) and highResUrl the master cut to the sheet.
# Run: python3 build.py [--apply]   (needs /home/claude/d1/big/<pk>.jpg for the 500 px search thumbnails)
import json,re,sys,os
APPLY='--apply' in sys.argv
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(HERE+'/../../..')
BIG='/home/claude/d1/big'; VIS='/home/claude/vis'
P=ROOT+'/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
N={}
for f in ('N1.py','N2.py','N3.py'): exec(open(f'{HERE}/{f}',encoding='utf8').read())
R=json.load(open(HERE+'/recs.json')); C=json.load(open(HERE+'/crops.json')); PK=json.load(open(HERE+'/picks.json'))
VONLY=set(open(HERE+'/v_only.txt').read().split())
SKIP={52:'racist caricature of the Japanese as a rat (the standing call: nothing whose point is hate)',
      194:'racist caricature of a Japanese soldier',198:'a second, unsigned copy of 197'}
ART={10:'Attributed to Carken',12:'Carken',46:'Attributed to Carken',60:'Attributed to Russell W. West',62:'Irving Russell',80:'Attributed to Pistchal',
     90:'Attributed to Sidney Jacobson',98:'Attributed to Sidney Jacobson',115:'John Wagner',146:'Carken',179:'Hugh Stevenson',
     29:'Attributed to Arlington Gregg',30:'Attributed to Albert M. Bender',41:'Attributed to Albert M. Bender'}
def name(c):
    c=re.sub(r',\s*\d{4}-(\d{4})?\.?$','',c); c=re.sub(r'\s*\(.*?\)','',c).strip().rstrip(',')
    if ',' in c: l,f=c.split(',',1); c=f.strip()+' '+l.strip()
    return c
def era(y): return '1920–Now' if y>1920 else '1800–1920'
nid=max(int(w['id'].split('-')[1]) for w in d if w['id'].startswith('VAULT'))+1
nk=lambda t,a_: re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',a_).lower())
KEYS={nk(w['title'],w.get('artist') or ''):w['id'] for w in d}
SRC={w.get('sourceUrl') for w in d}
WAR=r'war|navy|enlist|bomb|enemy|defense|defence|blackout|air raid|careless talk|censor|victory|axis|soldier|hitler'
HEALTH=r'syphilis|cancer|gonorrhea|diphtheria|disease|health|doctor|tubercul'
BEAST=r'zoo|dog|bear|panda|hippo|leopard|wolf|penguin|pelican|jellyfish|orangutan|animal|cats'
SEA=r'ship|port|dock|liner|submarine|harbor|swim|water carnival|sea cliff|aquarium'
out=[];bad=0;used=set()
for i in sorted(N):
    if i in SKIP: continue
    t,note,tags=N[i]; r=R[i]; pk=r['pk']; raw=json.load(open(f'{HERE}/raw/{pk}.json'))
    assert pk in C,(i,pk); x0,y0,x1,y1,W,H,_=C[pk]
    k=PK[pk]['k']; med=(PK[pk].get('medium') or '').lower()
    pct=','.join(f'{v:.2f}' for v in (100*x0,100*y0,100*(x1-x0),100*(y1-y0)))
    full=(x0,y0,x1,y1)==(0,0,1,1)
    reg='full' if full else 'pct:'+pct
    mid='master:pnp:'+k.replace('/',':')+'u'; vid_='service:pnp:'+k.replace('/',':')+'v'
    hi=f'https://tile.loc.gov/image-services/iiif/{mid}/{reg}/full/0/default.jpg'
    img=(f'https://tile.loc.gov/image-services/iiif/{vid_}/{reg}/full/0/default.jpg' if pk in VONLY
         else f'https://tile.loc.gov/image-services/iiif/{mid}/{reg}/!1200,1200/0/default.jpg')
    url=f'https://www.loc.gov/pictures/item/{pk}/'
    if url in SRC: print('ON SITE',i,t); bad+=1; continue
    cr=[c.get('title') for c in raw.get('creators') or []]
    artist=ART.get(i) or (name(cr[0]) if cr else 'Maker unknown, Works Progress Administration')
    key=nk(t,artist)
    if key in KEYS or key in used: print('DUP',i,t,KEYS.get(key)); bad+=1
    used.add(key)
    ds=(r['d'] or '').strip().strip('[].').replace('[','').replace(']','')
    ds=re.sub(r'^(\d{2})(\d{2})','\\1\\2',ds.replace('[19]','19')); ds=ds[0].upper()+ds[1:]
    yrs=[int(y) for y in re.findall(r'(?:19)?\d{2}\d{0,2}',ds) if len(y)==4]
    stamp=re.search(r"(?:stamped|Hand-written) on (?:verso|recto)[^:]*: (?:\w+ \d+ )?(\d{4}|'\d\d)",' '.join(r['n']))
    sy=None
    if stamp: g=stamp.group(1); sy=int('19'+g[1:]) if g.startswith("'") else int(g)
    y=sy if (sy and yrs and min(yrs)<=sy<=max(yrs)+1) else (yrs[0] if yrs else 1938)
    if yrs and sy and sy>max(yrs): y=max(yrs)
    place=''
    for sb in [x['title'] if isinstance(x,dict) else x for x in raw.get('subjects') or []]:
        m=re.search(r'--((?:Illinois|Iowa|Ohio|New York \(State\)|Massachusetts|Pennsylvania|California|Connecticut|New Jersey|Missouri|Michigan|Utah|Washington|Oklahoma|Alabama))(?:--([^-]+))?--',sb)
        if m: place=m.group(1).replace(' (State)',''); break
    region='United States'+(f' ({place})' if place else '')
    medium='Color silkscreen'+(' on board' if 'board' in med else '') if 'silkscreen' in med else ('Color silkscreen' if not med else PK[pk]['medium'])
    txt=(t+' '+tags+' '+(r['s'] or '')).lower()
    sj='Rebellion & War' if re.search(WAR,txt) else 'Demons & Beasts' if re.search(BEAST,txt) else 'Sea & Storms' if re.search(SEA,txt) else 'Skulls & Death' if re.search(HEALTH,txt) else 'Mirrors & Gardens'
    emo='Resolve' if sj=='Rebellion & War' else 'Dread' if sj=='Skulls & Death' else 'Whimsy' if re.search(r'zoo|theatre|children|child|halloween|carnival|festival|pet|story|comedy|circus|skating',txt) else 'Resolve'
    rec_text=json.dumps(raw,ensure_ascii=False)
    for nm in re.findall(r'\b(?:made|designed|by) ([A-Z][a-z]+ (?:[A-Z]\. )?[A-Z][a-z]+)',note):
        if nm.split()[-1] not in rec_text and nm.split()[-1] not in artist: print('NAME?',i,nm)
    if len(note.split())>72: print('LONG',i)
    for sn in re.split(r'(?<=[.!?])\s',note):
        if len(sn.split())>28: print('SENT',i,len(sn.split()))
    if re.search(r'beautiful|striking|vivid|viewer|captures|iconic|symboli|stunning|masterpiece|exquisite|remarkable|celebrated|renowned|famous',note,re.I): print('WORD',i)
    dec='1940s' if y>=1940 else '1930s'
    w={'id':f'VAULT-{nid}','itemType':'art','title':t,'artist':artist,'dateLabel':ds,'yearNum':y,'eraBucket':era(y),'graphicForm':'Full-Bleed Color','craftSpec':'',
       'region':region,'medium':medium,'subjectShort':sj,'emotionShort':emo,'macroRegion':'Americas','macroMedium':'Letterform, Score & Ephemera','mgHint':'Poster & Graphic',
       'imageUrl':img,'highResUrl':hi,'sourceUrl':url,'museum':'Library of Congress, Prints and Photographs Division','iconicScore':205,
       'searchTags':(f"{tags}, wpa poster, poster, silkscreen, screen print, new deal, works progress administration, american poster, graphic design, {dec}"+(f", {place.lower()}" if place else '')+', '+t.lower())[:400],
       'isSeed':True,'audit':'verified','grow':'design1',
       'rights':'Made for the Works Progress Administration, a United States government agency; the Library of Congress gives no known restrictions on publication. Free to use.',
       'rightsTier':'free','seeText':r['s'] or '','ar':round((x1-x0)*W/((y1-y0)*H),3),
       'note':note,'noteRev':4,'noteSource':url,
       'auditNote':("Design collection, round one (WPA posters), 19 Dec 2026: chosen by eye from contact sheets of the Library of Congress's WPA Poster Collection. "
         f"Label details and every fact in the note from the Library's record ({url}). The picture is cut to the sheet from the Library's scan through its own image server"
         +("" if pk in VONLY else ", scaled to 1,200 px")+"; the full-size link is the master scan, cut the same way."
         +(f" The year used for the timeline ({y}) is the date stamped on the back, or the first year of the range." if str(y) not in ds or len(yrs)>1 else '')
         +(f" The maker is given as the record gives it ({artist})." if artist.startswith('Attributed') else '')
         +(" The record does not state the medium; silkscreen is the collection's usual one." if not med else '')
         +" Holder's place or school: WPA Poster Collection (the Library's Work Projects Administration Poster Collection).")}
    nid+=1; out.append(w)
    if APPLY:
        from PIL import Image,ImageFile; ImageFile.LOAD_TRUNCATED_IMAGES=True
        im=Image.open(f'{BIG}/{pk}.jpg').convert('RGB'); iw,ih=im.size
        im=im.crop((int(x0*iw),int(y0*ih),int(x1*iw),int(y1*ih))); im.thumbnail((500,500)); im.save(f"{VIS}/img/{w['id']}.jpg",quality=88)
json.dump(out,open(HERE+'/dry.json','w'),ensure_ascii=False,indent=1)
print(len(out),out[0]['id'],out[-1]['id'],'bad',bad)
if APPLY:
    assert not bad
    d+=out; open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    with open(VIS+'/desc/design1.jsonl','w') as f:
        for w in out: f.write(json.dumps({'id':w['id'],'d':w['seeText']},ensure_ascii=False)+'\n')
    print('applied')
