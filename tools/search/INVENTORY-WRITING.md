# Brief: things in the writing (hidden, never shown on the site)

The artworks carry `seeObjs`, a hidden list of the nameable things in each picture (INVENTORY.md). This is the same for the writing: a hidden list of the concrete things each piece names, so a search for "raven" or "knife" finds the lines that hold one, and a picture of a moon can meet a line with a moon in it. The lists are never displayed; search reads them. Accuracy matters more than length. Mood is already tagged (`emotionShort`) and is not part of this pass.

## Your batch
A `.txt` file of pieces. Each starts with `=== ID | title | author`, then the text (sometimes a second, older translation after `[older translation]`).

## What to list
- Concrete, nameable things the text names or unmistakably points to: people by kind (king, mother, soldier, child, sailor, beggar), animals (raven, horse, dog, nightingale, snake), body (hand, eye, blood, skull, hair, bone), clothes and things worn (crown, cloak, ring, veil), things held or used (knife, sword, cup, candle, lamp, book, letter, mirror, bell, rope, coin), food and drink (bread, wine, apple, honey), buildings and places by kind (church, tower, grave, garden, city, prison, ship, road, bridge, field), nature and weather (moon, sun, star, sea, river, wave, mountain, rose, tree, rain, snow, storm, fire, wind).
- Images inside a metaphor count: they are the picture the line puts in your head. "Hope is the thing with feathers" gives `feather`; "a rolling stone gathers no moss" gives `stone`, `moss`.
- Old or foreign words become the plain modern noun: steed → `horse`, bark (a vessel) → `boat`, Luna → `moon`, cot (a cottage) → `cottage`, glaive → `sword`. Write only the plain noun.
- One plain English noun each, singular, lower case. Add one word in front only when the kind matters: `sailing ship`, `wedding ring`, `oil lamp`. No adjectives, no counts.
- Not abstractions or ideas: no love, death, time, soul, freedom, truth, God-as-idea, life, beauty, fear. Those are mood and theme and are already tagged. `heart` only when it is the organ or a vivid image (a heart torn out), not every "with all my heart". Keep `god`/`angel`/`devil` only when one appears as a figure in the scene.
- Not people by name (Achilles, Jake), not places by name (Rome, the Thames): the title and text already carry those. Do give the kind: Achilles in a scene of battle is `warrior` only if the text shows him as one.
- Only what is in the text. If a word could mean two things and you can't tell which, leave it out. A wrong tag is worse than a missing one.
- Essays, speeches, aphorisms and letters often name nothing concrete: write an empty list. That is normal and correct.
- No catch-all words (food, thing, object, place, item); name the kind or leave it out.
- Usually 0–15 items. A long descriptive passage may run to 25. Never pad.

## Output
Append one JSON object per line to the `.jsonl` file you are given:
`{"id": "LIT-123", "o": ["raven", "door", "lamp", "chamber"]}`
Write as you go, every 25 pieces or so (append with a short Python heredoc). Every id in the batch gets a line, empty list or not.

## Keep your messages short
Don't repeat the lists in replies. Final reply: pieces written, any ids skipped. Under 50 words.
