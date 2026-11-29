#!/bin/sh
# plain curl, default user agent, two at a time
python3 -c "import json;print('\n'.join(json.load(open('ids.json'))))" | while read i; do [ -s rec/$i.json ] || echo $i; done | xargs -P 2 -I{} sh -c 'curl -s -m 40 -o rec/{}.json "https://collections.britishart.yale.edu/catalog/tms:{}.json"; sleep 0.2'
