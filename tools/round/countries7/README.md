# Thin countries, round seven (15 Dec 2026)

Lap two, second round: 119 works, `grow: 'countries7'`, all from the Minneapolis Institute of Art. Log in docs/HISTORY.md, leads in PLAN-countries.md.

- `mia/mia.py` asks the museum's search API country by country (the list of names is in the file). `mia/thumbs.py` drops the Democratic Republic of the Congo records the "Republic of the Congo" query pulled in and anything dated 1960 or later, writes what is left (`mia.json`, 530 records, 514 with a picture) and fetches thumbnails.
- `order.json` maps a contact-sheet position to a museum id; `picks.json` is the positions kept after the second look; `ann.txt` holds one line per work (position, subject, mood, score, region line, picture description, tags, note, evidence fragments); `build_mia.py` builds the records and the notes kit from them.
- Two Ewe figures (positions 224 and 227) were built and then taken out as twin figures, which round six also passed over. `DROPPED` in `build_mia.py` keeps their ids (VAULT-22437, 22438) unused so the rest keep theirs.

The scripts were run from a working folder with the images beside them (`mth/`, `m800/`), so the paths at the top of each need pointing at wherever those are fetched to.
