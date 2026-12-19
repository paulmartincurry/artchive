# The Saturday desk

Paul, 19 Dec 2026 (launch plan): automate the chores, never the choosing, and have it all ready for review on Saturday
morning. Nothing stacks up: each Saturday replaces the last, so an unused week just goes away. A scheduled Claude task,
"Artchive Saturday desk", runs this every Saturday at 5:47 am Chicago time. The back office's Today page draws it
(`office-desk.js`), and Paul clicks what goes in, as he always has.

Everything lands on the `desk` branch (never main, so no weekly commit or rebuild): `desk.json`, `pins.csv`,
`pinned.json` (every work ever put in a pins file, so none repeats) and `plan-YYYY-MM.md` (the month's content plan).

## Each Saturday

0. **Set up.** Clone, `python3 tools/works_join.py`. Write `goatcounter_token` and `buttondown_key` from the project
   memory's keys file to `~/.config/artchive/` (never the repo). Read CLAUDE.md, BRAND.md (newsletter and social),
   and this month's plan from the desk branch (`git fetch origin desk && git show FETCH_HEAD:plan-YYYY-MM.md`).
1. **What's been used.** Buttondown's sent emails (`GET https://api.buttondown.com/v1/emails?status=sent`, header
   `Authorization: Token <key>`): collect every `w/<slug>.html` and `#w/<id>` in their bodies. Last weeks' desks:
   `git log -p origin/desk -- desk.json` for the colors and subjects already suggested. Don't repeat either within
   about two months.
2. **Letters.** Follow the month's plan, adjusting if something better or more timely turns up.
   - Color of the Week: a color the collection is deep in (reds, golds, blues, teal, earths; true violet is thin),
     a plain name a person would say, the hex, and about 24 candidate artworks by palette and taste, unsent first,
     no maker twice, chosen by eye.
   - The second letter rotates Theme, Nation, Year in Paul's browser, so give one of each: `theme` with a subject,
     `nation` with the country name as the site spells it, `year` with `span: [from, to]`. About 20 candidates each,
     art and writing both, unsent first.
   - `why` is one plain line for Paul (the hook, the season), never copy for the letter.
3. **Posts** (the series in BRAND.md): the Color reel uses the week's color and its candidates; one Look closer, only
   on a work whose detail has a real story (the artist's signature move, a hidden object, a fact from its note), with
   `why`; two Deep cuts (strange or overlooked, still at the bar); two Pairs (an artwork and a line that answer each
   other; `data/pairs.json` has the site's own pairings).
4. **Pins.** About 35 artworks for the coming week, by eye: strong at phone size, vertical or square first, a spread
   of boards from `boards.json`, none in `pinned.json`. `python3 tools/desk/pins.py picks.json pins.csv`. The words are
   the label only. Append the ids to `pinned.json`.
5. **Searches that came up short.** `python3 tools/desk/misses.py /tmp/desk`. Read the results and keep only real gaps.
   Each item names the search, what came up, and the small round that would answer it at the bar, or "nothing free
   exists" when that's the truth. A gap is never filled with weaker work.
6. **Curator inbox.** With the Gmail connector: mail to curator.theartchive@gmail.com in the last eight days (Paul
   forwards that address to his Gmail). One line each: who, what, and whether it needs him. Takedown requests and
   anything about rights go first. Draft replies in Gmail Drafts in his plain voice when one is needed; never send.
   If nothing forwarded has ever arrived, say once that forwarding isn't set up yet.
7. **Public Domain calendar** (first Saturday of the month only). `python3 tools/desk/pdcal.py`. Decide the top makers:
   for each, whether their work clears the bar and is free in the US (published before the US year) or only in Europe,
   and set `status` (todo, held, round, skip) and `why` in `tools/desk/pd/<year>.json`. Commit that through a pull
   request (the guard runs) and merge. Report the makers set for the 1 January round.
8. **Monthly plan** (last Saturday of the month only). Write next month's `plan-YYYY-MM.md`: for each week, the Color of
   the Week, the second letter's subject, the social series slots, and the hook it rides (hooks: CLAUDE.md, the launch
   plan's calendar, the month's own dates, worldwide, never forced). Then each Saturday follows it and adjusts.
9. **The guard.** `gh api repos/paulmartincurry/artchive/actions/workflows/guard.yml/runs?branch=main&per_page=5`:
   say if the last run on main failed and what.
10. **Publish.** Write `desk.json` (shape below), `python3 tools/desk/publish.py desk.json pins.csv`, and put
    `pinned.json` and any plan with the same script's `put`. Then post one short message for Paul: the desk is ready,
    the week's color and subjects, anything from the inbox that needs him, and any new break. No file paths.

## desk.json

```json
{"week": "2026-12-26", "made": "2026-12-26T11:47:00Z",
 "letters": [{"kind": "colour", "name": "Oxblood", "hex": "#6b1f1a", "ids": ["VAULT-…"], "why": "…"},
             {"kind": "theme", "subject": "Snow", "ids": [], "why": ""},
             {"kind": "nation", "subject": "Japan", "ids": [], "why": ""},
             {"kind": "year", "span": [1889, 1889], "ids": [], "why": ""}],
 "posts": {"colour": {"name": "Oxblood", "hex": "#6b1f1a", "ids": []}, "lookcloser": {"id": "VAULT-…", "why": ""},
           "deepcut": ["VAULT-…"], "pair": [["VAULT-…", "LIT-…"]]},
 "pins": {"count": 35, "boards": ["…"]},
 "plan": {"month": "2027-01", "file": "plan-2027-01.md"},
 "report": [{"h": "Searches that came up short", "items": ["…"]}, {"h": "Curator inbox", "items": []},
            {"h": "Public Domain calendar", "items": []}, {"h": "The guard", "items": []}]}
```
