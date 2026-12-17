"""Writing from outside Europe and North America, round one (17 Dec 2026). Cuts each text from a
Project Gutenberg file by start and end phrase (never retyped), checks the pull quote letters-only
against the cut and the cut against every writing piece on the site. python3 build.py [--apply] [SHOW]"""
import json,re,sys,os,glob
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.abspath(HERE+'/../../..')
G=os.environ.get('WORLD_G','/home/claude/world/g')   # the fetched Gutenberg .txt files, named <id>.txt
APPLY='--apply' in sys.argv; SHOW='SHOW' in sys.argv
def norm(x): return re.sub(r'[^a-z0-9]','',x.lower())
def nl(x): return re.sub(r'[^a-z]','',x.lower())
_c={}
def load(g):
    if g not in _c:
        t=open(f'{G}/{g}.txt',encoding='utf8').read().replace('\r','')
        a=t.find('*** START OF'); a=t.find('\n',a)+1 if a>=0 else 0; b=t.find('*** END OF'); _c[g]=t[a:b if b>0 else len(t)]
    return _c[g]
def clean(l):
    l=re.sub(r'\[(\d+|[A-Z]{1,2}|Footnote[^\]]*)\]','',l); l=l.replace('_','')
    l=re.sub(r'\s{3,}\d+\s*$','',l)
    return re.sub(r'(?<=\S) {2,}',' ',l).rstrip()
def verse(c):
    L=load(c['g']).split('\n'); st=[k for k,l in enumerate(L) if norm(l).startswith(norm(c['a'])) and k>=c.get('after',0)]
    assert len(st)>=c.get('an',1),('START',c['t'],len(st)); st=st[c.get('an',1)-1]
    if c.get('n'):
        en=st;k=0
        while True:
            if L[en].strip(): k+=1
            if k==c['n']: break
            en+=1
    else:
        en=[k for k in range(st,len(L)) if norm(c['e']) in norm(L[k])]; assert en,('END',c['t']); en=en[c.get('en',1)-1]
    seg=L[st:en+1]
    if c.get('lnl'): seg=[re.sub(r'^(\s*\[Page \d+\])?\s*\d+(?=\s{3})','',x) for x in seg]
    seg=[clean(x) for x in seg]
    if c.get('dl'): seg=[x for x in seg if not re.search(c['dl'],x)]
    seg=['' if re.fullmatch(r'[\s.*]+',x) else x for x in seg]
    if c.get('wrap'):   # an indented run-on line joins the line above
        o=[]
        for l in seg:
            if o and l.strip() and o[-1].strip() and len(l)-len(l.lstrip())>=c['wrap']: o[-1]=o[-1].rstrip()+' '+l.strip()
            else: o.append(l)
        seg=o
    stz=[[]]
    for l in seg:
        if l.strip(): stz[-1].append(l.strip())
        elif stz[-1]: stz.append([])
    stz=[x for x in stz if x]
    if c.get('flat'): stz=[[l for s in stz for l in s]]
    return '\n\n'.join('\n'.join(x) for x in stz)
def prose(c):
    P=[re.sub(r'\s+',' ',clean(p.replace('\n',' '))).strip() for p in re.split(r'\n\s*\n',load(c['g']))]
    P=[p for p in P if p]
    q=norm(c['a']); hit=[i for i,p in enumerate(P) if norm(p).startswith(q)] or [i for i,p in enumerate(P) if q in norm(p)]
    assert hit,('START',c['t']); hi=hit[c.get('an',1)-1]
    full='\n\n'.join(P[hi:hi+c.get('np',1)])
    def loc(ph,end=False,frm=0):
        m=re.compile(r'\W+'.join(map(re.escape,re.findall(r'\w+',ph)))).search(full,frm); assert m,('LOC',c['t'],ph)
        if not end: return m.start()
        e=m.end()
        while e<len(full) and full[e] in '.,;:!?”"\'’)': e+=1
        return e
    if c.get('cs'): full=full[loc(c['cs']):]
    if c.get('ce'): full=full[:loc(c['ce'],True)]
    full=full.strip(); c['_loc']=loc; return full
def fix(t): return t.replace('---','—').replace('--','—')
exec(open(HERE+'/meta.py').read())
C=[]
for f in sorted(glob.glob(HERE+'/I/*.py')): exec(open(f).read())
P=ROOT+'/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
Lw=[w for w in d if w['itemType']!='art' and w.get('grow')!='world1']
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d if w.get('grow')!='world1'}
pal={}
for w in Lw: pal.setdefault(w.get('emotionShort'),w.get('palette'))
SUBJ={'Death':'Skulls & Death','War':'Rebellion & War','God':'Gods & Cosmos','Art':'Mirrors & Gardens','Love':'Mirrors & Gardens','Earth':'Mirrors & Gardens'}
COL={'Dread':'Obsidian & Ink','Melancholy':'Indigo & Prussian','Fury':'Crimson & Rust','Sublime':'Ochre & Gold','Yearning':'Crimson & Rust','Resolve':'Parchment & Bone','Dark Humor':'Verdigris & Forest'}
SITE=' '.join(nl(w.get('hook','')+' '+(w.get('fullText') or '')+' '+(w.get('olderText') or '')) for w in Lw)
def era(y): return '1920–Now' if y>1920 else '1800–1920' if y>=1800 else '1650–1800' if y>=1650 else '1400–1650' if y>=1400 else 'Ancient & Medieval'
n0=max(int(w['id'][4:]) for w in d if w['id'].startswith('LIT-') and w.get('grow')!='world1'); out=[]; bad=0
for c in C:
    m=c['m']
    try:
        if c.get('prose'):
            full=fix(prose(c)); hook=c.get('hook')
            if c.get('hs'): loc=c['_loc']; f0=prose(c); hook=fix(f0[loc(c['hs']):loc(c['he'],True,loc(c['hs']))].rstrip(';:,'))
            hook=hook or full
        else:
            full=fix(verse(c)); fl=full.replace('\n\n','\n').split('\n'); hook=None
            if c.get('hf'):
                j=[i for i,x in enumerate(fl) if norm(x).startswith(norm(c['hf']))][0]; hook='\n'.join(fl[j:j+c.get('hn',2)])
            elif c.get('hlast'): hook='\n'.join(fl[-c['hlast']:])
            else: hook='\n'.join(fl[:c.get('hn',2)])
    except AssertionError as e: print('FAIL',e); bad+=1; continue
    for o,n in c.get('sub',[]): assert o in full,('SUB',c['t'],o); full=full.replace(o,n); hook=hook.replace(o,n)
    hook=c.get('hpre','')+hook.rstrip(',;:—').strip()
    if not all(nl(x) in nl(full) for x in hook.split('…') if len(nl(x))>3): print('HOOK NOT IN',c['t']); bad+=1
    if len(hook)>330: print('HOOK LONG',len(hook),c['t'])
    if nl(hook)[:50] in SITE or nl(full)[:60] in SITE: print('REPEAT',c['t']); bad+=1; continue
    k=key(c['t'],m['artist'])
    if k in have: print('DUP TITLE',c['t']); bad+=1; continue
    have.add(k); n0+=1; lid=f'LIT-{n0}'; url=f"https://www.gutenberg.org/ebooks/{c['g']}"; y=c.get('y',m.get('y')); date=c.get('date',m.get('date'))
    an=(f"Writing from outside Europe and North America, round one, 17 Dec 2026 (from the step-back review). Text cut from {SRC[c['g']]} (Project Gutenberg #{c['g']}) by start and end phrase, not retyped; the pull quote checked letters-only against it and against every writing piece on the site."
        +(' '+c['ex'] if c.get('ex') else '')+(' '+m['ex'] if m.get('ex') else ''))
    r={'id':lid,'itemType':'literature','title':c['t'],'artist':m['artist'],'dateLabel':date,'yearNum':y,'eraBucket':era(y),'colorFamily':COL[c['mood']],'graphicForm':c.get('form',m['form']),
       'searchTags':('literature quote '+m['med'].lower()+' '+m['artist'].lower()+' '+m.get('tags','')+' '+c.get('tags','')).strip(),'region':c.get('reg',m['reg']),'medium':c.get('med',m['med']),
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':m['mreg'],'macroMedium':'Literature & Verse','hook':hook,'excerpt':hook,'fullText':full,
       'imageUrl':'','highResUrl':url,'sourceUrl':url,'museum':'Project Gutenberg','note':'','palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],
       'audit':'verified','grow':'world1','fame':c.get('fame',m['fame']),'labelOnly':True,'auditNote':an}
    tr=c.get('tr',m.get('tr'))
    if tr: r['translator']=tr
    out.append(r)
    if SHOW: print('@@',lid,m['artist'][:20],'|',c['t'],'| lines',len(full.split('\n')),'chars',len(full),'\n   F:',full[:90].replace('\n',' / '),'\n   L:',full[-90:].replace('\n',' / '),'\n   H:',hook.replace('\n',' / '))
print('bad',bad,'new',len(out))
json.dump(out,open(HERE+'/dry.json','w'),ensure_ascii=False,indent=0)
if APPLY:
    assert not bad
    d=[w for w in d if w.get('grow')!='world1']+out
    open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED',out[0]['id'],out[-1]['id'])
