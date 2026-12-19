#!/usr/bin/env python3
"""The back office calendar's special dates (Paul, 19 Dec 2026: a calendar he can see while he loads up a month).

  python3 tools/desk/dates.py 2027 [--no-check]     writes desk/dates-2027.json (about three minutes)

Every day worth riding, worldwide, each with the letter it suggests (kind + subject) and how many works we hold for it,
so nothing is offered that we can't fill:
  holiday  moving feasts are fetched (date.nager.at, hebcal.com, api.aladhan.com, Wikipedia's dateYYYY infobox lines),
           fixed ones are in FIXED below
  nation   national days, as a hook for a Nation letter (only countries with 12+ works)
  fun      the made-up days (International Cat Day): fine by Paul, because we have themes. Each fixed one is checked
           against its Wikipedia article for the date; one that fails the check is left out and printed.
  month    month-long observances, on the 1st
  maker    birth and death days of makers on the site, from tools/desk/makers-dates.json (Wikidata by name;
           makers_dates.py): round anniversaries for anyone with 6+ works, plain birthdays for the 160 best known.
           Old dates can be baptisms or guesses: check one before a letter leans on it.
  pd       Public Domain Day
A hook is a reason, never an order: the letter still has to be good (BRAND.md). Run once a year, in December, and
again when FIXED or FUN changes. The office reads the file at desk/dates-<year>.json.
"""
import json, re, sys, time, datetime as dt, urllib.request, urllib.parse, os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
Y = int(next((a for a in sys.argv[1:] if a.isdigit()), dt.date.today().year + 1))
CHECK = '--no-check' not in sys.argv
MAKERS = os.path.join(ROOT, 'tools/desk/makers-dates.json')
UA = {'User-Agent': 'ArtchiveDesk/1.0 (calendar; github.com/paulmartincurry/artchive)'}

def get(url, js=True, tries=3):
    for t in range(tries):
        try:
            b = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read().decode('utf-8', 'replace')
            return json.loads(b) if js else b
        except Exception as e:
            print('  retry', url[:70], e, file=sys.stderr); time.sleep(4 * (t + 1))
    return None

# ---- the library, to count what we could fill a letter with ----
t = open(os.path.join(ROOT, 'data/works.js'), encoding='utf-8').read()
W = json.loads(t[t.index('['):t.rindex(']') + 1])
def hay(w): return ' '.join(str(w.get(k) or '') for k in ('title', 'searchTags', 'seeText', 'subjectShort', 'hook')).lower()
HAY = [hay(w) for w in W]
def count(words):
    rx = re.compile(r'\b(' + '|'.join(re.escape(x) for x in words) + r')\b')
    return sum(1 for h in HAY if rx.search(h))
NATION = {}
for w in W:
    if w.get('country'): NATION[w['country']] = NATION.get(w['country'], 0) + 1
BYMAKER = {}
for w in W:
    BYMAKER[w.get('artist') or ''] = BYMAKER.get(w.get('artist') or '', 0) + 1

days = {}
def put(date, title, cat, why='', kind=None, q=None, n=None, words=None, floor=12):
    if isinstance(date, dt.date): date = date.isoformat()
    if not date.startswith(str(Y)): return
    if words is not None:
        n = count(words)
        if n < floor: print(f'  thin, left out: {title} ({n} works for {words})', file=sys.stderr); return
    e = {'t': title, 'c': cat}
    if why: e['why'] = why
    if kind: e['kind'] = kind; e['q'] = q
    if n is not None: e['n'] = n
    if any(x['t'] == title for x in days.get(date, [])): return
    days.setdefault(date, []).append(e)

def nth(month, weekday, n):          # nth weekday (Mon=0) of a month; n=-1 is the last
    if n > 0:
        d = dt.date(Y, month, 1); d += dt.timedelta((weekday - d.weekday()) % 7 + 7 * (n - 1)); return d
    d = dt.date(Y + (month == 12), month % 12 + 1, 1) - dt.timedelta(1)
    return d - dt.timedelta((d.weekday() - weekday) % 7)
def easter(y, orthodox=False):
    if orthodox:
        a, b, c = y % 4, y % 7, y % 19; d = (19 * c + 15) % 30; e = (2 * a + 4 * b - d + 34) % 7
        m, dd = divmod(d + e + 114, 31); return dt.date(y, m, dd + 1) + dt.timedelta(13)
    a = y % 19; b, c = divmod(y, 100); d, e = divmod(b, 4); f = (b + 8) // 25; g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30; i, k = divmod(c, 4); l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451; mo, da = divmod(h + l - 7 * m + 114, 31); return dt.date(y, mo, da + 1)

# ---- holidays with a fixed date: (month, day, title, why, theme subject, words to count) ----
FIXED = [
 (1, 1, "New Year's Day", 'Beginnings.', 'beginnings', ['dawn', 'sunrise', 'morning', 'spring']),
 (1, 6, 'Epiphany', 'The Magi; Twelfth Night.', 'the Magi', ['magi', 'adoration', 'three kings', 'epiphany']),
 (1, 25, 'Burns Night', "Robert Burns's birthday.", 'Robert Burns', None),
 (2, 2, 'Candlemas / Groundhog Day', 'Midwinter light.', 'candlelight', ['candle', 'candlelight', 'lamp', 'lantern']),
 (2, 14, "Valentine's Day", 'Love, the obvious one. Lovers, kisses, love letters.', 'love', ['love', 'lovers', 'kiss', 'cupid', 'embrace']),
 (3, 17, "St Patrick's Day", 'Ireland.', None, None),
 (3, 20, 'Nowruz / first day of spring', 'Persian New Year and the spring equinox.', 'spring', ['spring', 'blossom', 'blossoms']),
 (4, 1, "April Fools' Day", 'Jesters, tricks, caricature.', 'fools', ['fool', 'fools', 'jester', 'clown', 'caricature', 'trick']),
 (4, 30, 'Walpurgis Night', 'Witches, bonfires.', 'witches', ['witch', 'witches', 'sabbath', 'sorceress']),
 (5, 1, 'May Day', 'Workers, and the first of May.', 'work', ['workers', 'labor', 'labour', 'harvest', 'factory']),
 (6, 21, 'Summer solstice', 'The longest day in the north.', 'the sun', ['sun', 'sunlight', 'summer', 'noon']),
 (7, 7, 'Tanabata', "Japan's star festival.", 'stars', ['star', 'stars', 'starry', 'constellation', 'milky way']),
 (9, 23, 'First day of autumn', 'The autumn equinox, give or take a day.', 'autumn', ['autumn', 'fall', 'harvest']),
 (10, 31, 'Halloween', 'Ghosts, skeletons, witches, monsters. Our kind of night.', 'ghosts', ['ghost', 'ghosts', 'skeleton', 'witch', 'demon', 'monster', 'specter', 'spectre']),
 (11, 1, 'Day of the Dead (Nov 1 and 2)', 'Mexico: calaveras, Posada.', 'skeletons', ['skeleton', 'skeletons', 'skull', 'calavera', 'calaveras']),
 (12, 5, 'Krampusnacht', 'Devils on the eve of St Nicholas.', 'devils', ['devil', 'devils', 'demon', 'demons', 'krampus']),
 (12, 13, "St Lucia's Day", 'Light in the dark.', 'candlelight', ['candle', 'candlelight', 'lamp', 'lantern']),
 (12, 21, 'Winter solstice', 'The longest night in the north.', 'night', ['night', 'moonlight', 'nocturne', 'midnight']),
 (12, 24, 'Christmas Eve', '', 'snow', ['snow', 'winter', 'frost']),
 (12, 25, 'Christmas Day', 'Nativities, winter scenes.', 'nativity', ['nativity', 'adoration', 'madonna', 'christmas']),
 (12, 31, "New Year's Eve", '', 'fireworks', ['fireworks', 'firework', 'celebration', 'dance', 'ball']),
]
for m, d, title, why, q, words in FIXED:
    if q and words: put(dt.date(Y, m, d), title, 'holiday', why, 'theme', q, words=words, floor=0)
    elif q: put(dt.date(Y, m, d), title, 'holiday', why, 'theme', q, n=BYMAKER.get(q, 0))
    else: put(dt.date(Y, m, d), title, 'holiday', why)
put(dt.date(Y, 1, 1), 'Public Domain Day', 'pd', f'A new class of work becomes free. tools/desk/pd/{Y}.json has the makers.', 'theme', f'Class of {Y}')
E = easter(Y)
put(E, 'Easter', 'holiday', 'Resurrection, spring.', 'resurrection', words=['resurrection', 'easter', 'risen', 'lamb'], floor=0)
put(E - dt.timedelta(2), 'Good Friday', 'holiday', 'Crucifixions, lamentations.', 'the Passion', words=['crucifixion', 'lamentation', 'pietà', 'pieta', 'passion', 'deposition'], floor=0)
put(E - dt.timedelta(47), 'Mardi Gras / Carnival', 'holiday', 'Masks, costume, carnival.', 'masks', words=['mask', 'masks', 'carnival', 'masquerade', 'harlequin', 'pierrot'], floor=0)
put(easter(Y, True), 'Orthodox Easter', 'holiday', 'Icons.', 'icons', words=['icon', 'icons'], floor=0)
put(nth(5, 6, 2), "Mother's Day (US)", 'holiday', 'Mothers and children.', 'mothers', words=['mother', 'mothers', 'maternal', 'madonna'], floor=0)
put(nth(6, 6, 3), "Father's Day (US)", 'holiday', '', 'fathers', words=['father', 'fathers'], floor=0)
for mo in range(1, 13):
    if dt.date(Y, mo, 13).weekday() == 4:
        put(dt.date(Y, mo, 13), 'Friday the 13th', 'fun', 'Bad luck, omens, the uncanny.', 'theme', 'omens', words=['omen', 'omens', 'nightmare', 'death', 'raven', 'superstition'], floor=0)

# ---- fetched: the moving feasts ----
def nager(cc, want):
    for h in get(f'https://date.nager.at/api/v3/PublicHolidays/{Y}/{cc}') or []:
        for key, (title, why, kind, q, words) in want.items():
            if key.lower() in h['name'].lower():
                if words: put(h['date'], title, 'holiday', why, kind, q, words=words, floor=0)
                elif kind == 'nation': put(h['date'], title, 'holiday', why, kind, q, n=NATION.get(q, 0))
                elif kind: put(h['date'], title, 'holiday', why, kind, q)
                else: put(h['date'], title, 'holiday', why)
nager('US', {'Martin Luther King': ('Martin Luther King Jr. Day (US)', 'Freedom, justice, the speeches.', 'theme', 'freedom', ['freedom', 'liberty', 'justice', 'slavery', 'emancipation']),
             'Juneteenth': ('Juneteenth (US)', 'Emancipation; Black American makers and voices.', 'theme', 'freedom', ['freedom', 'liberty', 'emancipation', 'slavery']),
             'Thanksgiving': ('Thanksgiving (US)', 'Feasts, harvest, still lifes.', 'theme', 'feasts', ['feast', 'banquet', 'harvest', 'still life', 'table']),
             'Indigenous': ("Indigenous Peoples' Day (US)", 'Indigenous makers.', 'theme', 'indigenous art', None),
             'Columbus': ("Indigenous Peoples' Day (US)", 'Indigenous makers.', 'theme', 'indigenous art', None)})
nager('CN', {'Chinese New Year (Spring Festival)': ('Lunar New Year', 'China, Korea, Vietnam and more. The zodiac animal changes.', 'nation', 'China', None),
             'Spring Festival': ('Lunar New Year', 'China, Korea, Vietnam and more. The zodiac animal changes.', 'nation', 'China', None),
             'Dragon Boat': ('Dragon Boat Festival', 'China: dragons, boats, rivers.', 'theme', 'dragons', ['dragon', 'dragons']),
             'Mid-Autumn': ('Mid-Autumn Festival', 'The moon festival.', 'theme', 'the moon', ['moon', 'moonlight', 'moonlit'])})
nager('KR', {'Chuseok': ('Chuseok', "Korea's harvest festival.", 'nation', 'Korea', None)})
nager('JP', {"Children's Day": ("Children's Day (Japan)", 'Carp streamers, children.', 'nation', 'Japan', None),
             'Culture Day': ('Culture Day (Japan)', 'Japan honors the arts.', 'nation', 'Japan', None)})
j = get(f'https://www.hebcal.com/hebcal?v=1&cfg=json&maj=on&year={Y}') or {}
HEB = {'Pesach I': ('Passover begins', 'Exodus.', 'Exodus', ['exodus', 'moses', 'passover', 'red sea']), 'Rosh Hashana ': ('Rosh Hashanah', 'The Jewish new year.', None, None),
       'Yom Kippur': ('Yom Kippur', '', None, None), 'Chanukah: 1 Candle': ('Hanukkah begins', 'Light.', 'candlelight', ['candle', 'candlelight', 'lamp', 'lantern']),
       'Purim': ('Purim', 'Esther.', 'Esther', ['esther'])}
for it in j.get('items', []):
    for key, (title, why, q, words) in HEB.items():
        if it['title'].startswith(key) and 'Erev' not in it['title']:
            if words: put(it['date'][:10], title, 'holiday', why, 'theme', q, words=words, floor=0)
            else: put(it['date'][:10], title, 'holiday', why)
ISL = [(9, 1, 'Ramadan begins', 'Islamic art, calligraphy, Rumi and Hafiz.'), (10, 1, 'Eid al-Fitr', 'The end of Ramadan.'),
       (12, 10, 'Eid al-Adha', ''), (1, 1, 'Islamic New Year', '')]
for ah in (Y - 580, Y - 579, Y - 578):
    for hm, hd, title, why in ISL:
        r = get(f'https://api.aladhan.com/v1/hToGCalendar/{hm}/{ah}') or {}
        for x in r.get('data', []):
            if int(x['hijri']['day']) == hd:
                d, m, y = x['gregorian']['date'].split('-')
                put(f'{y}-{m}-{d}', title, 'holiday', (why + ' By calculation: the day can move by one with the moon.').strip(), 'theme', 'Islamic art', words=['islamic', 'quran', "qur'an", 'calligraphy', 'persian', 'mosque'], floor=0)
        time.sleep(.5)
MON = 'January February March April May June July August September October November December'.split()
def wpdate(title):                   # Wikipedia's infobox line "date2027 = 29 October 2027"
    raw = get('https://en.wikipedia.org/w/index.php?' + urllib.parse.urlencode({'title': title, 'action': 'raw'}), js=False) or ''
    m = re.search(r'\|\s*date%d\s*=\s*([^\n|]+)' % Y, raw)
    if not m: return None, raw
    s = re.sub(r'\[\[|\]\]|<[^>]+>|\{\{[^}]*\}\}', ' ', m.group(1))
    m2 = re.search(r'(\d{1,2})\s+(%s)|(%s)\s+(\d{1,2})' % ('|'.join(MON), '|'.join(MON)), s)
    if not m2: return None, raw
    day = int(m2.group(1) or m2.group(4)); mon = MON.index(m2.group(2) or m2.group(3)) + 1
    return dt.date(Y, mon, day), raw
# a moving feast whose article has no dateYYYY line: the day, checked by hand (Holi 2027: 22 March on most Indian
# calendars, the color play running into the 23rd; Vesak 2027: 20 May, Wikipedia's Vesak table and Singapore's holiday)
HANDDATE = {('Holi', 2027): (3, 22), ('Vesak', 2027): (5, 20)}
for wp, title, why, kind, q, words in [
    ('Diwali', 'Diwali', 'The festival of lights. India.', 'nation', 'India', None),
    ('Holi', 'Holi', 'The festival of colors: a gift for a color letter.', 'nation', 'India', None),
    ('Vesak', 'Vesak', "The Buddha's birthday.", 'theme', 'Buddha', ['buddha', 'buddhist', 'bodhisattva'])]:
    d, _ = wpdate(wp); time.sleep(1.5)
    if not d and (wp, Y) in HANDDATE: d = dt.date(Y, *HANDDATE[(wp, Y)])
    if not d: print('  no date found on Wikipedia for', wp, Y, '(add it to HANDDATE after checking)', file=sys.stderr); continue
    if words: put(d, title, 'holiday', why, kind, q, words=words, floor=0)
    else: put(d, title, 'holiday', why, kind, q, n=NATION.get(q, 0))

# ---- national days: a hook for a Nation letter (country as the site spells it) ----
NATIONAL = [(1, 26, 'Australia'), (2, 6, 'New Zealand'), (2, 11, 'Japan'), (3, 6, 'Ghana'), (3, 17, 'Ireland'), (3, 25, 'Greece'),
 (4, 27, 'Netherlands'), (4, 27, 'South Africa'), (5, 17, 'Norway'), (6, 2, 'Italy'), (6, 5, 'Denmark'), (6, 6, 'Sweden'),
 (6, 10, 'Portugal'), (6, 12, 'Philippines'), (6, 17, 'Iceland'), (7, 1, 'Canada'), (7, 4, 'United States'), (7, 9, 'Argentina'),
 (7, 14, 'France'), (7, 20, 'Colombia'), (7, 21, 'Belgium'), (7, 28, 'Peru'), (8, 1, 'Switzerland'), (8, 6, 'Jamaica'),
 (8, 15, 'India'), (8, 15, 'Korea'), (8, 17, 'Indonesia'), (8, 20, 'Hungary'), (8, 24, 'Ukraine'), (9, 7, 'Brazil'),
 (9, 16, 'Mexico'), (9, 18, 'Chile'), (10, 1, 'China'), (10, 1, 'Nigeria'), (10, 3, 'Germany'), (10, 12, 'Spain'),
 (10, 26, 'Austria'), (10, 28, 'Czechia'), (10, 29, 'Turkey'), (11, 11, 'Poland'), (12, 6, 'Finland'), (12, 12, 'Kenya')]
for m, d, c in NATIONAL:
    n = NATION.get(c, 0)
    if n >= 12: put(dt.date(Y, m, d), f"{c}'s national day", 'nation', '', 'nation', c, n=n)
    else: print(f'  nation left out: {c} ({n} works; is it spelled as the site spells it?)', file=sys.stderr)

# ---- the fun ones (Paul: "international cat day or whatever the real one is could work"). Wikipedia article, month,
#      day, title, theme, words. Checked against the article unless --no-check. ----
FUN = [
 ('International Polar Bear Day', 2, 27, 'International Polar Bear Day', 'bears', ['bear', 'bears']),
 ('World Wildlife Day', 3, 3, 'World Wildlife Day', 'animals', ['animal', 'animals', 'beast', 'beasts', 'wildlife']),
 ("International Women's Day", 3, 8, "International Women's Day", 'women artists', None),
 ('World Poetry Day', 3, 21, 'World Poetry Day', 'poems', None),
 ('International Day of Forests', 3, 21, 'International Day of Forests', 'forests', ['forest', 'forests', 'woods', 'woodland']),
 ('World Water Day', 3, 22, 'World Water Day', 'water', ['water', 'river', 'waterfall', 'rain']),
 ('World Theatre Day', 3, 27, 'World Theatre Day', 'the stage', ['theatre', 'theater', 'stage', 'actor', 'actress', 'opera']),
 ('World Art Day', 4, 15, "World Art Day (Leonardo's birthday)", 'Leonardo da Vinci', None),
 ('Earth Day', 4, 22, 'Earth Day', 'the earth', ['landscape', 'mountain', 'forest', 'earth']),
 ('World Book Day', 4, 23, "World Book Day (Shakespeare's and Cervantes's day)", 'books', ['book', 'books', 'reading', 'reader', 'library']),
 ('International Dance Day', 4, 29, 'International Dance Day', 'dance', ['dance', 'dancer', 'dancers', 'dancing', 'ballet']),
 ('International Jazz Day', 4, 30, 'International Jazz Day', 'jazz', ['jazz', 'music', 'musician', 'musicians']),
 ('International Museum Day', 5, 18, 'International Museum Day', 'museums', ['museum', 'gallery', 'salon', 'collector']),
 ('World Bee Day', 5, 20, 'World Bee Day', 'bees', ['bee', 'bees', 'beehive', 'insects', 'insect']),
 ('International Tea Day', 5, 21, 'International Tea Day', 'tea', ['tea', 'teapot', 'teahouse']),
 ('World Turtle Day', 5, 23, 'World Turtle Day', 'turtles', ['turtle', 'turtles', 'tortoise']),
 ('Dracula', 5, 26, 'Dracula published, 1897 (World Dracula Day)', 'vampires', ['vampire', 'dracula', 'nosferatu']),
 ('World Bicycle Day', 6, 3, 'World Bicycle Day', 'bicycles', ['bicycle', 'bicycles', 'cycling', 'cycles']),
 ('World Oceans Day', 6, 8, 'World Oceans Day', 'the sea', ['sea', 'ocean', 'wave', 'waves', 'seascape']),
 ('Bloomsday', 6, 16, 'Bloomsday', 'James Joyce', None),
 ('Fête de la Musique', 6, 21, 'World Music Day', 'music', ['music', 'musician', 'musicians', 'violin', 'guitar', 'lute']),
 ('World Giraffe Day', 6, 21, 'World Giraffe Day', 'giraffes', ['giraffe', 'giraffes']),
 ('Asteroid Day', 6, 30, 'Asteroid Day', 'comets', ['comet', 'comets', 'meteor', 'asteroid']),
 ('World UFO Day', 7, 2, 'World UFO Day', 'the sky', ['ufo', 'flying machine', 'airship', 'balloon']),
 ('International Kissing Day', 7, 6, 'International Kissing Day', 'kisses', ['kiss', 'kisses', 'kissing']),
 ('World Chocolate Day', 7, 7, 'World Chocolate Day', 'chocolate', ['chocolate', 'cocoa', 'cacao']),
 ('World Snake Day', 7, 16, 'World Snake Day', 'snakes', ['snake', 'snakes', 'serpent', 'serpents']),
 ('Apollo 11', 7, 20, 'Apollo 11 landed on the Moon, 1969', 'the moon', ['moon', 'moonlight', 'lunar', 'apollo']),
 ('International Chess Day', 7, 20, 'World Chess Day', 'chess', ['chess', 'chessboard']),
 ('International Tiger Day', 7, 29, 'International Tiger Day', 'tigers', ['tiger', 'tigers']),
 ('International Cat Day', 8, 8, 'International Cat Day', 'cats', ['cat', 'cats', 'kitten', 'kittens']),
 ('World Lion Day', 8, 10, 'World Lion Day', 'lions', ['lion', 'lions', 'lioness']),
 ('World Elephant Day', 8, 12, 'World Elephant Day', 'elephants', ['elephant', 'elephants']),
 ('Daguerreotype', 8, 19, 'World Photography Day (the daguerreotype made public, 1839)', 'photographs', None),
 ('International Dog Day', 8, 26, 'International Dog Day', 'dogs', ['dog', 'dogs', 'hound', 'hounds', 'puppy']),
 ('Frankenstein', 8, 30, "Mary Shelley's birthday (Frankenstein Day)", 'monsters', ['monster', 'monsters', 'frankenstein']),
 ('International Day of Peace', 9, 21, 'International Day of Peace', 'peace', ['peace', 'dove', 'doves']),
 ('World Rhino Day', 9, 22, 'World Rhino Day', 'rhinoceros', ['rhinoceros', 'rhino']),
 ('International Coffee Day', 10, 1, 'International Coffee Day', 'cafés', ['coffee', 'café', 'cafe']),
 ('World Space Week', 10, 4, 'World Space Week begins', 'space', ['space', 'planet', 'nebula', 'galaxy', 'saturn', 'astronaut']),
 ('World Octopus Day', 10, 8, 'World Octopus Day', 'octopus', ['octopus', 'squid', 'kraken']),
 ('World Post Day', 10, 9, 'World Post Day', 'letters', ['letter', 'letters', 'postcard']),
 ('World Kindness Day', 11, 13, 'World Kindness Day', 'kindness', ['kindness', 'mercy', 'charity', 'samaritan']),
 ('Human Rights Day', 12, 10, 'Human Rights Day', 'freedom', ['freedom', 'liberty', 'justice', 'rights']),
 ('International Mountain Day', 12, 11, 'International Mountain Day', 'mountains', ['mountain', 'mountains', 'alps', 'peak']),
]
# No Wikipedia article of their own, or the article writes the date another way: checked by hand against two or more
# awareness calendars or the UN's page (19 Dec 2026). Add a title here only after checking it.
HAND = {'World Giraffe Day', 'World Snake Day', "Mary Shelley's birthday (Frankenstein Day)", 'World Rhino Day', 'World Octopus Day', 'International Mountain Day'}
unchecked = []
for wp, m, d, title, q, words in FUN:
    ok = None
    if CHECK and title not in HAND:
        raw = get('https://en.wikipedia.org/w/index.php?' + urllib.parse.urlencode({'title': wp, 'action': 'raw', 'redirect': 'yes'}), js=False, tries=2) or ''
        ok = bool(re.search(r'\b(%s\s+%d|%d\s+%s)\b' % (MON[m - 1], d, d, MON[m - 1]), raw)); time.sleep(1.2)
        if not ok: unchecked.append(f'{title} ({MON[m - 1]} {d}; article "{wp}")'); continue
    if words: put(dt.date(Y, m, d), title, 'fun', '', 'theme', q, words=words)
    else: put(dt.date(Y, m, d), title, 'fun', '', 'theme', q)
# the ones set by a rule, not a date
put(nth(2, 6, 3), 'World Whale Day', 'fun', '', 'theme', 'whales', words=['whale', 'whales', 'leviathan'])
put(nth(5, 5, 2), 'World Migratory Bird Day', 'fun', '', 'theme', 'birds', words=['bird', 'birds', 'heron', 'crane', 'swallow', 'sparrow'])
put(nth(9, 5, 4), 'International Rabbit Day', 'fun', '', 'theme', 'rabbits', words=['rabbit', 'rabbits', 'hare', 'hares'])

# ---- months ----
for m, title, why, q in [(2, 'Black History Month (US)', 'Black makers and voices, all month.', 'black artists'), (3, "Women's History Month", 'Women makers, all month.', 'women artists'),
    (4, 'National Poetry Month (US)', 'Lines can lead, all month.', 'poems'), (5, 'Asian American and Pacific Islander Heritage Month (US)', '', 'asian art'),
    (6, 'Pride Month', '', 'queer artists'), (10, 'Inktober', 'Ink drawings, all month. The drawing crowd is looking.', 'ink drawings'),
    (11, 'Native American Heritage Month (US)', '', 'indigenous art')]:
    put(dt.date(Y, m, 1), title, 'month', why, 'theme', q)
put(dt.date(Y, 9, 15), 'Hispanic Heritage Month begins (US)', 'month', 'To 15 October.', 'theme', 'latin american art')

# ---- makers ----
if os.path.exists(MAKERS):
    md = json.load(open(MAKERS, encoding='utf-8')); top = set(md['order'][:160])
    for name, v in md['people'].items():
        n = BYMAKER.get(name, 0)
        if n < 6 or v.get('sl', 0) < 15: continue
        for key, word in (('b', 'born'), ('d', 'died')):
            s = v.get(key)
            if not s or s.startswith('-'): continue
            y0, mo, da = int(s[:4]), int(s[5:7]), int(s[8:10]); yrs = Y - y0
            if (mo, da) == (1, 1) or yrs <= 0: continue          # 1 January is Wikidata's stand-in for "year only"
            try: date = dt.date(Y, mo, da)
            except ValueError: continue
            by = f'{word.capitalize()} {da} {MON[mo - 1]} {y0}, by Wikidata.'
            if yrs % 50 == 0 or (yrs % 25 == 0 and yrs <= 200 and name in top):
                put(date, f'{name} {word} {yrs} years ago', 'maker', by + ' A round one.', 'theme', name, n=n)
            elif key == 'b' and name in top:
                put(date, f"{name}'s birthday", 'maker', by, 'theme', name, n=n)

out = {'year': Y, 'made': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), 'days': dict(sorted(days.items()))}
os.makedirs(os.path.join(ROOT, 'desk'), exist_ok=True)
json.dump(out, open(os.path.join(ROOT, f'desk/dates-{Y}.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
by = {}
for v in days.values():
    for e in v: by[e['c']] = by.get(e['c'], 0) + 1
print(Y, sum(by.values()), 'dates on', len(days), 'days', by)
if unchecked: print('Left out, date not found in the article (fix FUN or the title):', *unchecked, sep='\n  ')
