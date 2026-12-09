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
# ---- round 78: prose
mi=pr(608,'Areopagitica',f"Areopagitica: A Speech for the Liberty of Unlicensed Printing, to the Parliament of England (1644, {W('Areopagitica')}), Project Gutenberg #608, a modernised-spelling text.",Pm('John Milton','England (London)',EU,68,'Pamphlet'),'1644',1644,'Areopagitica — ')
em=pr(158,'Emma',f"Emma (published 23 December 1815, with a title page dated 1816, {W('the novel')}), Project Gutenberg #158.",Pm('Jane Austen','England',EU,68,'Novel'),'1815',1815,'Emma — ')
vf=pr(599,'Vanity Fair',f"Vanity Fair (serialised 1847–1848, {W('the novel')}), Project Gutenberg #599.",Pm('William Makepeace Thackeray','England',EU,60,'Novel'),'1847–1848',1848,'Vanity Fair — ')
ma=pr(4239,'An Essay on the Principle of Population',"An Essay on the Principle of Population (London: J. Johnson, 1798, as the file prints the title page), chapter 1, Project Gutenberg #4239.",Pm('Thomas Malthus','England',EU,58,'Essay'),'1798',1798)
fr=pr(84,'Frankenstein; or, The Modern Prometheus',f"Frankenstein; or, The Modern Prometheus (first published 1818 and revised in 1831, {W('Frankenstein')}; the file does not say which text it follows), Project Gutenberg #84.",Pm('Mary Shelley','England',EU,68,'Novel'),'1818',1818,'Frankenstein — ')
md=pr(2701,'Moby-Dick; or, The Whale',f"Moby-Dick; or, The Whale (1851, {W('Moby-Dick')}), Project Gutenberg #2701.",Pm('Herman Melville','United States',AMR,70,'Novel'),'1851',1851,'Moby-Dick — ')
ge=pr(145,'Middlemarch',f"Middlemarch (published in parts, 1871–1872, {W('Middlemarch')}), Project Gutenberg #145.",Pm('George Eliot (Mary Ann Evans)','England',EU,68,'Novel'),'1871–1872',1872,'Middlemarch — ')
nz=pr(4363,'Beyond Good and Evil',f"Beyond Good and Evil (1886) in Helen Zimmern's translation (first published 1906, {W('Beyond Good and Evil')}; the file says it reprints her text from The Complete Works of Friedrich Nietzsche, 1909–1913), from the fourth chapter, 'Apophthegms and Interludes', Project Gutenberg #4363. The aphorism's number is left off the text.",Pm('Friedrich Nietzsche','Germany',EU,68,'Aphorism','Helen Zimmern'),'1886; English 1906',1886)
bo=pr(14328,'The Consolation of Philosophy',f"The Consolation of Philosophy (written in 523 and dated 524, {W('On the Consolation of Philosophy')}) in H. R. James's translation (the file's preface is dated 1897), Book II, Project Gutenberg #14328.",Pm('Boethius','Italy (Pavia)',EU,60,'Philosophy','H. R. James'),'c. 524; English 1897',524,'The Consolation of Philosophy — ')
wp_=pr(13182,'Prefaces and Prologues to Famous Books',"Wordsworth's Preface to Lyrical Ballads as printed in Prefaces and Prologues to Famous Books (The Harvard Classics, edited by Charles W. Eliot; P. F. Collier & Son, 1909–1910, as the file prints), which gives the later, enlarged form of the preface, so the card says by 1802; Project Gutenberg #13182.",Pm('William Wordsworth','England (Lake District)',EU,68,'Preface'),'By 1802',1802,'Preface to Lyrical Ballads — ')
E1+=[
mi('as good almost kill a man','A good book',Su,'Art',cs='For books are not absolutely dead things',ce='a life beyond life.',hs='Who kills a man',he='in the eye.'),
mi('fugitive and cloistered virtue','A fugitive and cloistered virtue',Re,'God',ce='trial is by what is contrary.',hs='I cannot praise',he='dust and heat.'),
mi('Methinks I see in my mind','A noble and puissant nation',Su,'War',cs='Methinks I see in my mind',hs='Methinks I see in my mind',he='invincible locks'),
mi('Let her and Falsehood grapple','Let her and Falsehood grapple',Re,'Art',cs='And though all the winds of doctrine',ce='surest suppressing.',hs='Let her and Falsehood grapple',he='open encounter?'),
mi('Where there is much desire to learn','Knowledge in the making',Re,'Art',ce='knowledge in the making.'),
mi('Give me the liberty to know','Above all liberties',Re,'Art',cs='Give me the liberty to know'),
em('Emma Woodhouse, handsome, clever, and rich','Emma Woodhouse, handsome, clever, and rich',DH,'Love',ex2=' The novel’s opening sentence.'),
em('Seldom, very seldom, does complete truth','Seldom, very seldom',Me,'Love',ce='may not be very material.',hs='Seldom, very seldom',he='a little mistaken'),
em('silly things do cease to be silly','Folly is not always folly',DH,'Art',ce='folly is not always folly.',hook='Wickedness is always wickedness, but folly is not always folly.',strq=1,ex2=' Cut from inside a longer paragraph of speech; its opening quotation mark is left off.'),
vf('Vanitas Vanitatum','Vanitas Vanitatum',Me,'Death',ex2=' The novel’s last paragraph.'),
vf('The world is a looking-glass','The world is a looking-glass',DH,'Art',cs='The world is a looking-glass',ce='take their choice.',hs='The world is a looking-glass',he='his own face.'),
vf('Are not there little chapters','Little chapters in everybody’s life',Me,'Art',cs='Are not there little chapters'),
vf('Which, I wonder, brother reader','Which is the better lot',Me,'Death',cs='Which, I wonder, brother reader',hs='Which, I wonder',he='poor and disappointed?'),
ma('Assuming then my postulata as granted','An Essay on the Principle of Population — Geometrical and arithmetical',Dr,'Earth',np=2,hook='Population, when unchecked, increases in a geometrical ratio. Subsistence increases only in an arithmetical ratio.'),
fr('Beware, for I am fearless','Fearless and therefore powerful',Fu,'Death',cs='I had feelings of affection',ce='the injuries you inflict.',strq=1,hook='Beware, for I am fearless and therefore powerful.',ex2=' The creature is speaking to Frankenstein; the card is cut from inside his speech.'),
fr('I am malicious because I am miserable','Malicious because I am miserable',Fu,'Love',cs='I am malicious because',ce='than he pities me?',hs='I am malicious',he='I am miserable.',ex2=' The creature is speaking; the card is cut from inside his speech.'),
fr('the fallen angel becomes a malignant devil','I am alone',Me,'God',cs='But it is even so',hs='But it is even so',he='I am alone.',ex2=' The creature is speaking, in the book’s last pages; the card is cut from inside his speech.'),
md('It is not down in any map','True places',Su,'Earth'),
md('Better sleep with a sober cannibal','A sober cannibal',DH,'God',cs='What’s all this fuss',hook='Better sleep with a sober cannibal than a drunken Christian.'),
md('for we are all somehow dreadfully cracked about the head','Dreadfully cracked about the head',DH,'God',cs='All our arguing with him',hook='Heaven have mercy on us all—Presbyterians and Pagans alike—for we are all somehow dreadfully cracked about the head, and sadly need mending.'),
md('a whale-ship was my Yale College','My Yale College and my Harvard',Re,'Art',hook='for a whale-ship was my Yale College and my Harvard.'),
md('I try all things; I achieve what I can','I try all things',Re,'Art',cs='I try all things'),
ge('Who that cares much to know the history of man','Prelude',Ye,'God',ex2=' The opening paragraph of the Prelude.',hs='Who that cares much',he='Saint Theresa'),
ge('If youth is the season of hope','The season of hope',Me,'Love',hs='Each crisis seems final',he='because it is new.'),
ge('We mortals, men and women, devour many a disappointment','We mortals',Me,'Love',hs='We mortals',he='dinner-time'),
ge('character is not cut in marble','Character is not cut in marble',Re,'Art',hs='character is not cut in marble',he='solid and unalterable.'),
ge('What do we live for, if it is not to make life less difficult','What do we live for',Re,'Love',cs='What do we live for',ce='to each other?',ex2=' Dorothea is speaking; the card is one sentence from inside her speech.'),
nz('It is not the strength, but the duration','Beyond Good and Evil, 72',Re,'Art'),
nz('The maturity of man--that means','Beyond Good and Evil, 94',Re,'Art'),
nz('What is done out of love always takes place','Beyond Good and Evil, 153',Su,'Love'),
nz('One loves ultimately one','Beyond Good and Evil, 175',Me,'Love'),
bo('the worst sting of misery','To have been happy',Me,'Death',hook='For truly in adverse fortune the worst sting of misery is to have been happy.'),
d1('It is an accursed evil to a man','To J. D. Hooker — An accursed evil',Me,'Art',cs='All this is stupid egotistical stuff',hs='It is an accursed evil',he='as I am in mine.',date='October 13, 1858',y=1858,ex2=" The letter is headed 'Charles Darwin to J. D. Hooker. Down, October 13th [1858]'; the card is its last two sentences as the editor prints them."),
d2('often and often a cold shudder has run through me','To Charles Lyell — A cold shudder',Dr,'Art',cs='For myself, also, I rejoice profoundly',ce='I rest in peace.',hs='often and often a cold shudder',he='to a phantasy.',hook='often and often a cold shudder has run through me, and I have asked myself whether I may not have devoted my life to a phantasy.',date='November 23, 1859',y=1859,ex2=" The letter is headed 'Charles Darwin to C. Lyell. Ilkley Wells, Yorkshire, November 23 [1859]', the month before the Origin went on sale."),
d2('I am a complete millionaire in odd and curious little facts','To J. D. Hooker — A complete millionaire',DH,'Art',cs='I have begun looking over my old MS.',ce='Inheritance and Selection.',hs='I am a complete millionaire',he='little facts',date='1864',y=1864,ex2=" The editor quotes it, under the year 1864, from a letter to Sir J. D. Hooker about going back to work on 'Animals and Plants'."),
ln(2653,'one',"the Address before the Young Men's Lyceum of Springfield, Illinois, which the edition dates January 27, 1838.",'Speech','January 27, 1838',1838)('Towering genius disdains a beaten path','Address before the Young Men’s Lyceum — Towering genius',Dr,'War',cs='Towering genius disdains',ce='enslaving freemen.',hs='Towering genius',he='beaten path.',ex2=' Cut from inside a longer paragraph of the speech.'),
ln(2658,'six',"the letter to General Joseph Hooker, headed Executive Mansion, Washington, D. C., January 26, 1863.",'Letter','January 26, 1863',1863)('I have placed you at the head of the Army of the Potomac','To General Joseph Hooker',Re,'War',cs='I have placed you at the head',hs='Only those generals',he='set up dictators.',ex2=' The whole letter, less its salutation and signature.'),
ln(2655,'three',"Lincoln's reply in the first joint debate with Douglas, at Ottawa, Illinois, August 21, 1858.",'Speech','August 21, 1858',1858)('public sentiment is everything','First Joint Debate, at Ottawa — Public sentiment is everything',Re,'War',cs='In this and like communities',ce='impossible to be executed.',hs='With public sentiment',he='nothing can succeed.',ex2=' Cut from inside a longer paragraph of the speech.'),
tj(16783,'III')('the boisterous sea of liberty','To Philip Mazzei',Fu,'War',cs='The aspect of our politics',ce='the harlot England.',hook='all timid men who prefer the calm of despotism to the boisterous sea of liberty',date='April 24, 1796',y=1796,ex2=" The letter is headed 'To P. Mazzei', Monticello, April 24, 1796; the edition leaves out its first part as private business."),
tj(16783,'III')('I have sworn, upon the altar of God','To Doctor Benjamin Rush',Re,'God',cs='The returning good sense of our country',ce='over the mind of man.',hook='I have sworn, upon the altar of God, eternal hostility against every form of tyranny over the mind of man.',date='September 23, 1800',y=1800,ex2=" The letter is headed 'To Doctor Rush', Monticello, September 23, 1800; cut from inside a longer paragraph."),
j4('laws and institutions must go hand in hand','To Samuel Kercheval',Re,'War',cs='But I know, also, that laws and institutions',ce='their barbarous ancestors.',hs='We might as well require',he='barbarous ancestors.',date='July 12, 1816',y=1816,ex2=" The letter is headed 'To Samuel Kerchival', Monticello, July 12, 1816; cut from inside a longer paragraph."),
dbk('The more I love humanity in general','The less I love man in particular',DH,'Love',hs='The more I love humanity in general',he='man in particular.',ex2=' The elder Zossima is speaking, in Book II.'),
dbk('Love all God’s creation','Love all God’s creation',Su,'God',cs='Love all God’s creation',ce='all-embracing love.',hs='Love all God’s creation',he='grain of sand in it.',ex2=' From the talks of the elder Zossima, in Book VI.'),
wp_('What is a Poet?','What is a Poet?',Re,'Art',cs='What is a Poet?',ce='where he does not find them.',hs='He is a man speaking to men',he='speaking to men'),
wp_('Poetry is the breath and finer spirit of all knowledge','The breath and finer spirit of all knowledge',Su,'Art',cs='Poetry is the breath',ce='of all Science.'),
]
# ---- verse: Whitman
ww=mk(1322,'Leaves of Grass',f"Leaves of Grass, Project Gutenberg #1322. The file prints no date for the poem; Whitman went on revising and adding to the book from 1855 until his death in 1892 ({W('Leaves of Grass')}), so the card says by 1892. Lines the file wraps are joined.",P_('Walt Whitman','United States',AMR,70),1892,date='By 1892',wrapw=1)
E1+=[
ww('A line in long array where they wind','The guidon flags flutter gayly in the wind.','Cavalry Crossing a Ford',Su,'War',hl=2),
ww('Passing stranger! you do not know','I am to see to it that I do not lose you.','To a Stranger',Ye,'Love',hl=1),
ww('Why, who makes much of a miracle?','What stranger miracles are there?','Miracles',Su,'God',hl=2),
ww('This is thy hour O Soul','Night, sleep, death and the stars.','A Clear Midnight',Su,'Death',hlast=1),
ww('Skirting the river road','She hers, he his, pursuing.','The Dalliance of the Eagles',Su,'Earth',hl=2),
ww('When I heard at the close of the day how my name','breast--and that night I was happy.','When I Heard at the Close of the Day',Ye,'Love',hlast=1),
ww('Darest thou now O soul,','them to fulfil O soul.','Darest Thou Now O Soul',Su,'Death',hl=3,sn=2),
ww('Good-bye my Fancy!','Good-bye--and hail! my Fancy.','Good-Bye My Fancy!',Me,'Death',hl=5,sn=4),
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
bj=by('Ben Jonson','England',1637,60,med='Epitaph'); wr=by('Sir Walter Raleigh','England',1618,58); th=by('Thomas Hood','England (London)',1845,52,med='Sonnet'); hc=by('Hartley Coleridge','England (Lake District)',1849,45)
ld=by('Walter Savage Landor','England / Italy',1864,50); cn=by('Caroline Norton','England',1876,45); eb=by('Elizabeth Barrett Browning','England / Italy',1861,62,med='Sonnet'); cr=by('Christina Rossetti','England (London)',1894,62,med='Sonnet')
teb=by('Thomas Edward Brown','Isle of Man',1897,42); jt=by('James Thomson (B. V.)','Scotland / England (London)',1882,45); rbr=by('Robert Browning','England / Italy',1889,64); ww2=by('William Wordsworth','England (Lake District)',1850,68,med='Sonnet')
wj=by('Sir William Jones','England / India (Calcutta)',1794,45,med='Epigram'); wb=by('William Lisle Bowles','England',1850,42,med='Sonnet'); shs=by('William Shakespeare','England',1616,70,med='Sonnet'); psd=by('Sir Philip Sidney','England',1586,58,med='Sonnet')
adv=b19('Aubrey de Vere','Ireland',42); gmd=b19('George MacDonald','Scotland',48); alb=by('Anna Laetitia Barbauld','England',1825,48); jth=by('James Thomson','Scotland / England',1748,45); hk=by('Henry King','England',1669,45); wdr=by('William Drummond of Hawthornden','Scotland',1649,45,med='Sonnet')
jwc=np_('Joseph S. Cotter Jr.','United States (Kentucky)',42); br=np_('William Stanley Braithwaite','United States (Boston)',45); adn=np_('Alice Dunbar-Nelson','United States (New Orleans / Delaware)',52,'Sonnet')
E1+=[
bj('Wouldst thou hear what Man can say','Than that it lived at all. Farewell.','On Elizabeth L. H.',Me,'Death',hl=4,ex2=' The anthology prints it as the first of two it heads ‘Epitaphs’.'),
wr('Passions are liken’d best to floods and streams','That they are poor in that which makes a lover.','The Silent Lover, i — Passions are liken’d best to floods and streams',Ye,'Love',hl=2,**g('i','The Silent Lover')),
th('It is not death, that sometime in a sigh','No resurrection in the minds of men.','Death',Dr,'Death',hlast=6),
hc('She pass’d away like morning dew','But holy Death is kinder?','Early Death',Me,'Death',hl=4),
hc('When we were idlers with the loitering rills','The hills sleep on in their eternity.','Friendship',Me,'Love',hl=2),
ld('Proud word you never spoke, but you will speak','then rise and trip away.','Proud Word You Never Spoke',Ye,'Love',hlast=3),
ld('‘Do you remember me? or are you proud?’','And at your voice Pride from his throne must rise.','Ianthe’s Question',Ye,'Love',hl=1),
ld('Here, ever since you went abroad','And tears are longer ere they dry.','Absence',Ye,'Love',hl=4),
cn('I do not love thee!--no! I do not love thee!','Because they see me gazing where thou art.','I Do Not Love Thee',Ye,'Love',hl=2),
eb('All are not taken; there are left behind','Can I suffice for Heaven and not for earth?','Consolation',Me,'God',hl=3),
cr('The irresponsive silence of the land','And hope felt strong, and life itself not weak.','Aloof',Me,'Love',hl=3),
teb('To live within a cave--it is most good','those ashes on the stone.','Salve!',Re,'Love',hl=4),
jt('The wine of Love is music','That great, rich Vine.','The Vine',Su,'Love',hl=4),
rbr('The moth’s kiss, first!','Over your head to sleep I bow.','In a Gondola',Ye,'Love',hl=3,ex2=' The anthology prints these two stanzas from the longer poem of that name.'),
rbr('This is a spray the Bird clung to','Love to be saved for it, proffer’d to, spent on!','Misconceptions',Ye,'Love',hl=2),
rbr('Nay but you, who do not love her','But cannot praise, I love so much!','Song — Nay but you, who do not love her',Ye,'Love',hlast=2),
ww2('Why art thou silent! Is thy love a plant','Speak, that my torturing doubts their end may know!','Speak!',Ye,'Love',hl=3),
ww2('There’s not a nook within this solemn Pass','Lulling the year, with all its cares, to rest!','The Trosachs',Me,'Earth',hl=5),
wj('On parent knees, a naked new-born child','Calm thou may’st smile, whilst all around thee weep.','Epigram — On parent knees',Re,'Death',hlast=2),
wb('O Time! who know’st a lenient hand to lay','Which hopes from thee, and thee alone, a cure!','Time and Grief',Me,'Death',hl=4),
shs('From you have I been absent in the spring','As with your shadow I with these did play.','Sonnets, xiii — From you have I been absent in the spring',Ye,'Love',hl=2,**g('xiii','Sonnets')),
psd('Highway, since you my chief Parnassus be','Hundreds of years you Stella’s feet may kiss!','The Highway',Ye,'Love',hl=4),
adv('Count each affliction, whether light or grave','Great thoughts, grave thoughts, thoughts lasting to the end.','Sorrow',Re,'God',hl=3),
gmd('They all were looking for a king','Yea, every bygone prayer.','That Holy Thing',Su,'God',hl=4),
alb('Life! I know not what thou art','Bid me Good-morning!','Life',Me,'Death',hlast=8),
jth('As those we love decay, we die in part','Till, dying, all he can resign is--breath.','On the Death of a Particular Friend',Me,'Death',hl=2),
hk('Brave flowers--that I could gallant it like you','Like yours may sweeten and perfume my death.','A Contemplation upon Flowers',Me,'Death',hl=2),
wdr('The last and greatest Herald of Heaven’s King','Rung from their marble caves ‘Repent! Repent!’','Saint John Baptist',Dr,'God',hlast=3),
br('I am glad daylong for the gift of song','Like sheep from the rains and thunders.','Rhapsody',Su,'Art',hl=4),
br('Turn me to my yellow leaves','Vain--as it is brief.','Turn Me to My Yellow Leaves',Me,'Death',hl=4,sn=3),
jwc('I am so tired and weary','That I must journey on.','Supplication',Me,'Death',hl=4),
jwc('The band of Gideon roam the sky','“The sword of the Lord and Gideon.”','The Band of Gideon',Dr,'God',hl=4,pen=0),
adn('I had no thought of violets of late','Of violets, and my soul’s forgotten gleam.','Sonnet — I had no thought of violets of late',Ye,'Love',hl=2),
]
