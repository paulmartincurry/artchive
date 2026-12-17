# The designer's shelf, round one (17 Dec 2026). From the step-back review: maps and charts, type and lettering, bookplates and
# poster icons were thin (53 maps, 3 type specimens, no bookplates). Picks come from three places, each chosen by eye:
#   C  a Wikimedia Commons file (raw/<key>.txt is its file page; ii.json its confirmed addresses and size)
#   L  a Library of Congress Prints and Photographs item (raw/<key>.txt is its record, flattened)
#   M  a Metropolitan Museum of Art object, Open Access (raw/<key>.txt is its API record, flattened)
# Entries are in I/*.py: E(key, title, maker, date label, year, medium, seeText, tags, note, evidence, subject, mood, score, **overrides).
# Evidence is a list of exact strings: R(text) from the record in raw/, W(article, text) from a fetched Wikipedia article (WORK/wk/).
# The build refuses to apply if any string is missing. Run: python3 build.py [--apply]
import json,re,sys,os,hashlib,urllib.parse
from PIL import Image
APPLY='--apply' in sys.argv
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(HERE+'/../../..')
WORK='/home/claude/shelf'; VIS='/home/claude/vis'
P=ROOT+'/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
sq=lambda t: re.sub(r'\s+',' ',t).strip()
LE,DI,PR,DW='Letterform, Score & Ephemera','Diagram, Cyanotype & Textile','Print & Woodcut','Drawing & Watercolour'
EU,AM,AS,AF='Europe','Americas','Asia','Africa & Middle East'
SUBJ={'MG':'Mirrors & Gardens','GD':'Gods & Cosmos','DB':'Demons & Beasts','SS':'Sea & Storms','RW':'Rebellion & War','BD':'Blades & Duels','SD':'Skulls & Death'}
def wurl(n): return 'https://en.wikipedia.org/wiki/'+urllib.parse.quote(n.replace(' ','_'))
_wk={}
def wk(n):
    if n not in _wk: _wk[n]=sq(open(f'{WORK}/wk/{n}.txt',encoding='utf8').read())
    return _wk[n]
def W(n,t): return ('W',n,t)
def R(t): return ('R',t)
I=[]; D={}
def E(k,title,artist,dl,year,medium,see,tags,note,evs,subj,mood,score,**ov):
    o=dict(D); o.update(ov); I.append(dict(k=k,t=title,artist=artist,dl=dl,y=year,medium=medium,see=see,tags=tags,note=note,evs=evs,sj=subj,emo=mood,score=score,o=o))
ORDER=['maps','type','plates','posters','shows']
G=globals()
for f in ORDER:
    D.clear(); exec(open(f'{HERE}/I/{f}.py',encoding='utf8').read(),G)
picks={x['k']:x for x in json.load(open(HERE+'/picks.json'))}; ii=json.load(open(HERE+'/ii.json'))
ONLY=[e for e in I]
assert len({e['k'] for e in I})==len(I)
miss=[k for k in picks if k not in {e['k'] for e in I}]
if miss: print('NOT YET WRITTEN',len(miss),' '.join(miss))
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
nid=max(int(w['id'].split('-')[1]) for w in d if w['id'].startswith('VAULT'))+1
nk=lambda t,a_: re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a_.lower())
KEYS={nk(w['title'],w.get('artist') or '') for w in d}
LICRE=r'\{\{\s*((?:PD|Pd|pd|CC|Cc|cc-|Flickr-no known|NoC|Licensed-PD|self\|cc|Licence ouverte)[^}\n]*)'
out=[];notes={};desc=[];os.makedirs(HERE+'/w/src',exist_ok=True);os.makedirs(HERE+'/w/notes',exist_ok=True);bad=0
for e in I:
    k=e['k']; o=e['o']; t=e['t']; artist=e['artist']; mm=o['mm']; y=e['y']; note=e['note']; see=e['see']; p=picks[k]; src_=p['src']
    vid=f'VAULT-{nid}'; nid+=1
    raw=open(f'{HERE}/raw/{k}.txt',encoding='utf8').read()
    if src_=='C':
        name=p['f']; ft='File:'+name
        if k not in ii:
            assert not APPLY,('unconfirmed address',k); ii[k]={'url':'https://upload.wikimedia.org/x','thumb':'https://upload.wikimedia.org/x/960px-x','w':2000,'h':2000}
        inf=ii[k]; orig=inf['url'].split('?')[0]; th=(inf.get('thumb') or orig).split('?')[0].replace('thumb.wikimedia.org','upload.wikimedia.org')
        if APPLY:
            un=name.replace(' ','_'); h=hashlib.md5(un.encode()).hexdigest()
            assert orig.startswith(f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/'),ft
            assert inf['w']<=960 or '/960px-' in th,(ft,th)
        if min(inf['w'],inf['h'])<600: print('SMALL',k,inf['w'],inf['h']); bad+=1
        img=th if inf['w']>960 else orig; url='https://commons.wikimedia.org/wiki/'+urllib.parse.quote(ft.replace(' ','_'),safe=':/(),\'!*')
        lic=sorted({sq(x) for x in re.findall(LICRE,raw)}); assert lic,('no licence tag',k)
        assert not re.search(r'\bnc\b|\bnd\b|non-?commercial|fair use',' '.join(lic),re.I),(k,lic)
        rec=f'Commons file: {name}\n'+raw; wh=(inf['w'],inf['h']); tfile=f"{WORK}/th/{int(p['n']):03d}.jpg"
        how=f"its Wikimedia Commons file ({name}; {inf['w']:,} × {inf['h']:,} px), whose page and licence tags were read"
        pic=" The picture is Commons' 960 px rendering and the full-size link is the original file." if inf['w']>960 else " The file is used whole."
        rights=o['rights'].replace('{lic}','; '.join(lic)[:110]); museum=o.get('museum','')
    elif src_=='L':
        assert 'No known restrictions' in raw,k
        url=f"https://www.loc.gov/pictures/item/{p['id']}/"; u0=p['img']; tfile=f"{WORK}/th2/{k}.jpg"; im0=Image.open(tfile); wh=im0.size
        if p.get('crop'):
            x0,y0,x1,y1=p['crop']; iid='service:'+u0.split('/service/')[1][:-4].replace('/',':')
            pc=','.join(f'{v:.2f}' for v in (100*x0/wh[0],100*y0/wh[1],100*(x1-x0)/wh[0],100*(y1-y0)/wh[1]))
            img=orig=f'https://tile.loc.gov/image-services/iiif/{iid}/pct:{pc}/full/0/default.jpg'; wh=(x1-x0,y1-y0)
            pic=" The Library's scan shows the mount and a colour bar; the picture is cut to the sheet through the Library's own image server."
        else: img=orig=u0; pic=" The Library's 1,024 px file is used whole."
        if min(wh)<590: print('SMALL',k,wh); bad+=1
        rec=raw; how=f"the Library of Congress record ({url})"; rights=o['rights']; museum='Library of Congress, Prints and Photographs Division'
    else:
        j=json.load(open(f"{WORK}/met/{p['id']}.json")); assert j['isPublicDomain'],k
        url=j['objectURL']; img=j['primaryImageSmall']; orig=j['primaryImage']; tfile=f"{WORK}/th2/{k}.jpg"; wh=Image.open(tfile).size
        rec=raw; how=f"the Met's own record ({url})"; pic=" The picture is the Met's web file and the full-size link is its original."
        rights='Public domain (The Metropolitan Museum of Art, Open Access, CC0). Free to use.'; museum='The Metropolitan Museum of Art, New York'
        if j.get('dimensions') and not o.get('dims'): o['dims']=j['dimensions']
    assert url not in s and orig not in s,('already on site',k)
    assert nk(t,artist) not in KEYS,(k,t); KEYS.add(nk(t,artist))
    rsq=sq(rec); src=[f'Record ({url}):\n{rec[:7000]}']; ev=[]; wsrc=None
    for x in e['evs']:
        if x[0]=='R':
            if sq(x[1]) not in rsq: print('EV-R MISSING',k,x[1][:70]); bad+=1
            ev.append(sq(x[1]))
        else:
            try: txt=wk(x[1])
            except Exception: print('NO ARTICLE',k,x[1]); bad+=1; continue
            q=txt.find(sq(x[2]))
            if q<0: print('EV-W MISSING',k,x[1],'|',x[2][:70]); bad+=1; continue
            wsrc=wsrc or wurl(x[1]); src.append(f'From {wurl(x[1])} (fetched 17 Dec 2026):\n'+txt[max(0,q-300):q+len(sq(x[2]))+300]); ev.append(sq(x[2]))
    if note and not ev: print('NOTE WITHOUT EVIDENCE',k); bad+=1
    if len(note.split())>72: print('LONG',k,len(note.split()))
    ss=[x for x in re.split(r'(?<=[.!?])\s',note) if x]
    if len(ss)>5: print('SENTS',k,len(ss))
    for sn in ss:
        if len(sn.split())>26: print('SENT',k,len(sn.split()),sn[:50])
    if re.search(r'beautiful|striking|vivid|viewer|captures|iconic|symboli|stunning|masterpiece|exquisite|remarkable|celebrated|renowned|testament|famous',note+see,re.I): print('WORD',k)
    if o.get('died'):
        dy,art=o['died']; assert str(dy) in wk(art),(artist,dy)
    assert rights and '{' not in rights,(k,rights)
    mg=o['mg']
    w={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':e['dl'],'yearNum':y,'eraBucket':era(y),'graphicForm':o.get('gf','Line & Cut'),'craftSpec':'','region':o['region'],
       'medium':e['medium'],'subjectShort':SUBJ[e['sj']],'emotionShort':e['emo'],'macroRegion':o['mr'],'macroMedium':mm,'imageUrl':img,'highResUrl':orig,'sourceUrl':url,'museum':museum,
       'iconicScore':e['score'],'searchTags':(f"{e['tags']}, {o.get('kind','')}, "+t.lower())[:400],'isSeed':True,'audit':'verified','grow':'shelf1','mgHint':mg,
       'rights':rights,'rightsTier':'free','seeText':see,'labelOnly':True,'ar':round(wh[0]/wh[1],3)}
    if o.get('dims'): w['dimensions']=o['dims']
    if o.get('orig'): w['titleOriginal']=o['orig']
    w['auditNote']=("The designer's shelf, round one, 17 Dec 2026: chosen by eye from a contact sheet. Label details from "+how+'.'+pic
        +(f" The holder's title is {o['orig']}; the English is Claude's." if o.get('orig') else '')
        +(f" {o['an']}" if o.get('an') else '')
        +(f" The year used for the timeline ({y}) is a rough placing within the date on the label." if str(y) not in e['dl'] else ''))
    out.append(w); desc.append({'id':vid,'d':see})
    open(f'{HERE}/w/src/{vid}.txt','w',encoding='utf8').write('\n\n'.join(src))
    if note: notes[vid]={'note':note.strip(),'ev':ev,'src':wsrc or url}
    if APPLY:
        t5=Image.open(tfile).convert('RGB')
        if p.get('crop'): t5=t5.crop(tuple(p['crop']))
        t5.thumbnail((500,500)); t5.save(f'{VIS}/img/{vid}.jpg',quality=88)
json.dump(notes,open(HERE+'/w/notes/m.json','w'),ensure_ascii=False,indent=1)
json.dump(out,open(HERE+'/dry.json','w'),ensure_ascii=False,indent=1)
print(len(out),out[0]['id'] if out else '',out[-1]['id'] if out else '','notes',len(notes),'bad',bad)
if APPLY:
    assert not bad and not miss
    d+=out; open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    os.makedirs(VIS+'/desc',exist_ok=True)
    with open(VIS+'/desc/shelf1.jsonl','a') as f:
        for x in desc: f.write(json.dumps(x,ensure_ascii=False)+'\n')
    print('applied')
