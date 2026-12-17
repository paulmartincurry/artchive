# The last two nations, round fifteen (17 Dec 2026)

Djibouti and Comoros were the only nations with no artwork. Paul asked for one more hunt, museums in the two countries included. 8 works, `grow: 'countries15'`, ids VAULT-22793 to VAULT-22800. Log in docs/HISTORY.md, leads in PLAN-countries.md.

- Djibouti (6): photographs of Tadjoura and Obock from an album the BnF catalogues under Maurice Maindron, 1893 (Gallica scans on Wikimedia Commons, about 11,000 px, mounted on card). Each is cut from the mount and hosted in `images/crops/commons_maindron_*.jpg`; the crop boxes are in `work/ccrop.json`. Captions printed on the prints were read from the scans and are in `CX` in build15.py.
- Comoros (2): a group photograph of Sultan Said Ali (before 1916; the Commons file gives the national documentation centre in Moroni as its source) and Eugène Gallois's glass photograph of Mutsamudu, 1902 to 1908 (Gallica scan on Commons).
- `build15.py` is round fourteen's engine with a new table and a crop branch for Commons files. `work/s.py` is the Commons search that found them; file pages are cached in `raw/`.
- Held: the Library of Congress's Africana Historic Postcard Collection has 11 Comoros and about 20 Djibouti cards at 2,300 px (search loc.gov/photos for comoro, djibouti). None of the good ones carries a date or postmark and the Library makes no rights statement, so a pre-1931 date could not be shown. Best of them: Le Kartala en éruption, Pirogue à double balancier, Une rue de Moroni, Mosquée Hamoudi, Danses guerrières.
- Not reachable or nothing online: Gallica itself (403 to the sandbox), the Comoros national museum (CNDRS) and the Djibouti Museum (no online collection), the Met (nothing by place).

`WORK` at the top of build15.py needs pointing at wherever the images and fetched Wikipedia articles are.
