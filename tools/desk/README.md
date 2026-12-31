# The Saturday desk

Paul, 19 Dec 2026 (launch plan): automate the chores, never the choosing, and have it all ready for review on Saturday
morning. Nothing stacks up: each Saturday replaces the last, so an unused week just goes away. A scheduled Claude task,
"Artchive Saturday desk", runs this every Saturday at 5:47 am Chicago time. The back office's Today page draws it
(`office-desk.js`), and Paul clicks what goes in, as he always has.

Everything lands in the `desk/` folder on main, through one pull request a week (the guard runs, then merge):
`desk.json`, `pins.csv`, `pinned.json` (every work ever put in a pins file, so none repeats), `plan-YYYY-MM.md`
(the month's content plan), `month-YYYY-MM.json` (the month's letters on their days, for the Calendar), `posts-YYYY-MM.json` (its posts) and
`dates-YYYY.json` (the year's special dates, from `dates.py`). The API can't make a side branch from a session, so the folder is the way. **The folder
is public** (GitHub Pages serves it): nothing from the curator inbox beyond a count goes in desk.json; who wrote and
what they want go only in the message to Paul.

**Paul's way of working (19 Dec 2026): he sits down, loads up a month on the back office Calendar, then watches it
run and does it again later.** So the desk only preps what he hasn't already done. Step 1 finds that out; a week he has
filled is left alone, and the desk says so in one line instead of offering it again. Same for posts.

## Each Saturday

0. **Set up.** Clone, `python3 tools/works_join.py`. Write `goatcounter_token` and `buttondown_key` from the project
   memory's keys file to `~/.config/artchive/` (never the repo). Read CLAUDE.md, BRAND.md (newsletter and social),
   and this month's plan (`desk/plan-YYYY-MM.md`).
1. **What's been used.** Buttondown's sent emails (`GET https://api.buttondown.com/v1/emails?status=sent`, header
   `Authorization: Token <key>`): collect every `w/<slug>.html` and `#w/<id>` in their bodies. Last weeks' desks:
   `git log -p -- desk/desk.json` for the colors and subjects already suggested. Don't repeat either within
   about two months.
   Then **what's already done**: `python3 tools/desk/covered.py <this Sunday>` (on the last Saturday of the month,
   `<this Sunday> <last day of next month>`). It reads the letters Paul has scheduled in Buttondown and the Calendar's
   marks. Two letters scheduled in a week: no letters for that week. One: only the missing kind. Posts marked done: no
   posts. A day he planned by hand is his subject: prep that one. If the whole week is done, desk.json still goes out
   (pins, searches, inbox, the guard) with `letters: []` and the posts he still needs.
2. **Letters.** Follow the month's plan, adjusting if something better or more timely turns up.
   - Color of the Week: a color the collection is deep in (reds, golds, blues, teal, earths; true violet is thin),
     a plain name a person would say, the hex, and about 24 candidate artworks by palette and taste, unsent first,
     no maker twice, chosen by eye. Writing goes in only when the line names that color or a close one (Paul,
     19 Dec 2026): `candidates.py colour` lists those lines after the art; none is fine.
   - The second letter rotates Theme, Nation, Year in Paul's browser, so give one of each: `theme` with a subject,
     `nation` with the country name as the site spells it, `year` with `span: [from, to]`. About 20 candidates each,
     art and writing both, unsent first.
   - Every letter is an Open Letter, numbered in one run (Paul, 19 Dec 2026). A sent letter holds 8 to 12 works,
     more or fewer as the subject asks, each with its note; a Theme letter has at least one line of writing.
   - `intro` is a short draft opening for each letter, one or two plain sentences in the "we" voice (BRAND.md), facts
     only, from the works themselves; Paul edits it before it goes. The Load button puts it in an empty opening.
     Write it as sharing, a small step warmer than a note (Paul, 20 Dec 2026: a letter is us reaching out, a note is
     information on a wall someone clicked). "We", "this week", what we pulled together; still facts, no greeting, no
     chat, about 40 words. Example: "Gauguin printed his first lithographs on bright yellow paper. Twenty years later
     Kirchner drew a dancing couple on the same color. This week we pulled ten works where yellow does the work."
   - `why` is one plain line for Paul (the hook, the season), never copy for the letter.
   - `notes` is the letter's own wording of each artwork's note, `{"VAULT-…": "…"}`, for every id in `ids` that has a
     site note (Paul, 20 Dec 2026: the notes in a letter are written as sharing too, for the newsletter only). Start from
     the site note and keep every fact exactly: add no fact, date, name or reading that the site note does not hold, and
     never describe what the note does not describe. What changes is the address: lead with what a reader would want
     to be told, split a long sentence, and now and then point ("Look at the shield at top right", "We know the
     minute", "Nobody found it until 1958"). At most one such touch a note, and most notes need only a word or two
     changed. No greeting, no praise words, no questions, about 65 words at most, American spelling. The site's note is
     never edited from here; a work with no site note gets none. The office shows the letter wording in place of the
     site note, and Reset words brings it back. Example file: `desk/month-2027-01.json`.
3. **Posts** (the series in BRAND.md): the Color reel uses the week's color and its candidates; one Look closer, only
   on a work whose detail has a real story (the artist's signature move, a hidden object, a fact from its note), with
   `why`; two Deep cuts (strange or overlooked, still at the bar).
4. **Pins.** About 35 artworks for the coming week, by eye: strong at phone size, vertical or square first, a spread
   of boards from `boards.json`, none in `desk/pinned.json` (its keys are slugs: `python3 -c "import json;print(*json.load(open('desk/pinned.json')))" > used.txt`, then `candidates.py pins --used used.txt`). `python3 tools/desk/pins.py picks.json pins.csv`. The words are
   the label only. publish.py adds them to `desk/pinned.json`.
5. **Searches that came up short.** `python3 tools/desk/misses.py /tmp/desk`. Read the results and keep only real gaps.
   Each item names the search, what came up, and the small round that would answer it at the bar, or "nothing free
   exists" when that's the truth. A gap is never filled with weaker work.
   **And the Numbers page** (31 Dec 2026; `tools/numbers/README.md`). With the Cloudflare connector, run
   `tools/numbers/robots.js` as it stands through `execute` (skip it if the connector is not there). Then
   `python3 tools/numbers/read.py 7`, and `read.py 28` for something to set it against, and leave two to four plain
   sentences with `read.py --say "…" "…"`: what changed, the one thing worth a look, and what it suggests for a letter or
   a post. Real counts, no percentages under 100 visits, "too early to say" when it is. It is for Paul to act on: change
   nothing on the site because of it. The numbers never go in `desk/`, a commit or a pull request; those are public.
6. **Curator inbox.** The daily inbox watch (`tools/inbox/README.md`) already sorts, labels and drafts the site's mail
   and tells Paul the same day when something needs him. Here, with the Gmail connector, only sum up the week:
   `label:open-artchive newer_than:8d`, one line each for Rights, Readers and Creations (Creations are the candidates
   for the letter's creation slot), in the message to Paul only (desk.json gets a count). Services and Spam are left
   out. The old curator.theartchive@gmail.com does not forward and is not watched. Never send.
7. **Public Domain calendar** (first Saturday of the month only). `python3 tools/desk/pdcal.py`. Decide the top makers:
   for each, whether their work clears the bar and is free in the US (published before the US year) or only in Europe,
   and set `status` (todo, held, round, skip) and `why` in `tools/desk/pd/<year>.json`. Commit that through a pull
   request (the guard runs) and merge. Report the makers set for the 1 January round.
8. **Month prep** (last Saturday of the month only, and only for the slots `covered.py` shows as open). Write
   `month-YYYY-MM.json` for next month: every letter of the month on its day, so Paul can load the whole month in one
   sitting from the Calendar. Shape: `{"month": "2027-02", "made": "…", "letters": [{"date": "2027-02-02", "kind":
   "colour", "name": "…", "hex": "#…", "ids": ["VAULT-…"], "intro": "…", "why": "…"}, {"date": "2027-02-05", "kind":
   "theme", "subject": "…", …}, {"kind": "nation", "subject": "<country as the site spells it>"}, {"kind": "year",
   "span": [1889, 1889]}]}`. Color on Tuesday and the rotating letter on Friday unless a date asks for another day
   (the hook's own day wins: `desk/dates-YYYY.json` has them, with how many works we hold for each). `ids` are about
   ten works in the letter's order, chosen by eye as in step 2, and `intro` the short draft opening. Always write `ids` for Theme and Color letters
   (20 Dec 2026: Fill it on a fuzzy theme once put a Dance of Death in "Beginnings"): a pool of 12 to 15, best first,
   lines first, each one read against the subject, more than ten so a repeated maker has a stand-in. Nation and Year
   may go without, since the office matches those exactly. `why` is the hook in one line. Pass the file to publish.py. Each later Saturday
   may rewrite the slots still open (a better hook, a thin search) and must not touch a day already scheduled.
   **And the month's posts** (22 Dec 2026): `posts-YYYY-MM.json`, which the Calendar shows as suggestions beside the
   letters, each already made into slides (`office-social.js`). Add `"kind": "video"` for a reel
   (one Color or Look closer a week is a good share, since TikTok and Instagram both favor video); `secs`, `move`, `say`, `cov`, `fold` and
   `end` shape it (docs/FEATURES.md, Videos on the Calendar), and with none of them it still comes out right. Keep it under 15 seconds. Copy the shape of `desk/posts-2027-01.json`: `{"month",
   "made", "note", "posts": [{"id": "<date>-<series>", "date", "at", "tt", "series", "title", "ids", "caption", "why",
   "hex", "board", "boxes"}]}`. About four a week: a Color on the evening of its letter, a Look closer on Sunday, one or
   two of Greatest hits (an artist's birthday, a theme) and Deep cut. `at` is Instagram and Pinterest, `tt` TikTok,
   Chicago time. Times to start from (Buffer's 2026 study of 52 million posts): Instagram weekdays 9 am or 6 pm, Thursday
   9 am best, Friday worst; TikTok Sunday 9 am best, then weekday evenings. Once Buffer has a month of our own numbers,
   go by those. `why` is one plain line on why that day. Captions follow the letters' voice, two to five short
   sentences, every fact from the work's note or a page you fetched, ending on openartchive.com; no hashtags. Nothing
   with `euFree` or `noPrint`, no writing still in copyright (`wr` in detail.json), a wide berth on days of mourning
   (nothing on 27 January). Look closer needs `boxes`, two or three details as [x, y, w, h] fractions of the picture,
   about 4:5; only details with a real story. Look at every slide before publishing (open the Calendar in the headless
   browser) and drop a scan with a color bar or a crop that misses. Don't repeat a work within three months, and leave
   alone what `covered.py` lists as Paul's. In January also add a Class of 2027 post once it has landed. Never remove or
   rewrite a post with `from: "launch"` or `"pin"`: those are Paul's, from his launch doc (22 Dec 2026).
   In December also run `python3 tools/desk/dates.py <next year>` (and `makers_dates.py` first if many makers were
   added) and commit `desk/dates-<year>.json`.
   Also write next month's `plan-YYYY-MM.md`: for each week, the Color of
   the Week, the second letter's subject, the social series slots, and the hook it rides (hooks: CLAUDE.md, the launch
   plan's calendar, the month's own dates, worldwide, never forced). Then each Saturday follows it and adjusts.
9. **The guard.** `gh api repos/paulmartincurry/artchive/actions/workflows/guard.yml/runs?branch=main&per_page=5`:
   say if the last run on main failed and what.
10. **Publish.** Write `desk.json` (shape below), then `python3 tools/desk/publish.py desk.json [pins.csv]
    [plan-YYYY-MM.md] [month-YYYY-MM.json] [posts-YYYY-MM.json]`, which copies them into `desk/` and adds this week's pins to `desk/pinned.json`. Commit on the
    session's branch, open a pull request, wait for the guard, merge. Then post one short message for Paul: the desk is ready,
    the week's color and subjects, anything from the inbox that needs him, and any new break. No file paths.

## desk.json

```json
{"week": "2026-12-26", "made": "2026-12-26T11:47:00Z",
 "letters": [{"kind": "colour", "name": "Oxblood", "hex": "#6b1f1a", "ids": ["VAULT-…"], "intro": "…", "why": "…"},
             {"kind": "theme", "subject": "Snow", "ids": [], "why": ""},
             {"kind": "nation", "subject": "Japan", "ids": [], "why": ""},
             {"kind": "year", "span": [1889, 1889], "ids": [], "why": ""}],
 "posts": {"colour": {"name": "Oxblood", "hex": "#6b1f1a", "ids": []}, "lookcloser": {"id": "VAULT-…", "why": ""},
           "deepcut": ["VAULT-…"]},
 "pins": {"count": 35, "boards": ["…"]},
 "plan": {"month": "2027-01", "file": "plan-2027-01.md"},
 "report": [{"h": "Searches that came up short", "items": ["…"]}, {"h": "Curator inbox", "items": []},
            {"h": "Public Domain calendar", "items": []}, {"h": "The guard", "items": []}]}
```
