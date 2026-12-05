import json,sys
g=sys.argv[1]; O=json.load(open(f'o_{g}.json')); idx=[int(x) for x in sys.argv[2].split(',')]
try: S=json.load(open('picks.json'))
except Exception: S=[]
for i in idx:
  if O[i] not in S: S.append(O[i])
json.dump(S,open('picks.json','w')); print(len(S))
