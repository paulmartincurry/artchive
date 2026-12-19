# Wilson Bentley's photomicrographs of snow crystals: plates from the Monthly Weather Review (1902, NOAA's copies) and a print at the Museum of Photographic Arts, San Diego.
WB = 'Wilson Bentley'
D.update(mr=AM, region='United States (Vermont)', mm=PH, sj='MG', emo='Serenity', kind='photomicrograph, snowflake, snow crystal, science photography', museum='', score=225, gf='Line & Cut',
         rights='Public domain: published in the US in 1902 by the Weather Bureau; Bentley died in 1931 (Wikimedia Commons: {lic}). Free to use.',
         an="From the plates of Studies among the Snow Crystals, Bentley's article in the Monthly Weather Review's annual summary for 1902, as NOAA's photo library gives them.")
T = 'snowflake, snow crystal, snow, ice, crystal, winter, photomicrograph, microscope, wilson bentley, snowflake bentley, jericho, vermont, science photography, science as art, hexagon, symmetry'
F = {
 'VELVET': W(WB, 'He perfected a process of catching flakes on black velvet such that their images could be captured before they either melted or sublimated'),
 'FIRST': W(WB, 'he attached a bellows camera to a compound microscope and, after much experimentation, photographed his first snowflake on January 15, 1885'),
 '5000': W(WB, 'He captured more than 5,000 images of crystals.'),
 'FARM': W(WB, 'He first became interested in snow crystals as a teenager on his family farm.'),
 'MICRO': W(WB, 'He tried to draw what he saw through an old microscope given to him by his mother when he was fifteen.'),
 'ALIKE': W(WB, 'Bentley published an article in which he argued that no two snow crystals were alike.'),
 'SUB': W(WB, 'Even at subzero temperatures, snowflakes are ephemeral because they sublimate.'),
 'MWR': R('Monthly Weather Review'),
}
E('BE86', 'Snow Crystals (Plate XIX, Studies among the Snow Crystals)', WB, '1902', 1902, 'Photomicrographs, printed plate', T + ', plate, grid',
  "Twenty-four snow crystals are set in rows on black, each one different. Bentley caught the flakes on black velvet and photographed them before they melted. He took more than 5,000 such pictures.", [F['MWR'], F['VELVET'], F['5000']])
def SN(k, n, note, evs, **ov):
    E(k, f'Snow Crystal No. {n}', WB, '1902', 1902, 'Photomicrograph', T, note, [R(f'Image {n} of'), F['MWR']] + evs, **ov)
SN('BE89', 565, "A six-armed snow crystal spreads in fine feathered branches against a black ground. Bentley photographed his first snowflake on 15 January 1885, with a bellows camera fixed to a microscope.", [F['FIRST']])
SN('BE92', 872, "A snow crystal shaped like a broad hexagonal plate shows ridges and pits across its face. Bentley first grew interested in snow as a teenager on his family's farm in Vermont.", [F['FARM']])
SN('BE95', 890, "A six-pointed crystal with a solid center throws out short branched arms. At fifteen, Bentley tried to draw snowflakes through a microscope his mother had given him.", [F['MICRO']])
SN('BE98', 785, "A star-shaped snow crystal with broad, leaf-like arms sits on black. Snowflakes vanish quickly even below freezing, because they sublimate.", [F['SUB']])
E('BE27', 'Untitled (Snowflake)', WB, 'ca. 1905', 1905, 'Gelatin silver photomicrograph print', T + ', museum of photographic arts, san diego',
  "A single snow crystal with a ringed hexagonal center and six short arms glows against black. Bentley argued, in an article written with a University of Vermont professor, that no two snow crystals were alike.",
  [R('Process: gelatin silver photomicrograph print'), R('Creation Date: c. 1905'), F['ALIKE']], museum='Museum of Photographic Arts, San Diego',
  rights='Public domain: Bentley died in 1931 (Museum of Photographic Arts on Flickr; Wikimedia Commons: {lic}). Free to use.', an="The museum's own photograph of its print (accession 2010.010.001), posted on Flickr with no known copyright restrictions.")
