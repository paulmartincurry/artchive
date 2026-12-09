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
UG=M('Ulysses S. Grant','United States',AMR,58,'Prose','Memoir')
WS=M('William Tecumseh Sherman','United States',AMR,55,'Prose','Memoir')
CC=M('Carl von Clausewitz','Prussia',EU,58,'Prose','Military treatise','J. J. Graham')
JL=M('John Locke','England',EU,60,'Prose','Treatise')
BF=M('Benjamin Franklin','United States (Philadelphia)',AMR,64,'Prose','Memoir')
JM=M('John Stuart Mill','England',EU,58,'Prose','Memoir')
KM=M('Karl Marx and Friedrich Engels','England (London)',EU,66,'Prose','Manifesto','Samuel Moore')
CD=M('Charles Darwin','England (Kent)',EU,66,'Prose','Treatise')
FN=M('Fridtjof Nansen','Norway / Arctic Ocean',EU,54,'Prose','Travel journal')
EGB=M('Edward Gibbon','England',EU,58,'Prose','History')
WJ=M('William James','United States / Scotland (Edinburgh)',AMR,56,'Prose','Lecture')
JP=M('John Wesley Powell','United States (Grand Canyon)',AMR,54,'Prose','Exploration journal')
JR=M('Jacob Riis','United States (New York)',AMR,52,'Prose','Reportage')
BW=M('Booker T. Washington','United States (Virginia / Alabama)',AMR,60,'Prose','Memoir')
TM=M('Thomas More','England',EU,60,'Prose','Dialogue','Gilbert Burnet')
SM=M('Sir Thomas Malory','England',EU,62,'Prose','Romance')
JC=M('Julius Caesar','Rome / Gaul',EU,60,'Prose','History','W. A. MacDevitt')
SN=M('Solomon Northup','United States (New York / Louisiana)',AMR,58,'Prose','Memoir')
AW=M('Alfred Russel Wallace','England / Malay Archipelago',EU,52,'Prose','Travel')
SA=M('Augustine of Hippo','Roman North Africa (Hippo Regius)',IND,62,'Prose','Autobiography','E. B. Pusey')
JN=M('John Henry Newman','England / Ireland (Dublin)',EU,52,'Prose','Lecture')
MP=M('Mungo Park','Scotland / West Africa (Ségou)',EU,50,'Prose','Travel')
TR=M('Theodore Roosevelt','United States',AMR,58,'Prose','Memoir')
JLo=M('Jack London','United States',AMR,62,'Prose','Memoir')
OW1=M('Oscar Wilde','Britain / Ireland (Reading Gaol)',EU,66,'Prose','Letter')
OW2=M('Oscar Wilde','England (London)',EU,66,'Prose','Essay')
RP=M('Robert E. Peary','United States / Arctic Ocean',AMR,50,'Prose','Exploration journal')
MH=M('Matthew Henson','United States / Arctic Ocean',AMR,54,'Prose','Memoir')
AR=M('Aristotle','Greece (Athens)',EU,65,'Prose','Treatise','S. H. Butcher')
HG=M('Henry George','United States (San Francisco)',AMR,50,'Prose','Treatise')
ST=M('Sun Tzu','China',EA,60,'Prose','Military treatise','Lionel Giles')
JE=M('Jonathan Edwards','United States (Connecticut)',AMR,56,'Prose','Sermon')
ug=pr(4367,'Personal Memoirs of U. S. Grant',"Personal Memoirs of U. S. Grant (the file's preface is dated Mount MacGregor, New York, July 1, 1885), Project Gutenberg #4367.",UG,'1885',1885,'Personal Memoirs — ')
ws=pr(4361,'Memoirs of General William T. Sherman',"Memoirs of General William T. Sherman (first edition 1875 by the file's own preface; the file is the second edition), from the closing chapter on the military lessons of the war, Project Gutenberg #4361.",WS,'1875',1875,'Memoirs — ')
cw=pr(1946,'On War',f"On War (Vom Kriege, published 1832; {W('On War')}) in Colonel J. J. Graham's translation, as the file credits it (the file says 1874 was the first edition of this translation), Project Gutenberg #1946. Italics marks dropped.",CC,'1832; English 1874',1832,'On War — ')
lk=pr(7370,'Second Treatise of Government',f"The Second Treatise of Government, from Two Treatises of Government (published anonymously in 1689; {W('Two Treatises of Government')}; the file says it gives the 1690 text), Project Gutenberg #7370. The section number is left off.",JL,'1689',1689,'Second Treatise of Government — ')
fa=pr(20203,'Autobiography of Benjamin Franklin',f"The Autobiography of Benjamin Franklin (written between 1771 and 1790 and first published after his death; {W('the Autobiography')}), in the edition the file prints, Project Gutenberg #20203. The editor's footnote marks and italics marks dropped.",BF,'1771–1790',1784,'Autobiography — ')
ma=pr(10378,'Autobiography',f"Mill's Autobiography, Project Gutenberg #10378. The file prints no publication date; the text itself speaks of 1870 as the present, and Mill died in 1873 ({W('John Stuart Mill')}), so the card says by 1873.",JM,'By 1873',1873,'Autobiography — ')
cm=pr(61,'The Communist Manifesto',f"Manifesto of the Communist Party (published in London in 1848; {W('The Communist Manifesto')}), in the text the file heads 'From the English edition of 1888, edited by Friedrich Engels', Project Gutenberg #61.",KM,'1848; English 1888',1848,'The Communist Manifesto — ')
os_=pr(1228,'On the Origin of Species',"On the Origin of Species, the first edition (the file prints 1859, First Edition), Project Gutenberg #1228.",CD,'1859',1859,'On the Origin of Species — ')
dm=pr(2300,'The Descent of Man',f"The Descent of Man, and Selection in Relation to Sex (first published 1871 by the file's own preface to the second edition, whose text the file gives), Project Gutenberg #2300.",CD,'1871',1871,'The Descent of Man — ')
fn_=pr(30197,'Farthest North, vol. I',"Farthest North: Being the Record of a Voyage of Exploration of the Ship Fram, 1893–96 (the file prints Copyright, 1897, by Harper & Brothers), volume I, Project Gutenberg #30197. The file names no translator. From Nansen's diary as he prints it; the opening quotation mark of the diary entry is left off.",FN,'1897',1897,'Farthest North — ')
gb=pr(25717,'The History of the Decline and Fall of the Roman Empire',f"The History of the Decline and Fall of the Roman Empire (1776–1789; {W('the History')}), from the General Observations on the Fall of the Roman Empire in the West, Project Gutenberg #25717.",EGB,'1776–1789',1781,'The Decline and Fall — ')
vr=pr(621,'The Varieties of Religious Experience',"The Varieties of Religious Experience, the Gifford Lectures given at Edinburgh in 1901–1902 (the file prints those years and a preface dated March 1902), Project Gutenberg #621.",WJ,'1902',1902,'The Varieties of Religious Experience — ')
pw=pr(8082,'Canyons of the Colorado',"Canyons of the Colorado (the file prints 'First published 1895'), Project Gutenberg #8082.",JP,'1895',1895,'Canyons of the Colorado — ')
ri=pr(45502,'How the Other Half Lives',"How the Other Half Lives: Studies Among the Tenements of New York (the file prints 1890 and Copyright, 1890), the opening of the introduction, Project Gutenberg #45502.",JR,'1890',1890,'How the Other Half Lives — ')
bw=pr(2376,'Up from Slavery: An Autobiography',f"Up from Slavery: An Autobiography (1901, {W('Up from Slavery')}; the file prints no date for the book), Project Gutenberg #2376.",BW,'1901',1901,'Up from Slavery — ')
um=pr(2130,'Utopia',f"Utopia (1516, {W('Utopia')}) in Gilbert Burnet's translation of 1684, which the file's introduction says is the translation it gives, Project Gutenberg #2130.",TM,'1516; English 1684',1516,'Utopia — ')
MX=f"Le Morte d'Arthur in a modernised-spelling text of Caxton's edition (the file's bibliographical note says Caxton finished his edition the last day of July 1485; {W('Le Morte d’Arthur')}, which also gives 1485)"
m1=pr(1251,"Le Morte d'Arthur, vol. 1",MX+", volume 1, Project Gutenberg #1251.",SM,'1485',1485,'Le Morte d’Arthur — ')
m2=pr(1252,"Le Morte d'Arthur, vol. 2",MX+", volume 2, Project Gutenberg #1252. Italics marks dropped.",SM,'1485',1485,'Le Morte d’Arthur — ')
cg=pr(10657,'"De Bello Gallico" and Other Commentaries',f"The Gallic War in W. A. MacDevitt's translation, as the file credits it (Everyman's Library; the file prints 'First published in this edition, 1915'), Project Gutenberg #10657. The commentaries cover the years 58 to 50 BCE ({W('Commentarii de Bello Gallico')}, which says the campaigns begin in 58 BC), so the card says 1st century BCE. The chapter number is left off.",JC,'1st century BCE; English by 1915',-50,'The Gallic War — ')
sn_=pr(45631,'Twelve Years a Slave',"Twelve Years a Slave: Narrative of Solomon Northup (the file prints Derby and Miller, 1853), Project Gutenberg #45631. Italics marks dropped.",SN,'1853',1853,'Twelve Years a Slave — ')
w1=pr(2530,'The Malay Archipelago, vol. 1',f"The Malay Archipelago (1869, {W('The Malay Archipelago')}; the file prints no date for the book), volume 1, Project Gutenberg #2530.",AW,'1869',1869,'The Malay Archipelago — ')
w2=pr(2539,'The Malay Archipelago, vol. 2',f"The Malay Archipelago (1869, {W('The Malay Archipelago')}; the file prints no date for the book), volume 2, Project Gutenberg #2539.",AW,'1869',1869,'The Malay Archipelago — ')
au=pr(3296,'The Confessions of St. Augustine',f"The Confessions (written in Latin between AD 397 and 400, {W('the Confessions')}) in E. B. Pusey's translation, as the file credits it, Book XI, Project Gutenberg #3296.",SA,'397–400 CE',398,'Confessions — ')
nw=pr(24526,'The Idea of a University',"The Idea of a University Defined and Illustrated (the file prints the author's dedication of the discourses dated November 21, 1852), Project Gutenberg #24526.",JN,'1852',1852,'The Idea of a University — ')
mp=pr(5266,'Travels in the Interior of Africa, vol. 1',f"Travels in the Interior of Africa (first published 1799 as Travels in the Interior Districts of Africa, {W('Mungo Park')}), in Cassell's National Library edition, which the file dates 1893, volume 1, Project Gutenberg #5266. The passage stops before the chorus.",MP,'1799',1799,'Travels in the Interior of Africa — ')
tr=pr(3335,'Theodore Roosevelt: An Autobiography',"Theodore Roosevelt: An Autobiography (the file says the book was first published in 1913 and prints a foreword dated Sagamore Hill, October 1, 1913), Project Gutenberg #3335.",TR,'1913',1913,'An Autobiography — ')
jl=pr(14658,'The Road',"The Road (the file prints 1907), Project Gutenberg #14658.",JLo,'1907',1907,'The Road — ')
dp=pr(921,'De Profundis',f"De Profundis, the letter Wilde wrote in Reading Gaol between January and March 1897 ({W('De Profundis')}), in the abridged text first published in 1905 that the file transcribes from the 1913 Methuen edition, Project Gutenberg #921. Italics marks dropped.",OW1,'1897; published 1905',1897,'De Profundis — ')
so=pr(1017,'The Soul of Man',f"The Soul of Man under Socialism (1891, {W('The Soul of Man Under Socialism')}), which the file transcribes from the 1909 Arthur L. Humphreys edition, Project Gutenberg #1017.",OW2,'1891',1891,'The Soul of Man under Socialism — ')
pe=pr(18975,'The North Pole',"The North Pole: Its Discovery in 1909 under the Auspices of the Peary Arctic Club (the file prints Copyright, 1910, by Frederick A. Stokes Company), Project Gutenberg #18975.",RP,'1910',1910,'The North Pole — ')
mh=pr(20923,'A Negro Explorer at the North Pole',"Matthew Henson's memoir of the 1909 expedition (the file prints Copyright, 1912, and February, 1912; the book's own title is given in the credit as printed), Project Gutenberg #20923. Italics marks dropped.",MH,'1912',1912,'At the North Pole — ')
ap=pr(1974,'The Poetics of Aristotle',f"The Poetics (c. 335 BCE, {W('the Poetics')}) in S. H. Butcher's translation, as the file credits it, Project Gutenberg #1974.",AR,'c. 335 BCE',-335,'Poetics — ')
hg=pr(55308,'Progress and Poverty',"Progress and Poverty (the file prints the author's preface dated San Francisco, March, 1879), from the introductory chapter, Project Gutenberg #55308.",HG,'1879',1879,'Progress and Poverty — ')
st=pr(132,'The Art of War',f"The Art of War (roughly 5th century BCE, {W('The Art of War')}) in Lionel Giles's translation (the file prints 1910), Project Gutenberg #132. Giles's bracketed commentary is left out.",ST,'5th century BCE; English 1910',-500,'The Art of War — ')
je=pr(34632,'Selected Sermons of Jonathan Edwards',"Sinners in the Hands of an Angry God, preached at Enfield on July 8th, 1741 (the file prints that heading), from H. Norman Gardiner's edition of the Selected Sermons (Macmillan, 1904), Project Gutenberg #34632.",JE,'1741',1741,'Sinners in the Hands of an Angry God — ')
E1+=[
ug('My family is American','My Family Is American',Re,'War'),
ug('I would not have the anniversaries','Truthful History',Re,'War',hs='I would like to see truthful history',he='history written'),
ug('I feel that we are on the eve','The Eve of a New Era',Ye,'Death',hs='I feel that we are',he='Federal and Confederate'),
ug('At the time of which I now write','As Much Afraid of Me',DH,'War',cs='The place where Harris had been encamped',hs='It occurred to me at once',he='I had been of him'),
ws('To be at the head of a strong column','The Highest Pleasure of War',Dr,'War',hs='To be at the head',he='strongest mark'),
cw('War is the province of danger','The Province of Danger',Re,'War'),
cw('Now, philanthropists may easily imagine','The Errors of Benevolence',Fu,'War',ce='are the worst',hs='in such dangerous things',he='are the worst'),
cw('Great part of the information obtained in War','Information in War',Dr,'War',ce='must be his guide',hs='Great part of the information',he='doubtful character'),
cw('The best Strategy is','To Be Very Strong',Re,'War',ce='keep the forces concentrated',hs='The best Strategy',he='decisive point'),
cw('We see, therefore, that War is not merely a political act','By Other Means',Dr,'War',ce='means which it uses',hs='War is not merely',he='by other means'),
lk('Sect. 95. Men being','Free, Equal, and Independent',Re,'War',cs='MEN being, as has been said',ce='not of it',decap=1,hs='MEN being',he='his own consent'),
lk('Sect. 27. Though the earth','A Property in His Own Person',Re,'Earth',cs='Though the earth',ce='properly his',hs='every man has a property',he='but himself'),
lk('Sect. 202. Where-ever law ends','Where Law Ends',Fu,'War',cs='Where-ever law ends',ce='to be a magistrate',hs='Where-ever law ends',he='tyranny begins'),
lk('Sect. 240. Here, it is like','The People Shall Be Judge',Re,'War',cs='Here, it is like',hs='The people shall be judge',he='people shall be judge'),
fa('It was about this time I conceived','Moral Perfection',DH,'God',ce='too strong for reason',hs='I conceived the bold',he='moral perfection'),
fa('My scheme of Order gave me the most trouble','A Speckled Ax',DH,'Art',cs='like the man who, in buying an ax',ce='in countenance',hs='I think I like',he='speckled ax best'),
fa('In reality, there is, perhaps, no one','Proud of My Humility',DH,'God',hs='even if I could conceive',he='proud of my humility'),
ma('A man who, in his own practice','Greek at Three',Me,'Art',cs='I have no remembrance',ce='wrote out for me on cards',hs='I have no remembrance',he='three years old'),
ma('From the winter of 1821','Nothing Left to Live For',Me,'Death',cs='it occurred to me to put the question',hs='Suppose that all your objects',he='distinctly answered, "No!"'),
ma('There was one cardinal point','Never Does All He Can',Re,'Art',cs='A pupil from whom'),
cm('The history of all hitherto existing societies','Class Struggles',Fu,'War'),
cm('Each step in the development of the bourgeoisie','A Committee',DH,'War',cs='The executive of the modern State'),
cm('In place of the old bourgeois society','The Free Development of Each',Ye,'War',hs='the free development of each',he='development of all'),
os_('It may be said that natural selection is daily','Daily and Hourly Scrutinising',Su,'Earth',hs='natural selection is daily',he='all that is good'),
os_('We will now discuss in a little more detail','The Face of Nature Bright with Gladness',Dr,'Earth',cs='We behold the face of nature',hs='We behold the face',he='destroying life'),
dm('Man may be excused for feeling some pride','The Indelible Stamp',Su,'Earth',hs='Man still bears',he='lowly origin'),
dm('This work contains hardly any original facts','Ignorance Begets Confidence',DH,'Art',cs='It has often and confidently been asserted',ce='solved by science',hs='ignorance more frequently',he='than does knowledge'),
fn_('"The ice is restless','The Ice Is Restless',Dr,'Earth',cs='The ice is restless',hs='It begins with a gentle crack',he='start up'),
fn_('"Wednesday, November 14th','Snow-Shoe Runs by Moonlight',Su,'Earth',cs='How marvellous are these',hs='At times one longs',he='interpret them'),
fn_('"Tuesday, September 26th','The Arctic Night',Su,'Earth',cs='Nothing more wonderfully beautiful',ce='unchanging friends',hs='Nothing more wonderfully',he='color etherealized'),
gb('The rise of a city, which swelled','Immoderate Greatness',Me,'War',ce='subsisted so long',hs='the decline of Rome',he='immoderate greatness'),
vr('This sadness lies at the heart','The Skull Will Grin In',Dr,'Death',ce='glow and gilding vanish',hs='still the evil background',he='at the banquet'),
pw('We have an unknown distance yet to run','An Unknown River to Explore',Dr,'Earth',hs='We have an unknown distance',he='river to explore'),
pw('The glories and the beauties of form','The Grand Canyon',Su,'Earth',hs='You cannot see the Grand Canyon',he='through its labyrinths'),
ri('Long ago it was said that','The Other Half',Fu,'War',ce='underneath',hs='Long ago it was said',he='did not care'),
bw('I was born a slave on a plantation','Opening',DH,'War',hs='I am not quite sure',he='at some time'),
bw('In later years, I confess','Success Is to Be Measured',Re,'War',hs='success is to be measured',he='trying to succeed'),
bw('A ship lost at sea for many days','Cast Down Your Bucket',Re,'War',ce='Amazon River',hs='The answer from the friendly vessel',he='where you are'),
bw('This first visit which General Armstrong','Great Men Cultivate Love',Re,'Love',cs='From his example in this respect',hs='great men cultivate love',he='spirit of hatred'),
um('“I was then much obliged','Sheep That Devour Men',Fu,'Earth',cs='your sheep, which are naturally mild',ce='lodge their sheep in them',hs='Your sheep',he='but towns'),
um('“Therefore I must say that, as I hope for mercy','A Conspiracy of the Rich',Fu,'War',cs='I can have no other notion',ce='as much as they please',hs='they are a conspiracy',he='private ends'),
um('“It is certain that all things appear incredible','Gold and Silver',DH,'Earth',cs='The folly of men has enhanced',hs='Nature, as an indulgent parent',he='vain and useless'),
m1('Then stood the realm in great jeopardy','The Sword in the Stone',Su,'War',cs='And when matins and the first mass',hs='Whoso pulleth out',he='of all England'),
m2('Yet some men say in many parts of England','Rex Quondam, Rexque Futurus',Ye,'Death',ce='Rexque futurus',hs='Yet some men say',he='is not dead'),
m2('And thus it passed on from Candlemass','The Month of May',Ye,'Love',ce='forgotten by negligence',hs='the month of May was come',he='bring forth fruit'),
m2('Then Sir Bedivere departed','The Sword and the Water',Su,'Death',ce='in the water',hs='there came an arm',he='in the water'),
m2('And when Sir Ector heard','Sir Ector’s Lament',Me,'Death',cs='Ah Launcelot, he said',ce='in the rest',hs='And thou were the truest lover',he='struck with sword'),
cg('I.--All Gaul is divided','All Gaul Is Divided',Re,'War',cs='All Gaul is divided',ce='customs and laws',hs='All Gaul is divided',he='three parts'),
sn_('Having been born a freeman','Opening',Re,'War',hs='Having been born a freeman',he='sold into Slavery'),
sn_('There may be humane masters','Another Story in Their Mouths',Fu,'War',ce='story in their mouths',hs='let them toil with him',he='story in their mouths'),
w1('The Durian grows on a large','The Durian',DH,'Earth',cs='This pulp is the eatable part',hs='In fact to eat Durians',he='to experience'),
w2('Thus one of my objects in coming','A Wanton Waste of Beauty',Me,'Earth',cs='I thought of the long ages of the past',ce='waste of beauty',hs='with no intelligent eye',he='waste of beauty'),
au('At no time then hadst Thou not made','What Then Is Time?',Su,'God',cs='For what is time',ce='I know not',hs='What then is time',he='I know not'),
nw('Hence it is that it is almost a definition of a gentleman','A Gentleman',Re,'Art',ce='at their ease and at home',hs='it is almost a definition',he='inflicts pain'),
nw('I am asked what is the end of University Education','Its Own End',Re,'Art',hs='Knowledge is capable',he='its own end'),
mp('I waited more than two hours without','The Winds Roared, and the Rains Fell',Me,'Love',cs='It was sung by one of the young women',ce='grind his corn',hs='The winds roared',he='under our tree'),
tr('Books are all very well in their way','Do What You Can',Re,'Love',cs='There is a bit of homely philosophy',hs='Do what you can',he='where you are'),
jl('Every once in a while, in newspapers','Why I Became a Tramp',DH,'Earth',hs='I became a tramp--well',he='let me rest'),
dp('The gods had given me almost everything','The Gods Had Given Me Almost Everything',Me,'Death',hs='I was no longer the captain',he='did not know it'),
so('With the abolition of private property','To Live Is the Rarest Thing',DH,'Art',hs='To live is the rarest',he='that is all'),
pe('We were now at the end of the last long march','The Pole at Last',Su,'Earth',cs='The first thing I did after awaking',hs='The Pole at last',he='twenty years'),
mh('The Commander gave the word','The Stars and Stripes',Su,'Earth',hs='wherever the world',he='colored man'),
ap('Accordingly, the poet should prefer','Probable Impossibilities',DH,'Art',ce='improbable possibilities'),
ap('It is, moreover, evident from what has been said','Poetry and History',Su,'Art',cs='The true difference is',ce='history the particular',hs='Poetry, therefore',he='than history'),
hg('This association of poverty with progress','The Great Enigma',Fu,'War',hs='This association of poverty',he='of our times'),
st('18. All warfare is based on deception','All Warfare Is Based on Deception',DH,'War',np=7,cs='All warfare',hs='All warfare',he='deception',ex2=' The verse numbers that follow the first are kept as the edition prints them.'),
st('2. Hence to fight and conquer','Supreme Excellence',Re,'War',cs='to fight and conquer',hs='supreme excellence consists',he='without fighting'),
je('The God that holds you over the pit of hell','A Spider over the Fire',Dr,'God',ce='held you up',hs='The God that holds you',he='dreadfully provoked'),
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
bf=by('Richard Barnefield','England',1627,45); hy=by('Thomas Heywood','England',1650,45,med='Song'); ly=by('John Lyly','England',1606,48,med='Song')
wb=ob(P_('John Webster','England',EU,55),1630,'By 1630',"The anthology gives no date for the poem and gives the poet's death as '1630?', so the card says by 1630.")
sd=by('Sir Charles Sedley','England',1701,45); hgg=by('James Hogg','Scotland',1835,48); hc=by('Hartley Coleridge','England (Lake District)',1849,45,med='Song'); tmo=by('Thomas Moore','Ireland',1852,55,med='Song')
bn=by('George Gordon, Lord Byron','England',1824,66); ca=by('Thomas Campbell','Scotland',1844,50); co=by('Abraham Cowley','England',1667,48)
E1+=[
bf('As it fell upon a day','None alive will pity me.','Philomel',Me,'Earth',hl=4),
hy('Pack, clouds, away','Sing, birds, in every furrow!','Matin Song',Ye,'Love',pel=1,hl=4),
ly('Cupid and my Campaspe','What shall, alas! become of me?','Cards and Kisses',DH,'Love',hl=2),
wb('All the flowers of the spring','And weave but nets to catch the wind.','Vanitas Vanitatum',Me,'Death',hlast=4),
sd('Not, Celia, that I juster am','’Tis easy to be true!','To Celia',DH,'Love',hlast=4),
hgg('Where the pools are bright and deep','That’s the way for Billy and me.','A Boy’s Song',Ye,'Earth',pel=1,hl=4),
hc('She is not fair to outward view','Than smiles of other maidens are.','Song — She is not fair to outward view',Ye,'Love',hl=2),
tmo('Oft, in the stilly night','Of other days around me.','The Light of Other Days',Me,'Death',pel=1,hl=4),
bn('There be none of Beauty','Like the swell of Summer’s ocean.','For Music',Ye,'Love',hl=4),
ca('Of Nelson and the North','Elsinore!','The Battle of the Baltic',Su,'War',pel=1,hl=4),
co('Underneath this myrtle shade','All are Stoics in the grave.','The Epicure',DH,'Death',hlast=2),
]
