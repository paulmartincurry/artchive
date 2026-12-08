import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import *
APPLY='--apply' in sys.argv
HZ=dict(artist='William Hazlitt',reg='England (London)',mreg='Europe',fame=55,form='Prose',med='Essay')
AD=dict(artist='Joseph Addison',reg='England (London)',mreg='Europe',fame=55,form='Prose',med='Essay (The Spectator)')
C=[
dict(id=3020,gid=3020,a="In writing, you have to contend",cut="In writing, you have",end="at peace with your own heart.",title='On the Pleasure of Painting — A Friendly Strife with Nature',shelf='Art',mood='Sublime',hook="In writing, you have to contend with the world; in painting, you have only to carry on a friendly strife with Nature.",date='1821',y=1821,ex="From Table Talk, volume I, Essay I (1821), Hazlitt's essay on the painting he trained for before he turned to writing; the date is the first volume's, per Wikipedia's article on Table Talk.",src="Table Talk, Project Gutenberg #3020",**HZ),
dict(id=3020,gid=3020,a="Perhaps the best cure for the fear of death",cut="Perhaps the best cure",end="why, then, should it trouble us that a time will come when we shall cease to be?",title='On the Fear of Death — A Beginning as Well as an End',shelf='Death',mood='Melancholy',hook="Perhaps the best cure for the fear of death is to reflect that life has a beginning as well as an end.",date='1822',y=1822,ex="The opening of Essay XVII in the second volume of Table Talk (1822), after its epigraph from The Tempest; the date is the second volume's, per Wikipedia's article on Table Talk.",src="Table Talk, Project Gutenberg #3020",**HZ),
dict(id=3020,gid=3020,a="No young man ever thinks he shall die",cut="No young man",end="bringing it home to himself individually.",title='On the Fear of Death — No Young Man',shelf='Death',mood='Dark Humor',hook="No young man ever thinks he shall die.",date='1822',y=1822,ex="From Essay XVII in the second volume of Table Talk (1822); the edition's footnote mark is left off.",src="Table Talk, Project Gutenberg #3020",**HZ),
dict(id=1293,gid=1293,a="prefer those rapid and ephemeral",cut="For all books are divisible",end="bad ones for all time.",title='Sesame and Lilies — The Books of the Hour',artist='John Ruskin',reg='England (Manchester)',mreg='Europe',fame=55,form='Prose',med='Lecture',shelf='Art',mood='Resolve',hook="For all books are divisible into two classes, the books of the hour, and the books of all time.",date='1865',y=1865,ex="From Of Kings' Treasuries, the first lecture, given at Manchester in December 1864 and printed in 1865, per Wikipedia's article on the book.",src="Sesame and Lilies, Project Gutenberg #1293",hookfix=1),
dict(id=12030,gid=12030,a="When I look upon the Tombs of the Great",cut="When I look upon the Tombs",end="make our Appearance together.",title='The Spectator, No. 26 — The Tombs of the Great',shelf='Death',mood='Melancholy',hook="When I look upon the Tombs of the Great, every Emotion of Envy dies in me",date='1711',y=1711,ex="Addison's paper on a walk through Westminster Abbey, Friday, 30 March 1711, from Henry Morley's edition, which keeps the paper's capitals and spelling.",src="The Spectator, ed. Henry Morley, Project Gutenberg #12030",**AD),
dict(id=12030,gid=12030,a="A Man that has a Taste of Musick",cut="A Man that has a Taste",end="no Relish of those Arts.",title='The Spectator, No. 93 — Another Sense',shelf='Art',mood='Sublime',hook="A Man that has a Taste of Musick, Painting, or Architecture, is like one that has another Sense",date='1711',y=1711,ex="From Addison's paper of Saturday, 16 June 1711, on filling the empty spaces of life, from Henry Morley's edition, which keeps the paper's capitals and spelling.",src="The Spectator, ed. Henry Morley, Project Gutenberg #12030",**AD),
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
    an=(f"Writing round forty-eight, 8 Dec 2026 (overnight run toward 5,000 writing: essayists). Text cut from {c['src']}, not retyped; the pull quote checked letters-only against it. "+c['ex']+(' Paragraph trimmed to the passage around the pull quote.' if c.get('cut') else ''))
    y=c['y']
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':y,
       'eraBucket':'1920–Now' if y>1920 else ('1800–1920' if y>=1800 else '1650–1800' if y>=1650 else '1400–1650' if y>=1400 else 'Ancient & Medieval'),'colorFamily':COL[c['mood']],'graphicForm':c['form'],'craftSpec':'',
       'searchTags':('literature quote '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':c['mreg'],'macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':full,'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words53','fame':c['fame'],'labelOnly':True}
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); print(lid,c['title'],'|',full[:100])
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
