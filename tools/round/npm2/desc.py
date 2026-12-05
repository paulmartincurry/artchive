import json,re,html,os
import sys
p=[f[:-5] for f in os.listdir('det')]; out={}
def flat(k):
    h=open(f'det/{k}.html').read()
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',h,flags=re.S);t=html.unescape(re.sub(r'<[^>]+>','\n',t));return re.sub(r'\n\s*\n+','\n',t)
for k in p:
    if not os.path.exists(f'det/{k}.html'): continue
    t=flat(k)
    zh=re.findall(r'\n內容簡介\n(.+?)(?=\nDescription\n|\n參考書目\n|\n收藏著錄\n|\nConservation\n)',t,re.S)
    en=re.findall(r'\n內容簡介\n.+?\nDescription\n(.+?)(?=\n參考書目\n|\n收藏著錄\n|\nConservation\n|\n內容簡介\n)',t,re.S)
    refs=re.findall(r'\n參考書目\n(.+?)\n',t)
    ins=re.findall(r'\n(?:本幅|對幅|隔水|引首|拖尾)\n(?:[^\n]*\n)?([^\n]{20,})',t)
    out[k]={'zh':[x.strip() for x in zh],'en':[x.strip() for x in en],'refs':[x.strip() for x in refs],'ins':[x.strip() for x in ins][:6]}
json.dump(out,open('desc.json','w'),ensure_ascii=False)
print(sum(1 for v in out.values() if v['en']),sum(1 for v in out.values() if v['zh']),sum(1 for v in out.values() if v['en'] or v['zh'] or v['refs']),len(out))
