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
# ---- round 76: prose
AF='Africa, Oceania & Indigenous Americas'
def Pm(name,reg,mac,fame,med,tr=None): return M(name,reg,mac,fame,'Prose',med,tr)
pl=pr(1452,'Native Life in South Africa',f"Native Life in South Africa, Before and Since the European War and the Boer Rebellion (1916, {W('Sol Plaatje')}; the file prints no date for the book), the opening of chapter I, Project Gutenberg #1452.",Pm('Sol Plaatje','South Africa',AF,58,'Reportage'),'1916',1916,'Native Life in South Africa — ')
bh=pr(7097,'Autobiography of Ma-ka-tai-me-she-kia-kiak, or Black Hawk',"The Autobiography of Ma-ka-tai-me-she-kia-kiak, or Black Hawk, dictated in 1833 through the interpreter Antoine LeClaire and edited by J. B. Patterson, as the file's own certificates say; the file is the 1882 edition, Project Gutenberg #7097. The English is the interpreter's and editor's.",Pm('Black Hawk (Ma-ka-tai-me-she-kia-kiak)','United States (Sauk; Rock River, Illinois)',AF,56,'Memoir','Antoine LeClaire (interpreter); J. B. Patterson (editor)'),'1833',1833,'Black Hawk — ')
mr=pr(851,'Narrative of the Captivity and Restoration of Mrs. Mary Rowlandson',f"The Narrative of the Captivity and Restoration of Mrs. Mary Rowlandson (first printed 1682, {W('Mary Rowlandson')}; the file prints no date and gives the text in modernised spelling), from its closing pages, Project Gutenberg #851.",Pm('Mary Rowlandson','United States (Massachusetts)',AMR,52,'Captivity narrative'),'1682',1682,'Captivity and Restoration — ')
jj=pr(11012,'The Autobiography of an Ex-Colored Man',f"The Autobiography of an Ex-Colored Man, a novel (first published anonymously in 1912, {W('the book')}; the file prints no date), Project Gutenberg #11012.",Pm('James Weldon Johnson','United States',AMR,60,'Novel'),'1912',1912,'The Autobiography of an Ex-Colored Man — ')
iw=pr(14975,'Southern Horrors: Lynch Law in All Its Phases',"Southern Horrors: Lynch Law in All Its Phases (the file prints the pamphlet's 1892 date and its preface dated New York City, Oct. 26, 1892), Project Gutenberg #14975.",Pm('Ida B. Wells','United States (Memphis / New York)',AMR,60,'Pamphlet'),'1892',1892,'Southern Horrors — ')
py=pr(2811,'Letters of Pliny',f"The Letters of Pliny the Younger (written about AD 97–109, {W('the letters, Epistulae')}) in William Melmoth's translation revised by F. C. T. Bosanquet, as the file credits it, Project Gutenberg #2811. Footnote numbers left out.",Pm('Pliny the Younger','Rome',EU,58,'Letter','William Melmoth, revised by F. C. T. Bosanquet'),'c. 100 CE',100,'Letters — ')
wp_=pr(2398,'The Renaissance: Studies in Art and Poetry',f"The Renaissance: Studies in Art and Poetry (first published 1873 as Studies in the History of the Renaissance, {W('Walter Pater')}; the file gives a later edition's text and prints no date), Project Gutenberg #2398.",Pm('Walter Pater','England (Oxford)',EU,58,'Essay'),'1873',1873,'The Renaissance — ')
sy_=pr(4381,'The Aran Islands',f"The Aran Islands (1907, {W('The Aran Islands (book)')}; the file prints no date), Project Gutenberg #4381.",Pm('J. M. Synge','Ireland (Aran Islands)',EU,58,'Travel'),'1907',1907,'The Aran Islands — ')
sa=pr(1441,'The Story of an African Farm',f"The Story of an African Farm (1883, {W('The Story of an African Farm')}; the file prints no date), Project Gutenberg #1441.",Pm('Olive Schreiner','South Africa (the Karoo)',AF,56,'Novel'),'1883',1883,'The Story of an African Farm — ')
sd=pr(1439,'Dreams',"Dreams (the file prints the author's note dated Matjesfontein, Cape Colony, South Africa, November, 1890), Project Gutenberg #1439.",Pm('Olive Schreiner','South Africa (the Karoo)',AF,56,'Allegory'),'1890',1890,'Dreams — ')
ck=pr(8106,"Captain Cook's Journal During His First Voyage Round the World","Captain Cook's Journal During His First Voyage Round the World, Made in H.M. Bark Endeavour, 1768–71, a literal transcription of the original manuscripts edited by Captain W. J. L. Wharton (London, 1893, as the file prints), Project Gutenberg #8106. Cook's spelling and capitals kept; the editor's footnotes left out.",Pm('James Cook','England / Australia (the east coast)',EU,58,'Journal'),'1770',1770,"Cook's Journal — ")
ts=pr(8120,'The Life of St. Teresa of Jesus',f"The Life of St. Teresa of Jesus, written by herself (written between 1562 and 1565, {W('Teresa of Ávila')}), in David Lewis's translation, chapter XXIX, Project Gutenberg #8120. The paragraph number and the footnote number left out.",Pm('Teresa of Ávila','Spain (Ávila)',EU,62,'Memoir','David Lewis'),'c. 1565',1565,'Life — ')
rg=pr(2272,'The Discovery of Guiana',f"The Discovery of the Large, Rich, and Beautiful Empire of Guiana (1596, {W('The Discovery of Guiana')}; the file gives the text in modernised spelling), Project Gutenberg #2272.",Pm('Sir Walter Raleigh','England / Guiana (the Orinoco)',EU,56,'Travel'),'1596',1596,'The Discovery of Guiana — ')
dq=pr(996,'Don Quixote',f"Don Quixote (Part I 1605, Part II 1615, {W('Don Quixote')}) in John Ormsby's translation, as the file credits it (1885, {W('John Ormsby the translator')}), Project Gutenberg #996.",Pm('Miguel de Cervantes','Spain (La Mancha)',EU,68,'Novel','John Ormsby'),'1605–1615; English 1885',1605,'Don Quixote — ')
lm=pr(135,'Les Misérables',f"Les Misérables (1862, {W('Les Misérables')}) in Isabel F. Hapgood's translation (1887, {W('Isabel Florence Hapgood')}; the file credits her), Project Gutenberg #135.",Pm('Victor Hugo','France',EU,66,'Novel','Isabel F. Hapgood'),'1862; English 1887',1862,'Les Misérables — ')
nd=pr(2610,'Notre-Dame de Paris',f"Notre-Dame de Paris (the file prints the author's note dated 1831) in Isabel F. Hapgood's translation, as the file credits it, the opening of Book First, Project Gutenberg #2610.",Pm('Victor Hugo','France (Paris)',EU,66,'Novel','Isabel F. Hapgood'),'1831',1831,'Notre-Dame de Paris — ')
mb=pr(2413,'Madame Bovary',f"Madame Bovary (the file prints 1857) in Eleanor Marx-Aveling's translation (1886, {W('Eleanor Marx')}; the file credits her), Project Gutenberg #2413.",Pm('Gustave Flaubert','France (Normandy)',EU,64,'Novel','Eleanor Marx-Aveling'),'1857; English 1886',1857,'Madame Bovary — ')
eg=pr(1715,'Eugénie Grandet',f"Eugénie Grandet (1833, {W('Eugénie Grandet')}) in Katharine Prescott Wormeley's translation, as the file credits it, the opening, Project Gutenberg #1715.",Pm('Honoré de Balzac','France (Saumur)',EU,62,'Novel','Katharine Prescott Wormeley'),'1833',1833,'Eugénie Grandet — ')
sz=pr(3800,'The Ethics',f"The Ethics (published in 1677, the year Spinoza died, {W('Spinoza')}), translated from the Latin by R. H. M. Elwes, as the file credits it, Part III, Proposition XLIII, Project Gutenberg #3800. The proposition number left out.",Pm('Baruch Spinoza','Netherlands',EU,62,'Treatise','R. H. M. Elwes'),'1677',1677,'Ethics — ')
kt=pr(5683,'The Critique of Practical Reason',"The Critique of Practical Reason (the file prints 1788), translated by Thomas Kingsmill Abbott, as the file credits it, the opening of the Conclusion, Project Gutenberg #5683.",Pm('Immanuel Kant','Prussia (Königsberg)',EU,64,'Treatise','Thomas Kingsmill Abbott'),'1788',1788,'Critique of Practical Reason — ')
pa=pr(1656,'Apology',f"Plato's Apology of Socrates (written after the trial of 399 BCE, {W('the Apology')}) in Benjamin Jowett's translation, as the file credits it, Project Gutenberg #1656.",Pm('Plato','Greece (Athens)',EU,68,'Dialogue','Benjamin Jowett'),'c. 399 BCE',-399,'Apology — ')
vc=pr(19942,'Candide',"Candide (1759, as the file's introduction says) in the Modern Library edition the file prints (copyright 1918, Boni & Liveright; it names no translator), Project Gutenberg #19942.",Pm('Voltaire','France',EU,66,'Novel'),'1759',1759,'Candide — ')
rc=pr(3913,'The Confessions of Jean Jacques Rousseau',f"The Confessions of Jean-Jacques Rousseau (Part I first published 1782, {W('Confessions (Rousseau)')}), in the anonymous English translation the file prints (privately printed for the Aldus Society, London, 1903), the opening of Book I, Project Gutenberg #3913.",Pm('Jean-Jacques Rousseau','Geneva / France',EU,62,'Memoir'),'1782',1782,'Confessions — ')
re_=pr(5427,'Emile',f"Emile, or On Education (1762, {W('Emile, or On Education')}), translated by Barbara Foxley, as the file credits it (1911, {W('the same book')}), Project Gutenberg #5427.",Pm('Jean-Jacques Rousseau','Geneva / France',EU,62,'Treatise','Barbara Foxley'),'1762; English 1911',1762,'Emile — ')
gw=pr(2527,'The Sorrows of Young Werther',f"The Sorrows of Young Werther (1774, {W('The Sorrows of Young Werther')}) in R. D. Boylan's translation, as the file credits it, the first letter (May 4), Project Gutenberg #2527.",Pm('Johann Wolfgang von Goethe','Germany',EU,66,'Novel','R. D. Boylan'),'1774',1774,'The Sorrows of Young Werther — ')
tg=pr(8597,"A Sportsman's Sketches",f"A Sportsman's Sketches (1852, {W('the book')}), translated by Constance Garnett, as the file credits her, the opening of Byezhin Prairie, Project Gutenberg #8597.",Pm('Ivan Turgenev','Russia',EU,62,'Short story','Constance Garnett'),'1852',1852,"A Sportsman's Sketches — ")
hb=pr(6322,'Personal Narrative of Travels to the Equinoctial Regions of America, vol. 1',"Personal Narrative of Travels to the Equinoctial Regions of America, During the Years 1799–1804, by Alexander von Humboldt and Aimé Bonpland, translated and edited by Thomasina Ross (the file prints her name and the edition of 1907; the Narrative is dated 1814–29 per Wikipedia's article on Humboldt), volume 1, Project Gutenberg #6322.",Pm('Alexander von Humboldt','Prussia / the Atlantic, toward Venezuela',EU,58,'Travel','Thomasina Ross'),'1814–1829',1814,'Personal Narrative — ')
mp_=pr(10636,'The Travels of Marco Polo, vol. 1',f"The Book of Ser Marco Polo (set down about 1298, {W('The Travels of Marco Polo')}) in Henry Yule's translation, third edition revised by Henri Cordier (1903, as the file prints), the Prologue, Project Gutenberg #10636.",Pm('Marco Polo and Rustichello of Pisa','Venice / Genoa',EU,62,'Travel','Henry Yule'),'c. 1298; English 1871',1298,'The Travels of Marco Polo — ')
bg=pr(4351,'The English Constitution',f"The English Constitution (1867, {W('The English Constitution')}); the file gives the text with Bagehot's introduction to the second edition, Project Gutenberg #4351.",Pm('Walter Bagehot','England',EU,52,'Essay'),'1867',1867,'The English Constitution — ')
dw=pr(15210,'Darkwater: Voices from Within the Veil',"Darkwater: Voices from Within the Veil (the file prints 'Originally published in 1920 by Harcourt, Brace and Company, New York'), from The Damnation of Women, Project Gutenberg #15210.",Pm('W. E. B. Du Bois','United States',AMR,64,'Essay'),'1920',1920,'Darkwater — ')
mc_=pr(2332,'Critical and Historical Essays, vol. 1',"The essay on Milton, from Critical and Historical Essays, volume 1 (the file's chronology gives 'Milton, August 1825', contributed to the Edinburgh Review), Project Gutenberg #2332.",Pm('Thomas Babington Macaulay','England',EU,54,'Essay'),'1825',1825,'Milton — ')
ml=pr(913,'A Hero of Our Time',f"A Hero of Our Time (1840, {W('A Hero of Our Time')}), translated by J. H. Wisdom and Marr Murray, as the file credits it, the foreword to Pechorin's Diary, Project Gutenberg #913.",Pm('Mikhail Lermontov','Russia (the Caucasus)',EU,58,'Novel','J. H. Wisdom and Marr Murray'),'1840',1840,'A Hero of Our Time — ')
E1+=[
pl('Awaking on Friday morning, June 20, 1913','A Pariah in the Land of His Birth',Fu,'War',hs='Awaking on Friday morning',he='land of his birth'),
bh('I am now an obscure member of a nation','The Pathway to Glory Is Rough',Me,'War',hs='The pathway to glory',he='obscure it'),
bh('Why did the Great Spirit ever send the whites','Why Did the Great Spirit Send the Whites',Fu,'Earth',ce='allotted them',hs='Why did the Great Spirit',he='disease and death'),
bh('My reason teaches me that land cannot be sold','Land Cannot Be Sold',Re,'Earth',hs='My reason teaches me',he='cannot be sold'),
bh('Rock river was a beautiful country','Rock River Was a Beautiful Country',Me,'Earth',cs='Rock river was',hs='Rock river was',he='keep it as we did'),
mr('I can remember the time when I used to sleep quietly','When All Are Fast About Me',Me,'God',hs='I can remember the time',he='other ways with me'),
mr('I have seen the extreme vanity of this world','The Extreme Vanity of This World',Me,'God',hs='I have seen the extreme vanity',he='sorrow and affliction'),
mr('Affliction I wanted, and affliction I had','Affliction I Wanted',Re,'God',cs='Affliction I wanted',ce='things of no continuance',hs='Affliction I wanted',he='running over'),
jj('I know that in writing the following pages','The Great Secret of My Life',Dr,'Art',hs='I know that in writing',he='secret of my life'),
jj('My love for my children makes me glad','A Mess of Pottage',Me,'Art',hs='I cannot repress the thought',he='mess of pottage'),
iw('It is with no pleasure I have dipped my hands','More Sinned Against Than Sinning',Fu,'War',hs='Somebody must show',he='upon me to do so'),
iw('a Winchester rifle should have a place of honor','A Winchester Rifle',Fu,'War',hs='The lesson this teaches',he='refuses to give'),
py('There was at Athens a large and roomy house','The Haunted House at Athens',Dr,'Death',cs='There was at Athens',ce='and death ensued',hs='In the dead of the night',he='rattling of chains'),
py('You will laugh (and you are quite welcome)','Three Noble Boars',DH,'Earth',hs='I mused and wrote',he='memorandums full'),
wp_('All art constantly aspires towards the condition of music','The Condition of Music',Su,'Art',hs='All art constantly aspires',he='condition of music'),
wp_('She is older than the rocks among which she sits','Older Than the Rocks',Su,'Art',hs='She is older than the rocks',he='secrets of the grave'),
wp_('we are all under sentence of death','For Those Moments’ Sake',Su,'Art',cs='For our one chance lies',hs='For our one chance lies',he='the given time'),
sy_('I am in Aranmor, sitting over a turf fire','I Am in Aranmor',Me,'Earth'),
sy_('The maternal feeling is so powerful on these islands','A Life of Torment to the Women',Me,'Love',hs='The maternal feeling',he='torment to the women'),
sy_('This grief of the keen is no personal complaint','The Grief of the Keen',Dr,'Death',hs='In this cry of pain',he='winds and seas'),
sa('The full African moon poured down its light','The Full African Moon',Su,'Earth',hs='The full African moon',he='lonely plain'),
sa('The troubles of the young are soon over','All That Is Buried Is Not Dead',Me,'Death',hs='If you wound the tree',he='is not dead'),
sd('I thought I stood in Heaven before God','To Arraign My Brother, Man',Fu,'God'),
sd('I saw a desert and I saw a woman coming out of it','Three Dreams in a Desert',Ye,'War',hs='I saw a desert',he='coming out of it'),
ck('they may appear to some to be the most wretched People upon Earth','The Natives of New Holland',Re,'Earth',ce='they have no Superfluities',hs='They live in a Tranquility',he='Inequality of Condition'),
ck('the Ship Struck and stuck fast','The Ship Struck and Stuck Fast',Dr,'Earth',cs="Before 10 o'Clock we had 20",ce='not quite as many feet',hs="Before 10 o'Clock",he='stuck fast'),
ts('I saw in his hand a long spear of gold','A Long Spear of Gold',Su,'God',cs='I saw in his hand',bare=1,hs='The pain was so great',he='be rid of it'),
rg('Guiana is a country that hath yet her maidenhead','Never Sacked, Turned, nor Wrought',Ye,'Earth',cs='Guiana is a country',ce='any Christian prince',hs='The graves have not been opened',he='out of their temples'),
dq('what with little sleep and much reading','His Brains Got So Dry',DH,'Art',cs='In short, he became so absorbed',ce='more reality in it',hs='what with little sleep',he='lost his wits'),
dq('good luck betide him that invented sleep','Him That Invented Sleep',DH,'Death',hs='good luck betide him',he="a man’s thoughts"),
dq('For me alone was Don Quixote born','For Me Alone Was Don Quixote Born',Re,'Art',ce='doomed to fall for ever',ex2=' The pen of Cide Hamete Benengeli is speaking, at the close of the book.',hs='For me alone',he='make but one'),
lm('The supreme happiness of life consists','The Supreme Happiness of Life',Ye,'Love',cs='The supreme happiness of life',ce='blind man possesses',hs='The supreme happiness',he='spite of one’s self'),
lm('To love, or to have loved,—this suffices','To Love, or to Have Loved',Ye,'Love'),
nd('Three hundred and forty-eight years, six months, and nineteen days ago','All the Bells',Su,'Art'),
mb('We must not touch our idols','We Must Not Touch Our Idols',Me,'Love',hs='We must not touch',he='to our fingers'),
mb('conversation was commonplace as a street pavement','Commonplace as a Street Pavement',DH,'Love',hs='Charles’s conversation',he='laughter, or thought'),
eg('There are houses in certain provincial towns','Houses in Certain Provincial Towns',Me,'Earth',hs='There are houses',he='desolation of ruins'),
sz('Hatred is increased by being reciprocated','Hatred Is Increased by Being Reciprocated',Re,'Love',cs='Hatred is increased'),
kt('Two things fill the mind with ever new','The Starry Heavens Above',Su,'God',ce='consciousness of my existence',hs='Two things fill the mind',he='moral law within'),
pa('no evil can happen to a good man','No Evil Can Happen to a Good Man',Re,'Death',ce='neglected by the gods',hs='Wherefore, O judges',he='after death'),
vc('He then asked who was that fine man','To Encourage the Others',DH,'War',np=5,bare=1,hs='There is no doubt of it',he='encourage the others'),
vc('"I know also," said Candide','We Must Cultivate Our Garden',Re,'Earth',np=7,hook='"I know also," said Candide, "that we must cultivate our garden."'),
rc('I have entered upon a performance which is without example','A Performance Without Example',Re,'Art',cs='I have entered upon',hs='I have entered upon',he='shall be myself'),
re_('God makes all things good; man meddles with them','Man Meddles with Them',Fu,'Earth',ce='not even man himself',hs='God makes all things good',he='they become evil'),
re_('I hate books; they only teach us to talk','I Hate Books',DH,'Art',hs='I hate books',he='know nothing about'),
re_('Childhood has its own ways of seeing','Young Doctors and Old Children',Re,'Love',hs='Nature would have them children',he='before they are men'),
gw('How happy I am that I am gone','How Happy I Am That I Am Gone',Ye,'Love',ce='I know you will forgive me',hs='How happy I am',he='heart of man'),
tg('It was a glorious July day','A Glorious July Day',Su,'Earth',ce='rises the mighty orb',hs='It was a glorious July day',he='fine weather'),
hb('From the time we entered the torrid zone','An Unknown Firmament',Su,'Earth',ce='aspect of an unknown firmament',hs='Nothing awakens in the traveller',he='unknown firmament'),
mp_('Great Princes, Emperors, and Kings, Dukes and Marquises','Take This Book',Su,'Earth',hs='And we shall set down',he='heard as heard only'),
bg('The use of the Queen, in a dignified capacity, is incalculable','The Use of the Queen',DH,'War',hs='The use of the Queen',he='is incalculable'),
bg('royalty is a government in which the attention of the nation','One Person Doing Interesting Actions',DH,'War',hs='To state the matter shortly',he='interesting actions'),
dw('The uplift of women is','The Uplift of Women',Re,'War',hs='The uplift of women',he='modern cause'),
mc_('as civilisation advances, poetry almost necessarily declines','As Civilisation Advances, Poetry Declines',Me,'Art',hs='We think that',he='necessarily declines'),
pa('I am that gadfly which God','The Gadfly',DH,'War',cs='I am that gadfly',ce='advise you to spare me',hs='I am that gadfly',he='reproaching you'),
jj('New York City is the most fatally fascinating','A Great Witch at the Gate',Dr,'Earth',cs='New York City is the most',hs='New York City is the most',he='go no farther'),
hb('We saw distinctly for the first time the Southern Cross','The Southern Cross',Su,'Earth',hs='If a traveller may be permitted',he='early youth'),
ml('The history of a man’s soul','The History of a Man’s Soul',Me,'Art',hs='The history of a man',he='whole people'),
]
# ---- verse
ANP='The Book of American Negro Poetry'
def np_(name,reg,fame,med='Poem'): return mk(11986,ANP,"The Book of American Negro Poetry, chosen and edited by James Weldon Johnson (Harcourt, Brace and Company; the file prints 1922), so the card says by 1922.",P_(name,reg,AMR,fame,med),1922,date='By 1922')
jw=np_('James Weldon Johnson','United States',60,'Sermon in verse'); co=np_('James D. Corrothers','United States (Michigan)',42); br=np_('William Stanley Braithwaite','United States (Boston)',45)
lh=np_('Leslie Pinckney Hill','United States (Virginia / Pennsylvania)',40); rd=np_('Ray G. Dandridge','United States (Cincinnati)',38); fj=np_('Fenton Johnson','United States (Chicago)',48)
gj=np_('Georgia Douglas Johnson','United States (Atlanta / Washington)',50); jc=np_('Joseph S. Cotter Jr.','United States (Louisville)',42); rj=np_('Roscoe C. Jamison','United States',38)
jf=np_('Jessie Redmon Fauset','United States (Philadelphia / New York)',50); asp=np_('Anne Spencer','United States (Virginia)',50); lw=np_('Lucian B. Watkins','United States (Virginia)',38)
pw_=mk(409,'Poems on Various Subjects, Religious and Moral',"Poems on Various Subjects, Religious and Moral (London, 1773; the file prints the book's attestation and letters dated Boston, 1773), in the book's own spelling.",P_('Phillis Wheatley','United States (Boston)',AMR,62),1773)
fh=mk(679,'Poems',"Poems, by Frances E. W. Harper (the file prints 'First Published 1895').",P_('Frances Ellen Watkins Harper','United States',AMR,56),1895)
E1+=[
br('I kissed a kiss in youth',"At a dead man's door.",'Scintilla',Me,'Love',hl=4),
br('Heart free, hand free,','Beauty, beauty, beauty!','Sic Vita',Ye,'Earth',hl=4),
lh('Wherefore this busy labor without rest?','The South will wear eternally a stain.','Tuskegee',Re,'War',hl=2),
lh('Lord, who am I to teach the way','The teacher leaning hard on Thee.','The Teacher',Re,'God',hl=3),
rd('Black brother, think you life so sweet','For something, ere in vain you die.','Time to Die',Fu,'War',hl=2),
fj('We are children of the sun,','Liberty! Fraternity!','Children of the Sun',Su,'War',pen=3,hl=3),
gj('The dew is on the grasses, dear,','But nevermore the May!','Youth',Me,'Love',hl=4),
gj('Would I might mend the fabric of my youth','Ere time has brushed cold fingers thru my hair!','Welt',Me,'Death',hl=2),
jc('As I lie in bed,','O God, give me words to make my dream-children live.','A Prayer',Ye,'Art',hlast=1),
jc('Brother, come!','And, brother, what shall you say?','And What Shall You Say?',Fu,'War',hl=3),
jc('On the dusty earth-drum','Calling life anew.','Rain Music',Su,'Earth',hl=4),
rj('These truly are the Brave,','That those who mock might find a better way!','The Negro Soldiers',Su,'War',hl=3),
jf('If this is peace, this dead and leaden thing,',"Than passion's death!",'Dead Fires',Me,'Love',hl=2),
asp('Garden of Shushan!','I, thy King, so say!','Before the Feast of Shushan',Ye,'Love',hl=3),
asp('Gay little Girl-of-the-Diving-Tank,','I implore Neptune to claim his child to-day!','At the Carnival',Ye,'Earth',hl=2),
asp('We trekked into a far country,','Stole my morning song!','Translation',Ye,'Love',hl=4),
asp('Ah, how poets sing and die!','Ah, how poets sing and die!','Dunbar',Me,'Art',pen=2,hl=4),
lw('Out in the Night thou art the sun','Out in the Night!','Star of Ethiopia',Su,'War',pex=1,hl=2),
pw_("'TWAS mercy brought me from my Pagan land,","May be refin'd, and join th' angelic train.",'On Being Brought from Africa to America',Re,'God',hl=2),
pw_("TO show the lab'ring bosom's deep intent,",'Now seals the fair creation from my sight.','To S. M., a Young African Painter, on Seeing His Works',Su,'Art',hl=2),
fh('Let me make the songs for the people,','Girdle the world with peace.','Songs for the People',Re,'Art',dl=r'SONGS FOR THE PEOPLE\.',join=[2],hl=4,ex2=' A page heading the file prints inside the poem is left out.'),
]
