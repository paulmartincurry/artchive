# Leonetto Cappiello (1875-1942): drink and theater posters, 1900 to about 1925. Most are the Bibliothèque nationale de France's
# Gallica scans; 31 were cut from their color-bar surround (crops.json).
D.clear(); D.update(mr=EU, region='France (Paris)', emo='Whimsy', sj='MG', rights=pd('Leonetto Cappiello died in 1942 and the poster was published before 1931'))
LC = 'Leonetto Cappiello'
FV = W(LC, 'In 1900, he signed an exclusive contract with the French printer and publisher Pierre Vercasson.')
FH = W(LC, 'Between 1901 and 1914, Cappiello produced hundreds of posters for Vercasson')
FD = W(LC, 'signing a long-term contract in 1921 with the Parisian publishing house Devambez')
FR = W(LC, 'He remained under contract with Devambez until 1936.')
FB = W(LC, 'He isolated brightly coloured, often surreal figures against flat, dark backgrounds')
FI = W(LC, 'he pioneered the use of singular, exaggerated figures—often theatrical imps, dancers, or whimsical characters')
FL = W(LC, 'Cappiello was born in Livorno, Tuscany. He had no formal academic art training.')
FP = W(LC, 'In 1898, he moved permanently to Paris')
F5 = W(LC, 'Over a career spanning more than four decades, Cappiello designed over 530 commercial and theatrical posters.')
FC = W(LC, 'Cappiello began his career as a satirical caricaturist, gaining recognition for his published drawings in prominent Parisian and Italian journals')
FW = W(LC, 'During World War I, Cappiello temporarily suspended his commercial work to serve as an interpreter for the Italian military.')
FF = W(LC, "Cappiello's transition to poster art began in earnest in 1899 with a commission for the journal Le Frou-Frou.")
FS = W(LC, 'Bitter Campari featuring the red "Spiritello" figure (1921)')
BNF = R('Bibliothèque nationale de France')
def C(n, title, year, tags, note, evs, dl=None, **ov):
    raw = RAW(n); m = re.search(r'Size\|unit=cm\|width=(\d+)\|height=(\d+)', raw); m2 = re.search(r'(\d+) x (\d+) cm', raw)
    if m: ov.setdefault('dims', f'{m.group(1)} × {m.group(2)} cm')
    elif m2: ov.setdefault('dims', f'{m2.group(1)} × {m2.group(2)} cm')
    if 'Bibliothèque nationale de France' in raw: ov.setdefault('museum', 'Bibliothèque nationale de France, Paris')
    E(n, title, 'Leonetto Cappiello', dl or str(year), year, 'Color lithograph', 'leonetto cappiello, ' + tags, note,
      ([RX(r'date\s*=\s*' + str(year))] if not dl else []) + evs, **ov)
V = RX('Vercasson'); DV = RX('Devambez')

C(6, 'Un Fournier, Curaçao à la Fine Champagne', 1921, 'dancer, red dress, oranges, bottle, curaçao, liqueur, drink, art deco',
  "A dancer in a red dress leaps among falling oranges and holds a bottle over her head. The poster sells an orange curaçao made by Fournier-Demars of Saint-Amand. Devambez issued it in Paris in 1921, the year Cappiello signed a long-term contract with the house.",
  [DV, FD], score=225)
C(8, 'Absinthe Ducros Fils', 1901, 'woman, red dress, plumed hat, bottle, absinthe, drink, belle époque',
  "A woman in a red dress and a plumed red hat lifts a bottle high against a dark ground. Vercasson printed the sheet in Paris in 1901. Cappiello had signed an exclusive contract with the printer the year before.",
  [R('impr. Vercasson'), FV], score=230)
C(10, 'Cognac Pellisson', 1907, 'man, yellow suit, barrel, cognac, brandy, drink, black ground',
  "A small man in yellow staggers under a cognac barrel many times his size. The barrel carries the firm's name, Pellisson Père & Co. The poster dates from 1907. Cappiello had started out as a caricaturist for Paris and Italian journals.",
  [FC], score=230)
C(12, 'Agua de los Carmelitas Boyer', 1911, 'carmelites, monks, white cloaks, hoods, bottle, anchor, tonic, spanish',
  "A row of hooded figures in white cloaks stands behind one in a dark habit, who holds up a tall bottle hung with an anchor. The lettering is in Spanish. Vercasson printed the poster in Paris in 1911. Cappiello made hundreds of posters for the firm between 1901 and 1914.",
  [V, FH])
C(14, 'Alcool de Menthe de Ricqlès', 1924, 'dancer, orange dress, petals, giant bottle, mint, peppermint spirit, art deco',
  "A dancer in a dress of orange petals carries a bottle of Ricqlès mint spirit as big as herself. The lines at the top promise fresh taste, pleasant scent and perfect hygiene. The poster is from 1924, when Cappiello was under contract to the Paris house Devambez.",
  [DV, FD, FR], score=225)
C(20, 'Angelus, Liqueur des Salésiens de Dom Bosco', 1907, 'child, red robe, bell, ringing, liqueur, night blue, salesians',
  "A child in a red robe reaches up to swing the clapper of a great bronze bell against a night-blue ground. The liqueur was sold under the name of the Salesians of Don Bosco. The poster dates from 1907 and came in two sizes. This is the larger, 162 by 122 cm.",
  [R('Variante de format : 162 x 122 cm'), V])
C(25, 'Anis Infernal', 1905, 'devil, red devil, horns, sparks, bottle, anise, anis, spain, lleida',
  "A red devil with horns and clawed feet grins over a bottle that throws off sparks. The anise was made by Miguel Serra of Lérida, named at the right. Vercasson printed the sheet in Paris in 1905. Imps, dancers and odd single figures were Cappiello's stock in trade for the printer.",
  [R('impr. Vercasson'), FI], score=230, sj='DB')
C(27, "Anisette Marie Brizard, l'Éternelle Favorite", 1928, 'woman, red dress, white plumes, feathered hat, anisette, liqueur, art deco',
  "A woman in a hooped red dress covered in white plumes turns her head under a feathered hat. The line under the name calls the anisette the eternal favorite. Devambez printed the poster in 1928, on a sheet about two meters tall.",
  [R('impr. Devambez'), RX(r'width=201\|height=131')], score=225)
C(33, 'Bitter Campari (Lo Spiritello)', 1921, 'clown, sprite, orange peel, spiral, bottle, campari, aperitif, italy, art deco',
  "A clown in a red spangled suit climbs out of a spiral of orange peel with a bottle of Campari in his hand. Cappiello drew the figure, known as the Spiritello, in 1921 for the Italian drinks firm. He liked to set one bright figure alone against a flat, dark ground.",
  [R('realizzata nel 1921 per la ditta italiana di alcolici Campari'), FS, FB], dl='1921', score=250,
  rights="The poster is public domain: Leonetto Cappiello died in 1942 and it was published in 1921. The photograph is by Sailko, CC BY 3.0: credit the photographer.")
C(43, 'Bourdou, Grand Quinquina Apéritif', 1926, 'green elephant, bottle, quinquina, tonic wine, aperitif, red ground',
  "A green elephant stands on a block of lettering and balances a bottle of Bourdou on its back. The tonic wine is sold as an aperitif against fevers. Devambez printed the poster in 1926. Cappiello designed more than 530 posters in a career of over four decades.",
  [R('impr. Devambez'), F5], score=225, sj='DB')
C(45, 'Bénédictine', 1911, 'man, red robe, lantern, window, night, abbey, towers, bottle, liqueur',
  "A man in a red robe holds a lantern up at a window, with a bottle of Bénédictine on the sill beside him. Outside, the towers of a large building stand lit against the night. The poster dates from 1911 and is nearly two meters tall.",
  [RX(r'width=192\|height=130'), BNF])
C(47, 'Contratto', 1922, 'woman, champagne glass, coupe, foam, sparkling wine, spumante, black ground, art deco',
  "A woman in a dark flowered skirt lifts a champagne glass wider than her shoulders, foam pouring over its rim. Only the name Contratto is lettered, in lilac at the foot. The poster dates from 1922, a year after Cappiello signed with the Paris house Devambez.",
  [FD], score=230)
C(48, 'Carnaval, Vinho do Porto', 1911, 'carnival, masks, pierrot, woman, yellow cape, confetti, port wine, portugal, night',
  "A woman in red, wrapped in a yellow cape, clutches a bottle while masked revelers and a white-faced Pierrot crowd behind her. Confetti falls across a blue night. The firm named is A. Nicolau d'Almeida & Co. of Porto. Vercasson printed the poster in Paris in 1911.",
  [R('impr. Vercasson')])
C(52, 'Champagne Vicomte de Castellane', 1922, 'man, striped doublet, plumed hat, bottle, champagne, épernay, red cross label',
  "A man in a red and white striped doublet and a plumed hat holds a bottle up to look at it. A champagne label with a red cross is tied across his chest. The poster is from 1922. This copy is in the Bibliothèque nationale de France.",
  [BNF])
C(54, 'Champagne de Rochegré', 1910, 'woman, black dress, gloves, feathered hat, champagne glass, épernay, orange ground',
  "A woman in a black dress, long gloves and a feathered hat sips from a champagne glass on an orange ground. The top line gives the owner as the house of J. B. Chamonard in Épernay. The poster dates from 1910. Cappiello was born in Livorno and had no formal art training.",
  [FL], score=225)
C(55, "Citronnade à l'Ananas, Liqueurs Briottet", 1904, 'woman, red hair, yellow dress, glass, bottle, lemonade, pineapple, liqueur',
  "A red-haired woman in a yellow dress drinks from a small glass and holds the bottle in her other hand. The drink is a pineapple lemonade from the liqueur maker Briottet. Vercasson printed the sheet in Paris in 1904. Cappiello had settled in the city for good in 1898.",
  [R('impr. Vercasson'), FP])
C(57, 'Cognac Albert Robin', 1908, 'bird, pheasant, long tail, barrel, cognac, brandy, gray ground',
  "A red and gold bird with a long streaming tail perches on a cognac barrel. The ground is plain dark gray, with the name in green block letters. Vercasson printed the poster in 1908.",
  [V], sj='DB')
C(62, 'Cognac Gautier Frères', 1911, 'woman, yellow dress, grapes, running, cognac, brandy, blue ground',
  "A woman in a yellow dress runs forward with her arms full of green and red grapes. The lettering sits in yellow on deep blue. The poster is from 1911, when Cappiello was working for the Paris printer Vercasson.",
  [V, FH])
C(65, 'Coñac del Caballo Verde', 1905, 'rider, green horse, blond hair, yellow, brandy, cognac, spain, rioja, logroño',
  "A rider in yellow, blond hair flying, twists in the saddle of a green horse and points upward. The brandy is named for the green horse and was sold by the Bodegas Franco-Españolas of Logroño. Vercasson printed the sheet at 43 rue de Lancry in Paris in 1905.",
  [R('impr. Vercasson, 43 rue de Lancry')], score=225)
C(67, 'Crémant du Roi, Veuve Amiot', 1922, 'king, harlequin, crown, ermine cloak, glass, sparkling wine, cases, saumur',
  "A king in a harlequin-checked suit, a crown and an ermine-trimmed cloak raises a glass beside cases of wine. The sparkling wine comes from Saint-Hilaire-Saint-Florent, named at the foot. The poster is from 1922. Cappiello had stopped commercial work during the First World War to serve as an interpreter for the Italian army.",
  [FW])
C(72, 'Cognac Monnet, Du Soleil dans un Verre', 1927, 'woman, red fringed dress, glowing glass, sun rays, cognac, brandy, black ground, art deco',
  "A woman in a fringed red dress hugs a glass that glows like a lamp, with rays streaming behind her. The line beneath reads sunshine in a glass. Devambez issued the poster in 1927 on a sheet two meters tall.",
  [DV, R('200 x 130 cm')], score=230)
C(76, 'Eau-de-Vie Dejean', 1912, 'gilded dancer, crown, gold, bottle, brandy, eau de vie, dark ground',
  "A gilded dancer in a tall pointed crown kneels with a bottle of Dejean brandy against a dark quilted ground. The name Denis Frères appears above the lettering. Vercasson printed the poster in Paris in 1912. By then Cappiello had worked with the printer for more than a decade.",
  [R('impr. Vercasson'), FV])
C(82, 'Florio S. O. M.', 1911, 'three women, globe, bottles, marsala, wine, yellow red pink dresses, blue ground',
  "Three women in yellow, red and pink dresses balance on a dark globe, each lifting a bottle overhead. Only the name Florio and the letters S. O. M. appear. The poster dates from 1911 and stands two meters tall.",
  [RX(r'width=200\|height=130'), BNF])
C(84, 'Zym, Vin Tonique Apéritif', 1912, 'black panther, bottles, red cloth, oval, tonic wine, aperitif, turin 1911',
  "A black panther in a red saddlecloth stands on a blue block, carrying a load of bottles that fans out like a tail. The top line cites a grand prize at the Turin exhibition of 1911. The tonic wine is sold as made to Doctor Doyen's formula. The poster is dated 1912.",
  [R('Grand Prix. Exposition de Turin 1911. Zym vin, tonique, apéritif')], sj='DB')
C(86, 'La Marquisette, Liqueur de Dessert', 1904, 'two women, café table, laughing, hats, decanter, liqueur, belle époque',
  "Two women lean together laughing at a café table, one in yellow, one in black with a hat of red flowers. A decanter of the dessert liqueur stands on the cloth. Vercasson printed the poster in Paris in 1904. Cappiello had come to posters from caricature.",
  [R('impr. Vercasson'), FC])
C(96, 'Martell, Cognac', 1906, 'faun, satyr, yellow, grapes, bird, cognac, brandy, violet ground',
  "A yellow faun strides across a violet ground with a bunch of grapes as big as himself on his back. A small bird rides the vine stem above him. The poster for Martell cognac is from 1906. This copy is in the Bibliothèque nationale de France.",
  [BNF], score=225, sj='GD')
C(102, 'Mugnier, Apéritif au Vin de Bourgogne', 1912, 'woman, red hair, dancing, steps, bottle, wine glass, aperitif, burgundy',
  "A red-haired woman in a swirling skirt dances down a flight of steps, a bottle in one hand and a glass of red wine in the other. Mugnier was an aperitif made with Burgundy wine. The poster dates from 1912, from Cappiello's years with the printer Vercasson.",
  [V, FH])
C(106, 'Fonseca Costa & Ca., Os Melhores Vinhos de Meza Portuguezes', 1908, 'rooster, cock, grapes, wine, portugal, lisbon, table wine',
  "An orange rooster struts among bunches of purple grapes on a dark ground. The Portuguese lettering claims the best table wines of Portugal for Fonseca Costa & Co. of Lisbon. The poster dates from 1908.",
  [R('Os Melhores vinhos de meza portuguezes. Fonseca Costa & Ca. Lisboa')], sj='DB')
C(112, 'Porto-Quina Constantino', 1911, 'face, red hair, red cheeks, glass, port, tonic wine, circle, portugal',
  "A round, red-cheeked face under a mop of red hair beams at a small glass held up in one hand. The face fills a circle on a black ground. The poster for Constantino's port tonic dates from 1911 and is two meters tall.",
  [RX(r'width=200\|height=130')])
C(114, 'Pur Champagne, Damery-Épernay', 1902, 'woman, red dress, red hat, champagne, pouring, flute, belle époque',
  "A woman in a red dress and a huge red hat pours champagne into a flute at arm's length. The line at the foot names an association of Champagne winegrowers. P. Vercasson printed the poster in Paris in 1902, two years into his contract with Cappiello.",
  [R('impr. P. Vercasson'), FV], score=225)
C(116, 'Relsky, Vodka and Kümmel', 1925, 'man, red beard, fur hat, vodka, kummel, face, art deco',
  "A man's face peers out between a tall fur hat and a red beard that fills half the sheet. The poster sells Relsky vodka and kümmel. It is dated to about 1925, in the years when Cappiello worked under contract to Devambez.",
  [R('{{circa|1925}}'), FD, FR], dl='ca. 1925', an="The date is the Commons file's, about 1925, taken from a poster dealer's page; the poster is signed.")
C(127, 'Tog Quinquina', 1905, 'woman, mule, blue dress, shawl, bottle, quinquina, tonic wine, yellow ground, perpignan',
  "A woman in a blue dress and a fringed shawl rides a black mule in red harness and waves a bottle. The ground is flat yellow. Albert Trilles of Perpignan sold the tonic wine. The poster dates from 1905.",
  [R('Tog. Quinquina. Albert Trilles-Perpignan')])
C(136, 'Vinhos do Porto de J. H. Andresen', 1911, 'rooster head, figure, green tights, glass, star, port wine, portugal, black ground',
  "A figure with a rooster's head, dressed in dark green tights, raises a glass that shines like a star. The lettering down the left names the port house J. H. Andresen of Porto. Vercasson printed the poster in 1911. The bright figure alone on a dark ground was Cappiello's formula.",
  [V, FB], score=225, sj='DB')
C(140, 'Vins Fins de Xérez, Pedro Domecq', 1905, 'tiger, yellow tiger, drinking, bottle, sherry, jerez, spain, black ground',
  "A yellow tiger sits back on its haunches and tips a bottle into its mouth. The French lettering sells the sherries of Pedro Domecq of Jerez de la Frontera, a house founded in 1730. Vercasson printed the sheet in Paris in 1905. It is two meters tall.",
  [R('impr. Vercasson, 43 rue de Lancry'), R('199 x 128 cm')], score=230, sj='DB')
C(576, 'Folies-Bergère, Tous les Soirs Spectacle Varié', 1900, 'dancer, red hair, pink dress, kick, black hat, music hall, cabaret, paris, yellow ground, theater',
  "A red-haired dancer in a pink dress kicks up her skirts on a yellow ground. The lettering promises a variety show every evening at the Folies-Bergère. Chaix printed the poster in Paris in 1900. Cappiello had turned to posters only the year before.",
  [R('Impr. Chaix (Atelier Chéret) (Paris)'), FF], score=230)
C(584, 'Odette Dulac', 1900, 'woman, red hair, green gown, flower, singer, theater, blue brushwork, belle époque',
  "A red-haired woman in a pale green gown smiles and holds a flower, against a patch of dark blue brushwork. Her name, Odette Dulac, arcs across the top in red. Vercasson printed the poster in 1900, the year Cappiello signed an exclusive contract with him.",
  [R('impr. Vercasson'), FV])
