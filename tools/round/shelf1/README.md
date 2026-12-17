# The designer's shelf, round one (17 Dec 2026)

From the step-back review: the shelf a designer reaches for was thin (maps 52, type specimens 3, bookplates 0). 88 works, `grow: 'shelf1'`, ids VAULT-22908 to VAULT-22995: 57 Wikimedia Commons files, 18 from the Library of Congress and 13 from the Met's Open Access. 84 have a note; four are label only. Log in docs/HISTORY.md.

- Maps and charts, 24: Minard's Napoleon chart, Snow's cholera map, Leo Belgicus, the Cantino planisphere, Nolli's Rome, William Smith's geological map, Playfair, Priestley's Chart of Biography, the Ebstorf and Psalter maps, the Fool's Cap map, the Carte de Tendre, Halley, al-Idrisi, Ogilby, Vaz Dourado, the 1908 Tube map, Byrne's Euclid, Nightingale's rose diagram, Blaeu, Juan de la Cosa, Finé's heart-shaped world, Leonardo's solid for Pacioli, a Japanese copy of Ricci's world map.
- Type and lettering, 15: Bodoni, the Doves Bible, Arrighi, Bickham, Thorne's and Caslon's fat faces, Figgins, De Aetna, Plantin, Granjon, Master E. S.'s letter, Beham's alphabet, Wachsmuth, Rutlinger, a phrenological chart.
- Bookplates, 13: Dürer for Pirckheimer, Brandenburg's (one of the earliest printed plates), Burgkmair, Washington's, Manet's raven for Poe, Bracquemond for Manet, Homer, E. D. French, Phil May, Vedder, Stassen, Molitor.
- Posters, 21: Moor, Keep Calm and Carry On, Cappiello (Klaus, Thermogène, Cinzano), Hohlwein, Behrens's Kiss, Hassall's Skegness, Hardy's Gaiety Girl, Heine's Simplicissimus, Toorop's Delftsche Slaolie, Bonnard's France-Champagne, Mayakovsky, the 1896 Lumière poster, Broders, two Underground posters.
- Show bills, 15: Kellar, Thurston, Houdini, five Barnum & Bailey, six WPA posters.
- How: Commons search was down, so candidates came from the file lists of about 175 Wikipedia articles, the Commons Ex libris category, the Library of Congress pictures search and the Met's search. 170 were looked at on contact sheets and the picks again large.
- `build.py` is the engine. Picks are in `I/*.py`; `picks.json` maps a key to its source (C Commons, L Library of Congress, M Met); `ii.json` holds the confirmed Commons addresses and sizes; `raw/` holds each record as fetched. Evidence is exact strings from the record (`R`) or a fetched English Wikipedia article (`W`); the passages used are in `w/src/<id>.txt`.
- Five WPA posters are cropped from the Library of Congress's scan of the mount through its IIIF server (`tile.loc.gov/image-services/iiif/…/pct:x,y,w,h/full/0/default.jpg`).
- Rights: every named maker died before 1956, or the work is a US publication from before 1931 or a US federal work (the WPA posters). Behrens's Kiss is a share-alike photograph of the print.

Flagged in the auditNote, not smoothed over: the Pirckheimer plate's date (the Met gives none), the dates of Hohlwein's zoo poster and the Mayakovsky window, two dates on record for the Cinzano poster, "silkscreen" for the WPA posters (the record does not state the medium), the Gaiety Girl file page describing another sheet, and two death years on record for Molitor.

Left out, and why:
- Already here: Tory's letter A, the Du Bois charts, Kitchener, Caslon's specimen, the Grammar of Ornament, four WPA park posters.
- Too small (under 600 px): Booth's poverty map, the Bauhaus 1923 poster, Maurin Quina, the Cat and Mouse Act poster, an abolition broadside, a Jefferys trade card, and the Library of Congress's Kellar, Thurston, Houdini "Do Spirits Return" and Goudy files that stop at 640 px.
- In copyright: Cassandre, Bayer, Lucian Bernhard, Tom Purvis. We Can Do It! is free in the US only and was skipped.
- No good file found: Mendeleev's table, Mercator's 1569 map (faint), Behaim's globe.

`WORK` at the top of build.py points at the sandbox folder that held the thumbnails and Wikipedia articles.
