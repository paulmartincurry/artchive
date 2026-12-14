"""Country shapes for the Region map (14 Dec 2026). Step 1 of 2: gather Natural Earth shapes for every country in tools/countries.py.

Inputs (download into this folder, not committed; Natural Earth is public domain):
  adm0.geojson      ne_50m_admin_0_countries.geojson
  subunits.geojson  ne_50m_admin_0_map_subunits.geojson   (England, Scotland, Wales, Northern Ireland, Martinique, Guadeloupe, French Guiana)
  adm1.geojson      ne_10m_admin_1_states_provinces.geojson (Xizang, for Tibet)
from https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/
Writes ours.geojson. Step 2: `npm i d3-geo` and `node make.mjs`, which projects them in the same Equal Earth fit as data/regions.json
(proj.json: scale 134.012, translate [360, 198.642]), thins each outline to its own size, and writes countries.json -> data/countries-map.json."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import countries as K
A = json.load(open('adm0.geojson'))['features']; S = json.load(open('subunits.geojson'))['features']
ALIAS = {'Bahamas': ['The Bahamas'], "Côte d'Ivoire": ['Ivory Coast'], 'DR Congo': ['Democratic Republic of the Congo'], 'Eswatini': ['eSwatini'],
         'Hong Kong': ['Hong Kong S.A.R.'], 'Macau': ['Macao S.A.R'], 'Korea': ['South Korea', 'North Korea'], 'Micronesia': ['Federated States of Micronesia'],
         'Timor-Leste': ['East Timor'], 'U.S. Virgin Islands': ['United States Virgin Islands'], 'Vatican City': ['Vatican'], 'Somalia': ['Somalia', 'Somaliland'],
         'Cyprus': ['Cyprus', 'Northern Cyprus'], 'United States': ['United States of America'], 'Tanzania': ['United Republic of Tanzania'], 'Serbia': ['Republic of Serbia']}
SUB = {'England', 'Scotland', 'Wales', 'Northern Ireland', 'Martinique', 'Guadeloupe', 'French Guiana'}
out = []
for o in sorted(set(n for n, _, _ in K.C)):
    if o == 'Tibet': continue
    fs = [f for f in S if f['properties']['SUBUNIT'] == o] if o in SUB else [f for f in A if f['properties']['ADMIN'] in ALIAS.get(o, [o])]
    if not fs: print('no shape for', o); continue
    out += [{'type': 'Feature', 'properties': {'c': o}, 'geometry': f['geometry']} for f in fs]
# every other land shape too, so a zoomed map is all crisp outlines (Antarctica left off, as on the region map)
used = {f['properties']['ADMIN'] for o in ALIAS.values() for f in A if f['properties']['ADMIN'] in o} | {o for o, _, _ in K.C}
out += [{'type': 'Feature', 'properties': {'c': f['properties']['ADMIN']}, 'geometry': f['geometry']} for f in A
        if f['properties']['ADMIN'] not in used and f['properties']['ADMIN'] != 'Antarctica' and f['properties']['ADMIN'] != 'United Kingdom']
out += [{'type': 'Feature', 'properties': {'c': 'Tibet'}, 'geometry': f['geometry']} for f in json.load(open('adm1.geojson'))['features'] if f['properties'].get('name') == 'Xizang']
json.dump({'type': 'FeatureCollection', 'features': out}, open('ours.geojson', 'w')); print(len(out), 'shapes')
