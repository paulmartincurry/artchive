# Class of 2027: Public Domain Day round (staged 19 Dec 2026, landed 1 Jan 2027)

## Status (1 Jan 2027)

69 landed, 5 held (`held.json`): Hoffmann's Tall-Case Clock, Reclining Armchair, Chest for Photographs, Side Chair and
Three-Piece Place Setting, because the Art Institute of Chicago had not marked them public domain that morning. None of
its flat works was flagged yet either, so all 65 landed by law (The gate).

**Still to do: run the land step again later in January**, and again whenever asked, until the five are in. A rerun
leaves the landed works exactly as they are and adds only what is new; run the other Landing steps after it, with
`vectors.mjs --new`. The steps the list below was missing: `tools/r2/mirror.py` (screen, vault, manifest), the object
inventory (`tools/search/INVENTORY.md`), boxes (`tools/search/boxes.py`) and the Cutouts workflow.

Put right on landing day: the two Frankenstein lobby cards had each other's file (the words for the laboratory sat on
the torch card, and the reverse), and four Laurencin and Beerbohm notes or descriptions misread a detail. Commons'
`action=raw` answers 429 to cloud machines, so the gate now asks its REST page endpoint and retries. The Met's
`isPublicDomain` was still false on 488694 and 488577.

Paul picked 1 January 2027, Public Domain Day, as the launch day (launch plan, 19 Dec 2026). This kit holds the art that
becomes free that morning, checked and noted in advance, so the landing is mechanical. **Nothing here goes on the site
before 1 January 2027**; `build.py --land --apply` refuses to run earlier.

## What is staged (74 artworks, `grow: 'pd2027'`)

Makers who died in 1956, works up to 1931 (free everywhere from 1 Jan 2027, life plus 70; works up to 1930 were
already free in the US), all from the Art Institute of Chicago, chosen by eye from its 843 px images:

| Maker | Works |
|---|---|
| Emil Nolde | 14 (Red-Haired Girl, Prophet, Death as a Dancer, Dancers, woodcuts and lithographs) |
| Lyonel Feininger | 13 (Carnival in Arcueil, Gelmeroda, the Bauhaus Portfolio title page, the Cathedral woodcut, ships) |
| Frank Brangwyn | 12 (Ruins of War and other war lithographs, the L'Art Nouveau poster, Pilots, Port of Pasajes) |
| Josef Hoffmann | 8 (a reclining armchair, a tall-case clock, chairs, Wiener Werkstätte fabrics, a silver place setting) |
| Marie Laurencin | 8 |
| Alexander Rodchenko | 6 (Mayakovsky, By the Phone, the Worker's Club, Lef cover) |
| Jean Metzinger | 5 |
| Max Beerbohm | 4 caricatures |

And four Commons files from the 1931 American films (published 1931, free in the US from 1 Jan 2027; free in the EU and
UK by the rule of the shorter term, except Germany, the same footing as Nighthawks): Karoly Grosz's Frankenstein teaser
poster, two Frankenstein lobby cards and Universal's publicity photograph of Bela Lugosi as Dracula.

Four come back from `data/look-archive.json` (cut 23 Nov 2026 as look-and-learn) with their old ids and page
addresses: Nolde's Prophet (VAULT-1821) and Death as a Dancer (1822), Rodchenko's Mayakovsky (1808), the Dracula
photograph (2522).

Every note is written; every fact in it is an exact string from the museum's record (`rec/aic<id>.json`) or a fetched
English Wikipedia article (`wk/`, cleaned wikitext, 19 Dec 2026). `build.py` stops if one is missing.

## The gate

Settled 20 Dec 2026 (Paul: "you decide based on previous choices and our intent"; the intent is that the Class of 2027
is the launch-day story). Chicago marks all 70 of its works not public domain today, and in past years it has flipped
new public-domain works some days into January, not on the morning. So the gate is the law, not the flag:

- **Flat works land on 1 Jan whatever Chicago's flag says** (paintings, prints, drawings, photographs, the Lef cover,
  Hoffmann's fabrics: 65 works). Each maker died in 1956, so life plus 70 ended on 31 Dec 2026, and a faithful
  photograph of a flat public-domain work adds no new copyright (US: Bridgeman v. Corel; EU: Article 14 of the 2019
  copyright directive). Their rights line says so instead of quoting the museum's CC0, and the auditNote says the
  flag had not yet changed. Re-check Chicago's flags later in January; nothing needs to change when they flip.
- **Three-dimensional objects wait for the flag** (Hoffmann's clock, armchair, photo chest, side chair and silver place
  setting: 5 works), because a photograph of an object carries the photographer's choices. They go to `held.json`;
  run the land step again later in the week (the Saturday desk can do it).
- The Commons files are checked for a deletion tag, as before.

A dry `--land` on 20 Dec 2026 (no apply) took 69 and held exactly those 5.

## Landing steps (1 Jan 2027, from the repo root)

```
python3 tools/works_join.py --force          # works.js is not in git
mkdir -p /home/claude && ln -sfn "$PWD" /home/claude/artchive && ln -sfn /tmp/pdvis /home/claude/vis   # older tools hard-code these paths (sudo if needed)
PD_VIS=/tmp/pdvis python3 tools/round/pd2027/build.py --land              # look at held.json first
PD_VIS=/tmp/pdvis python3 tools/round/pd2027/build.py --land --apply      # merges, saves 500 px copies in /tmp/pdvis/img
WAVE=pd2027 python3 tools/notes/apply.py tools/round/pd2027/w --apply
cd /tmp/pdvis && python3 /home/claude/artchive/tools/search/colour.py && cd -
python3 tools/search/merge_search.py /tmp/pdvis          # palette, colour families, seeText
python3 tools/search/colour2.py /tmp/pdvis && python3 tools/search/merge_colour.py /tmp/pdvis
python3 tools/medgroup.py --apply && python3 tools/places.py --apply && python3 tools/countries.py --apply
python3 tools/movements/movements.py --apply && python3 tools/movements/world.py --apply && python3 tools/movements/label.py --apply
(cd tools/search && npm ci) && (cd /tmp/pdvis && node /home/claude/artchive/tools/search/embed.mjs)
mkdir -p /home/user/kw && ln -sfn /tmp/pdvis /home/user/kw/vis   # dedupe.py reads this path
python3 tools/round/dedupe.py 0.88                         # repeat check; read the 'within' lines too
node tools/search/vectors.mjs /tmp/pdvis --new             # only the new works' text, then the neighbours
node tools/search/hubs.mjs
python3 tools/taste/taste.py --apply
python3 tools/placards.py --apply                          # placards are rebuilt from what is on the site
python3 tools/notes/spelling/american.py --apply
python3 tools/build_pages.py && python3 tools/guard/check.py
```

Then the headless page check from CLAUDE.md (Before pushing), a pull request, Guard green, merge. Log the round in
docs/HISTORY.md and update the count in CLAUDE.md.

**Last step, after the merge: clear the changed pages from Cloudflare** (30 Dec 2026; it holds work pages for 7 days).
Follow tools/ops/README.md, Clearing changed work pages: wait for the Pages deploy, 5 minutes more, then
`python3 tools/ops/purge.py <main before the merge> <main after>`. The 74 new pages need nothing. If the build touched
thousands of older pages, clear only those whose words or picture changed for this round and let the rest age out.

All of the above was rehearsed on a scratch copy on 19 Dec 2026 with every work let through (`--dry-apply`): see
the rehearsal notes at the end.

## Calls for Paul (not acted on)

- **The Persistence of Memory** (VAULT-544, in the look-and-learn archive). It is on most "free in 2027" lists, but
  Dalí painted it in 1931 and it was first shown at the Julien Levy Gallery in 1932, so whether it was *published* in
  1931 is doubtful, and Dalí died in 1989 (Europe: 2060). Held. If Paul wants it, it would be US-only (`euFree: 2060`)
  and needs a Commons file retagged PD-US.
- **O'Keeffe's Cow's Skull: Red, White, and Blue** (VAULT-1305) and **Grant Wood's Midnight Ride of Paul Revere**
  (VAULT-2533), both 1931 and both at the Met. Free in 2027 only if published in 1931, which their records don't settle.
  Held until the Met's own `isPublicDomain` flips (objects 488694 and 488577); the landing session should check both.
- **M (1931)**: free in the US on 1 Jan 2027 (US-only, Lang died in 1976, `euFree: 2047`), but the only still we had
  is 260 px. Needs a frame from a full-length copy; not staged.
- **Frankenstein and Dracula frames**: the film frames themselves (not just posters and stills) can come from a copy of
  the films after 1 Jan; not staged.
- **Pollock** died in 1956 but his work is American and mostly unpublished before 1931: nothing free. Skipped.
- **Rodchenko**: Russia adds four years for makers who worked in the Second World War (to 2030). The site's footing is
  the US and Europe, so he is in; the auditNote says so.

## Writing

No writing round is staged. The writers on the 1956 list who are already on the site (Milne 11 pieces, de la Mare 7,
Beerbohm 2) show no rights line, so nothing on their cards changes. Books first published in 1931 (Mofolo's Chaka in
F. H. Dutton's translation, Woolf's The Waves, Buck's The Good Earth, Faulkner's Sanctuary, Hammett's The Glass Key)
become free in the US that day, and Project Gutenberg usually posts them on 1 January; the pull quote must come from a
fetched edition, so that is landing-day work, not done here.

## Files

- `I/art.py` the picks, notes and evidence; `build.py` the build and the gate; `size.json` picture sizes
- `rec/` the museum records (Chicago API, 19 Dec 2026) and the Commons file pages; `wk/` the Wikipedia articles
- `dry.json`, `w/` what the build writes (records, note sources for `tools/notes/apply.py`)

## Rehearsal (19 Dec 2026)

Run on a scratch copy of the repo with `PD_SCRATCH=1 build.py --dry-apply` (every work let through) and then every
landing step above, in order: 74 merged, 74 notes applied (`apply.py`: ok 74 held 0), colors measured, medium groups
(the round's `mgHint` is read by `tools/medgroup.py`), countries, movements (Nolde's Expressionism and Die Brücke years
were added to `tools/movements/movements.py` for this), CLIP repeat check at 0.88 (nothing above 0.918, all different
works), vectors (about 15 minutes), hubs, taste (median 27), placards, spelling, build_pages (28,368 pages), Guard
check and page check clean. Headless Chromium with pictures stubbed: searches for nolde, feininger, marie laurencin,
josef hoffmann, brangwyn, rodchenko, frankenstein, dracula and bauhaus each show the new works; `#w/` links to Red-Haired
Girl, Prophet, the Dracula photograph and the Frankenstein poster open with their notes; the restored `w/` pages
(prophet, dracula-publicity-photograph) and red-haired-girl load; no script errors. Not tested: real museum images in the
rooms (Chicago's image server does send `Access-Control-Allow-Origin: *`, checked by curl), real Safari, a real phone. The scratch copy was thrown away; nothing reached the site.
