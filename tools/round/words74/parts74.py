X=" The whole poem, line breaks kept (indents not kept)."
def W(n): return f"per Wikipedia's article on {n}"
P_=lambda a,r,m,f,med='Poem': M(a,r,m,f,'Poem',med)
def po(gid,book,ex,meta,y,a,pe,t,mood,shelf,**k): return G(gid,f'{book}, Project Gutenberg #{gid}',a=a,pe=pe,poem=1,title=t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date=k.pop('date',str(y)),y=k.pop('y',y),ex=ex+k.pop('ex2','')+X,**k,**meta)
def mk(gid,book,ex,meta,y,**kk): return lambda *a,**k: po(gid,book,ex,meta,y,*a,**{**kk,**k})
Me,Su,Ye,Re,Dr,DH,Fu='Melancholy','Sublime','Yearning','Resolve','Dread','Dark Humor','Fury'
EU,AMR,IND='Europe','Americas','Africa, Oceania & Indigenous Americas'
RH=P_('Robert Herrick','England (Devon)',EU,58); RL=P_('Richard Lovelace','England',EU,55); EL=P_('Edward Lear','England',EU,66,'Nonsense verse'); AL=P_('Amy Levy','England (London)',EU,45)
EBB=P_('Elizabeth Barrett Browning','England / Italy',EU,62,'Sonnet'); WW=P_('William Wordsworth','England (Lake District)',EU,68); RBU=P_('Robert Burns','Scotland',EU,68,'Song')
PJ=P_('E. Pauline Johnson (Tekahionwake)','Canada (Six Nations of the Grand River)',IND,50); BP=P_('A. B. "Banjo" Paterson','Australia',IND,58,'Bush ballad'); RSV=P_('Robert W. Service','Canada (Yukon)',AMR,58,'Ballad')
WL=P_('Walter Savage Landor','England / Italy',EU,50); AC=P_('Arthur Hugh Clough','England',EU,50); TH=P_('Thomas Hood','England (London)',EU,52); MA=P_('Matthew Arnold','England',EU,58)
WB=P_('William Cullen Bryant','United States',AMR,55); EZ=P_('Emma Lazarus','United States (New York)',AMR,50,'Sonnet'); TT=P_('Thomas Traherne','England',EU,48); LJ=P_('Lionel Johnson','England (London)',EU,45)
FT=P_('Francis Thompson','England (London)',EU,55); GM=P_('George Meredith','England',EU,50); WC=P_('William Collins','England',EU,48,'Ode'); TG=P_('Thomas Gray','England',EU,60,'Ode'); OG=P_('Oliver Goldsmith','Ireland / England',EU,55); TM=P_('Thomas Moore','Ireland',EU,55,'Song')
E1=[]
h=mk(1211,'A Selection from the Lyrical Poems of Robert Herrick (ed. F. T. Palgrave)',f"From Hesperides (1648; {W('Hesperides')}), here in F. T. Palgrave's selection, which modernises the spelling.",RH,1648)
E1+=[h('A sweet disorder in the dress','Is too precise in every part.','Delight in Disorder',Ye,'Love'),
h('I sing of brooks, of blossoms','Of Heaven,--and hope to have it after all.','The Argument of His Book',Su,'Art',hl=2),
h('Bid me to live, and I will live','To live and die for thee.','To Anthea, Who May Command Him Anything',Ye,'Love'),
h('Her eyes the glow-worm lend thee',"My soul I'll pour into thee.",'The Night Piece: To Julia',Ye,'Love'),
h('Fair pledges of a fruitful tree','Into the grave.','To Blossoms',Me,'Death'),
h('Here a little child I stand','Amen.','Grace for a Child',Su,'God',hl=2)]
E1+=[po(703,'Lucasta (ed. W. Carew Hazlitt)',"From Lucasta, in W. Carew Hazlitt's edition, which keeps the old spelling; first printed 1649 (as the editor's introduction dates it). Stanza numbers left out.",RL,1649,'Tell me not, (sweet,) I am unkinde',"Lov'd I not Honour more.",'To Lucasta. Going to the Warres',Re,'War',noroman=1,fn=1,hlast=2)]
l1=mk(13650,'Nonsense Books',"From Nonsense Songs, Stories, Botany, and Alphabets (1871, as the file's front matter dates it), in the collected Nonsense Books. Stanza numbers and picture marks left out.",EL,1871,noroman=1,noill=1)
l2=mk(13650,'Nonsense Books',"From Laughable Lyrics (1877, as the file's front matter dates it), in the collected Nonsense Books. Stanza numbers and picture marks left out.",EL,1877,noroman=1,noill=1)
E1+=[l1('The Owl and the Pussy-Cat went to sea','They danced by the light of the moon.','The Owl and the Pussy-Cat',Ye,'Love',pen=0,hl=4),
l1('They went to sea in a sieve','And they went to sea in a sieve','The Jumblies',DH,'Earth',pen=6,hl=5),
l1('Calico Pie','They never came back to me!','Calico Pie',Me,'Earth',sn=3,pen=0),
l1('Said the Duck to the Kangaroo','As the Duck and the Kangaroo','The Duck and the Kangaroo',DH,'Earth',hl=4),
l2('When awful darkness and silence reign','The Dong with a luminous Nose','The Dong with a Luminous Nose',Me,'Love',pen=4,hl=6),
l2('The Pobble who has no toes','That Pobbles are happier without their toes','The Pobble Who Has No Toes',DH,'Earth',sn=3,hl=4),
l2('On the top of the Crumpetty Tree','the Quangle Wangle Quee',"The Quangle Wangle's Hat",DH,'Earth',pen=0,hl=4)]
E1+=[po(56974,'A London Plane-Tree, and Other Verse',f"The title poem of A London Plane-Tree, and Other Verse (1889; {W('Amy Levy')}).",AL,1889,'Green is the plane-tree in the square','On city breezes borne.','A London Plane-Tree',Me,'Earth')]
b=mk(2002,'Sonnets from the Portuguese',f"Sonnets from the Portuguese (1850; {W('the sequence')}); the sonnets have numbers, not titles, so the card is titled by number and first words.",EBB,1850)
E1+=[b('I thought once how Theocritus had sung','Not Death, but Love','Sonnets from the Portuguese I — I thought once how Theocritus had sung',Su,'Love',hlast=5),
b('Go from me. Yet I feel that I shall stand','And sees within my eyes the tears of two.','Sonnets from the Portuguese VI — Go from me',Ye,'Love',hl=2),
b('The face of all the world is changed','Because thy name moves right in what they say.','Sonnets from the Portuguese VII — The face of all the world is changed',Su,'Love',hl=3),
b('If thou must love me, let it be for nought','through love’s eternity.','Sonnets from the Portuguese XIV — If thou must love me',Ye,'Love',hl=2),
b('Say over again, and yet once over again','To love me also in silence with thy soul.','Sonnets from the Portuguese XXI — Say over again',Ye,'Love',hl=2),
b('When our two souls stand up erect and strong','With darkness and the death-hour rounding it.','Sonnets from the Portuguese XXII — When our two souls stand up',Su,'Love',hl=4),
b('I lived with visions for my company','put man’s best dreams to shame.','Sonnets from the Portuguese XXVI — I lived with visions',Ye,'Love',hl=2)]
w1=mk(8774,'Poems, in Two Volumes, Volume 1',"The text of Poems, in Two Volumes (1807), with that edition's spelling. The edition's line numbers left out.",WW,1807,lnum=1)
w2=mk(8824,'Poems, in Two Volumes, Volume 2',"The text of Poems, in Two Volumes (1807), with that edition's spelling. The edition's line numbers left out.",WW,1807,lnum=1)
E1+=[w1('She was a Phantom of delight','With something of an angel light.','She Was a Phantom of Delight',Ye,'Love',sn=3,hl=4),
w1("Milton! thou should'st be living",'The lowliest duties on itself did lay.','London, 1802',Re,'Art',hl=3),
w1('It is a beauteous Evening','God being with thee when we know it not.','It Is a Beauteous Evening, Calm and Free',Su,'God',hl=3),
w1('Once did She hold the gorgeous East',"Of that which once was great is pass'd away.",'On the Extinction of the Venetian Republic',Me,'War',hlast=2),
w1('Nuns fret not','Should find short solace there, as I have found.',"Nuns Fret Not at Their Convent's Narrow Room",Re,'Art',hl=3),
w1("I travell'd among unknown Men","Which Lucy's eyes survey'd!","I Travell'd among Unknown Men",Ye,'Love',sn=3),
w2('Behold her, single in the field','Long after it was heard no more.','The Solitary Reaper',Ye,'Art'),
w2('O Blithe New-comer','That is fit home for Thee!','To the Cuckoo',Ye,'Earth')]
def bu(y): return mk(1279,'Poems and Songs of Robert Burns',f"Poems and Songs of Robert Burns, which arranges the work by year; this song stands under {y}. In Scots, as printed.",RBU,y)
E1+=[bu(1789)('John Anderson, my jo, John','John Anderson, my jo.','John Anderson, My Jo',Ye,'Love',pen=2,pex=1),
bu(1795)('Is there for honest Poverty','Shall brothers be for a’ that.','A Man’s a Man for A’ That',Re,'War',hl=8),
bu(1791)("Ye banks and braes o' bonie Doon",'But ah! he left the thorn wi’ me.','The Banks o’ Doon',Me,'Love',hl=4),
bu(1791)('Flow gently, sweet Afton','disturb not her dream','Sweet Afton',Ye,'Earth',pen=0),
bu(1796)('O wert thou in the cauld blast','Wad be my Queen, wad be my Queen.','O Wert Thou in the Cauld Blast',Ye,'Love',sn=2)]
def pj(book,y): return mk(5625,'Flint and Feather: Collected Verse',f"Flint and Feather, her collected verse, which prints this among the poems of {book}, first published in {y} (the file's own note).",PJ,y)
ww_,cb=pj('The White Wampum',1895),pj('Canadian Born',1903)
E1+=[cb('Hard by the Indian lodges','Like the dead husks that rustle through her hands.','The Corn Husker',Me,'Earth'),
ww_('A thin wet sky','while the marshes sleep.','Marshlands',Me,'Earth'),
cb('Little brown baby-bird','Little brown baby of mine, go to sleep.','Lullaby of the Iroquois',Ye,'Love',pen=0,hl=4),
cb('Sounds of the seas grow fainter','As night shuts out the day.','Good-bye',Me,'Earth'),
ww_('At husking time the tassel fades','At husking time.','At Husking Time',Me,'Earth',pen=0),
ww_('Idles the night wind','But I have touched your soul in shadow-land.','Moonset',Ye,'Earth')]
p=mk(213,'The Man from Snowy River and Other Verses',"The Man from Snowy River and Other Verses (1895, as the file's front matter dates it).",BP,1895)
E1+=[p('I had written him a letter',"Clancy, of 'The Overflow'.",'Clancy of the Overflow',Ye,'Earth',sn=2,pen=0,wrapc=1),
p('There was movement at the station','And the stockmen tell the story of his ride.','The Man from Snowy River',Re,'Earth',sn=2,wrapc=1,hl=4),
p('It was the man from Ironbark','That flowing beards are all the go way up in Ironbark.','The Man from Ironbark',DH,'Earth',sn=2,wrapc=1,hl=2),
p('The roving breezes come and go',"My letter chases Conroy's sheep along the Castlereagh.",'The Travelling Post Office',Ye,'Earth',sn=3,wrapc=1)]
s=mk(207,'The Spell of the Yukon and Other Verses',f"The Spell of the Yukon and Other Verses, the American title of Songs of a Sourdough (1907; {W('Songs of a Sourdough')}).",RSV,1907,wrapc=1)
E1+=[s('There are strange things done in the midnight sun','I cremated Sam McGee','The Cremation of Sam McGee',DH,'Death',sn=2,pen=0),
s('A bunch of the boys were whooping it up',"was the lady that's known as Lou",'The Shooting of Dan McGrew',Dr,'Death',sn=2,pen=0,hl=4),
s('I wanted the gold, and I sought it',"It's the stillness that fills me with peace.",'The Spell of the Yukon',Ye,'Earth',sn=2,hlast=4),
s("There's a race of men that don't fit in","He's a man who won't fit in.","The Men That Don't Fit In",Me,'Earth',sn=2,hl=4),
s('Have you gazed on naked grandeur','let us go.','The Call of the Wild',Su,'Earth',sn=2,pen=0,hl=4)]
la=mk(21628,'Imaginary Conversations and Poems: A Selection',"From a selection of Landor that prints the short poems by number without dates; Landor died in 1864, so the card says by 1864 and its place on the timeline is rough.",WL,1850,date='By 1864')
E1+=[la('Ah what avails the sceptred race','I consecrate to thee.','Rose Aylmer',Me,'Death'),
po(21628,'Imaginary Conversations and Poems: A Selection',f"From a selection of Landor that prints the short poems by number; this is the epitaph he wrote for himself in 1849 ({W('Landor')}), often called Dying Speech of an Old Philosopher; the card is titled by its first words.",WL,1849,'I strove with none','It sinks, and I am ready to depart.','I Strove with None',Re,'Death'),
la("Past ruin'd Ilion",'These many summers you and me.',"Past Ruin'd Ilion Helen Lives",Su,'Art'),
la('Death stands above me','Is, there is not a word of fear.','Death Stands above Me',Re,'Death')]
c=mk(66689,'Poems of Arthur Hugh Clough',"Poems of Arthur Hugh Clough; the edition prints no date under this poem, and Clough died in 1861, so the card says by 1861.",AC,1855,date='By 1861')
E1+=[po(66689,'Poems of Arthur Hugh Clough',"Poems of Arthur Hugh Clough, which prints 1849 under the poem.",AC,1849,'Say not the struggle nought availeth','But westward, look, the land is bright','Say Not the Struggle Nought Availeth',Re,'War',sn=3,hlast=4),
c('Thou shalt have one God only','Approves all forms of competition.','The Latest Decalogue',DH,'God',hl=4),
c('As ships, becalmed at eve','At last, at last, unite them there!','Qua Cursum Ventus',Me,'Love'),
c('Put forth thy leaf','Be still, refrain thyself, and wait.','In a London Square',Re,'Earth')]
ho=mk(15652,'The Poetical Works of Thomas Hood',"The Poetical Works of Thomas Hood, which prints no date for this poem; Hood died in 1845, so the card says by 1845.",TH,1830,date='By 1845')
E1+=[po(15652,'The Poetical Works of Thomas Hood',f"The Poetical Works of Thomas Hood; first published in 1843 ({W('the poem')}).",TH,1843,'With fingers weary and worn','She sang this "Song of the Shirt!"','The Song of the Shirt',Fu,'War',pen=0),
ho('I remember, I remember','Than when I was a boy.','I Remember, I Remember',Me,'Earth',sn=3),
ho('There is a silence where hath been no sound','self-conscious and alone.','Silence',Su,'Death',hl=3)]
ar=mk(27739,'Poetical Works of Matthew Arnold',"Poetical Works of Matthew Arnold (Macmillan, 1890, as the file's title page dates it), which prints no date for this poem; Arnold died in 1888, so the card says by 1888.",MA,1855,date='By 1888')
E1+=[ar('Others abide our question','Find their sole speech in that victorious brow.','Shakespeare',Su,'Art',hl=3),
ar('Strew on her roses, roses','The vasty hall of death.','Requiescat',Me,'Death'),
ar('Weary of myself, and sick of asking','Who finds himself, loses his misery!','Self-Dependence',Re,'Earth',hlast=2),
ar('Creep into thy narrow bed','Find thy body by the wall!','The Last Word',Re,'War'),
ar('Light flows our war of mocking words','And the sea where it goes.','The Buried Life',Ye,'Love',hl=4)]
E1+=[po(16341,'Poems by William Cullen Bryant',f"Poems by William Cullen Bryant; first printed in the North American Review in 1817 ({W('Thanatopsis')}), here in the poet's later, longer text.",WB,1817,'To him who in the love of Nature holds','and lies down to pleasant dreams.','Thanatopsis',Su,'Death',hlast=9),
po(16341,'Poems by William Cullen Bryant',f"Poems by William Cullen Bryant; first published in 1818 ({W('the poem')}).",WB,1818,'Whither, midst falling dew','Will lead my steps aright.','To a Waterfowl',Su,'God',hlast=4),
po(16341,'Poems by William Cullen Bryant',"Poems by William Cullen Bryant, a collected edition whose front matter is dated 1854; the card says by 1854.",WB,1840,'The melancholy days are come','should perish with the flowers.','The Death of the Flowers',Me,'Death',date='By 1854',hl=2),
po(16341,'Poems by William Cullen Bryant',"Poems by William Cullen Bryant, a collected edition whose front matter is dated 1854; the card says by 1854.",WB,1840,'Thou blossom bright with autumn dew','May look to heaven as I depart.','To the Fringed Gentian',Ye,'Earth',date='By 1854')]
lz=mk(3295,'The Poems of Emma Lazarus, Volume 1',f"The Poems of Emma Lazarus, volume 1, printed after her death in 1887 ({W('Lazarus')} for the year); the card says by 1887.",EZ,1880,date='By 1887')
E1+=[lz('Late-born and woman-souled','To one in love with solitude and song.','Echoes',Re,'Art',hl=2),
lz('I see it as it looked one afternoon','All these fair sounds and sights I made my own.','Long Island Sound',Ye,'Earth',hl=2)]
tr=mk(61586,'The Poetical Works of Thomas Traherne',f"The Poetical Works of Thomas Traherne, edited from the manuscripts by Bertram Dobell; Traherne died in 1674 and the poems were first printed in 1903 ({W('Traherne')}). Stanza numbers left out.",TT,1670,date='Before 1674; first printed 1903',noroman=1)
E1+=[tr('How like an Angel came I down','When I was born.','Wonder',Su,'God',sn=2,pen=0),
tr('These little limbs','yet brought to pass','The Salutation',Su,'God')]
E1+=[po(66520,'Poems',"Poems by Lionel Johnson (1895, as the file dates it), which prints 1893 under the poem.",LJ,1893,'Dark Angel, with thine aching lust','Divine, to the Divinity.','The Dark Angel',Dr,'God',hlast=4),
po(66520,'Poems',"Poems by Lionel Johnson (1895, as the file dates it), which prints 1889 under the poem.",LJ,1889,'Sombre and rich, the skies','Work out a perfect will','By the Statue of King Charles at Charing Cross',Me,'Death'),
po(66520,'Poems',"Poems by Lionel Johnson (1895, as the file dates it), which prints 1889 under the poem.",LJ,1889,'Go from me: I am one of those','To make with you mine home.','Mystic and Cavalier',Dr,'Death',hl=4)]
E1+=[po(1469,'Poems',f"Poems by Francis Thompson; the poem appeared in his first volume in 1893 ({W('The Hound of Heaven')}).",FT,1893,'I fled Him, down the nights','who dravest Me','The Hound of Heaven',Dr,'God',hl=5),
po(1471,'New Poems',f"New Poems (1897; {W('Thompson')}).",FT,1897,'What heart could have thought you','And His graver of frost.','To a Snow-flake',Su,'God',hl=8),
po(41215,'Selected Poems of Francis Thompson',"Selected Poems of Francis Thompson, whose own note says the poem was found among his papers when he died (1907); the footnote mark is left out.",FT,1907,'O world invisible, we view thee','Not of Genesareth, but Thames!','The Kingdom of God',Su,'God',date='Before 1907; printed after his death',fn=1)]
m=mk(1381,'Poems, Volume 1',f"From Modern Love (1862; {W('Modern Love')}); the sections have numbers, not titles.",GM,1862)
E1+=[m('By this he knew she wept with waking eyes','Each wishing for the sword that severs all.','Modern Love I — By this he knew she wept with waking eyes',Dr,'Love',hlast=4),
m('We saw the swallows gathering in the sky','The swan sail with her young beneath her wings.','Modern Love XLVII — We saw the swallows gathering in the sky',Me,'Love',hl=4),
m('Thus piteously Love closed','To throw that faint thin','Modern Love L — Thus piteously Love closed what he begat',Me,'Love',hl=4)]
E1+=[po(29879,'The Poetical Works of William Collins',"The Poetical Works of William Collins, where the poem is headed Ode, Written in the Beginning of the Year 1746.",WC,1746,'How sleep the brave','To dwell a weeping hermit there!','Ode, Written in the Beginning of the Year 1746',Me,'War',lnum=1),
po(30357,'Select Poems of Thomas Gray (ed. William J. Rolfe)',f"Select Poems of Thomas Gray, edited by William J. Rolfe; written in 1747 ({W('Gray')}).",TG,1747,"'Twas on a lofty vase's side",'Nor all that glisters gold.','Ode on the Death of a Favourite Cat, Drowned in a Tub of Gold Fishes',DH,'Death',date='1747',hlast=6,noill=1,lnum=1),
po(3545,'The Complete Poetical Works of Oliver Goldsmith (ed. Austin Dobson)',"The Complete Poetical Works of Oliver Goldsmith; the song is from The Vicar of Wakefield, which the edition's notes date to 27 March 1766.",OG,1766,'When lovely woman stoops to folly','And wring his bosom, is—to die.','When Lovely Woman Stoops to Folly',Me,'Love',hl=4,lnum=1),
po(3545,'The Complete Poetical Works of Oliver Goldsmith (ed. Austin Dobson)',"The Complete Poetical Works of Oliver Goldsmith; the poem is from The Vicar of Wakefield, which the edition's notes date to 27 March 1766.",OG,1766,'Good people all, of every sort','The dog it was that died.','An Elegy on the Death of a Mad Dog',DH,'Death',hlast=4,lnum=1)]
im=mk(8187,'The Complete Poems of Sir Thomas Moore',f"From the Irish Melodies, which appeared in ten numbers between 1808 and 1834 ({W('the Irish Melodies')}); the card gives that span.",TM,1815,date='1808–34')
E1+=[po(8187,'The Complete Poems of Sir Thomas Moore',f"From the Irish Melodies; written in 1805 ({W('the song')}).",TM,1805,"'Tis the last rose of summer",'This bleak world alone?',"'Tis the Last Rose of Summer",Me,'Death',sn=3,date='1805'),
im('The Minstrel-Boy to the war is gone','They shall never sound in slavery.','The Minstrel-Boy',Re,'War'),
im('Believe me, if all those endearing young charms','The same look which she turned when he rose.','Believe Me, If All Those Endearing Young Charms',Ye,'Love',sn=3),
im('At the mid hour of night','Faintly answering still the notes that once were so dear.','At the Mid Hour of Night',Ye,'Love',sn=3,fn=1)]
