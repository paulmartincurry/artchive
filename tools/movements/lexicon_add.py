#!/usr/bin/env python3
"""Loose words, adjectives and misspellings people type for movements and periods (Paul, 6 Dec 2026), added to
data/lexicon.json. Each key maps to movement tags exactly as tools/movements/movements.py writes them; the search
treats a widened movement name like the name itself for works carrying that tag. Existing entries keep their words,
with the movement names put in front. Run after movements.py; idempotent."""
import json
P = 'data/lexicon.json'; L = json.load(open(P))
ADD = {
 'surreal': 'Surrealism, dreamlike, uncanny', 'surrealist': 'Surrealism', 'surrealism': 'Surrealism', 'surealism': 'Surrealism', 'surrealisim': 'Surrealism', 'surealist': 'Surrealism', 'sureal': 'Surrealism, dreamlike',
 'absurd': 'Dada, Surrealism', 'absurdist': 'Dada, Surrealism, absurd, nonsense', 'absurdism': 'Dada, Surrealism, absurd', 'dadaist': 'Dada', 'dadaism': 'Dada',
 'impresionism': 'Impressionism', 'impressionist': 'Impressionism', 'impresionist': 'Impressionism', 'impressionisim': 'Impressionism', 'impressionists': 'Impressionism',
 'post impressionist': 'Post-Impressionism', 'postimpressionism': 'Post-Impressionism',
 'expresionism': 'Expressionism, Die Brücke (The Bridge), Der Blaue Reiter (The Blue Rider)', 'expressionist': 'Expressionism, Die Brücke (The Bridge), Der Blaue Reiter (The Blue Rider)',
 'expressionism': 'Expressionism, Die Brücke (The Bridge), Der Blaue Reiter (The Blue Rider)', 'german expressionism': 'Expressionism, Die Brücke (The Bridge), Der Blaue Reiter (The Blue Rider)', 'expresionist': 'Expressionism',
 'art nuevo': 'Art Nouveau, Jugendstil, Vienna Secession', 'art noveau': 'Art Nouveau, Jugendstil', 'art nouvea': 'Art Nouveau', 'nouveau': 'Art Nouveau, Jugendstil', 'art nouveau': 'Art Nouveau, Jugendstil, Vienna Secession',
 'jugendstil': 'Jugendstil, Art Nouveau, Vienna Secession', 'secession': 'Vienna Secession', 'viennese': 'Vienna Secession, Wiener Werkstätte, Biedermeier',
 'renisance': 'Renaissance, High Renaissance, Early Renaissance, Italian Renaissance, Northern Renaissance', 'renaisance': 'Renaissance, High Renaissance, Early Renaissance, Italian Renaissance, Northern Renaissance', 'rennaissance': 'Renaissance, High Renaissance, Early Renaissance, Italian Renaissance', 'renassance': 'Renaissance, High Renaissance, Italian Renaissance',
 'renaissance': 'Renaissance, High Renaissance, Early Renaissance, Italian Renaissance, Northern Renaissance, German Renaissance, Venetian school, Sienese school, Florentine School',
 'italian renaissance': 'Italian Renaissance, High Renaissance, Early Renaissance, Venetian school, Sienese school, Florentine School', 'northern renaissance': 'Northern Renaissance, German Renaissance, Early Netherlandish painting',
 'baroque': 'Baroque, Italian Baroque, Flemish Baroque, Spanish Baroque, Caravaggisti, Utrecht Caravaggisti, Dutch Golden Age painting', 'barock': 'Baroque, Italian Baroque, Flemish Baroque', 'baroq': 'Baroque', 'barroque': 'Baroque', 'barrock': 'Baroque',
 'rococco': 'Rococo', 'rocco': 'Rococo', 'roccoco': 'Rococo',
 'neoclassical': 'Neoclassicism', 'neo classical': 'Neoclassicism', 'neoclassic': 'Neoclassicism', 'classical': 'Neoclassicism, Ancient Greek art, Ancient Roman art',
 'romantic': 'Romanticism, German Romanticism', 'romantic era': 'Romanticism', 'romantics': 'Romanticism',
 'symbolist': 'Symbolism', 'simbolism': 'Symbolism', 'fauvist': 'Fauvism', 'fauve': 'Fauvism', 'fauves': 'Fauvism', 'cubist': 'Cubism', 'cubisim': 'Cubism', 'futurist': 'Futurism',
 'pointilism': 'Pointillism, Neo-Impressionism', 'pointillist': 'Pointillism, Neo-Impressionism', 'dots': 'Pointillism, Neo-Impressionism', 'divisionism': 'Divisionism, Neo-Impressionism, Pointillism',
 'caravaggio style': 'Caravaggisti, Utrecht Caravaggisti, Tenebrism', 'caravaggesque': 'Caravaggisti, Utrecht Caravaggisti, Tenebrism', 'tenebrism': 'Tenebrism, Caravaggisti',
 'medieval': 'Medieval art, Gothic art, Romanesque art, Byzantine art, International Gothic, medieval, illuminated', 'mediviel': 'Medieval art, Gothic art, Romanesque art', 'medival': 'Medieval art, Gothic art', 'midevil': 'Medieval art, Gothic art', 'mediaeval': 'Medieval art, Gothic art, Romanesque art', 'middle ages': 'Medieval art, Gothic art, Romanesque art', 'dark ages': 'Medieval art, Romanesque art',
 'gothic': 'Gothic art, International Gothic, Gothic Revival, gothic, dark, cathedral, ruins, skull, raven, night, macabre', 'gothik': 'Gothic art, International Gothic, gothic', 'gotic': 'Gothic art', 'gothic art': 'Gothic art, International Gothic',
 'romanesque': 'Romanesque art', 'byzantine': 'Byzantine art, Cretan school', 'bizantine': 'Byzantine art', 'byzantium': 'Byzantine art', 'icon': 'Byzantine art, Cretan school', 'icons': 'Byzantine art, Cretan school',
 'roman': 'Ancient Roman art, Roman', 'romans': 'Ancient Roman art', 'ancient rome': 'Ancient Roman art', 'ancient roman': 'Ancient Roman art', 'pompeii': 'Ancient Roman art, Pompeii',
 'greek': 'Ancient Greek art, Greek', 'ancient greek': 'Ancient Greek art', 'ancient greece': 'Ancient Greek art', 'greek vase': 'Ancient Greek art, vase', 'etruscan': 'Etruscan art',
 'egyptian': 'Ancient Egyptian art, Egypt', 'ancient egypt': 'Ancient Egyptian art', 'ancient egyptian': 'Ancient Egyptian art', 'egyption': 'Ancient Egyptian art', 'pharaoh': 'Ancient Egyptian art, pharaoh',
 'islamic': 'Islamic art', 'islamic art': 'Islamic art', 'persian': 'Islamic art, Persian, Iran', 'persian miniature': 'Islamic art', 'ottoman': 'Islamic art, Ottoman', 'arabesque': 'Islamic art',
 'pre-columbian': 'Pre-Columbian art', 'pre columbian': 'Pre-Columbian art', 'precolumbian': 'Pre-Columbian art', 'aztec': 'Pre-Columbian art, Aztec', 'maya': 'Pre-Columbian art, Maya', 'mayan': 'Pre-Columbian art, Maya', 'inca': 'Pre-Columbian art, Inca', 'olmec': 'Pre-Columbian art, Olmec',
 'mughal': 'Mughal painting', 'moghul': 'Mughal painting', 'mogul': 'Mughal painting', 'indian miniature': 'Mughal painting, Rajput painting, Pahari painting, Deccan painting', 'indian miniatures': 'Mughal painting, Rajput painting, Pahari painting, Deccan painting', 'miniature painting': 'Mughal painting, Rajput painting, Pahari painting, Islamic art',
 'rajasthani': 'Rajput painting', 'kangra': 'Pahari painting', 'basohli': 'Pahari painting',
 'ukiyoe': 'Ukiyo-e', 'ukiyo e': 'Ukiyo-e', 'ukio-e': 'Ukiyo-e', 'japanese print': 'Ukiyo-e, Shin-hanga, Utagawa school', 'japanese prints': 'Ukiyo-e, Shin-hanga, Utagawa school', 'japanese woodblock': 'Ukiyo-e, Shin-hanga', 'woodblock': 'Ukiyo-e, Shin-hanga, woodcut', 'shinhanga': 'Shin-hanga', 'shin hanga': 'Shin-hanga',
 'rimpa': 'Rinpa', 'kano': 'Kanō school', 'kano school': 'Kanō school', 'kano painters': 'Kanō school',
 'brucke': 'Die Brücke (The Bridge)', 'bruecke': 'Die Brücke (The Bridge)', 'the bridge group': 'Die Brücke (The Bridge)', 'blue rider': 'Der Blaue Reiter (The Blue Rider)', 'blaue reiter': 'Der Blaue Reiter (The Blue Rider)', 'blue reiter': 'Der Blaue Reiter (The Blue Rider)',
 'neue sachlichkeit': 'New Objectivity (Neue Sachlichkeit)', 'new objectivity': 'New Objectivity (Neue Sachlichkeit)', 'weimar': 'New Objectivity (Neue Sachlichkeit), Bauhaus, Expressionism',
 'pre raphaelite': 'Pre-Raphaelites', 'pre-raphaelite': 'Pre-Raphaelites', 'preraphaelite': 'Pre-Raphaelites', 'prb': 'Pre-Raphaelites', 'pre raphaelites': 'Pre-Raphaelites',
 'hudson river': 'Hudson River School', 'ashcan': 'Ashcan School', 'barbizon': 'Barbizon school', 'pont aven': 'Pont-Aven School', 'nabi': 'Nabis', 'the nabis': 'Nabis',
 'russian wanderers': 'Peredvizhniki (The Wanderers)', 'the wanderers russian': 'Peredvizhniki (The Wanderers)', 'peredvizhniki': 'Peredvizhniki (The Wanderers)', 'itinerants': 'Peredvizhniki (The Wanderers)',
 'academic': 'Academic art', 'academic art': 'Academic art', 'salon painting': 'Academic art', 'beaux arts': 'Academic art', 'orientalist': 'Orientalism', 'orientalism': 'Orientalism',
 'naive': 'Naïve art', 'naive art': 'Naïve art', 'naif': 'Naïve art', 'outsider art': 'Naïve art', 'primitive': 'Primitivism, Naïve art', 'primitivism': 'Primitivism',
 'early netherlandish': 'Early Netherlandish painting', 'flemish primitives': 'Early Netherlandish painting', 'flemish': 'Early Netherlandish painting, Flemish Baroque', 'dutch masters': 'Dutch Golden Age painting', 'dutch golden age': 'Dutch Golden Age painting', 'golden age dutch': 'Dutch Golden Age painting',
 'sienese': 'Sienese school', 'venetian': 'Venetian school', 'florentine': 'Florentine School, Florentine Renaissance', 'international gothic': 'International Gothic, International Gothic art in Italy',
 'wu school': 'Wu School', 'literati painting': 'Wu School', 'skagen': 'Skagen Painters', 'biedermeier': 'Biedermeier', 'golden age of illustration': 'Golden Age of Illustration', 'storybook illustration': 'Golden Age of Illustration', 'fairy tale illustration': 'Golden Age of Illustration, Fairy painting',
 'wiener werkstatte': 'Wiener Werkstätte', 'vienna workshop': 'Wiener Werkstätte', 'arts and crafts': 'Arts and Crafts movement', 'arts & crafts': 'Arts and Crafts movement', 'craftsman': 'Arts and Crafts movement',
 'pictorialist': 'Pictorialism', 'soft focus photography': 'Pictorialism', 'mannerist': 'Mannerism',
 'abstract': 'Abstract art, Suprematism, De Stijl, Neoplasticism, Constructivism, abstract, abstraction, non-figurative, shapes', 'abstraction': 'Abstract art, Suprematism, De Stijl, Neoplasticism',
 'minimal': 'Suprematism, De Stijl, Neoplasticism, minimal, spare, empty, simple, austere', 'minimalist': 'Suprematism, De Stijl, Neoplasticism, minimal, spare, simple', 'minimalism': 'Suprematism, De Stijl, Neoplasticism, minimal, spare',
 'geometric': 'Suprematism, De Stijl, Constructivism, Cubism, Islamic art, geometric', 'avant garde': 'Russian avant-garde, Cubism, Futurism, Dada, Suprematism, Constructivism', 'avant-garde': 'Russian avant-garde, Cubism, Futurism, Dada, Suprematism, Constructivism',
 'modernist': 'Modernism, Cubism, Bauhaus, De Stijl', 'russian avant garde': 'Russian avant-garde, Suprematism, Constructivism, Cubo-Futurism',
 'folk art': 'Naïve art, folk, quilt, sampler, carved, painted', 'folk': 'Naïve art, folk',
 'dreamy': 'Symbolism, Surrealism, dreamlike, soft, hazy', 'psychedelic': 'Art Nouveau, Symbolism, psychedelic, swirling, vivid, kaleidoscope',
 'decorative': 'Art Nouveau, Arts and Crafts movement, Rococo, ornament, pattern', 'ornate': 'Rococo, Baroque, Art Nouveau, ornate, gilded',
}
n = 0
for k, v in ADD.items():
    old = L.get(k, '')
    parts = [x.strip() for x in v.split(',')] + [x.strip() for x in old.split(',') if x.strip()]
    seen = []; [seen.append(x) for x in parts if x and x.lower() not in [y.lower() for y in seen]]
    new = ', '.join(seen)
    if new != old: L[k] = new; n += 1
json.dump(L, open(P, 'w'), ensure_ascii=False, indent=1)
print('lexicon entries changed', n, 'total', len(L))
