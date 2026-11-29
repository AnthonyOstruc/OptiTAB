from pathlib import Path
D=Path(__file__).resolve().parent
def doc(name,s): (D/name).write_text(s.strip()+'\n',encoding='utf8')
doc('cours_323.txt',r'''
Titre: Longueurs et périmètres

<!-- optitab:1 -->
::: objectifs
- Choisir une unité et estimer une longueur.
- Mesurer, convertir et comparer des longueurs.
- Comprendre le périmètre et suivre tous les côtés.
- Reporter des longueurs au compas et résoudre des problèmes de contour.
:::

## I. Des unités et des repères

Pour mesurer un crayon, les centimètres sont pratiques ; pour un trajet entre deux villages, les kilomètres le sont davantage. Une estimation prépare la mesure : on cherche un ordre de grandeur, pas une valeur exacte.

::: exemple Des repères à observer
Un doigt a une largeur de l'ordre du centimètre ; une porte a une hauteur de l'ordre de deux mètres. Une épaisseur fine peut se mesurer en millimètres. Ces repères varient : on peut les vérifier sur des objets proches de soi.
:::

::: propriete Les unités de longueur
| Nom | Symbole | Relation avec le mètre |
|---|---|---|
| kilomètre | km | 1 km = 1 000 m |
| hectomètre | hm | 1 hm = 100 m |
| décamètre | dam | 1 dam = 10 m |
| mètre | m | unité de référence |
| décimètre | dm | 1 m = 10 dm |
| centimètre | cm | 1 m = 100 cm |
| millimètre | mm | 1 m = 1 000 mm |
:::

[IMAGE_1]

Les préfixes indiquent les rapports : kilo signifie mille, hecto cent, déca dix, déci un dixième, centi un centième et milli un millième. Le symbole ne prend pas de s : 5 cm.

## II. Une même longueur, plusieurs écritures

::: methode Raisonner avec les unités
Citer une relation, puis décomposer. Ainsi, $2{,}35$ m, c'est 2 m et 35 cm : $200+35=235$ cm. Le nombre change avec l'unité, mais la longueur reste la même.
:::

[IMAGE_2]

::: exemple Dans les deux sens
Un hectomètre contient 100 mètres. $4{,}2$ hm, c'est 4 hm et deux dixièmes d'hectomètre : $400+20=420$ m. Inversement, 420 m, c'est $4{,}2$ hm.

37 cm, c'est $\frac{37}{100}$ m, soit $0{,}37$ m. 64 mm, c'est 6 cm et 4 mm, soit $6{,}4$ cm.
:::

::: exemple Des fractions de longueur
Un quart de mètre vaut 25 cm, car quatre morceaux de 25 cm forment 100 cm. Trois quarts de mètre valent $3\times25=75$ cm. Un demi-kilomètre vaut 500 m.
:::

Pour comparer ou calculer avec plusieurs longueurs, choisir une unité commune. Par exemple, $0{,}8$ m vaut 80 cm et dépasse 76 cm de 4 cm. De même, $6{,}2$ m et $0{,}25$ dam font $6{,}2+2{,}5=8{,}7$ m en tout.

## III. Mesurer avec une règle

::: methode Du départ à l'arrivée
Aligner la règle avec le segment. Si le départ est au zéro, lire la graduation d'arrivée. Si le zéro est décalé, calculer l'écart entre les deux lectures.
:::

[IMAGE_3]

Ici, les extrémités sont à 12 mm et 64 mm. La longueur vaut $64-12=52$ mm, soit $5{,}2$ cm.

::: attention Une image peut changer de taille
Sur téléphone, une figure peut être réduite ou agrandie : on ne mesure pas l'écran pour obtenir des centimètres réels. Utiliser les graduations indiquées, ou reproduire la construction sur papier lorsque la consigne le demande.
:::

## IV. Le périmètre : la longueur du contour

::: definition Faire le tour
Le périmètre d'une figure plane est la longueur de son contour. Pour un polygone, c'est la somme des longueurs de tous ses côtés, exprimées dans la même unité. Revenir au point de départ sans oublier de côté et sans en compter deux fois.
:::

[IMAGE_4]

Ce rectangle a deux côtés de 6 cm et deux de $2{,}5$ cm : $6+2{,}5+6+2{,}5=17$ cm. Les côtés opposés sont égaux : il suffit d'en mesurer deux différents. Pour un carré, une mesure suffit, puisque les quatre côtés sont égaux. On retrouve le calcul en suivant les côtés ; aucune formule n'est à apprendre par cœur ici.

::: methode Quand les longueurs ne sont pas écrites
Mesurer les côtés avec une règle graduée, noter les mesures et les additionner. Si une construction sur papier est demandée, mesurer la figure construite, avec soin et en précisant l'unité.
:::

## V. Comparer au compas et résoudre un problème

Deux contours ne se comparent pas à leur seule apparence. On peut reporter leurs côtés au compas sur une même droite.

::: methode Déplier le contour
1. Choisir un point de départ O sur une droite.
2. Prendre au compas la longueur d'un côté, sans changer l'ouverture pendant son report.
3. Reporter cette longueur à partir de O, puis la suivante à partir de l'arrivée précédente, toujours dans le même sens.
4. Pour l'autre figure, placer un départ O' juste sous O sur une seconde ligne parallèle. Les deux départs doivent être alignés verticalement. Comparer les arrivées : celle qui va le plus loin vers la droite correspond au plus grand périmètre.
:::

[IMAGE_5]

Dans cet exemple, les côtés du triangle sont 2 cm, $2{,}5$ cm et 3 cm : total $7{,}5$ cm. Ceux du rectangle sont $2{,}5$ cm, 1 cm, $2{,}5$ cm et 1 cm : total 7 cm. Le premier report va plus loin de $0{,}5$ cm.

::: exemple Retrouver un côté
Un rectangle a un périmètre de 18 cm et deux côtés de 5 cm. Ces deux côtés utilisent $5+5=10$ cm. Il reste $18-10=8$ cm pour les deux autres côtés égaux : chacun mesure 4 cm. Vérification : $5+4+5+4=18$ cm.
:::

::: attention Contour et intérieur
Le périmètre se mesure en mm, cm ou m, pas en carreaux de surface. Des figures différentes peuvent avoir le même périmètre. Pour clôturer un jardin, calculer le contour entier avant de retirer la largeur du portail.
:::

::: retenir
Estimer, mesurer ou lire les mesures, choisir une unité commune, puis calculer. Un périmètre fait le tour entier. Toujours écrire l'unité et vérifier que la réponse convient à la situation.
:::
''')
doc('fiche_261.txt',r'''
Titre: Longueurs et périmètres

<!-- optitab:1 -->
::: propriete Unités utiles
1 km = 1 000 m ; 1 hm = 100 m ; 1 dam = 10 m.

1 m = 10 dm = 100 cm = 1 000 mm ; 1 cm = 10 mm.

Entre deux unités voisines, on échange par dix. Un quart de mètre vaut 25 cm ; un demi-kilomètre vaut 500 m.
:::

::: methode Mesurer et convertir
Estimer avec un objet de référence. Citer la relation entre unités : $2{,}35$ m représente $200+35=235$ cm. Comparer et calculer dans la même unité. À la règle décalée, soustraire départ à arrivée.
:::

::: definition Périmètre
Longueur du contour : additionner tous les côtés une seule fois. Rectangle : les côtés opposés sont égaux ; carré : les quatre côtés sont égaux. Pour comparer au compas, reporter les côtés bout à bout sur deux lignes parallèles, avec les départs alignés verticalement.
:::

[IMAGE_1]

::: attention À vérifier
Ne pas confondre contour et intérieur. Une image à l'écran n'a pas nécessairement la taille réelle : lire les mesures ou construire sur papier. Dans un problème, préciser l'unité et tenir compte des ouvertures.
:::
''')
EX=[]
def ex(id,title,diff,statement,qs,answers,error):
 steps=[]
 for i,(t,m,ss,r) in enumerate(qs,1):
  steps+=['## Question '+str(i)+' : '+t,'','::: methode',m,':::','']
  for h,v in ss:steps+=['::: etape '+h,v,':::','']
  steps+=['::: resultat',r,':::','']
 EX.append(f'=== {title}\nId: {id}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n'+statement.strip()+'\n\nÉtapes:\n<!-- optitab:1 -->\n'+'\n'.join(steps)+'\n::: attention Erreur fréquente\n'+error+'\n:::\n\nSolution:\n<!-- optitab:1 -->\n'+'\n'.join(f'{i}. {a}' for i,a in enumerate(answers,1)))

ex(4437,'Découverte - Choisir une unité et un repère','easy',r'''
On prépare une boîte à outils pour mesurer. La frise rappelle les unités du plus grand au plus petit.

[IMAGE_1]

1. Choisir entre mm, cm, m et km pour une épaisseur de carton, la longueur d'un cahier, la hauteur d'une porte et un trajet entre deux villages.
2. Associer ces estimations : gomme, porte, trajet entre villages ; 2 m, 6 km, 5 cm. Expliquer pourquoi ce sont des estimations.
3. Que signifient kilo, hecto, déca, déci, centi et milli ? Compléter : 1 m = … dm = … cm = … mm, et 1 km = … m.
''',[
('Choisir une échelle','Penser à la taille de l’objet.', [('Des unités pratiques','Le carton est fin : mm. Le cahier se décrit en cm ; la porte en m ; le trajet en km.')],'Carton : mm ; cahier : cm ; porte : m ; trajet : km.'),
('Utiliser des références','Une estimation indique une taille vraisemblable, avant de mesurer.', [('Associer','Gomme : 5 cm ; porte : 2 m ; trajet : 6 km. Les objets et les trajets peuvent varier : ce ne sont pas des mesures exactes.')],'5 cm ; 2 m ; 6 km.'),
('Comprendre les préfixes','Relier chaque préfixe à une quantité de mètres.', [('Du plus grand au plus petit','Kilo : mille ; hecto : cent ; déca : dix ; déci : un dixième ; centi : un centième ; milli : un millième.\n\n[IMAGE_2]')],'1 m = 10 dm = 100 cm = 1 000 mm ; 1 km = 1 000 m.')],['mm ; cm ; m ; km.','Gomme : 5 cm ; porte : 2 m ; trajet : 6 km.','Kilo : mille ; hecto : cent ; déca : dix ; déci : dixième ; centi : centième ; milli : millième.'],'Une unité trop grande ou trop petite peut rendre la mesure peu pratique. Les symboles ne prennent pas de s.')

ex(4438,'Découverte - Mesurer avec une règle décalée','easy',r'''
Le segment rouge relie les graduations $1{,}3$ cm et $6{,}8$ cm. Chaque petit intervalle représente 1 mm. Utiliser les graduations dessinées, sans mesurer l'écran.

[IMAGE_1]

1. Calculer la longueur du segment en centimètres. Pourquoi ne mesure-t-il pas $6{,}8$ cm ?
2. Donner cette longueur en millimètres et vérifier en réunissant lecture du départ et longueur.
3. Sur papier, tracer un segment de même longueur avec une règle graduée. Expliquer où placer le zéro et quelle graduation viser.
''',[
('Chercher l’écart','Soustraire la lecture du départ à celle de l’arrivée.', [('Une différence',r'$6{,}8-1{,}3=5{,}5$ cm. La graduation 6,8 comprend aussi la portion entre zéro et 1,3.\n\n[IMAGE_2]'.replace(r'\n','\n'))],r'Longueur : $5{,}5$ cm.'),
('Changer d’unité et contrôler','Un centimètre contient dix millimètres.', [('Détailler',r'5 cm font 50 mm ; un demi-centimètre fait 5 mm : $50+5=55$ mm. Vérification : $1{,}3+5{,}5=6{,}8$.')],'55 mm.'),
('Construire sur papier','Le zéro doit être au départ du segment.', [('Tracer',r'Placer un point A au zéro, aligner la règle, marquer B à $5{,}5$ cm et relier A et B. Vérifier avec la règle : 5 cm et 5 mm.')],r'Un segment de $5{,}5$ cm, soit 55 mm.')],[r'$5{,}5$ cm.','55 mm ; 1,3 + 5,5 = 6,8.',r'Tracer du zéro à $5{,}5$ cm sur papier.'],'La graduation d’arrivée seule donne la longueur uniquement si le départ est au zéro.')

ex(4439,'Découverte - Convertir sans changer la longueur','easy',r'''
Une bande d'un mètre est partagée en quatre parts égales. Chaque part représente un quart de mètre.

[IMAGE_1]

1. Exprimer un quart et trois quarts de mètre en centimètres, puis un demi-kilomètre en mètres.
2. Convertir $12{,}3$ hm en m et 41 cm en m, en expliquant les unités.
3. Convertir 230 m en dam, $2{,}6$ m en dm et 72 mm en cm. Donner à chaque fois la relation utilisée.
''',[
('Partager une unité','Un mètre vaut 100 cm ; un kilomètre vaut 1 000 m.', [('Fractions',r'$100\div4=25$ cm pour un quart ; $3\times25=75$ cm pour trois quarts. La moitié de 1 000 m vaut 500 m.'+'\n\n[IMAGE_2]')],'25 cm ; 75 cm ; 500 m.'),
('Passer par le mètre','Décomposer avec les relations : 1 hm = 100 m et 1 m = 100 cm.', [('Deux sens',r'12 hm font 1 200 m ; trois dixièmes d’hectomètre font 30 m. Total : $1200+30=1230$ m. 41 cm représentent $\frac{41}{100}$ m, soit $0{,}41$ m.')],r'1 230 m ; $0{,}41$ m.'),
('Regrouper ou décomposer','Dire d’abord combien de petites unités font la grande.', [('Trois relations',r'1 dam = 10 m : 230 m font 23 dam. 1 m = 10 dm : 2 m font 20 dm et 6 dixièmes de mètre font 6 dm, soit 26 dm. 1 cm = 10 mm : 72 mm font 7 cm et 2 mm, soit $7{,}2$ cm.')],r'23 dam ; 26 dm ; $7{,}2$ cm.')],['25 cm ; 75 cm ; 500 m.',r'1 230 m ; $0{,}41$ m.',r'23 dam ; 26 dm ; $7{,}2$ cm.'],'La longueur est conservée. Le nombre peut devenir plus grand quand on choisit une unité plus petite.')

ex(4442,'Entraînement - Comparer et réunir des longueurs','medium',r'''
Quatre rubans portent les étiquettes A : $0{,}6$ m ; B : 58 cm ; C : $0{,}05$ dam ; D : $0{,}7$ m. Le dessin des étiquettes ne donne pas leur longueur.

[IMAGE_1]

1. Convertir les quatre longueurs en centimètres, puis les ranger de la plus courte à la plus longue.
2. Une autre réserve contient $8{,}4$ m et $0{,}36$ dam de ruban. Quelle longueur cela fait-il en tout, en mètres ?
3. Quel est l'écart entre les longueurs de ces deux rouleaux ? Vérifier en ajoutant cet écart au plus court.
''',[
('Choisir une unité commune','Passer en centimètres avant de comparer.', [('Quatre conversions',r'A : 60 cm ; B : 58 cm ; C : $0{,}5$ m, donc 50 cm ; D : 70 cm. Ainsi $50<58<60<70$.'+'\n\n[IMAGE_2]')],'Ordre : C, B, A, D.'),
('Additionner des mètres','Un décamètre vaut dix mètres.', [('Même unité',r'$0{,}36$ dam représente $3{,}6$ m. Total : $8{,}4+3{,}6=12$ m.')],'12 m.'),
('Trouver la différence','Retirer le plus petit nombre de mètres du plus grand.', [('Écart et contrôle',r'$8{,}4-3{,}6=4{,}8$ m. Vérification : $3{,}6+4{,}8=8{,}4$.')],r'$4{,}8$ m.')],['A : 60 cm ; B : 58 cm ; C : 50 cm ; D : 70 cm. Ordre C, B, A, D.','12 m.',r'$4{,}8$ m.'],'Comparer les nombres sans tenir compte des unités peut inverser l’ordre des longueurs.')

ex(4443,'Entraînement - Construire puis mesurer un contour','medium',r'''
Sur papier, tracer [AB] de 3 cm. En B, tracer avec l'équerre une perpendiculaire à (AB) et placer C à 4 cm de B. Relier A à C. Le croquis aide à construire ; il ne remplace pas la mesure sur papier.

[IMAGE_1]

1. Mesurer [AC] à la règle graduée sur la construction. Quelle longueur trouve-t-on environ ?
2. Mesurer ou utiliser les mesures de tous les côtés pour calculer le périmètre de ce triangle.
3. Un rectangle mesure $4{,}5$ cm sur $2{,}5$ cm. Faut-il mesurer ses quatre côtés pour calculer son périmètre ? Calculer et comparer au triangle.
''',[
('Utiliser les instruments','Construire avec la règle et l’équerre avant de mesurer le troisième côté.', [('Mesure',r'Avec une construction précise, [AC] mesure environ 5 cm. Un léger écart de tracé ou de lecture est possible ; vérifier les 3 cm, les 4 cm et l’angle droit.'+'\n\n[IMAGE_2]')],'AC mesure environ 5 cm.'),
('Parcourir les trois côtés','Additionner les longueurs du triangle une seule fois.', [('Tour complet',r'$3+4+5=12$ cm, à la précision des mesures réalisées.')],'Périmètre : environ 12 cm.'),
('Utiliser les côtés égaux du rectangle','Les côtés opposés ont la même longueur.', [('Quatre côtés connus',r'Il suffit de deux mesures différentes : $4{,}5+2{,}5+4{,}5+2{,}5=14$ cm. Ce périmètre dépasse celui du triangle d’environ $14-12=2$ cm.')],'Rectangle : 14 cm, environ 2 cm de plus.')],['Environ 5 cm.','Environ 12 cm.','14 cm ; deux côtés différents suffisent à mesurer.'],'Mesurer l’écran ne donne pas les centimètres de la construction. Ici, on trouve le troisième côté par mesurage, sans utiliser de règle de calcul nouvelle.')

ex(4440,'Entraînement - Reporter les côtés au compas','medium',r'''
Sur papier, construire un triangle dont les côtés mesurent 3 cm, 4 cm et 5 cm, puis un rectangle de $3{,}5$ cm sur 2 cm. Pour le triangle : tracer 5 cm ; avec le compas, croiser un arc de rayon 3 cm depuis une extrémité et un arc de rayon 4 cm depuis l'autre, puis relier. Laisser un adulte aider si nécessaire.

[IMAGE_1]

1. Tracer deux lignes horizontales parallèles. Placer O sur la première et O' juste en dessous sur la seconde : les départs sont alignés verticalement. Reporter au compas tous les côtés du triangle bout à bout depuis O. Expliquer la procédure.
2. Sur la seconde ligne, reporter de même les quatre côtés du rectangle. Quel contour est le plus long ?
3. Vérifier par le calcul et donner l'écart des deux périmètres.
''',[
('Reporter sans changer l’ouverture','Prendre chaque côté au compas et le reporter depuis l’extrémité du report précédent.', [('Triangle','Ouvrir le compas sur le côté de 3 cm, reporter à partir de O. Prendre ensuite 4 cm et reporter depuis cette première arrivée, puis 5 cm depuis la suivante. On avance toujours dans le même sens.')],'Trois reports successifs : 3 cm, 4 cm, 5 cm.'),
('Comparer avec des départs alignés',"Repartir de O' sur la seconde ligne ; O et O' sont alignés verticalement.", [('Rectangle',r'Reporter $3{,}5$ cm, 2 cm, $3{,}5$ cm, puis 2 cm. L’arrivée du triangle va plus loin vers la droite.'+'\n\n[IMAGE_2]')],'Le triangle a le plus grand périmètre.'),
('Calculer pour vérifier','Additionner tous les côtés de chaque figure.', [('Deux sommes',r'Triangle : $3+4+5=12$ cm. Rectangle : $3{,}5+2+3{,}5+2=11$ cm. Écart : $12-11=1$ cm.')],'12 cm contre 11 cm ; écart 1 cm.')],['Reporter 3, puis 4, puis 5 cm, bout à bout.','Le triangle.','12 cm contre 11 cm ; écart 1 cm.'],'Ne pas repartir de O à chaque côté : les reports doivent être placés bout à bout, sans espace et sans chevauchement.')

ex(4451,'Problème - Clôturer un jardin avec un portail','hard',r'''
Un jardin rectangulaire mesure $12{,}5$ m sur 8 m. On laisse une ouverture de $1{,}5$ m pour un portail. Le grillage est vendu par rouleaux de 10 m, que l'on peut couper. Le croquis n'est pas à l'échelle.

[IMAGE_1]

1. Calculer le périmètre entier du jardin.
2. Quelle longueur de grillage faut-il après avoir retiré l'ouverture ?
3. Combien de rouleaux entiers faut-il acheter au minimum ? Quelle longueur restera-t-il après la pose ?
''',[
('Faire le tour entier','Un rectangle a deux côtés de chaque longueur.', [('Contour',r'$12{,}5+8+12{,}5+8=41$ m.')],'41 m.'),
('Retirer le passage','Le portail occupe une partie du contour.', [('Grillage',r'$41-1{,}5=39{,}5$ m.'+'\n\n[IMAGE_2]')],r'$39{,}5$ m.'),
('Acheter assez de rouleaux','Comparer trois puis quatre rouleaux à la longueur nécessaire.', [('Quantité minimale',r'Trois rouleaux donnent $3\times10=30$ m : pas assez. Quatre donnent $4\times10=40$ m, ce qui suffit. Reste : $40-39{,}5=0{,}5$ m.')],r'4 rouleaux ; reste $0{,}5$ m.')],['41 m.',r'$39{,}5$ m.',r'4 rouleaux ; $0{,}5$ m inutilisé.'],'Il faut retirer le portail une seule fois et acheter un nombre entier de rouleaux.')

ex(4444,'Problème - Décorer le contour d’une photo','hard',r'''
Une photo rectangulaire mesure 18 cm sur 12 cm. On colle un ruban sur son contour, sans recouvrement et sans chute aux angles. Deux rubans sont disponibles : A mesure $0{,}55$ m ; B mesure $0{,}75$ m.

[IMAGE_1]

1. Quelle longueur de ruban faut-il pour un tour complet ?
2. Le ruban A suffit-il ? Si non, combien manque-t-il ?
3. Le ruban B suffit-il ? Quelle longueur restera-t-il ? Vérifier en reconstituant sa longueur initiale.
''',[
('Additionner les quatre côtés','Le ruban suit tout le contour.', [('Photo',r'$18+12+18+12=60$ cm.'+'\n\n[IMAGE_2]')],'60 cm.'),
('Comparer dans la même unité','Un mètre vaut cent centimètres.', [('Ruban A',r'$0{,}55$ m vaut 55 cm. Comme $55<60$, il manque $60-55=5$ cm.')],'Non ; il manque 5 cm.'),
('Trouver puis vérifier le reste','Convertir le ruban B en centimètres avant de retirer le contour.', [('Ruban B',r'$0{,}75$ m vaut 75 cm : il suffit. Reste : $75-60=15$ cm. Contrôle : $60+15=75$ cm.')],'Oui ; il reste 15 cm.')],['60 cm.','A ne suffit pas ; manque 5 cm.','B suffit ; reste 15 cm.'],'Un contour utilise les quatre côtés, et non seulement la longueur et la largeur.')

ex(4450,'Problème - Deux figures et un même contour','hard',r'''
Lina affirme : « Si deux figures ont le même périmètre, elles ont forcément la même forme. » On étudie un carré de côté 3 cm et un rectangle de 4 cm sur 2 cm. Les croquis respectent les proportions entre les longueurs indiquées.

[IMAGE_1]

1. Calculer le périmètre du carré en expliquant les côtés utilisés.
2. Calculer celui du rectangle. Comparer les deux contours et répondre à Lina.
3. Construire sur papier un autre rectangle de même périmètre avec un côté de 5 cm. Trouver l'autre longueur et vérifier les quatre côtés.
''',[
('Utiliser quatre côtés égaux','Un carré possède quatre côtés de 3 cm.', [('Carré',r'$3+3+3+3=12$ cm.')],'12 cm.'),
('Comparer deux formes différentes','Calculer tous les côtés du rectangle.', [('Rectangle',r'$4+2+4+2=12$ cm. Les deux périmètres sont égaux, mais les formes diffèrent : l’affirmation de Lina est fausse.'+'\n\n[IMAGE_2]')],'Même périmètre de 12 cm, formes différentes.'),
('Retrouver les côtés restants','Retirer les deux côtés de 5 cm et partager le reste en deux.', [('Autre rectangle',r'Les deux côtés longs font $5+5=10$ cm. Il reste $12-10=2$ cm, donc chaque autre côté mesure 1 cm. Vérification : $5+1+5+1=12$ cm. Tracer 5 cm et 1 cm à angle droit, puis compléter les côtés opposés.')],'Un rectangle de 5 cm sur 1 cm.')],['12 cm.','12 cm ; Lina a tort.','5 cm sur 1 cm.'],'Le périmètre ne détermine ni la forme ni la place occupée à l’intérieur.')

ex(4449,'Synthèse - Construire un cadre à partir de son contour','hard',r'''
On veut construire sur papier un rectangle ABCD avec AB = 7 cm et un périmètre de 23 cm. Pour un projet de décoration, on dispose ensuite d'un ruban de $2{,}5$ m à partager entre dix cadres de ces dimensions. Chaque cadre reçoit un tour complet, sans recouvrement ni chute.

[IMAGE_1]

1. Trouver la longueur BC. Justifier avec les quatre côtés, puis construire le rectangle à la règle et à l'équerre.
2. Mesurer les côtés construits pour contrôler le périmètre. Expliquer pourquoi AD doit mesurer autant que BC.
3. Le ruban suffit-il pour les dix cadres ? Donner la longueur nécessaire en centimètres et la longueur restante, puis vérifier le total.
''',[
('Partager ce qui reste','Les deux côtés de 7 cm utilisent une partie du contour.', [('Côtés manquants',r'$7+7=14$ cm ; reste $23-14=9$ cm pour deux côtés égaux. Chaque côté mesure $9\div2=4{,}5$ cm. Construire AB de 7 cm, BC perpendiculaire de 4,5 cm et compléter le rectangle.'+'\n\n[IMAGE_2]')],r'BC = AD = $4{,}5$ cm.'),
('Vérifier une construction','Les côtés opposés du rectangle sont égaux.', [('Mesures',r'AB et CD doivent mesurer environ 7 cm ; BC et AD environ 4,5 cm. Le contour vaut $7+4{,}5+7+4{,}5=23$ cm. De petits écarts sont possibles à cause du tracé ; contrôler la précision et les angles droits.')],'Le périmètre mesuré doit être proche de 23 cm.'),
('Réunir les dix tours','Exprimer le ruban et les contours dans la même unité.', [('Besoins et reste',r'Dix tours nécessitent $23\times10=230$ cm. Le ruban de $2{,}5$ m vaut 250 cm. Il suffit ; reste $250-230=20$ cm. Contrôle : $230+20=250$ cm.')],'Oui ; 230 cm utilisés et 20 cm restants.')],[r'$4{,}5$ cm.','Environ 23 cm.','Oui ; 230 cm utilisés, reste 20 cm.'],'Les 9 cm restants se partagent entre deux côtés égaux : ils ne sont pas la longueur d’un seul côté.')
doc('exercices.txt','\n\n===\n\n'.join(EX)+'\n\n===')
doc('exercices_retires.txt','''4441 — Variante de clôture remplacée par le problème complet 4451.
4445 — Variante de contours regroupée dans 4450 ; comparaison au compas ajoutée dans 4440.
4446 — Deuxième variante de jardin fusionnée dans 4451.
4447 — Troisième série de conversions fusionnée dans 4439 et 4442.
4448 — Troisième règle décalée fusionnée dans 4438 ; mesure et construction renforcées dans 4443.
''')
