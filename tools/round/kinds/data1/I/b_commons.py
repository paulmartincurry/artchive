# Data art from Wikimedia Commons: Bertillon, the service vicinal, Statistical Atlas of the United States, Willard, Hitchcock, Humboldt, Berghaus, Darton, Playfair, Minard, Haeckel, Booth.
def PD(who, died, made): return f'Public domain: {who} died in {died} and the work dates from {made} (Wikimedia Commons: {{lic}}). Free to use.'
TAGS = 'data art, data visualization, infographic, statistical graphics, information design, chart'
JB = 'Jacques Bertillon'; BT = 'Album de statistique graphique'; BNF = 'Bibliothèque nationale de France'
D.update(mr=EU, region='France', mm=DI, sj='MG', emo='Sublime', kind='data art, data visualization', museum=BNF, rights=PD('Jacques Bertillon', 1922, 'about 1890'), score=205,
         an='The plates are dated 1889 and the album is catalogued by the Bibliothèque nationale de France under Jacques Bertillon, author of the text; the date on the label is a placing.')
BX = 'Jacques Bertillon'
BORN = W(BX, 'Born in Paris, Bertillon was the son of statistician Louis Bertillon and the older brother of Alphonse Bertillon')
PHYS = W(BX, 'He was educated as a physician but turned to statistical analysis'); ICD = W(BX, 'introduced the Bertillon Classification of Causes of Death')
ICD2 = W(BX, "it was the precursor to today's International Statistical Classification of Diseases (ICD)")
SUIC = W(BX, 'he discovered the correlation between suicide rates and divorces'); OBIT = W(BX, 'he prepared a letter to several newspaper editors')
SH = W(BX, 'In 1880 he wrote La Statistique humaine en France')
BTAG = TAGS + ', paris, bertillon, statistics, 1889, french'
E('C63', f'Wholesale Fish Sales at the Central Halles ({BT})', JB, 'ca. 1890', 1890, 'Color lithograph', BTAG + ', fish market, les halles, bar chart',
  "Paired red and blue bars rise across three charts, counting fish sold wholesale at Les Halles, the central market of Paris. A printed legend sits between them. Bertillon trained as a physician before he turned to statistics.",
  [R('Bertillon, Jacques (1851-1922)'), PHYS], orig='Vente en gros du poisson aux Halles centrales')
E('C64', f'Tramway Receipts per Kilometer, Paris 1889 ({BT})', JB, 'ca. 1890', 1890, 'Color lithograph', BTAG + ', tramways, transport, map, radial',
  "Colored bands fan out from the center of a map of Paris, one for each tram line, their width set by takings per kilometer in 1889. Bertillon was the son of the statistician Louis Bertillon and the older brother of Alphonse, the police identification pioneer.",
  [R('Album de statistique graphique / Jacques Bertillon'), BORN], orig='Recettes kilométriques des lignes de tramways intra et extra-muros 1889')
E('C65', f'Freight Shipped from and Arriving in Paris by Rail and Waterway, 1889 ({BT})', JB, 'ca. 1890', 1890, 'Color lithograph', BTAG + ', freight, railways, seine, flow map',
  "Broad bands of green, purple, yellow and pink run along the Seine and the rail lines into Paris. Their width is the tonnage of goods carried in 1889. In 1880 Bertillon had written La Statistique humaine en France.",
  [R('Album de statistique graphique / Jacques Bertillon'), SH], orig="Tonnage des marchandises expédiées de Paris ou arrivées à Paris par les voies ferrées et par les voies navigables en 1889")
E('C69', f'The Insane in the Care of the Seine Department ({BT})', JB, 'ca. 1890', 1890, 'Color lithograph', BTAG + ', asylums, mental illness, bar chart, line graph',
  "A long run of pale blue bars climbs to the right, counting the people the Seine department kept in asylums year by year. Smaller charts beside it split them further. Bertillon later found a link between rates of suicide and divorce across Europe.",
  [R('Album de statistique graphique / Jacques Bertillon'), SUIC], orig='Aliénés au compte du département de la Seine')
E('C71', f'Operations of the Mont-de-Piété, Paris 1889 ({BT})', JB, 'ca. 1890', 1890, 'Color lithograph', BTAG + ', pawnshop, mont-de-piete, map, bar chart',
  "Red and yellow bars sit on a map of Paris, one pair at each branch of the Mont-de-Piété, the city's pawn office. A table below gives the year's figures. Bertillon chaired the committee behind the Bertillon Classification of Causes of Death in 1891 to 1893.",
  [R('Album de statistique graphique / Jacques Bertillon'), ICD], orig='Opérations du Mont de Piété, chef-lieu, succursales et bureaux auxiliaires')
E('C72', f'Telegraph and Postal Service, Paris 1880–1889 ({BT})', JB, 'ca. 1890', 1890, 'Color lithograph', BTAG + ', telegraph, post, area chart',
  "Tall jagged shapes in red, blue, yellow and purple stand side by side. Each tracks a kind of telegram or letter handled in Paris through the 1880s. Bertillon's classification of causes of death was the ancestor of the ICD, still published by the World Health Organization.",
  [R('Album de statistique graphique / Jacques Bertillon'), ICD2], orig='Service télégraphique et postal')
E('C73', f'Activity of the Paris Slaughterhouses ({BT})', JB, 'ca. 1890', 1890, 'Color lithograph', BTAG + ', slaughterhouses, meat, pie chart, bar chart',
  "Pink pie charts at the top divide the animals killed by abattoir, above columns of orange, red and yellow bars for the years. Bertillon died in Paris in 1922, after writing to newspaper editors to ask for his own obituary.",
  [R('Album de statistique graphique / Jacques Bertillon'), OBIT], orig='Mouvement des abattoirs')
E('C74', f'Paris City Tolls by Office and Kind of Receipt, 1889 ({BT})', JB, 'ca. 1890', 1890, 'Color lithograph', BTAG + ', octroi, tax, pie charts, map',
  "Pie charts of every size ring a map of Paris, one at each gate where the octroi, the city's toll on goods coming in, was paid. The sheet is one of twelve in the album held by the Bibliothèque nationale de France.",
  [R('btv1b52505495j}} (6/12)')], orig='Octroi de Paris, produits par bureaux et par nature de recette')
E('C76', 'Local Roads, Their Condition on 31 December 1880 (Album de statistique graphique du service vicinal)', 'French Ministry of the Interior', '1883', 1883, 'Color lithograph', TAGS + ', roads, france, bar chart, departments, 1883',
  "Crimson columns, one for each French department, rise to the right in three shades, for roads finished, roads being built and stretches still missing. The ministry published the album in 1883.",
  [R('Album de statistique graphique du service vicinal'), R('|date = 1883')], rights=PD('the French Ministry of the Interior', '1883 (government work, more than 100 years old)', 1883).replace('died in 1883 (government work, more than 100 years old)', 'published it in 1883, more than 100 years ago'),
  orig='Chemins vicinaux. Situation matérielle au 31 décembre 1880', an='', score=195)

# Statistical Atlas of the United States
D.update(mr=AM, region='United States', museum='Library of Congress, Geography and Map Division', score=205, an='')
FW = 'Francis Amasa Walker'; HG = 'Henry Gannett'
WA = W(FW, 'culminating in the publication of the first Statistical Atlas of the United States, which was unprecedented in its use of visual statistics and maps to report the census results')
WM = W(FW, 'a first-class medal from the International Geographical Congress'); WE = W(FW, 'would be the first in which emancipated African Americans would be fully counted in the census')
GG = W(HG, 'Gannett also was the geographer of the 10th United States Census in 1880, 11th Census in 1890, and the 12th Census in 1900')
GF = W(HG, 'described as the "father of mapmaking in America."')
STAG = TAGS + ', census, statistical atlas, united states, map, thematic map'
E('C102', 'Rain Chart of the United States (Statistical Atlas of the United States)', 'Francis Amasa Walker (ed.), United States Census Office', '1874', 1874, 'Color lithograph', STAG + ', rain, rainfall, climate, blue',
  "Shades of blue spread over a map of the United States, deepest on the Gulf coast and the Pacific Northwest, marking the year's rainfall. The plate is from the first Statistical Atlas of the United States, built on the 1870 census. Walker's atlas won a first-class medal from the International Geographical Congress.",
  [R('Sheet title|value=Rain Chart of the United States'), WA, WM], rights=PD('Francis Amasa Walker', 1897, 1874))
E('C106', 'Distribution of Woodland in Five Degrees of Density (Statistical Atlas of the United States)', 'Francis Amasa Walker (ed.), United States Census Office', '1874', 1874, 'Color lithograph', STAG + ', woodland, forest, trees, green',
  "Green shading marks the forests of the United States in five densities, heaviest along the Appalachians, the Great Lakes and the Pacific coast. The atlas was the first to report a census in maps and charts. The 1870 census was the first to count emancipated African Americans fully.",
  [R('Distribution of Woodland'), WA, WE], rights=PD('Francis Amasa Walker', 1897, 1874))
E('C109', 'Proportion of Whites of Foreign Parentage to All Whites, 1890 (Statistical Atlas of the United States)', 'Henry Gannett, United States Census Office', '1898', 1898, 'Color lithograph', STAG + ', immigration, foreign parentage, choropleth, red',
  "A map of the United States is shaded from pale cream to dark red by the share of white residents with a parent born abroad. The darkest shades lie across the North and the West. Henry Gannett, often called the father of American mapmaking, made the 1898 atlas.",
  [R('Proportion of Whites of foreign parentage to all Whites: 1890'), GF], rights=PD('Henry Gannett', 1914, 1898))
E('C112', 'Population of the United States, 1790 to 1820 (Statistical Atlas of the United States)', 'Henry Gannett, United States Census Office', '1898', 1898, 'Color lithograph', STAG + ', population, settlement, frontier, maps',
  "Four small maps of the eastern United States, for 1790, 1800, 1810 and 1820, show settled land in reddish brown spreading west from the coast. Gannett was geographer of the 1880, 1890 and 1900 censuses.",
  [R('Population of the United States (Excluding Indians not taxed): 1790 to 1820'), GG], rights=PD('Henry Gannett', 1914, 1898))
E('C120', 'Composition of the Foreign-Born Population, 1890 (Statistical Atlas of the United States)', 'Henry Gannett, United States Census Office', '1898', 1898, 'Color lithograph', STAG + ', immigration, pie charts, foreign born',
  "About fifty small pie charts sit in rows, one for each state and territory, split by birthplace in pink, black, blue, green and other colors. A key at the foot names the countries. The atlas reported the 1890 census.",
  [R('Composition of the foreign-born population: 1890'), GG], rights=PD('Henry Gannett', 1914, 1898))

# Timelines and trees
D.update(museum='', score=210)
EW = 'Emma Willard'
E('C127', "Willard's Chronographer of American History", 'Emma Willard', '1845', 1845, 'Engraving', TAGS + ', timeline, tree, history, american history, classroom, chronographer',
  "A great tree spreads its branches across four centuries of American history, its trunk lettered History of the U. States, with Columbus's discovery at the roots. A banner arches over the top. Willard published it as a classroom poster in 1845. She founded the Troy Female Seminary, which opened in 1821.",
  [R('Published as a classroom poster in the US in 1845'), W(EW, 'The Troy Female Seminary opened in September 1821')], rights=PD('Emma Willard', 1870, 1845), emo='Yearning')
EH = 'Edward Hitchcock'
E('C131', 'Paleontological Chart (Elementary Geology)', 'Edward Hitchcock', '1840', 1840, 'Hand-colored engraving', TAGS + ', tree of life, paleontology, plants, animals, geology, crowns',
  "Two trees rise through the layers of geological time, plants on the left and animals on the right, each topped by a crown. Hitchcock put the chart in his Elementary Geology in 1840 and kept it in every edition until 1859. He dropped it in 1860, after Darwin's On the Origin of Species.",
  [R('Edward Hitchcock 1840'), W(EH, 'The chart is present in all editions between 1840 and 1859'), W(EH, 'In the 1860 edition of Elementary Geology Hitchcock dropped the chart')],
  rights=PD('Edward Hitchcock', 1864, 1840), region='United States', mr=AM, emo='Sublime')
AH = 'Alexander von Humboldt'
E('C133', 'Geography of Plants in the Tropics: A Picture of Nature in the Andes (Naturgemälde)', 'Alexander von Humboldt and Aimé Bonpland', '1807', 1807, 'Hand-colored engraving', TAGS + ', humboldt, chimborazo, volcano, plant geography, altitude, mountain, ecology, naturgemalde',
  "A cutaway of Chimborazo, the snow-capped volcano, rises under a blue sky, its slopes lettered with the plants that grow at each height. Tables of measurements fill the sides. Humboldt designed it, and it was drawn in Paris in 1805. In 1802 he had climbed Chimborazo to 19,286 feet, a record for a Westerner.",
  [R('Entworfen von A. von Humbold, gezeichnet 1805 in Paris'), W(AH, 'in 1802 climbing the highest mountain in Ecuador to a height of 19,286 feet')],
  rights=PD('Alexander von Humboldt', 1859, 1807), museum='Zentralbibliothek Zürich', region='Ecuador', mr=AM, orig='Ideen zu einer Geographie der Pflanzen nebst einem Naturgemälde der Tropenländer', score=230)
BG = 'Heinrich Berghaus'
E('C145', 'Outline of Plant Geography (Physikalischer Atlas)', 'Heinrich Berghaus', '1838 (this copy 1849)', 1849, 'Hand-colored engraving', TAGS + ', plant geography, mountains, vegetation, world map, altitude',
  "Five mountains in a row, from the Andes to Lapland, are banded by the plants that grow at each height. Below is a world map colored by vegetation. Berghaus made the plate for Humboldt in 1838. His Physikalischer Atlas came out in Gotha between 1838 and 1848.",
  [R('Physikalischer Atlas'), W(BG, 'Umrisse Der Pflanzengeographie [Outline of plant geography] (1838), made for Humboldt'), W(BG, 'His greatest achievement was the Physikalischer Atlas (Gotha, 1838–1848)')],
  rights=PD('Heinrich Berghaus', 1884, 1849), museum='National Library of Poland, Warsaw', region='Germany', mr=EU, orig='Umrisse der Pflanzengeographie')
E('C157', 'Geological Profiles of Germany and the Riesengebirge (Physikalischer Atlas)', 'Heinrich Berghaus', '1845 (this copy 1849)', 1849, 'Hand-colored engraving', TAGS + ', geology, cross-section, mountains, profiles, strata, germany, paris basin',
  "Long strips of colored cross-sections, rock layer by rock layer, run under the mountains of Germany, around a map of the basin of Paris. The plate is dated 1845. Berghaus trained as a surveyor and joined the Prussian trigonometrical survey in 1816.",
  [R('Physikalischer Atlas'), W(BG, 'joined the staff of the Prussian trigonometrical survey in 1816')],
  rights=PD('Heinrich Berghaus', 1884, 1849), museum='National Library of Poland, Warsaw', region='Germany', mr=EU, orig='Geologische Profile von Deutschland im Allgemeinen und vom Riesengebirge im Besonderen')
E('C184', 'New and Improved View of the Comparative Heights of the Principal Mountains and Lengths of the Principal Rivers in the World', 'William Darton and W. R. Gardner', '1823', 1823, 'Hand-colored engraving', TAGS + ', mountains, rivers, comparative chart, geography',
  "The world's rivers hang side by side like ribbons from the top of the sheet. Its mountains pile up in a single range at the lower right. A table lists their heights. The chart is the first known to show mountains and rivers on the same plate.",
  [R('first known example of a comparative chart to depict both mountains and rivers in the same plate')],
  rights=PD('William Darton', 1854, 1823), region='England', mr=EU)

# Playfair
WP = 'William Playfair'
D.update(region='England', mr=EU, museum='', score=215, rights=PD('William Playfair', 1823, 1786))
LINE = W(WP, 'in 1786 he introduced the line, area and bar chart of economic data')
E('C204', 'Chart of All the Imports and Exports to and from England, 1700 to 1782 (The Commercial and Political Atlas)', WP, '1786', 1786, 'Hand-colored engraving', TAGS + ', line chart, area chart, trade, england, balance of trade, playfair',
  "Two lines, imports and exports, run across a grid of years, and the space between them is washed blue to show the balance in England's favor. Near 1782 both lines dip and tangle. Playfair introduced the line, area and bar chart in this atlas in 1786.",
  [R('Chart of all the import and exports to and from England from the year 1700 to 1782'), LINE])
E('C205', 'Exports and Imports to and from the East Indies, 1700 to 1780 (The Commercial and Political Atlas)', WP, '1786 (this edition 1801)', 1801, 'Hand-colored engraving', TAGS + ', line chart, trade, east indies, playfair',
  "Two thin lines, red and yellow, creep along the bottom of the grid for decades. Then they climb steeply at the right as trade with the East Indies grows. The plate is from the third edition of 1801. Playfair had been a draftsman for James Watt.",
  [R('Export & Import to and from the East Indies from the year 1700 to 1780'), R('3th ed. edition 1801'), W(WP, 'Playfair became an engine erector, draftsman and personal assistant to James Watt')])
E('C210', 'Chart of Imports and Exports of England to and from All North America, 1770 to 1782 (The Commercial and Political Atlas)', WP, '1786', 1786, 'Hand-colored engraving', TAGS + ', line chart, trade, north america, american revolution, playfair',
  "Blue areas swell and sag between a red line and a yellow one. In the middle they cross, where the balance of trade turns against England. The years are those of the American Revolution. Playfair moved to Paris in 1787 and saw the storming of the Bastille.",
  [R('Chart of import and exports of England to and from all North America from the year 1770 to 1782'), W(WP, 'In 1787 he moved to Paris, being present for the storming of the Bastille two years later')])
E('C199', 'Chart Representing the Annual Revenues of England and France (The Commercial and Political Atlas)', WP, '1801', 1801, 'Hand-colored engraving', TAGS + ', area chart, revenue, england, france, playfair',
  "Two shaded areas, pink and peach, swell from left to right under a ruled grid, comparing the yearly revenues of England and France. The plate was added in the third edition of 1801. That year Playfair also published what were likely the first pie charts.",
  [R('Chart Annual Revenues of England and France (from 3e edition, 1801)'), W(WP, 'in 1801 he published what were likely the first pie chart and circle graph')], rights=PD('William Playfair', 1823, 1801))

# Minard
CM = 'Charles Joseph Minard'
D.update(region='France', mr=EU, museum=BNF, score=215, rights=PD('Charles Joseph Minard', 1870, 'the 1850s and 1860s'))
RET = W(CM, 'He retired in 1851 at the mandatory retirement age of 70, after which he dedicated himself to private research')
F42 = W('Flow map', 'During the 1850s and 1860s, Minard published forty-two flow maps')
FST = W(CM, 'first flow map in 1845 to inform the discussion about routing the rail line')
POL = W(CM, 'At age fifteen, he was admitted to the prestigious École Polytechnique')
NAP = W(CM, 'Rouher also presented Minard\'s maps to Napoleon III and included one of them in the background of his portrait')
EARLY = W(CM, "Minard's earliest known diagram is from 1825")
MTAG = TAGS + ', minard, flow map, carte figurative, french'
def mrights(y): return PD('Charles Joseph Minard', 1870, y)
E('C218', 'Figurative Map for Choosing the Site of a New Paris Post Office', CM, '1865', 1865, 'Lithograph', MTAG + ', paris, post office, squares, map',
  "Black squares of different sizes are scattered over a pastel map of Paris. They crowd toward the center. Minard was 84. He had retired at 70 and spent his last years on statistical maps.",
  [R('Figurative map concerning the choice of the location of a new Paris Post Office Hotel'), R('Date=1865'), RET], rights=mrights(1865), orig="Carte figurative relative au choix de l'emplacement d'un nouvel Hôtel des Postes de Paris")
E('C220', "Figurative Map of Butcher's Meat Sent on the Hoof to Paris by the Departments", CM, '1858', 1858, 'Lithograph', MTAG + ', meat, cattle, pie charts, france map, yellow',
  "A map of France is colored yellow, and pie charts in black, red and green sit on the departments that sent animals to Paris. The biggest circles cluster in the north and west. Minard published 42 flow maps and figurative maps like this in the 1850s and 1860s.",
  [R("Figurative and approximate map of the quantities of butcher's meat"), F42], rights=mrights(1858), orig="Carte figurative et approximative des quantités de viandes de boucherie envoyées sur pied par les départements et consommées à Paris")
E('C223', 'Figurative Map of the Great Ports of the World', CM, '1863', 1863, 'Lithograph', MTAG + ', ports, shipping, circles, world map',
  "Orange circles, sized by tonnage, mark the world's great ports on a pale world map, thickest around the coasts of Europe. A table at the right gives the figures. Minard entered the École Polytechnique at fifteen.",
  [R('Monde -- Ports'), POL], rights=mrights(1863), orig='Carte figurative et approximative des grands ports du globe')
E('C224', 'Figurative Map of the Movements of Ancient Languages before the Modern Era', CM, '1867', 1867, 'Lithograph', MTAG + ', languages, linguistics, migration, europe, asia',
  "Washes of pink, yellow, blue and green spread over Europe and western Asia, with lines tracing the movements of ancient languages. Minard based it on the writings of Alfred Maury. He was 86.",
  [R("Carte d'après les publications de M. Alfred Maury"), R('Date=1867'), W(CM, '27 March 1781 – 24 October 1870')], rights=mrights(1867), orig="Carte figurative des mouvements des langues anciennes avant l'ère moderne")
E('C225', 'Figurative Map of English Coal Exported in 1864', CM, '1866', 1866, 'Lithograph', MTAG + ', coal, export, shipping, world map, blue-green',
  "One blue-green stream leaves Britain and splits into branches that reach ports around the world, its width set by the coal each one received. A stacked chart sits in the corner. The plate is from Minard's study of English coal.",
  [RX(r"Planche de .{0,3}La Houille et l'exportation de la houille anglaise"), R('Date=1866')], rights=mrights(1866), orig='Carte figurative et approximative de la houille anglaise exportée en 1864')
E('C229', "Figurative Map of the World's Emigrants in 1858", CM, '1862', 1862, 'Lithograph', MTAG + ', emigration, migration, world map, flows',
  "Colored bands leave Europe and Asia for America and Australia, each band's width the number of emigrants in 1858. The widest crosses the Atlantic. Minard made his first flow map in 1845, for a rail route between Dijon and Mulhouse.",
  [R('Monde -- Émigration'), W(CM, 'to inform the discussion about routing the rail line in the area between Dijon and Mulhouse'), FST], rights=mrights(1862), orig="Carte figurative et approximative représentant pour l'année 1858 les émigrants du globe")
E('C233', 'Figurative Map of Cotton and Wool Imported into Europe in 1858 and 1861', CM, '1862', 1862, 'Lithograph', MTAG + ', cotton, wool, trade, american civil war, blue, orange',
  "Two world maps side by side show cotton reaching Europe in 1858 and 1861. A broad blue band from America in the first map thins sharply in the second, while an orange band from Asia swells. The plate is from 1862, during the American Civil War.",
  [R('Map of the Civil War-era cotton trade'), R('Date=1862-07-26')], rights=mrights(1862), museum='', orig='Carte figurative et approximative des quantités de coton et de laine importées en Europe en 1858 et en 1861')
E('C237', "Figurative Map of Passenger Traffic on Europe's Main Railways in 1862", CM, '1865', 1865, 'Lithograph', MTAG + ', railways, trains, passengers, europe, black lines',
  "Black lines of every weight web across a pastel map of Europe, thickest around Paris. Each one is a railway sized by its passengers. A table at the side gives the numbers. One of Minard's maps hung in the background of a portrait of Napoleon III.",
  [R('Date=1865'), NAP], rights=mrights(1865), orig="Carte figurative et approximative du mouvement des voyageurs sur les principaux chemins de fer de l'Europe en 1862")

EHk = 'Ernst Haeckel'
E('C243', 'Pedigree of Man (Anthropogenie)', 'Ernst Haeckel', '1874', 1874, 'Lithograph', TAGS + ', tree of life, evolution, darwin, haeckel, pedigree, stammbaum, gnarled tree',
  "A gnarled oak grows from single cells at its roots up through worms, fish, reptiles and apes to humans at the crown. Each branch is labeled in German. It is plate 12 of Haeckel's Anthropogenie. Haeckel coined the words ecology and phylum.",
  [RX(r'Haeckel, E \(1874\) .{0,3}Anthropogenie'), R('Tafel XII'), W(EHk, 'coined many terms in biology, including ecology, phylum')], rights=PD('Ernst Haeckel', 1919, 1874), region='Germany', mr=EU, museum='', orig='Stammbaum des Menschen', score=225)

# Booth
CB = 'Charles Booth (social reformer)'; LL = 'Life and Labour of the People in London'
D.update(region='England', mr=EU, score=210)
E('C294', 'Descriptive Map of London Poverty, South-Western Sheet (Life and Labour of the People)', 'Charles Booth', '1889', 1889, 'Color lithograph', TAGS + ', london, poverty map, streets, chelsea, social survey, booth',
  "Every street in Chelsea, Fulham, Kensington and Battersea is inked in one of seven colors, from black for the poorest to yellow for the wealthy. The Thames curves through the middle. Booth's investigators mapped London street by street.",
  [R('South-Western sheet, comprising the Parish of Chelsea'), W(LL, 'Levels of wealth and poverty found by the research\'s investigators were mapped out on a street-by-street basis')],
  rights='Public domain map (Charles Booth died in 1916), photographed by the Wellcome Collection and released under CC BY 4.0 (Wikimedia Commons). Free to use with credit.', museum='Wellcome Collection')
E('C284', 'Map Descriptive of London Poverty, Sheet 7: Inner Western District', 'Charles Booth', '1898–1899', 1898, 'Color lithograph', TAGS + ', london, poverty map, streets, hyde park, mayfair, social survey, booth',
  "Red and gold streets of Mayfair, Belgravia and Kensington surround the blank green of Hyde Park, with darker blue and black streets tucked between them. Booth paid for the survey from his shipping business.",
  [R('Sheet 7: Inner Western District'), W(CB, 'Booth continued to oversee his successful shipping business which funded his philanthropic work')],
  rights='Public domain (Charles Booth died in 1916); LSE Library on Flickr Commons, no known copyright restrictions. Free to use.', museum='LSE Library')
E('C287', 'Map Descriptive of London Poverty, Sheet 6: West Central District', 'Charles Booth', '1898–1899', 1898, 'Color lithograph', TAGS + ', london, poverty map, streets, soho, bloomsbury, social survey, booth',
  "Soho, Holborn, Bloomsbury and Clerkenwell are drawn street by street in red, pink, blue and black, the colors of comfort and poverty. Booth's researchers included his cousin Beatrice Potter, later Beatrice Webb.",
  [R('Sheet 6: West Central District'), W(CB, 'Among his researchers were his cousin Beatrice Potter (Beatrice Webb)')],
  rights='Public domain (Charles Booth died in 1916); LSE Library on Flickr Commons, no known copyright restrictions. Free to use.', museum='LSE Library')
