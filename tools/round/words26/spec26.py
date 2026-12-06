def G(t,a,y,gid,pub=''): return f"{t}, {a}{' ('+pub+')' if pub else ''} ({y}), Project Gutenberg #{gid}"
def S(**k): k.setdefault('k','P'); return k
YB=G('The Years Between','Rudyard Kipling',1919,21777,'Methuen, London')
BSB=G('Beasts and Super-Beasts','Saki (H. H. Munro)',1914,269,'John Lane, The Bodley Head')
CC=G('The Chronicles of Clovis','Saki (H. H. Munro)',1911,3688)
WP=G('The War Poems of Siegfried Sassoon','Siegfried Sassoon',1919,14757,'William Heinemann, London')
FF=G('Fairies and Fusiliers','Robert Graves',1918,10122)
BW=G("A Boy's Will",'Robert Frost',1913,3021)
CM=G('Chamber Music','James Joyce',1907,2817)
CB=G('The Country of the Blind, and Other Stories','H. G. Wells',1911,11870)
CG=G('The Crock of Gold','James Stephens',1912,1605)
DM=G('Damn! A Book of Calumny','H. L. Mencken',1918,18948,'Philip Goodman Company, New York')
K=dict(artist='Rudyard Kipling',date='1919',y=1919,med='Epitaph (poem)',shelf='War',reg='England',src=YB,k='V')
C=[
S(**K,a='If any question why we died',b='because our fathers lied.',title='Epitaphs of the War — Common Form',mood='Fury',hook='If any question why we died,\nTell them, because our fathers lied.'),
S(**K,a='My son was killed while laughing',b='when jests are few.',title='Epitaphs of the War — A Son',mood='Melancholy',hook='My son was killed while laughing at some jest.'),
S(**K,a='I could not dig; I dared not rob',b='Mine angry and defrauded young?',title='Epitaphs of the War — A Dead Statesman',mood='Fury',hook='Now all my lies are proved untrue,\nAnd I must face the men I slew.'),
S(**K,a='I could not look on Death',b='blindfold and alone.',title='Epitaphs of the War — The Coward',mood='Dread',hook='I could not look on Death, which being known,\nMen led me to him, blindfold and alone.'),
S(**K,a='On the first hour of my first day',b='Stand up to watch it well.)',title='Epitaphs of the War — The Beginner',mood='Melancholy',hook='On the first hour of my first day\nIn the front trench I fell.'),
S(id=269,a='Framton grabbed wildly at his stick and hat',n=5,title='The Open Window (close)',artist='Saki (H. H. Munro)',date='1914',y=1914,med='Short story',shelf='Art',mood='Dark Humor',reg='England',hook='Romance at short notice was her speciality.',src=BSB),
S(id=3688,a='Tea is ready," said the sour-faced maid',n=5,title='Sredni Vashtar (close)',artist='Saki (H. H. Munro)',date='1911',y=1911,med='Short story',shelf='Death',mood='Dark Humor',reg='England',hook='And while they debated the matter among themselves, Conradin made himself another piece of toast.',src=CC),
S(id=14757,a="No doubt they'll soon get well",b='broken and mad.',k='V',occ=1,title='Survivors',artist='Siegfried Sassoon',date='October 1917',y=1917,med='Poem',shelf='War',mood='Melancholy',reg='England',hook='Men who went out to battle, grim and glad;\nChildren, with eyes that hate you, broken and mad.',src=WP),
S(id=14757,a='Does it matter?--losing your legs',b='And no one will worry a bit.',k='V',title='Does It Matter?',artist='Siegfried Sassoon',date='1919',y=1919,med='Poem',shelf='War',mood='Fury',reg='England',hook="For they'll know that you've fought for your country,\nAnd no one will worry a bit.",src=WP),
S(id=10122,a="To you who'd read my songs of War",b='from nose and beard.',k='V',title='A Dead Boche',artist='Robert Graves',date='1918',y=1918,med='Poem',shelf='War',mood='Dread',reg='France',hook='Today I found in Mametz Wood\nA certain cure for lust of blood:',src=FF),
S(id=3021,a='OUT through the fields and the woods',decap=1,b='Of a love or a season?',k='V',title='Reluctance',artist='Robert Frost',date='1913',y=1913,med='Poem',shelf='Earth',mood='Melancholy',reg='United States',hook='Ah, when to the heart of man\nWas it ever less than a treason\nTo go with the drift of things,',src=BW),
S(id=3021,a='ONE of my wishes',decap=1,b='all I thought was true.',k='V',title='Into My Own',artist='Robert Frost',date='1913',y=1913,med='Poem',shelf='Earth',mood='Yearning',reg='United States',hook='They would not find me changed from him they knew—\nOnly more sure of all I thought was true.',src=BW),
S(id=2817,a='I hear an army charging upon the land,\nAnd the thunder',b='why have you left me alone?',k='V',title='I Hear an Army (Chamber Music XXXVI)',artist='James Joyce',date='1907',y=1907,med='Poem',shelf='Love',mood='Dread',reg='Ireland',hook='My love, my love, my love, why have you left me alone?',src=CM),
S(id=11870,a='But Nunez advanced with the confident steps',n=2,title='The Country of the Blind — The One-eyed Man',artist='H. G. Wells',date='1904',y=1904,med='Short story',shelf='Art',mood='Sublime',reg='Latin America',hook='In the Country of the Blind the One-eyed Man is King.',src=CB),
S(id=1605,a='In the centre of the pine wood called Coilla Doraca',n=1,title='The Crock of Gold (opening)',artist='James Stephens',date='1912',y=1912,med='Novel',shelf='Art',mood='Sublime',reg='Ireland',hook='That was how they obtained the enmity of these two women which is more valuable than the friendship of angels.',src=CG),
S(id=18948,a='A man labors and fumes for a whole year to write a symphony',n=1,title='Damn! — The Reward of the Artist',artist='H. L. Mencken',date='1918',y=1918,med='Essay',shelf='Art',mood='Dark Humor',reg='United States',hook='He dies in it that he may live again.',src=DM),
S(id=18948,a='It is argued against certain books, by virtuosi of moral alarm',n=1,title='Damn! — Moral Indignation',artist='H. L. Mencken',date='1918',y=1918,med='Essay',shelf='Art',mood='Dark Humor',reg='United States',hook='This recalls the king who hanged a judge for deciding that an archbishop was a mammal.',src=DM),
]
for c in C:
    if c['k']=='V' and 'id' not in c: c['id']=21777
