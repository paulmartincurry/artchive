import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import *
APPLY='--apply' in sys.argv
EM=dict(artist='Ralph Waldo Emerson',reg='United States (Concord, Massachusetts)',mreg='Americas',fame=60,form='Prose',med='Essay')
SW=dict(artist='Jonathan Swift',reg='Ireland (Dublin)',mreg='Europe',fame=60,form='Prose',med='Satire')
C=[
dict(id=623,gid=623,a="Satire is a sort of glass",end="so very few are offended with it.",title='The Battle of the Books — Satire Is a Sort of Glass',shelf='Art',mood='Dark Humor',hook="Satire is a sort of glass wherein beholders do generally discover everybody's face but their own",date='1704',y=1704,ex="From the author's preface to The Battle of the Books, first published in 1704 with A Tale of a Tub, the date the site's other Battle of the Books card carries.",src="The Battle of the Books, Project Gutenberg #623",**SW),
dict(id=2944,gid=2944,a="contradict every thing you said to-day",cut="Is it so bad then",end="To be great is to be misunderstood.",title='Self-Reliance — To Be Great Is to Be Misunderstood',shelf='Art',mood='Resolve',hook="To be great is to be misunderstood.",date='1841',y=1841,ex="From Self-Reliance in Essays: First Series, first published in 1841, per Wikipedia's article on the book.",src="Essays: First Series, Project Gutenberg #2944",**EM),
dict(id=2944,gid=2944,a="Nothing can bring you peace but yourself",cut="Do not believe",end="the triumph of principles.",title='Self-Reliance — Nothing Can Bring You Peace',shelf='Art',mood='Resolve',hook="Nothing can bring you peace but yourself. Nothing can bring you peace but the triumph of principles.",date='1841',y=1841,ex="The closing lines of Self-Reliance in Essays: First Series, first published in 1841, per Wikipedia's article on the book.",src="Essays: First Series, Project Gutenberg #2944",**EM),
dict(id=2944,gid=2944,a="Our life is an apprenticeship to the truth",cut="Our life is an apprenticeship",end="a lower deep opens.",title='Circles — Another Circle Can Be Drawn',shelf='Earth',mood='Sublime',hook="Our life is an apprenticeship to the truth that around every circle another can be drawn",date='1841',y=1841,ex="From Circles in Essays: First Series, first published in 1841, per Wikipedia's article on the book.",src="Essays: First Series, Project Gutenberg #2944",**EM),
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
    full=re.sub(r'^\d+\. ','',full).replace('_','')
    if c.get('cut'): full=full[full.index(c['cut']):]
    if c.get('end'): full=full[:full.index(c['end'])+len(c['end'])]
    full=full.replace('--','—')
    if norm(c['hook']) not in norm(full): print('HOOK NOT IN',c['title']); bad+=1
    if nl(c['hook'])[:50] in SITE: print('REPEAT',c['title']); bad+=1; continue
    k=key(c['title'],c['artist']); assert k not in have,c['title']; have.add(k)
    n0+=1; lid=f'LIT-{n0}'; url=f"https://www.gutenberg.org/ebooks/{c['gid']}"
    an=(f"Writing round fifty-one, 8 Dec 2026 (run toward 5,000 writing: essayists). Text cut from {c['src']}, not retyped; the pull quote checked letters-only against it. "+c['ex']+(' Paragraph trimmed to the passage around the pull quote.' if c.get('cut') else ''))
    y=c['y']
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':y,
       'eraBucket':'1920–Now' if y>1920 else ('1800–1920' if y>=1800 else '1650–1800' if y>=1650 else '1400–1650' if y>=1400 else 'Ancient & Medieval'),'colorFamily':COL[c['mood']],'graphicForm':c['form'],'craftSpec':'',
       'searchTags':('literature quote '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':c['mreg'],'macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':full,'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words56','fame':c['fame'],'labelOnly':True}
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); print(lid,c['title'],'|',full[:100])
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
