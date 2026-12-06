exec(open('/home/claude/r95/ann2.py').read().split('A2={')[0])
A3={
'223086':(GD,R,'Sketch for Notre-Dame-de-Lorette: A Group of Apostles at the Last Supper','apostles last supper sketch notre dame de lorette church decoration perin','Four apostles in profile pray with folded hands at a table against a deep red ground. Feel: grave, warm, close, still.',205),
'223195':(MG,Y,'The Ash-Tree Avenue','avenue ash trees hunt falcon riders sunset hackaert dutch landscape','A couple ride out to hawk along a tall avenue of ash trees by a pond in evening light. Feel: tall, golden, calm, airy.',205),
'222954':(MG,S,'Still Life of Fruit and Flowers','still life grapes basket plums porcelain bowl cherries anemone soreau','A basket of grapes, a blue-and-white bowl of plums and a pewter dish on a pale table against black. Feel: crisp, quiet, rich, exact.',200),
'222966':(GD,Y,'Diana Discovering the Pregnancy of Callisto','diana callisto nymphs fountain myth dorigny ovid','Nymphs uncover Callisto by a stone fountain while Diana, held by her companions, looks on in a park. Feel: soft, theatrical, cool, shocked.',205),
'223187':(MG,Y,"Public Fountain and the Church of St Gereon in Cologne",'cologne st gereon fountain washerwomen falconer berckheyde city view','Washerwomen at a public fountain under the towers of St Gereon, a falconer riding toward the city gate. Feel: bright, busy, clear, calm.',205),
'223009':(RW,R,'The Distribution of Flags at Longchamp on 14 July 1880','flags longchamp 14 july 1880 bastille day republic army garnier','Officers ride up to a red-draped stand to receive new flags from the president at Longchamp. Feel: festive, red, crowded, proud.',205),
'226876':(GD,R,'Saints Cosmas and Damian','saints cosmas damian doctors icon cretan school','The two doctor saints stand side by side in red and blue, each holding a box of medicines. Feel: still, bright, frontal, old.',200),
'226902':(SD,D,'Saint Charalambos and Scenes from His Life','saint charalambos martyr icon scenes greek cyclades','The saint sits enthroned in the centre, ringed by eight small scenes of his torture and martyrdom. Feel: busy, gold, cruel, devout.',205),
'226881':(GD,R,'Saints Panteleimon and Hermolaos','saints panteleimon hermolaos healers icon angheletos 1647','Two healing saints stand on gold, the young one in purple, the old one in priest\'s vestments. Feel: grave, gold, worn, still.',200),
}
R3={}; M3={}; MED3={}
CROP3={'223086':[0.02,0.02,0.98,0.98],'223195':[0.03,0.025,0.97,0.975],'222954':[0.015,0.02,0.985,0.98]}
OV={'223195':{'region':'Netherlands'},'222954':{'region':'Germany'},'223187':{'region':'Germany (Cologne)'},'226876':{'artist':'Maker unknown','region':'Crete'},'226902':{'artist':'Maker unknown','region':'Greece (Cyclades)'},'226881':{'artist':'Angheletos','region':'Greece'}}
