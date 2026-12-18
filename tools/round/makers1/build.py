# Missing makers, round one: art (18 Dec 2026). From the "who made it" search test: makers people search for who had nothing on the
# site. 34 works by 7 makers, each free for commercial use: Tuke, Séraphine Louis, Wölfli and Wallis from Wikimedia Commons (makers dead
# before 1955, works before 1931, or the holder's own CC0), Pippin from the Art Institute of Chicago and the Smithsonian American Art
# Museum, Savage from Cleveland, Douglas's five drawings in The New Negro (1925) cropped from the Smithsonian NMAAHC's CC0 photographs.
# Picks are in I/art.py: E(key, title, date label, year, medium, seeText, tags, note, evidence, subject, mood, score, overrides).
# Evidence is a list of exact strings:
#   R(key, text)      from the holder's record or the Commons file page, kept in rec/<key>.txt
#   W(article, text)  from a fetched English Wikipedia article (WORK/wk/<article>.txt, raw wikitext)
#   O(file, text)     from an archive.org OCR text (WORK/g/<file>.txt), matched letters-only
# or the name of one kept in EV. The build refuses to apply if any string is missing. It writes w/src/<id>.txt and w/notes/m.json
# for tools/notes/apply.py, and sets mgHint for tools/medgroup.py.   Run: python3 build.py [--apply]
import json,re,sys,os,hashlib,urllib.parse
from PIL import Image
APPLY='--apply' in sys.argv
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(HERE+'/../../..')
WORK=os.environ.get('MK_WORK','/tmp/mk')      # wk/ (Wikipedia), g/ (OCR), th/ and big/ (thumbnails)
VIS=os.environ.get('MK_VIS','/tmp/mk/vis')
P=ROOT+'/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
sq=lambda t: re.sub(r'\s+',' ',t).strip()
nl=lambda t: re.sub(r'[^a-z]','',t.lower())
PA,SC,DW,PR='Painting','Sculpture & Metalwork','Drawing & Watercolour','Print & Woodcut'
MG={PA:'Painting',DW:'Drawing & Watercolour',PR:'Print',SC:'Sculpture'}
EU,AM='Europe','Americas'
SUBJ={'MG':'Mirrors & Gardens','GD':'Gods & Cosmos','DB':'Demons & Beasts','SS':'Sea & Storms','RW':'Rebellion & War','DH':'Dark Humor'}
def wurl(n): return 'https://en.wikipedia.org/wiki/'+urllib.parse.quote(n)
_wk={}
def wk(n):
    if n not in _wk: _wk[n]=sq(open(f'{WORK}/wk/{n}.txt',encoding='utf8').read())
    return _wk[n]
_oc={}
def oc(n):
    if n not in _oc: _oc[n]=open(f'{WORK}/g/{n}.txt',encoding='utf8',errors='replace').read()
    return _oc[n]
def W(n,t): return ('W',n,t)
def R(k,t): return ('R',k,t)
def O(n,t): return ('O',n,t)
EV={}; I=[]; D={}
def E(k,title,dl,year,medium,see,tags,note,evs,subj,mood,score,ov=None):
    o=dict(D); o.update(ov or {}); return dict(k=k,t=title,dl=dl,y=year,medium=medium,see=see,tags=tags,note=note,evs=evs,sj=subj,emo=mood,score=score,o=o)
G=globals(); exec(open(f'{HERE}/I/art.py',encoding='utf8').read(),G)
picks=json.load(open(HERE+'/picks.json')); ii=json.load(open(HERE+'/ii.json')) if os.path.exists(HERE+'/ii.json') else {}
assert len(I)==len({e['k'] for e in I})
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
nid=max(int(w['id'].split('-')[1]) for w in d if w['id'].startswith('VAULT') and w.get('grow')!='makers1')+1
nk=lambda t,a_: re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a_.lower())
KEYS={nk(w['title'],w.get('artist') or '') for w in d if w.get('grow')!='makers1'}
LICRE=r'\{\{\s*((?:PD|Pd|pd|CC|Cc|cc-|Licensed-PD)[^}\n]*)'
REC={'aic':'aic111617','saam':'saam1999.23','cma':'cma2003.40','nmaahc':'nmaahc2022.21.18'}
SIB='https://ids.si.edu/ids/iiif/NMAAHC-2022_21_18_'
HOLD={'aic':dict(img='https://www.artic.edu/iiif/2/18dd28cc-ae57-b852-cbc4-d184c6f0555d/full/843,/0/default.jpg',hi='https://www.artic.edu/iiif/2/18dd28cc-ae57-b852-cbc4-d184c6f0555d/full/1686,/0/default.jpg',
            url='https://www.artic.edu/artworks/111617',acc='1990.417',th='big/pippin_aic.jpg',rights='Public domain (Art Institute of Chicago marks it public domain, CC0). Free to use.'),
      'saam':dict(img='https://ids.si.edu/ids/deliveryService?id=SAAM-1999.23_1&max=960',hi='https://ids.si.edu/ids/deliveryService?id=SAAM-1999.23_1',
            url='https://americanart.si.edu/collections/search/artwork/?id=37422',acc='1999.23',th='big/pippin_saam.jpg',rights='Public domain. Smithsonian Open Access (CC0).'),
      'cma':dict(img='https://openaccess-cdn.clevelandart.org/2003.40/2003.40_web.jpg',hi='https://openaccess-cdn.clevelandart.org/2003.40/2003.40_print.jpg',
            url='https://clevelandart.org/art/2003.40',acc='2003.40',th='big/savage.jpg',rights='CC0 (Cleveland Museum of Art Open Access).'),
      'nmaahc':dict(url='https://nmaahc.si.edu/object/nmaahc_2022.21.18',acc='2022.21.18',rights='Smithsonian Open Access (CC0): the museum releases its photographs of this 1925 book as CC0, and the book is public domain in the United States.')}
out=[];notes={};desc=[];os.makedirs(HERE+'/w/src',exist_ok=True);os.makedirs(HERE+'/w/notes',exist_ok=True);bad=0
for e in I:
    k=e['k']; o=e['o']; t=e['t']; artist=o['artist']; mm=o['mm']; y=e['y']; note=e['note']; see=e['see']
    vid=f'VAULT-{nid}'; nid+=1; src=o.get('src')
    assert nk(t,artist) not in KEYS,(k,t); KEYS.add(nk(t,artist))
    if src is None:       # Commons
        ft=picks[k]; name=ft[5:]; un=name.replace(' ','_'); h=hashlib.md5(un.encode()).hexdigest(); q=urllib.parse.quote(un)
        if k in ii: inf=ii[k]; orig=inf['url'].split('?')[0]; th=inf['thumb'].split('?')[0].replace('thumb.wikimedia.org','upload.wikimedia.org')
        else:
            assert not APPLY,('unconfirmed address',k); orig=f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}'; th=f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/960px-{q}'
            inf={'w':960,'h':960}
        assert orig.startswith(f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/'),ft
        if min(inf['w'],inf['h'])<600: print('  SMALL, left out',k,inf['w'],inf['h']); nid-=1; continue   # below the bar for a 960 px wall
        img=th if inf['w']>960 else orig; hi=orig; url='https://commons.wikimedia.org/wiki/'+urllib.parse.quote(ft.replace(' ','_'),safe=':/(),\'!*')
        raw=open(f'{HERE}/rec/{k}.txt',encoding='utf8').read(); lic=sorted({sq(x) for x in re.findall(LICRE,raw)}); assert lic,('no licence',k)
        assert not re.search(r'\bnc\b|\bnd\b|non-?commercial|fair use',' '.join(lic),re.I),(k,lic)
        rights=o.get('rights') or f"Public domain: {artist} died in {o['died']} and the work dates from {e['dl'][0].lower()+e['dl'][1:] if e['dl'][0] in 'AB' else e['dl']} (Wikimedia Commons: {'; '.join(lic)[:120]}). Free to use."
        rk=k; tf=f"{WORK}/th/{k}_{hashlib.md5(ft.encode()).hexdigest()[:10]}.jpg"; ar=round(inf['w']/inf['h'],3)
        how=f"its Wikimedia Commons file ({name}; {inf['w']:,} × {inf['h']:,} px), whose page and licence tags were read"
    else:
        H=HOLD[src]; rk=REC[src]; url=H['url']; rights=H['rights']
        if src=='nmaahc':
            pg=o['page']; img=f"{SIB}{pg}/{o['crop']}/!1200,1200/0/default.jpg"; hi=f"{SIB}{pg}/{o['crop']}/full/0/default.jpg"; tf=f"{WORK}/big/douglas_{pg}.jpg"
            how=f"the holder's own record ({H['acc']}) and its CC0 photograph NMAAHC-2022_21_18_{pg}, cropped to the drawing (IIIF region {o['crop']})"
        else: img,hi,tf=H['img'],H['hi'],f"{WORK}/{H['th']}"; how=f"the holder's own record ({H['acc']})"
        im=Image.open(tf); ar=round(im.size[0]/im.size[1],3)
    assert img not in s and url not in s or src=='nmaahc',('already on site',k)
    rec=open(f'{HERE}/rec/{rk}.txt',encoding='utf8').read(); rsq=sq(rec); srcs=[f'Record ({url}):\n{rec[:8000]}']; ev=[]; wsrc=None
    for x in e['evs']:
        if isinstance(x,str): x=EV[x]
        if x[0]=='R':
            r2=sq(open(f'{HERE}/rec/{REC.get(x[1],x[1])}.txt',encoding='utf8').read())
            if sq(x[2]) not in r2: print('EV-R MISSING',k,x[2][:70]); bad+=1
            ev.append(sq(x[2]))
        elif x[0]=='O':
            txt=oc(x[1]); L=nl(txt)
            if nl(x[2]) not in L: print('EV-O MISSING',k,x[2][:70]); bad+=1; continue
            srcs.append(f"From the archive.org text of The New Negro (1925 printing, archive.org/details/newnegrointerpre00unse): {x[2]}"); ev.append(sq(x[2]))
        else:
            txt=wk(x[1]); i=txt.find(sq(x[2]))
            if i<0: print('EV-W MISSING',k,x[1],'|',x[2][:70]); bad+=1; continue
            wsrc=wsrc or wurl(x[1]); srcs.append(f'From {wurl(x[1])} (fetched 18 Dec 2026):\n'+txt[max(0,i-300):i+len(sq(x[2]))+300]); ev.append(sq(x[2]))
    if len(note.split())>72: print('LONG',k,len(note.split()))
    ss=[x for x in re.split(r'(?<=[.!?])\s',note) if x]
    if len(ss)>5: print('SENTS',k,len(ss))
    for sn in ss:
        if len(sn.split())>27: print('SENT',k,len(sn.split()),sn[:50])
    if re.search(r'beautiful|striking|vivid|viewer|captures|iconic|symboli|stunning|masterpiece|exquisite|remarkable|celebrated|renowned|testament',note,re.I): print('WORD',k)
    w={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':e['dl'],'yearNum':y,'eraBucket':era(y),'graphicForm':'Line & Cut' if mm==PR else '3D Totem & Silhouette' if mm==SC else 'Full-Bleed Color','craftSpec':'','region':o['region'],
       'medium':e['medium'],'subjectShort':SUBJ[e['sj']],'emotionShort':e['emo'],'macroRegion':o['mr'],'macroMedium':mm,'imageUrl':img,'highResUrl':hi,'sourceUrl':url,'museum':o.get('museum',''),
       'iconicScore':e['score'],'searchTags':(e['tags']+', '+t.lower())[:400],'isSeed':True,'audit':'verified','grow':'makers1','mgHint':o.get('mg') or MG[mm],
       'rights':rights,'rightsTier':'free','seeText':see,'labelOnly':True,'ar':ar}
    if o.get('dims'): w['dimensions']=o['dims']
    if o.get('orig'): w['titleOriginal']=o['orig']
    w['auditNote']=("Missing makers, round one, 18 Dec 2026 (from the \"who made it\" search test): chosen by eye. Label details from "+how+'.'
        +(f" The holder's title is {o['orig']}; the English is Claude's." if o.get('orig') else '')
        +(" The date is from Wikidata (Q19883986), which gives 1928; the museum's own page refused the sandbox." if k=='sera_6db1' else '')
        +(" Title and drawing names from the book's own list of illustrations (seen in the museum's photograph of it, and in the archive.org text of a 1925 printing); where two works by Douglas share a name, the book is named in brackets." if src=='nmaahc' else '')
        +(" Wallis left most paintings undated; he painted from 1925 until his death in 1942, so the year used for the timeline is a placing within that span." if artist=='Alfred Wallis' else '')
        +(f" The year used for the timeline ({y}) is a rough placing within the date on the label." if str(y) not in e['dl'] and artist!='Alfred Wallis' else '')
        +" Image looked at larger than a thumbnail.")
    if src=='nmaahc': w['rawImageUrl']=f"https://ids.si.edu/ids/deliveryService?id=NMAAHC-2022_21_18_{o['page']}"; w['crop']=o['crop']
    out.append(w); desc.append({'id':vid,'d':see})
    open(f'{HERE}/w/src/{vid}.txt','w',encoding='utf8').write('\n\n'.join(srcs))
    notes[vid]={'note':note.strip(),'ev':ev,'src':wsrc if not src and not any(x for x in e['evs'] if (EV.get(x) if isinstance(x,str) else x)[0]=='R') else url}
    if APPLY:
        os.makedirs(VIS+'/img',exist_ok=True); t5=Image.open(tf).convert('RGB'); t5.thumbnail((500,500)); t5.save(f'{VIS}/img/{vid}.jpg',quality=88)
json.dump(notes,open(HERE+'/w/notes/m.json','w'),ensure_ascii=False,indent=1)
json.dump(out,open(HERE+'/dry.json','w'),ensure_ascii=False,indent=1)
print(len(out),out[0]['id'],out[-1]['id'],'bad',bad)
if APPLY:
    assert not bad
    d=[w for w in d if w.get('grow')!='makers1']+out; open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    os.makedirs(VIS+'/desc',exist_ok=True)
    with open(VIS+'/desc/makers1.jsonl','w') as f:
        for x in desc: f.write(json.dumps(x,ensure_ascii=False)+'\n')
    print('applied')
