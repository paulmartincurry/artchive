# Austrian wall and wallpaper designs, wallpapers, and single pieces.
D.clear(); D.update(region='Austria', mr=EU, mm='Drawing & Watercolour', mg='Drawing & Watercolour', shelf=['Wallpaper', 'Pattern'],
                    kind='wallpaper design, wall decoration, interior design, biedermeier, pattern, gouache, design drawing')
def AU(n, title, dl, y, see, fact, evs, **ov):
    E(n, title, 'Maker unknown', dl, y, ov.pop('med', 'Gouache and graphite on paper'), ov.pop('tags', title.lower()), f'{see} {fact}', [R('made in: Austria')] + evs, **ov)
_W1 = 'It is an Austrian design for a wallpaper, painted in gouache. The dado at the foot and the entablature at the top show how the paper would sit on a wall.'
_W2 = 'The sheet is an Austrian wallpaper design in gouache over graphite. It shows the paper between a dado below and an entablature above.'
_E1 = [R('Wallpaper Design'), RX('gouache'), RX('dado'), RX('entablature')]
_P1 = 'It is an Austrian design for the painted decoration of a wall, in gouache.'
_EP = [RX('Painted (Wall )?Decoration'), RX('gouache')]
AU(759, 'Wallpaper Design: Garden Seen through an Alcove', '1820–25', 1822, 'An arched opening in a wall looks onto a garden in flower.', 'It is an Austrian wallpaper design, painted in gouache over graphite between 1820 and 1825.', [R('Wallpaper Design'), RX('gouache'), R('1820–25')], tags='garden, arch, alcove, trompe l\'oeil')
AU(764, 'Wallpaper Design with Green Circles and Flower Stripes', '1840–60', 1850, 'Broad stripes of stacked flower motifs alternate with narrow stripes of green circles.', 'It is an Austrian wallpaper design in watercolor and gouache. The motif is drawn again at a bigger scale below.', [R('Wallpaper Design'), RX('gouache'), R('The motif is shown in a bigger scale below')], med='Watercolor, gouache and graphite on paper')
AU(766, 'Wallpaper Design with Flower Bunches under Palmettes', '1840–60', 1850, 'Bunches of blossoms and leaves under palmettes are staggered across the wall, below a frieze of palmettes.', _W1, _E1)
AU(767, 'Wallpaper Design with Waved Blue Stems', '1840–60', 1850, 'Stems with blue petals wave up the wall, with boughs of leaves and red seeds between them.', _W2, _E1)
AU(768, 'Wallpaper Design with Rows of Plant Candelabra', '1840–60', 1850, 'One plant motif, stacked into columns, covers the wall in staggered rows of alternating colors.', _W1, _E1)
AU(777, 'Wallpaper Design with a Blue Arcade and Torches', '1825–35', 1830, 'Pilaster strips carry an arcade over pale blue panels, decorated with palmettes and lighted torches.', _W2, _E1)
AU(783, 'Wallpaper Design with Green Panel and Vine Garland', '1840–60', 1850, 'Two kinds of flower column alternate up a green wall, under a garland of brown vine leaves.', _W1, _E1)
AU(790, 'Wallpaper Design with Green Checks', '1830–50', 1840, 'A checkered wall in green shows two different fillings for its squares, under a scrolling vine.', _W2 + ' The designer drew alternatives side by side.', _E1 + [RX('alternative decorations')], med='Gouache, watercolor and graphite on paper')
AU(797, 'Wallpaper Design with Plant Columns on Yellow', '1840–60', 1850, 'White and brown columns of plants alternate on a yellow wall.', _W1, _E1)
AU(815, 'Design for a Painted Wall with Yellow Curtains', '1825–40', 1832, 'Three pilaster strips topped with perched eagles carry flower festoons, and yellow curtains hang in the two panels between them.', _P1, _EP, med='Gouache, watercolor and graphite on paper')
AU(819, 'Design for a Painted Wall with Green Panels', '1830–50', 1840, 'Three pilasters hold up a frieze with four half-round pictures of flowers in vessels, and the wall panels between them are green.', _P1 + ' The museum dates it between 1830 and 1850.', _EP + [R('1830–50')], med='Gouache, watercolor and graphite on paper')
AU(823, 'Design for the Painted Walls and Ceiling of a Room', 'ca. 1830', 1830, 'A short wall hung with a red damask pattern between pillars meets a ceiling painted with a framed view of the sky.', 'It is an Austrian design for painting a room, in gouache and watercolor. The damask is imaginary, the record notes: painted, not hung.', [RX('Painted Decoration'), RX('gouache'), R('imaginary damask cover')], med='Gouache and watercolor on wove paper', tags='room, ceiling, sky, damask, interior')
AU(824, 'Design for a Painted Wall, White on Blue', '1835–50', 1842, 'Ribbons of petals wind up a blue wall in white, enclosing wreaths and rosettes.', _P1 + ' A dado runs along the foot and a frieze with hanging wreaths along the top.', _EP + [R('a frieze with wreaths hanging around a molding')], med='Gouache and watercolor on paper')
AU(830, 'Design for a Painted Wall with Blue Lozenges', '1835–50', 1842, 'White flower boughs form curved lozenges on blue, with dark leaf boughs forming smaller lozenges inside them.', _P1 + ' The designer offered alternatives for the petals inside.', _EP + [R('alternative suggestions were made')])
AU(833, 'Design for a Painted Wall in Ochre and White', '1835–40', 1837, 'Rows of large petals alternate with staggered petal rosettes in ochre and white, under a green and purple garland.', _P1 + ' A gray strip at the foot stands for the dado.', _EP + [R('a gray strip indicates a dado')], med='Watercolor, gouache and graphite on wove paper')
AU(431, 'Textile Design: Woven Border with Arcade and Carnations', 'mid-19th century', 1850, 'An arcade runs along the top and a scrolling carnation vine along the bottom, with two flower-filled medallions between.', 'It is an Austrian design for a woven border, painted in gouache on two sheets of paper. The record calls the design South Asian inspired.', [R('Woven Border'), R('on two sheets of paper'), R('South-Asian inspired')], med='Gouache on two sheets of paper', shelf=['Pattern', 'Ornament'], kind='textile design, woven border, pattern, gouache')

# Wallpapers
D.clear(); D.update(region='France', mr=EU, mm='Print & Woodcut', mg='Print', shelf=['Wallpaper', 'Pattern'], kind='wallpaper, sidewall, pattern, interior, printed paper, surface design')
def O(n, title, artist, dl, y, medium, tags, note, evs, **ov): E(n, title, artist, dl, y, medium, tags, note, [R(x) if isinstance(x, str) else x for x in evs], **ov)
O(9, 'Patriotic Wallpaper with Flags and Eagles', 'W. Campbell & Co.', '1890–1900', 1895, 'Machine-printed paper, ribbed', 'american flag, eagle, patriotic, rope, stars and stripes',
  'An American flag hangs among rope swags and ribbons, with an eagle wearing a star medal, above a band of diamond trellis. W. Campbell & Co. of Hackensack, New Jersey, machine-printed it on ribbed paper. The maker\'s name is printed in the selvedge.',
  ['Manufacturer: W. Campbell & Co.', 'made in: Hackensack, New Jersey, USA', 'Machine-printed paper, ribbed', 'Printed on sidewall right selvedge: W. Campbell and Co.'], region='USA (Hackensack, New Jersey)', mr=AM, sj='RW')
O(16, 'Wallpaper with a Vase of Flowers on a Trellis', 'Maker unknown', '1805–25', 1815, 'Block-printed on handmade paper', 'vase, bouquet, trellis, blue, empire',
  'A vase holding a bouquet stands on a trellis of small stylized flowers, in green, blue and white on light blue. It was block-printed in France on handmade paper.',
  ['Block-printed on handmade paper', 'made in: France', 'Sidewall containing a vase with bouquet'])
O(28, 'Wallpaper and Frieze with Flowers and Grasses on Gold', 'Maker unknown', '1879–1887', 1883, 'Machine-printed paper, embossed ground', 'flowers, grasses, gold, aesthetic movement, frieze',
  'Flowers and grasses in browns, pinks and blues are printed on an embossed gold ground, with a brick-like band under the frieze. It was machine-printed in the United States. The museum gives the maker as the American Wall Paper Manufacturers\' Association, 1879 to 1887.',
  ["Manufacturer: American Wall Paper Manufacturers' Association, 1879–1887", 'made in: USA', 'band of brick-like pattern below', 'embossed gold ground'], region='USA', mr=AM)
O(32, 'Wallpaper with Trails of Red Roses', 'Standard Wall-Paper Company', '1905–1915', 1910, 'Machine-printed paper, liquid mica', 'roses, thorns, floral, mica',
  'Trails of red roses with green leaves and thorns run over an off-white ground. A second pattern of scrollwork is printed in liquid mica. The Standard Wall-Paper Company of Sandy Hill, New York, machine-printed it.',
  ['Standard Wall-Paper Company, Sandy Hill, New York', 'There is a secondary pattern of scrollwork printed in mica.', 'Machine-printed paper, liquid mica'], region='USA (Sandy Hill, New York)', mr=AM)
O(33, 'Drapery Wallpaper in Pink on Teal', 'Maker unknown', '1800–1825', 1812, 'Block-printed on joined sheets of handmade paper', 'drapery, swags, empire, teal, pink',
  'Folds of drapery are printed in pink and mauve with black on a teal ground. It was block-printed in France on joined sheets of handmade paper.',
  ['Drapery pattern, printed in pink/mauve with black on teal ground.', 'Block-printed on joined sheets of handmade paper', 'made in: France'])
O(36, 'Wallpaper with a Landscape Frieze of Trees and Irises', 'M.H. Birge & Sons Co.', '1903–1904', 1903, 'Machine-printed paper', 'landscape frieze, trees, iris, grass, arts and crafts',
  'A frieze of trees against a clouded blue sky, with water and purple irises in front, sits above a wall of tall grass. M.H. Birge & Sons of Buffalo, New York, machine-printed it. The firm\'s name is printed in the margin.',
  ['Manufacturer: M.H. Birge & Sons Co.', 'made in: Buffalo, New York, USA', 'Printed in margin: A) MH BIRGE & SONS CO. USA 3194'], region='USA (Buffalo, New York)', mr=AM)
O(57, 'Stamped Leather Wall Hanging with Foliage', 'Maker unknown', 'ca. 1700', 1700, 'Leather, stamped, silvered, painted', 'gilt leather, wall hanging, foliage, baroque, dutch',
  'Large leaves in red, white and green curl over a diapered metallic ground. It is a wall covering of leather, stamped, silvered and painted, made in Holland about 1700. The record describes the ground as varnished silver.',
  ['Leather, stamped, silvered, painted', 'Place: Holland', 'ca. 1700', 'Field diapered, varnished silver, foliage in red, white and green.'], region='Netherlands', mm='Craft & Object', mg='Craft & Object', kind='gilt leather, wall covering, sidewall, pattern, interior')
O(805, 'Wallpaper Study with Cut-Out Birds', 'Maker unknown', '1755–65', 1760, 'Block-printed paper, appliqué', 'birds, cockatoo, parrot, dragonfly, cut-outs, collage, rococo',
  'Cut-out prints of a cockatoo, a parrot, other birds and a dragonfly are pasted on a plain sheet. The birds were block-printed. The record takes the sheet for a study for a wallpaper in the Louis XV manner.',
  ['Block-printed, paper applique', 'what appears to be a study for a wallpaper design in the Louis XV manner', 'made in: France'], sj='DB')
O(730, 'Wallpaper Design: Birds on Stands', 'Maker unknown', 'ca. 1730', 1730, 'Pen and brown ink on laid paper', 'birds, perches, branches, repeat',
  'Eight birds on perches, each framed by arched branches, stand in four staggered rows. It is a French wallpaper design in pen and brown ink on laid paper, from about 1730.',
  ['Design for Wallpaper: Birds on Stands', 'Pen and brown ink on laid paper', 'ca. 1730', 'made in: France'], mm='Drawing & Watercolour', mg='Drawing & Watercolour', sj='DB')
O(746, 'Wallpaper Frieze with Children Dancing and Playing Marbles', 'Maker unknown', '1780–1800', 1790, 'Pen and ink, gouache on paper', 'children, dancing, marbles, frieze, trees',
  'Three girls and a boy dance and two boys play marbles among trees, above a band of rail and garland. It is a design for a wallpaper frieze, in ink and gouache.',
  ['Design for Wallpaper Frieze', 'group of three girls and boy, dancing, and two boys playing marbles', RX('Pen and ink, brush and gouache')], mm='Drawing & Watercolour', mg='Drawing & Watercolour', an='The record gives the place as France and USA; France is used for the region.')
O(774, 'Wallpaper Design with Grisaille Landscapes and Floral Arabesques', 'Maker unknown', '1795', 1795, 'Tempera and graphite on laid paper', 'grisaille, landscape vignettes, arabesque, directoire, flowers',
  'Small landscapes in gray tones are set among large flower arabesques on pale blue. The museum dates it 1795, in the Directoire period. Its record says the design is probably from Pignet et Cie.',
  ['Landscape vignettes in grisaille are combined with large floral arabesques.', 'Design for wall-paper of the Directoire period', 'Probably from Pignet et Cie'], mm='Drawing & Watercolour', mg='Drawing & Watercolour')
O(816, 'Wallpaper Frieze with Thorned Boughs', 'Maker unknown', '1810–30', 1820, 'Orange and greenish-black gouache on paper', 'frieze, rinceau, thorns, rosettes, empire',
  'Boughs with leaves and thorns curl into S shapes with blossoms in the hollows, above a band of rosettes and a band of fantastical flowers. It is a design for a wallpaper frieze, painted in orange and greenish-black gouache.',
  ['Design for a wallpaper frieze', 'Brush and orange, greenish-black gouache on paper', 'Upper one shows rosettes'], mm='Drawing & Watercolour', mg='Drawing & Watercolour', shelf=['Wallpaper', 'Ornament'], an='The record gives the place as France and USA; France is used for the region.')

# Textile designs and prints
D.update(mm='Drawing & Watercolour', mg='Drawing & Watercolour', shelf=['Pattern'], kind='textile design, pattern, surface design, design drawing')
O(424, 'The Boar Hunt (La Course au Sanglier), Cartoon for Printed Cotton', 'Claude-Louis Desrais', '1785', 1785, 'Pen and black ink with gray washes on paper', 'hunt, boar, hounds, horsemen, toile, cotton printing',
  'Hunters on horseback and on foot, with spears and hounds, close on a wild boar; elsewhere four hounds cross a stream. Claude-Louis Desrais drew it in pen and gray wash in 1785 as a pattern for printed cotton. The manufacturer was Lafosse, Lionnet et Médard. It survives in fragments.',
  ['Artist: Claude-Louis Desrais, French, 1746–1816', 'Manufacturer: Lafosse, Lionnet et Médard', 'Fragments of an incomplete cartoon for cotton printing', 'Pen and black ink with gray washes on paper'], region='France (Montpellier)', sj='BD')
O(455, 'Textile Design with Dahlia-like Blooms on Spiraling Stems', 'Maker unknown', '1780–1815', 1800, 'White on glazed paper', 'dahlia, spiral stems, ferns, white on blue, floral',
  'Large dahlia-like blooms on spiraling stems, with fern-like leaves, are painted in white; a border of spade-shaped leaves runs up the left. It is a French textile design in white on glazed paper.',
  ['White on glazed paper', 'Large dahlia-like blooms on spiralling stems', 'made in: France'])
O(458, 'Design for a Rug, Lower Right Corner', 'Maker unknown', 'ca. 1905', 1905, 'Pen and ink, watercolor on paper', 'rug, carpet, oriental style, border, stylized flowers',
  'The lower right corner of a rug shows a central field and borders filled with stylized flowers. An unnamed student at the Cooper Union Art School drew it in pen, ink and watercolor. The museum dates it about 1905, with a question mark.',
  ['Artist: Unknown', 'Student at: Cooper Union Art School', 'about 1905 (?)', 'Pen and ink, watercolor on paper'], region='USA (New York)', mr=AM)
_KS = ' The museum titles it Kashmir Design. It is a woodcut on paper, made in France about 1875.'
_KE = ['Kashmir Design', 'Woodcut on paper', 'ca. 1875', 'made in: France']
O(475, 'Kashmir Design with Bands of Semicircles', 'Maker unknown', 'ca. 1875', 1875, 'Woodcut on paper', 'kashmir, paisley, shawl pattern, bands, floral',
  'Bands of semicircles and squares filled with blue, red, white and yellow flowers cross a black ground of diagonal stripes.' + _KS, _KE, mm='Print & Woodcut', mg='Print')
O(476, 'Kashmir Design with Vines', 'Maker unknown', 'ca. 1875', 1875, 'Woodcut on paper', 'kashmir, vines, small flowers, shawl pattern',
  'Green and brown vines filled with small flowers wind over a white ground patterned in red, blue, green and yellow.' + _KS, _KE, mm='Print & Woodcut', mg='Print')
O(583, 'Kashmir Design with Scalloped Cartouches', 'Maker unknown', 'ca. 1875', 1875, 'Woodcut on paper', 'kashmir, cartouches, gold borders, floral',
  'Flower arrangements sit inside scalloped cartouches set in squares, framed by gold foliage borders.' + _KS, _KE, mm='Print & Woodcut', mg='Print')
O(477, 'Textile Design with Orange Blossoms, Vines and a Bird', 'Maker unknown', '18th century', 1750, 'Block print on laid paper', 'orange, blossoms, vines, bird, dots, indienne',
  'Stylized orange and black blossoms and twining vines cover a ground of orange and black dots, with a bird at the upper right. It is a French block print on laid paper, a design for a printed textile.',
  ['Design for Printed Textile', 'Block print on laid paper', 'made in: France', 'a bird in upper right'], mm='Print & Woodcut', mg='Print')
O(505, 'Cartoon for a Carpet with Roses on Red', 'Maker unknown', 'ca. 1848', 1848, 'Gouache on heavy woven paper', 'carpet, roses, scrolls, cartouche, rococo revival',
  'A spray of roses and other flowers lies on red inside leafy scrolls, with blue and green grounds beyond. It is part of a large repeat, painted in gouache for a woven carpet. Two more sheets in the museum continue it.',
  ['Cartoon for a Woven Carpet', 'Part of a large repeat showing a spray of roses and other flowers on a red ground', 'Continuation of repeat on 1954-23-11 and -13.'])
O(658, 'Design for a Paisley Shawl', 'Maker unknown', 'ca. 1840', 1840, 'Watercolor on paper', 'paisley, shawl, boteh, cones, scotland',
  'Leaf-like forms in a half circle and shaped panels hold paisley cones in dark blue, light blue, brown and maroon. It is a Scottish design in watercolor for a machine-woven shawl, from about 1840.',
  ['Design for Machine-Woven Shawl', 'made in: Scotland', 'ca. 1840', 'Brush and watercolor on paper'], region='Scotland')
O(581, 'Proof for a Printed Textile with a River Bridge', 'Maker unknown', '1800–1820', 1810, 'Color woodblock on paper', 'bridge, river, boats, floral frame, picotage',
  'Flower forms frame a small scene of a bridge over a river, with boats and buildings at the left. It is a color woodblock proof on paper. The stippled background is called picotage.',
  ['Proof of Design for a Printed Textile', 'Colored woodblock on paper', 'Background is stippled (picotage).'], mm='Print & Woodcut', mg='Print')
_LT = ' It is a textile design in gouache on cream paper, from the late 19th century.'
_LE = ['late 19th century', RX('gouache'), RX('textile designs'), RX('cream paper')]
_LA = 'The record gives the place as France and USA; France is used for the region. The museum\'s title is simply Drawing.'
O(584, 'Textile Design with Large Roses in Fuchsia', 'Maker unknown', 'late 19th century', 1885, 'Gouache on cream paper', 'roses, fuchsia, oval, floral',
  'Large roses in deep fuchsia are gathered into an oval.' + _LT, _LE + ['Large roses in oval shape, all in deep fuchsia.'], an=_LA)
O(586, 'Textile Design with Red and Orange Flowers on Black', 'Maker unknown', 'late 19th century', 1885, 'Gouache and graphite on cream paper', 'flowers, vines, black ground, floral',
  'Red and orange flowers with white highlights climb green vines on black.' + _LT, _LE + ['Red and orange flowers with white highlights on green vines on black ground.'], an=_LA)
O(610, 'Textile Design with a Red Shape and Black Scrollwork', 'Maker unknown', 'late 19th century', 1885, 'Gouache on cream paper', 'scrollwork, rinceaux, fleur-de-lys, green',
  'A large red shape is ringed with fine black scrollwork, among stylized flowers in red, blue, green and cream on green.' + _LT, _LE + ['Large red abstract shape surrounded by delicate black rinceaux patterning'], an=_LA)
O(613, 'Textile Design with Pink Blossoms on Red Zigzags', 'Maker unknown', 'late 19th century', 1885, 'Gouache and graphite on cream paper', 'blossoms, zigzag, red, cloud band',
  'Pink stylized blossoms sit on curving zigzag lines over red, with a band of blossoms in a cloud shape below.' + _LT, _LE + ['Allover design of pink stylized blossoms on curved zigzagged vertical lines on red ground.'], an=_LA)
O(605, 'Design for a Printed Fabric with Decorated Tulips', 'Maker unknown', '1820–40', 1830, 'Pen and ink, gouache on paper', 'tulip, olive, dotted boughs, floral',
  'A tulip filled with small flower patterns lies among black dotted boughs on a light olive ground. The tulips were meant to be staggered in alternate rows. It is a French design in ink and gouache for a printed fabric.',
  ['Tulips are to be staggered in alternate horizontal rows.', 'Design for a Printed Fabric', 'made in: France', 'Pen and ink, brush and gouache on paper'])
O(607, 'Repeat of Stylized Tulips', 'Maker unknown', 'ca. 1700', 1700, 'Woodblock and black ink on paper', 'tulip, repeat, black and white, block print',
  'A stylized tulip repeats with a small twig and a single blossom, in black on white. Three full repeats run up the middle. It is a French woodblock print in black ink, from about 1700.',
  ['Woodblock and black ink on paper', 'Three complete vertical repeats shown in the center.', 'ca. 1700', 'made in: France'], mm='Print & Woodcut', mg='Print')
_BW1 = W('Berlin wool work', "is a style of embroidery similar to today's needlepoint that was particularly popular in Europe and America from 1804 to 1875.")
_BW2 = W('Berlin wool work', 'It is typically executed with wool yarn on canvas,')
D.update(region='Germany (Berlin)', kind='berlin wool work, needlepoint pattern, embroidery chart, cross stitch, pixel, grid, pattern')
O(619, 'Acanthus Scroll for Berlin Wool Work', 'L. W. Wittich', 'ca. 1860', 1860, 'Gouache on pre-printed squared paper', 'acanthus, scroll, embroidery pattern',
  'An acanthus leaf scroll in yellow, blue and rose is painted square by square on gridded paper. L. W. Wittich of Berlin issued it as a pattern for wool work. Berlin wool work is embroidery like needlepoint, popular in Europe and America from 1804 to 1875.',
  ['L. W. Wittich, Berlin, Germany', 'Design for wool-work on squared paper.', _BW1], shelf=['Pattern', 'Ornament'])
O(621, "Stag's Head for Berlin Wool Work", 'Thomas Wilhelm Meister', 'ca. 1850', 1850, 'Gouache on pre-printed squared paper', 'stag, deer, antlers, embroidery pattern',
  "A stag's head, turned half to the left, is painted square by square on gridded paper. The record names Thomas Wilhelm Meister as its maker. Berlin wool work was usually stitched in wool yarn on canvas.",
  ['Thomas Wilhelm Meister', 'A stag’s head, facing half-left.', 'Brush and gouache on pre-printed squared paper', _BW2], region='Germany', sj='DB')
O(656, 'Hunting Dog for Berlin Wool Work', 'Heinrich Kuehn', 'ca. 1879', 1879, 'Gouache and etching on blue wove paper', 'dog, hound, embroidery pattern',
  'A dog facing left is painted square by square on a printed grid. Heinrich Kuehn of Berlin issued it about 1879. Berlin wool work is embroidery like needlepoint, popular in Europe and America from 1804 to 1875.',
  ['Heinrich Kuehn, Berlin', 'Design on squared paper for Berlin wool work; a dog facing left', 'ca. 1879', _BW1], sj='DB')
O(661, 'Lambrequin with Tassels for Berlin Wool Work', 'Hertz and Wegener', 'ca. 1860', 1860, 'Gouache on pre-printed squared paper', 'lambrequin, tassels, valance, embroidery pattern',
  'A lambrequin with tassels and flower motifs is painted square by square on gridded paper. Hertz and Wegener of Berlin issued it as design number 3400. Berlin wool work was usually stitched in wool yarn on canvas.',
  ['Hertz and Wegener', 'Design for a lambrequin with tassels in wool work, number 3400', _BW2], shelf=['Pattern', 'Ornament'])
D.update(region='France', kind='textile design, pattern, surface design, design drawing')
_PZ = ' It is a French design for a woven paisley, in gouache on oiled translucent paper, from 1825 to 1840.'
_PE = ['Design for Woven Paisley', 'made in: France', '1825–40', RX('gouache.* on brown oiled translucent paper')]
O(640, 'Paisley Cone with a Flower Bough', 'Maker unknown', '1825–40', 1832, 'Orange-pink gouache on brown oiled translucent paper', 'paisley, boteh, cone, shawl',
  'A small cone holding a flower bough sits inside a larger one that curls the other way, its field dotted and its edges lined with leaves.' + _PZ, _PE)
O(652, 'Paisley Cone with Flowers and Dotted Bands', 'Maker unknown', '1825–40', 1832, 'Gouache and graphite on brown oiled translucent paper', 'paisley, boteh, cone, shawl',
  'A small cone of slanting dotted bands sits inside a larger cone filled with flowers and leaves.' + _PZ, _PE)
O(648, 'Trial Proof for a Flower Chintz', 'Maker unknown', '1790–1800', 1795, 'Woodcut in colored inks on paper', 'chintz, tulips, morning glory, carnations, roses, acanthus',
  'Tulips, morning glories, carnations and roses wind among stylized acanthus leaves. It is a trial proof for a chintz, a woodcut printed in red, yellow, green, blue, lavender and dark brown.',
  ['Trial Proof for a Flower Chintz', 'Printed in red, yellow, green, blue, lavender, and dark brown.', RX('Woodcut in multicolored inks')], mm='Print & Woodcut', mg='Print')
_CR = W('Frederick Crace', 'was an English interior decorator who worked for George IV when Prince of Wales, for whom he created the chinoiserie interiors of the Brighton Pavilion.')
O(666, 'Window Drapery for the Royal Pavilion, Brighton', 'Frederick Crace', '1802', 1802, 'Watercolor on paper', 'drapery, curtains, swags, tassels, regency, royal pavilion, interior design',
  'Blue swags lined in yellow and hung with tassels fall from a valance in three tiers of red, blue and yellow. Frederick Crace drew it in watercolor in 1802 for the Royal Pavilion at Brighton. Measurements are marked in ink.',
  ['Frederick Crace, English, 1779–1859', 'Design for the Royal Pavilion, Brighton.', 'Indications of measurements in ink.', '1802', _CR], region='England (Brighton)', shelf=['Ornament'], kind='interior design, drapery design, regency, design drawing')
O(688, 'Floor Covering for the Royal Pavilion, Brighton', 'Frederick Crace', '1815–22', 1818, 'Watercolor and graphite on paper', 'rug, carpet, chinoiserie, regency, royal pavilion, fan shape',
  'A segment of a round rug is divided into fields that fan out from an oval center, with scrolling Chinese leaves and flowers. Frederick Crace designed it for the Royal Pavilion at Brighton. He made the pavilion\'s chinoiserie interiors for George IV when the king was Prince of Wales.',
  ['Frederick Crace, English, 1779–1859', 'Design for the Royal Pavilion, Brighton.', 'An allover scroll design of Chinese leaves and flowers', _CR], region='England (Brighton)', kind='interior design, carpet design, chinoiserie, regency, pattern, design drawing')
O(677, 'Point Paper (Mise-en-carte) for a Woven Silk with Lattice and Flowers', 'Claude Seraucourt', '1710–40', 1725, 'Watercolor and gouache over etching on laid paper', 'silk design, lyon, lattice, flowers, point paper, weaving draft',
  'A slanting lattice with flowers crosses rows of small flower twigs, with one large red flower and blue-green leaves at the left. Claude Seraucourt of Lyon painted it in watercolor and gouache over an etched grid. The French name for such a sheet is mise-en-carte.',
  ['Claude Seraucourt, 1677 – 1756', 'Point-paper (mise-en-carte), Design for Woven Silk', 'Watercolor and gouache over etching on white laid paper', 'Lyon, France'], region='France (Lyon)')
O(900, 'Furnishing Fabric with Flowering Branches', "Soehnée l'Aîné et Cie", 'ca. 1795', 1795, 'Cotton, block-printed on plain weave', 'chintz, indienne, flowering branches, chinoiserie, printed cotton',
  "Large flowering branches in the chinoiserie manner are printed in deep purple, red, green, blue and yellow on white. Soehnée l'Aîné et Cie of Munster, France, block-printed it on cotton about 1795 as a furnishing fabric.",
  ["Soehnée L'Aine et Cie", 'Munster, France', 'Furnishing fabric.', 'ca. 1795', RX('block printed on plain weave')], region='France (Munster)', mm='Diagram, Cyanotype & Textile', mg='Textile', kind='printed textile, furnishing fabric, pattern, chintz')
