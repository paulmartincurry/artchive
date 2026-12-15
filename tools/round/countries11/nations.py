"""The 195 nations (193 UN members, Vatican City, Palestine) against the site's country counts.
Run from the repo root: python3 tools/round/countries11/nations.py. The site files the four UK nations
separately and the two Koreas together as 'Korea'; MAP below says which site names count for a nation."""
import json, sys, collections
sys.path.insert(0, 'tools')
import countries as C
N = '''Afghanistan|Albania|Algeria|Andorra|Angola|Antigua and Barbuda|Argentina|Armenia|Australia|Austria|Azerbaijan|Bahamas|Bahrain|Bangladesh|Barbados|Belarus|Belgium|Belize|Benin|Bhutan|Bolivia|Bosnia and Herzegovina|Botswana|Brazil|Brunei|Bulgaria|Burkina Faso|Burundi|Cabo Verde|Cambodia|Cameroon|Canada|Central African Republic|Chad|Chile|China|Colombia|Comoros|Republic of the Congo|DR Congo|Costa Rica|Côte d'Ivoire|Croatia|Cuba|Cyprus|Czechia|Denmark|Djibouti|Dominica|Dominican Republic|Ecuador|Egypt|El Salvador|Equatorial Guinea|Eritrea|Estonia|Eswatini|Ethiopia|Fiji|Finland|France|Gabon|Gambia|Georgia|Germany|Ghana|Greece|Grenada|Guatemala|Guinea|Guinea-Bissau|Guyana|Haiti|Honduras|Hungary|Iceland|India|Indonesia|Iran|Iraq|Ireland|Israel|Italy|Jamaica|Japan|Jordan|Kazakhstan|Kenya|Kiribati|North Korea|South Korea|Kuwait|Kyrgyzstan|Laos|Latvia|Lebanon|Lesotho|Liberia|Libya|Liechtenstein|Lithuania|Luxembourg|Madagascar|Malawi|Malaysia|Maldives|Mali|Malta|Marshall Islands|Mauritania|Mauritius|Mexico|Micronesia|Moldova|Monaco|Mongolia|Montenegro|Morocco|Mozambique|Myanmar|Namibia|Nauru|Nepal|Netherlands|New Zealand|Nicaragua|Niger|Nigeria|North Macedonia|Norway|Oman|Pakistan|Palau|Panama|Papua New Guinea|Paraguay|Peru|Philippines|Poland|Portugal|Qatar|Romania|Russia|Rwanda|Saint Kitts and Nevis|Saint Lucia|Saint Vincent and the Grenadines|Samoa|San Marino|São Tomé and Príncipe|Saudi Arabia|Senegal|Serbia|Seychelles|Sierra Leone|Singapore|Slovakia|Slovenia|Solomon Islands|Somalia|South Africa|South Sudan|Spain|Sri Lanka|Sudan|Suriname|Sweden|Switzerland|Syria|Tajikistan|Tanzania|Thailand|Timor-Leste|Togo|Tonga|Trinidad and Tobago|Tunisia|Turkey|Turkmenistan|Tuvalu|Uganda|Ukraine|United Arab Emirates|United Kingdom|United States|Uruguay|Uzbekistan|Vanuatu|Venezuela|Vietnam|Yemen|Zambia|Zimbabwe|Vatican City|Palestine'''.split('|')
MAP = {'United Kingdom': ['England', 'Scotland', 'Wales', 'Northern Ireland', 'United Kingdom'], 'North Korea': ['Korea', 'North Korea'], 'South Korea': ['Korea', 'South Korea']}
assert len(N) == 195, len(N)
s = open('data/works.js', encoding='utf8').read(); d = json.loads(s[s.index('['):s.rindex(']') + 1])
cnt = collections.Counter(C.country(w) for w in d if w.get('itemType') == 'art' or '--all' in sys.argv)   # --all counts writing too
names = {n for n, _, _ in C.CR}
got = {n: sum(cnt[x] for x in MAP.get(n, [n])) for n in N}
zero = [n for n in N if not got[n]]
print(195 - len(zero), 'of 195 have a work;', len(zero), 'at zero:', ', '.join(zero))
print('one to three:', ', '.join('%s %d' % (n, got[n]) for n in N if 0 < got[n] <= 3))
print('no entry in countries.py:', [n for n in N if not any(x in names for x in MAP.get(n, [n]))])
