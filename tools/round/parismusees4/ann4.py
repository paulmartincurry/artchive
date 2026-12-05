exec(open('/home/claude/r95/ann2.py').read().split('A2={')[0])
A3={
'182688':(MG,S,'Turquoise Vase with Dark Blue Streaks (Vase)','turquoise vase glaze blue streaks qing porcelain','A round-bodied vase with a long neck in turquoise glaze run through with darker blue drips. Feel: glossy, deep, calm, rich.',200),
'182821':(DB,Y,'Dish with Lions Playing among Clouds (Plat)','famille rose dish lions brocade balls clouds tongzhi porcelain','Small lions chase ribboned balls among swirling pink, green and blue clouds inside a round dish. Feel: busy, playful, bright, dense.',205),
'1023208':(DB,S,'Grey Heron Flying over Reeds (Héron cendré survolant des roseaux)','grey heron flying reeds ohara koson shoson woodblock bird','A grey heron flaps low over pale reeds against a soft blue and yellow sky in a tall narrow print. Feel: airy, quiet, graceful, cool.',210),
'183084':(DB,Y,'Woman Polo Player (Joueuse de polo)','polo player woman horse tang sancai tomb figure','A rider in a green and white tunic sits on a stocky amber horse, turning as if to swing at the ball. Feel: lively, proud, warm, poised.',210),
'182655':(MG,S,'Cylindrical Tea Bowl (Bol à thé cylindrique, tsutsu-gata chawan)','tea bowl cylinder bamboo yellow green kutani japan stoneware','A tall tea bowl striped like bamboo in mustard yellow, with round panels of blue, green and purple flowers. Feel: bold, earthy, bright, playful.',195),
'182647':(MG,S,'Large Dish with Banana Leaves and Butterfly (Grand plat, ōzara)','arita kutani dish banana leaves butterfly chrysanthemum japan porcelain','Green banana leaves and a purple butterfly lie over a yellow ground dotted with chrysanthemums. Feel: bold, lush, rich, bright.',210),
'183569':(DB,M,'Owl Vessel (Hibou)','owl vessel han tomb pottery painted','An upright pottery owl painted with a red spiral wing and round eyes, made to hold drink in a tomb. Feel: odd, ancient, solemn, comic.',205),
'184804':(MG,Y,'Yang Guifei Leaving the Bath (Yang Guifei sortant du bain)','yang guifei bath concubine maids screen dragon hanging scroll','The imperial consort in pale robes steps from her bath among four maids before a painted dragon screen. Feel: soft, languid, courtly, hushed.',205),
'182703':(MG,Y,'Kenzan-Style Tea Bowl with Chrysanthemums (Bol à thé de style Kenzan à décor de chrysanthèmes)','tea bowl chrysanthemums kenzan style japan stoneware','A small rough bowl painted with big white and teal chrysanthemums on a buff ground. Feel: bold, rustic, fresh, simple.',190),
'183315':(MG,S,'Brush Rest in the Form of Five Peaks (Porte-pinceau)','brush rest mountain five peaks scholar desk porcelain qing','A little five-peaked mountain in glazed porcelain, made to cradle a writer\'s brushes. Feel: quiet, compact, scholarly, cool.',175),
'183090':(GD,S,'Vase with Dragon-Head Handles (Vase à anses en forme de dragon)','amphora dragon handles tang ceramic','A tall egg-shaped vase with a slim neck, two dragons biting its rim as handles. Feel: elegant, ancient, poised, strange.',195),
'183132':(MG,R,'Foreign Camel Driver (Chamelier "barbare")','camel driver sogdian foreigner pointed cap tang tomb figure','A bearded foreign groom in a long tunic and a pointed cap stands with his hands on his hips. Feel: sturdy, alert, earthy, ancient.',195),
'184616':(DB,Y,'Braying Camel with Saddlebags (Chameau)','camel braying tang sancai tomb figure saddlebags','A tall camel in cream, amber and green glaze throws back its head to bray, packs slung between its humps. Feel: loud, proud, lively, grand.',220),
'184509':(GD,S,'Head of a Bodhisattva (Tête de bodhisattva)','bodhisattva head marble northern qi buddhist sculpture','A pale marble head with lowered lids and a calm smile under a jewelled crown. Feel: serene, soft, ancient, inward.',210),
'182750':(DB,S,'Parrot (Perroquet)','parrot rock flambe red glaze ceramic figure','A parrot in streaming red glaze perches on a dark rock. Feel: fiery, glossy, alert, bold.',200),
'182753':(DB,Y,'Monkey and Her Young (Guenon et son petit)','monkey mother baby peach red glaze ceramic figure','A seated monkey in red and purple glaze offers a peach to the baby on her knee. Feel: tender, glossy, comic, warm.',205),
'183083':(DB,Y,'Horseman (Cavalier)','horseman rider horse tang sancai tomb figure','A rider sits upright on a cream and amber horse in three-colour glaze, his head left unglazed. Feel: proud, calm, warm, poised.',200),
'184075':(GD,D,'High Dignitary (Haut dignitaire)','dignitary official seated ming glazed stoneware temple figure','A scowling official in a yellow robe with green and purple patterning sits with one hand raised. Feel: fierce, solemn, bright, imposing.',210),
'184637':(GD,S,'Avalokiteshvara (Avalokitesvara)','avalokiteshvara guanyin gilt bronze tang bodhisattva','A slender gilt-bronze bodhisattva stands swaying slightly, scarves trailing from his arms. Feel: graceful, golden, serene, light.',205),
'184864':(GD,S,'Gilt Bronze Bodhisattva with the Yongle Mark (Bodhisattva)','bodhisattva gilt bronze yongle ming lotus','A tall gilt-bronze bodhisattva stands on a lotus base, one hand raised, in a soft sway. Feel: golden, serene, lofty, calm.',220),
}
R3={}; M3={}; CROP3={}
MED3={'182688':'Porcelain with turquoise glaze','182821':'Porcelain with famille rose overglaze enamels','1023208':'Colour woodblock print on paper','183084':'Moulded earthenware with sancai glaze',
 '182655':'Stoneware with overglaze painting','182647':'Porcelain with overglaze enamels','183569':'Moulded earthenware with painted colours','184804':'Ink and colour on silk (hanging scroll)',
 '182703':'Stoneware with white slip and iron black under a clear glaze','183315':'Moulded porcelain with glaze','183090':'Thrown earthenware with moulded decoration and glaze',
 '183132':'Moulded earthenware with slip and glaze','184616':'Moulded earthenware with sancai glaze','184509':'Marble','182750':'Earthenware with glaze','182753':'Earthenware with glaze',
 '183083':'Moulded earthenware with sancai glaze','184075':'Moulded stoneware (biscuit) with glazes','184637':'Gilt bronze','184864':'Gilt bronze'}
def C(n,reg,mm): R3[n]=reg; M3[n]=mm
for n in ['182688','182821','183315','182750','182753']: C(n,'China','Craft')
for n in ['183084','183569','183090','183132','184616','184509','183083','184075','184637','184864']: C(n,'China','Sculpture')
C('183090','China','Craft'); C('183569','China','Craft')
C('184804','China','Painting'); C('1023208','Japan','Print')
for n in ['182655','182647','182703']: C(n,'Japan','Craft')

OV={'1023208':{'artist':'Ohara Koson'},'183569':{'dateLabel':'206 BCE–9 CE (Western Han)','yearNum':-100},'182655':{'artist':'Yoshidaya kiln (Kaga)'}}
