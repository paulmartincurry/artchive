# Thin countries, round eight (15 Dec 2026)

Lap two, third round: 59 works, `grow: 'countries8'`: 37 from the Smithsonian's open-access art and history museums, 22 from the Cleveland Museum of Art. Log in docs/HISTORY.md, leads in PLAN-countries.md.

- `siq.py` asks the Smithsonian Open Access API by place (`place:"X"`, CC0 images only, art and history units only, or the natural-history specimens swamp everything). It reads the api.data.gov key from `~/.config/artchive/si_key`; the key is never in the repo. `c.py` drops documents and post-1930 records and fetches thumbnails. `cma.py` asks Cleveland by culture.
- `make_items.py` turns the records looked at into one list, `items.json` (title, maker, date, region, image, rights line, and the record text the notes are written from). The picks, the titles made distinct and the filing calls are the two tables at its top. Twelve photographs and sketches are cropped to the work inside its mount or card with the Smithsonian's IIIF server (`ids.si.edu/ids/iiif/<id>/pct:x,y,w,h/…`).
- `ann.txt` holds one line per work (key, subject, mood, score, picture description, tags, note, evidence fragments); `build8.py` builds the records and the notes kit (`w/notes`, `w/src`) from them and refuses a work already on the site. That check caught a pair of Kuressaare gloves (VAULT-14403), dropped before the build.

The scripts were run from a working folder with the images beside them, so the paths at the top of each need pointing at wherever those are fetched to.
