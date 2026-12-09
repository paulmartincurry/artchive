X=" The whole poem, line breaks kept (indents not kept)."
def W(n): return f"per Wikipedia's article on {n}"
EM=M('Edna St. Vincent Millay','United States','Americas',60,'Poem','Poem')
ST=M('Sara Teasdale','United States','Americas',55,'Poem','Poem')
TH=M('Thomas Hardy','England (Wessex)','Europe',62,'Poem','Poem')
WY=M('W. B. Yeats','Ireland','Europe',66,'Poem','Poem')
RF=M('Robert Frost','United States (New England)','Americas',68,'Poem','Poem')
ED=M('Emily Dickinson','United States (Amherst)','Americas',68,'Poem','Poem')
WO=M('Wilfred Owen','England / France','Europe',64,'Poem','Poem')
AL=M('Amy Lowell','United States','Americas',52,'Poem','Poem')
HD=M('H.D. (Hilda Doolittle)','United States / England','Americas',52,'Poem','Poem')
WC=M('William Carlos Williams','United States (New Jersey)','Americas',58,'Poem','Poem')
WHD=M('W. H. Davies','Wales / England','Europe',50,'Poem','Poem')
DWW=M('Dorothy Wordsworth','England / Scotland','Europe',52,'Prose','Travel journal')
LH=M('Lafcadio Hearn','Japan','Asia',52,'Prose','Travel writing')
def po(gid,book,ex,meta,y,a,pe,t,mood,shelf,**k): return G(gid,f'{book}, Project Gutenberg #{gid}',a=a,pe=pe,poem=1,title=t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date=k.pop('date',str(y)),y=y,ex=ex+X,**k,**meta)
def mk(gid,book,ex,meta,y): return lambda *a,**k: po(gid,book,ex,meta,y,*a,**k)
r1=mk(109,'Renascence and Other Poems',f"Renascence and Other Poems (1917; {W('Millay')}).",EM,1917)
s2=mk(1247,'Second April',f"Second April (1921; {W('Millay')}).",EM,1921)
ls=mk(442,'Love Songs',f"Love Songs (1917; {W('Teasdale')}; the file was transcribed from a 1918 reprinting).",ST,1917)
h1=mk(3167,'Wessex Poems and Other Verses',"Wessex Poems (the file's edition note gives the first edition as 1898; text from the 1919 Macmillan pocket edition).",TH,1898)
h2=mk(3168,'Poems of the Past and the Present',f"Poems of the Past and the Present (1901; {W('Hardy')}; text from the 1919 Macmillan pocket edition).",TH,1901)
h3=mk(2997,"Time's Laughingstocks and Other Verses","Time's Laughingstocks (the file prints First Edition 1909).",TH,1909)
h4=mk(2863,'Satires of Circumstance',"Satires of Circumstance, Lyrics and Reveries (the file prints First Edition 1914; text from the 1919 Macmillan edition).",TH,1914)
y1=mk(32491,'The Wild Swans at Coole',"The Wild Swans at Coole (Macmillan; the file prints Published March, 1919).",WY,1919)
y2=mk(36865,'Responsibilities and Other Poems',f"Responsibilities (Cuala Press, 1914; {W('the book')}; text from the Macmillan edition of 1916).",WY,1914)
y3=mk(30488,'The Green Helmet and Other Poems',f"The Green Helmet and Other Poems (1910; {W('Yeats')}; text from the Macmillan edition of 1912).",WY,1910)
f1=mk(3026,'North of Boston',f"North of Boston (1914; {W('the book')}).",RF,1914)
f2=mk(29345,'Mountain Interval',"Mountain Interval (the file prints Copyright, 1916).",RF,1916)
def dk(series,y): return mk(12242,'Poems by Emily Dickinson, Three Series, Complete',f"Poems by Emily Dickinson, {series} Series ({y}), edited by Mabel Loomis Todd"+(" and T. W. Higginson" if y<1896 else "")+"; this is the editors' text of the 1890s, which regularised her punctuation, and the card is titled by the first line.",ED,y)
d1=dk('First',1890); d3=dk('Third',1896)
ow=mk(1034,'Poems by Wilfred Owen',f"Poems (1920; {W('Owen')}), with Siegfried Sassoon's introduction.",WO,1920)
a1=mk(1020,'Sword Blades and Poppy Seed',f"Sword Blades and Poppy Seed (Macmillan, 1914; {W('Lowell')}).",AL,1914)
a2=mk(841,'Men, Women and Ghosts',"Men, Women and Ghosts (the file's preface is dated July 10, 1916).",AL,1916)
hd=mk(28665,'Sea Garden',"Sea Garden (the file prints 1916).",HD,1916)
w1=mk(51997,'Al Que Quiere!',"A Book of Poems: Al Que Quiere! (the file prints Copyright, 1917).",WC,1917)
w2=mk(35667,'Sour Grapes',"Sour Grapes (the file prints Copyright, 1921).",WC,1921)
dv=mk(9323,'Foliage',"Foliage: Various Poems (the file prints 1913).",WHD,1913)
Me,Su,Ye,Re,Dr,DH,Fu='Melancholy','Sublime','Yearning','Resolve','Dread','Dark Humor','Fury'
E1=[
r1('Sorrow like a ceaseless rain','Or what shoes I wear.','Sorrow',Me,'Death',sn=2),
r1("I'll keep a little tavern",'A long time ago.','Tavern',Ye,'Love',sn=2),
s2('The trees along this city street','I know what sound is there.','City Trees',Ye,'Earth'),
s2('No matter what I say','Nothing in this place.','Eel-Grass',Ye,'Earth'),
s2('There will be rose and rhododendron','Only the grace from simple stone','Elegy Before Death',Me,'Death'),
s2('Mine is a body that should die at sea','dead for a year','Burial',DH,'Death'),
s2('Heap not on this mound','With the dust upon her eyes.','Epitaph, from Memorial to D. C.',Me,'Death'),
s2('And you as well must die','beloved above all else that dies','Sonnet — And You as Well Must Die, Beloved Dust',Me,'Death',hook='And you as well must die, beloved dust,\nAnd all your beauty stand you in no stead;'),
ls('I am not yours, not lost in you','A taper in a rushing wind.','I Am Not Yours',Ye,'Love'),
ls('There is no magic any more','For all its peace.','After Love',Me,'Love'),
ls('The park is filled with night and fog','Why am I crying after love?','Spring Night',Ye,'Love',pen=0,hook='O beauty, are you not enough?\nWhy am I crying after love?'),
ls('When I have ceased to break my wings','And taken in exchange','Songs out of Sorrow — Wisdom',Re,'Art',hook='Life will have given me the Truth,\nAnd taken in exchange—my youth.'),
ls('They came to tell your faults to me','Your faults had made me love you more.','Faults',DH,'Love'),
ls('I am the still rain falling','Oh, be for me the sky!','Moods',Ye,'Love'),
h1('I look into my glass','With throbbings of noontide.','I Look Into My Glass',Me,'Death',sn=3),
h2("O 'Melia, my dear",'ruined,','The Ruined Maid',DH,'Love',pen=0,hook='“O didn’t you know I’d been ruined?” said she.'),
h3('Close up the casement','Too tart the fruit it brought','Shut Out That Moon',Me,'Love'),
h3('She turned in the high pew','Mount Ephraim','A Church Romance',Ye,'Love'),
h4('O the opal and the sapphire','will see it nevermore','Beeny Cliff',Ye,'Love',noroman=1,dc2=1),
h4('As I drive to the junction','Never again.','At Castle Boterel',Me,'Love',noroman=1,hook='And I shall traverse old love’s domain\nNever again.'),
h4('Ah, are you digging on my grave','It was your resting-place','Ah, Are You Digging on My Grave?',DH,'Death',sn=3),
h4('You did not walk with me','Of the look of a room on returning thence.','The Walk',Me,'Love',hook='Only that underlying sense\nOf the look of a room on returning thence.'),
]
E2=[
y1('Bald heads forgetful','Should their Catullus walk that way','The Scholars',DH,'Art'),
y1('I am worn out with dreams','Among the streams.','Men Improve with the Years',Me,'Love',pen=0,hook='I am worn out with dreams;\nA weather-worn, marble triton\nAmong the streams;'),
y1('Others because you did not keep','Suddenly I meet your face.','A Deep-Sworn Vow',Ye,'Love'),
y2('Suddenly I saw the cold','By the injustice of the skies for punishment','The Cold Heaven',Dr,'God',hook='Suddenly I saw the cold and rook-delighting Heaven'),
y3('The fascination of what','pull out the bolt',"The Fascination of What's Difficult",Fu,'Art',sn=2,hook="The fascination of what's difficult\nHas dried the sap out of my veins, and rent\nSpontaneous joy and natural content\nOut of my heart."),
y3('Wine comes in at the mouth','I look at you, and I sigh.','A Drinking Song',Ye,'Love'),
y3('Though leaves are many','wither into the truth','The Coming of Wisdom with Time',Re,'Art'),
y3('All things can tempt me','deafer than a fish','All Things Can Tempt Me',DH,'Art',sn=2,hook='All things can tempt me from this craft of verse:'),
f1('Out walking in the frozen swamp','slow smokeless burning of decay','The Wood-Pile',Me,'Earth',hook='To warm the frozen swamp as best it could\nWith the slow smokeless burning of decay.'),
f1('I had for my winter evening walk',"At ten o'clock of a winter eve",'Good Hours',Me,'Earth',hook='I had for my winter evening walk—\nNo one at all with whom to talk,'),
f1("I'm going out to clean the pasture spring",'be gone long','The Pasture',Ye,'Earth',pen=2,hook="I sha'n't be gone long.—You come too."),
f2('By June our brook','for what they are','Hyla Brook',Su,'Earth',hook='We love the things we love for what they are.'),
f2('When a friend calls to me','For a friendly visit','A Time to Talk',Re,'Love'),
f2('I wonder about the trees','But I shall be gone','The Sound of Trees',Ye,'Earth',hook='I shall have less to say,\nBut I shall be gone.'),
f2('You come to fetch me from my work','shedding the earth crumbs','Putting in the Seed',Su,'Earth',hook='How Love burns through the Putting in the Seed'),
d1('I taste a liquor never brewed','Leaning against the sun!','I taste a liquor never brewed',Su,'Earth'),
d1('I never saw a moor','As if the chart were given.','I never saw a moor',Re,'God'),
d3('There is no frigate like a book','That bears a human soul!','There is no frigate like a book',Su,'Art'),
d3('A word is dead','That day.','A word is dead',Re,'Art'),
d1('This is my letter to the world','Judge tenderly of me!','This is my letter to the world',Ye,'Art'),
d3('We never know how high we are','For fear to be a king.','We never know how high we are',Re,'God'),
d3('To make a prairie','If bees are few.','To make a prairie',Su,'Earth'),
d1('I had no time to hate','Was large enough for me.','I had no time to hate',Re,'Love'),
]
E3=[
ow('He sat in a wheeled chair','And put him into bed','Disabled',Me,'War',hook='He sat in a wheeled chair, waiting for dark,'),
a1('You are beautiful and faded','That its sparkle may amuse you.','A Lady',Ye,'Love'),
hd('The white violet','a star edges with its fire','Sea Violet',Su,'Earth'),
hd('You crash over the trees','a green stone.','Storm',Fu,'Earth'),
hd('The light beats upon me','among the crevices of the rocks.','Mid-day',Dr,'Earth'),
hd('Amber husk','as your bright leaf?','Sea Poppies',Su,'Earth'),
w1('I will teach you my townspeople','I think you are','Tract',DH,'Death',hook='I will teach you my townspeople\nhow to perform a funeral—'),
w1('Oh strong-ridged and deeply hollowed','Must you have a part in everything?','Smell!',DH,'Earth'),
w1('When I was younger','of vast import to the nation.','Pastoral — When I Was Younger',Re,'Art',hook='No one\nwill believe this\nof vast import to the nation.'),
w1('I lie here thinking of you','wine-red selvage of the west','Love Song — I Lie Here Thinking of You',Ye,'Love'),
w2('They call me and I go','with compassion.','Complaint',Me,'Love'),
w2('I have had my dream','decide to dream no more','Thursday',Re,'Art'),
dv('My youth was my old age','Till this late hour.','My Youth',Me,'Death'),
dv("God's pity on poor kings",'On some poor king.','Poor Kings',DH,'War'),
]
DWX="Recollections of a Tour Made in Scotland, A.D. 1803, from Journals of Dorothy Wordsworth, edited by William Knight, vol. II, Project Gutenberg #42857; dated by the tour."
def dw(a,t,mood,shelf,**k): return G(42857,'Journals of Dorothy Wordsworth, vol. II, Project Gutenberg #42857',a=a,title='Recollections of a Tour Made in Scotland — '+t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date='1803',y=1803,ex=DWX,**k,**DWW)
def lh(gid,a,t,mood,shelf,ch,**k): return G(gid,f'Glimpses of Unfamiliar Japan, Project Gutenberg #{gid}',a=a,title='Glimpses of Unfamiliar Japan — '+t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date='1894',y=1894,ex=f"Glimpses of Unfamiliar Japan (1894; per Wikipedia's article on the book), Project Gutenberg #{gid}, from the chapter {ch}.",**k,**LH)
E4=[
dw('The sun had been set for some time','Stepping Westward',Ye,'Earth',cut='The sun had been set for some time',end='glowing with the departed sun.',hook='I cannot describe how affecting this simple expression was in that remote place, with the western sky in front, yet glowing with the departed sun.'),
dw('She happened to say that she was a stranger in that place','A Joy Lighted Up Her Countenance',Ye,'Love',cut='She happened to say',end='her eyes filled with tears.',hook='when I told her that I had been there, a joy lighted up her countenance which I shall never forget,'),
lh(8133,'Another fact of prime importance to remember','The Beauty of Stones',Su,'Art','In a Japanese Garden',end='cannot be revealed to you.',hook='Until you can feel, and keenly feel, that stones have character, that stones have tones and values, the whole artistic meaning of a Japanese garden cannot be revealed to you.'),
lh(8133,'Still for a little while looking back','Sayonara',Ye,'Earth','Sayonara!',hook='Then only faint blue water, faint blue mists, faint blues and greens and greys of peaks looming through varying distance, and beyond all, towering ghost-white into the east, the glorious spectre of Daisen.'),
]
