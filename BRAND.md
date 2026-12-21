# The Open Artchive brand book

The source for how The Open Artchive looks, sounds and travels. First written 9 Dec 2026 from what the site already used; rewritten 19 Dec 2026 after Paul's two rounds of picks (the brand book click-through and the design explore). Everything marked **Decided** is Paul's call and is live. A new icon, colour, button kind or export goes in this file.

## 1. What it is

**The Open Artchive** is iconic art and short, powerful writing for creative people. It is free, and every picture is free to use, client work included.

- **The one line** (bios, press, link previews): "Iconic art and short, powerful writing for creative people."
- **North star:** art belongs to the people. Take it and go make something.
- **Not a museum.** Museum rigour in the facts and the labels; an independent archive in the manner: casual, inviting, no institution-speak.
- **Restraint is the brand.** The work is the colour. The house is black, cream and grey with one oxblood. If a thing can be left off, it is.

**In one picture:** a museum wall label at night. Serif for the name and the words, small tracked capitals for the controls, hairlines, square corners, one oxblood accent, thin line icons.

## 2. The name

- **Renamed 19 Dec 2026 (Paul's pick), from The Artchive.** artchive.com (Mark Harden's art site, 1998) and its Wikipedia page, titled "The Artchive", own the old name in search and in what AI assistants know. The name reads as "The Open Art Archive" folded together; animation may show that long form pushing into the name, and nowhere else uses it. The arch favicon stays (the A of Artchive). Code names keep `artchive` (ids, storage keys, events, file names, the repo, GoatCounter and Buttondown usernames, the curator inbox address). **Decided.**
- Written **The Open Artchive**, capital T, always, mid-sentence too ("Welcome to The Open Artchive", "Not in The Open Artchive"). **Decided.**
- Never "the Open Artchive", "Open Artchive" or "Artchive" alone in a sentence, "Artchives", or the name in capitals outside the wordmark.
- The newsletter's issues are **Open Letters** (Paul, 19 Dec 2026, evening; it was "The Open Letter" that afternoon): Open Letter 1, Open Letter 2, one numbered run for every letter, Color of the Week included. The list itself is named The Open Artchive and is sent from The Open Artchive. Subject line in the inbox (Paul's pick, 19 Dec 2026): "Cats in The Open Artchive", "Green in The Open Artchive": the subject, then the name, no number (an "Open Letter: Cats" reads as a letter addressed to cats). The number lives on the masthead inside, "Open Letter 12". "The Artchivist" appears only as a small italic sign-off under the arch, never as a persona or an "I".

## 3. The marks

- **Wordmark:** THE OPEN ARTCHIVE, Cormorant Garamond 500, capitals, tracked wide at `0.3em`, everywhere, in plain text colour. **Decided.** No lockup, no tagline beside it. On a canvas it is always Cormorant, never Inter (fixed on the collage, poster and swatch card, 19 Dec 2026).
- **The arch:** an arch that is also an A, cream `#f1ece3` on oxblood `#7a2420`, stroke 5 on a 64 grid. Files: `favicon.svg`, `favicon-32.png`, `apple-touch-icon.png`, `icon-512.png`.
- **Where the arch works:** the browser tab, the profile picture, and as an **end mark**: the close of every letter and the last frame of every reel or slide set. **Decided.** It never sits in the site header beside the wordmark.
- **Profile picture:** cream arch on oxblood, `images/social/avatar-1024.png` (the arch is drawn smaller there so a circle crop never touches it). **Decided.**

## 4. Colour

Dark is the default. Light is the sun icon. Every colour is a variable in the first `<style>` block of index.html; use the variable, never the hex. (Code and variable names keep the spelling `colour`.)

| Role | Variable | Dark | Light |
|---|---|---|---|
| Page | `--bg` | #0b0b0c | #f6f4f0 |
| Raised (panels, cards) | `--bg-elevated` | #131316 | #ece9e2 |
| Behind a picture | `--bg-plate` | #151413 | #efeae0 |
| Text | `--text` | #eceae4 | #161514 |
| Quiet text, icons at rest | `--text-muted` | #9e9a92 | #5c5953 |
| Faintest text | `--text-faint` | #86827a | #6c6862 |
| Hairline | `--border` | white 9% | black 9% |
| Rule | `--border-rule` | white 17% | black 18% |
| Active line | `--border-active` | white 48% | black 52% |
| **Accent (oxblood)** | `--accent` | #b33a2c | #8c2419 |
| Text on accent | `--accent-ink` | #f3ece6 | #fff |

- **The accent rule.** Oxblood only means "on": a set filter, a saved work, a picked choice, a locked side, selected text, keyboard focus. It is a line or a fill, never oxblood words. Nothing that is always visible is oxblood. If it is oxblood and you didn't turn it on, it's a bug.
- **The mark's oxblood** is deeper, `#7a2420`, and is only used behind the arch. Two shades, one family; don't add a third.
- **Two papers only. Decided.** `#f6f4f0` is the light site. `#f1ece3` is Paper for everything that leaves: exports, the newsletter's paper look, the back office, the arch's cream. One ink with them: `#161514`.
- **Faintest text** passes 4.5:1 (`#86827a` dark, `#6c6862` light). **Decided.** Don't go fainter.
- **A colour as the subject:** only a Color of the Week letter and its series cover may wear a colour other than the house's, and only that week's colour.

## 5. Type

Paul, 21 Dec 2026, from Ricardo's design review: two new faces on the site and a short scale. **Decided.**

- **Instrument Serif:** titles, pull quotes, reading text, All / Art / Writing, panel titles. It has one weight: never ask it for bold. Asian and Arabic scripts fall back to Noto; Cyrillic falls back to Cormorant.
- **Instrument Sans:** everything else. Never lighter than 400.
- **Cormorant Garamond 500** is the wordmark, everywhere. Cormorant and Inter also stay on what leaves the site (Pair cards, posters, swatch cards, sheets, letters, social), as picked on 19 Dec 2026. Pair's line is shown in Cormorant because that is the file you get.

| Role | Variable | Size | Used for |
|---|---|---|---|
| Label | `--fs-label` | 11px, 500, capitals, tracked `--ui-track` (0.06em) | headings of folds, buttons in capitals, form and maker on a card |
| UI | `--fs-ui` | 13px | filters, counts, maker and date, controls |
| Body | `--fs-body` | 15px over 1.55 | notes |
| Reading | `--fs-read` | 19px serif | passages, long card quotes, the search field |
| Small serif | `--fs-serif` | 22px serif | card quotes, tabs, panel titles |
| Title | `--fs-title` | 34px serif | the open work's title, one-line cards |
| Quote | `--fs-quote` | 38px serif italic | a pull quote on its own |

- `--serif` and `--sans` name the faces. A new size needs a reason; use a role first.
- No bold for emphasis. No italics in the interface (pull quotes may be italic).
- Work pages (`w/`), the Questions page and the 404 page use the same faces and sizes.
- **Quotation marks:** a line that already carries its own marks keeps them and never gets a second pair (`window.pvQuote`).

## 6. Words

- **Who speaks:** "we", The Open Artchive. **Decided.** The newsletter is sent from The Open Artchive as Open Letters, and speaks as "we". The site itself has no voice beyond the notes; Paul's taste shows in the curation.
- **Spelling:** American, in every word a visitor reads: Color, gray, centered. **Decided.**
- **Circa** is "ca." (ca. 1818). **Decided.** `tools/design/holders.py` `circa()`.
- **Holders by short name:** The Met, The Getty, MoMA, Rijksmuseum, Louvre. **Decided.** `data/works.js` keeps the full name; `tools/design/holders.py` holds the list and `build_pages.py` applies it. The city stays where the name alone is ambiguous (National Gallery, London).
- **Crediting us:** we never ask. **Decided.** No line on the Questions page, and the ready-made Copy credit names the work, the maker, the date, the holder and the photographer, then the source record. Nothing of ours.
- **Notes** follow CLAUDE.md rule 1: a museum run by people who make things. Facts, plain sentences, what's in the picture first.
- **Translations (Paul, 21 Dec 2026).** On the site, in letters, captions and social posts: a published translation first, credited to its translator (one that is free to use, or a famous one quoted a line or two with its rights line, per CLAUDE.md rule 4). Only where no published translation exists, and only for well-known writing people would search for ("super popular, really necessary"), we translate it ourselves, credited plainly "Translated by The Open Artchive". A last resort, never a source of new material: don't go looking for untranslated writing to add. The first case, Bashō's pine line, turned out to have a published translation (Hiroaki Sato's). **Decided.**
- **Moods are not printed.** A writing card says what it is (Poem, Letter, Speech), never what to feel. **Decided.** Moods still work behind search.
- The site says *movements*, never *schools*.

## 7. The label

The label is the brand's most repeated sentence. One order, everywhere: **Title. Maker, date, medium. Holder. Rights.**

- **In the open work: two lines under the title. Decided.** Line one: maker · date · medium. Line two: holder · the short rights line (Free to use / Free to use with credit / Free to use in the US). Size, place, the movement (a button that searches it) and the full rights line are in the Credit fold. Works shown for study only keep their whole credit line in view.
- **On an export** (Pair card, slide, swatch card): title in Cormorant, then maker · date · holder small in Inter.
- **As a file name: Title, Maker, Date, then what it is in brackets. Decided.** `Isle of the Dead, Arnold Böcklin, 1880 (8x10 print).pdf`. A board is `Islands board (deck).zip`. No brand in a file name.

## 8. Lines, shapes and buttons

Square corners everywhere. Hairline borders, never shadows for structure. Panels ease in; the wall dips and fades rather than flashing.

**Motion (19 Dec 2026, Paul's picks).** Things travel from where they were: the tapped tile grows into the open work and returns to its place, a swipe carries the picture under the finger, and a pressed tile sinks to 97%. Nothing waits on an empty frame: the wall's copy of a picture stands in until the big file lands. One curve, `--ease` (`cubic-bezier(.22,1,.36,1)`), and three speeds (Paul, 21 Dec 2026): `--t-press` 140 ms for a press or a color, `--t-pop` 200 ms for a popover, `--t-panel` 320 ms for a panel or a card. A popover grows from the control that opened it. Arrow keys step at once. Under reduced motion short fades stay and nothing moves. Hover styles only apply where there is a mouse. One haptic only: an 8 ms tick on Save, Android only. The long name, THE OPEN ART ARCHIVE, appears once, folding into the wordmark on a first visit's loading screen.

**The header (21 Dec 2026, Ricardo's and Noora's reviews). Decided.** Two rows. The first says where you are: the name, All / Art / Writing in serif, search, Saved, and Studio as an outlined button at the end. The second narrows the wall: the filters in sentence case, what is set as chips beside the count, then shuffle and titles. On a phone the filters open from Refine. A filter panel has a serif title, rows with counts, and Done as a button.

**One button family, four kinds. Decided.**

| Kind | Means | Looks like | Example |
|---|---|---|---|
| Filled | the thing to do here; one per screen | cream fill, dark tracked caps | Download |
| Outlined | something else you can do | hairline box, tracked caps | Share, Spin, Copy image |
| Chip | a choice | hairline box, sentence case; **oxblood line when on** | Tone, 8 × 10, Paper |
| Text | leave, or a quiet extra | tracked caps, no box | Source record, Back to the pair |

A choice that is on gets the oxblood line and stays in the text colour. In the open work the tool row is four icons, each with its name under it (Pair, Studio, Details, Print), then Download (filled), Share (outlined), Source record (text). **Decided.** Changed 20 Dec 2026 when the Studio became its own room: art shows one Studio button (outlined, the A-frame icon) with the tool names under it as text shortcuts (Looks · Vector · Colors · Details · Pair · Collage), then Download (filled), Print and Share (outlined), Source record (text); writing keeps Pair and Print. In the room a tool that is on gets the oxblood line on the rail, as every other choice.

## 9. Icons

Every icon is a line drawing on the same grid so they read as one set:

- 24 × 24 viewBox, `fill="none"`, `stroke="currentColor"`, `stroke-width="1.6"`, round caps and joins.
- Colour `--text-muted` at rest, `--text` on hover, `--accent` only when on.
- Every icon has an `aria-label` and a tip (`data-tip`, `data-tip2`). The four tool icons also carry their name in view.
- Words where a word is clearer. Icons for things people use over and over in the same place.

| Icon | Where | Drawing |
|---|---|---|
| Search | search bar | a circle and a handle |
| Search with a picture | search bar | a frame with a mountain and a sun |
| Shuffle | the wall's row | two crossing arrows |
| Titles on/off | the wall's row | a frame with two lines of text |
| Saved | header | a bookmark (drawn in CSS, fills oxblood when anything is saved) |
| Light / dark | header | a sun |
| About | header | an i in a circle |
| Pair | open work (art and writing) | two frames side by side, a picture and lines of text |
| Studio | header, open work (art only) | an A-frame on a line |
| Refine | the wall's row, phone only | three lines, each shorter |
| Details | open work (art only) | a square inside four corner marks |
| Print | open work (art; on writing it sets the line as a poster) | a square inside a square |

Adding one: draw it on the same grid and stroke, give it a label and a tip, and add it to this table. If it needs a second colour or a fill to be understood, it's the wrong icon.

**Studio inks and papers** are tool colours for what people make, not UI colours. Riso drum swatches are close to common drums, not official values.

## 10. What leaves the site

The work isn't ours and what people make is theirs, so our name is a signature, never a stamp.

- **Prints carry nothing of ours. Decided.** The caption is the work's own label.
- **Pair cards, posters, swatch cards and collages carry the wordmark at the foot, on by default, with one quiet switch to remove it** ("Show 'The Open Artchive'", one setting for every room: `window.pvMark()`, `localStorage pvMark`). **Decided.**
- **No accent colour on exports.** Looks are Dark (the site's black), Paper (`#f1ece3` with `#161514`) and, for Pair, Full bleed and Line only.
- **Pair card:** picture, line in Cormorant italic, writer in tracked caps, one hairline, credits small, wordmark right. Sizes are the platforms' own: 1080 × 1920, 1080 × 1350, 1080 × 1080, 2400 × 1500.
- **Swatch card:** five colours as tall bands with hex and nearest pigment, the work's title in Cormorant, its label small.
- **Poster:** Flush (big upright Cormorant, ranged left) or Centered (italic on the middle), credits in tracked caps under a hairline.
- The picture-only Frame it crop in the open work is raw material and stays bare.

## 11. The newsletter

Open Letters, twice a week, sent from The Open Artchive through Buttondown (`classic` template). One numbered run; one template for every letter; built in the back office. Picks of 19 Dec 2026 (Paul):

- **Size:** about 8 to 12 works, more or fewer as the subject asks. **A note under every work.**
- **Writing:** every Theme, Nation and Year letter has at least one line. A color letter takes a line only when it names that color or a close one (`tools/desk/colour_words.json`).
- **Opening:** short, drafted by the Saturday desk from the works, edited by Paul.
- **The invitation** to send what you made goes out only beside a creation.
- **Signup line:** "Sign up for Open Letters and get inspiration in your inbox twice a week. Carefully chosen works curated by color, theme, or region." with a Past letters link to Buttondown's archive.
- **Welcome email:** wanted (a short welcome and the latest letter), but Buttondown's free plan doesn't allow a custom one.

- **Masthead: journal. Decided.** Wordmark left, "Open Letter 12" right (no date), one hairline under.
- **Layout: plate. Decided.** One lead picture full width with its label, the rest in pairs, lines of writing full width.
- **A Color of the Week letter** opens with a band of the colour under the masthead, then its name in Cormorant and its hex. **Decided.** The rest of the letter is the house look, dark or paper: the letter is never flooded in the colour (Paul, 20 Dec 2026: it distracts from the works, the same reason the wall is quiet). The old all-color look is gone from the builder. Under the color's name the letter says "Artworks in The Open Artchive featuring the color of the week: #HEX", and in a quoted passage a word that names the color is set in the color, that word only (Paul, 20 Dec 2026); a color too dark or light to read on the ground is eased toward the ink (`tintQ`, `readable` in office.html). The letter's opening is the one place it speaks, and it is written as sharing, a small step warmer than a note, because a letter reaches out where a note waits on a wall (Paul, 20 Dec 2026): "we", "this week", facts only, no greeting, about 40 words; wording and example in tools/desk/README.md. The notes under the works in a letter follow the same step (Paul, 20 Dec 2026: "I meant those too", "for the newsletter"): the desk writes a letter-only wording of each note with the same facts (`notes` in the month and week files), and the site's own notes do not change.
- **The close: Decided.** The invitation to send what you made, then the arch as an end mark, then three links: The wall · Questions · Unsubscribe.
- Dark or Paper. Labels follow section 7. No oxblood except the arch and a week's colour.

## 12. Social

Six series (Color, Look closer, Deep cut, Collage, Pair, Greatest hits) on Instagram, TikTok and Pinterest. They should look like one hand made them without looking like a template.

- **The picture is whole. Decided.** A picture post is matted on black: the work uncropped, its label under it at the left, the wordmark at the right. Never full bleed (the exception is a Look closer detail, which is a crop on purpose and carries a slim black band with its count, the title and the wordmark).
- **Credit and wordmark on every frame. Decided.**
- **Series cover: a field of the colour. Decided.** The name large in Cormorant, hex and series in tracked caps above it, wordmark at the foot.
- **Last frame: the arch, then the wordmark, on black. Decided.** Ready-made in `images/social/end-card-1080x1350.png`, `-1080x1920.png` and `-1080x1080.png`; the back office adds it to every slide set.
- **Look closer** only runs when the detail has a story: the whole work, two or three details, the note, the end card.
- The kits are in the back office Posts tab (`office-kit.js`).

## 13. Where things live

| Thing | Where |
|---|---|
| Colours, type, buttons | first `<style>` block and `toolsStyles` in index.html |
| Tool icons and the wordmark switch | `<script id="pvDoors">` in index.html |
| Export drawing | `js/diptych.js`, `js/studio.js`, `js/cut.js`, `js/details.js` |
| Short holder names, "ca." | `tools/design/holders.py` |
| Work and movement page type | `tools/build_pages.py`, `tools/design/movement_pages.py` |
| Letter template | `office.html` (`masthead`, `headBlock`, `stack`, `endMark`) |
| Social kits | `office-kit.js` |
| Arch files, profile picture, end cards | repo root, `images/social/` |

## 14. Still open

Closed on 19 Dec 2026, for the record:

- **The board's reference sheet** (Saved, Tear sheet, Reference; wrongly called the flash sheet here before). Each label is the number, the title in ink over up to two lines, then maker and date, quieter; no dashes, nothing clipped unless a title runs past two lines. The foot is a hairline, the board's name and count on the left, the wordmark in Cormorant at 0.3em on the right, behind the same "Show 'The Open Artchive'" switch. The cut sheet's wordmark is Cormorant too.
- **Light mode.** The choice is remembered (`localStorage pvLight`) and the opening screen follows it. On paper a card is held by a hairline and a faint shadow, never a dark one; the mood wash on writing cards is halved; Share's outline and Studio's divider use the border variables (they were white lines on paper); on a phone, Back to wall sits on a paper chip.
- **The open work on tall screens.** The tool row follows the folds, 30px under them, instead of sitting at the foot of an empty panel (desktop widths only).

Open:

- Buttondown's own subscribe and confirm pages keep their blue buttons. That is a free-plan limit (custom CSS is paid); a paid plan or our own signup page fixes it.
- The Saved bookmark is drawn with CSS borders, not an SVG; it matches well enough to leave alone.
