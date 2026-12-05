def G(t,a,y,gid,pub=''): return f"{t}, {a}{' ('+pub+')' if pub else ''} ({y}), Project Gutenberg #{gid}"
def S(**k): k.setdefault('k','P'); return k
GE=G('Giants in the Earth','O. E. Rølvaag, translated by Lincoln Colcord and the author',1927,75491,'Harper & Brothers')
TO=G('Tarka the Otter','Henry Williamson',1928,75899,'E. P. Dutton')
VG=G('The Virgin and the Gipsy','D. H. Lawrence',1930,78189,'Martin Secker')
ME=G('My Mortal Enemy','Willa Cather',1926,78501,'Alfred A. Knopf')
LD=G('A Last Diary','W. N. P. Barbellion',1920,79924,'Chatto & Windus')
AT=G('The Angel That Troubled the Waters and Other Plays','Thornton Wilder',1928,79499,'Coward-McCann')
SG=G('Strait Is the Gate','André Gide, translated by Dorothy Bussy',1924,79693,'Alfred A. Knopf')
TI=G('Told by an Idiot','Rose Macaulay',1923,75677,'Boni and Liveright')
MF=G('Magnolia Flower','Zora Neale Hurston',1925,77621,'The Spokesman, July 1925')
C=[
S(id=75491,a='Bright, clear sky over a plain so wide',n=2,title='Giants in the Earth (opening)',artist='O. E. Rølvaag',date='1924–25; English 1927',y=1924,med='Novel',shelf='Earth',mood='Sublime',reg='United States',hook='Bright, clear sky over a plain so wide that the rim of the heavens cut down on it around the entire horizon....',src=GE,translator='Lincoln Colcord and O. E. Rølvaag'),
S(id=75491,a='On one of the hillsides stood an old haystack',n=2,title='Giants in the Earth — Set toward the west',artist='O. E. Rølvaag',date='1924–25; English 1927',y=1924,med='Novel',shelf='Death',mood='Melancholy',reg='United States',hook='His face was ashen and drawn. His eyes were set toward the west.',src=GE,translator='Lincoln Colcord and O. E. Rølvaag'),
S(id=75899,a='They pulled the body out of the river',n=1,title='Tarka the Otter (closing)',artist='Henry Williamson',date='1928',y=1928,med='Novel',shelf='Earth',mood='Melancholy',reg='England',hook='a great bubble rose out of the depths, and broke, and as they watched, another bubble shook to the surface, and broke; and there was a third bubble in the sea-going waters, and nothing more.',src=TO),
S(id=78189,a='When the vicar’s wife went off with a young and penniless man',n=1,title='The Virgin and the Gipsy (opening)',artist='D. H. Lawrence',date='1930',y=1930,med='Novella',shelf='Love',mood='Dark Humor',reg='England',hook='When the vicar’s wife went off with a young and penniless man the scandal knew no bounds.',src=VG),
S(id=78501,a='I could bear to suffer',n=1,title='My Mortal Enemy — Alone with my mortal enemy',artist='Willa Cather',date='1926',y=1926,med='Novel',shelf='Death',mood='Dread',reg='United States',hook='Why must I die like this, alone with my mortal enemy?',src=ME),
S(id=79924,a='Rupert Brooke said the brightest thing in the world',n=1,title='A Last Diary — The brightest thing in the world',artist='W. N. P. Barbellion',date='1 June 1919; published 1920',y=1919,med='Diary',shelf='Earth',mood='Yearning',reg='England',hook='The brightest thing in the world is a Ctenophor in a glass jar standing in the sun.',src=LD),
S(id=79924,a='After those bright hopes of last autumn',n=2,title='A Last Diary — This is the end',artist='W. N. P. Barbellion',date='1919; published 1920',y=1919,med='Diary',shelf='Death',mood='Melancholy',reg='England',hook='This is the end. I am not going to keep a diary any more.',src=LD),
S(id=79499,a='Without your wound where would your power be?',n=1,title='The Angel That Troubled the Waters — The wounded soldiers',artist='Thornton Wilder',date='1928',y=1928,med='Play',shelf='Love',mood='Resolve',reg='United States',hook='In Love’s service only the wounded soldiers can serve.',src=AT),
S(id=79693,a='Some people might have made a book out of it',n=1,title='Strait Is the Gate (opening)',artist='André Gide',date='1924',y=1924,med='Novel',shelf='Love',mood='Melancholy',reg='France',hook='Some people might have made a book out of it; but the story I am going to tell is one which it took all my strength to live and over which I spent all my virtue.',src=SG,translator='Dorothy Bussy'),
S(id=75677,a='ONE evening, shortly before Christmas',n=2,title='Told by an Idiot (opening)',artist='Rose Macaulay',date='1923',y=1923,med='Novel',shelf='God',mood='Dark Humor',reg='England',hook='“Well, my dears, I have to tell you something. Poor papa has lost his faith again.”',src=TI),
S(id=77621,a='The Mighty One turned peevishly',n=2,title='Magnolia Flower — Nature knows nothing of death',artist='Zora Neale Hurston',date='1925',y=1925,med='Short story',shelf='Earth',mood='Sublime',reg='United States',hook='A palm cannot speak without wind.',src=MF),
]
