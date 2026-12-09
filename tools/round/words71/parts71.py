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

HN=P_('Henry Newbolt','England','Europe',55); SN=P_('Sarojini Naidu','India (Hyderabad)','Near East & South Asia',55); FT=P_('Francis Thompson','England (London)','Europe',55)
JM=P_('John McCrae','Canada / Flanders','Americas',55)
def A_(n,r='United States',f=48): return P_(n,r,'Americas',f)
nb=mk(13900,'Collected Poems 1897–1907',"Collected Poems 1897–1907 by Henry Newbolt (the file prints no other date); the card is dated by the collection's title.",HN,1907,date='By 1907',wrapc=1)
sn_=mk(680,'The Golden Threshold',"The Golden Threshold, with an introduction by Arthur Symons (the file's dedication is dated London, 1896, Hyderabad, 1905).",SN,1905,wrapc=1)
ft=mk(1469,'Poems by Francis Thompson',f"Poems (1893; {W('Thompson')}); the file is transcribed from the September 1909 Burns and Oates edition.",FT,1893)
def ma(meta): return mk(58992,'Modern American Poetry',"Modern American Poetry, revised and enlarged edition, edited by Louis Untermeyer (Harcourt, Brace; the file prints Copyright, 1919, 1921); the card is dated by the anthology's printing.",meta,1921,date='By 1921',wrapc=1)
mc=mk(353,'In Flanders Fields and Other Poems',"In Flanders Fields and Other Poems, with an essay by Sir Andrew Macphail (the file says its text is the New York edition of 1919; McCrae died in 1918); the card is dated by this printing.",JM,1919,date='By 1919')
ac2=mk(63010,'Verse',"Verse by Adelaide Crapsey (the file prints Copyright, 1915, 1922); the card is dated by the first printing.",AC,1915,date='By 1915')
EM2=P_('Edgar Lee Masters','United States (Illinois)','Americas',55)
VL=A_('Vachel Lindsay','United States (Illinois)',55)
E1=[
nb("Drake he's in his hammock",'as they found him long ago',"Drake's Drum",Re,'War',pen=0,hl=4),
nb("There's a breathless hush in the Close",'play the game!"','Vitaï Lampada',Re,'War',pen=0,hook="\"Play up! play up! and play the game!\""),
nb('Ye have robbed','Faded, and the hill slept.','He Fell Among Thieves',Re,'Death',hlast=4),
nb('This is the Chapel','sed pro patri','Clifton Chapel',Re,'God'),
nb('It was eight bells ringing',"She's the Fighting Téméraire.",'The Fighting Téméraire',Me,'War',pen=0),
sn_('Lightly, O lightly','like a pearl on a string.','Palanquin-Bearers',Ye,'Love',pen=0,hl=2),
sn_('Where the voice of the wind calls','the voice of our fate.','Wandering Singers',Ye,'Art',hl=2),
sn_('Weavers, weaving at break of day',"dead man's funeral shroud.",'Indian Weavers',Me,'Death',hlast=4),
sn_('Rise, brothers, rise','mates with the sea.','Coromandel Fishers',Re,'Earth',hl=2),
sn_('From groves of spice','A little lovely dream.','Cradle-Song',Ye,'Love',pen=0),
sn_('Like a joy on the heart of a sorrow','why should I stay behind?','Autumn Song',Me,'Earth'),
sn_('Lord Buddha, on thy lotus-throne','Nirvana of thy Lotus-throne?','To a Buddha Seated on a Lotus',Su,'God',hl=4),
sn_('Tarry a while, O Death','O Death, I cannot die!','The Poet to Death',Re,'Death',pen=0),
ma(A_('Edwin Markham'))('Bowed by the weight of centuries','After the silence of the centuries?','The Man with the Hoe',Fu,'War',hl=4),
ma(A_('Edwin Markham'))('He drew a circle that shut me out','took him in!','Outwitted',Re,'Love'),
ma(A_('Richard Hovey'))('You to the left and I to the right','In the teeth of all winds blowing.','At the Crossroads',Re,'Love',pen=0,hl=4),
ma(A_('John G. Neihardt','United States (Nebraska)'))('Let me live out my years in heat of blood','and snaps!','Let Me Live Out My Years',Re,'Death',hl=2),
ma(A_('Eugene Field'))('The little toy dog is covered','put them there.','Little Boy Blue',Me,'Death',pen=0,hl=4),
ma(A_('Louis Untermeyer'))("God, we don",'a handful of stars!','Caliban in the Coal Mines',Fu,'God',hlast=4),
ma(A_('Lizette Woodworth Reese','United States (Baltimore)'))('When I consider Life and its few years','David his little lad!','Tears',Me,'Death',hlast=3),
ma(A_('Amy Lowell','United States (Massachusetts)',52))('All day long I have been working','bells.','Madonna of the Evening Flowers',Ye,'Love',pex=1,hl=4),
ma(A_('Edna St. Vincent Millay','United States',62))('I shall go back again to the bleak shore','when I was young.','I Shall Go Back',Me,'Love',hl=2),
ma(A_('Edwin Arlington Robinson','United States (Maine)',58))('Dark hills at evening','all wars were done.','The Dark Hills',Me,'War'),
ma(A_('Margaret Widdemer'))('I have shut my little sister in','It was I! It was I!','Factories',Fu,'War',hl=3),
ma(A_('Sidney Lanier','United States (Georgia)',50))('Out of the hills of Habersham','Calls through the valleys of Hall.','Song of the Chattahoochee',Su,'Earth',hl=4),
ma(VL)('Sleep softly','than to live in a name','The Eagle That Is Forgotten',Me,'Death',pen=0,hlast=2),
ma(A_('Jean Starr Untermeyer'))('I edged back against the night','deep fields of the sky.','High Tide',Dr,'Earth'),
]
E2=[
et('Running along a bank','ends where the wood ends.','The Path',Ye,'Earth',hlast=3),
et('Some eyes condemn the earth','it was me they burned.','Some Eyes Condemn',Ye,'Love',hlast=2),
et('The green elm with the one great bough','blackened and obscured be.','October',Me,'Earth',hl=3),
et('They have taken the gable','sweet as Spring.','Swedes',Su,'Earth',hlast=2),
cm('Toll no bell for me','I shall never come back again!','The Changeling',Ye,'Earth',hl=4),
cm('Do you remember the two old people','We did not feel the cold!','The Road to Kérity',Me,'Love',hlast=2),
ac2('In the cold I will rise','under my chin.','The Lonely Death',Dr,'Death'),
ac2('Wouldst thou find my ashes','my funeral urn.','The Immortal Residue',Re,'Art'),
ac2('I make my shroud','fine it is and fair.','Song',Dr,'Death',pen=0,hl=2),
ac('Keep thou','Then weep!','Anguish',Me,'Death'),
dv('Calm, sad, secure','there, is rest.','Nuns of the Perpetual Adoration',Me,'God',pen=0,hl=4),
dv('Exceeding sorrow','This one day!','O Mors! Quam Amara Est Memoria Tua',Me,'Love',pen=0,hl=4),
dv('By the sad waters of separation','the ultimate night.','Exile',Me,'Love',hl=4),
dv('Upon the eyes, the lips','anointed sense will see.','Extreme Unction',Su,'God',hlast=4),
dd('A little while to walk with thee','decadence of the sun.','Transition',Me,'Love',hl=4),
he(1876)('The nightingale has a lyre of gold','hearts and lips together.','The Nightingale Has a Lyre of Gold',Ye,'Love',hl=4),
he(1898,'By 1898')('On the way to Kew','On the way to Kew.','On the Way to Kew',Ye,'Love',pen=0,hl=4),
he(1898,'By 1898')('Some three, or five, or seven','she has a history.','Lady-Probationer (In Hospital, IX)',Me,'Death',hlast=2),
he(1898,'By 1898')('Space and dread and the dark','incommunicable dream.','Space and Dread and the Dark',Dr,'Death',hl=4),
rs('I should like to rise and go','old Egyptian boys.','Travel',Ye,'Earth',hl=4),
rs('The friendly cow all red and white','eats the meadow flowers.','The Cow',DH,'Earth',hl=4),
rs('My tea is nearly ready','nod to him to-night!','The Lamplighter',Ye,'Art',hlast=2),
rs('The rain is raining all around','ships at sea.','Rain',Me,'Earth'),
rs('A birdie with a yellow bill','sleepy-head','Time to Rise',DH,'Earth'),
rs('When I was down beside the sea','could hold no more.','At the Sea-Side',Ye,'Earth'),
rs('My bed is like a little boat','I find my vessel fast.','My Bed Is a Boat',Ye,'Art',hl=4),
]
E3=[
du('Lyrics of Lowly Life',1896)('I am no priest of crooks','Heaven is found.','Religion',Re,'God',sn=2,hlast=2),
du('Lyrics of Love and Laughter',1903)('Out of the sunshine and out of the heat','home in my breast!','The Dove',Ye,'Love',sn=2,hl=2),
du('Lyrics of the Hearthside',1899)('Dream on, for dreams are sweet','weep when thou awakest!','Dreams',Me,'Art',sn=2,hl=4),
du('Lyrics of Sunshine and Shadow',1905)('The mist has left the greening plain','tis morning."','Morning',Su,'Earth',sn=2,pen=0,hl=4),
mc('O guns, fall silent','turn them to their sleep.','The Anxious Dead',Me,'War',hl=4),
mc('Scarlet coats, and crash','night in Brecon Town.','Isandlwana',Me,'War',pen=0,hlast=4),
np_(EM2)('Where are Elmer, Herman','sleeping on the hill.','The Hill',Me,'Death',pen=0,hl=3),
np_(EM2)('They brought me ambrotypes','Under the sun!','Rutherford McDowell',Me,'Art',hlast=3),
np_(CS)('Passing through huddled and ugly walls','free in the open.','The Harbor',Ye,'Earth',hlast=5),
np_(CS)('Among the mountains I wandered','ruins of nations.','The Poor',Su,'War',wrapc=1),
np_(HD)('Are you alive','banded one?','The Pool',Ye,'Earth'),
]
E4=[
hs('Wake: the silver dusk returning','time enough to sleep.','Reveille (A Shropshire Lad, {rn})',Re,'Death',hlast=4),
hs('Think no more, lad; laugh, be jolly','Lays lads underground.',SL('Think no more, lad; laugh, be jolly'),DH,'Death'),
hs('Now hollow fires burn out to black',"nothing but the night.",SL('Now hollow fires burn out to black'),Me,'Death',hlast=4),
hs('When I watch the living meet','turns him to the bride.',SL('When I watch the living meet'),Me,'Death',hlast=4),
hs('When I came last to Ludlow','Amidst the moonlight pale.',SL('When I came last to Ludlow'),Me,'Death',pen=2),
hs('The street sounds to the soldiers','Soldier, I wish you well.',SL("The street sounds to the soldiers' tread"),Ye,'War',hlast=4),
hs('Say, lad, have you things to do','I cannot come."',SL('Say, lad, have you things to do'),Me,'Death',hlast=4),
d1('The sky is low, the clouds are mean','Without her diadem.','The sky is low, the clouds are mean',Me,'Earth'),
d1('To fight aloud is very brave','uniforms of snow.','To fight aloud is very brave',Re,'War',hl=4),
d1('The grass so little has to do','I wish I were the hay!','The grass so little has to do',Ye,'Earth',pen=0,hl=4),
d1('Elysium is as far as to','opening of a door!','Elysium is as far as to',Ye,'Love'),
d1("If I shouldn't be alive",'my granite lip!',"If I shouldn't be alive",Me,'Death'),
d1('My river runs to thee','Take me!','My river runs to thee',Ye,'Love'),
d1('I lost a world the other day','find it, sir, for me!','I lost a world the other day',Me,'Death',hl=4),
d2('A route of evanescence',"easy morning's ride.",'A route of evanescence',Su,'Earth'),
d3('We outgrow love like other things','grandsires wore.','We outgrow love like other things',Me,'Love'),
]
E5=[]
