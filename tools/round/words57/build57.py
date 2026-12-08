import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import *
APPLY='--apply' in sys.argv
EM=dict(artist='Ralph Waldo Emerson',reg='United States (Concord, Massachusetts)',mreg='Americas',fame=60,form='Prose',med='Essay')
TH=dict(artist='Henry David Thoreau',reg='United States (Concord, Massachusetts)',mreg='Americas',fame=60,form='Prose',med='Essay')
WD="Walden, first published in 1854, per Wikipedia's article on the book."
C=[
dict(id=1022,gid=1022,a="I wish to speak a word for Nature",end="take care of that.",title='Walking — A Word for Nature',shelf='Earth',mood='Resolve',hook="I wish to speak a word for Nature, for absolute Freedom and Wildness",date='1862',y=1862,ex="The opening of Walking, first published in The Atlantic Monthly in June 1862, a month after Thoreau's death, per Wikipedia's article on the essay.",src="Walking, Project Gutenberg #1022",**TH),
dict(id=1022,gid=1022,a="I have met with but one or two persons",cut="He who sits still",end="the hands of the Infidels.",title='Walking — Every Walk Is a Sort of Crusade',shelf='Earth',mood='Yearning',hook="For every walk is a sort of crusade, preached by some Peter the Hermit in us",date='1862',y=1862,ex="From Walking, first published in The Atlantic Monthly in June 1862, per Wikipedia's article on the essay.",src="Walking, Project Gutenberg #1022",**TH),
dict(id=205,gid=205,a="years run off, buffet the winter through",cut="An afternoon",end="afford to let alone.",title='Walden — Rich in Proportion',shelf='Earth',mood='Resolve',hook="a man is rich in proportion to the number of things which he can afford to let alone",date='1854',y=1854,ex="From Where I Lived, and What I Lived For in "+WD,src="Walden, Project Gutenberg #205",**TH),
dict(id=205,gid=205,a="I find it wholesome to be alone",end="as a dervish in the desert.",title='Walden — So Companionable as Solitude',shelf='Earth',mood='Yearning',hook="I never found the companion that was so companionable as solitude.",date='1854',y=1854,ex="From Solitude in "+WD,src="Walden, Project Gutenberg #205",**TH),
dict(id=205,gid=205,a="luncheon in the Ohio",cut="Yet we think",end="wider than our views of it.",title='Walden — Wider than Our Views',shelf='Earth',mood='Sublime',hook="The universe is wider than our views of it.",date='1854',y=1854,ex="From the Conclusion of "+WD,src="Walden, Project Gutenberg #205",**TH),
dict(id=205,gid=205,a="simply great enough to receive without misgiving",cut="Cultivate poverty",end="keep your thoughts.",title='Walden — Things Do Not Change; We Change',shelf='Earth',mood='Resolve',hook="Things do not change; we change. Sell your clothes and keep your thoughts.",date='1854',y=1854,ex="From the Conclusion of "+WD,src="Walden, Project Gutenberg #205",**TH),
dict(id=205,gid=205,a="Rather than love, than money, than fame",end="I went away hungry from the inhospitable board.",title='Walden — Give Me Truth',shelf='Earth',mood='Resolve',hook="Rather than love, than money, than fame, give me truth.",date='1854',y=1854,ex="From the Conclusion of "+WD,src="Walden, Project Gutenberg #205",**TH),
dict(id=71,gid=71,a="I heartily accept the motto",end="the kind of government which they will have.",title='Civil Disobedience — That Government Is Best',shelf='War',mood='Fury',hook="That government is best which governs least",date='1849',y=1849,ex="The opening of the essay, first published in 1849 as Resistance to Civil Government, per Wikipedia's article on it.",src="On the Duty of Civil Disobedience, Project Gutenberg #71",**TH),
dict(id=16643,gid=16643,a="perfect vacuum",cut="Each age, it is found",end="will not fit this.",title='The American Scholar — Each Age Must Write Its Own Books',shelf='Art',mood='Resolve',hook="Each age, it is found, must write its own books",date='1837',y=1837,ex="From The American Scholar, Emerson's address to the Phi Beta Kappa Society at Cambridge, Massachusetts, delivered on 31 August 1837, per Wikipedia's article on the address. The editor's footnote numbers are left out.",src="Essays (Emerson), Project Gutenberg #16643",**EM),
dict(id=16643,gid=16643,a="Yet hence arises a grave mischief",cut="Meek young men",end="when they wrote these books.",title='The American Scholar — Young Men in Libraries',shelf='Art',mood='Dark Humor',hook="Meek young men grow up in libraries",date='1837',y=1837,ex="From The American Scholar, delivered on 31 August 1837, per Wikipedia's article on the address. The editor's footnote numbers are left out.",src="Essays (Emerson), Project Gutenberg #16643",**EM),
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
    full=re.sub(r'^\d+\. ','',full).replace('_','');full=re.sub(r'\[\d+\]','',full)
    if c.get('cut'): full=full[full.index(c['cut']):]
    if c.get('end'): full=full[:full.index(c['end'])+len(c['end'])]
    full=full.replace('--','—')
    if norm(c['hook']) not in norm(full): print('HOOK NOT IN',c['title']); bad+=1
    if nl(c['hook'])[:50] in SITE: print('REPEAT',c['title']); bad+=1; continue
    k=key(c['title'],c['artist']); assert k not in have,c['title']; have.add(k)
    n0+=1; lid=f'LIT-{n0}'; url=f"https://www.gutenberg.org/ebooks/{c['gid']}"
    an=(f"Writing round fifty-two, 8 Dec 2026 (run toward 5,000 writing: Thoreau and Emerson). Text cut from {c['src']}, not retyped; the pull quote checked letters-only against it. "+c['ex']+(' Paragraph trimmed to the passage around the pull quote.' if c.get('cut') else ''))
    y=c['y']
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':y,
       'eraBucket':'1920–Now' if y>1920 else ('1800–1920' if y>=1800 else '1650–1800' if y>=1650 else '1400–1650' if y>=1400 else 'Ancient & Medieval'),'colorFamily':COL[c['mood']],'graphicForm':c['form'],'craftSpec':'',
       'searchTags':('literature quote '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':c['mreg'],'macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':full,'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words57','fame':c['fame'],'labelOnly':True}
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); print(lid,c['title'],'|',full[:100])
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
