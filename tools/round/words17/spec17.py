def G(t,a,y,gid,pub=''): return f"{t}, {a}{' ('+pub+')' if pub else ''} ({y}), Project Gutenberg #{gid}"
def S(**k): k.setdefault('k','P'); return k
DW=G('The Decline of the West, Volume Two: Perspectives of World-History','Oswald Spengler, authorized translation by Charles Francis Atkinson',1928,78914,'Alfred A. Knopf, New York')
HO=G('The Hotel','Elizabeth Bowen',1928,79006,'Lincoln MacVeagh, The Dial Press, New York')
KR=G('Krakatit','Karel Čapek, translated by Lawrence Hyde',1925,79127,'The Macmillan Company, New York')
TA=G('Tar: A Midwest Childhood','Sherwood Anderson',1926,79204,'Boni and Liveright, New York')
MM=G('Many Marriages','Sherwood Anderson',1923,76745,'B. W. Huebsch, New York')
MU=G('Mr. Mulliner Speaking','P. G. Wodehouse',1929,79636,'Herbert Jenkins, London')
C=[
S(id=78914,a='For us, however, whom a Destiny has placed in this Culture',n=1,title='The Decline of the West — The freedom to do the necessary',artist='Oswald Spengler',date='1922; English 1928',y=1922,med='Essay',shelf='War',mood='Resolve',reg='Germany',hook='We have not the freedom to reach to this or to that, but the freedom to do the necessary or to do nothing.',src=DW,translator='Charles Francis Atkinson'),
S(id=79006,a='Miss Fitzgerald hurried out of the Hotel into the road.',n=1,title='The Hotel — Stopped thinking',artist='Elizabeth Bowen',date='1928',y=1928,med='Novel',shelf='Love',mood='Melancholy',reg='Ireland',hook='She was frightened by an interior quietness and by the thought that she had for once in her life stopped thinking and might never begin again.',src=HO),
S(id=79127,a='With the evening the fog of the cold, damp day grew thicker.',n=1,title='Krakatit — A box of four walls',artist='Karel Čapek',date='1924; English 1925',y=1924,med='Novel',shelf='Death',mood='Dread',reg='Czech lands',hook='At home by your lamp in a box of four walls. Never before had you felt so forsaken.',src=KR,translator='Lawrence Hyde'),
S(id=79204,a='Poor people have children without much feeling of exaltation.',n=1,title='Tar: A Midwest Childhood — The children just come',artist='Sherwood Anderson',date='1926',y=1926,med='Novel',shelf='Love',mood='Melancholy',reg='United States',hook='Poor people have children without much feeling of exaltation. Alas, the children just come.',src=TA),
S(id=76745,a='There was a man named Webster lived in a town',n=1,title='Many Marriages — A washing machine manufacturer',artist='Sherwood Anderson',date='1923',y=1923,med='Novel',shelf='Love',mood='Yearning',reg='United States',hook='He was however a rather quiet man inclined to have dreams which he tried to crush out of himself in order that he function as a washing machine manufacturer',src=MM),
S(id=79636,a='The Small Bass and the Double-Whisky-and-Splash admitted',n=1,title='Mr. Mulliner Speaking — Not meant to know',artist='P. G. Wodehouse',date='1929',y=1929,med='Short story',shelf='Art',mood='Dark Humor',reg='England',hook='these things were very mysterious, and supposed we should never know the reason for them. Probably we were not meant to know.',src=MU),
]
