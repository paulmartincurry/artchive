import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import *
APPLY='--apply' in sys.argv
HZ=dict(artist='William Hazlitt',reg='England (London)',mreg='Europe',fame=55,form='Prose',med='Essay')
AD=dict(artist='Joseph Addison',reg='England (London)',mreg='Europe',fame=55,form='Prose',med='Essay (The Spectator)')
HU=dict(artist='David Hume',reg='Scotland (Edinburgh)',mreg='Europe',fame=60,form='Prose',med='Philosophy')
C=[
dict(id=3020,gid=3020,a="Any one who has passed through the regular gradations",cut="Any one who has passed",end="had a very narrow escape.",title='On the Ignorance of the Learned — A Very Narrow Escape',shelf='Art',mood='Dark Humor',hook="Any one who has passed through the regular gradations of a classical education, and is not made a fool by it, may consider himself as having had a very narrow escape.",date='1821',y=1821,ex="From Essay VIII in the first volume of Table Talk (1821); the date is the first volume's, per Wikipedia's article on Table Talk.",src="Table Talk, Project Gutenberg #3020",**HZ),
dict(id=3020,gid=3020,a="Coming forward and seating himself on the ground",cut="Coming forward",end="thou turnest them to little account!",title='The Indian Jugglers — Man, Thou Art a Wonderful Animal',shelf='Art',mood='Sublime',hook="Man, thou art a wonderful animal, and thy ways past finding out!",date='1821',y=1821,ex="The opening of Essay IX in the first volume of Table Talk (1821), on a juggler Hazlitt watched in London; the date is the first volume's, per Wikipedia's article on Table Talk.",src="Table Talk, Project Gutenberg #3020",**HZ),
dict(id=3020,gid=3020,a="It is not easy to write a familiar style",cut="It is not easy",end="the true idiom of the language.",title='On Familiar Style — The Best Word in Common Use',shelf='Art',mood='Resolve',hook="It is not to take the first word that offers, but the best word in common use",date='1822',y=1822,ex="The opening of Essay VIII in the second volume of Table Talk (1822); the date is the second volume's, per Wikipedia's article on Table Talk.",src="Table Talk, Project Gutenberg #3020",**HZ),
dict(id=3020,gid=3020,a="Distant objects please, because",cut="Distant objects please",end="the indistinct and airy colours of fancy.",title='Why Distant Objects Please',shelf='Earth',mood='Yearning',hook="Distant objects please, because, in the first place, they imply an idea of space and magnitude, and because, not being obtruded too close upon the eye, we clothe them with the indistinct and airy colours of fancy.",date='1822',y=1822,ex="The opening sentence of Essay X in the second volume of Table Talk (1822); the date is the second volume's, per Wikipedia's article on Table Talk.",src="Table Talk, Project Gutenberg #3020",**HZ),
dict(id=4705,gid=4705,a="We speak not strictly and philosophically",cut="We speak not strictly",end="to serve and obey them.",title='A Treatise of Human Nature — The Slave of the Passions',shelf='Art',mood='Resolve',hook="Reason is, and ought only to be the slave of the passions, and can never pretend to any other office than to serve and obey them.",date='1739',y=1739,ex="From Book II, Part III, Section III of the Treatise, published in 1739, per Wikipedia's article on the book.",src="A Treatise of Human Nature, Project Gutenberg #4705",**HU),
dict(id=4705,gid=4705,a="For my part, when I enter most intimately",cut="For my part",end="never can observe any thing but the perception.",title='A Treatise of Human Nature — When I Enter into Myself',shelf='Death',mood='Melancholy',hook="I never can catch myself at any time without a perception, and never can observe any thing but the perception.",date='1739',y=1739,ex="From Book I, Part IV, Section VI, Of Personal Identity, published in 1739, per Wikipedia's article on the book.",src="A Treatise of Human Nature, Project Gutenberg #4705",**HU),
dict(id=9662,gid=9662,a="Custom, then, is the great guide of human life",title='An Enquiry Concerning Human Understanding — The Great Guide of Human Life',shelf='Earth',mood='Resolve',hook="Custom, then, is the great guide of human life.",date='1748',y=1748,ex="From Section V of the Enquiry, first published in 1748, per Wikipedia's article on the book.",src="An Enquiry Concerning Human Understanding, Project Gutenberg #9662",**HU),
dict(id=9662,gid=9662,a="When we run over libraries",title='An Enquiry Concerning Human Understanding — Commit It Then to the Flames',shelf='Art',mood='Fury',hook="Commit it then to the flames: for it can contain nothing but sophistry and illusion.",date='1748',y=1748,ex="The closing paragraph of the Enquiry, first published in 1748, per Wikipedia's article on the book; the edition's italics are left off.",src="An Enquiry Concerning Human Understanding, Project Gutenberg #9662",**HU),
dict(id=12030,gid=12030,a="I have always preferred Chearfulness to Mirth",title='The Spectator, No. 381 — Chearfulness and Mirth',shelf='Earth',mood='Sublime',hook="Mirth is like a Flash of Lightning, that breaks thro a Gloom of Clouds, and glitters for a Moment; Chearfulness keeps up a kind of Day-light in the Mind",date='1712',y=1712,ex="Addison's paper of Saturday, 17 May 1712, from Henry Morley's edition, which keeps the paper's capitals and spelling.",src="The Spectator, ed. Henry Morley, Project Gutenberg #12030",**AD),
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
    an=(f"Writing round forty-nine, 8 Dec 2026 (overnight run toward 5,000 writing: essayists). Text cut from {c['src']}, not retyped; the pull quote checked letters-only against it. "+c['ex']+(' Paragraph trimmed to the passage around the pull quote.' if c.get('cut') else ''))
    y=c['y']
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':y,
       'eraBucket':'1920–Now' if y>1920 else ('1800–1920' if y>=1800 else '1650–1800' if y>=1650 else '1400–1650' if y>=1400 else 'Ancient & Medieval'),'colorFamily':COL[c['mood']],'graphicForm':c['form'],'craftSpec':'',
       'searchTags':('literature quote '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':c['mreg'],'macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':full,'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words54','fame':c['fame'],'labelOnly':True}
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); print(lid,c['title'],'|',full[:100])
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
