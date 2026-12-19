# The Artchive, house style

Written 9 Dec 2026 from what the site already uses. The point is to keep it, not to add to it. The work is the colour; the house is black, white and grey, with one oxblood for "this is on".

## In one line

A museum wall label at night. Serif for the name and the words, small tracked capitals for the controls, hairlines, square corners, one oxblood accent, thin line icons.

## Colour

Dark is the default. Light is the sun icon. Every colour is a variable in the first `<style>` block of index.html; use the variable, never the hex.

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

**The accent rule.** Oxblood only means "on": a set filter, a saved work, a picked shade, a locked side, selected text, keyboard focus. Nothing that is always visible is oxblood. If it is oxblood and you didn't turn it on, it's a bug.

**The mark's oxblood** is deeper, #7a2420, and is only used behind the favicon arch. The UI accent is brighter so it reads on black. Two shades, one family; don't add a third.

## Type

- **Cormorant Garamond** (serif): the wordmark, titles, pull quotes, the search field. It is the "museum" voice. Asian and Arabic scripts fall back to Noto Serif KR, JP, SC and Noto Naskh Arabic.
- **Inter** (sans): everything else, labels, notes, controls.
- **Controls** are small tracked capitals: about 0.68 to 0.72rem, `letter-spacing: var(--ui-track)` (0.16em), uppercase, `--text-muted`, `--text` on hover.
- No bold for emphasis. No italics in the interface (pull quotes may be italic, as in Quote as image).

## The mark

- **Wordmark:** THE ARTCHIVE, Cormorant Garamond 500, capitals tracked wide (`letter-spacing: 0.3em`) everywhere, the site header included, plain `--text`. No lockup, no tagline beside it.
- **Favicon:** an arch that is also an A, cream (#f1ece3) on oxblood (#7a2420), stroke 5 on a 64 grid. Files: `favicon.svg`, `favicon-32.png`, `apple-touch-icon.png`, `icon-512.png`.
- The arch is the only symbol. Don't put it in the header next to the wordmark; the wordmark is enough.

## Lines and shapes

Square corners everywhere (captions icon allows a 1px radius). Hairline borders, never shadows for structure. Panels ease in; the wall dips and fades rather than flashing.

## Icons: yes, one small family

Every icon is a line drawing on the same grid so they read as one set:

- 24 × 24 viewBox, `fill="none"`, `stroke="currentColor"`, `stroke-width="1.6"`, round caps and joins.
- Shown at 16 to 19 px. Colour `--text-muted` at rest, `--text` on hover, `--accent` only when on.
- Every icon has an `aria-label` and a slow tip (`data-tip`, plus `data-tip2` for a second line). No icon without a label behind it.
- Words where a word is clearer (Download, Share, Source record, Details). Icons for things people use over and over in the same place.

**The set (updated 19 Dec 2026):**

| Icon | Where | Drawing |
|---|---|---|
| Search | search bar | a circle and a handle |
| Search with a picture | search bar | a frame with a mountain and a sun |
| Shuffle | header | two crossing arrows |
| Titles on/off | header | a frame with two lines of text |
| Saved | header | a bookmark (drawn in CSS, fills oxblood when anything is saved) |
| Light / dark | header | a sun |
| About | header | an i in a circle |
| Pair | open work, footer (art and writing) | two frames side by side, a picture and lines of text |
| Studio | open work, footer, after Pair (art only) | three slider lines with knobs |
| Details | open work, footer, after Studio (art only) | a square inside four corner marks |
| Print | open work, footer, last (art; on writing it sets the line as a poster) | a square inside a square, a mat around a picture |

Colours left the icon row on 12 Dec 2026: the Colours fold in the open work and the Download card open it now (see docs/FEATURES.md).

**Studio inks and papers.** Riso drum swatches in the Studio are close to common risograph drums, not official values: the panel tells people to check their printer's swatches. Papers: Cream, White, Newsprint, Kraft. These are tool colours for what people make, not UI colours; the UI accent rule is unchanged.

Adding one: draw it on the same grid and stroke, give it a label and a tip, and add it to this table. If it needs a second colour or a fill to be understood, it's the wrong icon.

## Shared exports (10 Dec 2026)

The diptych's Save & share card is the brand leaving the site, so it carries it quietly: picture, quote in Cormorant italic, writer in Inter tracked caps, one hairline, credits small, THE ARTCHIVE wordmark at the foot. Three looks only: Dark (the site's black), Paper (#f1ece3, warm off-white with ink text) and Full bleed (picture fills the card, a dark fade under the words). No accent colour on exports; oxblood stays an on-state on the site. Sizes are the platforms' own: 1080 × 1920, 1080 × 1350, 1080 × 1080, 2400 × 1500.

## Decisions, 19 Dec 2026 (Paul's picks from the brand book click-through)

These settle the places where the site disagreed with itself. All are live.

1. **The name in a sentence:** The Artchive, capital T, always ("Welcome to The Artchive", "Not in The Artchive").
2. **The one line** for bios, press and link previews: "Iconic art and short, powerful writing for creative people." The welcome card keeps its own longer copy.
3. **Wordmark:** wide, 0.3em, everywhere.
4. **Papers:** two only. `#f6f4f0` is the light site. `#f1ece3` is Paper for everything that leaves (exports, the newsletter, the back office, the arch's cream). One ink with them: `#161514`.
5. **Circa** is written "ca." (`tools/design/holders.py` `circa()`; 6,645 date labels were changed). A round writes "ca." from now on.
6. **Holders by short name:** The Met, The Getty, MoMA, Rijksmuseum, Louvre. `data/works.js` keeps the holder's full name and city; `tools/design/holders.py` holds the list and `build_pages.py` applies it to everything a visitor sees. Add a new holder's short form there. The city stays where the name alone is ambiguous (National Gallery, London).
7. **Crediting us:** the site says nothing about crediting The Artchive. No ask, no line on the Questions page.
8. **Who speaks:** "we", The Artchive. The newsletter is sent as The Artchive (was The Curator). The site itself still has no voice beyond the notes.
9. **Spelling:** American. Color, Colors, gray, centered, in every word a visitor reads. Code names keep their old spelling (`colourStrength`, `data/colour.json`, `data-fold="colours"`, the `colour` arrange key): don't rename them.
10. **Work pages and movement pages** are set in Cormorant and Inter, loaded with `display=swap`.
11. **Social frames** carry a credit line and the wordmark, like the Pair cards. (The picture-only Frame it download in the open work is a raw crop for creators and stays bare.)
12. **Faintest text** was lifted to pass 4.5:1: `#86827a` dark, `#6c6862` light.

## What's left to tidy (small)

- The Saved bookmark is drawn with CSS borders, not an SVG; it matches well enough to leave alone.

The design tools' exports follow the same rule (10 Dec 2026). The swatch card is the five colours as tall bands with hex and nearest pigment in Inter, the work's title in Cormorant, THE ARTCHIVE at the foot, Paper or Dark. The type poster has two layouts only: Flush (big upright Cormorant, ranged left) and Centred (Cormorant italic on the middle), Paper or Dark, credits in tracked caps under a hairline, the wordmark at the foot, no accent.
