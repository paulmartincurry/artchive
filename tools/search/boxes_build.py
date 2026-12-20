"""Turn the raw object boxes (OWLv2 run over each work's seeObjs) into data/boxes.json for Collage search.

Input: jsonl files of {"id", "b": {name: [[score, x0, y0, x1, y1], ...]}} (boxes as fractions of the picture).
Keeps one box per thing, only where the check by eye said boxes are right often enough:
  score >= MIN, a box that is neither a speck nor most of the picture, and only things a box can show
  (a hat, a skull, a dog), not who someone is (saint, innkeeper) or the setting (sky, street).
Output: {"v": 1, "w": {id: {name: [x0, y0, x1, y1, score*100]}}}
usage: python3 tools/search/boxes_build.py raw1.jsonl [raw2.jsonl ...]
"""
import json, os, sys, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MIN = 0.30
SCENE = {'sky', 'sea', 'water', 'grass', 'ground', 'wall', 'floor', 'landscape', 'field', 'hill', 'mountain', 'cloud', 'river',
         'lake', 'ocean', 'forest', 'street', 'road', 'city', 'town', 'village', 'room', 'interior', 'snow', 'rain', 'fog', 'mist',
         'sunlight', 'sunset', 'night', 'darkness', 'paper', 'canvas', 'inscription', 'calligraphy', 'signature', 'seal', 'border',
         'text', 'pattern', 'background', 'smoke', 'shadow', 'light', 'crowd', 'battle', 'scene', 'garden', 'shore', 'beach', 'valley',
         'harbor', 'harbour', 'square', 'plaza', 'courtyard', 'landscape', 'horizon', 'dust', 'blood', 'fire', 'water', 'reflection',
         'drapery', 'wallpaper', 'arch', 'archway', 'vault', 'tag', 'label', 'cloth', 'fabric', 'frame', 'firing squad', 'procession', 'army', 'funeral', 'wedding', 'feast', 'market'}
# who someone is, or what they are doing: a box can't know it
ROLE = re.compile(r'\b(saint|st|christ|jesus|virgin|mary|madonna|apostle|disciple|prophet|god|goddess|deity|pope|cardinal|bishop|'
                  r'priest|innkeeper|king|queen|emperor|empress|prince|princess|nymph|muse|martyr|evangelist|magus|magi|donor|'
                  r'patron|maidservant|pilgrim|attendant|companion|lover|sitter|artist|painter|self|portrait|merchant|servant|maid|peasant|beggar|shepherd|hermit|judas|'
                  r'mourner|spectator|onlooker|figure|person|people|guest|crowd)\b')

BIG = re.compile(r'\b(man|woman|men|women|boy|girl|child|baby|infant|nude|body|corpse|soldier|warrior|dancer|rider|horseman|'
                 r'horse|cow|bull|ox|lion|tiger|elephant|dog|ship|boat|tree|building|church|house|tower|statue|sculpture|bed|table|'
                 r'dress|gown|robe|cloak|coat|skeleton)\b')


def main(files):
    out = {}
    for f in files:
        for l in open(f):
            r = json.loads(l); keep = {}
            for name, L in r['b'].items():
                if name in SCENE or ROLE.search(name): continue
                s, x0, y0, x1, y1 = L[0]
                a = (x1 - x0) * (y1 - y0)
                if s < MIN or a < 0.004 or a > 0.6: continue
                # a box over a third of the picture is right for a person, a horse or a ship, and mostly wrong for a chair
                if a > 0.3 and not BIG.search(name): continue
                keep[name] = [round(x0, 3), round(y0, 3), round(x1, 3), round(y1, 3), round(s * 100)]
            if keep: out[r['id']] = keep
    json.dump({'v': 1, 'w': out}, open(os.path.join(ROOT, 'data', 'boxes.json'), 'w'), separators=(',', ':'))
    print('works', len(out), 'boxes', sum(len(v) for v in out.values()))


if __name__ == '__main__':
    main(sys.argv[1:])
