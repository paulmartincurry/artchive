import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import *
APPLY='--apply' in sys.argv
SH=dict(artist='Bernard Shaw',reg='England (London)',mreg='Europe',fame=55,form='Prose',med='Aphorism')
WI=dict(artist='Oscar Wilde',reg='England (London)',mreg='Europe',fame=55,form='Prose',med='Essay')
SB=dict(artist='Samuel Butler',reg='England',mreg='Europe',fame=50,form='Prose',med='Notebook')
CH=dict(artist='Lord Chesterfield',reg='England (London)',mreg='Europe',fame=50,form='Prose',med='Letter')
AB=dict(artist='Ambrose Bierce',reg='United States',mreg='Americas',fame=50,form='Prose',med='Fable')
MX="Maxims for Revolutionists, printed at the end of Man and Superman (1903) as part of The Revolutionist's Handbook, per Wikipedia's article on the play. Each maxim is its own card; the section heading is given in the title."
DL="The Decay of Lying, first published in The Nineteenth Century in 1889 and collected in Intentions (1891), per Wikipedia's article on Intentions. Vivian's speech, without the speaker's name."
CA="The Critic as Artist, first published in The Nineteenth Century in 1890 and collected in Intentions (1891), per Wikipedia's article on Intentions. Gilbert's speech, without the speaker's name."
NB="The Note-Books of Samuel Butler, edited by Henry Festing Jones (London: A. C. Fifield, 1912), dated by that first printing as the site's other Butler notebook cards are."
CL="Lord Chesterfield's letters to his son, first published in 1774, per Wikipedia's article on Letters to His Son; the date is the letter's own heading in this edition (Old Style)."
FF="Fantastic Fables (New York: G. P. Putnam's Sons, 1899), as the file's title page gives it. The whole fable, its paragraphs kept."
G=lambda gid,src,**k: dict(id=gid,gid=gid,src=src,**k)
def mx(a,sec,mood,shelf='Art',hook=None): return G(26107,"Maxims for Revolutionists, Project Gutenberg #26107",a=a,title=f'Maxims for Revolutionists — {sec}',shelf=shelf,mood=mood,hook=hook or a,date='1903',y=1903,ex=MX,**SH)
C=[
mx('Do not do unto others as you would that they should do unto you. Their tastes may not be the same.','The Golden Rule','Dark Humor','Love'),
mx('The golden rule is that there are no golden rules.','No Golden Rules','Dark Humor'),
mx('Liberty means responsibility. That is why most men dread it.','Liberty and Equality','Resolve','War'),
mx('He who can, does. He who cannot, teaches.','Education','Dark Humor'),
mx('Activity is the only road to knowledge.','The Only Road to Knowledge','Resolve'),
mx('Marriage is popular because it combines the maximum of temptation with the maximum of opportunity.','Marriage','Dark Humor','Love'),
mx('Beware of the man whose god is in the skies.','Religion','Dread','God'),
mx('Virtue consists, not in abstaining from vice, but in not desiring it.','Virtues and Vices','Resolve','God'),
mx('Happiness and Beauty are by-products.','Beauty and Happiness, Art and Riches','Sublime'),
mx('The reasonable man adapts himself to the world: the unreasonable one persists in trying to adapt the world to himself.','Reason','Resolve',hook='The reasonable man adapts himself to the world: the unreasonable one persists in trying to adapt the world to himself. Therefore all progress depends on the unreasonable man.'),
mx('Men are wise in proportion, not to their experience, but to their capacity for experience.','Experience','Resolve'),
mx('Hell is paved with good intentions, not with bad ones.','Good Intentions','Dark Humor','God'),
mx('Every man over forty is a scoundrel.','Every Man over Forty','Dark Humor'),
mx('Youth, which is forgiven everything, forgives itself nothing','Youth and Age','Melancholy','Death',hook='Youth, which is forgiven everything, forgives itself nothing: age, which forgives itself everything, is forgiven nothing.'),
mx('Take care to get what you like','Take Care to Get What You Like','Resolve',hook='Take care to get what you like or you will be forced to like what you get.'),
mx('It is dangerous to be sincere unless you are also stupid.','Dangerous to Be Sincere','Dark Humor'),
mx('If you begin by sacrificing yourself to those you love','Self-Sacrifice','Melancholy','Love',hook='If you begin by sacrificing yourself to those you love, you will end by hating those to whom you have sacrificed yourself.'),
G(887,'Intentions, Project Gutenberg #887',a='people see fogs',cut='To look at a thing',end='and so we do not know anything about them.',title='The Decay of Lying — People See Fogs',shelf='Art',mood='Sublime',hook='At present, people see fogs, not because there are fogs, but because poets and painters have taught them the mysterious loveliness of such effects.',date='1889',y=1889,ex=DL,**WI),
G(887,'Intentions, Project Gutenberg #887',a='Art never expresses anything but itself. It has',cut='Art never expresses',end='nor spiritual in an age of faith.',title='The Decay of Lying — Art Never Expresses Anything but Itself',shelf='Art',mood='Sublime',hook='Art never expresses anything but itself.',date='1889',y=1889,ex=DL,**WI),
G(887,'Intentions, Project Gutenberg #887',a='Lying, the telling of beautiful',cut='The final revelation',end='the proper aim of Art.',title='The Decay of Lying — Beautiful Untrue Things',shelf='Art',mood='Dark Humor',hook='Lying, the telling of beautiful untrue things, is the proper aim of Art.',date='1889',y=1889,ex=DL.replace("Vivian's speech, without the speaker's name.","The essay's closing paragraph, cut at its last full sentence."),**WI),
G(887,'Intentions, Project Gutenberg #887',a='Anybody can make history',cut='Anybody can make history',end='Only a great man can write it.',title='The Critic as Artist — Anybody Can Make History',shelf='Art',mood='Dark Humor',hook='Anybody can make history. Only a great man can write it.',date='1890',y=1890,ex=CA,**WI),
G(887,'Intentions, Project Gutenberg #887',a='one duty we owe to history',cut='The one duty',end='in store for the critical spirit.',title='The Critic as Artist — To Re-Write It',shelf='Art',mood='Dark Humor',hook='The one duty we owe to history is to re-write it.',date='1890',y=1890,ex=CA,**WI),
G(887,'Intentions, Project Gutenberg #887',a='When man acts he is a puppet',cut='When man acts',end='The whole secret lies in that.',title='The Critic as Artist — A Puppet and a Poet',shelf='Art',mood='Sublime',hook='When man acts he is a puppet. When he describes he is a poet.',date='1890',y=1890,ex=CA,**WI),
G(887,'Intentions, Project Gutenberg #887',a='All bad poetry springs',cut='A real passion would ruin him.',end='to be obvious is to be inartistic.',title='The Critic as Artist — All Bad Poetry',shelf='Art',mood='Dark Humor',hook='All bad poetry springs from genuine feeling.',date='1890',y=1890,ex=CA,**WI),
G(887,'Intentions, Project Gutenberg #887',a='An idea that is not dangerous is',cut='whereas it is only such theories',end='called an idea at all.',title='The Critic as Artist — An Idea That Is Not Dangerous',shelf='Art',mood='Resolve',hook='An idea that is not dangerous is unworthy of being called an idea at all.',date='1890',y=1890,ex=CA,**WI),
G(887,'Intentions, Project Gutenberg #887',a='When people agree with me',cut='Ah! don',title='The Critic as Artist — When People Agree with Me',shelf='Art',mood='Dark Humor',hook='When people agree with me I always feel that I must be wrong.',date='1890',y=1890,ex=CA,**WI),
G(6173,'The Note-Books of Samuel Butler, Project Gutenberg #6173',a='Morality is the custom',title='The Note-Books: Morality',shelf='God',mood='Dark Humor',hook="Morality is the custom of one’s country and the current feeling of one’s peers.",date='1912',y=1912,ex=NB,**SB),
G(6173,'The Note-Books of Samuel Butler, Project Gutenberg #6173',a='The world will always be governed by self-interest',title='The Note-Books: Self-Interest',shelf='War',mood='Resolve',hook='The world will always be governed by self-interest.',date='1912',y=1912,ex=NB,**SB),
G(6173,'The Note-Books of Samuel Butler, Project Gutenberg #6173',a='Life is one long process',title='The Note-Books: Getting Tired',shelf='Death',mood='Melancholy',hook='Life is one long process of getting tired.',date='1912',y=1912,ex=NB,**SB),
G(6173,'The Note-Books of Samuel Butler, Project Gutenberg #6173',a='heard one side of the case',title='The Note-Books: God Has Written All the Books',shelf='God',mood='Dark Humor',hook='It must be remembered that we have only heard one side of the case. God has written all the books.',date='1912',y=1912,ex=NB,**SB),
G(6173,'The Note-Books of Samuel Butler, Project Gutenberg #6173',a='Life is like music',title='The Note-Books: Life Is Like Music',shelf='Art',mood='Sublime',hook='Life is like music, it must be composed by ear, feeling and instinct, not by rule.',date='1912',y=1912,ex=NB,**SB),
G(6173,'The Note-Books of Samuel Butler, Project Gutenberg #6173',a='Silence is not always tact',title='The Note-Books: Silence and Tact',shelf='Art',mood='Resolve',hook='Silence is not always tact and it is tact that is golden, not silence.',date='1912',y=1912,ex=NB,**SB),
G(3361,"Letters to His Son, Project Gutenberg #3361",a='worth doing at all',cut='In truth, whatever',end='to dancing and dress.',title='Letters to His Son — Worth Doing Well (9 October 1746)',shelf='Art',mood='Resolve',hook='whatever is worth doing at all, is worth doing well',date='1746',y=1746,ex=CL,**CH),
G(3361,"Letters to His Son, Project Gutenberg #3361",a='take care of the minutes',cut='I recommend to you',end='something or other may always be done in it.',title='Letters to His Son — Take Care of the Minutes (6 November 1747)',shelf='Death',mood='Resolve',hook='I recommend to you to take care of the minutes; for hours will take care of themselves.',date='1747',y=1747,ex=CL,**CH),
G(3361,"Letters to His Son, Project Gutenberg #3361",a='moderns without contempt',cut='Speak of the moderns',end='neither show it nor mention it.',title='Letters to His Son — The Moderns and the Ancients (22 February 1748)',shelf='Art',mood='Resolve',hook='Speak of the moderns without contempt, and of the ancients without idolatry',date='1748',y=1748,ex=CL,**CH),
G(3361,"Letters to His Son, Project Gutenberg #3361",a='Wear your learning',cut='Never seem wiser',end='like the watchman.',title='Letters to His Son — Wear Your Learning like Your Watch (22 February 1748)',shelf='Art',mood='Dark Humor',hook='Wear your learning, like your watch, in a private pocket',date='1748',y=1748,ex=CL,**CH),
G(3361,"Letters to His Son, Project Gutenberg #3361",a='Style is the dress of thoughts',end='dirt, and tatters.',title='Letters to His Son — Style Is the Dress of Thoughts (24 November 1749)',shelf='Art',mood='Resolve',hook='Style is the dress of thoughts',date='1749',y=1749,ex=CL,**CH),
G(3361,"Letters to His Son, Project Gutenberg #3361",a='serve up to it with diligence',cut='If ever you propose',end='what you can do to-day.',title='Letters to His Son — Never Put Off till Tomorrow (5 February 1750)',shelf='Death',mood='Resolve',hook='Never put off till tomorrow what you can do to-day.',date='1750',y=1750,ex=CL,**CH),
G(374,'Fantastic Fables, Project Gutenberg #374',a='A Moral Principle met a Material Interest',np=8,title='Fantastic Fables — The Moral Principle and the Material Interest',shelf='War',mood='Dark Humor',hook='Then the Material Interest found a tongue, and by a strange coincidence it was its own tongue.',date='1899',y=1899,ex=FF,**AB),
G(374,'Fantastic Fables, Project Gutenberg #374',a='An Old Politician and a Young Politician were travelling',np=5,title='Fantastic Fables — The Politicians',shelf='War',mood='Dark Humor',hook='"The peril of finding it," the Old Politician replied, pushing on.',date='1899',y=1899,ex=FF,**AB),
G(374,'Fantastic Fables, Project Gutenberg #374',a='A Man Running for Office was overtaken by Lightning',np=3,title='Fantastic Fables — The Man and the Lightning',shelf='War',mood='Dark Humor',hook='"Yes," the Man Running for Office replied, "but think how much longer I keep going!"',date='1899',y=1899,ex=FF,**AB),
G(374,'Fantastic Fables, Project Gutenberg #374',a='A Drunken Man was lying in the road',np=2,title='Fantastic Fables — The Ineffective Rooter',shelf='Earth',mood='Dark Humor',hook='"You wallow fairly well," said the Pig, "but, my fine fellow, you have much to learn about rooting."',date='1899',y=1899,ex=FF,**AB),
G(374,'Fantastic Fables, Project Gutenberg #374',a='said an aged Father to his fiery and disobedient Son',np=2,title='Fantastic Fables — Father and Son',shelf='Love',mood='Dark Humor',hook='a hot temper is the soil of remorse',date='1899',y=1899,ex=FF,**AB),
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
    assert hit,c['title']; hi=P2.index(hit[0]); full=re.sub(r'\s+',' ',hit[0]).strip() if not c.get('np') else '\n\n'.join(re.sub(r'\s+',' ',x).strip() for x in P2[hi:hi+c['np']])
    full=re.sub(r'^\d+\. ','',full).replace('_','');full=re.sub(r'\[\d+\]','',full);full=re.sub(r'\s*--\[[^\]]*\]--\s*',' ',full)
    if c.get('cut'): full=full[full.index(c['cut']):]
    if c.get('end'): full=full[:full.index(c['end'])+len(c['end'])]
    full=full.replace('--','—')
    if c.get('np'): full=full.replace('\n\n—','\n\n--')
    if norm(c['hook']) not in norm(full): print('HOOK NOT IN',c['title']); bad+=1
    if nl(c['hook'])[:50] in SITE: print('REPEAT',c['title']); bad+=1; continue
    k=key(c['title'],c['artist']); assert k not in have,c['title']; have.add(k)
    n0+=1; lid=f'LIT-{n0}'; url=f"https://www.gutenberg.org/ebooks/{c['gid']}"
    an=(f"Writing round fifty-five, 8 Dec 2026 (run toward 5,000 writing: Shaw, Wilde, Butler, Chesterfield, Bierce). Text cut from {c['src']}, not retyped; the pull quote checked letters-only against it. "+c['ex']+(' Paragraph trimmed to the passage around the pull quote.' if c.get('cut') else ''))
    y=c['y']
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':y,
       'eraBucket':'1920–Now' if y>1920 else ('1800–1920' if y>=1800 else '1650–1800' if y>=1650 else '1400–1650' if y>=1400 else 'Ancient & Medieval'),'colorFamily':COL[c['mood']],'graphicForm':c['form'],'craftSpec':'',
       'searchTags':('literature quote '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':c['mreg'],'macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':full,'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words60','fame':c['fame'],'labelOnly':True}
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); print(lid,c['title'],'|',full[:100])
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
