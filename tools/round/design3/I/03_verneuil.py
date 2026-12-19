# Maurice Pillard Verneuil, L'animal dans la décoration (1897). Titles are the captions printed under each plate, as the Commons
# record transcribes and translates them.
D.clear(); D.update(region='France (Paris)', mr=EU, shelf=['Pattern', 'Ornament', 'Colour plates'], emo='Whimsy', sj='DB',
    kind='art nouveau, pattern, ornament, design plate, pattern book, chromolithograph, animals, decorative art')
MV = 'Maurice Pillard Verneuil'
VF = {
 1: ("Verneuil learned his trade from the Swiss designer Eugène Grasset.", [W(MV, 'Maurice Pillard Verneuil learned his trade from the Swiss designer Eugène Grasset.')]),
 2: ("Verneuil drew on Japanese art and on nature, the sea above all.", [W(MV, 'He was inspired by Japanese art and nature, particularly the sea.')]),
 3: ("Verneuil was born in Saint-Quentin in 1869 and was in his late twenties when the book came out.", [W(MV, 'He was born in Saint-Quentin, France.'), W(MV, 'Maurice Pillard Verneuil (29 April 1869 – 21 September 1942)')]),
 4: ("Verneuil became known for bold floral designs for tiles, wallpapers and furnishing fabrics.", [W(MV, 'his use of bold, floral designs in ceramic tiles, wallpapers and other furnishing textiles')]),
 5: ("Verneuil later trained other artists, the painter Amédée Ozenfant among them.", [W(MV, 'He trained many artists including Amédée Ozenfant.')]),
 6: ("After the First World War Verneuil moved to Switzerland, where he died in 1942.", [W(MV, 'After the First World War, he moved to Geneva'), W(MV, '21 September 1942')]),
 7: ("In 1923 Verneuil and his wife made a long journey to Cambodia, Indonesia and Japan.", [W(MV, 'a long voyage to the Far East, including visits to Cambodia, Indonesia, and Japan')]),
}
def V(n, en, fr, rx, tags, see, mid, f, **ov):
    raw = open(f'{HERE}/raw/{n}.txt', encoding='utf8').read()
    who = 'the Bibliothèques de Nancy' if 'Bibliothèques de Nancy' in raw else 'rawpixel'
    sa = 'cc-by-sa-4.0' in raw
    ov.setdefault('rights', f"The plate is public domain: Verneuil died in 1942 and the book was published in 1897. The scan is shared by {who} under " + ("CC BY-SA 4.0: credit rawpixel and share changed versions under the same license." if sa else f"CC BY 2.0: credit {who}."))
    note = see + (' ' + mid if mid else '') + ' ' + VF[f][0]
    E(n, f"{en} (L'animal dans la décoration)", MV, '1897', 1897, 'Chromolithograph', 'verneuil, animal in decoration, art nouveau, ' + tags, note, ([RX(rx), R('1897')] if rx else []) + VF[f][1], orig=fr, **ov)

V(370, 'Eagle and Oak, Macaws and Corn, Fish and Birds', 'Aigle et chêne, aras et maïs, bordures. Poissons et oiseaux, frise', r'Aigle et chêne, aras et maïs', 'eagle, oak, macaw, parrot, corn, fish, birds, border, frieze',
  "A pale eagle sits among oak leaves on the left and two blue macaws perch on ears of corn on the right. A frieze of fish, round trees and flying birds runs below.", "The caption calls the upright strips borders and the lower band a frieze.", 1)
V(371, 'Eagles', 'Aigles', r"Aigles'''''", 'eagles, birds of prey, branch, red leaves, bird study',
  "Three eagles are gathered on a bare branch with red leaves, one with its wings spread.", "It is one of the book's full-page animal studies, placed among the pattern plates.", 2)
V(372, 'Eagles and Oak, Wallpaper; Antelopes, Tigers, Cacti and Palms, Border', 'Aigles et chêne, papier peint. Antilopes, tigres, cactus et palmiers, bordure', r'Aigles et chêne, papier peint', 'eagle, oak leaves, wallpaper, antelope, tiger, palm, cactus, orange, green',
  "Orange eagles with spread wings hang head down among green oak leaves in a repeating pattern. In the border below, an antelope runs from a tiger between palms.", "The caption gives the eagle pattern as a wallpaper.", 4)
V(373, 'Cockatoos, Border; Dogs, Kids and Young Boars, Embossed and Gilded Leather', 'Cacatoès, bordure. Chiens, chevrettes et marcassins, cuir gaufré et doré', r'Cacatoès, bordure\. Chiens', 'cockatoo, dogs, goats, boars, embossed leather, gilded leather, red, trees',
  "A deep red panel is covered with dark, spreading trees, and small animals run along its foot. A border of white cockatoos runs down the left side.", "The caption gives the red panel as a design for embossed and gilded leather.", 5)
V(374, 'Cockatoos and Magnolia, Border; White Mice', 'Cacatoës et magnolia, bordure. Souris blanches', r'Cacatoës et magnolia', 'cockatoo, magnolia, white mice, border, birds, yellow crest',
  "White cockatoos with yellow crests spread their wings among pale magnolia flowers. Two narrow bands below repeat the birds and a row of white mice.", "", 3)
V(375, 'Carpocoris, Border; Eagles and Pigeons, Wallpaper; Shells and Seaweed, Border', 'Carpocoris, bordure. Aigles et pigeons, papier peint. Coquillages et algues, bordure', r'Carpocoris, bordure', 'eagle, pigeons, clouds, wallpaper, shells, seaweed, insects, yellow, blue',
  "Brown eagles dive through flocks of white pigeons across yellow clouds and slanting blue rain. A band of small insects runs above and a band of shells and seaweed below.", "The caption gives the main pattern as a wallpaper.", 2)
V(376, 'Stags', 'Cerfs', r"Cerfs'''''", 'stag, deer, birch trees, meadow, animal study',
  "A stag with wide antlers stands in a yellow meadow beside white birch trunks. A doe grazes behind him and two more deer wait among the trees.", "", 6)
V(377, 'Deer and Trees, Wallpaper; Squirrel, Birds and Mountain Ash, Border', 'Cerfs et arbres, papier peint. Écureuil oiseaux et sorbier, bordure', r'Cerfs et arbres, papier peint', 'deer, trees, autumn, wallpaper, squirrel, birds, rowan, red, gold',
  "White deer leap between round trees in red, gold and orange, like a wood in autumn. A red squirrel and white birds sit in the leafy border that turns the corner below.", "The caption gives the deer pattern as a wallpaper.", 1)
V(379, 'Bats and Poppies, Hanging; Butterflies and Bellflowers, Wallpaper', 'Chauves-souris et pavots, tenture. Papillons et campanules, papier peint', r'Chauves-souris et pavots, tenture', 'bats, poppies, wall hanging, butterflies, bellflowers, wallpaper, night, mauve',
  "Dark bats fly with wings spread over pale mauve poppies. A narrower panel on the right sets butterflies and bellflowers on yellow.", "The caption gives the bats as a wall hanging and the butterflies as a wallpaper.", 7)
V(382, 'Doves and Lilies, Printed Fabric', 'Colombes et lis, étoffe imprimée', r'Colombes et lis, étoffe imprimée', 'doves, lilies, printed fabric, textile, white birds, olive green',
  "White doves fly in every direction over a ground of pale lilies and olive leaves.", "The caption gives it as a design for a printed fabric.", 4)
V(384, 'Roosters and Hens', 'Coqs et poules', r'Coqs et poules', 'rooster, hens, chickens, farmyard, bird study',
  "A dark rooster with a red comb faces a white one in front of a stone wall. A white hen and a brown hen stand beside them.", "", 5)
V(387, 'Crows, Stenciled Border; Cicadas and Thistles, Printed Fabric', 'Corbeaux, bordure au pochoir; cigales et chardons, étoffe imprimée', r'Corbeaux, bordure au pochoir', 'crows, stencil, cicadas, thistles, printed fabric, blue, brown',
  "Cicadas sit among blue thistle heads and curling leaves on a brown ground. On the left, a narrow border stacks dark blue birds with spread wings.", "The caption gives the border as a stencil and the main pattern as a printed fabric.", 3)
V(388, 'Shrimps, Kingfisher and Fish, Lizards and Hawthorn, Snails', 'Crevettes, support en bronze pour un vase. Martin-pêcheur et poissons, jardinière bronze et émail cloisonné. Lézards et aubépine, papier peint. Escargots, bordure', r'Crevettes, support en bronze pour un vase', 'shrimp, kingfisher, fish, lizard, hawthorn, snails, bronze, cloisonne, planter, wallpaper',
  "A planter stands in front of a wallpaper of green spirals, its side showing a kingfisher diving at fish. A tall vase stands at the left and a row of snails crosses a dark red border below.", "The caption gives the planter as bronze and cloisonné enamel.", 2)
V(390, 'Wild Swan', 'Cygne sauvage', r'Cygne sauvage', 'swan, swans, water, reeds, bird study, white',
  "Two white swans stand at the edge of the water among reeds, and three more swim behind them.", "", 1)
V(391, 'Swans and Arrowhead, Border; Butterflies and Leaves, Fabric; Stags and Does, Frieze', 'Cygnes et sagittaire, bordure. Pappillons et feuillages, étoffe. Cerfs et biches, frise', r'Cygnes et sagittaire, bordure', 'swans, arrowhead plant, butterflies, fabric, deer, stag, frieze, olive, peach',
  "Peach-colored swans glide along a border that turns a corner around a gray-green fabric of butterflies. Below, a frieze shows a spotted stag and does grazing under dark trees.", "", 6,
  an="The Commons record translates sagittaire as Sagittarius; it is the water plant arrowhead, as the plate shows, and the title here says so.")
V(395, 'Common Pheasants', 'Faisans ordinaires', r"Faisans ordinaires'''''", 'pheasant, birds, woodland, bird study, brown, green',
  "Two pheasants with long barred tails walk through low plants at the edge of a wood.", "", 7)
V(396, 'Pheasants, Foxgloves, Ferns and Dandelions, Printed Fabric; Fox, Birds and Vine, Border', 'Faisans ordinaires, digitales, fougères et pissenlit, étoffe imprimée. Renard, oiseaux et vigne, bordure', r'Faisans ordinaires, digitales', 'pheasant, foxglove, fern, dandelion, printed fabric, fox, vine, grapes, crimson',
  "Pheasants hide among tall foxgloves, ferns and dandelion clocks on a crimson ground. In the border below, a fox looks up at birds in a vine heavy with grapes.", "The caption gives the crimson pattern as a printed fabric.", 4)
V(398, 'Stoats', 'Hermines vulgaires', r'Hermines vulgaires', 'stoat, ermine, weasel, birch, animal study',
  "Four stoats with brown backs and white bellies move over a bank between birch trunks, one of them standing upright.", "", 5)
V(400, 'Hoopoes and Thorn Apple, Border; Butterflies, Silk Fabric; Kangaroo and Trees, Border', 'Huppes et stramoine, bordure. Papillons, étoffe de soie. Kangourou et arbres, bordure', r'Huppes et stramoine, bordure', 'hoopoe, datura, thorn apple, butterflies, silk, kangaroo, trees, yellow, green',
  "Yellow hoopoes with raised crests perch among pink trumpet flowers in a border that turns a corner. It frames a silk pattern of pink butterflies, and red kangaroos stand between round trees along the foot.", "", 3)
V(402, 'Cover with a Peacock', "L'animal dans la décoration", '', 'book cover, peacock, lettering, art nouveau lettering, gray, embossed',
  "A peacock with a long, trailing tail stands among leafy branches, all in pale gray-green on a dark ground. The title and Verneuil's name are lettered across the top.", "This is the cover of the book, photographed from a copy in the Nancy libraries.", 1,
  dims=None, shelf=['Ornament', 'Type & lettering'], an="The record gives only a shelf mark; the title describes the cover, and the date is the book's, as the records of its plates give it.")
V(406, 'Dragonflies, Flowering Rush and Water Lilies, Panel; Hummingbirds and Orchids, Fabric', 'Libellules, butome en ombelle, nénuphars, panneau. Oiseaux-mouches et orchidées, étoffe. Oiseaux-mouches et capillaires, bordure', r'Libellules, butome en ombelle', 'dragonflies, flowering rush, water lilies, hummingbirds, orchids, fabric, yellow, mauve',
  "Dark hummingbirds dart between large pale orchids on a yellow ground. A tall panel at the left shows dragonflies over rushes and water lilies, and a narrow border runs below.", "", 2)
V(409, 'Stag Beetles and Mushrooms; Swans, Irises and Water Lilies, Cloisonné Enamel', 'Lucanes et champignons, oxalides et papillons, bordure; cygnes, iris et nénuphars, émail cloisonné', r'Lucanes et champignons', 'stag beetle, mushrooms, butterflies, swans, iris, water lilies, cloisonne enamel, blue, yellow',
  "Two white swans face each other on blue water among yellow irises and water lilies. Narrow borders above show stag beetles with mushrooms and butterflies with wood sorrel.", "The caption gives the swan design as cloisonné enamel.", 7)
V(410, 'Lizard', 'Lézard', r"Lézard'''''", 'lizard, green lizard, rock, bramble, reptile, animal study',
  "Two green lizards climb over a pale rock, their long tails trailing down toward bramble leaves.", "", 6)
V(411, 'Swifts and Honeysuckle, Border; Squirrels and Hazel, Wallpaper', 'Martinets et chèvrefeuille, bordure. Écureuils et noisetier, papier peint. Oiseaux et noisetier en fleur, bordure', r'Martinets et chèvrefeuille, bordure', 'swifts, honeysuckle, squirrels, hazel, wallpaper, orange, green, birds',
  "Orange squirrels sit among yellow-green hazel leaves on a dark ground. A border of dark swifts and honeysuckle runs above and a band of small birds below.", "The caption gives the squirrel pattern as a wallpaper.", 1)
V(412, 'Kingfishers and Flowering Rush, Wallpaper; Horses and Trees, Border', 'Martins-pêcheurs et butome en ombelle, papier peint. Chevaux et arbres, bordure', r'Martins-pêcheurs et butome en ombelle, papier peint', 'kingfisher, flowering rush, wallpaper, horses, trees, blue, gold, red',
  "Pale blue kingfishers fly through golden rushes over dark water dotted with lily pads. In the border below, two white horses rear under trees on a red ground.", "The caption gives the kingfisher pattern as a wallpaper.", 4)
V(413, 'Kingfishers, Dragonflies and Flowering Rush, Borders; Butterflies and Wood Sorrel, Fabric', 'Martins-pêcheurs, libellules et butome en ombrelle, bordures; papillons et oxalide, étoffe', r'Martins-pêcheurs, libellules et butome', 'kingfisher, dragonflies, butterflies, wood sorrel, fabric, yellow, green',
  "Yellow butterflies rest on a soft green ground of wood sorrel leaves. On the left, two upright borders show blue kingfishers and dragonflies among rushes.", "", 5)
V(417, 'Whiting and Seaweed, Wallpaper; Flies and Lily of the Valley, Silk; Stoat, Border', 'Merlans et algues, papier peint. Mouches et muguet, étoffe de soie. Hermine vulgaire, bordure', r'Merlans et algues, papier peint', 'fish, whiting, seaweed, wallpaper, lily of the valley, silk, stoat, ermine, diagonal border',
  "Pale fish swim in rows through tall yellow-green seaweed. A slanting dark red border cuts across the lower corner, with a white stoat curled inside it.", "The caption gives the fish pattern as a wallpaper.", 2)
V(419, 'Birds and Wisteria, Hanging; Lizards and Ivy, Border', 'Oiseaux et glycines, tenture. Lézards et lierre, bordure', r'Oiseaux et glycines, tenture', 'birds, wisteria, wall hanging, lizards, ivy, blue, yellow',
  "Brown birds fly among hanging yellow wisteria and blue leaves. A border of lizards coiled in ivy runs down the right side.", "The caption gives the wisteria pattern as a wall hanging.", 3)
V(420, 'Birds, Snails and Mushrooms, Ladybugs and Ferns; Golden Pheasants and Iris, Border', 'Oiseaux, jeu de fond. Escargots et champignon. Coccinelles et capillaires, étoffe. Faisan dorés et iris, bordure', r'Oiseaux, jeu de fond', 'birds, snails, mushroom, ladybugs, ferns, golden pheasant, iris, orange, border',
  "Golden pheasants in red and yellow stride through blue irises along the lower border. Above them are an orange ground of flying birds, a roundel with a mushroom and snails, and a dark fabric dotted with ladybugs.", "", 7)
V(421, 'Birds, Dragonflies, Bats, Squirrels and Swans, Borders', 'Oiseaux. Libellules. Mouches. Chauve-souris. Écureuils et noisettes. Cygnes, bordures', r'Oiseaux\. Libellules\. Mouches', 'borders, bats, clouds, squirrels, hazelnuts, swans, eagle, dragonflies',
  "Six borders are stacked down the sheet. The widest show bats flying past clouds, orange squirrels with curled tails, and white swans on dark water.", "", 6)
V(423, 'Peacocks in the Rowans, Stencil; Fish and Seaweed, Border', 'Paons dans les sorbiers, pochoir; poissons et algues, bordure', r'Paons dans les sorbiers, pochoir', 'peacock, rowan, stencil, fish, seaweed, blue, gold',
  "A blue peacock stands with its tail hanging straight down among gold leaves, flanked by columns of blue tail feathers. A yellow border of fish and seaweed runs below.", "The caption gives the peacock design as a stencil.", 1)
V(424, 'Peacocks and Poppies, Border; Gurnards, Seaweed and Shells, Cloisonné Enamel Dish', 'Paons et pavots, bordure. Grondins, algues et coquilles, plat en émail cloisonné', r'Paons et pavots, bordure', 'peacock, poppies, gurnard, fish, seaweed, shells, cloisonne enamel, dish, red, blue',
  "Three pale fish with red fins circle inside a round blue dish ringed with scallop shells. A border above shows a white peacock among orange poppies.", "The caption gives the dish as cloisonné enamel.", 4)
V(425, 'Butterflies', 'Papillons', r"Papillons'''''", 'butterflies, dragonflies, bulrush, reeds, insects, study',
  "Dragonflies hover at the top of tall reeds and a bulrush, and seven butterflies, dark and pale, are spread out below them.", "", 2)
V(429, 'Fish and Seaweed, Wallpaper; Pigeon and Poppies, Stained Glass Border', 'Poisson et algues, papier peint; pigeon et pavots, bordure de vitrail', r'Poisson et algues, papier peint', 'fish, seaweed, wallpaper, pigeon, poppies, stained glass, yellow',
  "Pale fish slip through branching yellow and orange seaweed. Below, a pink pigeon stands by a yellow poppy inside heavy dark outlines.", "The caption gives the upper pattern as a wallpaper and the lower as a stained glass border.", 5)
V(430, 'Fish and Seaweed, Rooster; Peacocks and Vine; Hares, Dogs and Brambles', 'Poissons et algues, coq, écoinçon; paons et vigne; lièvres, chiens et ronces, bordure', r'Poissons et algues, coq', 'peacock, vine, half circle, lunette, hares, dogs, brambles, rooster, green, gold',
  "A half-circle is filled with a peacock whose tail fans out among dark vine leaves. A border of hares and dogs in brambles runs along the foot.", "", 3)
V(431, 'Fish, Stenciled Frieze; Cockatoos and Lemons, Cretonne', 'Poissons, frise au pochoir. Cacatoës et citrons, cretonne', r'Poissons, frise au pochoir', 'cockatoo, lemons, cretonne, printed cotton, fish, stencil, yellow',
  "White cockatoos fly through lemon branches on a yellow ground. A pale green strip of fish runs down the left side.", "The caption gives the lemon pattern as a cretonne, a printed cotton, and the fish as a stenciled frieze.", 7,
  )
V(434, 'Red Mullet', 'Rouget', r"Rouget'''''", 'fish, red mullet, gurnard, seaweed, sea, study, pink, green',
  "Pink fish with wide, fan-like fins swim through green seaweed.", "", 2)
V(435, 'Red Mullets, Stained Glass; Dragonflies and Honesty, Fabric', 'Rougets, vitrail. Libellules et monnaie du pape, étoffe', r'Rougets, vitrail', 'stained glass, fish, red mullet, dragonflies, honesty plant, fabric, blue, yellow',
  "Olive fish with yellow fins swim through blue water inside heavy black lines, like leaded glass. The panel beside them repeats dragonflies and the round seed pods of honesty.", "The caption gives the fish as stained glass and the other panel as a fabric.", 6)
V(437, 'Squirrels', 'Écureuils', r"Écureuils'''''", 'squirrels, red squirrel, oak, tree, animal study',
  "Five red squirrels climb and sit in the branches of an oak.", "", 4)
