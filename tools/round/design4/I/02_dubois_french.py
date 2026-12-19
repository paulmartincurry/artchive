# Louis-Albert DuBois's textile designs, and the French 19th-century gouache designs for wallpaper and textiles.
D.clear(); D.update(region='France', mr=EU, mm='Drawing & Watercolour', mg='Drawing & Watercolour', shelf=['Pattern'],
                    kind='textile design, printed textile, pattern, floral pattern, gouache, design drawing, surface design')
_dn = [0]
def DB(n, title, see, fazy=False, geneva=False, extra='', exev=None, med='Gouache and graphite on paper', tags=''):
    evs = [RX(r'(Designer|Artist): Louis-Albert DuBois, Swiss, 1752–1818'), RX('gouache|Opaque watercolors'), RX('printed textiles?|textile designs')]
    if fazy:
        who = 'Louis-Albert DuBois, a Swiss designer, made it for the Fabrique de Fazy aux Bergues.'; evs.append(R('Fabrique de Fazy aux Bergues'))
    else:
        who = ('Louis-Albert DuBois, a Swiss designer, painted it in gouache as a pattern for printed cloth.', 'It is a design for a printed textile by Louis-Albert DuBois, a Swiss designer born in 1752.')[_dn[0] % 2]; _dn[0] += 1
    if geneva:
        when = 'It was made in Geneva about 1801.'; evs += [R('made in: Geneva, Switzerland'), R('ca. 1801')]; dl, y = 'ca. 1801', 1801
    else:
        when = 'The museum dates it between 1800 and 1818, the year he died.'; evs.append(R('1800–1818')); dl, y = '1800–1818', 1809
    ov = dict(region='Switzerland (Geneva)') if geneva else {}
    E(n, 'Textile Design: ' + title, 'Louis-Albert DuBois', dl, y, med, tags or title.lower(), f'{see} {who} {when}' + (' ' + extra if extra else ''), evs + [R(x) for x in (exev or [])], **ov)

DB(414, 'Two Florals and Four Borders', 'Two flower patterns fill the left of the sheet, one on small yellow flowers and one on a dense red vine. Four striped borders run down the right.', fazy=True, geneva=True, med='Pen and ink, gouache, watercolor and graphite on gray laid paper')
DB(498, 'Corner with Scattered Flowers', 'One quarter of a square design shows a corner border, drawn two ways, and a field of scattered flowers.', geneva=True, extra='It is signed LD. 238 in ink.', exev=['LD. 238'], med='Opaque watercolor')
DB(564, 'Corner Border with Flowers on Dark Green', 'Red, yellow and white flowers with violet leaves turn a corner on dark green, inside a scalloped red edge.', fazy=True, geneva=True, med='Graphite and gouache on laid paper')
DB(457, 'Maple Leaves and Flowers on Dotted Brown', 'Maple leaves and blue and white flowers lie on a brown and black dotted ground.')
DB(459, 'Flowers on Purple Twigs', 'Flowers of many colors and green leaves grow on purple twigs over white.')
DB(470, 'Pansies on Bamboo Branches', 'Pansy-like flowers in several colors and green leaves grow from bamboo branches.')
DB(474, 'Lilacs on Brown Twigs', 'Purple lilacs with green and yellow leaves grow on brown twigs over white.')
DB(483, 'Flowers on Dotted Brown and Black', 'Orange, purple, pink and white flowers are spread on a dotted brown and black ground.')
DB(485, 'Flowers and Trailing Vines on Black and Rust', 'Pink, purple and orange flowers twine with small white ones and trailing green vines on a black and rust patterned ground.', fazy=True)
DB(507, 'Tulips on Black and Rust', 'Pink, purple and yellow tulips and spiky blue flowers stand on a black and rust patterned ground.', fazy=True)
DB(508, 'Bees on Purple Rings', 'Curved shapes striped in yellow and dark purple, like bees, lie over a ground packed with pale purple rings.', fazy=True)
DB(509, 'White and Pink Flowers on Black with Ferns', 'White and pink flowers on purple branches cross a black ground patterned with rust ferns.', fazy=True)
DB(513, 'Ferns and Flowers on Black', 'Four green ferns, four red flowers and four blue and white flowers are set on black with small brown triangles.', fazy=True)
DB(529, 'Blue and White Flowers with Gray Ferns', 'Two groups of blue and white flowers and two gray ferns sit on black.', fazy=True, extra='It is inscribed LAD 37.', exev=['LAD 37'])
DB(542, 'Rows of Flower Heads and Triangles', 'Upright rows of stylized flower heads alternate with rows of inverted triangles in pink, blue, yellow and green.', extra='It is inscribed LAD 743.', exev=['LAD 743'], tags='geometric, flower heads, triangles')
DB(543, 'Leaves on Dark Blue', 'Green and yellow leaves lie on dark blue among small scattered white motifs.', fazy=True)
DB(544, 'Dense Stylized Flowers', 'Pink, blue and green stylized flowers crowd a white ground.')
DB(562, 'Ferns on Yellow', 'Stylized ferns in blue, pink and green lie on a yellow ground covered with rust squiggles.', fazy=True)
DB(568, 'Bands of Discs and Ladders', 'Bands of pink six-sided discs on yellow and white alternate with blue and white ladder shapes on black.', tags='geometric, bands, hexagons, ladders')
DB(569, 'Four Flowers with Ladder Stems', 'Four stylized red and pink flowers stand on brown ladder-shaped stems against yellow.', fazy=True)

# French gouache designs "for wallpaper and textiles", 19th century
D.update(shelf=['Pattern', 'Wallpaper'], kind='wallpaper design, textile design, pattern, gouache, design drawing, natural history, surface design')
_fn = [0]
def FR(n, title, see, extra='', exev=None, tags=''):
    fact = ('It is a French design for wallpaper or printed cloth, painted in gouache.', 'The sheet was painted in gouache in France in the 19th century, as a pattern for wallpaper or textiles.')[_fn[0] % 2]; _fn[0] += 1
    E(n, title, 'Maker unknown', '19th century', 1850, 'Gouache on paper', tags or title.lower(), f'{see} {fact}' + (' ' + extra if extra else ''),
      [RX('Wallpaper and Textiles?|Textile or Wallpaper'), R('made in: France'), RX('gouache'), R('19th century')] + [R(x) for x in (exev or [])], sj='DB')

FR(694, 'Twenty-Two Insects', 'Twenty-two insects, among them beetles and dragonflies, are set out in a square outlined in black.', tags='insects, beetles, dragonflies, entomology')
FR(707, 'Wreath of Pink Blossoms on Dark Red', 'A wreath of pink blossoms and green leaves sits on dark red, with gold foliage and gold brushstrokes around it.', 'The record likens the gold strokes to Asian calligraphy.', ['resemble Asian calligraphy'], tags='wreath, blossoms, red, gold')
FR(711, 'Orchids and Six Birds', 'A forked branch carries orchids and tropical flowers, and six birds fly between its two arms.', tags='orchids, birds, tropical flowers')
FR(717, 'Flowers, Butterflies and Bees on Blue', 'Pink and white flowers on leafy branches sit low on a blue sheet, with four butterflies and two bees above.', 'Diamond-shaped guide lines in graphite still show.', ['Diamond-shaped guide lines in graphite are visible'], tags='butterflies, bees, flowers, blue')
FR(723, 'Two Birds among Branches', 'A red bird stands with one leg lifted while a blue and green bird flies downward among leafy branches.', tags='birds, branches')
FR(725, 'Four Birds in Flight', 'Four birds fly with wings spread: one blue-gray, one maroon, one white and one yellow.', tags='birds, flight')
FR(732, 'Blue Leaves on a Striped Ground', 'Blue leaves with yellow stems turn in different directions on pale blue and white stripes.', 'The graphite guide lines still show.', ['Guidelines in graphite are visible on the page'], tags='leaves, stripes, blue')
FR(735, 'Birds on a Cylinder among Flowers', 'Birds perch on and around a tilted cylinder among foliage and pink and yellow flowers, and one flies off to the upper left.', tags='birds, sparrows, foliage')
FR(738, 'Two Birds and a Frog', 'A yellow bird and a red bird face each other among branches with leaves and berries, and a frog sits in the lower left corner.', tags='birds, frog, berries')
FR(740, 'Seven Birds in Flight', 'Seven birds fly in different directions, among them a light blue one and a green one with long tail feathers.', tags='birds, hummingbirds, flight')
FR(749, 'Five Crested Bird Heads', "Five birds' heads and shoulders are shown in profile, four in a square and one above.", tags='birds, crests, heads')
FR(762, 'Beetles, Bees and Dragonflies on Stems', 'Four beetles and three bees crawl and fly around three leafy stems, with three dragonflies in the air.', tags='insects, beetles, bees, dragonflies')
FR(811, 'Butterflies and Moths', 'Butterflies and moths of many colors and sizes fly in all directions inside a square.', tags='butterflies, moths, insects')
