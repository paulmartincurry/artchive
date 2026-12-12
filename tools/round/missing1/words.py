# Missing-and-free writing from the persona tests (12 Dec 2026). Cut from Gutenberg files in /home/claude/r201 by line range, not retyped.
import json,sys,re
APPLY='--apply' in sys.argv
R='/home/user/artchive'; P=R+'/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
def lines(gid,a,b,dedent=True):
    L=open(f'/home/claude/r201/{gid}.txt',encoding='utf8').read().split('\n')[a-1:b]
    L=[re.sub(r'\s+\d+$','',l) for l in L]
    return '\n'.join(l.strip() for l in L).strip()
def para(gid,a,b): return re.sub(r'\s+',' ',lines(gid,a,b)).replace('--','—').strip()
pal={};col={}
for w in d:
    if w['itemType']=='literature': pal.setdefault(w['emotionShort'],w.get('palette')); col.setdefault(w['emotionShort'],w.get('colorFamily'))
C=[ # gid, title, artist, date, year, form, medium, region, mreg, place, shelf, subj, mood, full, hook, fame, aliases, datenote
 (1524,'Hamlet — Brevity Is the Soul of Wit (Act II, Scene II)','William Shakespeare','c. 1600',1600,'Verse & Epigraph','Play','England','Europe','Europe','Art','Mirrors & Gardens','Dark Humor',
  lines(1524,1951,1961),'Therefore, since brevity is the soul of wit,\nAnd tediousness the limbs and outward flourishes,\nI will be brief.',80,'brevity is the soul of wit, polonius','Date as the site gives Hamlet elsewhere.'),
 (24280,'Endymion — A Thing of Beauty (Book I)','John Keats','1818',1818,'Poem','Poem','England','Europe','Europe','Art','Mirrors & Gardens','Sublime',
  lines(24280,112,116),'A thing of beauty is a joy for ever:\nIts loveliness increases; it will never\nPass into nothingness',85,'a thing of beauty is a joy forever','The file prints the preface dated April 10, 1818; Endymion was published that year. The opening sentence.'),
 (37134,'Omit Needless Words','William Strunk Jr.','1918',1918,'Aphorism & Treatise','Essay','United States','Americas','North America','Art','Mirrors & Gardens','Resolve',
  para(37134,971,976),'Omit needless words.' if False else 'A sentence should contain no unnecessary words, a paragraph no unnecessary sentences, for the same reason that a drawing should have no unnecessary lines and a machine no unnecessary parts.',70,'omit needless words, the elements of style, strunk and white, make every word tell','From The Elements of Style (privately printed at Cornell, 1918; the file prints copyright 1918, 1919 and 1920). The heading "13. Omit needless words." is the title.'),
 (3026,'A Servant to Servants — The Best Way Out Is Always Through','Robert Frost','1914',1914,'Poem','Poem','United States','Americas','North America','Earth','Mirrors & Gardens','Resolve',
  lines(3026,1053,1063).replace('--','—'),'He says the best way out is always through.\nAnd I agree to that, or in so far\nAs that I can see no way out but through',70,'the best way out is always through, north of boston','From North of Boston (1914, per Wikipedia; the file prints no date). A passage of the dramatic monologue, not the whole poem.'),
 (7256,'The Gift of the Magi — They Are the Magi','O. Henry','1905',1905,'Prose','Short story','United States','Americas','North America','Love','Mirrors & Gardens','Yearning',
  para(7256,245,254),'Of all who give and receive gifts, such as they are wisest. Everywhere they are wisest. They are the magi.',80,'gift of the magi, della and jim, christmas story','The closing paragraph. First published December 1905 (per Wikipedia; the file prints no date).'),
 (57795,'Tradition and the Individual Talent — An Escape from Emotion','T. S. Eliot','1920',1920,'Aphorism & Treatise','Essay','England','Europe','Europe','Art','Mirrors & Gardens','Resolve',
  para(57795,1703,1712).split('story. ',1)[1],'Poetry is not a turning loose of emotion, but an escape from emotion; it is not the expression of personality, but an escape from personality.',75,'tradition and the individual talent, escape from personality, the sacred wood','From The Sacred Wood (London, 1920, as the file prints); the essay first appeared in The Egoist, 1919.'),
]
def nl(x): return re.sub(r'[^a-z]','',x.lower())
SITE=' '.join(nl(w.get('hook',''))+' '+nl(w.get('fullText','')) for w in d if w['itemType']=='literature')
n0=max(int(w['id'][4:]) for w in d if w['id'].startswith('LIT-')); out=[]; bad=0
for gid,t,a,dl,y,form,med,reg,mreg,place,shelf,subj,mood,full,hook,fame,al,dn in C:
    if nl(hook) not in nl(full): print('HOOK NOT IN',t); bad+=1
    if nl(hook)[:40] in SITE: print('REPEAT',t); bad+=1
    n0+=1; url=f'https://www.gutenberg.org/ebooks/{gid}'
    r={'id':f'LIT-{n0}','itemType':'literature','title':t,'artist':a,'dateLabel':dl,'yearNum':y,'eraBucket':'1800–1920' if y>=1800 else '1400–1650' if y<1650 else '1650–1800',
       'colorFamily':col.get(mood),'graphicForm':form,'searchTags':'literature quote '+med.lower()+' '+a.lower(),'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,
       'macroRegion':mreg,'macroMedium':'Literature & Verse','hook':hook,'excerpt':hook,'fullText':full,'imageUrl':'','highResUrl':url,'sourceUrl':url,'museum':'Project Gutenberg',
       'note':'','palette':pal.get(mood),'iconicScore':140,'isSeed':True,'shelf':shelf,'audit':'verified','grow':'missing','fame':fame,'labelOnly':True,'place':place,'aliases':al,
       'auditNote':f'Missing-and-free round, 12 Dec 2026: named as missing by the persona tests of 11 Dec. Text cut from Project Gutenberg #{gid} by line range, not retyped; the pull quote checked letters-only against it and against every writing piece on the site. {dn}'}
    out.append(r); print(r['id'],t,'|',hook[:80].replace('\n',' / '))
print('bad',bad)
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
