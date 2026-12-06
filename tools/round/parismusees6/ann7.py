exec(open('/home/claude/r95/ann2.py').read().split('A2={')[0])
A3={
'152797':(MG,Y,'The Entrance to the Cour du Dragon','cour du dragon rue de rennes portal dragon sign cycles marec','A tall old Paris house with an arched gateway topped by a carved dragon, shop awnings below. Feel: sunlit, faded, odd.',200),
'151711':(MG,Y,'Planting a Liberty Tree in Front of the Hôtel de Ville, 24 March 1848','liberty tree 1848 hotel de ville revolution seine notre dame champin','Paris spread out along the Seine, crowds at the Hôtel de Ville, Notre-Dame far off. Feel: wide, bright, hopeful.',205),
'151713':(MG,Y,'Proclamation of the Republic on the Portico of the Chamber of Deputies, 4 May 1848','republic 1848 proclamation chamber of deputies concorde crowd champin','Crowds fill the Place de la Concorde under a big sky, the Chamber of Deputies across the river. Feel: airy, festive, historic.',205),
'152289':(MG,R,'Portrait of Victor Hugo, Writer','victor hugo portrait head young writer heim','The head of a young Victor Hugo, dark hair, pale face, on bare canvas. Feel: direct, intense, unfinished.',215),
'839223':(MG,H,'Portrait of the Actor Pierre Laugier as Argan','pierre laugier actor argan malade imaginaire moliere comedie francaise ferrier nightcap','An actor in a white nightcap with a yellow bow pulls a sour, worried face. Feel: comic, sickly, theatrical.',210),
'151665':(MG,R,'Portrait of Edmond de Goncourt, Writer','edmond de goncourt writer portrait carriere brown','The writer Edmond de Goncourt emerges from a brown haze, white hair, heavy eyes. Feel: misty, grave, quiet.',210),
'153166':(MG,Y,'The Barrière de la Villette, or Barrière Saint-Martin','rotonde de la villette ledoux barriere tollgate carts charlatan swebach','Carts and travellers gather at a round tollhouse on the edge of Paris, a showman on his stand. Feel: busy, open, sunny.',200),
'152413':(SD,M,'The Courtyard of the Grande-Force Prison Seen from a Cell','prison la force cell bars window courtyard 1821 dumoulin','A barred cell window looks down on a bare prison yard. Feel: cold, shut in, still.',215),
'152945':(SS,S,'Washhouse Boat on the Seine near Paris','bateau lavoir washhouse boat seine sunset guillier','A wooden washhouse boat moored by a grassy bank under a fiery evening sky. Feel: stormy, warm, rough.',200),
'151785':(MG,S,'View of the Parvis of Notre-Dame, c. 1835','notre dame parvis 1835 hotel dieu procession ferri','The west front of Notre-Dame rises over a sunny square, a procession arriving. Feel: golden, hazy, grand.',205),
'152449':(MG,Y,'The Cab','fiacre cab horse carriage champs elysees street lamps luna 1845','A black horse pulls a cab along an empty avenue lined with trees and lamps. Feel: still, bright, lonely.',200),
'839301':(MG,H,'Portrait of the Actor Ernest Coquelin, Called Coquelin Cadet','coquelin cadet actor don bazile barber of seville comedie francaise ferrier','An actor in a tall black hat and dark robe as Don Bazile, grinning, hands raised. Feel: sly, comic, theatrical.',210),
'151645':(RW,F,'Fighting at the Porte Saint-Martin, 28 July 1830','july revolution 1830 barricade porte saint martin fighting tricolour','Insurgents fight at a barricade under the arch of the Porte Saint-Martin, tricolours on the roofs. Feel: wild, smoky, urgent.',210),
}
R3={}; M3={}; MED3={}
CROP3={'152797':[0.02,0.015,0.97,0.985],'153166':[0.015,0.02,0.985,0.98],'152413':[0.03,0.01,0.96,0.99],'151645':[0.02,0.02,0.98,0.98],'151713':[0.01,0.015,0.99,0.985]}
OV={'151711':{'dateLabel':'March 1848'},'151713':{'dateLabel':'4 May 1848'},'152289':{'artist':'Attributed to François-Joseph Heim'},'151785':{'artist':'Attributed to Domenico Ferri'}}
