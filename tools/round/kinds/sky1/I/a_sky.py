# The sky: Urania's Mirror (1824), Luke Howard's clouds, Nasmyth's Moon, and the Trouvelot plates the site lacked.
UM = "Urania's Mirror"; LH = 'Luke Howard (meteorologist)'; JN = 'James Nasmyth'; ET = 'Étienne Léopold Trouvelot'
F = {
 'U32': W(UM, 'of the Heavens is a set of 32 astronomical star chart cards, first published in November 1824.'),
 'HOLES': W(UM, "the addition of holes punched in them allow them to be held up to a light to see a depiction of the constellation's stars"),
 'BLOX': W(UM, 'have since been identified as the work of the Reverend Richard Rouse Bloxam, an assistant master at Rugby School'),
 'LADY': W(UM, 'They were engraved by Sidney Hall, and were said to be designed by "a lady"'),
 '170': W(UM, 'The designer\'s identity remained unknown for 170 years.'),
 'CANDLE': W(UM, 'many cards likely burned up due to carelessness when trying to hold them in front of the flame'),
 'MAG': W(UM, 'as the size of the holes marked correspond to the magnitude of the stars, a quite realistic depiction of the constellation is provided'),
 '79': W(UM, "Urania's Mirror illustrates 79 constellations on 32 separate cards."),
 'OBS': W(UM, 'Some of the illustrated constellations are now obsolete'),
 'JAM': W(UM, "They are illustrations based on Alexander Jamieson's A Celestial Atlas"),
 'GUESS': W(UM, 'Some proposed prominent female astronomers such as Caroline Herschel and Mary Somerville, others credited the engraver Sidney Hall.'),
 'CERT': W(UM, 'D. Hingley found one proposing the Reverend Richard Rouse Bloxam and naming him as "Author of Urania\'s Mirror".'),
}
UT = "urania's mirror, constellation, constellations, star chart, star map, astronomy, zodiac, stars, celestial, night sky, 1824, sidney hall, richard rouse bloxam, hand-colored etching, sky"
def UR(k, name, n, tags, note, evs, **ov):
    E(k, f"{name} (Urania's Mirror, card {n})", 'Richard Rouse Bloxam (design), Sidney Hall (engraving)', 'ca. 1825', 1825, 'Hand-colored etching on card, pierced for the stars', UT + ', ' + tags, note, [R(f'plate {n}')] + evs, **{**dict(mr=EU, region='England (London)', mm=PR, sj='GD', emo='Joy', kind='star chart, constellation card, astronomy', museum='Library of Congress', score=230, gf='Full-Bleed Color',
      rights="Public domain: published in London in 1824-25 (Library of Congress; Wikimedia Commons: {lic}). Free to use.",
      an="The Library of Congress scan as restored by Adam Cuerden on Wikimedia Commons (dust and stains taken out). The cards were long credited to Sidney Hall alone; the label follows the designer identified in 1994."), **ov})
UR('UR65', 'Draco and Ursa Minor', 1, 'draco, dragon, ursa minor, little bear, pole star',
  "A green dragon winds across the card in loops, the Little Bear tucked into its coils. The set's 32 cards first came out in November 1824. Holes punched at the stars let the constellation shine through when held to a light.", [F['U32'], F['HOLES']], sj='DB')
UR('UR93', 'Perseus and Caput Medusae', 6, 'perseus, medusa, myth, sword, winged sandals',
  "Perseus strides through the stars, sword raised, holding the snake-haired head of Medusa. Caput Medusae, the head itself, is one of the constellations no longer in use.", [F['OBS']], sj='BD')
UR('UR43', 'Auriga', 7, 'auriga, charioteer, goat, capella',
  "The charioteer Auriga sits in a fur cap, a goat clinging to his shoulder and two kids in his arm. The cards were sold as the work of a lady. In 1994 they were traced to the Reverend Richard Rouse Bloxam, a master at Rugby School.", [F['LADY'], F['BLOX']])
UR('UR105', 'Ursa Major', 9, 'ursa major, great bear, big dipper, plough',
  "A golden Great Bear walks across the card, its tail made of the stars of the Big Dipper. The size of each hole matches the brightness of its star, so the card shows the sky as it looks.", [F['MAG']])
UR('UR71', 'Hercules and Corona Borealis', 11, 'hercules, corona borealis, northern crown, club, lion skin',
  "Hercules hangs upside down among the stars, club in hand, beside a small golden crown. Guesses at the designer included Caroline Herschel, Mary Somerville and the engraver Sidney Hall.", [F['GUESS']])
UR('UR73', 'Lacerta, Cygnus, Lyra, Vulpecula and Anser', 14, 'cygnus, swan, lyra, lyre, fox, goose, lizard',
  "A swan spreads its wings over a lizard, a golden lyre and a fox carrying a goose. The 32 cards show 79 constellations between them.", [F['79']])
UR('UR103', 'Taurus', 17, 'taurus, bull, pleiades, hyades',
  "The front half of a charging bull plunges across the card, its horns lowered. The pictures follow Alexander Jamieson's Celestial Atlas.", [F['JAM']])
UR('UR67', 'Gemini', 18, 'gemini, twins, castor, pollux, lyre, bow',
  "The twins Castor and Pollux sit side by side, one with a lyre and the other with a bow and club. Many such cards probably burned when owners held them up to candles.", [F['CANDLE']])
UR('UR49', 'Cancer', 19, 'cancer, crab, zodiac, praesepe',
  "A pale orange crab fills the card, stars set along its shell and claws. The designer's name stayed unknown for 170 years.", [F['170']], sj='SS')
UR('UR75', 'Leo Major and Leo Minor', 20, 'leo, lion, regulus, leo minor',
  "A great lion strides across the card with a smaller lion leaping above its back. The cards were first published in November 1824, in a set of 32.", [F['U32']], sj='DB')
UR('UR107', 'Virgo', 21, 'virgo, maiden, spica, zodiac',
  "Winged Virgo floats in a pink gown and green skirt, holding a palm frond. The researcher P. D. Hingley found Bloxam named as the author on a Royal Astronomical Society certificate.", [F['CERT']])
UR('UR99', 'Scorpio', 23, 'scorpio, scorpion, antares, zodiac',
  "A green scorpion curls its tail along the card's lower edge. Holes punched at the stars let the shape glow when the card was held to a light.", [F['HOLES']], sj='DB')
UR('UR87', 'Orion', 29, 'orion, hunter, club, lion skin, betelgeuse, rigel',
  "Orion kneels with his club raised and a lion's skin held out on his other arm. The cards follow the pictures in Alexander Jamieson's Celestial Atlas.", [F['JAM']], sj='BD',
  an="A copy scanned by John Dolby and restored by Adam Cuerden on Wikimedia Commons. The cards were long credited to Sidney Hall alone; the label follows the designer identified in 1994.", museum='')
UR('UR53', 'Canis Major', 30, 'canis major, great dog, sirius, dog',
  "A gray dog in a gold collar sits up on its haunches, Sirius at its jaw. Some of the neighboring constellations on the card are no longer recognized.", [F['OBS']])
H = {
 'NAMES': W(LH, 'Howard named the three principal categories of clouds – cumulus, stratus, and cirrus'),
 '1802': W(LH, 'His lasting contribution to science is a nomenclature system for clouds, which he proposed in an 1802 presentation to the Askesian Society.'),
 'OWN': W(LH, "The drawings of clouds were Howard's own, taken from the rigorous notes and watercolor sketches in Howard's sketchbook."),
 'MILTON': W(LH, "The engravings done by Thomas Milton for the publishing of Howard's essay slightly altered the depictions of the clouds."),
 'PHARM': W(LH, 'he worked at a druggist\'s in Bishopsgate before setting up his own pharmacy in Fleet Street'),
 'QUAKER': W(LH, 'Howard attended a Quaker grammar school in Burford, Oxfordshire'),
 'NUBI': W(LH, 'Howard referred to cloud formation as "nubification", a term that was never popularized.'),
 'DALTON': W(LH, 'his close friend and chemist John Dalton'),
}
HT = 'clouds, cloud, cloud study, sky, weather, meteorology, luke howard, cirrus, cumulus, stratus, cloud names, namer of clouds'
D.update(mr=EU, region='England (London)', sj='SS', emo='Serenity', kind='cloud study, meteorology, scientific illustration', museum='', score=215,
         rights='Public domain: Howard died in 1864 (Wikimedia Commons: {lic}). Free to use.', gf='Full-Bleed Color')
E('HO226', 'Cirrus, Cumulus and Stratus (Essay on the Modification of Clouds)', 'Luke Howard', '1803', 1803, 'Engraving after Howard\'s drawing', HT + ', engraving, essay on the modification of clouds',
  "Three kinds of cloud are stacked in one picture: feathery cirrus at the top, a heaped cumulus, and a low layer over a lake. Howard named these three in a talk to the Askesian Society in 1802.", [R('a) cirrus, b) cumulus, c) stratus'), H['1802']], mm=PR,
  an="A plate from the 1803 printing of Howard's essay, engraved by Thomas Milton after Howard's drawing.")
E('HO227', 'Cloud Forms (Essay on the Modification of Clouds)', 'Luke Howard', '1803', 1803, 'Engraving after Howard\'s drawing', HT + ', engraving, cirrocumulus, cumulonimbus, essay on the modification of clouds',
  "Four bands of cloud are drawn one above another, from fleecy puffs to a towering anvil-topped storm cloud. Howard's drawings were engraved by Thomas Milton, who changed the clouds a little.", [R('1803'), H['MILTON']], mm=PR,
  an="A plate from the 1803 printing of Howard's essay, engraved by Thomas Milton after Howard's drawing.")
E('HO228', 'Clouds over a Castle on the Coast (Essay on the Modification of Clouds)', 'Luke Howard', '1803', 1803, 'Engraving after Howard\'s drawing', HT + ', engraving, castle, coast, essay on the modification of clouds',
  "A long bank of cloud lies over a ruined castle on a hill above the sea. Howard ran his own pharmacy in Fleet Street, London.", [R('1803'), H['PHARM']], mm=PR,
  an="A plate from the 1803 printing of Howard's essay, engraved by Thomas Milton after Howard's drawing.")
E('HO230', 'Cirrocumulus (cloud study)', 'Luke Howard', 'ca. 1803–1811', 1805, 'Watercolor on paper', HT + ', watercolor, cirrocumulus, sketch',
  "A loose drift of gray and white cloud is washed across a strip of pale paper, with a pencil note beneath. The drawings in Howard's essay came from watercolor sketches like this one.", [R('Cirrocumulus, cloud study, c 1803-1811'), H['OWN']], mm=DW)
E('HO231', 'Cumulus and Nimbus with Rain (cloud study)', 'Luke Howard', 'ca. 1803–1811', 1805, 'Pen and brown wash', HT + ', rain, nimbus, diagram, wash drawing',
  "A cloud spreads into a wide flat top while rain falls in streaks below, dotted lines and letters marking its parts. Howard called the forming of clouds nubification, a word that never caught on.", [R('Cumulus and nimbus rainfall, diagram lettered a to d'), R('Pen and brown wash'), H['NUBI']], mm=DW)
E('HO233', 'Rural Landscape with Clouds', 'Luke Howard', '1849', 1849, 'Watercolor on paper', HT + ', landscape, heath, autumn, watercolor',
  "Clouds pile up over a wide plain beyond a rust-colored heath and a thin tree. Howard drew it in 1849, 47 years after he named the clouds. He had gone to a Quaker school in Burford, Oxfordshire.", [R('Rural landscape and cloud study by Luke Howard, March 1849'), H['1802'], H['QUAKER']], mm=DW, emo='Melancholy')
E('NA237', 'Normal Lunar Crater', 'James Nasmyth', '1874', 1874, 'Woodburytype', 'moon, lunar crater, crater, astronomy, plaster model, photograph, james nasmyth, james carpenter, the moon considered as a planet, science as art, night sky',
  "A cratered lunar plain stretches under a black sky, lit low from one side. Nasmyth made close studies of the Moon through a 20-inch telescope he built himself. The plate is from the 1874 book he wrote with James Carpenter.", [R('Normal lunar crater / J. Nasmyth'), R('woodburytype'), W(JN, 'He built his own 20-inch reflecting telescope'), W(JN, 'He co-wrote The Moon: Considered as a Planet, a World, and a Satellite (1874) with James Carpenter')],
  mr=EU, region='England', mm=PH, sj='GD', emo='Sublime', kind='photograph, astronomy, moon', museum='Library of Congress', score=225, gf='Line & Cut', rights='No known restrictions on publication (Library of Congress; Wikimedia Commons: {lic}). Free to use.',
  an="The Library of Congress scan of the book page, shown with its color bar.")
TT = 'trouvelot, astronomy, astronomical drawing, chromolithograph, night sky, space, the trouvelot astronomical drawings, scribner, 1881, science as art'
T2 = {'SCRIB': W(ET, 'fifteen of his most superb works were published as chromolithographs by Charles Scribner\'s Sons in 1881'),
      'HARV': W(ET, 'he invited Trouvelot to join the staff there in 1872'),
      'VEIL': W(ET, 'He was particularly interested in the Sun, and discovered "veiled spots" in 1875.'),
      'MOTH': W(ET, 'He is noted for the import and release of the gypsy moth'),
      'MARS': W(ET, 'The crater Trouvelot on Mars is named after him.')}
def TV(k, t, y, tags, note, evs, **ov):
    E(k, f'{t} (The Trouvelot Astronomical Drawings)', 'Étienne Léopold Trouvelot', str(y), y, 'Chromolithograph', TT + ', ' + tags, note, evs, **{**dict(mr=AM, region='United States (Massachusetts)', mm=PR, sj='GD', emo='Sublime', kind='astronomical drawing, astronomy', museum='', score=230, gf='Full-Bleed Color',
      rights='Public domain: published in 1881; Trouvelot died in 1895 (Wikimedia Commons: {lic}). Free to use.', an="One of the fifteen plates Scribner's published in 1881; the date is the observation's."), **ov})
TV('TR158', 'Group of Sun Spots and Veiled Spots', 1875, 'sun, sunspots, solar, veiled spots',
  "Dark sunspots sit in swirls of gray filaments, with a few paler, hazy patches among them. Trouvelot found these veiled spots on the Sun in 1875. Scribner's printed the plate in 1881.", [R('Group of sun spots'), T2['VEIL'], T2['SCRIB']])
TV('TR167', 'Star Cluster in Hercules', 1877, 'star cluster, hercules, globular cluster, stars, green',
  "A dense knot of stars glows at the center of a green-black field. Harvard College Observatory took Trouvelot onto its staff in 1872, after its director saw his drawings.", [R('Star Cluster in Hercules'), T2['HARV']])
TV('TR175', 'The Planet Mars', 1877, 'mars, planet, red planet, polar cap',
  "Mars hangs in black space, its pale disk marked with dark shapes and a white polar cap. A crater on Mars is now named after Trouvelot.", [R('The planet Mars'), T2['MARS']])
TV('TR183', 'The Zodiacal Light', 1876, 'zodiacal light, night, stars, horizon, trees',
  "A faint cone of light slants up from the horizon into a starry sky above a line of dark trees. Trouvelot is also known for bringing the gypsy moth to North America.", [R('The zodical light. Observed February 20, 1876'), T2['MOTH']])
