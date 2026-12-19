# Katagami: Japanese paper stencils for dyeing cloth.
D.update(region='Japan', mr='East & Inner Asia', mm='Diagram, Cyanotype & Textile', mg='Textile', shelf=['Pattern'],
         kind='katagami, japanese stencil, stencil, pattern, textile design, paper cut, kimono pattern, japanese design')
_DL = {'m18e19': ('mid-18th to early 19th century', 1800), 'l18e19': ('late 18th to early 19th century', 1800), 'l18m19': ('late 18th to mid-19th century', 1820),
       'e19m19': ('early to mid-19th century', 1830), 'l19e20': ('late 19th to early 20th century', 1900), '1780': ('1780–1830', 1805)}
_MED = RX(r'Mulberry paper \(kozo washi\) treated with fermented persimmon (tannin|juice) \(kakishibu\)')
_KV = [
    ("It is a katagami, a stencil for dyeing cloth, cut in mulberry paper treated with persimmon tannin. Silk threads hold the cut design together.",
     [_MED, RX(r'silk threads \(itoire\)'), W('Ise katagami', 'The stencils are then used for resist dyeing.')]),
    ("The stencil is mulberry paper treated with persimmon tannin. Rice paste was pushed through it onto silk, and dye did not take where the paste lay.",
     [_MED, W('Ise katagami', 'Rice paste is passed through the stencil onto silk.'), W('Ise katagami', 'When dyed, the color does not adhere to the areas with rice paste.')]),
    ("A dyer's stencil from Japan, it is cut from mulberry paper treated with fermented persimmon tannin, with silk threads across the open parts.",
     [_MED, RX(r'silk threads \(itoire\)'), RX('made in: Japan|Place: Japan'), W('Ise katagami', 'The stencils are then used for resist dyeing.')]),
]
_kn = [0]
def K(n, title, dk, see, extra='', exev=None, nosilk=False, tags=''):
    v = 1 if nosilk else (0, 2, 1)[_kn[0] % 3]; _kn[0] += 1
    fact, evs = _KV[v]
    dl, y = _DL[dk]
    med = 'Mulberry paper treated with persimmon tannin' + ('' if nosilk else ', silk threads')
    E(n, title, 'Maker unknown', dl, y, med, tags or title.lower(), see + ' ' + fact + (' ' + extra if extra else ''), evs + ([R(x) for x in (exev or [])]))

K(288, 'Braid Motif', 'l18m19', 'Light and dark diamond shapes alternate in rows, so the pattern reads as a plaited braid.')
K(291, 'Abstract Zig Zag Motif', 'l18e19', 'Sharp zigzags run across the brown sheet in close rows.', 'Many of the points are bent and the threads have come loose.', ['Many of the points are bent and damaged.', 'The silk threads are also in disarray.'], tags='zigzag, chevron, geometric')
K(295, 'Reed Brushes and Bamboo Leaves', 'm18e19', 'Bundles of bound reeds lie in rows, with bamboo leaves scattered over them.')
K(299, 'Pairs of Stars Motif', 'm18e19', 'Vertical stripes hold pairs of small stars, which line up into a checkered pattern.', tags='stars, stripes, check')
K(300, 'Flowers on a Chevron of Vines', 'm18e19', 'Vines and leaves join small flowers into chevrons across the sheet.', tags='flowers, vines, chevron')
K(301, 'Abstract Blossom Motif', 'm18e19', 'Blossoms of many sizes cover the sheet, each made of lines crossing at the center.', tags='blossoms, flowers, abstract')
K(308, 'Leafy Bamboo', 'm18e19', 'Bamboo stalks thick with leaves fill the sheet.', tags='bamboo, leaves')
K(317, 'Paper Fan Motif', 'l18e19', 'Open paper fans are scattered over the sheet at all angles.', 'Some of the threads are damaged or missing.', ['The silk threads are damaged and missing.'], tags='fans, folding fan')
K(318, 'Tree Tops', 'l18e19', 'Rounded treetops are cut out in rows, so the trees and the gaps between them both read as pattern.', tags='trees, treetops')
K(319, 'Curved Lines and Spots', 'm18e19', 'Curved lines and tiny spots overlap across a sheet that is mostly cut away.', tags='abstract, lines, dots')
K(324, 'Curved Bamboo Stalk', 'l18e19', 'A single bamboo stalk curves diagonally up the sheet, with sprigs of leaves around it.', tags='bamboo, take')
K(329, 'Organic Clusters', 'l18m19', 'Clusters of small rounded shapes are spread evenly over the sheet, with bare paper between them.', 'Some paste is left near the lower right corner.', ['Some paste is spotted mainly on the lower right corner of the stencil.'], nosilk=True, tags='clusters, biomorphic, abstract')
K(330, 'Chrysanthemums and Fans', 'm18e19', 'Silhouettes of chrysanthemums and folding fans are spread across the sheet.', 'The top right corner has worn away.', ['The top right corner of the stencil has been damaged and worn away.'])
K(333, 'Ivy and Blossoms on a Checkered Board', 'm18e19', 'Ivy and cherry blossoms gather in an S shape over a ground of large checks.', tags='ivy, cherry blossom, checkerboard')
K(335, 'Flowers and Rhombuses', 'm18e19', 'Peonies and chrysanthemums are gathered into diamond shapes, with waves around the peonies.', tags='peony, chrysanthemum, diamonds, waves')
K(337, 'Birds on Lattice', 'm18e19', 'Birds about to take flight are set against a lattice.', "The record likens them to seagulls, common on Japan's coasts.", ['resemble seagulls (kamome) which are commonly found on the coastline of Japan'], tags='birds, seagulls, lattice')
K(338, 'Grasses and Cranes', 'e19m19', 'Tall plumed grasses bend at the foot of an upright sheet, and three birds fly above them.', 'The record says the upright design was most likely a picture, not a stencil for cloth.', ['This vertical motif was most likey a piece of art rather than a textile design stencil.'], tags='cranes, tsuru, grasses, birds')
K(340, 'Chrysanthemums and Ripples', 'm18e19', 'Chrysanthemums in several forms float among rippling lines of water.', 'The small cutouts hold the sheet together, so it needed no silk threads.', ['does not require silk threads'], nosilk=True, tags='chrysanthemum, water, ripples')
K(341, 'Bat Motif', 'm18e19', 'Three bats lie across vertical stripes, their bodies filled with waves, bamboo, maple leaves and blossoms.', 'In Japan, the record notes, bats stand for luck.', ['In Japan, bats symbolize luck.'], tags='bats, stripes, luck')
K(345, 'Family Crests and Pine Needles in a Stream', 'm18e19', 'Pine needles and round family crests drift in a pattern of stream lines, each crest with a different symbol.', tags='family crests, mon, pine, stream')
K(346, 'Peonies and Blossoms', 'm18e19', 'Open peonies fill the sheet, with irises, cherry blossoms and dianthus in the dark bands between them.', tags='peony, iris, cherry blossom, dianthus')
K(348, 'Maze Motif', 'l18e19', 'An interlaced maze pattern, like a key fret, covers the sheet.', 'Tiny cut lines imitate sashiko needlework.', ['Tiny little lines are carved out to look like sashiko needlework'], tags='maze, key fret, sashiko, geometric')
K(358, 'Blossoms and Banana Leaves', 'm18e19', 'Cherry blossoms and banana leaves, themselves shaped like blossoms, overlap one another.', tags='cherry blossom, banana leaf')
K(360, 'Network of Grasses', 'm18e19', 'Tall grasses cross one another into a net over the whole sheet.', tags='grasses, susuki, autumn, net')
K(364, 'Geometric Pattern Imitating Kasuri Weave', 'm18e19', 'A check pattern with blurred, stepped edges imitates the look of ikat weaving, called kasuri in Japan.', 'The record says the design became popular for kimonos and futon covers.', ['became popular for kimonos as well as futon covers'], tags='ikat, kasuri, checks, geometric')
K(365, 'Abstract Maple Leaf Motif', 'm18e19', 'Large maple leaves with long points burst across the sheet.', "Maple leaves appear in Japanese poetry as far back as the eighth-century Man'yoshu.", ['dating back to the 8th century AD'], tags='maple leaves, momiji, kaede')
K(366, 'Decorated Squares Motif', 'm18e19', 'Two rows of squares alternate light and dark like a checkerboard, each square holding its own small design.', tags='squares, checkerboard')
K(368, 'Heavenly Bamboo Motif', 'm18e19', 'Leaves of heavenly bamboo, in groups of three and in many sizes, cover the sheet.', 'Heavenly bamboo, or nandina, is a common plant in Japan.', ['Heavenly bamboo (nandina) is a common plant in Japan.'], tags='nandina, leaves')
K(371, 'Bird Among the Peonies', 'm18e19', 'A single bird perches in the middle of branches of blossoming peonies on an upright sheet.', 'The record suggests it was made as a wall hanging.', ['suggests that it was made as a wall hanging rather than a stencil used for textile designing'], tags='bird, peony, branches')
K(374, 'Maple Leaves on Stripes', 'l18m19', 'Maple leaves in several forms lie over a striped ground.', 'The lower half is worn away.', ['The lower half of the stencil appears to be worn away.'], tags='maple leaves, stripes')
K(375, 'Peonies Floating on Water', 'm18e19', 'Open peonies and their leaves float on water drawn as thin curving lines.', tags='peony, water, current')
K(376, 'Branches of Chrysanthemums', 'm18e19', 'Branches of blooming chrysanthemums and leaves fill the lower half of the sheet.', 'Part is torn away, and old adhesive is left in the corners.', ['Adhesives are left behind in each of the corners'], tags='chrysanthemum, branches')
K(378, 'Circle and Star Motif', 'm18e19', 'Fringed circles, each with four notches, sit in rows, and the gaps between them form stars.', tags='circles, stars, geometric')
K(379, 'Bush Clover and Stripes', 'm18e19', 'Stylized bush clover, cut inside rounded shapes, lies over stripes.', tags='bush clover, hagi, stripes')
K(382, 'Bamboo Leaves on a Wavy Lattice', 'm18e19', 'Bamboo leaves are scattered over a wavy lattice.', 'At Tanabata on July 7, the record notes, people tie written wishes to bamboo branches.', ['July 7th (Tanabata) people write their wishes for the year on strips of paper and tie them to the branches.'], tags='bamboo, lattice, tanabata')
K(384, 'Maple Leaves Reflected in Rippling Streams', 'm18e19', 'Maple leaves float on a stream, with fine ripples cut into its dark bands.', 'The record ties the motif to the Tatsuta River and says it has been used since the tenth century.', ['associated with the Tatsuta River', 'This motif has been popular since the tenth century.'], tags='maple leaves, stream, tatsuta river')
K(385, 'Matoi Motif', 'm18e19', "Round-topped standards marked with characters tumble among curling lines: they are matoi, the emblems of Japan's firefighters.", 'Each firehouse had its own matoi, and the record reads this one as team four.', ['Each firehouse would have a unique matoi. This stencil represents team four.'], tags='matoi, firefighters, edo')
K(386, 'Ferns and Ivy', 'l18e19', 'Ferns and ivy hang on long vines from top to bottom; the larger ivy leaves are cut so only their veins remain.', 'The threads are cross-hatched.', ['The silk threads are cross hatched to support the delicate pattern.'], tags='ferns, ivy, vines')
K(387, 'Temari Balls and Ivy on Pine-Bark Lozenges', 'm18e19', 'Embroidered handballs and rounds of ivy sit on jagged pine-bark lozenges.', 'Temari, the handballs, were given as gifts. The sheet has many holes.', ['They are highly valued gifts', 'There are many holes within the stencil.'], tags='temari, handball, ivy, pine bark')
K(388, 'Bush Clover and Birds', 'm18e19', 'Clouds filled with silhouettes of birds float among sprays of bush clover.', 'Bush clover, or hagi, is one of the seven grasses of autumn.', ['Bush clover (hagi) is a member of the seven flowers or grasses of autumn (aki no nanakusa).'], tags='bush clover, hagi, birds, clouds, autumn')
K(390, 'Arrow Design', 'l19e20', 'Two rows of large arrow feathers, filled with thin stripes, are divided by rows of tiny arrows pointing the other way.', 'The arrow pattern is called yagasuri.', ['the arrow (yagasuri)'], tags='arrows, yagasuri, chevron')
K(395, 'Stripes and Hexagons', 'm18e19', 'Bands of stripes and plain bands run under hexagons, each filled with a different flower.', tags='stripes, hexagons, flowers')
K(400, 'Flying Bats', 'l18e19', 'Bats fly in every direction, their wings interlaced into one continuous pattern.', tags='bats, interlace')
K(401, 'Juniper Leaves and Berries', '1780', 'Clumps of juniper branches and leaves are scattered with berries of different sizes.', 'Most of the ground was cut away, leaving the design itself in paper.', ['cutting away most of the ground leaving the positive of the design'], tags='juniper, berries, branches')
K(404, 'Hibiscus, Maple and Autumn Grasses', 'm18e19', 'Hibiscus flowers, maple leaves, bamboo and autumn grasses make a small landscape on an upright sheet.', tags='hibiscus, maple, grasses, autumn, landscape')
K(406, 'Sedge Hats on a Lattice', '1780', 'Tattered straw hats lie over a woven lattice.', 'Kasa is the name for several kinds of Japanese straw hat.', ['Kasa hats refer to various styles of traditional Japanese straw hats.'], tags='kasa, straw hats, lattice')
K(410, 'Sayagata Fret Pattern', 'm18e19', 'Interlocking key-fret lines with jagged edges cover the whole sheet.', 'The pattern is called sayagata. The record says the jagged edges copy the look of ikat dyeing.', ['Fylfot (sayagata) is a popular geometric design', 'The jagged-edged resemble the effect of ikat dyeing.'], nosilk=True, tags='sayagata, key fret, geometric, ikat')
K(411, 'Carp and Flowers', 'm18e19', 'A carp curled into the round shape of a crest is surrounded by flowers.', 'The record notes the carp as a sign of enduring hardship, since it swims upstream.', ['It is often seen as fighting upstream'], tags='carp, koi, fish, crest')
K(412, 'Flying Fish', 'l19e20', 'Three flying fish leap between waves drawn as diagonal lines.', tags='flying fish, waves')
K(413, 'Dragonflies', 'l18e19', 'Dragonflies of several sizes fly in all directions, some with solid wings and some with slit wings.', 'The record says the motif is often found on samurai armor.', ['This motif is often found on samurai armor.'], tags='dragonflies, tombo, insects')
K(616, 'Iris Motif', 'm18e19', 'Clusters of irises in threes alternate between light and dark silhouettes on a ground of streaked leaves.', tags='iris, shobu, flowers')
