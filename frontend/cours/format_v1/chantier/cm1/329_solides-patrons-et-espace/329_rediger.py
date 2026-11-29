from pathlib import Path
D=Path(__file__).resolve().parent
def doc(n,s):(D/n).write_text(s.strip()+'\n',encoding='utf8')
doc('cours_330.txt',r'''
Titre: Solides, patrons et espace

<!-- optitab:1 -->
::: objectifs
- Nommer et décrire les sept solides usuels, y compris en perspective.
- Fabriquer cube, pavé, pyramide et prisme droit en assemblant leurs faces.
- Reconnaître, compléter et construire un patron du cube.
- Compter des assemblages de cubes et coder des déplacements précis.
:::

## I. Des figures planes aux objets de l'espace

Une boîte, une balle ou un dé occupent une place dans l'espace. Pour les décrire, on parle de solides et de leurs surfaces.

::: definition Les solides usuels
Le **cube**, le **pavé**, la **pyramide** et le **prisme droit** ont uniquement des faces planes : ce sont des polyèdres. La **boule**, le **cylindre** et le **cône** ont une surface courbe. La boule n'a aucune face plane ; le cylindre a deux bases circulaires ; le cône en a une et possède une pointe.
:::

[IMAGE_1]

[IMAGE_2]

[IMAGE_3]

::: definition Faces, arêtes et sommets
Une **face** d'un polyèdre est une surface plane de son contour. Une **arête** est un segment commun à deux faces. Un **sommet** est une extrémité d'arêtes. Pour reconnaître ces éléments, les montrer sur une boîte ou sur un modèle, puis sur son dessin.
:::

::: attention Une perspective représente la réalité
Des arêtes et des faces peuvent être cachées. Les arêtes invisibles sont souvent en pointillés. Une face carrée peut sembler inclinée sur le dessin : elle reste un carré dans le solide réel. Ne pas mesurer les angles réels directement sur une perspective.
:::

## II. Décrire puis fabriquer

| Solide | Faces |
|---|---|
| Cube | 6 carrés identiques |
| Pavé | 6 rectangles, faces opposées superposables |
| Pyramide à base carrée | 1 carré et 4 triangles |
| Prisme droit à bases triangulaires | 2 triangles superposables et 3 rectangles |

| Solide | Arêtes | Sommets |
|---|---|---|
| Cube | 12 | 8 |
| Pavé | 12 | 8 |
| Pyramide à base carrée | 8 | 5 |
| Prisme droit à bases triangulaires | 9 | 6 |

::: definition Pyramide et prisme droit
Une **pyramide** a une base polygonale. Toutes ses autres faces sont des triangles réunis en un sommet commun, appelé sommet de la pyramide. La base peut être un triangle, un quadrilatère ou un autre polygone.

Un **prisme droit** a deux bases polygonales superposables et parallèles ; ses faces latérales sont des rectangles. Ses bases peuvent être triangulaires, quadrilatérales ou avoir davantage de côtés.
:::

::: propriete Le cube est un pavé particulier
Un carré est un rectangle particulier. Les faces du cube sont donc aussi des rectangles ; le cube est un pavé dont toutes les arêtes ont la même longueur.
:::

::: methode Préparer des faces compatibles
Pour un cube d'arête 2 cm, préparer six carrés de 2 cm de côté. Pour un pavé de 5 cm sur 3 cm sur 2 cm, préparer deux rectangles de 5 cm sur 3 cm, deux de 5 cm sur 2 cm et deux de 3 cm sur 2 cm.

Pour une pyramide, préparer la base et les triangles adaptés à chacun de ses côtés. Pour un prisme droit, préparer deux bases identiques et les rectangles qui les relient : les largeurs correspondent aux côtés des bases, et les longueurs communes à la longueur du prisme. Assembler les côtés correspondants avec du ruban adhésif ; contrôler que le solide se ferme sans trou ni chevauchement.
:::

## III. Le patron du cube

::: definition Un dessin qui se replie
Un **patron** est un dessin d'un seul tenant qui permet de reconstruire un solide en pliant le long des côtés communs. Un patron du cube comporte six carrés identiques, disposés pour fermer les six faces sans superposition.
:::

[IMAGE_4]

::: methode Vérifier un patron
Choisir une face comme fond, puis relever ses voisines et poursuivre le pliage. Vérifier que chaque carré occupe une face différente. Six carrés ne suffisent pas : une disposition peut laisser un trou ou rabattre deux carrés au même endroit. Découper une copie permet de lever le doute.

Pour construire le patron, utiliser un quadrillage, une règle graduée et une équerre. Les côtés communs doivent coïncider exactement. Garder le dessin d'un seul tenant et plier sur les côtés communs, sans les découper.
:::

::: propriete Faces opposées
Deux faces opposées se font face sans arête commune. Deux carrés voisins par un côté sur le patron deviennent deux faces voisines ; ils ne deviennent pas opposés. Pour trouver toutes les paires, suivre le pliage : leur position ne se lit pas avec une simple règle de distance sur la feuille.
:::

## IV. Compter les cubes, même cachés

::: methode Deux comptages possibles
Compter **étage par étage**, ou additionner les hauteurs des colonnes si elles sont connues. Une vue de dessus indique les emplacements occupés, pas nécessairement le nombre total de cubes. Les cubes cachés comptent aussi.
:::

[IMAGE_5]

::: exemple Des colonnes sans trou
Le modèle du cours a quatre colonnes, de hauteurs 1, 1, 2 et 1. Il contient $1+1+2+1=5$ cubes. Par étages : quatre cubes au sol et un au-dessus, donc $4+1=5$. Les deux méthodes donnent le même résultat. Pour les dessins de ce chapitre, les colonnes reposent au sol, sans trou et sans cube flottant.
:::

## V. Se repérer et se déplacer

::: notation Lire une adresse
Sur nos quadrillages, les colonnes portent des lettres de gauche à droite, les lignes des nombres qui augmentent vers le haut. B3 désigne la colonne B et la ligne 3. Sur un plan de ville, repérer aussi le nord et les lieux utiles avant de suivre un trajet.
:::

::: definition Les instructions
**Avancer** suit la direction du regard. **Reculer** va en sens contraire sans changer le regard. **Pivoter d'un quart de tour** à gauche ou à droite change l'orientation sans changer de place. **Faire demi-tour** inverse le regard, sans avancer.
:::

[IMAGE_6]

::: methode Exécuter ou coder
Noter le départ et l'orientation. Après chaque instruction, mettre à jour la place ou le regard, puis continuer. Pour coder un trajet dessiné, séparer les déplacements et les pivots. On peut utiliser A2 pour « avancer de deux cases », R1 pour « reculer d'une case », TG ou TD pour les quarts de tour et DT pour le demi-tour, à condition de donner la légende du code.
:::

::: exemple La droite du personnage
Un pion qui regarde vers le bas de la feuille et tourne à droite regarde ensuite vers la gauche de la feuille. Sa droite dépend de son orientation, pas de celle du lecteur. On peut tourner une petite flèche en carton pour suivre son regard.
:::

::: retenir
Décrire un solide avec ses faces, arêtes et sommets. Vérifier les patrons par pliage. Compter tous les cubes, y compris les cachés. Pour un déplacement, suivre à la fois la position et l'orientation.
:::
''')
doc('fiche_268.txt',r'''
Titre: Solides, patrons et espace

<!-- optitab:1 -->
::: retenir Reconnaître et décrire
Cube : 6 carrés, 12 arêtes, 8 sommets. Pavé : 6 rectangles, 12 arêtes, 8 sommets. Pyramide : une base polygonale et des triangles réunis au sommet. Prisme droit : deux bases superposables et parallèles, reliées par des rectangles. Boule : aucune face plane ; cylindre : deux bases circulaires ; cône : une base circulaire et une pointe.
:::

::: methode Fabriquer et plier
Assembler des faces de dimensions compatibles pour fermer le solide. Un patron de cube contient six carrés identiques, sans chevauchement après pliage. Deux faces opposées n'ont pas d'arête commune.
:::

[IMAGE_1]

::: methode Compter et se déplacer
Compter les cubes par étages ou par colonnes ; ne pas oublier les cachés. Pour un trajet, noter départ et regard. Avancer et reculer changent la place ; pivoter et faire demi-tour changent seulement le regard. La droite dépend de celui qui avance.
:::

::: attention
Une perspective déforme l'apparence des faces et peut cacher des arêtes. Six carrés assemblés ne forment pas toujours un patron de cube : tester le pliage.
:::
''')
EX=[]
def ex(oid,title,diff,s,qs,ans,err):
 st=[]
 for j,(h,m,ss,res) in enumerate(qs,1):
  st += [f'## Question {j} : {h}','','::: methode',m,':::','']
  for sh,body in ss:st+=['::: etape '+sh,body,':::','']
  st+=['::: resultat',res,':::','']
 EX.append(f'=== {title}\nId: {oid}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n'+s.strip()+'\n\nÉtapes:\n<!-- optitab:1 -->\n'+'\n'.join(st)+'\n::: attention Erreur fréquente\n'+err+'\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{j}. {a}' for j,a in enumerate(ans,1)))
ex(4542,'Découverte - Reconnaître sept solides','easy',r'''
Les sept modèles sont numérotés. Les dessins sont des représentations en perspective ; les arêtes cachées de certains modèles sont en pointillés.

[IMAGE_1]

[IMAGE_2]

[IMAGE_3]

1. Nommer les modèles 1 et 2 et justifier par la nature de leurs faces. Le premier appartient-il aussi à la famille du second ?
2. Nommer les modèles 3, 4 et 5. Pour chacun, préciser s'il possède une face plane et une surface courbe.
3. Nommer les modèles 6 et 7. Quel modèle a une seule base polygonale et des triangles réunis au sommet ? Lequel possède deux bases triangulaires superposables ?
''',[
('Décrire les faces','Comparer les surfaces réelles, pas seulement l’allure du dessin.',[('Modèles 1 et 2','1 : cube, avec six faces carrées identiques. 2 : pavé, avec six faces rectangulaires. Le cube est aussi un pavé particulier, car un carré est un rectangle particulier.\n\n[IMAGE_4]')],'1 cube ; 2 pavé ; le cube est aussi un pavé.'),
('Chercher les surfaces courbes','Une surface courbe ne se confond pas avec une face plane.',[('Modèles 3 à 5','3 : boule, sans face plane. 4 : cylindre, avec deux bases circulaires planes et une surface courbe. 5 : cône, avec une base circulaire plane, une surface courbe et une pointe.\n\n[IMAGE_5]')],'3 boule ; 4 cylindre ; 5 cône.'),
('Comparer les bases','Une pyramide et un prisme ne se décrivent pas de la même façon.',[('Modèles 6 et 7','6 : pyramide à base carrée ; quatre triangles latéraux se rejoignent au sommet. 7 : prisme droit à bases triangulaires ; deux triangles superposables et parallèles sont reliés par trois rectangles.\n\n[IMAGE_6]')],'6 pyramide ; 7 prisme droit à bases triangulaires.')],['1 cube, 2 pavé ; le cube est aussi un pavé.','3 boule ; 4 cylindre ; 5 cône.','6 pyramide à base carrée ; 7 prisme droit à bases triangulaires.'],'Ne pas appeler « triangle » une pyramide : le triangle est une figure plane, la pyramide un solide.')
ex(4543,'Découverte - Compter et fabriquer les éléments du cube','easy',r'''
On étudie un cube dont chaque arête mesure 3 cm. Observer sa perspective et, si possible, un modèle que l'on peut tourner.

[IMAGE_1]

1. Montrer sur le modèle une face, une arête et un sommet. Quelle est la forme réelle d'une face ?
2. Compter toutes les faces, arêtes et sommets, y compris les cachés. Expliquer un comptage organisé.
3. Préparer les pièces pour fabriquer ce cube en carton et les assembler avec du ruban adhésif. Si on fabriquait plutôt son squelette avec une baguette par arête, quelle longueur totale faudrait-il ?
''',[
('Distinguer surface, segment et point','Associer chaque mot à un type d’élément.',[('Vocabulaire','La face est une surface carrée. L’arête est un segment où deux faces se rejoignent. Le sommet est une extrémité d’arêtes. Une face semble parfois penchée en perspective, mais c’est bien un carré dans le modèle.')],'Une face carrée ; une arête segment ; un sommet point.'),
('Compter sans oublier le dessous','Organiser les éléments par groupes.',[('Inventaire','Faces : quatre autour, une dessus et une dessous, donc six. Arêtes : quatre en bas, quatre en haut et quatre qui les relient, donc douze. Sommets : quatre en bas et quatre en haut, donc huit.\n\n[IMAGE_2]')],'6 faces, 12 arêtes, 8 sommets.'),
('Passer des faces au solide','Toutes les faces et toutes les arêtes ont la même dimension.',[('Fabrication','Tracer puis découper six carrés de 3 cm de côté à la règle graduée et à l’équerre. Assembler quatre carrés autour d’un carré de fond avec du ruban ; relever les parois, puis poser le sixième carré en couvercle et fermer. Vérifier que les côtés se rejoignent sans trou.'),('Squelette',r'Il faut douze baguettes de 3 cm : $12\times3=36$ cm au total.')],'6 carrés de 3 cm ; squelette de 36 cm.')],['Face carrée, arête segment, sommet point.','6 faces, 12 arêtes, 8 sommets.','6 carrés de 3 cm ; 36 cm de baguettes.'],'Compter seulement les faces visibles d’une perspective ferait oublier le dessous et l’arrière.')
ex(4544,'Découverte - Préparer les six faces d’une boîte','easy',r'''
Une boîte fermée est un pavé de 4 cm de longueur, 3 cm de largeur et 2 cm de hauteur. On veut la fabriquer en assemblant des faces découpées séparément.

[IMAGE_1]

1. Donner la nature et le nombre de ses faces, de ses arêtes et de ses sommets. Les six faces sont-elles forcément toutes identiques ?
2. Lister toutes les pièces de carton nécessaires avec leurs dimensions. Expliquer pourquoi elles vont par paires.
3. Tracer et découper ces pièces, puis décrire leur assemblage pour fermer la boîte. Quel contrôle des côtés communs faut-il faire avant de coller ?
''',[
('Décrire un pavé','Les faces opposées sont superposables.',[('Inventaire','Le pavé possède six faces rectangulaires, douze arêtes et huit sommets. Ici, les trois dimensions sont différentes : les faces ne sont pas toutes identiques. Elles sont identiques deux à deux, face à face.')],'6 rectangles ; 12 arêtes ; 8 sommets.'),
('Associer les dimensions deux à deux','Chaque face utilise deux des trois dimensions du pavé.',[('Pièces','Préparer deux rectangles de 4 cm sur 3 cm, deux de 4 cm sur 2 cm, puis deux de 3 cm sur 2 cm. Chaque paire formera deux faces opposées.\n\n[IMAGE_2]')],'2 rectangles 4 × 3 cm, 2 de 4 × 2 cm et 2 de 3 × 2 cm.'),
('Vérifier avant de fermer','Deux côtés assemblés doivent avoir exactement la même longueur.',[('Montage','Utiliser un rectangle de 4 cm sur 3 cm comme fond. Fixer les deux parois de 4 cm sur 2 cm sur les côtés de 4 cm, puis les deux de 3 cm sur 2 cm sur les côtés de 3 cm. Relever les parois et joindre leurs côtés de 2 cm. Poser le second rectangle de 4 cm sur 3 cm comme couvercle. Les six faces ferment le pavé sans trou ni chevauchement.')],'Assembler par côtés égaux ; fermer avec la seconde face 4 × 3 cm.')],['6 faces rectangulaires, 12 arêtes, 8 sommets ; faces opposées identiques.','Deux pièces de chacune des dimensions 4 × 3, 4 × 2 et 3 × 2 cm.','Fond, quatre parois, couvercle ; vérifier les longueurs communes.'],'Six rectangles quelconques ne conviennent pas : leurs côtés doivent permettre le même assemblage fermé.')
ex(4545,'Entraînement - Décrire et assembler deux familles','medium',r'''
Le modèle 1 est une pyramide à base carrée. Le modèle 2 est un prisme droit à bases triangulaires.

[IMAGE_1]

1. Pour la pyramide, décrire la base et les faces latérales ; compter faces, arêtes et sommets.
2. Faire de même pour le prisme droit. Quelle différence essentielle distingue ses bases de celle de la pyramide ?
3. Fabriquer une pyramide avec un carré de 4 cm de côté et quatre triangles identiques, chacun de base 4 cm et de deux autres côtés de 5 cm. Expliquer comment construire les triangles et assembler les pièces.
4. Fabriquer un prisme droit avec deux triangles rectangles identiques de côtés 3 cm, 4 cm et 5 cm, et trois rectangles de longueur 6 cm. Quelles largeurs donner à ces rectangles ? Décrire l'assemblage.
''',[
('Séparer la base et les triangles','Les triangles latéraux se rejoignent tous au même sommet.',[('Pyramide','Une base carrée et quatre triangles donnent cinq faces. Quatre arêtes bordent la base et quatre montent vers le sommet : huit arêtes. Les quatre sommets de la base et le sommet supérieur donnent cinq sommets.')],'5 faces, 8 arêtes, 5 sommets.'),
('Repérer les deux bases','Un prisme possède deux bases superposables et parallèles.',[('Prisme','Deux triangles et trois rectangles donnent cinq faces. Les deux bases ont trois arêtes chacune ; trois autres relient leurs sommets correspondants : neuf arêtes. Trois sommets sur chaque base donnent six sommets. La pyramide a une seule base, tandis que le prisme en a deux.\n\n[IMAGE_2]')],'5 faces, 9 arêtes, 6 sommets ; deux bases triangulaires.'),
('Construire les faces de la pyramide','Les côtés de 4 cm rejoignent la base carrée.',[('Découpage','Tracer le carré de 4 cm de côté. Pour chaque triangle, tracer une base de 4 cm puis deux arcs de rayon 5 cm depuis ses extrémités ; leur intersection donne le troisième sommet. Découper quatre triangles identiques.'),('Montage','Fixer la base de chaque triangle sur un côté du carré. Relever les triangles et réunir leurs côtés de 5 cm au sommet, puis fixer au ruban adhésif.\n\n[IMAGE_3]')],'1 carré et 4 triangles adaptés ; pyramide fermée.'),
('Relier les deux triangles du prisme','Chaque côté de base reçoit un rectangle de largeur correspondante.',[('Pièces et montage','Construire deux triangles rectangles avec des côtés perpendiculaires de 3 cm et 4 cm ; leur troisième côté mesure 5 cm sur une construction soignée. Préparer les rectangles 6 cm sur 3 cm, 6 cm sur 4 cm et 6 cm sur 5 cm. Assembler ces trois rectangles en bande par leurs côtés de 6 cm, puis fermer autour des deux triangles en faisant correspondre les côtés de 3, 4 et 5 cm.\n\n[IMAGE_4]')],'Deux triangles identiques ; rectangles 6 × 3, 6 × 4 et 6 × 5 cm.')],['Pyramide : 1 carré, 4 triangles ; 5 faces, 8 arêtes, 5 sommets.','Prisme : 2 triangles, 3 rectangles ; 5 faces, 9 arêtes, 6 sommets.','Carré de 4 cm et quatre triangles de côtés 5, 5, 4 cm.','Deux triangles 3, 4, 5 cm ; rectangles 6 × 3, 6 × 4, 6 × 5 cm.'],'Une pyramide n’a pas deux bases ; un prisme ne se ferme pas avec des triangles latéraux réunis en une pointe.')
ex(4547,'Entraînement - Tester trois dispositions de six carrés','medium',r'''
Les trois dispositions contiennent chacune six carrés identiques, joints par des côtés. Les carrés d'un même dessin sont tous de même taille.

[IMAGE_1]

1. La présence de six carrés suffit-elle à garantir un patron du cube ? Que faut-il vérifier au pliage ?
2. Tester A, B et C avec une copie découpée, puis dire lesquels ferment un cube. Pour B, expliquer pourquoi le bloc de quatre carrés autour d'un point pose problème.
3. Choisir une disposition valable, la recopier sur quadrillage et fabriquer le cube. Pourquoi les côtés communs ne doivent-ils pas être découpés ?
''',[
('Vérifier la disposition','Chaque carré doit devenir une face différente.',[('Critère','Non. Il faut pouvoir fermer les six faces sans trou ni superposition. Le bon nombre de carrés est nécessaire, mais la disposition compte aussi.')],'Six carrés ne suffisent pas.'),
('Suivre les pliages','Tester chaque voisinage, pas seulement la silhouette.',[('Résultats','A et C sont des patrons. B n’en est pas un : il contient un bloc de quatre carrés réunis autour d’un même point. Quatre faces devraient alors se réunir au même sommet, tandis qu’un cube n’a que trois faces autour d’un sommet ; le pliage ne peut pas fermer ce cube correctement.\n\n[IMAGE_2]')],'A et C oui ; B non.'),
('Garder un dessin d’un seul tenant','Les côtés communs servent de charnières.',[('Fabrication','Recopier A ou C, découper seulement le contour extérieur, puis plier sur les côtés communs. Relever les faces et fermer avec du ruban adhésif. Couper les côtés communs séparerait les faces : on n’aurait plus le patron d’un seul tenant.')],'Découper le contour ; plier sur les côtés communs.')],['Non ; vérifier la fermeture sans superposition.','A et C oui ; B non.','Recopier un patron valable ; garder les côtés communs pour plier.'],'Deux carrés qui se touchent seulement par un sommet ne constituent pas une charnière de patron.')
ex(4549,'Entraînement - Compléter puis construire un patron','medium',r'''
Quatre carrés A-B-C-D forment une bande ; E est au-dessus de B. Deux places en pointillés sont proposées pour le carré F : P sous B, Q au-dessus de C. Il faut ajouter une seule face.

[IMAGE_1]

1. Combien de carrés sont déjà dessinés et combien en manque-t-il ? Tester séparément les placements P et Q.
2. Choisir une place qui ferme le cube et expliquer pourquoi l'autre ne convient pas. Quelle taille doit avoir F ?
3. Construire le patron complet sur quadrillage, en vraie grandeur pour un cube d'arête 3 cm. Nommer les instruments et fabriquer le cube pour contrôler.
''',[
('Tester une seule addition à la fois','Un cube possède six faces.',[('Nombre',r'Cinq carrés sont déjà présents. Il en manque $6-5=1$. Tester P, puis revenir aux cinq carrés avant de tester Q : ne pas ajouter les deux.')],'5 présents ; 1 à ajouter.'),
('Fermer sans faire chevaucher','Le carré ajouté doit occuper la sixième face libre.',[('Choix','P, sous B, convient. Q, au-dessus de C, crée un bloc de quatre carrés avec B, C et E ; le pliage ne forme pas un cube correct. F doit avoir le même côté que les cinq autres carrés.\n\n[IMAGE_2]')],'Placer F en P, sous B ; même taille.'),
('Tracer les vraies mesures','Le dessin à l’écran n’est pas un étalon en centimètres.',[('Construction','Avec la règle graduée et l’équerre, tracer quatre carrés de 3 cm en bande, puis un au-dessus et un au-dessous du deuxième. Contrôler les six carrés et l’alignement des côtés. Découper le contour, plier sur les côtés communs, puis fermer les faces au ruban adhésif.')],'Six carrés de côté 3 cm, en disposition complète A-B-C-D avec E et F autour de B.')],['5 carrés présents ; 1 manque ; tester P et Q séparément.','P convient, Q non ; F a la même taille.','Construire six carrés de 3 cm à la règle et à l’équerre, découper et plier.'],'Ajouter les deux candidats donnerait sept carrés : un cube n’a que six faces.')
ex(4548,'Problème - Retrouver les faces opposées d’un dé','hard',r'''
Sur ce patron, A-B-C-D forment une bande ; E est au-dessus de B, F au-dessous. A porte 1 point, B en porte 2 et E en porte 3. Pour ce dé, les nombres sur deux faces opposées doivent totaliser 7.

[IMAGE_1]

1. Découper une copie, la plier et donner les trois paires de faces opposées.
2. Compléter les nombres de points sur C, D et F, puis vérifier les trois sommes.
3. Deux faces voisines par un côté sur le patron peuvent-elles devenir opposées ? Expliquer et marquer les trois paires sur une copie pour vérifier le pliage.
''',[
('Relever les faces autour du fond','Suivre le pliage en gardant les lettres visibles.',[('Paires','A et C se font face ; B et D se font face ; E et F se font face. La bande A-B-C-D entoure le cube et E et F ferment ses deux autres côtés.')],'A-C ; B-D ; E-F.'),
('Compléter chaque paire à sept','Calculer le complément du nombre déjà donné.',[('Points',r'C est opposée à A : $7-1=6$. D est opposée à B : $7-2=5$. F est opposée à E : $7-3=4$.'),('Contrôle',r'$1+6=7$, $2+5=7$ et $3+4=7$.'+'\n\n[IMAGE_2]')],'C : 6 points ; D : 5 ; F : 4.'),
('Distinguer voisines et opposées','Des faces opposées n’ont aucune arête commune.',[('Vérification','Non. Un côté partagé sur le patron devient une arête commune sur le cube : ces deux faces restent voisines. Sur une copie, marquer chaque paire d’un même signe, puis plier pour vérifier que les signes se font face sans se toucher.')],'Voisines sur le patron : voisines sur le cube, pas opposées.')],['A-C ; B-D ; E-F.','C = 6 ; D = 5 ; F = 4 ; chaque somme vaut 7.','Non ; elles gardent une arête commune.'],'Ne pas décider des faces opposées en comptant simplement les carrés qui les séparent sur la feuille : suivre le pliage.')
ex(4550,'Problème - Compter un assemblage et ses vues','hard',r'''
Les colonnes reposent au sol, sans trou ni cube flottant. Le plan de hauteurs décrit toutes les colonnes : devant, de gauche à droite, 1, 2, 1 ; derrière, 2, 3, 0. Un zéro signifie un emplacement vide. La flèche indique le devant.

[IMAGE_1]

[IMAGE_2]

1. Compter les cubes par colonnes, puis par étages. Expliquer pourquoi un cube caché fait quand même partie du total.
2. Combien d'emplacements sont occupés en vue de dessus ? Quelles hauteurs donne la silhouette de face, de gauche à droite ? Attention aux colonnes de derrière.
3. On veut compléter l'assemblage en un grand cube de trois petits cubes de côté. Compter les cubes d'un étage complet, puis de trois étages ; combien faut-il ajouter ?
''',[
('Croiser deux comptages','Les hauteurs donnent le nombre de cubes dans chaque colonne.',[('Colonnes',r'Devant : $1+2+1=4$. Derrière : $2+3+0=5$. Total : $4+5=9$ cubes.'),('Étages',r'Cinq emplacements portent au moins un cube ; trois colonnes atteignent le deuxième étage ; une atteint le troisième. Donc $5+3+1=9$. Un cube caché reste un cube de la construction.'+'\n\n[IMAGE_3]')],'9 cubes au total.'),
('Changer de point de vue','De dessus, compter les colonnes ; de face, garder la plus grande hauteur par colonne du dessin.',[('Vues','De dessus, cinq emplacements sont occupés. De face, comparer chaque colonne de devant avec celle de derrière : 1 et 2 donnent une silhouette de hauteur 2 ; 2 et 3 donnent 3 ; 1 et 0 donnent 1.\n\n[IMAGE_4]')],'Dessus : 5 emplacements ; face : hauteurs 2, 3, 1.'),
('Compléter le grand cube','Compter des étages complets avant de soustraire.',[('Objectif',r'Un étage complet contient $3\times3=9$ petits cubes. Trois étages en contiennent $9\times3=27$. Les 9 cubes présents restent en place : il faut en ajouter $27-9=18$.')],'18 cubes à ajouter pour obtenir les 27 du grand cube.')],['9 cubes : 4 devant et 5 derrière, ou 5 + 3 + 1 par étages.','5 emplacements vus de dessus ; silhouette 2, 3, 1.','27 dans le grand cube ; 18 à ajouter.'],'Une perspective peut cacher une colonne de derrière ; utiliser aussi les données de hauteurs pour compter sans deviner.')
ex(4554,'Problème - Écrire le trajet du personnage','hard',r'''
Sur le petit plan de ville, les colonnes portent les lettres A à G et les lignes 1 à 6, en montant. Le nord est en haut. Le trajet bleu part de la mairie B2, vers le nord, et rejoint l'école D3. Une case de déplacement correspond à un intervalle entre deux positions voisines.

[IMAGE_1]

1. Décrire le trajet bleu avec les directions de la feuille : nord, sud, est ou ouest, et les distances.
2. Coder le même trajet avec « avancer » et « pivoter d'un quart de tour à droite ou à gauche », en suivant le regard du personnage. Donner son regard à l'arrivée.
3. À l'école, le personnage regarde vers l'ouest. Revenir à la mairie par le même trajet en commençant par reculer d'une case. Écrire la suite et préciser comment son regard change.
''',[
('Lire les tronçons successifs','Suivre le trajet depuis la mairie, pas depuis son autre extrémité.',[('Directions','De B2 à B5 : trois cases au nord. De B5 à E5 : trois à l’est. De E5 à E3 : deux au sud. De E3 à D3 : une à l’ouest.')],'Nord 3 ; est 3 ; sud 2 ; ouest 1.'),
('Actualiser le regard','Un pivot change le regard sans changer de case.',[('Programme','Avancer de 3 ; quart de tour à droite ; avancer de 3 ; quart de tour à droite ; avancer de 2 ; quart de tour à droite ; avancer de 1. Le regard passe du nord à l’est, puis au sud, puis à l’ouest.\n\n[IMAGE_2]')],'A3, TD, A3, TD, A2, TD, A1 ; regard vers l’ouest.'),
('Reculer sans pivoter','Reculer change la position, mais conserve la direction du regard.',[('Retour','De D3 en regardant l’ouest, reculer d’une case mène en E3, regard toujours vers l’ouest. Tourner à droite fait regarder le nord ; avancer de 2 mène en E5. Tourner à gauche vers l’ouest, avancer de 3 jusqu’en B5. Tourner à gauche vers le sud, avancer de 3 jusqu’en B2.')],'R1, TD, A2, TG, A3, TG, A3 ; retour B2, regard sud.')],['Nord 3, est 3, sud 2, ouest 1.','A3 TD A3 TD A2 TD A1 ; ouest.','R1 TD A2 TG A3 TG A3 ; B2, regard sud.'],'Quand le personnage regarde vers le bas, sa droite est la gauche de la feuille. Suivre le regard du personnage plutôt que la droite du lecteur.')
ex(4555,'Synthèse - Exécuter et prolonger un programme','hard',r'''
Sur ce quadrillage, les colonnes vont de A à G de gauche à droite et les lignes 1 à 6 de bas en haut. A suivi d'un nombre signifie avancer de ce nombre de cases : A2 fait avancer de deux cases. Les autres codes sont TG : quart de tour à gauche ; TD : quart de tour à droite ; DT : demi-tour ; R1 : reculer d'une case.

[IMAGE_1]

1. Partir de A1 ; se déplacer de deux cases vers la droite, puis de deux vers le haut. Donner les deux adresses successives.
2. Repartir de A1 en regardant vers la droite. Exécuter : A2, TG, A3, TD, A2, TD, A1. Tracer le trajet, donner l'adresse, le lieu atteint et le regard final.
3. À partir de cette arrivée, exécuter DT puis R1. Donner la nouvelle adresse et le regard. Pourquoi un demi-tour ne déplace-t-il pas le personnage ?
''',[
('Lire colonne puis ligne','Une direction donnée par la feuille ne dépend pas du regard.',[('Repérage','Deux cases à droite de A1 donnent C1. Puis deux cases vers le haut donnent C3. Les nombres des lignes augmentent en montant.')],'C1, puis C3.'),
('Suivre place et orientation','Noter l’état après chaque instruction.',[('Programme','A2 : C1, regard est. TG : regard nord. A3 : C4. TD : regard est. A2 : E4. TD : regard sud. A1 : E3. Le personnage atteint le musée, en E3, en regardant le sud.\n\n[IMAGE_2]')],'Musée en E3 ; regard sud.'),
('Distinguer pivot et déplacement','Un demi-tour inverse le regard ; reculer conserve ce nouveau regard.',[('Prolongement','Depuis E3, DT fait regarder le nord, sans changer de case. R1 fait ensuite aller d’une case vers le sud tout en regardant le nord : arrivée en E2. Le demi-tour seul ne contient aucune instruction d’avancée.')],'E2 ; regard nord.')],['C1, puis C3.','Musée en E3 ; regard vers le sud.','Après DT puis R1 : E2, regard nord.'],'Après un demi-tour, « reculer » va en sens contraire du nouveau regard. Ne pas le remplacer automatiquement par « descendre » ou « monter ».')
doc('exercices.txt','\n\n===\n\n'.join(EX)+'\n\n===')
doc('exercices_retires.txt','''4546 — Description et fabrication du prisme droit intégrées dans 4545, en comparaison avec la pyramide.
4551 — Vues de dessus et de face intégrées dans 4550 avec hauteurs explicites et perspective cohérente.
4552 — Construction d’un patron en vraie grandeur intégrée dans 4549 ; fabrication du cube aussi dans 4543.
4553 — Complément d’un assemblage en grand cube intégré dans 4550.
4556 — Dé et compléments à sept intégrés dans 4548 avec les paires réellement obtenues par pliage.
''')
s=(D.parent/'328_symetrie-sur-quadrillage/328_capturer.mjs').read_text(encoding='utf8').replace("['4527', '4541']","['4542', '4555']")
(D/'329_capturer.mjs').write_text(s,encoding='utf8')
