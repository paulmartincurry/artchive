#!/usr/bin/env python3
"""Maker groups and use-phrases in data/lexicon.json (17 Dec 2026).

Two kinds of entry the search reads specially (index.html, "Search by meaning"):
  "@a|Name, Name, ..." (art) or "@l|Name, ..." (writing): a group of makers: works by those makers lead, and the words of the
                       search itself ("women", "artists") no longer count as title matches.
  "=words, words"      a use, not a subject ("album cover"): the search runs on these words
                       instead, wherever the phrase sits in what was typed.
Run after editing the lists below; it rewrites only the keys named here.
"""
import json, os
P = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'lexicon.json')
L = json.load(open(P, encoding='utf-8'))

WOMEN_ARTISTS = """Artemisia Gentileschi, Mary Cassatt, Berthe Morisot, Käthe Kollwitz, Gertrude Käsebier, Helen Hyde,
Mary Vaux Walcott, Maria Sibylla Merian, Helene Schjerfbeck, Dorothea Lange, Pamela Colman Smith, Julia Margaret Cameron,
Rosa Bonheur, Emily Carr, Marianne North, Judith Leyster, Paula Modersohn-Becker, Gwen John, Anna Atkins, Frances Hodgkins,
Vigée Le Brun, Camille Claudel, Georgia O'Keeffe, Virginia Frances Sterrett, Rachel Ruysch, Anna Ancher, Lilly Martin Spencer,
Fanny Churberg, Eva Gonzalès, Lavinia Fontana, Angelica Kauffmann, Angelika Kauffmann, Marianne von Werefkin, Marie Bashkirtseff,
Clara Peeters, Sofonisba Anguissola, Edmonia Lewis, Ida Lupino, Frances Benjamin Johnston, Thérèse Schwartze, Louise Moillon,
Marguerite Gérard, Kate Elizabeth Bunce, Eva Bonnier, Anna Boberg, Margaret Jordan Patterson, Margaret J. Patterson, Marie Ellenrieder,
Olga Boznańska, Wanda Gág, Cecilia Beaux, Elizabeth Forbes, Clarice Beckett, Ethel Carrick, Bertha Worms, Bessie MacNicol,
Dorothy Kate Richmond, Margaret Stoddart, Adélaïde Labille-Guiard, Berthe Hoola van Nooten, Elizabeth Siddal, Natalia Goncharova,
Suzanne Valadon, Lyubov Popova, Evelyn De Morgan, Harriet Hosmer, Harriet Goodhue Hosmer, Susan C. Waters, Marie Bracquemond,
Fede Galizia, Anne Vallayer-Coster, Karin Bergöö Larsson, Anna Dorothea Therbusch, Hanna Pauli, Lucie Cousturier, Olga Wisinger-Florian,
Frida Hansen, May Morris, Anne Goldthwaite, Alice Pike Barney, Elizabeth Nourse, Laura Wheeler Waring, Anna Elizabeth Klumpke,
Giovanna Garzoni, Louise Catherine Breslau, Tina Modotti, Marguerite Zorach, Lilla Cabot Perry, Maria van Oosterwijck, Mary Ellen Best,
Maria Slavona, Ida Rentoul Outhwaite, Clara Wolcott Driscoll, Jeanne Lanvin, Rose Adélaïde Ducreux, Marie Denise Villers,
Rosalba Carriera, Marie Victoire Lemoine, Sarah Goodridge, Harriet Backer, Helen McNicoll, Violet Teague, Laura Muntz Lyall,
Jane Sutherland, Florence Fuller, Clara Southern, Sarah Purser, Grace Joel, Mina Arndt, Katsushika Ōi, Kiyohara Yukinobu,
Guan Daosheng, Margaret Macdonald Mackintosh, Florine Stettheimer, María Blanchard, Berenice Abbott, Ellen Thesleff,
Margareta Haverman, Charlotte Angus, Alice Cordelia Morse, Louise van Panhuys, Sarah Stone, Elizabeth Christie Austen Brown,
Elizabeth Austen Brown, Mary Bradish Titcomb, Hannah Brown Skeele, Susan Torrey Merritt, Emily Jane Harding Andrews,
Beatrix Potter, Kate Greenaway, Jessie Willcox Smith, Elizabeth Shippen Green, Elsa Beskow,
Séraphine Louis, Augusta Savage, Romaine Brooks, Hannah Höch, Marie Laurencin"""
women = '@a|' + ' '.join(WOMEN_ARTISTS.split())
for k in ['women artists', 'female artists', 'women painters', 'female painters', 'art by women', 'paintings by women',
          'women in art history', 'woman artist']:
    L[k] = women

# groups that were already lists of names: mark them, drop the "label:" lead
for k in ['women poets', 'female poets', 'poems by women', 'women writers', 'female writers', 'writing by women',
          'black writers', 'black poets', 'african american writers', 'african american poets',
          'indigenous writers', 'native american writers', 'native american voices', 'romantic poets']:
    v = L.get(k)
    if v:
        L[k] = '@l|' + v.lstrip('@').split('|', 1)[-1].split(':', 1)[-1].strip()

# more "who made it" groups (17 Dec 2026): tools/search/groups.txt, one per line: art|lit | keys | names.
# Names not on the site are harmless; they start matching when the maker arrives.
for line in open(os.path.join(os.path.dirname(__file__), 'groups.txt'), encoding='utf-8'):
    if '|' not in line: continue
    kind, keys, names = [x.strip() for x in line.split('|', 2)]
    for k in keys.split(','):
        L[k.strip()] = ('@a|' if kind == 'art' else '@l|') + names

# missing voices (18 Dec 2026): names added to lists that came from the lexicon itself
for keys, names in [(('black writers',), ['Ignatius Sancho', 'Ottobah Cugoano', 'Omar ibn Said', 'Sol Plaatje', 'Edward Wilmot Blyden', 'Casely Hayford', 'Olaudah Equiano']),
                    (('women writers', 'female writers', 'writing by women'), ['Marie Curie', 'Ada Lovelace'])]:
    for k in keys:
        v = L.get(k)
        if isinstance(v, str) and v.startswith('@l|'):
            L[k] = v + ''.join(', ' + n for n in names if n not in v)

# "surrealists" means surrealism: the people of a movement point at the movement's entry
for a, b in [('surrealists', 'surrealism'), ('surrealist', 'surrealism'), ('impressionists', 'impressionism'), ('expressionists', 'expressionism'),
             ('symbolists', 'symbolism'), ('cubists', 'cubism'), ('futurists', 'futurism'), ('dadaists', 'dada'), ('modernists', 'modernism'),
             ('romantics', 'romanticism'), ('realists', 'realism'), ('fauves', 'fauvism'), ('mannerists', 'mannerism'), ('pointillists', 'pointillism')]:
    if a not in L and isinstance(L.get(b), str): L[a] = L[b]

# uses: what someone is making, not what is in the picture
USES = {
    'metal album cover': 'demons, hell, skulls, apocalypse, death triumphant, monsters, dark engraving, damnation, storm and fire',
    'album cover': 'bold, striking, graphic, iconic image, strange, dramatic',
    'album art': 'bold, striking, graphic, iconic image, strange, dramatic',
    'record sleeve': 'bold, striking, graphic, iconic image, strange, dramatic',
    'band poster': 'bold poster, graphic, striking, lettering, dramatic figure',
    'gig poster': 'bold poster, graphic, striking, lettering, dramatic figure',
    'book cover': 'bold, graphic, striking single image, ornament, decorative border, dramatic figure',
    'phone wallpaper': 'tall upright picture, landscape, sky, waves, pattern, calm, atmospheric',
    'lock screen': 'tall upright picture, landscape, sky, waves, pattern, calm, atmospheric',
    'desktop wallpaper': 'wide landscape, panorama, sky, sea, mountains, atmospheric',
    'desktop background': 'wide landscape, panorama, sky, sea, mountains, atmospheric',
    'profile picture': 'portrait, face, head, self-portrait, striking expression',
    'tattoo idea': 'tattoo, flash, woodcut, engraving, dragon, koi, tiger, skull, dagger, snake, rose, swallow, line drawing',
    'tattoo ideas': 'tattoo, flash, woodcut, engraving, dragon, koi, tiger, skull, dagger, snake, rose, swallow, line drawing',
    'tattoo design': 'tattoo, flash, woodcut, engraving, dragon, koi, tiger, skull, dagger, snake, rose, swallow, line drawing',
    'wedding invitation': 'flowers, garlands, botanical, ornament, decorative border, lovers, romantic, delicate',
    't shirt design': 'bold graphic, woodcut, poster, skull, animal, strong outline',
    'shirt design': 'bold graphic, woodcut, poster, skull, animal, strong outline',
    'mood board': 'atmospheric, texture, colour, pattern, interior, light',
    'moodboard': 'atmospheric, texture, colour, pattern, interior, light',
    'nursery wall': 'gentle animals, storybook illustration, moon, birds, soft colour, childhood',
    'kids room': 'gentle animals, storybook illustration, moon, birds, soft colour, childhood',
    'living room wall': 'landscape, still life, flowers, calm, large painting, harmony',
    'office wall': 'landscape, map, architecture, calm, botanical, bold abstract',
    'birthday card': 'flowers, celebration, feast, dancing, cake, joyful, bright',
    'wine label': 'label, vineyard, grapes, bacchus, harvest, ornament, engraving, decorative border, lettering',
    'beer label': 'label, hops, tavern, drinkers, engraving, lettering, decorative border',
    'whiskey label': 'label, engraving, stag, highlands, lettering, decorative border',
    'coffee label': 'label, coffee, trade card, engraving, exotic birds, lettering',
    'apothecary label': 'label, botanical illustration, herbal, medicine, engraving, lettering',
    'perfume label': 'label, flowers, art nouveau, ornament, elegant woman, pattern',
    'label design': 'label, lettering, ornament, decorative border, trade card, engraving',
    'christmas card': 'snow, winter landscape, nativity, angels, holly, skating, candlelight',
    # designers' briefs (19 Dec 2026, Paul: designers may start here): what the job is, read as what to look at
    'band merch': 'skull, woodcut, engraving, monsters, demons, bold graphic, strong outline, snake, raven',
    'merch design': 'bold graphic, woodcut, skull, animal, strong outline, lettering',
    'logo inspiration': 'emblem, monogram, seal, coat of arms, symbol, bold simple shape, lettering',
    'menu design': 'feast, food, still life, wine, ornament, decorative border, lettering',
    'cocktail menu': 'nightclub, cabaret, jazz age, art deco, drinkers, glamour',
    'restaurant menu': 'feast, food, still life, kitchen, ornament, decorative border',
    'letterhead': 'lettering, ornament, decorative border, monogram, engraving',
    'stationery': 'ornament, decorative border, botanical, pattern, lettering',
    'greeting card': 'flowers, birds, celebration, gentle, colour, storybook illustration',
    'zine cover': 'photocopy, collage, woodcut, bold graphic, protest, strange',
    'book jacket': 'bold, graphic, striking single image, ornament, decorative border, dramatic figure',
    'editorial illustration': 'caricature, satire, illustration, newspaper, drawing, wit',
    'children s book': 'storybook illustration, fairy tale, animals, nursery rhyme, gentle colour',
    'font inspiration': 'typeface, alphabet, lettering, letterforms, calligraphy, poster lettering',
    'infographic': 'chart, diagram, map, data, statistics, scientific illustration',
    'data visualisation': 'chart, diagram, statistics, map, data',
    'data visualization': 'chart, diagram, statistics, map, data',
    'game art': 'fantasy, dragon, knights, monsters, castle, fairy tale, battle',
    'board game': 'game board, playing cards, map, chess, allegory',
    'patch design': 'emblem, badge, coat of arms, animal, strong outline',
    'stamp design': 'postage stamp, emblem, portrait, engraving, small bold image',
}
for k, v in USES.items():
    L[k] = '=' + v

# designers' briefs that name a kind of thing (19 Dec 2026): plain widenings, so a title that says "poster" or "label" still counts;
# an entry already in the lexicon keeps its words
BRIEFS = {
    'jazz poster': 'jazz age, dancers, nightclub, music, bold poster, lettering, art deco, cabaret',
    'concert poster': 'bold poster, lettering, music, musicians, cabaret, dramatic figure',
    'festival poster': 'bold poster, lettering, celebration, dancing, crowd, bright colour',
    'film poster': 'bold poster, lettering, dramatic figure, film still, theatre poster',
    'movie poster': 'bold poster, lettering, dramatic figure, film still, theatre poster',
    'theatre poster': 'theatre poster, actress, stage, lettering, bold poster',
    'travel poster': 'travel poster, railway, ocean liner, resort, landscape, bold flat colour',
    'protest poster': 'propaganda poster, war poster, slogan, lettering, raised fist, crowd',
    'tea packaging': 'packaging, tea, porcelain, chinoiserie, botanical, pattern',
    'seed packet': 'botanical illustration, flowers, vegetables, colour plate, garden',
    'tarot deck': 'tarot, playing cards, allegory, death, the fool, magician, astrology, zodiac, symbolism, occult',
    'tarot card': 'tarot, playing cards, allegory, death, the fool, magician, astrology, zodiac, symbolism, occult',
    'playing cards': 'playing cards, kings, queens, knaves, tarot, ornament',
    'magazine cover': 'bold poster, cover illustration, elegant woman, art deco, fashion plate, lettering',
    'textile print': 'textile design, pattern, repeat, printed cotton, chintz, ikat, botanical',
    'fabric pattern': 'textile design, pattern, repeat, printed cotton, chintz, ikat, botanical',
    'wallpaper pattern': 'wallpaper, pattern, repeat, botanical, william morris, ornament',
    'seamless pattern': 'pattern, repeat, wallpaper, textile design, tile, ornament',
    'surface pattern': 'pattern, repeat, wallpaper, textile design, tile, ornament',
    'tile pattern': 'tile, pattern, islamic geometry, mosaic, ornament',
    'embroidery pattern': 'embroidery, needlework, sampler, textile, flowers, pattern',
    'quilt pattern': 'quilt, patchwork, geometric, textile, pattern',
    'frame ornament': 'decorative border, ornament, frame, cartouche, scroll',
    'drop cap': 'initial letter, illuminated manuscript, lettering, alphabet',
    'sign painting': 'sign, shop sign, lettering, trade card, folk art',
    'map design': 'map, chart, atlas, celestial chart, cartography',
    'fashion design': 'fashion plate, costume, dress, textile, pattern, embroidery',
}
for k, v in BRIEFS.items():
    if k not in L: L[k] = v

json.dump(L, open(P, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(L), 'entries')
