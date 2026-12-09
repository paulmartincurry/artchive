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
JR=M('Jean-Jacques Rousseau','Geneva / France',EU,60,'Prose','Treatise','G. D. H. Cole')
RD=M('René Descartes','France / Netherlands',EU,60,'Prose','Treatise','John Veitch')
WJ=M('William James','United States / Scotland (Edinburgh)',AMR,56,'Prose','Lecture')
JA=M('Jane Addams','United States (Chicago)',AMR,55,'Prose','Memoir')
IN=M('Inazo Nitobe','Japan',EA,52,'Prose','Essay')
HA=M('Henry Adams','United States / France',AMR,52,'Prose','Travel writing')
RF=M('Roger Fry','England',EU,50,'Prose','Essay')
HE=M('Herodotus','Greece (Halicarnassus)',EU,60,'Prose','History','G. C. Macaulay')
PK=M('Peter Kropotkin','Russia / England',EU,52,'Prose','Treatise')
EG=M('Emma Goldman','United States',AMR,55,'Prose','Essay')
RT=M('Rabindranath Tagore','India (Bengal)',NE,58,'Prose','Lecture')
FD=M('Frederick Douglass','United States (Maryland)',AMR,60,'Prose','Memoir')
MS=M('Mary Seacole','Jamaica / Crimea',AMR,55,'Prose','Memoir')
EGB=M('Edward Gibbon','England',EU,58,'Prose','History')
PL=M('Plutarch','Greece (Chaeronea)',EU,58,'Prose','Biography')
TC=M('Thucydides','Greece (Athens)',EU,58,'Prose','History','Richard Crawley')
sc=pr(46333,'The Social Contract and Discourses',f"The Social Contract (Du contrat social, 1762; {W('the book')}) in G. D. H. Cole's translation, as the file credits it, Project Gutenberg #46333. Italics marks dropped.",JR,'1762',1762,'The Social Contract — ')
dm=pr(59,'A Discourse on Method',f"Discourse on the Method (Discours de la méthode, 1637; {W('the book')}) in John Veitch's translation, as the file credits it, Project Gutenberg #59. Italics marks dropped.",RD,'1637',1637,'Discourse on the Method — ')
vr=pr(621,'The Varieties of Religious Experience',"The Varieties of Religious Experience, the Gifford Lectures given at Edinburgh in 1901–1902 (the file prints those years and a preface dated March 1902), Project Gutenberg #621. Italics marks dropped.",WJ,'1902',1902,'The Varieties of Religious Experience — ')
hh=pr(1325,'Twenty Years at Hull-House',f"Twenty Years at Hull-House, with Autobiographical Notes (1910; {W('Jane Addams')}; the file cites the Macmillan printing of 1912, c. 1910), Project Gutenberg #1325.",JA,'1910',1910,'Twenty Years at Hull-House — ')
bs=pr(12096,'Bushido, the Soul of Japan',f"Bushido, the Soul of Japan (1900; {W('the book')}; the file is the revised edition, with the first preface dated 1899), written in English, Project Gutenberg #12096. Italics marks dropped.",IN,'1900',1900,'Bushido — ')
mm=pr(4584,'Mont-Saint-Michel and Chartres',"Mont-Saint-Michel and Chartres (the file's editor's note is dated June 1913, the year of the published edition; the book was privately printed earlier), Project Gutenberg #4584.",HA,'By 1913',1913,'Mont-Saint-Michel and Chartres — ')
vd=pr(54154,'Vision and Design',"The essay The Artist's Vision, from Vision and Design (London: Chatto & Windus; the file prints 1920), Project Gutenberg #54154.",RF,'By 1920',1920,'Vision and Design — ')
def hd(gid,vol): return pr(gid,f'The History of Herodotus, vol. {vol}',f"The History of Herodotus in G. C. Macaulay's translation, volume {vol} (the file says it was prepared from an edition dated 1890), Project Gutenberg #{gid}. The Histories date from the 5th century BCE ({W('the Histories')}, which gives about 425 BC for their completion). Chapter number and the translator's footnote numbers dropped.",HE,'5th century BCE',-430,'The Histories — ')
h1=hd(2707,1); h2=hd(2456,2)
ka=pr(4341,'Mutual Aid: A Factor of Evolution',"Mutual Aid: A Factor of Evolution (the file prints 1902), written in English, Project Gutenberg #4341.",PK,'1902',1902,'Mutual Aid — ')
gd=pr(2162,'Anarchism and Other Essays',f"Anarchism and Other Essays (New York: Mother Earth, 1910; {W('the book')}), Project Gutenberg #2162.",EG,'1910',1910,'Anarchism — ')
sd=pr(6842,'Sadhana: The Realisation of Life',"Sadhana: The Realisation of Life, lectures written in English; the file prints 1916 for its printing and no earlier date, so the card says by 1916. Project Gutenberg #6842.",RT,'By 1916',1913,'Sadhana — ')
mb=pr(202,'My Bondage and My Freedom',"My Bondage and My Freedom (the file prints its 1855 copyright entry), Project Gutenberg #202.",FD,'1855',1855,'My Bondage and My Freedom — ')
se=pr(23031,'Wonderful Adventures of Mrs. Seacole in Many Lands',"Wonderful Adventures of Mrs. Seacole in Many Lands (London: James Blackwood; the file prints 1857), Project Gutenberg #23031.",MS,'1857',1857,'Wonderful Adventures of Mrs. Seacole — ')
gb=pr(25717,'The History of the Decline and Fall of the Roman Empire',f"The History of the Decline and Fall of the Roman Empire (1776–1789; {W('the History')}), Project Gutenberg #25717.",EGB,'1776–1789',1780,'The Decline and Fall of the Roman Empire — ')
pl=pr(674,'Plutarch’s Lives',f"Plutarch's Parallel Lives (early 2nd century; {W('the Parallel Lives')}) in the translation known as Dryden's, in the revision Project Gutenberg's catalogue credits to Arthur Hugh Clough; the file itself names no translator. Project Gutenberg #674.",PL,'Early 2nd century',110)
tc=pr(7142,'The History of the Peloponnesian War',f"The History of the Peloponnesian War in Richard Crawley's translation, as the file credits it ({W('the History')}), Project Gutenberg #7142. From Pericles' funeral oration in Book II; the opening quotation mark of the speech's paragraph is left off.",TC,'Late 5th century BCE',-410,'The Peloponnesian War — ')
E1+=[
sc('The strongest is never strong enough','The Right of the Strongest',Re,'War',hs='The strongest is never',he='obedience into duty'),
sc('To renounce liberty is to renounce being a man','To Renounce Liberty',Re,'War',ce='morality from his acts',hs='To renounce liberty',he='even its duties'),
sc('Were there a people of gods','A People of Gods',DH,'God'),
sc('The better the constitution of a State is','What Does It Matter to Me?',Dr,'War',cs='As soon as any man says'),
dm('Good sense is, of all things among men','Good Sense',DH,'Art',ce='already possess'),
dm('Good sense is, of all things among men','The Straight Road',Re,'Art',cs='For to be possessed of a vigorous mind',hs='For to be possessed',he='rightly to apply it'),
dm('The first was never to accept anything for true','The First Rule',Re,'Art',hs='The first was never',he='know to be such'),
dm('My _third_ maxim was to endeavor','To Conquer Myself Rather Than Fortune',Re,'God',ce='render me contented',hs='My third maxim',he='order of the world'),
dm('I am in doubt as to the propriety','I Think, Therefore I Am',Su,'God',cs='But immediately upon this I observed',hs='I think, therefore I am',he='COGITO ERGO SUM'),
vr('Religion, therefore, as I now ask you','What Religion Shall Mean',Su,'God',ce='consider the divine'),
vr('The normal process of life contains','The Lunatic’s Visions',Dr,'Death',ce='helpless agony',hs='Our civilization is founded',he='helpless agony'),
vr('The last lecture was a painful one','Two Lives',Me,'God',cs='Natural good is not simply insufficient',hs='There are two lives',he='participate in the other'),
hh('On the theory that our genuine impulses','Opening',Me,'Art'),
hh('The Settlement then, is an experimental effort','The Settlement',Re,'War',ce='hospitable and ready for experiment',hs='The only thing to be dreaded',he='environment may demand'),
hh('Our very first Christmas at Hull-House','The First Christmas',Fu,'War',hs='Our very first Christmas',he='bear the sight of it'),
bs('Chivalry is a flower no less indigenous','Chivalry Is a Flower',Su,'War',ce='surviving its mother institution',hs='Chivalry is a flower',he='cherry blossom'),
bs('The spiritual aspect of valor','Courage in Repose',Re,'War',ce='he laughs at storms',hs='Tranquillity is courage',he='in repose'),
bs('Bushido as an independent code of ethics may vanish','Its Power Will Not Perish',Me,'War',ce='enrich life',hs='Bushido as an independent',he='perish from the earth'),
mm('The Archangel loved heights','The Archangel Loved Heights',Su,'God',ce='therefore you find him here',hs='The Archangel loved',he='heights'),
vd('Biologically speaking, art is a blasphemy','Art Is a Blasphemy',DH,'Art',hs='Biologically speaking',he='to look at them'),
h1('This is the Showing forth of the Inquiry','The Showing Forth of the Inquiry',Su,'Art',bare=1),
h1('87. Then it is related by the Lydians','Croesus on War and Peace',Me,'War',cs='in peace the sons',ce='bury their sons'),
h2('98. While Xerxes was doing thus','The Persian Messengers',Re,'War',cs='Now there is nothing mortal',ce='the very utmost speed',hs='These neither snow',he='utmost speed'),
h2('129. Then when the appointed day came','Hippocleides Cares Not',DH,'Love',cs='Then Hippocleides after a certain time',bare=1,hs='Hippocleides answered',he='cares not'),
h2('226. Such were the proofs of valour','In the Shade',DH,'War',cs='the Spartan Dienekes is said',hs='the battle against them',he='not in the sun'),
ka('"Don\'t compete!--competition is always injurious','The Watchword of the Forest',Re,'Earth',ce='respective classes have done',hs='That is the watchword',he='the ocean'),
ka('As seen from the above, the war of each','A Law of Nature',Re,'Earth',ce='mutual struggle',hs='Mutual aid is as much',he='mutual struggle'),
gd('ANARCHISM:--The philosophy of a new social order','A Definition',Fu,'War'),
gd('Destruction and violence! How is the ordinary man','The Most Violent Element',Fu,'War',hs='How is the ordinary man',he='is combating'),
sd('In love all the contradictions of existence','One and Two at the Same Time',Su,'Love'),
sd("Man's abiding happiness is not in getting",'Abiding Happiness',Su,'God',ce='of God'),
mb('Although my old master','The Slaveholder as Well as the Slave',Fu,'War',cs='The slaveholder, as well as the slave',ce='remorseless grasp',hs='A man’s character',he='things about him'),
se('I was born in the town of Kingston','A Female Ulysses',DH,'War',hs='Some people, indeed',he='flattering one'),
se('As a last resort, I applied to the managers','A Somewhat Duskier Skin',Fu,'War',cs='Doubts and suspicions arose',ce='prayed aloud for help',hs='Did these ladies',he='than theirs'),
se('In the last three chapters','In My Own Way',Re,'Art',cs='unless I am allowed'),
gb('The family of Gordianus was one of the most illustrious','The Younger Gordian',DH,'Love',cs='Twenty-two acknowledged concubines',ce='rather than for ostentation'),
pl('Thence he passed to Asia','Life of Caesar — I Came, Saw, and Conquered',Re,'War',cs='When he gave Amantius',hs='he used three words',he='and conquered'),
pl('Eurybiades, by reason of the greatness of Sparta','Life of Themistocles — Strike, but Hear',Re,'War',cs='Again, Eurybiades lifting up his staff',ce='a better understanding',hs='Themistocles said',he='but hear'),
tc('“Nor are these the only points','Refinement Without Extravagance',Su,'Art',cs='We cultivate refinement',ce='any wise action at all',hs='We cultivate refinement',he='without effeminacy'),
tc('“In short, I say that as a city','The School of Hellas',Su,'War',cs='I say that as a city',ce='as the Athenian',hs='I say that',he='school of Hellas'),
]
E1+=[
sc('It follows from what has gone before that the general will','The General Will',Re,'War',hs='It follows from what',he='public advantage'),
h1('32. Thus Solon assigned the second place','Solon to Croesus',Me,'Death',cs='if in addition to this he shall end his life well',ce='but only fortunate',hs='before he comes to his end',he='only fortunate'),
h2('46. Artabanos his uncle','Xerxes Weeps',Me,'Death',cs='it came into my mind to feel pity',ce='hundred years have gone by'),
pl('Soon after, the Grecians, being assembled at the Isthmus','Life of Alexander — Diogenes in the Sun',DH,'Art',cs='When he saw so much company',hs='said he',he='and the sun'),
gb('This melancholy picture was drawn','All That Is Human',Me,'Death',cs='as all that is human',ce='works of antiquity'),
gb('The generosity of the Christian princes was cold','The Ablest Navigators',Re,'War',cs='the winds and waves are always',ce='ablest navigators'),
se('I think all who are familiar with the West Indies','Beside the Nettle',Re,'Earth',cs='Another benefit has been conferred',hs='So true is it',he='its sting'),
]
# ---- poems
CR=P_('Christina Rossetti','England (London)',EU,60); WW=P_('William Wordsworth','England (Somerset)',EU,68)
HL=P_('Henry Lawson','Australia',IND,58,'Bush ballad'); HK=P_('Henry Kendall','Australia (New South Wales)',IND,50); AG=P_('Adam Lindsay Gordon','Australia',IND,52,'Bush ballad')
JC=P_('John Clare','England (Northamptonshire)',EU,58); EB=P_('Emily Brontë','England (Yorkshire)',EU,62); AB=P_('Anne Brontë','England (Yorkshire)',EU,55); CB=P_('Charlotte Brontë','England (Yorkshire)',EU,55)
cr=mk(19188,'Poems, by Christina G. Rossetti',"From Poems, by Christina G. Rossetti, the author's edition, revised and enlarged, of 1876 (Boston: Roberts Brothers), as the file prints it; the file gives no date for the poem, so the card says by 1876.",CR,1876,date='By 1876')
lb=mk(9622,'Lyrical Ballads, with a Few Other Poems (1798)',"From Lyrical Ballads, with a Few Other Poems (1798), in the text and spelling of that first edition, Project Gutenberg's transcription.",WW,1798)
def lw(d,y): return mk(214,'In the Days When the World Was Wide and Other Verses',f"From In the Days When the World Was Wide and Other Verses (the file prints the first edition as February 1896), which dates this poem {d} in its list of first lines.",HL,y)
kd=mk(962,'The Poems of Henry Kendall',"From The Poems of Henry Kendall, in the section that reprints Leaves from Australian Forests, which the edition's biographical note says was published towards the end of 1869.",HK,1869)
g1=mk(258,'Poems, by Adam Lindsay Gordon',f"From the 1893 edition of Gordon's Poems, in the section Bush Ballads and Galloping Rhymes (1870; {W('Adam Lindsay Gordon')}).",AG,1870)
g2=mk(258,'Poems, by Adam Lindsay Gordon',f"The closing stanzas of Fytte VIII of Ye Wearie Wayfarer, hys Ballad, from the 1893 edition of Gordon's Poems, in the section Sea Spray and Smoke Drift (1867; {W('Adam Lindsay Gordon')}). An excerpt: the last sixteen lines of the fytte.",AG,1867)
ja=mk(8672,'Poems Chiefly from Manuscript',"From Poems Chiefly from Manuscript, edited by Edmund Blunden and Alan Porter, among the Asylum Poems as the edition groups them; the edition gives no date for the poem, so the card says by 1864, the year of Clare's death.",JC,1860,date='By 1864')
jm=mk(8672,'Poems Chiefly from Manuscript',"From Poems Chiefly from Manuscript, edited by Edmund Blunden and Alan Porter, in the section the edition heads Middle Period, 1824–1836.",JC,1830,date='1824–1836')
def br(m,who): return mk(1019,'Poems by Currer, Ellis, and Acton Bell',f"From Poems by Currer, Ellis, and Acton Bell (1846; {W('the book')}), in the part of the file headed Poems by {who} Bell, before the later selections Charlotte Brontë added.",m,1846)
eb=br(EB,'Ellis'); ab=br(AB,'Acton'); cb=br(CB,'Currer')
E1+=[
cr('O Earth, lie heavily upon her eyes','And when she wakes she will not think it long.','Rest',Me,'Death',hl=2),
mk(19188,'Poems, by Christina G. Rossetti',f"From Poems, by Christina G. Rossetti, the author's edition, revised and enlarged, of 1876 (Boston: Roberts Brothers), as the file prints it. The poem appeared in The Prince's Progress and Other Poems (1866; {W('that book')}).",CR,1866)('Somewhere or other there must surely be','Fallen on a turf grown green.','Somewhere or Other',Ye,'Love'),
cr('When I was dead, my spirit turned','That tarrieth but a day.','At Home',Me,'Death'),
cr('I tell my secret? No indeed, not I','Or you may guess.','Winter: My Secret',DH,'Love',hl=6),
lb('Up! up! my friend','That watches and receives.','The Tables Turned; an Evening Scene, on the Same Subject',Su,'Earth',hl=8),
lb('Why William, on that old grey stone','And dream my time away.','Expostulation and Reply',Su,'Earth'),
lb('A simple child','Nay, we are seven!','We Are Seven',Me,'Death'),
lb('It is the first mild day of March','give to idleness.','Lines Written at a Small Distance from My House',Su,'Earth',hl=8),
lw('July 1888',1888)('They lie, the men who tell us','cruel street.','Faces in the Street',Fu,'War',sn=2,hl=4),
lw('October 1888',1888)("Our Andy's gone",'bring us Andy.',"Andy's Gone with Cattle",Ye,'Earth',sn=2),
lw('December 1889',1889)('The night too quickly passes','Is tethered to the world.','The Roaring Days',Ye,'Earth',sn=2),
lw('March 1890',1890)('Tall and freckled and sandy',"Hasn't any 'idears'.","Middleton's Rouseabout",DH,'Earth',sn=2),
lw('March 1889',1889)('Across the stony ridges','Who sleeps among the reeds.','The Ballad of the Drover',Me,'Death',sn=2),
kd('By channels of coolness the echoes are calling','a vision of mosses.','Bell-Birds',Su,'Earth',hl=4),
kd('Grey Winter hath gone','With thy voices for ever!','September in Australia',Su,'Earth'),
g1('Hold hard, Ned','romping overhead.','The Sick Stockrider',Me,'Death',hlast=4),
g2('Question not, but live and labour',"Ends the wanderer's lay.",'Ye Wearie Wayfarer — Froth and Bubble',Re,'Death',hl=12),
ja("The thistledown's flying",'sees Eternity there.','Autumn',Su,'Earth'),
ja('In the cowslip pips I lie','Watching for the time of day.','Clock-a-Clay',Su,'Earth'),
ja('Love lives beyond','The faithful, young and true.','Love Lives Beyond the Tomb',Ye,'Love',sn=3),
jm('When midnight comes a host of dogs and men','cackles, groans, and dies.','Badger',Fu,'Earth',hlast=4),
eb('Ah! why, because the dazzling sun','And only wake with you!','Stars',Ye,'Earth'),
eb('The linnet in the rocky dells',"soothe my lady's dreams.",'Song',Me,'Death'),
eb('There should be no despair for you','broken-hearted!','Sympathy',Re,'Earth'),
ab('My soul is awakened, my spirit is soaring','their thunder to-day!','Lines Composed in a Wood on a Windy Day',Su,'Earth'),
cb('Life, believe, is not a dream','courage quell despair!','Life',Re,'God'),
]
