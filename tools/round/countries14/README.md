# Top-up for nations at one to three, round fourteen (16 Dec 2026)

After rounds eleven to thirteen put an artwork under 193 of 195 nations, this round goes back to the ones sitting at one to three: 59 works, `grow: 'countries14'`, ids VAULT-22734 to VAULT-22792, for 26 nations. Log in docs/HISTORY.md, what is still thin in PLAN-countries.md. The count: `python3 tools/round/countries11/nations.py`.

- Rijksmuseum (16): photographs, postcards and voyage prints found by place name (`work/rk14.py`; records in `work/rk.json`, scan sizes in `work/rkinfo.json`, crops in `work/rkcrop.json`). Captions printed on the object were read from the scan and are in `RKX` in build14.py.
- Wikimedia Commons (43) by category (`work/ch.py` lists a category with sizes, `work/c14.py` fetches file pages and 1,000 px thumbnails for the candidates in `work/picks.json`, 100 of them; the table in build14.py names the 43 used by index). Image addresses in `work/ii.json` were derived from the file names (md5 path) and confirmed against Commons' imageinfo answer.
- `build14.py` is round twelve's engine with a new table: picks, titles, filing, picture descriptions and notes in one place. It sets `mgHint`, which tools/medgroup.py reads for this round. File pages are cached in `raw/`.
- Left out after looking: a San Marino mural by Emilio Retrosi (1894; the painter's death year could not be confirmed from a fetched source), Brunei's Omar Ali Saifuddien Mosque (1958), two Madagascar voyage prints of nude "types", Vanuatu grade-society masks, a Bijogo shrine figure, undated Togo colon figures, objects dated only "20th century", a Dilmun seal found in Luristan, faint Saudi rock art, and anything already on the site (a Rijksmuseum Saint Vincent card, the Saint Lucia street scene).

The scripts were run from a working folder with the images and fetched Wikipedia articles beside them, so `WORK` at the top of build14.py needs pointing at wherever those are fetched to.
