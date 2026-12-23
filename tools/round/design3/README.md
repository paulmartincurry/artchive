# The design collection, round three: pattern books (19 Dec 2026)

145 plates from five pattern books, chosen by eye from contact sheets of each book's Wikimedia Commons category.
`grow: 'design3'`, VAULT-23423 to 23567.

By book: Owen Jones, The Grammar of Ornament (1868 edition) 21; Albert Racinet, L'Ornement polychrome (1888 edition) 47;
Maurice Pillard Verneuil, L'animal dans la décoration (1897) 39; Verneuil's plates in Eugène Grasset's La Plante et ses
applications ornementales (1896) 28; Anton Seder, Das Thier in der decorativen Kunst (1896) 10.

## How it is built

Same kit as round two (`tools/round/design2/README.md`): `picks.json`, `raw/<n>.txt`, `ii.json`, entries in `I/*.py`,
`build.py [--apply]`. An article key such as `fr:Albert Racinet` reads another Wikipedia (Racinet has no English article).
Every plate carries `designShelf` (Ornament, Pattern, Colour plates). Verneuil is labelled Art Nouveau and Seder Jugendstil
(BYHAND in `tools/movements/label.py`).

## Titles

- Jones: "<Section> Ornament, Plate <number> (The Grammar of Ornament)", from the heading on the plate. Plates XXI and
  LXXXVIII have no caption on the scan and are titled by plate number alone.
- Racinet: the Commons descriptions of the rawpixel scans are unreliable (Persian plates filed as "18th Century"), so
  sections were read from the plate headings by eye. The auditNote says so.
- Verneuil: English first, the French caption in `titleOriginal`. One record's "Sagittarius" is the plant arrowhead.

## Rights

- Jones (d. 1874), Racinet (d. 1893), Seder (d. 1916) and Verneuil (d. 1942) are free everywhere.
- Racinet and Verneuil scans from rawpixel are CC BY-SA 4.0 or CC BY 2.0 as photographs; the rights line says so.
- **Held: La Plante plates by Grasset's other students.** The book's plates were drawn by his students. Only the plates
  signed by Verneuil are in. The record names Georges Bourgeot (d. 1955) and Juliette Milési (d. 1959), whose work is
  still protected in Europe; Mathurin Méheut died in 1958; for others no death date was found. Nothing by them was added.

## Left out

- Jones plates 1, 33, 40, 45: already on the site.
- Jones plate 37: the scan shows the book gutter and a blank foot of the page.
- Jones, "Savage Tribes No. 3": left out for its period title, then added on 22 Dec 2026 on Paul's word as "Clubs, an Adze and a Paddle
  from the Pacific, Plate III", with the book's title in `titleOriginal` (`add_plate3.py`).
- Type specimens: the Commons category "Type specimens" is biology. Still needs a source.

## Checks

Repeat check by CLIP against the whole site at 0.88: none (nearest 0.926, a different plate). Browser test at 1,400
and 390 px: wall, six searches, the open work with its note and movement, three rooms, a movement page, a work page,
no script errors.
