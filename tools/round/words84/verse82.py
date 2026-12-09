wm=by('William Morris','England',1896,58); bh2=b19('Bret Harte','United States (California)',50); bl=b19('Wilfrid Scawen Blunt','England (Sussex)',45,)
jo=by("John Boyle O'Reilly",'Ireland / United States (Boston)',1890,42); tr=b19('T. W. Rolleston','Ireland',42); hb=b19('Henry Charles Beeching','England',40)
mb=by('Mark Alexander Boyd','Scotland',1601,40,med='Sonnet'); wst=by('William Stevenson','England',1575,42,med='Drinking song'); tl=by('Thomas Lodge','England',1625,45)
rs=by('Robert Southwell','England',1595,48); md=by('Michael Drayton','England',1631,50); wd=by('William Drummond of Hawthornden','Scotland',1649,45); wbt=by('William Browne of Tavistock','England (Devon)',1643,40,med='Song')
jc2=by('Jeremiah Joseph Callanan','Ireland (Cork)',1839,40); kt=b19('Katharine Tynan Hinkson','Ireland',45); gc=by('George Crabbe','England (Suffolk)',1832,48); tp=by('Thomas Love Peacock','England',1866,45); cpm=by('Coventry Patmore','England',1896,48)
shs=by('William Shakespeare','England',1616,70,med='Sonnet'); rh=by('Robert Herrick','England (Devon)',1674,58,med='Epitaph'); jm=by('John Milton','England',1674,68,med='Sonnet'); ld=by('Walter Savage Landor','England / Italy',1864,50)
ps=by('Percy Bysshe Shelley','England / Italy',1822,68); rb=by('Robert Burns','Scotland',1796,66,med='Song'); ww=by('William Wordsworth','England (Lake District)',1850,68,med='Sonnet')
mck=np_('Claude McKay','Jamaica / United States (Harlem)',58); pld=np_('Paul Laurence Dunbar','United States (Ohio)',62); jwj=np_('James Weldon Johnson','United States',60); br=np_('William Stanley Braithwaite','United States (Boston)',45)
IR=' The anthology heads it ‘{}’.'
E1+=[
wm('I know a little garden-close','Anigh the murmuring of the sea.','The Nymph’s Song to Hylas',Ye,'Love',hl=5),
bh2('O joy of creation','Lieth there so cold?','What the Bullet Sang',Dr,'War',hl=4),
bl('Seven weeks of sea','To see her red coats marching from the hill!','Gibraltar',Su,'War',hl=4),
jo('The red rose whispers of passion','Has a kiss of desire on the lips.','A White Rose',Ye,'Love',hl=4),
tr('In a quiet water’d land','Many a swan-white breast.','The Dead at Clonmacnois',Me,'Death',hl=4,ex2=IR.format('From the Irish of Angus O’Gillan')),
hb('With lifted feet, hands still','Shall find wings waiting there.','Going down Hill on a Bicycle',Su,'Earth',hl=4,ex2=IR.format('A Boy’s Song')),
mb('Fra bank to bank','Led by a blind and teachit by a bairn.','Sonet — Fra bank to bank, fra wood to wood I rin',Ye,'Love',hl=4,ex2=' In Scots, as printed.'),
wst('I cannot eat but little meat','Whether it be new or old.','Jolly Good Ale and Old',DH,'Earth',hl=4,pen=0),
tl('Like to the clear in highest sphere','Heigh ho, my heart! would God that she were mine!','Rosaline',Ye,'Love',hl=5),
rs('The loppèd tree in time may grow again','Who least, hath some; who most, hath never all.','Times go by Turns',Re,'God',hl=2),
md('I pray thee, leave, love me no more','I cannot live without thee!','To His Coy Love',Ye,'Love',hl=4),
wd('Phœbus, arise!','And everything, save Her, who all should grace.','Invocation',Su,'Love',hl=3),
wbt('Steer, hither steer your wingèd pines','Where no joy dies till Love hath gotten more.','The Sirens’ Song',Ye,'Love',hl=4,pen=0),
jc2('O many a day have I made good ale in the glen','The birds go to sleep by the sweet wild twist of her song.','The Outlaw of Loch Lene',Ye,'Love',hl=4,ex2=IR.format('From the Irish')),
kt('All in the April morning','And thought on the Lamb of God.','Sheep and Lambs',Me,'God',hl=4),
gc('My Damon was the first to wake','But that we meet, and that we love.','Meeting',Ye,'Love',hlast=4),
tp('I play’d with you ’mid cowslips blowing','Will be an hundred years ago.','Love and Age',Me,'Love',hl=2),
cpm('Why, having won her, do I woo?','She’s not and never can be mine.','The Married Lover',Ye,'Love',hl=4),
shs('When in the chronicle of wasted time','Have eyes to wonder, but lack tongues to praise.','Sonnets, xvi — When in the chronicle of wasted time',Su,'Love',hlast=2,**g('xvi','Sonnets')),
shs('Being your slave, what should I do','Though you do any thing, he thinks no ill.','Sonnets, vii — Being your slave, what should I do but tend',Ye,'Love',hl=2,**g('vii','Sonnets')),
shs('How like a Winter hath my absence been','That leaves look pale, dreading the Winter’s near.','Sonnets, xii — How like a Winter hath my absence been',Me,'Love',hl=2,**g('xii','Sonnets')),
rh('Here a pretty baby lies','Th’ easy earth that covers her.','Another — Here a pretty baby lies',Me,'Death',hl=4,ex2=' The anthology heads it ‘Another’; it follows the ‘Epitaph upon a Child that died’.'),
jm('Cyriack, whose Grandsire','And when God sends a cheerful hour, refrains.','To Cyriack Skinner',Re,'God',hlast=6,ex2=' In Milton’s own spelling, as the anthology prints him.'),
ld('Tell me not what too well I know','With nectar, and runs on.','On Catullus',DH,'Art',hlast=4),
ld('From you, Ianthe, little troubles pass','Cut down, and up again as blithe as ever.','Ianthe',Ye,'Love',hl=4),
ld('Mild is the parting year, and sweet','The tear that would have soothed it all.','Autumn',Me,'Death',hlast=4),
ps('Away! the moor is dark beneath the moon','From the music of two voices, and the light of one sweet smile.','Remorse',Me,'Love',hl=2),
rb('O saw ye bonnie Lesley','There’s nane again sae bonnie!','Bonnie Lesley',Ye,'Love',hl=4),
rb('O were my Love yon lilac fair','Till fley’d awa’ by Phœbus’ light.','O were my Love yon Lilac fair',Ye,'Love',hl=4),
ww('O friend! I know not which way I must look','And pure religion breathing household laws.','England, 1802, i — O friend! I know not which way I must look',Fu,'War',hook='Plain living and high thinking are no more:',**g('i','England, 1802')),
br('Del Cascar, Del Cascar,','Hot the tears Del Cascar wept.','Del Cascar',DH,'Art',hl=4),
pld('Out in the sky the great dark clouds are massing','Which out of sight and sound is passing, passing?','Ships That Pass in the Night',Ye,'Death',hl=5),
mck('I must not gaze at them although','You’re fair and I am dark.','The Barrier',Ye,'Love',hlast=4),
mck('So much have I forgotten in ten years','Beneath the poinsettia’s red in warm December.','Flame-Heart',Ye,'Earth',hl=2),
jwj('O brothers mine, take care! Take care!','And in her smile there is a blight.','The White Witch',Dr,'Love',hl=6,pen=0),
]
