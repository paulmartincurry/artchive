import json,re,sys,difflib,html
sys.path.insert(0,'/home/claude/r193'); from wp import wp
exec(open('/home/claude/artchive/tools/round/headlines/hl.py').read())
APPLY='--apply' in sys.argv
def pl(x):
    x=re.sub(r'<!--.*?-->','',x,flags=re.S)
    x=re.sub(r'<ref[^>]*?/>','',x); x=re.sub(r'<ref.*?</ref>','',x,flags=re.S)
    x=re.sub(r'\{\{[Ss]fn[^}]*\}\}','',x); x=re.sub(r'\{\{Refn\|.*?\}\}','',x,flags=re.S)
    x=re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',x); x=x.replace("'''","").replace("''","")
    x=re.sub(r'\{\{(?:nbsp|snd|mdash|dash)\}\}',' ',x); x=html.unescape(x).replace('\xa0',' ')
    x=re.sub(r"\{\{'\}\}","'",x)
    return re.sub(r'\s+',' ',x)
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
L=[w for w in d if w['itemType']!='art']
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
def nl(x): return re.sub(r'[^a-z]','',x.lower())
SITE=' '.join(nl(w.get('hook','')+' '+w.get('fullText','')+' '+w.get('olderText','')) for w in L)
pal={}
for w in L: pal.setdefault(w.get('emotionShort'),w.get('palette'))
SUBJ={'Death':'Skulls & Death','War':'Rebellion & War','God':'Gods & Cosmos','Art':'Mirrors & Gardens','Love':'Mirrors & Gardens','Earth':'Mirrors & Gardens'}
COL={'Dread':'Obsidian & Ink','Melancholy':'Indigo & Prussian','Fury':'Crimson & Rust','Sublime':'Ochre & Gold','Yearning':'Crimson & Rust','Resolve':'Parchment & Bone','Dark Humor':'Verdigris & Forest'}
C33="Short phrases, titles and headlines are not subject to copyright in the US (Copyright Office Circular 33)."
n0=max(int(w['id'][4:]) for w in d if w['id'].startswith('LIT-')); out=[]; bad=0; EV={}
def era(y): return '1920–Now' if y>1920 else ('1800–1920' if y>=1800 else '1650–1800')
def rec(title,artist,date,y,reg,mreg,med,mood,shelf,hook,full,src,note,an,fame,tags,form='Prose',script='',sname=''):
    global n0
    k=key(title,artist); assert k not in have,title; have.add(k)
    assert nl(hook)[:40] not in SITE or len(nl(hook))<14, 'REPEAT '+title
    n0+=1; lid=f'LIT-{n0}'
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':title,'artist':artist,'dateLabel':date,'yearNum':y,'eraBucket':era(y),'colorFamily':COL[mood],'graphicForm':form,'craftSpec':'',
       'searchTags':('headline newspaper front page news press '+tags+' '+artist.lower()).strip(),'region':reg,'medium':med,'subjectShort':SUBJ[shelf],'emotionShort':mood,'macroRegion':mreg,'macroMedium':'Literature & Verse',
       'hook':hook,'excerpt':hook,'fullText':full,'originalScript':script,'scriptName':sname,'imageUrl':'','highResUrl':src,'sourceUrl':src,'museum':'Pocket Poets Canon','note':note,'quote':hook,
       'quoteAuthor':f"{artist} — {title} ({date})",'palette':pal.get(mood),'iconicScore':140,'isSeed':True,'shelf':shelf,'audit':'verified','auditNote':an,'noteRev':4,'noteSource':src if note else '','grow':'headlines','fame':fame}
    if not note: r['labelOnly']=True
    out.append(r); return lid
for h in H:
    if h['kind']=='W':
        x=pl(wp(h['art'],h['lang']))
        if h['art']=='Honolulu Star-Bulletin':
            cm=open('/home/claude/r193/wp/commons_honolulu.txt',encoding='utf8').read()
            assert 'WAR!' in cm and 'OAHU BOMBED BY' in cm and 'JAPANESE PLANES' in cm
        elif nl(h['t'])[:30] not in nl(x) and nl(h['full'])[:30] not in nl(x): print('WORDING NOT IN ARTICLE',h['t']); bad+=1
        for e in h['ev']:
            if re.sub(r'\s+',' ',e) not in x: print('EV MISSING',h['t'],'|',e[:70]); bad+=1
        an=(f"Headlines round, 8 Dec 2026. Wording and every fact in the note checked against the fetched {'German ' if h['lang']=='de' else ''}Wikipedia article {h['src']}. "
            +("The wording of the extra is from the transcription on the Wikimedia Commons file page for its front page (File:Honolulu Star-Bulletin December 7th 1941.jpg); the page sets it in capitals. " if h['art']=='Honolulu Star-Bulletin' else '')
            +("The note is written in English from the German article; the German sentences are kept as evidence. " if h['lang']=='de' else '')+C33)
        hook=h['full'] if h['full']!=h['t'] else h['t']
        lid=rec(h['t'],h['paper'],h['date'],h['y'],h['reg'],h['mreg'],h['med'],h['mood'],h['shelf'],hook,h['full'],h['src'],h['note'],an,h['fame'],h['tags'],script=h['script'],sname=h['sname'])
        EV[lid]={'source':h['src'],'evidence':h['ev']}
    else:
        an=(f"Headlines round, 8 Dec 2026. Wording read by eye from the Library of Congress's scan of the page (Chronicling America), {h['src']}; "
            +("the page sets the headline in capitals, given here in ordinary title case. " if h['caps'] else "given as the page sets it. ")
            +("The longer text adds the page's other headings for the same story. " if '\n' in h['full'] else '')
            +("The note's second sentence is from the New-York Tribune of 16 April 1912, page 1, in the same collection. " if h['note'] else '')
            +"The Library of Congress believes the newspapers in Chronicling America are in the public domain or have no known copyright restrictions. "+C33)
        lid=rec(h['t'],h['paper'],h['date'],h['y'],h['reg'],h['mreg'],h['med'],h['mood'],h['shelf'],h['t'],h['full'],h['src'],h['note'],an,h['fame'],h['tags'])
        if h['note']: EV[lid]={'source':h['src'],'evidence':['FINAL EDITION / NEW YORK, MONDAY, APRIL 15, 1912 (read from the page image)','Now Being Towed to Halifax by the Allen Liner Virginian. (read from the page image)','The White Star liner Titanic sank at 2:20 a. m. yesterday (New-York Tribune, 16 April 1912, page 1, read from the page image)']}
# Santa Claus editorial
ocr=open('/home/claude/r193/santa.txt',encoding='utf8').read(); i=ocr.index('Is There a Santa Claus?'); j=ocr.index('heart of childhood',i); o=ocr[i:j+20]
ra=difflib.SequenceMatcher(None,nl(o),nl('Is There a Santa Claus? '+SANTA),autojunk=False).ratio(); print('santa ocr similarity',round(ra,3)); assert ra>0.9
x=pl(wp('Yes, Virginia, there is a Santa Claus'))
sev=['is a line from an editorial by Francis Pharcellus Church. Written in response to a letter by eight-year-old Virginia O\'Hanlon asking whether Santa Claus was real, the editorial was first published in the New York newspaper The Sun on September 21, 1897.','was initially published uncredited and Church\'s authorship was not disclosed until after his death in 1906','including every year from 1924 to 1950, when the paper ceased publication']
for e in sev:
    if e not in x: print('EV MISSING santa',e[:60]); bad+=1
src='https://www.loc.gov/resource/sn83030272/1897-09-21/ed-1/?sp=6'
lid=rec('Is There a Santa Claus?','Francis Pharcellus Church','21 September 1897',1897,NY,'Americas','Editorial','Yearning','God','Yes, Virginia, there is a Santa Claus.',SANTA,src,
  "Francis Pharcellus Church wrote it in reply to a letter from eight-year-old Virginia O'Hanlon. The Sun of New York printed it unsigned on September 21, 1897, and his authorship was not disclosed until after his death in 1906. The Sun reprinted it every year from 1924 to 1950, when the paper ceased publication.",
  "Headlines round, 8 Dec 2026. The whole editorial, from The Sun (New York), 21 September 1897, page 6, in the Library of Congress's Chronicling America: the scan's OCR text corrected by eye against the page image (the OCR misreads about one word in ten). Names the paper sets in small capitals are given in ordinary case. Author and the note's facts from the fetched Wikipedia article https://en.wikipedia.org/wiki/Yes,_Virginia,_there_is_a_Santa_Claus. Public domain (1897).",
  72,'yes virginia there is a santa claus christmas editorial the sun','Prose')
out[-1]['noteSource']='https://en.wikipedia.org/wiki/Yes,_Virginia,_there_is_a_Santa_Claus'; EV[lid]={'source':out[-1]['noteSource'],'evidence':sev}
for r in out: print(r['id'],r['artist'],'|',r['title'][:60],'|',r['dateLabel'])
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:])
    json.dump(EV,open('/home/claude/artchive/data/headlines-notes.json','w'),ensure_ascii=False,indent=1); print('APPLIED')
