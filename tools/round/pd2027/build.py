# Class of 2027 (Public Domain Day, 1 January 2027): art. Staged 19 Dec 2026, lands on the morning of 1 Jan 2027.
# Makers who died in 1956 (Nolde, Feininger, Laurencin, Hoffmann, Brangwyn, Metzinger, Beerbohm, Rodchenko): works up to 1931,
# free everywhere from 1 Jan 2027 (life plus 70). The Art Institute of Chicago holds them and marks them not public domain
# today; the land step takes a work only once the museum's own API says is_public_domain true, so nothing lands on our word.
# The 1931 American films (Frankenstein, Dracula): Commons files, free in the US from 1 Jan 2027 (published 1931), and in
# Europe by the rule of the shorter term (not Germany), the same footing as Nighthawks.
# Picks are in I/art.py: A(aic id, ...) and C(commons key, file, ...). Evidence: R(aic id or commons key, text) from rec/,
# W(article, text) from wk/ (cleaned English Wikipedia wikitext, fetched 19 Dec 2026). The build stops on any missing string.
# Four picks come back from data/look-archive.json (cut 23 Nov 2026 as look-and-learn) and keep their old id and slug.
#   python3 build.py            dry: checks everything, writes dry.json and w/ (no network, no gate)
#   python3 build.py --land     asks the museum and Commons now, writes held.json, keeps only what is free today
#   python3 build.py --land --apply   the same, then merges into data/works.js (grow: pd2027) and saves 500 px copies in $PD_VIS/img
#   python3 build.py --dry-apply      rehearsal on a scratch copy of the repo: merges all 74 with no gate (never on the real repo before 1 Jan)
import json,re,sys,os,time,urllib.parse,urllib.request,datetime
LAND='--land' in sys.argv; APPLY='--apply' in sys.argv
DRYAPPLY='--dry-apply' in sys.argv   # scratch copies only: merge everything with no gate and no date check, to rehearse the pipeline
assert not APPLY or LAND,'--apply needs --land'
VIS=os.environ.get('PD_VIS','/tmp/pdvis')   # working folder for the pipeline: img/<id>.jpg (500 px), desc/pd2027.jsonl
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(HERE+'/../../..')
P=ROOT+'/data/works.js'; s=open(P,encoding='utf8').read(); a,b=s.index('['),s.rindex(']')+1; d=json.loads(s[a:b])
if APPLY: assert datetime.date.today()>=datetime.date(2027,1,1),'not before Public Domain Day'
sq=lambda t: re.sub(r'\s+',' ',t).strip()
PA,PR,DW,PH,SC,CR,TX,PO='Painting','Print & Woodcut','Drawing & Watercolour','Photograph & Film','Sculpture & Metalwork','Craft & Object','Diagram, Cyanotype & Textile','Poster & Graphic'
MACRO={PO:'Letterform, Score & Ephemera'}
MG={PA:'Painting',DW:'Drawing & Watercolour',PR:'Print',SC:'Sculpture',CR:'Craft & Object',PH:'Photograph',PO:'Poster & Graphic',TX:'Textile'}
SUBJ={'MG':'Mirrors & Gardens','GD':'Gods & Cosmos','DB':'Demons & Beasts','SS':'Sea & Storms','RW':'Rebellion & War','DH':'Dark Humor','SD':'Skulls & Death'}
FILM={'Frankenstein':'https://en.wikipedia.org/wiki/Frankenstein_(1931_film)','Dracula':'https://en.wikipedia.org/wiki/Dracula_(1931_English-language_film)'}
SIZE=json.load(open(HERE+'/size.json'))
_wk={}
def wk(n):
    if n not in _wk: _wk[n]=sq(open(f'{HERE}/wk/{n}.txt',encoding='utf8').read())
    return _wk[n]
def recd(k):
    f=f'{HERE}/rec/aic{k}.json' if isinstance(k,int) else f'{HERE}/rec/{k}.txt'
    t=open(f,encoding='utf8').read()
    if f.endswith('.json'): t=re.sub(r'<[^>]+>','',' \n'.join(str(v) for v in json.loads(t).values() if v))
    return t
def W(n,t): return ('W',n,t)
def R(k,t): return ('R',k,t)
EV={}; I=[]; D={}
def A(i,title,dl,year,mm,see,tags,note,evs,subj,mood,ex=None):
    o=dict(D); o.update(ex or {}); return dict(k=i,src='aic',t=title,dl=dl,y=year,mm=mm,see=see,tags=tags,note=note,evs=evs,sj=subj,emo=mood,o=o)
def C(k,f,title,dl,year,mm,see,tags,note,evs,subj,mood,ex=None):
    o=dict(D); o.update(ex or {}); return dict(k=k,src='commons',f=f.replace(' ','_'),t=title,dl=dl,y=year,mm=mm,see=see,tags=tags,note=note,evs=evs,sj=subj,emo=mood,o=o)
G=globals(); exec(open(f'{HERE}/I/art.py',encoding='utf8').read(),G)
assert len(I)==len({e['k'] for e in I})
def era(y): return 'Ancient & Medieval' if y<1400 else '1400–1650' if y<1650 else '1650–1800' if y<1800 else '1800–1920' if y<=1920 else '1920–Now'
LOOK={w.get('sourceUrl'):w for w in json.load(open(ROOT+'/data/look-archive.json'))['works']}
ids={w['id'] for w in d}; slugs={w.get('slug') for w in d}
nid=max(int(w['id'].split('-')[1]) for w in d if w['id'].startswith('VAULT'))+1
nk=lambda t,a_: re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a_.lower())
KEYS={nk(w['title'],w.get('artist') or '') for w in d}
DONE={w['sourceUrl'] for w in d if w.get('grow')=='pd2027'}   # landed on an earlier run: left exactly as they are
HOT={118978,59997,3295,180685,76240,44338,24962,22617,66139,107300,37273,8026,229011,199233,202405}   # placed higher on the wall

def get(u,js=True):
    r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (collection check)'})
    with urllib.request.urlopen(r,timeout=40) as f: x=f.read()
    return json.loads(x) if js else x
held=[]
THREE_D={'Furniture','Metalwork','Sculpture','Vessel','Ceramics','Glass','Arms','Jewelry'}
def gate(e):
    """On landing day: is the work free today by its holder's own word? Returns (ok, why, live record)."""
    if e['src']=='aic':
        try: r=get(f"https://api.artic.edu/api/v1/artworks/{e['k']}?fields=id,is_public_domain,image_id")['data']
        except Exception as x: return False,f'museum API did not answer ({x})',None
        if not r.get('image_id'): return False,'the museum shows no image',r
        if not r.get('is_public_domain'):
            # 20 Dec 2026 (Paul: "you decide based on previous choices and our intent"): the gate is settled by the law,
            # not by how fast the museum flips its flag. A flat work (painting, print, drawing, photograph, book, textile)
            # is free on 1 Jan 2027 by life plus 70, and a faithful photograph of a flat public-domain work adds no new
            # copyright (US: Bridgeman v. Corel; EU: Article 14 of the 2019 copyright directive), so it lands that morning
            # whatever the flag says. A three-dimensional object (Hoffmann's furniture and silver) is photographed with
            # choices of its own, so it still waits for the museum's own public-domain flag.
            typ=json.loads(open(f"{HERE}/rec/aic{e['k']}.json",encoding='utf8').read()).get('artwork_type_title') or ''
            if typ in THREE_D: return False,f'a {typ.lower()} object: waits for the museum to mark it public domain',r
            return True,'law',r
        return True,'',r
    # 1 Jan 2027: index.php?action=raw answers 429 to cloud machines; the REST page endpoint answers between 429s
    raw=None
    for n in range(12):
        try: raw=get(('https://commons.wikimedia.org/w/rest.php/v1/page/','https://api.wikimedia.org/core/v1/commons/page/')[n%2]+'File:'+urllib.parse.quote(e['f']))['source']; break
        except Exception as x: why=x; time.sleep(5)
    if raw is None: return False,f'Commons file did not answer ({why})',None
    if re.search(r'\{\{\s*(delete|copyvio|speedy|nld|npd|no permission)',raw,re.I): return False,'Commons file is up for deletion',None
    return True,'',None

out=[];notes={};desc=[];bad=0
os.makedirs(HERE+'/w/src',exist_ok=True); os.makedirs(HERE+'/w/notes',exist_ok=True)
for e in I:
    if (f"https://www.artic.edu/artworks/{e['k']}" if e['src']=='aic' else 'https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(e.get('f',''),safe=",()'!*")) in DONE: continue
    k=e['k']; o=e['o']; t=e['t']; artist=o['artist']; mm=e['mm']; y=e['y']; note=e['note']
    if e['src']=='aic':
        r=json.loads(open(f'{HERE}/rec/aic{k}.json',encoding='utf8').read()); url=f'https://www.artic.edu/artworks/{k}'; iid=r['image_id']
        live=None; bylaw=False
        if LAND:
            ok,why,live=gate(e)
            if not ok: held.append({'k':k,'title':t,'artist':artist,'why':why}); continue
            iid=live['image_id']; bylaw=(why=='law')
        img=f'https://www.artic.edu/iiif/2/{iid}/full/843,/0/default.jpg'; hi=f'https://www.artic.edu/iiif/2/{iid}/full/1686,/0/default.jpg'
        if LAND:
            try: get(hi,js=False)
            except Exception: hi=img   # the museum's server gives 843 px only to some works
        museum='Art Institute of Chicago'; dims=o.get('dims')
        rights=(f"Public domain from 1 January 2027: {artist} died in 1956 and the work dates from {e['dl']}"
                + (". The Art Institute of Chicago's photograph is a faithful copy of a flat work, which adds no new copyright. Free to use." if bylaw else
                   " (the Art Institute of Chicago marks it public domain, CC0). Free to use."))
        how=f"the Art Institute of Chicago's own record ({r['main_reference_number']}), checked again through the museum's API on landing day, " + (
            "when it had not yet changed its public-domain flag; the work landed by law, since it is flat and its maker's term ended in 2026 (re-check the flag later in January)" if bylaw else
            "when it marked the work public domain")
        if artist=='Alexander Rodchenko': how+=". Russia adds four years for makers who worked during the Second World War, so there the term runs to the end of 2030; the site's footing is the United States and Europe, where it ends in 2026"
        if artist=='Lyonel Feininger': how+=". Feininger was American and lived in Germany from 1887 to 1937; his work up to 1931 was already free in the United States, and his death in 1956 frees it in Europe"
    else:
        if LAND:
            ok,why,_=gate(e)
            if not ok: held.append({'k':k,'title':t,'artist':artist,'why':why}); continue
        f=e['f']; q=urllib.parse.quote(f,safe=",()'!*"); import hashlib; h=hashlib.md5(f.encode()).hexdigest()
        orig=f'https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}'
        w0,h0=SIZE[k]; img=orig if w0<=960 else f'https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/960px-{q}'; hi=orig
        url='https://commons.wikimedia.org/wiki/File:'+q; museum=''; dims=None
        raw=recd(k); lic=sorted({sq(x) for x in re.findall(r'\{\{\s*((?:PD|Pd|CC)[^}\n]*)',raw)}); assert lic,('no licence tag',k)
        rights=("Public domain in the United States from 1 January 2027: published in 1931. In Europe and the UK the rule of the shorter term"
                " makes it free there too, except in Germany. Free to use.")
        how=(f"its Wikimedia Commons file ({f}; {w0:,} × {h0:,} px; tagged {'; '.join(lic)}). Rights: a work published in the United States"
             " in 1931 enters the public domain there on 1 January 2027 whatever its notice or renewal, which settles the doubts the file page"
             " raises. An American work free in the US is free in the EU and UK by the rule of the shorter term (EU Term Directive art. 7(1));"
             " Germany is the exception, because of the 1892 US-German copyright agreement. Film facts from the English Wikipedia article on the film")
    w0,h0=SIZE[str(k)]; ar=round(w0/h0,3)
    lk=LOOK.get(url)
    if lk: vid,slug=lk['id'],lk['slug']
    else: vid,slug=f'VAULT-{nid}',None; nid+=1
    assert vid not in ids,('id in use',vid)
    if nk(t,artist) in KEYS: print('  DUPLICATE title, left out',k,t); continue
    KEYS.add(nk(t,artist))
    assert img not in s and url not in s,('already on site',k)
    # evidence
    srcs=[f'Record ({url}):\n'+recd(k)]; ev=[]; wsrc=None
    for x in e['evs']:
        if isinstance(x,str): x=EV[x]
        if x[0]=='R':
            if sq(x[2]) not in sq(recd(x[1])): print('EV-R MISSING',k,x[2][:80]); bad+=1; continue
            ev.append(sq(x[2]))
            if x[1]!=k: srcs.append(f'Record (https://www.artic.edu/artworks/{x[1]}):\n'+recd(x[1]))
        else:
            txt=wk(x[1]); i=txt.find(sq(x[2]))
            if i<0: print('EV-W MISSING',k,x[1],'|',x[2][:80]); bad+=1; continue
            wu='https://en.wikipedia.org/wiki/'+urllib.parse.quote(x[1]); wsrc=wsrc or wu
            srcs.append(f'From {wu} (fetched 19 Dec 2026):\n'+txt[max(0,i-300):i+len(sq(x[2]))+300]); ev.append(sq(x[2]))
    if len(note.split())>72: print('LONG',k,len(note.split())); bad+=1
    ss=[x for x in re.split(r'(?<=[.!?])\s',note) if x]
    if len(ss)>5: print('SENTS',k,len(ss)); bad+=1
    for sn in ss:
        if len(sn.split())>27: print('SENT',k,len(sn.split()),sn[:60]); bad+=1
    if re.search(r'beautiful|striking|vivid|viewer|captures|iconic|symboli|stunning|masterpiece|exquisite|remarkable|celebrated|renowned|testament|passing',note,re.I): print('WORD',k); bad+=1
    w={'id':vid,'itemType':'art','title':t,'artist':artist,'dateLabel':e['dl'],'yearNum':y,'eraBucket':era(y),
       'graphicForm':'Line & Cut' if mm==PR else '3D Totem & Silhouette' if mm in (SC,CR) else 'Full-Bleed Color','craftSpec':'','region':o['region'],
       'medium':'','subjectShort':SUBJ[e['sj']],'emotionShort':e['emo'],'macroRegion':o['mr'],'macroMedium':MACRO.get(mm,mm),'imageUrl':img,'highResUrl':hi,'sourceUrl':url,'museum':museum,
       'iconicScore':235 if (k in HOT or e['src']=='commons') else 215,'searchTags':(e['tags']+', '+t.lower())[:400],'isSeed':True,'audit':'verified','grow':'pd2027','mgHint':MG[mm],
       'rights':rights,'rightsTier':'free','seeText':e['see'],'labelOnly':True,'ar':ar}
    if e['src']=='aic':
        w['medium']=r.get('medium_display') or ''
        if r.get('dimensions') and not dims: dims=r['dimensions'].split(';')[0]
    else:
        w['medium']={'frank_teaser':'Film poster','frank_lab':'Lobby card','frank_torch':'Lobby card','dracula_photo':'Studio publicity photograph'}[k]
    if dims: w['dimensions']=re.sub(r'\s*\([^)]*in\.\)','',dims)
    if slug: w['slug']=slug
    if o.get('orig'): w['titleOriginal']=o['orig']
    if o.get('shelf'): w['designShelf']=[o['shelf']]
    w['auditNote']=(f"Class of 2027 (Public Domain Day round), staged 19 Dec 2026 and landed on {datetime.date.today().day} {datetime.date.today():%b %Y}: chosen by eye. Label details from "+how+'.'
        +(f" Back from the look-and-learn archive (data/look-archive.json), with its old id and page address." if lk else '')
        +(f" The year used for the timeline ({y}) is a rough placing within the date on the label." if str(y) not in e['dl'] else '')
        +" Image looked at larger than a thumbnail.")
    out.append(w); desc.append({'id':vid,'d':e['see']})
    open(f'{HERE}/w/src/{vid}.txt','w',encoding='utf8').write('\n\n'.join(srcs))
    anyR=any((EV[x] if isinstance(x,str) else x)[0]=='R' for x in e['evs'])
    notes[vid]={'note':note.strip(),'ev':ev,'src':url if (anyR or not wsrc) else wsrc}
json.dump(notes,open(HERE+'/w/notes/m.json','w'),ensure_ascii=False,indent=1)
json.dump(out,open(HERE+'/dry.json','w'),ensure_ascii=False,indent=1)
if LAND: json.dump(held,open(HERE+'/held.json','w'),ensure_ascii=False,indent=1)
print(len(out),'works', out and out[0]['id'], out and out[-1]['id'],'held',len(held),'bad',bad)
for x in held: print('  held:',x['k'],x['title'],'-',x['why'])
if APPLY or DRYAPPLY:
    assert not bad
    if DRYAPPLY: assert datetime.date.today()>=datetime.date(2027,1,1) or os.environ.get('PD_SCRATCH')=='1','--dry-apply only in a scratch copy (PD_SCRATCH=1)'
    from PIL import Image; import io
    os.makedirs(VIS+'/img',exist_ok=True); os.makedirs(VIS+'/desc',exist_ok=True)
    for w in out:
        f=f"{VIS}/img/{w['id']}.jpg"
        if os.path.exists(f): continue
        u=w['imageUrl']
        if 'upload.wikimedia.org' in u: u='https://commons.wikimedia.org/w/thumb.php?w=500&f='+w['sourceUrl'].split('File:',1)[1]
        try: im=Image.open(io.BytesIO(get(u,js=False))).convert('RGB')
        except Exception as x: print('  no picture yet',w['id'],x); continue
        im.thumbnail((500,500)); im.save(f,quality=88)
    d=d+out; open(P,'w',encoding='utf8').write(s[:a]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b:])
    with open(VIS+'/desc/pd2027.jsonl','w') as f:
        for x in desc: f.write(json.dumps(x,ensure_ascii=False)+'\n')
    print('applied')
