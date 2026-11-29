from pathlib import Path
D=Path(__file__).resolve().parent
def doc(n,s):(D/n).write_text(s.strip()+'\n',encoding='utf8')
doc('cours_329.txt',r'''
Titre: Symétrie sur quadrillage

<!-- optitab:1 -->
::: objectifs
- Reconnaître un ou plusieurs axes de symétrie et vérifier par pliage.
- Construire le symétrique d'un point, d'un segment ou d'un triangle sur quadrillage.
- Compléter une figure sur papier quadrillé ou pointé.
- Contrôler les positions, les longueurs et les détails.
:::

## I. Plier pour faire coïncider

On plie une feuille pour découper un décor. Quand on la déplie, les deux parties se correspondent exactement : les contours, mais aussi les détails, se retrouvent de part et d'autre du pli.

::: definition Axe de symétrie
Une droite est un **axe de symétrie** d'une figure si le pliage suivant cette droite superpose exactement les deux parties de la figure. Tous les détails doivent coïncider. On peut vérifier sur une feuille pliable ou avec un calque retourné autour du pli.
:::

[IMAGE_1]

::: propriete Plusieurs axes sont possibles
Un carré a quatre axes : les deux droites passant par les milieux de côtés opposés et les deux diagonales. Un rectangle non carré en a deux : ses diagonales n'en sont pas. Un triangle équilatéral a trois axes. Une figure peut aussi n'avoir aucun axe.
:::

::: attention Deux parts égales ne suffisent pas
Une diagonale partage un rectangle en deux triangles de même forme. Pourtant, dans un rectangle non carré, plier suivant cette diagonale ne les superpose pas : des coins dépassent. Il faut le bon **pliage**, pas seulement deux morceaux de même aire.
:::

## II. Construire l'image d'un point

::: notation Le point image
Le symétrique de A se note **A′**, qui se lit « A prime ». A et A′ se correspondent par pliage.
:::

::: methode Avec un axe vertical
1. Repérer la ligne horizontale du point.
2. Compter les intervalles entre ce point et l'axe.
3. De l'autre côté, reporter le même nombre d'intervalles sur **la même ligne**.
4. Nommer le point image et contrôler par pliage.
:::

[IMAGE_2]

::: exemple De chaque côté du pli
Si A est à deux carreaux à gauche de l'axe, A′ est à deux carreaux à droite, sur la même ligne. Entre A et A′, il y a $2+2=4$ carreaux ; l'axe est au milieu de ce trajet.
:::

::: methode Avec un axe horizontal
Garder **la même colonne**. Compter verticalement jusqu'à l'axe, puis reporter cette distance de l'autre côté. Un point au-dessus a son image au-dessous ; un point au-dessous a son image au-dessus.
:::

[IMAGE_3]

::: propriete Un point sur l'axe
Un point situé sur le pli reste au même endroit : il est son propre symétrique. Son image ne doit pas être déplacée vers une autre ligne ou une autre colonne.
:::

## III. Construire un segment ou un triangle

::: methode Les sommets avant les traits
Construire l'image de chaque extrémité d'un segment, puis joindre les deux images. Pour un triangle, construire les images des trois sommets, puis les relier dans le même ordre. Au CM1, ces constructions se font sur quadrillage avec un axe horizontal ou vertical ne traversant pas le segment ou le triangle donné.
:::

::: propriete Ce que le pliage conserve
Un segment et son symétrique ont la même longueur. La symétrie conserve les formes et les angles : un angle droit reste droit. Refléter ne consiste pas à faire glisser toute la figure dans une même direction : son orientation se retourne.
:::

::: methode Trois contrôles
- Axe vertical : chaque sommet et son image sont sur la même ligne.
- Axe horizontal : ils sont dans la même colonne.
- Dans les deux cas : même distance de part et d'autre de l'axe ; vérifier ensuite les segments et la superposition par pliage.
:::

## IV. Compléter un dessin

::: methode Sur quadrillage ou papier pointé
Repérer les sommets et les détails du demi-dessin. Compter les intervalles, pas les traits ni les points. Construire les correspondants un par un, puis relier dans le même ordre. Les points sur l'axe restent fixes ; le trait du pli ne s'ajoute pas forcément au contour.
:::

[IMAGE_4]

Sur papier pointé, les points remplacent les intersections du quadrillage. Un intervalle est l'espace entre deux points voisins d'une ligne ou d'une colonne. Pour une case colorée, recopier aussi sa position par rapport au pli : la première case à gauche correspond à la première à droite.

::: methode Deux axes
Compléter d'abord suivant un axe. Refléter ensuite **tout le résultat** suivant l'autre axe. Refléter seulement le motif initial laisserait un quart manquant. À la fin, les deux pliages doivent fonctionner.
:::

::: retenir
Axe vertical : même ligne. Axe horizontal : même colonne. Même distance de part et d'autre ; points du pli fixes. Placer les sommets avant de relier, recopier les détails, puis vérifier par pliage.
:::
''')
doc('fiche_267.txt',r'''
Titre: Symétrie sur quadrillage

<!-- optitab:1 -->
::: definition Le test du pliage
Un axe de symétrie superpose exactement les deux parties par pliage, détails compris. Partager en deux aires égales ne suffit pas. Carré : 4 axes ; rectangle non carré : 2 ; triangle équilatéral : 3.
:::

::: methode Placer les images
**Axe vertical : même ligne. Axe horizontal : même colonne.** Compter jusqu'à l'axe et reporter la même distance de l'autre côté. A′ se lit « A prime ».
:::

[IMAGE_1]

::: propriete À conserver
Un point du pli reste au même endroit. Les longueurs et les angles sont conservés. Construire les images des sommets avant de relier et vérifier par pliage. Sur papier pointé aussi, compter les intervalles.
:::

::: attention
Être de l'autre côté ne suffit pas : contrôler ligne ou colonne et distance. Avec deux axes, refléter d'abord le motif selon l'un, puis tout le résultat selon l'autre.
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
ex(4527,'Découverte - Tester le pli et les détails','easy',r'''
Chaque dessin porte une droite verticale en pointillés. Le dessin 1 est un rectangle avec un pli au milieu ; le dessin 2 est un rectangle avec un pli décalé ; le dessin 3 a le même contour que le 1, mais un point noir intérieur sans point correspondant de l'autre côté.

[IMAGE_1]

1. Pour chaque dessin, la droite est-elle un axe de symétrie de tout le dessin ? Justifier en imaginant le pliage.
2. Recopier les trois dessins sur papier ou sur calque et vérifier par pliage. Que devient le point noir du dessin 3 ?
3. Dans un rectangle non carré, une diagonale partage le rectangle en deux triangles de même forme. Est-ce pour autant un axe ? Expliquer ce qui doit se superposer.
''',[
('Examiner tout le dessin','Les contours et les détails doivent coïncider.',[('Trois tests','1 : oui, les bords se superposent. 2 : non, une bande dépasse car le pli n’est pas au milieu. 3 : non pour le dessin entier : le contour convient, mais le point noir n’a pas son correspondant.')],'1 oui ; 2 non ; 3 non.'),
('Vérifier en pliant','Le calque permet de voir simultanément les deux parties.',[('Point intérieur','Le point noir se reporte de l’autre côté à la même distance du pli et à la même hauteur. Or aucun point noir n’est dessiné à cet endroit dans le modèle 3 : les détails ne coïncident pas.\n\n[IMAGE_2]')],'Le point noir arrive sur un emplacement vide.'),
('Distinguer même forme et bon pliage','Le pli doit lui-même provoquer la superposition.',[('Diagonale','Non. Même si les deux triangles sont de même forme, le pliage selon la diagonale d’un rectangle non carré ne les superpose pas exactement : certains coins dépassent. Deux aires égales ne suffisent pas.')],'La diagonale du rectangle non carré n’est pas un axe.')],['1 oui ; 2 non ; 3 non.','Le point noir n’a pas de correspondant.','Non : le pliage doit superposer exactement tout le dessin.'],'Oublier un détail intérieur peut conduire à attribuer un axe au dessin entier alors que seul son contour est symétrique.')
ex(4528,'Découverte - Reconnaître plusieurs axes','easy',r'''
Les figures sont un carré, un rectangle non carré et un triangle équilatéral. Aucun axe n'est encore tracé. On cherche ici à reconnaître les plis possibles, y compris ceux qui sont inclinés.

[IMAGE_1]

1. Chercher tous les axes du carré. Les décrire et vérifier les plis sur une copie.
2. Faire de même pour le rectangle non carré. Pourquoi ses diagonales ne conviennent-elles pas ?
3. Combien d'axes possède le triangle équilatéral ? Décrire où passe chacun. Une figure a-t-elle forcément au plus un axe ?
''',[
('Tester les plis du carré','Chercher les superpositions, pas seulement les droites verticales.',[('Quatre axes','Le carré a deux axes passant par les milieux de côtés opposés, puis ses deux diagonales. Chaque pliage superpose exactement les côtés correspondants.')],'Le carré a 4 axes.'),
('Comparer avec le rectangle','Ses deux dimensions différentes empêchent certains pliages.',[('Deux axes','Le rectangle non carré a deux axes, passant par les milieux de côtés opposés. Ses diagonales feraient se rabattre une longueur sur une largeur différente : elles ne sont pas des axes.')],'Le rectangle non carré a 2 axes.'),
('Chercher les trois sommets','Dans un triangle équilatéral, les trois côtés jouent le même rôle.',[('Trois axes','Chaque axe passe par un sommet et par le milieu du côté opposé. Il y en a trois. Le carré et le triangle montrent qu’une figure peut avoir plusieurs axes.\n\n[IMAGE_2]')],'Le triangle équilatéral a 3 axes ; plusieurs axes sont possibles.')],['4 axes : deux plis par les milieux et deux diagonales.','2 axes par les milieux ; aucune diagonale.','3 axes, de chaque sommet au milieu du côté opposé.'],'Pour les axes inclinés, il s’agit de reconnaître et vérifier un pli ; les constructions de symétriques sur quadrillage qui suivent utilisent des axes horizontaux ou verticaux.')
ex(4530,'Découverte - Placer trois images et garder le point du pli','easy',r'''
L'axe est vertical. A est à 3 carreaux à gauche du pli ; B à 1 carreau à gauche ; C est sur le pli. Repérer aussi leurs lignes horizontales sur le modèle.

[IMAGE_1]

1. Recopier le quadrillage et construire A′, B′ et C′. Expliquer la ligne et la distance choisies pour chacun.
2. Donner les distances de A à A′ et de B à B′ en carreaux. Pourquoi C′ reste-t-il au même endroit ?
3. Un élève place A′ à 3 carreaux à droite, mais une ligne plus haut que A. Son point convient-il ? Expliquer puis vérifier les trois images par pliage.
''',[
('Garder les lignes','Un axe vertical impose une correspondance horizontale.',[('Images','A′ : 3 carreaux à droite sur la ligne de A. B′ : 1 carreau à droite sur la ligne de B. C′ est C, sur le pli.\n\n[IMAGE_2]')],'A′ à 3 carreaux ; B′ à 1 ; C′ = C.'),
('Compter des deux côtés','Le trajet d’un point à son image passe par le pli.',[('Distances',r'$3+3=6$ carreaux entre A et A′ ; $1+1=2$ entre B et B′. C est sur l’axe : le pliage le laisse fixe.')],'AA′ : 6 carreaux ; BB′ : 2 ; C fixe.'),
('Contrôler les deux conditions','La bonne distance seule ne suffit pas.',[('Erreur de ligne','Non. A′ doit être sur la même ligne que A ; une ligne plus haut ne se superposerait pas à A lors du pliage. Sur une copie, plier le long de l’axe et vérifier que chaque paire de points coïncide.')],'Même ligne et même distance au pli obligatoires.')],['A′ à 3 carreaux à droite ; B′ à 1 ; C′ = C.','6 carreaux ; 2 carreaux ; C reste fixe.','Non : A′ doit rester sur la ligne de A.'],'Ne pas déplacer un point de l’axe pour le mettre « de l’autre côté » : son symétrique est lui-même.')
ex(4532,'Entraînement - Refléter un segment sous un axe','medium',r'''
L'axe est horizontal et ne coupe pas [AB]. Sur le quadrillage, A est un carreau au-dessus du pli et B trois carreaux au-dessus.

[IMAGE_1]

1. Recopier le modèle et placer A′ et B′. Quelle direction faut-il suivre pour compter ?
2. Tracer le segment image et vérifier par pliage. Est-il plus court que [AB] ?
3. Donner AA′ et BB′ en carreaux. Un élève garde la même ligne au lieu de la même colonne : quelle règle a-t-il confondue ?
''',[
('Compter verticalement','Avec un axe horizontal, garder la colonne de chaque point.',[('Extrémités','A′ est un carreau au-dessous, dans la colonne de A. B′ est trois carreaux au-dessous, dans la colonne de B. Compter perpendiculairement au pli, donc verticalement.')],'A′ à 1 carreau au-dessous ; B′ à 3, dans les mêmes colonnes.'),
('Joindre les deux images','Un segment image relie les images de ses extrémités.',[('Tracé','Tracer [A′B′]. En pliant sur l’axe, A′ tombe sur A et B′ sur B : les segments se superposent. Leurs longueurs sont égales, même si leurs pentes semblent inversées.\n\n[IMAGE_2]')],'[A′B′] ; même longueur que [AB].'),
('Doubler les distances au pli','Le pli est entre chaque point et son image.',[('Écarts',r'$1+1=2$ carreaux pour AA′ et $3+3=6$ pour BB′. Garder la même ligne est la règle d’un axe vertical ; ici l’axe est horizontal, il faut garder la colonne.')],'AA′ : 2 carreaux ; BB′ : 6 ; même colonne.')],['1 et 3 carreaux au-dessous, dans les mêmes colonnes.','Joindre A′ à B′ ; même longueur.','AA′ = 2 carreaux ; BB′ = 6 ; confusion avec un axe vertical.'],'Relier les points avant de contrôler leurs colonnes risque de produire un segment de bonne longueur mais mal placé.')
ex(4531,'Entraînement - Compléter le contour et la fenêtre','medium',r'''
Une moitié de maison est dessinée à gauche d'un axe vertical. Le toit et le bas de la façade rejoignent l'axe ; une fenêtre est dessinée dans la moitié gauche. Reproduire le modèle sur quadrillage.

[IMAGE_1]

1. Placer les images des sommets du toit et du mur. Quels points du contour restent fixes ?
2. Compléter le contour et la fenêtre. Faut-il ajouter un trait vertical au milieu de la maison parce que l'axe y passe ?
3. Donner la largeur totale du mur et celle du toit en carreaux, puis expliquer deux contrôles du résultat.
''',[
('Traiter chaque sommet','Même ligne et même distance à droite.',[('Placement','Le coin du toit à 4 carreaux à gauche va à 4 carreaux à droite sur sa ligne. Les deux coins du mur à 3 carreaux à gauche vont à 3 carreaux à droite. Le sommet du toit et le point du bas sur l’axe restent fixes.')],'Sommets à 4 et 3 carreaux à droite ; points du pli fixes.'),
('Reproduire aussi les détails','Le contour et les détails doivent se superposer.',[('Complément','Relier les sommets dans le même ordre et reproduire les quatre coins de la fenêtre à droite. L’axe sert de repère ; ne pas transformer le pli en un trait du contour absent du modèle.\n\n[IMAGE_2]')],'Demi-contour et fenêtre ajoutés à droite.'),
('Vérifier dimensions et pliage','Additionner les deux demi-largeurs.',[('Largeurs',r'Mur : $3+3=6$ carreaux. Toit : $4+4=8$ carreaux. Vérifier les distances de chaque paire au pli, puis plier : toit, murs et fenêtres doivent coïncider.')],'Mur 6 carreaux ; toit 8 ; contrôler positions et pliage.')],['Coins du toit à 4 carreaux et du mur à 3 ; points du pli fixes.','Compléter aussi la fenêtre ; le pli n’est pas un trait du contour.','Mur 6 carreaux ; toit 8 carreaux.'],'Compléter seulement la silhouette en oubliant la fenêtre ne rend pas tout le dessin symétrique.')
ex(4533,'Entraînement - Compléter sur papier pointé','medium',r'''
Un demi-motif est dessiné sur papier pointé au-dessus d'un axe horizontal. Le contour suit S-P-Q-T : S et T sont sur le pli ; P est deux intervalles au-dessus, Q un intervalle au-dessus. Un point noir est placé dans le motif.

[IMAGE_1]

1. Reproduire le réseau de points et placer P′ et Q′. Où restent S′ et T′ ?
2. Compléter le motif et le point noir. Dans quel ordre relier les points images ?
3. Entre P et P′, combien y a-t-il d'intervalles ? Combien de points alignés délimitent ce trajet, extrémités comprises ? Vérifier par pliage.
''',[
('Utiliser les colonnes de points','Sur papier pointé aussi, on compte les espaces.',[('Images','Placer P′ deux intervalles au-dessous du pli, dans la colonne de P ; Q′ un intervalle au-dessous, dans la colonne de Q. S′ = S et T′ = T, car ces points sont sur l’axe.')],'P′ à 2 intervalles au-dessous ; Q′ à 1 ; S et T fixes.'),
('Relier dans le même ordre','Les sommets correspondants gardent leurs voisins.',[('Contour et détail','Tracer S-P′-Q′-T. Le point noir est un intervalle au-dessus du pli : ajouter son image un intervalle au-dessous dans sa colonne. Le dessin complet doit se superposer par pliage.\n\n[IMAGE_2]')],'Contour inférieur et point intérieur ajoutés.'),
('Distinguer points et espaces','Le nombre de points est un de plus que le nombre d’intervalles.',[('Comptage',r'$2+2=4$ intervalles de P à P′, délimités par $4+1=5$ points alignés. Plier sur l’axe pour vérifier toutes les superpositions.')],'4 intervalles ; 5 points alignés.')],['P′ à 2 intervalles et Q′ à 1 au-dessous ; S et T fixes.','Relier S-P′-Q′-T ; refléter le point noir.','4 intervalles, donc 5 points.'],'Compter les points à la place des espaces décale la construction d’un intervalle.')
ex(4535,'Problème - Corriger un sommet mal placé','hard',r'''
À gauche de l'axe vertical, le triangle ABC est donné. À droite, Léa a proposé A′, B′ et un candidat X pour l'image de C. Les lignes du quadrillage permettent de contrôler ses placements.

[IMAGE_1]

1. Contrôler A′ et B′, puis X : même ligne et même distance au pli sont-elles respectées ?
2. Corriger le sommet erroné, le nommer C′ et reconstruire le triangle image. De combien d'intervalles faut-il déplacer X ?
3. Vérifier la construction par pliage. La seule égalité des longueurs d'un triangle et de sa copie suffirait-elle à prouver qu'ils sont symétriques par rapport à cet axe ?
''',[
('Comparer point par point','Deux conditions sont à vérifier pour chaque paire.',[('Diagnostic','A est à 4 carreaux à gauche et A′ à 4 à droite sur la même ligne : correct. B et B′ sont chacun à 1 carreau sur leur ligne : correct. C est à 2 carreaux à gauche ; X est sur la bonne ligne mais à seulement 1 carreau à droite : incorrect.')],'A′ et B′ corrects ; X trop près du pli.'),
('Conserver la ligne et rectifier la distance','L’image de C doit être à 2 carreaux du pli.',[('Correction','Placer C′ un intervalle à droite de X, donc à 2 carreaux à droite de l’axe sur la ligne de C. Tracer [A′B′], [B′C′] et [C′A′].\n\n[IMAGE_2]')],'C′ à 2 carreaux à droite ; déplacer X d’un intervalle à droite.'),
('Vérifier la position et la forme','Un triangle de même forme peut être placé ailleurs.',[('Pliage','Plier sur l’axe : A et A′, B et B′, C et C′ doivent coïncider, puis les côtés aussi. Une copie de même longueur déplacée ailleurs ne satisferait pas forcément ces positions : l’égalité des longueurs seule ne suffit pas.')],'Le pliage valide le triangle ; les longueurs seules ne suffisent pas.')],['A′ et B′ corrects ; X incorrect.','C′ un intervalle à droite de X.','Vérifier les correspondances par pliage ; mêmes longueurs seules insuffisantes.'],'Vérifier seulement qu’un point est à droite de l’axe oublie la distance exacte au pli.')
ex(4537,'Problème - Refléter des cases sans décaler le motif','hard',r'''
À gauche d'un axe vertical, six cases sont colorées. L'axe suit une ligne du quadrillage. Il ne faut pas déplacer le motif au hasard à droite : chaque case doit retrouver sa correspondante.

[IMAGE_1]

1. Reproduire puis colorier les cases manquantes pour obtenir un dessin symétrique.
2. Expliquer la correspondance d'une case qui touche l'axe et de la case la plus éloignée de l'axe dans la ligne du bas.
3. Combien de cases ajoute-t-on et combien y en a-t-il à la fin ? Pourquoi ajouter six cases n'importe où ne suffirait-il pas ?
''',[
('Refléter chaque position','Associer les cases deux par deux sur chaque ligne.',[('Coloriage','Reporter les deux cases de la ligne du haut, celle du milieu et les trois du bas, à mêmes rangs de l’autre côté. La première case à gauche devient la première à droite, la deuxième devient la deuxième, et ainsi de suite.\n\n[IMAGE_2]')],'Six cases vertes complètent exactement le motif.'),
('Compter à partir du pli','Les cases proches du pli restent les plus proches.',[('Deux exemples','Une case qui touche l’axe correspond à la case de l’autre côté qui le touche aussi. La case du bas la plus éloignée est la quatrième à gauche du pli : elle devient la quatrième à droite, sur la même ligne.')],'Case contre le pli vers case contre le pli ; quatrième vers quatrième.'),
('Dénombrer après avoir placé','Le nombre de cases ne suffit pas à garantir la symétrie.',[('Total',r'On ajoute $2+1+3=6$ cases. Le motif complet en contient $6+6=12$. Six cases mal placées auraient le bon total, mais ne se superposeraient pas aux cases initiales par pliage.')],'6 cases ajoutées ; 12 au total ; positions indispensables.')],['Colorier les six correspondantes.','Première case vers première ; quatrième du bas vers quatrième.','6 ajoutées ; 12 au total.'],'Pour les cases, compter leur rang depuis le pli ; ne pas recopier l’ordre de gauche à droite comme par simple glissement.')
ex(4538,'Problème - Compléter suivant deux axes','hard',r'''
Un motif à cinq sommets est dessiné entièrement dans le quart supérieur droit. Deux axes perpendiculaires sont tracés. Le motif ne touche aucun axe. On veut que le dessin complet admette ces deux axes de symétrie.

[IMAGE_1]

1. Reproduire le modèle et compléter d'abord suivant l'axe vertical. Dans quel quart apparaît le nouveau motif ?
2. Compléter ensuite suivant l'axe horizontal en prenant tout le dessin obtenu à la question 1. Quels motifs faut-il encore ajouter ?
3. Combien de motifs et de sommets y a-t-il à la fin ? Expliquer pourquoi refléter seulement le motif initial une fois vers la gauche et une fois vers le bas ne suffit pas.
''',[
('Appliquer le premier pli','L’axe vertical garde chaque ligne.',[('Moitié supérieure','Construire les images des cinq sommets à gauche, puis les relier dans le même ordre. Un motif identique retourné apparaît dans le quart supérieur gauche.')],'Deux motifs dans la moitié supérieure.'),
('Refléter tout le résultat','Le second pli agit sur les deux motifs déjà présents.',[('Moitié inférieure','Construire les images des dix sommets vers le bas, dans leurs colonnes. Ajouter un motif dans le quart inférieur droit et un dans le quart inférieur gauche.\n\n[IMAGE_2]')],'Deux motifs ajoutés en bas.'),
('Vérifier les deux symétries','Aucun sommet n’est partagé sur les axes.',[('Comptage',r'On obtient quatre motifs, chacun avec cinq sommets : $4\times5=20$ sommets. Refléter seulement l’initial à gauche et en bas ne produirait que trois motifs : le quart inférieur gauche manquerait. Les deux pliages doivent fonctionner.')],'4 motifs ; 20 sommets ; les quatre quarts sont nécessaires.')],['Ajouter le motif en haut à gauche.','Ajouter les deux motifs du bas.','4 motifs ; 20 sommets.'],'Après le premier pli, oublier de refléter le motif nouvellement ajouté laisse un quart incomplet.')
ex(4541,'Synthèse - Construire et contrôler un triangle image','hard',r'''
Le triangle DEF est entièrement au-dessous d'un axe horizontal qui ne le coupe pas. D et E sont un carreau au-dessous du pli ; F trois carreaux au-dessous. [DE] est horizontal et mesure quatre carreaux.

[IMAGE_1]

1. Reproduire le quadrillage puis construire D′, E′ et F′. Pour chaque sommet, préciser la colonne et la distance au pli.
2. Construire le triangle image, puis expliquer la vérification par pliage. Un point posé sur l'axe, s'il y en avait un, faudrait-il le déplacer ?
3. Donner D′E′ sans mesurer. Un élève remonte chaque sommet de deux carreaux pour faire une copie : pourquoi cela fonctionne-t-il pour D et E mais pas pour F ?
''',[
('Placer les trois correspondants','Axe horizontal : même colonne pour chaque paire.',[('Images','D′ et E′ se placent un carreau au-dessus du pli, chacun dans sa colonne. F′ se place trois carreaux au-dessus, dans la colonne de F.')],'D′ et E′ à 1 carreau au-dessus ; F′ à 3.'),
('Relier et plier','Les trois sommets doivent tomber sur leurs correspondants.',[('Triangle','Tracer [D′E′], [E′F′] et [F′D′]. En pliant sur l’axe, chaque sommet image doit rejoindre son sommet initial et les côtés doivent se superposer. Un point sur le pli resterait au même endroit.\n\n[IMAGE_2]')],'Triangle D′E′F′ construit ; points du pli fixes.'),
('Utiliser la conservation des longueurs','La hauteur à reporter dépend de chaque sommet.',[('Longueur et erreur',r'D′E′ mesure 4 carreaux, comme DE. Pour D et E, remonter de $1+1=2$ carreaux rejoint les images. Pour F, il faut remonter de $3+3=6$ carreaux ; deux ne suffisent pas. Un glissement commun ne remplace pas la symétrie.')],'D′E′ : 4 carreaux ; F doit remonter de 6 carreaux, pas de 2.')],['D′ et E′ à 1 carreau au-dessus ; F′ à 3, dans les mêmes colonnes.','Relier les images et vérifier par pliage ; point du pli fixe.','4 carreaux ; F doit remonter de 6 carreaux.'],'Faire glisser tout le triangle d’un même déplacement conserve sa forme, mais ne réalise pas forcément le pliage demandé.')
doc('exercices.txt','\n\n===\n\n'.join(EX)+'\n\n===')
doc('exercices_retires.txt','''4529 — Pli décalé intégré au diagnostic visuel 4527.
4534 — Lettres dépendantes du dessin et de la police ; reconnaissance des axes travaillée sur des figures explicitement dessinées dans 4527 et 4528.
4536 — Point sur l’axe intégré dans 4530 ; extrémités fixes réinvesties dans 4531 et 4533.
4539 — Conservation des longueurs et distances travaillée dans 4532 et la synthèse 4541.
4540 — Demi-bateau redondant avec la maison ; détails à refléter travaillés dans 4531 et motif sur papier pointé dans 4533.
''')
s=(D.parent/'327_triangles-et-quadrilateres/327_capturer.mjs').read_text(encoding='utf8').replace("['4512', '4522']","['4527', '4541']")
(D/'328_capturer.mjs').write_text(s,encoding='utf8')
