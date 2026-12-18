# From here on, a number as evidence is sentence n of the pool's article (see build.py).
WS='William Shakespeare'
P = {
"The Qur'an": ('Quran', [
 ("Shortly after Muhammad's death the Qur'an was gathered into one text on the order of the first caliph, Abu Bakr. The work was done by companions who had written parts down or knew them by heart.", [8]),
]),
'D. H. Lawrence': ('D. H. Lawrence', [
 ("Four of Lawrence's novels were the subject of censorship trials: Sons and Lovers, The Rainbow, Women in Love and Lady Chatterley's Lover.", [2]),
]),
'Chinese proverb': ('Chinese proverb', [
 ("The proverbs of everyday Chinese talk are mostly not sayings of Confucius. Nobody knows who first said them.", [10]),
]),
'E. M. Forster/A Passage to India': ('E. M. Forster', [
 ("Forster began writing A Passage to India when he came back from India, and later dedicated the book to his friend Masood.", [40]),
]),
'Rabindranath Tagore': ('Rabindranath Tagore', [
 ("In 1913 Tagore became the first Indian, and the first non-European, to win a Nobel Prize.", [1]),
]),
'Percy Bysshe Shelley': ('Percy Bysshe Shelley', [
 ("Shelley died in a boating accident in 1822. He was 29.", [10]),
]),
'Spanish proverb': ('Spanish proverb', [
 ("The first anthology of Spanish proverbs was put together in the 15th century by the Marquis of Santillana.", [5]),
]),
'F. Scott Fitzgerald': ('F. Scott Fitzgerald', [
 ("The Saturday Evening Post published the story with Fitzgerald's name on its cover in May 1920.", [93], {'t': 'Bernice'}),
 ("The Beautiful and Damned was Fitzgerald's second novel. He was at work on it in the winter of 1921, when his wife became pregnant.", [113], {'t': 'Beautiful and Damned'}),
]),
'Gilbert White': ('Gilbert White', [
 ("White was a country parson. After his father died in 1758 he moved back into the family home, The Wakes, in Selborne.", [0, 14]),
]),
'Isabella Bird': ('Isabella Bird', [
 ("The book is made of Bird's letters to her sister, first printed in the magazine The Leisure Hour. It was her fourth book.", [28]),
]),
'Alexander William Kinglake': ('Alexander William Kinglake', [
 ("Kinglake was called to the bar in 1837 and built up a thriving legal practice. He gave it up in 1856 for writing and public life.", [2]),
]),
'Samuel Pepys': ('Samuel Pepys', [
 ("Pepys was the son of a London tailor. He began his diary on 1 January 1660.", [15, 35]),
]),
'Ivor Gurney': ('Ivor Gurney', [
 ("Gurney was a composer as well as a poet. He wrote his Five Elizabethan Songs in 1913 and 1914, while he was a student at the Royal College of Music.", [0, 62]),
]),
'Charlotte Mew': ('Charlotte Mew', [
 ("Mew's first collection, The Farmer's Bride, was published as a chapbook by the Poetry Bookshop in 1916.", [23]),
 ("Mew's father died in 1898 without providing for his family, who had been living in genteel near-poverty.", [4]),
]),
'Henry Newbolt': ('Henry Newbolt', [
 ("Newbolt wrote Vitaï Lampada in 1892. It is probably the best known of all his poems.", [16], {'t': 'Lampada'}),
 ("Newbolt's first book was a novel, published in 1892, and a verse tragedy followed in 1895. His book of ballads, Admirals All, came out in 1897.", [10], {'not': 'Lampada'}),
]),
'Apsley Cherry-Garrard': ('Apsley Cherry-Garrard', [
 ("Cherry-Garrard went over many times what might have saved the men who died coming back from the South Pole. This 1922 memoir is where he did it most fully.", [51]),
]),
'Oliver Wendell Holmes Sr.': ('Oliver Wendell Holmes Sr.', [
 ("Holmes was a Boston physician. He first used the title The Autocrat of the Breakfast-Table for two essays in The New-England Magazine in 1831 and 1832.", [0, 72]),
]),
'Sir Walter Raleigh': ('Sir Walter Raleigh', [
 ("Raleigh published The Discovery of Guiana in 1596, once he was back in England. It made exaggerated claims for what he had found.", [111], {'t': 'Guiana'}),
 ("Raleigh was arrested on his return to England and executed in 1618, to appease Spain.", [14], {'not': 'Guiana'}),
]),
'Sir Philip Sidney': ('Sir Philip Sidney', [
 ("Sidney's sonnets went round in manuscript and were first printed in 1591, in what seems to have been a pirated edition. He had died in 1586.", [61, 0]),
]),
'Fridtjof Nansen': ('Fridtjof Nansen', [
 ("Nansen wrote the book fast: 300,000 words of Norwegian by November 1896. The English translation, Farthest North, was ready in January 1897.", [212]),
]),
'Walter Bagehot': ('Walter Bagehot', [
 ("Bagehot was a journalist and a businessman. In 1858 he married Eliza Wilson, whose father founded and owned The Economist.", [0, 5]),
]),
'William Stanley Braithwaite': ('William Stanley Braithwaite', [
 ("Braithwaite had to leave school at 12, when his father died, to support his family. He published his first collection, of 63 poems, in 1904, at 26.", [5, 7]),
]),
}
for t in ['Macbeth', 'Othello']:
    P[WS + '/' + t] = (WS, [("Shakespeare wrote mainly tragedies until 1608, among them Hamlet, Othello, King Lear and Macbeth.", [13])])
P[WS + '/Hamlet'] = (WS, [("A tradition written down in 1709 has it that Shakespeare himself played the ghost of Hamlet's father.", [58])])
P[WS + '/Julius Caesar'] = (WS, [("Shakespeare based Julius Caesar on Sir Thomas North's 1579 translation of Plutarch's Lives.", [104])])
for t in ['Under the Greenwood Tree', 'Sweet-and-Twenty', 'Dirge', 'Spring and Winter, ii', 'Fairy Land, iv', 'Silvia', 'It was a Lover and his Lass', 'Take, O take those Lips away', 'Aubade']:
    P[WS + '/' + t] = (WS, [("In 1623 two of Shakespeare's fellow actors and friends, John Heminges and Henry Condell, published the First Folio, a collected edition of his plays.", [16])])
