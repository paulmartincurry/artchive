# La Plante et ses applications ornementales (1896), published under Eugène Grasset's direction: only the plates signed by
# Maurice Pillard Verneuil (died 1942). Plates by Grasset's other students are held: several died after 1955 (see README).
D.clear(); D.update(region='France (Paris)', mr=EU, shelf=['Pattern', 'Ornament', 'Colour plates'], emo='Yearning',
    kind='art nouveau, grasset, pattern, ornament, design plate, pattern book, chromolithograph, plants, flowers, botanical, decorative art',
    rights="The plate is public domain: Maurice Pillard Verneuil, who signed it, died in 1942, Eugène Grasset in 1917, and the book was published in 1896. The scan, made from the INHA digital library's copy, is marked CC BY-SA 4.0 on Wikimedia Commons: credit Wikimedia Commons and share changed versions under the same license.",
    an="The plate is given to Verneuil by the Commons file name, which follows the INHA library's record, and by the signature box at its foot. The English name of the plant is the one printed under the plate.")
EG = 'Eugène Grasset'
GF = {
 1: ("Eugène Grasset published the book in 1896 with designs prepared by his students.", [W(EG, 'In 1896 he published a dissertation on the use of plants in designs, that featured images of designs prepared by his students.')]),
 2: ("Grasset taught design at the École Guérin in Paris from 1890 to 1903.", [W(EG, 'Grasset taught design at the École Guérin from 1890 to 1903')]),
 3: ("The book has 72 color plates covering 24 plants.", [R('It comprises 72 color plates showcasing diverse plant motifs.'), R('Each of the 24 depicted plant species')]),
 4: ("Each plant gets three plates: one drawn from nature, then two of ornament made from it.", [R('Each of the 24 depicted plant species includes a botanical illustration, followed by two ornamental interpretations.')]),
 5: ("Verneuil learned his trade from Grasset, under whose direction the book was made.", [W(MV, 'Maurice Pillard Verneuil learned his trade from the Swiss designer Eugène Grasset.'), R('sous la direction de M. Eugène Grasset')]),
 6: ("The book was the joint work of Grasset's students.", [R("The book was a collaborative effort of Grasset's students")]),
 7: ("Grasset, who directed the book, was born in Lausanne in 1845.", [W(EG, 'Grasset was born in Lausanne, Switzerland on 25 May 1845.'), R('sous la direction de M. Eugène Grasset')]),
}
def GP(n, plant, kindt, pl, tags, see, mid, f, **ov):
    note = see + (' ' + mid if mid else '') + ' ' + GF[f][0]
    E(n, f"{plant}, {kindt}, Plate {pl} (La Plante et ses applications ornementales)", MV, '1896', 1896, 'Chromolithograph', 'verneuil, grasset, la plante, art nouveau, ' + tags, note, [R('date=1896')] + GF[f][1], **ov)
ST = 'Study from Nature'; OR = 'Ornament'
GP(511, 'Iris', ST, 1, 'iris, purple, flower study, botanical', "Purple irises are drawn from the side, from above and in bud, with a small round view of a clump growing.", "It is the first plate in the book.", 1)
GP(512, 'Iris', OR, 2, 'iris, pattern, yellow, purple, brown, border, frieze', "Purple irises on a bright yellow panel stand beside a brown repeat of stylized iris heads. A frieze of blue iris plants runs along the foot.", "", 4)
GP(514, 'Poppy', ST, 4, 'poppy, white poppy, seed head, flower study, botanical', "Pale poppies are shown in bud, in full flower and as seed heads, with one tall stem and its toothed leaves.", "", 2)
GP(515, 'Poppy', OR, 5, 'poppy, orange, pattern, border, dark ground, wallpaper', "Orange poppies crowd a dark green panel. Borders of pale yellow poppies and of poppy seed heads run above and beside it.", "", 3)
GP(517, 'Water Lily', ST, 7, 'water lily, nenuphar, lily pad, flower study, botanical, pond', "White water lilies, red-tipped buds and broad green pads fill the sheet, with a small view of a lily pond at the center.", "", 5)
GP(518, 'Water Lily', OR, 8, 'water lily, pattern, pale blue, lily pads, border, tiles', "White water lilies and pale blue-green pads repeat across the main panel. A border of lilies on brown turns the corner above it, and dark red buds run down the left.", "", 6)
GP(521, 'Columbine', OR, 11, 'columbine, aquilegia, vase, pattern, pink, blue, border', "A yellow vase painted with columbines stands in front of a pink leaf pattern. A frieze of yellow columbines on blue runs above, and a blue panel of the flowers at the right.", "", 7)
GP(524, 'Gourd', ST, 13, 'gourd, vine, white flowers, tendrils, plant study, botanical', "A gourd vine trails across the sheet with heart-shaped leaves, white flowers, curling tendrils and one green bottle-shaped fruit.", "", 4)
GP(526, 'Gourd', OR, 14, 'gourd, pattern, orange, green leaves, border, dark ground', "Orange gourds hang among green leaves and small white flowers on a dark ground. Borders of gourds in blue and orange frame the panel on three sides.", "", 1)
GP(530, 'Crown Imperial', ST, 16, 'crown imperial, fritillaria, orange flower, plant study, botanical', "A crown imperial rises on a dark stem, its orange bells hanging under a tuft of leaves. Single flowers are drawn beside it, one seen from below.", "", 3)
GP(532, 'Crown Imperial', OR, 17, 'crown imperial, pattern, blue, orange, repeat, plate design', "Blue-green tufts over orange bells repeat on a dark green ground. A quarter of a round design with one orange flower sits at the lower left.", "", 2)
GP(541, 'Arrowhead', OR, 26, 'arrowhead, sagittaria, water plant, pattern, lace, yellow, brown', "Arrow-shaped leaves and yellow flowers repeat over brown rippling lines. Above them, the white flowers are worked into a pattern like black lace.", "", 6)
GP(543, 'Jonquil', ST, 28, 'jonquil, daffodil, narcissus, yellow, flower study, botanical', "Yellow jonquils are drawn from the front, the side and behind, some still wrapped in their papery sheaths.", "", 5)
GP(544, 'Jonquil', OR, 29, 'jonquil, daffodil, pattern, pale flowers, brown, green, border', "Pale jonquils bend in pairs on curling green stems over a brown ground. Yellow flowers fill the borders above, below and at the right.", "", 7)
GP(549, 'Snowdrop', OR, 32, 'snowdrop, pattern, dark green, white flowers, border, dark red', "Small white snowdrops nod on winding stems all over a dark green panel. A dark red border below repeats the flower between upright leaves.", "", 4)
GP(558, 'Nasturtium', ST, 40, 'nasturtium, orange flower, round leaves, plant study, botanical', "Orange and red nasturtium flowers twist on thin stems among round green leaves.", "", 1)
GP(559, 'Nasturtium', OR, 41, 'nasturtium, pattern, yellow, green, round leaves, border, stained glass', "Round nasturtium leaves overlap on the right with orange flowers between them. On the left, yellow flowers are set inside heavy dark outlines.", "", 3)
GP(561, 'Dandelion', ST, 43, 'dandelion, seed head, clock, yellow flower, plant study, botanical', "A whole dandelion plant is drawn with its toothed leaves, yellow flowers and one round white seed head. Loose buds, flowers and a single leaf are set around it.", "", 2)
GP(562, 'Dandelion', OR, 44, 'dandelion, pattern, seed heads, yellow, orange, blue, border', "Yellow dandelions and jagged leaves cover a blue-green panel. Above it, round seed heads repeat on yellow and on orange.", "", 6)
GP(564, 'Wisteria', ST, 46, 'wisteria, purple, hanging flowers, plant study, botanical', "Wisteria hangs in long purple clusters from a branch with pale green leaves. Loose petals and a curling shoot are drawn below.", "", 5)
GP(565, 'Wisteria', OR, 47, 'wisteria, pattern, purple, yellow leaves, black, pale blue', "Purple wisteria and yellow-green leaves cover a black panel. A pale blue panel below repeats the hanging clusters in white and yellow.", "", 7)
GP(574, 'Monkshood', OR, 56, 'monkshood, aconite, pattern, blue, black, mauve, border', "Cream monkshood flowers climb a blue panel on the left. On the right, mauve flowers and spiky green leaves stand out on black, over a dark red border.", "", 4)
GP(576, 'Thistle', ST, 58, 'thistle, spiky leaves, seed, plant study, botanical', "A tall thistle is drawn with its spiny leaves and purple heads, beside one large flower head seen from above. A few seeds drift at the top.", "", 1)
GP(577, 'Thistle', OR, 59, 'thistle, pattern, brown, pink, capital, column, border', "Pink thistle heads and curling leaves repeat on a dark brown ground. A column capital carved with thistle leaves stands at the lower left.", "", 3)
GP(583, 'Buttercup', OR, 65, 'buttercup, pattern, yellow, diagonal, vase, pale blue', "Three patterns of buttercups are cut by slanting bands: pale flowers on cream, a dark green band of leaves, and yellow flowers on blue. A pale vase stands at the lower right.", "", 2)
GP(585, 'Wild Rose', ST, 67, 'wild rose, dog rose, rose hips, thorns, plant study, botanical', "A branch of wild rose carries pale pink flowers, buds and bright red hips on thorny stems.", "", 6)
GP(586, 'Wild Rose', OR, 68, 'wild rose, pattern, pink, green, plate design, border', "Flat pink roses with five petals repeat on dark green leaves. Part of a round design in pale green cuts into the lower right corner.", "", 5)
GP(589, 'Chrysanthemum', ST, 70, 'chrysanthemum, yellow, orange, red, flower study, botanical', "Chrysanthemums in yellow, orange and red are drawn on leafy stems.", "", 7)
