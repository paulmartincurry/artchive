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
# ---- round 77: prose
AF='Africa, Oceania & Indigenous Americas'
def Pm(name,reg,mac,fame,med,tr=None): return M(name,reg,mac,fame,'Prose',med,tr)
def ln(gid,vol,src,med,date,y): return pr(gid,'The Papers and Writings of Abraham Lincoln',f"The Papers and Writings of Abraham Lincoln, volume {vol} (the edition Project Gutenberg's catalogue credits to Arthur Brooks Lapsley), Project Gutenberg #{gid}: {src}",Pm('Abraham Lincoln','United States',AMR,70,med),date,y)
tw=pr(2600,'War and Peace',f"War and Peace (1869, {W('the book')}) in the translation of Louise and Aylmer Maude, whom the file names (Oxford University Press, 1922–1923, per the same article), Project Gutenberg #2600.",Pm('Leo Tolstoy','Russia',EU,70,'Novel','Louise and Aylmer Maude'),'1869; English 1922–1923',1869,'War and Peace — ')
ta=pr(1399,'Anna Karenina',f"Anna Karenina (1878, {W('the book')}) in Constance Garnett's translation, as the file credits it (London: Heinemann, 1901, per the same article), Project Gutenberg #1399.",Pm('Leo Tolstoy','Russia',EU,70,'Novel','Constance Garnett'),'1878; English 1901',1878,'Anna Karenina — ')
dbk=pr(28054,'The Brothers Karamazov',f"The Brothers Karamazov (1880, {W('the book')}) in Constance Garnett's translation (1912, per the same article), Project Gutenberg #28054.",Pm('Fyodor Dostoevsky','Russia',EU,70,'Novel','Constance Garnett'),'1880; English 1912',1880,'The Brothers Karamazov — ')
dcp=pr(2554,'Crime and Punishment',f"Crime and Punishment (1866, {W('the book')}) in Constance Garnett's translation, as the file credits it (1914, per the same article), Project Gutenberg #2554.",Pm('Fyodor Dostoevsky','Russia (St Petersburg)',EU,70,'Novel','Constance Garnett'),'1866; English 1914',1866,'Crime and Punishment — ')
def dw(gid,vol): return pr(gid,'The Life and Letters of Charles Darwin',f"The Life and Letters of Charles Darwin, edited by his son Francis Darwin (the file prints 1887), volume {vol}, Project Gutenberg #{gid}.",Pm('Charles Darwin','England (Down, Kent)',EU,68,'Letter'),'1887',1887)
d1=dw(2087,'I'); d2=dw(2088,'II')
cv=pr(4666,'Letters from an American Farmer',"Letters from an American Farmer (the file's introduction gives 1782 for the first printing), Letter III, 'What Is an American', Project Gutenberg #4666.",Pm('J. Hector St. John de Crèvecoeur','United States (New York) / France',AMR,52,'Essay'),'1782',1782,'Letters from an American Farmer — ')
ck=pr(6408,'Letters of Anton Chekhov to His Family and Friends',"Letters of Anton Chekhov to His Family and Friends, translated by Constance Garnett, as the file credits it, Project Gutenberg #6408.",Pm('Anton Chekhov','Russia',EU,68,'Letter','Constance Garnett'),'1888',1888)
kc=pr(4280,'The Critique of Pure Reason',f"The Critique of Pure Reason (first edition 1781, second 1787, as the file's prefaces are dated) in J. M. D. Meiklejohn's translation, as the file credits it (1855, {W('the book')}), Project Gutenberg #4280.",Pm('Immanuel Kant','Prussia (Königsberg)',EU,66,'Philosophy','J. M. D. Meiklejohn'),'1781–1787; English 1855',1781,'The Critique of Pure Reason — ')
eq=pr(15399,'The Interesting Narrative of the Life of Olaudah Equiano',"The Interesting Narrative of the Life of Olaudah Equiano, or Gustavus Vassa, the African, Written by Himself (the file prints 1789), chapter II, Project Gutenberg #15399.",Pm('Olaudah Equiano','Nigeria (Igbo) / England',AF,62,'Memoir'),'1789',1789,'The Interesting Narrative — ')
mp=pr(17851,'The History of Mary Prince',"The History of Mary Prince, a West Indian Slave, Related by Herself (the file prints London, 1831); she says in the text that a friend, Miss S——, wrote it down for her. Project Gutenberg #17851.",Pm('Mary Prince','Bermuda / England (London)',AMR,56,'Slave narrative'),'1831',1831,'The History of Mary Prince — ')
def tj(gid,vol): return pr(gid,'Memoir, Correspondence, and Miscellanies, from the Papers of Thomas Jefferson',f"Memoir, Correspondence, and Miscellanies, from the Papers of Thomas Jefferson, edited by Thomas Jefferson Randolph (the file says it follows the 1829 set), volume {vol}, Project Gutenberg #{gid}.",Pm('Thomas Jefferson','United States (Virginia)',AMR,66,'Letter'),'1787',1787)
j2=tj(16782,'II'); j4=tj(16784,'IV')
mz=pr(5307,'The Letters of Wolfgang Amadeus Mozart',"The Letters of Wolfgang Amadeus Mozart (1769–1791), translated from the collection of Ludwig Nohl by Lady Wallace, as the file credits it (the file prints 1866), letter 73, to his father, Mannheim, Nov. 8, 1777, Project Gutenberg #5307.",Pm('Wolfgang Amadeus Mozart','Austria (Salzburg) / Germany (Mannheim)',EU,62,'Letter','Lady Wallace'),'1777; English 1866',1777)
gw=pr(2527,'The Sorrows of Young Werther',f"The Sorrows of Young Werther (1774, {W('The Sorrows of Young Werther')}) in R. D. Boylan's translation, as the file credits it, the first letter (May 4), Project Gutenberg #2527.",Pm('Johann Wolfgang von Goethe','Germany',EU,66,'Novel','R. D. Boylan'),'1774',1774,'The Sorrows of Young Werther — ')
E1+=[
ln(2657,'five',"a fragment the edition heads 'On Slavery in a Democracy' and dates 'August??, 1858', question marks and all.",'Fragment','c. August 1858',1858)('As I would not be a slave','On Slavery in a Democracy',Re,'War',hs='As I would not be a slave',he='would not be a master.'),
ln(2658,'six',"the letter to Horace Greeley, headed Executive Mansion, Washington, August 22, 1862.",'Letter','August 22, 1862',1862)('My paramount object in this struggle','To Horace Greeley',Re,'War',cs='My paramount object',ce='I would also do that.',hs='My paramount object',he='destroy slavery.'),
ln(2658,'six',"the Annual Message to Congress, December 1, 1862, near its close.",'Speech','December 1, 1862',1862)('The dogmas of the quiet past','Annual Message to Congress, 1862 — The dogmas of the quiet past',Re,'War',cs='The dogmas of the quiet past',hs='The dogmas of the quiet past',he='stormy present.'),
ln(2658,'six',"the Annual Message to Congress, December 1, 1862, its closing paragraph.",'Speech','December 1, 1862',1862)('Fellow-citizens, we can not escape history','Annual Message to Congress, 1862 — We can not escape history',Su,'War',hs='We shall nobly save',he='best hope of earth.'),
ln(2659,'seven',"the address at the Sanitary Fair in Baltimore, April 18, 1864, which the edition heads 'Lecture on Liberty'.",'Speech','April 18, 1864',1864)('The world has never had a good definition','Address at Sanitary Fair in Baltimore',Re,'War',hs='The world has never had',he='in want of one.'),
ln(2659,'seven',"the letter to A. G. Hodges, headed Executive Mansion, Washington, April 4, 1864, its last paragraph.",'Letter','April 4, 1864',1864)('I claim not to have controlled events','To A. G. Hodges',Me,'God',hs='I claim not to have controlled events',he='events have controlled me.'),
ln(2654,'two',"the fragments the edition heads 'Notes for Law Lecture' and dates July 1, 1850; the opening capitals are the file's.",'Lecture notes','July 1, 1850',1850)('Persuade your neighbors to compromise','Notes for a Law Lecture — Discourage litigation',Re,'Art',hs='Persuade your neighbors',he='waste of time.'),
tw('Love hinders death','Love hinders death',Su,'Death',ce='eternal source.',hs='Love hinders death',he='only because I love.'),
tw('There are two sides to the life of every man','A king is history’s slave',Re,'War',np=5,hook='A king is history’s slave.'),
tw('Well, Prince, so Genoa and Lucca','Well, Prince',DH,'War',hs='Well, Prince',he='Buonapartes.',ex2=' The novel’s opening words.'),
tw('patience and time are wanted','Patience and time',Re,'War',cs='It is not difficult to capture a fortress',ce='patience and time are wanted.',hs='It is not difficult',he='are wanted.',ex2=' Two sentences cut from inside a longer speech of Kutúzov’s, so the card carries no quotation marks.'),
ta('Respect was invented','Respect was invented',Fu,'Love',hs='Respect was invented',he='love should be.'),
ta('so many kinds of love','So many kinds of love',Ye,'Love',hs='I think ... of so many men',he='kinds of love.'),
dbk('love in action is a harsh','Love in action',Dr,'God',cs='I am sorry I can say nothing more consoling',ce='mysteriously guiding you.',hs='I am sorry I can say',he='love in dreams.',ex2=' Cut from inside a longer speech of the elder Zossima’s, so the card carries no quotation marks.'),
dbk('Above all, don’t lie to yourself','Above all, don’t lie to yourself',Re,'God',cs='Above all, don’t lie',ce='to other men and to himself.',hs='Above all',he='for himself and for others.',ex2=' Cut from inside a longer speech, so the card carries no quotation marks.'),
dbk('responsible to all men for all','Responsible for all',Su,'God',cs='For know, dear ones',ce='what all men ought to be.',hs='For know, dear ones',he='every individual man.',ex2=' Cut from inside a longer speech, so the card carries no quotation marks.'),
dcp('go wrong in one’s own way','Talk your own nonsense',DH,'Art',cs='Talk nonsense, but talk your own',ce='no better than a bird.',hs='To go wrong',he='someone else’s.',ex2=' Cut from inside a longer speech of Razumihin’s, so the card carries no quotation marks.'),
dcp('uttering a new word','A new step, a new word',Dr,'Death',hook='Taking a new step, uttering a new word is what they fear most.'),
d1('confessing a murder','To J. D. Hooker — it is like confessing a murder',Dr,'Earth',cs='At last gleams of light',ce='adapted to various ends.',hs='At last gleams',he='immutable.',date='January 11, 1844',y=1844,ex2=' The edition heads the letter Charles Darwin to J. D. Hooker and gives its date in brackets as January 11th, 1844.'),
d1('all my originality','To Charles Lyell — on receiving Wallace’s essay',Me,'Earth',cs='Your words have come true',ce='application of the theory.',hs='I never saw a more striking',he='short abstract!',date='June 18, 1858',y=1858,ex2=' The edition heads the letter Charles Darwin to C. Lyell, Down, 18th, and gives June 1858 in brackets.'),
d2('peacock’s tail','To Asa Gray — the peacock’s feather',DH,'Earth',cs='I remember well',ce='makes me sick!',hook="The sight of a feather in a peacock's tail, whenever I gaze at it, makes me sick!",date='April 3, 1860',y=1860,ex2=' The edition heads the letter Charles Darwin to Asa Gray, Down, April 3rd, with 1860 in brackets, and prints this passage alone between ellipses.'),
cv('What then is the American, this new man','What then is the American, this new man?',Su,'Earth',cs='What then is the American',ce='finish the great circle.',hs='What then is the American',he='this new man?'),
ck('My business is merely to be talented','To A. S. Suvorin — an impartial witness',Re,'Art',cs='It seems to me it is not for writers of fiction',ce='to speak their language.',hs='The artist must be not the judge',he='impartial witness.',date='May 30, 1888; English 1920',ex2=' The letter is headed To A. S. Suvorin, Sumy, Madame Lintvaryov’s estate, May 30, 1888.'),
ck('I have peasant blood','To A. S. Suvorin — peasant blood',Re,'Art',cs='I have peasant blood',ce='was tremendous....',hs='I have peasant blood',he='peasant virtues.',date='March 27, 1894; English 1920',y=1894,ex2=' The letter is headed To A. S. Suvorin, Yalta, March 27, 1894.'),
kc('Human reason, in one sphere of its cognition','Human reason',Me,'God',hs='Human reason',he='faculty of the mind.',ex2=' The opening sentence of the preface to the first edition.'),
kc('The light dove cleaving','The light dove',Su,'God',cs='The light dove',ce='void space of pure intellect.',hs='The light dove',he='airless space.'),
kc('Thoughts without content are void','Thoughts without content',Re,'Art',cs='Without the sensuous faculty',ce='can knowledge arise.',hs='Thoughts without content',he='blind.'),
eq('I now wished for the last friend','The last friend, death',Dr,'Death',cs='I now wished for the last friend',ce='flogged me severely.',hs='I now wished',he='to relieve me'),
eq('O, ye nominal Christians','O, ye nominal Christians!',Fu,'God',cs='O, ye nominal Christians',hs='O, ye nominal Christians',he='do unto you?'),
mp('Oh the horrors of slavery','Oh the horrors of slavery!',Fu,'War',hs='I have been a slave',he='set us free.'),
mp('I know what slaves feel','I know what slaves feel',Re,'War',cs='I have been a slave myself',ce='ignorant or a lying person.',hs='I have been a slave myself',he='they have told me.'),
j4('The earth belongs to the living, not to the dead','To John W. Eppes — The earth belongs to the living',Re,'Earth',cs='The earth belongs to the living',ce='to another for ever.',hs='The earth belongs',he='nature’s law.',date='June 24, 1813',y=1813,ex2=' The letter is headed Monticello, June 24, 1813.'),
j2('a little rebellion now and then','To James Madison — A little rebellion now and then',Re,'War',cs='I hold it, that a little rebellion',ce='health of government.',hs='I hold it',he='in the physical.',date='January 30, 1787',y=1787,ex2=' The letter is headed Paris, January 30, 1787.'),
j2('newspapers without a government','To Edward Carrington — Newspapers without a government',Re,'Art',cs='The basis of our governments',ce='laws ever did any where.',hs='The basis of our governments',he='prefer the latter.',date='January 16, 1787',y=1787,ex2=' The letter is headed Paris, January 16, 1787.'),
j4('I cannot live without books','To John Adams — I cannot live without books',Ye,'Art',cs='I cannot live without books',ce='only future object.',hs='I cannot live without books',he='without books.',date='June 10, 1815',y=1815,ex2=' The letter is headed Monticello, June 10, 1815.'),
j4('fire-bell in the night','To John Holmes — A fire-bell in the night',Dr,'War',cs='But this momentous question',ce='deeper and deeper.',hs='But this momentous question',he='knell of the Union.',date='April 22, 1820',y=1820,ex2=' The letter is headed Monticello, April 22, 1820, and is about the Missouri question.'),
j4('Tacitus and Thucydides','To John Adams — Tacitus and Thucydides',Me,'Art',cs='I have given up newspapers',ce='myself alone.',hs='I have given up newspapers',he='much the happier.',date='January 21, 1812',y=1812,ex2=' The letter is headed Monticello, January 21, 1812.'),
j4('natural aristocracy among men','To John Adams — A natural aristocracy',Re,'Art',cs='For I agree with you',ce='prevent its ascendancy.',hs='For I agree with you',he='virtue and talents.',date='October 28, 1813',y=1813,ex2=' The edition heads it Letter CXV, to John Adams, October 28, 1813.'),
gw('more mischief in the world','Misunderstandings and neglect',Me,'Love',cs='And I have again observed',ce='less frequent occurrence.',hs='And I have again observed',he='malice and wickedness.'),
]
nd2=pr(2610,'Notre-Dame de Paris',"Notre-Dame de Paris (the file prints the author's note dated 1831) in Isabel F. Hapgood's translation, as the file credits it, from the chapter just before the one headed 'This Will Kill That', Project Gutenberg #2610.",Pm('Victor Hugo','France (Paris)',EU,66,'Novel','Isabel F. Hapgood'),'1831',1831,'Notre-Dame de Paris — ')
E1+=[
nd2('small things come at the end of great things','The book will kill the edifice',Dr,'Art',hs='Alas! alas! small things',he='kill the edifice.'),
dcp('On an exceptionally hot evening','On an exceptionally hot evening',Dr,'Death',hs='On an exceptionally hot evening',he='K. bridge.',ex2=' The novel’s opening sentence.'),
tw('pure and complete sorrow is as impossible','Pure and complete sorrow',Me,'Death',ce='it was necessary to live.',hs='But pure and complete sorrow',he='complete joy.'),
ln(2658,'six',"the letter to James C. Conkling, headed Executive Mansion, Washington, August 26, 1863, which the edition heads 'To Critics of Emancipation'.",'Letter','August 26, 1863',1863)('The Father of Waters again goes unvexed','To James C. Conkling — The Father of Waters',Su,'War',ce='in black and white.',hs='The signs look better.',he='unvexed to the sea.'),
]
ANP='The Book of American Negro Poetry'
def np_(name,reg,fame,med='Poem'): return mk(11986,ANP,"The Book of American Negro Poetry, chosen and edited by James Weldon Johnson (Harcourt, Brace and Company; the file prints 1922), so the card says by 1922.",P_(name,reg,AMR,fame,med),1922,date='By 1922')
# ---- verse: the Oxford Book of English Verse
OBK='The Oxford Book of English Verse, 1250–1900'
OBX="From The Oxford Book of English Verse, 1250–1900, chosen and edited by Arthur Quiller-Couch (Oxford: Clarendon Press; first edition 1900; the file transcribes the impression of 1931), in the anthology's modernised text and under the title it gives the poem. "
def ob(meta,y,date,why,whole=" The whole poem as the anthology prints it, line breaks kept (indents not kept)."):
    def f(a,pe,t,mood,shelf,**k):
        return G(66619,f'{OBK}, Project Gutenberg #66619',a=a,pe=pe,poem=1,title=t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date=k.pop('date',date),y=k.pop('y',y),ex=OBX+k.pop('why',why)+k.pop('whole',whole)+k.pop('ex2',''),**{'pel':1,**k},**meta)
    return f
def by(name,reg,death,fame,macro=EU,med='Poem'):
    return ob(P_(name,reg,macro,fame,med),death,f'By {death}',f"The anthology gives no date for the poem, so the card says by {death}, the year of the poet's death as the anthology gives it.")
def b19(name,reg,fame): return ob(P_(name,reg,EU,fame),1900,'By 1900',"The anthology gives no date for the poem, so the card says by 1900, the year the anthology was first printed.")

def q(name,reg,death,fame,macro=EU,med='Poem'):
    return ob(P_(name,reg,macro,fame,med),death,f'By {death}',f"The anthology gives no date for the poem and gives the poet's death as '{death}?', so the card says by {death}.")
G1=" The anthology prints it as number {} of the group it heads ‘{}’; the card's title gives the group and the first line."
def g(n,grp): return dict(ex2=G1.format(n,grp))
wm=by('William Morris','England',1896,58); bh2=b19('Bret Harte','United States (California)',50); bl=b19('Wilfrid Scawen Blunt','England (Sussex)',45,)
jo=by("John Boyle O'Reilly",'Ireland / United States (Boston)',1890,42); tr=b19('T. W. Rolleston','Ireland',42); hb=b19('Henry Charles Beeching','England',40)
mb=by('Mark Alexander Boyd','Scotland',1601,40,med='Sonnet'); wst=by('William Stevenson','England',1575,42,med='Drinking song'); tl=by('Thomas Lodge','England',1625,45)
rs=by('Robert Southwell','England',1595,48); md=by('Michael Drayton','England',1631,50); wd=by('William Drummond of Hawthornden','Scotland',1649,45); wbt=by('William Browne of Tavistock','England (Devon)',1643,40,med='Song')
jc2=by('Jeremiah Joseph Callanan','Ireland (Cork)',1839,40); kt=b19('Katharine Tynan Hinkson','Ireland',45); gc=by('George Crabbe','England (Suffolk)',1832,48); tp=by('Thomas Love Peacock','England',1866,45); cpm=by('Coventry Patmore','England',1896,48)
shs=by('William Shakespeare','England',1616,70,med='Sonnet'); rh=by('Robert Herrick','England (Devon)',1674,58,med='Epitaph'); jm=by('John Milton','England',1674,68,med='Sonnet'); ld=by('Walter Savage Landor','England / Italy',1864,50)
ps=by('Percy Bysshe Shelley','England / Italy',1822,68); rb=by('Robert Burns','Scotland',1796,66,med='Song'); ww=by('William Wordsworth','England (Lake District)',1850,68,med='Sonnet')
mck=np_('Claude McKay','Jamaica / United States (Harlem)',58); pld=np_('Paul Laurence Dunbar','United States (Ohio)',62); jwj=np_('James Weldon Johnson','United States',60); br=np_('William Stanley Braithwaite','United States (Boston)',45)
IR=' The anthology heads it ‘{}’.'
E1+=[
wm('I know a little garden-close','Anigh the murmuring of the sea.','The Nymph’s Song to Hylas',Ye,'Love',hl=5),
bh2('O joy of creation','Lieth there so cold?','What the Bullet Sang',Dr,'War',hl=4),
bl('Seven weeks of sea','To see her red coats marching from the hill!','Gibraltar',Su,'War',hl=4),
jo('The red rose whispers of passion','Has a kiss of desire on the lips.','A White Rose',Ye,'Love',hl=4),
tr('In a quiet water’d land','Many a swan-white breast.','The Dead at Clonmacnois',Me,'Death',hl=4,ex2=IR.format('From the Irish of Angus O’Gillan')),
hb('With lifted feet, hands still','Shall find wings waiting there.','Going down Hill on a Bicycle',Su,'Earth',hl=4,ex2=IR.format('A Boy’s Song')),
mb('Fra bank to bank','Led by a blind and teachit by a bairn.','Sonet — Fra bank to bank, fra wood to wood I rin',Ye,'Love',hl=4,ex2=' In Scots, as printed.'),
wst('I cannot eat but little meat','Whether it be new or old.','Jolly Good Ale and Old',DH,'Earth',hl=4,pen=0),
tl('Like to the clear in highest sphere','Heigh ho, my heart! would God that she were mine!','Rosaline',Ye,'Love',hl=5),
rs('The loppèd tree in time may grow again','Who least, hath some; who most, hath never all.','Times go by Turns',Re,'God',hl=2),
md('I pray thee, leave, love me no more','I cannot live without thee!','To His Coy Love',Ye,'Love',hl=4),
wd('Phœbus, arise!','And everything, save Her, who all should grace.','Invocation',Su,'Love',hl=3),
wbt('Steer, hither steer your wingèd pines','Where no joy dies till Love hath gotten more.','The Sirens’ Song',Ye,'Love',hl=4,pen=0),
jc2('O many a day have I made good ale in the glen','The birds go to sleep by the sweet wild twist of her song.','The Outlaw of Loch Lene',Ye,'Love',hl=4,ex2=IR.format('From the Irish')),
kt('All in the April morning','And thought on the Lamb of God.','Sheep and Lambs',Me,'God',hl=4),
gc('My Damon was the first to wake','But that we meet, and that we love.','Meeting',Ye,'Love',hlast=4),
tp('I play’d with you ’mid cowslips blowing','Will be an hundred years ago.','Love and Age',Me,'Love',hl=2),
cpm('Why, having won her, do I woo?','She’s not and never can be mine.','The Married Lover',Ye,'Love',hl=4),
shs('When in the chronicle of wasted time','Have eyes to wonder, but lack tongues to praise.','Sonnets, xvi — When in the chronicle of wasted time',Su,'Love',hlast=2,**g('xvi','Sonnets')),
shs('Being your slave, what should I do','Though you do any thing, he thinks no ill.','Sonnets, vii — Being your slave, what should I do but tend',Ye,'Love',hl=2,**g('vii','Sonnets')),
shs('How like a Winter hath my absence been','That leaves look pale, dreading the Winter’s near.','Sonnets, xii — How like a Winter hath my absence been',Me,'Love',hl=2,**g('xii','Sonnets')),
rh('Here a pretty baby lies','Th’ easy earth that covers her.','Another — Here a pretty baby lies',Me,'Death',hl=4,ex2=' The anthology heads it ‘Another’; it follows the ‘Epitaph upon a Child that died’.'),
jm('Cyriack, whose Grandsire','And when God sends a cheerful hour, refrains.','To Cyriack Skinner',Re,'God',hlast=6,ex2=' In Milton’s own spelling, as the anthology prints him.'),
ld('Tell me not what too well I know','With nectar, and runs on.','On Catullus',DH,'Art',hlast=4),
ld('From you, Ianthe, little troubles pass','Cut down, and up again as blithe as ever.','Ianthe',Ye,'Love',hl=4),
ld('Mild is the parting year, and sweet','The tear that would have soothed it all.','Autumn',Me,'Death',hlast=4),
ps('Away! the moor is dark beneath the moon','From the music of two voices, and the light of one sweet smile.','Remorse',Me,'Love',hl=2),
rb('O saw ye bonnie Lesley','There’s nane again sae bonnie!','Bonnie Lesley',Ye,'Love',hl=4),
rb('O were my Love yon lilac fair','Till fley’d awa’ by Phœbus’ light.','O were my Love yon Lilac fair',Ye,'Love',hl=4),
ww('O friend! I know not which way I must look','And pure religion breathing household laws.','England, 1802, i — O friend! I know not which way I must look',Fu,'War',hook='Plain living and high thinking are no more:',**g('i','England, 1802')),
br('Del Cascar, Del Cascar,','Hot the tears Del Cascar wept.','Del Cascar',DH,'Art',hl=4),
pld('Out in the sky the great dark clouds are massing','Which out of sight and sound is passing, passing?','Ships That Pass in the Night',Ye,'Death',hl=5),
mck('I must not gaze at them although','You’re fair and I am dark.','The Barrier',Ye,'Love',hlast=4),
mck('So much have I forgotten in ten years','Beneath the poinsettia’s red in warm December.','Flame-Heart',Ye,'Earth',hl=2),
jwj('O brothers mine, take care! Take care!','And in her smile there is a blight.','The White Witch',Dr,'Love',hl=6,pen=0),
]
lh=np_('Leslie Pinckney Hill','United States (Virginia / Pennsylvania)',40); lw=np_('Lucian B. Watkins','United States (Virginia)',38)
E1+=[
lh('So many cares to vex the day,','And I was lord of life and death.','Summer Magic',Ye,'Earth',hl=4),
lw('From this low-lying valley; Oh, how sweet','Seems yon low lily-vale of peace and rest!','Two Points of View',Ye,'Earth',hl=3),
]
