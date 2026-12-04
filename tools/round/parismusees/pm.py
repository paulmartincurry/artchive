import re,html,sys,json
def txt(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s))).strip()
def field(t,name):
    m=re.search(r'field-name-'+name+r'[^>]*>(.*?)(?=<div class="field field-name-|<footer|$)',t,re.S)
    if not m: return ''
    s=re.sub(r'<div class="field-label">.*?</div>','',m.group(1),flags=re.S)
    return txt(s)
def parse(t):
    r={k:field(t,k) for k in ['field-oeuvre-auteurs','field-date-production','field-materiaux-technique','field-oeuvre-dimensions','field-oeuvre-num-inventaire','field-musee','field-commentaire-historique','field-description','field-oeuvre-description-icono','field-oeuvre-inscriptions','field-oeuvre-types-objet','field-denominations','field-oeuvre-siecle']}
    m=re.search(r'<title>([^<|]*)',t); r['title']=html.unescape(m.group(1)).strip() if m else ''
    r['cc0']='CC0' in t
    m=re.search(r'href="(/fr/zip/oeuvre/\d+)"',t); r['zip']=m.group(1) if m else ''
    imgs=re.findall(r'styles/pm_diaporama_zoom/public/(atoms/images/[^"?]+)',t); r['imgs']=list(dict.fromkeys(imgs))
    return r
if __name__=='__main__':
    print(json.dumps(parse(open(sys.argv[1],encoding='utf-8').read()),ensure_ascii=False,indent=1)[:3000])
