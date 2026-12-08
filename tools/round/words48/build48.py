import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import *
APPLY='--apply' in sys.argv
RS=dict(id=386,artist='Robert Louis Stevenson',date='By 1897',y=1897,reg='Scotland',mreg='Europe',gid=386,fame=58,form='Prose',med='Essay',src='Virginibus Puerisque and Other Papers, transcribed from the 1897 Chatto & Windus edition, Project Gutenberg #386')
NOTE="The date is the printing the file was transcribed from; the essays' first publication years could not be confirmed tonight (Wikipedia refused the sandbox), so check and replace. "
C=[
dict(a="A strange picture we make on our way to our chim",cut=None,end="the true success is to labour.",title='El Dorado — To Travel Hopefully',shelf='Earth',mood='Yearning',hook="to travel hopefully is a better thing than to arrive, and the true success is to labour.",ex="The last paragraph of El Dorado, whole. "+NOTE,**RS),
dict(a="in mid-career, laying out vast projects",cut="When the Greeks made their fine saying",end="shoots into the spiritual land.",title='Aes Triplex — Those Whom the Gods Love Die Young',shelf='Death',mood='Sublime',hook="In the hot-fit of life, a-tip-toe on the highest point of being, he passes at a bound on to the other side.",ex="The close of Aes Triplex, five sentences. "+NOTE,**RS),
dict(a="Pleasures are more beneficial than duties",cut="There is no duty we so much underrate",end="so much as the benefactor.",title='An Apology for Idlers — The Duty of Being Happy',shelf='Earth',mood='Dark Humor',hook="There is no duty we so much underrate as the duty of being happy.",ex="Two sentences of An Apology for Idlers. "+NOTE,**RS),
dict(a="These notes, if they amuse the reader",cut="For marriage is like life",end="not a bed of roses.",title='Virginibus Puerisque — A Field of Battle',shelf='Love',mood='Dark Humor',hook="For marriage is like life in this—that it is a field of battle, and not a bed of roses.",ex="The last sentence of part I of Virginibus Puerisque. "+NOTE,**RS),
dict(a="Oh, just, subtle, and mighty opium!",cut=None,end=None,title='Confessions of an English Opium-Eater — Just, Subtle, and Mighty Opium',shelf='God',mood='Sublime',hook="thou hast the keys of Paradise, oh, just, subtle, and mighty opium!",ex="The apostrophe to opium, whole, from the part first printed in the London Magazine for October 1821 (the file heads that part so). ",artist='Thomas De Quincey',date='1821',y=1821,reg='England',mreg='Europe',id=2040,gid=2040,fame=58,form='Prose',med='Autobiography',src='Confessions of an English Opium-Eater, Project Gutenberg #2040'),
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
    an=(f"Writing round forty-three, 8 Dec 2026 (overnight run toward 5,000 writing: Stevenson, De Quincey). Text cut from {c['src']}, not retyped; the pull quote checked letters-only against it. "+c['ex'])
    y=c['y']
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':y,
       'eraBucket':'1920–Now' if y>1920 else ('1800–1920' if y>=1800 else '1650–1800' if y>=1650 else '1400–1650' if y>=1400 else 'Ancient & Medieval'),'colorFamily':COL[c['mood']],'graphicForm':c['form'],'craftSpec':'',
       'searchTags':('literature quote '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':c['mreg'],'macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':full,'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words48','fame':c['fame'],'labelOnly':True}
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); print(lid,c['title'],'|',full[:100])
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
