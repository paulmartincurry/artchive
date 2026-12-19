# Fashion plates: Iribe's Les Robes de Paul Poiret (1908), Barbier's Falbalas et Fanfreluches (1922-23), Charles Martin and Erik Satie's
# Sports et divertissements (1923), Vernet's Incroyables et Merveilleuses (1810-17), the Gallery of Fashion (1794), the Journal des dames (1798), Toudouze (1864).
IR_ = 'Paul Iribe'; PP = 'Paul Poiret'; BB = 'George Barbier (illustrator)'; SED = 'Sports et divertissements'; INC = 'Incroyables and merveilleuses'
HV = 'Horace Vernet'; GOF = 'Gallery of Fashion'; JDM = 'Journal des dames et des modes'; AT = 'Adele-Anaïs Toudouze'
F = {
 'BROUGHT': W(IR_, "recognized Iribe's talent and brought him in to create drawings"),
 'ALBUM': W(IR_, 'These illustrations were later compiled into an album'),
 '1908': W(IR_, 'published in 1908'),
 'POCHOIR': W(IR_, 'These fashion plates were hand colored using the'),
 'STENCIL': W(IR_, 'whereby stencils and metal plates are used'),
 'ROW': W(IR_, "The book created a controversy, as Poiret's design aesthetic promoted clothing with a relaxed line, emphatically denouncing the corseted look"),
 'PUBLICITY': W(IR_, 'providing Poiret with the publicity that ultimately brought him success'),
 'BORN': W(IR_, '(8 June 1883 – 21 September 1935)'),
 'SEVENTEEN': W(IR_, 'At age seventeen Iribe provided illustrations for the popular'),
 'CHANEL': W(IR_, "was Coco Chanel's lover from 1931 to his death"),
 'CORSET': W(PP, 'in 1906, he did the same with the corset'),
 'KIMONO': W(PP, 'Poiret made his name with his controversial kimono coat'),
 'KNIGHTS': W(BB, '"The Knights of the Bracelet"'),
 'DIED': W(BB, 'Barbier died in 1932 at the very pinnacle of his success'),
 'ERTE': W(BB, 'In the mid-1920s he worked with Erté to design sets and costumes for the Folies Bergère'),
 'FIRST': W(BB, 'Barbier was 29 years old when he mounted his first exhibition in 1911'),
 'WALLPAPER': W(BB, 'turned his hand to jewellery, glass and wallpaper design'),
 'TWENTY': W(SED, 'provided the artwork, 20 witty copper plate'),
 'REDRAW': W(SED, 'Charles Martin was commissioned to replace his original illustrations'),
 'CUBIST': W(SED, 'Cubist-influenced style'),
 'POCH2': W(SED, 'rendered into full-color'),
 '900': W(SED, 'published in late 1923 in an edition of 900 numbered portfolio copies'),
 '225': W(SED, "Copies 11 to 225 featured Martin's 1922 plates"),
 'WAR': W(SED, 'ready for the printers when World War I broke out'),
 'STRAV': W(SED, 'Stravinsky was first approached'),
 'FEE': W(SED, 'Satie claimed it was excessive'),
 'SLIDE': W(SED, 'pleasure-seekers prepare to go on a'),
 'PLANE': W(SED, 'mistake for the sound of an airplane'),
 'YACHT': W(SED, 'tosses about members of a yachting party'),
 'TANGO': W(SED, 'tango craze'),
 'ENDLESS': W(SED, 'eternally self-repeating Le Tango'),
 'FACS': W(SED, "Facsimiles of Satie's scores (in black and red ink) appeared in all"),
 'DIRECTORY': W(INC, 'were members of a fashionable aristocratic subculture in Paris during the French Directory (1795–1799)'),
 'CARLE': W(INC, 'caricatures of the wardrobes of the Incroyables and Merveilleuses met with contemporary popular success'),
 'HVBORN': W(HV, '30 June 1789'),
 'BATTLES': W(HV, 'was a French painter of battles, portraits, and'),
 'GOF1': W(GOF, 'first British fashion magazine'),
 'GOF2': W(GOF, 'published in London by Nicholas Heideloff'),
 'GOF3': W(GOF, 'published between 1794 and 1803'),
 'JDM1': W(JDM, 'issued every five days, with eight pages of text and one or two coloured copperplates'),
 'JDM2': W(JDM, 'published between 20 March 1797 and 19 January 1839'),
 'AT1': W(AT, '1822–1899'),
 'AT2': W(AT, 'She was born to a painter and lithographer'),
 'AT3': W(AT, 'To provide for her family, Anaïs worked and produced many fashion illustration plates'),
}
FT = 'fashion plates, fashion illustration, fashion, costume, dress, clothing, '
RPD = 'Public domain (Wikimedia Commons: {lic}). Free to use.'

# Paul Iribe, Les Robes de Paul Poiret (1908)
def IRE(k, p, t, tags, note, evs, **ov):
    E(k, f'{t} (Les Robes de Paul Poiret, p. {p})', 'Paul Iribe', '1908', 1908, 'Pochoir (stencil-colored print)', FT + 'paul iribe, paul poiret, les robes de paul poiret, pochoir, art nouveau, belle epoque, 1908, gowns, ' + tags, note,
      [R('Les Robes de Paul Poiret'), R('1908'), R('Paul Iribe')] + evs,
      **{**dict(mr=EU, region='France', mm=PR, sj='MG', emo='Yearning', kind='fashion plate, pochoir, album', museum='', score=235, gf='Full-Bleed Color',
      rights='Public domain: published in Paris in 1908; Iribe died in 1935 (Wikimedia Commons: {lic}). Free to use.',
      an="A plate from Paul Iribe's album Les Robes de Paul Poiret (Paris, 1908), from a scan of the Internet Archive copy on Commons. The title describes what the plate shows; the record gives only the page."), **ov})
IRE('IR455', 15, 'Three Women by the Fireplace', 'green gown, red gown, armchair, mirror',
  "Three women in long, high-waisted gowns stand by a fireplace, one turned away to show a green dress with an embroidered hem. Poiret brought Iribe in to draw his new designs, and the drawings became this album in 1908.", [F['BROUGHT'], F['ALBUM'], F['1908']])
IRE('IR456', 17, 'Three Women at a Window', 'purple coat, blue gown, yellow gown, window, owl',
  "One woman bends forward in a long striped coat of purple and blue while two others watch, one in yellow, one in blue. The plates were colored by pochoir, built up through stencils one color at a time.", [F['POCHOIR'], F['STENCIL']])
IRE('IR457', 21, 'Three Women by an Oval Mirror', 'green gown, cream gown, gray gown, oval mirror, bench',
  "Three women in narrow, straight gowns of green, cream and gray stand by an oval mirror. Poiret had dropped the corset from his designs in 1906. The album caused a row, since its gowns plainly did without one.", [F['CORSET'], F['ROW']])
IRE('IR458', 25, 'Three Women at a Balustrade', 'striped coat, blue coat, red coat, balustrade, hats',
  "Three women in long coats of striped green, blue and red lean against a stone balustrade, each in a small close hat. The quarrel over the album brought Poiret the publicity that made his name.", [F['PUBLICITY']])
IRE('IR459', 31, 'Woman by a Chest of Drawers', 'pleated gown, rose, portrait, chest of drawers',
  "A woman in a pale, finely pleated gown with a rose at the bodice leans on a dark chest of drawers beneath a portrait. Iribe was 25 when the album came out. He had been drawing for satirical papers since he was seventeen.", [F['BORN'], F['1908'], F['SEVENTEEN']])
IRE('IR461', 19, 'Woman in Green at a Doorway', 'teal gown, sofa, doorway, painting',
  "A woman in a long teal gown pauses at a doorway beside a sofa, a dark painting on the wall behind her. Iribe later designed jewelry with Coco Chanel, who was his partner from 1931 until his death.", [F['CHANEL']])

# George Barbier, Falbalas et Fanfreluches (1922 and 1923 almanacs), Rijksmuseum scans
def FFE(k, yr, t, tags, note, evs, **ov):
    E(k, f'{t} (Falbalas et Fanfreluches, {yr})', 'George Barbier', f'{yr - 1}–{yr}', yr, 'Pochoir and lithograph, hand-colored', FT + 'george barbier, falbalas et fanfreluches, almanac, pochoir, art deco, 1920s, ' + tags, note,
      [R('Falbalas et Fanfreluches'), R('George Barbier'), R('pochoir'), R('Meynial')] + evs,
      **{**dict(mr=EU, region='France', mm=PR, sj='MG', emo='Whimsy', kind='fashion plate, pochoir, almanac', museum='Rijksmuseum', score=235, gf='Full-Bleed Color',
      dims='24.4 × 15.9 cm (sheet)', rights='Public domain (Rijksmuseum, CC0; Wikimedia Commons: {lic}). Free to use.',
      an="A plate from Barbier's almanac Falbalas et Fanfreluches, published in Paris by J. Meynial, from the Rijksmuseum's scan on Commons; the plate's printed title is kept with an English gloss."), **ov})
FFE('FF507', 1922, 'Day and Night (Le Jour et la Nuit)', 'day and night, white gown, black gown, red wall, bouquet',
  "Two women pose against a red wall, one in a white ball gown holding pink flowers, the other in a gown of black lace. Barbier was 29 when he held his first show, in 1911. He died in 1932, at the height of his career.", [F['FIRST'], F['DIED']], titleOriginal='Le Jour et la Nuit')
FFE('FF505', 1922, 'Sweet Talk (Gentils Propos)', 'folk dress, czechoslovak costume, courting, fence, blossom',
  "A young man and woman in Czechoslovak folk dress lean on a wooden fence under a branch of blossom. Each plate in the almanac sets a fashion against a country and a century; this one is marked as 19th-century Czechoslovak.", [R('Tchéco-Slovaque XIXe siècle')], titleOriginal='Gentils Propos')
FFE('FF504', 1922, 'Butterflies (Papillons)', 'butterflies, tree, lawn, summer dress, hooped sleeves',
  "A woman in a pale dress with hooped sleeves reaches up toward butterflies under a tree while two friends lounge on the grass. Vogue called Barbier and his circle of illustrators the Knights of the Bracelet.", [F['KNIGHTS']], titleOriginal='Papillons')
FFE('FF518', 1923, 'Between Two Fires (Entre deux feux)', 'folk dress, czechoslovak costume, bench, suitors, painted arch',
  "A young woman in embroidered festive dress sits on a bench between two young men, under a painted archway. The plate is marked as 20th-century Czechoslovak. Barbier also designed sets and costumes for the Folies Bergère with Erté.", [R('Tchéco-Slovaquie XXe siècle'), F['ERTE']], titleOriginal='Entre deux feux')
FFE('FF512', 1922, 'The Delightful Toilette (La Toilette Délicieuse)', 'checked bodice, trailing skirt, colonnade, mirror, women',
  "A woman in a checked bodice and a long dark skirt cut into trailing points stands in a colonnade, two other women behind her. Barbier also designed jewelry, glass and wallpaper.", [F['WALLPAPER']], titleOriginal='La Toilette Délicieuse')
FFE('FF521', 1923, "The Villa d'Este (La Villa d'Este)", "villa d'este, cypresses, terrace, kissing a hand, italy",
  "A man bows to kiss the hand of a woman in a long dark patterned coat on a terrace lined with cypresses. Barbier's almanacs gave each plate a country and a century; this one is marked France, 20th century.", [R("La Villa d'Este / France XXe siècle")], titleOriginal="La Villa d'Este", emo='Yearning')

# Charles Martin and Erik Satie, Sports et divertissements (drawn 1922, published 1923)
SDT = 'sports et divertissements, charles martin, erik satie, satie, pochoir, art deco, cubism, leisure, sport, 1920s, '
def SDE(k, t, tags, note, evs, mus='', **ov):
    E(k, f'{t} (Sports et divertissements)', 'Charles Martin', '1922; published 1923', 1923, 'Pochoir print', FT + SDT + tags, note,
      [R('Sports'), F['REDRAW'], F['900']] + evs,
      **{**dict(mr=EU, region='France', mm=PR, sj='MG', emo='Joy', kind='pochoir, fashion illustration, album', museum=mus, score=240, gf='Full-Bleed Color',
      rights='Public domain: published in 1923; Martin died in 1934 (Wikimedia Commons: {lic}). Free to use.',
      an="One of Charles Martin's 1922 plates for Sports et divertissements (Paris: Lucien Vogel, 1923), cut from the sheet's margin and printed caption. Commons dates the scan 1914, the year of Martin's first set; these are the redrawn 1922 plates, as the Wikipedia article on the album explains."), **ov})
SDE('SD570', 'The Swing (La Balançoire)', 'swing, cafe, beer, crowd, trees',
  "A woman on a swing flies out over a crowded open-air café, a sign for beer nailed to a tree. Martin first drew the album in 1914. Its publication waited until 1923, and he redrew every plate in a style taken from Cubism.", [F['WAR'], F['CUBIST']], titleOriginal='Balançoire', mus='Bibliothèque nationale de France')
SDE('SD571', 'The Sledge (Le Traîneau)', 'sledge, sled, snow, toboggan, winter',
  "A bundled figure on a sledge shoots down a snowy slope while three walkers trudge up the hill behind. Martin's 1922 drawings were printed by pochoir in full color. Only copies 11 to 225 of the edition carried them.", [F['POCH2'], F['225']], titleOriginal='Traîneau', mus='Bibliothèque nationale de France')
SDE('SD572', 'Flirt', 'flirting, couple, garden, trellis, pink',
  "A woman in pink sits pressed close to a man in a garden, while another man in a yellow suit strides past a trellis. The album came out in 1923 in 900 numbered copies, on handmade paper.", [], titleOriginal='Flirt', mus='Bibliothèque nationale de France')
SDE('SD573', 'The Picnic (Le Pique-nique)', 'picnic, storm cloud, train, field',
  "Picnickers in a field look up at a dark cloud rolling in, a train steaming past behind the fence. In Satie's piece, the picnickers take the first thunder for an airplane.", [F['PLANE']], titleOriginal='Pique-nique', mus='Bibliothèque nationale de France')
SDE('SD574', 'The Water Chute (Le Water-chute)', 'water chute, water slide, boat, fairground, top hat, fan',
  "A boat full of riders tips down a water slide while a couple in a top hat and pink watch from the bank. A story often told says Stravinsky was asked first and turned down the fee. Satie took the job only after his fee was cut.", [F['STRAV'], F['FEE']], titleOriginal='Water-chute', mus='Bibliothèque nationale de France')
SDE('SD559', 'Yachting', 'yacht, sailing, sails, sea, sailor',
  "A yacht heels over under great white sails, a sailor at the mast and a couple in heavy coats at the rail. Satie set the scene with a stern figure in the bass that tosses the party about.", [F['YACHT'], R('Houghton')], titleOriginal='Yachting', mus='Houghton Library, Harvard University')
SDE('SD563', 'Sea Bathing (Le Bain de mer)', 'diving, bathing, sea, sun, lighthouse, swimmer',
  "A woman dives from a height under a rayed sun while a swimmer strokes through the waves below, a lighthouse on the shore. The album's idea came from Lucien Vogel, publisher of the Gazette du Bon Ton.", [W(SED, 'The idea for'), W(SED, 'was initiated by Lucien Vogel'), R('Houghton')], titleOriginal='Bain de mer', mus='Houghton Library, Harvard University')
E('SD564', 'Le Tango (Sports et divertissements)', 'Erik Satie', '1914; published 1923', 1923, "Facsimile of the composer's manuscript score, printed in black and red",
  FT + SDT + 'music, sheet music, score, manuscript, calligraphy, tango, piano, music notation',
  "A page of music in Satie's own hand, set out in black ink on red staves, with his words threaded between the notes. He wrote it in 1914, mocking the tango craze. The piece is written to repeat without end.",
  [R('Sheet music from'), R('Erik Satie (composer)'), F['TANGO'], F['ENDLESS'], F['FACS']],
  mr=EU, region='France', mm=DW, sj='MG', emo='Whimsy', kind='music manuscript, score, calligraphy', museum='Houghton Library, Harvard University', score=230, gf='Line & Cut',
  rights='Public domain: published in 1923; Satie died in 1925 (Wikimedia Commons: {lic}). Free to use.',
  an="Satie's score for Le Tango as printed in facsimile in Sports et divertissements (1923), from the Houghton Library's scan on Commons. Satie's words on the page are his, not quoted in the note.")

# Horace Vernet, Incroyables et Merveilleuses (engraved by Gatine, 1810-17), Rijksmuseum scans
def INE(k, t, yr, tags, note, evs, **ov):
    E(k, f'{t} (Incroyables et Merveilleuses)', 'Georges Jacques Gatine after Horace Vernet', str(yr), yr, 'Engraving, hand-colored', FT + 'incroyables et merveilleuses, incroyables, merveilleuses, horace vernet, dandy, regency, empire, paris, ' + tags, note,
      [R('Incroyables et Merveilleuses'), R('Georges Jacques Gatine'), R('Horace Vernet'), R(str(yr))] + evs,
      **{**dict(mr=EU, region='France', mm=PR, sj='MG', emo='Whimsy', kind='fashion plate, engraving', museum='Rijksmuseum', score=225, gf='Full-Bleed Color',
      rights='Public domain (Rijksmuseum, CC0; Wikimedia Commons: {lic}). Free to use.',
      an="A plate of the series Incroyables et Merveilleuses, from the Rijksmuseum's scan on Commons; the English title glosses the engraved caption the record transcribes."), **ov})
INE('IN406', 'Incroyable No. 1: Boat-Shaped Hat', 1810, 'incroyable, dandy, boat hat, riding boots, cane',
  "A dandy in a boat-shaped hat, a dung-brown coat and leather breeches stands with his cane, hand raised to his face. The engraved caption lists each item. Vernet was 21 when the series began in 1810.",
  [R('Chapeau en Bateau. Habit Couleur Crotin. Culotte de Peau.'), F['HVBORN']], titleOriginal='Incroyable, No. 1: Chapeau en bateau')
INE('IN410', 'Merveilleuse No. 4: Asian Hairstyle', 1810, 'merveilleuse, ball gown, ribbons, hairstyle, flowers',
  "A young woman in a white ball gown striped with ribbons stands with her hair piled high, flowers along her hem. The name of the series goes back to the Incroyables and Merveilleuses, the dandies of Paris in the 1790s.",
  [R('Coeffure Asiatique. Robe de Bal Rayée en Rubans.'), F['DIRECTORY']], titleOriginal='Merveilleuse, No. 4: Coeffure Asiatique')
INE('IN405', 'Merveilleuse No. 31: Dressed for the Theater', 1817, 'merveilleuse, theater, white gown, turban, evening',
  "A woman in a white gown and a soft turban stands with her hands folded, dressed for an evening at the theater. Vernet later became known as a painter of battles.",
  [R('Toilette de Spectacle'), F['BATTLES']], titleOriginal='Merveilleuse, No. 31: Toilette de Spectacle')
INE('IN419', 'No. 26: English Uniforms', 1815, 'british officers, red coats, uniforms, soldiers, swords',
  "Two British officers in red coats, white breeches and boots stand together, swords at their sides, seen as Parisians saw them in 1815. Vernet's father Carle had made his name with caricatures of the first Incroyables.",
  [R('Uniformes Anglais'), F['CARLE'], W(HV, 'Vernet was born to painter Carle Vernet')], titleOriginal='Incroyable, No. 26: Uniformes Anglais', sj='RW')

# Gallery of Fashion, Journal des dames, Toudouze
E('GF439', 'Lady in Court Dress (The Gallery of Fashion, 1 July 1794, Fig. 15)', 'Maker unknown; published by Nikolaus Heideloff', '1794', 1794, 'Etching and aquatint, hand-colored',
  FT + 'gallery of fashion, heideloff, court dress, georgian, 18th century, hoop skirt, ostrich feathers, london',
  "A woman sits in a vast court dress, its skirt hung with swags of green leaves and roses, tall ostrich plumes in her hair. The Gallery of Fashion was the first British magazine given over wholly to fashion. Nikolaus Heideloff published it in London from 1794 to 1803.",
  [R('The Gallery of Fashion, 1 July 1794, Fig. 15'), R('Nicolaus Heideloff'), R('aquatint'), F['GOF1'], F['GOF2'], F['GOF3']],
  mr=EU, region='England (London)', mm=PR, sj='MG', emo='Wonder', kind='fashion plate, aquatint, magazine', museum='Rijksmuseum', score=225, gf='Full-Bleed Color', dims='28.2 × 22.5 cm (sheet)',
  rights='Public domain (Rijksmuseum, CC0; Wikimedia Commons: {lic}). Free to use.',
  an="A plate from Heideloff's Gallery of Fashion, from the Rijksmuseum's scan on Commons; the title describes the figure, with the plate's own date and number.")
E('JD0', 'Balloon Ascent of Garnerin and Citoyenne Henri (Journal des dames et des modes)', 'Maker unknown', 'ca. 1798', 1798, 'Engraving, hand-colored',
  FT + 'journal des dames et des modes, balloon, ballooning, garnerin, directoire, 1790s, tricolor, flight, aviation',
  "A man in a blue coat and a woman in a white Grecian gown stand in a balloon basket beside a French flag. She drops papers over the side. The papers report Garnerin's first flight with a woman passenger, Citoyenne Henri. The magazine came out every five days with one or two colored plates.",
  [R('Rapport sur le premier voyage aërien du Citoyen Garnerin avec la Citoyenne Henri'), R('Directoire gown'), R('apparently 1798'), F['JDM1']],
  mr=EU, region='France', mm=PR, sj='MG', emo='Wonder', kind='fashion plate, engraving, magazine', museum='', score=225, gf='Full-Bleed Color', rights=RPD,
  an="A plate from the Journal des dames et des modes, from a Commons file that names no holder; the record dates it to Year VI (apparently 1798) and reads the papers' text. Flagged: the file's colors may have been retouched.")
E('CO575', "Women's and Children's Dress (La Mode illustrée, 1864, No. 26)", 'Anaïs Toudouze', '1864', 1864, 'Engraving, hand-colored',
  FT + 'anais toudouze, la mode illustree, second empire, crinoline, children, garden, women illustrators, 1860s',
  "A woman in a wide gray crinoline trimmed in blue sits in a garden. A girl stands at her side and a small boy plays at her feet. Anaïs Toudouze, born Colin, came from a family of painters. She drew fashion plates for magazines to support her family.",
  [R('Toilettes de femmes et d'), R('La Mode illustrée'), R('RP-P-2009-3491'), F['AT2'], F['AT3']],
  mr=EU, region='France', mm=PR, sj='MG', emo='Yearning', kind='fashion plate, engraving, magazine', museum='Rijksmuseum', score=220, gf='Full-Bleed Color', dims='37 × 27.5 cm',
  rights='Public domain (Rijksmuseum; Wikimedia Commons: PD-Art). Free to use.',
  an="A plate from La Mode illustrée (1864), from the Rijksmuseum's scan on Commons; the record names Toudouze and the magazine. Toudouze's dates (1822–1899) are from Wikipedia.")
