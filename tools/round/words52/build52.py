import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import *
APPLY='--apply' in sys.argv
CA=dict(artist='Thomas Carlyle',reg='England (London)',mreg='Europe',fame=60,form='Prose',med='Essay')
SW=dict(artist='Jonathan Swift',reg='Ireland (Dublin)',mreg='Europe',fame=62,form='Prose',med='Satire')
C=[
dict(id=13534,gid=13534,a="Blessed is he who has found his work",cut="Blessed is he",end="will follow it!",title='Past and Present — Blessed Is He Who Has Found His Work',shelf='Art',mood='Resolve',hook="Blessed is he who has found his work; let him ask no other blessedness.",date='1843',y=1843,ex="From Book III, chapter XI, Labour; the file prints 'First published 1843'.",src="Past and Present, Project Gutenberg #13534",**CA),
dict(id=1051,gid=1051,a="I too could now say to myself",cut="Produce! Produce!",end="no man can work.",title='Sartor Resartus — Produce! Produce!',shelf='Art',mood='Resolve',hook="Produce! Produce! Were it but the pitifullest infinitesimal fraction of a Product, produce it, in God's name!",date='1833–34',y=1833,ex="From Book II, chapter IX, The Everlasting Yea; the double quotation mark that opens Teufelsdröckh's speech in the book is left off. Dated by its first printing, in Fraser's Magazine in 1833–34, per Wikipedia's article on the book.",src="Sartor Resartus, Project Gutenberg #1051",**CA),
dict(id=1051,gid=1051,a="Yes here, in this poor, miserable",cut="Fool! the Ideal",end="couldst thou only see!",title='Sartor Resartus — The Ideal Is in Thyself',shelf='Earth',mood='Resolve',hook="Fool! the Ideal is in thyself, the impediment too is in thyself",date='1833–34',y=1833,ex="From Book II, chapter IX, The Everlasting Yea. Dated by its first printing, in Fraser's Magazine in 1833–34, per Wikipedia's article on the book.",src="Sartor Resartus, Project Gutenberg #1051",**CA),
dict(id=1091,gid=1091,a="Those are critics of small vision",cut="No sadder proof",end="unbelief.",title='On Heroes — No Sadder Proof',shelf='Earth',mood='Resolve',hook="No sadder proof can be given by a man of his own littleness than disbelief in great men.",date='1841',y=1841,ex="From Lecture I, The Hero as Divinity, given in 1840 and printed in 1841.",src="On Heroes, Hero-Worship, and the Heroic in History, Project Gutenberg #1091 (the Sterling Edition)",**CA),
dict(id=1091,gid=1091,a="various sciences; we learn the alphabet",cut="But the place where we are to get knowledge",end="a Collection of Books.",title='On Heroes — The True University',shelf='Art',mood='Resolve',hook="The true University of these days is a Collection of Books.",date='1841',y=1841,ex="From Lecture V, The Hero as Man of Letters, given in 1840 and printed in 1841.",src="On Heroes, Hero-Worship, and the Heroic in History, Project Gutenberg #1091 (the Sterling Edition)",**CA),
dict(id=623,gid=623,a="For the rest, whatever we have got",title='The Battle of the Books — Sweetness and Light',shelf='Art',mood='Dark Humor',hook="instead of dirt and poison, we have rather chosen to till our hives with honey and wax; thus furnishing mankind with the two noblest of things, which are sweetness and light.",date='1704',y=1704,ex="Aesop's whole speech on the Bee and the Spider; the pull quote is its close. Printed with A Tale of a Tub in 1704.",src="The Battle of the Books and Other Short Pieces (Cassell, 1886), Project Gutenberg #623",**SW),
dict(id=623,gid=623,a="When a true genius appears",cut="When a true genius",end="confederacy against him.",title='Thoughts on Various Subjects — A Confederacy of Dunces',shelf='Art',mood='Dark Humor',hook="When a true genius appears in the world you may know him by this sign; that the dunces are all in confederacy against him.",date='1706',y=1706,ex="Dated 1706, the year Wikipedia's article on A Confederacy of Dunces gives for Swift's Thoughts on Various Subjects, Moral and Diverting, where the line first appears.",src="The Battle of the Books and Other Short Pieces (Cassell, 1886), Project Gutenberg #623",**SW),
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
    if norm(c['hook']) not in norm(full): print('HOOK NOT IN',c['title']); bad+=1
    if nl(c['hook'])[:50] in SITE: print('REPEAT',c['title']); bad+=1; continue
    k=key(c['title'],c['artist']); assert k not in have,c['title']; have.add(k)
    n0+=1; lid=f'LIT-{n0}'; url=f"https://www.gutenberg.org/ebooks/{c['gid']}"
    an=(f"Writing round forty-seven, 8 Dec 2026 (overnight run toward 5,000 writing: Carlyle and Swift). Text cut from {c['src']}, not retyped; the pull quote checked letters-only against it. "+c['ex']+(' Paragraph trimmed to the passage around the pull quote.' if c.get('cut') else ''))
    y=c['y']
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':y,
       'eraBucket':'1920–Now' if y>1920 else ('1800–1920' if y>=1800 else '1650–1800' if y>=1650 else '1400–1650' if y>=1400 else 'Ancient & Medieval'),'colorFamily':COL[c['mood']],'graphicForm':c['form'],'craftSpec':'',
       'searchTags':('literature quote '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':c['mreg'],'macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':full,'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words52','fame':c['fame'],'labelOnly':True}
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); print(lid,c['title'],'|',full[:100])
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
