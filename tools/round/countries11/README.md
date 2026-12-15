# One work for every nation, round eleven (15 Dec 2026)

First batch toward Paul's goal of at least one real work for every nation: 55 works, `grow: 'countries11'`, ids VAULT-22651 to VAULT-22705. Log in docs/HISTORY.md, leads and what is still at nothing in PLAN-countries.md.

- Sources, all asked by place for the 39 countries that had no work: the Rijksmuseum (Singapore albumen prints, Caribbean postcards; `work/rk.py`, crops in `work/rkcrop.json` cut the mount away through the museum's IIIF server), Cleveland and Chicago (Lesotho and Eswatini objects, a Brunias), the Met (a Marshall Islands drum) and Wikimedia Commons by category (`work/ch.py`): paintings by Brunias, Batoni, Hearne and Marianne North, Romanesque frescoes from Andorra, and photographs of antiquities and rock art by findspot (Cyrene, Leptis Magna, Tadrart Acacus, Twyfelfontein, Saruq Al Hadid, Nim Li Punit).
- `build11.py` holds the picks, titles, filing, picture descriptions and notes in one table, builds the records and the notes kit (`w/notes`, `w/src`) and refuses a work already on the site. `work/picks.json` and `work/ii.json` are the Commons files and their sizes and licences; `work/src/` the holders' records.
- Every pick was looked at full size. Dropped there: a Cleveland Singapore photograph whose mount reads "Street in Hong Kong", a Brunias with nude children, a print with a library banner across it, and a British Museum Bijagós mask without a firm date.
- Photographs of ancient objects and rock art are share-alike (CC BY-SA) or free; each `rights` line names the photographer and licence. Nothing non-commercial or no-derivatives.

The scripts were run from a working folder with the images and the fetched Wikipedia articles beside them, so `WORK` at the top of build11.py needs pointing at wherever those are fetched to.
