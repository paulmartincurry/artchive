# Thin countries, round nine (15 Dec 2026)

Lap two, fourth round: 78 paintings by named makers, `grow: 'countries9'`, for the countries still at nothing or nearly: Slovenia, Croatia, Luxembourg, Malta, Belarus, Georgia, Trinidad and Tobago, North Macedonia, Latvia, Azerbaijan, Moldova, Bosnia and Herzegovina, Lithuania. Log in docs/HISTORY.md, leads in PLAN-countries.md.

- `wd.py` asks Wikidata for paintings with a Commons file by makers of each thin country who died before 1956; `pool.json` is the 413 candidates (list position is the key used everywhere after). `makers.json` holds each kept maker's birth and death years from Wikidata. `ent.json` and `lab.json` are the works' Wikidata records and labels.
- `info.json` is each first pick's Commons size and licence tag; `fp/<key>.txt` its Commons file page. Files under about 600 px on the short side were held.
- `wk/` holds the makers' Wikipedia articles as fetched (English, Slovene, Croatian, German, French, Russian and others); `strip.py` takes the markup off.
- `make_items.py` has the table of the 78 kept works (English title, original title, date, country, medium, holder, size) and writes `items.json` with image addresses, the licence, and the text each note is written from.
- `ann.txt` holds one line per work (key, subject, mood, score, picture description, tags, note, evidence fragments); `build9.py` builds the records and the notes kit (`w/notes`, `w/src`) and refuses a work already on the site, a maker who died after 1955, or a work dated after 1930.

The scripts were run from a working folder with the images beside them, so the paths at the top of each need pointing at wherever those are fetched to.
