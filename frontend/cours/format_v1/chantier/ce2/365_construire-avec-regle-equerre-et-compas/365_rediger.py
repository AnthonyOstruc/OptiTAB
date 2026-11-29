"""Rédaction initiale unique. Ne pas rejouer après finition."""
from pathlib import Path
D=Path(__file__).resolve().parent
def write(n,t):(D/n).write_text(t.strip()+'\n',encoding='utf-8')
write('cours_366.txt',r'''Titre: Construire avec règle, équerre et compas

<!-- optitab:1 -->
::: objectifs
- Tracer un segment, vérifier un alignement et placer un milieu.
- Utiliser le compas pour tracer un cercle.
- Construire des figures avec les instruments et contrôler leurs propriétés.
- Reproduire sur quadrillage ou papier pointé et réaliser un assemblage.
:::

## I. Préparer sa construction

Pour dessiner le plan d’un jardin, on prépare un croquis puis on construit avec les instruments. La règle graduée sert à tracer droit et à mesurer. L’équerre sert à construire et à vérifier les angles droits. Le compas sert à reporter une longueur et à tracer un cercle.

::: attention Les longueurs sur le papier
Les images du site sont des modèles réduits. Ne pas mesurer l’écran : construire sur la feuille les longueurs indiquées. Poser le zéro de la règle sur le point de départ, et non le bord de la règle.
:::

## II. Segment, droite et milieu

Un point repère une position. Le segment [AB] est limité par ses deux extrémités A et B. Une droite passant par A et B continue des deux côtés. Pour vérifier un alignement, poser le bord de la règle sur deux points et regarder si le troisième est aussi sur ce bord.

::: definition Milieu d’un segment
Le milieu appartient au segment et le partage en deux segments de même longueur.
:::

::: methode Construire un milieu
Tracer [AB] de 8 cm. Chercher deux longueurs égales qui, mises bout à bout, donnent 8 cm : 4 cm et 4 cm. Placer M sur [AB], à 4 cm de A. Vérifier que MB mesure aussi 4 cm. Les deux conditions sont nécessaires : M est sur [AB] et AM et MB ont la même longueur.
:::

[IMAGE_1]

On peut aussi plier une bande de papier pour superposer A et B : le pli coupe le segment en son milieu.

## III. Tracer un cercle au compas

Tous les points du cercle sont à la même distance du centre. Cette distance est le rayon.

::: methode Un cercle de centre O passant par A
1. Poser la pointe sèche du compas sur O et la mine sur A.
2. Garder cette ouverture ; si OA mesure 3 cm, l’ouverture est de 3 cm.
3. Faire tourner la mine sans déplacer la pointe sèche et sans changer l’ouverture.
4. Vérifier que le tracé se referme et passe par A.
:::

[IMAGE_2]

::: exemple Construire un diamètre
Tracer une droite passant par A et O, puis la prolonger au-delà de O jusqu’au cercle, en B. [AB] est un diamètre. Les deux rayons de 3 cm donnent un diamètre de 6 cm. O est le milieu de [AB].
:::

::: attention Garder le centre fixe
Si la pointe sèche glisse, les points ne restent plus à la même distance du centre. Il faut recommencer en maintenant la pointe sur O.
:::

## IV. Construire un rectangle sur papier uni

::: methode Rectangle ABCD de 7 cm sur 3 cm
1. Tracer [AB] de 7 cm.
2. Placer le coin droit de l’équerre en A, un bord le long de [AB]. Tracer [AD] de 3 cm suivant l’autre bord.
3. En B, construire de la même façon [BC] de 3 cm, du même côté de [AB] que D.
4. Relier C à D.
5. Contrôler les quatre angles avec l’équerre. Mesurer AB et CD : 7 cm ; AD et BC : 3 cm.
6. Coder les quatre angles droits et les deux paires de côtés égaux.
:::

[IMAGE_3]

Les petits carrés codent les angles droits. Un même nombre de petits traits sur deux segments indique qu’ils ont la même longueur.

## V. Carré, triangle et assemblage

Pour un carré, on suit la méthode du rectangle avec quatre côtés de même longueur. Pour un triangle rectangle, on construit les deux côtés de l’angle droit, puis on relie leurs extrémités.

[IMAGE_4]

::: methode Triangle rectangle en A
Tracer [AB] de 10 cm. En A, construire un angle droit avec l’équerre. Sur la nouvelle direction, placer C à 4 cm de A. Relier C à B et coder l’angle droit en A.
:::

::: exemple Assembler un carré et un cercle
Construire un carré ABCD de côté 6 cm. Garder A comme centre et tracer un cercle de rayon 4 cm. Le centre est un sommet du carré. Les deux tracés se croisent : c’est normal dans un assemblage.
:::

[IMAGE_5]

## VI. Quadrillage et papier pointé

Avant un tracé précis, on peut essayer à main levée pour comprendre l’organisation. Sur quadrillage, compter les intervalles : les carreaux, et non les lignes. Sur papier pointé, compter les espaces entre les points.

::: methode Reproduire un modèle
Choisir un point de départ. Repérer le déplacement horizontal et vertical qui conduit au sommet suivant. Reporter les mêmes déplacements sur le support de travail, puis relier les sommets dans le même ordre. Les côtés peuvent être obliques : vérifier les angles avec l’équerre.
:::

[IMAGE_6]

Sur papier uni, les instruments remplacent l’aide du quadrillage. Pour un assemblage, construire une figure après l’autre en repérant les points ou les côtés communs.

::: retenir Construire puis contrôler
Je prépare mon support et mes instruments. Je suis les instructions dans l’ordre. Je contrôle les longueurs et les angles avant d’ajouter les codes. Je vérifie aussi les points communs dans un assemblage.
:::''')
write('fiche_304.txt',r'''Titre: Construire avec règle, équerre et compas

<!-- optitab:1 -->
::: retenir Choisir l’instrument
Règle : tracer droit, mesurer, vérifier les alignements. Équerre : construire et vérifier les angles droits. Compas : reporter une longueur et tracer un cercle en gardant le centre fixe.
:::

[IMAGE_1]

::: definition Milieu
Le milieu est sur le segment et à la même distance de ses deux extrémités. Pour 8 cm, les deux moitiés mesurent 4 cm.
:::

::: methode Cercle
Pointe sèche au centre. Ouverture égale au rayon ou réglée jusqu’au point donné. Tourner sans changer l’ouverture. Un diamètre traverse le centre et réunit deux rayons.
:::

::: methode Polygones
Rectangle : construire deux angles droits aux extrémités d’un premier côté, reporter la même largeur du même côté, puis fermer et contrôler. Carré : quatre côtés égaux et quatre angles droits. Triangle rectangle : construire deux côtés avec un angle droit, puis fermer.
:::

::: retenir Quadrillage et assemblage
Compter les carreaux ou les espaces entre points, puis reporter les mêmes déplacements. Suivre l’ordre des sommets, même pour les côtés obliques. Dans un assemblage, repérer les points ou côtés communs et construire dans l’ordre.
:::

::: attention
Ne pas mesurer l’écran. Sur la feuille, placer le zéro de la règle au départ. Contrôler avant de coder : petit carré pour un angle droit ; mêmes marques pour des longueurs égales.
:::''')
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
add(4896,'Découverte - Tracer et partager un segment',
 'Sur papier uni, construire un segment [AB] de 8 cm. Les images servent de modèles : reporter les mesures sur la feuille.',
 ['Expliquer comment placer la règle pour tracer [AB].','Placer le milieu M et donner AM et MB.','Tracer la droite passant par A et B. Comment vérifier que A, M et B sont alignés, et qu’est-ce qui distingue cette droite du segment ?'],
 [('Tracer la bonne longueur','Placer le zéro au point de départ.','On marque A, puis B devant la graduation 8 cm. On relie A à B avec la règle.','AB mesure 8 cm.'),
 ('Partager en deux parties égales','Chercher deux longueurs égales qui donnent 8 cm.','4 cm et 4 cm font 8 cm. On place M sur [AB] à 4 cm de A ; on mesure ensuite MB : 4 cm.','M est sur [AB] ; AM et MB mesurent chacun 4 cm.'),
 ('Prolonger et vérifier','Utiliser le bord de la règle.','On pose la règle sur A et B ; M doit être sur le même bord. On prolonge le trait avant A et après B. Le segment s’arrête en A et B ; la droite continue dans les deux sens.','A, M et B sont alignés ; la droite se prolonge des deux côtés.')],
 'Deux distances égales ne suffisent pas : le milieu doit aussi appartenir au segment.',
 ['Zéro sur A ; B devant 8 cm.','AM : 4 cm ; MB : 4 cm.','Les trois points sont sur le bord de la règle ; la droite continue au-delà de A et B.'],'easy')
add(4897,'Découverte - Régler le compas sur un point',
 'O et A sont donnés, avec OA de 3 cm. Sur ta feuille, reproduire ce segment puis construire le cercle de centre O passant par A.',
 ['Comment régler l’ouverture du compas ?','Décrire le geste pour tracer le cercle.','Placer un autre point B sur le cercle. Quelle distance le sépare de O ? Comment contrôler le tracé ?'],
 [('Régler l’ouverture','Utiliser les deux points donnés.','On pose la pointe sèche sur O et la mine sur A. L’ouverture correspond à OA, donc à 3 cm.','L’ouverture du compas est de 3 cm.'),
 ('Garder le centre fixe','Faire tourner la mine autour de la pointe sèche.','La pointe sèche reste sur O. On fait un tour complet sans fermer ni ouvrir davantage le compas. Le cercle doit passer par A.','Le cercle de centre O passe par A.'),
 ('Contrôler le rayon','Tous les points du cercle sont à la même distance du centre.','B est sur le cercle : OB mesure donc 3 cm. On contrôle OA et OB, et on vérifie que le contour se referme sans décalage.','OB mesure 3 cm, comme OA.')],
 'La pointe sèche ne suit pas le crayon : elle reste au centre.',
 ['Ouverture de O à A : 3 cm.','Pointe sèche sur O ; un tour sans changer l’ouverture.','OB : 3 cm ; contrôler les rayons et la fermeture.'],'easy')
add(4898,'Entraînement - Construire un diamètre',
 'Le cercle a pour centre O et pour rayon 3 cm. A est sur le cercle. Reproduire ce cercle sur papier.',
 ['Avec la règle, construire B pour que [AB] soit un diamètre.','Donner AO, OB et la longueur du diamètre AB.','O est-il le milieu de [AB] ? Vérifier les deux conditions.'],
 [('Passer par le centre','Tracer une droite passant par A et O.','On prolonge cette droite de l’autre côté de O jusqu’au cercle. On nomme B ce second point de rencontre.','A, O et B sont alignés ; [AB] traverse le centre.'),
 ('Réunir deux rayons','Repérer les deux parties du diamètre.','AO mesure 3 cm et OB mesure 3 cm. Mis bout à bout, ces deux rayons donnent 6 cm.','AO : 3 cm ; OB : 3 cm ; AB : 6 cm.'),
 ('Reconnaître le milieu','Vérifier la position et les deux longueurs.','O est sur [AB], entre A et B. AO et OB mesurent chacun 3 cm. Les deux conditions du milieu sont réunies.','O est le milieu de [AB].')],
 'Une droite qui coupe le cercle sans passer par son centre ne donne pas un diamètre.',
 ['Prolonger la droite passant par A et O jusqu’au cercle en B.','AO : 3 cm ; OB : 3 cm ; AB : 6 cm.','Oui : O est sur [AB] et AO et OB sont égaux.'])
add(4899,'Entraînement - Construire un rectangle sur papier uni',
 'Construire un rectangle ABCD de longueur 7 cm et de largeur 3 cm. Commencer par [AB] de 7 cm, puis placer C et D au-dessus de ce segment.',
 ['Construire [AD]. Expliquer le placement de l’équerre.','Construire [BC], puis fermer le rectangle.','Contrôler les longueurs et les quatre angles. Quels codes faut-il ajouter ?'],
 [('Construire au point A','Coin droit en A, un bord sur [AB].','L’autre bord de l’équerre donne la direction de [AD]. On reporte 3 cm au-dessus de [AB] et on place D.','AD mesure 3 cm et l’angle en A est droit.'),
 ('Fermer la figure','Construire un second angle droit en B.','On place le coin droit en B, un bord sur [BA]. On place C à 3 cm de B, au-dessus de [AB], puis on relie C à D.','BC mesure 3 cm ; les quatre sommets sont reliés dans l’ordre.'),
 ('Contrôler avant de coder','Employer la règle et l’équerre.','AB et CD doivent mesurer 7 cm ; AD et BC, 3 cm. Les quatre angles doivent être droits. On ajoute quatre petits carrés et un code commun à chaque paire de côtés égaux.','Le rectangle possède quatre angles droits et des côtés opposés égaux.')],
 'C et D doivent être du même côté de [AB]. Deux angles droits seuls ne dispensent pas de contrôler la figure terminée.',
 ['Équerre en A ; AD de 3 cm.','Équerre en B ; BC de 3 cm du même côté ; relier C à D.','AB et CD : 7 cm ; AD et BC : 3 cm ; quatre angles droits.'])
add(4900,'Entraînement - Construire et coder un carré',
 'Sur papier uni, construire le carré ABCD de côté 6 cm. [AB] est le premier côté ; construire C et D au-dessus de ce côté.',
 ['Comment construire [AD] ?','Comment placer C, puis terminer le carré ?','Quelles vérifications permettent de confirmer que c’est un carré et quels codes ajouter ?'],
 [('Construire le deuxième côté','Former un angle droit avec l’équerre.','On trace [AB] de 6 cm. En A, on construit une direction à angle droit avec [AB] et on place D à 6 cm de A.','AB et AD mesurent 6 cm ; l’angle en A est droit.'),
 ('Construire le côté opposé','Reporter le même côté en B.','En B, on construit un angle droit avec [BA]. On place C à 6 cm de B, du même côté que D. On relie C à D.','ABCD est fermé ; C et D sont du même côté de [AB].'),
 ('Vérifier toutes les propriétés','Ne pas contrôler seulement les longueurs.','Avec la règle, on vérifie quatre côtés de 6 cm. Avec l’équerre, on contrôle quatre angles droits. On code les quatre angles et on met le même trait sur chaque côté.','Quatre côtés égaux et quatre angles droits : c’est un carré.')],
 'Quatre côtés égaux peuvent former un losange sans angle droit. Il faut aussi vérifier les angles.',
 ['AD de 6 cm avec un angle droit en A.','BC de 6 cm avec un angle droit en B ; fermer par [CD].','Quatre côtés de 6 cm et quatre angles droits ; coder les deux propriétés.'])
add(4901,'Entraînement - Construire un triangle avec un angle droit',
 'Sur papier uni, construire un triangle ABC rectangle en A, avec AB de 10 cm et AC de 4 cm. Le dessin initial montre seulement le premier côté.',
 ['Tracer [AB] puis expliquer comment construire la direction de [AC].','Placer C au-dessus de [AB] et terminer le triangle.','Contrôler les données et coder l’angle droit. Quels segments forment cet angle ?'],
 [('Préparer l’angle droit','Placer l’équerre au bon sommet.','On trace [AB] de 10 cm. On pose le coin droit de l’équerre sur A et un bord le long de [AB]. L’autre bord indique la direction de [AC].','La direction de [AC] forme un angle droit avec [AB].'),
 ('Fermer le triangle','Reporter la longueur sur la direction construite.','On place C à 4 cm de A, au-dessus de [AB]. On trace [AC], puis on relie C à B.','Le triangle ABC est construit.'),
 ('Vérifier les contraintes','Contrôler avec les deux instruments.','La règle doit donner AB de 10 cm et AC de 4 cm. L’équerre vérifie l’angle droit entre [AB] et [AC]. On le code en A.','[AB] et [AC] sont les côtés de l’angle droit en A.')],
 'On ne place pas l’angle droit en B : le sommet demandé est A.',
 ['AB : 10 cm ; équerre en A.','AC : 4 cm ; relier C à B.','Contrôler 10 cm, 4 cm et l’angle en A ; coder ce dernier.'])
add(4902,'Problème - Assembler un carré et un cercle',
 'Réaliser sur papier uni un carré ABCD de côté 6 cm, puis un cercle de centre A et de rayon 4 cm. C et D seront au-dessus de [AB].',
 ['Construire le carré et expliquer comment le contrôler.','Où placer la pointe sèche du compas, et quelle ouverture choisir ? Tracer le cercle.','Le cercle passe-t-il par B ou par D ? Expliquer pourquoi il coupe pourtant les côtés [AB] et [AD].'],
 [('Commencer par le carré','Construire avec règle et équerre.','On trace [AB] de 6 cm. On construit AD et BC de 6 cm avec deux angles droits, du même côté de [AB], puis on relie C et D. On contrôle quatre côtés de 6 cm et quatre angles droits.','Le carré ABCD est construit et contrôlé.'),
 ('Ajouter le cercle','Respecter le centre et le rayon donnés.','On ouvre le compas à 4 cm. On pose la pointe sèche sur A et on fait un tour complet sans changer l’ouverture.','Le cercle a pour centre A et pour rayon 4 cm.'),
 ('Comprendre l’assemblage','Comparer la distance au centre et le rayon.','B et D sont à 6 cm de A : ils ne sont pas sur le cercle de rayon 4 cm. Sur [AB] et [AD], le cercle passe par les points situés à 4 cm de A, avant les extrémités à 6 cm.','Le cercle ne passe ni par B ni par D ; il coupe [AB] et [AD] avant ces sommets.')],
 'Le centre du cercle est A, un sommet du carré, et non le centre du carré.',
 ['Quatre côtés de 6 cm ; quatre angles droits.','Pointe sèche en A ; ouverture de 4 cm.','Non : AB et AD mesurent 6 cm ; les intersections sont à 4 cm de A.'])
add(4903,'Problème - Reproduire un carré oblique sur quadrillage',
 'Le modèle ABCD est tracé sur quadrillage. Sur une feuille quadrillée, préparer un second quadrillage avec E au même emplacement que A. Ne pas mesurer l’écran.',
 ['Décrire les déplacements de A à B, puis de B à C, en comptant les carreaux.','Reproduire les quatre sommets : E correspond à A, F à B, G à C et H à D. Relier dans le même ordre.','La figure copiée est-elle un carré même si ses côtés sont obliques ? Expliquer comment contrôler.'],
 [('Lire les déplacements','Compter les intervalles entre les lignes.','De A à B, on avance de deux carreaux à droite et d’un vers le haut. De B à C, on avance d’un carreau à gauche et de deux vers le haut.','A vers B : deux à droite, un en haut ; B vers C : un à gauche, deux en haut.'),
 ('Reporter le contour','Reprendre les mêmes déplacements depuis E.','On place F deux carreaux à droite et un en haut de E ; G un à gauche et deux en haut de F ; H deux à gauche et un en bas de G. De H à E, on retrouve un à droite et deux en bas. On relie E, F, G, H puis E.','Les déplacements du modèle sont conservés dans la copie EFGH.'),
 ('Contrôler les propriétés','Vérifier avec la règle et l’équerre.','On compare les quatre côtés : ils ont la même longueur. L’équerre confirme quatre angles droits. La position oblique ne change pas ces propriétés.','EFGH est un carré oblique, comme ABCD.')],
 'Compter les lignes au lieu des carreaux ajoute un intervalle de trop. Un côté oblique ne suit pas forcément une ligne du quadrillage.',
 ['Deux à droite, un en haut ; puis un à gauche, deux en haut.','F, G et H obtenus en reportant les déplacements ; relier dans l’ordre.','Oui : quatre côtés égaux et quatre angles droits.'])
add(4904,'Synthèse - Construire une maison sur papier pointé',
 'Sur papier pointé, reproduire les points A, B et P comme sur le modèle initial : AB représente quatre espaces horizontaux ; P est trois espaces au-dessus du milieu du futur côté [DC]. Construire au-dessus de [AB] un rectangle ABCD de largeur deux espaces, puis ajouter le toit triangulaire DPC. Un espace désigne la distance entre deux points voisins d’une même ligne.',
 ['Placer D deux espaces au-dessus de A, puis C deux espaces au-dessus de B. Fermer le rectangle.','Quels segments ajouter pour construire le toit DPC ? Quel côté le toit partage-t-il avec le rectangle ?','Expliquer les contrôles à faire sur le rectangle et nommer la figure du toit. Faut-il déplacer P pour obtenir un angle droit au toit ?'],
 [('Construire le rectangle','Compter les espaces entre les points.','D est sur la même colonne que A, deux espaces plus haut. C est sur la même colonne que B, deux espaces plus haut. On relie A, B, C, D puis A ; [AB] mesure quatre espaces et [AD] deux.','Le rectangle a quatre espaces de longueur et deux de largeur.'),
 ('Ajouter le toit','Repérer le côté déjà construit.','[DC] appartient déjà au rectangle. On ajoute [DP] et [PC]. Le contour D, P, C puis D forme le toit triangulaire.','Le toit est le triangle DPC ; [DC] est commun aux deux figures.'),
 ('Contrôler le programme','Respecter les points imposés et vérifier les propriétés demandées.','On contrôle les deux paires de côtés égaux et les quatre angles droits du rectangle. Le toit a trois côtés : c’est un triangle. Aucun angle droit n’est demandé au toit ; P doit rester au point donné.','On garde P ; seuls les quatre angles du rectangle sont à coder comme droits.')],
 'Dans un assemblage, un segment peut appartenir aux deux figures : [DC] sert à la fois au rectangle et au triangle.',
 ['D au-dessus de A et C au-dessus de B, de deux espaces ; fermer ABCD.','Ajouter [DP] et [PC] ; côté commun : [DC].','Contrôler le rectangle ; le toit est un triangle, sans angle droit imposé.'],'hard')
write('exercices.txt','\n'.join(EX));write('exercices_retires.txt','')
