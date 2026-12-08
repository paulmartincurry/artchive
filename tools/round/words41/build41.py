import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import *
APPLY='--apply' in sys.argv
TR=dict(id=5740,artist='Ludwig Wittgenstein',date='1921; English 1922',y=1922,med='Philosophical proposition',reg='Austria',translator='C. K. Ogden, 1922',src='Tractatus Logico-Philosophicus, tr. C. K. Ogden (Kegan Paul, 1922), Project Gutenberg #5740',gid=5740)
LR=dict(id=9105,artist='François de La Rochefoucauld',date='1665; English 1871',y=1665,med='Maxim',reg='France',translator='J. W. Willis Bund and J. Hain Friswell, 1871',src='Reflections; or Sentences and Moral Maxims, tr. J. W. Willis Bund and J. Hain Friswell (1871), Project Gutenberg #9105',gid=9105)
C=[
dict(a='1 The world is everything',title='Tractatus — The World Is Everything That Is the Case',shelf='Earth',mood='Sublime',hook='The world is everything that is the case.',**TR),
dict(a='5.6 The limits of my language',title='Tractatus — The Limits of My Language',shelf='Art',mood='Resolve',hook='The limits of my language mean the limits of my world.',**TR),
dict(a='6.4311 Death is not an event',title='Tractatus — Death Is Not an Event of Life',shelf='Death',mood='Sublime',hook='Death is not an event of life. Death is not lived through.',**TR),
dict(a='6.44 Not how the world is',title='Tractatus — Not How the World Is, but That It Is',shelf='God',mood='Sublime',hook='Not how the world is, is the mystical, but that it is.',**TR),
dict(a='6.52 We feel that even if',title='Tractatus — The Problems of Life Have Still Not Been Touched',shelf='God',mood='Melancholy',hook='We feel that even if all possible scientific questions be answered, the problems of life have still not been touched at all.',**TR),
dict(a='6.54 My propositions are',title='Tractatus — Throw Away the Ladder',shelf='Art',mood='Resolve',hook='He must so to speak throw away the ladder, after he has climbed up on it.',**TR),
dict(a='7 Whereof one cannot speak',title='Tractatus — Whereof One Cannot Speak',shelf='God',mood='Sublime',hook='Whereof one cannot speak, thereof one must be silent.',**TR),
dict(a='76.--There is real love',title='Maxims — Real Love and Real Ghosts',shelf='Love',mood='Dark Humor',hook='There is real love just as there are real ghosts; every person speaks of it, few persons have seen it.',**LR),
dict(a='49.--We are never so happy',title='Maxims — Never So Happy or So Unhappy',shelf='Love',mood='Melancholy',hook='We are never so happy or so unhappy as we suppose.',**LR),
dict(a='93.--Old men delight',title='Maxims — Old Men Delight in Giving Good Advice',shelf='Death',mood='Dark Humor',hook='Old men delight in giving good advice as a consolation for the fact that they can no longer set bad examples.',**LR),
dict(a='38.--We promise according',title='Maxims — We Promise According to Our Hopes',shelf='Love',mood='Dark Humor',hook='We promise according to our hopes; we perform according to our fears.',**LR),
dict(a='31.--If we had no faults',title='Maxims — If We Had No Faults',shelf='Love',mood='Dark Humor',hook='If we had no faults we should not take so much pleasure in noting those of others.',**LR),
dict(a='473.--However rare true love',title='Maxims — Rarer Than True Love',shelf='Love',mood='Yearning',hook='However rare true love is, true friendship is rarer.',**LR),
]
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
L=[w for w in d if w['itemType']!='art']
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
pal={}
for w in L: pal.setdefault(w.get('emotionShort'),w.get('palette'))
SUBJ={'Death':'Skulls & Death','War':'Rebellion & War','God':'Gods & Cosmos','Art':'Mirrors & Gardens','Love':'Mirrors & Gardens','Earth':'Mirrors & Gardens'}
COL={'Dread':'Obsidian & Ink','Melancholy':'Indigo & Prussian','Fury':'Crimson & Rust','Sublime':'Ochre & Gold','Yearning':'Crimson & Rust','Resolve':'Parchment & Bone','Dark Humor':'Verdigris & Forest'}
def nl(x): return re.sub(r'[^a-z]','',x.lower())
SITE=' '.join(nl(w.get('hook','')+' '+w.get('fullText','')) for w in L)
n0=max(int(w['id'][4:]) for w in d if w['id'].startswith('LIT-')); out=[]; bad=0
for c in C:
    P2=paras(load(c['id'])); q=norm(c['a']); hit=[p for p in P2 if norm(p).startswith(q) or q in norm(p)]
    assert hit,c['title']; full=re.sub(r'\s+',' ',hit[0]).strip()
    full=re.sub(r'^[\d.]+(--| )','',full)
    if norm(c['hook']) not in norm(full): print('HOOK NOT IN',c['title']); bad+=1
    if nl(c['hook'])[:50] in SITE: print('REPEAT',c['title']); bad+=1; continue
    k=key(c['title'],c['artist']); assert k not in have,c['title']; have.add(k)
    n0+=1; lid=f'LIT-{n0}'; url=f"https://www.gutenberg.org/ebooks/{c['gid']}"
    m_=re.match(r'\s*([\d.]+)',hit[0]); num=m_.group(1).rstrip('.') if m_ else '?'; print('NUM?',c['title'],repr(hit[0][:60])) if not m_ else None
    an=(f"Writing round thirty-six, 7 Dec 2026 (Paul's writing goal of 5,000: sayings that read modern). Text cut from {c['src']}, not retyped; the pull quote checked letters-only against it. ")
    if c['id']==5740: an+=f"Proposition {num}. Gutenberg gives this book as a TeX source and a PDF; the text was taken from the TeX, with its markup and Ogden's footnote on proposition 1 left out. Ogden's translation was published in London in 1922; the German appeared in 1921 (Wikipedia). "
    else: an+=f"Maxim {num} in this edition. The first edition of the Maximes appeared in 1665 (Wikipedia). "
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':c['y'],
       'eraBucket':'1920–Now' if c['y']>1920 else ('1800–1920' if c['y']>=1800 else '1650–1800' if c['y']>=1650 else '1400–1650'),'colorFamily':COL[c['mood']],'graphicForm':'Aphorism & Treatise','craftSpec':'',
       'searchTags':('literature quote aphorism '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':'Europe','macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':full,'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words41','fame':70 if c['id']==5740 else 62,'labelOnly':True,'translator':c['translator']}
    out.append(r); print(lid,c['title'],'|',full[:90])
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
