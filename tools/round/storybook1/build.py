# Storybook illustration, round one (17 Dec 2026). From the step-back review: Tenniel, Beatrix Potter, Howard Pyle and N. C. Wyeth were
# all at zero. 107 works by 15 makers, every one a Wikimedia Commons file, chosen by eye from about 830 looked at.
# The picks are in I/*.py, one file per maker or group. Each entry is E(pick, title, date label, year, medium, seeText, tags, note,
# evidence, subject, mood, score, context line, overrides). Evidence is a list of exact strings:
#   R(text)          from the Commons file name or file page (cached in raw/<pick>.txt)
#   N(pick, text)    from the holder's own record page (the Nasjonalmuseet, cached in nm/<pick>.txt)
#   W(article, text) from a fetched English Wikipedia article (WORK/wk/<article>.txt)
# or the name of one kept in EV. The build refuses to apply if any string is missing. It writes w/src/<id>.txt and w/notes/m.json
# for tools/notes/apply.py, and sets mgHint for tools/medgroup.py.   Run: python3 build.py [--apply]
import json,re,sys,os,glob,hashlib,urllib.parse
from PIL import Image
APPLY='--apply' in sys.argv
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(HERE+'/../../..')
WORK='/home/claude/story'     # thumbnails (th/), Wikipedia articles (wk/), ii.json: point at wherever they are
VIS='/home/claude/vis'
P=ROOT+'/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
sq=lambda t: re.sub(r'\s+',' ',t).strip()
PA,PH,CO,SC,TX,DW,PR='Painting','Photograph & Film','Craft & Object','Sculpture & Metalwork','Diagram, Cyanotype & Textile','Drawing & Watercolour','Print & Woodcut'
MG={PA:'Painting',DW:'Drawing & Watercolour',PR:'Print'}
EU,AM='Europe','Americas'
SUBJ={'MG':'Mirrors & Gardens','GD':'Gods & Cosmos','DB':'Demons & Beasts','SS':'Sea & Storms','RW':'Rebellion & War','BD':'Blades & Duels'}
DIED={'John Tenniel':1914,'Beatrix Potter':1943,'Howard Pyle':1911,'N. C. Wyeth':1945,'Kate Greenaway':1901,'Jessie Willcox Smith':1935,'Elizabeth Shippen Green':1954,
      'W. W. Denslow':1915,'John R. Neill':1943,'Theodor Kittelsen':1914,'W. Heath Robinson':1944,'Warwick Goble':1943,'Elsa Beskow':1953,'Randolph Caldecott':1886,'Walter Crane':1915}
def wurl(n): return 'https://en.wikipedia.org/wiki/'+urllib.parse.quote(n.replace(' ','_'))
_wk={}
def wk(n):
    if n not in _wk: _wk[n]=sq(open(f'{WORK}/wk/{n}.txt',encoding='utf8').read())
    return _wk[n]
def W(n,t): return ('W',n,t)
def R(t): return ('R',t)
def N(i,t): return ('N',i,t)
EV={}; I=[]; D={}
def E(i,title,dl,year,medium,see,tags,note,evs,subj,mood,score,ctx='',ov=None):
    o=dict(D); o.update(ov or {}); return dict(i=i,t=title,dl=dl,y=year,medium=medium,see=see,tags=tags,note=note,evs=evs,sj=subj,emo=mood,score=score,ctx=ctx,**{'o':o})
ORDER=['tenniel','potter','pyle','wyeth','three','denslow_neill','kittelsen','rest']
G=globals()
for f in ORDER: exec(open(f'{HERE}/I/{f}.py',encoding='utf8').read(),G)
picks={x['i']:x for x in json.load(open(HERE+'/picks.json'))}; ii=json.load(open(HERE+'/ii.json'))
assert len(I)==len(picks)==len({e['i'] for e in I}),(len(I),len(picks))
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
nid=max(int(w['id'].split('-')[1]) for w in d if w['id'].startswith('VAULT'))+1
nk=lambda t,a_: re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a_.lower())
KEYS={nk(w['title'],w.get('artist') or '') for w in d}
LICRE=r'\{\{\s*((?:PD|Pd|pd|CC|Cc|cc-|Flickr-no known|NoC|Licensed-PD)[^}\n]*)'
out=[];notes={};desc=[];os.makedirs(HERE+'/w/src',exist_ok=True);os.makedirs(HERE+'/w/notes',exist_ok=True);bad=0
for e in I:
    ref=e['i']; o=e['o']; t=e['t']; artist=o['artist']; mm=o['mm']; y=e['y']; note=e['note']; see=e['see']
    vid=f'VAULT-{nid}'; nid+=1
    ft=picks[ref]['t']; name=ft[5:]
    if str(ref) not in ii:   # not yet confirmed by imageinfo: derive, and refuse to apply
        assert not APPLY,('unconfirmed address',ref); _u=name.replace(' ','_'); _h=hashlib.md5(_u.encode()).hexdigest(); _q=urllib.parse.quote(_u)
        ii[str(ref)]={'url':f'https://upload.wikimedia.org/wikipedia/commons/{_h[0]}/{_h[:2]}/{_q}','thumb':f'https://upload.wikimedia.org/wikipedia/commons/thumb/{_h[0]}/{_h[:2]}/{_q}/960px-{_q}','w':picks[ref]['w'],'h':picks[ref]['h']}
    inf=ii[str(ref)]; orig=inf['url'].split('?')[0]
    th=inf['thumb'].split('?')[0].replace('thumb.wikimedia.org','upload.wikimedia.org')
    un=name.replace(' ','_'); h=hashlib.md5(un.encode()).hexdigest()
    assert orig.startswith(f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/'),ft
    assert inf['w']<=960 or '/960px-' in th,(ft,th)
    assert min(inf['w'],inf['h'])>=600,(ft,inf['w'],inf['h'])
    img=th if inf['w']>960 else orig; url='https://commons.wikimedia.org/wiki/'+urllib.parse.quote(ft.replace(' ','_'),safe=':/(),\'!*')
    assert url not in s and orig not in s,('already on site',ref)
    assert nk(t,artist) not in KEYS,(ref,t); KEYS.add(nk(t,artist))
    raw=open(f'{HERE}/raw/{ref}.txt',encoding='utf8').read()
    lic=sorted({sq(x) for x in re.findall(LICRE,raw)}); assert lic,('no licence tag',ref)
    assert not re.search(r'\bnc\b|\bnd\b|non-?commercial|fair use',' '.join(lic),re.I),(ref,lic)
    rec=f'Commons file: {name}\n'+raw; rsq=sq(rec); src=[f'Record ({url}):\n{rec}']; ev=[]; nsrc=None; wsrc=None
    for x in e['evs']:
        if isinstance(x,str): x=EV[x]
        if x[0]=='R':
            if sq(x[1]) not in rsq: print('EV-R MISSING',ref,x[1][:70]); bad+=1
            ev.append(sq(x[1]))
        elif x[0]=='N':
            txt=sq(open(f'{HERE}/nm/{x[1]}.txt',encoding='utf8').read()); k=txt.find(sq(x[2])); nu=txt.split(' ')[0]
            if k<0: print('EV-N MISSING',ref,x[2][:70]); bad+=1; continue
            if not nsrc: nsrc=nu; src.append(f"The holder's record ({nu}, fetched 17 Dec 2026):\n"+txt[len(nu)+1:][:6000])
            ev.append(sq(x[2]))
        else:
            txt=wk(x[1]); k=txt.find(sq(x[2]))
            if k<0: print('EV-W MISSING',ref,x[1],'|',x[2][:70]); bad+=1; continue
            wsrc=wsrc or wurl(x[1]); src.append(f'From {wurl(x[1])} (fetched 17 Dec 2026):\n'+txt[max(0,k-300):k+len(sq(x[2]))+300]); ev.append(sq(x[2]))
    if len(note.split())>72: print('LONG',ref,len(note.split()))
    ss=[x for x in re.split(r'(?<=[.!?])\s',note) if x]
    if len(ss)>5: print('SENTS',ref,len(ss))
    for sn in ss:
        if len(sn.split())>26: print('SENT',ref,len(sn.split()),sn[:50])
    if re.search(r'beautiful|striking|vivid|viewer|captures|iconic|symboli|stunning|masterpiece|exquisite|remarkable|celebrated|renowned|testament',note+see,re.I): print('WORD',ref)
    dy=DIED[artist]; assert str(dy) in wk(artist),(artist,dy)
    rights=o.get('rights') or f"Public domain: {artist} died in {dy} and the work dates from {e['dl'].lower() if e['dl'][0] in 'AB' else e['dl']} (Wikimedia Commons: {'; '.join(lic)[:120]}). Free to use."
    w={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':e['dl'],'yearNum':y,'eraBucket':era(y),'graphicForm':'Line & Cut' if mm==PR else 'Full-Bleed Color','craftSpec':'','region':o['region'],
       'medium':e['medium'],'subjectShort':SUBJ[e['sj']],'emotionShort':e['emo'],'macroRegion':o['mr'],'macroMedium':mm,'imageUrl':img,'highResUrl':orig,'sourceUrl':url,'museum':o.get('museum',''),
       'iconicScore':e['score'],'searchTags':(f"{e['tags']}, illustration, illustrator, "+("storybook, children's book illustration, picture book, " if e['ctx'] or re.search(r"children's book|fairy tale|nursery rhyme|picture book",e['tags']) else '')+t.lower())[:400],'isSeed':True,'audit':'verified','grow':'storybook1','mgHint':o.get('mg') or MG[mm],
       'rights':rights,'rightsTier':'free','seeText':see,'labelOnly':True,'ar':round(inf['w']/inf['h'],3)}
    if o.get('dims'): w['dimensions']=o['dims']
    if o.get('orig'): w['titleOriginal']=o['orig']
    w['auditNote']=("Storybook illustration, round one, 17 Dec 2026: chosen by eye. Label details from its Wikimedia Commons file ("+name+f"; {inf['w']:,} × {inf['h']:,} px), whose page and licence tags were read"
        +(f", and from the holder's own record ({nsrc})" if nsrc else '')+'.'
        +(f" {e['ctx']}." if e['ctx'] else '')
        +(" The picture is Commons' 960 px rendering and the full-size link is the original file." if inf['w']>960 else " The file is used whole.")
        +(f" The holder's title is {o['orig']}; the English is the holder's or Claude's." if o.get('orig') else '')
        +(f" The year used for the timeline ({y}) is a rough placing within the date on the label." if str(y) not in e['dl'] else '')
        +" Where the picture has no title of its own, the title describes it and names the book in brackets. Image looked at larger than a thumbnail.")
    out.append(w); desc.append({'id':vid,'d':see})
    open(f'{HERE}/w/src/{vid}.txt','w',encoding='utf8').write('\n\n'.join(src))
    notes[vid]={'note':note.strip(),'ev':ev,'src':nsrc or wsrc or url}
    if APPLY:
        t5=Image.open(f"{WORK}/th/{hashlib.md5(ft.encode()).hexdigest()}.jpg").convert('RGB'); t5.thumbnail((500,500)); t5.save(f'{VIS}/img/{vid}.jpg',quality=88)
json.dump(notes,open(HERE+'/w/notes/m.json','w'),ensure_ascii=False,indent=1)
json.dump(out,open(HERE+'/dry.json','w'),ensure_ascii=False,indent=1)
print(len(out),out[0]['id'],out[-1]['id'],'bad',bad)
if APPLY:
    assert not bad
    d+=out; open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    os.makedirs(VIS+'/desc',exist_ok=True)
    with open(VIS+'/desc/storybook1.jsonl','a') as f:
        for x in desc: f.write(json.dumps(x,ensure_ascii=False)+'\n')
    print('applied')
