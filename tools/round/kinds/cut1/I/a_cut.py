# Cut paper: Andersen's paper cuts, Runge, Hauswirth, Edouart's silhouettes, Honeywell, Mughal album pages, hidden-silhouette prints.
HCA = 'Hans Christian Andersen'; AE = 'Auguste Edouart'; SIL = 'Silhouette'; POR = 'Philipp Otto Runge'; MAH = 'Martha Ann Honeywell'; PC = 'Papercutting'; SCH = 'Scherenschnitte'; JJH = 'de_Johann Jakob Hauswirth'
F = {
 'ODENSE': W(HCA, 'The Hans Christian Andersen Museum in Odense has a large digital collection of Hans Christian Andersen papercuts'),
 '125': W(HCA, 'have been translated into more than 125 languages'),
 'BORN': W(HCA, 'Andersen was born in Odense, Denmark, on 2 April 1805.'),
 'E1825': W(AE, 'In 1825, he began work as a silhouette portraitist, taking full-length likenesses in profile by cutting out black paper with scissors'),
 'EUSA': W(AE, 'Edouart travelled in the United States in about 1839–49'),
 'EEDIN': W(AE, 'Edouart spent fifteen years touring England and in 1829 arrived in Edinburgh'),
 'ETREAT': W(AE, 'A Treatise on Silhouette Likenesses by Monsieur Edouart'),
 'SNAME': W(SIL, 'The word silhouette is derived from the name of Étienne de Silhouette, a French finance minister'),
 'SCHEAP': W(SIL, 'his name became synonymous with anything done or made cheaply and so with these outline portraits'),
 'SMIN': W(SIL, 'skilled specialist artists could cut a high-quality bust portrait, by far the most common style, in a matter of minutes, working purely by eye'),
 'SPHOTO': W(SIL, 'Prior to the advent of photography, silhouette profiles cut from black card were the cheapest way of recording a person\'s appearance'),
 'RMOTHER': W(POR, 'at an early age learned the art of scissor-cut silhouettes from his mother, practised by him throughout his life'),
 'RROM': W(POR, 'are often regarded as the leading painters of the German Romantic movement'),
 'HMOUTH': W(MAH, 'produced silhouettes and embroidery using only her mouth and her toes, often in public performances'),
 'HSCIS': W(MAH, 'balanced scissors with her mouth and arm stump to make paper cutouts'),
 'PCWEST': W(PC, 'By the eighth or ninth century papercutting appeared in West Asia'),
 'SCH16': W(SCH, 'The art tradition was founded in Switzerland and Germany in the 16th century'),
 'H1': W(JJH, 'Johann Jakob Hauswirth (* Juli 1809 in Saanen'),
 'H2': W(JJH, 'Holzfäller'),
 'H3': W(JJH, 'Die Alpauffahrt ist ein immer wiederkehrendes Motiv, welches er meistens als symmetrischen Faltschnitt darstellt'),
 'H4': W(JJH, 'Seine Werke verkaufte, verschenkte und tauschte er im Pays d’Enhaut an Dorfbewohner und Arbeitgeber'),
 'H5': W(JJH, 'Die Entdeckung von Hauswirths Werk verdankt man Théodore Delachaux'),
}
CT = 'cut paper, paper cut, papercutting, scissor cut, scherenschnitt, papercut, '
def HA(k, t, tags, note, evs, **ov):
    E(k, t, 'Hans Christian Andersen', 'before 1875', 1865, 'Cut paper', CT + 'hans christian andersen, andersen, fairy tales, danish, folded paper, ' + tags, note,
      [R('Andersen')] + evs,
      **{**dict(mr=EU, region='Denmark', mm=DW, sj='MG', emo='Whimsy', kind='paper cut', museum='', score=235, gf='Line & Cut',
      rights='Public domain: Andersen died in 1875 (Wikimedia Commons: {lic}). Free to use.',
      an="An Andersen paper cut from a Commons file that names no holder and gives no date beyond his life; the title is the file's German title in English. Most of his cuts are in the Hans Christian Andersen Museum in Odense."), **ov})
HA('CA833', 'The Botanist (Der Botaniker)', 'botanist, sun face, flowers, figure, yellow',
  "A white paper figure with a sunflower for a head holds out two sprays of leaves, cut as one folded, symmetrical piece and laid on yellow. A signature is cut in along the base.",
  [R('Der Botaniker'), F['ODENSE']], titleOriginal='Der Botaniker')
HA('CA834', 'Oriental Palace (Orientalischer Palast)', 'palace, minarets, towers, blue',
  "A white palace with domes and pointed towers is cut from one folded sheet and set on deep blue. A tiny figure stands in its central doorway. Andersen was born in Odense in 1805.",
  [R('Orientalischer Palast'), F['BORN']], titleOriginal='Orientalischer Palast')
HA('CA835', 'Dancers (Tänzerinnen)', 'dancers, face, theater, curtain',
  "A great face looks down over a stage curtain, under which a pair of squat figures dance. A line of handwriting runs along the foot.",
  [R('Tänzerinnen')], titleOriginal='Tänzerinnen')
HA('CA836', 'Pierrot', 'pierrot, clown, dancing, red',
  "A single white Pierrot kicks up one leg in mid-dance against red. Andersen's tales have been translated into more than 125 languages.",
  [R('Pierrot'), F['125']])
HA('CA838', 'Fantasy Cut for Dorothea Melchior (Phantasieschnitt für Dorothea Melchior)', 'pattern, figures, faces, melchior, blue',
  "Rows of tiny figures, faces and ornaments repeat across a sheet cut many times over, laid on blue. The file names it as a fantasy cut made for Dorothea Melchior.",
  [R('Phantasieschnitt für Dorothea Melchior')], titleOriginal='Phantasieschnitt für Dorothea Melchior')
HA('CA829', 'Tightrope Dancers (Seiltänzerinnen)', 'tightrope, dancers, acrobats, brown',
  "Two dancers balance on a rope strung between two trees, with small figures dancing below. It is a white folded cut on brown, in the Hans Christian Andersen House in Odense.",
  [R('Seiltänzerinnen'), R('H. C. Andersen Haus')], titleOriginal='Seiltänzerinnen', museum='H. C. Andersen House, Odense')
E('CA839', 'Two Pierrots Balancing on Swans and Two Dancers', 'Hans Christian Andersen', '19th century', 1865, 'Cut paper', CT + 'hans christian andersen, andersen, pierrot, swans, dancers, danish',
  "Two Pierrots stand on the backs of two swans, and above them two dancers face each other, all cut in pale blue paper. A handwritten note runs along the bottom.",
  [R('Two Pierrots Balancing on Swans and Two Dancers'), R('Cut paper')],
  mr=EU, region='Denmark', mm=DW, sj='MG', emo='Whimsy', kind='paper cut', museum='The Metropolitan Museum of Art', score=230, gf='Line & Cut',
  rights='Public domain (The Met, CC0; Wikimedia Commons: {lic}). Free to use.', an="From the Met's record and its open-access image on Commons.")
E('CR843', 'New Year Greeting (Neujahrsglückwunsch)', 'Philipp Otto Runge', '1800', 1800, 'Cut black and white glossy paper, partly backed with color and gold, on card', CT + 'philipp otto runge, runge, new year, german romanticism, eagle, garden, silhouette',
  "An oval wreath of cut black paper frames a garden scene with a small temple, a rocky crag and trees, an eagle perched on top. Runge signed and dated it for 1 January 1800. He had learned to cut silhouettes from his mother as a boy.",
  [R('Neujahrsglückwunsch. 1800'), R('P. Runge f. 1800. Janr. I.'), F['RMOTHER']],
  mr=EU, region='Germany', mm=DW, sj='MG', emo='Wonder', kind='paper cut', museum='', score=235, gf='Line & Cut', dims='23 × 36 cm (cut)', titleOriginal='Neujahrsglückwunsch',
  rights='Public domain (Wikimedia Commons: {lic}). Free to use.', an="From a Commons file of an auction photograph (Ketterer Kunst); the record gives the medium, size and the signature. The holder today is not named.")
def JH(k, t, d, dims, note, evs, **ov):
    E(k, t, 'Johann Jakob Hauswirth', d, 1865, 'Colored cut paper and collage', CT + 'johann jakob hauswirth, hauswirth, swiss folk art, alps, alpaufzug, cows, pays d\'enhaut, saanen, scherenschnitte', note, evs,
      **{**dict(mr=EU, region='Switzerland', mm=DW, sj='MG', emo='Joy', kind='paper cut, folk art', museum='', score=235, gf='Line & Cut', dims=dims,
      rights='Public domain: Hauswirth died in 1871 (Wikimedia Commons: {lic}). Free to use.',
      an="From the Swiss art archive SIKART's record as carried on Commons; title and medium are translated from German. Facts about Hauswirth are from German Wikipedia."), **ov})
JH('CH845', 'Bouquet with Birds and Hearts (Blumenbouquet mit Vögeln und Herzen)', 'before 1872', '18 × 23 cm',
  "A black vase holds roses and fan-shaped flowers in blue, green and coral. Birds and hearts are set around it, all in cut and pasted colored paper. Hauswirth, born in Saanen in 1809, was a day laborer, woodcutter and charcoal burner. He taught himself to cut paper.",
  [R('Blumenbouquet mit Vögeln und Herzen'), R('Bunter Scherenschnitt und Collage'), F['H1'], F['H2']], titleOriginal='Blumenbouquet mit Vögeln und Herzen')
JH('CH846', 'Farm Life with the Climb to the Alp (Bauernleben mit Alpaufzug)', 'before 1872', '26 × 37 cm',
  "Rows of trees, cows, farmhouses and people fill the sheet, a herd climbing toward the high pasture across the middle. The climb to the alp is Hauswirth's recurring subject. He sold, gave away or swapped his cuts with villagers and employers.",
  [R('Bauernleben mit Alpaufzug'), F['H3'], F['H4']], titleOriginal='Bauernleben mit Alpaufzug')
JH('CH847', 'The Climb to the Alp (Alpaufzug)', '1867', '',
  "A long line of cows winds back and forth up the sheet toward a farmhouse among the firs, cut in black. Lower down the trees are oaks; higher up they turn to firs. His work became known through Théodore Delachaux, who collected it in the early 20th century.",
  [R('Alpaufzug'), R('deciduous trees, like oaks, on the bottom, and coniferous trees, like firs, on the top'), F['H5'], F['SCH16']], titleOriginal='Alpaufzug', mm=DW)

ET = CT + 'auguste edouart, edouart, silhouette, silhouettes, profile, black paper, portrait, '
EM = dict(mr=EU, mm=DW, sj='MG', emo='Yearning', kind='silhouette, cut paper', score=230, gf='Line & Cut')
E('M171', 'The Magic Lantern', 'Auguste Edouart', 'ca. 1835', 1835, 'Cut paper and wash', ET + 'magic lantern, children, show, interior, family',
  "A crowd of adults and children in black silhouette watch a magic lantern show thrown on a pale circle in a darkened room. Edouart began cutting full-length profiles with scissors in 1825. The word silhouette came from a French finance minister whose name stood for doing things cheaply.",
  [R('The Magic Lantern'), R('Cut paper and wash'), F['E1825'], F['SNAME'], F['SCHEAP']], region='England', **EM)
E('M194', 'Sir Walter Scott', 'Auguste Edouart', '1830', 1830, 'Cut paper silhouette, brush and brown wash background', ET + 'walter scott, writer, study, desk, scotland, edinburgh',
  "The novelist Walter Scott sits writing at a table in a study, cut in black against a brown-washed room. Edouart had arrived in Edinburgh in 1829.",
  [R('Sir Walter Scott'), R('1830'), F['EEDIN']], region='Scotland', **EM)
E('M193', 'Roslyn Chapel', 'Auguste Edouart', '1832', 1832, 'Cut paper silhouette, graphite, and brush and brown wash', ET + 'rosslyn chapel, roslin, gothic, interior, visitors, scotland',
  "Small black figures of visitors stand among the carved pillars of Rosslyn Chapel, drawn and washed in brown around them. Edouart worked in Scotland in these years.",
  [R('Roslyn Chapel'), R('1832'), F['EEDIN']], region='Scotland', **EM)
E('M182', 'Kate and Harry Lucas, Playing with a Dog and a Bird', 'Auguste Edouart', '1826–49', 1840, 'Cut paper silhouette', ET + 'children, dog, bird, play, siblings',
  "A girl holds out a bird to a small dog that jumps up at her, while a boy stands by with his hands raised. A good cutter could make a likeness in minutes, by eye alone.",
  [R('Kate and Harry Lucas, playing with a dog and a bird'), F['SMIN']], region='England', **{**EM, 'emo': 'Joy'})
E('M160', 'Elizabeth Francis, Standing with a Harp', 'Auguste Edouart', '1843', 1843, 'Cut paper silhouette', ET + 'harp, musician, woman, music',
  "A young woman in a full skirt stands at a tall harp, one hand on the strings. Edouart worked in the United States from about 1839 to 1849.",
  [R('Elizabeth Francis, standing to the left with a harp'), F['EUSA']], region='United States', **EM)
E('CE878', 'Frank Johnson, Leader of the Brass Band of the 128th Regiment, with His Wife Helen', 'Auguste Edouart', '1842–44', 1843, 'Cut paper silhouettes mounted on board', ET + 'frank johnson, bandleader, bugle, horn, musician, couple, saratoga, african american',
  "A bandleader plays a keyed bugle while his wife Helen stands facing him in a long dress. The Met's title names him as Frank Johnson, leader of the brass band of the 128th Regiment, in Saratoga. Before photography, a cut profile was the cheapest way to keep a likeness.",
  [R('Frank Johnson, Leader of the Brass Band of the 128th Regiment in Saratoga, with his wife, Helen'), F['SPHOTO']],
  region='United States', museum='The Metropolitan Museum of Art', rights='Public domain (The Met, CC0; Wikimedia Commons: {lic}). Free to use.', dims='28.8 × 23.6 cm', an="From the Met's record and its open-access image on Commons. The inscription on the sheet reads Philadelphia; the title is the Met's.", **EM)
E('M33', 'Two Men, One Cutting a Silhouette', 'Maker unknown (American)', '1830–1900', 1850, 'Cut paper and ink wash', ET + 'silhouette cutter, scissors, top hat, studio',
  "A man in a top hat holds scissors and paper as he cuts the profile of the man standing before him. A row of finished silhouettes hangs on the wall behind.",
  [R('Two Men, One Cutting a Silhouette'), R('Cut paper and ink wash')], region='United States', **EM)
E('M139', "Cut-Paper Card with The Lord's Prayer", 'Martha Anne Honeywell', 'ca. 1830', 1830, 'Cut paper and pen', CT + "martha ann honeywell, lord's prayer, lettering, lace paper, american folk art, disability",
  "A diamond of pink lace-cut paper with four green leaves frames a tiny round of writing at its center. Honeywell was born without hands. She made her cutouts with scissors held in her mouth and against her arm, often before an audience.",
  [R("Cut-paper Card with The Lord's Prayer"), F['HMOUTH'], F['HSCIS'], W(MAH, 'Honeywell was born without hand')],
  mr=AM, region='United States', mm=DW, sj='GD', emo='Wonder', kind='paper cut', score=235, gf='Full-Bleed Color')
E('M138', 'Album Page with Cut-Paper Decoration', 'Maker unknown (India)', 'ca. 1625–50', 1640, 'Cut paper on paper, opaque watercolor, and gold', CT + 'album page, mughal, india, flowers, decoupage, découpé, blue, gold',
  "Rows of flowering plants and small animals cut from pale paper stand on a deep blue ground, with a gold border along one edge. Papercutting had reached West Asia by the eighth or ninth century.",
  [R('Album Page with Cut-Paper Decoration'), R('India'), F['PCWEST']],
  mr=SA, region='India', mm=DW, sj='MG', emo='Serenity', kind='album page, cut paper', score=230, gf='Full-Bleed Color')
E('M416', 'Album Page with Découpé Calligraphy', 'Maker unknown (India)', '1630–40', 1635, 'Gouache on black paper with colored and white decoupage', CT + 'calligraphy, album page, mughal, india, decoupage, découpé, script, black',
  "Lines of flowing script and small flowers, cut out of pale paper, are laid on a black panel inside a pink and gold border.",
  [R('Album Page with Découpé Calligraphy'), R('decoupage')],
  mr=SA, region='India', mm=DW, sj='GD', emo='Serenity', kind='album page, calligraphy, cut paper', score=230, gf='Full-Bleed Color')
HS = 'hidden silhouette, hidden image, puzzle picture, optical illusion, find the figure, '
E('M41', "Napoleon's Tomb with a Hidden Silhouette", 'François-Charles Oberthür', '1838–93', 1850, 'Hand-colored lithograph', HS + 'napoleon, tomb, willow, saint helena, lithograph',
  "Willows droop over a tomb by a stream. The gap between two trunks forms the standing figure of Napoleon, once the eye finds it.",
  [R("Napoleon's tomb with a hidden silhouette"), R('Hand-colored lithograph')],
  mr=EU, region='France', mm=PR, sj='SD', emo='Wonder', kind='puzzle print', score=230, gf='Line & Cut')
E('M51', 'Mount Vernon with Hidden Silhouette of George Washington', 'Henry Inman', '1832', 1832, 'Lithograph', HS + 'george washington, mount vernon, trees, lithograph, america',
  "Two old trees frame a view of Mount Vernon, and the space between their trunks hides a profile of George Washington. The print was made in 1832, the centenary of his birth.",
  [R('Mount Vernon with hidden silhouette of George Washington'), R('1832'), W('George Washington', 'February 22, 1732')],
  mr=AM, region='United States', mm=PR, sj='MG', emo='Wonder', kind='puzzle print', score=225, gf='Line & Cut')
