# The design collection, round one: WPA posters (19 Dec 2026)

Paul (18 Dec 2026): if this is a tool for designers, they might start at design. First round of the design collection: 210 posters made by the Works Progress Administration's poster divisions between 1936 and 1943, all from the Library of Congress's WPA Poster Collection. `grow: 'design1'`, ids VAULT-23023 to VAULT-23232. Every one has a note. Log in docs/HISTORY.md.

- What is in it: health posters (syphilis, tuberculosis, cancer, clean hands), Federal Theatre and Federal Music Project bills, art-centre and exhibition posters, travel and national parks, books and reading, safety at work and on the road, wartime home-front posters. 117 carry a named designer (Stanley Thomas Clough, Vera Bock, Arlington Gregg, Erik Hans Krause, Shari Weisberg, Jerome Henry Rothstein, Katherine Milhous, Richard Halls, Anthony Velonis and others); 93 are unsigned and credited "Maker unknown, Works Progress Administration".
- How: the collection's whole listing (932 records, `loc.gov/pictures/search/?co=wpapos&fo=json`) was fetched, 835 had a usable scan, all were looked at on contact sheets and 214 picked by eye; the picks were looked at again large. Four fell out at the build (below).
- Images: the Library scans each poster on its mount. Every picture is cut to the sheet through the Library's IIIF server (`tile.loc.gov/image-services/iiif/…/pct:x,y,w,h/…`); the crop for each is in `crops.json` (found by an edge scan, nine set by hand). `v_only.txt` lists the records whose big master file the server will not resize; those use the 1,024 px service file on the wall and the master, cropped, as the full-size file.
- Notes: the first sentence says what is on the poster, from looking at it. Every other fact (designer, city, the date stamped on the back, what the Library says about the copy) is from the Library's own record of that poster, kept as fetched in `raw/<id>.json`; `noteSource` is the record's page. Notes are in `N1.py` to `N3.py`.
- Labels: the medium reads "Color silkscreen" (or "on board"), as the Library gives it. Where the record has a date range, the label says "Between 1936 and 1939" and the year used for sorting is the first.
- Movement: all 210 read "WPA Federal Art Project" (the auditNote carries the collection name so `tools/movements` files them).
- Rights: works of the United States government, which the Library lists with no known restrictions. Free everywhere for any use.
- Repeat check: CLIP against the whole site at 0.88 and within the round at 0.93, no hits. The fourteen WPA works already here were not picked again.

Left out, and why:
- Two wartime posters built on racist caricature of Japanese people ("Alaska: death-trap for the Jap" and a "fag bag" poster): the standing call on work whose point is hate.
- One unsigned copy of a poster already picked in its signed state.
- One fire-hazard poster whose sheet could not be told from its mount.
- About 620 others looked at and passed over: weaker drawing, text-only notices, damaged sheets, or near-twins of a pick.

`build.py` is the engine (`python3 tools/round/design1/build.py` for a dry run, `--apply` to append). It expects the thumbnails and working files in the sandbox folder named at its top.
