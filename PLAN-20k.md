# The run to 20,000 (Paul, 4 Dec 2026: "keep going, and give yourself whatever instructions needed so you can keep going and going")

Standing permission: work through this queue without stopping between rounds. Push after each round once its tests pass. Write a line in the log at the bottom after each round. Read CLAUDE.md first; this file only sets the order and the rhythm.

## The target
- 20,000 works: about 16,800 art and 3,200 writing (writing holds about one in six).
- Notes keep pace: the share of artworks with a note never drops below 74%. After every art round, write notes for that round from the holder's own text before starting the next round.
- One bar for everything, every work chosen by eye. A gap stays open rather than filled with weaker work.

## The rhythm
1. An art round of 100–250 from one holder (pool → contact sheets → picks → look again larger → build → pipeline → dedupe → tests → push).
2. Its notes (holder text first, Wikipedia on the exact work second, the maker's year last), then push.
3. After about every 600 artworks, a writing round of 40–80 pieces (plain speech that reads modern; leads below), then push.
4. Update CLAUDE.md (a short section per round) and this log.

Pipeline after a merge: colour.py and colour2.py (cwd /home/claude/vis), embed.mjs (cwd vis; first clear vis/img of the last round and drop the new id range from vis/emb.json), merge_search, merge_colour, places, medgroup, dedupe (tools/round/dedupe.py 0.92), apply_aliases, vectors, hubs, make_pairs, taste --apply, placards --apply, build_pages, t_full. Writing rounds skip colour, embed and dedupe.

## The queue (art)
1. Paris Musées, rest: Cernuschi (Asian art, colour, out of Europe), Atget at Carnavalet (photographs: the paper watchout, take the strongest only), Galliera (fashion plates and drawings), Carnavalet paintings, Vie romantique, Cognacq-Jay. The kit is tools/round/parismusees/ (crawl.py, thumbs.py, fetch_obj.py, build.py). Polite: 10 s between requests, HTTP/1.1, the server is down at night (Paris morning).
2. Holders read but not yet pulled deep: the Rijksmuseum beyond paintings (prints, Asian art, applied arts), the Met beyond the highlights (Asian art, Islamic, arms and armour, costume), Cleveland's other departments, NGA's prints and drawings, the Smithsonian (Freer, Cooper Hewitt design, SAAM), LACMA (check its open terms), Te Papa (needs a key), the Library of Congress archives Paul approved (Highsmith, Margolies more, Frissell).
3. Second rounds where the first pool still held strong unpicked work: Pinakothek (a third pass), Städel, Belvedere, Walters, ColBase, National Palace Museum.
Lean: colour, drama, non-Europe where it meets the bar; watch pale paper.

## The queue (writing)
Gutenberg files already fetched or listed in /home/claude/r96 (copy tools/round/words6 for the kit): Good-bye to All That, The Forbidden Zone, Death of a Hero, A High Wind in Jamaica, The Woman of Andros, Quartet, Very Good Jeeves, Is Sex Necessary?, A Preface to Morals, Tamed Cynic, Letters of Hart Crane, The Black Christ, Angel Pavement, Steppenwolf (more), Freud and Russell (more), and the unrenewed magazine stories (Piper, Leiber, Sheckley, Pohl, Dick, Bradbury, Knight, Merril, Herbert, Simak, Brackett). Each January the next year's books come free.

## Stop and ask Paul only for
Anything that deletes existing content, changes direction, needs his accounts or keys, or a rights call the rules do not settle. Otherwise make the call, log it, keep going.

## Keeping the session alive
Background jobs die when a reply ends or the sandbox restarts. Before ending a reply, schedule a check-in back into the session (send_later) that says: read PLAN-20k.md and the log, then pick up the next step. If the sandbox restarted, the repo and working folders are still there; restart the fetchers.

## Log
- 4 Dec 2026: goal set (20,000; notes at least 74%; writing creeps up). Modern writing round, 39 pieces. Paris round one, 126 works, 54 notes. Site 15,071 (12,630 art, 2,441 writing); notes 74.3%.
- 4 Dec 2026: Cleveland round two, 209 works (manuscripts, textiles, drawings, enamel, lacquer, glass), 147 notes. Site 15,280 (12,839 art, 2,441 writing); notes 74.2% (just under 74.3: recover it with the next round's notes). Paris listing resumed (pp_paint, carn_paint …).
- 4 Dec 2026: Chicago round two, 178 works (textiles, drawings, ceramics, glass, armour, sculpture, books, bronzes, miniatures), 112 notes (92 on the round, 20 on older Chicago and Cleveland label-only works). Site 15,458 (13,017 art, 2,441 writing); notes 74.1%. Paris listing still blocked at night (503). Next: a holder with rich curator text (the Met beyond the highlights through Chrome, or Paris when it answers), then the writing round at about 13,230 art.
- 4 Dec 2026: modern writing round two, 37 pieces (LIT-2636 to 2672, words7). Site 15,495 (13,017 art, 2,478 writing). Next: an art round from a holder with rich curator text, then its notes.
- 4 Dec 2026: Getty manuscripts round two, 106 leaves (getty2), 78 notes from Getty descriptions. 37 picks cut as repeats of Getty records already here (same picture, different record). Site 15,601 (13,123 art, 2,478 writing); notes 74.1%. Next: another holder with curator text (the Met beyond the highlights, or Cleveland or Chicago paintings and drawings again: Paul says repeat departments are fine, quality and use first).
- 5 Dec 2026: Cleveland round three, 158 works (Indian, Japanese and Chinese painting, the Schlägl panels, 1890s graphic prints), 107 notes. Site 15,759 (13,281 art, 2,478 writing); notes 74.0%. Writing round three is due now (art passed 13,230 + 600 ≈ 13,630 soon): next.
- 5 Dec 2026: modern writing round three, 40 pieces (LIT-2673 to 2712, words8: Milne, Eddington, Hughes's Weary Blues, Lovecraft, Yeats's Tower, Hesse, Freud, Schweitzer, 1920s openings and closings). Site 15,799 (13,281 art, 2,518 writing). Next: an art round (Met beyond the highlights through Chrome, Paris rest when it answers, or Rijksmuseum beyond paintings).
- 5 Dec 2026: Minneapolis round two, 124 works (mostly textiles off view: Qing robes, Noh robes, Navajo and Plains, quilts, tapestries; lacquer; works on paper), 119 notes from the museum's curator text. Site 15,923 (13,405 art, 2,518 writing); notes 74.2%. Next: another art round (Met beyond the highlights through Chrome, the Rijksmuseum beyond paintings, or Paris when it answers), then writing round four at about 13,880 art.
- 5 Dec 2026: Cleveland round four, 123 objects, sculpture and textiles (one more cut after the merge: a beaker the museum is checking for authenticity), 118 notes. Site 16,046 (13,528 art, 2,518 writing); notes 74.4%. Next: writing round four (due at about 13,880 art; do it next or after one more art round), then art from the Rijksmuseum beyond paintings, the Met through Chrome, or Paris when it answers.
- 5 Dec 2026: modern writing round four, 40 pieces (LIT-2713 to 2752, words9: Seven Pillars, Zeno, Gatsby, Mrs Dalloway, Forster's Aspects and The Machine Stops, Russell, Gide, 1920s openings, Thurber and White, Benchley, McKay, Teasdale, Cullen). Site 16,086 (13,528 art, 2,558 writing). Next: an art round (the Rijksmuseum beyond paintings, the Met through Chrome, or Paris when it answers), then its notes. Next writing round at about 14,500 art.
- 5 Dec 2026: SAAM round, 150 works (Smithsonian American Art Museum: Cole, Church, Moran, Quidor, Ryder, Tanner, Thayer, Saÿen, Catlin landscapes and hunts, quilts and hooked rugs), 81 notes from the museum's labels. Site 16,236 (13,678 art, 2,558 writing); notes 74.2%. Next: Paris Musées when its server answers (the crawler in /home/claude/r95 keeps retrying), or the National Museum of Asian Art (unit_code:NMAA, 4,718 records with images) through the same SI kit; next writing round at about 14,280 art.
- 5 Dec 2026: NMAA round, 145 works (Freer and Sackler: 52 Rajput and Pahari pages from the Benkaim gift, Rinpa and Kano screens, Genji screens, ukiyo-e paintings, Wu Zhang leaves, Ming kesi, four Whistler etchings, tea bowls and lacquer), 115 notes from the museum's labels and provenance. Site 16,381 (13,823 art, 2,558 writing); notes 74.2%. Next: writing round five (due at about 14,280 art; do it after one more art round), then Paris Musées when it answers, the Rijksmuseum beyond paintings, or the Met through Chrome.
- 5 Dec 2026: CHNDM round, 87 works (Cooper Hewitt: 45 Frederic Church oil sketches from Olana, the Andes, Jamaica, Petra and the Alps; two Homer oils; Ferriss's 1922 zoning study; wallpapers, Swiss glass panels, samplers, Paul et Virginie toile, design drawings, Rookwood and Grueby), 78 notes from the museum's descriptions. Then modern writing round five, 18 pieces (LIT-2753 to 2770, words10: seven chapters of The Prophet, The Sun Also Rises, Babbitt, Lolly Willowes, Jacob's Room, Carry On Jeeves, The Good Soldier, Women in Love). Site 16,486 (13,910 art, 2,576 writing); notes 74.3%. Next: the Rijksmuseum beyond paintings, the Met through Chrome, or Paris Musées if it answers; another Smithsonian unit (NMAH, NPG) through the SI kit is a fallback. Next writing round at about 14,500 art.
