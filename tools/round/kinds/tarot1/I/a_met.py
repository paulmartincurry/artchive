# Tarot and playing cards from the Met's Open Access records.
TAGS = 'playing cards, cards, card game, deck, tarot, tarocchi, court cards, game'
FH = 'Flemish Hunting Deck'
CL = 'Paper (four layers of pasteboard) with pen and ink, opaque paint, glazes, and applied silver and gold'
D.update(mr=EU, region='Southern Netherlands', mm=LE, sj='MG', emo='Whimsy', kind='playing cards, card deck', score=225, gf='Full-Bleed Color')
CT = TAGS + ', cloisters playing cards, flemish hunting deck, 15th century, medieval, hunting, burgundian, painted cards'
ONLY = W(FH, 'It is significant in that it is the only complete set of ordinary playing cards from the fifteenth century.')
SUITS = W(FH, 'The suits are based on hunting items, consisting of game nooses, hound tethers, horns, and dog collars.')
ILLUM = W(FH, 'in the contemporary technique for illuminated manuscripts')
FASH = W(FH, 'the type of jacket and haircut, worn above the ears, was popular for royalty between 1470 and 1480')
UNUSED = W(FH, 'The cards are in very good condition, indicating they were used very little or not at all.')
DROUOT = W(FH, 'In the auction catalogue it was mentioned as an incomplete set of tarot cards dating from the sixteenth century.')
KENTER = W(FH, 'Kenter kept the set for some years, even cycling with it in his coat pocket through Amsterdam')
SOTH = W(FH, 'On 6 December 1983, the set of cards was sold at Sotheby')
ESC = W(FH, 'Kenter was transported to the auction house under a police escort.')
COLOR = W(FH, 'the color red is used for the collars and horns while the color blue is used for the tethers and nooses')
ONES = W(FH, 'there are ones instead of the usual aces')
BACKS = W(FH, 'The cards appear rounded on the ends and the backs are not painted.')
WEALTH = W(FH, 'The set was likely made for a wealthy client.')
GAMB = W(FH, 'a most likely use would have been gambling')
def CC(k, t, note, evs): E(k, f'{t} (The Cloisters Playing Cards)', 'Maker unknown', 'ca. 1475–80', 1477, CL, CT + ', ' + t.lower(), note, evs, orig=None)
CC('M7', 'King of Horns', "A crowned king in a long red robe holds a scepter, a red hunting horn painted beside his head. The deck is the only complete set of ordinary playing cards to survive from the 1400s.", [ONLY])
CC('M8', 'Queen of Horns', "A queen in a white veil and a purple gown trimmed with ermine stands beside a red hunting horn. The suits are hunting gear: game nooses, hound tethers, horns and dog collars.", [SUITS])
CC('M9', 'Knave of Horns', "A young man in red hose and a short jacket blows a hunting horn, a spear in his other hand. The cards were drawn and painted on pasteboard, the way manuscripts were illuminated.", [ILLUM])
CC('M20', 'King of Tethers', "A bearded king in a red jacket and black hose holds his scepter, blue hound tethers hanging on either side. Sotheby's fashion experts dated the deck by its jackets and haircuts, popular with royalty between 1470 and 1480.", [FASH])
CC('M21', 'Queen of Tethers', "A queen in a red gown with blue sleeves stands among blue hound tethers. The cards are in such good condition that they were probably hardly used.", [UNUSED])
CC('M22', 'Knave of Tethers', "A knave in a red jacket carries a long spear over his shoulder, blue tethers hung around him. A Paris auction catalogue of 1978 called the deck an incomplete sixteenth-century tarot.", [DROUOT])
CC('M33', 'King of Collars', "A king in a blue tunic marked with red dog collars and gold hose rests a hand on a long sword. The Amsterdam dealer who bought the deck in 1978 used to cycle around the city with it in his coat pocket.", [KENTER])
CC('M34', 'Queen of Collars', "A queen in a fur-trimmed gown carries a shield painted with a red dog collar. The deck sold at Sotheby's in London on 6 December 1983, and the Met bought it.", [SOTH])
CC('M35', 'Knave of Collars', "A knave in a red jacket and blue hose holds a long staff, a red dog collar painted at his side. The dealer who sold the deck in 1983 went to the auction house under police escort.", [ESC])
CC('M46', 'King of Nooses', "A crowned king in a purple cloak and black hose stands with a blue game noose by his feet. Collars and horns are painted red, tethers and nooses blue.", [COLOR])
CC('M47', 'Queen of Nooses', "A queen in a green gown and tall headdress holds a blue noose, with others hung around her. The set was probably made for a wealthy client.", [WEALTH])
CC('M48', 'Knave of Nooses', "A knave in a blue-spotted tunic and pointed hood carries a staff hung with blue nooses. The most likely use for such cards in the 1400s was gambling.", [GAMB])
CC('M10', '10 of Horns', "Ten red hunting horns, each with its cord, are set in rows on a cream ground inside a red-edged oval. The ends are rounded and the backs are left unpainted.", [BACKS])
CC('M19', '1 of Horns', "A single red hunting horn sits in the middle of an empty cream card. The deck has ones where a modern pack has aces, and no jokers.", [ONES])

D.update(region='Italy (Ferrara)', mm=PR, sj='GD', emo='Sublime', kind='tarocchi, engraving, old master print', score=225, gf='Line & Cut')
MT = 'Mantegna Tarocchi'; ET = TAGS + ', mantegna tarocchi, e-series, ferrara, renaissance, engraving, personification'
ED = W(MT, 'Despite their name, they are educational visual aids, showing personifications of social classes or abstractions.')
NOTG = W(MT, 'Mantegna Tarrochi were not used for card games or divination, but were likely educational tools for upper-class children')
GOLD = W(MT, 'Examples in Cincinnati and New York have traces of hand-colouring in gold, which is very rare in prints')
NOTM = W(MT, 'Art historians no longer believe Andrea Mantegna was the engraver of any of them')
COSSA = W(MT, 'there is a growing consensus the engravings were made by artists working with Francesco del Cossa, at the Estensi Court')
MS = W(MT, 'Some of the images are copied in a manuscript dated 1467, which is believed to give a terminus ante quem for the E-series.')
DUR = W(MT, 'Albrecht Dürer drew copies of several during his visits to Italy 1495 and 1505')
ME = 'Master of the E-Series Tarocchi'
E('M0', 'Geometry (Geometria XXIIII)', ME, '1460–70', 1465, 'Engraving', ET + ', geometry, liberal arts, compass',
  "A woman sits on a cloud with a pair of compasses, measuring a tablet on her lap. The fifty cards were never a tarot: they were teaching pictures of the ranks of society and abstract ideas.",
  [ED, R('active Ferrara, 1460')])
E('M1', 'Poetry (Poesia XXVII)', ME, 'ca. 1465–67', 1466, 'Engraving with gold hand coloring', ET + ', poetry, muse, fountain, gold',
  "A seated woman plays a pipe while water pours from a jug beside her. This impression has gold laid on by hand, which the Met's record notes and which is very rare in prints.",
  [R('Engraving with gold hand coloring'), GOLD])
E('M3', 'Arithmetic', ME, '1460–70', 1465, 'Engraving with gold hand coloring', ET + ', arithmetic, liberal arts, counting, coins',
  "A crowned woman stands counting coins from a cloth in her hands. The cards were probably lessons for upper-class children, not for play or fortune-telling.",
  [NOTG, R('Engraving with gold hand coloring')])
E('M4', 'Euterpe (Euterpe XVIII)', ME, 'ca. 1465–67', 1466, 'Engraving', ET + ', euterpe, muse, music, flute',
  "Euterpe, the muse of music, stands in a landscape playing a double pipe. Some of the set was copied into a manuscript dated 1467, which shows the engravings came first.",
  [MS])
E('M2', 'Tarocchi Cards (uncut sheet)', 'Anonymous, Italian, 15th to 16th century', 'ca. 1500', 1500, 'Woodcut with pochoir in red, blue and brown', TAGS + ', uncut sheet, woodcut, stencil, pochoir, italian, renaissance',
  "Sixteen tarot cards are printed on one sheet, never cut apart, colored through stencils in red, blue and brown. The Met bought it with the Harris Brisbane Dick Fund in 1926.",
  [R('Woodcut with pochoir in red, blue and brown'), R('Harris Brisbane Dick Fund, 1926')], region='Italy', orig='Tarocchi Cards')

D.update(region='Germany', mm=PR, sj='MG', emo='Whimsy', kind='playing card, engraving, old master print', score=220, gf='Line & Cut')
MPC = 'Master of the Playing Cards'
E('M61', 'The Queen of Flowers', MPC, 'ca. 1435–40', 1437, 'Engraving printed from two plates', TAGS + ', queen, flowers, engraving, earliest engraving, german, gothic',
  "A queen in a tall jeweled headdress sits sideways on a cushion, holding a flower, with a spray of blossoms above her. It was printed from two plates. Christie's sold it in London in 2006 for £243,200, and it went to the Met.",
  [R('Engraving printed from two plates'), W(MPC, "Christie's London auctioned a print titled Queen of Flowers for £243,200"), W(MPC, 'The print is now part of the print collection at the Metropolitan Museum of Art.')])
E('M59', 'Playing Card, with Wild Woman and Unicorn', 'Master ES', '15th century', 1460, 'Engraving; second state', TAGS + ', wild woman, unicorn, wild man, engraving, master e.s., german, gothic',
  "A long-haired wild woman sits with a unicorn resting its head in her lap. Master E. S. was probably the first printmaker to put his initials on his work. He was probably trained as a goldsmith.",
  [W('Master E. S.', 'He was probably the first printmaker to place his initials on his work.'), W('Master E. S.', 'probably came from a background and training as a goldsmith')])
E('M65', 'Sheet of Playing Cards (with figures)', 'Georg Schachomair', '16th century', 1575, 'Woodcut', TAGS + ', uncut sheet, woodcut, german, landsknecht, court cards',
  "Uncut court cards fill the sheet: men in slashed doublets and feathered hats, with rows of suit marks beside them. Playing cards and religious pictures were the most common uses for woodcuts at the time.",
  [W('Playing card', 'Playing cards even competed with devotional images as the most common uses for woodcuts in this period.')], orig='Sheet of Playing Cards')
E('M66', 'Sheet of uncut playing cards', 'Anonymous, Italian, 16th century', 'ca. 1550–1600', 1575, 'Woodcut', TAGS + ', uncut sheet, woodcut, italian, court cards, gold',
  "Twenty court cards are printed on one sheet in rows, figures in gold and dark ink waiting to be cut apart. The sheet is 44.5 cm tall.",
  [R('17 1/2 × 11 7/16 in. (44.5 × 29 cm)')], region='Italy')

D.update(region='France', mm=LE, sj='MG', emo='Whimsy', kind='playing cards, fortune-telling cards, cartomancy', score=215, gf='Full-Bleed Color')
JD = 'Etching and hand coloring (watercolor)'; JT = TAGS + ', jeu d\'or, fortune telling, cartomancy, costumes, 18th century, french, hand-colored'
def JO(k, t, desc, evs): E(k, f'{t} (Jeu d\'Or playing cards)', 'Anonymous, French, 18th century', '1700–99', 1750, JD, JT + ', ' + t.lower(), desc, evs, orig=f'{t} from playing cards "Jeu d\'Or"')
GH = R('Gift of the Estate of James Hazen Hyde, 1959')
JO('M67', 'Kouriliens', "Two Kurilians, a bearded man in yellow and blue and a figure in green with a wide hat, walk across a strip of ground. A playing card is printed in the corner. A question and its fortune run around the border. Each card is 8.1 cm tall.", [R('3 3/16 × 2 1/16 in. (8.1 × 5.3 cm)')])
JO('M68', "L'Asie", "Asia is a figure in a red robe holding a branch, an incense burner at her feet and a camel lying behind. Each card mixes a costume picture, a playing card and a printed fortune. It was etched and colored by hand in watercolor.", [R(JD)])
JO('M69', "L'Afrique", "Africa wears a robe and an elephant-head headdress, with a lion at her feet and a playing card set into the scene. The Met's set came from the estate of James Hazen Hyde in 1959.", [GH])
E('M70', "L'Amerique (Jeu d'Or playing cards)", 'Anonymous, French, 18th century', '1700–99', 1750, JD, JT + ", l'amerique, america, continents",
  "America is shown as a man with a feathered headdress, a bow and an arrow, an alligator at his feet. Each card was etched, then colored by hand in watercolor.",
  [R(JD)], orig='L\'Amerique from playing cards "Jeu d\'Or"')
JO('M76', "Hab.ts d'Otaiti", "Three Tahitians in red, blue and yellow sit and stand together, under a numbered question and fortune. The set was given to the Met in 1959 from the estate of James Hazen Hyde.", [GH])
JO('M77', "Tattare d'Usbec", "An Uzbek Tatar in a red coat, blue trousers and a turban opens his hands, a playing card in the corner. Each card is 8.1 cm tall.", [R('3 3/16 × 2 1/16 in. (8.1 × 5.3 cm)')])
JO('M78', "Hab.ts d'Egypte", "Two Egyptians in a blue robe and a red cloak meet beside a palm and a pyramid, with a fortune printed in the border. Each card was etched and then colored by hand.", [R(JD)])
E('M196', 'La Fortune (Costumes des Peuples Étrangers playing cards)', 'Anonymous, French, 18th century', '1700–99', 1750, JD, JT + ', fortune, fortuna, wheel, quartets',
  "Fortune balances on a ball, naked but for a flying orange scarf. The card comes from a set for the game of quartets called Costumes des Peuples Étrangers. It was etched and colored by hand.",
  [R('playing cards (for quartets) "Costumes des Peuples Étrangers"'), R(JD)], orig='La Fortune, from the playing cards (for quartets) "Costumes des Peuples Étrangers"')

D.update(region='Spain (Barcelona)', mm=LE, sj='MG', emo='Whimsy', kind='playing cards, uncut sheet', score=205, gf='Line & Cut')
E('M71', 'Sheet of playing cards for children', 'Juan Llorens', 'ca. 1860–70', 1865, 'Wood engraving and letterpress', TAGS + ', children, uncut sheet, spanish suits, swords, cups, barcelona',
  "Rows of small cards with Spanish suits, swords, cups and clubs, are printed with figures and captions, ready to cut out. Juan Llorens was active in Barcelona from about 1855 to 1870.",
  [R('Spanish, active Barcelona, ca. 1855–70')])

D.update(region='Italy (Venice)', mm=PR, sj='GD', emo='Sublime', kind='fortune-telling book, woodcut, divination', score=210, gf='Line & Cut')
E('M208', 'Le Sorti, intitolate giardino di pensieri (title page)', 'Francesco Marcolini da Forli', 'October 1540', 1540, 'Woodcut illustrations', TAGS + ', fortune telling, divination, book, venice, renaissance, woodcut, playing cards',
  "Robed figures, some sprawled on the ground, fill a colonnade under the printed title of Marcolini's book of fortunes. Marcolini was born in Forlì about 1500 and died in Venice after 1559.",
  [R('Forli ca. 1500–after 1559 Venice')], orig='Le Sorti...intitolate giardino di pensieri')
E('M210', 'Triompho di Fortuna (title page)', 'Sigismundo Fanti', 'January 1526', 1526, 'Printed book with woodcut illustrations', TAGS + ', fortune telling, divination, book, venice, ferrara, renaissance, woodcut, wheel of fortune',
  "A woodcut title page shows a great globe above a crowd and a city gate, under the words Triompho di Fortuna. Fanti was born in Ferrara and worked in Venice, where the book was printed in January 1526.",
  [R('born Ferrara, active Venice 16th century'), R('city: Venice')], orig='Triompho di Fortuna')

D.update(region='England (London)', mm=PR, sj='MG', emo='Dark Humor', kind='caricature, character cards', score=210, gf='Full-Bleed Color')
E('M226', 'Twelfth Night Characters', 'Thomas Rowlandson', '1811', 1811, 'Hand-colored etching', TAGS + ', twelfth night, character cards, caricature, satire, regency, rowlandson',
  "Twenty small cartoon figures stand in a grid, a cast of comic types meant to be cut out and drawn as roles on Twelfth Night. Rowlandson was born in the City of London. He died there in 1827.",
  [W('Thomas Rowlandson', 'Rowlandson was born in Old Jewry, in the City of London.'), W('Thomas Rowlandson', 'Rowlandson died on 21 April 1827')])

D.update(region='Japan', mr=EA, mm=PR, sj='MG', emo='Yearning', kind='surimono, karuta, poem cards', score=210, gf='Full-Bleed Color')
E('M79', 'Box with Cards for the Poem Card Game', 'Ryūryūkyo Shinsai', 'ca. 1799–1823', 1810, 'Woodblock print (surimono); ink and color on paper', TAGS + ', karuta, uta-garuta, poem cards, hyakunin isshu, surimono, japanese, new year',
  "A pink lacquer box spills its poem cards beside a folded cloth, with verses printed above. The game pairs two sets of 100 cards, one waka poem on each. It is played mostly at New Year.",
  [W('Uta-garuta', 'A set of uta-garuta contains two sets of 100 cards, with a waka poem written on each.'), W('Uta-garuta', 'the game is played mostly on Japanese New Year holidays')],
  an="The Met gives no date; the label uses the years Shinsai is recorded as active (Japanese, active ca. 1799–1823).")

D.update(region='Mexico', mr=AM, mm=PR, sj='DB', emo='Whimsy', kind='board game, broadside', score=210, gf='Line & Cut')
E('M374', 'Game of the Coyote', 'José Guadalupe Posada', '1911', 1911, 'Zincograph and letterpress', TAGS + ', board game, coyote, broadside, mexico, posada, game sheet',
  "A printed game board of crossing lines fills the sheet under the title El Nuevo Coyote, with a coyote drawn at its center. Posada made it two years before his death in Mexico City in 1913.",
  [R('Aguascalientes 1852–1913 Mexico City')])
