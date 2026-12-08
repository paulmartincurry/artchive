import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import *
APPLY='--apply' in sys.argv
def M(artist,reg,mreg,fame,form,med,tr=None):
    d=dict(artist=artist,reg=reg,mreg=mreg,fame=fame,form=form,med=med)
    if tr: d['translator']=tr
    return d
EP=M('Epictetus','Roman Empire (Nicopolis)','Europe',55,'Prose','Maxim','Hastings Crossley')
SJ=M('Samuel Johnson','England (London)','Europe',55,'Prose','Novel')
BR=M('Sir Thomas Browne','England (Norwich)','Europe',55,'Prose','Treatise')
GO=M('Johann Wolfgang von Goethe','Germany (Weimar)','Europe',55,'Prose','Maxim','Bailey Saunders')
LB=M('Jean de La Bruyère','France','Europe',50,'Prose','Maxim','Henri Van Laun')
NI=M('Friedrich Nietzsche','Germany / Italy (Genoa)','Europe',55,'Prose','Aphorism','John McFarland Kennedy')
RU=M('John Ruskin','England (London)','Europe',55,'Prose','Essay')
BU=M('Robert Burton','England (Oxford)','Europe',55,'Prose','Treatise')
HA=M('George Savile, Marquess of Halifax','England','Europe',45,'Prose','Maxim')
HU=M('T. H. Huxley','England (London)','Europe',50,'Prose','Aphorism')
EA=M('John Earle','England','Europe',45,'Prose','Character sketch')
HZ=M('William Hazlitt','England','Europe',50,'Prose','Essay')
G=lambda gid,src,**k: dict(id=gid,gid=gid,src=src,**k)
exec(open('/home/claude/artchive/tools/round/words62/parts.py').read())
C=E1+E2+E3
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
    P2=paras(load(c['id'])); q=norm(c['a']); hit=[p for p in P2 if norm(p).startswith(q)] or [p for p in P2 if q in norm(p)]
    assert hit,c['title']; hi=P2.index(hit[0]); full=re.sub(r'\s+',' ',hit[0]).strip() if not c.get('np') else '\n\n'.join(re.sub(r'\s+',' ',x).strip() for x in P2[hi:hi+c['np']])
    full=re.sub(r'^\(\d+\.\) ','',full);full=re.sub(r'^[IVXL]+\. ','',full);full=re.sub(r'\[[A-Z]{1,2}\]','',full);full=re.sub(r'^\d+\.(--)? ?','',full).replace('_','');full=re.sub(r'\[\d+\]','',full);full=re.sub(r'\s*--\[[^\]]*\]--\s*',' ',full)
    if c.get('cut'): full=full[full.index(c['cut']):]
    if c.get('end'): full=full[:full.index(c['end'])+len(c['end'])]
    full=full.replace('--','—')
    if c.get('np'): full=full.replace('\n\n—','\n\n--')
    c['hook']=c['hook'] or full
    if norm(c['hook']) not in norm(full): print('HOOK NOT IN',c['title']); bad+=1
    if nl(c['hook'])[:50] in SITE: print('REPEAT',c['title']); bad+=1; continue
    k=key(c['title'],c['artist']); assert k not in have,c['title']; have.add(k)
    n0+=1; lid=f'LIT-{n0}'; url=f"https://www.gutenberg.org/ebooks/{c['gid']}"
    an=(f"Writing round fifty-seven, 8 Dec 2026 (run toward 5,000 writing: Epictetus, Johnson, Browne, Goethe, La Bruyère, Nietzsche, Ruskin, Burton, Halifax, Huxley, Earle, Hazlitt). Text cut from {c['src']}, not retyped; the pull quote checked letters-only against it. "+c['ex']+(' Paragraph trimmed to the passage around the pull quote.' if c.get('cut') else ''))
    y=c['y']
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':y,
       'eraBucket':'1920–Now' if y>1920 else ('1800–1920' if y>=1800 else '1650–1800' if y>=1650 else '1400–1650' if y>=1400 else 'Ancient & Medieval'),'colorFamily':COL[c['mood']],'graphicForm':c['form'],'craftSpec':'',
       'searchTags':('literature quote '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':c['mreg'],'macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':full,'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words62','fame':c['fame'],'labelOnly':True}
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); print(lid,c['title'],'|',full[:100])
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
