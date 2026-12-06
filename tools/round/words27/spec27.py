def G(t,a,y,gid,pub=''): return f"{t}, {a}{' ('+pub+')' if pub else ''} ({y}), Project Gutenberg #{gid}"
def S(**k): k.setdefault('k','P'); return k
YB=G('The Years Between','Rudyard Kipling',1919,21777,'Methuen, London')
CC=G('The Chronicles of Clovis','Saki (H. H. Munro)',1911,3688)
WP=G('The War Poems of Siegfried Sassoon','Siegfried Sassoon',1919,14757,'William Heinemann, London')
K=dict(id=21777,artist='Rudyard Kipling',date='1919',y=1919,med='Epitaph (poem)',shelf='War',reg='England',src=YB,k='V')
C=[
S(**K,a='We were together since the War began',b='and the better man.',title='Epitaphs of the War — A Servant',mood='Melancholy',hook='We were together since the War began\nHe was my servant—and the better man.'),
S(**K,a='If any mourn us in the workshop, say',b='the shift kept holiday.',title='Epitaphs of the War — Batteries Out of Ammunition',mood='Fury',hook='If any mourn us in the workshop, say\nWe died because the shift kept holiday.'),
S(id=14757,a='Groping along the tunnel, step by step',b='Unloading hell behind him step by step.',k='V',title='The Rear-Guard',artist='Siegfried Sassoon',date='April 1917',y=1917,med='Poem',shelf='War',mood='Dread',reg='France',hook='At last, with sweat of horror in his hair,\nHe climbed through darkness to the twilight air,\nUnloading hell behind him step by step.',src=WP),
S(id=14757,a="When you are standing at your hero's grave",b='who killed your son.',k='V',title='Reconciliation',artist='Siegfried Sassoon',date='November 1918',y=1918,med='Poem',shelf='War',mood='Melancholy',reg='England',hook='But in that Golgotha perhaps you\'ll find\nThe mothers of the men who killed your son.',src=WP),
S(id=14757,a='Squire nagged and bullied till I went to fight',b='What greater glory could a man desire?',k='V',title='Memorial Tablet (Great War)',artist='Siegfried Sassoon',date='1919',y=1919,med='Poem',shelf='War',mood='Fury',reg='England',hook='In sermon-time, while Squire is in his pew,\nHe gives my gilded name a thoughtful stare;',src=WP),
S(id=3688,a="Breakfast was, if anything, a more unpleasant function",n=4,title='Tobermory (close)',artist='Saki (H. H. Munro)',date='1911',y=1911,med='Short story',shelf='Art',mood='Dark Humor',reg='England',hook='"If he was trying German irregular verbs on the poor beast," said Clovis, "he deserved all he got."',src=CC),
S(id=3688,a="It was Mrs. Packletide's pleasure and intention",n=1,title="Mrs. Packletide's Tiger (opening)",artist='Saki (H. H. Munro)',date='1911',y=1911,med='Short story',shelf='Art',mood='Dark Humor',reg='England',hook="It was Mrs. Packletide's pleasure and intention that she should shoot a tiger.",src=CC),
]
