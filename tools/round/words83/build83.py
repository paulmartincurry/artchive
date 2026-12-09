import json,re,sys
sys.path.insert(0,'/home/claude/r96'); from lib import *
APPLY='--apply' in sys.argv
def M(artist,reg,mreg,fame,form,med,tr=None):
    d=dict(artist=artist,reg=reg,mreg=mreg,fame=fame,form=form,med=med)
    if tr: d['translator']=tr
    return d
CH=M('Nicolas Chamfort','France (Paris)','Europe',50,'Prose','Maxim','William G. Hutchison')
TH=M('Theophrastus','Greece (Athens)','Europe',50,'Prose','Character sketch','Charles E. Bennett and William A. Hammond')
CO=M('Samuel Taylor Coleridge','England (Highgate)','Europe',55,'Prose','Table talk')
NT=M('Friedrich Nietzsche','Germany / Italy (Turin)','Europe',55,'Prose','Aphorism','Anthony M. Ludovici')
SJ=M('Samuel Johnson','England (London)','Europe',55,'Prose','Essay')
XE=M('Xenophon','Greece (Athens)','Europe',50,'Prose','Memoir','Edward Bysshe')
HZ=M('William Hazlitt','England (London)','Europe',50,'Prose','Essay')
CI=M('Marcus Tullius Cicero','Rome','Europe',55,'Prose','Dialogue','E. S. Shuckburgh')
TJ=M('Henry David Thoreau','United States (Concord)','Americas',55,'Prose','Journal')
MA=M('Marcus Aurelius','Rome','Europe',55,'Prose','Meditation','George Long')
PA=M('Blaise Pascal','France','Europe',55,'Prose','Aphorism','W. F. Trotter')
CL=M('Charles Lamb','England (London)','Europe',50,'Prose','Letter')
WA=M('Horace Walpole','England (London)','Europe',45,'Prose','Letter')
LB=M('Jean de La Bruyère','France','Europe',50,'Prose','Maxim','Henri Van Laun')
HA=M('George Savile, Marquess of Halifax','England','Europe',45,'Prose','Maxim')
HU=M('T. H. Huxley','England (London)','Europe',50,'Prose','Aphorism')
EA=M('John Earle','England','Europe',45,'Prose','Character sketch')
BR=M('Sir Thomas Browne','England (Norwich)','Europe',55,'Prose','Treatise')
AMM=M('Henri-Frédéric Amiel','Switzerland (Geneva)','Europe',48,'Prose','Journal','Mrs Humphry Ward')
BU=M('John Burroughs','United States (New York)','Americas',45,'Prose','Nature essay')
MU=M('John Muir','United States / Alaska','Americas',50,'Prose','Travel writing')
SW=M('Jonathan Swift','Ireland / England','Europe',55,'Prose','Satire')
GK=M('G. K. Chesterton','England (London)','Europe',50,'Prose','Essay')
G=lambda gid,src,**k: dict(id=gid,gid=gid,src=src,**k)
exec(open('/home/claude/artchive/tools/round/words83/parts83.py').read())
C=E1
P='/home/claude/artchive/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
L=[w for w in d if w['itemType']!='art']
def key(t,a): return re.sub(r'[^a-z0-9]','',re.sub(r'\(.*?\)','',t).lower())+'|'+re.sub(r'[^a-z0-9]','',a.lower())
have={key(w['title'],w['artist']) for w in d}
pal={}
for w in L: pal.setdefault(w.get('emotionShort'),w.get('palette'))
SUBJ={'Death':'Skulls & Death','War':'Rebellion & War','God':'Gods & Cosmos','Art':'Mirrors & Gardens','Love':'Mirrors & Gardens','Earth':'Mirrors & Gardens'}
COL={'Dread':'Obsidian & Ink','Melancholy':'Indigo & Prussian','Fury':'Crimson & Rust','Sublime':'Ochre & Gold','Yearning':'Crimson & Rust','Resolve':'Parchment & Bone','Dark Humor':'Verdigris & Forest'}
def nl(x): return re.sub(r'[^a-z]','',x.lower())
SITE=' '.join(nl(w.get('hook','')+' '+w.get('fullText','')+' '+w.get('olderText','')) for w in L)
from collections import Counter
print(Counter(c['artist'] for c in C).most_common(), len(C))
n0=max(int(w['id'][4:]) for w in d if w['id'].startswith('LIT-')); out=[]; bad=0
for c in C:
    c['hook']=c.get('hook')
    if c.get('poem'):
        raw=load(c['id']); L0=raw.split('\n'); st=[k for k,l in enumerate(L0) if norm(l).startswith(norm(c['a']))]; assert len(st)>=c.get('sn',1),(c['title'],len(st)); st=st[c.get('sn',1)-1]
        en=[k for k in range(st,len(L0)) if (L0[k].strip()==c['pe'] if c.get('pex') else norm(c['pe']) in norm(L0[k]))]; assert en,c['title']
        if c.get('pel'):
            nx=next(k for k in range(st+1,len(L0)) if re.match(r'\s*_\d+_?\._? _',L0[k])); en=[k for k in en if k<nx][-1]
        else: en=en[c.get('pen',1)-1]
        if c.get('rn'):
            k=st-1
            while not re.fullmatch(r'\s*[IVXLC]+\.?\s*',L0[k]): k-=1
            c['title']=c['title'].replace('{rn}',L0[k].strip().rstrip('.'))
        seg=L0[st:en+1]
        if c['gid']==66619:
            o5=[]; gl=False
            for x in seg:
                if re.match(r'\s*_\d+\._ \S+\]',x) or re.match(r'     \S+\] ',x): gl=True; continue
                if gl and re.match(r'     \S',x): continue
                if not x.strip(): 
                    o5.append(x); continue
                gl=False; o5.append(x)
            seg=[x.replace("'",'’') for x in o5]
        if c.get('lnum'): seg=[re.sub(r'\s{3,}\d+\s*$','',x) for x in seg]
        seg=[re.sub(r'\[[A-Z0-9]+\]|<\d+\.\d+>','',x) for x in seg] if c.get('fn') else seg
        if c.get('noill'): seg=[x for x in seg if not x.strip().startswith('[Illustration')]
        if c.get('dl'): seg=[x for x in seg if not re.search(c['dl'],x)]
        if c.get('wrapc'):
            out2=[]
            for l in seg:
                ind=len(l)-len(l.lstrip())
                if out2 and l.strip() and out2[-1].strip() and l.strip()[0].islower() and ind>len(out2[-1])-len(out2[-1].lstrip()): out2[-1]=out2[-1].rstrip()+' '+l.strip()
                else: out2.append(l)
            seg=out2
        if c.get('wrapw'):
            o6=[]
            for l in seg:
                if o6 and l.strip() and o6[-1].strip() and len(l)-len(l.lstrip())>=5: o6[-1]=o6[-1].rstrip()+' '+l.strip()
                else: o6.append(l)
            seg=o6
        if c.get('wraps'):
            o3=[]
            for l in seg:
                if o3 and l.strip() and o3[-1].strip() and len(l.strip())<=c['wraps']: o3[-1]=o3[-1].rstrip()+' '+l.strip()
                else: o3.append(l)
            seg=[re.sub(r'(?<=\S) {2,}',' ',x) for x in o3]
        if c.get('belloc'):
            o4=[]
            for l in seg:
                if not l.strip() or l.strip()=='[Illustration]' or re.fullmatch(r'[\s.*]+',l): continue
                ind=len(l)-len(l.lstrip())
                if o4 and (ind>4 or len(o4[-1].strip())<10): o4[-1]=o4[-1].rstrip()+('' if o4[-1].rstrip().endswith('--') else ' ')+l.strip()
                else: o4.append(l)
            seg=o4
        seg=['' if x.strip() and re.fullmatch(r'[\s.*]+',x) else x for x in seg]
        if c.get('noroman'): seg=['' if re.fullmatch(r'\s*[IVX]+\.?\s*',x) else x for x in seg]
        seg=[re.sub(r'(?<=\S) {2,}',' ',x.replace('_','')) for x in seg]
        stz=[[]]
        for l in seg:
            if l.strip(): stz[-1].append(l.strip())
            elif stz[-1]: stz.append([])
        stz=[x for x in stz if x]
        for j in sorted(c.get('join',[]),reverse=True): stz[j-1]+=stz[j]; del stz[j]
        full='\n\n'.join('\n'.join(x) for x in stz).replace('---','—').replace('--','—')
        if c['gid']==5720: full=re.sub(r'-(?=\n|$)','—',full.replace(',-',',—'))
        full=full.replace("I'M going","I'm going").replace('“AH, are','“Ah, are')
        full=re.sub(r'^([“"_]?)([A-Z])([A-Z’\']+)\b',lambda m:m.group(1)+m.group(2)+m.group(3).lower(),full)
        full=re.sub(r'^I ([A-Z])([A-Z]+)\b',lambda m:'I '+m.group(1).lower()+m.group(2).lower(),full)
        full=re.sub(r'^([A-Z][a-z]*) ([A-Z])([A-Z]+)\b',lambda m:m.group(1)+' '+(m.group(2)+m.group(3)).lower() if m.group(1)!='I' else m.group(0),full) if c.get('dc2') else full
        fl=full.replace('\n\n','\n').split('\n')
        if c.get('hl'): c['hook']='\n'.join(fl[:c['hl']])
        if c.get('hlast'): c['hook']='\n'.join(fl[-c['hlast']:])
        if c.get('hf'):
            j=[i for i,x in enumerate(fl) if norm(x).startswith(norm(c['hf']))][0]; c['hook']='\n'.join(fl[j:j+c.get('hn',2)])
        c['hook']=c['hook'] or full.split('\n\n')[0]
        if norm(c['hook']) not in norm(full): print('HOOK NOT IN',c['title']); bad+=1
        if nl(c['hook'])[:50] in SITE or nl(full)[:60] in SITE: print('REPEAT',c['title']); bad+=1; continue
    else:
      P2=paras(load(c['id'])); q=norm(c['a']); hit=[p for p in P2 if norm(p).startswith(q)] or [p for p in P2 if q in norm(p)]
      assert hit,c['title']; hi=P2.index(hit[0])
      if c.get('np'): full='\n\n'.join(re.sub(r'\s+',' ',x).strip() for x in P2[hi:hi+c['np']] if not x.strip().startswith('['))
      else: full=re.sub(r'\s+',' ',hit[0]).strip()
      full=re.sub(r'^_[A-Z][a-z]+\.? \d+\._\s*','',full)
      full=re.sub(r'^\(\d+\.\) ','',full);full=re.sub(r'^[IVXL]+\. ','',full);full=re.sub(r'\[[A-Z]{1,2}\]','',full);full=re.sub(r'^\d+\.(--)? ?','',full).replace('_','');full=re.sub(r'\[\d+\]','',full);full=re.sub(r'\s*--\[[^\]]*\]--\s*',' ',full)
      if c.get('bare'): full=re.sub(r'(?<=[a-z,;:]) \d{1,3}(?= )','',full)
      if c.get('hy'): full=re.sub(r'(?<=\w)- (?=\w)','-',full)
      full=full.strip()
      def loc(ph,end=False,frm=0):
          m=re.compile(r'\W+'.join(map(re.escape,re.findall(r"\w+",ph)))).search(full,frm); 
          if not m: print('NOLOC',c['title'],'|',ph); return len(full) if end else 0
          if not end: return m.start()
          e=m.end()
          while e<len(full) and full[e] in '.,;:!?”"\'’)': e+=1
          return e
      full=re.sub(r'^[—-]+\s*','',full)
      if c.get('drop'): assert c['drop'] in full; full=full.replace(c['drop'],'').replace('  ',' ')
      if c.get('cs'): full=full[loc(c['cs']):]
      if c.get('ce'): full=full[:loc(c['ce'],True)]
      full=full.strip().rstrip(';:,').strip()
      if c.get('cs') and full[0].islower(): full=full[0].upper()+full[1:]; c['ex']+=' The passage starts mid-sentence in the source; its first letter is capitalised here.'
      if c.get('ce') and full[-1] not in '.!?”"\'’': full+='.'; c['ex']+=' The passage stops mid-sentence in the source; a full stop stands in place of its comma, colon or semicolon.'
      if full.endswith('"') and full.count('"')%2==1: full=full[:-1]
      if c.get('hs'): c['hook']=full[loc(c['hs']):loc(c['he'],True,loc(c['hs']))].rstrip(';:,')
      if c.get('strq'): full=full.lstrip('“').strip()
      if c.get('cut'): full=full[full.index(c['cut']):]
      if c.get('end'): full=full[:full.index(c['end'])+len(c['end'])]
      full=re.sub(r'”$','',full) if c.get('strq') else full
      if c.get('decap'): full=re.sub(r"^([’']?)([A-Z])([A-Z]+)\b",lambda m:m.group(1)+m.group(2)+m.group(3).lower(),full)
      if c.get('decap'): full=re.sub(r'^(A|An) ([A-Z])([A-Z]+)\b',lambda m:m.group(1)+' '+(m.group(2)+m.group(3)).lower(),re.sub(r'^AN\b','An',full))
      full=full.replace('Madame DE ROCHEFORT','Madame de Rochefort').replace('---','—').replace('--','—').replace(' +',' ')
      full=re.sub(r' +',' ',full).strip()
      c['hook']=c['hook'] or full
      c['hook']=c['hook'].replace('---','—').replace('--','—')
      if c['hook'].endswith(')') and '(' not in c['hook']: c['hook']=c['hook'][:-1]
      for q_ in ('"','”','’'):
          if c['hook'].endswith(q_) and c['hook'].count(q_)%2==1 and not any(o_ in c['hook'] for o_ in ('“','‘')): c['hook']=c['hook'][:-1]
      if norm(c['hook']) not in norm(full): print('HOOK NOT IN',c['title']); bad+=1
      if nl(c['hook'])[:50] in SITE or nl(full)[:60] in SITE: print('REPEAT',c['title']); bad+=1; continue
    k=key(c['title'],c['artist']); assert k not in have,c['title']; have.add(k)
    n0+=1; lid=f'LIT-{n0}'; url=f"https://www.gutenberg.org/ebooks/{c['gid']}"
    an=(f"Writing round seventy-eight, 9 Dec 2026 (run toward 5,000 writing, a mixed round: Milton's Areopagitica, Austen, Thackeray, Mary Shelley, Melville, George Eliot, Nietzsche, Dostoevsky, Darwin, Lincoln, Jefferson and others in prose; Whitman, The Oxford Book of English Verse and The Book of American Negro Poetry in verse). Text cut from {c['src']} by paragraph and phrase, not retyped; the pull quote checked letters-only against it and against every writing piece on the site. {c['ex']}")
    y=c['y']
    r={'id':lid,'pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':c['title'],'artist':c['artist'],'dateLabel':c['date'],'yearNum':y,
       'eraBucket':'1920–Now' if y>1920 else ('1800–1920' if y>=1800 else '1650–1800' if y>=1650 else '1400–1650' if y>=1400 else 'Ancient & Medieval'),'colorFamily':COL[c['mood']],'graphicForm':c['form'],'craftSpec':'',
       'searchTags':('literature quote '+c['med'].lower()+' '+c['artist'].lower()),'region':c['reg'],'medium':c['med'],
       'subjectShort':SUBJ[c['shelf']],'emotionShort':c['mood'],'macroRegion':c['mreg'],'macroMedium':'Literature & Verse',
       'hook':c['hook'],'excerpt':c['hook'],'fullText':full,'originalScript':'','scriptName':'','imageUrl':'','highResUrl':url,'sourceUrl':url,
       'museum':'Pocket Poets Canon','note':'','quote':c['hook'],'quoteAuthor':f"{c['artist']} — {c['title']} ({c['date'].split(';')[0]})",
       'palette':pal.get(c['mood']),'iconicScore':140,'isSeed':True,'shelf':c['shelf'],'audit':'verified','auditNote':an,'noteRev':4,'noteSource':'',
       'grow':'words83','fame':c['fame'],'labelOnly':True}
    if c.get('translator'): r['translator']=c['translator']
    out.append(r); (print('@@',lid,c['title'],'| n=',len(full.split(chr(10))),'| F:',full.split(chr(10))[0][:50],'| L:',full.split(chr(10))[-1][:60],'| H:',c['hook'].replace(chr(10),' / ')[:230]) if 'SUM' in sys.argv else None); print('   HOOK',len(c['hook']),c['hook'][:260]) if 'HK' in sys.argv else None; print(lid,c['title'],'|',full[:110]) if 'SHOW' not in sys.argv else print(lid,c['title'],'||',full,'\n')
print('bad',bad,'new',len(out))
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
