import re
"""Give every artwork a `medGroup`: the Medium filter's plain categories (22 Nov 2026), from medium text, title and the old macroMedium."""
import json, re, sys
P = 'data/works.js'
def has(t, rx): return re.search(rx, t, re.I)
FILM = r'\bfilm\b|film still|publicity still|frame at|motion picture'
PHOTO = r'telescope|spacecraft|photograph|albumen|gelatin|daguerreotype|ambrotype|tintype|photogravure|cyanotype|platinum print|salted paper|collodion|autochrome|carbon print|negative|transparency|calotype|woodburytype|stereo'
TEXT = r'camelid|\bsilk\b(?! paper)|wool|cotton|linen|embroider|tapestry|carpet|rug\b|kimono|robe|textile|velvet|brocade|damask|lace\b|sampler|quilt|ikat|batik|tunic|garment|skirt|dress\b|shawl|fukusa|weav|needlework|chintz|sidewall|wallpaper'
MS = r'manuscript|parchment|vellum|codex|illuminat|book of hours|psalter|qur.?an|gospel|folio|bound volume|binding|calligraph|incunab|printed book|book page'
POSTER = r'poster|placard|broadside|handbill|comic|newspaper|magazine (page|cover)|sheet music|letterform|type specimen|typeface|alphabet|label|trade card|ephemera'
MAP = r'\bmap\b|atlas|star chart|celestial|planisph|chart\b|diagram|globe\b|cosmograph|mappa'
DRAW = r'\bpen\b|chalk|graphite|pencil|charcoal|pastel|crayon|silverpoint|metalpoint|\bwash\b|drawing|sketch|study for|cartoon|\bink\b(?!.*(silk|hanging|handscroll|album))|watercolou?r(?!.*(opaque|gold))'
PRINT = r'woodcut|woodblock|wood engraving|etching|engraving|lithograph|aquatint|mezzotint|drypoint|silkscreen|screenprint|serigraph|linocut|linoleum|stencil|pochoir|chromolith|zincograph|collotype|photomechanical|line block|relief print|intaglio|print\b|surimono|plate \(|book plate|colour plate|color plate|ukiyo'
PAINTMS = r'opaque watercolou?r|gum tempera|tempera|gouache|hanging scroll|handscroll|album leaf|ink and colou?r|colou?rs? on (silk|paper)|fresco|oil\b|acrylic|distemper|encaustic|thangka|miniature'
BUILD = r'cathedral|church|chapel|basilica|mosque|temple|pagoda|stupa|palace|castle|tomb\b|mausoleum|cave|caves|shrine|monastery|abbey|tower|bridge|pyramid|ziggurat|great wall|wat\b|angkor|borobudur|alhambra|parthenon|colosseum|pantheon|sagrada|chartres|petra|stonehenge|lines\b|geoglyph|rock art|petroglyph|cave painting|mural, |dome|minaret|gate\b|citadel|fort\b|city of'
SCULP = r'marble|bronze|stone|limestone|sandstone|granite|basalt|alabaster|terracotta|plaster|statue|figure|bust\b|relief|head\b|sculpt|carved|carving|idol|stele|stela|mask|totem|effigy|wood\b|ivory|jade|steatite|tuff'
CRAFT = r'ceramic|porcelain|stoneware|earthenware|faience|fritware|glaze|pottery|vase|bowl|jar\b|dish|plate\b|cup\b|ewer|teapot|vessel|tile|glass|favrile|enamel|cloisonn|lacquer|gold\b|silver\b|gilt|jewel|necklace|pendant|brooch|earring|ring\b|bracelet|tiara|crown|fibula|coin|tetradrachm|stater|medal|seal\b|inro|netsuke|tsuba|sword|dagger|armou?r|helmet|shield|halberd|burgonet|furniture|chair|cabinet|table\b|piano|guitar|lute|instrument|pipa|yueqin|lamellophone|mirror|lamp|box\b|snuff|clock|fan\b|comb|spoon|candelabr|incense|censer|reliquary|chalice|mug|goblet|bottle|flask|pyx|casket|barge fixture|container|basket|beads?\b|hair-pipe|pin\b'
POSTERW = r'poster|placard|broadside|handbill|newspaper|magazine (page|cover)|periodical|sheet music|tarot|type specimen|manuale tipografico|majuscole|comic (page|strip)'
MAPW = r'\bmap\b|mappa|star chart|planisph|celestial|\bglobe\b|cosmograph|utriusque cosmi|harmonia macrocosmica|uranometria|atlas(?! moth)|tabula|constellation|de revolutionibus'
SCULPW = r'statue|figure|stele|stela|relief|head\b|bust|god\b|goddess|deity|buddha|bodhisattva|vishnu|shiva|krishna|ganesha|riding|mask|effigy|tomb|saint|virgin|christ|venus|apollo|dancer|warrior|guardian|lion|horse|bull'
R11 = dict([(i, 'Building & Site') for i in ('VAULT-22690','VAULT-22691','VAULT-22692','VAULT-22693','VAULT-22701','VAULT-22702')] + [(i, 'Craft & Object') for i in ('VAULT-22699','VAULT-22700','VAULT-22666','VAULT-22667')] + [('VAULT-22705', 'Sculpture')])
def group(w):
    mm = w.get('macroMedium') or ''; med = (w.get('medium') or '') + ' ' + (w.get('mediumUnchecked') or ''); t = w.get('title') or ''; both = med + ' ' + t
    pl = w.get('place') or ''
    if w.get('grow') in ('countries12','countries13','countries14','countries15','storybook1','shelf1','design4','design5', 'vienna1','pd2027','tepapa1') and w.get('mgHint'): return w['mgHint']   # every-nation rounds twelve and thirteen (15 Dec 2026): set in build
    if str(w.get('grow','')).startswith('kinds-'):   # new kinds of work (19 Dec 2026): data art and maps are charts; patents, imagined buildings, blots and cut paper are works on paper
        k = w['grow'][6:]
        if k in ('data1', 'map1'): return 'Map & Chart'
        if k in ('pat1', 'arch1', 'cut1') or (k in ('ink1', 'comic2') and not re.search(PRINT, med, re.I)): return 'Drawing & Watercolour'
    if w.get('id') in R11: return R11[w['id']]   # every-nation round eleven (15 Dec 2026): rock art, mosaics and three objects set by hand
    if re.search(r'^(oil )?pastel on (silk|parchment)', (w.get('medium') or '').lower()): return 'Drawing & Watercolour'   # translated German and Swedish medium lines (1 Dec 2026)
    if re.match(r'parchment on (lime|oak|wood)', (w.get('medium') or '').lower()): return 'Painting'   # a painting on parchment laid on a panel, not a manuscript
    if w.get('grow') in ('countries6', 'countries7', 'countries8', 'countries10', 'countries11') and mm in ('Diagram, Cyanotype & Textile', 'Photograph & Film', 'Print & Woodcut'):   # thin countries, round six (15 Dec 2026): set in build from the holder's classification
        return {'Diagram, Cyanotype & Textile': 'Textile', 'Photograph & Film': 'Photograph', 'Print & Woodcut': 'Print'}[mm]
    if w.get('grow') in ('countries8', 'countries9', 'countries10', 'countries11') and mm in ('Craft & Object', 'Drawing & Watercolour'):   # round eight (15 Dec 2026): fans, combs, buttons, cutlery and the watercolours and war sketches, set in build
        return mm
    if w.get('grow') in ('thin','wish1'):   # thin-labels round (7 Dec) and wishlist round (12 Dec 2026); thin-labels round (7 Dec 2026): set in build from the holder's type, kept in mgHint
        return w.get('mgHint') or 'Craft & Object'
    if w.get('grow') in ('staedel3','staedel4','staedel5','staedel6','staedel7','staedel8','staedel9','staedel10'):   # Städel round three (6 Dec 2026): prints and drawings
        if w.get('grow')=='staedel10' and med.startswith('Oil on canvas'): return 'Painting'
        if re.search(r'The Survivors|Vienna Is Dying|^Poster|Mutter Krausen|Mothers, Give|^L.Aube$', t): return 'Poster & Graphic'
        if re.search(r'^Initial|crowning with thorns|Entombment of Christ, c\. 1312|Bearing of the cross', t): return 'Book & Manuscript'
        if mm == 'Print' or re.search(r'woodcut|lithograph|etching|engraving|drypoint', med, re.I): return 'Print'
        return 'Drawing & Watercolour'
    if w.get('grow') == 'staedel2':   # Städel round two (5 Dec 2026): macroMedium set in build from the holder's object type
        return mm or 'Painting'
    if w.get('grow') in ('parismusees','parismusees2','parismusees3','parismusees4','parismusees5','parismusees6','parismusees7','parismusees8','parismusees9'):   # Paris Musées round (4 Dec 2026): the round set macroMedium from the holder's dénomination
        return {'Poster': 'Poster & Graphic', 'Drawing': 'Drawing & Watercolour', 'Craft': 'Craft & Object', 'Print': 'Print', 'Sculpture': 'Sculpture', 'Textile': 'Textile'}.get(mm, 'Painting')
    if w.get('grow') == 'frontpage':   # newspaper front pages (8 Dec 2026)
        return 'Poster & Graphic'
    if w.get('grow') in ('chicago5','chicago6','chicago7','chicago8','chicago9'):   # Chicago round five (6 Dec 2026): prints, photographs and paintings
        t = w.get('title', '')
        if mm == 'Print': return 'Poster & Graphic' if re.search(r'May Belfort|Second Volume|Estampe originale', t) else 'Print'
        if mm == 'Photograph & Film': return 'Photograph'
        if re.search(r'page from|Manuscript Covers|from the Khamsa', t): return 'Book & Manuscript'
        return 'Painting'
    if w.get('grow') == 'chicago4':   # Chicago round four (6 Dec 2026)
        t = w.get('title', '')
        if re.search(r'Necklace|Teapot|Weather Vane', t): return 'Craft & Object'
        if t.startswith('Crucifixion with the Virgin'): return 'Print'
        if mm == 'Drawing': return 'Drawing & Watercolour'
        if mm == 'Diagram, Cyanotype & Textile': return 'Textile'
        if mm == 'Sculpture & Metalwork': return 'Sculpture'
        return 'Craft & Object'
    if w.get('grow') == 'chicago3':   # Chicago round three (6 Dec 2026)
        t = w.get('title', '')
        if mm == 'Scroll & Paper': return 'Book & Manuscript'
        if mm == 'Drawing': return 'Drawing & Watercolour'
        if mm == 'Diagram, Cyanotype & Textile': return 'Textile'
        if mm == 'Sculpture & Metalwork' and not re.search(r'Ewer|Basin', t): return 'Sculpture'
        return 'Craft & Object'
    if w.get('grow') == 'chicago2':   # Chicago round two (4 Dec 2026): from the holder's type, kept in macroMedium and the title
        t = w.get('title', ''); md = w.get('medium', '')
        if t.startswith('Portrait of') and mm == 'Scroll & Paper': return 'Painting'
        if mm == 'Scroll & Paper': return 'Book & Manuscript'
        if mm == 'Drawing': return 'Book & Manuscript' if 'Manuscript cutting' in md or "Qur'an" in t or 'Garden Scene' in t else 'Drawing & Watercolour'
        if mm == 'Diagram, Cyanotype & Textile': return 'Textile'
        if mm == 'Sculpture & Metalwork' and not re.search(r'Container|Cauldron|Pendant|Coffer|Monstrance|Triptych|Plaque', t): return 'Sculpture'
        return 'Craft & Object'
    if w.get('grow') == 'nmah':   # NMAH round (5 Dec 2026): from the holder's object type, kept in macroMedium
        t=w.get('title','')
        if 'Poster' in t: return 'Poster & Graphic'
        if 'Cape' in t or 'Hat' in t or 'Badge' in t or 'Table' in t or 'Lamp' in t or 'Scrimshaw' in t or 'Retablo' in t: return 'Craft & Object'
        return {'Photograph & Film':'Photograph','Print & Woodcut':'Print','Drawing':'Drawing & Watercolour','Painting':'Painting','Cyanotype & Textile':'Textile','Craft & Object':'Textile' if 'Sheba' in t else 'Craft & Object'}.get(mm,'Craft & Object')
    if w.get('grow')=='rijks6' and w.get('macroMedium')=='Painting': return 'Painting'
    if w.get('grow') in ('rijks2','rijks3','rijks6'):   # Rijksmuseum objects rounds (5–6 Dec 2026): textiles, sculpture, the rest Craft & Object
        return {'Diagram, Cyanotype & Textile':'Textile','Sculpture & Metalwork':'Sculpture'}.get(mm,'Craft & Object')
    if w.get('grow') == 'nasm':   # NASM round (5 Dec 2026): aircraft, engines, models, a balloon basket and a bandbox
        return 'Craft & Object'
    if w.get('grow') == 'nmaahc':   # NMAAHC round (5 Dec 2026): set in build from the object, kept in macroMedium
        t=w.get('title','')
        if re.search(r'Broadside|No Slacker',t): return 'Poster & Graphic'
        if 'Harper' in t or 'Poems on Various' in t: return 'Book & Manuscript'
        return {'Photograph & Film':'Photograph','Print & Woodcut':'Print','Painting':'Painting','Sculpture':'Sculpture','Cyanotype & Textile':'Textile'}.get(mm,'Craft & Object')
    if w.get('grow') == 'npg':   # NPG round (5 Dec 2026): portraits; posters by title
        t=w.get('title','')
        if re.search(r'Roll Call|Isadora Duncan|Champion Match|I Am Coming|Penfield|Josephine Baker',t) and mm=='Print & Woodcut': return 'Poster & Graphic'
        return {'Photograph & Film':'Photograph','Print & Woodcut':'Print','Drawing':'Drawing & Watercolour','Painting':'Painting'}.get(mm,'Painting')
    if w.get('grow') == 'hmsg':   # HMSG round (6 Dec 2026): Hirshhorn, from the holder's object type in macroMedium
        md=(w.get('medium') or '').lower()
        if mm=='Sculpture': return 'Sculpture'
        if mm=='Photograph & Film': return 'Photograph'
        if mm=='Craft & Object': return 'Craft & Object'
        if mm=='Painting' and re.search(r'oil|tempera|panel|canvas',md): return 'Painting'
        return 'Drawing & Watercolour'
    if w.get('grow') in ('chndm','chndm2','chndm3','chndm4','chndm5'):   # CHNDM round (5 Dec 2026): Cooper Hewitt designs, wallpapers, textiles, glass, oil sketches
        t=w.get('title',''); md=(w.get('medium') or '').lower()
        if mm=='Poster & Graphic': return 'Poster & Graphic'
        if mm=='Print & Woodcut': return 'Print'
        if mm=='Diagram, Cyanotype & Textile': return 'Textile' if (re.search(r'Textile|Gloves|Sampler|sampler|Embroidered|Paul et Virginie',t) or re.search(r'silk|linen|wool|cotton',md)) else 'Print'
        if mm=='Painting' and 'oil' in md: return 'Painting'
        if mm in ('Painting','Drawing'): return 'Drawing & Watercolour'
        return 'Craft & Object'
    if w.get('grow') in ('nmaa','nmaa2','nmaa3','nmaa4'):   # NMAA round (5 Dec 2026): from the holder's object type, kept in macroMedium
        t=w.get('title',''); md=(w.get('medium') or '').lower()
        if t.startswith('Tapestry') or 'kesi' in md or 'velvet' in md or mm=='Diagram, Cyanotype & Textile': return 'Textile'
        if mm=='Print & Woodcut': return 'Print'
        if mm=='Sculpture & Metalwork': return 'Sculpture'
        if mm=='Craft & Object': return 'Craft & Object'
        return 'Book & Manuscript' if 'Vasanta Vilasa' in t else 'Painting'
    if w.get('grow') in ('saam2','saam3','saam4'):
        mm=w.get('macroMedium')
        if mm=='Sculpture':
            return 'Craft & Object' if re.search(r'maiolica|glass|stoneware|sand in|model|weathervane|sheet iron|etched wood',w.get('medium','')+w.get('title',''),re.I) else 'Sculpture'
        if mm=='Photograph & Film': return 'Photograph'
        return 'Painting'
    if w.get('grow') == 'saam':
        return 'Textile' if w.get('macroMedium')=='Diagram, Cyanotype & Textile' or 'Textile' in w.get('title','') else 'Painting'
    if w.get('grow') == 'cleveland14':
        if w.get('macroMedium')=='Print & Woodcut': return 'Print'
        return 'Painting'
    if w.get('grow') == 'cleveland13':
        if w.get('macroMedium')=='Print & Woodcut': return 'Print'
        return 'Painting'
    if w.get('grow') == 'cleveland12':
        if w.get('macroMedium')=='Print & Woodcut': return 'Print'
        return 'Painting'
    if w.get('grow') == 'cleveland11':
        if w.get('macroMedium')=='Print & Woodcut': return 'Print'
        return 'Painting'
    if w.get('grow') == 'cleveland10':
        if w.get('macroMedium')=='Print & Woodcut': return 'Print'
        return 'Painting'
    if w.get('grow') == 'cleveland9':
        if w.get('macroMedium')=='Print & Woodcut': return 'Print'
        return 'Painting'
    if w.get('grow') == 'cleveland8':   # Cleveland round eight (6 Dec 2026): paintings and prints
        if w.get('macroMedium')=='Print & Woodcut': return 'Print'
        return 'Painting'
    if w.get('grow') == 'cleveland7':   # Cleveland round seven (6 Dec 2026): sculpture, ceramics, metalwork
        t=w.get('title','')
        if re.search(r'Effigy|Figure|Guardian|Heqat|Artisans|Rhine Maidens|Pietà|Demosthenes|Guanyin|Tunjos|Head|Bust|Kannon|Dead Christ|Mask|Saint|Angels|Virgin|Capital|Canopy|Relief|Railing|Pillar|Daniel|David|Philoctetes|Mars, Minerva|Dancer|Lovers|Agni|Bodhisattva|Buddha|Lokeshvara|Gyōja|Young Woman|Overdoor|Bust of Christ|Incense-burner Cover|Georg Knauer|Manjuvara|Nome Gods', t): return 'Sculpture'
        return 'Craft & Object'
    if w.get('grow') == 'cleveland6':   # Cleveland round six (6 Dec 2026): objects and sculpture
        t=w.get('title','')
        if w.get('macroMedium')=='Diagram, Cyanotype & Textile': return 'Textile'
        if re.search(r'Head|Bust|Figure|Figurine|Statue|Buddha|Eros|Relief|Stele|Stela|Capital|Altar|Mentuemhat|Priests|Saint|Christ Carrying|Temptation|Silence|Lady Molyneux|Venus|Astart|Lohan|Han Xiangzi|Warrior|Male|Fragment|Creche|Crèche|Lady Holding|Set of figures', t): return 'Sculpture'
        return 'Craft & Object'
    if w.get('grow') == 'cleveland5':   # Cleveland round five (6 Dec 2026): objects, sculpture, textiles
        t=w.get('title','')
        if w.get('macroMedium')=='Diagram, Cyanotype & Textile': return 'Textile'
        if re.search(r'Thangka', t): return 'Painting'
        if re.search(r'Relief|Figure|Virgin|Saint Martin|Head|Capital|Crossbar|Haniwa|Faun|Adam and Eve|Mentuemhat|Woodpecker|Woman Taken|Adoration|Pax|Seated Figures', t): return 'Sculpture'
        return 'Craft & Object'
    if w.get('grow') == 'cleveland4':   # Cleveland round four (5 Dec 2026): objects, sculpture, textiles
        t=w.get('title','')
        if w.get('macroMedium')=='Diagram, Cyanotype & Textile': return 'Textile'
        if re.search(r'Relief|Figure|Madonna|Saint|Vishnu|^Bhu|Griffin|Capital|Stela|Head|Frieze|Diptych|Triptych|Crucifixion|Pyx|Venus|Ugolino|Allegory|Chronos|Pax|Plaque: |Plaque with|Plaque from|Ivory Plaque|Trussing|Seated Couple|Liu Haichan|Horse|Buffalo', t): return 'Sculpture'
        return 'Craft & Object'
    if w.get('grow') == 'mia2':   # Minneapolis round two (5 Dec 2026)
        t=w.get('title',''); md=(w.get('medium') or '').lower()
        if re.search(r'Garland Sutra|Brief Sketch of Artisans|Klinger, Beethoven|Book of Hours|Antiphonary|Ketubah|Family register', t): return 'Book & Manuscript'
        if re.search(r'Aristide Bruant|Ubu', t): return 'Poster & Graphic'
        if w.get('macroMedium')!='Diagram, Cyanotype & Textile' and re.search(r'woodblock|lithograph|monotype|etching', md): return 'Print'
        if w.get('macroMedium')=='Diagram, Cyanotype & Textile': return 'Textile'
    if w.get('grow') == 'cleveland3':   # Cleveland round three (5 Dec 2026): paintings and prints, by the holder's own type; posters by title
        if mm == 'Painting': return 'Painting'
        return 'Poster & Graphic' if re.search(r'Le Rêve|The Dream|Hellé|Bruant|Escarmouche|Passagère|Heure du silence|Exposition 1900|Sheet Music', w.get('title', '')) else 'Print'
    if w.get('grow') == 'cleveland2':   # Cleveland round two (4 Dec 2026): macroMedium set from the holder's own type
        return {'Scroll & Paper': 'Book & Manuscript', 'Drawing': 'Drawing & Watercolour', 'Diagram, Cyanotype & Textile': 'Textile', 'Photograph & Film': 'Photograph'}.get(mm, 'Craft & Object')
    if w.get('grow') == 'photochrom':   # LoC photochrom round (5 Dec 2026)
        return 'Photograph'
    if w.get('grow') == 'getty4':   # Getty drawings round (5 Dec 2026)
        return 'Drawing & Watercolour'
    if w.get('grow') in ('met_ep','met_aw'):   # Met European Paintings rounds (9 Dec 2026): paintings; pastels as drawings
        return 'Drawing & Watercolour' if w.get('macroMedium')=='Scroll & Paper' else 'Painting'
    if w.get('grow') == 'getty3':   # Getty paintings round (5 Dec 2026): all paintings
        return 'Painting'
    if w.get('grow') == 'mia7':   # Minneapolis round seven (6 Dec 2026): set from the holder's classification and medium
        t=w.get('title',''); md=(w.get('medium') or '').lower()
        if mm=='Diagram, Cyanotype & Textile': return 'Textile'
        if mm=='Sculpture & Metalwork': return 'Sculpture' if re.search(r'Lost Pleiad|Crucifix|Figure|Deity|Chen Wu|Leda|Shiva|Buddha|Jizō|Bodhidharma|Lohan|Panther|Beethoven|Horse, from|Pig, from|roof tiles|Mask', t) else 'Craft & Object'
        if re.search(r'Genesis|Lidantiu|Heroes|Chronicles|Qara Buraq|Antiphon', t): return 'Book & Manuscript'
        if 'Le Rire' in t: return 'Poster & Graphic'
        if 'gelatin silver' in md: return 'Photograph'
        if re.search(r'woodblock|woodcut|lithograph|etching|drypoint|engraving|aquatint|photolithograph|surimono|hanging scroll, ink with original', md): return 'Print'
        return 'Drawing & Watercolour'
    if w.get('grow') == 'mia6':   # Minneapolis round six (6 Dec 2026): set from the holder's classification and medium
        t=w.get('title',''); md=(w.get('medium') or '').lower()
        if mm=='Diagram, Cyanotype & Textile': return 'Textile'
        if mm=='Sculpture & Metalwork': return 'Sculpture' if re.search(r'Guanyin|Headrest|Head|Hand with Mirror', t) else 'Craft & Object'
        if re.search(r'Nuremberg Chronicle|Picture Book', t): return 'Book & Manuscript'
        if 'collage' in md: return 'Drawing & Watercolour'
        if re.search(r'woodblock|woodcut|lithograph|etching|drypoint|engraving|aquatint|metalcut|surimono', md): return 'Print'
        return 'Drawing & Watercolour'
    if w.get('grow') == 'mia5':   # Minneapolis round five (6 Dec 2026): set from the holder's classification and medium
        t=w.get('title',''); md=(w.get('medium') or '').lower()
        if mm=='Diagram, Cyanotype & Textile': return 'Textile'
        if mm=='Sculpture & Metalwork': return 'Sculpture' if re.search(r'Avalokitesvara|Amoghasiddhi|Our Lady|Mask|Weathervane|weathervane', t) else 'Craft & Object'
        if re.search(r'Exposition Universelle|Le Rire|L.Estampe', t): return 'Poster & Graphic'
        if re.search(r'Map', t): return 'Map & Chart'
        if re.search(r'Sparrow on a Wisteria|Title page|Koran|Flower Garland|Poem Dated|Zhuangzi|Peach Blossom', t): return 'Book & Manuscript'
        if 'albumen' in md or 'photograph' in md: return 'Photograph'
        if re.search(r'woodblock|woodcut|lithograph|etching|drypoint|engraving|aquatint|mezzotint', md): return 'Print'
        return 'Drawing & Watercolour'
    if w.get('grow') == 'mia4':   # Minneapolis round four (5-6 Dec 2026): set from the holder's classification and medium
        t=w.get('title',''); md=(w.get('medium') or '').lower()
        if mm=='Diagram, Cyanotype & Textile': return 'Textile'
        if mm=='Sculpture & Metalwork': return 'Sculpture' if re.search(r'Bust|St\. Francis|Madonna|Diptych', t) else 'Craft & Object'
        if re.search(r'Musée Grevin|Montagnes|^Job$|Le Rire', t): return 'Poster & Graphic'
        if re.search(r'Humorous Designs|Dreaming Youths|Tahmineh|Bahram Gur|poem|Poem|Dragons Growl', t): return 'Book & Manuscript'
        if 'photograph' in md or 'albumen' in md or 'salted' in md or 'calotype' in md: return 'Photograph'
        if re.search(r'woodblock|woodcut|lithograph|etching|drypoint|engraving|aquatint', md): return 'Print'
        return 'Drawing & Watercolour'
    if w.get('grow') == 'mia3':   # Minneapolis round three (5 Dec 2026): set from the holder's classification
        if 'Hachikazuki' in w.get('title',''): return 'Book & Manuscript'
        return {'Diagram, Cyanotype & Textile':'Textile','Sculpture & Metalwork':'Sculpture'}.get(mm,'Painting')
    if w.get('grow') == 'yuag2':   # Yale University Art Gallery round two (6 Dec 2026): paintings, manuscript pages, a scroll, a mosaic, a window
        mm=w.get('macroMedium'); t=w.get('title','')
        if has(t,r'Mosaic'): return 'Sculpture'
        if has(t,r'Good Knight'): return 'Craft & Object'
        if has(t,r'Processional Cross'): return 'Craft & Object'
        if mm=='Scroll & Paper': return 'Book & Manuscript' if has(t,r'Compendium|Dictionary|Ragamala') else 'Painting'
        return 'Painting'
    if w.get('grow') in ('rijks4','rijks5'): return 'Painting'   # Rijksmuseum paintings round two (5 Dec 2026)
    if w.get('grow') in ('colbase', 'colbase2'):   # holder records thin on medium: the round set macroMedium by ColBase's own type
        if 'Woodblock print' in (w.get('medium') or ''): return 'Print'
        return {'Painting': 'Painting', 'Diagram, Cyanotype & Textile': 'Textile', 'Sculpture & Metalwork': 'Craft & Object'}.get(mm, 'Painting')
    if w.get('grow') in ('mkg', 'mnar'):   # MKG and Romanian records are German only and the medium is blank: the round set the group from the holder's own object type
        return mm or 'Craft & Object'
    if w.get('grow') in ('ima', 'risd') and mm in ('Painting', 'Diagram, Cyanotype & Textile'):   # Newfields, RISD: the round set these from the museum's own type
        return 'Painting' if mm == 'Painting' else 'Textile'
    if w.get('grow') == 'provenance' and mm == 'Sculpture & Metalwork' and has(t, BUILD):   # Cleveland objects whose titles name a tomb or a tower (tomb guardians, a pottery watchtower)
        return 'Sculpture' if has(t, SCULPW) else 'Craft & Object'
    if w.get('grow') == 'provenance' and (w.get('museum') in ('Art Institute of Chicago','Minneapolis Institute of Art','J. Paul Getty Museum, Los Angeles','Indianapolis Museum of Art at Newfields','RISD Museum, Providence','The Metropolitan Museum of Art, New York') or 'Smithsonian' in (w.get('rights') or '')) and mm == 'Sculpture & Metalwork':   # Chicago re-pull: vessels, ornaments, mosaics, tiles and the like are objects; figures, heads and reliefs are sculpture
        if has(t, r'\b(dish|jar|bowl|vase|vessel|bottle|flask|cup|beaker|krater|amphora|pitcher|oinochoe|kantharos|rhyton|hydria|stamnos|pelike|loutrophoros|patera|kylix|aryballos|tile|mosaic|ewer|plate|box|basket|chest|doors|collar|ornament|pendant|bell|cauldron|tray|olla|shield|knife|cameo|amulet|inlays|stool|cross|pitcher|crown|basket|chair|drum|comb|flask|rhyton|aryballos|krater|pelike|skyphos|kalathos|cinerarium|urn|ring|necklace|earrings|gem|mirror|helmet|link|button|applique|appliqué|finial|mount|cabinet|shell|lamp|pillow|weight|dagger|hooks|frontal|kakebotoke|handle|support|prometopidion|jug|oinochoe|mosaic|fresco|fragment|panel|tile|urn|saucer|dish|rug|vessel|stand|fabric|tunic|axe|cross|mirror|censer|incense burner|brick|stamnos)s?\b') and not has(t, r'buddha|in the form of a (warrior|seated|royal)|statue'):
            return 'Craft & Object'
    if w.get('grow') == 'provenance' and w.get('museum') == 'The Metropolitan Museum of Art, New York' and has(t, r'\b(folio|page)\b'):   # Met re-pull: manuscript pages
        return 'Book & Manuscript'
    if w.get('grow') == 'provenance' and w.get('museum') == 'Walters Art Museum, Baltimore':   # Walters re-pull: Tibetan and Nepalese paintings on cloth (some with gold), manuscript leaves, crosses as objects
        if mm == 'Painting': return 'Painting'
        if mm == 'Scroll & Paper': return 'Book & Manuscript'
        if has(t, r'\bcross\b'): return 'Craft & Object'
        return 'Sculpture'
    if w.get('grow') == 'nms' and mm == 'Painting':   # an oil on vellum (the Bat Painting) is a painting, not a manuscript
        return 'Painting'
    if mm == 'Photograph & Film':
        return 'Film still' if (has(med, r'frame|still|silent film|recorded score|trailer|^\s*film,') or w.get('grow') == 'film') else 'Photograph'
    if has(med, PHOTO) and not has(med, PRINT + '|' + PAINTMS + '|from an original drawing'): return 'Photograph'
    if has(both, POSTERW) and mm in ('Print & Woodcut', 'Letterform, Score & Ephemera', 'Diagram, Cyanotype & Textile', 'Scroll & Paper'): return 'Poster & Graphic'
    if has(t, MAPW) and not has(med, r'tapestry|embroider') and mm in ('Diagram, Cyanotype & Textile', 'Print & Woodcut', 'Scroll & Paper', 'Letterform, Score & Ephemera'): return 'Map & Chart'
    if mm not in ('Painting', 'Sculpture & Metalwork') and has(med, TEXT) and not has(med, PAINTMS + r'|on silk|on cotton|ink and colou?r'): return 'Textile'
    if mm == 'Sculpture & Metalwork':
        if has(t, BUILD) and not has(t, r'lamp|effigy|bust|head of|figure|statue|model|vessel|box|tile|panel|plaque|fragment|relief from|cadaver|mourner|buddha|from the tomb'): return 'Building & Site'
        if has(t, SCULPW): return 'Sculpture'
        if has(both, CRAFT): return 'Craft & Object'
        return 'Sculpture'
    if (has(med, MS + '|papyrus') and (not has(med, PRINT) or has(med, 'printed book'))) or (not has(med, PRINT) or has(med, 'printed book')) and has(t, r'manuscript|book of hours|psalter|qur.?an|codex(?! arundel)|folio \d|\bfol\.|leaf from a(?!.*lithograph)|book of the dead'):
        return 'Book & Manuscript'
    if mm == 'Painting': return 'Painting'
    paintish = has(med, PAINTMS) and (pl in ('South Asia', 'Middle East & North Africa', 'Central Asia', 'East Asia', 'Southeast Asia') or has(med, r'oil|fresco|tempera|acrylic|scroll|album leaf'))
    if mm == 'Print & Woodcut':
        return 'Drawing & Watercolour' if has(med, DRAW) and not has(med, PRINT) else 'Print'
    if mm == 'Scroll & Paper':
        if has(med, PRINT) and not has(med, PAINTMS): return 'Print'
        if paintish: return 'Painting'
        if has(med, r'\bink\b|colou?r on') and pl == 'East Asia': return 'Painting'
        return 'Drawing & Watercolour'
    if mm == 'Diagram, Cyanotype & Textile':
        if has(med, PRINT): return 'Print'
        if has(med, DRAW): return 'Drawing & Watercolour'
        return 'Print'
    if mm == 'Letterform, Score & Ephemera':
        if paintish or has(med, r'\bink\b|hanging scroll|handscroll|calligraph'): return 'Book & Manuscript'
        return 'Poster & Graphic'
    return 'Painting'
if __name__ == '__main__':
    s = open(P, encoding='utf8').read(); a, b = s.index('['), s.rindex(']') + 1; d = json.loads(s[a:b])
    from collections import Counter, defaultdict
    c = Counter(); ex = defaultdict(list)
    for w in d:
        if w['itemType'] == 'literature' or w.get('macroMedium') == 'Literature & Verse': continue
        g = group(w); w['medGroup'] = g; c[g] += 1; ex[g].append(f"{w['id']}|{w['title'][:40]}|{(w.get('medium') or '')[:35]}|{w.get('macroMedium','')[:10]}")
    print(c)
    if '--show' in sys.argv:
        import random; random.seed(1)
        for g in ex: print('\n==', g); [print('  ', x) for x in random.sample(ex[g], min(18, len(ex[g])))]
    if '--apply' in sys.argv:
        open(P, 'w', encoding='utf8').write(s[:a] + json.dumps(d, ensure_ascii=False, separators=(',', ':')) + s[b:]); print('applied')
