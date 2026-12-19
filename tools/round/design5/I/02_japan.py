# Japan: two drink posters, 36 plates of Furuya Kōrin's Shima-Shima (1904) and 16 plates of the design magazine Shin-Bijutsukai (1902).
D.clear(); D.update(mr=EA, region='Japan', emo='Yearning', sj='MG')
FK = 'Furuya Kōrin'; SB = 'Shin-Bijutsukai'; KS = 'Kamisaka Sekka'

E(3, 'Woman in a Blue Kimono (Nippon Shuzō Kabushiki Kaisha)', 'Maker unknown', 'between 1915 and 1917', 1916, 'Color offset lithograph',
  'japan, sake, bottle, woman, kimono, hair ornaments, advertising poster, bijin, taisho',
  "A woman in a blue kimono, her hair dressed with flowers and combs, holds up a bottle of sake. The characters down the right give the company's name, Nippon Shuzō Kabushiki Kaisha. Ichida Offset Printing of Osaka and Tokyo printed the poster between 1915 and 1917. It is in the East Asian Library of the University of Southern California.",
  [R('A woman in blude kimono holding a sake bottle'), R('Ichida Offset Printing Co., Ltd.'), R('[between 1915-1917]'), R('USC Libraries. East Asian Library')],
  museum='USC Libraries, East Asian Library, Los Angeles', orig='日本酒造株式會社', score=225,
  rights=pd('a poster issued under a Japanese company\'s name between 1915 and 1917'))
E(4, 'Akadama Port Wine', 'Kataoka Toshirō (art director)', '1922', 1922, 'Photographic poster, printed in sepia with color',
  'japan, wine, glass, woman, nude, photograph, advertising poster, suntory, akadama, taisho',
  "A bare-shouldered woman holds a glass of red wine, the only color in a sepia photograph. The poster, published in 1922, was the first advertising poster in Japan to show a nude. Kataoka Toshirō directed it and Matsushima Emiko was the model. Akadama, a fortified wine, was created in 1907 by Torii Shinjirō, the founder of Suntory.",
  [R('This is the first nude advertising poster in Japan. Published in 1922'), R('Directed by KATAOKA, Toshiro; featuring MATSUSHIMA, Emiko.'), R('KATAOKA, Toshiro (1882 - 1945)'),
   W('Akadama (wine)', 'created in 1907 by Shinjirō Torii, the founder of Suntory')],
  orig='赤玉ポートワイン', score=240, emo='Yearning',
  rights=pd('Kataoka Toshirō died in 1945 and the poster was published in Japan in 1922'))

# --- Furuya Kōrin, Shima-Shima (1904), rawpixel's scans of its own copy
D.update(region='Japan (Kyoto)', shelf=['Pattern', 'Colour plates'], emo='Resolve', mm='Print & Woodcut', mg='Print',
         kind='pattern, textile design, kimono pattern, woodblock print, design plate, pattern book, japanese design, meiji',
         rights="The print is public domain: Furuya Kōrin died in 1910 and the book was published in 1904. The scan is rawpixel's, CC BY-SA 4.0: credit rawpixel and share changed versions under the same license.")
SS = R('Vintage woodblock print of Japanese textile from Shima-Shima (1904) by Furuya Korin.')
S2 = ["The plate is from Shima-Shima, a book of woodblock-printed textile designs by Furuya Kōrin, published in 1904.",
      "It comes from Furuya Kōrin's Shima-Shima of 1904, a woodblock-printed book of textile designs.",
      "Furuya Kōrin designed it for Shima-Shima, his 1904 book of woodblock-printed textile patterns.",
      "This is a page of Shima-Shima, the book of textile designs Furuya Kōrin published as woodblock prints in 1904."]
K6 = W(FK, 'He taught at the Kyoto Municipal School of Arts and Crafts from 1905, being appointed an assistant professor before his death in 1910.')
S3 = [("Kōrin was a designer in the arts and crafts circle of Meiji-period Kyoto.", [W(FK, 'was a Japanese artist, illustrator, and designer active in the Kyoto arts and crafts circle in the Meiji period')]),
      ("He studied with Suzuki Mannen, Kamisaka Sekka and Asai Chū.", [W(FK, 'Kōrin studied with Suzuki Mannen, Kamisaka Sekka and Asai Chu')]),
      ("His working name points back to the Kyoto painter Ogata Kōrin, who died in 1716.", [W(FK, 'His pseudonym references Ogata Kōrin (1658–1716), also from Kyoto')]),
      ("He called himself a Kōrin for the modern age.", [W(FK, 'he described himself as a "Kōrin of the modern age"')]),
      ("He taught at the Kyoto Municipal School of Arts and Crafts from 1905 and died in 1910.", [K6]),
      ("Kōrin was born in Shiga Prefecture in 1875 and died in 1910.", [W(FK, 'Born in Kaizu, Shiga Prefecture in 1875'), K6]),
      ("In 1897 he had won the painting category at the Exhibition of New and Old Art.", [W(FK, 'He won the painting category of the Shinko Bijutsu Tenrankai (Exhibition of New and Old Art) in 1897.')]),
      ("His Kōrin Patterns of 1907 began as a sample book for the kimono trade.", [W(FK, 'Kōrin Patterns (Kōrin moyō) (1907), a two-volume, ink-on-paper work originally conceived as a sample book for the kimono industry')]),
      ("His publisher, Yamada Unsōdō, also issued his folding books of flower, pine and bamboo patterns.", [W(FK, 'Other works published by Yamada Unsōdō include several orihon (concertina-type binding) books with patterns based on flowers and plants (1905), pine trees (1905) and bamboo (1907).')]),
      ("His work is in the Metropolitan Museum of Art, the British Museum and the Rijksmuseum.", [W(FK, 'His works are held in the Metropolitan Museum of Art, New York, the British Museum, London, and the Rijksmuseum, Amsterdam.')]),
      ("With Kamisaka Sekka he also edited the design magazine Shin-Bijutsukai.", [W(SB, 'The magazine was edited by Furuya Kōrin and Kamisaka Sekka')])]
_kn = [0]
def K(n, t, tags, s1):
    i = _kn[0]; _kn[0] += 1; f = S3[(i * 4) % len(S3)]
    E(n, f'Shima-Shima: {t}', 'Furuya Kōrin', '1904', 1904, 'Color woodblock print', 'furuya korin, shima-shima, ' + tags, f'{s1} {S2[i % 4]} {f[0]}', [SS] + f[1])
K(157, 'Arrows and Flowers on Gold', 'arrows, flowers, stripes, gold, red, green', "Black and white arrow shapes, each holding a small flower, point up and down between red and green stripes on a gold ground.")
K(161, 'Dots on Olive', 'dots, polka dots, blue, white, olive', "Rows of white, pale blue and dark blue dots run across an olive ground ruled with thin green lines.")
K(164, 'Arrowheads with Blossoms on Blue', 'arrowheads, leaves, blossoms, blue, red, white', "Pointed leaf shapes in white, black, green and red hang in columns on a blue ground, each stamped with a small blue flower.")
K(166, 'Hieroglyphs on Yellow', 'hieroglyphs, egyptian, egypt, yellow, signs', "Columns of Egyptian-style hieroglyphs in green, pink and black fill a yellow ground between bands of black and gold.")
K(171, 'Twisted Cords on Brown', 'cords, rope, twisted, red white blue, brown, waves', "Twisted cords in red, white and blue lie in wavy rows across a dark brown ground.")
K(173, 'Meander Lines on Green', 'meander, lines, stepped, green, abstract', "Thin dark lines step back and forth in rounded bends across a bright green ground.")
K(177, 'Red Spindles on Dark Blue', 'spindles, posts, red, navy, grid', "Red posts that swell and narrow like turned spindles stand in rows on dark blue, tied together by thin red bars.")
K(181, 'Rounded Squares on Indigo', 'grid, squares, octagons, indigo, green, tiles', "A grid of dark blue squares with clipped corners is outlined in white and pale green.")
K(183, 'Leaf Shapes on Wavy Lines', 'leaves, wavy lines, navy, yellow, orange', "Narrow leaf shapes in yellow, green and orange hang along thin wavy lines on a deep blue ground.")
K(192, 'Pine Sprays on Green', 'pine, snow crystals, snowflakes, green, stripes', "Pale green sprays shaped like snow crystals sit between yellow and white stripes on a darker green.")
K(196, 'Zigzag Bands on Red', 'zigzag, chevron, red, black, yellow, bands', "Bands of black and yellow zigzag and bands of pale blue cross a red ground.")
K(199, 'Chains on Tan', 'chains, links, tan, green, brown, white', "Chains of flat links in green, brown and white hang side by side on a tan ground.")
K(207, 'Green Stars on Brown Stripes', 'stars, six-pointed, green, brown, stripes', "Rows of green six-pointed stars lie across bands of brown and black stripes.")
K(208, 'Wavy Blue Stripes', 'stripes, wavy, blue, green, abstract', "Dark blue stripes with ragged, wavering edges run down a pale green ground.")
K(220, 'Triangles on Brown', 'triangles, geometric, brown, yellow, green', "Rows of triangles, outlined in yellow or filled with green, cross a dark brown ground.")
K(222, 'Crossing Line Bundles', 'lines, crossing, plaid, lattice, tan, abstract', "Bundles of thin red, blue, green and yellow lines cross each other at angles on a tan ground.")
K(225, 'White and Green Chains on Blue', 'chains, ornament, blue, white, green', "Ornamental chains in white and green hang down a blue ground, with small white bars between them.")
K(236, 'Birds over Islands', 'birds, seagulls, islands, water, sea, blue', "White birds fly in rows over small green islands on bands of blue water.")
K(246, 'Leaf Crosses on Yellow', 'leaves, crosses, lattice, yellow, brown, green', "Crosses made of four brown or green leaves fill a yellow ground in a tight diagonal grid.")
K(251, 'Streams on Orange', 'streams, waves, orange, red, white, black', "Wavy streams of white and gray carry small black shapes across an orange-red ground.")
K(258, 'Lattice Bands on Cream', 'lattice, interlace, bands, cream, green, yellow', "Bands of green and yellow lattice, some with interlaced circles, cross a cream ground.")
K(261, 'Starbursts on Violet', 'starbursts, rays, sparks, violet, purple, gold', "Yellow ovals throw out thin gold rays where they sit on striped vertical bars over a violet ground.")
K(262, 'Bamboo Stalks', 'bamboo, stalks, brown, blue, vertical', "Upright bamboo stalks in brown, blue, black and white stand close together and fill the sheet.")
K(267, 'Waves and Shrimp on Green', 'waves, shrimp, sea, green, teal', "Curling teal wave lines and rows of small brown shrimp-like shapes cross a yellow-green ground.")
K(270, 'Flowers on Purple Stripes', 'flowers, daisies, stripes, purple, braid', "White daisy-like flowers on curved stems lie across braided stripes on a purple ground.")
K(280, 'Plaid in Maroon and Green', 'plaid, check, tartan, maroon, green, yellow', "A plaid of maroon squares is crossed by green and yellow bands with small blue squares at the crossings.")
K(287, 'Interlocking Green Shapes', 'interlocking, weave, green, black, red, abstract', "Curved green shapes edged in red lock together like woven strips on a black ground.")
K(290, 'Flame-Edged Stripes with Birds', 'stripes, flames, birds, blue, violet, yellow', "Blue stripes alternate with violet and pale yellow bands that have flame-shaped edges and hold small white birds.")
K(291, 'Rows of Colored Dots', 'dots, polka dots, lilac, red, green, yellow', "Rows of red, green and yellow dots of different sizes cross a pale lilac ground.")
K(293, 'Folded Yellow Bands', 'zigzag, folds, ribbons, yellow, white, green', "Broad yellow and white bands bend in sharp zigzags, shaded with green and blue strokes.")
K(298, 'Flowering Vines on Brown', 'vines, flowers, morning glory, leaves, brown, stripes', "Vines with green leaves and red and white flowers climb thin blue stripes on a dark brown ground.")
K(299, 'Winged Shapes on Red', 'birds, wings, red, white, green', "Green and white winged shapes, like birds seen from above, sit between rows of black and white dashes on red.")
K(309, 'Wavy Lines on Pink', 'waves, lines, pink, green, yellow', "Thin horizontal lines swell into small waves of green and yellow across a bright pink ground.")
K(313, 'Candy-Striped Poles on Blue', 'poles, candy stripes, red, green, light blue', "Poles striped in red and white and in green and white stand on a light blue ground with small white marks between them.")
K(320, 'Arrows on Blue', 'arrows, red, white, navy, vertical', "Long white and red arrows point up and down a dark blue ground.")
K(327, 'Stepped Lines with Blossoms', 'bars, steps, blossoms, cherry blossom, light blue', "Short dark vertical bars step in diagonal bands across a light blue ground dotted with small pink blossoms.")

# --- Shin-Bijutsukai (1902), the Smithsonian Libraries' copy
D.update(region='Japan (Kyoto)', shelf=['Pattern', 'Colour plates'], emo='Yearning', mm='Print & Woodcut', mg='Print', museum='Smithsonian Libraries and Archives, Washington',
         kind='pattern, design plate, woodblock print, design magazine, japanese design, meiji, rinpa, art nouveau',
         rights=pd('published in Japan in 1902 with no artist named'))
B1 = R('published between 1901 and 1906'); B2 = R('The magazine was edited by Furuya Kōrin (1875–1910) and Kamisaka Sekka (1866–1942), and was published by Unsōdō.')
T2 = ["The page is from Shin-Bijutsukai, a Japanese design magazine published between 1901 and 1906.",
      "It appeared in Shin-Bijutsukai, the design magazine that Furuya Kōrin and Kamisaka Sekka edited for the publisher Unsōdō.",
      "This is a page of the design magazine Shin-Bijutsukai, which ran from 1901 to 1906.",
      "Furuya Kōrin and Kamisaka Sekka edited the magazine it comes from, Shin-Bijutsukai, published by Unsōdō."]
T2E = [[B1], [B2], [B1], [B2]]
T3 = [("Its pages were filled with color designs and carried very little text.", [W(SB, 'The pages of the magazine were filled with decorative abstract designs in color with very little text.')]),
      ("The title page described it in English as a monthly magazine of designs by the artists of the day.", [R('New Monthly Magazine of Various Designs by the Famous Artists of To-Day')]),
      ("Several artists supplied the designs, and the plates do not name them.", [W(SB, 'The artwork within, produced by several artists'), R('{{Unknown|author}}')]),
      ("It ran to more than 36 volumes.", [W(SB, 'having published over 36 volumes')]),
      ("Sekka had been sent to Glasgow by the Japanese government in 1901 and came back marked by Art Nouveau.", [W(KS, 'In 1901, Sekka was sent by the Japanese government to Glasgow where he was heavily influenced by Art Nouveau.')]),
      ("The magazine was bound in double leaves in the Japanese yamatotoji style.", [W(SB, 'The magazine was published in double-leafed format in the yamatotoji style.')]),
      ("This copy is in the Smithsonian's libraries.", [R('Smithsonian Museum https://library.si.edu/digital-library/book/shinbijutsukai')])]
_bn = [0]
def B(n, t, tags, s1):
    i = _bn[0]; _bn[0] += 1; f = T3[(i * 3) % len(T3)]
    E(n, f'{t} (Shin-Bijutsukai)', 'Maker unknown', '1902', 1902, 'Color woodblock print', 'shin-bijutsukai, new oceans of art, ' + tags, f'{s1} {T2[i % 4]} {f[0]}', [R('|date=1902')] + T2E[i % 4] + f[1])
B(541, 'Indigo Cloth with White Flecks', 'indigo, snow, flecks, textile, calligraphy', "A stepped block of indigo is scattered with white flecks like falling snow, and a column of handwriting runs down the right.")
B(542, 'Rooster and Hen among Blossoms', 'rooster, hen, chickens, blossoms, lattice, black', "A rooster and a hen stand on a black diagonal band strewn with white blossoms, over a pale green lattice.")
B(544, 'Wave, Reeds and Small Birds', 'wave, sea, reeds, birds, plovers, black', "A black wave with a curling white crest breaks through reeds while small blue birds fly above it.")
B(545, 'Peonies on Blue', 'peonies, flowers, red, blue, leaves', "Red peonies with gray-green leaves spread over a bright blue ground crossed by columns of white split discs.")
B(547, 'Birds over Scale Pattern', 'birds, night, scales, arches, blue, brown', "Small white birds scatter across a black sky above rows of overlapping pointed arches in blue, brown and cream.")
B(548, 'Striped Leaves and Clouds', 'leaves, stripes, clouds, turquoise, black, blossoms', "Large round leaves ribbed in turquoise, blue and white lie over black cloud shapes, with small orange blossoms between them.")
B(550, 'Armor Pieces over a Leaf Pattern', 'armor, samurai, helmet, mask, leaves, green, pink', "Pink pieces of armor, among them a helmet and a face mask, float over rows of arches filled with green leaves.")
B(552, 'Ruffled Rings', 'rings, concentric, flowers, pink, blue, pastel', "Soft ruffled rings in pink, blue and tan overlap on a ground of small green dotted lattice.")
B(556, 'Cranes, Clouds and Hexagons', 'cranes, clouds, orange, hexagons, tortoiseshell, black', "White cranes fly across orange clouds that drift over a black ground set with pale hexagons, each holding a flower.")
B(557, 'Butterflies on Black', 'butterflies, yellow, flowers, sprays, black', "Yellow butterflies settle among sprays of small white flowers and green leaves on a black ground.")
B(558, 'Flower Heads on a Leaf Network', 'flowers, round, camellias, yellow, orange, lilac, black and white', "Round flower heads in yellow, orange, lilac and green crowd over a black ground veined with white leaves.")
B(559, 'Brown Hills with a Flowering Valley', 'hills, landscape, valley, stream, flowers, brown', "Brown hills speckled with white slope down to a valley filled with pale netted mounds, pink flowers and a dark stream.")
B(565, 'Grasses in a Teal Border', 'grasses, blades, buds, teal, border, square', "Blue blades of grass and pale pink buds cross a cream square set inside a teal border of leaves.")
B(568, 'Two Squares of Petals', 'petals, squares, indigo, pink, blossoms', "Two squares overlap at a corner: one deep blue with pink and white petals, the other pale pink with faint flowers.")
B(570, 'Two Round Designs with a Golden Fish', 'roundels, plates, fish, leaves, waves, orange, black', "Two round designs sit on a black ground: above, a golden fish among green leaves in an orange rim, and below, a ring of gray waves.")
B(572, 'Wisteria on a Trellis', 'wisteria, purple, trellis, lattice, leaves, flowers', "Purple wisteria and gray leaves hang across a pale blue ground crossed by black trellis poles.")
