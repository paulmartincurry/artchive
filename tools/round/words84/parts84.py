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
# ---- round 77: prose
AF='Africa, Oceania & Indigenous Americas'
def Pm(name,reg,mac,fame,med,tr=None): return M(name,reg,mac,fame,'Prose',med,tr)
def ln(gid,vol,src,med,date,y): return pr(gid,'The Papers and Writings of Abraham Lincoln',f"The Papers and Writings of Abraham Lincoln, volume {vol} (the edition Project Gutenberg's catalogue credits to Arthur Brooks Lapsley), Project Gutenberg #{gid}: {src}",Pm('Abraham Lincoln','United States',AMR,70,med),date,y)
tw=pr(2600,'War and Peace',f"War and Peace (1869, {W('the book')}) in the translation of Louise and Aylmer Maude, whom the file names (Oxford University Press, 1922–1923, per the same article), Project Gutenberg #2600.",Pm('Leo Tolstoy','Russia',EU,70,'Novel','Louise and Aylmer Maude'),'1869; English 1922–1923',1869,'War and Peace — ')
ta=pr(1399,'Anna Karenina',f"Anna Karenina (1878, {W('the book')}) in Constance Garnett's translation, as the file credits it (London: Heinemann, 1901, per the same article), Project Gutenberg #1399.",Pm('Leo Tolstoy','Russia',EU,70,'Novel','Constance Garnett'),'1878; English 1901',1878,'Anna Karenina — ')
dbk=pr(28054,'The Brothers Karamazov',f"The Brothers Karamazov (1880, {W('the book')}) in Constance Garnett's translation (1912, per the same article), Project Gutenberg #28054.",Pm('Fyodor Dostoevsky','Russia',EU,70,'Novel','Constance Garnett'),'1880; English 1912',1880,'The Brothers Karamazov — ')
dcp=pr(2554,'Crime and Punishment',f"Crime and Punishment (1866, {W('the book')}) in Constance Garnett's translation, as the file credits it (1914, per the same article), Project Gutenberg #2554.",Pm('Fyodor Dostoevsky','Russia (St Petersburg)',EU,70,'Novel','Constance Garnett'),'1866; English 1914',1866,'Crime and Punishment — ')
def dw(gid,vol): return pr(gid,'The Life and Letters of Charles Darwin',f"The Life and Letters of Charles Darwin, edited by his son Francis Darwin (the file prints 1887), volume {vol}, Project Gutenberg #{gid}.",Pm('Charles Darwin','England (Down, Kent)',EU,68,'Letter'),'1887',1887)
d1=dw(2087,'I'); d2=dw(2088,'II')
cv=pr(4666,'Letters from an American Farmer',"Letters from an American Farmer (the file's introduction gives 1782 for the first printing), Letter III, 'What Is an American', Project Gutenberg #4666.",Pm('J. Hector St. John de Crèvecoeur','United States (New York) / France',AMR,52,'Essay'),'1782',1782,'Letters from an American Farmer — ')
ck=pr(6408,'Letters of Anton Chekhov to His Family and Friends',"Letters of Anton Chekhov to His Family and Friends, translated by Constance Garnett, as the file credits it, Project Gutenberg #6408.",Pm('Anton Chekhov','Russia',EU,68,'Letter','Constance Garnett'),'1888',1888)
kc=pr(4280,'The Critique of Pure Reason',f"The Critique of Pure Reason (first edition 1781, second 1787, as the file's prefaces are dated) in J. M. D. Meiklejohn's translation, as the file credits it (1855, {W('the book')}), Project Gutenberg #4280.",Pm('Immanuel Kant','Prussia (Königsberg)',EU,66,'Philosophy','J. M. D. Meiklejohn'),'1781–1787; English 1855',1781,'The Critique of Pure Reason — ')
eq=pr(15399,'The Interesting Narrative of the Life of Olaudah Equiano',"The Interesting Narrative of the Life of Olaudah Equiano, or Gustavus Vassa, the African, Written by Himself (the file prints 1789), chapter II, Project Gutenberg #15399.",Pm('Olaudah Equiano','Nigeria (Igbo) / England',AF,62,'Memoir'),'1789',1789,'The Interesting Narrative — ')
mp=pr(17851,'The History of Mary Prince',"The History of Mary Prince, a West Indian Slave, Related by Herself (the file prints London, 1831); she says in the text that a friend, Miss S——, wrote it down for her. Project Gutenberg #17851.",Pm('Mary Prince','Bermuda / England (London)',AMR,56,'Slave narrative'),'1831',1831,'The History of Mary Prince — ')
def tj(gid,vol): return pr(gid,'Memoir, Correspondence, and Miscellanies, from the Papers of Thomas Jefferson',f"Memoir, Correspondence, and Miscellanies, from the Papers of Thomas Jefferson, edited by Thomas Jefferson Randolph (the file says it follows the 1829 set), volume {vol}, Project Gutenberg #{gid}.",Pm('Thomas Jefferson','United States (Virginia)',AMR,66,'Letter'),'1787',1787)
j2=tj(16782,'II'); j4=tj(16784,'IV')
mz=pr(5307,'The Letters of Wolfgang Amadeus Mozart',"The Letters of Wolfgang Amadeus Mozart (1769–1791), translated from the collection of Ludwig Nohl by Lady Wallace, as the file credits it (the file prints 1866), letter 73, to his father, Mannheim, Nov. 8, 1777, Project Gutenberg #5307.",Pm('Wolfgang Amadeus Mozart','Austria (Salzburg) / Germany (Mannheim)',EU,62,'Letter','Lady Wallace'),'1777; English 1866',1777)
gw=pr(2527,'The Sorrows of Young Werther',f"The Sorrows of Young Werther (1774, {W('The Sorrows of Young Werther')}) in R. D. Boylan's translation, as the file credits it, the first letter (May 4), Project Gutenberg #2527.",Pm('Johann Wolfgang von Goethe','Germany',EU,66,'Novel','R. D. Boylan'),'1774',1774,'The Sorrows of Young Werther — ')
# ---- round 79: prose
em=pr(158,'Emma',f"Emma (published 23 December 1815, with a title page dated 1816, {W('the novel')}), Project Gutenberg #158.",Pm('Jane Austen','England',EU,68,'Novel'),'1815',1815,'Emma — ')
vf=pr(599,'Vanity Fair',f"Vanity Fair (serialised 1847–1848, {W('the novel')}), Project Gutenberg #599.",Pm('William Makepeace Thackeray','England',EU,60,'Novel'),'1847–1848',1848,'Vanity Fair — ')
fr=pr(84,'Frankenstein; or, The Modern Prometheus',f"Frankenstein; or, The Modern Prometheus (first published 1818 and revised in 1831, {W('Frankenstein')}; the file does not say which text it follows), Project Gutenberg #84.",Pm('Mary Shelley','England',EU,68,'Novel'),'1818',1818,'Frankenstein — ')
md=pr(2701,'Moby-Dick; or, The Whale',f"Moby-Dick; or, The Whale (1851, {W('Moby-Dick')}), Project Gutenberg #2701.",Pm('Herman Melville','United States',AMR,70,'Novel'),'1851',1851,'Moby-Dick — ')
ge=pr(145,'Middlemarch',f"Middlemarch (published in parts, 1871–1872, {W('Middlemarch')}), Project Gutenberg #145.",Pm('George Eliot (Mary Ann Evans)','England',EU,68,'Novel'),'1871–1872',1872,'Middlemarch — ')
nz=pr(4363,'Beyond Good and Evil',f"Beyond Good and Evil (1886) in Helen Zimmern's translation (first published 1906, {W('Beyond Good and Evil')}; the file says it reprints her text from The Complete Works of Friedrich Nietzsche, 1909–1913), from the fourth chapter, 'Apophthegms and Interludes', Project Gutenberg #4363. The aphorism's number is left off the text.",Pm('Friedrich Nietzsche','Germany',EU,68,'Aphorism','Helen Zimmern'),'1886; English 1906',1886)
E1+=[
md('meditation and water are wedded for ever','Meditation and water',Su,'Earth',hook='Yes, as every one knows, meditation and water are wedded for ever.',ex2=' From the first chapter, ‘Loomings’.'),
em('If I loved you less, I might be able to talk about it more','If I loved you less',Ye,'Love',hook='If I loved you less, I might be able to talk about it more.',ex2=' Mr. Knightley is speaking.'),
vf('Mother is the name for God','Mother is the name for God',Me,'Love',cs='Sometimes, when she was away',hook='Mother is the name for God in the lips and hearts of little children',ex2=' Cut from the end of a longer paragraph.'),
fr('Nothing is so painful to the human mind','A great and sudden change',Me,'Death',cs='Nothing is so painful',ce='had done the day before.',hs='Nothing is so painful',he='sudden change.',ex2=' Cut from inside a longer paragraph.'),
ge('people are almost always better than their neighbors think they are','Better than their neighbors think',Re,'Love',ce='said Dorothea.',hook='people are almost always better than their neighbors think they are'),
nz('He who attains his ideal','Beyond Good and Evil, 73',Re,'Art'),
nz('He who despises himself','Beyond Good and Evil, 78',DH,'Art'),
]
ww=mk(1322,'Leaves of Grass',f"Leaves of Grass, Project Gutenberg #1322. The file prints no date for the poem; Whitman went on revising and adding to the book from 1855 until his death in 1892 ({W('Leaves of Grass')}), so the card says by 1892. Lines the file wraps are joined.",P_('Walt Whitman','United States',AMR,70),1892,date='By 1892',wrapw=1)
ANP='The Book of American Negro Poetry'
def np_(name,reg,fame,med='Poem'): return mk(11986,ANP,"The Book of American Negro Poetry, chosen and edited by James Weldon Johnson (Harcourt, Brace and Company; the file prints 1922), so the card says by 1922.",P_(name,reg,AMR,fame,med),1922,date='By 1922')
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
G1=" The anthology prints it as number {} of the group it heads ‘{}’; the card's title gives the group and the first line."
def g(n,grp): return dict(ex2=G1.format(n,grp))
wdv=by('Sir William Davenant','England',1668,42); tot=by('Thomas Otway','England',1685,42,med='Song'); gc=by('George Crabbe','England (Suffolk)',1832,48); rj=by('Richard Jago','England (Warwickshire)',1781,38,med='Song'); jr=by('John Ruskin','England',1900,60); ely=by('Edward Robert Bulwer Lytton, Earl of Lytton','England',1892,40)
E1+=[
wdv('Praise is devotion fit for mighty minds','And are, without a beggar’s blush, forgiven.','Praise and Prayer',Re,'God',hl=4),
tot('I did but look and love awhile','And quickly steal the rest.','The Enchantment',Ye,'Love',hl=4),
gc('The ring, so worn as you behold','Worn with life’s care, love yet was love.','A Marriage Ring',Ye,'Love'),
rj('With leaden foot Time creeps along','And rest them when she’s here!','Absence — With leaden foot Time creeps along',Ye,'Love',hl=4),
jr('Trust thou thy Love: if she be proud','yet, for thy peace, She shall endure.','Trust Thou Thy Love',Re,'Love',hl=2),
ely('Since all that I can ever do for thee','The all-endured this nothing-done costs me.','The Last Wish',Ye,'Love'),
ww('By the bivouac’s fitful flame,','By the bivouac’s fitful flame.','By the Bivouac’s Fitful Flame',Me,'War',hl=3,sn=2,pex=1),
ww('A glimpse through an interstice caught','perhaps not a word.','A Glimpse',Ye,'Love',hlast=1),
ww('On the beach at night alone,','And shall forever span them and compactly hold and enclose them.','On the Beach at Night Alone',Su,'God',hl=3,sn=2),
ww('Sometimes with one I love I fill myself','Yet out of that I have written these songs.)','Sometimes with One I Love',Ye,'Love',hlast=2),
ww('Full of life now, compact, visible,','(Be not too certain but I am now with you.)','Full of Life Now',Su,'Death',hl=4),
ww('Joy, shipmate, Joy!','Joy, shipmate, joy.','Joy, Shipmate, Joy!',Su,'Death',hl=3,sn=2,pex=1),
ww('Poets to come! orators, singers','Expecting the main things from you.','Poets to Come',Re,'Art',hl=4),
]
