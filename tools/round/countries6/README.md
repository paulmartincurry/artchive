# Thin countries, round six (15 Dec 2026)

Lap two, first round: 147 works, `grow: 'countries6'`. Log in docs/HISTORY.md, leads in PLAN-countries.md.

- `mia/`: the Minneapolis Institute of Art objects. `mia.py` asks the museum's search API country by country and writes `mia.json` (every record looked at); `order.json` maps a contact-sheet position to a museum id; `picks.json` is the positions kept; `ann.txt` holds one line per kept work (position, subject, mood, score, region line, picture description, tags, note, evidence fragments); `build_mia.py` builds the records and the notes kit from them.
- `ph/`: Kenya (Library of Congress, Matson collection) and Senegal (New York Public Library). `loc/` and `ny/` hold the holders' records as fetched; `build_ph.py` holds the titles, crops, notes and evidence.

The scripts were run from a working folder with the images beside them (`m800/`, `kv/`, `sv/`), so the paths at the top of each need pointing at wherever those are fetched to. The NYPL records were fetched with Paul's API token, which is not in this folder.
