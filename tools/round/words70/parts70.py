X=" The whole poem, line breaks kept (indents not kept)."
def W(n): return f"per Wikipedia's article on {n}"
P_=lambda a,r,m,f: M(a,r,m,f,'Poem','Poem')
def po(gid,book,ex,meta,y,a,pe,t,mood,shelf,**k): return G(gid,f'{book}, Project Gutenberg #{gid}',a=a,pe=pe,poem=1,title=t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date=k.pop('date',str(y)),y=y,ex=ex+X,**k,**meta)
def mk(gid,book,ex,meta,y,**kk): return lambda *a,**k: po(gid,book,ex,meta,y,*a,**{**kk,**k})
Me,Su,Ye,Re,Dr,DH,Fu='Melancholy','Sublime','Yearning','Resolve','Dread','Dark Humor','Fury'
AH=P_('A. E. Housman','England (Shropshire)','Europe',62); WY=P_('W. B. Yeats','Ireland','Europe',66); ED=P_('Emily Dickinson','United States (Amherst)','Americas',68)
TH=P_('Thomas Hardy','England (Wessex)','Europe',62); TE=P_('T. S. Eliot','United States / England','Europe',66); EP=P_('Ezra Pound','United States / England','Europe',58)
SS=P_('Siegfried Sassoon','England / France','Europe',60); RG=P_('Robert Graves','England / France','Europe',55)
ET=P_('Edward Thomas','England','Europe',58); CM=P_('Charlotte Mew','England (London)','Europe',50); AC=P_('Adelaide Crapsey','United States (New York)','Americas',50)
DO=P_('Ernest Dowson','England / France','Europe',55); WH=P_('William Ernest Henley','England','Europe',55); RS=P_('Robert Louis Stevenson','Scotland','Europe',62)
PD=P_('Paul Laurence Dunbar','United States (Ohio)','Americas',58); AS=P_('Alan Seeger','United States / France','Americas',52); GJ=P_('Georgia Douglas Johnson','United States (Washington, D.C.)','Americas',50)
CS=P_('Carl Sandburg','United States (Chicago)','Americas',60); EM=P_('Edgar Lee Masters','United States (Illinois)','Americas',55); WS=P_('Wallace Stevens','United States','Americas',62); HD=P_('H.D.','United States / England','Americas',52)
RB=P_('Rupert Brooke','England','Europe',58)
LP=M('Logan Pearsall Smith','England (London)','Europe',48,'Prose','Prose sketch')
hs=mk(5720,'A Shropshire Lad',f"A Shropshire Lad (1896; {W('the book')}); the poem has no title, so the card is titled by its first line and number.",AH,1896,rn=1,wrapc=1)
yw=mk(32233,'The Wind Among the Reeds',f"The Wind Among the Reeds (1899; {W('Yeats')}), titled as this first edition titles it.",WY,1899,wrapc=1)
def dk(series,y): return mk(12242,'Poems by Emily Dickinson, Three Series, Complete',f"Poems by Emily Dickinson, {series} Series ({y}"+("; per Wikipedia's article on Dickinson" if y==1891 else "")+"), edited by Mabel Loomis Todd"+(" and T. W. Higginson" if y<1896 else "")+"; this is the editors' text of the 1890s, which regularised her punctuation and gave some poems titles; the card is titled by the first line.",ED,y)
d1=dk('First',1890); d2=dk('Second',1891); d3=dk('Third',1896)
h5=mk(3255,'Moments of Vision and Miscellaneous Verses',"Moments of Vision (the file prints First Edition 1917).",TH,1917)
h6=mk(4758,'Late Lyrics and Earlier',"Late Lyrics and Earlier (the file is transcribed from the 1922 Macmillan edition; the preface is dated February 1922).",TH,1922)
el=mk(1459,'Prufrock and Other Observations',f"Prufrock and Other Observations (The Egoist, 1917; {W('Eliot')}).",TE,1917)
pd=mk(55564,'Lustra of Ezra Pound',f"Lustra (Elkin Mathews, 1916; {W('Pound')}; the file is the Knopf edition of 1917).",EP,1916)
sa=mk(8930,'Counter-Attack and Other Poems',f"Counter-Attack and Other Poems (Heinemann, 1918; {W('Sassoon')}), with Robert Nichols's introduction.",SS,1918)
gr=mk(10122,'Fairies and Fusiliers',f"Fairies and Fusiliers (1917; {W('Graves')}; the file's title page prints 1918).",RG,1917)
et=mk(22423,'Poems by Edward Thomas',"Poems by Edward Thomas (Selwyn & Blount; the file prints First printed, Oct., 1917).",ET,1917)
cm=mk(71305,"The Farmer's Bride","The Farmer's Bride (The Poetry Bookshop; the file is the new edition of 1921 with eleven new poems, and prints that the original edition was first published in 1916); the card is dated by this printing. Lines the book wraps are joined.",CM,1921,date='By 1921',wrapc=1)
ac=mk(63010,'Verse',"Verse by Adelaide Crapsey (the file prints Copyright, 1915, 1922, and heads the Cinquains 1911–1913).",AC,1915,date='1911–13; printed 1915')
dv=mk(8497,'The Poems and Prose of Ernest Dowson',f"The Poems and Prose of Ernest Dowson, with a memoir by Arthur Symons, from its Verses section (Verses, 1896; {W('Dowson')}).",DO,1896)
dd=mk(8497,'The Poems and Prose of Ernest Dowson',f"The Poems and Prose of Ernest Dowson, with a memoir by Arthur Symons, from its Decorations section (Decorations in Verse and Prose, 1899; {W('Dowson')}).",DO,1899)
def he(y,d=None): return mk(1568,'Poems by William Ernest Henley',"Poems by William Ernest Henley (David Nutt; the file prints First Edition printed January 1898, and is transcribed from the 1907 edition)"+("; the poem carries its own date in the book." if not d else "; the poem is undated there, so the card is dated by this collection."),WH,y,date=d or str(y))
rs=mk(19722,"A Child's Garden of Verses",f"A Child's Garden of Verses (1885; {W('the book')}; the file is an illustrated edition and prints no date).",RS,1885,noill=1)
def du(book,y): return mk(18338,'The Complete Poems of Paul Laurence Dunbar',f"The Complete Poems of Paul Laurence Dunbar (Dodd, Mead; the file prints 1922), from its {book} section ({book}, {y}; {W('Dunbar')}).",PD,y)
se=mk(617,'Poems by Alan Seeger',f"Poems by Alan Seeger, with an introduction by William Archer (1916; {W('Seeger')}).",AS,1916)
def np_(meta): return mk(65807,'The New Poetry: An Anthology',"The New Poetry: An Anthology, edited by Harriet Monroe and Alice Corbin Henderson (Macmillan; the file prints Copyright, 1917, and is a 1920 printing); the card is dated by the anthology's printing.",meta,1917,date='By 1917')
gj=mk(11986,'The Book of American Negro Poetry',"The Book of American Negro Poetry, edited by James Weldon Johnson (Harcourt, Brace; the file prints 1922); the card is dated by the anthology's printing.",GJ,1922,date='By 1922')
bk=mk(9484,'Georgian Poetry 1911–1912',"Georgian Poetry 1911–1912, edited by Edward Marsh (The Poetry Bookshop; the file's prefatory note is dated Oct. 1912); the card is dated by the anthology's printing.",RB,1912,date='By 1912')
SL=lambda fl: fl+' (A Shropshire Lad, {rn})'
E1=[
hs('From far, from eve and morning','I take my endless way.',SL('From far, from eve and morning'),Su,'Death'),
hs('White in the moon the long road lies','That leads me from my love.',SL('White in the moon the long road lies'),Ye,'Love',pen=0),
hs('Be still, my soul, be still','when shall I sleep again?',SL('Be still, my soul, be still'),Dr,'Death'),
hs('Oh, when I was in love with you','Am quite myself again.',SL('Oh, when I was in love with you'),DH,'Love'),
hs('In summertime on Bredon','I hear you, I will come.',SL('Bredon Hill'),Me,'Death',hlast=5),
hs('The lads in their hundreds','in their glory and never be old.',SL('The lads in their hundreds to Ludlow come in for the fair'),Me,'War',hlast=4),
hs('Others, I am not the first','Beneath the suffocating night.',SL('Others, I am not the first'),Dr,'Love'),
hs('Far in a western brookland','About the glimmering weirs.',SL('Far in a western brookland'),Ye,'Earth'),
yw('The host is riding from Knocknarea','Away, come away','The Hosting of the Sidhe',Su,'God',pen=0,hl=4),
yw('O, curlew, cry no more in the air','There is enough evil in the crying of wind.','Hanrahan Reproves the Curlew',Ye,'Love'),
yw('I hear the Shadowy Horses','their tumultuous feet.','Michael Robartes Bids His Beloved Be at Peace',Dr,'Love',hl=2),
yw('When my arms wrap you round','Brood her high lonely mysteries.','Michael Robartes Remembers Forgotten Beauty',Ye,'Love',hl=4),
yw('All things uncomely and broken','a rose in the deeps of my heart.','Aedh Tells of the Rose in His Heart',Ye,'Love',pen=0),
yw('The jester walked in the garden','And the quiet of love in her feet.','The Cap and Bells',Ye,'Love'),
yw('When I play on my fiddle in Dooney','And dance like a wave of the sea.','The Fiddler of Dooney',Re,'Art',pen=0),
yw('Out-worn heart, in a time out-worn','less dear than the dew of the morn.','Into the Twilight',Su,'Earth',pen=0),
d1('If you were coming in the fall','That will not state its sting.','If you were coming in the fall',Ye,'Love'),
d1('I cannot live with you','Despair!','I cannot live with you',Ye,'Love'),
d1('Some keep the Sabbath going to church','going all along!','Some keep the Sabbath going to church',Re,'God'),
d2('There came a wind like a bugle','And yet abide the world!','There came a wind like a bugle',Dr,'Earth'),
d2('How happy is the little stone','In casual simplicity.','How happy is the little stone',Su,'Earth'),
d3('I measure every grief I meet','That some are like my own.','I measure every grief I meet',Me,'Death'),
d3('I stepped from plank to plank','Some call experience.','I stepped from plank to plank',Dr,'Earth'),
d3('A light exists in spring','Upon a sacrament.','A light exists in spring',Su,'Earth'),
]
E2=[
h6("If it's ever spring again",'With the hay, and bees achime.',"If It's Ever Spring Again",Ye,'Love',sn=3,pen=0),
h5('I travel as a phantom now','One that I well can bear!','I Travel as a Phantom Now',Me,'God',sn=3),
h5("“Who's in the next room",'he brought such',"Who's in the Next Room?",Dr,'Death',sn=3),
el('I observe: “Our sentimental friend','Are we then so serious?','Conversation Galante',DH,'Love'),
el('Among the smoke and fog','And should I have the right to smile?','Portrait of a Lady',Me,'Love',hl=3),
pd('Dark eyed','None with swift feet.','Dance Figure',Ye,'Love',pen=0,hl=5),
pd('Go, my songs, seek your praise','take your wounds from it gladly.','Ité',Re,'Art'),
pd('O my songs','Will you find your lost dead among them?','Coda',Me,'Art'),
pd('The rustling of the silk is discontinued','A wet leaf that clings to the threshold.','Liu Ch’e',Me,'Love'),
pd('Come, my songs, let us express','no caste in this family.','Further Instructions',DH,'Art',hl=4),
pd('Light rain is on the light dust','gates of Go.','Four Poems of Departure — Light rain is on the light dust',Me,'Love'),
sa('The boys came back. Bands played','Junkers out of Parliament.','Fight to a Finish',Fu,'War',hlast=3),
sa("We'd gained our first objective",'The counter-attack had failed.','Counter-Attack',Dr,'War',hlast=3),
sa('Well, how are things in Heaven',"I wish they'd killed you in a decent show.",'To Any Dead Officer',Fu,'War',hlast=5),
gr('You young friskies who today','Playing at Royal Welch Fusiliers.','The Next War',DH,'War',hl=4,pen=0),
gr('Christ of His gentleness','Tears like a lover wept.','In the Wilderness',Su,'God',hl=6),
gr('Children born of fairy stock',"I'd love to be a Fairy's child.","I'd Love to Be a Fairy's Child",Ye,'Art'),
et('It rains, and nothing stirs','The past hovering as it revisits the light.','It Rains',Me,'Love',hlast=2),
et('If I should ever by chance grow rich','I shall give them all to my elder daughter.','If I Should Ever by Chance',Ye,'Love',hl=4,pen=0),
et('Out of us all','As poets do.','Words',Re,'Art'),
et("There's nothing like the sun as the year dies",'till we are dead.',"There's Nothing Like the Sun",Su,'Earth',hlast=2),
et('When first I came here I had hope','At parting than at meeting be.','When First',Me,'Earth'),
et('Like the touch of rain she was','And will not open again.','Like the Touch of Rain',Ye,'Love',hlast=4),
et('The last light has gone out of the world','dark within the door.','Liberty',Me,'Death',hlast=4),
]
E3=[
cm('Tide be runnin','Than the wind goin’ over my hand.','Sea Love',Me,'Love'),
cm('His heart, to me, was a place of palaces','Over which Christ wept.','I Have Been Through the Gates',Me,'Love',hlast=3),
cm('Not yet will those measureless fields be green again','some young, piteous, murdered face.','The Cenotaph',Fu,'War',hlast=7),
ac('Listen','And fall.','November Night',Dr,'Earth'),
ac('These be','Just dead.','Triad',Dr,'Death'),
ac('Just now,','So cold?','The Warning',Dr,'Death'),
ac('I know','Like these.','Amaze',Me,'Death',pen=1),
ac('Still as','Am dead.','Moon-Shadows',Me,'Death'),
ac('How frail','The moon.','Niagara, Seen on a Night in November',Su,'Earth'),
ac('The old','Should weep?','Night Winds',Me,'Earth'),
dv('Last night, ah, yesternight','in my fashion.','Non Sum Qualis Eram Bonae sub Regno Cynarae',Ye,'Love',pen=4,hook='I have forgot much, Cynara! gone with the wind,\nFlung roses, roses riotously with the throng,'),
dv('They are not long, the weeping and the laughter','Within a dream.','Vitae Summa Brevis Spem Nos Vetat Incohare Longam',Me,'Death',hlast=4),
dv('With delicate, mad hands','solitude of thine oblivious hours!','To One in Bedlam',Me,'Art',hl=2),
dv('I was not sorrowful, I could not weep','With all my memories that could not sleep.','Spleen',Me,'Love',hl=2),
dd('Let us go hence','turn them into dust.','A Last Word',Dr,'Death',hl=2),
he(1877)('Madam Life','And your little job is done.','Madam Life’s a Piece in Bloom',DH,'Death'),
he(1876)('A late lark twitters','Death.','A Late Lark Twitters from the Quiet Skies',Su,'Death',pex=1,dc2=1,hlast=7),
he(1898,'By 1898')('Or ever the knightly years','And you were a Virgin Slave.','Or Ever the Knightly Years Were Gone',Ye,'Love',pen=0,hl=4),
rs('In winter I get up at night','To have to go to bed by day?','Bed in Summer',DH,'Earth'),
rs('I have a little shadow','fast asleep in bed.','My Shadow',DH,'Earth',hl=2),
rs('The world is so full of a number of things','happy as kings.','Happy Thought',Re,'Earth'),
rs('How do you like to go up in a swing','Up in the air and down!','The Swing',Su,'Earth'),
rs('When I was sick and lay a-bed','pleasant land of counterpane.','The Land of Counterpane',Ye,'Art'),
rs('Dark brown is the river','Shall bring my boats ashore.','Where Go the Boats?',Ye,'Earth'),
rs('Faster than fairies','Each a glimpse and gone for','From a Railway Carriage',Su,'Earth',hl=4),
]
E4=[
du('Lyrics of Sunshine and Shadow',1905)('Because I had loved so deeply','Offers the boon of Death.','Compensation',Me,'Death',sn=2),
du('Lyrics of Lowly Life',1896)('He had his dream, and all through life','He had his dream.','He Had His Dream',Re,'Art',sn=2,pen=0,hl=2),
du('Lyrics of Lowly Life',1896)('An angel, robed in spotless white','called it Dawn.','Dawn',Su,'Earth',sn=2),
du('Lyrics of Love and Laughter',1903)('This is the debt I pay','God, but the interest!','The Debt',Me,'Death',sn=2),
se('I have a rendezvous with Death','I shall not fail that rendezvous.','I Have a Rendezvous with Death',Re,'War',sn=3),
gj('I want to die while you love me','Grow dim or cease to be.','I Want to Die While You Love Me',Ye,'Love',sn=3),
np_(CS)('Desolate and lone','And the harbor’s eyes.','Lost',Me,'Earth'),
np_(CS)('I shall foot it','Shall touch my hands and face.','The Road and the End',Re,'Death'),
np_(CS)('Under the harvest moon','Beautiful, unanswerable questions.','Under the Harvest Moon',Ye,'Death',sn=3),
np_(CS)('Let a joy keep you','Keep away from the little deaths.','Joy',Re,'Love',hlast=4),
np_(CS)('Stuff of the moon','an old pond in the night.','Nocturne in a Deserted Brickyard',Su,'Earth'),
np_(CS)('Give me hunger','Of a little love.','At a Window',Ye,'Love',hook='But leave me a little love,\nA voice to speak to me in the day end,\nA hand to touch me in the dark room\nBreaking the long loneliness.'),
np_(EM)('Out of me unworthy and unknown','From the dust of my bosom!','Anne Rutledge',Su,'Death',hlast=2),
np_(HD)('You are clear','Of your path.','The Garden',Su,'Earth',hook='O wind, rend open the heat,\nCut apart the heat,\nSlit it to tatters.'),
bk('Just now the lilac is in bloom','And is there honey still for tea?','The Old Vicarage, Grantchester',Ye,'Earth',hlast=2),
bk('In a cool curving world he lies','And the dark tide are one with him.','The Fish',Su,'Earth',hl=4),
]
TRX="Trivia (the file prints 1917; its note says some pieces were privately printed at the Chiswick Press in 1902). The whole piece."
def tr(a,t,mood,shelf,**k): return G(8544,'Trivia, Project Gutenberg #8544',a=a,title='Trivia — '+t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date='1917',y=1917,ex=TRX,**k,**LP)
E5=[
tr('Cricketers on village greens','Happiness',Ye,'Earth',hook='Certain grassy lanes seem to lead between the meadows thither; the wild pigeons talk of it behind the woods.'),
tr('They sit there forever on the dim horizon','Stonehenge',DH,'Art',np=2,hook='I leap, I caper, I dance my dance; but when I look up, I see they are not deceived.'),
tr('The servant gave me my coat and hat','Social Success',DH,'Art',np=2,hook='But soon after, "God, it\'s awful," I muttered, "I wish I were dead."'),
tr('And anyhow, soon, so soon','And Anyhow',DH,'Death'),
tr('When winter twilight falls on my street','Pathos',Me,'Death'),
tr('I rang the bell as of old','On the Doorstep',Me,'Love'),
tr('But Oh, those heavenly moments','Apotheosis',DH,'God'),
tr('Battling my way homeward one dark night','The Stars',Su,'God',np=2,hook='I was one of the Princes of the starry Universe; in me also there was something that was not insignificant and mean and of no account.'),
]
