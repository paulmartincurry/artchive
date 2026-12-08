import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import *
APPLY='--apply' in sys.argv
BA=dict(id=575,artist='Francis Bacon',date='1625',y=1625,reg='England',mreg='Europe',gid=575,fame=62,form='Prose',med='Essay',src='The Essays or Counsels, Civil and Moral (final edition, 1625), Project Gutenberg #575')
AM=dict(id=8545,artist='Henri-Frédéric Amiel',reg='Switzerland (Geneva)',mreg='Europe',gid=8545,fame=48,form='Prose',med='Journal',src="Amiel's Journal, translated by Mrs Humphry Ward (Macmillan, 1885), Project Gutenberg #8545",translator='Mrs Humphry Ward')
LA=dict(id=10343,artist='Charles Lamb',reg='England (London)',mreg='Europe',gid=10343,fame=55,form='Prose',med='Essay',src='Essays of Elia, in E. V. Lucas\'s edition of the Works of Charles and Mary Lamb, vol. 2, Project Gutenberg #10343')
C=[
dict(a="STUDIES serve for delight",cut=None,end="digested;",title='Of Studies — Some Books Are to Be Tasted',shelf='Art',mood='Resolve',hook="Some books are to be tasted, others to be swallowed, and some few to be chewed and digested",ex="From the opening of Of Studies, cut at the semicolon. The essay's dates (1597, enlarged 1625) are from Wikipedia; the file prints none. ",**BA),
dict(a="MEN fear death, as children fear",cut=None,end="so is the other.",title='Of Death — As Children Fear to Go in the Dark',shelf='Death',mood='Melancholy',hook="Men fear death, as children fear to go in the dark",ex="The first sentence of Of Death; the capitals on the first word are the file's and are given in ordinary case in the pull quote. Dates (1612, enlarged 1625) from Wikipedia. ",**BA),
dict(a="HE THAT hath wife and children",cut=None,end="virtue or mischief.",title='Of Marriage and Single Life — Hostages to Fortune',shelf='Love',mood='Melancholy',hook="He that hath wife and children hath given hostages to fortune",ex="The first sentence of Of Marriage and Single Life; Wikipedia gives it as the earliest known use of the phrase. Dates (1612, slightly enlarged 1625) from Wikipedia. ",**BA),
dict(a="VIRTUE is like a rich stone",cut="In beauty, that of favor",end="some strangeness in the proportion.",title='Of Beauty — Some Strangeness in the Proportion',shelf='Art',mood='Sublime',hook="There is no excellent beauty, that hath not some strangeness in the proportion.",ex="From the middle of Of Beauty, three sentences. Dates (1612, slightly enlarged 1625) from Wikipedia. ",**BA),
dict(a="October 31, 1852. (Lancy.)",cut=None,end="final result.",title='Journal, 31 October 1852 — A State of the Soul',shelf='Earth',mood='Melancholy',hook="Every landscape is, as it were, a state of the soul",ex="Part of the entry for 31 October 1852, cut before its last sentence. The translation's year (1885) is from Wikipedia; the file prints none. ",date='1852; English 1885',y=1852,**AM),
dict(a="December 16, 1868.--I am in the most painful",cut="Oh, do not let us wait",end="make haste to be kind!",title='Journal, 16 December 1868 — Be Swift to Love',shelf='Love',mood='Yearning',hook="Life is short and we have never too much time for gladdening the hearts of those who are traveling the dark journey with us.",ex="The last three sentences of the entry for 16 December 1868, written while his friend Charles Heim was dying (the entry says so). Translation year from Wikipedia. ",date='1868; English 1885',y=1868,**AM),
dict(a="December 2, 1851.--Let mystery have its place",cut="Let mystery",end="for the passing bird;",title='Journal, 2 December 1851 — Let Mystery Have Its Place in You',shelf='God',mood='Sublime',hook="Let mystery have its place in you",ex="The opening of the entry for 2 December 1851, cut at the semicolon. Translation year from Wikipedia. ",date='1851; English 1885',y=1851,**AM),
dict(a="The elders, with whom I was brought up",cut="I am in love with this green earth",end="the sweet security of streets.",title="New Year's Eve — In Love with This Green Earth",shelf='Earth',mood='Yearning',hook="I am in love with this green earth; the face of town and country; the unspeakable rural solitudes, and the sweet security of streets.",ex="One sentence of New Year's Eve, from Essays of Elia (1823, the year from Wikipedia). ",date='1823',y=1823,**LA),
dict(a="Children love to listen to stories",cut='"We are not of Alice',end='and a name"',title='Dream-Children; A Reverie — We Are Nothing, Less Than Nothing',shelf='Death',mood='Melancholy',hook="We are nothing; less than nothing, and dreams.",ex="The dream children's last words, near the end of the essay; the closing quotation mark is the file's. Essays of Elia (1823, the year from Wikipedia). ",date='1823',y=1823,**LA),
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
    full=re.sub(r'^\d+\. ','',full)
    if c.get('cut'): full=full[full.index(c['cut']):]
    if c.get('end'): full=full[:full.index(c['end'])+len(c['end'])]
    if norm(c['hook']) not in norm(full): print('HOOK NOT IN',c['title']); bad+=1
    if nl(c['hook'])[:50] in SITE: print('REPEAT',c['title']); bad+=1; continue
    k=key(c['title'],c['artist']); assert k not in have,c['title']; have.add(k)
    n0+=1; lid=f'LIT-{n0}'; url=f"https://www.gutenberg.org/ebooks/{c['gid']}"
    an=(f"Writing round forty-two, 8 Dec 2026 (overnight run toward 5,000 writing: Bacon, Amiel, Lamb). Text cut from {c['src']}, not retyped; the pull quote checked letters-only against it. "+c['ex'])
    y=c['y']
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':y,
       'eraBucket':'1920–Now' if y>1920 else ('1800–1920' if y>=1800 else '1650–1800' if y>=1650 else '1400–1650' if y>=1400 else 'Ancient & Medieval'),'colorFamily':COL[c['mood']],'graphicForm':c['form'],'craftSpec':'',
       'searchTags':('literature quote '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':c['mreg'],'macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':full,'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words47','fame':c['fame'],'labelOnly':True}
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); print(lid,c['title'],'|',full[:100])
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
