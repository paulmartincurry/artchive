import json,re
W={'Öl':'oil','Ölfarbe':'oil','Leinwand':'canvas','Holz':'wood','Eichenholz':'oak','Eiche':'oak','Pappelholz':'poplar','Lindenholz':'limewood','Linde':'limewood',
'Nadelholz':'softwood','Laubholz':'hardwood','Nußbaumholz':'walnut','Nussbaum':'walnut','Tannenholz':'fir','Fichtenholz':'spruce','Fichte':'spruce','Buchenholz':'beech','Buche':'beech','Rotbuchenholz':'beech',
'Zirbelholz':'Swiss pine','Zirbelkiefer':'Swiss pine','Kiefernholz':'pine','Kiefer':'pine','Kastanienholz':'chestnut','Birnbaumholz':'pear wood','Sperrholz':'plywood',
'Pappe':'board','Karton':'cardboard','Malpappe':'painting board','Malkarton':'painting board','Presspappe':'pressboard','Leinwandkarton':'canvas board','Papier':'paper','Büttenpapier':'handmade paper','Pergament':'parchment','Kupfer':'copper','Schiefer':'slate','Seide':'silk','Metall':'metal','Nessel':'calico','Rupfen':'hessian',
'Mischtechnik':'mixed technique','Tempera':'tempera','Kaseintempera':'casein tempera','Öltempera':'oil tempera','Aquarell':'watercolour','Pastell':'pastel','Malerei':'paint','Glas':'glass',
'Porzellan':'porcelain','Steinzeug':'stoneware','Bronze':'bronze','Baumwolle':'cotton','Schafwolle':'wool','Leder':'leather','Eisen':'iron','Horn':'horn','Koralle':'coral','Alabaster':'alabaster','Zinn':'pewter',
'Messing':'brass','Irdenware':'earthenware','Ton':'clay','Zwirn':'thread','Majolika':'maiolica','Bleistift':'pencil','Tinte':'ink','Wasserfarbe':'watercolour','Elfenbein':'ivory','Leinenfaser':'linen','Ebenholz':'ebony','Fayence':'faience','Gold':'gold','Opal':'opal','Emaille':'enamel','Lack':'lacquer','Aluminium':'aluminium','Edelstein':'gemstones','Knochen':'bone','Eibe':'yew','Ahorn':'maple','Kirschbaum':'cherry','Buchsbaum':'boxwood','Birke':'birch','Mahagoni':'mahogany','Rosenholz':'rosewood',
'Lithografie':'lithograph','Farbholzschnitt':'colour woodcut','Zinkografie':'zincograph','Strichätzung':'line etching','Bromölumdruck':'bromoil transfer','Heliogravüre':'photogravure','Federzeichnung':'pen drawing',
'glasiert':'glazed','gegossen':'cast','reliefiert':'in relief','Kupferglasur':'copper glaze','Zinnglasur':'tin glaze','feuervergoldet':'fire-gilt','versilbert':'silvered','vergoldet':'gilt','bemalt':'painted','graviert':'engraved','getrieben':'chased','geschnitten':'cut','Fadeneinlage':'thread inlay','überfangen':'cased','geätzt':'etched','Bleiglasur':'lead glaze','Glasherstellung':'glassmaking','Paperweight-Technik':'paperweight technique','Wirkerei':'tapestry weave','Unterglasurdekor':'underglaze decoration','geschnitzt':'carved','intarsiert':'inlaid','patiniert':'patinated','Bugholz':'bentwood','emailliert':'enamelled','Handstickerei':'hand embroidery','Blattgold':'gold leaf','Goldbronze':'gold bronze','Lackbronze':'bronze lacquer','Deckfarbe':'gouache','Collage':'collage','Leim':'glue','Kork':'cork','Stoff':'fabric','Watte':'cotton wool','Haare':'hair','Buche, Blattgold':'beech, gold leaf'}
MAN={
'Akvarell på papper. Glasad':'Watercolour on paper','Akvarell. Glasad':'Watercolour','Akvarell':'Watercolour','Olja på trä':'Oil on wood','Olja på duk monterad på papp':'Oil on canvas mounted on board','Akvarell och gouache':'Watercolour and gouache',
'Olja på smörpapper monterad på papp':'Oil on greaseproof paper mounted on board','Olja på trä. Monterad i klimatkassett':'Oil on wood','Oljepastell på siden':'Oil pastel on silk','Olja på duk. Glasad':'Oil on canvas','Kol, tusch, akvarell på papper':'Charcoal, ink and watercolour on paper','Tempera på duk':'Tempera on canvas','Akvarell på papp':'Watercolour on board','Olja på papp, uppklistrad på träfiberplatta':'Oil on board, laid on fibreboard','Olja på  papp':'Oil on board','Olja på  papper på duk monterad på masonit':'Oil on paper on canvas, mounted on Masonite','Olja på papper monterad på trä':'Oil on paper mounted on wood','Olja på mahognypannå':'Oil on mahogany panel','Pastell på duk':'Pastel on canvas',
'creion și acuarelă cu accente de guașă albă':'Pencil and watercolour with white gouache','sanguină pe hârtie':'Red chalk on paper','acuarelă și guașă pe carton Bristol (medalion)':'Watercolour and gouache on Bristol board (medallion)',
'Collage, Papier, aufgeklebt, Bleistift, Deckfarbe in Weiß, Leim, Deckfarbe in Schwarz; Leinwand':'Collage of pasted paper, pencil, white and black gouache and glue on canvas',
'Collage, Ölfarbe, Bleistift; Papier, Pappe, Holz, Kork, Stoff, Watte, Haare':'Collage, oil and pencil on paper, board, wood, cork, fabric, cotton wool and hair',
'Pergament auf Lindenholz (Tilia sp.), auf Fichtenholztafel (Picea sp.) aufgedoppelt':'Parchment on limewood, backed with a spruce panel',
'Pergament auf Lindenholz':'Parchment on limewood','Leinwand (doubliert)':'Canvas (relined)','Leinwand, ursprünglich rund':'Canvas, originally round','Leinwand, auf Holz übertragen':'Canvas, transferred to wood','Leinwand, auf Sperrholz übertragen':'Canvas, transferred to plywood','Leinwand auf Holz kaschiert':'Canvas laid on wood','Lindenholz, auf Nadelholz aufgedoppelt':'Limewood, backed with softwood','Nadelholz, aufgedoppelt':'Softwood, backed','Sperrholz in drei Schichten':'Three-ply plywood','Buchenholz im Originalrahmen':'Beech, in its original frame','Pappe/Holz':'Board on wood','Tempera; Buche, Blattgold':'Tempera and gold leaf on beech','Ölfarbe; Papier auf Leinwand':'Oil on paper on canvas','Papier/Karton':'Paper on cardboard','Leinwand, auf Holz aufgezogen':'Canvas, laid on wood','Öl auf Leinwand/Pappe':'Oil on canvas on board','Öl auf Mahagoniholz':'Oil on mahogany','Pappe Tempera/Nessel':'Tempera on calico on board','Mischtechnik auf Gewebe auf Karton':'Mixed technique on fabric on cardboard','Pappe Papier':'Paper on board','Karton Papier':'Paper on cardboard','Mischtechnik auf Zeitungspapier auf Karton':'Mixed technique on newspaper on cardboard','Ingrespapier Ölzeichnung, Aquarell':'Oil drawing and watercolour on Ingres paper','Leimfarbe auf Rupfen':'Distemper on hessian','Pappe Öl':'Oil on board','Presspappe Öl':'Oil on pressboard','Malerei auf Holz':'Paint on wood','Büttenpapier auf Pappe':'Handmade paper on board',
'Öl auf Karton, auf Leinwand aufgezogen':'Oil on cardboard, laid on canvas','Öl auf Leinwand, auf Karton aufgezogen':'Oil on canvas, laid on cardboard','Öl auf Papier, aufgezogen auf Pappe':'Oil on paper, laid on board','Öl auf Leinwand, auf Sperrholz aufgezogen':'Oil on canvas, laid on plywood',
}
def w(t):
    t=re.sub(r'\s*\((?:[A-Z][a-z]+ (?:sp|spec|alba|cembra|sylvestris)\.?|Material|Technik|Keramik)\)','',t).strip()
    return W.get(t)
def tr(s):
    if s in MAN: return MAN[s]
    s0=re.sub(r'\s*\((?:[A-Z][a-z]+ (?:sp|spec|alba|cembra|sylvestris)\.?)\)','',s).strip()
    if s0 in MAN: return MAN[s0]
    if '(Material)' in s or '(Technik)' in s:
        if s.rstrip().endswith(','): return None
        parts=[p.strip() for p in s.split('),')]
        mats=[];tech=[]
        for p in parts:
            p=p if p.endswith(')') else p+')'
            isT='(Technik)' in p
            x=w(p)
            if not x: return None
            (tech if isT else mats).append(x)
        PR={'lithograph','colour woodcut','zincograph','line etching','bromoil transfer','photogravure'}
        if mats and set(mats)<={'paper','cardboard'} and tech and set(tech)<=PR:
            out=', '.join(tech)+' on '+' and '.join(mats)
        else: out=', '.join(mats+tech)
        return out[0].upper()+out[1:]
    m=re.match(r'^(.+?) auf (.+?)(?: auf (.+))?$',s0)
    if m:
        a=[w(x.strip()) for x in re.split(r',| und ',m.group(1))]; b=w(m.group(2)); c=w(m.group(3)) if m.group(3) else ''
        if None in a or not b or c is None: return None
        out=(' and '.join(a) if len(a)<3 else ', '.join(a[:-1])+' and '+a[-1])+' on '+b+((' on '+c) if c else ''); return out[0].upper()+out[1:]
    if ';' in s0:
        a,b=[x.strip() for x in s0.split(';',1)]
        aa=[w(x.strip()) for x in a.split(',')]; bb=[w(x.strip()) for x in b.split(',')]
        if None in aa or None in bb: return None
        t=' and '.join(aa) if len(aa)<3 else ', '.join(aa[:-1])+' and '+aa[-1]
        out=t+' on '+' and '.join(bb); return out[0].upper()+out[1:]
    x=w(s0)
    if x: return x[0].upper()+x[1:]
    x=w(s0.split(',')[0]) 
    return None
if __name__=='__main__':
    c=json.load(open(__import__('sys').argv[1]));miss=0
    for k,v in sorted(c.items(),key=lambda x:-x[1]):
        t=tr(k); 
        if not t: miss+=v
        print(v,'|',k,'=>',t)
    print('missing',miss)
