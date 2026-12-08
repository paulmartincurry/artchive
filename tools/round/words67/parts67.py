EM=M('Edna St. Vincent Millay','United States','Americas',60,'Poem','Poem')
WHD=M('W. H. Davies','Wales / England','Europe',50,'Poem','Poem')
JF=M('James Elroy Flecker','England','Europe',48,'Poem','Poem')
MUR=M('John Muir','United States (Sierra Nevada)','Americas',52,'Prose','Nature writing')
HDT=M('Henry David Thoreau','United States (Maine)','Americas',55,'Prose','Travel writing')
CD=M('Charles Darwin','England / South America','Americas',58,'Prose','Travel journal')
LH=M('Lafcadio Hearn','Japan','Asia',52,'Prose','Travel writing')
POEMX=" The whole poem, line breaks kept (indents not kept)."
REN="Renascence and Other Poems (1917; per Wikipedia's article on Millay), Project Gutenberg #109."+POEMX
SEC="Second April (1921; per Wikipedia's article on Millay), Project Gutenberg #1247."+POEMX
FOL="Foliage: Various Poems (the file prints 1913), Project Gutenberg #9323."+POEMX
F42="Forty-Two Poems (J. M. Dent & Sons, 1911, a reissue of Thirty-Six Poems of 1910 with six new; per Wikipedia's article on Flecker), Project Gutenberg #3039."+POEMX
MOC="The Mountains of California (1894; per Wikipedia's article on Muir), Project Gutenberg #10012"
def po(gid,src,ex,meta,a,pe,t,mood,shelf,y,**k): return G(gid,src,a=a,pe=pe,poem=1,title=t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date=str(y),y=y,ex=ex,**k,**meta)
def r1(*a,**k): return po(109,'Renascence and Other Poems, Project Gutenberg #109',REN,EM,*a,y=1917,sn=2,**k)
def s2(*a,**k): return po(1247,'Second April, Project Gutenberg #1247',SEC,EM,*a,y=1921,**k)
def dv(*a,**k): return po(9323,'Foliage, Project Gutenberg #9323',FOL,WHD,*a,y=1913,**k)
def fl(*a,**k): return po(3039,'Forty-Two Poems, Project Gutenberg #3039',F42,JF,*a,y=1911,**k)
def mu(a,t,mood,shelf,ch,**k): return G(10012,'The Mountains of California, Project Gutenberg #10012',a=a,title='The Mountains of California — '+t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date='1894',y=1894,ex=MOC+', from the chapter '+ch+'.',**k,**MUR)
def th(a,t,mood,shelf,date,y,part,**k): return G(42500,'The Maine Woods, Project Gutenberg #42500',a=a,title='The Maine Woods — '+t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date=date,y=y,ex="The Maine Woods (1864; per Wikipedia's article on the book), Project Gutenberg #42500, from "+part,**k,**HDT)
def dw(a,t,mood,shelf,**k): return G(944,'The Voyage of the Beagle, Project Gutenberg #944',a=a,title='The Voyage of the Beagle — '+t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date='1839; revised 1845',y=1839,ex="Journal of Researches (1839; the Gutenberg text is the revised edition of 1845), Project Gutenberg #944."+k.pop('x',''),**k,**CD)
KT="Ktaadn, which the file's introductory note says was first printed in The Union Magazine in 1848."
CHE="Chesuncook, which the file's introductory note says was published in The Atlantic Monthly in 1858."
E1=[
r1('I will be the gladdest thing','And then start down!','Afternoon on a Hill','Sublime','Earth'),
r1('She is neither pink nor pale','And she never will be all mine.','Witch-Wife','Yearning','Love',pen=2),
r1('Love has gone and left me and the days are all alike',"There's this little street and this little house.",'Ashes of Life','Melancholy','Love'),
r1('This door you might not open, and you did','This now is yours.  I seek another place.','Bluebeard','Resolve','Love',hook='This door you might not open, and you did;'),
s2('Death devours all lovely things','Now that love is perished?','Passer Mortuus Est','Melancholy','Death'),
s2('People that build their houses inland','One salt taste of the sea once more?','Inland','Yearning','Earth'),
s2('I looked in my heart while the wild swans went over','The town again, trailing your legs and crying!','Wild Swans','Yearning','Earth'),
s2('Only until this cigarette is ended','Upon a hill, after the sun has set.','Only Until This Cigarette Is Ended','Melancholy','Love',hook='Only until this cigarette is ended,\nA little moment at the end of all,'),
dv('My mind has thunderstorms','And joyful singing birds.','Thunderstorms','Melancholy','Art'),
dv('Good morning, Life--and all','Things glad and beautiful.','A Greeting','Sublime','Earth'),
dv('I saw the fog grow thick','A blind man led me home.','The Fog','Dread','Earth'),
fl('A linnet who had lost her way','To draw a brother to his side.','Tenebris Interlucentem','Melancholy','Death'),
fl('I am afraid to think about my death','A living mouse than dead as a man dies.',"No Coward's Song",'Dread','Death'),
fl('We that were friends to-night have found','Who have no children at their knees.','We That Were Friends','Melancholy','Love'),
fl('We are they who come faster than fate','And the dead to the desert we','War Song of the Saracens','Fury','War',wraps=9,hook='We are they who come faster than fate: we are they who ride early or late:'),
]
E2=[
mu('We all travel the milky way together','We All Travel the Milky Way Together','Sublime','Earth','A Wind-Storm in the Forests',hook='We all travel the milky way together, trees and men;'),
mu('When I arrived at the village about sundown','Defrauded of All the Glory','Dark Humor','Earth','The River Floods'),
mu('As I gazed on the impressive scene','So Fresh, So Joyous, So Immortal','Sublime','Earth','A Wind-Storm in the Forests'),
mu('He is the mountain streams','The Water-Ouzel','Sublime','Earth','The Water-Ouzel',hook='While water sings, so must he, in heat or cold, calm or storm, ever attuning his voice in sure accord; low in the drought of summer and the drought of winter, but never silent.'),
mu('One never tires of this bright chip of nature','The Douglas Squirrel','Dark Humor','Earth','The Douglas Squirrel',hook='He is the mocking-bird of squirrels, pouring forth mixed chatter and song like a perennial fountain;'),
mu('Now came the solemn, silent evening','The Alpenglow','Sublime','God','A Near View of the High Sierra',end='stood hushed and waiting like devout worshipers.',hook='This was the alpenglow, to me one of the most impressive of all the terrestrial manifestations of God.'),
th('The tops of mountains are among the unfinished parts of the globe','The Unfinished Parts of the Globe','Sublime','God','1848; collected 1864',1848,KT,end='Only daring and insolent men, perchance, go there.',hook='The tops of mountains are among the unfinished parts of the globe, whither it is a slight insult to the gods to climb and pry into their secrets, and try their effect on our humanity.'),
th('What a place to live, what a place to die','What a Place to Live','Sublime','Death','1848; collected 1864',1848,KT,hook='What a place to live, what a place to die and be buried in!'),
th('Strange that so few ever come to the woods','Better Alive Than Dead','Resolve','Earth','1858; collected 1864',1858,CHE,hook='Every creature is better alive than dead, men and moose and pine trees, and he who understands it aright will rather preserve its life than destroy it.'),
th('Is it the lumberman, then, who is the friend','As Immortal as I Am','Sublime','Earth','1864',1864,"Chesuncook (1858 in The Atlantic Monthly, per the file's introductory note; dated here by the book, since the passage's last sentence is the book's).",cut='It is not their bones or hide or tallow',hook='It is as immortal as I am, and perchance will go to as high a heaven, there to tower above me still.'),
th('I was exceedingly interested by this phenomenon','A Light Shining in the Darkness','Sublime','Earth','1864',1864,'The Allegash and East Branch (the passage is about phosphorescent wood found at a night camp).',hook='I little thought that there was such a light shining in the darkness of the wilderness for me.'),
dw('January 1st 1835','New Year, 1835','Dark Humor','Earth',hook='Thank God, we are not destined here to see the end of it, but hope then to be in the Pacific Ocean, where a blue sky tells one there is a heaven,--a something beyond the clouds above our heads.'),
dw('February 20th.--This day has been memorable in the annals of Valdivia','The Earthquake at Valdivia','Dread','Earth',cut='A bad earthquake at once destroys',end='which hours of reflection would not have produced.',hook='A bad earthquake at once destroys our oldest associations: the earth, the very emblem of solidity, has moved beneath our feet like a thin crust over a fluid;'),
dw('On the 19th of August we finally left the shores of Brazil','Leaving Brazil','Fury','War',end='even to remonstrate.',hook='I thank God, I shall never again visit a slave-country.'),
dw('Among the other most remarkable spectacles which we have beheld','The Southern Cross','Sublime','Earth',hook='in seeing the laboured works of man in a moment overthrown, we feel the insignificance of his boasted power.'),
G(8130,'Glimpses of Unfamiliar Japan, first series, Project Gutenberg #8130',a="'Do not fail to write down your first impressions",title='Glimpses of Unfamiliar Japan — My First Day in the Orient',shelf='Art',mood='Yearning',hook='The first charm of Japan is intangible and volatile as a perfume.',date='1894',y=1894,cut='Still, even could I revive',ex="Glimpses of Unfamiliar Japan (1894; per Wikipedia's article on the book), Project Gutenberg #8130, from the chapter My First Day in the Orient.",**LH),
]
E3=[];E4=[]
