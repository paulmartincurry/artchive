SCK=M('Stephen Crane','United States','Americas',55,'Poem','Poem')
HO=M('A. E. Housman','England','Europe',58,'Poem','Poem')
ET=M('Edward Thomas','England','Europe',52,'Poem','Poem')
JM=M('John Masefield','England','Europe',55,'Poem','Poem')
WD=M('Walter de la Mare','England','Europe',55,'Poem','Poem')
RB=M('Rupert Brooke','England','Europe',55,'Poem','Poem')
STE=M('Sara Teasdale','United States (New York)','Americas',55,'Poem','Poem')
JKI=M('Joyce Kilmer','United States (New Jersey)','Americas',55,'Poem','Poem')
VL=M('Vachel Lindsay','United States (Springfield, Illinois)','Americas',50,'Poem','Poem')
JF=M('James Elroy Flecker','England','Europe',48,'Poem','Poem')
GMH=M('Gerard Manley Hopkins','England / Ireland','Europe',58,'Poem','Poem')
EAR=M('Edwin Arlington Robinson','United States (Gardiner, Maine)','Americas',52,'Poem','Poem')
EW=M('Elinor Wylie','United States','Americas',50,'Poem','Poem')
HB=M('Henry Walter Bates','Brazil (Amazon)','Americas',48,'Prose','Natural history')
FP=M('Francis Parkman','United States (Great Plains)','Americas',48,'Prose','Travel writing')
LHK=M('Lafcadio Hearn','Japan','Asia',52,'Prose','Ghost story')
MA2=M('Mary Austin','United States (California desert)','Americas',50,'Prose','Nature essay')
MUR=M('John Muir','United States (Sierra Nevada)','Americas',52,'Prose','Nature writing')
HDT=M('Henry David Thoreau','United States (Maine)','Americas',55,'Prose','Travel writing')
POEMX=" The whole poem, line breaks kept (indents not kept)."
def wk(a,pe,mood,shelf,**k): return G(9870,'War Is Kind, Project Gutenberg #9870',a=a,pe=pe,poem=1,wrapc=1,title='War Is Kind — '+k.pop('t'),shelf=shelf,mood=mood,hook=k.pop('hook',None),date='1899',y=1899,ex="War Is Kind (New York: Frederick A. Stokes, 1899; the file prints 1899), Project Gutenberg #9870. The book's poems are untitled; titled by the book and the poem's first words."+POEMX,**SCK,**k)
def hl(a,pe,mood,shelf,**k): return G(7848,'Last Poems, Project Gutenberg #7848',a=a,pe=pe,poem=1,rn=1,title='Last Poems, {rn}'+k.pop('tt',''),shelf=shelf,mood=mood,hook=k.pop('hook',None),date='1922',y=1922,ex="Last Poems (1922; the author's preface in the file is dated September 1922), Project Gutenberg #7848. Titled by the poem's number in the book."+POEMX,**HO,**k)
def et(a,pe,t,mood,shelf,**k): return G(22732,'Last Poems, Project Gutenberg #22732',a=a,pe=pe,poem=1,wrapc=1,title=t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date='1918',y=1918,ex="Last Poems (London: Selwyn & Blount, 1918; per Wikipedia's article on Thomas, and the file prints 1918), Project Gutenberg #22732; Thomas was killed at Arras in April 1917."+POEMX+" The first word, set in capitals, given in ordinary case.",**ET,**k)
def jm(a,pe,t,mood,shelf,**k): return G(52761,'Salt-Water Ballads, Project Gutenberg #52761',a=a,pe=pe,sn=2,poem=1,wrapc=1,title=t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date='1902',y=1902,ex="Salt-Water Ballads (1902, Masefield's first collection; per Wikipedia's article on him), Project Gutenberg #52761 (the Macmillan reprint)."+POEMX,**JM,**k)
def wd(a,pe,t,mood,shelf,**k): return G(22569,'The Listeners and Other Poems, Project Gutenberg #22569',a=a,pe=pe,poem=1,title=t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date='1912',y=1912,ex="The Listeners and Other Poems (1912; per Wikipedia's article on de la Mare), Project Gutenberg #22569."+POEMX,**WD,**k)
def pp(a,pe,t,mood,shelf,**k): return G(3753,'Peacock Pie, Project Gutenberg #3753',a=a,pe=pe,poem=1,title=t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date='1913',y=1913,ex="Peacock Pie (1913; per Wikipedia's article on de la Mare), Project Gutenberg #3753."+POEMX,**WD,**k)
def rb(a,pe,t,mood,shelf,**k): return G(262,'The Collected Poems of Rupert Brooke, Project Gutenberg #262',a=a,pe=pe,poem=1,title=t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date=k.pop('date','1915'),y=k.pop('y',1915),ex="The Collected Poems of Rupert Brooke (1915 edition, as the file says), Project Gutenberg #262."+k.pop('ex3','')+POEMX,**RB,**k)
def te(a,pe,t,mood,shelf,**k): return G(591,'Flame and Shadow, Project Gutenberg #591',a=a,pe=pe,poem=1,title=t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date='1920',y=1920,ex="Flame and Shadow (1920; per Wikipedia's article on Teasdale), Project Gutenberg #591."+POEMX,**STE,**k)
def jk2(a,pe,t,mood,shelf,**k): return G(263,'Trees and Other Poems, Project Gutenberg #263',a=a,pe=pe,poem=1,title=t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date='1914',y=1914,ex="Trees and Other Poems (1914; per Wikipedia's article on the poem Trees, which first appeared in Poetry in August 1913), Project Gutenberg #263."+POEMX,**JKI,**k)
def ear(a,pe,t,mood,shelf,**k): return G(313,'The Children of the Night, Project Gutenberg #313',a=a,pe=pe,poem=1,title=t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date='1897',y=1897,ex="The Children of the Night (1897; per Wikipedia's article on Robinson), Project Gutenberg #313."+POEMX,**EAR,**k)
def ew(a,pe,t,mood,shelf,**k): return G(6682,'Nets to Catch the Wind, Project Gutenberg #6682',a=a,pe=pe,poem=1,title=t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date='1921',y=1921,ex="Nets to Catch the Wind (1921, Wylie's first commercial book of poems; per Wikipedia's article on her), Project Gutenberg #6682."+POEMX,**EW,**k)
E1=[
wk('I explain the silvered passing','For long and in loneliness.','Melancholy','Love',t='I Explain the Silvered Passing of a Ship',pen=2),
wk('Fast rode the knight','Dead at foot of castle wall.','Dread','War',t='Fast Rode the Knight'),
wk('You tell me this is God?','A burning candle and an ass.','Dark Humor','God',t='You Tell Me This Is God?'),
wk('A newspaper is a collection of half-injustices','Roaming through a fenceless world.','Dark Humor','War',t='A Newspaper',hook='A newspaper is a collection of half-injustices\nWhich, bawled by boys from mile to mile,\nSpreads its curious opinion\nTo a million merciful and sneering men'),
wk('The wayfarer,','"Doubtless there are other roads."','Dark Humor','God',t='The Wayfarer',hook='"Well," he mumbled at last,\n"Doubtless there are other roads."'),
wk('There was a man with tongue of wood','And with that the singer was content.','Sublime','Art',t='There Was a Man with Tongue of Wood'),
wk('Aye, workman, make me a dream','And let there be a man walking thereon.','Yearning','Love',t='Aye, Workman, Make Me a Dream'),
wk('There was one I met upon the road','"Poor soul," he said.','Melancholy','God',t='There Was One I Met upon the Road',hook='At last, I cried out:\n"But I have non other."\nHe looked at me\nWith kinder eyes.\n"Poor soul," he said.'),
hl('Could man be drunk for ever','Their hands upon their hearts.','Melancholy','Death'),
hl('The laws of God, the laws of man','These foreign laws of God and man.','Fury','God',hook='I, a stranger and afraid\nIn a world I never made.'),
hl('The chestnut casts his flambeaux','Shoulder the sky, my lad, and drink your ale.','Resolve','Death',hook='Bear them we can, and if we can we must.\nShoulder the sky, my lad, and drink your ale.'),
hl('The night is freezing fast','And wears the turning globe.','Melancholy','Death'),
hl('Tell me not here, it needs not saying','If they are mine or no.','Sublime','Earth',hook='For nature, heartless, witless nature,\nWill neither care nor know'),
hl('Soldier from the wars returning','At the inn of night for aye.','Melancholy','War'),
hl('Yonder see the morning blink','And all\'s to do again.','Dark Humor','Death'),
et('WHAT matter makes my spade','Once laughed, or wept, in this same light of day.','Digging (What matter makes my spade)','Sublime','Death'),
et('IN the gloom of whiteness','On the child crying for the bird of the snow.','Snow','Melancholy','Earth'),
et('THIS ploughman dead in battle','More sound in France--that, too, he secret keeps.','A Private','Melancholy','War'),
et('THERE are so many things I have forgot','a pure thrush word.','The Word','Yearning','Earth',hook='Some things I have forgot that I forget.'),
et('THE Past is a strange land','That naught can stir or stain like this.','Parting','Melancholy','Love'),
et('WHAT does it mean? Tired','Flies what yet lives in me. Beauty is there.','Beauty','Yearning','Art',hook='There I find my rest, and through the dusk air\nFlies what yet lives in me. Beauty is there.'),
et('ALL day and night, save winter','Or so men think who like a different tree.','Aspens','Resolve','Art',hook='We cannot other than an aspen be\nThat ceaselessly, unreasonably grieves,\nOr so men think who like a different tree.'),
]
E2=[
jm('I must down to the seas again','long trick’s over.','Sea-Fever','Yearning','Earth'),
jm('It is good to be out on the road','the dear wild cry of the birds.','Tewkesbury Road','Yearning','Earth'),
jm('In the harbour, in the island','Of the steady Trade Winds blowing.','Trade Winds','Sublime','Earth',pen=3),
jm('It’s a warm wind, the west wind','the land where I belong.','The West Wind','Yearning','Earth',hook='It’s a warm wind, the west wind, full of birds’ cries;\nI never hear the west wind but tears are in my eyes.'),
jm('When the last sea is sailed','the fair ports of home.','D’Avalos’ Prayer','Sublime','Death'),
jm('Clean, green, windy billows','whitening of the dead men’s skulls.','Cardigan Bay','Dread','Earth'),
wd('\'Is there anybody there?\' said the Traveller','When the plunging hoofs were gone.','The Listeners','Dread','Death',hook="'Is there anybody there?' said the Traveller,\nKnocking on the moonlit door"),
wd('Softly along the road of evening','\'Rest, rest, and rest again.\'','Nod','Melancholy','Death'),
wd('There were three cherry trees once','That happy and beautiful lady.','The Three Cherry Trees','Melancholy','Love'),
pp('Slowly, silently, now the moon','By silver reeds in a silver stream.','Silver','Sublime','Earth'),
pp('Some one came knocking','At all, at all, at all.','Some One','Dread','Earth',sn=2),
pp('Who said, \'Peacock Pie?\'','And quiet did quiet remain.','The Song of the Mad Prince','Melancholy','Death'),
rb('When the white flame in us is gone','One moment, what it is to love.','Dust','Yearning','Love',hook='When the white flame in us is gone,\nAnd we that lost the world\'s delight\nStiffen in darkness, left alone\nTo crumble in our separate night;'),
rb('Now, God be thanked','And the worst friend and enemy is but Death.','1914 — Peace','Fury','War',date='1914; published 1915',y=1914,ex3=" One of the five sonnets of 1914, written late that year."),
rb('Blow out, you bugles','And we have come into our heritage.','1914 — The Dead','Resolve','War',date='1914; published 1915',y=1914,ex3=" One of the five sonnets of 1914, written late that year."),
rb('These hearts were woven','A width, a shining peace, under the night.','1914 — These Hearts Were Woven','Sublime','War',date='1914; published 1915',y=1914,ex3=" One of the five sonnets of 1914, written late that year."),
rb('Fish (fly-replete','There shall be no more land, say fish.','Heaven','Dark Humor','God',hook='And in that Heaven of all their wish,\nThere shall be no more land, say fish.'),
rb('Breathless, we flung us on the windy hill','-- And then you suddenly cried, and turned away.','The Hill','Melancholy','Love'),
rb('Tenderly, day that I have loved','Day that I loved, day that I loved, the Night is here!','Day That I Have Loved','Melancholy','Death'),
]
E3=[
te('Alone in the night','Of so much majesty.','Stars','Sublime','God'),
te('How many million Aprils came','May bear the scar of you.','Blue Squills','Yearning','Earth'),
te('Into my heart\'s treasury','Of a lovely thing.','The Coin','Resolve','Love'),
te('I must have passed the crest','The rest of the way will be only going down.','The Long Hill','Melancholy','Death'),
te('If you have forgotten water lilies','And the shadow of mountains will not fall on your heart.','Water Lilies','Melancholy','Love'),
te('It will not hurt me when I am old','It will not hurt me when I am old.','Moonlight','Melancholy','Death',pen=2),
te('Oh, I could let the world go by','In silver on the jewel-weeds!','Lost Things','Yearning','Earth'),
te('Waves are the sea\'s white daughters','But I must stay at home.','Pain','Melancholy','Earth'),
jk2('I think that I shall never see','But only God can make a tree.','Trees','Sublime','God'),
jk2('Whenever I walk to Suffern','a house with a broken heart.','The House with Nobody in It','Melancholy','Love'),
G(1021,'The Congo and Other Poems, Project Gutenberg #1021',a='It is portentous, and a thing of state',pe='That he may sleep upon his hill again?',poem=1,title='Abraham Lincoln Walks at Midnight',shelf='War',mood='Melancholy',hook=None,date='1914',y=1914,ex="The Congo and Other Poems (1914; per Wikipedia's article on Lindsay, which dates The Congo to 1914), Project Gutenberg #1021. The subtitle in the file, In Springfield, Illinois, left off."+POEMX,**VL),
G(3039,'Forty-Two Poems, Project Gutenberg #3039',a='I who am dead a thousand years',pe='To greet you.  You will understand.',poem=1,title='To a Poet a Thousand Years Hence',shelf='Art',mood='Yearning',hook=None,date='1911',y=1911,ex="Forty-Two Poems (J. M. Dent & Sons, 1911, a reissue of Thirty-Six Poems of 1910 with six new; per Wikipedia's article on Flecker), Project Gutenberg #3039."+POEMX,**JF),
G(22403,'Poems of Gerard Manley Hopkins, Project Gutenberg #22403',a='ELECTED Silence, sing to me',pe='Your spouse not laboured-at nor spun.',poem=1,title='The Habit of Perfection',shelf='God',mood='Sublime',hook=None,date='1866; published 1918',y=1866,ex="Poems of Gerard Manley Hopkins, now first published, edited by Robert Bridges (1918), Project Gutenberg #22403; Bridges dates the poem 1866."+POEMX+" The first word, set in capitals, given in ordinary case.",**GMH),
ear('I cannot find my way','I feel the coming glory of the Light!','Credo','Resolve','God'),
ear('They are all gone away','There is nothing more to say.','The House on the Hill','Melancholy','Death',pen=4),
ear('I did not think that I should find them there','Clipping the same sad alnage of the years.','The Clerks','Melancholy','Art'),
ear('Because he puts the compromising chart','the divine heart of man.','Zola','Fury','Art'),
ear('There is a drear and lonely tract of hell','I heard the dead men singing in the sun.','Supremacy','Dread','Death'),
ew('The old moon is tarnished','In silvery light.','Sea Lullaby','Dread','Earth'),
ew('Better to see your cheek grown hollow','After the milk-white hounds of the moon.','Madman’s Song','Yearning','Art'),
]
def ba(a,t,mood,shelf,hook=None,**k): return G(2440,'The Naturalist on the River Amazons, Project Gutenberg #2440',a=a,title=f'The Naturalist on the River Amazons — {t}',shelf=shelf,mood=mood,hook=hook,date='1863',y=1863,ex="The Naturalist on the River Amazons (1863; per Wikipedia's article on the book), Project Gutenberg #2440, the unabridged text.",**HB,**k)
def ma(a,t,mood,shelf,hook=None,**k): return G(365,'The Land of Little Rain, Project Gutenberg #365',a=a,title=f'The Land of Little Rain — {t}',shelf=shelf,mood=mood,hook=hook,date='1903',y=1903,ex="The Land of Little Rain (1903; per Wikipedia's article on the book), Project Gutenberg #365.",**MA2,**k)
def hk(a,t,mood,shelf,hook=None,**k): return G(1210,'Kwaidan, Project Gutenberg #1210',a=a,title=f'Kwaidan — {t}',shelf=shelf,mood=mood,hook=hook,date='1904',y=1904,ex="Kwaidan: Stories and Studies of Strange Things (1904; per Wikipedia's article on the book), Project Gutenberg #1210; Hearn's retelling of a Japanese tale. Footnote marks left off.",**LHK,**k)
E4=[
ba('We often read, in books of travels, of the silence','The Silence and Gloom of the Forest','Dread','Earth','We often read, in books of travels, of the silence and gloom of the Brazilian forests. They are realities, and the impression deepens on a longer acquaintance.'),
ba('_June 2, 1859._','A Last View of the Glorious Forest','Melancholy','Earth','On the evening of the 3rd of June, I took a last view of the glorious forest for which I had so much love, and to explore which I had devoted so many years.',cut='On the evening of the 3rd',end='was broken.'),
G(1015,'The Oregon Trail, Project Gutenberg #1015',a='But all our hopes were delusive',title='The Oregon Trail — Prairie Thunder',shelf='Earth',mood='Sublime',hook='The thunder here is not like the tame thunder of the Atlantic coast.',date='1849',y=1849,ex="The Oregon Trail: Sketches of Prairie and Rocky-Mountain Life (serialised from 1847, published as a book in 1849; per Wikipedia's article on the book), Project Gutenberg #1015.",**FP),
G(1015,'The Oregon Trail, Project Gutenberg #1015',a='I used to lie languid and dreamy',title='The Oregon Trail — A Spirit of Energy in Mountains',shelf='Earth',mood='Resolve',hook='There is a spirit of energy and vigor in mountains, and they impart it to all who approach their presence.',date='1849',y=1849,ex="The Oregon Trail: Sketches of Prairie and Rocky-Mountain Life (serialised from 1847, published as a book in 1849; per Wikipedia's article on the book), Project Gutenberg #1015.",end='approach their presence.',**FP),
hk('“Poor, poor Hōïchi!” the priest exclaimed','Hōïchi the Earless','Dread','Death','Everywhere upon your body the holy texts had been written—except upon your ears!'),
hk('“My name is O-Tei; and you are Nagao','The Story of O-Tei','Yearning','Love','And therefore I came back.'),
hk('“I can give no man shelter,” the recluse','Jikininki','Dread','Death','I am ashamed only that you should have seen me in my real shape'),
hk('All this and more is told in the legends','Hōrai','Yearning','God','It is not true that sorrow and death never enter Hōrai;—neither is it true that there is not any winter.'),
ma('For all the toll the desert takes of a man','The Communion of the Stars','Sublime','Earth','For all the toll the desert takes of a man it gives compensations, deep breaths, deep sleep, and the communion of the stars.'),
ma('This is the sense of the desert hills','Room Enough and Time Enough','Sublime','Earth','This is the sense of the desert hills, that there is room enough and time enough.'),
ma('All mountain streets have streams to thread them','Beauty and Madness and Death and God','Dread','God','You will find it forsaken of most things but beauty and madness and death and God.'),
ma('The wind, too, is a besom','It Takes Man to Leave Scars','Resolve','Earth','It takes man to leave unsightly scars on the face of the earth.',end='long after the wattles of the huts have warped in the brush heaps.'),
G(32540,'My First Summer in the Sierra, Project Gutenberg #32540',a='_June 13._ Another glorious Sierra day',title='My First Summer in the Sierra, 13 June 1869 — True Freedom',shelf='Earth',mood='Sublime',hook='Another glorious Sierra day in which one seems to be dissolved and absorbed and sent pulsing onward we know not where.',date='1869; published 1911',y=1869,ex="My First Summer in the Sierra (Houghton Mifflin, 1911; per Wikipedia's article on Muir), Project Gutenberg #32540, from the journal of his summer of 1869. Dated by the entry.",**MUR),
G(60929,'Our National Parks, Project Gutenberg #60929',a='In New Zealand, the Te Pueia',title='Our National Parks — Climb the Mountains',shelf='Earth',mood='Resolve',hook='Climb the mountains and get their good tidings. Nature’s peace will flow into you as sunshine flows into trees.',date='1901',y=1901,cut='Nothing can be done well',end='never fail.',ex="Our National Parks (Houghton Mifflin, 1901; per Wikipedia's article on Muir), Project Gutenberg #60929. Paragraph trimmed to the passage around the pull quote.",**MUR),
G(42500,'The Maine Woods, Project Gutenberg #42500',a='Perhaps I most fully realized that this was primeval',title='The Maine Woods — Contact! Contact!',shelf='Earth',mood='Sublime',hook='Talk of mysteries! Think of our life in nature,--daily to be shown matter, to come in contact with it,--rocks, trees, wind on our cheeks!',date='1848; collected 1864',y=1848,cut='I stand in awe of my body',ex="The Maine Woods (1864; per Wikipedia's article on the book), Project Gutenberg #42500, from Ktaadn, first published in The Union Magazine in 1848. Paragraph trimmed to the passage around the pull quote; the italics marks dropped.",**HDT),
]
