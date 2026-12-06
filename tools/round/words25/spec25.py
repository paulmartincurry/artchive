def G(t,a,y,gid,pub=''): return f"{t}, {a}{' ('+pub+')' if pub else ''} ({y}), Project Gutenberg #{gid}"
def S(**k): k.setdefault('k','P'); return k
OM=G('On the Margin: Notes and Essays','Aldous Huxley',1923,60866,'George H. Doran Company, New York')
PS=G('Leave it to Psmith','P. G. Wodehouse',1923,60067)
SN=G('Streets of Night','John Dos Passos',1923,61395,'George H. Doran Company, New York')
C=[
S(id=60866,a='Nobody who has not tried to write an advertisement',n=1,title='Advertisement — Applied literature',artist='Aldous Huxley',date='1923',y=1923,med='Essay',shelf='Art',mood='Dark Humor',reg='England',hook='It is far easier to write ten passably effective Sonnets, good enough to take in the not too inquiring critic, than one effective advertisement that will take in a few thousand of the uncritical buying public.',src=OM),
S(id=60866,a='Like every man of sense and good feeling, I abominate work',n=1,startin=1,title='Pleasures — I abominate work',artist='Aldous Huxley',date='1923',y=1923,med='Essay',shelf='Art',mood='Dark Humor',reg='England',hook='Like every man of sense and good feeling, I abominate work.',src=OM),
S(id=60866,a='It is not as though the nineteenth century invented accidie',n=1,title='Accidie',artist='Aldous Huxley',date='1923',y=1923,med='Essay',shelf='Death',mood='Melancholy',reg='England',hook='Boredom, hopelessness and despair have always existed, and have been felt as poignantly in the past as we feel them now.',src=OM),
S(id=60067,a='No, no. P-s-m-i-t-h.',n=1,title='Leave it to Psmith — The p is silent',artist='P. G. Wodehouse',date='1923',y=1923,med='Novel',shelf='Art',mood='Dark Humor',reg='England',hook='The p, I should add for your guidance, is silent, as in phthisis, psychic, and ptarmigan.',src=PS),
S(id=61395,a="And I'll go back and go to and fro to lectures",n=1,title='Streets of Night — Divide life like a cake',artist='John Dos Passos',date='1923',y=1923,med='Novel',shelf='Love',mood='Yearning',reg='United States',hook='we are young, leansouled people out of the Renaissance, ready to divide life like a cake with our strong hands.',src=SN),
]
