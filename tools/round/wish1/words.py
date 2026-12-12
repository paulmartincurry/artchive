# Wishlist round writing (12 Dec 2026): The Story of an Hour from its first printing, and Shock-headed Peter.
import json,sys,re
APPLY='--apply' in sys.argv
R='/home/user/artchive'; P=R+'/data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
pal={};col={}
for w in d:
    if w['itemType']=='literature': pal.setdefault(w['emotionShort'],w.get('palette')); col.setdefault(w['emotionShort'],w.get('colorFamily'))
hour=open('/home/claude/r210/hour.txt',encoding='utf8').read()
L=open('/home/claude/r210/12116.txt',encoding='utf8').read().split('\n')
peter='\n'.join(l.strip() for l in L[47:55])
C=[('The Story of an Hour','Kate Chopin','1894',1894,'Prose','Short story','United States','Americas','North America','Love','Mirrors & Gardens','Yearning',hour,
    'There would be no one to live for during those coming years; she would live for herself.',85,'The Dream of an Hour, free free free, joy that kills, Mrs. Mallard, Louise Mallard',
    'https://archive.org/details/sim_vogue_1894-12-06_4_23','Vogue, vol. 4 no. 23 (archive.org scan)',
    'Text from the story\'s first printing, as "The Dream of an Hour", in Vogue, 6 December 1894, p. 360 (archive.org sim_vogue_1894-12-06_4_23), taken from the scan\'s OCR and corrected by eye against the page image: Knowing (drop cap read as "Nowing"), her (lier), hands (hgnds), in the air, mystery (inystery), cry (ery), far from, "No; she", fellow-creature (split at a line end), stray quote marks and the spaces the magazine set before ; : ! ?; the paragraph the page splits across its columns is joined. The page prints no full stop after the last word, "kills"; one is added. Vogue printed "Richard\'s" where the man is called Richards; kept as printed. The title The Story of an Hour is the one the story is known by (alias: The Dream of an Hour).'),
   ('Shock-headed Peter','Heinrich Hoffmann','1845',1845,'Poem','Poem','Germany','Europe','Europe','Art','Faces & Figures','Dark Humor',peter,
    'Anything to me is sweeter\nThan to see Shock-headed Peter.',70,'Struwwelpeter, Slovenly Peter, Shockheaded Peter, Der Struwwelpeter',
    'https://www.gutenberg.org/ebooks/12116','Project Gutenberg',
    'The poem whole, from The English Struwwelpeter as printed in an undated Frederick Warne edition (Project Gutenberg #12116, whose note says the English translation dates from 1848; the translator is not named). The German book was first published in 1845 (Library of Congress record for its 1846 printing, item 2021666994); the card carries that year.')]
def nl(x): return re.sub(r'[^a-z]','',x.lower())
SITE=' '.join(nl(w.get('hook',''))+' '+nl(w.get('fullText','')) for w in d if w['itemType']=='literature')
n0=max(int(w['id'][4:]) for w in d if w['id'].startswith('LIT-')); out=[]; bad=0
for t,a,dl,y,form,med,reg,mreg,place,shelf,subj,mood,full,hook,fame,al,url,mus,an in C:
    if nl(hook) not in nl(full): print('HOOK NOT IN',t); bad+=1
    if nl(hook)[:40] in SITE: print('REPEAT',t); bad+=1
    n0+=1
    r={'id':f'LIT-{n0}','itemType':'literature','title':t,'artist':a,'dateLabel':dl,'yearNum':y,'eraBucket':'1800–1920','colorFamily':col.get(mood),'graphicForm':form,
       'searchTags':'literature quote '+med.lower()+' '+a.lower(),'region':reg,'medium':med,'subjectShort':subj,'emotionShort':mood,'macroRegion':mreg,'macroMedium':'Literature & Verse',
       'hook':hook,'excerpt':hook,'fullText':full,'imageUrl':'','highResUrl':url,'sourceUrl':url,'museum':mus,'note':'','palette':pal.get(mood),'iconicScore':140,'isSeed':True,'shelf':shelf,
       'audit':'verified','grow':'wish1','fame':fame,'labelOnly':True,'place':place,'aliases':al,
       'auditNote':'Wishlist round, 12 Dec 2026 (named as missing by the persona tests of 11 Dec). Pull quote checked letters-only against the text and against every writing piece on the site. '+an}
    out.append(r); print(r['id'],t,'|',hook[:80].replace('\n',' / '))
print('bad',bad)
if APPLY and not bad:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
