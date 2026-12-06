import json,re,sys,collections
APPLY='--apply' in sys.argv
C=[c for c in json.load(open('/home/claude/r162w/cut29.json')) if True]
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
MR['Scotland']='Europe'; MR['Latin America']='Americas'; MR['China (Tang Dynasty)']='East & Inner Asia'; MR['Belgium']='Europe'; MR['Wales']='Europe'; MR['Canada']='Americas'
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
    an=(f"Writing round twenty-four, 6 Dec 2026 (Paul: writing creeps up with the art toward 20,000, leaning on plain speech that reads modern). "
        f"Text cut by line or paragraph from {c['src']}, not retyped; the pull quote checked letters-only against it. ")
    if c.get('mag'):
        lead='"This etext was produced from '+c['mag']+'."'
        an+="The file's own note: "+lead+' and "Extensive research did not uncover any evidence that the U.S. copyright on this publication was renewed." Free in the United States on that documented non-renewal; take down at once if a rights holder asks. '

    if c['full'].count('”')>c['full'].count('“'): c['full']='“'+c['full']; an+='The opening quotation mark, outside the cut, is restored. '
    DN={11:"The file prints no date; Alice's Adventures in Wonderland was published by Macmillan in 1865 (Wikipedia). ",12:"The file prints no date; Through the Looking-Glass was published by Macmillan in December 1871 (Wikipedia). ",55:"The file prints no date; The Wonderful Wizard of Oz was published in 1900 (Wikipedia). ",16:"The file prints no date; Peter and Wendy was published in 1911 (Wikipedia). ",74:"The file prints no date; The Adventures of Tom Sawyer was published in 1876 (Wikipedia). ",514:"The file prints no date; this passage is from the first part of Little Women, published in 1868 (Wikipedia). ",45:"The file prints no date; Anne of Green Gables was published in 1908 (Wikipedia). ",113:"The file prints no date; The Secret Garden was published in book form in 1911 (Wikipedia). ",289:"The file prints no date; The Wind in the Willows was published in 1908 (Wikipedia). ",2781:"The file prints no date; Just So Stories was published in 1902 (Wikipedia). ",2852:"The file prints no date; The Hound of the Baskervilles was published in book form in 1902 (Wikipedia). ",5230:"The file prints no date; The Invisible Man was published in book form in 1897 (Wikipedia). ",209:"The file prints no date; The Turn of the Screw was first published in 1898 (Wikipedia). ",45524:"The Open Boat was first published in 1897 (Wikipedia); this file is the 1898 collection. ",233:"The file prints no date; Sister Carrie was published in 1900 (Wikipedia). "}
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
       'grow':'words29','fame':65 if c['artist'] in ('Lewis Carroll','L. Frank Baum','J. M. Barrie','Mark Twain','Louisa May Alcott','L. M. Montgomery','Kenneth Grahame','Arthur Conan Doyle','H. G. Wells','Rudyard Kipling') else 60,'labelOnly':True}
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); print(lid,c['title'][:50],'|',c['artist'])
if APPLY:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED',len(out))
