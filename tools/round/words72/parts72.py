def W(n): return f"per Wikipedia's article on {n}"
def pr(gid,book,ex,meta,date,y,pre=''):
    def f(a,t,mood,shelf,**k):
        return G(gid,f'{book}, Project Gutenberg #{gid}',a=a,title=(pre+t) if pre else t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date=k.pop('date',date),y=k.pop('y',y),ex=ex+k.pop('ex2',''),**{**meta,**k})
    return f
HK=M('Helen Keller','United States (Alabama)','Americas',60,'Prose','Memoir')
CG=M('Apsley Cherry-Garrard','Antarctica','Europe',52,'Prose','Memoir')
JS=M('Joshua Slocum','At sea','Americas',50,'Prose','Travel writing')
MM=M('Maurice Maeterlinck','Belgium','Europe',48,'Prose','Natural history','Alfred Sutro')
HAD=M('Henry Adams','United States','Americas',52,'Prose','Memoir')
CBL=M('Clive Bell','England (London)','Europe',48,'Prose','Art criticism')
FBU=M('Ferruccio Busoni','Germany (Berlin)','Europe',45,'Prose','Essay','Theodore Baker')
SL=M('Stephen Leacock','Canada','Americas',50,'Prose','Humour')
MB=M('Max Beerbohm','England','Europe',48,'Prose','Essay')
THO=M('Thomas Hobbes','England','Europe',58,'Prose','Treatise')
JHF=M('Jean-Henri Fabre','France (Provence)','Europe',50,'Prose','Natural history','Alexander Teixeira de Mattos')
GV=M('Giorgio Vasari','Italy (Florence)','Europe',52,'Prose','Biography','Gaston du C. de Vere')
ASM=M('Adam Smith','Scotland','Europe',58,'Prose','Treatise')
JSM=M('John Stuart Mill','England','Europe',56,'Prose','Essay')
WI=M('Washington Irving','United States (New York)','Americas',55,'Prose','Tale')
EWH=M('Edward Whymper','Switzerland (the Alps)','Europe',45,'Prose','Travel writing')
IW=M('Izaak Walton','England','Europe',52,'Prose','Dialogue')
OWH=M('Oliver Wendell Holmes Sr.','United States (Boston)','Americas',52,'Prose','Essay')
EG=M('Edward Gibbon','England / Switzerland','Europe',55,'Prose','Memoir')
MF=M('Michael Faraday','England (London)','Europe',52,'Prose','Lecture')
TV=M('Thorstein Veblen','United States','Americas',50,'Prose','Treatise')
hk=pr(2397,'The Story of My Life',f"The Story of My Life (1903; {W('the book')}, and the file's preface is dated February 1, 1903), Project Gutenberg #2397.",HK,'1903',1903,'The Story of My Life — ')
cg=pr(14363,'The Worst Journey in the World',f"The Worst Journey in the World (London: Constable, 1922; {W('the book')}; the author's preface in the file is dated 1921), Project Gutenberg #14363.",CG,'1922',1922,'The Worst Journey in the World — ')
js=pr(6317,'Sailing Alone Around the World',f"Sailing Alone Around the World (New York: The Century Company, 1900; {W('the book')}), Project Gutenberg #6317. Italics marks dropped.",JS,'1900',1900,'Sailing Alone Around the World — ')
mm=pr(4511,'The Life of the Bee',f"The Life of the Bee (La Vie des abeilles, 1901; {W('Maeterlinck')}) in Alfred Sutro's translation, as the file's title page credits it, Project Gutenberg #4511.",MM,'1901',1901,'The Life of the Bee — ')
ha=pr(2044,'The Education of Henry Adams',f"The Education of Henry Adams (privately printed 1907, published 1918; {W('the book')}), Project Gutenberg #2044.",HAD,'1907; published 1918',1907,'The Education of Henry Adams — ')
cb=pr(16917,'Art',f"Art (London: Chatto & Windus, 1914; {W('Bell')}; the file's preface is dated November 1913), Project Gutenberg #16917.",CBL,'1914',1914,'Art — ')
fb=pr(31799,'Sketch of a New Esthetic of Music',f"Sketch of a New Esthetic of Music (Entwurf einer neuen Ästhetik der Tonkunst, 1907; {W('Busoni')}) in Theodore Baker's translation (New York: G. Schirmer; the file prints Copyright, 1911), Project Gutenberg #31799. Footnote letters and italics marks dropped.",FBU,'1907; English 1911',1907,'Sketch of a New Esthetic of Music — ')
ll=pr(6340,'Literary Lapses',f"Literary Lapses (1910; {W('Leacock')}), Project Gutenberg #6340.",SL,'1910',1910)
nn=pr(4682,'Nonsense Novels',f"Nonsense Novels (1911; {W('Leacock')}), Project Gutenberg #4682.",SL,'1911',1911)
mb=pr(1956,'And Even Now',"And Even Now (London: Heinemann, 1920; the file's note is dated Rapallo, 1920, and prints 1918 against this essay), Project Gutenberg #1956.",MB,'1918',1918)
th=pr(3207,'Leviathan',"Leviathan (London, 1651; the file prints 1651), Project Gutenberg #3207, in the original spelling.",THO,'1651',1651,'Leviathan — ')
jf=pr(3422,'The Life of the Fly',f"The Life of the Fly, essays from Fabre's Souvenirs entomologiques translated by Alexander Teixeira de Mattos (the file's translator's note is dated 1913), Project Gutenberg #3422.",JHF,'English 1913',1913,'The Life of the Fly — ')
jsp=pr(1887,'The Life of the Spider',f"The Life of the Spider, essays from Fabre's Souvenirs entomologiques translated by Alexander Teixeira de Mattos, whose translations were carried out from 1912 to 1922 ({W('Fabre')}; the file prints no date), Project Gutenberg #1887.",JHF,'English c. 1912',1912,'The Life of the Spider — ')
gv=pr(28420,'Lives of the Most Eminent Painters, Sculptors and Architects, vol. IV',f"Lives of the Most Eminent Painters, Sculptors and Architects (second edition 1568; {W('the Lives')}) in Gaston du C. de Vere's translation, volume IV (London: Macmillan and the Medici Society, 1912–14; the file prints 1913 for this volume), Project Gutenberg #28420.",GV,'1568; English 1913',1568,'Life of Leonardo da Vinci — ')
asm=pr(3300,'An Inquiry into the Nature and Causes of the Wealth of Nations',f"The Wealth of Nations (1776; {W('the book')}), Project Gutenberg #3300.",ASM,'1776',1776,'The Wealth of Nations — ')
ml=pr(34901,'On Liberty',f"On Liberty (1859; {W('the book')}), Project Gutenberg #34901.",JSM,'1859',1859,'On Liberty — ')
wi=pr(2048,'The Sketch-Book of Geoffrey Crayon',f"The Sketch Book of Geoffrey Crayon, Gent. (1819–20; {W('the book')}), Project Gutenberg #2048.",WI,'1819–20',1819)
ew=pr(41234,'Scrambles Amongst the Alps in the Years 1860–69',"Scrambles Amongst the Alps in the Years 1860–69 (the file prints 1871), Project Gutenberg #41234.",EWH,'1871',1871,'Scrambles Amongst the Alps — ')
iw=pr(683,'The Compleat Angler',f"The Compleat Angler (first published 1653; {W('the book')}; the Gutenberg text is a later, enlarged state of the book and prints no date), Project Gutenberg #683.",IW,'1653',1653,'The Compleat Angler — ')
oh=pr(751,'The Autocrat of the Breakfast-Table',f"The Autocrat of the Breakfast-Table (1858; {W('the book')}; the file is transcribed from the 1873 Osgood edition and prints the 1858 copyright), Project Gutenberg #751.",OWH,'1858',1858,'The Autocrat of the Breakfast-Table — ')
eg=pr(6031,'Memoirs of My Life and Writings',f"Memoirs of My Life and Writings (1796, posthumous; {W('the book')}), Project Gutenberg #6031.",EG,'1796',1796,'Memoirs of My Life — ')
mf=pr(14474,'The Chemical History of a Candle',f"The Chemical History of a Candle, Faraday's Christmas lectures at the Royal Institution, first printed as a book in 1861 ({W('the lectures')}), Project Gutenberg #14474.",MF,'1861',1861,'The Chemical History of a Candle — ')
tv=pr(833,'The Theory of the Leisure Class',f"The Theory of the Leisure Class (1899; {W('the book')}), Project Gutenberg #833.",TV,'1899',1899,'The Theory of the Leisure Class — ')
Me,Su,Ye,Re,Dr,DH,Fu='Melancholy','Sublime','Yearning','Resolve','Dread','Dark Humor','Fury'
E1=[
hk('We walked down the path to the well-house','W-a-t-e-r',Su,'Art',hs='That living word',he='set it free'),
hk('In a word, literature is my Utopia','Literature Is My Utopia',Ye,'Art',hs='In a word, literature',he='I am not disfranchised'),
hk('Thus I came up out of Egypt','Knowledge Is Love and Light and Vision',Su,'God',hs='Knowledge is love',he='and vision'),
hk('Have you ever been at sea in a dense fog','Light! Give Me Light!',Ye,'God',hs='Light! give me light',he='in that very hour'),
hk('Is it not true, then, that my life','Even Darkness and Silence',Re,'Earth',hs='Everything has its wonders',he='darkness and silence'),
cg('Polar exploration is at once the cleanest','The Cleanest and Most Isolated Way of Having a Bad Time',DH,'Earth',ce='the post comes but once a year',hs='Polar exploration is at once',he='which has been devised'),
cg('Exploration is the physical expression','So Long As All You Want Is a Penguin’s Egg',Re,'Earth',np=2,hs='If you march your Winter Journeys',he="penguin's egg"),
cg('The horror of the nineteen days','The Trouble Is to Go On',Dr,'Death',hs='it would be so easy to die',he='The trouble is to go on'),
cg('Such extremity of suffering cannot be measured','Death as a Friend',Dr,'Death',hs='Such extremity of suffering',he='death as a friend'),
cg('The temperature that night was','Dante Was Right',Dr,'Earth',hs='The temperature that night',he='circles of fire'),
js('I spent a season in my new craft','A Thrilling Pulse Beat High in Me',Re,'Earth',cs='I had resolved on a voyage around the world',ce='which I thoroughly understood',hs='A thrilling pulse',he='crisp air'),
js('To young men contemplating a voyage','I Would Say Go',Re,'Earth',hs='To young men contemplating',he='I would say go'),
js('The acute pain of solitude','The Acute Pain of Solitude',Su,'Earth',hs='The acute pain of solitude',he='never returned'),
js('During these days a feeling of awe','A Feeling of Awe',Su,'Earth',hs='During these days',he='startling power'),
js('If the Spray discovered no continents','The Sea Has Been Much Maligned',Re,'Earth',hs='The sea has been much maligned',he='much maligned'),
js('The loneliness of my state wore off','Eight Bells',Me,'Earth',ce='the more palpably of my condition',hs='At the meridian altitude',he='Eight bells'),
mm('What is this "spirit of the hive"','The Spirit of the Hive',Su,'Earth',hs='What is this',he='where does it reside'),
ha('Not that his ignorance troubled him','A Teacher Affects Eternity',Re,'Art',cs='A parent gives life',ce='where his influence stops',hs='A teacher affects eternity',he='his influence stops'),
ha('For a number of years Langley had published','Chaos Was the Law of Nature',Dr,'God',cs='The kinetic theory of gas',hs='In plain words',he='the dream of man'),
ha('Nothing in education is so astonishing','Inert Facts',DH,'Art',ce='in the form of inert facts'),
ha('Many a shock was Henry Adams to meet','A Friend in Power Is a Friend Lost',Me,'War',cs='but the shock opened a chasm',hs='a friend in power',he='a friend lost'),
ha('Politics, as a practice, whatever its professions','The Systematic Organization of Hatreds',Fu,'War',ce='a cultivated weed of the ancients',hs='Politics, as a practice',he='organization of hatreds'),
ha('A new friend is always a miracle','One Friend in a Lifetime Is Much',Ye,'Love',cs='One friend in a lifetime',ce='a rivalry of aim',hs='One friend in a lifetime',he='hardly possible'),
ha('Trained early, in the stress of civil war','Practical Politics',DH,'War',cs='Practical politics consists',ce='contradictory things',hs='Practical politics',he='ignoring facts'),
cb('The starting-point for all systems of aesthetics','A Peculiar Emotion',Re,'Art',ce='provoked by works of art',hs='The starting-point',he='peculiar emotion'),
cb('For either all works of visual art have some common quality','Significant Form',Su,'Art',cs='What quality is shared by all objects',ce='significant form',hs='Only one answer',he='significant form'),
cb('To appreciate a work of art we need bring','Nothing but a Sense of Form and Colour',Re,'Art',ce='three-dimensional space',hs='To appreciate',he='three-dimensional space'),
cb('This last sentence has a very confident ring','The Cold, White Peaks of Art',Su,'Art',cs='No one need be ashamed',hs='And let no one imagine',he='peaks of art'),
fb('Music was born free','Music Was Born Free',Su,'Art',hs='Music was born free',he='is its destiny'),
fb('Notation, the writing out of compositions','Notation',Re,'Art',hs='But notation is to improvisation',he='the living model'),
fb('The function of the creative artist','Making Laws',Re,'Art',hs='The function of the creative artist',he='laws ready made'),
fb('Music, compared with them, is a child','A Child That Has Learned to Walk',Ye,'Art',np=2,hs='It is a virgin art',he='life and suffering'),
ll('When I go into a bank I get rattled','My Financial Career (opening)',DH,'Art',np=2,hs='When I go into a bank',he='everything rattles me'),
ll('All boarding-houses are the same boarding-house','Boarding-House Geometry: Definitions and Axioms',DH,'Art',np=6,hs='The landlady of a boarding-house',he='equal to anything'),
ll('A pie may be produced any number of times','Boarding-House Geometry: Postulates and Propositions',DH,'Art',np=5,hs='Any two meals',he='two square meals'),
nn('Lord Ronald said nothing','Gertrude the Governess — In All Directions',DH,'Love',hs='Lord Ronald said nothing',he='in all directions'),
mb('It is a fact that not once in all my life','Going Out for a Walk',DH,'Earth',ce='wasn’t, a perambulator',hs='It is a fact',he='that is another matter'),
mb('I would go even so far as to say','Hosts and Guests',DH,'Love',cs='In every human being',hs='mankind is divisible',he='hosts and guests'),
th('Whatsoever therefore is consequent to a time of Warre','Solitary, Poore, Nasty, Brutish, and Short',Dr,'War',hs='And the life of man',he='and short'),
th('By this it appears how necessary it is','Words Are Wise Mens Counters',Re,'Art',cs='For words are wise mens counters',hs='For words are',he='mony of fooles'),
th('So that in the first place, I put for a generall inclination','Power After Power',Dr,'War',ce='ceaseth onely in Death',hs='a perpetuall and restlesse',he='onely in Death'),
th('Sudden glory, is the passion','Sudden Glory',DH,'Art',cs='Sudden glory, is the passion',hs='Sudden glory',he='called LAUGHTER'),
th('When a Body is once in motion','Decaying Sense',Me,'Art',cs='Imagination therefore is nothing',hs='Imagination therefore',he='Decaying Sense'),
jf('This is what I wished for','The Harmas: This Is What I Wished For',Ye,'Earth',hs='This is what I wished for',he='not so very large',drop=' [two digger or hunting wasps]',ex2=" The translator's bracketed gloss on the Ammophila and the Sphex left out."),
jf('And it is no easy matter to acquire a laboratory','The Harmas: Forty Years',Re,'Earth',hs='For forty years',he='plagues of life'),
jf('And then, my dear insects','The Harmas: You Pry into Death, I Pry into Life',Re,'Earth',cs='You rip up the animal',ce='I pry into life',hs='you pry into death',he='I pry into life'),
jsp('Now which of us would undertake, off-hand','Out of Disorder They Evolve Order',Su,'Earth',hs='Out of disorder',he='evolve order'),
gv('The greatest gifts are often seen','The Greatest Gifts',Su,'Art',hs='The greatest gifts',he='human creatures'),
gv('It is said that the Prior of that place','Men of Lofty Genius',DH,'Art',ce='already conceived in the brain',hs='men of lofty genius',he='work the least'),
asm('Whether this propensity be one of those original principles','The Butcher, the Brewer, or the Baker',Re,'War',cs='It is not from the benevolence',ce='but of their advantages',hs='It is not from the benevolence',he='their own interest'),
asm('But the annual revenue of every society','An Invisible Hand',Re,'War',cs='and he is in this, as in many other cases',ce='trade for the public good',hs='led by an invisible hand',he='no part of his intention'),
asm('People of the same trade seldom meet together','A Conspiracy Against the Public',DH,'War',hs='People of the same trade',he='to raise prices'),
asm('Consumption is the sole end and purpose','The Sole End and Purpose of All Production',Re,'War',hs='Consumption is the sole end',he='all production'),
asm('The difference of natural talents in different men','A Philosopher and a Common Street Porter',Re,'Art',ce='any remarkable difference',hs='The difference between the most dissimilar',he='custom, and education'),
asm('To found a great empire for the sole purpose','A Nation of Shopkeepers',DH,'War',ce='influenced by shopkeepers',hs='To found a great empire',he='nation of shopkeepers'),
ml('The time, it is to be hoped, is gone by','If All Mankind Minus One',Re,'War',cs='If all mankind minus one',ce='silencing mankind',hs='If all mankind',he='silencing mankind'),
ml('If the intellect and judgment of mankind','He Who Knows Only His Own Side',Re,'Art',cs='He who knows only his own side',ce='able to refute them',hs='He who knows',he='little of that'),
ml('The object of this Essay is to assert','The Individual Is Sovereign',Re,'War',cs='The only part of the conduct',hs='Over himself',he='is sovereign'),
ml('He who lets the world, or his own portion of it','Not a Machine, but a Tree',Su,'Earth',cs='Human nature is not a machine',hs='Human nature is not a machine',he='but a tree'),
ml('In sober truth, whatever homage may be professed','That So Few Now Dare to Be Eccentric',Re,'Art',cs='In this age the mere example',hs='That so few',he='danger of the time'),
ml('No society in which these liberties are not','The Only Freedom Which Deserves the Name',Re,'War',cs='The only freedom which deserves',hs='The only freedom',he='our own way'),
wi('Times grew worse and worse with Rip Van Winkle','Rip Van Winkle — A Sharp Tongue',DH,'Love',ce='keener with constant use',hs='a sharp tongue',he='constant use'),
wi('Rip Van Winkle, however, was one of those happy mortals','Rip Van Winkle — One of Those Happy Mortals',DH,'Earth',ce='work for a pound'),
wi('From the listless repose of the place','The Legend of Sleepy Hollow — A Drowsy, Dreamy Influence',Me,'Earth',hs='A drowsy, dreamy influence',he='the very atmosphere'),
wi('“Yes,” resumed I positively','The Mutability of Literature — He Writes from the Heart',Ye,'Art',cs='Others may write from the head',ce='always the same and always interesting',hs='Others may write',he='understand him'),
ew('Still, the last sad memory hovers round','Climb If You Will',Me,'Death',hs='Climb if you will',he='happiness of a lifetime'),
iw('And, let me tell you, this kind of fishing with a dead rod','God Never Did Make a More Calm, Quiet, Innocent Recreation',Su,'Earth',cs='Indeed, my good scholar',hs='Doubtless God could have made',he='God never did'),
iw('This dish of meat is too good','Too Good for Any but Anglers',DH,'Earth'),
iw('Venator. My friend Piscator, you have kept time','The Sun Is Just Rising',Su,'Earth',cs='My friend Piscator',hs='look! look!',he='all busy',ex2=" The speaker's name at the head of the speech left off."),
oh('Put not your trust in money','Put Not Your Trust in Money',DH,'War'),
oh('Sin has many tools','Sin Has Many Tools',Dr,'God'),
oh('I find the great thing in this world','We Must Sail, and Not Drift',Re,'Earth',ce='nor lie at anchor',hs='but we must sail',he='lie at anchor'),
oh('Have you ever read the little book called','A Man’s Mind Is Stretched',Su,'Art',cs='Every now and then a man’s mind',hs='Every now and then',he='former dimensions'),
oh('Insanity is often the logic','The Logic of an Accurate Mind Overtasked',Dr,'Art',ce='reverse their motion',hs='Insanity is often',he='overtasked'),
eg('I hesitate, from the apprehension of ridicule','I Sighed as a Lover, I Obeyed as a Son',Me,'Love',cs='At Crassy and Lausanne',ce='habits of a new life',hs='I sighed as a lover',he='obeyed as a son'),
eg('The use of foreign travel has been often debated','Amidst the Ruins of the Capitol',Su,'Art',cs='It was at Rome',ce='first started to my mind',hs='It was at Rome',he='ruins of the Capitol'),
eg('I have presumed to mark the moment of conception','The Hour of My Final Deliverance',Me,'Art',ce='short and precarious',hs='a sober melancholy',he='agreeable companion'),
mf('There is another little point which I must mention','Fit to Compare to a Candle',Re,'God',cs='Indeed, all I can say to you',hs='that you may, like it',he='those about you'),
mf('I purpose, in return for the honour','No More Open Door',Su,'Earth',cs='There is not a law under which',ce='phenomena of a candle',hs='There is no better',he='phenomena of a candle'),
tv('Conspicuous consumption of valuable goods','Conspicuous Consumption',DH,'War',ce='in evidence by this method',hs='Conspicuous consumption',he='gentleman of leisure'),
]
