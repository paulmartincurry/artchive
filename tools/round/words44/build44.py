import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import *
APPLY='--apply' in sys.argv
HZ=dict(id=3020,artist='William Hazlitt',date='1822',y=1822,reg='England',mreg='Europe',gid=3020,fame=60,form='Prose',med='Essay',src='Table Talk: Essays on Men and Manners, Project Gutenberg #3020')
C=[
dict(a='One of the pleasantest things in the world is going a journey',title='On Going a Journey (opening)',shelf='Earth',mood='Resolve',hook="One of the pleasantest things in the world is going a journey; but I like to go by myself.",ex="Essay III, On Going a Journey, its first paragraph. The essay's year is from Wikipedia (Table Talk, 1821–22); the file prints none. ",**HZ),
dict(a='topics over again, for once let me have a truce',cut='Give me the clear blue sky',end='I sing for joy.',title='On Going a Journey — Give Me the Clear Blue Sky',shelf='Earth',mood='Sublime',hook="Give me the clear blue sky over my head, and the green turf beneath my feet, a winding road before me, and a three hours' march to dinner--and then to thinking!",ex="Essay III, part of one paragraph, cut at I sing for joy. The essay's year is from Wikipedia; the file prints none. ",**HZ),
dict(id=414,a='The exceeding beauty of the earth',cut='The exceeding beauty of the earth',end='there to be watched.',title='The Pageant of Summer — The Only Hours When We Really Live',artist='Richard Jefferies',date='1883',y=1883,reg='England',mreg='Europe',gid=414,fame=55,form='Prose',med='Nature writing',shelf='Earth',mood='Sublime',hook="The hours when the mind is absorbed by beauty are the only hours when we really live",src='The Pageant of Summer, Project Gutenberg #414',ex="Part of one paragraph. The essay's year (Longman's Magazine, 1883) is from Wikipedia; the file prints none. "),
dict(id=4066,a='Every wild-apple shrub excites',title='Wild Apples — A Prince in Disguise',artist='Henry David Thoreau',date='1862',y=1862,reg='United States (Massachusetts)',mreg='Americas',gid=4066,fame=55,form='Prose',med='Essay',shelf='Earth',mood='Resolve',hook="Every wild-apple shrub excites our expectation thus, somewhat as every wild child. It is, perhaps, a prince in disguise.",src='Wild Apples, Project Gutenberg #4066',ex="One paragraph. The essay appeared in The Atlantic Monthly in November 1862 (Wikipedia); the file prints no date. "),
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
    if c.get('cut'): full=full[full.index(c['cut']):]
    if c.get('end'): full=full[:full.index(c['end'])+len(c['end'])]
    if norm(c['hook']) not in norm(full): print('HOOK NOT IN',c['title']); bad+=1
    if nl(c['hook'])[:50] in SITE: print('REPEAT',c['title']); bad+=1; continue
    k=key(c['title'],c['artist']); assert k not in have,c['title']; have.add(k)
    n0+=1; lid=f'LIT-{n0}'; url=f"https://www.gutenberg.org/ebooks/{c['gid']}"
    an=(f"Writing round thirty-nine, 8 Dec 2026 (overnight run toward 5,000 writing: walking and nature). Text cut from {c['src']}, not retyped; the pull quote checked letters-only against it. "+c['ex'])
    y=c['y']
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':y,
       'eraBucket':'1920–Now' if y>1920 else ('1800–1920' if y>=1800 else '1650–1800' if y>=1650 else '1400–1650' if y>=1400 else 'Ancient & Medieval'),'colorFamily':COL[c['mood']],'graphicForm':c['form'],'craftSpec':'',
       'searchTags':('literature quote '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':c['mreg'],'macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':full,'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words44','fame':c['fame'],'labelOnly':True}
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); print(lid,c['title'],'|',full[:100])
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
