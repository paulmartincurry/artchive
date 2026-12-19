# How things are made: Agricola's De re metallica (1556), Ramelli's machines (1588), Encyclopédie plates on papermaking, printing and button-making.
DRM = 'De re metallica'; GA = 'Georgius Agricola'; AR = 'Agostino Ramelli'; BW = 'Bookwheel'; ENC = 'Encyclopédie'; GO = 'Louis-Jacques Goussier'
F = {
 'LATE': W(DRM, 'published a year posthumously in 1556 due to a delay in preparing woodcuts for the text'),
 '180': W(DRM, 'The book remained the authoritative text on mining for 180 years after its publication.'),
 'WEFF': W(DRM, 'The drawings from which the woodcuts were made were done by an artist in Joachimsthal named Blasius Weffring, or Basilius Wefring.'),
 'FROB': W(DRM, 'The woodcuts were then prepared in the Froben publishing house by Hans Rudolf Manuel Deutsch and Zacharias Specklin.'),
 'HOOVER': W(DRM, 'The translators were married couple Herbert Hoover, a mining engineer (and later President of the United States), and Lou Henry Hoover'),
 '1912': W(DRM, 'In 1912, the first English translation of De Re Metallica was privately published in London by subscription.'),
 'HORSES': W(DRM, 'Some of these are man-powered and some powered by up to four horses or by waterwheels.'),
 'PUMPS': W(DRM, 'Because these pumps can only lift water about 24 feet, batteries of pumps are required for the deepest mines.'),
 'VENT': W(DRM, 'Designs of wind scoop for ventilating shafts or forced air using fans or bellows are also described.'),
 'SORT': W(DRM, 'He describes the processes involved in ore sorting, roasting and crushing.'),
 'FURN': W(DRM, 'These are very similar for smelting different metals, constructed of brick or soft stone with a brick front and mechanically driven bellows at the rear.'),
 'GLASS': W(DRM, 'He is not clear about making glass from the raw ingredients but clearer about remelting glass to make objects.'),
 'XII': W(DRM, 'Manufacturing salt, soda, alum, vitriol, sulphur, bitumen, and glass'),
 'ASSAY': W(DRM, 'Finally detailed arithmetical examples show the calculations needed to give the yield from the assay.'),
 'FATHER': W(GA, 'he is generally referred to as the father of mineralogy'),
 'MAYOR': W(GA, 'Agricola served as Burgomaster (lord mayor) of Chemnitz in 1546, 1547, 1551, and 1553.'),
 'SHAFTS': W(GA, 'busy, booming centre of mining and smelting works with hundreds of shafts for Agricola to investigate'),
 'DIED': W(GA, 'He died in the 62nd year of life on November 21, 1555'),
 'PHYS': W(GA, 'Upon his search for employment as town physician and pharmacist in the Ore Mountains'),
}
AGT = 'how things are made, mining, metallurgy, machines, technology, renaissance, woodcut, book illustration, de re metallica, georgius agricola, agricola, 1556, '
def AG(k, t, tags, note, evs, **ov):
    E(k, t + ' (De re metallica)', 'Blasius Weffring (drawing); woodcut for Georgius Agricola', '1556', 1556, 'Woodcut', AGT + tags, note, [R('De re metallica'), R('1556')] + evs,
      **{**dict(mr=EU, region='Germany (Basel printing)', mm=PR, sj='MG', emo='Wonder', kind='book illustration, woodcut', museum='',
      score=200, gf='Line & Cut', rights='Public domain: printed in Basel in 1556 (Wikimedia Commons: {lic}). Free to use.',
      an="A woodcut from Agricola's De re metallica (Basel: Froben, 1556), cut from a scan of the book on Commons; the file's record names no maker, so the drawing is credited as the Wikipedia article on the book credits the woodcuts. The title describes what the cut shows."), **ov})
AG('AG204', 'Windlass over a Shaft', 'windlass, mine shaft, rope, hoist, miners',
  "Two miners turn the cranks of a wooden windlass over a mine shaft, winding a thick rope onto its drum. The drawings for the book were made in Joachimsthal by Blasius Weffring. Agricola had studied its hundreds of shafts.", [F['WEFF'], F['SHAFTS']])
AG('AG205', 'Windlass with a Flywheel', 'windlass, flywheel, bucket, hoist, miners',
  "Three men work a windlass fitted with a great spoked flywheel, a bucket hanging from its rope. Agricola shows hoists worked by men, by horses and by water. His book stayed the standard text on mining for 180 years.", [F['HORSES'], F['180']])
AG('AG213', 'Chains and a Wheel for Drawing Water', 'chain, pump, treadwheel, drainage, mine water',
  "Lengths of iron chain and their parts are laid out on the ground, while a man inside a wheel above drives the machine. Water in the mines was the constant enemy. Batteries of pumps were needed for the deepest shafts.", [F['PUMPS']])
AG('AG222', 'Water Wheel under the Hill', 'water wheel, pump, underground, drainage',
  "A great water wheel turns in a cavern cut under a hill, driving a pump pipe beside it. Agricola describes pumps worked by men, animals or water wheels. Since one could lift water only about 24 feet, the deepest mines needed them in batteries.", [F['PUMPS']])
AG('AG235', 'Great Wheels Underground', 'water wheel, drum, hoist, underground, cavern',
  "Two vast wheels stand side by side in a cavern, one with paddles, the other a broad drum for winding rope. Some machines in the book were powered by up to four horses or by water wheels. The book came out in 1556, a year after Agricola's death.", [F['HORSES'], F['LATE']])
AG('AG236', 'Making Bellows', 'bellows, leather, ventilation, tools, craftsmen',
  "Two men work among the parts of bellows: boards, pleated leather sides and nozzles, laid out on the ground. Bellows forced air into mines and fed the furnaces. The woodcuts were cut in the Froben house in Basel.", [F['VENT'], F['FROB']])
AG('AG258', 'Sorting Ore at a Table', 'ore sorting, women, workers, table, workshop, labor',
  "Women and men stand at a long table in a timber shed, picking through lumps of ore, with tubs at their feet. Sorting came before roasting and crushing. Agricola was a town physician before he wrote on mines.", [F['SORT'], F['PHYS']], emo='Quiet')
AG('AG263', 'Roasting Ore in Walled Beds', 'roasting ore, smoke, fire, brick beds, worker',
  "A worker in a hooded cloak tends ore heaped in low walled beds, smoke rising from each. Roasting was one stage of preparing ore, between sorting and crushing. Agricola served four terms as mayor of Chemnitz.", [F['SORT'], F['MAYOR']])
AG('AG265', 'A Domed Oven', 'oven, kiln, brick, smoke, fire, workers',
  "A domed brick oven smokes at the foot of a hill while workers feed and tend it. Agricola is often called the father of mineralogy. He died in November 1555, before the book was printed.", [F['FATHER'], F['DIED']])
AG('AG331', 'Machine in a Mill House', 'mill, machine, gears, shaft, water power, worker',
  "Inside a timber mill house a long iron shaft runs from a toothed wheel across the floor, while a man carries a lump of stone. The book shows its machines in working detail. The first English translation, by Herbert and Lou Henry Hoover, appeared in 1912.", [F['HOOVER'], F['1912']])
AG('AG352', 'At the Still', 'still, distilling, vessel, tub, fire, worker',
  "Under a lean-to roof a man works at a wooden tub beside a tall pot-shaped vessel set over a fire. The last of the twelve books covers salt, soda, alum, vitriol and glass. Agricola called these substances juices.", [F['XII'], W(DRM, 'This describes the preparation of what Agricola calls "juices"')])
AG('AG359', 'Workroom of Glass Vessels', 'laboratory, glass vessels, flasks, furnace, workers',
  "A vaulted workroom is crowded with glass flasks and vessels, one worker blowing into a long-necked flask while others tend the hearths. Agricola set out assays down to the arithmetic of their yield.", [F['ASSAY']])
AG('AG389', 'Furnace under a Hood', 'furnace, smelting, hood, tongs, workers, fire',
  "Men with tongs and hooks draw glowing cakes from a furnace beneath a riveted hood. Agricola's furnaces were brick or soft stone, with bellows driven by machine at the back.", [F['FURN']])
AG('AG410', 'Glassblowers at Work', 'glassblowing, glass, blowpipe, furnace, workers',
  "Glassblowers puff into their pipes before an open furnace, finished glasses set on racks above them. The book closes with glassmaking. Agricola is clearer on remelting glass into objects than on making it from raw materials.", [F['XII'], F['GLASS']])
AG('AG419', 'Glass Furnace', 'glass furnace, beehive furnace, arches, pots, glassmaking',
  "A beehive furnace with arched openings stands in a vaulted hall, clay pots lined up on the floor before it. Glassmaking ends the last of the book's twelve parts.", [F['XII']])

RM = {
 '195': W(AR, 'the book contains 195 designs, over 100 of which are water-raising machines'),
 'SIEGE': W(AR, 'he successfully engineered a mine under a bastion and breached the fortification'),
 'MILLS': W(AR, 'Other designs include bridges, mills, and a possible forerunner to the Wankel engine.'),
 'GOUT': W(BW, 'especially for those who are indisposed and tormented by gout'),
 'EPI': W(BW, 'Ramelli incorporated an epicyclic gearing arrangement, a complex device that had only previously been used in astronomical clocks.'),
 'NEVER': W(BW, 'Ramelli did not in fact ever construct his own.'),
 'LEVEL': W(BW, 'As the large wheel rotates, each shelf counter-rotates at the same rate, remaining level.'),
}
RAT = 'how things are made, machines, engineering, theatre of machines, renaissance, engraving, book illustration, agostino ramelli, ramelli, le diverse et artificiose machine, 1588, '
def RA(k, t, tags, note, evs, **ov):
    E(k, t, 'Agostino Ramelli', '1588', 1588, 'Engraving', RAT + tags, note, evs,
      **{**dict(mr=EU, region='France (Paris)', mm=PR, sj='MG', emo='Wonder', kind='book illustration, engraving', museum='',
      score=210, gf='Line & Cut', rights='Public domain: published in 1588 (Wikimedia Commons: {lic}). Free to use.',
      an="A plate from Ramelli's Le diverse et artificiose machine (Paris, 1588), from its Commons file."), **ov})
RA('RA435', 'The Bookwheel (Le diverse et artificiose machine, Figure 188)', 'bookwheel, book wheel, reading wheel, books, library, reader, gears',
  "A scholar sits at a tall wheel of tilted shelves, each holding an open book, so he can turn from one to the next without rising. Gearing kept every shelf level as the wheel turned. Ramelli recommended it to readers tormented by gout. He never built one.", [R('Figure CLXXXVIII'), R('bookwheel'), RM['LEVEL'], RM['GOUT'], RM['NEVER']], score=240, emo='Wonder')
RA('RA431', 'Water Mill with a Horizontal Wheel (Le diverse et artificiose machine, Figure 115)', 'water mill, horizontal wheel, mill, gears, cutaway',
  "A cutaway mill house shows the horizontal paddle wheel at its foot and the gears and shafts that carry its turn up to the millstones. Ramelli's book holds 195 designs, more than 100 of them for raising water.", [R('Cut-away view of water-powered mill showing horizontal wheel with paddles'), RM['195']],
  museum='Library of Congress', an="A plate from Ramelli's Le diverse et artificiose machine (Paris, 1588), from the Library of Congress scan on Commons, which carries the Library's rights line.")
RA('RA443', 'Raising Cannon against a Wall (Le diverse et artificiose machine)', 'cannon, siege, fortress, wall, soldiers, gabions, military engineering',
  "Soldiers haul cannon on a wheeled frame up to a fortress wall, behind a line of wicker gabions. Ramelli was a military engineer. At the siege of La Rochelle he mined under a bastion and breached it.", [R('cannon'), R('Le diverse et artificiose machine'), RM['SIEGE']], emo='Tension')

N = {
 '2784': W(ENC, 'The work consisted of 28 volumes, with approximately 71,818 articles and 2,784 plates of illustrations'),
 '1772': W(ENC, 'eleven volumes of plates were finished by 1772'),
 'MECH': W(ENC, 'it was the first general encyclopedia to describe the mechanical arts in much detail'),
 'VISIT': W(ENC, 'At the start of the project, Diderot had hoped to collect information on the mechanical arts by visiting workshops and interviewing artisans.'),
 'G900': W(GO, 'he did himself more than 900 plates and directed the drawing of the others'),
 'G10': W(GO, 'Goussier spent ten years visiting people of all arts and techniques (textile, smith, mill, glass, etc.), and twenty-five years drawing.'),
 'GFIRST': W(GO, 'He was the first drawer to be hired on that project, in 1747'),
}
ENT = "how things are made, encyclopédie, encyclopedie, diderot, d'alembert, enlightenment, trades, crafts, workshop, engraving, plate, louis-jacques goussier, goussier, "
def EN(k, t, artist, tags, note, evs, **ov):
    E(k, t, artist, '1751–1772', 1765, 'Etching and engraving on paper', ENT + tags, note, evs,
      **{**dict(mr=EU, region='France (Paris)', mm=PR, sj='MG', emo='Quiet', kind='encyclopedia plate, engraving',
      score=210, gf='Line & Cut', rights='Public domain (Wikimedia Commons: {lic}). Free to use.',
      an="A plate from the Encyclopédie of Diderot and d'Alembert, from the holder's own photograph on Commons; maker, title and holder from the holder's record. Dated to the run of the plate volumes, as the holder gives no year."), **ov})
PM = 'Pierre-Joseph Bernard (engraving) after Louis-Jacques Goussier'
CAR = 'Musée Carnavalet, Paris'
EN('EN544', 'Papermaking: The Mould Maker (Papetterie, Formaire)', PM, 'papermaking, paper mill, paper mould, workshop, craftsman',
  "Above, a craftsman at a bench makes the wire moulds that paper is formed on; below, the moulds and their parts are drawn one by one. Goussier was the first draftsman hired for the Encyclopédie, in 1747.", [R('G.38067'), R('Papeteries'), R('Goussier'), R('Bernard, Pierre-Joseph'), N['GFIRST']], museum=CAR)
EN('EN546', 'Papermaking: The Vat (Papetterie, Cuve à Ouvrer)', PM, 'papermaking, paper mill, vat, press, workers',
  "Above, workers dip moulds into the vat of pulp and press the new sheets; below, the press and the vat are drawn in detail. Goussier spent ten years visiting workshops and mills, and twenty-five drawing.", [R('G.38068'), R('Papeteries'), R('Goussier'), N['G10']], museum=CAR)
EN('EN545', 'Papermaking: Sizing (Papetterie, Colage)', PM, 'papermaking, paper mill, sizing, press, cauldron',
  "Above, sheets are dipped in size at a cauldron and pressed; below, the press and a hanging basket are drawn alone. The Encyclopédie was the first general encyclopedia to describe the trades in much detail.", [R('G.38069'), R('Papeteries'), R('Goussier'), N['MECH']], museum=CAR)
EN('EN543', 'Papermaking: Drying (Papetterie, Etendage)', PM, 'papermaking, paper mill, drying loft, racks, workers',
  "Above, sheets hang to dry in a loft lined with slatted shutters; below, the shutters, a T-shaped peel and a barrow are drawn. The finished work ran to 2,784 plates.", [R('G.38070'), R('Papeteries'), R('Goussier'), N['2784']], museum=CAR)
EN('EN585', "Printing: Setting Type (Imprimerie en Lettres, L'Opération de la casse)", 'Robert Bénard (engraving) after Louis-Jacques Goussier', 'printing, typesetting, compositor, type case, letterpress, type, printing shop',
  "Above, compositors stand at sloping type cases setting text by hand; below, single sorts are drawn, then a locked line reading Gloire à Dieu, mirror-reversed. Diderot meant to learn the trades by visiting workshops and talking to artisans.", [R("L'Operation de la casse"), R('Goussier'), R('Bénard, Robert'), N['VISIT']], museum=CAR, emo='Quiet')
RJ = 'Rijksmuseum, Amsterdam'
EN('EN613', 'Button and Trimming Making: Spinning Wheels (Boutonnier, Passementier)', 'Le Canu (engraving) after Louis-Jacques Goussier', 'button making, passementerie, trimmings, spinning wheels, thread, textile tools',
  "Six spinning and twisting wheels stand on the plate, each drawn on its own, for winding the thread used in buttons and trimmings. Goussier drew more than 900 plates himself and directed the rest.", [R('draaiwielen om garens te draaien'), R('le Canu'), N['G900']], museum=RJ)
EN('EN614', 'Button and Trimming Making: Buttons (Boutonnier, Passementier)', 'A. J. Defehrt (engraving) after Louis-Jacques Goussier', 'button making, buttons, passementerie, trimmings, pattern, textile',
  "Sixteen round buttons are laid out in a grid, each wound in a different pattern of thread, with braids and cords drawn below. The eleven volumes of plates were finished by 1772.", [R('verschillende soorten knopen en passementen'), R('Defehrt'), N['1772']], museum=RJ, sj='MG')
