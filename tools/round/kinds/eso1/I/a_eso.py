# Esoteric: the rest of Splendor Solis (British Library, 1582), Khunrath's Amphitheatrum, the Rosarium philosophorum, Lambspring and Jennis emblems.
SSA = 'Splendor Solis'; KH = 'Heinrich Khunrath'; RP = 'Rosary of the Philosophers'
F = {
 '22': W(SSA, 'The work consists of a sequence of 22 elaborate images, set in ornamental borders and niches.'),
 'FLASKS': W(SSA, 'incorporates a series of seven flasks, each associated with one of the then-known planets'),
 'BERLIN': W(SSA, 'The earliest version, written in Central German, is dated 1532–1535 and is part of the Kupferstichkabinett Berlin collection'),
 'TRIS': W(SSA, 'The author of the manuscript was considered to be the legendary Salomon Trismosin, allegedly the teacher of Paracelsus, though the name is believed to be a pseudonym.'),
 'HOURS': W(SSA, 'It is illuminated on vellum, with decorative borders like a book of hours'),
 'DURER': W(SSA, 'In miniatures the works of Albrecht Dürer, Hans Holbein and Lucas Cranach were used.'),
 'KING': W(SSA, 'The symbolic process shows the classical alchemical death and rebirth of the king'),
 'TINCT': W(SSA, 'Within the flasks a process is shown involving the transformation of bird and animal symbols into the Queen and King, the white and the red tincture.'),
}
ST = 'splendor solis, alchemy, alchemical manuscript, illuminated manuscript, esoteric, occult, hermetic, salomon trismosin, harley 3469, '
def SS(k, f, t, tags, note, evs, **ov):
    E(k, f'Splendor Solis, folio {f}: {t}', 'Maker unknown', '1582', 1582, 'Parchment', ST + tags, note, [R('Harley 3469'), R('1582')] + evs,
      **{**dict(mr=EU, region='Germany', mm=PA, sj='GD', emo='Wonder', kind='illuminated manuscript, alchemy', museum='British Library, London', score=225, gf='Full-Bleed Color',
      rights='Public domain: painted in 1582 (British Library, Harley MS 3469; Wikimedia Commons: {lic}). Free to use.',
      an="A leaf of the British Library's Splendor Solis (Harley MS 3469, dated 1582), from its Commons file; what is shown follows the file's description of the leaf."), **ov})
SS('SS111', '4', 'The Philosopher with a Flask', 'philosopher, flask, scroll, four elements, peacock, owl, stag',
  "A philosopher in a red robe holds up a flask. A black scroll rises from it reading, in Latin, Let us seek the natures of the four elements. Stags, an owl and a peacock fill the gold border. The book runs to 22 pictures.",
  [R('Let us seek the natures of the four elements'), F['22']])
SS('SS136', '2', 'Arms of the Art', 'arma artis, sun, sun face, shield, coat of arms, monkeys, lute',
  "Two gold suns with human faces shine out, one on a crowned shield. The heading reads Arma Artis, the arms of the art. A monkey plays a lute in the border. The text was credited to Salomon Trismosin, probably a made-up name.",
  [R('Arma Artis'), R('monkeys, one of whom plays the lute'), F['TRIS']])
SS('SS129', '13v', 'Quarrying the Rock', 'rock, quarry, miners, cave, esther and ahasuerus, landscape',
  "Tiny figures dig into a great rock standing in a wide landscape, framed in a gilded roundel. Below, Esther comes before King Ahasuerus. The pictures borrow from Dürer, Holbein and Cranach.",
  [R('alchemists quarry into a rock in nature'), R('Esther and Ahasuerus'), F['DURER']], emo='Quiet')
SS('SS138', '15', 'The Golden Tree', 'golden tree, ladder, crown, bathers, women bathing',
  "A man climbs a ladder into a golden tree with a crown wound round its root, while birds wheel overhead. Below, women bathe. The earliest copy of the book was painted in Germany in the 1530s.",
  [R('a man ascends a ladder propped against a gold tree'), R('nude women are shown bathing'), F['BERLIN']])
SS('SS130', '18', 'The Queen and the Man from the Pond', 'queen, black man, red head, robe, pond, glass globe, stags, monkeys',
  "A winged queen holds out a red robe to a man rising from a pond. His body is black and his head red, partly inside a glass globe. Stags and monkeys sit in the border. The book follows the death and rebirth of a king.",
  [R('a queen offers a robe to a man with a jet black body'), R('his head partially enclosed by a glass globe'), F['KING']])
SS('SS120', '19v', 'The Two-Headed Angel', 'hermaphrodite, rebis, two heads, angel, wings, egg, mirror shield',
  "A winged figure with two heads, a man's and a woman's, holds an egg and a mirror-bright shield. The man's head radiates gold, the woman's silver. It stands in a landscape inside a border of flowers.",
  [R('a winged figure with two heads, one male, one female'), R('The male head radiates gold, the female head silver.')])
SS('SS137', '23', 'The Flask of the Dragon and the Child', 'flask, dragon, child, mercury, chariot, funeral, rural life',
  "Inside a glass flask a small naked figure pours liquid down a dragon's throat. Mercury drives a chariot pulled by dragons across the sky above. A funeral and farm work go on around the niche.",
  [R('a small naked man within a glass vessel pours liquid down the throat of a dragon'), R('funeral procession and rural life')])
SS('SS121', '24', 'The Flask of the Three Birds', 'flask, birds, jupiter, peacocks, chariot, pope, coronation, money',
  "Three birds fight inside a glass flask set in a niche. Above, a chariot drawn by peacocks crosses the sky. Outside, a pope crowns a king and men count money. The flasks run in a series of seven, one for each known planet.",
  [R('three birds engage in ground combat within a glass vessel'), R('the Pope crowns a king'), F['FLASKS']])
SS('SS122', '26', 'The Flask of the Three-Headed Dragon', 'flask, three-headed dragon, dragon, sun, king, chariot, courtiers, wrestling',
  "A dragon with three heads, white, black and red, coils inside a glass flask. A king drives a chariot through the sky above. Round the niche, a king sits with courtiers and men wrestle.",
  [R('a dragon with three heads—one white, one black, one red'), R('men engage in combat sports')], emo='Tension')
SS('SS124', '31v', 'Children at Play', 'children, play, interior, room, butterflies',
  "Small naked children romp across the floor of a timbered room, tumbling, wrestling and riding a hobby horse. Butterflies and birds fill the gold border, as in a book of hours.",
  [R('mostly naked tiny men are shown chaotically playing in an interior room'), F['HOURS']], emo='Whimsy')
SS('SS119', '32v', 'Women Washing Linen', 'laundry, women, washing, drying, stream, linen',
  "Women wash linen at tubs by a stream and lay it out to dry in the sun. It is one of the book's 22 pictures.",
  [R('women washing, hanging and sun drying laundry by a stream'), F['22']], emo='Quiet',
  an="A leaf of the British Library's Splendor Solis (Harley MS 3469, dated 1582), from its Commons file; what is shown follows the file's description.")
KT = 'heinrich khunrath, khunrath, amphitheatrum sapientiae aeternae, alchemy, esoteric, occult, hermetic, engraving, circle, '
KHF = {'1595': W(KH, 'The book was first published at Hamburg in 1595, with four circular elaborate, hand-colored, engraved plates heightened with gold and silver which Khunrath designed and were engraved by Paullus van der Doort.'),
       '1609': W(KH, 'The book was then made more widely available in an expanded edition with the addition of other plates published posthumously in Hanau in 1609.'),
       'DRES': W(KH, 'Khunrath was born in Dresden, Saxony'), 'PHYS': W(KH, 'In September 1591, Khunrath was appointed court physician to Count Rosemberk in Trebona.')}
def KHE(k, t, dl, y, tags, note, evs, **ov):
    E(k, t + ' (Amphitheatrum sapientiae aeternae)', 'Heinrich Khunrath (design); Paullus van der Doort (engraving)', dl, y, ov.pop('medium', 'Engraving, hand-colored'), KT + tags, note, evs,
      **{**dict(mr=EU, region='Germany (Hamburg)', mm=PR, sj='GD', emo='Wonder', kind='engraving, alchemy', museum='', score=225, gf='Full-Bleed Color',
      rights='Public domain (Wikimedia Commons: {lic}). Free to use.',
      an="From Commons. The Commons record suggests Hans Vredeman de Vries; the maker line follows the Wikipedia article on Khunrath, which says he designed the four circular plates and van der Doort engraved them."), **ov})
KHE('KH164', 'The Cosmic Rose', '1595', 1595, 'cosmic rose, tetragrammaton, hebrew letters, christ, flames, pentagrammaton',
  "A figure of Christ stands at the center of a flaming red rose, ringed by Hebrew letters and a band of Latin. A triangle of the Hebrew name of God sits at the top. It is one of four round colored plates Khunrath designed for the 1595 book.",
  [R('The cosmic rose'), R('tetractys of the Tetragrammaton'), KHF['1595']])
KHE('KH165', 'The Hermaphrodite', '1595', 1595, 'hermaphrodite, rebis, globe, dragon, earth, circle of text',
  "A two-headed figure stands on a winged globe above the green earth, at the center of a disc packed with Latin text. Khunrath was a physician from Dresden.",
  [R('The hermaphrodite'), R('1595'), KHF['DRES']])
KHE('KH184', 'The Four, the Three, the Two and the One', '1595', 1595, 'four three two one, triangle, book, tablets, flames, circle',
  "A triangle of words sits inside rings of Latin, with an open book and two stone tablets at its corners and flames along the top. In 1591 Khunrath became court physician to Count Rosemberk.",
  [R('The Four, the Three, the Two, and the One'), KHF['PHYS']])
KHE('KH161', 'The Emerald Tablet', '1606 or earlier', 1606, 'emerald tablet, tabula smaragdina, rock, inscription, mountain',
  "The text of the Emerald Tablet is cut into a great rock in a mountain landscape. The expanded edition of Khunrath's book, with more plates, came out in 1609, after his death.",
  [R('Smaragdtafel'), KHF['1609']], mm=PR, gf='Line & Cut', medium='Engraving')
RPF = {'1550': W(RP, 'The 1550 print includes a series of 20 woodcuts with German-language captions'), 'ROSE': W(RP, 'it refers to a "rose garden", metaphoric of an anthology or collection of wise sayings'),
       'FRANK': W(RP, 'It was published in 1550 as part II of De Alchimia Opuscula complura veterum philosophorum (Frankfurt).'), 'ANDRO': W(RP, '10 and 17 in the form of the hermetic androgyne')}
E('RP54', 'The Green Lion Devouring the Sun (Rosarium philosophorum)', 'Maker unknown', '1550', 1550, 'Woodcut', 'rosarium philosophorum, rosary of the philosophers, green lion, lion devouring the sun, sun, alchemy, esoteric, woodcut',
  "A lion sits up on its haunches and bites into a sun with a human face. It is one of 20 woodcuts in the Rosarium, printed at Frankfurt in 1550. The rosary of the title means a rose garden, a collection of sayings.",
  [R('lion devouring the sun'), R('1550'), RPF['1550'], RPF['ROSE']], mr=EU, region='Germany (Frankfurt)', mm=PR, sj='DB', emo='Dark Humor', museum='', score=230, gf='Line & Cut',
  rights='Public domain: printed in 1550 (Wikimedia Commons: {lic}). Free to use.', an='From Commons; the woodcut is from the 1550 Frankfurt printing.')
E('RP40', 'The Rebis (Rosarium philosophorum)', 'Maker unknown', '16th century', 1580, 'Watercolor on paper', 'rosarium philosophorum, rebis, hermaphrodite, androgyne, moon, crowns, wings, alchemy, esoteric, manuscript',
  "A winged figure with two crowned heads, a man's and a woman's, stands on a crescent moon, holding a cup of snakes and a single snake. A tree of moons grows at one side and a bird stands at the other. The book shows this two-sexed figure in two of its pictures.",
  [R('Il Rebis Androgino o Ermafrodita'), R('Rosarium Philosophorum'), RPF['ANDRO']], mr=EU, region='Germany', mm=DW, sj='GD', emo='Wonder', museum='', score=225,
  rights='Public domain (Wikimedia Commons: {lic}). Free to use.', an="A painted copy of the Rosarium's figure, from Commons; the file names no manuscript or date, so it is dated loosely.")
E('RP57', 'The Marriage of Sun and Moon (Rosarium philosophorum, Czech translation)', 'Jaroš Griemiller', '1578', 1578, 'Ink and watercolor on paper', 'rosarium philosophorum, chemical wedding, sun and moon, king and queen, marriage, alchemy, prague, manuscript',
  "A crowned king standing on a sun and a crowned queen standing on a moon join hands beneath a dove, red script running round them. It comes from a Czech translation of the Rosarium made in Prague in 1578.",
  [R('Jaroš Griemiller'), R('Prague, 1578'), R('Chemical marriage between Sun and Moon')], mr=EU, region='Czechia (Prague)', mm=DW, sj='MG', emo='Yearning', museum='', score=225,
  rights='Public domain: made in 1578 (Wikimedia Commons: {lic}). Free to use.', an='From Commons; maker, place and date from the file record.')
LT = 'lambspring, lambsprinck, de lapide philosophico, musaeum hermeticum, alchemy, emblem, engraving, esoteric, '
E('LA188', 'The Deer and the Unicorn in the Forest (De lapide philosophico, Figure III)', 'Maker unknown, for Lambspring', '1625', 1625, 'Engraving', LT + 'deer, stag, unicorn, forest',
  "A stag and a unicorn face each other among the trees of a dark forest. In the book's verse the two animals stand for the soul and the spirit in the body.",
  [R('Red Deer and Unicorn in a forest'), R('In the Body there is Soul and Spirit'), R('1625')], mr=EU, region='Germany (Frankfurt)', mm=PR, sj='DB', emo='Quiet', museum='', score=215, gf='Line & Cut',
  rights='Public domain: printed in 1625 (Wikimedia Commons: {lic}). Free to use.', an='From Commons; title and date from the file record.')
E('LA186', 'The Salamander in the Fire (De lapide philosophico, Figure X)', 'Maker unknown, for Lambspring', '1678', 1678, 'Engraving', LT + 'salamander, fire, flames, man with a spear',
  "A man drives a salamander into a roaring fire with a long fork. It is the tenth emblem of the Book of Lambspring, reprinted in the Musaeum Hermeticum.",
  [R('Salamander (legendary creature) (Emblem X'), R('Musaeum Hermeticum')], mr=EU, region='Germany (Frankfurt)', mm=PR, sj='DB', emo='Tension', museum='', score=210, gf='Line & Cut',
  rights='Public domain (Wikimedia Commons: {lic}). Free to use.', an='From Commons, by way of the plate as reproduced in an old book on Project Gutenberg; the file is about 600 px.')
E('LA187', 'The Winged Dragon Eating Its Tail', 'Lucas Jennis', 'by 1625', 1625, 'Etching', LT + 'ouroboros, dragon, wyvern, tail, forest, dyas chymica tripartita, lucas jennis',
  "A winged dragon bites its own tail in a clearing among tall trees, its body coiled into a ring. The plate is credited to Lucas Jennis.",
  [R('An etching of a wyvern eating its own tail'), R('Lucas Jennis'), R('1625')], mr=EU, region='Germany', mm=PR, sj='DB', emo='Wonder', museum='', score=225, gf='Line & Cut',
  rights='Public domain (Wikimedia Commons: {lic}). Free to use.', an="From Commons; the record dates it to 1625 or before. The record gives no place.")
