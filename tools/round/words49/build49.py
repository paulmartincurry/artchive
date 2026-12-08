import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import *
APPLY='--apply' in sys.argv
RS=dict(id=1564,artist="Samuel Johnson (in Boswell's Life)",date='1791',y=1791,reg='England',mreg='Europe',gid=1564,fame=70,form='Prose',med='Conversation (recorded)',src="Boswell's Life of Johnson (1791), in Charles Grosvenor Osgood's abridgement (1917), Project Gutenberg #1564")
NOTE="Johnson's words as Boswell records them; the date is the Life's first publication. "
C=[
dict(a="I suggested a doubt, that if I were to reside",cut="'Why, Sir, you find",end="life can afford.'",title='Life of Johnson — Tired of London',shelf='Earth',mood='Resolve',hook="when a man is tired of London, he is tired of life; for there is in London all that life can afford.",ex="Johnson's answer, whole. "+NOTE,**RS),
dict(a="Patriotism having become one of our topicks",cut=None,end="made a cloak for self-interest.",title='Life of Johnson — The Last Refuge',shelf='War',mood='Fury',hook="Patriotism is the last refuge of a scoundrel.",ex="Boswell's paragraph, whole, with his gloss on what Johnson meant. "+NOTE,**RS),
dict(a="Johnson disapproved of Dr. Dodd's leaving",cut="Depend upon it",end="wonderfully.",title='Life of Johnson — Hanged in a Fortnight',shelf='Death',mood='Dark Humor',hook="Depend upon it, Sir, when a man knows he is to be hanged in a fortnight, it concentrates his mind wonderfully.",ex="Johnson's sentence as Boswell quotes it back to him, about the forger William Dodd. "+NOTE,**RS),
dict(a="After we came out of the church, we stood talking",cut=None,end="'I refute it THUS.'",title='Life of Johnson — I Refute It Thus',shelf='Earth',mood='Dark Humor',hook="striking his foot with mighty force against a large stone, till he rebounded from it, 'I refute it THUS.'",ex="Boswell's account of Johnson's answer to Berkeley, whole; Boswell's own words around Johnson's four. "+NOTE,**RS),
dict(a="politely said, 'Dr. Johnson, I am going",cut="'Sir, the reason is very plain.",end="the backs of books in libraries.'",title='Life of Johnson — Knowledge Is of Two Kinds',shelf='Art',mood='Resolve',hook="Knowledge is of two kinds. We know a subject ourselves, or we know where we can find information upon it.",ex="Johnson's answer to a guest who asked why he read the backs of books. "+NOTE,**RS),
dict(a="shewed both that a journal of his Tour",cut="'No man but",end="except for money.'",title='Life of Johnson — Except for Money',shelf='Art',mood='Dark Humor',hook="No man but a blockhead ever wrote, except for money.",ex="Boswell calls it a strange opinion that Johnson uniformly held. "+NOTE,**RS),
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
    an=(f"Writing round forty-four, 8 Dec 2026 (overnight run toward 5,000 writing: Johnson in Boswell). Text cut from {c['src']}, not retyped; the pull quote checked letters-only against it. "+c['ex'])
    y=c['y']
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':y,
       'eraBucket':'1920–Now' if y>1920 else ('1800–1920' if y>=1800 else '1650–1800' if y>=1650 else '1400–1650' if y>=1400 else 'Ancient & Medieval'),'colorFamily':COL[c['mood']],'graphicForm':c['form'],'craftSpec':'',
       'searchTags':('literature quote '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':c['mreg'],'macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':full,'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words49','fame':c['fame'],'labelOnly':True}
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); print(lid,c['title'],'|',full[:100])
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
