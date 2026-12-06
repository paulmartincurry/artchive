def G(t,a,y,gid,pub=''): return f"{t}, {a}{' ('+pub+')' if pub else ''} ({y}), Project Gutenberg #{gid}"
def S(**k): k.setdefault('k','P'); return k
MB=G('Mr. Bennett and Mrs. Brown','Virginia Woolf',1924,63022,'The Hogarth Press, London')
MM=G('Poems','Marianne Moore',1921,62833,'The Egoist Press, London')
HE=G('Heliodora and Other Poems','H. D.',1924,62456,'Houghton Mifflin, Boston and New York')
BB=G('Birds, Beasts and Flowers','D. H. Lawrence',1923,60337,'Martin Secker, London')
BG=G('Within a Budding Grove','Marcel Proust, translated by C. K. Scott Moncrieff',1924,63532,'translator\'s dedication dated July 31, 1923')
CA=G('Cane','Jean Toomer',1923,60093,'Boni and Liveright, New York')
C=[
S(id=63022,a='My first assertion is one that I think you will grant',n=1,title='Mr. Bennett and Mrs. Brown — On or about December 1910',artist='Virginia Woolf',date='1924',y=1924,med='Essay',shelf='Art',mood='Dark Humor',reg='England',hook='on or about December 1910 human character changed.',src=MB),
S(id=63022,a='But do not expect just at present a complete',n=1,title='Mr. Bennett and Mrs. Brown — Never to desert Mrs. Brown',artist='Virginia Woolf',date='1924',y=1924,med='Essay',shelf='Art',mood='Resolve',reg='England',hook='Tolerate the spasmodic, the obscure, the fragmentary, the failure.',src=MB),
S(id=62833,k='V',a='    The illustration',b='if it exists.',title='To a Steam Roller',artist='Marianne Moore',date='1921',y=1921,med='Poem',shelf='Art',mood='Dark Humor',reg='United States',keepindent=1,hook='You lack half wit.',src=MM),
S(id=62833,k='V',a='    You do not seem to realise that beauty',b='your thorns are the best part of you.',title='Roses Only',artist='Marianne Moore',date='1921',y=1921,med='Poem',shelf='Love',mood='Resolve',reg='United States',keepindent=1,hook='your thorns are the best part of you.',src=MM),
S(id=62833,k='V',a='    wade\n    through black jade.',b='The sea grows old in it.',title='The Fish',artist='Marianne Moore',date='1921',y=1921,med='Poem',shelf='Earth',mood='Sublime',reg='United States',keepindent=1,hook='wade through black jade.',src=MM),
S(id=62456,k='V',a='    All Greece hates',b='white ash amid funereal cypresses.',title='Helen',artist='H.D. (Hilda Doolittle)',date='1924',y=1924,med='Poem',shelf='Love',mood='Dread',reg='United States',hook='All Greece hates the still eyes in the white face',src=HE),
S(id=62456,k='V',a='    Nor skin nor hide nor fleece',b='Without kiss.',title='Lethe',artist='H.D. (Hilda Doolittle)',date='1924',y=1924,med='Poem',shelf='Death',mood='Melancholy',reg='United States',hook='The roll of the full tide to cover you Without question, Without kiss.',src=HE),
S(id=60337,k='V',a='    I can imagine, in some otherworld',b='Luckily for us.',title='Humming-Bird',artist='D. H. Lawrence',date='1923',y=1923,med='Poem',shelf='Earth',mood='Sublime',reg='United States',hook='We look at him through the wrong end of the long telescope of Time, Luckily for us.',src=BB),
S(id=60337,k='V',a='    Climbing through the January snow, into the Lobo canyon',b='slim yellow mountain lion!',title='Mountain Lion',artist='D. H. Lawrence',date='1923',y=1923,med='Poem',shelf='Earth',mood='Melancholy',reg='United States',wrap6=1,hook='Yet what a gap in the world, the missing white frost face of that slim yellow mountain lion!',src=BB),
S(id=63532,a='He chose therefore, rather than say anything',n=1,startin=1,a2='There is no man',stop='extracted something that goes beyond them."',title='Within a Budding Grove — We are not provided with wisdom',artist='Marcel Proust',date='1919; English 1924',y=1919,med='Novel',shelf='Art',mood='Resolve',reg='France',translator='C. K. Scott Moncrieff',hook='We are not provided with wisdom, we must discover it for ourselves, after a journey through the wilderness which no one else can take for us',src=BG),
S(id=60093,k='V',a='    Within this black hive to-night',b='far-off farmyard flower.',title='Beehive',artist='Jean Toomer',date='1923',y=1923,med='Poem',shelf='Earth',mood='Yearning',reg='United States',hook='Earth is a waxen cell of the world comb, And I, a drone',src=CA),
S(id=60093,k='V',a='    Thunder blossoms gorgeously above our heads,',b='flying from the thunder.',title='Storm Ending',artist='Jean Toomer',date='1923',y=1923,med='Poem',shelf='Earth',mood='Sublime',reg='United States',hook='Thunder blossoms gorgeously above our heads',src=CA),
]
