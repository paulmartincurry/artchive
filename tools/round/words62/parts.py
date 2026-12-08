EPX="The Golden Sayings of Epictetus, translated and arranged by Hastings Crossley, Project Gutenberg #871; dated as the site's other Golden Sayings cards (Epictetus taught c. 108 CE; Crossley's English printed in the Harvard Classics by 1909)."
RX="Rasselas, Prince of Abyssinia (written in 1759, as the editor's introduction says), from the 1889 Cassell edition, Project Gutenberg #652; the chapter speaker is Johnson's."
BRX="Sir Thomas Browne's works in the 1869 London edition, Project Gutenberg #586; footnote marks removed."
GX="Goethe's Maxims and Reflections (Sprüche in Prosa, after von Loeper's 1870 text), translated by Bailey Saunders (1893; this file the 1906 printing), Project Gutenberg #33670. The translator's preface says the maxims were published in Goethe's last thirty years, most in the last ten, some after his death in 1832; dated before 1832."
LBX="The Characters of Jean de La Bruyère (first published 1688, per the translator's introduction), translated by Henri Van Laun (London, 1885), Project Gutenberg #46633. The chapter is named in the title; the edition's paragraph number left off."
NX="The Dawn of Day (written 1881, per the translator's introduction), translated by John McFarland Kennedy (1911), Project Gutenberg #39955. The aphorism's own heading is the title; the heading left off the text."
RUX="John Ruskin, Project Gutenberg #"
BUX="The Anatomy of Melancholy (first published 1621), Project Gutenberg #10800, which follows a nineteenth-century edition with modernized spelling; footnote numbers removed. Paragraph trimmed to the passage around the pull quote."
HX="Political, Moral and Miscellaneous Thoughts and Reflections, printed for J. and R. Tonson and S. Draper (London, 1750) after Halifax's death in 1695, as the file's title page gives it; Project Gutenberg #35708. Dated by its printing."
HUX="Aphorisms and Reflections from the Works of T. H. Huxley, selected by Henrietta A. Huxley (Macmillan, first edition 1907), Project Gutenberg #35584. Huxley died in 1895; dated by the selection, since the book does not name each aphorism's source."
EAX="Microcosmography (first published in London in 1628, as the editor's introduction says), in the reprint of Philip Bliss's 1811 edition, Project Gutenberg #26425. The whole character; square brackets are the edition's."
HZX="Winterslow: Essays and Characters Written There (first collected 1839; this file the World's Classics edition, London, 1902), Project Gutenberg #39269."

def ep(a,t,mood,shelf,hook=None,**k): return G(871,'The Golden Sayings of Epictetus, Project Gutenberg #871',a=a,title=f'The Golden Sayings — {t}',shelf=shelf,mood=mood,hook=hook,date='c. 108 CE; English by 1909',y=108,ex=EPX,**EP,**k)
def ra(a,t,mood,shelf,hook,**k): return G(652,'Rasselas, Project Gutenberg #652',a=a,title=f'Rasselas — {t}',shelf=shelf,mood=mood,hook=hook,date='1759',y=1759,ex=RX,**SJ,**k)
def go(a,t,mood='Sublime',shelf='Art'): return G(33670,'Maxims and Reflections, Project Gutenberg #33670',a=a,title=f'Maxims and Reflections — {t}',shelf=shelf,mood=mood,hook=None,date='Before 1832; English 1893',y=1832,ex=GX,**GO)
def lb(a,ch,t,mood,shelf):return G(46633,'The Characters of Jean de La Bruyère, Project Gutenberg #46633',a=a,title=f'Characters, {ch} — {t}',shelf=shelf,mood=mood,hook=None,date='1688; English 1885',y=1688,ex=LBX,**LB)
def ni(a,cut,t,mood,shelf): return G(39955,'The Dawn of Day, Project Gutenberg #39955',a=a,cut=cut,title=f'The Dawn of Day — {t}',shelf=shelf,mood=mood,hook=None,date='1881; English 1911',y=1881,ex=NX,**NI)
def ha(a,t,mood,shelf): return G(35708,'Thoughts and Reflections, Project Gutenberg #35708',a=a,title=f'Thoughts and Reflections — {t}',shelf=shelf,mood=mood,hook=None,date='Before 1695; printed 1750',y=1695,ex=HX,**HA)
def hu(a,t,mood,shelf,hook=None,**k): return G(35584,'Aphorisms and Reflections, Project Gutenberg #35584',a=a,title=f'Aphorisms and Reflections — {t}',shelf=shelf,mood=mood,hook=hook,date='By 1895; collected 1907',y=1895,ex=HUX,**HU,**k)
def ea(a,t,mood,shelf,hook,**k): return G(26425,'Microcosmography, Project Gutenberg #26425',a=a,title=f'Microcosmography — {t}',shelf=shelf,mood=mood,hook=hook,date='1628',y=1628,ex=EAX,**EA,**k)
def bu(a,cut,end,t,mood,shelf,hook): return G(10800,'The Anatomy of Melancholy, Project Gutenberg #10800',a=a,cut=cut,end=end,title=f'The Anatomy of Melancholy — {t}',shelf=shelf,mood=mood,hook=hook,date='1621',y=1621,ex=BUX,**BU)

E1=[
ep('Try to enjoy the great festival','The Great Festival of Life','Sublime','Earth'),
ep('Thou art but a poor soul laden','A Poor Soul Laden with a Body','Melancholy','Death'),
ep('answer, “I am an Athenian','A Citizen of the World','Resolve','Earth','“I am a citizen of the world.”'),
ep('Is there smoke in the room','The Door Stands Open','Resolve','Death','For you must remember this and hold it fast, that the door stands open.'),
ep('his first task is to throw away conceit','Throw Away Conceit','Resolve','Art','If a man would pursue Philosophy, his first task is to throw away conceit.'),
ep('Pittacus wronged by one','Forgiveness Is Better than Revenge','Resolve','God','_Forgiveness is better than revenge_'.replace('_','')),
ep('strive to walk alone','Walk Alone','Resolve','Art','strive to walk alone and hold converse with thyself, instead of skulking in the chorus!'),
ep('The reason why I lost my lamp','The Lamp and the Thief','Dark Humor','God','The reason why I lost my lamp was that the thief was superior to me in vigilance.'),
ra('little to be enjoyed','Much to Be Endured','Melancholy','Death','Human life is everywhere a state in which much is to be endured and little to be enjoyed.'),
ra('celibacy has no pleasures','Marriage and Celibacy','Dark Humor','Love','Marriage has many pains, but celibacy has no pleasures.'),
ra('Example is always more efficacious','Example and Precept','Resolve','Art','Example is always more efficacious than precept.',end='to perform.'),
ra('number the streaks of the tulip','The Streaks of the Tulip','Sublime','Art','He does not number the streaks of the tulip, or describe the different shades of the verdure of the forest.'),
ra('hunger of imagination','The Hunger of Imagination','Melancholy','Art','that hunger of imagination which preys incessantly upon life'),
ra('sorrow is never long without a dawn','A Dawn of Ease','Resolve','Death','sorrow is never long without a dawn of ease.'),
ra('the uncertain continuance of reason','The Uncertain Continuance of Reason','Dread','Death','Of the uncertainties of our present state, the most dreadful and alarming is the uncertain continuance of reason.',cut='Few can attain'),
G(586,'Religio Medici, Hydriotaphia, and the Letter to a Friend, Project Gutenberg #586',a='Oblivion is not to be hired',title='Hydriotaphia, Urn Burial — Oblivion Is Not to Be Hired',shelf='Death',mood='Melancholy',hook='Oblivion is not to be hired.',end='which scarce stands one moment.',date='1658',y=1658,ex=BRX+' From chapter V of Hydriotaphia (first published 1658).',**BR),
G(586,'Religio Medici, Hydriotaphia, and the Letter to a Friend, Project Gutenberg #586',a='write thy wrongs in water',title='A Letter to a Friend — Write Thy Wrongs in Water',shelf='God',mood='Resolve',hook='write thy wrongs in water',date='Printed 1690',y=1690,ex=BRX+' The editor\'s introduction says A Letter to a Friend was first published in a folio pamphlet in 1690, and that its closing reflections became the basis of Christian Morals.',**BR),
G(586,'Religio Medici, Hydriotaphia, and the Letter to a Friend, Project Gutenberg #586',a='the long habit of living indisposeth',cut='But the long habit',end='before the date of age.',title='Hydriotaphia, Urn Burial — The Long Habit of Living (Ch. V)',shelf='Death',mood='Melancholy',hook='the long habit of living indisposeth us for dying',date='1658',y=1658,ex=BRX+' From chapter V of Hydriotaphia, the text the editor took from the folio edition of 1686; first published 1658.',**BR),
]
E2=[
go('There is nothing worth thinking but it has been thought before','Thought Before','Resolve'),
go('How can a man come to know himself','Never by Thinking, but by Doing','Resolve'),
go('You cannot play the flute by blowing alone','The Flute','Dark Humor'),
go('Every man has enough power left to carry out','Enough Power Left','Resolve'),
go('To venture an opinion is like moving a piece at chess','A Piece at Chess','Resolve'),
go('Truth is a torch, but a huge one','Truth Is a Torch','Sublime','God'),
go('The world is a bell with a crack in it','A Bell with a Crack','Melancholy','Earth'),
go('There are people who make no mistakes','No Mistakes','Dark Humor'),
lb('no business in this world so troublesome as the pursuit of fame','Of Personal Merit','The Pursuit of Fame','Melancholy','Art'),
lb('How many admirable men, of very great talent','Of Personal Merit','Without Ever Being Talked About','Melancholy','Death'),
lb('Time, which strengthens friendship','Of the Heart','Time Weakens Love','Melancholy','Love'),
lb('We never love with all our heart and all our soul but once','Of the Heart','But Once','Yearning','Love'),
lb('To bewail the loss of a person we love','Of the Heart','To Bewail the Loss','Melancholy','Love'),
lb('We must laugh before we are happy','Of the Heart','Laugh Before We Are Happy','Dark Humor','Death'),
lb('neither enough intelligence to speak well nor enough sense to hold their tongues','Of Society and Conversation','Hold Their Tongues','Dark Humor','Art'),
lb('those people who praise nobody','Of Society and Conversation','Those Who Praise Nobody','Dark Humor','Art'),
ni('MAN AND THINGS','Why does the man','Man and Things','Sublime','Earth'),
ni('nobody wishes, to endure solitude','I have gradually','On Education','Melancholy','Art'),
ni('By cautioning his pupils against himself','By cautioning','Master and Pupil','Resolve','Art'),
ni('LOSSES.','There are some losses','Losses','Melancholy','Death'),
ni('becoming hard like a precious stone','By slowly','How We Should Turn to Stone','Sublime','Death'),
ni('The poor sheep say to their bell-wether','The poor sheep','Courage in a Party','Dark Humor','War'),
ni('first consider whether by doing so he will not immortalise','Let him who','To Immortalise','Dread','War'),
ni('We begin by unlearning to love others','We begin by','Dangerous Unlearning','Melancholy','Love'),
]
E3=[
G(35898,'The Seven Lamps of Architecture, Project Gutenberg #35898',a='Therefore, when we build, let us think that we build for ever',cut='Therefore, when we build',end='this our fathers did for us."',title='The Seven Lamps of Architecture — We Build for Ever',shelf='Art',mood='Sublime',hook='Therefore, when we build, let us think that we build for ever.',date='1849',y=1849,ex=RUX+'35898 (The Seven Lamps of Architecture, first published in May 1849, per Wikipedia).',**RU),
G(35898,'The Seven Lamps of Architecture, Project Gutenberg #35898',a='Do not let us talk then of restoration',end='a Lie from beginning to end.',title='The Seven Lamps of Architecture — Restoration Is a Lie',shelf='Art',mood='Fury',hook='Do not let us talk then of restoration. The thing is a Lie from beginning to end.',date='1849',y=1849,ex=RUX+'35898 (The Seven Lamps of Architecture, first published in May 1849, per Wikipedia); the section number left off.',**RU),
G(35898,'The Seven Lamps of Architecture, Project Gutenberg #35898',a='Better the rudest work that tells a story',cut='Better the rudest work',end='without meaning.',title='The Seven Lamps of Architecture — The Rudest Work That Tells a Story',shelf='Art',mood='Resolve',hook=None,date='1849',y=1849,ex=RUX+'35898 (The Seven Lamps of Architecture, first published in May 1849, per Wikipedia).',**RU),
G(36541,'Unto This Last, Project Gutenberg #36541',a="the soldier's trade, verily and essentially",end='being slain.',title="Unto This Last — The Soldier's Trade",shelf='War',mood='Resolve',hook=None,date='1860',y=1860,ex=RUX+'36541 (Unto This Last, its first essay, The Roots of Honour, printed in the Cornhill Magazine in 1860, per Wikipedia; this file the 1912 London edition).',**RU),
G(26716,'The Crown of Wild Olive, Project Gutenberg #26716',a='Taste is not only a part and an index of morality',cut='Taste is not only',end="I'll tell you what you are.",title='The Crown of Wild Olive — Taste Is the Only Morality',shelf='Art',mood='Resolve',hook=None,date='1866',y=1866,ex=RUX+'26716 (The Crown of Wild Olive, 1866, per Wikipedia\'s article on Ruskin; from Lecture II, Traffic, delivered in the Town Hall, Bradford).',**RU),
bu('A dwarf standing on the shoulders of a giant','A dwarf standing','than a giant himself','On the Shoulders of a Giant','Resolve','Art','A dwarf standing on the shoulders of a giant may see farther than a giant himself'),
bu('lard their lean books with the fat of others','They lard their',"others' works.","Lean Books",'Dark Humor','Art',None),
bu("one was never married, and that's his hell",'one was never married',"that's his plague.",'His Hell, His Plague','Dark Humor','Love',None),
bu('What is a ship but a prison','What is a ship','but a prison?',"A Ship but a Prison",'Melancholy','Earth',None),
bu('who cannot give good counsel','who cannot give good counsel','it costs them nothing.','Good Counsel','Dark Humor','Art',None),
ha('angry Buzz of a Multitude','The Angry Buzz','Dread','War'),
ha('There is an accumulative Cruelty','Accumulative Cruelty','Dread','War'),
ha('Nothing is less forgiven than setting Patterns','Setting Patterns','Dark Humor','Art'),
ha('Malice is of a low Stature','Malice','Dread','Death'),
ha('Anger is never without an Argument','Anger','Dark Humor','War'),
dict(ha('He that leaveth nothing to Chance','Nothing to Chance','Dark Humor','Art'),cut='He that leaveth'),
ha('The best Qualification of a Prophet','A Good Memory','Dark Humor','God'),
ha('Popularity is a Crime from the Moment','Popularity','Dark Humor','War'),
hu('The great tragedy of Science','The Great Tragedy of Science','Dark Humor','Earth'),
hu('The great end of life is not knowledge','The Great End of Life','Resolve','Art','The great end of life is not knowledge, but action.'),
hu('justification, not by faith, but by verification','Justification by Verification','Resolve','God'),
hu('irrationally held truths may be more harmful','Reasoned Errors','Resolve','Art'),
hu('Sit down before fact as a little child','Sit Down Before Fact','Resolve','Earth','Sit down before fact as a little child, be prepared to give up every preconceived notion, follow humbly wherever and to whatever abysses nature leads, or you shall learn nothing.'),
hu('The chessboard is the world','The Chessboard Is the World','Dread','Earth','The chessboard is the world, the pieces are the phenomena of the universe, the rules of the game are what we call the laws of Nature.'),
ea('Is a man in a small letter','A Child','Sublime','Love','Is a man in a small letter, yet the best copy of Adam before he tasted of Eve or the apple'),
ea('Is a scholar in this great university the world','A Contemplative Man','Sublime','Earth','he spells heaven out of earth.'),
ea('Is the best antiquity, and which we may with least vanity admire','A Good Old Man','Sublime','Death','like winter fruit, ripened when others are shaken down.'),
ea('He knows the right use of the world, wherein he comes to play a part','A Player','Dark Humor','Art','He knows the right use of the world, wherein he comes to play a part and so away.'),
G(39269,'Winterslow, Project Gutenberg #39269',a='No young man believes he shall ever die',end='one of the Immortals.',title='On the Feeling of Immortality in Youth',shelf='Death',mood='Sublime',hook='No young man believes he shall ever die.',date='1827',y=1827,ex=HZX+' The essay was published in The Monthly Magazine in March 1827, per Wikipedia\'s article on Hazlitt.',**HZ),
G(39269,'Winterslow, Project Gutenberg #39269',a='Food, warmth, sleep, and a book',end='wandering desires.',title='A Farewell to Essay-Writing',shelf='Art',mood='Resolve',hook='Food, warmth, sleep, and a book; these are all I at present ask',date='1828',y=1828,ex=HZX+' The essay is signed Winterslow, Feb. 20, 1828, in this file; paragraph trimmed to its first sentence.',**HZ),
]
