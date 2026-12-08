SC=M('Stephen Crane','United States','Americas',55,'Poem','Poem')
ST=M('Sara Teasdale','United States (New York)','Americas',55,'Poem','Poem')
RLS=M('Robert Louis Stevenson','France (Cévennes)','Europe',55,'Prose','Travel writing')
GW=M('Gilbert White','England (Selborne)','Europe',50,'Prose','Natural history letter')
DW=M('Dorothy Wordsworth','England (Alfoxden, Somerset)','Europe',50,'Prose','Journal')
MW=M('Mary Wollstonecraft','Sweden / Norway','Europe',55,'Prose','Travel letter')
IB=M('Isabella Bird','United States (Colorado)','Americas',50,'Prose','Travel letter')
AK=M('Alexander William Kinglake','Ottoman Empire (Levant and Egypt)','Europe',48,'Prose','Travel writing')
JK=M('John Keats','England','Europe',60,'Prose','Letter')
RD=M('Richard Henry Dana Jr.','At sea / California','Americas',50,'Prose','Memoir')
LH=M('Lafcadio Hearn','Japan','Asia',50,'Prose','Essay')
SP=M('Samuel Pepys','England (London)','Europe',55,'Prose','Diary')
BU=M('John Burroughs','United States (New York)','Americas',45,'Prose','Nature essay')
MU=M('John Muir','United States / Alaska','Americas',50,'Prose','Travel writing')
SCX="The Black Riders and Other Lines (Boston: Copeland and Day, 1895; per Wikipedia's article on the book); this file a later reprint by courtesy of Small, Maynard & Co., Project Gutenberg #40786. Titled by the poem's number in the book; the whole poem, line breaks kept."
STX="Rivers to the Sea (Macmillan, 1915; per Wikipedia's article on Teasdale), Project Gutenberg #596. The whole poem, line breaks kept; the first word, set in capitals, given in ordinary case."
RLSX="Travels with a Donkey in the Cévennes (1879; per Wikipedia's article on the book), Project Gutenberg #535."
GWX="The Natural History of Selborne, first published in 1789 (per Wikipedia's article on the book), Project Gutenberg #1408; the letters were written between 1767 and 1787, and the card is dated by publication."
DWX="Journals of Dorothy Wordsworth, vol. I, edited by William Knight (Macmillan, 1897), Project Gutenberg #42856: the journal written at Alfoxden from 20 January to 22 May 1798, as the file heads it. Dated by the entry; the editor's footnote numbers left off."
MWX="Letters Written During a Short Residence in Sweden, Norway, and Denmark (London: J. Johnson, 1796; per Wikipedia's article on the book), Project Gutenberg #3529."
IBX="A Lady's Life in the Rocky Mountains, letters of 1873 first published as a book in October 1879 (per Wikipedia's article on the book), Project Gutenberg #755."
AKX="Eothen (first published 1844; per Wikipedia's article on Kinglake), Project Gutenberg #282, transcribed from the 1898 Newnes edition."
JKX="Letters of John Keats to His Family and Friends, edited by Sidney Colvin (Macmillan, 1891), Project Gutenberg #35698. Dated by the editor's heading for the letter, which gives the recipient."
RDX="Two Years Before the Mast (first published in 1840; per Wikipedia's article on the book), Project Gutenberg #2055."
LHX="Kokoro: Hints and Echoes of Japanese Inner Life (1896; per Wikipedia's article on Hearn), Project Gutenberg #8882."
SPX="The Diary of Samuel Pepys in Henry B. Wheatley's edition as given by Project Gutenberg #4200; dated by the entry. The editor's bracketed glosses left off. The diary was first printed in 1825."
BUX="Wake-Robin, John Burroughs's first book, published in 1871 (per Wikipedia's article on him); this file the Riverside edition, Project Gutenberg #4203."
MUX="Travels in Alaska (Houghton Mifflin, 1915, published after Muir's death in 1914; per Wikipedia's article on Muir), Project Gutenberg #7345."
def cr(a,pe,mood,shelf,**k): return G(40786,'The Black Riders and Other Lines, Project Gutenberg #40786',a=a,pe=pe,poem=1,rn=1,title='The Black Riders, {rn}',shelf=shelf,mood=mood,hook=None,date='1895',y=1895,ex=SCX,**SC,**k)
def te(a,pe,t,mood,shelf,**k): return G(596,'Rivers to the Sea, Project Gutenberg #596',a=a,pe=pe,poem=1,title=t,shelf=shelf,mood=mood,hook=None,date='1915',y=1915,ex=STX,**ST,**k)
def rl(a,t,mood,shelf,hook=None,**k): return G(535,'Travels with a Donkey, Project Gutenberg #535',a=a,title=f'Travels with a Donkey — {t}',shelf=shelf,mood=mood,hook=hook,date='1879',y=1879,ex=RLSX,**RLS,**k)
def gw(a,t,mood,shelf,hook=None,**k): return G(1408,'The Natural History of Selborne, Project Gutenberg #1408',a=a,title=f'The Natural History of Selborne — {t}',shelf=shelf,mood=mood,hook=hook,date='1789',y=1789,ex=GWX,**GW,**k)
def dw(a,dt,t,mood,shelf,hook=None,**k): return G(42856,'Journals of Dorothy Wordsworth, vol. I, Project Gutenberg #42856',a=a,title=f'Alfoxden Journal, {dt} — {t}',shelf=shelf,mood=mood,hook=hook,date=f'{dt}; printed 1897',y=1798,ex=DWX,**DW,**k)
def mw(a,t,mood,shelf,hook=None,**k): return G(3529,'Letters Written During a Short Residence in Sweden, Norway, and Denmark, Project Gutenberg #3529',a=a,title=f'Letters from Sweden, Norway, and Denmark — {t}',shelf=shelf,mood=mood,hook=hook,date='1796',y=1796,ex=MWX,**MW,**k)
def ib(a,t,mood,shelf,hook=None,**k): return G(755,"A Lady's Life in the Rocky Mountains, Project Gutenberg #755",a=a,title=f"A Lady's Life in the Rocky Mountains — {t}",shelf=shelf,mood=mood,hook=hook,date='1873; published 1879',y=1873,ex=IBX,**IB,**k)
def ak(a,t,mood,shelf,hook=None,**k): return G(282,'Eothen, Project Gutenberg #282',a=a,title=f'Eothen — {t}',shelf=shelf,mood=mood,hook=hook,date='1844',y=1844,ex=AKX,**AK,**k)
def jk(a,to,dt,y,t,mood,shelf,hook=None,**k): return G(35698,'Letters of John Keats, Project Gutenberg #35698',a=a,title=f'Letter to {to}, {dt} — {t}',shelf=shelf,mood=mood,hook=hook,date=f'{dt}',y=y,ex=JKX,**JK,**k)
def rd(a,t,mood,shelf,hook=None,**k): return G(2055,'Two Years Before the Mast, Project Gutenberg #2055',a=a,title=f'Two Years Before the Mast — {t}',shelf=shelf,mood=mood,hook=hook,date='1840',y=1840,ex=RDX,**RD,**k)
def lh(a,t,mood,shelf,hook=None,**k): return G(8882,'Kokoro, Project Gutenberg #8882',a=a,title=f'Kokoro — {t}',shelf=shelf,mood=mood,hook=hook,date='1896',y=1896,ex=LHX,**LH,**k)
def sp(a,dt,y,t,mood,shelf,hook=None,**k): return G(4200,'The Diary of Samuel Pepys, Project Gutenberg #4200',a=a,title=f'Diary, {dt} — {t}',shelf=shelf,mood=mood,hook=hook,date=f'{dt}; printed 1825',y=y,ex=SPX,**SP,**k)
def bu(a,t,mood,shelf,hook=None,**k): return G(4203,'Wake-Robin, Project Gutenberg #4203',a=a,title=f'Wake-Robin — {t}',shelf=shelf,mood=mood,hook=hook,date='1871',y=1871,ex=BUX,**BU,**k)
def mu(a,t,mood,shelf,hook=None,**k): return G(7345,'Travels in Alaska, Project Gutenberg #7345',a=a,title=f'Travels in Alaska — {t}',shelf=shelf,mood=mood,hook=hook,date='1915',y=1915,ex=MUX,**MU,**k)
E1=[
cr('Three little birds in a row','Those three little birds in a row','Dark Humor','Art'),
cr('A man saw a ball of gold in the sky','Aye, by the Heavens, it was a ball of gold','Sublime','God'),
cr('Many red devils ran from my heart','Of things from my heart','Fury','Art'),
cr('I stood upon a highway','The little Gods you may rightly prefer','Dark Humor','God'),
cr('"Truth," said a traveller,','The hem of its garment','Yearning','God',pen=2),
cr('There were many who went in huddled procession','But they said he had courage','Resolve','Death'),
cr('I walked in a desert','A voice said, "It is no desert."','Yearning','God'),
cr('"Think as I think," said a man','I will, then, be a toad','Dark Humor','War'),
te('I CAME from the sunny valleys','Am bitter as the sea','The River','Melancholy','Love'),
te('ONE by one, like leaves from a tree','Stars above and earth below','Leaves','Sublime','God'),
te('I GAVE my first love laughter','Who gave my soul to me','Gifts','Yearning','Love'),
te('WHAT do I owe to you','That led thru heaven\'s wall','Debt','Yearning','Love',join=[2]),
te('WHEN I go back to earth','Than you could find in joy','The Answer','Resolve','Death'),
te('EVERY night I lie awake','Conferring at my side','Doctors','Dark Humor','Death'),
te('I CAME to the crowded Inn of Earth','And barred the outer door','The Inn of Earth','Dread','Death'),
te('I LIFT my heart as spring lifts up','To living gold','Alchemy','Resolve','Art'),
rl('For my part, I travel not to go anywhere','Travel for Travel\'s Sake','Yearning','Earth','For my part, I travel not to go anywhere, but to go. I travel for travel\'s sake. The great affair is to move.',cut='For my part'),
rl('Night is a dead monotonous period','A Night Among the Pines','Sublime','Earth','Night is a dead monotonous period under a roof; but in the open world it passes lightly, with its stars and dews and perfumes, and the hours are marked by changes in the face of Nature.'),
rl('With that, I shook myself','A Pure Dispassionate Adventure','Yearning','Earth','I have been after an adventure all my life, a pure dispassionate adventure, such as befell early and heroic voyagers',cut='I have been after'),
rl('The journey which this little book is to describe','All Travellers with a Donkey','Resolve','Love','But we are all travellers in what John Bunyan calls the wilderness of this world--all, too, travellers with a donkey: and the best that we find in our travels is an honest friend.'),
rl('Every book is, in an intimate sense, a circular letter','A Circular Letter','Resolve','Art','Every book is, in an intimate sense, a circular letter to the friends of him who writes it.',end='who defrays the postage.'),
rl('And I blessed God that I was free','Free to Wander','Sublime','God'),
rl('For twelve days we had been fast companions','Farewell to Modestine','Melancholy','Love','She was patient, elegant in form, the colour of an ideal mouse, and inimitably small.'),
]
E2=[
gw('When one reflects on the state of this strange being','The Tortoise','Dark Humor','Earth','it is a matter of wonder to find that Providence should bestow such a profusion of days, such a seeming waste of longevity, on a reptile that appears to relish it so little'),
gw('Swallows and martins, the bulk of them','The Swallows Depart','Melancholy','Earth','At the dawn of the day, which was foggy, they arose all together in infinite numbers, occasioning such a rushing from the strokes of their wings against the hazy air, as might be heard to a considerable distance'),
gw('Bats drink on the wing','Myriads of Bats','Sublime','Earth','the air swarmed with them all along the Thames, so that hundreds were in sight at a time.'),
gw('How strange is it that the swift','The Swift','Yearning','Earth','an uncommon assemblage of summer and winter birds.'),
gw('The old Sussex tortoise, that I have mentioned','Timothy Travels Eighty Miles','Dark Humor','Earth','I dug it out of its winter dormitory in March last, when it was enough awakened to express its resentments by hissing'),
dw('_25th._--Went to Poole','25 January 1798','The Moon in a Black-Blue Vault','Sublime','Earth','She sailed along, followed by multitudes of stars, small, and bright, and sharp.',cut='Went to Poole'),
dw('_18th._--Walked after dinner beyond','18 February 1798','A Thready Bow','Sublime','Earth','first observed the crescent moon, a silvery line, a thready bow, attended by Jupiter and Venus in their palest hues.',cut='Walked after'),
dw('_22nd._--Coleridge came in the morning','22 February 1798','The Razor-Grinder','Dread','Earth','The sea very black, and making a loud noise as we came through the wood, loud as if disturbed, and the wind was silent.',cut='Coleridge came'),
dw('_March 1st._--We rose early','1 March 1798','Birds Singing in the Mist','Sublime','Earth','The unseen birds singing in the mist.',cut='We rose'),
dw('_7th._--William and I drank tea at Coleridge','7 March 1798','The Sole Remaining Leaf','Melancholy','Earth','One only leaf upon the top of a tree--the sole remaining leaf--danced round and round like a rag blown by the wind.',cut='William and I'),
dw('_2nd._--A very high wind. Coleridge came','2 April 1798','As If Listening to the Wind','Sublime','Earth','The still trees only gently bowed their heads, as if listening to the wind.',cut='A very high'),
dw('_15th._--Set forward after breakfast to Crookham','15 April 1798','Happily We Cannot Shape the Huge Hills','Resolve','Earth','Happily we cannot shape the huge hills, or carve out the valleys according to our fancy.',cut='Set forward'),
mw('Straying further, my eye was attracted','Heartsease and Wild Strawberries','Melancholy','Love','The gaiety of my babe was unmixed; regardless of omens or sentiments, she found a few wild strawberries more grateful than flowers or fancies.'),
mw('Approaching the frontiers, consequently the sea','The Bones of the World','Sublime','Earth'),
mw('The continual recurrence of pine and fir groves','Philosophers in the Pines','Sublime','Earth','Not nymphs, but philosophers, seemed to inhabit them--ever musing'),
mw('It is a kind of rule at sea not to send out a boat','The Resort of Weakness','Resolve','War','Prudence is ever the resort of weakness, and they rarely go as far as they may in any undertaking who are determined not to go beyond it on any account.',end='on any account.'),
mw('The sea was boisterous, but, as I had an experienced pilot','Sufficient for the Day','Resolve','Earth','However, I seldom calculate chances so nicely--sufficient for the day is the obvious evil!'),
ib('Roused by the growling of the dog','Mountain Jim','Dread','Love','"Desperado" was written in large letters all over him.',cut='His face was remarkable',end='his language easy and elegant.'),
ib('This man, known through the Territories','A Man for Whom There Is Now No Room','Melancholy','War','he is a man for whom there is now no room, for the time for blows and blood in this part of Colorado is past',end='when people think it best to avoid him.'),
ib('As this account of the ascent of Long','Long\'s Peak','Sublime','Earth'),
ib('"Jim" had parted with his brusquerie','A Severe Experience of Thirst','Resolve','Earth','It is good for one\'s sympathies to have for once a severe experience of thirst.',end='a severe experience of thirst.'),
ib('To-day I have been all alone in the park','All Alone in the Park','Sublime','Earth','The sky is brilliant and the light intense, or else the solitude would be oppressive.'),
]
E3=[
ak('Laugh and mock if you will at the worship of stone idols','The Sphinx','Sublime','God','upon all and more, this unworldly Sphinx has watched, and watched like a Providence with the same earnest eyes, and the same sad, tranquil mien.'),
ak('The camel kneels to receive her load','The Camel','Melancholy','Earth','If sighs will not move you, she can weep.'),
ak('About this part of my journey I saw the likeness','The Mirage','Sublime','Earth','I saw, as it seemed, a broad sheet of calm water, that stretched far and fair towards the south',np=2),
ak('When evening came I was still within the confines of the Desert','An Ear of Rice','Yearning','Earth','he had travelled all the way on to the border of the living world, and brought me back for token an ear of rice, full, fresh, and green.'),
ak('My tent was spared to the last','The Genius of the Desert','Dread','Earth','The encroaching Englishman was off, and instant upon the fall of the canvas, like an owner who had waited and watched, the genius of the Desert stalked in.'),
jk('I came by ship from Inverness','George and Georgiana Keats','October 1818',1818,'Among the English Poets','Resolve','Art','I think I shall be among the English Poets after my death.',cut='I think I shall be'),
jk('No--not for myself--feeling grateful','George and Georgiana Keats','spring 1819',1819,'Nothing Ever Becomes Real','Resolve','Art','Nothing ever becomes real till it is experienced--Even a Proverb is no proverb to you till your Life has illustrated it.',cut='Nothing ever',end='bear the buffets of the world.'),
jk('In the 2d place, I will speak of my views','Richard Woodhouse','27 October 1818',1818,'Ambitious of Doing the World Some Good','Resolve','Art','I am ambitious of doing the world some good',cut='I am ambitious'),
jk('I find I cannot exist without Poetry','John Hamilton Reynolds','17 April 1817',1817,'I Cannot Exist Without Poetry','Yearning','Art','I find I cannot exist without Poetry--without eternal Poetry--half the day will not do--the whole of it',end='nearly as bad again.'),
jk('My dear Shelley--I am very much gratified','Percy Bysshe Shelley','August 1820',1820,'Load Every Rift','Resolve','Art','You, I am sure, will forgive me for sincerely remarking that you might curb your magnanimity, and be more of an artist, and load every rift of your subject with ore.',cut='There is only one part',end='I am its monk.'),
rd('There is a witchery in the sea','A Witchery in the Sea','Yearning','Earth','There is a witchery in the sea, its songs and stories, and in the mere sight of a ship, and the sailor\'s dress, especially to a young mind',end='after all.'),
rd('One night, while we were in these tropics','From the Flying-Jib-Boom','Sublime','Earth','there rose up from the water, supported only by the small black hull, a pyramid of canvas'),
rd('Yet a sailor\'s life is at best','A Sailor\'s Life','Melancholy','Earth'),
rd('In fact, taking together all that I learned from him','The Hours in the Watch','Resolve','Love'),
lh('There is a story that the most famous of all Japanese robbers','The Robber and the Baby','Sublime','Love'),
lh('Hyogo, this morning, lies bathed','The Ghost of Azure','Sublime','Earth','the great hills behind the town aspire into a cloudless splendor of tint that seems the ghost of azure rather than azure itself.'),
lh('They played with her daily till they grew too big to play','The Nun of the Temple of Amida','Melancholy','Death','And the Bikuni-San lived to play with the children of the children of the children of those who remembered when her temple was built.'),
lh('The Greek marble itself gives proof','A Composite of Souls','Sublime','God'),
sp('4th. Up by break of day to get away the remainder','4 September 1666',1666,'My Parmazan Cheese','Dark Humor','War','And in the evening Sir W. Pen and I did dig another, and put our wine in it; and I my Parmazan cheese, as well as my wine and some other things.',cut='Sir W. Batten not knowing',end='some other things.'),
sp('2nd (Lord’s day). Some of our mayds','2 September 1666',1666,'The Poor Pigeons','Melancholy','War','the poor pigeons, I perceive, were loth to leave their houses, but hovered about the windows and balconys till they were, some of them burned, their wings, and fell down.',cut='Everybody endeavouring',end='and fell down.'),
sp('25th (Christmas-day). To church in the morning','25 December 1665',1665,'These Poor Fools Decoyed','Dark Humor','Love','strange to see what delight we married people have to see these poor fools decoyed into our condition',cut='To church',end='smiling at them.'),
sp('But it is pretty to see what money will do','21 March 1667',1667,'What Money Will Do','Dark Humor','War','But it is pretty to see what money will do.',cut='But it is pretty',end='a pair of horses.'),
sp('3rd. Up and to the Duke of Albemarle','3 April 1665',1665,'Pretty Witty Nell','Dark Humor','Art','All the pleasure of the play was, the King and my Lady Castlemayne were there; and pretty witty Nell',cut='All the pleasure of the play',end='which pleased me mightily.'),
bu('To interpret Nature is not to improve upon her','To Interpret Nature','Sublime','Earth'),

bu('But better than fish or game or grand scenery','Wordless Intercourse','Sublime','Earth'),
mu('Sauntering back to the beach','One Big Mountain, Forest, and Glacial Day','Sublime','God','thanking the Lord for so noble an addition to my life as was this one big mountain, forest, and glacial day.'),
mu('This was toward the end of July','The Shining Mirror Waters','Sublime','Earth','the islands at their feet seemed to float and drowse on the shining mirror waters.'),
]
