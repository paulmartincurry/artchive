# Brief: object inventory for search (hidden, never shown on the site)

The Open Artchive already has a hidden one-line description of every picture (`seeText`). It summarises. This pass does something else: it lists the **nameable things** in the picture, so a search for "umbrella" finds the umbrella held by the third figure from the left, not only pictures *about* umbrellas. The lists are never displayed; search reads them. Accuracy matters more than length.

## Your batch
Contact sheets in the folder you are given. Each `iNNNN.jpg` shows up to 4 works (2 × 2, 600 px cells) with yellow numbers 1–4; `iNNNN.txt` lists, per number: id, title, maker, date, medium (tab-separated). Read the `.txt`, then the `.jpg` (one image per Read), then write a list for every numbered work.

## What to list
- Concrete, nameable things you can actually see: people by kind (man, woman, child, baby, old man, soldier, monk, nun, angel, king), animals (dog, horse, cat, owl, fish, snake), clothing and things worn (hat, turban, crown, veil, armour, helmet, necklace, mask), things held or used (umbrella, fan, sword, spear, book, letter, pipe, candle, lantern, mirror, cup, basket, musical instruments by name), furniture and buildings (chair, table, bed, ladder, window, door, staircase, column, bridge, church, tower, windmill), vehicles (boat, ship, carriage, cart, train), nature (tree, cypress, palm, flower by name only if sure, moon, sun, cloud, rainbow, waterfall, rock, mountain, wave, snow), food (bread, grapes, lemon, fish), body parts that are a subject (skull, hand, eye, bones), and anything odd (a monkey on a chair, a ladder to nowhere).
- One plain English noun each, singular, lower case: `hat` not `hats`, `dog` not `small brown dog`. Add one word in front only when the kind matters for search: `top hat`, `straw hat`, `sailing ship`, `oil lamp`. No colours, no counts, no adjectives of mood.
- Include small and background things if you can make them out: a dog under the table, a ship on the horizon, a crucifix on the wall. That is the point of the pass.
- Do not repeat what the title already says unless it is visible (it usually is; list it anyway).
- Only what you can see. If you're unsure what an object is, leave it out. A wrong tag is worse than a missing one.
- For works with no nameable things (abstracts, plain patterns, a blank glaze) write an empty list, or just the object itself (`bowl`, `vase`, `textile`) if it is an object.
- Nudity, violence and death: plain nouns (`nude`, `corpse`, `blood`, `severed head`, `gallows`). Fine and needed.
- Usually 5–25 items. Busy crowd scenes may run to 40. Never pad.

## Output
Append one JSON object per line to the `.jsonl` file you are given:
`{"id": "VAULT-123", "o": ["hat", "dog", "candle", "ladder"]}`
Write after each sheet (append with a short Python or Bash heredoc). Use the ids from the `.txt`, matched by number. If a cell is blank or broken, write `"o": null`.

## Keep your messages short
Don't repeat the lists in replies. Final reply: sheets done, works written, any blank ids. Under 50 words.
