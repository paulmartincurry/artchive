# The design collection, round four: Cooper Hewitt (19 Dec 2026)

139 works from Cooper Hewitt, Smithsonian Design Museum, through the Smithsonian Open Access API
(`unit_code:CHNDM`, `media_usage:CC0`), chosen by eye from contact sheets of 980 candidates that were not yet on the site
and at least 1,200 px on the short side. `grow: 'design4'`, VAULT-23568 to 23706.

- 51 katagami, Japanese paper stencils for dyeing cloth
- 20 textile designs by Louis-Albert DuBois of Geneva (about 1801 to 1818)
- 13 French 19th-century gouache designs for wallpaper and textiles (birds, insects, butterflies)
- 16 Austrian wallpaper and painted-wall designs (1820 to 1860)
- 39 single pieces: American and French wallpapers, a Dutch stamped-leather hanging, Kashmir designs, paisley shawl
  designs, Berlin wool work charts, two Frederick Crace designs for the Royal Pavilion at Brighton, a Lyon point paper,
  Desrais's boar-hunt cartoon for printed cotton

## How it is built

`picks.json` maps a pick number to its Smithsonian record; `raw/<n>.txt` is the record's text as the API returned it;
entries are in `I/*.py`; `build.py [--apply]` checks evidence, sentence length, house spelling and title clashes.
The first sentence of a note follows the record's description and the picture. Other facts are exact strings from the
record, or from the Wikipedia articles Ise katagami, Berlin wool work and Frederick Crace (in `wk/`).
The API key is Paul's (`~/.config/artchive/si_key`); it is never in the repo.

Many of the museum's titles are generic (Sidewall, Drawing, Floral design for printed textile), so most titles here are
descriptive; the museum's title is kept in `titleOriginal` and the auditNote says so. Every work carries `designShelf`
(Pattern, Wallpaper or Ornament) and its medium group is set in the build (`mgHint`, read by `tools/medgroup.py`).

## Left out or held

- Held for a rights doubt: Anna M. de Pool's 1894 wallpaper design (Cooper Union student; the museum marks it CC0, but no
  death date was found for her).
- Left out: a katagami titled "Abstract Japanese Naval Flag Motif" (the record's reading and date do not fit each other);
  a "Bamboo" stencil whose record does not describe it; three Elsberg florals and a sidewall with no description;
  shawl and wool-work designs whose record gives two countries; fragments and sheets under the bar.
- The katagami record for the Matoi stencil has a slip in its dates of Edo fires; that sentence was not used.

## Checks

Repeat check by CLIP against the whole site at 0.88: none (nearest 0.904, different works). Browser test at 1,400 and
390 px: wall, six searches, the open work with its note, three rooms, a movement page, a work page, no script errors.
