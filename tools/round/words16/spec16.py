def G(t,a,y,gid,pub=''): return f"{t}, {a}{' ('+pub+')' if pub else ''} ({y}), Project Gutenberg #{gid}"
def S(**k): k.setdefault('k','P'); return k
BP=G('Beyond the Pleasure Principle','Sigmund Freud, translated by C. J. M. Hubback',1922,76031,'The International Psycho-Analytical Press, London and Vienna')
UA=G('The Universe Around Us','James Jeans',1930,76356,'Cambridge University Press, second edition')
C=[
S(id=76031,a='alterations in the course of life and have stored them for repetition',n=1,title='Beyond the Pleasure Principle — The goal of all life is death',artist='Sigmund Freud',date='1920; English 1922',y=1920,med='Essay',shelf='Death',mood='Dread',reg='Austria',hook='The goal of all life is death',src=BP,translator='C. J. M. Hubback'),
S(id=76356,a='These discoveries of Galileo made it clear',n=1,title='The Universe Around Us — A speck of dust',artist='James Jeans',date='1929',y=1929,med='Essay',shelf='Earth',mood='Melancholy',reg='England',hook='henceforth he must reconcile himself to the humble position of the inhabitant of a speck of dust',src=UA),
S(id=76356,a='Looked at in terms of space, the message of astronomy',n=1,title='The Universe Around Us — The fresh glory of the dawn',artist='James Jeans',date='1929',y=1929,med='Essay',shelf='Earth',mood='Sublime',reg='England',hook='We have come into being in the fresh glory of the dawn, and a day of almost unthinkable length stretches before us with unimaginable opportunities for accomplishment.',src=UA),
]
