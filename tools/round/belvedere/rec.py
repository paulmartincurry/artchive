import json,urllib.request,os,concurrent.futures as cf
P={p['id']:p for p in json.load(open('pool.json'))};o=json.load(open('order.json'))
S="""1 3 4 7 8 10 11 12 13 14 15 16 17 19 22 23 24 27 28 29 30 31 33 34 35 36 37 39 42 45 46 47 49 51 52 53 54 55 57 58 61 62 63 65 66 67 71 73 74 75 76 78 79
80 82 86 87 88 90 91 93 95 96 97 98 99 100 105 107 110 113 114 115 116 117 118 119 120 123 124 128 133 134 137 138 139 141 143 147 151 152 154 155 156 157 158
160 161 163 165 167 168 171 172 175 176 180 181 186 188 189 190 191 192 194 195 196 197 199 204 206 207 208 209 210 214 215 217 218 220 221 222 223 224 226 227 228 231 233 236 238 239
240 244 245 246 248 250 252 254 256 257 258 260 261 262 263 264 265 266 267 268 269 271 272 274 276 277 278 283 285 287 289 290 292 294 295 298 300 301 302 303 305 307 308 309 310 311 312 313 315 317 318 319
2000 1204 1458 2180 1245 1432 2704 591 696 907 1996 2666 2640 1930 2627 2573 2396 2271 683 723 1415 1477 580 1418 161 2406 1960 2644"""
picks=list(dict.fromkeys(o[int(x)] for x in S.split()))
json.dump(picks,open('picks0.json','w')); os.makedirs('rec',exist_ok=True)
def g(i):
    f=f'rec/{i}.json'
    if os.path.exists(f): return 1
    eid=P[i]['eid']; open(f,'w').write(urllib.request.urlopen(f'https://api.europeana.eu/record/v2{eid}.json?wskey=api2demo',timeout=60).read().decode()); return 1
with cf.ThreadPoolExecutor(4) as ex: print(len(picks),sum(ex.map(g,picks)))
