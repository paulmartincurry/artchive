import json
SRC='https://hirshhorn.si.edu/'
N={}
def n(i,note,*ev): N['VAULT-'+str(i)]={'note':note,'ev':list(ev),'src':SRC}
n(17554,"Eilshemius kept the painting himself; Joseph Hirshhorn owned it by March 1964 and gave it through his foundation in 1966. In 1987 it hung in the Hirshhorn's show of bridges in its collection.",
 "Provenance: The artist","Joseph H. Hirshhorn, New York, by March 1964-17 May 1966","Gift of the Joseph H. Hirshhorn Foundation, 1966","Bridging the Century: Images of Bridges from the Hirshhorn Museum and Sculpture Garden Collection")
n(17557,"The bust stayed with Carpeaux or his studio in Paris into the 1870s or 1880s. Hirshhorn bought it from a New York gallery in January 1968 and left it to the museum in his bequest.",
 "Provenance: The Artist or his atelier, Paris, ca. 1870s/80s","Bernard Black Gallery, New York, to 8 January 1968","Joseph H. Hirshhorn Bequest, 1981")
n(17558,"Rosso first made the head in 1883; this cast dates from about 1899 to 1910. The painter Aroldo Bonzagni got it from Rosso himself, and his sister inherited it in 1918. The museum showed it in 1986 as The Doorkeeper.",
 "Aroldo Bonzagni, Milan, to December 1918 (acquired from the Artist)","Elva Bonzagni-Poggi, Milan, 1918 (inherited from her brother Aroldo Bonzagni)","[as \"The Doorkeeper\"]","Date: (1883/cast c. 1899-1910)")
n(17563,"Bellows painted the warships on the Hudson in September 1909 and went back to repaint the canvas in 1918.",
 "Date: (September 1909/repainted 1918)")
n(17565,"Hopper painted Tramp Steamer in 1908, when he was in his mid-twenties, and listed it in his own notebook. It was shown in the Rehn gallery's 1941 show of his early paintings, and Hirshhorn bought it in November 1962.",
 "Date: (1908)","HOPPER, EDWARD. Artist's Notebook, Book 2","\"Early Paintings by Edward Hopper,\" 6 January-1 February 1941","Joseph H. Hirshhorn, New York, 21 November 1962-12 May 1966")
n(17568,"Eakins painted this self-portrait around 1902. It was shown in London's National Portrait Gallery Eakins exhibition of 1993–94 and at the Royal Academy's The Year 1900 in 2000.",
 "Date: (c. 1902)","NATIONAL PORTRAIT GALLERY, London. Thomas Eakins (1844-1916) and the Heart of American Life","\"The Year 1900: Art at the Crossroads,\"")
n(17569,"Sargent painted Kate Moore in 1884, and she owned it herself. It later belonged to Sir Hugh Lane until his death in 1915, hung in Sargent's memorial show at the Royal Academy in 1926, and went to the Venice Biennale in 1934.",
 "Provenance: The Artist, Paris","Provenance: Mrs. Kate A. Moore, Pittsburgh and Paris","Sir Hugh Lane, London, to 1915 (death)","\"Winter Exhibition of Works by the Late John S. Sargent, R. A.,\"","XIX BIENNALE INTERNAZIONALE D'ARTE, Venice")
n(17571,"The pastel belonged to Tadamasa Hayashi of Tokyo and Paris, and passed through Yamanaka & Co. in New York. It was sold at auction in 1935 and again in 1970, when Hirshhorn bought it.",
 "Tadamasa Hayashi, Tokyo and Paris, 1913","Provenance: Yamanaka & Co., New York","1 November 1935, lot 37","Parke-Bernet Galleries, New York, 28 October 1970, lot no. 40")
n(17576,"Eastman Johnson painted himself in 1891. The portrait was reproduced in Putnam's Monthly in 1907, the year after his death in 1906.",
 "Date: 1891","SELBY, MARK. \"An American Painter: Eastman Johnson,\" Putnam's Monthly 2 (July 1907)","1824–1906")
n(17578,"Barye modelled the tiger and antelope around 1830–31. It went through a Parke-Bernet sale in 1955 before Hirshhorn bought it in December 1963.",
 "Date: (c. 1830-1831)","Parke Bernet Galleries, New York, sale 1625, 17-19 November 1955","Joseph H. Hirshhorn, 13 December 1963-17 May 1966")
n(17580,"Walkowitz was born in Tyumen, Russia; the painting was shown in the Hirshhorn's 1976 exhibition of artist-immigrants to America.",
 "b. Tyumen, Russia","\"The Golden Door: Artist-Immigrants of America, 1876-1976,\"")
n(17585,"Carpeaux made the smiling bust in 1866, and it was shown at the Exposition Universelle in Paris the next year. The sitter, Anna Foucart, takes her name from Valenciennes, the town where Carpeaux was born.",
 "Date: 1866","EXPOSITION UNIVERSELLE, Paris, 1867.","Anna Foucart de Valenciennes","Jean-Baptiste Carpeaux, French, b. Valenciennes")
n(17590,"Eakins painted his fellow painter William Merritt Chase around 1899. The portrait shows him in glasses, and it is reproduced in a 2020 book on eyeglasses in American art.",
 "Date: (c. 1899)","WILMERDING, JOHN. Lens on American Art: The Depiction and Role of Eyeglasses")
n(17591,"The bronze is illustrated in a 1981 book on the life of Rosa Bonheur. It came from the Paris art market and the museum bought it in 1979.",
 "ASHTON, DORE and DENISE HARE BROWN. Rosa Bonheur: A Life and A Legend","Provenance: Paris Art Market","Provenance: Museum Purchase, 1979")
n(17592,"The photograph of Walt Whitman in his room in Camden, New Jersey, dates from about 1891. The museum gives it to Eakins only as an attribution.",
 "Walt Whitman in Camden, N.J.","Date: (c. 1891)","Attributed to: Thomas Eakins")
n(17593,"This photograph of Whitman in Camden was once credited to Eakins; the museum now gives it to Samuel Murray.",
 "Artist: Samuel Murray","Formerly attributed to: Thomas Eakins")
n(17612,"Bellows drew the election night crowd in Times Square around 1906, though exhibitions have dated it anywhere from 1906 to 1910. It was in the National Gallery's Bellows retrospective of 2012, which also went to the Met and the Royal Academy.",
 "[dated as c. 1910]","[dated as c. 1906-09]","NATIONAL GALLERY OF ART, Washington, DC. \"George Bellows,\" 10 June-8 October 2012","METROPOLITAN MUSEUM OF ART, New York, 14 November-18 February 2013; ROYAL ACADEMY OF ARTS, London")
n(17609,"Catherine Vlasto's father owned the portrait from 1897 until his death in 1899, and it stayed in the family until a grandson sold it at Christie's in 1967. Hirshhorn bought it that April through Gimpel Fils.",
 "Alexander Anthony Vlasto (sitter's father), 1897-1899 (death)","R. A. Vlasto (Mrs. E. Vlasto's grandson), sale, Christie's, London, 10 March 1967","[through agent Gimpel Fils]")
n(17618,"Prendergast painted the beach in 1907. It later passed to his brother Charles, then to Charles's widow, Eugenie, before Kraushaar sold it to Hirshhorn in 1954.",
 "Date: (1907)","Charles Prendergast, Westport, Connecticut, 1924-1948","Mrs. Eugenie Prendergast, Westport, Connecticut, from 1948","Kraushaar Galleries, New York, to October 23, 1954")
n(17619,"Hettie Duryea Meade, the sitter, owned this early Hopper portrait herself. Hirshhorn bought it from Hopper's dealer Frank Rehn in March 1964.",
 "Provenance: Hettie Duryea Meade","Frank K. M. Rehn, New York, to 12 March 1964")
n(17624,"Frank Lloyd Wright designed these leaded windows in 1904 for the ends of a living room skylight.",
 "End Windows from the Living Room Skylights","Date: (1904)")
n(17626,"Inness painted Niagara in 1893, the year before his death. In 2011 it was in the Smithsonian's Great American Hall of Wonders, a show about art, science and invention.",
 "Date: 1893","1825–1894","\"The Great American Hall of Wonders: Art, Science, and Invention in the Nineteenth Century,\"")
n(17629,"Hayley Lever, born in Adelaide, painted the boats in 1903. The painting was on loan to the White House from 1993 to 1999.",
 "b. Adelaide, Australia","Date: 1903","THE WHITE HOUSE, Washington, DC. Extended loan, 20 April 1993-2 April 1999.")
n(17636,"Gemito modelled the old Neapolitan Masto Ciccio in 1883; this bronze was cast in 1919. It was sold at the Hôtel Drouot in Paris in 1979 and the museum bought it the next year.",
 "Date: (1883)/(cast 1919)","(Hotel Drouot, Paris, Sale 24 April 1979)","Provenance: Museum Purchase, 1980")
n(17637,"Dawson painted Steps in 1907, when he was about twenty. It toured in 1914 in a show of modern departures in painting, Cubism and Futurism, at Detroit, Cincinnati and Baltimore.",
 "Date: 1907","1887–1969","Special Exhibition: Modern Departures in Painting; \"Cubism\" \"Futurism\" etc.","DETROIT MUSEUM OF ART")
n(17641,"Sloan painted the ferry slip in the winter of 1905–06 and showed it at Kraushaar's in 1921 and again in 1927. Hirshhorn bought it from the gallery in 1954.",
 "Date: 1905-1906","\"Paintings by John Sloan,\" 11-30 April 1921","\"John Sloan,\" 15 February-5 March 1927","Kraushaar Galleries, New York, to 7 September 1954")
n(17649,"Henri painted John Butler Yeats in 1909. It stayed in Henri's estate until Hirschl & Adler sold it to Hirshhorn in 1959.",
 "Date: (1909)","Provenance: Estate of the artist","Hirschl & Adler Galleries, New York, to 2 June 1959")
n(17651,"Hopper gave this portrait away; it was sold at Sotheby Parke Bernet in December 1972, and Hirshhorn left it to the museum in his bequest.",
 "Private Collection (gift of the artist)","Sotheby Parke Bernet, New York. Sale no. 3454, 13 December 1972","Joseph H. Hirshhorn Bequest, 1981")
n(17652,"Prendergast showed A Dark Day with his brother Charles at the Brummer Galleries in 1921. It went to Charles in 1924, and in 1943–44 it toured with the Museum of Modern Art's show The Eight.",
 "\"Exhibition of Works by Maurice B. Prendergast and Charles E. Prendergast,\" 4-23 April 1921","Charles Prendergast, Westport, Connecticut, 1924-48","MUSEUM OF MODERN ART, New York. \"The Eight,\"")
n(17655,"Grant Barney Schley bought the bronze horse in Paris at the turn of the twentieth century, and it came down to his granddaughter in Cannes. Hirshhorn bought it in 1968.",
 "Grant Barney Schley, New York and Far Hills, New Jersey, purchased in Paris at turn of 20th Century","Mr. and Mrs. Griffin, Sanborn, Cannes, 1968","Joseph H. Hirshhorn, New York, 1968-6 March 1972")
n(17657,"Meissonier modelled the horseman around 1880–85; this bronze was cast after his death in 1891.",
 "Date: (c. 1880-1885/cast after 1891)","1815–1891")
n(17664,"Carpeaux made the bust of Dumas in 1873. It was sold at the Hôtel Drouot in December 1874, at a sale of his terracottas, bronzes and marbles.",
 "Date: 1873","Hotel Drouot, Paris, sale \"Terre cuites, bronzes, marbres de Carpeaux,\" 28 December 1874","1827–1875")
n(17666,"Lawson's winter river hung in the White House on loan from 1993 to 1998.",
 "THE WHITE HOUSE, Washington, DC. Extended loan, 20 April 1993-13 July 1998.")
n(17667,"The pharmacist is Covert's father. The picture stayed with his relatives in Pittsburgh before reaching the museum in 1977.",
 "John Covert's Father in His Pharmacy","Mr. and Mrs. Charles Covert Arensberg, Pittsburgh","Gift of Joseph H. Hirshhorn, 1977")
n(17668,"Galerie Beyeler in Basel sold this bronze as Sitting Nude in 1959. It was in the Museum of Modern Art's Rodin exhibition in 1963.",
 "Galerie Beyeler, Basel, to 30 July 1959 (sold as \"Sitting Nude\")","MUSEUM OF MODERN ART, New York. \"Rodin,\" 29 April-10 September 1963")
n(17670,"Metcalf painted the river at Grez in 1885, when he was in his twenties. It belonged to the Home for Aged Women in Boston until 1964.",
 "Date: 1885","1858–1925","The Home for Aged Women, Boston, to June 1964")
n(17671,"Henri painted his fellow painter George Luks in 1902 and showed it at the Pratt Institute that winter. It stayed in Henri's estate until 1962.",
 "Date: (1902)","PRATT INSTITUTE, Brooklyn, NY. Exhibition of Landscapes and Portraits by Robert Henri, 18 december 1902-31 January 1903","Estate of the artist (Violet Organ)")
n(17675,"Nadelman's head belonged to Helena Rubinstein, who bought it from him; a New York gallery showed her Nadelmans in 1932. It was first shown at Galerie Druet in Paris in 1909.",
 "Helena Rubinstein, New York and Paris (acquired from the Artist)","\"Sculpture by Elie Nadelman from the Private Collection of Helena Rubinstein,\" 16 April-6 May 1932","GALERIE DRUET, Paris. \"Elie Nadelman,\" 26 April-8 May 1909")
n(17676,"Rodin first modelled the mask in 1864; this bronze was cast by 1928. It was in the Guggenheim's show of Hirshhorn's modern sculpture in 1962.",
 "Date: 1864/cast by 1928","\"Modern Sculpture from the Joseph H. Hirshhorn Collection,\" 3 October 1962-6 January 1963")
n(17677,"Eakins painted his wife around 1899.",
 "Portrait of Mrs. Thomas Eakins","Date: (c. 1899)")
n(17680,"The Davis Galleries showed this pastel in 1959 under the title Interior: Young Woman at Table.",
 "(as \"Interior: Young Woman at Table.\")")
n(17681,"Henri painted Celestina in 1908. It hung in the Metropolitan Museum's memorial show of his work in 1931, two years after his death.",
 "Date: (1908)","METROPOLITAN MUSEUM OF ART, New York. \"The Work of Robert Henri,\" 9 March-19 April 1931","1865–1929")
n(17682,"Henri painted Eugenie Stein in 1904. The portrait stayed with his widow, Marjorie Organ, and then with Violet Organ before a 1964 sale, and it hung in the Met's Henri memorial show in 1931.",
 "Date: (1904)","Estate of Mrs. Robert Henri (Marjorie Organ), New York","Provenance: Violet Organ, New York","METROPOLITAN MUSEUM OF ART, New York. The Work of Robert Henri")
json.dump(N,open('notes/n.json','w'),ensure_ascii=False,indent=0)
