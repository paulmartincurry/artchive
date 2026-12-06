def G(t,a,y,gid,pub=''): return f"{t}, {a}{' ('+pub+')' if pub else ''} ({y}), Project Gutenberg #{gid}"
def S(**k): k.setdefault('k','P'); return k
WA=G('The Wanderer (Le Grand Meaulnes)','Alain-Fournier, translated by Françoise Delisle',1928,79827,'Houghton Mifflin, Boston and New York; copyright 1928')
MO=G('Moon-Calf','Floyd Dell',1920,79887,'Alfred A. Knopf, New York; copyright 1920')
AR=G('The Art of Being Ruled','Wyndham Lewis',1926,79890,'Chatto and Windus, London')
PA=G('A Pamphlet against Anthologies','Laura Riding and Robert Graves',1928,79781,'Jonathan Cape, London; first published 1928')
C=[
S(id=79827,a='He arrived at our home on a Sunday of November',n=1,title='The Wanderer — I still say our home',artist='Alain-Fournier',date='1913; English 1928',y=1913,med='Novel',shelf='Love',mood='Yearning',reg='France',translator='Françoise Delisle',hook='We left that part of the country nearly fifteen years ago and shall certainly never go back to it.',src=WA),
S(id=79827,a='I had stepped back a little to see them better.',n=1,title='The Wanderer — Setting out for new adventures',artist='Alain-Fournier',date='1913; English 1928',y=1913,med='Novel',shelf='Love',mood='Melancholy',reg='France',translator='Françoise Delisle',hook='And already I could imagine him at night, wrapping his daughter in his cloak and setting out with her for new adventures.',src=WA),
S(id=79887,a='Old maids’ poetry,',n=1,title='Moon-Calf — Speak for yourself',artist='Floyd Dell',date='1920',y=1920,med='Novel',shelf='Art',mood='Dark Humor',reg='United States',hook='To be a poet you must be able to speak for yourself.',src=MO),
S(id=79890,a='I am an artist, and, through my eye',n=1,title='The Art of Being Ruled — A tremendous bias',artist='Wyndham Lewis',date='1926',y=1926,med='Essay',shelf='Art',mood='Resolve',reg='England',hook='I am an artist, and, through my eye, must confess to a tremendous bias.',src=AR),
S(id=79890,a='To be ‘happy’ is the object of the person',n=1,title='The Art of Being Ruled — Not a man, but a pig',artist='Wyndham Lewis',date='1926',y=1926,med='Essay',shelf='Art',mood='Dark Humor',reg='England',hook='If you want to be ‘happy’ you must not be a man, but a pig.',src=AR),
S(id=79781,a='The greater the integrity of the private anthology',n=1,title='A Pamphlet against Anthologies — Our charge',artist='Laura Riding and Robert Graves',date='1928',y=1928,med='Essay',shelf='Art',mood='Fury',reg='England',hook='Our charge against anthologies is, then, that they have robbed the poetry-reading public of self-respect.',src=PA),
]
