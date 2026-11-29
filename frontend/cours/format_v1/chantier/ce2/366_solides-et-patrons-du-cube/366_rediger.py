from pathlib import Path
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+"\n",encoding="utf-8")
EX=[]
def add(i,title,intro,questions,answers,error,short,diff='medium'):
 t=f'=== {title}\nId: {i}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{intro}\n\n[IMAGE_1]\n\n'
 t+='\n'.join(f'{j}. {q}' for j,q in enumerate(questions,1))
 t+='\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for j,(heading,method,reason,result) in enumerate(answers,1):
  t+=f'\n## Question {j} : {heading}\n\n::: methode\n{method}\n:::\n\n::: etape Raisonnement\n{reason}\n'
  if j==3:t+='\n[IMAGE_2]\n'
  t+=f':::\n\n::: resultat\n{result}\n:::\n'
 t+=f'\n::: attention Erreur fréquente\n{error}\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {s}' for j,s in enumerate(short,1))+'\n\n===\n'
 EX.append(t)
write('cours_367.txt',r'''Titre: Solides et patrons du cube

<!-- optitab:1 -->
::: objectifs
- Reconnaître un cube, un pavé, une boule, un cylindre, un cône et une pyramide.
- Décrire et compter les faces, les arêtes et les sommets, même cachés.
- Construire des solides avec des faces ou des tiges.
- Prévoir si un assemblage peut former un cube, puis vérifier en pliant.
:::

## I. Manipuler et reconnaître les solides

Une boîte, un dé ou une balle occupent de la place dans l’espace : ce sont des objets en trois dimensions. On peut les rapprocher de solides géométriques. Manipuler des objets aide à voir ce que leur dessin ne montre pas.

[IMAGE_1]

::: exemple Des objets familiers
Un dé peut servir de modèle de cube, une boîte à chaussures de pavé, une balle pleine de boule, une boîte de conserve de cylindre et un chapeau pointu de cône. Les objets réels ont parfois des bords arrondis : le solide géométrique est le modèle que l’on étudie.
:::

::: definition Faces, arêtes et sommets
Une face est une surface plane qui limite le solide. Une arête est le segment où deux faces planes se rejoignent. Un sommet est un coin où se rejoignent des arêtes. Le mot sommet désigne aussi la pointe du cône.
:::

La boule a une surface courbe, sans face plane. Le cylindre a deux bases en forme de disque ; le cône a une base en forme de disque et une pointe. On ne compte pas leurs contours ronds comme les arêtes droites d’un cube.

## II. Décrire le cube et le pavé

::: propriete Les nombres à connaître
| Solide | Faces | Arêtes | Sommets |
|---|---|---|---|
| Cube | 6 carrés de même taille | 12 | 8 |
| Pavé | 6 rectangles, dont certains peuvent être des carrés | 12 | 8 |
:::

[IMAGE_2]

::: methode Compter sans oublier
Faire tourner un objet réel et marquer ce qui a déjà été compté. Pour les arêtes du cube : quatre en bas, quatre en haut et quatre qui relient les deux groupes. Pour les sommets : quatre en bas et quatre en haut. Les faces vont par paires opposées : devant et derrière, gauche et droite, dessus et dessous.
:::

::: attention Le dessin cache des éléments
Sur un dessin en perspective, des faces carrées paraissent penchées. Certaines arêtes et certains sommets sont cachés. Les pointillés peuvent représenter les arêtes cachées : elles existent et doivent être comptées. On observe ces dessins ; il n’est pas demandé d’apprendre à dessiner la perspective.
:::

## III. Décrire les pyramides

Une pyramide possède une base en forme de polygone et des faces triangulaires qui se rejoignent en un même sommet, au-dessus de la base.

[IMAGE_3]

::: propriete Deux exemples
Une pyramide à base carrée possède une base carrée et quatre faces triangulaires : cinq faces, huit arêtes et cinq sommets. Une pyramide à base triangulaire possède quatre faces triangulaires en tout : six arêtes et quatre sommets. La base fait partie des faces.
:::

## IV. Construire en assemblant

Avec des faces découpées adaptées au modèle, on assemble les bords qui doivent se rejoindre. On utilise du ruban adhésif pour maintenir l’assemblage.

[IMAGE_4]

::: methode Construire avec des faces
Pour un cube, préparer six carrés identiques. Pour un pavé de 4 cm sur 3 cm sur 2 cm, préparer deux rectangles de 4 cm sur 3 cm, deux de 4 cm sur 2 cm et deux de 3 cm sur 2 cm. Pour une pyramide à base carrée, utiliser un carré et quatre triangles adaptés à ce carré ; réunir leurs pointes au même sommet. Comparer le solide obtenu au modèle et vérifier que tous les bords se rejoignent.
:::

::: methode Construire un squelette
Chaque tige représente une arête ; chaque boule de pâte représente un sommet. Pour un cube : douze tiges de même longueur et huit boules. Pour un pavé : douze tiges, réparties en trois groupes de quatre longueurs adaptées, et huit boules. Pour une pyramide à base carrée : quatre tiges pour la base et quatre pour monter au sommet, avec cinq boules de pâte.
:::

[IMAGE_5]

Un squelette montre les arêtes et les sommets ; ses faces ne sont pas remplies. Les tiges ne représentent pas les faces.

## V. Prévoir un patron puis vérifier le pliage

::: definition Patron du cube
Un patron est un assemblage de six carrés de même taille, reliés par des côtés, qui peut se fermer en un cube par pliage, sans trou ni superposition des faces.
:::

[IMAGE_6]

::: methode Une vraie vérification
1. Reproduire chaque assemblage avec des carrés de 3 cm sur une feuille.
2. Prévoir s’il peut former un cube et expliquer son idée.
3. Découper seulement le contour extérieur ; garder les carrés attachés.
4. Marquer les plis entre carrés, puis plier réellement et maintenir avec du ruban.
5. Vérifier : six faces différentes ferment-elles le cube sans se recouvrir ?
:::

Dans l’assemblage A, les carrés se placent sur les six faces du cube. Dans la bande B, quatre carrés peuvent entourer le cube ; les deux derniers reviennent sur des faces déjà couvertes. Le dessus et le dessous restent ouverts. Six carrés sont nécessaires, mais leur disposition compte aussi.

::: retenir Pour réussir
Je nomme le solide avec ses propriétés. Je compte aussi les éléments cachés. Pour construire, je distingue faces, arêtes et sommets. Pour un patron, je prévois puis je vérifie par un vrai pliage.
:::''')
write('fiche_305.txt',r'''Titre: Solides et patrons du cube

<!-- optitab:1 -->
::: retenir Reconnaître
Cube, pavé, boule, cylindre, cône et pyramide sont des solides. Le cube a des faces carrées ; le pavé, des faces rectangulaires. La boule a une surface courbe. Le cylindre a deux bases en forme de disque ; le cône en a une et une pointe.
:::

[IMAGE_1]

::: retenir Compter
Cube et pavé : six faces, douze arêtes, huit sommets. Pyramide à base carrée : un carré et quatre triangles, huit arêtes, cinq sommets. Pyramide à base triangulaire : quatre triangles, six arêtes, quatre sommets. Ne pas oublier la base parmi les faces.
:::

::: methode Construire
Faces découpées : assembler les bords correspondants pour fermer le solide. Tiges et pâte : une tige par arête et une boule par sommet. Un cube demande douze tiges et huit boules ; une pyramide à base carrée, huit tiges et cinq boules.
:::

::: definition Patron du cube
Six carrés de même taille, disposés pour se fermer sans trou ni superposition. On prévoit puis on découpe le contour et on vérifie par un vrai pliage.
:::

::: attention
Les pointillés représentent des arêtes cachées, à compter aussi. Six carrés seuls ne garantissent pas un patron : leur disposition doit permettre le pliage.
:::''')
add(4905,'Découverte - Reconnaître six solides',
 'Observer A à F. Si possible, chercher aussi des objets réels de ces formes et les faire tourner.',
 ['Nommer A et B. Quelle forme ont leurs faces planes ?','Nommer C, D et E. Lesquels possèdent une ou deux bases en forme de disque ?','Nommer F, préciser la forme de sa base et celle des faces qui montent au sommet.'],
 [('Observer les boîtes','Décrire les faces plutôt que la position.','A possède six faces carrées de même taille : c’est un cube. B a six faces rectangulaires : c’est un pavé.','A : cube ; B : pavé.'),
 ('Observer les surfaces rondes','Repérer les bases planes et la surface courbe.','C est une boule, sans face plane. D est un cylindre avec deux bases en forme de disque. E est un cône avec une base en forme de disque et une pointe.','C : boule ; D : cylindre ; E : cône.'),
 ('Repérer une base et un sommet','Chercher les faces qui se rejoignent en haut.','F a une base carrée et quatre faces triangulaires qui se rejoignent au même sommet.','F est une pyramide à base carrée.')],
 'Une face carrée peut paraître penchée sur le dessin. On imagine le solide entier ou on le manipule pour le reconnaître.',
 ['Cube : carrés ; pavé : rectangles.','Boule ; cylindre, deux bases en disque ; cône, une base en disque.','Pyramide à base carrée ; les autres faces sont des triangles.'],'easy')
add(4906,'Découverte - Explorer et construire un cube',
 'Observer le cube, puis manipuler une boîte cubique ou un dé. Les pointillés représentent des arêtes cachées.',
 ['Combien possède-t-il de faces et quelle est leur forme ?','Compter les arêtes en trois groupes : en bas, en haut et entre les deux.','Compter les sommets, puis expliquer quelles faces découpées préparer pour construire un cube.'],
 [('Faire le tour des faces','Marquer chaque face déjà comptée sur l’objet.','On trouve devant, derrière, gauche, droite, dessus et dessous. Toutes les faces sont des carrés de même taille.','Le cube a six faces carrées identiques.'),
 ('Organiser les arêtes','Séparer les trois groupes pour ne rien oublier.','Il y a quatre arêtes en bas, quatre en haut et quatre qui les relient. Quatre, encore quatre et encore quatre donnent douze.','Le cube a douze arêtes.'),
 ('Compter puis assembler','Distinguer les coins et les surfaces.','Quatre sommets sont en bas et quatre en haut : huit sommets. Pour construire avec des faces, on prépare six carrés de même taille ; on rapproche les côtés correspondants et on les fixe avec du ruban pour fermer le cube.','Huit sommets ; six carrés identiques à assembler.')],
 'Les coins sont des sommets ; les segments où deux faces se rejoignent sont des arêtes. Ce ne sont pas les mêmes éléments.',
 ['Six faces carrées de même taille.','Quatre en bas, quatre en haut, quatre entre les deux : douze.','Huit sommets ; préparer six carrés identiques.'],'easy')
add(4907,'Entraînement - Comparer cube et pavé',
 'La figure A est un cube ; B est un pavé qui n’est pas un cube. Le pavé à construire mesure 4 cm de longueur, 3 cm de hauteur et 2 cm de profondeur.',
 ['Qu’ont en commun leurs nombres de faces, d’arêtes et de sommets ?','Pourquoi B n’est-il pas un cube ? Un pavé peut-il avoir des faces carrées ?','Préparer les six rectangles nécessaires au pavé donné et expliquer comment les assembler.'],
 [('Comparer les nombres','Compter les éléments dans le même ordre.','Le cube et le pavé ont chacun six faces, douze arêtes et huit sommets.','Les trois nombres sont les mêmes : six, douze et huit.'),
 ('Comparer les formes des faces','Un cube a six carrés identiques.','Les dimensions de B sont différentes : ses faces ne sont pas toutes des carrés de même taille. Un autre pavé pourrait avoir deux faces carrées ; ses autres faces resteraient rectangulaires.','B n’est pas un cube ; un pavé peut avoir des faces carrées.'),
 ('Préparer les paires opposées','Deux faces opposées ont la même forme et la même taille.','On prépare deux rectangles de 4 cm sur 3 cm, deux de 4 cm sur 2 cm et deux de 3 cm sur 2 cm. On assemble les côtés de même longueur, puis on ferme sans laisser de bord libre et on compare au modèle.','Trois paires de rectangles, donc six faces à assembler.')],
 'Compter seulement les faces ne permet pas de distinguer cube et pavé : leur forme et leurs dimensions comptent.',
 ['Six faces, douze arêtes et huit sommets chacun.','B n’a pas six carrés identiques ; certaines faces d’un pavé peuvent être carrées.','Deux rectangles de chaque taille : 4 cm sur 3 cm, 4 cm sur 2 cm, 3 cm sur 2 cm.'])
add(4908,'Entraînement - Décrire une pyramide triangulaire',
 'Le modèle est une pyramide à base triangulaire. Pour la manipulation finale, utiliser des faces découpées adaptées au modèle.',
 ['Décrire la base et les faces qui montent au sommet. Combien y a-t-il de faces en tout ?','Compter les arêtes et les sommets en distinguant la base et la pointe.','Expliquer comment reproduire ce modèle avec des faces découpées.'],
 [('Compter aussi la base','Ajouter les faces triangulaires qui montent.','La base est un triangle. Trois autres triangles se rejoignent au sommet opposé à la base. Cela donne quatre faces triangulaires.','La pyramide a quatre faces triangulaires.'),
 ('Séparer base et pointe','Compter d’abord autour de la base.','La base a trois arêtes et trois sommets. Trois arêtes montent vers la pointe ; celle-ci ajoute un sommet. On obtient six arêtes et quatre sommets.','Six arêtes et quatre sommets.'),
 ('Assembler les triangles','Faire correspondre les côtés du modèle.','On prépare quatre triangles adaptés au modèle. On garde un triangle pour la base, on fixe les trois autres sur ses côtés, puis on rapproche leurs pointes et on ferme les bords qui se rejoignent.','Un triangle de base et trois triangles autour ferment la pyramide.')],
 'La pyramide n’a pas seulement trois faces : son triangle de base compte aussi.',
 ['Une base et trois autres triangles : quatre faces.','Trois arêtes de base et trois montantes : six ; trois sommets de base et la pointe : quatre.','Assembler un triangle de base et trois triangles adaptés.'])
add(4909,'Entraînement - Compter les arêtes cachées',
 'Sur cette vue du cube, certaines arêtes sont en traits pleins et d’autres en pointillés. Le dessin est une représentation : le cube reste entier.',
 ['Que signifient les pointillés ?','Compter les arêtes en traits pleins, puis en pointillés. Quel total retrouve-t-on ?','Lina efface les pointillés et affirme que le cube a perdu trois arêtes. A-t-elle raison ? Justifier.'],
 [('Lire le code du dessin','Distinguer l’objet et sa représentation.','Les pointillés montrent les arêtes placées derrière les faces visibles. Elles existent même si elles sont cachées.','Les pointillés représentent des arêtes cachées.'),
 ('Réunir les deux groupes','Compter chaque segment une seule fois.','Cette vue montre neuf arêtes en traits pleins et trois en pointillés. Neuf et trois donnent douze.','Neuf visibles et trois cachées : douze arêtes.'),
 ('Raisonner sur le solide','Effacer un trait ne transforme pas l’objet.','Lina a changé le dessin, pas le cube. Les trois arêtes cachées existent toujours ; le cube conserve douze arêtes.','Non : le cube possède toujours douze arêtes.')],
 'Le nombre d’arêtes visibles dépend du point de vue. Le nombre total d’arêtes du solide ne change pas.',
 ['Arêtes cachées.','Neuf en traits pleins et trois en pointillés : douze.','Non ; seul le dessin a changé.'])
add(4910,'Entraînement - Prévoir puis plier deux assemblages',
 'A et B sont formés de carrés identiques. Reproduire chaque assemblage avec des carrés de 3 cm. Avant de découper, noter sa prévision ; ensuite, découper seulement le contour extérieur, marquer les plis et plier réellement.',
 ['Compter les carrés de A et de B. Cette information suffit-elle à choisir un patron ?','Prévoir lequel peut former un cube, puis vérifier par le pliage.','Expliquer ce qui empêche l’autre assemblage de fermer le cube.'],
 [('Contrôler le nombre','Un cube demande six faces carrées.','A contient six carrés et B aussi. Ce nombre est nécessaire, mais il faut encore vérifier leur disposition par pliage.','Six carrés chacun ; le nombre seul ne suffit pas.'),
 ('Tester le pliage','Garder les carrés reliés pendant le découpage.','On relève les carrés de A : ils peuvent se placer sur six faces différentes et fermer le cube. La bande B ne place pas ses carrés sur six faces différentes.','A est un patron du cube ; B ne l’est pas.'),
 ('Observer les recouvrements','Suivre la bande autour de quatre faces latérales.','Quatre carrés de B peuvent faire le tour du cube. Les deux suivants reviennent sur des faces déjà couvertes ; ils ne ferment pas le dessus et le dessous. Le vrai pliage permet de le constater.','La bande B se recouvre et laisse deux ouvertures.')],
 'Découper les carrés séparément ne permet pas de tester ce patron : il faut conserver leurs côtés communs.',
 ['Six carrés chacun ; disposition à vérifier.','A forme un cube ; B ne le ferme pas.','Deux carrés reviennent sur des faces déjà couvertes ; dessus et dessous restent ouverts.'])
add(4911,'Problème - Fabriquer une pyramide avec des tiges',
 'On veut reproduire la pyramide à base carrée avec des tiges adaptées et des boules de pâte. Les tiges représentent les arêtes, les boules les sommets.',
 ['Combien faut-il de tiges et de boules pour la base seule ?','Ajouter la pointe et les tiges qui y montent. Combien de tiges et de boules faut-il au total ?','Si l’on construit plutôt avec des faces découpées, quelles formes faut-il préparer et comment les réunir ?'],
 [('Construire la base','Observer le carré du bas.','Un carré possède quatre côtés et quatre sommets. On assemble quatre tiges avec quatre boules pour obtenir le cadre de base.','Base : quatre tiges et quatre boules.'),
 ('Ajouter la pointe','Relier chaque sommet de la base au sommet du haut.','On ajoute une boule pour la pointe et quatre tiges qui y montent. Quatre tiges et quatre tiges donnent huit ; quatre boules et une donnent cinq.','Squelette complet : huit tiges et cinq boules.'),
 ('Passer des arêtes aux faces','Compter les surfaces à fermer.','On prépare un carré de base et quatre triangles adaptés. Chaque triangle se fixe sur un côté du carré ; leurs pointes se rejoignent au même sommet. On ferme les bords correspondants.','Un carré et quatre triangles forment les cinq faces.')],
 'Les tiges servent aux arêtes, pas aux faces : cinq faces ne signifient pas cinq tiges.',
 ['Quatre tiges et quatre boules.','Huit tiges et cinq boules.','Un carré et quatre triangles adaptés, assemblés autour de la base.'])
add(4912,'Problème - Compléter un assemblage de cinq carrés',
 'L’assemblage comporte cinq carrés identiques. On cherche un patron complet de cube. Reproduire avec des carrés de 3 cm pour tester ensuite par pliage.',
 ['Pourquoi cet assemblage ne peut-il pas être un patron complet du cube ?','Proposer une place pour ajouter un sixième carré, attaché par un côté entier.','Vérifier sa proposition par pliage et décrire les contrôles pour conclure.'],
 [('Comparer aux faces du cube','Un carré doit fournir une face.','Le cube a six faces carrées. Avec cinq carrés, une face manque : le solide ne peut pas se fermer complètement.','Il manque un carré pour fournir la sixième face.'),
 ('Ajouter sans séparer','Chercher une disposition qui puisse se replier.','Une possibilité consiste à prolonger vers la droite la rangée de trois carrés en ajoutant un carré à son extrémité. On obtient l’assemblage montré en vert dans le corrigé. D’autres places doivent être testées de la même façon.','Un exemple : ajouter le sixième carré au bout droit de la rangée.'),
 ('Vérifier réellement','Ne pas conclure avec le seul nombre six.','On découpe le contour extérieur et on plie sur les côtés communs. Pour la proposition montrée, les six carrés ferment le cube : aucune face ne se recouvre et aucune ouverture ne reste.','La proposition du corrigé est un patron complet du cube.')],
 'Ajouter un sixième carré au hasard ne garantit pas un patron : il faut vérifier la disposition.',
 ['Le cube a six faces ; il en manque une.','Exemple : au bout droit de la rangée de trois carrés.','Découper puis plier ; six faces différentes, aucune ouverture.'])
add(4913,'Synthèse - Vérifier une affirmation sur les patrons',
 'Noé affirme : « Tout assemblage de six carrés identiques est un patron du cube. » Observer le rectangle de six carrés, le reproduire avec des carrés de 3 cm et prévoir le résultat avant de plier.',
 ['Le nombre et la forme des carrés conviennent-ils au cube ?','Tester le pliage de ce rectangle. Peut-il fermer un cube en gardant tous les côtés communs attachés ?','Répondre à Noé et donner les conditions à vérifier pour reconnaître un patron.'],
 [('Vérifier ce qui est nécessaire','Compter et comparer les carrés.','Le rectangle contient six carrés de même taille : le nombre et la forme conviennent aux six faces d’un cube.','Six carrés identiques : cette première condition est remplie.'),
 ('Observer la disposition','Découper seulement le contour, puis essayer de fermer.','À un croisement intérieur du rectangle, quatre carrés se touchent. Au coin d’un cube, seules trois faces se rejoignent. En conservant les côtés communs, ce rectangle ne se replie pas en cube sans se recouvrir ou se déformer. On le constate au pliage.','Ce rectangle de six carrés n’est pas un patron du cube.'),
 ('Corriger l’affirmation','Un exemple qui ne fonctionne pas suffit à réfuter « tout ».','Noé a tort : cet assemblage possède six carrés mais ne forme pas un cube. Il faut six carrés identiques, bien reliés et bien disposés pour fermer six faces différentes, sans trou ni superposition.','Le nombre six est nécessaire ; il faut aussi vérifier la disposition par pliage.')],
 'Un joli rectangle bien régulier peut être un mauvais patron : le résultat du pliage décide.',
 ['Oui : six carrés de même taille.','Non, le rectangle ne se replie pas correctement en cube.','Noé a tort ; vérifier nombre, forme, disposition et fermeture par pliage.'],'hard')
write('exercices.txt','\n'.join(EX));write('exercices_retires.txt','')
