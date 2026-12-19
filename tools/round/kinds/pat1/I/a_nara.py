# Patent drawings: US Patent Office drawings held by the National Archives (Record Group 241), from Wikimedia Commons.
D.update(mr=AM, region='United States', mm=DW, sj='MG', emo='Whimsy', kind='patent drawing, technical drawing, invention', museum='National Archives, Washington',
         rights='Public domain: a US patent drawing of the Patent Office, published before 1930 (Wikimedia Commons: {lic}). Free to use.', score=210, gf='Line & Cut',
         an="The maker on the label is the inventor named on the patent; the draftsman who drew the sheet is not named in the record. Patent number and date are read from the sheet's printed heading where the National Archives record gives no date.")
T = 'patent drawing, patent, invention, inventor, technical drawing, ink drawing, us patent office, national archives, blueprint'
def PDR(k, t, who, dl, y, tags, note, evs, **ov): E(k, f'{t} (patent drawing)', who, dl, y, 'Ink on paper', T + ', ' + tags, note, evs, **ov)
def DT(d): return R(f'Date = {d}')
PDR('C0', "Improved Manner of Buoying Vessels", 'Abraham Lincoln', '1849', 1849, 'lincoln, president, riverboat, flotation, buoyancy',
  "A riverboat's hull and its fittings are drawn in faint outline across a long sheet. Lincoln received the patent in 1849. It was never put to use, but he is still the only president to hold one.",
  [DT('1849-05-22'), W('Abraham Lincoln', 'In 1849 he received a patent for a flotation device for the movement of riverboats in shallow water.'), W('Abraham Lincoln', 'His patent was never commercialized, but it made Lincoln the only president to hold')], emo='Resolve')
PDR('C1', 'Amusement Apparatus', 'A. Malsin', '1908', 1908, 'amusement ride, fairground, wheel, ferris wheel',
  "A great wheel hung with cars turns beside a tall lattice tower and a sloping track. The patent was granted on 2 June 1908.", [DT('1908-06-02')])
PDR('C2', 'Artificial Christmas Tree', 'M. C. Crook', '1911', 1911, 'christmas tree, christmas, holiday',
  "A bare trunk carries rings of wire branches, each tipped with a curled candle holder. The patent, no. 994,248, was granted on 6 June 1911. The first artificial trees were German feather trees, made with goose feathers dyed green.",
  [DT('1911-07-06'), W('Artificial Christmas tree', 'These "trees" were made using goose feathers that were dyed green.')], an="The sheet reads patented June 6, 1911; the National Archives record gives 6 July 1911. The label follows the year, on which both agree.")
PDR('C4', 'Type Writing Machine', 'C. L. Sholes', '1896', 1896, 'typewriter, qwerty, keyboard, office',
  "A typewriter is drawn from the side and above, its keys in stepped rows. The sheet reads patented May 5, 1896. Sholes, inventor of the QWERTY keyboard, had died in 1890.",
  [W('Christopher Latham Sholes', 'He was the inventor of the QWERTY keyboard'), W('Christopher Latham Sholes', 'Sholes died on February 17, 1890')], emo='Melancholy')
PDR('C7', 'Velocipede', 'R. Tragardh', '1882', 1882, 'velocipede, bicycle, penny-farthing, cycling',
  "A high-wheeled bicycle is drawn in profile, with details of its pedals and saddle around it. The patent, no. 264,374, was granted on 12 September 1882.", [DT('1882-09-12')])
PDR('C20', 'Mask for Base Ball Catchers', 'A. K. Schaap', '1883', 1883, 'baseball, catcher, mask, sport, sports equipment',
  "A catcher's mask of bent wire bars is drawn from the front and side, with a padded rim. The patent was granted on 23 October 1883.", [DT('1883-10-23')])
PDR('C23', 'Globe for Showing the Directions of the Winds', 'J. P. Royall', '1886', 1886, 'globe, wind, weather, meteorology, geography',
  "A globe on a tall stand is crossed with lines and arrows showing the paths of the winds. The patent was granted on 5 January 1886.", [DT('1886-01-05')], emo='Sublime')
PDR('C28', 'Voting Machine', 'L. R. Winslow', '1910', 1910, 'voting machine, election, democracy, ballot',
  "A boxy cabinet of levers and counting wheels is drawn in cutaway. The sheet is the first of nineteen, and the patent was granted on 9 August 1910. Jacob Myers of Rochester had patented a voting machine in 1889.",
  [DT('1910-08-10'), W('Voting machine', 'Myers of Rochester, New York, received a patent for a voting machine')], emo='Resolve', an="The sheet reads patented Aug. 9, 1910; the National Archives record gives 10 August.")
PDR('C61', 'Toy Horse', 'W. F. Goodwin', '1867', 1867, 'toy, horse, rocking horse, childhood, red',
  "A toy horse is drawn in red pencil, its legs on jointed rods so that it walks when pushed. The sheet carries patent no. 61,416, dated January 22, 1867.", [R('Drawing of Toy Horse')], an="Patent number and date read from the sheet; the National Archives record gives 1837 to 1911.")
PDR('C65', 'Roller Coaster', 'E. Prescott', '1898', 1898, 'roller coaster, loop, amusement park, fairground, coney island',
  "A car runs down a steep track and round a full vertical loop. The patent was granted on 16 August 1898. LaMarcus Adna Thompson had patented one of the first track roller coasters in 1885.",
  [DT('1898-08-16'), W('Roller coaster', 'LaMarcus Adna Thompson obtained one of the first known patents for a track-based roller coaster design in 1885')])
PDR('C66', 'Improved Ambulance', 'E. R. McKean', '1864', 1864, 'ambulance, civil war, wagon, medicine, color',
  "A red-wheeled wagon is shown in watercolor with its side open, stretchers slung inside. The patent was granted on 11 October 1864, during the Civil War.", [DT('1864-10-11')], emo='Resolve', mm=DW)
E('C67', 'Sewing Machine (patent model photograph)', 'Elias Howe Jr.', '1846', 1846, 'Photograph of the patent model', T + ', sewing machine, lockstitch, textile, industry',
  "A small sewing machine with a hand wheel is pictured on a dark ground. Howe patented his lockstitch machine in 1846. He then fought Isaac Singer in court from 1849 to 1854, and won.",
  [DT('1846-09-10'), W('Elias Howe', 'Howe was forced to defend his patent in a court case that lasted from 1849 to 1854'), W('Elias Howe', 'He won the dispute')], emo='Resolve', an="The sheet is a photograph of the patent model rather than a pen drawing.")
PDR('C71', 'Camera', 'G. Eastman', '1888', 1888, 'camera, kodak, photography, roll film',
  "A box camera is drawn whole and in section, showing the roll of film inside. Eastman patented the Kodak camera in 1888, a name he made up. It put amateur photography within reach of the public.",
  [DT('1888-09-04'), W('George Eastman', 'In 1888, he patented and released the Kodak camera ("Kodak" being a word Eastman created).'), W('George Eastman', 'making amateur photography accessible to the general public for the first time')])
PDR('C79', 'Merry-Go-Round or Carousel', 'J. E. Praul', '1905', 1905, 'carousel, merry-go-round, fairground, amusement',
  "A carousel is drawn from above and in section, its rings of seats turning on a central post. The patent was granted on 30 May 1905.", [DT('1905-05-30')])
PDR('C86', 'Flying Machine', 'W. F. Quinby', '1869', 1869, 'flying machine, aviation, flight, wings, aerial navigation',
  "A man lies in a harness under great flapping wings, worked by his arms and legs, drawn in pink and black. The sheet carries patent no. 95,515 and the stamp of Scientific American's patent agency, Munn & Co.", [R('Patent Drawing for a Flying Machine')],
  an="Inventor and patent number read from the sheet; the National Archives record gives 1837 to 1911, and the year 1869 is the year of patent 95,515.", emo='Sublime')
PDR('C102', 'Air Ship', 'C. P. Fest', '1882', 1882, 'airship, balloon, dirigible, aviation, flight',
  "A cigar-shaped balloon carries a boat-like car slung beneath it. The patent was granted on 29 August 1882.", [DT('1882-08-29')], emo='Sublime')
PDR('C116', 'Revolving Trapeze', 'G. J. Kinemann and J. De Zamora', '1896', 1896, 'trapeze, circus, acrobat, gymnastics',
  "A trapeze bar spins at the top of a tall frame, a small figure drawn swinging from it. The patent was granted on 8 September 1896.", [DT('1896-09-08')])
PDR('C137', 'Dish Washing Machine', 'J. G. Cochran', '1886', 1886, 'dishwasher, kitchen, women inventors, domestic',
  "A wooden tub holds wire racks for plates, turned by a crank. Josephine Cochrane began after servants chipped her heirloom dishes. Her patent, no. 355,139, put her in the National Inventors Hall of Fame in 2006.",
  [DT('1886-12-28'), W('Josephine Cochrane', 'some of the heirloom dishes were chipped while being washed'), W('Josephine Cochrane', 'Cochran was posthumously inducted into the National Inventors Hall of Fame in 2006 for patent 355,139')], emo='Resolve')
PDR('C138', 'Device for Indicating Life in Buried Persons', 'J. G. Krichbaum', '1882', 1882, 'safety coffin, buried alive, death, grave, macabre',
  "A coffin lies under the ground with a pipe rising from it to a box at the surface. Fear of being buried alive peaked during the cholera epidemics of the 1800s. Many such devices let the buried person ring a bell.",
  [DT('1882-12-05'), W('Safety coffin', 'The fear of being buried alive peaked during the cholera epidemics of the 19th century'), W('Safety coffin', 'a cord attached to a bell that the interred person could ring')], sj='SD', emo='Dread')
PDR('C141', 'Submarine Vessel', 'J. H. L. Tuck', '1884', 1884, 'submarine, ship, navy, underwater',
  "A cigar-shaped submarine is cut open lengthwise to show its engine and controls. The patent, no. 297,647, was granted on 29 April 1884.", [DT('1884-04-29')], sj='SS')
PDR('C148', 'Improvement in Plows', 'John Deere', '1865', 1865, 'plow, plough, farming, agriculture, john deere',
  "A plow and its curved moldboard are drawn in pencil from several angles. In 1837 Deere made the first commercially successful steel plow. He first sold one to a local farmer, Lewis Crandall, early in 1838.",
  [DT('1865-07-21'), W('John Deere (inventor)', 'invented the first commercially successful steel plow in 1837'), W('John Deere (inventor)', 'sold it to a local farmer, Lewis Crandall')], emo='Resolve')
PDR('C150', 'Double Bicycle for Looping the Loop', 'K. Lange', '1905', 1905, 'bicycle, loop, stunt, circus, daredevil',
  "Two bicycles are joined one above the other, with a sketch of the curving track they were meant to loop. The patent was granted on 16 May 1905.", [DT('1905-05-16')], emo='Dark Humor')
PDR('C161', 'Device for Producing Dimples', 'M. Goetze', '1896', 1896, 'dimples, beauty, face, cosmetics, strange',
  "A spring-loaded knob on a frame presses into the cheek, drawn on a woman's face to show where. The patent was granted on 18 May 1896.", [DT('1896-05-18')], emo='Dark Humor')
PDR('C162', 'Bag Machine', 'Margaret E. Knight', '1871', 1871, 'paper bag, machine, women inventors, industry',
  "A machine of rollers and folding plates is drawn from above. Knight's machine cut, folded and glued paper into the flat-bottomed brown bag still used today. She had found the old machine-made bags too weak to stand.",
  [DT('1871-07-11'), W('Margaret E. Knight', 'a machine that cut, folded, and glued paper to form the flat-bottomed brown paper bag familiar to shoppers today'), W('Margaret E. Knight', 'were weak and narrow, and could not stand on their bases')], emo='Resolve')
PDR('C163', 'Elevator', 'N. P. Otis and R. C. Schmidt', '1881', 1881, 'elevator, lift, otis, skyscraper, safety',
  "An elevator car hangs in its shaft, with the brake and cable gear drawn in detail. The patent was granted on 18 October 1881. Elisha Otis, the company's founder, had invented a safety brake for elevators in 1853.",
  [DT('1881-10-18'), W('Elisha Otis', 'In 1853, he invented a safety device that prevents elevators from falling if the hoisting cable fails.')], an="N. P. Otis, Norton P. Otis, was one of Elisha Otis's sons; that link is not in the fetched record and is left off the note.")
PDR('C164', 'Fire Escape', 'O. F. Davis', '1882', 1882, 'fire escape, fire, rescue, safety',
  "A seated figure is lowered from a building in a harness hung from a reel. The patent was granted on 19 December 1882.", [DT('1882-12-19')], emo='Dread')
PDR('C165', 'Improvement in Velocipedes', 'Pierre Lallement', '1866', 1866, 'velocipede, bicycle, pedals, cycling',
  "A two-wheeled velocipede with pedals on the front wheel is drawn in faint ink. Lallement's was the only American patent for the pedal bicycle, granted on 20 November 1866. He was born near Nancy, France, in 1843.",
  [W('Pierre Lallement', 'he filed the earliest and only American patent application for the pedal-bicycle in April 1866, and the patent was awarded on November 20, 1866'), W('Pierre Lallement', 'Lallement was born on October 25, 1843, in Pont-à-Mousson near Nancy, France.')])
PDR('C166', 'Flying Machine', 'R. J. Spalding', '1889', 1889, 'flying machine, aviation, wings, balloon, flight',
  "A man hangs under a netted balloon with feathered wings strapped to his arms. The patent, no. 398,984, was granted on 5 March 1889.", [DT('1889-03-05')], emo='Sublime')
PDR('C170', 'Incandescent Electric Lamp', 'T. A. Edison', '1881', 1881, 'light bulb, edison, electric light, lamp, electricity',
  "A pear-shaped glass bulb with its looped filament is drawn in section. Edison held 1,093 US patents. His first filaments, of carbonized cardboard, burned out too quickly.",
  [DT('1881-06-14'), W('Thomas Edison', 'Edison registered 1,093 patents in the United States.'), W('Thomas Edison', 'Edison first tried using a filament made of cardboard')], emo='Sublime')
PDR('C181', 'Toy Circus', 'W. S. Reed', '1881', 1881, 'toy, circus, acrobats, horses, childhood',
  "Little acrobats and horses ride on arms that spin around a central drum. The patent, no. 239,340, was granted on 29 March 1881.", [DT('1881-03-29')])
PDR('C183', 'Telegraphy (the telephone patent)', 'Alexander Graham Bell', '1876', 1876, 'telephone, bell, telegraphy, sound waves, communication',
  "Wavy lines trace sound as electric current above diagrams of magnets and wires. This is the drawing for patent 174,465, issued on 7 March 1876. Days later Bell called to his assistant: Watson, come here.",
  [DT('1876-03-07'), W('Alexander Graham Bell', 'Patent Office issued Bell patent 174,465.'), W('Alexander Graham Bell', 'Watson, come here')], emo='Sublime', orig='Telegraphy')
PDR('C185', 'Battery Gun', 'R. J. Gatling', '1865', 1865, 'gatling gun, machine gun, civil war, weapon',
  "A ring of barrels sits on a wheeled carriage, the crank at the back. Gatling first patented his gun on 4 November 1862. It was first used in war in the American Civil War.",
  [DT('1865-05-09'), W('Gatling gun', 'patented on November 4, 1862'), W('Gatling gun', 'The Gatling gun was first used in warfare during the American Civil War.')], sj='RW', emo='Dread')
PDR('C195', 'Improvement in Fire Arms', 'Samuel Colt', 'ca. 1839', 1839, 'revolver, colt, firearm, pistol, gun, color',
  "A revolver and its parts are laid out in watercolor, the long barrel tinted blue. Colt said a ship's capstan gave him the idea for the revolver. On the voyage he carved a model from scrap wood.",
  [W('Samuel Colt', 'inspired by capstans and windlasses'), W('Samuel Colt', 'Colt made a wooden model of a pepperbox revolver out of scrap wood')], sj='BD', emo='Resolve',
  an="The sheet carries the number 1304; Colt's 1839 patent was no. 1,304, so the date is a placing. The National Archives record gives 1837 to 1911.")
PDR('C198', 'Improvement in Aerostation', 'Thomas L. Shaw', '1863', 1863, 'balloon, airship, aerostation, aviation, wings',
  "A hot-air balloon lifts a car with great bird-like wings, drawn in brown ink under a hand-lettered title. The patent was granted on 10 February 1863.", [DT('1863-02-10')], emo='Sublime')
