RT = 'Rodolphe Töpffer'
D.update(mr=EU, region='Switzerland (Geneva)', mm=DW, sj='MG', emo='Whimsy', kind='caricature, drawing, comics, cartoon', museum='', score=200, gf='Line & Cut',
         rights='Public domain: Töpffer died in 1846 (Wikimedia Commons: {lic}). Free to use.',
         an="One sheet from a set of 23 caricatures sold at Koller Auctions, Zurich, as the Commons record says; it is in private hands. Titled by what it shows; the sheet carries Töpffer's own pen title.")
T = 'rodolphe topffer, töpffer, caricature, cartoon, pen and ink, sketch, comics, first comics, father of comics, geneva, switzerland'
F = {
 'FATHER': W(RT, 'He is known as the father of comic strips and has been credited as the "first comics artist in history."'),
 'SCHOOL': W(RT, 'Töpffer worked as a schoolteacher at a boarding school, where he entertained students with his caricatures'),
 'GOETHE': W(RT, 'Notable among them was Johann Wolfgang von Goethe who in 1831 persuaded Töpffer to publish his stories.'),
 'EYES': W(RT, 'However, declining eyesight forced his return back to Geneva, and eventually became a school teacher.'),
 'SET': R('Ein Blatt aus einem Konvolut von 23 Karikaturen'),
}
E('TO348', 'Two Birds with Human Heads (caricature)', RT, 'before 1846', 1840, 'Pen and brown ink on paper', T + ', birds, heads, grotesque',
  "Two plump birds stand face to face, each with a man's head, one in a cap. Töpffer ran a boarding school in Geneva and drew caricatures to amuse his pupils.", [F['SET'], F['SCHOOL']])
E('TO349', 'A Man Studying a Figure in a Jar (caricature)', RT, 'before 1846', 1840, 'Pen and brown ink on paper', T + ', jar, specimen, dog, scientist',
  "A lanky man bends to peer at a small figure trapped inside a glass jar, while a dog watches. Töpffer has been called the father of the comic strip.", [F['SET'], F['FATHER']])
E('TO350', 'Bellerophon Fights the Chimera (caricature)', RT, 'before 1846', 1840, 'Pen and brown ink on paper', T + ', bellerophon, chimera, myth, monster, parody',
  "A stout man swings a crescent blade at a long-snouted beast while a stack of figures tumbles behind him. Goethe urged Töpffer to publish his picture stories in 1831.", [F['SET'], F['GOETHE']], sj='DB')
