X=" The whole poem, line breaks kept (indents not kept)."
def W(n): return f"per Wikipedia's article on {n}"
P_=lambda a,r,m,f: M(a,r,m,f,'Poem','Poem')
SS=P_('Siegfried Sassoon','England / France','Europe',60); RG=P_('Robert Graves','England / France','Europe',55); CS=P_('Charles Hamilton Sorley','England / France','Europe',52)
IR=P_('Isaac Rosenberg','England / France','Europe',55); IG=P_('Ivor Gurney','England (Gloucestershire) / France','Europe',52)
WY=P_('W. B. Yeats','Ireland','Europe',66); TH=P_('Thomas Hardy','England (Wessex)','Europe',62); TE=P_('T. S. Eliot','United States / England','Europe',66)
EP=P_('Ezra Pound','United States / England','Europe',58); AM=P_('Alice Meynell','England','Europe',48); DL=P_('D. H. Lawrence','England','Europe',60)
ST=P_('Sara Teasdale','United States','Americas',55); ED=P_('Emily Dickinson','United States (Amherst)','Americas',68); WC=P_('William Carlos Williams','United States (New Jersey)','Americas',58)
RF=P_('Robert Frost','United States (New England)','Americas',68); HB=M('Hilaire Belloc','England','Europe',58,'Poem','Comic verse')
LP=M('Logan Pearsall Smith','England (London)','Europe',48,'Prose','Prose sketch')
def po(gid,book,ex,meta,y,a,pe,t,mood,shelf,**k): return G(gid,f'{book}, Project Gutenberg #{gid}',a=a,pe=pe,poem=1,title=t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date=k.pop('date',str(y)),y=y,ex=ex+X,**k,**meta)
def mk(gid,book,ex,meta,y,**kk): return lambda *a,**k: po(gid,book,ex,meta,y,*a,**{**kk,**k})
sa=mk(8930,'Counter-Attack and Other Poems',f"Counter-Attack and Other Poems (Heinemann, 1918; {W('Sassoon')}), with Robert Nichols's introduction.",SS,1918)
gr=mk(10122,'Fairies and Fusiliers',f"Fairies and Fusiliers (1917; {W('Graves')}; the file's title page prints 1918).",RG,1917)
so=mk(67791,'Marlborough and Other Poems',"Marlborough and Other Poems (Cambridge University Press; the file prints Published, January 1916, and is the third edition of October 1916).",CS,1916)
ro=mk(66889,'Poems by Isaac Rosenberg',"Poems by Isaac Rosenberg, edited by Gordon Bottomley with a memoir by Laurence Binyon (Heinemann; the file prints 1922).",IR,1922)
gu=mk(63895,'Severn & Somme',"Severn & Somme (Sidgwick & Jackson; the file prints First published in 1917).",IG,1917)
y2=mk(36865,'Responsibilities and Other Poems',f"Responsibilities (Cuala Press, 1914; {W('the book')}; text from the Macmillan edition of 1916).",WY,1914)
y1=mk(32491,'The Wild Swans at Coole',"The Wild Swans at Coole (Macmillan; the file prints Published March, 1919).",WY,1919)
y4=mk(30652,'In the Seven Woods',"In the Seven Woods (the file prints Copyright, 1903, and Published August, 1903).",WY,1903)
h2=mk(3168,'Poems of the Past and the Present',f"Poems of the Past and the Present (1901; {W('Hardy')}; text from the 1919 Macmillan pocket edition).",TH,1901)
h4=mk(2863,'Satires of Circumstance',"Satires of Circumstance, Lyrics and Reveries (the file prints First Edition 1914; text from the 1919 Macmillan edition).",TH,1914)
h5=mk(3255,'Moments of Vision and Miscellaneous Verses',"Moments of Vision (the file prints First Edition 1917).",TH,1917)
h6=mk(4758,'Late Lyrics and Earlier',"Late Lyrics and Earlier (the file is transcribed from the 1922 Macmillan edition; the preface is dated February 1922).",TH,1922)
el=mk(1459,'Prufrock and Other Observations',f"Prufrock and Other Observations (The Egoist, 1917; {W('Eliot')}).",TE,1917)
pd=mk(55564,'Lustra of Ezra Pound',f"Lustra (Elkin Mathews, 1916; {W('Pound')}; the file is the Knopf edition of 1917).",EP,1916)
me=mk(79380,'Collected Poems of Alice Meynell',"Collected Poems of Alice Meynell (Burns & Oates; the file prints First Impression, May, 1913); the poem is older than the collection, so the card is dated by this printing.",AM,1913,date='By 1913')
l1=mk(22531,'Amores',"Amores (the file prints Copyright, 1916).",DL,1916,wrapc=1)
l2=mk(22726,'New Poems',"New Poems (the file prints First published, October, 1918).",DL,1918,wrapc=1)
l3=mk(23394,'Look! We Have Come Through!',f"Look! We Have Come Through! (1917; {W('Lawrence')}).",DL,1917,wrapc=1)
ls=mk(442,'Love Songs',f"Love Songs (1917; {W('Teasdale')}; the file was transcribed from a 1918 reprinting).",ST,1917)
def dk(series,y): return mk(12242,'Poems by Emily Dickinson, Three Series, Complete',f"Poems by Emily Dickinson, {series} Series ({y}"+("; per Wikipedia's article on Dickinson" if y==1891 else "")+"), edited by Mabel Loomis Todd"+(" and T. W. Higginson" if y<1896 else "")+"; this is the editors' text of the 1890s, which regularised her punctuation and gave some poems titles; the card is titled by the first line.",ED,y)
d1=dk('First',1890); d2=dk('Second',1891); d3=dk('Third',1896)
w1=mk(51997,'Al Que Quiere!',"A Book of Poems: Al Que Quiere! (the file prints Copyright, 1917).",WC,1917)
f2=mk(29345,'Mountain Interval',"Mountain Interval (the file prints Copyright, 1916).",RF,1916)
def gp(gid,vol,pr,y,artist,reg,fame): return mk(gid,f'Georgian Poetry {vol}',f"Georgian Poetry {vol}, edited by Edward Marsh (The Poetry Bookshop; the file's prefatory note is dated {pr}); the card is dated by the anthology's printing.",P_(artist,reg,'Europe',fame),y,date=f'By {y}')
g1=lambda a,r,f: gp(9484,'1911–1912','Oct. 1912',1912,a,r,f); g2=lambda a,r,f: gp(9506,'1913–1915','Oct. 1915',1915,a,r,f); g3=lambda a,r,f: gp(9546,'1916–1917','September 1917',1917,a,r,f); g4=lambda a,r,f: gp(9621,'1918–1919','September, 1919',1919,a,r,f)
be=mk(27424,'Cautionary Tales for Children',"Cautionary Tales for Children (the file prints First published by Eveleigh Nash, 1907; text from the Duckworth printing). The lines the book breaks around its pictures are joined.",HB,1907,belloc=1)
Me,Su,Ye,Re,Dr,DH,Fu='Melancholy','Sublime','Yearning','Resolve','Dread','Dark Humor','Fury'
E1=[
sa('Dark clouds are smouldering into red','With due regard for decent taste.','How to Die',DH,'War',hook='But they’ve been taught the way to do it\nLike Christian soldiers; not with haste\nAnd shuddering groans; but passing through it\nWith due regard for decent taste.'),
sa('I found him in the guard-room at the Base','Such men have lost all patriotic feeling.','Lamentations',Fu,'War',hook='In my belief\nSuch men have lost all patriotic feeling.'),
sa("When I'm asleep, dreaming and lulled and warm",'Are they not still your brothers through our blood','Sick Leave',Me,'War'),
sa('Now light the candles; one; two','stark, staring mad because of the guns.','Repression of War Experience',Dr,'War',hook="Now light the candles; one; two; there's a moth;\nWhat silly beggars they are to blunder in\nAnd scorch their wings with glory, liquid flame—"),
sa('I am banished from the patient men who fight','And in their tortured eyes I stand forgiven.','Banishment',Re,'War',hook='Love drives me back to grope with them through hell;\nAnd in their tortured eyes I stand forgiven.'),
gr('And have we done with War at last','In dead men breath.','Two Fusiliers',Re,'War'),
gr("When I'm killed, don't think of me",'Your playfellow from the grave.',"When I'm Killed",Me,'War'),
gr('The bugler sent a call of high romance','Jolly young Fusiliers too good to die.','The Last Post',Me,'War'),
gr("I've watched the Seasons passing slow","And Peace, and all that's good.",'1915',Ye,'Love'),
gr('Walking through trees to cool my heat and pain','Breaks his slow smile.','Not Dead',Me,'Death'),
gr('Back from the line one night in June','A fag-end dropped on the silent road.','Corporal Stare',Dr,'War',hook='Only a quiver of smoke that showed\nA fag-end dropped on the silent road.'),
so('All the hills and vales along','So be merry, so be dead.','All the Hills and Vales Along',DH,'War'),
so('When you see millions of the mouthless dead','Great death has made all his for evermore.','When You See Millions of the Mouthless Dead',Dr,'War',hook='When you see millions of the mouthless dead\nAcross your dreams in pale battalions go,'),
so('Such, such is Death','when you are dead','Two Sonnets, II — Such, Such Is Death',Su,'Death',hook='Such, such is Death: no triumph: no defeat:\nOnly an empty pail, a slate rubbed clean,\nA merciful putting away of what has been.'),
so('You are blind like us','The darkness and the thunder and the rain.','To Germany',Re,'War',hook='You are blind like us. Your hurt no man designed,\nAnd no man claimed the conquest of your land.'),
so('We swing ungirded hips','Through the broad bright land.','The Song of the Ungirt Runners',Su,'Earth'),
so('There, where the rusty iron lies','From day to night, from night to day.','Rooks',Me,'Earth'),
ro('Snow is a strange white word','Its pristine bloom.','On Receiving the First News of the War',Dr,'War'),
ro('Grotesque and queerly huddled','Are on your face.','The Troop Ship',Dr,'War'),
ro('My eyes catch ruddy necks','On strong eyes.','Marching (As Seen from the Left File)',Dr,'War',hook='Blind fingers loose an iron cloud\nTo rain immortal darkness\nOn strong eyes.'),
ro('I killed them, but they would not die','But now I call him dirty louse.','The Immortals',DH,'War'),
gu('Only the wanderer','O Severn meadows.','Song — Only the Wanderer',Ye,'Earth'),
gu('Little did I dream, England','None, but you, repay.','Strange Service',Ye,'War'),
gu('Watching the dark my spirit rose','sense of No Man’s Land again','Bach and the Sentry',Me,'Art'),
gu('Pain, pain continual','The amazed heart cries angrily out on God.','Pain',Fu,'War'),
gu('Now, youth, the hour of thy dread passion','like a crown of honour upon the fight','To the Poet Before Battle',Re,'Art'),
]
E2=[
y2('If you have revisited the town','You are safer in the tomb.','To a Shade',Fu,'Death',hook='Away, away! You are safer in the tomb.'),
y2('Toil, and grow rich','With despair.','The Witch',DH,'Love'),
y2('Now all the truth is out','That is most difficult.','To a Friend Whose Work Has Come to Nothing',Re,'Art',hook='Be secret and exult,\nBecause of all things known\nThat is most difficult.'),
y1('The cat went here and there','His changing eyes.','The Cat and the Moon',Su,'Earth',hook='The cat went here and there\nAnd the moon spun round like a top,'),
y1('Dear fellow-artist, why so free','With Landor and with Donne.','To a Young Beauty',DH,'Art',hook='And I may dine at journey’s end\nWith Landor and with Donne.'),
y1('I think it better that in times like these',"Or an old man upon a winter's night.",'On Being Asked for a War Poem',Re,'War'),
y4('I heard the old, old men say','Like the waters.','The Old Men Admiring Themselves in the Water',Me,'Death'),
y4('One that is ever kind said yesterday',"You'd know the folly of being comforted.",'The Folly of Being Comforted',Ye,'Love',hook="O heart, O heart, if she'd but turn her head,\nYou'd know the folly of being comforted."),
h2('Wintertime nighs','Waits in unhope.','In Tenebris, I',Me,'Death'),
h4('I found her out there','With the heart of a child.','I Found Her Out There',Me,'Love',sn=3),
h5('In the third-class seat sat the journeying boy','But are not of?','Midnight on the Great Western',Me,'Earth'),
h5('Portion of this yew','That made them what they were!','Transformations',Su,'Death'),
h5('I am the family face','That heeds no call to die.','Heredity',Su,'Death'),
h6('This is the weather the cuckoo likes','And so do I.','Weathers',Ye,'Earth',noroman=1,pen=4),
h6('Its former green is blue and thin','They are as light as upper air!','The Garden Seat',Me,'Death',pen=2),
el('They are rattling breakfast plates','And vanishes along the level of the roofs.','Morning at the Window',Me,'Earth'),
el('The readers of the Boston Evening Transcript','here is the Boston Evening Transcript','The Boston Evening Transcript',DH,'Art'),
el('Miss Helen Slingsby was my maiden aunt','Who had always been so careful while her mistress lived.','Aunt Helen',DH,'Death'),
el('Stand on the highest pavement of the stair','The troubled midnight and the noon’s repose.','La Figlia Che Piange',Ye,'Love',hook='Stand on the highest pavement of the stair—\nLean on a garden urn—\nWeave, weave the sunlight in your hair—'),
pd('Like a skein of loose silk blown against a wall','will commit that indiscretion.','The Garden',DH,'Love',hook='Like a skein of loose silk blown against a wall\nShe walks by the railing of a path in Kensington Gardens,'),
pd('I make a pact with you, Walt Whitman','Let there be commerce between us.','A Pact',Re,'Art'),
pd('O generation of the thoroughly smug','and do not even own clothing.','Salutation',DH,'Art'),
pd('O helpless few in my country','I have beaten out my exile.','The Rest',Re,'Art',hook='I have weathered the storm,\nI have beaten out my exile.'),
pd('The petals fall in the fountain','Their ochre clings to the stone.','Ts’ai Chi’h',Su,'Earth'),
pd('As cool as the pale wet leaves','She lay beside me in the dawn.','Alba',Ye,'Love'),
pd('O fan of white silk','You also are laid aside.','Fan-Piece, for Her Imperial Lord',Me,'Love'),
pd('All the while they were talking the new morality','Of a Japanese paper napkin.','The Encounter',Ye,'Love'),
me('I must not think of thee','I am gathered to thy heart.','Renouncement',Ye,'Love',hook='With the first dream that comes with the first sleep\nI run, I run, I am gathered to thy heart.'),
me('She walks—the lady of my delight','A shepherdess of sheep.','The Shepherdess',Su,'Love',pen=0),
]
E3=[
l2('Softly, in the dusk, a woman is singing to me','child for the past.','Piano',Ye,'Love'),
l1('Outside the house an ash-tree hung','of the ash.','Discord in Childhood',Dr,'Love'),
l1('Why does the thin grey strand','I let them float up the dark chimney.','Sorrow',Me,'Death'),
l1('A yellow leaf from the darkness','Of leaves and lamps and traffic mingled before me.','Brooding Grief',Me,'Death',dc2=1),
l3('The dawn was apple-green','now for the first time seen.','Green',Su,'Love'),
ls('Peace flows into me','Give me your stars to hold.','Peace',Su,'Love'),
ls('If I should see your eyes again','And cannot wear in sober day.','Jewels',Ye,'Love'),
ls('I hoped that he would love me','As all the dreams I had.','The Kiss',DH,'Love'),
ls('Love in my heart was a fresh tide flowing','Are broken forevermore.','Tides',Me,'Love'),
d1('If I can stop one heart from breaking','I shall not live in vain.','If I can stop one heart from breaking',Re,'Love',pen=2),
d2('I like to see it lap the miles','At its own stable door.','I like to see it lap the miles',Su,'Earth'),
d2('I started early, took my dog','At me, the sea withdrew.','I started early, took my dog',Su,'Earth'),
d3('Heart, we will forget him','I may remember him!','Heart, we will forget him',Ye,'Love'),
d1("I'll tell you how the sun rose",'And led the flock away.',"I'll tell you how the sun rose",Su,'Earth'),
d2('Faith is a fine invention','In an emergency!','Faith is a fine invention',DH,'God'),
d1('Exultation is the going','Of the first league out from land?','Exultation is the going',Su,'Earth'),
d2('Surgeons must be very careful','Life!','Surgeons must be very careful',Dr,'Death'),
w1('In brilliant gas light','I am ready for bed.','Good Night',Me,'Art',hook='In brilliant gas light\nI turn the kitchen spigot\nand watch the water plash\ninto the clean white sink.'),
w1('The little sparrows','astonish me beyond words.','Pastoral — The Little Sparrows',Su,'Earth',hook='These things\nastonish me beyond words.'),
f2('Love has earth to which she clings','To find fused in another star.','Bond and Free',Su,'Love'),
g1('W. H. Davies','Wales / England',50)('It was the Rainbow gave thee birth','Sigh with her bosom over me.','The Kingfisher',Su,'Earth'),
g1('Walter de la Mare','England',55)('Far are the shades of Arabia','They have stolen his wits away.','Arabia',Ye,'Art'),
g2('Harold Monro','England (London)',48)('When the tea is brought at five','Three or four hours unconscious there.','Milk for the Cat',DH,'Earth'),
g2('Harold Monro','England (London)',48)('Nymph, nymph, what are your beads','No.','Overheard on a Saltmarsh',Ye,'Art',pen=4,hook='Nymph, nymph, what are your beads?\nGreen glass, goblin. Why do you stare at them?\nGive them me.\nNo.'),
g2('James Stephens','Ireland',50)('I hear a sudden cry of pain','I am searching everywhere.','The Snare',Dr,'Earth',pen=0),
g2('W. H. Davies','Wales / England',50)('Thy beauty haunts me heart and soul','Is greater than thy nightingales.','The Moon',Su,'Earth'),
g2('James Elroy Flecker','England',52)('I have seen old ships sail like swans asleep','And the whole deck put on its leaves again.','The Old Ships',Su,'Art',hook='I have seen old ships sail like swans asleep\nBeyond the village which men still call Tyre,'),
g2('Francis Ledwidge','Ireland',48)('And Gwydion said to Math','And bore away his wife of birds and flowers.','The Wife of Llew',Su,'Love'),
g2('W. H. Davies','Wales / England',50)('Sweet Chance, that led my steps abroad','This side the tomb.','A Great Time',Su,'Earth'),
g2('Rupert Brooke','England',60)('I have been so great a lover','say, \'He loved.\'','The Great Lover',Ye,'Love',hook='These I have loved:\nWhite plates and cups, clean-gleaming,\nRinged with blue lines; and feathery, faery dust;'),
g3('Ralph Hodgson','England',50)("'Twould ring the bells of Heaven",'And little hunted hares.','The Bells of Heaven',Fu,'Earth'),
g3('Wilfrid Wilson Gibson','England',50)('We who are left, how shall we look again','the heart-break in the heart of things?','Lament',Me,'War'),
g3('W. J. Turner','Australia / England',48)('When I was but thirteen or so','They had stolen my soul away!','Romance',Ye,'Art',hook='Chimborazo, Cotopaxi\nThey had stolen my soul away!'),
g3('Gordon Bottomley','England',45)('What poets sang in Atlantis',"Poetry's immortality will pass.",'Atlantis',Me,'Art',hook='What poets sang in Atlantis? Who can tell\nThe epics of Atlantis or their names?'),
g4('John Drinkwater','England',48)('At the top of the house the apples are laid in rows','On moon-washed apples of wonder.','Moonlit Apples',Su,'Earth'),
be('There was a Boy whose name was Jim','For fear of finding something worse.','Jim, Who Ran Away from His Nurse, and Was Eaten by a Lion',DH,'Death',hook='And always keep a-hold of Nurse\nFor fear of finding something worse.'),
be('The Chief Defect of Henry King','With that the Wretched Child expires.','Henry King, Who Chewed Bits of String, and Was Early Cut Off in Dreadful Agonies',DH,'Death',hook='The Chief Defect of Henry King\nWas chewing little bits of String.'),
be('Matilda told such Dreadful Lies','Matilda, and the House, were Burned.','Matilda, Who Told Lies, and Was Burned to Death',DH,'Death',hook='For every time She shouted “Fire!”\nThey only answered “Little Liar!”'),
]
TRX="Trivia (the file prints 1917; its note says some pieces were privately printed at the Chiswick Press in 1902). The whole piece."
def tr(a,t,mood,shelf,**k): return G(8544,'Trivia, Project Gutenberg #8544',a=a,title='Trivia — '+t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date='1917',y=1917,ex=TRX,**k,**LP)
E4=[
tr('What a bore it is, waking up','Green Ivory',DH,'Art',np=3,hook='What a bore it is, waking up in the morning always the same person.'),
tr('"I must really improve my Mind,"','Edification',DH,'Art',hook='So I toil and toil on at the vain task of edification, though the wind tears off the tiles, the floors give way, the ceilings fall, strange birds build untidy nests in the rafters, and owls hoot and laugh in the tumbling chimneys.'),
tr('What shall I compare it to, this fantastic thing','The Spider',Dr,'Art',np=2,hook='And at its centre, pondering forever the Problem of Existence, sits motionless the spider-like and uncanny Soul.'),
tr('There is a great tree in Sussex','The Poplar',DH,'Earth',np=2,hook='But the owner of this Tree lives in London, reading books.'),
tr('The other day, depressed on the Underground','Consolation',Re,'Art',np=2,hook='This was enough, this joy not dulled by Age, this polite and unpunished vice, this selfish, serene, life-long intoxication.'),
tr('Shabby old waistcoat','Old Clothes',Me,'Death'),
tr('From under the roof of my umbrella','Under an Umbrella',Me,'Death',np=2,hook='And through how many rains and years shall I still hurry down wet streets—middle-aged, and then, perhaps, very old? And on what errands?'),
tr('"My own view is," I began','Humiliation',DH,'Art',hook='"My own view is," I began, but no one listened.'),
]
