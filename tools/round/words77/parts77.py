X=" The whole poem, line breaks kept (indents not kept)."
def W(n): return f"per Wikipedia's article on {n}"
P_=lambda a,r,m,f,med='Poem': M(a,r,m,f,'Poem',med)
def po(gid,book,ex,meta,y,a,pe,t,mood,shelf,**k): return G(gid,f'{book}, Project Gutenberg #{gid}',a=a,pe=pe,poem=1,title=t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date=k.pop('date',str(y)),y=k.pop('y',y),ex=ex+k.pop('ex2','')+X,**k,**meta)
def mk(gid,book,ex,meta,y,**kk): return lambda *a,**k: po(gid,book,ex,meta,y,*a,**{**kk,**k})
Me,Su,Ye,Re,Dr,DH,Fu='Melancholy','Sublime','Yearning','Resolve','Dread','Dark Humor','Fury'
EU,AMR,IND='Europe','Americas','Africa, Oceania & Indigenous Americas'
RH=P_('Robert Herrick','England (Devon)',EU,58); RL=P_('Richard Lovelace','England',EU,55); EL=P_('Edward Lear','England',EU,66,'Nonsense verse'); AL=P_('Amy Levy','England (London)',EU,45)
def pr(gid,book,ex,meta,date,y,pre=''):
    def f(a,t,mood,shelf,**k):
        return G(gid,f'{book}, Project Gutenberg #{gid}',a=a,title=(pre+t) if pre else t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date=k.pop('date',date),y=k.pop('y',y),ex=ex+k.pop('ex2',''),**{**meta,**k})
    return f
NE='Near East & South Asia'; EA='East & Inner Asia'
E1=[]
# ---- prose
HE=M('Herodotus','Greece (Halicarnassus)',EU,60,'Prose','History','G. C. Macaulay')
WJ=M('William James','United States / Scotland (Edinburgh)',AMR,56,'Prose','Lecture')
PK=M('Peter Kropotkin','Russia / England',EU,52,'Prose','Treatise')
AT=M('Alexis de Tocqueville','France / United States',EU,58,'Prose','Treatise','Henry Reeve')
PL=M('Plutarch','Greece (Chaeronea)',EU,58,'Prose','Biography')
TC=M('Thucydides','Greece (Athens)',EU,58,'Prose','History','Richard Crawley')
EGB=M('Edward Gibbon','England',EU,58,'Prose','History')
FD=M('Frederick Douglass','United States (Maryland)',AMR,60,'Prose','Memoir')
UG=M('Ulysses S. Grant','United States',AMR,58,'Prose','Memoir')
WS=M('William Tecumseh Sherman','United States (Georgia)',AMR,55,'Prose','Letter')
CC=M('Carl von Clausewitz','Prussia',EU,58,'Prose','Military treatise','J. J. Graham')
JL=M('John Locke','England',EU,60,'Prose','Treatise')
BF=M('Benjamin Franklin','United States (Philadelphia)',AMR,64,'Prose','Memoir')
JM=M('John Stuart Mill','England',EU,58,'Prose','Memoir')
KM=M('Karl Marx and Friedrich Engels','England (London)',EU,66,'Prose','Manifesto','Samuel Moore')
SJ=M('Samuel Johnson','England (London)',EU,62,'Prose','Preface')
CD=M('Charles Darwin','England (Kent)',EU,66,'Prose','Treatise')
FN=M('Fridtjof Nansen','Norway / Arctic Ocean',EU,54,'Prose','Travel journal')
def hd(gid,vol): return pr(gid,f'The History of Herodotus, vol. {vol}',f"The History of Herodotus in G. C. Macaulay's translation, volume {vol} (the file says it was prepared from an edition dated 1890), Project Gutenberg #{gid}. The Histories date from the 5th century BCE ({W('the Histories')}, which gives about 425 BC for their completion). Chapter number and the translator's footnote numbers dropped.",HE,'5th century BCE',-430,'The Histories — ')
h1=hd(2707,1); h2=hd(2456,2)
vr=pr(621,'The Varieties of Religious Experience',"The Varieties of Religious Experience, the Gifford Lectures given at Edinburgh in 1901–1902 (the file prints those years and a preface dated March 1902), Project Gutenberg #621. Italics marks and footnote numbers dropped.",WJ,'1902',1902,'The Varieties of Religious Experience — ')
ka=pr(4341,'Mutual Aid: A Factor of Evolution',"Mutual Aid: A Factor of Evolution (the file prints 1902), written in English, Project Gutenberg #4341.",PK,'1902',1902,'Mutual Aid — ')
d1=pr(815,'Democracy in America, Volume 1',"Democracy in America, volume 1 (De la démocratie en Amérique, 1835; the year as the site's other cards from this book give it) in Henry Reeve's translation, as the file credits it, Project Gutenberg #815.",AT,'1835',1835,'Democracy in America — ')
d2=pr(816,'Democracy in America, Volume 2',"Democracy in America, volume 2 (1840; the year as the site's other cards from this book give it) in Henry Reeve's translation, as the file credits it, Project Gutenberg #816.",AT,'1840',1840,'Democracy in America — ')
pl=pr(674,'Plutarch’s Lives',f"Plutarch's Parallel Lives (early 2nd century; {W('the Parallel Lives')}) in the translation known as Dryden's, in the revision Project Gutenberg's catalogue credits to Arthur Hugh Clough; the file itself names no translator. Project Gutenberg #674.",PL,'Early 2nd century',110)
tc=pr(7142,'The History of the Peloponnesian War',f"The History of the Peloponnesian War in Richard Crawley's translation, as the file credits it ({W('the History')}), Project Gutenberg #7142. From the Melian dialogue in Book V; the speaker's label (Athenians) is left off.",TC,'Late 5th century BCE',-410,'The Peloponnesian War — ')
gb=pr(25717,'The History of the Decline and Fall of the Roman Empire',f"The History of the Decline and Fall of the Roman Empire (1776–1789; {W('the History')}), Project Gutenberg #25717.",EGB,'1776–1789',1780,'The Decline and Fall of the Roman Empire — ')
mb=pr(202,'My Bondage and My Freedom',"My Bondage and My Freedom (the file prints its 1855 copyright entry), Project Gutenberg #202. Italics marks dropped.",FD,'1855',1855,'My Bondage and My Freedom — ')
ug=pr(4367,'Personal Memoirs of U. S. Grant',"Personal Memoirs of U. S. Grant (the file's preface is dated Mount MacGregor, New York, July 1, 1885), Project Gutenberg #4367.",UG,'1885',1885,'Personal Memoirs — ')
ws=pr(4361,'Memoirs of General William T. Sherman',"Sherman's letter to the mayor and councilmen of Atlanta, headed 'In the Field, Atlanta, Georgia, September 12, 1864', as he prints it in his Memoirs (first edition 1875 by the file's own preface; the file is the second edition), Project Gutenberg #4361.",WS,'12 September 1864',1864,'Letter to the Mayor of Atlanta — ')
cw=pr(1946,'On War',f"On War (Vom Kriege, published 1832; {W('On War')}) in Colonel J. J. Graham's translation, as the file credits it (the file says 1874 was the first edition of this translation), Project Gutenberg #1946. Italics marks dropped.",CC,'1832',1832,'On War — ')
lk=pr(7370,'Second Treatise of Government',f"The Second Treatise of Government, from Two Treatises of Government (published anonymously in 1689; {W('Two Treatises of Government')}; the file says it gives the 1690 text in a later edition's spelling), Project Gutenberg #7370. Section number dropped.",JL,'1689',1689,'Second Treatise of Government — ')
fa=pr(20203,'Autobiography of Benjamin Franklin',f"The Autobiography of Benjamin Franklin (written between 1771 and 1790 and first published after his death; {W('the Autobiography')}), in the edition the file prints (Henry Holt, copyright 1916), Project Gutenberg #20203. Italics marks and the editor's footnote numbers dropped.",BF,'Written 1771–1790',1771,'Autobiography — ')
ma=pr(10378,'Autobiography',f"Mill's Autobiography, Project Gutenberg #10378. The file prints no publication date; the text itself speaks of 1870 as the present, and Mill died in 1873 ({W('John Stuart Mill')}), so the card says by 1873. Italics marks dropped.",JM,'By 1873',1873,'Autobiography — ')
cm=pr(61,'The Communist Manifesto',f"Manifesto of the Communist Party (published in London in 1848; {W('The Communist Manifesto')}), in the text the file heads 'From the English edition of 1888, edited by Friedrich Engels' (Samuel Moore's translation, per the same article), Project Gutenberg #61.",KM,'1848',1848,'Manifesto of the Communist Party — ')
jd=pr(5430,'Preface to a Dictionary of the English Language',f"The Preface to A Dictionary of the English Language (published 15 April 1755; {W('the Dictionary')}), Project Gutenberg #5430.",SJ,'1755',1755,'Preface to the Dictionary — ')
os_=pr(1228,'On the Origin of Species',"On the Origin of Species, the first edition (the file prints 1859, First Edition), chapter 4, Project Gutenberg #1228.",CD,'1859',1859,'On the Origin of Species — ')
fn_=pr(30197,'Farthest North, vol. I',"Farthest North: Being the Record of a Voyage of Exploration of the Ship Fram, 1893–96 (the file prints Copyright, 1897, by Harper & Brothers), volume I, Project Gutenberg #30197. Written in Norwegian; the file names no translator.",FN,'1897',1897,'Farthest North — ')
E1+=[
h1('5, and I thought that they said well','The Gift of the River',Su,'Earth',cs='it is manifest in truth',ce='gift of the river',hs='it is a gift',he='of the river'),
h1('38. It is clear to me therefore','Law Is King',DH,'God',bare=1,ce='law is king',hs='thus all think',he='by far the best'),
h2('16. While the Barbarians were engaged','The Most Hateful Grief',Me,'War',cs='And these things which I say',ce='no power over the event',hs='the most hateful grief',he='over the event'),
vr('In a recital like this','The Yes Function',DH,'God',cs='The sway of alcohol over mankind',ce='one with truth',hs='Sobriety diminishes',he='says yes'),
vr('These words are of course literally true','The Moral Equivalent of War',Re,'War',cs='One hears of the mechanical equivalent',ce='proved itself to be incompatible',hs='What we now need',he='moral equivalent of war'),
vr('And here religion comes to our rescue','The Floods and Waterspouts of God',Su,'God',hs='There is a state of mind',he='waterspouts of God'),
ka('The mutual-aid tendency in man has so remote','So Remote an Origin',Re,'Earth',ce='vicissitudes of history'),
d1('There are, at the present time, two great nations','Two Great Nations',Su,'War',hs='There are, at the present time',he='Russians and the Americans'),
d2('An aristocracy seldom yields without','Born Equal',Su,'War',cs='The great advantage of the Americans',hs='they are born equal',he='becoming so'),
d2('I think that in no country in the civilized world','Philosophy in the United States',DH,'Art',ce='scarcely known to them',hs='I think that in no country',he='than in the United States'),
pl('Caesar, in the meantime, being out of his praetorship','Caesar — The First Man Among These Fellows',Re,'War',cs='In his journey, as he was crossing the Alps',ce='second man in Rome',hs='For my part',he='second man in Rome'),
pl('She received several letters, both from Antony','Antony — Cleopatra on the Cydnus',Ye,'Love',ce='to see the sight',hs='she came sailing',he='fifes and harps'),
pl('Alexander was naturally most munificent','Alexander — One Tear of a Mother',Ye,'Love',cs='when he read a long letter from Antipater',hs='does not know',he='letters as these'),
tc('Athenians. Hope, danger’s comforter','Hope, Danger’s Comforter',Dr,'War',cs='Hope, danger',hs='Hope, danger',he='without ruin'),
gb('In the second century of the Christian','Opening',Su,'War',hs='In the second century',he='portion of mankind'),
gb('The monstrous vices of the son','The Power of Instruction',DH,'Art',cs='But the power of instruction',ce='profligate favorite',hs='the power of instruction',he='almost superfluous'),
mb('Master Hugh was amazed at the simplicity','Knowledge Unfits a Child to Be a Slave',Re,'War',cs='It was a new and special revelation',ce='least expected it',hs='knowledge unfits',he='to be a slave'),
ug('What General Lee\'s feelings were I do not know','Appomattox',Me,'War',hs='I felt like anything',he='so long and valiantly'),
ug('"Man proposes and God disposes."','Man Proposes and God Disposes',Me,'God'),
ug('There was no intimation given that the removal','The Mexican War',Fu,'War',cs='For myself, I was bitterly opposed',ce='additional territory',hs='to this day regard the war',he='weaker nation'),
ws('You cannot qualify war in harsher terms','War Is Cruelty',Fu,'War',ce='which is eternal war',hs='War is cruelty',he='refine it'),
cw('Everything is very simple in War','Friction',Dr,'War',ce='who has not seen War',hs='Everything is very simple',he='thing is difficult'),
cw('War is the province of chance','The Province of Chance',Dr,'War',hs='War is the province',he='of chance'),
cw('War therefore is an act of violence','An Act of Violence',Fu,'War'),
lk('Sect. 57. The law, that was to govern Adam','Where There Is No Law',Re,'War',cs='So that, however it may be mistaken',ce='which cannot be, where there is no law',hs='the end of law',he='enlarge freedom'),
lk('Sect. 49. Thus in the beginning','All the World Was America',Su,'Earth',cs='Thus in the beginning',hs='in the beginning',he='was America'),
lk('Sect. 6. But though this be a state of liberty','The Law of Nature',Re,'God',cs='The state of nature has a law',ce='liberty, or possessions',hs='being all equal',he='or possessions'),
fa('I believe I have omitted mentioning','A Reasonable Creature',DH,'Art',hs='So convenient a thing',he='a mind to do'),
fa('That felicity, when I reflected on it','A Second Edition',Ye,'Death',hs='I should have no objection',he='faults of the first'),
ma('The experiences of this period had two','Ask Yourself Whether You Are Happy',Me,'Art',cs='The enjoyments of life',ce='fatal questioning',hs='Ask yourself',he='cease to be so'),
cm('The bourgeoisie cannot exist without','All That Is Solid Melts into Air',Dr,'War',cs='Constant revolutionising of production',hs='All that is solid',he='is profaned'),
cm('A spectre is haunting Europe','A Spectre Is Haunting Europe',Dr,'War',hs='A spectre is haunting',he='spectre of Communism'),
jd('In this work, when it shall be found','Frigid Tranquillity',Me,'Art',cs='I have protracted my work',hs='I have protracted',he='empty sounds'),
os_('The affinities of all the beings of the same class','The Great Tree of Life',Su,'Earth',cs='As buds give rise by growth',hs='so by generation',he='beautiful ramifications'),
fn_('Unseen and untrodden under their spotless','Opening',Su,'Earth',hs='Unseen and untrodden',he='dawn of time'),
fn_('"But the temperature continues to fall','The Infinite Cycle of Eternity',Dr,'Death',cs='Millions of years roll on',hs='A stiffened, lifeless',he='through eternity'),
]
# ---- verse: the Oxford Book of English Verse
OBK='The Oxford Book of English Verse, 1250–1900'
OBX="From The Oxford Book of English Verse, 1250–1900, chosen and edited by Arthur Quiller-Couch (Oxford: Clarendon Press; first edition 1900; the file transcribes the impression of 1931), in the anthology's modernised text and under the title it gives the poem. "
def ob(meta,y,date,why,whole=" The whole poem as the anthology prints it, line breaks kept (indents not kept)."):
    def f(a,pe,t,mood,shelf,**k):
        return G(66619,f'{OBK}, Project Gutenberg #66619',a=a,pe=pe,poem=1,title=t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date=k.pop('date',date),y=k.pop('y',y),ex=OBX+k.pop('why',why)+k.pop('whole',whole),**k,**meta)
    return f
def by(name,reg,death,fame,macro=EU,med='Poem'):
    return ob(P_(name,reg,macro,fame,med),death,f'By {death}',f"The anthology gives no date for the poem, so the card says by {death}, the year of the poet's death as the anthology gives it.")
def b19(name,reg,fame): return ob(P_(name,reg,EU,fame),1900,'By 1900',"The anthology gives no date for the poem, so the card says by 1900, the year the anthology was first printed.")
BL=ob(P_('Anonymous','Scotland',EU,52,'Ballad'),1600,'Date uncertain (traditional ballad)',"The anthology prints it among its Ballads and Songs by Unknown Authors and gives no date.")
sp=by('Edmund Spenser','England',1599,60); gr=by('Robert Greene','England',1592,48); lo=by('Thomas Lodge','England',1625,48); da=by('Samuel Daniel','England',1619,48)
sh=by('William Shakespeare','England',1616,70,med='Song'); fl=by('John Fletcher','England',1625,50); be=by('Francis Beaumont','England',1616,50); gh=by('George Herbert','England',1632,58)
hk=by('Robert Herrick','England (Devon)',1674,58); lv=by('Richard Lovelace','England',1658,55); co=by('Abraham Cowley','England',1667,48); mv=by('Andrew Marvell','England',1678,60)
ab=by('Aphra Behn','England',1689,55,med='Song'); ro=by('John Wilmot, Earl of Rochester','England',1680,55)
ds=ob(P_('Charles Sackville, Earl of Dorset','England',EU,45,'Song'),1665,'1665',"The anthology heads it 'Written at Sea, in the First Dutch War (1665), the night before an Engagement', and the card takes its year from that.")
cp=by('William Cowper','England',1800,55); bu=by('Robert Burns','Scotland',1796,64,med='Song'); ww=by('William Wordsworth','England (Lake District)',1850,66)
sc=by('Sir Walter Scott','Scotland',1832,60); ca=by('Thomas Campbell','Scotland',1844,50); pk=by('Thomas Love Peacock','England',1866,50); la=by('Walter Savage Landor','England',1864,52)
bn=by('George Gordon, Lord Byron','England',1824,66); sy=by('Percy Bysshe Shelley','England / Italy',1822,66); ke=by('John Keats','England',1821,68); bd=by('Thomas Lovell Beddoes','England',1849,48)
em=by('Ralph Waldo Emerson','United States (Massachusetts)',1882,62,macro=AMR); ba=by('William Barnes','England (Dorset)',1886,48); ki=by('Charles Kingsley','England',1875,50); rbr=by('Robert Browning','England',1889,64)
ar=by('Matthew Arnold','England',1888,60); cy=by('William Johnson Cory','England',1892,48); os2=by("Arthur O'Shaughnessy",'England',1881,52)
sw=b19('Algernon Charles Swinburne','England',58); al=b19('Andrew Lang','Scotland',48)
E1+=[
BL('Ye Highlands and ye Lawlands','Come sounding through the town!','The Bonny Earl of Murray',Me,'Death',pel=1,hl=4),
BL('There were twa sisters sat in a bour','By the bonnie milldams o’ Binnorie','Binnorie',Dr,'Death',pel=1,hl=4),
BL('True Thomas lay','True Thomas on earth was never seen.','Thomas the Rhymer',Su,'God',pel=1,hl=4),
sp('Most glorious Lord','Love is the lesson which the Lord us taught.','Easter',Su,'God',hlast=2,why="The anthology gives no date for the poem and prints it in Spenser's own spelling, so the card says by 1599, the year of the poet's death as the anthology gives it."),
sp('Fresh Spring, the herald','For none can call againe the passèd time.','Whilst It Is Prime',Ye,'Love',hlast=2,why="The anthology gives no date for the poem and prints it in Spenser's own spelling, so the card says by 1599, the year of the poet's death as the anthology gives it."),
gr('Weep not, my wanton','When thou art old there’s grief enough for thee.','Sephestia’s Lullaby',Me,'Love',pel=1,hl=2),
lo('Love in my bosom like a bee','Spare not, but play thee!','Rosalind’s Madrigal',Ye,'Love',hl=2),
da('Love is a sickness full of woes','Heigh ho!','Love Is a Sickness',DH,'Love',pel=1,hl=2),
sh('Blow, blow, thou winter wind','This life is most jolly.','Blow, Blow, Thou Winter Wind',Me,'Earth',pel=1,hl=3),
sh('Under the greenwood tree','An if he will come to me.','Under the Greenwood Tree',Ye,'Earth',hl=4),
sh('O mistress mine','Youth’s a stuff will not endure.','Sweet-and-Twenty',Ye,'Love',hlast=2),
sh('Come away, come away, death','To weep there!','Dirge — Come away, come away, death',Me,'Death',hl=2),
fl('Hence, all you vain delights','lovely melancholy.','Melancholy',Me,'Art',hlast=1),
be('Mortality, behold and fear','Buried in dust, once dead by fate.','On the Tombs in Westminster Abbey',Me,'Death',hl=2),
gh('Throw away Thy rod','Throw away Thy wrath!','Discipline',Re,'God',pel=1,hl=4),
hk('Sweet, be not proud of those two eyes','When all your world of beauty’s gone.','To Dianeme',Me,'Love',hlast=4),
hk('Ye have been fresh and green','Your poor estates, alone.','To Meadows',Me,'Earth',hl=4),
lv('If to be absent were to be','their earthy bodies left behind.','To Lucasta, Going beyond the Seas',Ye,'Love',hl=4),
co('The thirsty earth soaks up the rain','Why, man of morals, tell me why?','Anacreontics — Drinking',DH,'Earth',hlast=4),
mv('See with what simplicity','Nip in the blossom all our hopes and thee.','The Picture of Little T. C. in a Prospect of Flowers',Me,'Earth',hl=4),
ab('Love in fantastic triumph sate','Whilst thine the victor is, and free!','Song — Love in fantastic triumph sate',Fu,'Love',hl=2),
ro('Absent from thee I languish still','And lose my everlasting rest.','Return',Ye,'Love',hl=2),
ro('All my past life is mine no more','’Tis all that Heaven allows.','Love and Life',Me,'Love',hl=2),
ds('To all you ladies now at land','With a fa, la, la, la, la.','Song — To all you ladies now at land',DH,'War',pel=1,hl=4),
cp('The twentieth year is well-nigh past','My Mary!','My Mary',Me,'Love',pel=1,hl=4),
ww('She dwelt among the untrodden ways','The difference to me!','Lucy — She dwelt among the untrodden ways',Me,'Death',hlast=4,why="The anthology prints it as part ii of the group it heads Lucy and gives no date, so the card says by 1850, the year of the poet's death as the anthology gives it."),
ww('A slumber did my spirit seal','With rocks, and stones, and trees.','Lucy — A slumber did my spirit seal',Me,'Death',why="The anthology prints it as part v of the group it heads Lucy and gives no date, so the card says by 1850, the year of the poet's death as the anthology gives it.",hlast=4),
ww('Surprised by joy','Could to my sight that heavenly face restore.','Desideria',Me,'Death',hl=4),
sc('Proud Maisie is in the wood','Welcome, proud lady!’','Proud Maisie',Dr,'Death',hl=4),
sc('Breathes there the man','Unwept, unhonour’d, and unsung.','Patriotism — Innominatus',Fu,'War',hl=3),
ca('Ye Mariners of England','And the storm has ceased to blow.','Ye Mariners of England',Re,'War',pel=1,hl=4),
pk('Seamen three! What men be ye?','And your ballast is old wine.','Three Men of Gotham',DH,'Earth',pel=1,hl=4),
la('Mother, I cannot mind my wheel','And often swore my lips were sweet.','Mother, I Cannot Mind My Wheel',Ye,'Love',hl=4),
bn('When we two parted','With silence and tears.','When We Two Parted',Me,'Love',pel=1,hl=4),
sy('I arise from dreams of thee','Where it will break at last!','The Indian Serenade',Ye,'Love',hl=4),
ke('In a drear-nighted December','Was never said in rhyme.','Stanzas — In a drear-nighted December',Me,'Earth',hl=4),
bd('If thou wilt ease thine heart','In eastern sky.','Wolfram’s Dirge',Me,'Death',hl=4),
em('Give all to love','The gods arrive.','Give All to Love',Re,'Love',hlast=2),
ba('Since I noo mwore do zee your feäce','To come vor evermwore.','The Wife A-Lost',Me,'Death',hl=4,why="The anthology gives no date for the poem and prints it in Barnes's own Dorset spelling, so the card says by 1886, the year of the poet's death as the anthology gives it."),
ki('Airly Beacon, Airly Beacon','With his baby on my knee!','Airly Beacon',Me,'Love',hl=4),
rbr('The year’s at the spring','All’s right with the world!','Pippa’s Song',Su,'God',hlast=2),
ar('Come, dear children, let us away','The kings of the sea.’','The Forsaken Merman',Me,'Love',pel=1,hl=2),
cy('You promise heavens free from strife','I clasp them, is because they die.','Mimnermus in Church',Re,'Death',hlast=4),
sw('When the hounds of spring','the fawn that flies.','Chorus from ‘Atalanta’',Su,'Earth',hl=4),
os2('We are the music-makers','Or one that is coming to birth.','Ode — We are the music-makers',Su,'Art',hl=2),
al('As one that for a weary space has lain','The surge and thunder of the Odyssey.','The Odyssey',Su,'Art',hlast=2),
]
