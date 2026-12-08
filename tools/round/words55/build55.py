import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import *
APPLY='--apply' in sys.argv
HZ=dict(artist='William Hazlitt',reg='England (London)',mreg='Europe',fame=55,form='Prose',med='Essay')
AD=dict(artist='Joseph Addison',reg='England (London)',mreg='Europe',fame=55,form='Prose',med='Essay (The Spectator)')
HU=dict(artist='David Hume',reg='Scotland (Edinburgh)',mreg='Europe',fame=60,form='Prose',med='Philosophy')
C=[
dict(id=12030,gid=12030,a="Thus I live in the World, rather as a Spectator",end="who are in the Game.",title='The Spectator, No. 1 — A Spectator of Mankind',shelf='Art',mood='Dark Humor',hook="Thus I live in the World, rather as a Spectator of Mankind, than as one of the Species",date='1711',y=1711,ex="Addison's first paper, Thursday, 1 March 1711, from Henry Morley's edition, which keeps the paper's capitals and spelling.",src="The Spectator, ed. Henry Morley, Project Gutenberg #12030",**AD),
dict(id=12030,gid=12030,a="It was said of _Socrates_",cut="It was said of",end="in Coffee-houses.",title='The Spectator, No. 10 — Out of Closets and Libraries',shelf='Art',mood='Resolve',hook="I shall be ambitious to have it said of me, that I have brought Philosophy out of Closets and Libraries, Schools and Colleges, to dwell in Clubs and Assemblies, at Tea-tables, and in Coffee-houses.",date='1711',y=1711,ex="Addison's paper of Monday, 12 March 1711, from Henry Morley's edition, which keeps the paper's capitals and spelling; the edition's italics are left off.",src="The Spectator, ed. Henry Morley, Project Gutenberg #12030",**AD),
dict(id=3020,gid=3020,a="What I mean by living to one's-self",cut="What I mean by living",end="does not want to mingle in the fray.",title="On Living to One's-Self — A Silent Spectator",shelf='Earth',mood='Melancholy',hook="it is to be a silent spectator of the mighty scene of things, not an object of attention or curiosity in it",date='1821',y=1821,ex="From Essay X in the first volume of Table Talk (1821); the date is the first volume's, per Wikipedia's article on Table Talk.",src="Table Talk, Project Gutenberg #3020",**HZ),
dict(id=9662,gid=9662,a="A wise man, therefore, proportions his belief",end="properly call probability.",title='An Enquiry Concerning Human Understanding — A Wise Man Proportions His Belief',shelf='Art',mood='Resolve',hook="A wise man, therefore, proportions his belief to the evidence.",date='1748',y=1748,ex="From Section X, Of Miracles, of the Enquiry, first published in 1748, per Wikipedia's article on the book; the edition's italics are left off.",src="An Enquiry Concerning Human Understanding, Project Gutenberg #9662",**HU),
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
    an=(f"Writing round fifty, 8 Dec 2026 (overnight run toward 5,000 writing: essayists). Text cut from {c['src']}, not retyped; the pull quote checked letters-only against it. "+c['ex']+(' Paragraph trimmed to the passage around the pull quote.' if c.get('cut') else ''))
    y=c['y']
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':y,
       'eraBucket':'1920–Now' if y>1920 else ('1800–1920' if y>=1800 else '1650–1800' if y>=1650 else '1400–1650' if y>=1400 else 'Ancient & Medieval'),'colorFamily':COL[c['mood']],'graphicForm':c['form'],'craftSpec':'',
       'searchTags':('literature quote '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':c['mreg'],'macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':full,'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words55','fame':c['fame'],'labelOnly':True}
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); print(lid,c['title'],'|',full[:100])
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
