# Music: the Cantigas de Santa Maria musicians (El Escorial, ca. 1280), Cordier's pages in the Chantilly Codex, Landini in the Squarcialupi Codex, two Codex Manesse poets.
CSM = 'Cantigas de Santa Maria'; CC = 'Chantilly Codex'; BCo = 'Baude Cordier'; SQC = 'Squarcialupi Codex'; FL = 'Francesco Landini'; CMa = 'Codex Manesse'; NvR = 'Neidhart von Reuental'
F = {
 '420': W(CSM, 'are 420 poems with musical notation, written in the medieval Galician-Portuguese language during the reign of Alfonso X of Castile'),
 'COURT': W(CSM, 'scholars have since established that the musicians and poets of his court were responsible for most of them'),
 'ECODEX': W(CSM, 'The E codex from El Escorial is illuminated with colored miniatures showing pairs of musicians playing a wide variety of instruments'),
 'FOUR': W(CSM, 'two at El Escorial, one at Madrid'),
 '356': W(CSM, '356 of which are in a narrative format relating to Marian miracles'),
 'GAL': W(CSM, 'this was because of Galician-Portuguese being fashionable as a lyrical language'),
}
CT = 'music, musicians, musical instruments, medieval music, cantigas de santa maria, alfonso x, el escorial, illuminated manuscript, miniature, spain, 13th century, '
def CA(k, t, tags, note, evs, **ov):
    E(k, f"{t} (Cantigas de Santa Maria, Codex of the Musicians)", 'Maker unknown (court of Alfonso X)', 'ca. 1280', 1280, 'Ink, tempera and gold on parchment', CT + tags, note,
      [R('Cantigas de Santa Maria')] + evs,
      **{**dict(mr=EU, region='Spain', mm=PA, sj='MG', emo='Joy', kind='illuminated manuscript, miniature', museum='Real Biblioteca del Monasterio de El Escorial', score=235, gf='Full-Bleed Color',
      rights='Public domain (Wikimedia Commons: {lic}). Free to use.',
      an="A miniature from the E codex of the Cantigas de Santa Maria at El Escorial (the Codex of the Musicians), cut from the page in its Commons file; the record names the folio and the instruments, and the medium is the usual one for the codex, not stated in the record."), **ov})
CA('CA114', 'Two Bladder-Pipe Players', 'bladder pipes, bagpipes, wind instruments, pipers',
  "Two men sit facing each other on a bench, each playing a long gilded pipe with a bag partway down. The Cantigas are 420 songs in Galician-Portuguese from the reign of Alfonso X.", [R('Bladder pipes'), R('page 209R'), F['420']])
CA('CA117', 'Two Horn Players', 'horns, wind instruments, hats',
  "Two seated men blow long, curved horns, one in a pointed red-and-green cap. The E codex shows pairs of musicians playing a wide range of instruments.", [R('page Bl-2 243V'), F['ECODEX']])
CA('CA119', 'Two Lute Players', 'lutes, two-string lute, string instruments, crown',
  "A crowned man and a younger one in a blue tunic stand playing long-necked lutes with round bodies. The songs were long credited to Alfonso himself. Scholars now think his court musicians and poets made most of them.", [R('2-string lutes'), F['COURT']])
CA('CA126', 'Two Shawm Players', 'shawms, oboes, wind instruments',
  "Two men on a bench play short double-reed pipes, the ancestors of the oboe, against a pink patterned wall. One of them is barefoot. Most of the 420 songs tell miracles of the Virgin.", [R('Musicians with oboes'), R('page Bl-2 276V'), F['356']])
CA('CA131', 'Two Psaltery Players', 'psalteries, harps, string instruments, beard',
  "A bearded man and a young one sit plucking tall psalteries held upright against their chests. The songs were written in Galician-Portuguese, then the fashionable language for lyric verse in Castile.", [R('Psalteries'), R('page Bl-2 062V'), F['GAL']])
CA('CA134', 'Two Psaltery Players on a Blue Ground', 'psalteries, string instruments, blue',
  "Two young men sit side by side, each with a square psaltery on his lap. The songs survive in four manuscripts, two of them at El Escorial.", [R('Psalteries'), R('page Bl-2 096V'), F['FOUR']])
CA('CA137', 'Two Anafil Players', 'anafil, trumpets, heraldic banners, castile',
  "Two seated men raise long straight trumpets, heraldic banners hanging from them, under a red heading. The E codex pairs its musicians this way throughout.", [F['ECODEX'], R('Anafil players'), R('Bl-2 286R')])

E('BC1', 'Belle, bonne, sage and Tout par compas (Chantilly Codex)', 'Baude Cordier', 'early 15th century', 1400, 'Ink on parchment', 'music, sheet music, score, notation, medieval music, ars subtilior, baude cordier, chantilly codex, heart, circle, canon, rondeau, red notes, manuscript, france',
  "Two facing pages: on the left a song laid out in the shape of a heart, on the right one written in circles. Both are rondeaux by Baude Cordier. The heart is a pun on the Cor in his name. His red notes mark changes of rhythm.",
  [R('Codex Chantilly'), R('Baude Cordier'), W(BCo, 'a heart-shaped staff in Belle, Bonne, Sage, a rondeau about love, and numerous circles in the Tout par compas suy composés rondeau'), W(CC, 'The graphic layout of the notation is a play on words on the "Cor" ("heart") in "Cordier"'), W(BCo, 'with red notes indicating rhythmic alterations')],
  mr=EU, region='France', mm=DW, sj='MG', emo='Wonder', kind='music manuscript', museum='Musée Condé, Chantilly', score=240, gf='Line & Cut',
  rights='Public domain (Wikimedia Commons: {lic}). Free to use.',
  an="A photograph of the open Chantilly Codex (Musée Condé MS 564) from IMSLP via Commons. The heart-shaped page alone is already on the site; this shows the opening with Tout par compas beside it.")
E('SQ36', 'Francesco Landini Playing the Organetto (Squarcialupi Codex, page 246)', 'Maker unknown (Florence)', 'before 1415', 1410, 'Tempera and gold on parchment', 'music, medieval music, trecento, francesco landini, landini, organ, organetto, portative organ, squarcialupi codex, historiated initial, illuminated manuscript, florence, italy',
  "A man in a laurel crown sits inside a gilded initial, playing a small portable organ. He is taken to be the composer and organist Francesco Landini, blind from childhood. The codex holds the largest surviving collection of his music.",
  [R('Page 246'), R('believed to portray'), W(FL, 'He was employed as organist at the Florentine monastery of Santa Trinità in 1361'), W(FL, 'Blind from childhood'), W(SQC, 'contains the largest surviving collection of the compositions of Francesco Landini')],
  mr=EU, region='Italy', mm=PA, sj='MG', emo='Serenity', kind='illuminated manuscript, initial', museum='Biblioteca Medicea Laurenziana, Florence', score=235, gf='Full-Bleed Color',
  rights='Public domain (Wikimedia Commons: {lic}). Free to use.',
  an="From a Commons photograph of the page; the holder follows the Wikipedia article (Florence, Laurenziana, Med. Pal. 87). The portraits in the codex are attributed to Lorenzo Monaco and his circle, so the maker is left unnamed.")
def MAE(k, fol, who, t, tags, note, evs, **ov):
    E(k, f'{t} (Codex Manesse, fol. {fol})', 'Master of the Codex Manesse (main painter)', 'ca. 1305–1315', 1310, 'Ink and tempera on parchment', 'music, minnesang, minnesinger, codex manesse, heidelberg, medieval, illuminated manuscript, german, ' + tags, note,
      [R('Cod. Pal. germ. 848'), R(f'fol. {fol}'), W(CMa, 'It is currently housed in the Heidelberg University Library')] + evs,
      **{**dict(mr=EU, region='Switzerland (Zurich)', mm=PA, sj='MG', emo='Joy', kind='illuminated manuscript, miniature', museum='Heidelberg University Library', score=230, gf='Full-Bleed Color',
      rights='Public domain (Heidelberg University Library scan; Wikimedia Commons: {lic}). Free to use.',
      an="From the Heidelberg University Library scan on Commons; the record names the folio and the poet."), **ov})
MAE('MA108', '273r', 'Neidhart', 'Neidhart among the Villagers', 'neidhart, neidhart von reuental, peasants, dance, crowd',
  "The poet Neidhart, in a long red robe, stands in a ring of young men in bright tunics, some raising their arms, one with a sword. His songs brought peasants into courtly love poetry. Many of them call listeners to dance.",
  [R('Neidhart'), W(NvR, 'he introduced peasant characters'), W(NvR, 'many of Neidhart\'s lyrics describe dances or call on listeners to dance')])
MAE('MA110', '308v', 'Steinmar', 'Steinmar at a Feast', 'steinmar, feast, banquet, roast bird, helmet, heraldry',
  "Five diners sit on a bench under a leafy tree while a servant carries in a roast bird on a dish. The poet's helmet and crest hang above. The codex gives each poet a portrait before his songs.",
  [R('Steinmar'), W(CMa, 'For each poet, a portrait is shown, followed by the text of their works')])
