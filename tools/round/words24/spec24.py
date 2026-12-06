def G(t,a,y,gid,pub=''): return f"{t}, {a}{' ('+pub+')' if pub else ''} ({y}), Project Gutenberg #{gid}"
def S(**k): k.setdefault('k','P'); return k
CR=G('The Common Reader','Virginia Woolf',1925,64457,'The Hogarth Press, London')
PP=G('Pharos and Pharillon','E. M. Forster',1923,61116,'The Hogarth Press, Richmond')
LL=G('A Lost Lady','Willa Cather',1923,65636,'Alfred A. Knopf, New York')
GA=G('The Great American Novel','William Carlos Williams',1923,63888,'Three Mountains Press, Paris')
C=[
#S(id=64457,a='Look within and life, it seems',n=1,title='Modern Fiction — A luminous halo',artist='Virginia Woolf',date='1925',y=1925,med='Essay',shelf='Art',mood='Sublime',reg='England',hook='Life is not a series of gig lamps symmetrically arranged; but a luminous halo, a semi-transparent envelope surrounding us from the beginning of consciousness to the end.',src=CR),
S(id=64457,a='Here then, in spite of all contradictions',n=1,title='Montaigne — Communication is health',artist='Virginia Woolf',date='1925',y=1925,med='Essay',shelf='Art',mood='Resolve',reg='England',hook='Communication is health; communication is truth; communication is happiness.',src=CR),
S(id=61116,a='Modern Alexandria is scarcely a city of the soul',n=1,title='The Poetry of C. P. Cavafy — At a slight angle to the universe',artist='E. M. Forster',date='1923',y=1923,med='Essay',shelf='Art',mood='Dark Humor',reg='England',hook='a Greek gentleman in a straw hat, standing absolutely motionless at a slight angle to the universe.',src=PP),
S(id=65636,a='He came to be very glad that he had known her',n=1,title='A Lost Lady — Much lovelier than herself',artist='Willa Cather',date='1923',y=1923,med='Novel',shelf='Love',mood='Yearning',reg='United States',hook='she had always the power of suggesting things much lovelier than herself, as the perfume of a single flower may call up the whole sweetness of spring.',src=LL),
S(id=63888,a='If there is progress then there is a novel',n=1,title='The Great American Novel — If there is progress',artist='William Carlos Williams',date='1923',y=1923,med='Novel',shelf='Art',mood='Resolve',reg='United States',hook='If there is progress then there is a novel. Without progress there is nothing.',src=GA),
]
