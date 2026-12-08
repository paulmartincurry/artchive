import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import *
APPLY='--apply' in sys.argv
AN=dict(id=3330,artist='Confucius',date='Warring States period (475–221 BCE)',y=-450,reg='China (Lu)',mreg='East & Inner Asia',gid=3330,fame=62,form='Aphorism & Treatise',med='Analects',translator='James Legge',src='The Analects of Confucius, translated by James Legge, Project Gutenberg #3330')
IM=dict(id=1653,artist='Thomas à Kempis',date='c. 1418–1427',y=1420,reg='Netherlands (Zwolle)',mreg='Europe',gid=1653,fame=58,form='Sacred & Mystic',med='Devotional Treatise',translator='William Benham',src='The Imitation of Christ, translated by William Benham, Project Gutenberg #1653')
C=[
dict(a="The Master said, 'Learning without thought",cut="The Master said, 'Learning without",end="perilous.'",title='Analects — Learning Without Thought (Book II, 15)',shelf='Art',mood='Resolve',hook="Learning without thought is labour lost; thought without learning is perilous.",ex="Book II, chapter XV, whole; the edition's CHAP. heading left out, as on the site's other Analects cards. ",**AN),
dict(a="Virtue is not left to stand alone",cut="The Master said, 'Virtue",end="neighbors.'",title='Analects — Virtue Is Not Left to Stand Alone (Book IV, 25)',shelf='Love',mood='Resolve',hook="Virtue is not left to stand alone. He who practises it will have neighbors.",ex="Book IV, chapter XXV, whole; the CHAP. heading left out. ",**AN),
dict(a="Is there one word which may serve as a rule",cut="Tsze-kung asked, saying",end="do not do to others.'",title='Analects — Reciprocity (Book XV, 23)',shelf='Love',mood='Resolve',hook="What you do not want done to yourself, do not do to others.",ex="Book XV, chapter XXIII, whole; the CHAP. heading left out and RECIPROCITY kept in Legge's capitals. ",**AN),
dict(a="Oh how quickly passeth the glory",title='The Imitation of Christ — How Quickly Passeth the Glory of the World (Book I, ch. 3)',shelf='Death',mood='Melancholy',hook="Oh how quickly passeth the glory of the world away!",ex="Book I, chapter 3, paragraph 6 (its number left off); the quotation marks inside it are the book's. ",**IM),
dict(a="abandonment of our resolution, yet a trivial",cut="The resolution of the",end="the way of a man is not in himself.",title='The Imitation of Christ — Man Proposeth, but God Disposeth (Book I, ch. 19)',shelf='God',mood='Resolve',hook="For man proposeth, but God disposeth; and the way of a man is not in himself.",ex="Book I, chapter 19, from the sentence that begins The resolution of the righteous; the footnote mark after it left off. ",**IM),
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
    an=(f"Writing round forty, 8 Dec 2026 (overnight run toward 5,000 writing: sayings). Text cut from {c['src']}, not retyped; the pull quote checked letters-only against it. "+c['ex'])
    y=c['y']
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':y,
       'eraBucket':'1920–Now' if y>1920 else ('1800–1920' if y>=1800 else '1650–1800' if y>=1650 else '1400–1650' if y>=1400 else 'Ancient & Medieval'),'colorFamily':COL[c['mood']],'graphicForm':c['form'],'craftSpec':'',
       'searchTags':('literature quote '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':c['mreg'],'macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':full,'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words45','fame':c['fame'],'labelOnly':True}
    if c['id']==3330: r['graphicForm']='Aphorism & Treatise'
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); print(lid,c['title'],'|',full[:100])
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
