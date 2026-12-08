import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import *
APPLY='--apply' in sys.argv
SA=dict(artist='Arthur Schopenhauer',date='1851',y=1851,reg='Germany (Frankfurt)',mreg='Europe',fame=60,form='Prose',med='Philosophical essay',translator='T. Bailey Saunders')
NOTE="The date is that of Parerga and Paralipomena (1851), the book these essays were taken from, per Wikipedia's article on it; the translation is Saunders's, printed in the 1890s. "
C=[
dict(id=10732,gid=10732,a="Every man takes the limits",title='Studies in Pessimism — The Limits of the World',shelf='Earth',mood='Dark Humor',hook="Every man takes the limits of his own field of vision for the limits of the world.",ex="From Psychological Observations, Saunders's Studies in Pessimism. "+NOTE,src="Studies in Pessimism, trans. T. Bailey Saunders, Project Gutenberg #10732",**SA),
dict(id=10732,gid=10732,a="A number of porcupines huddled",title='A Few Parables — The Porcupines',shelf='Love',mood='Melancholy',hook="A number of porcupines huddled together for warmth on a cold day in winter; but, as they began to prick one another with their quills, they were obliged to disperse.",ex="The parable whole, from A Few Parables in Saunders's Studies in Pessimism. "+NOTE,src="Studies in Pessimism, trans. T. Bailey Saunders, Project Gutenberg #10732",**SA),
dict(id=10715,gid=10715,a="All society necessarily involves",cut="A man can be himself",end="really free.",title='Counsels and Maxims — Alone',shelf='Earth',mood='Resolve',hook="A man can be himself only so long as he is alone; and if he does not love solitude, he will not love freedom",ex="From Our Relation to Others in Saunders's Counsels and Maxims; the edition's italics on himself are dropped. "+NOTE,src="Counsels and Maxims, trans. T. Bailey Saunders, Project Gutenberg #10715",**SA),
dict(id=10714,gid=10714,a="Reading is thinking with some one else",title='On Thinking for Oneself — Reading',shelf='Art',mood='Resolve',hook="Reading is thinking with some one else's head instead of one's own.",ex="From On Thinking for Oneself in Saunders's The Art of Literature. "+NOTE,src="The Art of Literature, trans. T. Bailey Saunders, Project Gutenberg #10714",**SA),
dict(id=11945,gid=11945,a="It would be a good thing to buy books",cut="It would be a good thing",end="acquisition of their contents.",title='On Reading and Books — The Time to Read Them',shelf='Art',mood='Dark Humor',hook="It would be a good thing to buy books if one could also buy the time to read them",ex="From On Reading and Books in the Essays of Schopenhauer translated by Mrs Rudolf Dircks. "+NOTE.replace("Saunders's, printed in the 1890s","Mrs Rudolf Dircks's"),src="Essays of Schopenhauer, trans. Mrs Rudolf Dircks, Project Gutenberg #11945",**{**SA,'translator':'Mrs Rudolf Dircks'}),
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
    an=(f"Writing round forty-six, 8 Dec 2026 (overnight run toward 5,000 writing: Schopenhauer's essays). Text cut from {c['src']}, not retyped; the pull quote checked letters-only against it. "+c['ex'])
    y=c['y']
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':y,
       'eraBucket':'1920–Now' if y>1920 else ('1800–1920' if y>=1800 else '1650–1800' if y>=1650 else '1400–1650' if y>=1400 else 'Ancient & Medieval'),'colorFamily':COL[c['mood']],'graphicForm':c['form'],'craftSpec':'',
       'searchTags':('literature quote '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':c['mreg'],'macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':full,'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words51','fame':c['fame'],'labelOnly':True}
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); print(lid,c['title'],'|',full[:100])
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
