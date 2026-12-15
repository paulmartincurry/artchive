# One work for every nation, round thirteen (15 Dec 2026)

Third batch toward at least one real artwork for every nation: 11 works, `grow: 'countries13'`, ids VAULT-22723 to VAULT-22733, for seven more nations (Eritrea, Kuwait, Qatar, Tuvalu, Nauru, Maldives, Burundi). Log in docs/HISTORY.md, what is still at nothing in PLAN-countries.md. The count: `python3 tools/round/countries11/nations.py`.

- Wikimedia Commons by category (`work/ch.py` lists a category with sizes, `work/c3.py` fetches file pages and 1,000 px thumbnails for the candidates in `work/picks3.json`). Image addresses in `work/ii3.json` were derived from the file names (md5 path) and confirmed against Commons' imageinfo answer.
- `build13.py` is round twelve's engine with a new table: picks, titles, filing, picture descriptions and notes in one place. It sets `mgHint`, which tools/medgroup.py reads for this round. File pages are cached in `raw/`.
- Left out after looking: Djibouti's "Rock art at Balho" (a photograph of a printed photograph), the Qohaito rock paintings (too faint), the Keskese incense burner (blurred through glass), a "Rwanda-Burundi" shield, a modern canoe model for Tuvalu, colonial photographs of Nauruans.

The scripts were run from a working folder with the images and fetched Wikipedia articles beside them, so `WORK` at the top of build13.py needs pointing at wherever those are fetched to.
