def G(t,a,y,gid,pub=''): return f"{t}, {a}{' ('+pub+')' if pub else ''} ({y}), Project Gutenberg #{gid}"
def S(**k): k.setdefault('k','P'); return k
IM=G('Some Imagist Poets, 1917: An Annual Anthology','Richard Aldington, H. D., John Gould Fletcher, F. S. Flint, D. H. Lawrence and Amy Lowell',1917,79529,'Houghton Mifflin, Boston')
PP=G('Peter Pan, or The Boy Who Would Not Grow Up','J. M. Barrie',1928,78131,'Charles Scribner\'s Sons, New York; the play first printed 1928')
EI=G('The Ego and the Id','Sigmund Freud, authorized translation by Joan Riviere',1927,79682,'Hogarth Press and the Institute of Psycho-Analysis, London')
AN=G('Anonymity: An Enquiry','E. M. Forster',1925,74818,'Hogarth Press, London, Hogarth Essays')
CS=G('Coming of Age in Samoa','Margaret Mead',1928,74750,'William Morrow, New York')
PH=G('The Picture in the House','H. P. Lovecraft',1924,79405,'Weird Tales, January 1924')
C=[
S(id=79529,k='V',a='If I could catch the green lantern of the firefly',b='I could see to write you a letter.',title='A Lover',artist='Amy Lowell',date='1917',y=1917,med='Poem',shelf='Love',mood='Yearning',reg='United States',hook='If I could catch the green lantern of the firefly\nI could see to write you a letter.',src=IM),
S(id=79529,k='V',a='So you have swept me back--',b='for the dead to pass.',title='Eurydice',artist='H.D. (Hilda Doolittle)',date='1917',y=1917,med='Poem',shelf='Death',mood='Fury',reg='United States',hook='Before I am lost,\nhell must open like a red rose\nfor the dead to pass.',src=IM),
S(id=78131,a='To die will be an awfully big adventure.',n=1,title='Peter Pan — An awfully big adventure',artist='J. M. Barrie',date='1904; printed 1928',y=1904,med='Play',shelf='Death',mood='Sublime',reg='Scotland',hook='To die will be an awfully big adventure.',src=PP),
S(id=79682,a='The ego is first and foremost a body-ego',n=1,title='The Ego and the Id — A body-ego',artist='Sigmund Freud',date='1923; English 1927',y=1923,med='Essay',shelf='Art',mood='Resolve',reg='Austria',hook='The ego is first and foremost a body-ego; it is not merely a surface entity, but it is itself the projection of a surface.',src=EI,translator='Joan Riviere'),
S(id=79682,a='Thus in its relation to the id it is like a man on horseback',n=1,title='The Ego and the Id — A man on horseback',artist='Sigmund Freud',date='1923; English 1927',y=1923,med='Essay',shelf='Art',mood='Dark Humor',reg='Austria',hook='Thus in its relation to the id it is like a man on horseback, who has to hold in check the superior strength of the horse',src=EI,translator='Joan Riviere'),
S(id=74818,a='that all literature tends towards a condition of anonymity',n=1,title='Anonymity — A signature merely distracts',artist='E. M. Forster',date='1925',y=1925,med='Essay',shelf='Art',mood='Resolve',reg='England',hook='all literature tends towards a condition of anonymity, and that, so far as words are creative, a signature merely distracts us from their true significance.',src=AN),
S(id=74750,a='Will we, who have the knowledge of many ways',n=1,title='Coming of Age in Samoa — Free to choose',artist='Margaret Mead',date='1928',y=1928,med='Prose',shelf='Earth',mood='Resolve',reg='United States',hook='Will we, who have the knowledge of many ways, leave our children free to choose among them?',src=CS),
S(id=79405,a='Searchers after horror haunt strange, far places.',n=1,title='The Picture in the House — Searchers after horror',artist='H. P. Lovecraft',date='1924',y=1924,med='Short story',shelf='Death',mood='Dread',reg='United States',hook='Searchers after horror haunt strange, far places.',src=PH),
]
