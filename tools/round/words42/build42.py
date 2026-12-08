import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import *
APPLY='--apply' in sys.argv
EP=dict(id=871,date='c. 108 CE; English by 1909',y=108,reg='Roman Empire (Nicopolis)',mreg='Europe',translator='Hastings Crossley',gid=871,fame=60,
 src="The Golden Sayings of Epictetus, tr. Hastings Crossley (printed in the Harvard Classics, vol. 2, 1909: archive.org record), Project Gutenberg #871",form='Aphorism & Treatise',med='Maxim')
C=[
dict(a='It is the critical moment',title='The Golden Sayings — It Is the Critical Moment That Shows the Man',artist='Epictetus (compiled by Arrian)',shelf='War',mood='Resolve',hook='It is the critical moment that shows the man.',ex='Golden Saying CLVII. ',**EP),
dict(a='No man is free who',title='Fragments — No Man Is Free Who Is Not Master of Himself',artist='Attributed to Epictetus',shelf='War',mood='Resolve',hook='No man is free who is not master of himself.',ex='Fragment XV, in the section the book heads Fragments Attributed to Epictetus. ',**EP),
dict(a='A ship should not ride',title='Fragments — A Ship Should Not Ride on a Single Anchor',artist='Attributed to Epictetus',shelf='Earth',mood='Resolve',hook='A ship should not ride on a single anchor, nor life on a single hope.',ex='Fragment XVI, in the section the book heads Fragments Attributed to Epictetus. ',**EP),
dict(a='Give me by all means the shorter',title='Fragments — The Shorter and Nobler Life',artist='Attributed to Epictetus',shelf='Death',mood='Resolve',hook='Give me by all means the shorter and nobler life, instead of one that is longer but of less account!',ex='Fragment IX, in the section the book heads Fragments Attributed to Epictetus. ',**EP),
dict(id=5199,a='of the party, came last',title='South — The Naked Soul of Man',artist='Ernest Shackleton',date='1919',y=1919,reg='South Georgia',mreg='Europe',gid=5199,fame=62,shelf='Earth',mood='Sublime',
 hook='We had seen God in His splendours, heard the text that Nature renders. We had reached the naked soul of man.',form='Prose',med='Memoir',
 src='South: The Story of Shackleton\'s Last Expedition, 1914-1917 (1919), Project Gutenberg #5199',ex='Chapter X, the end of the crossing of South Georgia, one paragraph; the lines in quotation marks inside it are quoted by Shackleton. '),
dict(id=10012,a='When I first enjoyed this superb view',title='The Mountains of California — The Range of Light',artist='John Muir',date='1894',y=1894,reg='United States (Sierra Nevada, California)',mreg='Americas',gid=10012,fame=60,shelf='Earth',mood='Sublime',
 hook='Then it seemed to me the Sierra should be called not the Nevada, or Snowy Range, but the Range of Light.',form='Prose',med='Nature writing',
 src='The Mountains of California (1894), Project Gutenberg #10012',ex='Chapter I, one paragraph. The book\'s year is from Wikipedia; the file prints none. '),
dict(id=944,a='Width.  The archipelago is a little world',title='The Voyage of the Beagle — That Mystery of Mysteries',artist='Charles Darwin',date='1839; revised 1845',y=1839,reg='Galápagos Islands',mreg='Americas',gid=944,fame=60,shelf='Earth',mood='Sublime',
 hook='Hence, both in space and time, we seem to be brought somewhat near to that great fact--that mystery of mysteries--the first appearance of new beings on this earth.',form='Prose',med='Travel Journal',
 src='The Voyage of the Beagle (1845 edition), Project Gutenberg #944',ex='Chapter XVII, the Galápagos, part of one paragraph from its sentence on the archipelago. Date as on the site\'s other Beagle card. ',cut='The archipelago is a little world'),
dict(id=944,a='self-interest protected our domestic animals',title='The Voyage of the Beagle — Great Is Our Sin',artist='Charles Darwin',date='1839; revised 1845',y=1839,reg='Brazil',mreg='Americas',gid=944,fame=58,shelf='War',mood='Fury',
 hook='if the misery of our poor be caused not by the laws of nature, but by our institutions, great is our sin',form='Prose',med='Travel Journal',
 src='The Voyage of the Beagle (1845 edition), Project Gutenberg #944',ex='Chapter XXI, from the passage against slavery, cut from the sentence that begins It is often attempted. Date as on the site\'s other Beagle card. ',cut='It is often attempted'),
dict(id=8419,a='Great joy in camp',title='The Journals of Lewis and Clark — In View of the Ocian',artist='William Clark',date='November 7, 1805',y=1805,reg='United States (Columbia River)',mreg='Americas',gid=8419,fame=60,shelf='Earth',mood='Sublime',
 hook='Great joy in camp we are in View of the Ocian, this great Pacific Octean which we been So long anxious to See.',form='Diary & notebook',med='Journal',
 src='The Journals of Lewis and Clark, 1804-1806, Project Gutenberg #8419',ex='Clark\'s entry for November 7, 1805, one paragraph, in his own spelling as the file prints it (the file names no editor). '),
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
    if norm(c['hook']) not in norm(full): print('HOOK NOT IN',c['title']); bad+=1
    if nl(c['hook'])[:50] in SITE: print('REPEAT',c['title']); bad+=1; continue
    k=key(c['title'],c['artist']); assert k not in have,c['title']; have.add(k)
    n0+=1; lid=f'LIT-{n0}'; url=f"https://www.gutenberg.org/ebooks/{c['gid']}"
    an=(f"Writing round thirty-seven, 7–8 Dec 2026 (overnight run toward 5,000 writing: explorers, naturalists and sayings). Text cut from {c['src']}, not retyped; the pull quote checked letters-only against it. "+c['ex'])
    y=c['y']
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':y,
       'eraBucket':'1920–Now' if y>1920 else ('1800–1920' if y>=1800 else '1650–1800' if y>=1650 else '1400–1650' if y>=1400 else 'Ancient & Medieval'),'colorFamily':COL[c['mood']],'graphicForm':c['form'],'craftSpec':'',
       'searchTags':('literature quote '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':c['mreg'],'macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':full,'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words42','fame':c['fame'],'labelOnly':True}
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); print(lid,c['title'],'|',full[:100])
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
