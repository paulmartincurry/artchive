# One work for every nation, round twelve (15 Dec 2026)

Second batch toward at least one real artwork for every nation: 17 works, `grow: 'countries12'`, ids VAULT-22706 to VAULT-22722, for 11 more nations. Log in docs/HISTORY.md, leads and what is still at nothing in PLAN-countries.md. The count: `python3 tools/round/countries11/nations.py`.

- Rijksmuseum by place name (`work/rk2.py`, records in `work/rk2.json`): voyage prints of Mauritius (the Dutch camp of 1598, with the dodo), São Tomé, Cabo Verde and Timor, a postcard of Basseterre, a Brunei cent of 1886. Two are cut from their mount or margin through the museum's image server (`work/rkcrop2.json`).
- Wikimedia Commons by category (`work/c2.py`, sizes and licences in `work/ii2.json`): the Wassu stone circles (Gambia), painted house fronts in Oualata (Mauritania), two Palau ornaments, a calabash bottle from Equatorial Guinea in Madrid, a tais in Lisbon, three Kabiyé figures in Lyon.
- `build12.py` holds the picks, titles, filing, picture descriptions and notes in one table and sets `mgHint`, which tools/medgroup.py reads for this round.
- Left out after looking: files under 600 px (the Maldives lacquer photographs, the Tropenmuseum's Eritrean crosses), a Fang relic box, a caricature lithograph of a drummer in Mauritius, an 1803 print of nude "Pelew Islanders", game cards with small Togo photographs, an Italian state-museum object photographed under a non-commercial notice.

The scripts were run from a working folder with the images and fetched Wikipedia articles beside them, so `WORK` at the top of build12.py needs pointing at wherever those are fetched to.
