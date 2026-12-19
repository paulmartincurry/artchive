# Magic lantern slides: Achille Lemot's La Fontaine slides for the Maison de la Bonne Presse (ca. 1900, City of Antwerp), four square story slides (Museum Rotterdam), and an 1867 engraving of Robertson's Fantasmagorie.
ML = 'Magic lantern'; PH_ = 'Phantasmagoria'; LF = 'Jean de La Fontaine'
F = {
 'GLASS': W(ML, 'that uses pictures—paintings, prints, or photographs—on transparent plates, usually made of glass'),
 'UPSIDE': W(ML, 'slides are inserted upside down in the magic lantern'),
 'EDU': W(ML, 'It was increasingly used for education during the 19th century.'),
 'PRINTED': W(ML, 'After 1820 the manufacturing of hand colored printed slides started'),
 'LATER': W(ML, 'The magic lantern was in wide use from the 18th century until the mid-20th century'),
 'FABLES': W(LF, 'He is known above all for his Fables'),
 '1668': W(LF, 'in 1668 the first six books of the Fables'),
}
LT = 'magic lantern, lantern slide, glass slide, projection, toverlantaarn, laterna magica, '
def LF_(k, n, t, tags, note, evs, **ov):
    E(k, f"{t} (La Fontaine's Fables, lantern slide {n})", 'Achille Lemot; Maison de la Bonne Presse', 'ca. 1900', 1900, 'Hand-colored glass lantern slide', LT + 'la fontaine, fables, fable, achille lemot, bonne presse, animals, ' + tags, note,
      [R('Fabels van La Fontaine'), R(f'nr. {n}'), R('Achille Lemot (1846-1909)'), R('8,5 x 10 cm')] + evs,
      **{**dict(mr=EU, region='France', mm=DI, sj='MG', emo='Whimsy', kind='magic lantern slide, fable', museum='', score=225, gf='Full-Bleed Color', dims='8.5 × 10 cm',
      rights='Public domain (Wikimedia Commons: {lic}). Free to use.',
      an="A slide from a set of 47 La Fontaine slides, from the City of Antwerp's image bank (dams.antwerpen.be) on Commons; the record names the maker, the artist and each fable, and the title gives the fable in English with La Fontaine's French."), **ov})
LF_('LR1', 40, 'The Little Fish and the Fisherman (Le petit poisson et le pêcheur)', 'fish, fisherman, river, fishing',
  "A fisherman on the bank holds up a tiny fish on his line, the fable's title on a banner beside him. The fish begs to be let go until it grows. The fisherman cooks it anyway.",
  [R('Le petit poisson et le pêcheur'), R('De visser koos ervoor om toch de kleine vis te bakken')], titleOriginal='Le petit poisson et le pêcheur')
LF_('LR2', 41, "The Ass in the Lion's Skin (L'âne vêtu de la peau du lion)", 'donkey, lion skin, disguise, farmer',
  "A donkey wrapped in a lion's skin is chased off by a man with a stick, a village behind them. The artist, Achille Lemot, drew for the Maison de la Bonne Presse from 1884 until his death in 1909.",
  [R('L’âne vêtu de la peau du lion'), R('als illustrator van 1884 tot aan zijn dood')], titleOriginal="L'âne vêtu de la peau du lion")
LF_('LR3', 39, 'The Town Rat and the Country Rat (Le rat de ville et le rat des champs)', 'rats, mice, feast, town and country',
  "Two rats flee across a dining room floor while a servant comes in, the table still laid behind them. The country rat decides a plain life without fear beats a rich one. Around 1929 the slides were lent to Antwerp schools for teaching.",
  [R('Le rat de ville et le rat des champs'), R('een eenvoudig bestaan zonder angst'), R('uitleenbare collectie van het Stedelijk Schoolmuseum Antwerpen')], titleOriginal='Le rat de ville et le rat des champs')
LF_('LR16', 23, 'The Peacock Complaining to Juno (Le paon se plaignant à Junon)', 'peacock, juno, nightingale, boy, vanity',
  "A peacock spreads its tail across the slide while a boy looks on from a doorway. The peacock complains that its voice is ugly. Juno threatens to take its feathers if it complains once more.",
  [R('Le paon se plaignant à Junon'), R('De godin dreigt ermee zijn veren af te nemen')], titleOriginal='Le paon se plaignant à Junon')
LF_('LR17', 44, 'The Stag Seeing Himself in the Water (Le cerf se voyant dans l’eau)', 'stag, deer, antlers, reflection, hounds, hunting',
  "A stag stands at the water's edge admiring his antlers, with a hunter's hounds already in the woods. Chased, he finds the antlers catch in the brush. La Fontaine's first six books of fables came out in 1668.",
  [R('Le cerf se voyant dans l’eau'), R('waarbij zijn gewei hem in de weg zit'), F['1668']], titleOriginal='Le cerf se voyant dans l’eau')
LF_('LR22', 45, 'The Lion and the Hunter (Le lion et le chasseur)', 'lion, hunter, boasting, cowardice',
  "A lion springs from the rocks at the center while small scenes of a hunter and his companions run around the edge. Each slide was two sheets of glass bound with black paper tape.",
  [R('Le lion et le chasseur'), R('De lantaarnplaat bestaat uit een dubbele glasplaat samengehouden door zwarte papieren kleefband')], titleOriginal='Le lion et le chasseur')

def SQ(k, t, tags, note, evs, **ov):
    E(k, t, 'Maker unknown', '1900–1915', 1905, 'Glass lantern slide with colored picture', LT + 'story, fairy tale, nursery, ' + tags, note,
      [R('Vierkante gekleurde toverlantaarnplaat'), R('1900 - 1915')] + evs,
      **{**dict(mr=EU, region='Netherlands', mm=DI, sj='MG', emo='Whimsy', kind='magic lantern slide', museum='Museum Rotterdam', score=225, gf='Full-Bleed Color', dims='8.2 × 8.2 cm',
      rights='Photograph CC BY-SA 3.0, Museum Rotterdam (Wikimedia Commons: {lic}). Free to use, with the same license on changed versions.',
      an="A square lantern slide from Museum Rotterdam's photograph on Commons; the record's description is translated from Dutch and the title describes the picture."), **ov})
SQ('LR26', 'Woman Turning from Her Mirror (lantern slide)', 'mirror, queen, snow white, interior',
  "A woman in a jeweled gown turns away from a tall mirror, where her reflection still looks out. The museum's record ties the scene to the mirror on the wall in Snow White. Slides like this were made in two layers of glass.",
  [R("vrouw die zich afkeert van eigen spiegelbeeld"), R("spiegeltje aan de wand"), R('De plaat bestaat uit twee lagen')], dims='8.3 × 8.3 cm')
SQ('LR27', 'Giant Jester in an Apple Tree (lantern slide)', 'giant, jester, apple tree, apples, running man',
  "A giant in a jester's suit climbs out of an apple tree while a tiny man runs for his life below. Slides went into the lantern upside down, since its lens turns the picture over.",
  [R('reus in narrenpak en vluchtende man bij appelboom'), F['UPSIDE']])
SQ('LR28', 'Cats Chasing Mice (lantern slide)', 'cats, kittens, mice, nursery rhyme, english text',
  "A cat and her kittens pounce on a party of mice, with English verse printed above and below. It continues a slide before it in the same story. Hand-colored printed slides were made from about 1820.",
  [R('muizen die door katten achternagezeten worden'), R('Engelse tekst'), R('Vervolg van 61379'), F['PRINTED']], emo='Dark Humor')
SQ('LR30', 'Bear Attacking a Man in a Fez (lantern slide)', 'bear, fez, garden, peacock, roses',
  "A brown bear rears up at a man in a fez in a garden of roses, a peacock beside them. Magic lanterns stayed in use until the mid-20th century.",
  [R('man met fez wordt aangevallen door een beer'), F['LATER']], emo='Dark Humor')

E('LP53', "Robertson's Fantasmagorie", 'Alphonse de Neuville or A. Jahandier', '1867', 1867, 'Wood engraving (book illustration)', LT + 'phantasmagoria, fantasmagorie, robertson, ghost show, skeleton, horror, magic lantern show, paris, 1790s',
  "A skeleton with a scythe hovers over a crowd who shrink back in a vaulted hall. The picture imagines a Paris show of the 1790s. Robertson projected ghosts from lanterns on wheels so they seemed to grow and move. He held his shows in an abandoned Capuchin convent.",
  [R("Interpretation of Robertson's Fantasmagorie"), R('L\'Optique" 1867'), W(PH_, 'Robertson\'s first "Fantasmagorie" was presented in 1797'), W(PH_, 'After discovering that he could put the magic lantern on wheels'), W(PH_, 'abandoned cloisters kitchen of a Capuchin convent')],
  mr=EU, region='France', mm=PR, sj='SD', emo='Dread', kind='book illustration, phantasmagoria', museum='', score=230, gf='Line & Cut',
  rights='Public domain (Wikimedia Commons: {lic}). Free to use.',
  an="An illustration from F. Marion's L'Optique (1867), from its Commons file, which credits Alphonse de Neuville or A. Jahandier.")
