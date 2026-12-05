def G(t,a,y,gid,pub=''): return f"{t}, {a}{' ('+pub+')' if pub else ''} ({y}), Project Gutenberg #{gid}"
def S(**k): k.setdefault('k','P'); return k
PR=G('The Prophet','Kahlil Gibran',1923,58585,'Alfred A. Knopf')
SA=G('The Sun Also Rises','Ernest Hemingway',1926,67138,"Charles Scribner's Sons")
BA=G('Babbitt','Sinclair Lewis',1922,1156,'Harcourt, Brace')
LW=G('Lolly Willowes','Sylvia Townsend Warner',1926,72223,'Chatto & Windus')
JR=G("Jacob's Room",'Virginia Woolf',1922,5670,'Hogarth Press')
CJ=G('Carry On, Jeeves','P. G. Wodehouse',1925,65974,'Herbert Jenkins')
P=dict(artist='Kahlil Gibran',date='1923',y=1923,med='Prose Poem',reg='United States',src=PR)
GS=G('The Good Soldier','Ford Madox Hueffer',1915,2775,'John Lane')
WL=G('Women in Love','D. H. Lawrence',1920,4240,'Thomas Seltzer')
C=[
S(id=2775,a='is the saddest story I have ever heard',n=1,title='The Good Soldier (opening)',artist='Ford Madox Ford',date='1915',y=1915,med='Novel',shelf='Love',mood='Melancholy',reg='England',hook='This is the saddest story I have ever heard.',src=GS),
S(id=4240,a='Love is a direction which excludes all other directions',n=1,title='Women in Love — A direction',artist='D. H. Lawrence',date='1920',y=1920,med='Novel',shelf='Love',mood='Resolve',reg='England',hook='Love is a direction which excludes all other directions.',src=WL),

S(id=58585,a='You give but little when you give of your possessions',n=34,title='The Prophet — On Giving',shelf='Love',mood='Resolve',hook='You give but little when you give of your possessions.\n\nIt is when you give of yourself that you truly give.',**P),
S(id=58585,a='Build of your imaginings a bower in the wilderness',n=29,title='The Prophet — On Houses',shelf='Earth',mood='Yearning',hook='Your house is your larger body.',**P),
S(id=58585,a='At the city gate and by your fireside I have seen',n=22,title='The Prophet — On Freedom',shelf='Earth',mood='Resolve',hook='You shall be free indeed when your days are not without a care nor your nights without a want and a grief,',**P),
S(id=58585,a='Your soul is oftentimes a battlefield',n=14,title='The Prophet — On Reason and Passion',shelf='God',mood='Sublime',hook='Your reason and your passion are the rudder and the sails of your seafaring soul.',**P),
S(id=58585,a='Your friend is your needs answered.',n=20,title='The Prophet — On Friendship',shelf='Love',mood='Yearning',hook='And let there be no purpose in friendship save the deepening of the spirit.',**P),
S(id=58585,a='You talk when you cease to be at peace with your thoughts',n=15,title='The Prophet — On Talking',shelf='Art',mood='Resolve',hook='You talk when you cease to be at peace with your thoughts;',**P),
S(id=58585,a='Where shall you seek beauty, and how shall you find her',n=30,title='The Prophet — On Beauty',shelf='Art',mood='Sublime',hook='Beauty is eternity gazing at itself in a mirror.\n\nBut you are eternity and you are the mirror.',**P),
S(id=67138,a='I can’t stand it to think my life is going so fast',n=3,startin=1,title='The Sun Also Rises — All the way up',artist='Ernest Hemingway',date='1926',y=1926,med='Novel',shelf='Death',mood='Fury',reg='France',hook='“Nobody ever lives their life all the way up except bull-fighters.”',src=SA),
S(id=67138,a='Don’t you ever get the feeling that all your life is going by',n=3,title='The Sun Also Rises — Half the time',artist='Ernest Hemingway',date='1926',y=1926,med='Novel',shelf='Death',mood='Melancholy',reg='France',hook='Don’t you ever get the feeling that all your life is going by and you’re not taking advantage of it?',src=SA),
S(id=1156,a='The towers of Zenith aspired above the morning mist',n=1,title='Babbitt (opening)',artist='Sinclair Lewis',date='1922',y=1922,med='Novel',shelf='Earth',mood='Sublime',reg='United States',hook='They were neither citadels nor churches, but frankly and beautifully office-buildings.',src=BA),
S(id=1156,a='His name was George F. Babbitt',n=1,title='Babbitt — Neither butter nor shoes nor poetry',artist='Sinclair Lewis',date='1922',y=1922,med='Novel',shelf='Earth',mood='Dark Humor',reg='United States',hook='he made nothing in particular, neither butter nor shoes nor poetry, but he was nimble in the calling of selling houses for more than people could afford to pay.',src=BA),
S(id=1156,a='Babbitt crossed the floor, slowly, ponderously',n=1,title='Babbitt — A quarter of an inch',artist='Sinclair Lewis',date='1922',y=1922,med='Novel',shelf='Earth',mood='Melancholy',reg='United States',hook='I’ve never done a single thing I’ve wanted to in my whole life!',src=BA),
S(id=72223,a='Is it true that you can poke the fire with a stick of dynamite',n=1,title='Lolly Willowes — Dynamite',artist='Sylvia Townsend Warner',date='1926',y=1926,med='Novel',shelf='Earth',mood='Fury',reg='England',hook='But they know they are dynamite, and long for the concussion that may justify them.',src=LW),
S(id=5670,a='So of course," wrote Betty Flanders',n=2,title="Jacob's Room (opening)",artist='Virginia Woolf',date='1922',y=1922,med='Novel',shelf='Death',mood='Melancholy',reg='England',hook='"So of course," wrote Betty Flanders, pressing her heels rather deeper in the sand, "there was nothing for it but to leave."',src=JR),
S(id=5670,a='What am I to do with these, Mr. Bonamy',n=2,title="Jacob's Room — Jacob's old shoes",artist='Virginia Woolf',date='1922',y=1922,med='Novel',shelf='Death',mood='Melancholy',reg='England',hook='She held out a pair of Jacob\'s old shoes.',src=JR),
S(id=65974,a='I\'m not absolutely certain of my facts, but I rather fancy it\'s Shakespeare',n=1,title='Carry On, Jeeves — The bit of lead piping',artist='P. G. Wodehouse',date='1925',y=1925,med='Short story',shelf='Earth',mood='Dark Humor',reg='England',hook="it's always just when a fellow is feeling particularly braced with things in general that Fate sneaks up behind him with the bit of lead piping.",src=CJ),
]
