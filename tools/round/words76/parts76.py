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
OBK='The Oxford Book of English Verse, 1250–1900'
OBX="From The Oxford Book of English Verse, 1250–1900, chosen and edited by Arthur Quiller-Couch (Oxford: Clarendon Press; first edition 1900; the file transcribes the impression of 1931), in the anthology's modernised text and under the title it gives the poem. "
def ob(meta,y,date,why,whole=" The whole poem as the anthology prints it, line breaks kept (indents not kept)."):
    def f(a,pe,t,mood,shelf,**k):
        return G(66619,f'{OBK}, Project Gutenberg #66619',a=a,pe=pe,poem=1,title=t,shelf=shelf,mood=mood,hook=k.pop('hook',None),date=k.pop('date',date),y=k.pop('y',y),ex=OBX+k.pop('why',why)+k.pop('whole',whole),**k,**meta)
    return f
def by(name,reg,death,fame,macro=EU,med='Poem'):
    return ob(P_(name,reg,macro,fame,med),death,f'By {death}',f"The anthology gives no date for the poem, so the card says by {death}, the year of the poet's death as the anthology gives it.")
AN=lambda date,y,why,med='Poem',reg='England': ob(P_('Anonymous',reg,EU,50,med),y,date,why)
wy=by('Sir Thomas Wyatt','England',1542,60); su=by('Henry Howard, Earl of Surrey','England',1547,50); ra=by('Sir Walter Raleigh','England',1618,62); si=by('Sir Philip Sidney','England',1586,62)
dr=by('Michael Drayton','England',1631,52); ca=by('Thomas Campion','England',1619,55); de=by('Thomas Dekker','England (London)',1641,48); bj=by('Ben Jonson','England (London)',1637,62)
we=by('John Webster','England (London)',1630,55); pe_=by('George Peele','England',1597,45); so=by('Robert Southwell','England',1595,48); gh=by('George Herbert','England',1632,60)
sh=by('James Shirley','England',1666,48); tc=by('Thomas Carew','England',1639,48); sk=by('Sir John Suckling','England',1642,50); wa=by('Edmund Waller','England',1687,50)
lo=by('Richard Lovelace','England',1658,55); mv=by('Andrew Marvell','England',1678,62); va=by('Henry Vaughan','Wales',1695,55); dv=by('Sir William Davenant','England',1668,42)
wo=by('Sir Henry Wotton','England',1639,45); wi=by('George Wither','England',1667,45); bt=by('William Browne of Tavistock','England (Devon)',1643,42); he=by('Robert Herrick','England (Devon)',1674,58)
cy=by('Henry Carey','England (London)',1743,45,med='Song'); co=by('William Collins','England',1759,50); na=by('Carolina, Lady Nairne','Scotland',1845,45,med='Song'); wf=by('Charles Wolfe','Ireland',1823,52)
sy=by('Robert Southey','England',1843,48); la=by('Charles Lamb','England (London)',1834,52); lh=by('Leigh Hunt','England (London)',1859,52); be=by('Thomas Lovell Beddoes','England',1849,48)
mg=by('James Clarence Mangan','Ireland (Dublin)',1849,50); ki=by('Charles Kingsley','England',1875,50); al=by('William Allingham','Ireland',1889,50); pm=by('Coventry Patmore','England',1896,50)
tb=by('Thomas Edward Brown','Isle of Man / England',1897,45)
rb=ob(P_('Robert Bridges','England',EU,52),1900,'By 1900',"The anthology gives no date for the poem, so the card says by 1900, the year the anthology was first printed.")
nashe93=ob(P_('Thomas Nashe','England (London)',EU,55),1593,'1593',"The anthology prints the year 1593 under the title.")
nashe=by('Thomas Nashe','England (London)',1601,55)
dry87=ob(P_('John Dryden','England (London)',EU,58),1687,'1687',"The year is in the title as the anthology prints it.")
dry=by('John Dryden','England (London)',1700,58)
E1+=[
AN('16th century (?)',1520,"The anthology dates it '16th Cent.(?)'.")('O western wind','And I in my bed again!','The Lover in Winter Plaineth for the Spring',Ye,'Love'),
AN('15th century',1450,"The anthology dates it '15th Cent.' and prints it in its older spelling.",med='Carol')('I sing of a maiden','Goddes mother be.','Carol — I sing of a maiden',Su,'God'),
AN('By 1607',1607,"The anthology gives its source as Thomas Ford's Music of Sundry Kinds, 1607.",med='Song')('There is a Lady sweet and kind','Yet will I love her till I die.','There Is a Lady Sweet and Kind',Ye,'Love',pel=1),
AN('By 1603',1603,"The anthology gives its source as John Dowland's Third and Last Book of Songs or Airs, 1603.",med='Song')('Weep you no more, sad fountains','Sleeping.','Tears — Weep you no more, sad fountains',Me,'Love',pel=1,hl=2),
AN('Date uncertain (traditional)',1600,"The anthology prints it among its ballads and gives no date.",med='Funeral dirge')('This ae nighte','And Christe receive thy saule','A Lyke-Wake Dirge',Dr,'Death',pel=1),
AN('Date uncertain (traditional ballad)',1650,"The anthology prints it among its ballads and gives no date.",med='Ballad',reg='Scotland')('I wish I were where Helen lies','For her sake that died for me.','Helen of Kirconnell',Me,'Death'),
AN('Date uncertain (traditional ballad)',1650,"The anthology prints it among its ballads and gives no date.",med='Ballad',reg='Scotland')('O waly, waly','And the green grass growing over me!','Waly, Waly',Me,'Love',hl=4),
wy('Forget not yet','Forget not this!','Forget Not Yet',Ye,'Love',pel=1),
wy('My lute, awake','My lute, be still, for I have done.','To His Lute',Me,'Love',pel=1),
wy('And wilt thou leave me thus','Say nay! say nay!','The Appeal',Ye,'Love',pel=1,hl=2),
su('The soote season','Each care decays, and yet my sorrow springs','Description of Spring',Me,'Earth',hl=2),
ra('Give me my scallop-shell','But, after, it will thirst no more.','His Pilgrimage',Re,'God',hl=6,whole=" The lines the anthology prints under this title, line breaks kept (indents not kept); it gives the opening of the poem only."),
ra('Even such is Time','My God shall raise me up, I trust.','The Conclusion',Re,'Death',hl=3),
ra('If all the world and love were young','To live with thee and be thy Love.','Her Reply',DH,'Love',pel=1,why="The anthology prints it after Marlowe's Passionate Shepherd, headed 'Written by Sir Walter Raleigh', and gives no date, so the card says by 1618, the year of Raleigh's death as the anthology gives it."),
si('With how sad steps','ungratefulness?',"His Lady's Cruelty",Me,'Love',hl=2),
si('Come, Sleep','image see.','Sleep',Ye,'Love',hl=2),
si('My true-love hath my heart','My true love hath my heart, and I have his.','The Bargain',Ye,'Love',hl=2,pel=1),
si('Leave me, O Love','Eternal Love, maintain thy life in me!','Splendidis longum valedico Nugis',Re,'God',hl=2),
dr("Since there's no help",'yet recover.','The Parting',Me,'Love',hl=2),
ca('There is a garden in her face','themselves do cry.','Cherry-Ripe',Ye,'Love',pel=1),
ca('Follow thy fair sun','the shadow still disdain','Follow Thy Fair Sun, Unhappy Shadow',Me,'Love'),
ca('When thou must home','how thou didst murder me!','Vobiscum est Iope',Dr,'Love'),
ca('Never weather-beaten sail','raise my sprite to Thee!','O Come Quickly!',Ye,'God'),
nashe93("Adieu, farewell earth's bliss",'Lord, have mercy on us!','In Time of Pestilence',Dr,'Death',pel=1,hf='Brightness falls from the air',hn=3),
nashe('Spring, the sweet Spring','Spring, the sweet Spring!','Spring',Su,'Earth',pel=1),
de('Art thou poor','Then hey nonny nonny','Sweet Content',Re,'Earth',pel=1,hl=2),
bj('Queen and huntress','Goddess excellently bright.','Hymn to Diana',Su,'God',pel=1),
bj('Still to be neat','They strike mine eyes, but not my heart.','Simplex Munditiis',DH,'Love'),
bj('Weep with me, all you that read','Heaven vows to keep him.','On Salathiel Pavy',Me,'Death',hl=4),
we('Call for the robin-redbreast','dig them up again.','A Dirge',Dr,'Death',hl=2),
pe_('His golden locks','now that was your knight.','A Farewell to Arms',Me,'War',hl=2),
so('As I in hoary winter','That it was Christmas Day.','The Burning Babe',Su,'God',hl=4),
gh('When God at first made Man','May toss him to My breast.','The Pulley',Su,'God'),
sh('The glories of our blood','Smell sweet and blossom in their dust.','Death the Leveller',Re,'Death',hl=4),
tc('Ask me no more where Jove','And in your fragrant bosom dies.','Song — Ask me no more where Jove bestows',Ye,'Love'),
sk('Why so pale and wan','The devil take her!','Why So Pale and Wan?',DH,'Love'),
sk('Out upon it','A dozen dozen in her place.','The Constant Lover',DH,'Love'),
wa('Go, lovely Rose','That are so wondrous sweet and fair!','Go, Lovely Rose',Ye,'Love'),
wa('That which her slender waist','Take all the rest the sun goes round!','On a Girdle',Ye,'Love'),
lo('When Love with unconfined wings','Enjoy such liberty.','To Althea, from Prison',Re,'Love',hf='Stone walls do not a prison make',hn=2),
mv('Where the remote Bermudas','With falling oars they kept the time.','Bermudas',Su,'God',hl=4),
va('Happy those early days','In that state I came, return.','The Retreat',Ye,'God',hl=2),
va('My soul, there is a country','Thy God, thy life, thy cure.','Peace',Su,'God',hl=4),
dry87('From harmony, from heavenly harmony','And Music shall untune the sky',"A Song for St. Cecilia's Day, 1687",Su,'Art',hl=2),
dry('Ah, how sweet it is to love',"’Tis but rain, and runs not clear.",'Ah, How Sweet It Is to Love!',Ye,'Love',hl=2),
dv('The lark now leaves','and begin the dawn!','Aubade',Ye,'Love',hl=2),
wo('You meaner beauties','eclipse and glory of her kind','Elizabeth of Bohemia',Su,'Love'),
wo('How happy is he born and taught','And having nothing, yet hath all.','The Character of a Happy Life',Re,'Earth'),
wi('Shall I, wasting in despair','What care I for whom she be?',"The Lover's Resolution",DH,'Love',hl=2),
bt('Underneath this sable','Time shall throw a dart at thee.','On the Countess Dowager of Pembroke',Me,'Death'),
he('Fair daffodils',"Ne’er to be found again.",'To Daffodils',Me,'Earth',hl=2),
cy('Of all the girls that are so smart','But not in our alley!','Sally in Our Alley',Ye,'Love',hl=4),
co('If aught of oaten stop','And hymn thy favourite name!','Ode to Evening',Su,'Earth',hl=4),
na("I'm wearin' awa","In the land o’ the leal.","The Land o' the Leal",Me,'Death',pel=1,hl=4),
wf('Not a drum was heard','But we left him alone with his glory.','The Burial of Sir John Moore after Corunna',Me,'War'),
sy('My days among the Dead','That will not perish in the dust.','His Books',Re,'Art',hl=2),
la('I have had playmates','All, all are gone, the old familiar faces.','The Old Familiar Faces',Me,'Death',pel=1),
lh("Jenny kiss'd me","Jenny kiss’d me.","Jenny Kiss'd Me",Ye,'Love',pel=1,hlast=4),
be('If there were dreams to sell','This would I buy.','Dream-Pedlary',Ye,'Death',hl=2),
mg('O my Dark Rosaleen','My Dark Rosaleen!','Dark Rosaleen',Fu,'War',pel=1,hl=4),
ki('O Mary, go and call the cattle home','Across the sands of Dee.','The Sands of Dee',Me,'Death',pel=1),
al('Up the airy mountain',"And white owl’s feather!",'The Fairies',Dr,'Earth',pel=1,hl=4),
pm('It was not like your great and gracious ways','all unlike your great and gracious ways.','Departure',Me,'Death',hl=5),
pm('With all my will, but much against my heart','With tears of recognition never dry.','A Farewell',Me,'Love',hl=2),
tb('A garden is a lovesome thing','God walks in mine.','My Garden',Su,'Earth',hl=1),
rb('My delight and thy delight','In the dawning of the day.','My Delight and Thy Delight',Ye,'Love'),
rb('Beautiful must be the mountains','Welcome the dawn.','Nightingales',Su,'Art'),
rb('Whither, O splendid ship','In the offing scatterest foam','A Passer-by',Su,'Earth',hl=2),
]
RB=P_('Robert Bridges','England',EU,52)
br2=mk(37804,'Poetical Works of Robert Bridges',"From the Poetical Works of Robert Bridges (the file's frontispiece is dated August 1912), among the Shorter Poems, Books I–IV, which the file says were first printed together by the Clarendon Press in October 1890; the file gives no date for the poem, so the card says by 1890.",RB,1890,date='By 1890')
E1+=[
br2('When men were all asleep the snow came flying','charm they have broken.','London Snow',Su,'Earth',hl=2),
br2('I have loved flowers that fade','Beauty shall shed a tear.','I Have Loved Flowers That Fade',Me,'Death',hl=2),
br2('I love all beauteous things','Remembered on waking.','I Love All Beauteous Things',Su,'Art'),
br2('The evening darkens over','Thou art alone, fond lover.','The Evening Darkens Over',Me,'Earth'),
br2('Awake, my heart, to be loved','And awake my heart to be loved','Awake, My Heart, to Be Loved',Ye,'Love',hl=2),
mk(16776,'Poems of Passion',"From Poems of Passion (Chicago: W. B. Conkey Company; the file's title page is dated 1883).",P_('Ella Wheeler Wilcox','United States (Wisconsin)',AMR,58),1883)('Laugh, and the world laughs with you','Through the narrow aisles of pain.','Solitude',Re,'Earth',hl=2),
mk(30501,'Collected Poems: Volume One, by Alfred Noyes',f"From Alfred Noyes's Collected Poems, Volume One (the file prints copyright lines of 1906 to 1913). First published in August 1906, {W('The Highwayman (poem)')}. The stanza numerals are left out.",P_('Alfred Noyes','England',EU,62,'Ballad'),1906)('The wind was a torrent of darkness','Plaiting a dark red love-knot into her long black hair.','The Highwayman',Dr,'Love',pen=2,noroman=1,hl=3),
]
