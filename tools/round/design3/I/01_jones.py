# Owen Jones, The Grammar of Ornament, plates from the 1868 edition (Internet Archive scans of the Getty Research Institute copy)
D.update(region='England (London)', mr=EU, shelf=['Ornament', 'Pattern', 'Colour plates'], emo='Resolve',
         rights=pd('Owen Jones died in 1874 and this edition of the book was published in 1868'))
OJ = 'Owen Jones (architect)'
GM = 'Chromolithograph'
def J(n, sec, rom, tags, note, evs, **ov):
    t = ov.pop('t', None) or (f'{sec} Ornament, Plate {rom} (The Grammar of Ornament)' if sec else f'Plate {rom} (The Grammar of Ornament)')
    E(n, t, 'Owen Jones', '1868 edition (first published 1856)', 1868, GM, 'owen jones, grammar of ornament, ' + tags, note, [R('bookyear1868')] + evs, **ov)
F56 = W(OJ, 'publish, in 1856')
F37 = W(OJ, 'Jones expanded his propositions to create 37 "general principles in the arrangement of form and colour in architecture and the decorative arts" which became the preface to the 20 chapters of The Grammar of Ornament.')
F19 = W(OJ, 'The first 19 chapters of the Grammar present key examples of ornament from a number of sources which were diverse both historically and geographically')
FME = W(OJ, 'examining the Middle East in the chapters on Arabian, Turkish, Moresque (Alhambra) and Persian ornament')
FEG = W(OJ, 'Jones and Goury travelled together to Egypt to study the Islamic architecture of Cairo and the ancient sites')
FAL = W(OJ, "Jones's studies of the Alhambra in Granada were pivotal in the development of his theories on flat pattern, geometry and polychromy.")
FGO = W(OJ, 'Goury died of cholera – at the age of 31 – during their six-month stay at the Alhambra')
FPR = W(OJ, 'therefore Jones undertook the printing work himself')
FGE = W(OJ, 'he chose a simple palette of red, yellow and blue for the interior ironwork')
FSC = W(OJ, 'The Grammar was influential in design schools in the latter half of the nineteenth century')
FNA = W(OJ, "The final chapter, titled 'Leaves and Flowers from Nature'")

J(0, 'Egyptian', 'V', 'egyptian, feather fans, lotus, boat, vases, yellow, blue',
  "Feather fans, lotus-topped staffs, cups on stands and a boat with a lotus at each end are laid out on a cream sheet. This is plate 5 of the book, from its Egyptian chapter. Jones had traveled to Egypt himself with the French architect Jules Goury to study its ancient sites.",
  [R('The Grammar of Ornament plate 5'), RX(r'EGYPTIAN N°2'), FEG])
J(3, 'Greek', 'XVIII', 'greek, palmette, lotus border, orange and black, vase painting pattern',
  "Rows of palmettes, lotus buds and leaf borders fill the sheet in orange and black. It is plate 18 of The Grammar of Ornament, which Jones first published in 1856. The book has 20 chapters, 19 of them on the ornament of one people or period.",
  [R('The Grammar of Ornament plate 18'), RX(r'GREEK N°4'), F56, F37, F19])
J(5, 'Moresque', 'XL', 'moorish, alhambra, spandrel, arch, arabesque, islamic pattern, red blue gold',
  "Six corners of arches are filled with fine scrolling leaves in red, blue and gold. The Moresque chapter of the book is drawn from the Alhambra in Granada. Jones spent six months there in the 1830s, and his traveling companion Jules Goury died of cholera during the stay.",
  [R('The Grammar of Ornament plate 40'), RX(r'MORESQUE N°'), FME, FGO])
J(6, 'Moresque', 'XLII*', 'moorish, alhambra, star pattern, interlace, islamic geometric pattern, red blue gold',
  "Two panels of interlaced star pattern in red, blue and gold fill the sheet, the lower one with a blue inscription at its center. The book's Moresque chapter covers the Alhambra. Jones's studies there shaped his ideas on flat pattern, geometry and color.",
  [R('The Grammar of Ornament plate 42*'), FME, FAL])
J(12, 'Indian', 'LIII', 'indian, floral, medallion, book cover, green, red, flowers',
  "A pointed oval medallion sits inside a wide border, and the whole sheet is covered with small flowers on green and red. It is plate 53 of the book, from its Indian chapter. The Grammar was used in design schools through the later nineteenth century.",
  [R('The Grammar of Ornament plate 53'), RX(r'INDI(?:AN|SGH)'), FSC])
J(13, 'Indian', 'LIV*', 'indian, floral, lacquer, flowers, long panels, blue',
  "Two long panels are packed with flowers, one on a dark ground and one on blue, with a strip of black border at each end. It is plate 54* of the book, from its Indian chapter. Jones opened the book with 37 general principles for arranging form and color.",
  [R('The Grammar of Ornament plate 54*'), RX(r'INDISCH'), F37], t='Indian Ornament, Two Flowered Panels, Plate LIV* (The Grammar of Ornament)')
J(17, 'Egyptian', 'X', 'egyptian, repeat pattern, ceiling pattern, lotus, squares, yellow blue red',
  "Twenty squares of repeating pattern in yellow, blue, red and green fill the sheet, several built from lotus flowers. It is plate 10 of the book, from its Egyptian chapter. For the 1851 Great Exhibition building Jones had picked a palette of red, yellow and blue for the ironwork.",
  [R('The Grammar of Ornament plate 10'), RX(r'EGYPTIAN N°7'), FGE])
J(23, '', 'XXI', 'greek style, sprigs, leaves, wave border, black ground, cream',
  "Black panels carry sprigs, leaves, dotted branches and wave borders in cream and orange. It is plate 21 of The Grammar of Ornament. Jones first published the book in 1856, and this scan is from the 1868 edition.",
  [R('The Grammar of Ornament plate 21'), F56], an='The scan carries no caption, so the title gives the plate number alone.')
J(27, 'Byzantine', 'XXX', 'byzantine, mosaic, geometric, pavement, green gold red',
  "Dozens of small geometric mosaic patterns in green, gold, red and black are fitted together like a pavement. It is plate 30 of the book, from its Byzantine chapter. The first 19 chapters each show the ornament of one people or period.",
  [R('The Grammar of Ornament plate 30'), RX(r'BYZANTINE N° 3'), F19])
J(46, 'Persian', 'XLVI', 'persian, islamic, arch, cartouche, border, blue gold red',
  "Arches, borders and cartouches in blue, gold and red are arranged over the sheet. It is plate 46 of the book, from its Persian chapter. Persian is one of four chapters on the Middle East, beside Arabian, Turkish and Moresque.",
  [R('The Grammar of Ornament plate 46'), RX(r'PERSrSCH'), FME])
J(49, 'Italian', 'LXXXVII', 'italian, renaissance, grotesque, scrollwork, birds, flowers, pale',
  "Upright panels hold thin scrolling plants with flowers and small birds on a pale ground, with a key-pattern border at the foot. It is plate 87 of the book, from its Italian chapter. Jones first published the book in 1856.",
  [R('The Grammar of Ornament plate 87'), RX(r'ITALIAN N°2'), F56])
J(57, 'Middle Ages', 'LXVII*', 'medieval, borders, chevron, greek key, leaves, pink green blue',
  "Strips of border pattern run in every direction: chevrons, key patterns and curling leaves in pink, green and blue. It is plate 67* of the book, from its chapter on the Middle Ages. The book's preface sets out 37 general principles of form and color.",
  [R('The Grammar of Ornament plate 67*'), RX(r'MIDDLE AGES'), F37])
J(63, 'Greek', 'XIX', 'greek, palmette, terracotta, black, borders, vase painting pattern',
  "Large palmettes in terracotta on black stand at the center, with stacks of small borders on either side. It is plate 19 of the book, from its Greek chapter. The Grammar was used in design schools through the later nineteenth century.",
  [R('The Grammar of Ornament plate 19'), RX(r'GREEK N° 5'), FSC])
J(67, 'Persian', 'XLV', 'persian, tile pattern, stars, triangles, geometric, yellow green red blue',
  "Squares of tile-like pattern, with stars, triangles and crosses, are set side by side in yellow, green, red and blue. It is plate 45 of the book, from its Persian chapter. Jones first published the book in 1856.",
  [R('The Grammar of Ornament plate 45'), RX(r'PERSIAN N°2'), F56])
J(70, 'Chinese', 'LXII', 'chinese, fruit, flowers, peaches, sprays, cream ground, porcelain',
  "Sprays of fruit and flowers are scattered over a cream ground, with small round flower medallions at the edges. It is plate 62 of the book, from its Chinese chapter. The first 19 chapters each show the ornament of one people or period.",
  [R('The Grammar of Ornament plate 62'), RX(r'CHINESE N° 4'), F19])
J(80, 'Moresque', 'XXXIX', 'moorish, alhambra, interlace, knot pattern, islamic geometric pattern, brown white',
  "Panels of interlaced bands, knotted into squares and borders, are drawn in brown and white with touches of green, blue and yellow. The book's Moresque chapter covers the Alhambra in Granada. To print his earlier book on the palace, Jones had taken on the color printing himself.",
  [R('The Grammar of Ornament plate 39'), RX(r'MORESQUE N° I'), FME, FPR])
J(81, 'Moresque', 'XLII†', 'moorish, alhambra, star pattern, zigzag, islamic geometric pattern, brown blue',
  "The upper panel is a many-pointed star pattern in brown and blue. Below it, broad angled bands lock together around six-petaled flowers. The Moresque chapter is drawn from the Alhambra, where Jones's studies shaped his ideas on flat pattern and geometry.",
  [R('The Grammar of Ornament plate 42†'), FME, FAL], t='Moresque Star and Band Patterns, Plate XLII† (The Grammar of Ornament)')
J(84, 'Indian', 'LIV', 'indian, vase of flowers, arch, floral border, deep blue',
  "A white vase of flowers stands under a lobed arch on a deep blue ground, inside a border of small blossoms. It is plate 54 of the book, from its Indian chapter. Jones first published the book in 1856, and this scan is from the 1868 edition.",
  [R('The Grammar of Ornament plate 54]'), RX(r'INDISCH'), F56])
J(90, 'Greek', 'XX', 'greek, palmette, scroll, black on terracotta, vase painting pattern',
  "Black palmettes, scrolls and single leaves are spaced out over a terracotta ground. It is plate 20 of the book, from its Greek chapter. Jones opened the book with 37 general principles for arranging form and color.",
  [R('The Grammar of Ornament plate 20'), RX(r'GRIECIHSCH GREEK'), F37])
J(91, 'Pompeian', 'XXIII', 'pompeian, roman, borders, yellow, orange, red, black',
  "Rows of borders, one above another, run across the sheet in yellow, orange, red and black. It is plate 23 of the book, from its Pompeian chapter. The first 19 chapters each show the ornament of one people or period.",
  [R('The Grammar of Ornament plate 23'), RX(r'POMP EI AN'), F19])
J(96, '', 'LXXXVIII', 'renaissance, grotesque, painted panels, scrollwork, frieze',
  "Three upright painted panels of scrolling ornament stand above a frieze of leaves, all on a tan ground. It is plate 88 of The Grammar of Ornament. The book closes with a chapter called Leaves and Flowers from Nature.",
  [R('The Grammar of Ornament plate 88'), FNA], an='The scan carries no caption, so the title gives the plate number alone.')
