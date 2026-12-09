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
E1+=[
sh('When icicles hang by the wall','While greasy Joan doth keel the pot.','Spring and Winter, ii — When icicles hang by the wall',Me,'Earth',hl=4,**g('ii','Spring and Winter')),
sh('Where the bee sucks','Under the blossom that hangs on the bough.','Fairy Land, iv — Where the bee sucks',Ye,'Earth',hl=2,**g('iv','Fairy Land')),
sh('Who is Silvia','To her let us garlands bring.','Silvia',Ye,'Love',hl=2),
sh('It was a lover and his lass','Sweet lovers love the spring.','It was a Lover and his Lass',Ye,'Love',hl=4),
sh('Take, O take those lips away','Seal’d in vain!','Take, O take those Lips away',Me,'Love',hl=2),
sh('Hark! hark! the lark','Arise, arise!','Aubade',Ye,'Love',hl=2),
shs('When to the Sessions','All losses are restored and sorrows end.','Sonnets, iii — When to the Sessions of sweet silent thought',Me,'Love',hl=2,**g('iii','Sonnets')),
shs('Farewell! thou art too dear','In sleep a King; but waking, no such matter.','Sonnets, ix — Farewell! thou art too dear for my possessing',Me,'Love',hlast=2,**g('ix','Sonnets')),
dn('Whoever comes to shroud me','That, since you would have none of me, I bury some of you.','The Funeral',Dr,'Death',hl=3),
dn('Dear love, for nothing less than thee','Will dream that hope again, but else would die.','The Dream',Ye,'Love',hl=2),
bj('See the Chariot at hand','O so white, O so soft, O so sweet is she!','The Triumph',Ye,'Love',hf='Have you seen but a bright lily grow',hn=2),
bj('Follow a shadow','Styled but the shadows of us men?','The Shadow',DH,'Love',hl=2),
fl('Lay a garland on my herse','Lightly, gentle earth!','Aspatia’s Song',Me,'Death',hl=2),
fl('Come, Sleep, and with thy sweet deceiving','O let my joys have some abiding!','Sleep',Ye,'Love',hl=2),
fl('Weep no more, nor sigh','Gentlest fair, mourn, mourn no moe.','Weep no more',Re,'Death',hl=2),
fl('Hear, ye ladies that despise','He can build, and once more fire.','Hear, ye Ladies',DH,'Love',hl=4),
wb('Hark! Now everything is still','End your groan and come away.','The Shrouding of the Duchess of Malfi',Dr,'Death',hl=4),
pf('Drop, drop, slow tears','See sin, but through my tears.','A Litany',Me,'God',hl=4),
rh('Cherry-ripe, ripe, ripe','All the year where cherries grow.','Cherry-Ripe',Ye,'Love',hl=2),
rh('I dare not ask a kiss','That lately kissèd thee.','To Electra',Ye,'Love'),
rh('Welcome, maids of honour','Poor girls, neglected.','To Violets',Me,'Earth',hl=4),
rh('Shut not so soon','Itself to live or die.','To Daisies, not to shut so soon',Me,'Earth',hl=4),
rh('Good-morrow to the day so fair','That I shall never find him!','The Mad Maid’s Song',Me,'Love',hl=4),
rh('In the hour of my distress','Sweet Spirit, comfort me!','Litany to the Holy Spirit',Dr,'God',hl=4),
cw('He that loves a rosy cheek','Lovely cheeks or lips or eyes.','The Unfading Beauty',Re,'Love'),
gh('I got me flowers','And then this day my life shall date.','Easter',Su,'God',hl=4),
jm('Fly envious Time','Triumphing over Death, and Chance, and thee O Time','On Time',Su,'Death',hl=3,ex2=" The anthology prints Milton in his own spelling."),
jm('All is best, though we oft doubt','And calm of mind all passion spent.','From ‘Samson Agonistes’, ii — All is best, though we oft doubt',Re,'God',hlast=2,ex2=G1.format('ii','From ‘Samson Agonistes’')+" The anthology prints Milton in his own spelling.",whole=" The whole chorus as the anthology prints it, line breaks kept (indents not kept)."),
sk('O for some honest lover','Give me the woman here!','A Doubt of Martyrdom',DH,'Love'),
mo('My dear and only Love, I pray','And love thee more and more.','I’ll never love Thee more',Re,'Love',hf='He either fears his fate too much',hn=4),
lv('She beat the happy pav','The floor lay paved with broken hearts.','Gratiana Dancing',Ye,'Love',hlast=6),
lv('Amarantha sweet and fair','But shake your head, and scatter day!','To Amarantha, that she would dishevel her Hair',Ye,'Love',hl=4),
cy('Well then! I now do plainly see','And so make a city here.','The Wish',Ye,'Earth',hl=4),
bu('He that is down needs fear no fall','Is best from age to age.','The Shepherd Boy sings in the Valley of Humiliation',Re,'God',hl=4),
BLE('There were three ravens','Such hounds, such hawks, and such a leman.','The Three Ravens',Dr,'Death',hl=4),
BLE('In Scarlet town','Of cruel Barbara Allen.’','Barbara Allen’s Cruelty',Me,'Love',hl=4),
BLB('Says Tweed to Till','I droon twa.’','Two Rivers',Dr,'Death',hlast=4),
dr('I feed a flame within','Nor can I fall more low, mounting no higher.','Hidden Flame',Ye,'Love',hl=2),
ab('A thousand martyrs I have made','Despise the fools that whine for love.','The Libertine',DH,'Love',hl=4),
ro('I cannot change as others do','Can never break in vain.','Constancy',Ye,'Love',hl=4),
mp('The merchant, to secure his treasure','Remark’d, how ill we all dissembled.','Song — The merchant, to secure his treasure',DH,'Love',hl=4),
mp('As doctors give physic','yet, prithee, be kind to his fame.','For my own Monument',DH,'Death',hf='Then take Mat’s word',hn=4),
cg('False though she be','I’m grateful for the past.','False though She be',Me,'Love',hlast=4),
ad('The spacious firmament on high','‘The Hand that made us is divine.’','Hymn — The spacious firmament on high',Su,'God',hl=4),
ol('Busy, curious, thirsty fly','Will appear as short as one!','On a Fly drinking out of his Cup',DH,'Death'),
ap('Vital spark of heav','O Death! where is thy sting?','The Dying Christian to his Soul',Su,'Death',hl=2),
sj('Long-expected one-and-twenty','You can hang or drown at last!','One-and-Twenty',DH,'Death',hf='Wealth, my lad, was made to wander',hn=2),
sj('Condemn’d to Hope','And freed his soul the nearest way.','On the Death of Mr. Robert Levet, a Practiser in Physic',Me,'Death',hl=4),
wc('To fair Fidele','And mourn’d, till Pity’s self be dead.','Fidele',Me,'Death',hl=4),
je('I’ve heard them lilting','The Flowers of the Forest are a’ wede away.','A Lament for Flodden',Me,'War',hl=4),
og('O memory, thou fond deceiver','In thee must ever find a foe.','Memory',Me,'Death',hl=4),
cp('Mary! I want a lyre','And since thou own’st that praise, I spare thee mine.','To Mary Unwin',Ye,'Love',hl=2),
al('When the sheep are in the fauld','For auld Robin Gray he is kind unto me.','Auld Robin Gray',Me,'Love',hl=4),
wbk('Whether on Ida','The sound is forced, the notes are few.','To the Muses',Me,'Art',hlast=4),
wbk('My silks and fine array','True love doth pass away!','Song — My silks and fine array',Me,'Love'),
wbk('Piping down the valleys wild','Every child may joy to hear.','Reeds of Innocence',Ye,'Art',hl=4),
wbk('Hear the voice of the Bard','Is given thee till the break of day.’','Hear the Voice',Su,'God'),
wbk('Never seek to tell thy love','He took her with a sigh.','Love’s Secret',Me,'Love',hl=4),
rb('O Mary, at thy window be','The thought o’ Mary Morison.','Mary Morison',Ye,'Love',hl=4),
rb('Of a’ the airts','But minds me o’ my Jean.','Jean',Ye,'Love',hl=4),
rb('Ye banks and braes and streams around','Shall live my Highland Mary.','Highland Mary',Me,'Love',hl=4),
rb('The lovely lass o’ Inverness','That ne’er did wrang to thine or thee.’','Lament for Culloden',Me,'War',hl=4),
rb('It was a’ for our rightfu’ King','The lee-lang night, and weep.','The Farewell',Me,'War',hl=6),
ww('Strange fits of passion','‘If Lucy should be dead!’','Lucy, i — Strange fits of passion have I known',Dr,'Love',hlast=4,**g('i','Lucy')),
ww('Three years she grew','And never more will be.','Lucy, iv — Three years she grew in sun and shower',Me,'Death',hlast=6,**g('iv','Lucy')),
ww('Scorn not the Sonnet','Soul-animating strains','The Sonnet, ii — Scorn not the Sonnet',Re,'Art',hook='with this key\nShakespeare unlock’d his heart',**g('ii','The Sonnet')),
ww('It is not to be thought of','Of Earth’s first blood, have titles manifold.','England, 1802, iv — It is not to be thought of that the flood',Re,'War',hook='We must be free or die, who speak the tongue\nThat Shakespeare spake; the faith and morals hold\nWhich Milton held.',**g('iv','England, 1802')),
wsc('Look not thou on beauty','Easy live and quiet die.','Lucy Ashton’s Song',Re,'Death',hlast=2),
wsc('A weary lot is thine','And adieu for evermore.’','The Rover’s Adieu',Me,'Love',hl=4),
stc('All Nature seems at work','And Hope without an object cannot live.','Work without Hope',Me,'Art',hlast=2),
stc('Verse, a breeze','And tells the jest without the smile.','Youth and Age',Me,'Death',hl=5),
wl('Twenty years hence','That wingèd word.','Twenty Years hence',Me,'Love',hl=4),
wl('Stand close around, ye Stygian set','That he is old and she a shade.','Dirce',DH,'Death'),
wl('The leaves are falling; so am I','And all things sweet.','Late Leaves',Me,'Death',hl=3),
wl('There is a mountain and a wood between us','alas! alas!','Separation',Me,'Love'),
cl('When maidens such as Hester die','A sweet forewarning?','Hester',Me,'Death',hl=4),
tmo('The young May moon','He might happen to take thee for one, my dear!','The Young May Moon',Ye,'Love',hl=4),
tp('I dug, beneath the cypress shade','Immutable as my regret.','The Grave of Love',Me,'Love'),
cwf('If I had thought thou couldst have died','And never can restore!','To Mary',Me,'Death',hl=4),
ps('From the forests and highlands','At the sorrow of my sweet pipings.','Hymn of Pan',Su,'Art',hl=4),
ps('Swiftly walk over the western wave','Come soon, soon!','Night',Ye,'Earth',hl=2),
ps('When the lamp is shatter','When leaves fall and cold winds come.','Lines — When the lamp is shatter’d',Me,'Love',hl=4),
ps('One word is too often profaned','From the sphere of our sorrow?','To ——: One word is too often profaned',Ye,'Love',hf='The desire of the moth for the star',hn=4),
]
