import json,re,sys
APPLY='--apply' in sys.argv
SRC='https://archive.org/details/hundredversesfro00fujiuoft'
C=[
(7,'Abe no Nakamaro','8th century; English 1909',750,'Sublime','Earth',"While gazing up into the sky,\nMy thoughts have wandered far ;\nMethinks I see the rising moon\nAbove Mount Mikasa\nAt far-off Kasuga.","Ama no Kara\nFurisake-mireba\nKasuga naru\nMikasa no yama ni\nIdeshi tsuki kamo.",'The capitals and the space before the semicolon are the book\'s.'),
(17,'Ariwara no Narihira','9th century; English 1909',860,'Sublime','Earth',"All red with leaves Tatsuta's stream\nSo softly purls along,\nThe everlasting Gods themselves,\nWho judge 'twixt right and wrong,\nNe'er heard so sweet a song.","Chi haya furu\nKami yo mo kikazu\nTatsuta gawa\nKara kurenai ni\nMizu kuguru to wa.",'The commas after "themselves" follow the Toronto scan; the second scan has none there.'),
(50,'Fujiwara no Yoshitaka','10th century; English 1909',970,'Yearning','Love',"Death had no terrors, Life no joys,\nBefore I met with thee ;\nBut now I fear, however long\nMy life may chance to be,\n'Twill be too short for me !","Kimi ga tame\nOshikarazarishi\nInochi sae\nNagaku mogana to\nOmoi keru kana.",'The second scan reads the last line\'s opening apostrophe as an asterisk.'),
]
P='data/works.js'; s=open(P,encoding='utf8').read(); a0,b0=s.index('['),s.rindex(']')+1; d=json.loads(s[a0:b0])
L=[w for w in d if w['itemType']!='art']
def nl(x): return re.sub(r'[^a-z]','',x.lower())
SITE=' '.join(nl(w.get('hook','')+' '+w.get('fullText','')+' '+w.get('olderText','')) for w in L)
pal={}
for w in L: pal.setdefault(w.get('emotionShort'),w.get('palette'))
COL={'Melancholy':'Indigo & Prussian','Sublime':'Ochre & Gold','Yearning':'Crimson & Rust'}
n0=max(int(w['id'][4:]) for w in d if w['id'].startswith('LIT-')); out=[]
for no,art,dl,y,mood,shelf,txt,rom,ex in C:
    txt=txt.replace(' ;',';').replace(' !','!')
    if txt.startswith('All red'): pass
    assert nl(txt)[:40] not in SITE,art
    n0+=1; t=f'Hyakunin Isshu, No. {no}'
    hook='\n'.join(txt.split('\n')[:2]) if no!=7 else '\n'.join(txt.split('\n')[2:])
    r={'id':f'LIT-{n0}','pocketNo':f'POCKET POETS · NO. {n0}','itemType':'literature','title':t,'artist':art,'dateLabel':dl,'yearNum':y,'eraBucket':'Ancient & Medieval',
       'colorFamily':COL[mood],'graphicForm':'Verse & Epigraph','craftSpec':'','searchTags':f'literature poetry waka tanka hyakunin isshu hundred poets {art.lower()} porter','region':'Japan (Heian Kyoto)' if y>790 else 'Japan (Nara)',
       'medium':'Waka','subjectShort':'Mirrors & Gardens','emotionShort':mood,'macroRegion':'East & Inner Asia','macroMedium':'Literature & Verse','hook':hook,'excerpt':hook,'fullText':txt,
       'originalScript':rom,'scriptName':'Romanised Japanese (as printed by Porter)','imageUrl':'','highResUrl':SRC,'sourceUrl':SRC,'museum':'Pocket Poets Canon','note':'','quote':hook,
       'quoteAuthor':f'{art} — {t} ({dl.split(";")[0]})','palette':pal.get(mood),'iconicScore':140,'isSeed':True,'shelf':shelf,'audit':'verified',
       'auditNote':(f"Writing round thirty-eight, 8 Dec 2026 (overnight run toward 5,000 writing): poems for the Hokusai Hundred Poets prints already on the site. Verse {no} of the Hyakunin Isshu (compiled by Fujiwara no Teika in 1235, as Porter's introduction says), "
         f"from William N. Porter, A Hundred Verses from Old Japan (Oxford: Clarendon Press, 1909), read in two archive.org scans (hundredversesfro00fujiuoft and hundredversesfro00unse) and taken where they agree; the romanised Japanese is Porter's. {ex} "
         "The book sets a space before semicolons and exclamation marks; those spaces are closed up here. Porter's English is a free rhymed version; a modern standard wording was not checked for this card. Dates are the poet's century, from Porter's notes."),
       'noteRev':4,'noteSource':'','grow':'words43','fame':55,'labelOnly':True,'translator':'William N. Porter, 1909'}
    out.append(r); print(r['id'],t,art,'|',hook.replace('\n',' / '))
if APPLY:
    d+=out; open(P,'w',encoding='utf8').write(s[:a0]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+s[b0:]); print('APPLIED')
