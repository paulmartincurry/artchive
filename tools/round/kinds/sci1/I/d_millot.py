# Adolphe Millot's color plates for the Larousse encyclopedias (Nouveau Larousse illustré and its successors), from Wikimedia Commons scans.
AM_ = 'Adolphe Millot'; ML = 'Adolphe Philippe Millot'; NL = 'Nouveau Larousse illustré'
D.update(mr=EU, region='France (Paris)', mm=PR, sj='MG', emo='Joy', kind='natural history plate, encyclopedia plate, chromolithograph, scientific illustration', museum='', score=220, gf='Full-Bleed Color',
         rights='Public domain: Millot died in 1921 and the plates were published before 1930 (Wikimedia Commons: {lic}). Free to use.',
         an="The plates ran in Larousse's illustrated dictionaries from about 1900 in several editions; the scan does not say which, so the date is approximate. Titled by the heading printed on the plate, with an English gloss.")
T = 'natural history, natural history plate, larousse, nouveau larousse illustre, petit larousse, encyclopedia, chromolithograph, color plate, adolphe millot, scientific illustration, science as art, french, vintage plate'
F = {
 'MNHN': W(ML, "who illustrated many of the natural history sections of Petit Larousse, was the senior illustrator at Muséum national d'histoire naturelle"),
 'SALON': W(ML, 'He was a member of the Salon des Artistes Francaise (honourable mention, 1891)'),
 'ENTO': W(ML, 'and the Société entomologique de France'),
 'PLATES': W(NL, 'with 49,000 black and white illustrations, over 500 maps and 89 colour plates'),
}
def MI(k, fr, en, tags, note, evs, **ov):
    E(k, f'{fr} ({en})', AM_, 'ca. 1900', 1900, 'Color plate from a Larousse encyclopedia', T + ', ' + en.lower() + ', ' + tags, note, evs, **ov)
MI('MI150', 'Algues', 'Seaweeds', 'seaweed, algae, kelp, sea, ocean',
  "Numbered seaweeds fill the page, from long kelp ribbons to pink fans of red algae. Millot was the senior illustrator at the Muséum national d'histoire naturelle in Paris.", [F['MNHN']], sj='SS')
MI('MI151', 'Champignons', 'Mushrooms', 'mushroom, fungi, fungus, toadstool, mycology',
  "Dozens of numbered mushrooms stand in rows, from tall parasols to clustered yellow caps. Millot drew many of the natural history sections of the Petit Larousse.", [F['MNHN']], emo='Whimsy')
MI('MI194', 'Fleurs', 'Flowers', 'flowers, garden, botanical, red, foxglove',
  "Garden flowers crowd the page in red, purple and gold, foxgloves rising along the right edge. The Nouveau Larousse illustré held 89 color plates among 49,000 black-and-white pictures.", [F['PLATES']])
MI('MI196', 'Fleurs II', 'Flowers', 'flowers, roses, rhododendron, botanical, garden',
  "Roses, rhododendrons and lilies are massed in a dense bouquet that fills the plate. Millot received an honorable mention at the Salon of French artists in 1891.", [F['SALON']])
MI('MI198', 'Fruits', 'Fruits', 'fruit, pears, grapes, apples, cherries, orchard',
  "Pears, apples, cherries and grapes hang in numbered rows, with a great pear at the center. Millot worked as the senior illustrator at the natural history museum in Paris.", [F['MNHN']])
MI('MI199', 'Fruits II', 'Fruits', 'fruit, melons, squash, pineapple, citrus, tropical fruit',
  "Melons, gourds, citrus and a pineapple fill a second fruit plate, cut open here and there to show their flesh. The Larousse dictionary carried only 89 color plates.", [F['PLATES']])
MI('MI200', 'Insectes', 'Insects', 'insects, beetles, stag beetle, grasshopper, entomology, bugs',
  "Beetles, grasshoppers and dragonflies are laid out across the plate, a stag beetle near the foot. Millot belonged to the Entomological Society of France.", [F['ENTO']])
MI('MI491', 'Insectes II', 'Insects', 'insects, cicada, bees, wasps, bugs, entomology',
  "Cicadas, bees, wasps and bugs are scattered across a pale ground, each with its number. Millot was a member of the Entomological Society of France.", [F['ENTO']])
MI('MI467', 'Mollusques', 'Mollusks', 'shells, seashells, mollusks, nautilus, octopus, squid',
  "Seashells ring a central underwater scene where an octopus and a squid move over the seabed. Millot was the senior illustrator at the Muséum national d'histoire naturelle.", [F['MNHN']], sj='SS')
MI('MI468', 'Océan', 'Ocean', 'ocean, deep sea, sea life, anglerfish, shark, fish',
  "A deep-sea scene in blue-green shows a swordfish, a glowing anglerfish, shrimp and sponges. The Nouveau Larousse illustré ran to 237,000 articles and 89 color plates.", [W(NL, 'The encyclopedia consisted of 7,600 pages containing 237,000 articles'), F['PLATES']], sj='SS', emo='Sublime')
MI('MI470', 'Océanographie', 'Oceanography', 'jellyfish, starfish, sea urchin, sponge, plankton, ocean',
  "Jellyfish, starfish, sea urchins and sponges float on a pale ground in soft blues and greens. Millot drew many of the Larousse's natural history pages.", [F['MNHN']], sj='SS')
MI('MI471', 'Œufs', 'Eggs', 'eggs, birds eggs, speckled, oology',
  "Bird eggs of every size are set out in rows, speckled, spotted and plain, with shark and skate egg cases at the foot. Millot won an honorable mention at the 1891 Salon.", [F['SALON']])
MI('MI473', 'Oiseaux', 'Birds', 'birds, birds of paradise, hummingbirds, tropical birds',
  "Birds of paradise trail long plumes across the middle of the plate, with hummingbirds around them. Millot was the natural history museum's senior illustrator in Paris.", [F['MNHN']])
MI('MI475', 'Oiseaux II', 'Birds', 'birds, ostrich, toucan, flamingo, heron',
  "An ostrich and a cassowary stand at the center, with toucans above and flamingos and herons below. The plate was one of only 89 in color in the Nouveau Larousse illustré.", [F['PLATES']])
MI('MI476', 'Papillons', 'Butterflies', 'butterflies, moths, lepidoptera, swallowtail',
  "Butterflies and moths are pinned flat in mirrored rows, wings open, from swallowtails to a death's-head moth. Millot belonged to the Entomological Society of France.", [F['ENTO']])
MI('MI477', 'Papillons II', 'Butterflies', 'butterflies, moths, tropical butterflies, birdwing, green',
  "Tropical butterflies in green, black and orange spread across the plate, a birdwing at its center. Millot was an entomologist as well as an illustrator, a member of the Entomological Society of France.", [F['ENTO']])
MI('MI478', 'Poissons', 'Fishes', 'fish, fishes, sunfish, ocean, aquarium',
  "Fishes swim in rows across the page, from a round sunfish to striped reef fish. Millot drew for the Larousse's natural history sections.", [F['MNHN']], sj='SS')
MI('MI479', 'Poissons II', 'Fishes', 'fish, fishes, ray, manta ray, shark, sturgeon, eel',
  "A manta ray spreads across the center among sharks, eels, a sturgeon and a seahorse. Millot received an honorable mention at the Salon in 1891.", [F['SALON']], sj='SS')
MI('MI489', 'Mammifères', 'Mammals', 'mammals, animals, giraffe, camel, okapi, bison, zoo',
  "A giraffe, an okapi and two camels stand at the center of a plate of mammals, with bison, buffalo and anteaters around them. Millot was senior illustrator at the Paris natural history museum.", [F['MNHN']])
