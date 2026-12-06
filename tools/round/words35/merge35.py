import json,re,sys,collections
APPLY='--apply' in sys.argv
C=[c for c in json.load(open('/home/claude/r170w/cut35.json')) if True]
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
L=[w for w in d if w['itemType']!='art']
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
pal={}
for w in L: pal.setdefault(w.get('emotionShort'),w.get('palette'))
SUBJ={'Death':'Skulls & Death','War':'Rebellion & War','God':'Gods & Cosmos','Art':'Mirrors & Gardens','Love':'Mirrors & Gardens','Earth':'Mirrors & Gardens'}
COL={'Dread':'Obsidian & Ink','Melancholy':'Indigo & Prussian','Fury':'Crimson & Rust','Sublime':'Ochre & Gold','Yearning':'Crimson & Rust','Resolve':'Parchment & Bone','Dark Humor':'Verdigris & Forest'}
MR={'United States':'Americas','England':'Europe','Austria':'Europe','Germany':'Europe','Ireland':'Europe','Italy':'Europe','France':'Europe','Arabia':'Near East & South Asia','Caribbean':'Americas','Mexico':'Americas','Czech lands':'Europe'}
MR['France']='Europe'; MR['Russia']='Europe'; MR['India']='Near East & South Asia'; MR['New Zealand']='Africa, Oceania & Indigenous Americas'; MR.update({'Japan':'East & Inner Asia','Turkey':'Near East & South Asia','Greece':'Europe','Spain':'Europe'})
MR['Scotland']='Europe'; MR['Latin America']='Americas'; MR['China (Tang Dynasty)']='East & Inner Asia'; MR['Belgium']='Europe'; MR['Wales']='Europe'; MR['Canada']='Americas'; MR['Russia']='Europe'; MR['Africa']='Africa, Oceania & Indigenous Americas'; MR['Oceania']='Africa, Oceania & Indigenous Americas'
def nl(x): return re.sub(r'[^a-z]','',x.lower())
SITE=' '.join(nl(w.get('hook','')+' '+w.get('fullText','')) for w in L)
n0=max(int(w['id'][4:]) for w in d if w['id'].startswith('LIT-')); out=[]
for c in C:
    if c['full'].startswith('There is no man'): c['full']='"'+c['full']; c['xnote']='The opening quotation mark, outside the cut, is restored. '
    assert nl(c['hook'])[:60] not in SITE,('REPEAT',c['title'])
    k=key(c['title'],c['artist']); assert k not in have,(c['title']); have.add(k)
    n0+=1; lid=f'LIT-{n0}'
    gf='Verse & Epigraph' if c['k']=='V' else ('Aphorism & Treatise' if c['med']=='Essay' else 'Fever Prose & Monologue')
    gid=re.search(r'#(\d+)',c['src']).group(1); url=f'https://www.gutenberg.org/ebooks/{gid}'
    an=(f"Writing round thirty, 6 Dec 2026 (Paul: writing creeps up with the art toward 20,000, leaning on plain speech that reads modern). "
        f"Text cut by line or paragraph from {c['src']}, not retyped; the pull quote checked letters-only against it. ")
    if c.get('mag'):
        lead='"This etext was produced from '+c['mag']+'."'
        an+="The file's own note: "+lead+' and "Extensive research did not uncover any evidence that the U.S. copyright on this publication was renewed." Free in the United States on that documented non-renewal; take down at once if a rights holder asks. '

    if c['full'].count('”')>c['full'].count('“'): c['full']='“'+c['full']; an+='The opening quotation mark, outside the cut, is restored. '
    DN={696: 'The file prints no date; The Castle of Otranto was published in 1764 (Wikipedia). ', 9611: "The passage is from Fielding's own preface; the file prints no date for the novel, which was published in 1742 (Wikipedia). ", 3177: 'The file prints no date; Roughing It was published in 1872 (Wikipedia). ', 1709: 'The file prints no date; New Grub Street was published in 1891 (Wikipedia). ', 482: 'The file prints no date; The Woodlanders was published in book form in 1887 (Wikipedia). ', 165: 'The file prints no date; McTeague was published in 1899 (Wikipedia). ', 624: 'The file prints no date; Looking Backward was published in 1888 (Wikipedia). ', 86: "The file prints no date; A Connecticut Yankee in King Arthur's Court was published in 1889 (Wikipedia). ", 1300: 'The file prints no date; Riders of the Purple Sage was published in 1912 (Wikipedia). ', 967: 'The file prints no date; Nicholas Nickleby was published in book form in 1839 (Wikipedia). ', 619: 'The file prints no date; The Warden was published in 1855 (Wikipedia). '}
    an+=DN.get(c['id'],'')
    if c.get('xnote'): an+=c['xnote']
    if c.get('wrap3') or c.get('wrap4') or c.get('wrap6'): an+="Long lines that the file wraps onto an indented second line are joined. "
    if c.get('wrap'): an+="Long lines that the file wraps onto an indented second line are joined. "
    if c['id']==65636 or c['id']==63532: an+="The translator's dedication in the file is dated July 31, 1923; the French was published in 1919. "
    if c['id']==72890: an+="The book's own note says these stories were written at various dates previous to 1914; the date line gives that and the collection's year. "
    if c['id']==11870: an+="The story first appeared in The Strand Magazine in April 1904 (Wikipedia, The Country of the Blind); the date line gives that year. "
    if c['id']==2817: an+="The file prints no date; Chamber Music was published by Elkin Mathews in 1907 (Wikipedia). "
    if c['id']==1605: an+="The file prints no date; the novel was published in 1912 (Wikipedia). "
    if c['id']==3021: an+="The file prints no date; A Boy's Will was published by David Nutt in 1913 (Wikipedia). "
    if c['id']==14757 and c['date']=='1919': an+="The file does not date this poem; the date line gives the year of this collection. "
    if c['id']==3688: an+="The file's own dates give 1911. "
    if c.get('decap'): an+="The first word, set in capitals by the book's typography, is given in ordinary case. "
    if c.get('fn'): an+="The edition's footnote numbers are left out. "
    if c.get('keepindent'): an+="Indents kept from the Gutenberg text as no-break spaces. "
    an+="Double hyphens set as dashes, italics underscores dropped."
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':c['y'],
       'eraBucket':'1920–Now' if c['y']>1920 else ('1800–1920' if c['y']>=1800 else 'Ancient & Medieval'),'colorFamily':COL[c['mood']],'graphicForm':gf,'craftSpec':'',
       'searchTags':('literature quote '+gf.lower()+' '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':MR[c['reg']],'macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':c['full'],'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words35','fame':65 if c['artist'] in ('Mark Twain','Charles Dickens','Thomas Hardy','Horace Walpole','Henry Fielding','Anthony Trollope') else 60,'labelOnly':True}
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); print(lid,c['title'][:50],'|',c['artist'])
if APPLY:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED',len(out))
