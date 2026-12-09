def W(n): return f"per Wikipedia's article on {n}"
def pr(gid,book,ex,meta,date,y,pre=''):
    def f(a,t,mood,shelf,**k):
        return G(gid,f'{book}, Project Gutenberg #{gid}',a=a,title=(pre+t) if pre else t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date=k.pop('date',date),y=k.pop('y',y),ex=ex+k.pop('ex2',''),**{**meta,**k})
    return f
TP=M('Thomas Paine','United States (Philadelphia)','Americas',60,'Prose','Pamphlet')
EB=M('Edmund Burke','England / Ireland','Europe',58,'Prose','Pamphlet')
AT=M('Alexis de Tocqueville','France / United States','Europe',58,'Prose','Treatise','Henry Reeve')
JM=M('James Madison','United States (New York)','Americas',58,'Prose','Essay')
AH=M('Alexander Hamilton','United States (New York)','Americas',58,'Prose','Essay')
WJ=M('William James','United States (Cambridge, Massachusetts)','Americas',56,'Prose','Lecture')
WM=M('William Morris','England','Europe',55,'Prose','Lecture')
FN=M('Florence Nightingale','England (London)','Europe',58,'Prose','Handbook')
RA=M('Roald Amundsen','Antarctica','Europe',52,'Prose','Travel writing','A. G. Chater')
MT=M('Mark Twain','United States','Americas',60,'Prose','Travel writing')
MT2=M('Mark Twain','United States (the Mississippi)','Americas',60,'Prose','Memoir')
EGB=M('Edward Gibbon','England','Europe',58,'Prose','History')
PL=M('Plutarch','Greece (Chaeronea)','Europe',58,'Prose','Biography')
NM=M('Niccolò Machiavelli','Italy (Florence)','Europe',60,'Prose','Treatise','W. K. Marriott')
DB=M('W. E. B. Du Bois','United States','Americas',60,'Prose','Essay')
FD=M('Frederick Douglass','United States (Maryland)','Americas',60,'Prose','Memoir')
HJ=M('Harriet Jacobs','United States (North Carolina)','Americas',55,'Prose','Memoir')
CE=M('Charles A. Eastman (Ohiyesa)','United States (Dakota)','Oceania & Indigenous Americas',50,'Prose','Essay')
ZS=M('Zitkala-Ša','United States (Yankton Dakota)','Oceania & Indigenous Americas',52,'Prose','Memoir')
AC=M('Anna Julia Cooper','United States','Americas',50,'Prose','Essay')
OK=M('Okakura Kakuzō','Japan','East & Inner Asia',56,'Prose','Essay')
RT=M('Rabindranath Tagore','India (Bengal)','Near East & South Asia',58,'Prose','Aphorism','Rabindranath Tagore')
LT=M('Leo Tolstoy','Russia','Europe',58,'Prose','Essay','Aylmer Maude')
RS=M('Robert Falcon Scott','Antarctica','Europe',58,'Prose','Diary')
LB=M('Ludwig van Beethoven','Austria (Heiligenstadt)','Europe',60,'Prose','Letter','Lady Wallace')
GS=M('George Santayana','United States','Americas',52,'Prose','Treatise')
BR=M('Bertrand Russell','England','Europe',56,'Prose','Essay')
MFU=M('Margaret Fuller','United States','Americas',52,'Prose','Essay')
MW=M('Mary Wollstonecraft','England (London)','Europe',58,'Prose','Treatise')
TC=M('Thucydides','Greece (Athens)','Europe',58,'Prose','History','Richard Crawley')
VO=M('Voltaire','France / England','Europe',58,'Prose','Letter')
cs_=pr(147,'Common Sense',f"Common Sense (Philadelphia, 1776; {W('the pamphlet')}), Project Gutenberg #147, in the pamphlet's own spelling.",TP,'1776',1776,'Common Sense — ')
cr=pr(3741,'The Writings of Thomas Paine, vol. I',"The American Crisis, No. I, which the editor's note in the file says was printed in the Pennsylvania Journal on December 19, 1776; from Moncure Conway's edition of The Writings of Thomas Paine, vol. I, Project Gutenberg #3741.",TP,'1776',1776,'The Crisis — ')
bu=pr(15679,'The Works of the Right Honourable Edmund Burke, vol. III',f"Reflections on the Revolution in France (1790; {W('the book')}), as printed in The Works of the Right Honourable Edmund Burke, vol. III, Project Gutenberg #15679.",EB,'1790',1790,'Reflections on the Revolution in France — ')
t1=pr(815,'Democracy in America, vol. 1',f"Democracy in America, volume 1 (De la démocratie en Amérique, 1835; {W('the book')}) in Henry Reeve's translation, as the file credits it, Project Gutenberg #815.",AT,'1835',1835,'Democracy in America — ')
t2=pr(816,'Democracy in America, vol. 2',f"Democracy in America, volume 2 (1840; {W('the book')}) in Henry Reeve's translation, as the file credits it, Project Gutenberg #816.",AT,'1840',1840,'Democracy in America — ')
def fed(n,meta,date,who): return pr(1404,'The Federalist Papers',f"The Federalist No. {n} ({date}; per Wikipedia's article on Federalist No. {n}), which the file heads with {who}'s name, Project Gutenberg #1404.",meta,date[-4:],int(date[-4:]),f'The Federalist No. {n} — ')
f51=fed(51,JM,'February 6, 1788','Madison'); f10=fed(10,JM,'November 1787','Madison'); f1=fed(1,AH,'October 27, 1787','Hamilton'); f15=fed(15,AH,'December 1, 1787','Hamilton')
pg=pr(5116,'Pragmatism: A New Name for Some Old Ways of Thinking',"Pragmatism: A New Name for Some Old Ways of Thinking (lectures given in Boston and New York in 1906 and 1907; the file's preface is dated April 1907), Project Gutenberg #5116.",WJ,'1907',1907,'Pragmatism — ')
tt=pr(16287,'Talks to Teachers on Psychology; and to Students on Some of Life’s Ideals',"Talks to Teachers on Psychology (the file prints Copyright 1899, 1900 and a preface dated March 1899), Project Gutenberg #16287. Italics marks dropped.",WJ,'1899',1899,'Talks to Teachers — ')
mo=pr(3773,'Hopes and Fears for Art',"Hopes and Fears for Art, lectures of 1878 to 1881 (the file, transcribed from the 1919 Longmans edition, prints the first edition as Ellis & White, 1882), Project Gutenberg #3773.",WM,'1882',1882,'Hopes and Fears for Art — ')
nn=pr(12439,'Notes on Nursing: What It Is, and What It Is Not',f"Notes on Nursing: What It Is, and What It Is Not (first published 1859; {W('the book')}; the file is a later printing), Project Gutenberg #12439. Sidenotes and italics marks dropped.",FN,'1859',1859,'Notes on Nursing — ')
am=pr(4229,'The South Pole',"The South Pole: An Account of the Norwegian Antarctic Expedition in the Fram, 1910–1912, translated from the Norwegian by A. G. Chater (the file's preface is dated August 15, 1912), Project Gutenberg #4229.",RA,'1912',1912,'The South Pole — ')
ia=pr(3176,'The Innocents Abroad',f"The Innocents Abroad (1869; {W('the book')}), Project Gutenberg #3176.",MT,'1869',1869,'The Innocents Abroad — ')
lm=pr(245,'Life on the Mississippi',f"Life on the Mississippi (1883; {W('the book')}), Project Gutenberg #245.",MT2,'1883',1883,'Life on the Mississippi — ')
gb=pr(25717,'The History of the Decline and Fall of the Roman Empire',f"The History of the Decline and Fall of the Roman Empire, volume I (1776; {W('the History')}), Project Gutenberg #25717. Footnote numbers dropped.",EGB,'1776',1776,'The Decline and Fall of the Roman Empire — ')
pl=pr(674,'Plutarch’s Lives',f"Plutarch's Parallel Lives (early 2nd century; {W('the Parallel Lives')}) in the translation known as Dryden's, in the revision Project Gutenberg's catalogue credits to Arthur Hugh Clough; the file itself names no translator. Project Gutenberg #674.",PL,'Early 2nd century',110)
ma=pr(1232,'The Prince',f"The Prince (Il Principe, printed 1532; {W('The Prince')}) in W. K. Marriott's translation, as the file credits it, Project Gutenberg #1232.",NM,'1532',1532,'The Prince — ')
du=pr(408,'The Souls of Black Folk',f"The Souls of Black Folk (Chicago: A. C. McClurg, 1903; {W('the book')}), Project Gutenberg #408.",DB,'1903',1903,'The Souls of Black Folk — ')
fd=pr(23,'Narrative of the Life of Frederick Douglass, an American Slave',"Narrative of the Life of Frederick Douglass, an American Slave (Boston: Anti-Slavery Office; the file prints 1845), Project Gutenberg #23.",FD,'1845',1845,'Narrative of the Life — ')
hj=pr(11030,'Incidents in the Life of a Slave Girl, Written by Herself',f"Incidents in the Life of a Slave Girl, Written by Herself (Boston, 1861; {W('the book')}), published under the name Linda Brent, Project Gutenberg #11030.",HJ,'1861',1861,'Incidents in the Life of a Slave Girl — ')
ce=pr(340,'The Soul of the Indian: An Interpretation',f"The Soul of the Indian: An Interpretation (Boston: Houghton, 1911; {W('Eastman')}), Project Gutenberg #340.",CE,'1911',1911,'The Soul of the Indian — ')
zs=pr(10376,'American Indian Stories',"American Indian Stories (Washington: Hayworth; the file prints 1921), Project Gutenberg #10376.",ZS,'1921',1921)
ac=pr(61741,'A Voice from the South',"A Voice from the South, by a Black Woman of the South (Xenia, Ohio: Aldine; the file prints 1892), Project Gutenberg #61741. Capitals as the book prints them.",AC,'1892',1892,'A Voice from the South — ')
ok=pr(769,'The Book of Tea',f"The Book of Tea (New York, 1906; {W('the book')}), written in English, Project Gutenberg #769.",OK,'1906',1906,'The Book of Tea — ')
sb=pr(6524,'Stray Birds',"Stray Birds, translated from Bengali into English by the author (New York: Macmillan, 1916, as the file prints), Project Gutenberg #6524. The book numbers its sayings; the number is left off the text.",RT,'1916',1916,'Stray Birds, ')
wa=pr(64908,'What Is Art?',f"What Is Art? (1898; {W('the book')}) in Aylmer Maude's translation from the original manuscript, as the file credits it (the file is the 1904 printing), Project Gutenberg #64908. Italics marks dropped.",LT,'1898',1898,'What Is Art? — ')
sc=pr(11579,'Scott’s Last Expedition, vol. I',"Scott's Last Expedition, volume I, the journals of Captain R. F. Scott (London: Smith, Elder; the file prints 1913), Project Gutenberg #11579.",RS,'1912',1912,'Scott’s Last Expedition — ')
bv=pr(13065,'Beethoven’s Letters 1790–1826, vol. 1',"Beethoven's Letters 1790–1826, volume 1, translated by Lady Wallace from Ludwig Nohl's edition, as the file credits it, Project Gutenberg #13065. The letter, to his brothers, is known as the Heiligenstadt Testament (1802; per Wikipedia's article on it). Italics marks dropped.",LB,'1802',1802)
sa=pr(15000,'The Life of Reason',f"The Life of Reason: The Phases of Human Progress (five volumes, 1905–06; {W('the book')}), Project Gutenberg #15000.",GS,'1905',1905,'The Life of Reason — ')
rp=pr(5827,'The Problems of Philosophy',f"The Problems of Philosophy (1912; {W('the book')}), Project Gutenberg #5827.",BR,'1912',1912,'The Problems of Philosophy — ')
rf=pr(25447,'Mysticism and Logic and Other Essays',"A Free Man's Worship, which the file says was written in 1902 and first appeared in the Independent Review in December 1903; from Mysticism and Logic and Other Essays (the file prints December 1917 for that edition), Project Gutenberg #25447.",BR,'1903',1903,'A Free Man’s Worship — ')
rm=pr(25447,'Mysticism and Logic and Other Essays',"The Study of Mathematics, which the file says was written in 1902 and first appeared in the New Quarterly in November 1907; from Mysticism and Logic and Other Essays (the file prints December 1917 for that edition), Project Gutenberg #25447.",BR,'1907',1907,'The Study of Mathematics — ')
mf_=pr(8642,'Woman in the Nineteenth Century',f"Woman in the Nineteenth Century (1845; {W('the book')}), Project Gutenberg #8642.",MFU,'1845',1845,'Woman in the Nineteenth Century — ')
mw=pr(3420,'A Vindication of the Rights of Woman',f"A Vindication of the Rights of Woman (1792; {W('the book')}), Project Gutenberg #3420.",MW,'1792',1792,'A Vindication of the Rights of Woman — ')
tc=pr(7142,'The History of the Peloponnesian War',f"The History of the Peloponnesian War (5th century BCE) in Richard Crawley's translation (1874; both {W('the History')}), as the file credits it, Project Gutenberg #7142.",TC,'5th century BCE',-410,'The Peloponnesian War — ')
vo=pr(2445,'Letters on England',f"Letters on England (Letters Concerning the English Nation, London, 1733; {W('the Letters')}), from the 1894 Cassell edition, which names no translator, Project Gutenberg #2445.",VO,'1733',1733,'Letters on England — ')
Me,Su,Ye,Re,Dr,DH,Fu='Melancholy','Sublime','Yearning','Resolve','Dread','Dark Humor','Fury'
E1=[
cs_('Society in every state is a blessing','The Badge of Lost Innocence',Fu,'War',ce='bowers of paradise',hs='Government, like dress',he='bowers of paradise'),
cs_('Perhaps the sentiments contained in the following pages','Time Makes More Converts Than Reason',Re,'War',hs='a long habit of not thinking',he='being right'),
cs_('The cause of America is in a great measure','The Cause of All Mankind',Re,'War',ce='Power of feeling',hs='The cause of America',he='all mankind'),
cs_('I shall conclude these remarks, with the following','To Begin the World Over Again',Su,'War',cs='We have it in our power',hs='We have it in our power',he='over again'),
cr('Quitting this class of men','The Man That Can Smile in Trouble',Re,'War',cs='I love the man that can smile',ce='unto death',hs='I love the man',he='brave by reflection'),
bu('It is now sixteen or seventeen years since I saw the queen','The Age of Chivalry Is Gone',Me,'War',hs='But the age of chivalry is gone',he='extinguished forever'),
bu('Society is, indeed, a contract','Those Who Are to Be Born',Su,'God',ce='those who are to be born',hs='it becomes a partnership',he='to be born'),
bu('To observing men it must have appeared','The Little Platoon',Ye,'Love',cs='To be attached to the subdivision',ce='and to mankind',hs='To be attached',he='public affections'),
bu('This policy appears to me to be the result','Backward to Their Ancestors',Re,'War',cs='A spirit of innovation',ce='backward to their ancestors',hs='People will not look forward',he='their ancestors'),
bu('To tell you the truth, my dear Sir','Half a Dozen Grasshoppers Under a Fern',DH,'Earth',cs='Because half a dozen grasshoppers',hs='Because half a dozen',he='make the noise'),
t1('The authority of a king is purely physical','So Little True Independence of Mind',Dr,'War',ce='freedom of discussion as in America',hs='I know no country',he='as in America'),
t2('I seek to trace the novel features','An Immense and Tutelary Power',Dr,'War',cs='Above this race of men',hs='what remains, but to spare them',he='trouble of living'),
t2('At first sight there is something surprising','Restless in the Midst of Abundance',Me,'Earth',ce='to enjoy it',hs='He who has set his heart',he='to enjoy it'),
t2('Nothing, in my opinion, is more deserving','The Art of Associating Together',Re,'War',hs='If men are to remain civilized',he='is increased'),
f51('But the great security against a gradual concentration','If Men Were Angels',Re,'War',cs='Ambition must be made to counteract',hs='If men were angels',he='would be necessary'),
f10('It could never be more truly said than of the first remedy','What Air Is to Fire',Re,'War',hs='Liberty is to faction',he='instantly expires'),
f1('AFTER an unequivocal experience','Reflection and Choice',Re,'War',decap=1,hs='whether societies of men',he='accident and force'),
f15('There was a time when we were told that breaches','Why Has Government Been Instituted at All?',DH,'War',cs='Why has government been instituted',hs='Why has government been instituted',he='without constraint'),
pg('I fully expect to see the pragmatist view of truth','The Classic Stages of a Theory’s Career',DH,'Art',ce='discovered it',hs='First, you know',he='discovered it'),
tt('To quote my earlier book directly','Our Ally Instead of Our Enemy',Re,'Art',cs='the great thing in all education',ce='express volitional deliberation',hs='There is no more miserable human being',he='but indecision'),
tt('A third maxim may be added','Seize the Very First Possible Opportunity',Re,'Art',cs='Seize the very first possible',hs='Seize the very first',he='aspire to gain'),
tt('To go back now to our general maxims','A Little Gratuitous Exercise Every Day',Re,'War',cs='Keep the faculty of effort alive',hs='Keep the faculty of effort',he='exercise every day'),
tt('All this kind of fact I fully allow','Nothing We Ever Do Is Wiped Out',Dr,'God',cs='The hell to be endured hereafter',hs='Nothing we ever do',he='wiped out'),
mo('Simplicity of life, begetting simplicity of taste','Simplicity of Life',Ye,'Art'),
mo('And are you contented that we should lose all this','This Simple, Harmless Beauty',Ye,'Earth'),
nn('Apprehension, uncertainty, waiting, expectation','Face to Face with His Enemy',Dr,'Death',hs='Apprehension, uncertainty',he='than any exertion'),
nn('Volumes are now written and spoken','The Effect of the Body on the Mind',Me,'Death',hs='how the very walls',he='haunt their beds'),
nn('I have seen, in fevers','A Nosegay of Wild Flowers',Ye,'Earth',hs='I remember (in my own case)',he='more rapid'),
nn('I use the word nursing for want of a better','For Want of a Better',Re,'Death',hs='It ought to signify',he='power to the patient'),
am('This description will, perhaps, open the eyes','Luck, People Call It',Re,'Earth',cs='Victory awaits him',ce='called bad luck',hs='Victory awaits him',he='people call it'),
am('At three in the afternoon a simultaneous','Here I Was at the South Pole',DH,'Earth',hs='The regions around the North Pole',he='be imagined'),
ia('I have no fault to find with the manner','Travel Is Fatal to Prejudice',Re,'Earth',cs='Travel is fatal',hs='Travel is fatal',he='narrow-mindedness'),
ia('We saw also an autograph letter of Lucrezia Borgia','They Spell It Vinci',DH,'Art',hs='They spell it Vinci',he='than they pronounce'),
lm('It turned out to be true. The face of the water','The Face of the Water',Su,'Earth',cs='The face of the water',hs='The face of the water',he='wonderful book'),
lm('In the space of one hundred and seventy-six years','Wholesale Returns of Conjecture',DH,'Earth',cs='There is something fascinating',hs='There is something fascinating',he='investment of fact'),
lm('WHEN I was a boy, there was but one permanent ambition','To Be a Steamboatman',Ye,'Earth',decap=1,drop=' {footnote [1. Hannibal, Missouri]}',ce='only transient',hs='That was',he='steamboatman',ex2=' The file’s footnote naming the village (Hannibal, Missouri) is left out.'),
gb('I. The policy of the emperors and the senate','Equally True, Equally False, Equally Useful',DH,'God',cs='The various modes of worship',ce='equally useful',hs='The various modes of worship',he='equally useful'),
gb('If a man were called to fix the period','The Most Happy and Prosperous',Su,'War',ce='accession of Commodus',hs='If a man were called',he='accession of Commodus'),
gb('Titus Antoninus Pius has been justly denominated','The Crimes, Follies, and Misfortunes of Mankind',DH,'War',cs='His reign is marked',ce='misfortunes of mankind',hs='His reign is marked',he='misfortunes of mankind'),
pl('It being my purpose to write the lives of Alexander','Life of Alexander — Not Histories, but Lives',Re,'Art',cs='It must be borne in mind',hs='sometimes a matter of less moment',he='battles whatsoever'),
pl('There were not about him at that time above three hundred horse','Life of Caesar — The Die Is Cast',Re,'War',cs='When he came to the river Rubicon',ce='he took the river',hs='At last, in a sort of passion',he='he took the river'),
ma('Upon this a question arises','Feared or Loved',Dr,'War',ce='either must be dispensed with',hs='it is much safer',he='must be dispensed with'),
ma('It is necessary, therefore, if we desire to discuss this matter thoroughly','Armed Prophets',Dr,'War',cs='Hence it is that all armed prophets',hs='Hence it is',he='have been destroyed'),
ma('It remains now to see what ought to be the rules of conduct','How One Lives and How One Ought to Live',DH,'War',cs='But, it being my intention',hs='how one lives is so far distant',he='his preservation'),
ma('Those who by valorous ways become princes','A New Order of Things',Re,'War',cs='And it ought to be remembered',ce='do well under the new',hs='there is nothing more difficult',he='order of things'),
du('Your country? How came it yours?','Your Country? How Came It Yours?',Fu,'War',hs='Your country?',he='we were here'),
du('Hear my cry, O God the Reader','The After-Thought',Ye,'God',np=2,hs='Hear my cry',he='world wilderness'),
fd('I have often been utterly astonished','Slaves Sing Most When They Are Most Unhappy',Me,'War',hs='Slaves sing most',he='most unhappy'),
fd('Very soon after I went to live with Mr. and Mrs. Auld','The Pathway from Slavery to Freedom',Re,'War',cs='These words sank deep into my heart',ce='to learn how to read',hs='From that moment',he='slavery to freedom'),
hj('Reader, my story ends with freedom','My Story Ends with Freedom',Re,'War',hs='Reader, my story ends',he='with marriage'),
hj('When they told me my new-born babe was a girl','Far More Terrible for Women',Me,'War',hs='Slavery is terrible for men',he='terrible for women'),
hj('Reader, be assured this narrative is no fiction','This Narrative Is No Fiction',Re,'War',hs='Reader, be assured',he='no fiction'),
ce('In the life of the Indian there was only one inevitable duty','The Great Silence',Su,'God',hs='Each soul must meet',he='Great Silence alone'),
ce('Whenever, in the course of the daily hunt','All Days Are God’s',Su,'God',hs='He sees no need',he="all days are God's"),
ce('The first American mingled with his pride','Silence Is the Absolute Poise',Re,'God',cs='He believes profoundly in silence',hs='Silence is the absolute poise',he='body, mind, and spirit'),
zs('Having gone many paces ahead I stopped','Impressions of an Indian Childhood — The Fire Within',Su,'Earth',hs='It was as if I were the activity',he='work upon'),
zs("For the white man's papers I had given up my faith",'An Indian Teacher Among Indians — For the White Man’s Papers',Me,'War',hs="For the white man's papers",he='Great Spirit'),
ac('Only the BLACK WOMAN can say','When and Where I Enter',Re,'War',ce='enters with me',hs='Only the BLACK WOMAN',he='enters with me'),
ac('The cause of freedom is not the cause of a race','The Cause of Human Kind',Re,'War',ce='birthright of humanity',hs='The cause of freedom',he='birthright of humanity'),
ok('Tea began as a medicine and grew into a beverage','A Worship of the Imperfect',Su,'Art',hs='It is essentially a worship',he='know as life'),
ok('The heaven of modern humanity is indeed shattered','Let Us Have a Sip of Tea',Ye,'Art',cs='Meanwhile, let us have a sip of tea',hs='Let us dream of evanescence',he='foolishness of things'),
ok('He only who has lived with the beautiful','Die Beautifully',Su,'Death',hs='He only who has lived',he='die beautifully'),
ok('Why were the flowers born so beautiful','Why Were the Flowers Born So Beautiful',Me,'Earth',hs='Why were the flowers',he='so hapless'),
ok('Those who cannot feel the littleness of great things','The Art of Life',DH,'War',ce='our Art of Life',hs='He was wont to regard Japan',he='Manchurian battlefields'),
ok('The Taoists claimed that the comedy of life','The Vacuum',Su,'God',cs='He claimed that only in vacuum',hs='The whole can always',he='dominate the part'),
sb('The bird wishes it were a cloud','35',Ye,'Earth',cs='The bird wishes'),
sb('The fish in the water is silent','43',Su,'Earth',cs='The fish in the water'),
sb('Every child comes with the message','77',Su,'God',cs='Every child comes'),
sb('Let me think that there is one among those stars','142',Ye,'God',cs='Let me think'),
sb('A mind all logic is like a knife all blade','193',Re,'Art',cs='A mind all logic'),
wa('To evoke in oneself a feeling one has once experienced','The Activity of Art',Re,'Art',np=2,hs='Art is a human activity',he='also experience them'),
wa('Art is not, as the metaphysicians say','A Means of Union Among Men',Re,'Art',hs='it is a means of union',he='of humanity'),
wa('The business of art lies just in this','The Business of Art',Re,'Art',hs='The business of art',he='inaccessible'),
sc('We started at 7.30, none of us having slept much','The Pole — Great God! This Is an Awful Place',Dr,'Earth',cs='Great God! this is an awful place',hs='Great God!',he='reward of priority'),
sc('_Tuesday, January_ 16.--Camp 68','The Worst Has Happened',Dr,'Earth',cs='The worst has happened',ce='All the day dreams must go',hs='The worst has happened',he='nearly the worst'),
bv('Oh! ye who think or declare me to be hostile','The Heiligenstadt Testament — How Unjust You Are',Me,'Art',hs='Oh! ye who think',he='appears thus to you'),
sa('Progress, far from consisting in change','Progress Depends on Retentiveness',Re,'War',ce='condemned to repeat it',hs='Progress, far from',he='on retentiveness'),
sa('The after-effects of Hebraism','Fanaticism',DH,'God',cs='Fanaticism consists'),
rp('Thus, to sum up our discussion of the value of philosophy','The Value of Philosophy',Su,'Art',cs='Philosophy is to be studied',hs='Philosophy is to be studied',he='questions themselves'),
rp('The value of philosophy is, in fact, to be sought','No Tincture of Philosophy',Re,'Art',cs='The man who has no tincture',ce='contemptuously rejected',hs='To such a man',he='contemptuously rejected'),
rf('Brief and powerless is Man','Brief and Powerless Is Man’s Life',Dr,'Death',hs='Brief and powerless',he='pitiless and dark'),
rf('Such, in outline, but even more purposeless','Unyielding Despair',Dr,'God',cs='That Man is the product',hs='Only within the scaffolding',he='safely built'),
rm('Mathematics, rightly viewed','A Beauty Cold and Austere',Su,'Art',ce='as surely as in poetry',hs='a beauty cold and austere',he='like that of sculpture'),
mf_('But if you ask me what offices they may fill','Let Them Be Sea-Captains',Re,'War',hs='But if you ask me',he='if you will'),
mf_('Male and female represent the two sides','No Wholly Masculine Man',Re,'Love',hs='There is no wholly masculine man',he='feminine woman'),
mw('How grossly do they insult us','Gentle, Domestic Brutes',Fu,'War',ce='governs by obeying',hs='How grossly',he='domestic brutes'),
mw('Still, highly as I respect marriage','Justice, Not Charity',Fu,'War',cs='Asylums and Magdalens',hs='It is justice',he='in the world'),
tc('With reference to the speeches in this history','A Possession for All Time',Re,'Art',cs='The absence of romance in my history',hs='I have written my work',he='for all time'),
tc('So bloody was the march of the revolution','Words Had to Change Their Ordinary Meaning',Dr,'War',cs='Words had to change',ce='inaptness to act on any',hs='Words had to change',he='given them'),
vo('Take a view of the Royal Exchange in London','The Royal Exchange',DH,'God',np=2,hs='If one religion only',he='happy and in peace'),
]
