# Thin countries, round ten (15 Dec 2026)

Lap two, fifth round: 34 objects from the Metropolitan Museum of Art's Open Access records, `grow: 'countries10'`. Log in docs/HISTORY.md, leads in PLAN-countries.md.

- The Met retired its old search on 1 Oct 2026; `/public/collection/v1.1/search` replaces it and takes `geoLocation`, `hasImages`, `q`, `limit` and `offset`. `q.py` asks it by place for 51 thin countries; `o.py` fetches each object record and keeps those marked public domain with an image that are not already on the site. `obj/` holds the 34 records used. A pair of gold earrings was built and then taken out: its twin record with the same photograph was already on the site.
- The place search is loose: it returned Greek Macedon coins for Macedonia, European portrait miniatures for Equatorial Guinea and a Philadelphia lithograph for Jordan. Every record's own geography and culture lines were read before it was filed.
- `build10.py` holds the picks, their titles, filing, picture descriptions and notes in one table, builds the records and the notes kit (`w/notes`, `w/src`, the record written out as text) and refuses a work already on the site.

The scripts were run from a working folder with the images beside them, so the paths at the top of each need pointing at wherever those are fetched to.
