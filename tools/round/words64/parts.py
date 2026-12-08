CHX="The Cynic's Breviary: Maxims and Anecdotes from Nicolas de Chamfort, selected and translated by William G. Hutchison (London: Elkin Mathews, 1902), Project Gutenberg #69632; the translator's preface says it is the first English translation of any of Chamfort's writing. Chamfort died in 1794 and his maxims were first collected in Ginguené's edition of 1795 (per Wikipedia); dated before 1794. The opening word or words, set in capitals, are given in ordinary case."
THX="The Characters of Theophrastus, translated by Charles E. Bennett and William A. Hammond (Longmans, Green, 1902), Project Gutenberg #58242. The translators' note says the Characters were probably written in 319 B.C. The whole character; the translators' footnotes and their numbers left off."
COX="Specimens of the Table Talk of Samuel Taylor Coleridge, taken down by Henry Nelson Coleridge and published in 1835 (per Wikipedia's article on him); this file the 1837 London edition (John Murray), Project Gutenberg #8489. Dated by the entry's own date heading."
TJ2X="The Journal of Henry David Thoreau, vol. II, 1850–September 15, 1851, edited by Bradford Torrey (Writings, vol. 8, Houghton Mifflin, 1906), Project Gutenberg #59031. Dated by the entry's own date heading; the editor's footnote numbers left off."
LBX="The Characters of Jean de La Bruyère (first published 1688, per the translator's introduction), translated by Henri Van Laun (London, 1885), Project Gutenberg #46633. The chapter is named in the title; the edition's paragraph number and footnote marks left off."
HX="Political, Moral and Miscellaneous Thoughts and Reflections, printed for J. and R. Tonson and S. Draper (London, 1750) after Halifax's death in 1695, as the file's title page gives it; Project Gutenberg #35708. Dated by its printing; the edition's item number left off."
HUX="Aphorisms and Reflections from the Works of T. H. Huxley, selected by Henrietta A. Huxley (Macmillan, first edition 1907), Project Gutenberg #35584. Huxley died in 1895; dated by the selection, since the book does not name each aphorism's source."
EAX="Microcosmography (first published in London in 1628, as the editor's introduction says), in the reprint of Philip Bliss's 1811 edition, Project Gutenberg #26425. The whole character; the editor's footnote mark left off."
AMX="Amiel's Journal, translated by Mrs Humphry Ward (Macmillan, 1885; the translation's year from Wikipedia, the file prints none), Project Gutenberg #8545. Dated by the entry's own date heading."
BUX="Wake-Robin, John Burroughs's first book, published in 1871 (per Wikipedia's article on him); this file the Riverside edition, Project Gutenberg #4203."
BRX="Sir Thomas Browne's works in the 1869 London edition, Project Gutenberg #586; footnote marks removed."
CHS='The Cynic\'s Breviary (Chamfort, tr. Hutchison), Project Gutenberg #69632'
THS='The Characters of Theophrastus (tr. Bennett and Hammond), Project Gutenberg #58242'
COS='Specimens of the Table Talk of S. T. Coleridge, Project Gutenberg #8489'
def cf(a,t,mood,shelf,hook=None,**k): return G(69632,CHS,a=a,title=f'Maxims — {t}',shelf=shelf,mood=mood,hook=hook,date='Before 1794; English 1902',y=1794,ex=CHX,decap=1,**CH,**k)
def th(a,np,t,mood,shelf,hook): return G(58242,THS,a=a,np=np,title=f'The Characters — {t}',shelf=shelf,mood=mood,hook=hook,date='c. 319 BCE; English 1902',y=-319,ex=THX,**TH)
def co(a,dt,y,t,mood,shelf,hook=None,**k): return G(8489,COS,a=a,title=f'Table Talk, {dt} — {t}',shelf=shelf,mood=mood,hook=hook,date=f'{dt}; printed 1835',y=y,ex=COX,**CO,**k)
def tj(a,dt,t,mood,shelf,hook=None,**k): return G(59031,'The Journal of Henry David Thoreau, vol. II, Project Gutenberg #59031',a=a,title=f'Journal, {dt} — {t}',shelf=shelf,mood=mood,hook=hook,date=dt,y=1850,ex=TJ2X,**TJ,**k)
def lb(a,ch,t,mood,shelf,**k):return G(46633,'The Characters of Jean de La Bruyère, Project Gutenberg #46633',a=a,title=f'Characters, {ch} — {t}',shelf=shelf,mood=mood,hook=None,date='1688; English 1885',y=1688,ex=LBX,**LB,**k)
def ha(a,t,mood,shelf): return G(35708,'Thoughts and Reflections, Project Gutenberg #35708',a=a,title=f'Thoughts and Reflections — {t}',shelf=shelf,mood=mood,hook=None,date='Before 1695; printed 1750',y=1695,ex=HX,**HA)
def hu(a,t,mood,shelf,hook=None,**k): return G(35584,'Aphorisms and Reflections, Project Gutenberg #35584',a=a,title=f'Aphorisms and Reflections — {t}',shelf=shelf,mood=mood,hook=hook,date='By 1895; collected 1907',y=1895,ex=HUX,**HU,**k)
def ea(a,t,mood,shelf,hook,**k): return G(26425,'Microcosmography, Project Gutenberg #26425',a=a,title=f'Microcosmography — {t}',shelf=shelf,mood=mood,hook=hook,date='1628',y=1628,ex=EAX,**EA,**k)
def am(a,dt,y,t,mood,shelf,hook=None,**k): return G(8545,"Amiel's Journal, translated by Mrs Humphry Ward, Project Gutenberg #8545",a=a,title=f'Journal, {dt} — {t}',shelf=shelf,mood=mood,hook=hook,date=f'{y}; English 1885',y=y,ex=AMX,**AMM,**k)
def bu(a,t,mood,shelf,hook=None,**k): return G(4203,'Wake-Robin, Project Gutenberg #4203',a=a,title=f'Wake-Robin — {t}',shelf=shelf,mood=mood,hook=hook,date='1871',y=1871,ex=BUX,**BU,**k)
J4=" The heading in this file reads January 4. 1828, between entries of January 3 and January 6, 1823; dated 1823 accordingly."
U=" The entry is one of the first in the notebook, which the editor's note says begins before its first date, May 12, 1850, and may or may not belong to that year; dated 1850 as the edition places it."

E1=[
cf('Man reaches each stage in his life as a novice','Each Stage as a Novice','Melancholy','Death'),
cf('In great actions men show themselves','In Great Actions','Resolve','Art'),
cf('The new friends whom we make after attaining','Glass Eyes and False Teeth','Dark Humor','Love'),
cf('Marriage follows on love as smoke on flame','Smoke on Flame','Dark Humor','Love'),
cf('A woman of ninety said to M. de Fontenelle','Death Has Forgotten Us','Dark Humor','Death'),
cf('A certain witty advocate remarked','Dinner in the Making','Dark Humor','War'),
cf('In France we leave unmolested those who set fire','The Alarm Bell','Fury','War'),
cf('There are well-dressed foolish ideas','Well-Dressed Fools','Dark Humor','Art'),
th('Dissembling, generally speaking, is an affectation',3,'The Dissembler','Dark Humor','Art','Dissembling, generally speaking, is an affectation, whether in word or action, intended to make things seem other than they really are.'),
th('Stupidity one may define as sluggishness',1,'The Stupid Man','Dark Humor','Art','Stupidity one may define as sluggishness in what a man says or does.'),
th('Surliness is sullen rudeness of speech',3,'The Surly Man','Dark Humor','War','Surliness is sullen rudeness of speech.'),
th('Thanklessness is an improper criticism',3,'The Thankless Man','Dark Humor','Love','Thanklessness is an improper criticism of what one receives.'),
th('Suspicion is a kind of belief that everybody is fraudulent',1,'The Suspicious Man','Dread','War','Suspicion is a kind of belief that everybody is fraudulent.'),
th('Exquisiteness is a striving for honor in small things',15,'The Exquisite','Dark Humor','Art','Exquisiteness is a striving for honor in small things.'),
th('We may define a bore as a man who cannot refrain',5,'The Bore','Dark Humor','Art','We may define a bore as a man who cannot refrain from talking.'),
th('Pompousness is contempt for everybody save',3,'The Pompous Man','Dark Humor','War','Pompousness is contempt for everybody save one’s self.'),
co('You abuse snuff!','January 4, 1823',1823,'The Final Cause of the Human Nose','Dark Humor','Earth',ex2=J4),
co('Plagiarists are always suspicious of being stolen from','January 4, 1823',1823,'Plagiarists','Dark Humor','Art',ex2=J4),
co('A dunghill at a distance sometimes smells like musk','January 4, 1823',1823,'A Dunghill at a Distance','Dark Humor','Earth','A dunghill at a distance sometimes smells like musk, and a dead dog like elder-flowers.',cut='A dunghill',ex2=J4+' The Latin tag before it left off.'),
co('The Earth with its scarred face','June 2, 1824',1824,'The Earth with Its Scarred Face','Sublime','Earth'),
co('I have the perception of individual images','June 24, 1827',1827,'Individual Images','Melancholy','Art'),
co('Talent, lying in the understanding','May 21, 1830',1830,'Talent and Genius','Resolve','Art'),
co('You may depend upon it, the more oath-taking','May 25, 1830',1830,'The More Oath-Taking','Dark Humor','War'),
co('It is a small thing that the patient knows of his own state','April 19, 1830',1830,'The Patient and the Physician','Melancholy','Death'),
]
E2=[
tj('When my eye ranges over some thirty miles','1850','Richer than Crœsus','Sublime','Earth',ex2=U),
tj('Cultivate the habit of early rising','1850','Early Rising','Dark Humor','Earth',ex2=U),
tj('We hug the earth. How rarely we mount','1850','We Hug the Earth','Yearning','Earth',ex2=U),
tj('Wherever a man goes men will pursue and paw him','June 21, 1850','Dirty Institutions','Fury','War'),
tj('What is peculiar in the life of a man','July 16, 1850','Opposition to His Instincts','Resolve','Art'),
tj('Do you know on what bushes a little peace','July 16, 1850','Go A-Berrying','Sublime','God','Do you know on what bushes a little peace, faith, and contentment grow? Go a-berrying early and late after them.'),
tj('What a generation this is!','August 31, 1850','What a Generation This Is','Dark Humor','War'),
tj('Oh, if I could be intoxicated on air and water','September 19, 1850','Intoxicated on Air and Water','Yearning','Earth'),
lb('A satirical work or a book of anecdotes','Of Works of the Mind','The Printing Ruins Its Reputation','Dark Humor','Art'),
lb('An author of modern times usually proves the ancients inferior','Of Works of the Mind','The Ancients Inferior','Dark Humor','Art'),
lb('A shallow mind thinks his writings divine','Of Works of the Mind','A Shallow Mind','Dark Humor','Art'),
lb('The pleasure of criticism takes away from us','Of Works of the Mind','The Pleasure of Criticism','Melancholy','Art'),
lb('A newsmonger lies down at night quietly','Of Works of the Mind','Spoiled Overnight','Dark Humor','War'),
lb('I cannot understand how the opera','Of Works of the Mind','The Opera Has Tired Me','Dark Humor','Art'),
lb('It is the glory and the merit of some men to write well','Of Works of the Mind','Not to Write at All','Dark Humor','Art'),
lb('There are more tools than workmen','Of Personal Merit','More Tools than Workmen','Dark Humor','Art'),
]
E3=[
am('Spite is anger which is afraid','30 December 1850',1850,'Spite','Dread','War'),
am('This evening I saw the first glow-worm','14 May 1852',1852,'The First Glow-Worm','Sublime','Earth','It was crawling furtively under the grass, like a timid thought or a dawning talent.',cut='This evening'),
am('Look twice, if what you want is a just conception','26 December 1852',1852,'Look Twice','Sublime','Art'),
am('Nothing is more characteristic of a man than the manner','17 December 1854',1854,'Toward Fools','Dark Humor','Art'),
am('We are never more discontented with others','24 September 1857',1857,'Discontented with Others','Melancholy','Love'),
am('Obstinacy is will asserting itself','13 December 1859',1859,'Obstinacy','Resolve','War'),
am('Our systems, perhaps, are nothing more','13 August 1865',1865,'Our Favorite Sin','Dread','God'),
am('To know how to grow old is the master work','21 September 1874',1874,'To Grow Old','Melancholy','Death'),
hu('it is the customary fate of new truths','New Truths','Resolve','Art'),
hu('All truth, in the long run, is only common sense clarified','Common Sense Clarified','Resolve','Earth'),
hu('The only people, scientific or other, who never make mistakes','Those Who Do Nothing','Dark Humor','Art'),
hu('There is always a Cape Horn in one','A Cape Horn','Resolve','Death'),
hu('It is better for a man to go wrong in freedom','Wrong in Freedom','Resolve','War'),
hu('Logical consequences are the scarecrows of fools','Scarecrows and Beacons','Dark Humor','Art'),
hu('Orthodoxy is the Bourbon of the world of thought','The Bourbon of Thought','Dark Humor','God'),
ha('In corrupted Governments the Place is given','The Place and the Man','Dark Humor','War'),
ha('Fundamental is a Word used by the Laity','Fundamental','Dark Humor','God'),
ha('If he maketh War successfully, he groweth into a Demi-God','A Demi-God','Dark Humor','War'),
ha('Serving Princes will make Men proud at first','Proud at First','Melancholy','War'),
G(35708,'A Character of King Charles the Second, Project Gutenberg #35708',a='Should no body throw a Stone at his Faults',title='A Character of King Charles the Second — A Slender Shower',shelf='God',mood='Dark Humor',hook=None,date='Before 1695; printed 1750',y=1695,ex="A Character of King Charles the Second, printed with Halifax's Thoughts and Reflections by J. and R. Tonson and S. Draper (London, 1750) after his death in 1695, as the file's title page gives it; Project Gutenberg #35708. Dated by its printing.",**HA),
]
E4=[
ea('Is one that has spelled over a great many books','A Critic','Dark Humor','Art','He is the surgeon of old authors, and heals the wounds of dust and ignorance.'),
ea('Is the grave of the living','A Prison','Dread','Death','Is the grave of the living'),
ea('Is the first draught of a friend','Acquaintance','Yearning','Love','Is the first draught of a friend'),
ea('Is the place where there are three things thrown away','A Bowl-Alley','Dark Humor','Earth','three things thrown away beside bowls, to wit, time, money, and curses'),
bu('Yet the coming and going of the birds','The Return of the Birds','Sublime','Earth','Who saw them come? Who saw them depart?'),
bu('I remember hearing but one robin during the whole trip','The Adirondacks','Yearning','Earth','It was like the voice of an old friend speaking my name.',cut='I remember hearing'),
bu('As I pass along, the high-bole calls','Spring at the Capital','Sublime','Earth','They have such a margin of silence!'),
bu('It is sure to be a bright March morning when you first hear his note','The Bluebird','Yearning','Earth'),
G(586,'Religio Medici, Hydriotaphia, and the Letter to a Friend, Project Gutenberg #586',a='I am naturally bashful',cut='I am naturally bashful',end='Quantum mutatus ab illo!”',title='Religio Medici — Ashamed of Death (Part I, Sect. 40)',shelf='Death',mood='Melancholy',hook='I am not so much afraid of death as ashamed thereof',date='1643',y=1643,ex=BRX+' From Part I, section 40; the editor\'s introduction says the first genuine edition appeared in 1643. Paragraph trimmed after the Latin.',**BR),
G(586,'Religio Medici, Hydriotaphia, and the Letter to a Friend, Project Gutenberg #586',a='There is no antidote against the opium of time',cut='There is no antidote',end='scarce forty years.',title='Hydriotaphia, Urn Burial — The Opium of Time',shelf='Death',mood='Melancholy',hook='There is no antidote against the opium of time',date='1658',y=1658,ex=BRX+' From chapter V of Hydriotaphia (first published 1658).',**BR),
G(7345,'Travels in Alaska, Project Gutenberg #7345',a='I explained what a glacier was',title='Travels in Alaska — Neither God nor Glaciers',shelf='Earth',mood='Dark Humor',hook='a man who neither believed in God nor glaciers must be very bad, indeed the worst of all unbelievers.',date='Published 1915',y=1915,ex="Travels in Alaska (Boston: Houghton Mifflin, 1915; the publisher's note in the file is dated May 1915, after Muir's death in 1914), Project Gutenberg #7345.",**MU),
G(7345,'Travels in Alaska, Project Gutenberg #7345',a='To the mountaineer a sea voyage is a grand',title='Travels in Alaska — To the Mountaineer',shelf='Earth',mood='Sublime',hook=None,date='Published 1915',y=1915,ex="Travels in Alaska (Boston: Houghton Mifflin, 1915; the publisher's note in the file is dated May 1915, after Muir's death in 1914), Project Gutenberg #7345.",**MU),
G(7345,'Travels in Alaska, Project Gutenberg #7345',a='How long these glad, eager soldiers of light',title='Travels in Alaska — Soldiers of Light',shelf='Earth',mood='Sublime',hook=None,date='Published 1915',y=1915,ex="Travels in Alaska (Boston: Houghton Mifflin, 1915; the publisher's note in the file is dated May 1915, after Muir's death in 1914), Project Gutenberg #7345. From his account of an aurora.",**MU),
G(4737,'A Tale of a Tub, Project Gutenberg #4737',a='In the proportion that credulity is a more peaceful',title='A Tale of a Tub — A Fool among Knaves',shelf='Art',mood='Dark Humor',hook='This is the sublime and refined point of felicity called the possession of being well-deceived, the serene peaceful state of being a fool among knaves.',date='1704',y=1704,ex="A Tale of a Tub (first published 1704), Project Gutenberg #4737. From Section IX, the digression on madness.",**SW),
G(8092,'Tremendous Trifles, Project Gutenberg #8092',a='It is quite unnecessary,” I said, “and it is spiritually untrue',cut='I cannot see any Battersea',end='as a foreign land.',title='Tremendous Trifles — The Riddle of the Ivy',shelf='Earth',mood='Sublime',hook='The whole object of travel is not to set foot on foreign land; it is at last to set foot on one’s own country as a foreign land.',date='1909',y=1909,ex="Tremendous Trifles (Methuen, 1909), Project Gutenberg #8092. From essay XXXI, The Riddle of the Ivy; spoken to a friend, cut from inside the quotation.",**GK),
]
