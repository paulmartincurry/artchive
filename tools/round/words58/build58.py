import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import *
APPLY='--apply' in sys.argv
EM=dict(artist='Ralph Waldo Emerson',reg='United States (Concord, Massachusetts)',mreg='Americas',fame=60,form='Prose',med='Essay')
TH=dict(artist='Henry David Thoreau',reg='United States (Concord, Massachusetts)',mreg='Americas',fame=60,form='Prose',med='Essay')
MO=dict(artist='Michel de Montaigne',reg='France (Périgord)',mreg='Europe',fame=60,form='Prose',med='Essay',translator='Charles Cotton')
SS="Society and Solitude, first published in 1870, per Wikipedia's article on the book."
CL="The Conduct of Life, first published in 1860, per Wikipedia's article on the book."
EF="Essays: First Series, first published in 1841, per Wikipedia's article on the book."
WD="Walden, first published in 1854, per Wikipedia's article on the book."
CC="Cape Cod, published in 1865 after Thoreau's death, per Wikipedia's article on the book."
MT=" Charles Cotton's English (1685–86) as revised by W. Carew Hazlitt; the editor's bracketed notes are left out."
C=[
dict(id=69258,gid=69258,a="Gibraltar may be strong",cut="Gibraltar may be strong",end="knowledge, utility.",title='Civilization — Hitch Your Wagon to a Star',shelf='Art',mood='Resolve',hook="Hitch your wagon to a star.",date='1870',y=1870,ex="From Civilization in "+SS,src="Society and Solitude, Project Gutenberg #69258",**EM),
dict(id=69258,gid=69258,a="whoever can speak can sing",end="Heaven and Hell.",title='Eloquence — We Boil at Different Degrees',shelf='Art',mood='Dark Humor',hook="Our temperaments differ in capacity of heat, or, we boil at different degrees.",date='1870',y=1870,ex="From Eloquence in "+SS,src="Society and Solitude, Project Gutenberg #69258",**EM),
dict(id=39827,gid=39827,a="Shallow men believe in luck",end="rule, and weight.",title='Worship — Shallow Men Believe in Luck',shelf='God',mood='Resolve',hook="Shallow men believe in luck, believe in circumstances",date='1860',y=1860,ex="From Worship in "+CL,src="The Conduct of Life, Project Gutenberg #39827",**EM),
dict(id=39827,gid=39827,a="Beauty without grace is the hook",cut="And yet",end="Beauty, without expression, tires.",title='Beauty — The Hook without the Bait',shelf='Love',mood='Yearning',hook="Beauty without grace is the hook without the bait.",date='1860',y=1860,ex="From Beauty in "+CL+" Paragraph trimmed to the passage around the pull quote.",src="The Conduct of Life, Project Gutenberg #39827",**EM),
dict(id=39827,gid=39827,a="Our chief want in life",cut="Our chief want",end="It is the only real society.",title='Considerations by the Way — Our Chief Want',shelf='Love',mood='Resolve',hook="Our chief want in life, is, somebody who shall make us do what we can. This is the service of a friend.",date='1860',y=1860,ex="From Considerations by the Way in "+CL,src="The Conduct of Life, Project Gutenberg #39827",**EM),
dict(id=2944,gid=2944,a="thousand forests is in one acorn",cut="A man is the whole encyclopaedia",end="the manifold world.",title='History — A Thousand Forests in One Acorn',shelf='Earth',mood='Sublime',hook="The creation of a thousand forests is in one acorn",date='1841',y=1841,ex="From History in "+EF,src="Essays: First Series, Project Gutenberg #2944",**EM),
dict(id=2944,gid=2944,a="ancestor of every action is a thought",cut="We know that",end="To think is to act.",title='Spiritual Laws — To Think Is to Act',shelf='Art',mood='Resolve',hook="We know that the ancestor of every action is a thought.",date='1841',y=1841,ex="From Spiritual Laws in "+EF,src="Essays: First Series, Project Gutenberg #2944",**EM),
dict(id=2944,gid=2944,a="Travelling is a fool",end="wherever I go.",title="Self-Reliance — Travelling Is a Fool's Paradise",shelf='Art',mood='Melancholy',hook="Travelling is a fool’s paradise.",date='1841',y=1841,ex="From Self-Reliance in "+EF,src="Essays: First Series, Project Gutenberg #2944",**EM),
dict(id=2944,gid=2944,a="Insist on yourself",end="Every great man is a unique.",title='Self-Reliance — Insist on Yourself',shelf='Art',mood='Resolve',hook="Insist on yourself; never imitate.",date='1841',y=1841,ex="From Self-Reliance in "+EF,src="Essays: First Series, Project Gutenberg #2944",**EM),
dict(id=2944,gid=2944,a="What I must do is all that concerns me",title='Self-Reliance — What I Must Do',shelf='Art',mood='Resolve',hook="What I must do is all that concerns me, not what the people think.",date='1841',y=1841,ex="From Self-Reliance in "+EF,src="Essays: First Series, Project Gutenberg #2944",**EM),
dict(id=2944,gid=2944,a="envy is ignorance",end="until he has tried.",title='Self-Reliance — Envy Is Ignorance',shelf='Art',mood='Resolve',hook="There is a time in every man’s education when he arrives at the conviction that envy is ignorance; that imitation is suicide",date='1841',y=1841,ex="From Self-Reliance in "+EF,src="Essays: First Series, Project Gutenberg #2944",**EM),
dict(id=2944,gid=2944,a="the only way to have a friend is to be one",cut="Wait, and thy heart",end="a true glance of his eye.",title='Friendship — The Only Way to Have a Friend',shelf='Love',mood='Yearning',hook="The only reward of virtue is virtue; the only way to have a friend is to be one.",date='1841',y=1841,ex="From Friendship in "+EF+" Paragraph trimmed to the passage around the pull quote.",src="Essays: First Series, Project Gutenberg #2944",**EM),
dict(id=29433,gid=29433,a="wears the colors of the spirit",cut="For, nature",end="less worth in the population.",title='Nature — The Colors of the Spirit',shelf='Earth',mood='Melancholy',hook="Nature always wears the colors of the spirit.",date='1836',y=1836,ex="From chapter I of Nature, first published in 1836, per Wikipedia's article on the essay.",src="Nature, Project Gutenberg #29433",**EM),
dict(id=6312,gid=6312,a="quotation from all his ancestors",cut="When we are praising Plato",end="under contribution.",title='Representative Men — Every Book Is a Quotation',shelf='Art',mood='Sublime',hook="Every book is a quotation; and every house is a quotation out of all forests, and mines, and stone quarries; and every man is a quotation from all his ancestors.",date='1850',y=1850,ex="From Plato; or, the Philosopher in Representative Men, first published in 1850, per Wikipedia's article on the book.",src="Representative Men, Project Gutenberg #6312",**EM),
dict(id=205,gid=205,a="frittered away by detail",end="Simplify, simplify.",title='Walden — Simplify, Simplify',shelf='Earth',mood='Resolve',hook="Our life is frittered away by detail.",date='1854',y=1854,ex="From Where I Lived, and What I Lived For in "+WD,src="Walden, Project Gutenberg #205",**TH),
dict(id=205,gid=205,a="Heaven is under our feet",cut="Standing on the snow-covered plain",end="as well as over our heads.",title='Walden — Heaven Is under Our Feet',shelf='Earth',mood='Sublime',hook="Heaven is under our feet as well as over our heads.",date='1854',y=1854,ex="From The Pond in Winter in "+WD+" Paragraph trimmed to the passage around the pull quote.",src="Walden, Project Gutenberg #205",**TH),
dict(id=205,gid=205,a="tonic of wildness",end="where we never wander.",title='Walden — The Tonic of Wildness',shelf='Earth',mood='Sublime',hook="We need the tonic of wildness",date='1854',y=1854,ex="From Spring in "+WD,src="Walden, Project Gutenberg #205",**TH),
dict(id=205,gid=205,a="advances confidently in the direction of his dreams",title='Walden — Castles in the Air',shelf='Art',mood='Yearning',hook="If you have built castles in the air, your work need not be lost; that is where they should be. Now put the foundations under them.",date='1854',y=1854,ex="From the Conclusion of "+WD,src="Walden, Project Gutenberg #205",**TH),
dict(id=205,gid=205,a="enterprises that require new clothes",cut="Who ever saw",end="a new wearer of clothes.",title='Walden — Beware of All Enterprises That Require New Clothes',shelf='Art',mood='Dark Humor',hook="I say, beware of all enterprises that require new clothes, and not rather a new wearer of clothes.",date='1854',y=1854,ex="From Economy in "+WD+" Paragraph trimmed to the passage around the pull quote.",src="Walden, Project Gutenberg #205",**TH),
dict(id=205,gid=205,a="I had three chairs in my house",end="standing up.",title='Walden — Three Chairs',shelf='Love',mood='Dark Humor',hook="I had three chairs in my house; one for solitude, two for friendship, three for society.",date='1854',y=1854,ex="From Visitors in "+WD,src="Walden, Project Gutenberg #205",**TH),
dict(id=205,gid=205,a="broad margin to my life",end="my usual allowance.",title='Walden — A Broad Margin',shelf='Earth',mood='Yearning',hook="I love a broad margin to my life.",date='1854',y=1854,ex="From Sounds in "+WD,src="Walden, Project Gutenberg #205",**TH),
dict(id=34392,gid=34392,a="put all America behind him",cut="But this shore will never",end="put all America behind him.",title='Cape Cod — All America behind Him',shelf='Earth',mood='Sublime',hook="A man may stand there and put all America behind him.",date='1865',y=1865,ex="The close of "+CC,src="Cape Cod, Project Gutenberg #34392",**TH),
dict(id=34392,gid=34392,a="ocean is a wilderness reaching round the globe",cut="The ocean is a wilderness",end="far from its wharves.",title='Cape Cod — A Wilderness Reaching round the Globe',shelf='Earth',mood='Sublime',hook="The ocean is a wilderness reaching round the globe, wilder than a Bengal jungle, and fuller of monsters",date='1865',y=1865,ex="From The Sea and the Desert in "+CC,src="Cape Cod, Project Gutenberg #34392",**TH),
dict(id=4232,gid=4232,a="frontiers are not east or west",cut="A worm is as good",end="save his scalp if he can.",title='A Week on the Concord — The Frontiers',shelf='Earth',mood='Resolve',hook="The frontiers are not east or west, north or south, but wherever a man fronts a fact",date='1849',y=1849,ex="From Thursday in A Week on the Concord and Merrimack Rivers, first published in 1849, per Wikipedia's article on the book. The file's italics marks are left out.",src="A Week on the Concord and Merrimack Rivers, Project Gutenberg #4232",**TH),
dict(id=3600,gid=3600,a="When I play with my cat",cut="How does he know",end="with our play.",title='Essays — Apology for Raymond Sebond: When I Play with My Cat',shelf='Earth',mood='Dark Humor',hook="When I play with my cat who knows whether I do not make her more sport than she makes me?",date='1580',y=1580,ex="From Book II, Chapter 12, first published in 1580."+MT,src="The Essays of Montaigne, Project Gutenberg #3600",**MO),
dict(id=3600,gid=3600,a="I propose a life ordinary",end="think of themselves.",title='Essays — Of Repentance: The Entire Form of Human Condition',shelf='Art',mood='Resolve',hook="every man carries the entire form of human condition.",date='1588',y=1588,ex="From Book III, Chapter 2, first published in 1588."+MT,src="The Essays of Montaigne, Project Gutenberg #3600",**MO),
dict(id=3600,gid=3600,a="most manifest sign of wisdom",cut="The most manifest sign",end="always clear and serene.",title='Essays — Of the Education of Children: A Continual Cheerfulness',shelf='Art',mood='Sublime',hook="The most manifest sign of wisdom is a continual cheerfulness; her state is like that of things in the regions above the moon, always clear and serene.",date='1580',y=1580,ex="From Book I, Chapter 25, first published in 1580."+MT,src="The Essays of Montaigne, Project Gutenberg #3600",**MO),
dict(id=3600,gid=3600,a="title of barbarism to everything",cut="I find that",end="accomplished usage of all things.",title='Essays — Of Cannibals: The Title of Barbarism',shelf='War',mood='Resolve',hook="I find that there is nothing barbarous and savage in this nation, by anything that I can gather, excepting, that every one gives the title of barbarism to everything that is not in use in his own country.",date='1580',y=1580,ex="From Book I, Chapter 30, first published in 1580."+MT,src="The Essays of Montaigne, Project Gutenberg #3600",**MO),
dict(id=3600,gid=3600,a="We can say, Cicero says thus",title='Essays — Of Pedantry: A Parrot Would Say as Much',shelf='Art',mood='Dark Humor',hook="but what do we say ourselves? What do we judge? A parrot would say as much as that.",date='1580',y=1580,ex="From Book I, Chapter 24, first published in 1580."+MT,src="The Essays of Montaigne, Project Gutenberg #3600",**MO),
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
    full=re.sub(r'^\d+\. ','',full).replace('_','');full=re.sub(r'\[\d+\]','',full);full=re.sub(r'\s*--\[[^\]]*\]--\s*',' ',full)
    if c.get('cut'): full=full[full.index(c['cut']):]
    if c.get('end'): full=full[:full.index(c['end'])+len(c['end'])]
    full=full.replace('--','—')
    if norm(c['hook']) not in norm(full): print('HOOK NOT IN',c['title']); bad+=1
    if nl(c['hook'])[:50] in SITE: print('REPEAT',c['title']); bad+=1; continue
    k=key(c['title'],c['artist']); assert k not in have,c['title']; have.add(k)
    n0+=1; lid=f'LIT-{n0}'; url=f"https://www.gutenberg.org/ebooks/{c['gid']}"
    an=(f"Writing round fifty-three, 8 Dec 2026 (run toward 5,000 writing: Emerson, Thoreau and Montaigne). Text cut from {c['src']}, not retyped; the pull quote checked letters-only against it. "+c['ex']+(' Paragraph trimmed to the passage around the pull quote.' if c.get('cut') else ''))
    y=c['y']
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':y,
       'eraBucket':'1920–Now' if y>1920 else ('1800–1920' if y>=1800 else '1650–1800' if y>=1650 else '1400–1650' if y>=1400 else 'Ancient & Medieval'),'colorFamily':COL[c['mood']],'graphicForm':c['form'],'craftSpec':'',
       'searchTags':('literature quote '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':c['mreg'],'macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':full,'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words58','fame':c['fame'],'labelOnly':True}
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); print(lid,c['title'],'|',full[:100])
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
