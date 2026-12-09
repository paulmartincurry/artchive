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
