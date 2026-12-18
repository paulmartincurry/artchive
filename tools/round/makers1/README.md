# Missing makers, round one (18 Dec 2026)

From the "who made it" search test (17 Dec 2026): makers people search for who had nothing on the site. 27 artworks, `grow: 'makers1'`, VAULT-22996 to VAULT-23022, every one with a note (`WAVE=makers1`, evidence in `data/wavemakers1-notes-1.json`). Log in docs/HISTORY.md.

- Henry Scott Tuke 9 (Tate, National Trust, Art Gallery of NSW, Walker, Falmouth, York, Royal Cornwall Polytechnic Society, two private), all from Wikimedia Commons.
- Séraphine Louis 6 (Senlis, MoMA, Laval and others), Commons.
- Adolf Wölfli 4 (Commons): General View of the Island Neveranger, The Assizes of the Middle Land, Lemon Tavern, Santta-Maria Castle Giant Grape.
- Horace Pippin 2: Cabin in the Cotton (Art Institute of Chicago, CC0) and Old Black Joe (Smithsonian American Art Museum, CC0).
- Augusta Savage 1: Gamin (Cleveland Museum of Art, CC0).
- Aaron Douglas 5: his drawings in The New Negro (1925), cropped through IIIF from the NMAAHC's CC0 photographs of its copy (`rawImageUrl` and `crop` kept). Titled from the book's list of illustrations, with the book in brackets.

How: `build.py` (envs `MK_WORK`, `MK_VIS`) reads `picks.json`, `ii.json` (image addresses and sizes, read from the Commons file pages because the Commons API answered 429 all night; `/tmp/mk/ii_html.py` did it), `rec/*.txt` (each holder's page or record) and `I/art.py` (labels, notes, evidence, describer lines). It refuses an unconfirmed Commons address and leaves out any file under 600 px on its short side.

Rights: Commons files carry PD-old or PD-Art tags (makers died 1890 to 1946); museum files are CC0. Nothing NC or ND.

Left out, and why:
- Too small for the wall (under 600 px): six more Wölfli sheets (Campbell's Tomato Soup, St. Wandanna Cathedral, St. Adolf Throne, The Sea and Island Rings, Zungsang-St.-Adolf-Roosali, Schähren Hall) and the one free Alfred Wallis (Three Boats off the Shore, Aberdeen, 500 px). Wallis is still at nothing; Tate's are not free.
- Tuke's bathing pictures of nude boys (August Blue and the rest): left out on the line about children, a call Paul can reverse. Tuke's Denny and Whale Blowing: their records were empty.
- Still in copyright, so placards instead (`tools/placards.py` EXTRA_MAKERS): Bill Traylor (d. 1949), James Van Der Zee (d. 1983), William H. Johnson (d. 1970), Romaine Brooks (d. 1970); Hannah Höch and Marie Laurencin already had one. Laurencin died in June 1956, so her work before 1931 is free everywhere from 1 January 2027.
- Wölfli's life: he was confined at the Waldau asylum from 1895 after convictions for sexual assaults on children. The notes stick to the drawings.
