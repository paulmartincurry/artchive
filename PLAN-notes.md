# Notes: the finish plan (1 Dec 2026)

Paul: "make a plan to do as much as we can to get our notes as far along as they can be… I feel like we keep stopping." This file is the plan. Any session working on notes reads it first, works the queue in order, and adds a line to the log at the bottom.

## Where it stands

- 12,488 artworks; 7,549 carry a note; 4,939 are label only.
- Every note follows rule 1 in CLAUDE.md: facts only, each one backed by an exact sentence from a fetched source, kept as evidence in `data/wave7-notes-<n>.json`, applied by `tools/notes/apply.py`.
- Some works will stay label only. A work whose holder, Wikipedia and maker's article say nothing checkable about it gets the label alone. A realistic finish is about 8,700–9,000 of 12,488 with a note (70%); the rest is honest silence, not unfinished work.

## Why we kept stopping, and the fix

1. **The sandbox forgets.** The working folders (/home/claude/w8, w9, w10) vanished between sessions, so each session re-built its tools. Fix: they are now in the repo at `tools/notes/wave7/` (harvesters, `put.py`, `show.py`, `yl.py`, `hv.py`, `match.py`, the skip list `w8/done.json`, `lab2.json` with the maker-article hits). **Start of every session:** `cp -r tools/notes/wave7/w8 tools/notes/wave7/w9 tools/notes/wave7/w10 /home/claude/` (the scripts expect those paths), then rebuild caches with the harvesters as needed. **End of every session:** copy `done.json` and any new tool back into the repo and commit.
2. **Each session ran out of room before the queue did.** Fix: fixed-size batches (about 25 notes), apply, then commit and push after every three or four batches, so a session that ends mid-way loses nothing. The log line says where to pick up.
3. **Each new source was a new decision.** Fix: the queue below is the order, decided once. No check-in with Paul between stages; only the stop conditions below end a run.

## The queue, in order

Each stage: list candidates, write notes in batches, run `WAVE=7 python3 tools/notes/apply.py /home/claude/w10` (check), then `--apply`, then move the batch to `done/`. Skips go to `done.json` so nothing is read twice.

| # | Stage | Works | Tool | Expected notes |
|---|---|---|---|---|
| 1 | **Polish and Slovak curator text** (Warsaw, Kraków, Web umenia). Translation is now allowed (Paul, 1 Dec): evidence keeps the Polish or Slovak sentence. | ~160 open texts | `show.py cyfrowe.mnw.art.pl` / `webumenia.sk` from the census in `w8/cen` | ~120 |
| 2 | **Belvedere, the rest** (141 of 156 unread). Needs Paul's Chrome: a hidden-iframe loop on a sammlung.belvedere.at tab, kept in front (in a background tab it stalls). Filter in the page, dump only essay/provenance hits. | 141 | Chrome loop (see CLAUDE.md, wave 7 holders' pages) | ~60 |
| 3 | **Karlsruhe** object pages (`kunsthalle-karlsruhe.de/kunstwerke/-//<id>/`), German text, translation allowed. Try from the sandbox first, then Chrome. | 140 | new harvester `skk.py` | 0–80 |
| 4 | **Chicago and NGA beyond the description**: Chicago `provenance_text` and `exhibition_history` (api.artic.edu), NGA exhibition histories and old titles (Chrome). Only the facts that tell something: first shown, who owned it, a former title or attribution. | ~700 Chicago, ~740 NGA | `api.artic.edu` fields; Chrome for nga.gov | ~300 |
| 5 | **MKG, Wellcome, LoC, Smithsonian records**: the holder's own description fields not yet read (MKG through Europeana in German). | ~300 | per-holder fetch | ~80 |
| 6 | **The maker's year** (the fallback Paul approved): `yl.py` over `lab2.json` yHits, firm years only, best note first (object facts, then year plus label detail, then the bare year line). | 633 open hits | `w9/yl.py`, `put()` | ~450 |
| 7 | **Wider maker-year pass**: works with a firm year that had no yHit because the maker's article was never fetched or the year sits in a range sentence. Fetch the missing makers' articles, re-run `match.py`. | unknown, maybe 1,000 | `w8/fetchmk.py`, `match.py` | ~300 |
| 8 | **Close out**: every remaining label-only work gets a skip reason in `done.json` (no source / source has no fact / label disagrees). That list is the honest record of what stays label only. | rest | — | 0 |

After each stage: `python3 tools/taste/taste.py --apply`, `python3 tools/build_pages.py`, the headless pass (`tools/round/t_full.py` against the local server on 8768, expect `errors []`), commit, push, a log line here, and the count in CLAUDE.md.

## Rules that don't move

- Facts from fetched text only; evidence must be an exact run of the source (`apply.py` refuses otherwise).
- Read every note for words the evidence doesn't carry ("the collector", "his wife", "a companion piece") and cut them. Don't infer who a name is.
- No praise words, no meaning, no mood; "died", not "passed away". Vary how notes are built.
- Maker-year notes never say the event caused or appears in the work unless the source says so.
- Never route around a holder's limits; pace requests.

## Stop conditions

Stop and tell Paul only if: a holder's text contradicts the label (log it, don't guess); a stage turns up a rights or provenance question under the standing calls; or the remaining material is all thin and the note would be filler.

## Log

- 1 Dec 2026: plan written; tools committed to `tools/notes/wave7/`. 7,549 of 12,488 with a note.
- 1 Dec 2026, evening: stage 1 turned out empty (the Polish and Slovak texts were already used in wave 5). Did the leftover English holder texts instead (`w10/rest.py`: the census texts not yet noted or skipped, almost all Walters): 101 notes, batches 105–111. The Rijksmuseum census texts (wrong objects) and LoC boilerplate went to the skip list. 7,650 with a note. Next: stage 2 (Belvedere, Chrome), then stage 6.
- 1 Dec 2026, night: stage 6 under way (maker's year, batches y6–y12, 112–118). Belvedere loop running in Chrome. 7808 with a note.
- 1 Dec 2026: stage 6 done as far as the yHits go: batches y13–y20 (data/wave7-notes-119..126). What is left in yl.py is skips (no dated fact about the maker that year, a caption for another work, or a fact about a relative). Art with a note: 7,978 of 12,488.
- 1 Dec 2026: stage 2 done (Belvedere loop finished, 36 notes, batch 127; the other objects had no text). Stage 3 done: Karlsruhe's collection JSON (`expo.bsz-bw.de/skk/sammlung/selekt`) carries `katalogtext`, provenance, inscriptions (`beschriftung`), acquisition and exhibition lists; 87 notes (batches 128–130, tools in tools/notes/wave7/w11). The rest have only a purchase year, left label only. Art with a note: 8,101.
- 1 Dec 2026: stage 4, Chicago half done: provenance, inscriptions and exhibition histories from `api.artic.edu` (fetch with curl; Python's client gets 403) for the 683 label-only Chicago works. 287 had something; 199 notes (batches 131–142, tools in tools/notes/wave7/w12), the rest only a plain donor line. Art with a note: 8,300. NGA via Chrome is next.
- 1 Dec 2026: stage 4, NGA started from the open data (no Chrome needed): `objects_text_entries.csv` holds exhibition histories and label texts beside `objects.csv`'s provenance and inscriptions. 611 label-only NGA works not yet skipped; batches g1–g2 done (26 notes, 143–144), the rest wait (tools/notes/wave7/w13/README.md says where to pick up). Art with a note: 8,326.

## Tonight's run (1–2 Dec 2026, Paul: do it all, overnight)
Order: (1) finish NGA notes (tools/notes/wave7/w13); (2) MKG, Wellcome, LoC, Smithsonian records; (3) attribution scan for NGA, Minneapolis and the newer holders (holder's own qualifier on the label, old name kept as `artistWas`); (4) wider maker's-year pass (object facts first); (5) rebuild vectors.mjs, hubs.mjs, make_pairs.py so search sees the new notes, rerun the holdout search test, broken-image sweep; (6) close-out: counts, CLAUDE.md, project brief, morning summary. A send_later nudge back into the chat keeps it going; it is re-set at the end of each turn until close-out. Waiting on Paul: the Paris Musées token, a line under the "i" saying Claude writes the notes.
- 1 Dec 2026 (night): NGA batches g3–g11 (wave7-notes-145..153); list.txt done through VAULT-5462. Art with a note: 8,454.
- 2 Dec 2026 (night): NGA batches g12–g21 (wave7-notes-154..163); list.txt read through VAULT-5491 area of keep_tail.txt. Art with a note: 8618.
- 2 Dec 2026 (night): NGA finished: g22–g26 (wave7-notes-164..168). Every label-only NGA work with a usable provenance, inscription or exhibition record now has a note; thin donor-only and repeated woodcut chains skipped. Art with a note: 8688. Next: MKG, Wellcome, LoC, Smithsonian.
- 2 Dec 2026 (night): step 2 done: Wellcome 28, MKG 24 (from German curator text), LoC 12, Smithsonian 31 (Freer provenance and labels, Cooper Hewitt marks) — wave7-notes-169..172, tools in tools/notes/wave7/w14. LoC and most SAAM records hold only catalogue lines and stay label only. Art with a note: 8783.
- 2 Dec 2026 (night): step 3 (attribution scan): NGA labels already match objects.csv attribution (0 differences); Minneapolis and SMK records show only 'formerly attributed' or Maker unknown cases, no change needed. Step 4 (wider maker's year): 12 range-sentence notes (wave7-notes-173) and 385 age notes from the maker article's birth and death dates, firm single-year works only, attributed/after/workshop makers excluded (174; tools/notes/wave7/w9x/ag.py). Art with a note: 9180.
- 2 Dec 2026 (night): step 5 done: vectors.mjs, hubs.mjs, make_pairs.py rebuilt (7,718 works with pairs); holdout set 6 (tools/round/t_hold6.py) 26/27 known items in the top five; image sweep: 3 IIIF size fixes, Commons answered 429 for 921 files (throttle, not checked). The first search of a headless visit can come back wrong if it runs before the meaning model loads (seen once, fine on repeat): worth a look. Step 6: close-out written here and in CLAUDE.md; stage 8 (skip reasons for the ~3,300 left) not done.
- 2 Dec 2026 (morning): Yale gallery pages (39 notes) and Met pages through Chrome (113 notes), batches 175–179; looser print matching found nothing usable. Art with a note: 9,331 of 12,487. Met and Yale leftovers added to done.json. Stage 8 (skip reasons for the rest) still open.

## Where the label-only works stand (2 Dec 2026)

3,156 artworks have no note. Every route in this plan has been run on them; what is left is what the holders do not publish. By holder, with why:

- **Art Institute of Chicago (455):** `description` used up; what is left has no description, and provenance and exhibition history are only owner and dealer names.
- **National Gallery of Art (313):** open data read (provenance, inscriptions, exhibitions, Wikidata ids); left are bare dealer chains. Object pages answer the sandbox 403.
- **Cleveland (245), Getty (153), Minneapolis (70), Walters (64), Barnes (18), Städel (38):** the holder's own text used up; the rest of their records carry none.
- **Rijksmuseum (192):** its text in our census was unreliable (another object's record under many prints), so only English provenance that plainly fits was used. Re-pull from the Linked Art API per object if it is ever worth another look.
- **RISD (169), Wien Museum (34), Ateneum (23):** object pages mostly empty.
- **Newfields (121), Yale Art Gallery (75), Yale Center for British Art (59):** pages read; the rest give only a credit line or a donor chain.
- **Slovak galleries (119), Warsaw (77), Kraków (33), Romania (25):** curator text, where there is any, was translated and used; the rest have none.
- **Pinakothek (97), SMK (71), Belvedere (64), MKG (50), Karlsruhe (30), Lenbachhaus (18), Stockholm (36):** "About the work" or equivalent used where present; the rest are label only at the holder too.
- **Taipei (63), ColBase (Tokyo 44, Kyoto 12):** descriptions used where present; many records are a title only.
- **Library of Congress (72), Smithsonian American Art (36), Freer (39), Cooper Hewitt (16), Wellcome (34):** catalogue lines and marks only.
- **No holder (45):** buildings, film stills, book plates; only the maker's-year route applies, and those were done.
- **Rule left on purpose:** works dated "c." or by century get no maker's-year or age note, because the year is not firm.

**When to look again:** a holder starts publishing curator text (Chicago and NGA are the big ones); a new Wikipedia article appears on a work (re-run the inventory-number match in `tools/taste/inv_match.json` once a year); or Paul loosens the firm-year rule. Otherwise these stay label only, as rule 1 says.


## Wave 9: the Met, through Chrome (9 Dec 2026)

Paul asked for notes on the label-only Met works. All 716 object pages were read in his Chrome (labels and provenance; method and kit in CLAUDE.md, "Polish pass after the goals", and `tools/notes/wave9/`). 280 notes applied in taste order (`data/wave9-notes-1..4.json`). To do: the other 472 or so, from /home/claude/mn/src (`python3 view.py 304 716` in /home/claude/mn; batches of 30 to 55). 53 pages have no label; those get a provenance note only where the chain tells something, else they stay label only.

## Subject pass (from 12 Dec 2026)

Paul: wherever there is a subject, the note should address it, and notes should not run on (rules in CLAUDE.md, rule 1). Kit in `tools/notes/subject/`: `listq.py` lists candidates (no title word in the note, a film frame, over 60 words, or a sentence over 30) into /tmp/subj/queue.json, front-of-house pool first, then film frames, then by iconicScore; `show.py START COUNT` prints a batch and a numbered contact sheet to look at; `apply.py BATCH.json [--apply]` checks length (70 words, 5 sentences, 32 words a sentence, no dashes or praise words), writes works.js, keeps old and new notes with how the subject was found (`image`, `title`, `source` with the snippet, or `trim`) in `data/subject-notes-<k>.json`, and adds the ids to `done.json` (an entry `{"skip": true}` marks a note read and left). Candidates at the start: 8,049 of 15,775 notes (about 6,500 for subject, 2,550 for length); a sample read suggests about six in ten of the subject flags are real misses.

Log:
- 12 to 18 Dec 2026: batches 1–296, 7,076 notes (subject-notes-1..296), front-of-house pool first, then film frames, then by iconicScore. The main queue is empty (`listq.py` reports 0).
- Held: 103 works whose pictures the sandbox cannot load (SMK Copenhagen 75, Slovak National Gallery 24, National Palace Museum Taipei 3, plus VAULT-143). `WITH_HELD=1 python3 tools/notes/subject/listq.py` lists them. Do them from a session or browser that can reach iip.smk.dk, api.smk.dk, img.webumenia.sk and iiifod.npm.gov.tw. Commons thumbnails do load through `commons.wikimedia.org/w/thumb.php?f=<file>&w=400`, which cleared 39 held works on 18 Dec.
- Lessons: the SEE text was wrong more than a dozen times (cross with no Christ, Muscat not Spain, a squire cutting bread not a youth reading); look at the picture. VAULT-22051's old note said blue stitching on a red, green and black cloth; fixed. Some old notes had wrong ages (Vernet, Aba-Novák, Blaas, Cornelis de Heem, Schadow); fixed. To change a note already in a batch, edit that batch file and keep its `old` as the note on main, or the replay at push skips it.
- VAULT-158: title was "Scivias: Hildegard Receiving a Vision" but the picture is the cosmic egg. Retitled "Scivias I.3: The Cosmos as an Egg" from the Commons file record (12 Dec 2026); slug kept so links still work.

## Voice pass (from 21 Dec 2026)

Paul liked the letter-only wording of notes (PR 125) and asked for site notes to learn from it "without going all the way": less passive, less awkward, still the wall's register. Same facts, nothing added. What changes: active verbs where the note already names who did it, the best fact moved up, choppy or piled sentences joined or split, plain words for catalogue-speak ("carries", "gives the painting to", "this impression"). What stays letter-only: anything that turns to the reader ("look at", "the gold is real"). Passives stay where nobody knows who did it ("it is now given to", "was never photographed"). A thin note (a bare birth year) is a sourcing problem and is left alone.

Kit in `tools/notes/voice/`: `flag.py` queues notes with the tells (passive with "by", two or more passives, "carries", "gives … to", fragments, "this impression", choppy runs) into /tmp/voice/queue.json, art first, front of house then iconicScore, then writing; `show.py START COUNT` prints a stretch; `mk.py START END OUT REWRITES` makes a batch (every id in the stretch not rewritten is marked read and left); `apply.py BATCH [--apply]` refuses any rewrite that brings in a number or a name the old note, title and maker don't have, or loses one (unless `"cut": true`), plus the usual length, dash, praise-word and reader-address checks, and keeps old and new in `data/voice-notes-<k>.json`; `replay.py` re-applies those files after a reset to main (only where the note on main still equals `old`).

Log:
- 21 Dec 2026: 2,822 candidates (2,227 art, 595 writing). Most famous works read fine already; about one in three flagged notes is rewritten.
- 21 Dec 2026: queue finished. 875 notes rewritten, 771 art and 104 writing (PRs 126 to 129, then part 5). Art notes changed about one in three; writing notes mostly read well already and changed about one in six, almost all "was published by X" turned round. Notes shared by many cards (the Qur'an, Aesop, Teasdale, Grant) were turned once and the same wording applied to each.
- apply.py's length limits are relative: a rewrite may be as long as the old note where the old one was already past 70 words, 5 sentences or 32 words a sentence. Run guard/check.py before committing; it caught one British spelling ("mould") that apply.py doesn't.
