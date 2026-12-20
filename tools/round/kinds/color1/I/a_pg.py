# Sergei Prokudin-Gorsky, color photographs of the Russian Empire, 1905 to 1915. Library of Congress, Walter Frankhauser's 2000-2001 color renderings.
D.update(mr=EU, region='Russia', mm=PH, sj='MG', emo='Yearning', kind='early color photography, color photograph, three-color photograph, russian empire', score=225,
         rights='No known restrictions on publication (Library of Congress). Color rendering by Walter Frankhauser for the Library of Congress. Free to use.',
         an='The picture is the color rendering Walter Frankhauser made for the Library of Congress in 2000 and 2001 from the three glass negatives.')
PG = 'Sergei Prokudin-Gorsky'; MED = 'Three-color photograph (glass negative, color rendering)'
T = 'prokudin-gorsky, early color photography, color photograph, russian empire, 1910s, three-color process, glass negative'
A = 'Sergey Prokudin-Gorsky'
CAR = W(A, 'Using a railway-car darkroom provided by Emperor Nicholas II')
FR = W(A, 'He created 122 color renderings using a method he called digichromatography and commented that each image took him around six to seven hours to align, clean and color-correct')
BUY = W(A, "The United States Library of Congress purchased the material from Prokudin-Gorsky's heirs in 1948 for $3,500–$5,000")
MEN = W(A, 'to study chemistry under Dmitri Mendeleev'); MIE = W(A, 'spent 6 weeks studying colour sensitization and three-colour photography with photochemistry professor Adolf Miethe')
TOL = W(A, "Perhaps Prokudin-Gorsky's best-known work during his lifetime was his color portrait of Leo Tolstoy")
TSAR = W(A, 'and to Tsar Nicholas II and his family in 1909'); FILT = W(A, 'one taken through a red filter, one through a green filter, and one through a blue filter')
FRI = W(A, 'anything in the scene that did not hold steady during the entire operation would exhibit colored "fringes" around its edges')
CONF = W(A, 'about half of the photos were confiscated by Russian authorities for containing material they deemed strategically sensitive')
SCH = W(A, 'his ultimate goal was to educate the schoolchildren of Russia with his "optical color projections"')
LUM = W(A, 'He was one of the favored few the Lumière Brothers introduced to their new product in 1906')
DIED = W(A, 'He died in Paris on 27 September 1944, a month after the Liberation of Paris')
BASE = W(A, 'were finally stored in the basement of a Parisian apartment building')
EXH = W(A, 'In 2001, the Library of Congress produced an exhibition from these, The Empire That Was Russia')
N1902 = W(A, 'The library counted 1,902 negatives and 710 album prints')
EXP = W(A, 'Prokudin-Gorsky described the exposure as taking one to three seconds')
STU = W(A, 'In 1901, Prokudin-Gorsky established a photographic studio and laboratory in Saint Petersburg')
PERM = W(A, 'two permits that granted him access to restricted areas')
PLATE = R('glass, b&w, three-color separation ; 24 x 9 cm')
def al(k): return RX(r'in album: [^,]+')
def cap(t): return R(t)
MAR = 'Views along the Mariinskii Canal'
E('P2', 'Pinkhus Karlinskii, Supervisor of the Chernigov Floodgate', PG, '1909', 1909, MED, T + ', portrait, old man, canal, mariinsky canal, floodgate, ferry',
  "An old man in a long black coat stands on a wooden dock with a tall pole, a canal and its stone lock behind him. Prokudin-Gorsky noted that Karlinskii was 84 and had served for 66 years. The canal links the Volga to the Baltic.",
  [cap('Prokudin-Gorskii noted that Karlinskii was eighty-four years old and had served for sixty-six years'), cap('to link the extensive river system of the Volga')], score=245)
E('P5', 'Wooden Church of the Transfiguration, Pidma', PG, '1909', 1909, MED, T + ', wooden church, architecture, village, carved',
  "A wooden church in yellow and red, with a tall tented roof painted green, stands among small outbuildings in a field. It is in the village of Pidma. Prokudin-Gorsky traveled from 1909 in a railway-car darkroom provided by Nicholas II.",
  [R('Wooden Church of the Transfiguration of Our Lord. The village of Pidma'), CAR])
E('P8', 'Group of Children on a Hillside near White Lake', PG, '1909', 1909, MED, T + ', children, hillside, church, countryside, group',
  "A row of children in bright clothes sit and sprawl on a green slope below a white church with a green dome. A small child in pale blue stands at the left. The hillside is near White Lake, in northern Russia.",
  [cap('Children sit on the side of a hill near a church and bell-tower in the countryside near White Lake')])
E('P9', 'Girl with Strawberries', PG, '1909', 1909, MED, T + ', girl, berries, peasant dress, purple, village',
  "A girl in a purple dress and white blouse stands on a village path, holding out a plate of strawberries. Log houses stand behind her. The picture is made from three exposures, taken through red, green and blue filters.",
  [R('Girl with strawberries'), FILT])
E('P10', 'Peasant Girls', PG, '1909', 1909, MED, T + ', peasant girls, dresses, red, purple, log house, berries',
  "Three young women in red, purple and pink dresses stand in front of a log house, holding out berries on plates. Prokudin-Gorsky's best-known picture in his own lifetime was a color portrait of Leo Tolstoy.",
  [R('Peasant girls. [Russian Empire]'), TOL])
E('P11', "Some of the Tsar's Gifts, Goritskii Monastery", PG, '1909', 1909, MED, T + ', still life, gospel, chalice, gold, monastery treasure',
  "A jeweled gospel book with enamel icons stands on a table between gold chalices and a domed vessel, against a red door. They were gifts from the tsar to the Goritskii Monastery. Prokudin-Gorsky showed his work to Nicholas II and his family in 1909.",
  [R("Some of the Tsar's gifts. [Goritskii Monastery"), TSAR])
E('P13', 'In Little Russia (Ukraine)', PG, 'between 1905 and 1915', 1910, MED, T + ', ukraine, peasant woman, headscarf, fence, village',
  "A woman in a white headscarf and embroidered blouse sits on a wooden bench by a fence, her hands in her lap. A whitewashed house stands behind her. The Library's caption says Little Russia, meaning Ukraine.",
  [R('In Little Russia [i.e. Ukraine]')], region='Ukraine')
E('P14', 'On the Oredezh River near Siverskaia Station', PG, 'between 1905 and 1915', 1910, MED, T + ', landscape, river, red cliff, sandstone, trees',
  "A red sandstone cliff rises above a still, dark river, with birches and pines along the far bank. The place is south of Saint Petersburg. Prokudin-Gorsky had opened a studio and laboratory in Saint Petersburg in 1901.",
  [R('On the Ordezh River near the Siverskaia Station'), STU])
E('P16', 'Locomotive and Coal Car at a Railroad Yard', PG, 'between 1905 and 1915', 1910, MED, T + ', locomotive, train, steam engine, green, railway',
  "A green steam locomotive and its coal car stand on the tracks beside a long brick building. A man leans from the cab. Prokudin-Gorsky had two permits that let him into restricted places such as railways.",
  [R('[Locomotive and coal car at a railroad yard]'), PERM], emo='Resolve')
E('P17', 'Detail of the Church of the Resurrection on the Blood', PG, 'between 1905 and 1915', 1910, MED, T + ', saint petersburg, church, mosaic, wrought iron, savior on spilled blood',
  "Patterned domes and tiled walls rise behind a curving wrought-iron fence and a lamp post. The church stands in Saint Petersburg. Prokudin-Gorsky studied chemistry there under Dmitri Mendeleev.",
  [R('Detail of church [of the Resurrection on the Blood]'), MEN], region='Russia (Saint Petersburg)')
E('P19', 'Study near the Kivach Waterfall', PG, '1915', 1915, MED, T + ', waterfall, rapids, river, karelia, man on rocks',
  "A man in a white shirt sits on dark rocks beside the Suna River, where the water runs white and blurred. The long exposures turned moving water into a soft haze. He described them as taking one to three seconds.",
  [R('Study near the Kivach waterfall. [Suna River]'), EXP])
E('P22', 'Group: Prokudin-Gorsky with Two Others, Murman', PG, '1915', 1915, MED, T + ', self-portrait, photographer, group, railway, murmansk',
  "Three men sit on a bank by the railway, the photographer in the middle in a white cap and long coat. The Library's title records his own caption: myself with two others. He made it on the Murmansk Railway in 1915.",
  [R('Group. (Myself with two others, Murman)'), R('Views along the Murmansk Railway')], score=240)
E('P23', 'View of the Solovetskii Monastery from Land', PG, '1915', 1915, MED, T + ', monastery, fortress walls, solovki, white sea, island',
  "Thick stone walls with round towers and wooden roofs ring the monastery, its white bell tower rising behind. Founded in the fifteenth century on an island in the White Sea, it later held the first major camp of the Gulag.",
  [cap('founded in the early fifteenth century on an island in the White Sea'), cap('became the site of the first major concentration camp of the Gulag system')], emo='Melancholy')
E('P24', 'Compound Steam Engine with a Schmidt Superheater', PG, '1910', 1910, MED, T + ', locomotive, steam engine, train, ural mountains, railway',
  "A black locomotive numbered 182 stands on the tracks between Perm and Ekaterinburg, trimmed in red. The car behind is thought to be Prokudin-Gorsky's own traveling darkroom and living quarters.",
  [cap('The rail car in the background is thought to be Prokudin-Gorskii\'s traveling photographic laboratory and living quarters')], emo='Resolve')
E('P25', 'Molding an Artistic Casting, Kasli Iron Works', PG, '1910', 1910, MED, T + ', foundry, workers, iron casting, factory, ural mountains',
  "Two men in a dim workshop bend over sand molds at a bench, lit from a window. The Kasli works, founded in 1747, were known for their cast iron and had more than three thousand workers.",
  [cap('Founded in 1747, the Kasli Iron Works'), cap('which numbered over three thousand persons at the time this photograph was taken')], emo='Resolve')
E('P27', 'Joining Shop for Scabbards, Zlatoust Plant', PG, '1910', 1910, MED, T + ', workshop, factory, machines, belts, zlatoust',
  "A long workshop is crowded with lathes and belt-driven machines, wooden scabbards piled at the front. It made scabbards at the Zlatoust plant in the Urals. About half his negatives were confiscated on his way out of Russia as too sensitive for wartime.",
  [R('Joining shop for the production of scabbards at the Zlatoust plant'), CONF], emo='Resolve')
E('P28', 'Three Generations: A. P. Kalganov with Son and Granddaughter', PG, '1910', 1910, MED, T + ', portrait, family, three generations, zlatoust, beard',
  "A bearded old man in a long dark coat stands between a younger man and a young woman. They wear modern dress, in front of a blue house. The son and granddaughter worked at the Zlatoust arms plant.",
  [cap('The son and granddaughter are employed at the Zlatoust Arms Plant')], score=235)
E('P31', 'Work at the Bakalskii Mine', PG, '1910', 1910, MED, T + ', mine, horse cart, family, iron ore, ural mountains',
  "A horse and cart stand in a reddish pit among men and boys with shovels, the rock face behind them. It was a small family mining operation in the Bakaly hills of the Urals.",
  [cap('The Bakaly hills'), cap('provide the locale for a small-scale family mining operation')], emo='Resolve')
E('P32', 'Bashkir Woman in Folk Costume', PG, '1910', 1910, MED, T + ', bashkir, woman, folk costume, red headscarf, doorway',
  "A woman in a red headscarf and a long dress hung with coins sits on the steps of a weathered log house. Prokudin-Gorsky meant his color projections to teach Russian schoolchildren about the empire.",
  [R('Bashkir woman in a folk costume'), SCH])
E('P33', 'General View of Artvin from the Town of Svet', PG, 'between 1905 and 1915', 1910, MED, T + ', artvin, mountains, town, hillside, caucasus',
  "A town of white houses spreads over a green mountainside, with taller peaks fading into haze behind. Artvin was then in the Russian Empire and is in Turkey today.",
  [R('General view of Artvin from the small town of Svet')], region='Turkey')
E('P35', 'Mullahs in the Aziziia Mosque, Batum', PG, 'between 1905 and 1915', 1910, MED, T + ', mullahs, mosque, turbans, batumi, group portrait',
  "Five men in robes and white turbans pose on the steps of a mosque, two seated and three standing. The picture was taken in Batum, today Batumi in Georgia.",
  [R('Mullahs in mosque. Aziziia. Batum')], region='Georgia')
E('P36', 'Moozo Bamboo, Chakva', PG, 'between 1905 and 1915', 1910, MED, T + ', bamboo, grove, green, georgia, plantation',
  "Tall green and yellow bamboo stems crowd the frame, and a man in black stands half hidden among them. Chakva, on the Black Sea coast, grew tea and other warm-climate crops.",
  [R('Moozo bamboo. Chakva'), R('Views in the Caucasus and Black Sea area')], region='Georgia')
E('P38', 'Chinese Foreman Lau-Dzhen-Dzhau, Chakva Tea Factory', PG, 'between 1905 and 1915', 1910, MED, T + ', portrait, tea plantation, chinese, blue robe, georgia',
  "A man in a long blue robe and dark cap stands among young tea plants on red earth. He was the Chinese foreman of the tea farm at Chakva, just north of Batumi.",
  [cap('A Chinese foreman poses with established tea plants and new plantings at a tea farm and processing plant in Chakva')], region='Georgia', score=235)
E('P39', 'Group of Workers Harvesting Tea, Chakva', PG, 'between 1905 and 1915', 1910, MED, T + ', tea harvest, women workers, greek, baskets, hills',
  "Women with baskets on their hips pose in rows of tea bushes that cover a rolling hill. Prokudin-Gorsky identified them as Greeks. The Black Sea coast had a Greek minority going back centuries.",
  [cap('Workers, identified by Prokudin-Gorskii as Greeks'), cap('had a significant Greek minority')], region='Georgia')
E('P41', 'Monastery Ponds, Novyi Afon', PG, 'between 1905 and 1915', 1910, MED, T + ', pond, willow, wooden house, water, abkhazia',
  "A weathered wooden house sits on a pond under a weeping willow, its reflection in the water. The ponds belonged to the monastery at Novyi Afon on the Black Sea coast.",
  [R('Monastery ponds. Novyi Afon')], region='Georgia')
E('P45', 'Georgian Woman', PG, 'between 1905 and 1915', 1910, MED, T + ', portrait, georgian woman, costume, carpet, veil',
  "A woman in a long dark dress with red embroidery and a white veil stands on a patterned red carpet outdoors. The three exposures needed a sitter to hold still, or colors would fringe at the edges.",
  [R('Georgian women [i.e. woman]'), FRI], region='Georgia', score=235)
E('P46', 'View of Tiflis from the Botanic Mountain', PG, 'between 1905 and 1915', 1910, MED, T + ', tbilisi, city view, panorama, caucasus',
  "The city fills a valley under bare ridges, a sea of roofs running to the hills. Tiflis, today Tbilisi, had about 160,000 people of many nations at the time.",
  [cap('The city today is Tbilisi'), cap('had a multinational population of 160,000')], region='Georgia')
E('P47', "Mugan: A Settler's Family, Grafovka", PG, 'between 1905 and 1915', 1910, MED, T + ', family, settlers, children, mugan steppe, azerbaijan',
  "A bearded man, a woman in a headscarf and five children sit against a whitewashed house, squinting in the sun. They were Russian settlers on the Mugan steppe, near the border with Persia.",
  [cap('Ethnic Russian settlers to the Mugan Steppe region'), cap('The region is immediately north of the border with Persia')], region='Azerbaijan')
E('P48', 'Dagestani Man', PG, 'between 1905 and 1915', 1910, MED, T + ', portrait, dagestan, man, dagger, caucasus, rocks',
  "A man in a dark coat with cartridge pockets and a tall fur hat sits on a boulder, a dagger at his side. Dagestan is home to many peoples, among them Avars, Lezgins and Kumyks.",
  [R('Dagestani types'), cap('including Avars, Lezgi, Noghay, Kumuck, and Tabasarans')], region='Russia (Dagestan)')
E('P49', 'Dagestani Couple', PG, 'between 1905 and 1915', 1910, MED, T + ', portrait, couple, dagestan, gunib, mountains',
  "A man in a fur hat and a woman in a dark patterned dress and headscarf stand on a terrace above deep mountain valleys. They were photographed at Gunib in the Caucasus.",
  [cap('in the mountainous interior region of Gunib')], region='Russia (Dagestan)')
E('P50', 'Dagestani Man and Woman, Seated', PG, 'between 1905 and 1915', 1910, MED, T + ', portrait, couple, dagestan, mountains',
  "A man in a pale coat with a dagger and a woman in black sit side by side on chairs, bare hills rising behind them. The Library of Congress bought the negatives from his heirs in 1948.",
  [R('Dagestani types'), BUY], region='Russia (Dagestan)')
E('P52', "Iconostasis in Borodino's Church", PG, '1911', 1911, MED, T + ', iconostasis, church interior, gold, icons, borodino',
  "A carved and gilded icon screen fills the end of a church. An icon of a saint stands at the right. He photographed Borodino in 1911 for a series on Napoleon's campaign.",
  [R("Iconostasis in Borodino's church"), R('Views of the Napoleonic campaign area')], emo='Sublime')
E('P53', 'In the Borodino Museum', PG, '1911', 1911, MED, T + ', museum, interior, portraits, muskets, borodino, napoleon',
  "Framed portraits and prints crowd a green wall above a table of old muskets and swords. It is a room in the museum on the Borodino battlefield. Prokudin-Gorsky died in Paris in 1944, a month after its liberation.",
  [R('In the Borodino Museum'), DIED])
E('P54', 'Miraculous Icon of the Mother of God Odigitria, Smolensk', PG, '1912', 1912, MED, T + ', icon, shrine, church interior, smolensk, gold',
  "A gilded canopy on columns rises over a shrine, with the great icon screen glinting behind it. The shrine holds the miracle-working icon long tied to Smolensk.",
  [cap('At the right is a special shrine for the miracle-working icon known as "Odigitria," traditionally associated with the city of Smolensk')], emo='Sublime')
E('P56', 'Shir-Dar Minaret and Dome from Tillia-Kari, Samarkand', PG, 'between 1905 and 1915', 1910, MED, T + ', samarkand, registan, tiles, minaret, dome, islamic architecture, blue',
  "Blue and white tilework covers a minaret and a ribbed dome, close up against the sky. The Shir-Dar madrasa on the Registan was built between 1619 and 1636.",
  [cap('This madrasa, constructed 1619-1636')], region='Uzbekistan', mr=SA, emo='Sublime', score=240)
E('P57', 'Shah-i-Zinda in the Evening, Samarkand', PG, 'between 1905 and 1915', 1910, MED, T + ', samarkand, necropolis, domes, mausoleum, evening, mountains',
  "A cluster of domed tombs sits on a low rise in evening light, with mountains along the horizon. The Shah-i-Zinda holds graves and mortuary chapels for the women of Timur's dynasties.",
  [cap('a complex of graves and mortuary chapels built over many centuries for the women of the dynasties descended from Timur')], region='Uzbekistan', mr=SA, emo='Melancholy')
E('P58', 'Elderly Man (Babaika), Samarkand', PG, 'between 1905 and 1915', 1910, MED, T + ', portrait, old man, birds, snow, white turban, samarkand',
  "An old man in a long brown coat and white turban stands in snow among bare trees, holding birds he has just caught. Prokudin-Gorsky had been shown Lumière's autochrome plates in 1906, but kept to his three-negative method.",
  [cap('holds birds he has just caught'), LUM], region='Uzbekistan', mr=SA, score=240)
E('P59', 'Woman in a Veil, Samarkand', PG, 'between 1905 and 1915', 1910, MED, T + ', woman, paranja, veil, blue, door, samarkand',
  "A figure covered head to foot in a blue robe stands beside a weathered wooden door in a mud wall. The Library's record calls her a Sart woman, an old name for settled people of the region.",
  [R('Sart woman. Samarkand')], region='Uzbekistan', mr=SA)
E('P60', 'Group of Men and Boys, Samarkand', PG, 'between 1905 and 1915', 1910, MED, T + ', group, men, boys, robes, samarkand, mud wall',
  "Men and boys in striped and red robes and turbans sit and stand before a crumbling clay wall. The Library's title is Sart types. Its 2001 exhibition, The Empire That Was Russia, was made from these renderings.",
  [R('Sart types. Samarkand'), EXH], region='Uzbekistan', mr=SA)
E('P61', 'Jewish Children with Their Teacher, Samarkand', PG, 'between 1905 and 1915', 1910, MED, T + ', jewish children, teacher, school, samarkand, robes',
  "Boys in bright striped robes stand around a table where a bearded teacher sits with a book, on a veranda. Samarkand on the Silk Road had Tajik, Persian, Uzbek, Arab, Jewish and Russian residents.",
  [cap('Prokudin-Gorskii captures here a group of Jewish boys, in traditional dress, studying with their teacher'), cap('including Tajiks, Persians, Uzbeks, Arabs, Jews, and Russians')], region='Uzbekistan', mr=SA)
E('P62', 'Stork on a Palace Wall, Bukhara', PG, 'between 1905 and 1915', 1910, MED, T + ', stork, nest, bukhara, brick wall, palace',
  "A stork stands in its nest on top of a high brick wall, a carved window below. Among the Turkic peoples the stork was a sign of good luck.",
  [cap('A stork, traditionally a symbol of good luck among the Turkic peoples, sits in her nest at the top of a palace wall in Bukhara')], region='Uzbekistan', mr=SA)
E('P63', 'Bayga, Samarkand', PG, 'between 1905 and 1915', 1910, MED, T + ', horsemen, game, crowd, kokpar, buzkashi, samarkand',
  "Hundreds of horsemen swarm over a dusty hillside in a game of bayga, a contest on horseback. Movement during the three exposures blurs the riders into soft shapes.",
  [R('Bayga. Samarkand'), FRI], region='Uzbekistan', mr=SA)
E('P64', 'Fabric Merchant, Samarkand', PG, 'between 1905 and 1915', 1910, MED, T + ', merchant, market stall, textiles, carpets, samarkand',
  "A merchant sits cross-legged in his stall among stacks of silk, cotton and wool cloth, carpets laid at his feet. A framed page of the Koran hangs at the top.",
  [cap('A framed page of the Koran hangs at the top of the stall')], region='Uzbekistan', mr=SA)
E('P65', 'Melon Vendor, Samarkand', PG, 'between 1905 and 1915', 1910, MED, T + ', melons, market, vendor, samarkand, still life',
  "Melons and gourds are piled in a pyramid on a wooden stall under a rough awning, the vendor seated behind. He sold locally grown melons in the Samarkand market.",
  [cap('a vendor of locally grown melons poses at his stand in the marketplace of Samarkand')], region='Uzbekistan', mr=SA)
E('P66', 'Nazar Magomet, Golodnaia Steppe', PG, 'between 1905 and 1915', 1910, MED, T + ', horseman, steppe, mud house, uzbekistan',
  "A rider pauses beside a small mud-brick house on a flat, grassy plain. The Library's title gives the man's name, Nazar Magomet, and the place, the Golodnaia Steppe.",
  [R('Nazar Magomet. Golodnaia Steppe')], region='Uzbekistan', mr=SA)
E('P67', 'Nomadic Kirghiz on the Golodnaia Steppe', PG, 'between 1905 and 1915', 1910, MED, T + ', nomads, family, steppe, kazakh, children',
  "A young family in red and white sits in tall grass with their bundles, a child between them. The exhibit caption calls them Kazakhs, crossing the Hungry Steppe.",
  [cap('Shown here is a young Kazakh family in colorful traditional dress moving across the Golodnaia (or "Hungry") steppe')], region='Uzbekistan', mr=SA)
E('P68', 'Bukhara Official', PG, 'between 1905 and 1915', 1910, MED, T + ', portrait, bukhara, robe, ikat, official, turban',
  "A bearded man in a red and blue ikat robe and a white turban stands on a carved, painted porch. The Library's title calls him a Bukhara bureaucrat. His negatives were once kept in a basement in Paris.",
  [R('Bukhara bureaucrat. Bukhara'), BASE], region='Uzbekistan', mr=SA)
E('P69', 'Drying Nets on Lake Seliger', PG, '1910', 1910, MED, T + ', fishing nets, lake, water, poles, landscape',
  "Fishing nets hang from poles out over pale water, with a shoreline far off. Lake Seliger lies northwest of Moscow.",
  [R('Drying nets on Lake Seliger'), R('Views along the upper Volga River')], emo='Sublime')
E('P72', 'Cathedral of the Transfigured Savior and Church of the Entry into Jerusalem, Torzhok', PG, '1910', 1910, MED, T + ', torzhok, river, cathedral, reflection, town',
  "White churches with green domes line a riverbank, their reflections lying in the still water. It is Torzhok, on the upper Volga route.",
  [R('Cathedral of the Transfgured Saviour and the Church of the Entry into Jerusalem in Torzhok')], emo='Sublime')
E('P74', 'Church of the Resurrection in the Grove, Kostroma', PG, '1910', 1910, MED, T + ', kostroma, church, onion domes, green domes, painted',
  "Green onion domes crown a church whose walls are carved and painted in red and white. It was built in Kostroma in the 1650s.",
  [cap('was built in the 1650s')])
E('P75', 'Entrance into the Church of the Resurrection, Kostroma', PG, '1910', 1910, MED, T + ', kostroma, gateway, church, painted gate, tented roofs',
  "A painted gateway with three arches and a row of small tented towers leads into the churchyard. Each of Walter Frankhauser's renderings took him six to seven hours to align and clean.",
  [R('Entrance into the Church of the Resurrection. Kostroma'), FR])
E('P77', 'Panagias in the Vestry of the Ipatevskii Monastery, Kostroma', PG, '1911', 1911, MED, T + ', panagia, jewelry, enamel, icon, treasure, monastery',
  "Two jeweled pendants hang on a pale ground, one a silver star framing an enamel of the Virgin, the other a smaller oval set with stones. Bishops wear such panagias on the chest.",
  [R('Panagias [enkolpia]. In the vestry of the Ipatevskii Monastery. Kostroma')])
E('P78', 'Iconostasis in the Church of the Fedorov Mother of God, Yaroslavl', PG, '1911', 1911, MED, T + ', iconostasis, gold, church interior, yaroslavl, icons',
  "A dark, gilded icon screen rises in tiers under a clock-like roundel, candlesticks standing before it. The Library holds 1,902 of his negatives.",
  [R('Iconostasis in the summer Church of the Fedorov Mother of God. Yaroslavl'), N1902], emo='Sublime')
E('P79', 'Fresco on a Column, Church of Saint John Chrysostom, Yaroslavl', PG, '1911', 1911, MED, T + ', fresco, painted church, icon case, yaroslavl, blue',
  "Painted saints and scenes in blue and gold cover a column and walls, above a carved, gilded icon case. Prokudin-Gorsky studied three-color photography in Berlin with Adolf Miethe for six weeks.",
  [R('Fresco on a column in the Church of Saint John Chrysostom. Yaroslavl'), MIE], emo='Sublime')
E('P80', "Tiled Stove in the Prince's Chamber, Rostov Velikii", PG, '1911', 1911, MED, T + ', tiled stove, ceramic tiles, painted walls, interior, rostov',
  "A tall stove covered in raised ceramic tiles stands in a corner, the walls around it painted with flowers. The palace in Rostov the Great was built in the fifteenth century.",
  [cap('The palace was built in the fifteenth century in Rostov the Great')], emo='Sublime')
E('P81', "Tsar Aleksei Mikhailovich's Gospel and Tsar Mikhail Feodorovich's Sacramental Vessels", PG, '1911', 1911, MED, T + ', gospel, gold, chalice, purple, still life, treasure',
  "A gold gospel book stands upright between two gold chalices on a cloth, against deep purple drapery. They belonged to the first two Romanov tsars and were kept at the Trinity Monastery in Aleksandrov.",
  [R("Tsar Aleksei Mikhailovich's gospel and Tsar Mikhail Feodorovich's sacramental vessels. [Trinity Monastery, Aleksandrov]")], emo='Sublime')
E('P82', "Gospel of the Nun Varsanofiia, the Tsarevnas' Governess", PG, '1911', 1911, MED, T + ', gospel, gold cover, book, still life, treasure',
  "A gospel in a gold cover, worked in relief with figures, stands on a purple cloth against a white wall. It belonged to the nun Varsanofiia, governess to the tsar's daughters.",
  [R("Gospel belonging to the nun Varsanofiia, the tsarevnas' governess")], emo='Sublime')
E('P83', 'Dmitrievskii Cathedral, Vladimir', PG, '1911', 1911, MED, T + ', white stone, cathedral, vladimir, medieval architecture',
  "A white stone cathedral with a single gold dome stands in sunlight beside a pale house. It was built in Vladimir in the 1190s. It was the model for a cathedral in Washington, D.C.",
  [cap('built in the 1190s in the town of Vladimir'), cap('This church served as the model for the Cathedral of St. Nicholas')])
E('P90', 'Assumption Cathedral in the Dalmatov Monastery', PG, '1912', 1912, MED, T + ', cathedral, monastery, white, green domes, ural, siberia',
  "A white cathedral with clustered green domes stands behind a low wall on bare ground, under a blue sky. He photographed the Urals and western Siberia in 1912.",
  [R('Assumption Cathedral in the Dalmatov Monastery'), R('Views in the Ural Mountains and Western Siberia')])
E('P93', 'Sretensky Cathedral, Yalutorovsk', PG, '1912', 1912, MED, T + ', cathedral, siberia, green domes, white, bell tower',
  "A white cathedral and bell tower with green roofs rise behind a low white wall, the ground in front empty. Yalutorovsk is in western Siberia. About 3,500 negatives were in his hands before he left Russia.",
  [R('[Sretensky Cathedral in the city of Yalutorovsk]'), W(A, 'he had about 3,500 negatives')])
E('P100', 'Confluence of the Irtysh and Tobol Rivers, Tobolsk', PG, '1912', 1912, MED, T + ', river, siberia, tobolsk, landscape, cliffs',
  "A wide river sweeps in a curve below a steep pale bank, the land flat and green beyond. The Irtysh and Tobol meet here at Tobolsk in Siberia.",
  [R('Confluence of the Irtysh and Tobol rivers. [Tobolsk]')], emo='Sublime')
E('P104', 'Laying Concrete for the Dam Sluice, Beloomut', PG, '1912', 1912, MED, T + ', dam, construction, workers, timber, concrete, oka river',
  "Workers and foremen stand among rows of timber posts and beams in a shadowy pit, ready to pour a foundation. They were building a sluice dam across the Oka River southeast of Moscow.",
  [cap('preparations for pouring cement foundations for a sluice dam across the Oka River southeast of Moscow')], emo='Resolve')
E('P106', 'Detail of a Wall, Assumption Cathedral, Riazan', PG, '1912', 1912, MED, T + ', carved stone, cathedral wall, red, white, detail, riazan',
  "White carved stone columns climb a red wall in close-up, their surfaces covered in vines and patterns. The cathedral is in Riazan.",
  [R('Detail of a wall in the Assumption Cathedral. [Riazan]')])
E('P108', 'Cathedral of the Nativity of the Virgin, Suzdal', PG, '1912', 1912, MED, T + ', suzdal, cathedral, blue domes, kremlin, bell tower',
  "Blue domes with gold stars rise beside a white tented bell tower and red buildings. The cathedral, in the Suzdal kremlin, is the oldest church building in the town and dates to the twelfth century.",
  [cap("is the oldest church building in Suzdal'"), cap('which dates to the twelfth century')])
E('P109', 'Shroud with the Image of the Venerable Evfrosiniia, Suzdal', PG, '1912', 1912, MED, T + ', embroidered shroud, saint, nun, icon, suzdal',
  "A tall embroidered shroud of a nun in black robes hangs on a pale wall beside a painted door. It shows the Venerable Evfrosiniia of Suzdal.",
  [R('Shroud with image of the Venerable Evfrosiniia')])
E('P110', 'Woman in Profile at the Entrance to a Yurt', PG, 'between 1905 and 1915', 1910, MED, T + ', portrait, woman, yurt, carpet, central asia, nomad',
  "A woman in a long patterned robe and headdress stands in profile on a red carpet, at the doorway of a reed-walled yurt. The exhibit caption calls her Uzbek. The Russian government pressed the nomads of Turkestan to settle.",
  [cap('exerted strong pressure on the nomadic peoples to adopt a sedentary lifestyle')], region='Uzbekistan', mr=SA, score=240)
E('P111', 'Two Prisoners in Shackles', PG, 'between 1905 and 1915', 1910, MED, T + ', prisoners, shackles, chains, central asia, snow',
  "Two men in quilted robes and caps stand against a clay wall with chains running from their ankles. There is snow on the ground. No place is recorded.",
  [R('[Two prisoners in shackles]')], region='Uzbekistan', mr=SA, emo='Melancholy')
E('P112', 'Cotton Gin in a Mill, Probably Tashkent', PG, 'between 1905 and 1915', 1910, MED, T + ', machinery, cotton gin, factory, tashkent, industry',
  "A row of dark machines with large flywheels runs down a whitewashed hall with a checkered floor. The Library's record calls them cotton gins, probably in Tashkent.",
  [R('[Cotton gin (?), in interior of mill, probably in Tashkent]')], region='Uzbekistan', mr=SA, emo='Resolve')
E('P113', 'Trans-Siberian Railway Bridge over the Kama near Perm', PG, 'ca. 1910', 1910, MED, T + ', bridge, trans-siberian, river, green truss, perm',
  "A green steel truss bridge runs out over the river on stone piers, the spans shrinking into the distance. The Trans-Siberian ran more than 6,000 miles to the Pacific.",
  [cap('constructing a railroad over 6,000 miles')], emo='Resolve')
E('P114', 'Alternators in a Hydroelectric Station, Iolotan', PG, 'between 1905 and 1915', 1910, MED, T + ', generators, power station, machines, industry, turkmenistan',
  "Great gray alternators stand on a tiled floor in a bright hall, wires and switchboards along the walls. Their markings say they were made in Budapest. The station was at Iolotan on the Murghab River.",
  [R('Alternators made in Budapest, Hungary, in the power generating hall of a hydroelectric station in Iolotan on the Murghab River')], region='Turkmenistan', mr=SA, emo='Resolve')
E('P115', 'Four People Seated on a Carpet', PG, 'between 1905 and 1915', 1910, MED, T + ', group, carpet, textiles, women, central asia, red',
  "Two women in red and two men sit on a carpet before a backdrop of patterned textiles in red, black and gold. A white fur hat crowns one of the men.",
  [R('[Four people seated on a carpet, in front of a backdrop of textiles]')], region='Uzbekistan', mr=SA)
E('P116', 'Cotton Textile Mill, Probably Tashkent', PG, 'between 1905 and 1915', 1910, MED, T + ', textile mill, spinning machines, factory, tashkent, cotton',
  "Spinning machines run in a row under tall windows, their bobbins and belts catching the light. The mill made thread from locally grown cotton.",
  [cap('Shown here is the interior of a textile mill that produces thread from locally grown cotton')], region='Uzbekistan', mr=SA, emo='Resolve')
E('P117', 'Prisoners in a Zindan with a Guard', PG, 'between 1905 and 1915', 1910, MED, T + ', prison, zindan, guard, rifle, central asia',
  "Inmates look out through iron bars in a clay wall while a guard in a black coat and fur hat stands with a rifle. A zindan was in effect a pit with a low building over it.",
  [cap('a traditional Central Asian prison in essence a pit in the earth with a low structure built on top')], region='Uzbekistan', mr=SA, emo='Melancholy')
E('P118', 'Turkmen Man with a Loaded Camel', PG, 'between 1905 and 1915', 1910, MED, T + ', camel, turkmen, caravan, sacks, portrait',
  "A man in a red robe and tall black fur hat sits by a resting camel loaded with sacks. Camel caravans still carried most goods in Central Asia well into the railroad era.",
  [cap('Camel caravans remained the most common means of transporting food, raw materials, and manufactured goods in Central Asia well into the railroad era')], region='Turkmenistan', mr=SA, score=235)
E('P119', 'Bashkir Switchman', PG, '1910', 1910, MED, T + ', railway, switchman, tracks, bashkir, ural mountains',
  "A man in a dark coat stands where two railway tracks curve apart below red rock and green hills. He worked the switches near Ust-Katav in the Urals.",
  [cap('A Bashkir switch operator poses by the mainline of the railroad, near the town of Ust\' Katav')], score=235)
E('P120', 'View of the Nilov Monastery from Svetlitsa Island, Lake Seliger', PG, '1910', 1910, MED, T + ', monastery, lake, bridge, island, reflection',
  "A white monastery with silver domes stretches along an island, a long wooden bridge crossing the water toward it. It was closed in 1927 and returned to the Church in 1990.",
  [cap('The monastery was closed by the Soviet regime in 1927'), cap('In 1990 the property was returned to the Russian Orthodox Church')], emo='Sublime', score=240)
E('P121', 'Emir of Bukhara, Alim Khan', PG, '1911', 1911, MED, T + ', portrait, emir, bukhara, blue robe, silk, alim khan',
  "A bearded man in a blue silk robe patterned with flowers sits in a doorway, a sword in his hand and a turban on his head. Alim Khan was photographed in 1911, soon after he came to the throne. He fled to Afghanistan in 1920 and died there in 1944.",
  [cap('taken in 1911 shortly after his accession'), cap('the Emir fled to Afghanistan where he died in 1944')], region='Uzbekistan', mr=SA, emo='Resolve', score=250)
