CHX="The Cynic's Breviary: Maxims and Anecdotes from Nicolas de Chamfort, selected and translated by William G. Hutchison (London: Elkin Mathews, 1902), Project Gutenberg #69632; the translator's preface says it is the first English translation of any of Chamfort's writing. Chamfort died in 1794 and his maxims were first collected in Ginguené's edition of 1795 (per Wikipedia); dated before 1794. The opening word or words, set in capitals, are given in ordinary case."
THX="The Characters of Theophrastus, translated by Charles E. Bennett and William A. Hammond (Longmans, Green, 1902), Project Gutenberg #58242. The translators' note says the Characters were probably written in 319 B.C. The whole character; the translators' footnotes and their numbers left off."
COX="Specimens of the Table Talk of Samuel Taylor Coleridge, taken down by Henry Nelson Coleridge and published in 1835 (per Wikipedia's article on him); this file the 1837 London edition (John Murray), Project Gutenberg #8489. Dated by the entry's own date heading."
NTX="The Twilight of the Idols, translated by Anthony M. Ludovici (Complete Works, ed. Oscar Levy, vol. 16, T. N. Foulis, 1911), Project Gutenberg #52263; written in 1888 and published in 1889 (per Wikipedia). From the Maxims and Missiles; the edition's section number left off."
JRX="The Works of Samuel Johnson in nine volumes (Oxford, 1825), vol. 2, The Rambler, Project Gutenberg #43656. Dated by the paper's own heading."
JIX="The Works of Samuel Johnson in nine volumes (Oxford, 1825), vol. 4, The Adventurer and The Idler, Project Gutenberg #12050. Dated by the paper's own heading."
XEX="The Memorable Thoughts of Socrates, Xenophon's Memorabilia in Edward Bysshe's translation (first published 1712; this text the revised edition of 1722 as reprinted by Cassell, 1888), Project Gutenberg #17490. From Book III, chapter XIII, Several Apophthegms of Socrates; the edition's item number left off. The Memorabilia was probably completed after 371 BC (per Wikipedia)."
HSX="The Spirit of the Age; or, Contemporary Portraits, published in London on 11 January 1825 (per Wikipedia), Project Gutenberg #11068."
CIX="Treatises on Friendship and Old Age, translated by E. S. Shuckburgh, Project Gutenberg #2808 (the text of the Harvard Classics, vol. 9, 1909). Cicero wrote both in 44 BC; the section number left off."
THJ="The Journal of Henry David Thoreau, vol. I, 1837–1846, edited by Bradford Torrey (Writings, vol. 7, Houghton Mifflin, 1906), Project Gutenberg #57393. Dated by the entry's own date heading; the year from the edition's running dates."
MX="Meditations, translated by George Long (Project Gutenberg #15877), the translation the site's other Long cards use. Book and section numbers are the edition's; the section number removed from the text."
PX="Pascal's Pensées, translated by W. F. Trotter (Project Gutenberg #18269), the translation the site already uses for Pascal; published in the Harvard Classics, vol. 48 (1910). The fragment number is the edition's."
LLX="The Best Letters of Charles Lamb, edited by Edward Gilpin Johnson (Chicago: A. C. McClurg, 1892), Project Gutenberg #10125. Letter XXXV, to Wordsworth, dated January 30, 1801 in the edition."
WAX="Horace Walpole and His World: Select Passages from His Letters, edited by L. B. Seeley (1884), Project Gutenberg #53519. From a letter to Sir Horace Mann written days after Lord Clive's death in November 1774, as the passage itself shows; the editor's opening quotation mark left off."
CHS='The Cynic\'s Breviary (Chamfort, tr. Hutchison), Project Gutenberg #69632'
THS='The Characters of Theophrastus (tr. Bennett and Hammond), Project Gutenberg #58242'
COS='Specimens of the Table Talk of S. T. Coleridge, Project Gutenberg #8489'
NTS='The Twilight of the Idols (tr. Ludovici), Project Gutenberg #52263'
MAS="Thoughts of Marcus Aurelius Antoninus, tr. George Long, Project Gutenberg #15877"
PAS="Pascal's Pensées, tr. W. F. Trotter, Project Gutenberg #18269"
def cf(a,t,mood,shelf,hook=None,**k): return G(69632,CHS,a=a,title=f'Maxims — {t}',shelf=shelf,mood=mood,hook=hook,date='Before 1794; English 1902',y=1794,ex=CHX,decap=1,**CH,**k)
def th(a,np,t,mood,shelf,hook): return G(58242,THS,a=a,np=np,title=f'The Characters — {t}',shelf=shelf,mood=mood,hook=hook,date='c. 319 BCE; English 1902',y=-319,ex=THX,**TH)
def co(a,dt,y,t,mood,shelf,hook=None,**k): return G(8489,COS,a=a,title=f'Table Talk, {dt} — {t}',shelf=shelf,mood=mood,hook=hook,date=f'{dt}; printed 1835',y=y,ex=COX,**CO,**k)
def nt(a,t,mood,shelf,hook=None): return G(52263,NTS,a=a,title=f'The Twilight of the Idols — {t}',shelf=shelf,mood=mood,hook=hook,date='1889; English 1911',y=1889,ex=NTX,**NT)
def ma(a,b,t,mood,shelf,hook=None): return G(15877,MAS,a=a,title=f'Meditations — {t} ({b})',shelf=shelf,mood=mood,hook=hook,date='c. 170–180',y=175,ex=MX,**MA)
def pa(a,n,t,mood,shelf,hook=None,**k): return G(18269,PAS,a=a,title=f'Pensées — {t} ({n})',shelf=shelf,mood=mood,hook=hook,date='1670',y=1670,ex=PX,**PA,**k)
def tj(a,dt,y,t,mood,shelf,hook=None,**k): return G(57393,'The Journal of Henry David Thoreau, vol. I, Project Gutenberg #57393',a=a,title=f'Journal, {dt} — {t}',shelf=shelf,mood=mood,hook=hook,date=dt,y=y,ex=THJ,**TJ,**k)

E1=[
cf('Nature has not said to me','Be Independent','Resolve','Earth'),
cf('Celebrity: the advantage','Celebrity','Dark Humor','Art'),
cf('Hope is but a charlatan','Hope Is but a Charlatan','Melancholy','Death','Hope is but a charlatan that ceases not to deceive us.'),
cf('Madame de Rochefort was asked if she were anxious','Too Like the Past','Dark Humor','Death'),
cf('It is when their age of passions is past','After the Eruption','Sublime','Art'),
cf('Society is composed of two great classes','Dinners and Appetite','Dark Humor','War'),
cf('Paris is a city of gaieties','Paris','Melancholy','Death'),
cf('Love resembles epidemic diseases','Love Resembles Epidemic Diseases','Dark Humor','Love'),
th('Superstition is a crouching fear',5,'The Superstitious Man','Dread','God','Superstition is a crouching fear of unseen powers.'),
th('Garrulity is incessant heedless talk',1,'The Garrulous Man','Dark Humor','Art','unless you refuse to listen, he never stops.'),
th('Cowardice is a certain shrinking',3,'The Coward','Dark Humor','War','Cowardice is a certain shrinking of the heart.'),
th('Tactlessness is the faculty',3,'The Tactless Man','Dark Humor','Love','Tactlessness is the faculty of hitting a moment that is unpleasant to the persons concerned.'),
th('Newsmaking is the concoction',3,'The Newsmonger','Dark Humor','War','Newsmaking is the concoction of false stories of what people say and do, at the gossip’s caprice.'),
th('Flattery is a cringing sort',4,'The Flatterer','Dark Humor','Art','Flattery is a cringing sort of conduct that aims to promote the advantage of the flatterer.'),
th('Bragging is pretending',4,'The Braggart','Dark Humor','Art','Bragging is pretending to have excellences that one does not really possess.'),
th('The late learner has a fondness',3,'The Late Learner','Dark Humor','Art','He commits whole passages of poetry to memory when sixty years of age'),
co('A man of maxims only','June 24, 1827',1827,'A Man of Maxims Only','Dark Humor','Art'),
co('I wish our clever young poets','July 12, 1827',1827,'The Best Words in the Best Order','Resolve','Art','prose = words in their best order;—poetry = the best words in the best order.'),
co('Painting is the intermediate','August 30, 1827',1827,'Painting','Sublime','Art'),
co('I never had, and never could feel','April 19, 1830',1830,'No Horror at Death','Resolve','Death'),
co('Good and bad men are each less so','April 19, 1830',1830,'Good and Bad Men','Resolve','God'),
co('The result of my system will be','April 30, 1830',1830,'The Devil in a Strait Waistcoat','Dark Humor','God','so far from the world being a goddess in petticoats, it is rather the Devil in a strait waistcoat.'),
co('Truth is a good dog','June 7, 1830',1830,'Truth Is a Good Dog','Dark Humor','Art'),
co('In politics, what begins in fear','October 5, 1830',1830,'What Begins in Fear','Dread','War'),
]
E2=[
nt('Idleness is the parent of all psychology','Idleness','Dark Humor','Art'),
nt('Even the pluckiest among us','The Courage of What He Knows','Resolve','Art'),
nt('Which is it? Is man only a blunder','A Blunder of God','Dark Humor','God'),
nt('By seeking the beginnings of things','The Historian Believes Backwards','Dark Humor','Art'),
nt('I distrust all systematisers','The Will to a System','Resolve','Art'),
nt('On ne peut penser et écrire','Thoughts That Come by Walking','Resolve','Earth','Only those thoughts that come by walking have any value.'),
nt('Can a donkey be tragic','Can a Donkey Be Tragic?','Dark Humor','Art'),
nt('The formula of my happiness','The Formula of My Happiness','Resolve','Art'),
G(43656,'The Rambler, Project Gutenberg #43656',a='The end therefore which at present calls forth',title='The Rambler, No. 2 — From Hope to Hope',shelf='Death',mood='Yearning',hook='The natural flights of the human mind are not from pleasure to pleasure, but from hope to hope.',date='March 24, 1750',y=1750,ex=JRX+' The heading prints the date in the old style, 1749-50.',**SJ),
G(43656,'The Rambler, Project Gutenberg #43656',a='Curiosity is one of the permanent',title='The Rambler, No. 103 — Curiosity',shelf='Art',mood='Resolve',hook='Curiosity is one of the permanent and certain characteristicks of a vigorous intellect.',date='March 12, 1751',y=1751,ex=JRX,**SJ),
G(43656,'The Rambler, Project Gutenberg #43656',a='The cure for the greatest part of human miseries',end='greater or less malignity;',title='The Rambler, No. 32 — Not Radical, but Palliative',shelf='Death',mood='Melancholy',hook='The cure for the greatest part of human miseries is not radical, but palliative.',date='July 7, 1750',y=1750,ex=JRX+' Paragraph trimmed at a semicolon.',**SJ),
G(43656,'The Rambler, Project Gutenberg #43656',a='Hope is necessary in every condition',title='The Rambler, No. 67 — Hope Is Necessary',shelf='Death',mood='Yearning',hook='Hope is necessary in every condition.',date='November 6, 1750',y=1750,ex=JRX,**SJ),
G(12050,'The Idler, Project Gutenberg #12050',a='Promise, large promise, is the soul of an advertisement',end='the razor.',title='The Idler, No. 40 — The Soul of an Advertisement',shelf='Art',mood='Dark Humor',hook='Promise, large promise, is the soul of an advertisement.',date='January 20, 1759',y=1759,ex=JIX+' Paragraph trimmed after its second sentence.',**SJ),
G(12050,'The Idler, Project Gutenberg #12050',a='Among the calamities of war',title='The Idler, No. 30 — The Calamities of War',shelf='War',mood='Dread',hook='Among the calamities of war may be justly numbered the diminution of the love of truth',date='November 11, 1758',y=1758,ex=JIX,**SJ),
G(12050,'The Idler, Project Gutenberg #12050',a='Every man is, or hopes to be, an Idler',cut='Every man is',end='purpose of the busy.',title='The Idler, No. 1 — Every Man Is, or Hopes to Be, an Idler',shelf='Art',mood='Dark Humor',hook='Every man is, or hopes to be, an Idler.',date='April 15, 1758',y=1758,ex=JIX,**SJ),
G(12050,'The Idler, Project Gutenberg #12050',a='To do nothing every man is ashamed',end='without solicitude.',title='The Idler, No. 48 — Motion without Labour',shelf='Art',mood='Dark Humor',hook='To do nothing every man is ashamed; and to do much almost every man is unwilling or afraid.',date='March 17, 1759',y=1759,ex=JIX+' Paragraph trimmed after its second sentence.',**SJ),
]
E3=[
G(17490,'The Memorable Thoughts of Socrates, Project Gutenberg #17490',a='A certain man being vexed',title='Memorable Thoughts — A Rude Fellow',shelf='Love',mood='Dark Humor',hook=None,date='4th century BCE; English 1712',y=-371,ex=XEX,**XE),
G(17490,'The Memorable Thoughts of Socrates, Project Gutenberg #17490',a='Another was saying that he had lost his appetite',title='Memorable Thoughts — A Remedy for Appetite',shelf='Earth',mood='Dark Humor',hook=None,date='4th century BCE; English 1712',y=-371,ex=XEX,**XE),
G(17490,'The Memorable Thoughts of Socrates, Project Gutenberg #17490',a='A master having beaten his servant',title='Memorable Thoughts — Which of You Two',shelf='God',mood='Resolve',hook=None,date='4th century BCE; English 1712',y=-371,ex=XEX,**XE),
G(11068,'The Spirit of the Age, Project Gutenberg #11068',a='The present is an age of talkers',end='retrospect, and doat on past atchievements.',title='The Spirit of the Age — An Age of Talkers',shelf='Art',mood='Melancholy',hook='The present is an age of talkers, and not of doers; and the reason is, that the world is growing old.',date='1825',y=1825,ex=HSX+' From the essay on Coleridge; paragraph trimmed after its second sentence.',**HZ),
G(11068,'The Spirit of the Age, Project Gutenberg #11068',a="Mr. Wordsworth's genius is a pure emanation",end='would never have been heard of.',title='The Spirit of the Age — Mr. Wordsworth',shelf='Art',mood='Dark Humor',hook=None,date='1825',y=1825,ex=HSX+' Paragraph trimmed after its second sentence.',**HZ),
G(11068,'The Spirit of the Age, Project Gutenberg #11068',a='Mr. Bentham is one of those persons who verify the old adage',end='mines of Mexico.',title='The Spirit of the Age — Mr. Bentham',shelf='Art',mood='Dark Humor',hook=None,date='1825',y=1825,ex=HSX+' Paragraph trimmed after its third sentence.',**HZ),
G(11068,'The Spirit of the Age, Project Gutenberg #11068',a='He has lived for the last forty years',cut='He has lived',end='a machine.',title='The Spirit of the Age — Like an Anchoret in His Cell',shelf='Art',mood='Melancholy',hook=None,date='1825',y=1825,ex=HSX+' From the essay on Bentham.',**HZ),
G(2808,'Treatises on Friendship and Old Age, Project Gutenberg #2808',a='Make up your minds to this',cut='Make up',title='On Friendship — The Greatest of All Things',shelf='Love',mood='Resolve',hook=None,date='44 BC; English 1900',y=-44,ex=CIX,**CI),
G(2808,'Treatises on Friendship and Old Age, Project Gutenberg #2808',a='take the sun out of the sky',cut='You might just as well',end='more delightful.',title='On Friendship — The Sun out of the Sky',shelf='Love',mood='Sublime',hook=None,date='44 BC; English 1900',y=-44,ex=CIX,**CI),
G(2808,'Treatises on Friendship and Old Age, Project Gutenberg #2808',a='For of course rashness is the note of youth',title='On Old Age — Rashness and Prudence',shelf='Death',mood='Resolve',hook=None,date='44 BC; English 1900',y=-44,ex=CIX,**CI),
G(2808,'Treatises on Friendship and Old Age, Project Gutenberg #2808',a='old age is naturally rather garrulous',cut='However, you',title='On Old Age — Naturally Rather Garrulous',shelf='Death',mood='Dark Humor',hook=None,date='44 BC; English 1900',y=-44,ex=CIX,**CI),
G(2808,'Treatises on Friendship and Old Age, Project Gutenberg #2808',a='But to disregard death is a lesson',cut='But to disregard',title='On Old Age — Die We Certainly Must',shelf='Death',mood='Dread',hook='For die we certainly must, and that too without being certain whether it may not be this very day.',date='44 BC; English 1900',y=-44,ex=CIX,**CI),
tj('Truth strikes us from behind','November 5, 1837',1837,'Truth Strikes Us from Behind','Sublime','God'),
tj('I yet lack discernment','November 12, 1837',1837,'What I Have Lived','Resolve','Death','My desire is to know what I have lived, that I may know how to live henceforth.'),
tj('Hell itself may be contained','December 19, 1837',1837,'Hell Itself','Dread','God'),
tj('Man is like a cork','January 16, 1838',1838,'Man Is Like a Cork','Resolve','Earth'),
tj('That which properly constitutes the life','March 14, 1838',1838,'A Profound Secret','Melancholy','Love',ex2=' From the scraps of a lecture on Society written March 14, 1838, which the edition prints in the journal.'),
tj('the whisper is fittest in the depths of the wood','December 15, 1838',1838,'The Acoustics of Space','Sublime','Earth','silence is best adapted to the acoustics of space.'),
tj('Every melodious sound is the ally of Silence','December 15, 1838',1838,'The Ally of Silence','Sublime','Art'),
ma('Take away thy opinion','Book IV, 7','Take Away Thy Opinion','Resolve','God'),
ma('Many grains of frankincense','Book IV, 15','Many Grains of Frankincense','Melancholy','Death'),
ma('Thou art a little soul bearing about a corpse','Book IV, 41','A Little Soul Bearing About a Corpse','Melancholy','Death'),
ma('Everything which happens is as familiar','Book IV, 44','As the Rose in Spring','Sublime','Death'),
ma('If any man is able to convince me','Book VI, 21','If Any Man Is Able to Convince Me','Resolve','Art'),
ma('Alexander the Macedonian and his groom','Book VI, 24','Alexander and His Groom','Melancholy','Death'),
pa('The last thing one settles in writing','19','The Last Thing One Settles','Dark Humor','Art'),
pa('Let no one say that I have said nothing new','22','The Same Ball','Resolve','Art'),
pa('It is not in Montaigne, but in myself','64','Not in Montaigne','Resolve','Art'),
pa('I can never judge of the same thing','114','Stand at a Distance','Resolve','Art'),
pa('How useless is painting','134','How Useless Is Painting','Dark Humor','Art'),
pa('Curiosity is only vanity','152','Curiosity Is Only Vanity','Dark Humor','Earth',cut='Curiosity is only'),
G(10125,'The Best Letters of Charles Lamb, Project Gutenberg #10125',a='I ought before this to have replied',cut='I have passed all my days',end='so much life.',title='Letter to Wordsworth — The Motley Strand',shelf='Earth',mood='Yearning',hook='I often shed tears in the motley Strand from fulness of joy at so much life.',date='January 30, 1801',y=1801,ex=LLX,**CL),
G(10125,'The Best Letters of Charles Lamb, Project Gutenberg #10125',a='My attachments are all local',end='these are my mistresses.',title='Letter to Wordsworth — My Attachments Are All Local',shelf='Earth',mood='Yearning',hook=None,date='January 30, 1801',y=1801,ex=LLX+' Paragraph trimmed to its first sentences.',**CL),
G(53519,'Horace Walpole and His World, Project Gutenberg #53519',a='Don’t tell me I am grown old',title='Letter to Horace Mann — The Next Augustan Age',shelf='Art',mood='Sublime',hook='The next Augustan age will dawn on the other side of the Atlantic.',date='1774',y=1774,ex=WAX,strq=1,**WA),
]
