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
def gp(f,grp,why2):
    return lambda a,pe,t,mood,shelf,**k: f(a,pe,t,mood,shelf,**{'why2':why2,**k})
BLS=ob(P_('Anonymous','Scotland',EU,52,'Ballad'),1600,'Date uncertain (traditional ballad)',"The anthology prints it among its Ballads and Songs by Unknown Authors and gives no date.")
BLE=ob(P_('Anonymous','England',EU,52,'Ballad'),1600,'Date uncertain (traditional ballad)',"The anthology prints it among its Ballads and Songs by Unknown Authors and gives no date.")
BLB=ob(P_('Anonymous','Scotland / England (the Border)',EU,50,'Rhyme'),1600,'Date uncertain (traditional rhyme)',"The anthology prints it among its Ballads and Songs by Unknown Authors and gives no date.")
sh=by('William Shakespeare','England',1616,70,med='Song'); shs=by('William Shakespeare','England',1616,70,med='Sonnet')
dn=by('John Donne','England',1631,66); bj=by('Ben Jonson','England',1637,60); fl=by('John Fletcher','England',1625,50,med='Song'); wb=q('John Webster','England',1630,55,med='Dirge')
pf=by('Phineas Fletcher','England',1650,42,med='Hymn'); rh=by('Robert Herrick','England (Devon)',1674,58); cw=q('Thomas Carew','England',1639,48); gh=by('George Herbert','England',1632,58)
jm=by('John Milton','England',1674,68); sk=by('Sir John Suckling','England',1642,48); mo=by('James Graham, Marquis of Montrose','Scotland',1650,45); lv=by('Richard Lovelace','England',1658,55)
cy=by('Abraham Cowley','England',1667,48); bu=by('John Bunyan','England',1688,58,med='Song'); dr=by('John Dryden','England',1700,60,med='Song'); ab=by('Aphra Behn','England',1689,52)
ro=by('John Wilmot, Earl of Rochester','England',1680,52); mp=by('Matthew Prior','England',1721,45); cg=by('William Congreve','England',1729,50,med='Song'); ad=by('Joseph Addison','England',1719,52,med='Hymn')
ol=by('William Oldys','England',1761,40); ap=by('Alexander Pope','England',1744,62); sj=by('Samuel Johnson','England',1784,62); wc=by('William Collins','England',1759,48)
je=by('Jane Elliot','Scotland',1805,45,med='Song'); og=by('Oliver Goldsmith','Ireland / England',1774,55,med='Song'); cp=by('William Cowper','England',1800,55,med='Sonnet'); al=by('Lady Anne Lindsay','Scotland',1825,45,med='Ballad')
wbk=by('William Blake','England (London)',1827,68); rb=by('Robert Burns','Scotland',1796,66,med='Song'); ww=by('William Wordsworth','England (Lake District)',1850,68); wsc=by('Sir Walter Scott','Scotland',1832,58,med='Song')
stc=by('Samuel Taylor Coleridge','England',1834,64); wl=by('Walter Savage Landor','England / Italy',1864,50); cl=by('Charles Lamb','England (London)',1834,52); tmo=by('Thomas Moore','Ireland',1852,55,med='Song')
tp=by('Thomas Love Peacock','England',1866,45); cwf=by('Charles Wolfe','Ireland',1823,45); ps=by('Percy Bysshe Shelley','England / Italy',1822,68)
G1=" The anthology prints it as number {} of the group it heads ‘{}’; the card's title gives the group and the first line."
def g(n,grp): return dict(ex2=G1.format(n,grp))
AN=lambda date,y,why,med='Poem',reg='England': ob(P_('Anonymous',reg,EU,50,med),y,date,why)
ke=by('John Keats','England',1821,68,med='Sonnet'); hd=by('Thomas Hood','England (London)',1845,50); mc=by('Thomas Babington Macaulay','England',1859,50); bd=by('Thomas Lovell Beddoes','England',1849,48,med='Song')
em=by('Ralph Waldo Emerson','United States (Massachusetts)',1882,62,macro=AMR); eb=by('Elizabeth Barrett Browning','England / Italy',1861,62); tn=by('Alfred, Lord Tennyson','England',1892,66); fg=by('Sir Samuel Ferguson','Ireland',1886,42,med='Song')
rbr=by('Robert Browning','England / Italy',1889,64); ebr=by('Emily Brontë','England (Yorkshire)',1848,62); wwh=by('Walt Whitman','United States',1892,68,macro=AMR); ar=by('Matthew Arnold','England',1888,60)
gm=b19('George Meredith','England',50); cr=by('Christina Rossetti','England (London)',1894,62); jt=by('James Thomson (B. V.)','Scotland / England (London)',1882,45); wm=by('William Morris','England',1896,58)
sw=b19('Algernon Charles Swinburne','England',58); bl=b19('Wilfrid Scawen Blunt','England (Sussex)',45); os2=by("Arthur O'Shaughnessy",'England',1881,52,med='Song'); rls=by('Robert Louis Stevenson','Scotland / Samoa',1894,62,med='Song')
wby=b19('William Butler Yeats','Ireland',66); sy=by('Joshua Sylvester','England',1618,40,med='Sonnet'); su=by('Henry Howard, Earl of Surrey','England',1547,50); sl=by('John Skelton','England',1529,48)
ca=by('Thomas Campion','England',1619,55,med='Song'); wa=by('Edmund Waller','England',1687,48); mg=by('James Clarence Mangan','Ireland (Dublin)',1849,48); bk=by('R. D. Blackmore','England',1900,42)
ld=by('Walter Savage Landor','England / Italy',1864,50)
E1+=[
ke('O soft embalmer of the still midnight','And seal the hush','To Sleep',Ye,'Death',hl=2),
hd('She stood breast-high amid the corn','Share my harvest and my home.','Ruth',Ye,'Love',hl=4),
hd('We watch’d her breathing','Another morn than ours.','The Death-bed',Me,'Death',hlast=4),
hd('It was not in the Winter','We pluck’d them as we pass’d!','Time of Roses',Ye,'Love',hl=4),
mc('To my true king I offer’d','O’er English dust. A broken heart lies here.','A Jacobite’s Epitaph',Me,'War',hlast=2),
bd('How many times do I love thee, dear?','So many times do I love again.','Song — How many times do I love thee, dear?',Ye,'Love'),
em('If the red slayer think he slays','Find me, and turn thy back on heaven.','Brahma',Su,'God',hl=4),
eb('I tell you, hopeless grief is passionless','If it could weep, it could arise and go.','Grief',Me,'Death',hl=1),
eb('What was he doing, the great god Pan','As a reed with the reeds of the river.','A Musical Instrument',Su,'Art',hlast=6),
rbr('Round the cape of a sudden came the sea','And the need of a world of men for me.','Parting at Morning',Re,'Love'),
rbr('All’s over, then: does truth sound bitter','Or so very little longer!','The Lost Mistress',Me,'Love',hl=4),
rbr('O to be in England','Far brighter than this gaudy melon-flower!','Home-thoughts, from Abroad',Ye,'Earth',hl=2),
rbr('Nobly, nobly Cape Saint Vincent','While Jove’s planet rises yonder','Home-thoughts, from the Sea',Su,'War',hl=2),
rbr('You’ll love me yet!','What’s death? You’ll love me yet!','You’ll love Me yet',Ye,'Love',hl=4),
ebr('Still let my tyrants know','If it but herald Death, the vision is divine.','The Prisoner',Su,'God',hl=4),
wwh('At the last, tenderly','Strong is your hold, O love!)','The Imprisoned Soul',Su,'Death'),
ar('Hark! ah, the Nightingale!','Eternal Pain!','Philomela',Me,'Art',hlast=3),
gm('On a starr’d night Prince Lucifer uprose','The army of unalterable law.','Lucifer in Starlight',Su,'God',hlast=3),
cr('Passing away, saith the World, passing away','Then I answer’d: Yea.','Passing Away',Me,'God',hl=2),
jt('Give a man a horse he can ride','At home, on land, on sea.','Gifts',Re,'Love',hl=4),
jt('As we rush, as we rush in the Train','While the Earth slips from our feet!','In the Train',Ye,'Love',hl=4),
wm('Pray but one prayer for me','Over the tender, bow’d locks of the corn.','Summer Dawn',Ye,'Love',hl=2),
wm('Love is enough: though the World be a-waning','These lips and these eyes of the loved and the lov','Love is enough',Re,'Love',hl=2),
sw('Swallow, my sister, O sister swallow','But the world shall end when I forget.','Itylus',Me,'Death',hl=6),
os2('I made another garden, yea','And say farewell once more.','Song — I made another garden',Me,'Love',hl=4),
rls('I will make you brooches and toys','Of the broad road that stretches and the roadside','Romance',Ye,'Love',hl=4),
rls('In the highlands, in the country places','Life and death.','In the Highlands',Ye,'Earth',hl=4),
wby('All the words that I utter','Storm-darken’d or starry bright.','Where My Books go',Ye,'Art'),
sy('Were I as base as is the lowly plain','Wheresoe’er you are, my heart shall truly love you','Ubique',Ye,'Love',hlast=2),
su('Martial, the things that do attain','Ne wish for death, ne fear his might.','The Means to attain Happy Life',Re,'Earth',hl=2),
sl('Merry Margaret','Or hawk of the tower.','To Mistress Margaret Hussey',Ye,'Love',hl=4),
AN('1599',1599,"The anthology prints it among poems by unnamed or uncertain authors, heads it ‘The Passionate Pilgrim, 1599’ and adds a queried attribution to William Shakespeare; the card keeps it anonymous and takes its year from that heading.")('Crabbèd Age and Youth','For methinks thou stay’st too long.','Crabbed Age and Youth',DH,'Love',hl=4),
AN('Date uncertain (Christ Church manuscript)',1600,"The anthology prints it among poems by unnamed or uncertain authors, gives its source as ‘Christ Church MS.’ and gives no date.")('Hey nonny no!','Hey nonny no!','Hey nonny no!',DH,'Death',hl=4),
AN('Date uncertain (Christ Church manuscript)',1600,"The anthology prints it among poems by unnamed or uncertain authors, gives its source as ‘Christ Church MS.’ and gives no date.")('Yet if His Majesty, our sovereign lord','And, as at first, still lodge Him in the manger.','Preparations',Su,'God',hlast=4),
AN('1609',1609,"The anthology prints it among poems by unnamed or uncertain authors and gives its source as John Wilbye’s Second Set of Madrigals, 1609; the card takes its year from that.",med='Song')('Love not me for comely grace','To doat upon me ever!','Love not me for comely grace',Ye,'Love',hlast=4),
AN('1607',1607,"The anthology prints it among poems by unnamed or uncertain authors and gives its source as Thomas Ford’s Music of Sundry Kinds, 1607; the card takes its year from that.",med='Song')('Since first I saw your face','where’er I go I’ll leave my heart','Since First I saw your Face',Ye,'Love',hl=2),
AN('16th century',1550,"The anthology heads it ‘16th Cent.’ and names no author.",med='Ballad')('As ye came from the holy land','From itself never turning.','As ye came from the Holy Land',Me,'Love',hlast=4),
ca('Follow your saint, follow with accents sweet!','It shall suffice that they were breathed and died','Devotion, ii — Follow your saint',Ye,'Love',hl=2,**g('ii','Devotion')),
ca('Now winter nights enlarge','They shorten tedious nights.','Winter Nights',Ye,'Earth',hl=4),
ca('The man of life upright','And quiet pilgrimage.','Integer Vitae',Re,'God',hlast=4),
wa('The seas are quiet when the winds give o’er','That stand upon the threshold of the new.','Old Age',Su,'Death',hf='The soul’s dark cottage',hn=2),
dn('Stay, O sweet, and do not rise!','And perish in their infancy.','Daybreak',Ye,'Love',hl=2),
fl('Away, delights! go seek some other dwelling','Men cannot mock us in the clay.','Away, Delights',Me,'Love',hl=2),
rh('Charm me asleep, and melt me so','For Heaven.','To Music, to becalm his Fever',Ye,'Art',hl=4),
jm('Blest pair of Sirens','To live with him, and sing in endles morn of light','At a Solemn Musick',Su,'God',hl=2),
ld('Years, many parti-colour’d years','I see it not, nor hear Adieu.','Years',Me,'Death',hl=4),
ps('I dream’d that, as I wander’d by the way','That I might there present it','The Question',Ye,'Earth',hl=4),
wbk('O thou with dewy locks, who lookest down','Whose modest tresses are bound up for thee.','To Spring',Ye,'Earth',hl=2),
ww('Great men have been among us','But equally a want of books and men!','England, 1802, iii — Great men have been among us',Fu,'War',hl=2,**g('iii','England, 1802')),
stc('On the wide level of a mountain’s head','And knows not whether he be first or last.','Time, Real and Imaginary',Su,'Death',hlast=2),
bk('In the hour of death, after this life’s whim','But the glory of the Lord is all in all.','Dominus Illuminatio Mea',Su,'God',hlast=2,pel=0),
]

# ---- prose
TA=M('Tacitus','Rome / Germania',EU,60,'Prose','History')
ER=M('Desiderius Erasmus','Netherlands / England',EU,62,'Prose','Satire','John Wilson')
WB=M('Walter Bagehot','England',EU,52,'Prose','Essay')
HS=M('Henry Morton Stanley','Wales / East Africa (Ujiji)',EU,58,'Prose','Travel')
DL=M('David Livingstone','Scotland / Southern Africa',EU,58,'Prose','Travel')
ES=M('Elizabeth Cady Stanton','United States (New York)',AMR,58,'Prose','Memoir')
JLo=M('Jack London','United States / England (London)',AMR,62,'Prose','Reportage')
DB=M('W. E. B. Du Bois','United States',AMR,64,'Prose','Essay')
TB=M('Thomas Babington Macaulay','England',EU,54,'Prose','Essay')
HG=M('Henry George','United States (San Francisco)',AMR,50,'Prose','Treatise')
TM=M('Thomas More','England',EU,60,'Prose','Dialogue','Gilbert Burnet')
MK=M('Mary Kingsley','England / West Africa (Gabon)',EU,52,'Prose','Travel')
BW=M('Booker T. Washington','United States (Virginia / Alabama)',AMR,60,'Prose','Memoir')
JR=M('Jacob Riis','United States (New York)',AMR,52,'Prose','Reportage')
JP=M('John Wesley Powell','United States (Grand Canyon)',AMR,54,'Prose','Exploration journal')
SM=M('Sir Thomas Malory','England',EU,62,'Prose','Romance')
JW=M('John Woolman','United States (New Jersey / Pennsylvania)',AMR,50,'Prose','Journal')
ta=pr(7524,'The Germany and the Agricola of Tacitus',f"The Germania (written about AD 98, {W('the Germania')}), chapter 34, in the text the file calls 'The Oxford Translation Revised, with Notes'; the file names no translator and prints no date for the translation, Project Gutenberg #7524. The editor's footnote numbers left out.",TA,'c. 98 CE',98,'Germania — ')
er=pr(9371,'The Praise of Folly',f"The Praise of Folly (written 1509, first printed 1511, {W('In Praise of Folly')}) in John Wilson's translation, as the file credits it (1668, {W('John Wilson the playwright')}), Project Gutenberg #9371.",ER,'1511; English 1668',1511,'The Praise of Folly — ')
bg=pr(4351,'The English Constitution',f"The English Constitution (1867, {W('The English Constitution')}); the file gives the text with Bagehot's introduction to the second edition, Project Gutenberg #4351.",WB,'1867',1867,'The English Constitution — ')
hs_=pr(5157,'How I Found Livingstone',f"How I Found Livingstone: Travels, Adventures and Discoveries in Central Africa (1872, {W('Henry Morton Stanley')}; the file prints no date for the book), Project Gutenberg #5157. The file sets the greeting in capitals and the card keeps them.",HS,'1872',1872)
dl=pr(1039,'Missionary Travels and Researches in South Africa',"Missionary Travels and Researches in South Africa (the file prints the author's preface dated London, Oct., 1857), Project Gutenberg #1039.",DL,'1857',1857,'Missionary Travels — ')
es=pr(11982,'Eighty Years and More: Reminiscences 1815–1897',"Eighty Years and More: Reminiscences 1815–1897 (the file's title gives those years, and its text speaks of a book to be issued in January 1898; the card says 1898), Project Gutenberg #11982.",ES,'1898',1898,'Eighty Years and More — ')
ab=pr(1688,'The People of the Abyss',f"The People of the Abyss (1903, {W('The People of the Abyss')}; the file's preface says the experiences were those of the summer of 1902), Project Gutenberg #1688.",JLo,'1903',1903,'The People of the Abyss — ')
dw=pr(15210,'Darkwater: Voices from Within the Veil',"Darkwater: Voices from Within the Veil (the file prints 'Originally published in 1920 by Harcourt, Brace and Company, New York'), Project Gutenberg #15210.",DB,'1920',1920,'Darkwater — ')
mc_=pr(2332,'Critical and Historical Essays, vol. 1',"The essay on Milton, from Critical and Historical Essays, volume 1 (the file's chronology gives 'Milton, August 1825', contributed to the Edinburgh Review), Project Gutenberg #2332.",TB,'1825',1825,'Milton — ')
hg=pr(55308,'Progress and Poverty',"Progress and Poverty (the file prints the author's preface dated San Francisco, March, 1879; the file is the Memorial Edition of 1898, with the preface to the fourth edition), Project Gutenberg #55308.",HG,'1879',1879,'Progress and Poverty — ')
um=pr(2130,'Utopia',f"Utopia (1516, {W('Utopia')}) in Gilbert Burnet's translation of 1684, which the file's introduction says is the translation it gives, Book I, Project Gutenberg #2130. Peter Giles is speaking of Raphael Hythloday.",TM,'1516; English 1684',1516,'Utopia — ')
mkg=pr(5891,'Travels in West Africa',"Travels in West Africa (the file prints the author's preface dated January, 1897, and is the abridged edition with its own later preface), Project Gutenberg #5891. The file leaves a space after some hyphens where its lines broke; those spaces are closed here.",MK,'1897',1897,'Travels in West Africa — ')
bw=pr(2376,'Up from Slavery: An Autobiography',f"Up from Slavery: An Autobiography (1901, {W('Up from Slavery')}; the file prints no date for the book), Project Gutenberg #2376.",BW,'1901',1901,'Up from Slavery — ')
ri=pr(45502,'How the Other Half Lives',"How the Other Half Lives: Studies Among the Tenements of New York (the file prints 1890 and Copyright, 1890), from the closing chapter, Project Gutenberg #45502.",JR,'1890',1890,'How the Other Half Lives — ')
pw=pr(8082,'Canyons of the Colorado',"Canyons of the Colorado (the file prints 'First published 1895'), Project Gutenberg #8082.",JP,'1895',1895,'Canyons of the Colorado — ')
MX="Le Morte d'Arthur (finished 1469–70 and printed by Caxton in 1485, as the file's own bibliographical note says), in a modernised-spelling text of Caxton's edition"
m2=pr(1252,"Le Morte d'Arthur, vol. 2",MX+", volume 2, Book XXI, Project Gutenberg #1252. Italics marks dropped.",SM,'1485',1485,'Le Morte d’Arthur — ')
wj=pr(37311,"John Woolman's Journal","The Journal of John Woolman (first printed 1774, by the file's own bibliography), in the edition the file prints, with its capitals and spelling, Project Gutenberg #37311. Italics marks dropped.",JW,'1774',1774,'Journal — ')
E1+=[
ta('34. Contiguous to the Angrivarii','More Pious to Believe',DH,'God',cs='We have even explored the ocean itself',hs='After a while no one renewed',he='than to investigate them'),
er('nothing is more trifling than','Not Altogether Foolishly',DH,'Art',cs='for as nothing is more trifling',ce='not altogether foolishly',hs='I have praised folly',he='not altogether foolishly'),
er('And as to the place of my birth','Folly’s Birth',DH,'Earth',ce='and Ignorance, of Pan',hs='I did not begin the world',he='smiled on my mother'),
bg('In the bare superficial theory','Daylight upon Magic',Su,'War',cs='That secrecy is, however',ce='one combatant among many',hs='Its mystery is its life',he='daylight upon magic'),
bg('the right to be consulted','Three Rights',Re,'War',ce='singular effect',hs='To state the matter shortly',he='the right to warn'),
bg('The best reason why Monarchy','An Intelligible Government',DH,'War',ce='no one can ever forget them',hs='The best reason why Monarchy',he='weakness of their imaginations'),
hs_('I would have run to him','Dr. Livingstone, I Presume?',Su,'Earth',np=5,hook='"DR. LIVINGSTONE, I PRESUME?"'),
dl('Growling horribly close to my ear','The Lion',Dr,'Death',cs='When in the act of ramming down the bullets',ce='lessening the pain of death',hs='It caused a sort of dreaminess',he='all that was happening'),
dl('Some trees resemble the great spreading oak','The Falls of Victoria',Su,'Earth',cs='Some trees resemble',ce='angels in their flight',hs='It had never been seen before',he='angels in their flight'),
es('When I was eleven years old','I Wish You Were a Boy',Me,'Love',cs='I still recall, too',hs='At length he heaved a deep sigh',he='all my brother was'),
es('To encourage one of my sex','The Happiest People',Re,'God',cs='The happiest people I have known',hs='The happiest people',he='miseries of others'),
ab('“But you can’t do it, you know,”','But You Can’t Do It, You Know',DH,'Earth',hook='“But you can’t do it, you know,” friends said, to whom I applied for assistance in the matter of sinking myself down into the East End of London.'),
ab('There can be no mistake. Civilisation','Civilisation',Fu,'War',ce='worse than the beasts',hs='Civilisation has increased',he='worse than the beasts'),
dw('I believe in Liberty for all men','Credo: I Believe in Liberty',Re,'God',hs='I believe in Liberty',he='uncursed by color'),
dw('Of them I am singularly clairvoyant','Singularly Clairvoyant',Fu,'War',hs='Of them I am singularly clairvoyant',he='in and through them'),
mc_('Many politicians of our time','Till They Are Fit to Use Their Freedom',DH,'War',hs='The maxim is worthy',he='learnt to swim'),
mc_('Perhaps no person can be a poet','A Certain Unsoundness of Mind',DH,'Art',ce='the painter does by means of colours',hs='Perhaps no person can be a poet',he='unsoundness of mind'),
hg('But just as such a community','The Tramp Comes with the Locomotive',Fu,'War',hs='The “tramp” comes',he='magnificent churches'),
um('the way to heaven was the same','The Way to Heaven',Su,'Death',cs='The leaving him thus',ce='the heavens still over him'),
mkg('I should enjoy holding','The Charm of West Africa',Ye,'Earth',hy=1,cs='The charm of West Africa is a painful one',ce='this is your home',hs='The charm of West Africa is a painful one',he='pain by calling you'),
mkg('While the men were getting their food','Part of the Atmosphere',Su,'Earth',hy=1,cs='The moon was rising',ce='part of the atmosphere',hs='I just lose all sense',he='part of the atmosphere'),
bw('Cast it down in agriculture','As Much Dignity in Tilling a Field',Re,'Earth',cs='Our greatest danger',ce='not at the top',hs='No race can prosper',he='writing a poem'),
bw('Second, at Hampton','The Happiest Individuals',Re,'Love',cs='At Hampton I not only learned',hs='At that institution',he='useful and happy'),
ri('And so this task, too, has come to an end','The Sea of a Mighty Population',Dr,'War',cs='While I was writing these lines',ce='built of human hearts',hs='The sea of a mighty population',he='uneasily in the tenements'),
pw('We are three quarters of a mile','Three Quarters of a Mile in the Depths of the Earth',Su,'Earth',hs='We are three quarters',he='rise to the world above'),
pw('The wonders of the Grand Canyon cannot be','The Land of Music',Su,'Earth',cs='But form and color do not exhaust',ce='leap in great cataracts',hs='It is the land of music',he='heaven is unveiled'),
m2('Then Sir Bedivere departed, and went to the sword','Comfort Thyself',Me,'Death',cs='Then Sir Bedivere cried',ce='pray for my soul',hs='Comfort thyself',he='no trust for to trust in'),
m2('And when they were come to the chapel and the hermitage','Launcelot’s Sorrow',Me,'Love',cs='And when she was put in the earth',ce='I might not sustain myself',hs='For my sorrow was not',he='may never have end'),
wj('I have often felt a Motion of Love','A Motion of Love',Re,'God'),
wj('The twelfth Day of the sixth Month','Love Was the First Motion',Re,'God',ce='Leadings of Truth amongst them',hs='Love was the first Motion',he='the Spirit they live in'),
]
