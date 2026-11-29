# -*- coding: utf-8 -*-
"""Rédaction originale, locale, sans accès à la production."""
from pathlib import Path
import re,json
D=Path(__file__).resolve().parent
def save(n,s):
 s=re.sub(r'(\$[^$\n]+\$|\d) +(cm|mm)\b',lambda m:m[1]+'\u00a0'+m[2],s.strip()+'\n')
 (D/n).write_text(s,encoding='utf8')
save('cours_306.txt',r'''
Titre: Programmes de construction

<!-- optitab:1 -->
::: objectifs
- Choisir et utiliser les instruments de géométrie.
- Construire sur papier uni, quadrillé ou pointé.
- Exécuter et écrire des instructions précises, dans le bon ordre.
- Contrôler les longueurs, les angles et les positions.
:::

## I. Une figure à transmettre

Tu veux faire dessiner un badge à un camarade qui ne voit pas ton modèle. « Dessine un carré et un cercle » ne suffit pas : quelles dimensions ? Où placer le centre ? Un **programme de construction** donne les instructions nécessaires, dans l'ordre.

::: methode Préparer son travail
Lire tout le programme. Préparer les instruments et faire un croquis. Tracer une instruction à la fois ; nommer les points dès leur création. Garder les traits utiles à la construction, puis ajouter les codes et contrôler.
:::

| Instrument | Son rôle |
|---|---|
| Règle graduée | Tracer un segment et mesurer une longueur |
| Règle | Relier des points, prolonger une droite |
| Équerre | Tracer et vérifier un angle droit |
| Compas | Tracer un cercle et reporter une longueur |

::: attention
Les images à l'écran ne sont pas à mesurer. Les dimensions écrites et les codes donnent les informations exactes. Un petit carré code un angle droit ; des traits identiques codent des longueurs égales.
:::

## II. Construire des droites

::: methode Une perpendiculaire par un point P
Poser un bord de l'angle droit de l'équerre sur la droite d. Faire glisser l'équerre jusqu'à ce que l'autre bord passe par P, puis tracer le long de ce bord. Cela fonctionne aussi quand P est sur d. Prolonger d si nécessaire.
:::

::: methode Une parallèle par un point P extérieur à d
Aligner un bord de l'équerre sur d. Poser une règle contre un autre bord de l'équerre. Tenir la règle fixe ; faire glisser l'équerre **sans la tourner**, jusqu'à P. Tracer le long du bord qui était aligné sur d.
:::

[IMAGE_1]

::: retenir
La perpendiculaire coupe d à angle droit. La parallèle a la même direction que d et ne la rencontre pas. On peut tourner les instruments : une droite oblique n'est pas plus difficile à contrôler.
:::

## III. Mesurer, partager, reporter

::: exemple Le milieu d'un segment
Tracer le segment [AB] de 6 cm. Le milieu M est **sur ce segment** et partage sa longueur en deux : $6\div2=3$ cm. Placer M à 3 cm de A ; contrôler que MB mesure aussi 3 cm. Ajouter les mêmes codes sur [AM] et [MB].

On peut ensuite reporter AM au compas à partir de B, sur le prolongement au-delà de B. Le point obtenu est C : $BC=3$ cm et $AC=6+3=9$ cm, comme sur le dessin.
:::

[IMAGE_2]

::: methode Un cercle bien défini
Un cercle est donné par son **centre** et son **rayon**. Pour le cercle de centre O passant par A : piquer la pointe sèche en O, ouvrir jusqu'à A et tourner sans changer l'ouverture. Le rayon est la longueur OA. Pour reporter une longueur, prendre son écartement au compas puis le transporter sans le modifier.
:::

::: attention
« Un cercle de 5 cm » est ambigu. De rayon 5 cm, il a un diamètre de 10 cm ; de diamètre 5 cm, il a un rayon de 2,5 cm. Le cercle est le contour ; le disque contient aussi l'intérieur.
:::

## IV. Construire les figures usuelles

::: methode Carré et rectangle
Tracer une base. Élever les perpendiculaires aux deux extrémités, **du même côté de la base**. Reporter la même largeur sur ces deux droites et joindre les derniers sommets. Contrôler quatre angles droits. Pour un carré, toutes les longueurs des côtés sont égales.
:::

[IMAGE_3]

::: methode Triangle rectangle
Tracer un côté, puis sa perpendiculaire à l'une des extrémités. Reporter la longueur du deuxième côté de l'angle droit sur cette perpendiculaire ; relier les deux extrémités libres. Si l'on donne plutôt la longueur du côté opposé à l'angle droit, on place le dernier sommet à l'intersection de la perpendiculaire et d'un arc de compas de cette longueur, centré sur l'autre extrémité du premier côté.
:::

::: methode Triangle avec trois longueurs
Tracer la base [AB]. Tracer un arc centré en A avec le rayon AC demandé, puis un arc centré en B avec le rayon BC demandé. Leur intersection choisie est C. Relier A à C et B à C ; garder les arcs. Si deux intersections conviennent, préciser le côté de la base où choisir C.
:::

[IMAGE_4]

## V. Changer de support, garder les propriétés

::: methode Papier quadrillé ou pointé
Repérer les points en comptant les **intervalles**, pas les lignes. Reproduire les mêmes déplacements. Sur un papier pointé, les points voisins jouent le rôle des nœuds d'un quadrillage. Utiliser aussi la règle et l'équerre : un carré peut être incliné et ses côtés ne suivent pas forcément les lignes du support.
:::

::: exemple Un carré incliné
De A à B : deux intervalles vers la droite et un vers le haut. De A à D : un vers la gauche et deux vers le haut. Compléter le quatrième sommet C à partir de B et D. Contrôler les quatre angles droits à l'équerre et les quatre côtés au compas : ce carré est simplement tourné.
:::

[IMAGE_5]

::: methode Dans un logiciel de géométrie
Créer les points avant les objets qui les utilisent. Choisir les outils « perpendiculaire », « parallèle », « milieu » et « cercle de centre donné passant par un point » selon la consigne. Un dessin qui semble droit ne remplace pas une construction avec l'outil adapté. Déplacer un point libre aide à tester si les relations construites sont conservées ; cela complète les contrôles, sans constituer à lui seul une preuve.
:::

## VI. Écrire pour être compris

::: methode Relire son programme
Chaque instruction précise l'objet, les points et les mesures utiles. Créer A et B avant de demander leur milieu. Préciser « du même côté », « au-dessus » ou « à l'extérieur » quand plusieurs positions sont possibles. Faire exécuter le programme par quelqu'un qui ne voit pas le modèle.
:::

::: exemple Une suite possible
1. Tracer le carré ABCD de côté 4 cm.
2. Tracer ses diagonales [AC] et [BD] ; nommer O leur intersection.
3. Tracer le cercle de centre O et de rayon 1 cm.

On ne peut pas échanger les instructions 2 et 3 : O doit être placé avant de devenir le centre du cercle.
:::

[IMAGE_6]

::: retenir
**Lire → construire → nommer → coder → contrôler.** Un programme précis permet de retrouver la même figure, même si le dessin est tourné ou déplacé sur la feuille.
:::
''')
save('fiche_244.txt',r'''
Titre: Programmes de construction

<!-- optitab:1 -->
::: retenir Les instruments
Règle graduée : longueurs. Équerre : angles droits. Compas : cercle et report d'une longueur. Mêmes traits sur les côtés : longueurs égales ; petit carré : angle droit.
:::

::: methode Les tracés essentiels
- **Perpendiculaire par P** : un bord droit de l'équerre sur d ; glisser jusqu'à P ; tracer le long de l'autre bord.
- **Parallèle par P** : équerre alignée sur d, règle fixe contre elle ; glisser sans tourner jusqu'à P ; tracer dans la même direction.
- **Milieu** : placer le point sur le segment, à la moitié de sa longueur ; vérifier les deux moitiés.
- **Cercle** : piquer au centre, ouvrir au rayon ou jusqu'au point donné, tourner sans changer l'ouverture.
:::

::: methode Un programme clair
Lire en entier. Nommer les points dans l'ordre. Préciser les longueurs et le côté où placer les sommets. Garder les traits utiles, coder et contrôler.

Rectangle et carré : quatre angles droits. Triangle au compas : chaque arc conserve une distance. Quadrillage ou points : compter les intervalles. Logiciel : utiliser les outils de construction adaptés.
:::

::: attention
Ne pas mesurer l'écran. Ne pas confondre rayon et diamètre. Ne pas utiliser un point avant de l'avoir créé. Une figure inclinée garde ses propriétés.
:::
''')
EX=[]
def ex(i,title,diff,statement,qs,warning,sol):
 s=f'=== {title}\nId: {i}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{statement.strip()}\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for k,(h,m,steps,r) in enumerate(qs,1):
  s+=f'\n## Question {k} : {h}\n\n::: methode\n{m}\n:::\n'
  for sh,t in steps:s+=f'\n::: etape {sh}\n{t}\n:::\n'
  s+=f'\n::: resultat\n{r}\n:::\n'
 s+=f'\n::: attention Erreur fréquente\n{warning}\n:::\n\nSolution:\n<!-- optitab:1 -->\n{sol}\n'
 EX.append(s)

ex(4137,'Découverte - Placer un milieu et reporter une longueur','easy',r'''
Sur papier uni, tracer le segment [AB] de 6 cm. Le schéma donne seulement le départ ; ne pas mesurer l'écran.

[IMAGE_1]

1. Placer son milieu M en expliquant les mesures.
2. Avec le compas, reporter la longueur AM à partir de B sur la demi-droite qui part de B en s'éloignant de A. Nommer C le point obtenu. Décrire le geste.
3. Quelles sont les longueurs BC et AC ? Ajouter les codes utiles.
''',[
('Partager en deux','Le milieu appartient au segment et est à la même distance des extrémités.',[
('Mesurer',r'$6\div2=3$ cm. On place M sur [AB] à 3 cm de A, puis on contrôle $MB=6-3=3$ cm.')],r'$AM=MB=3$ cm.'),
('Reporter sans changer l’écartement','Le compas transporte une longueur.',[
('Déplacer le compas','On pique en A et on ouvre jusqu’à M. On garde cette ouverture, on pique en B, puis on marque C sur le prolongement au-delà de B.\n\n[IMAGE_2]')],r'$BC=AM=3$ cm ; l’ordre des points est A, M, B, C.'),
('Réunir les longueurs','C est au-delà de B : on ajoute les deux segments.',[
('Calculer et coder',r'$BC=3$ cm et $AC=AB+BC=6+3=9$ cm. On met les mêmes traits sur [AM], [MB] et [BC].')],r'$BC=3$ cm ; $AC=9$ cm.')],
'Ne pas reporter la longueur du segment entier : l’ouverture demandée est AM, soit la moitié de AB.',
'1. M à 3 cm de A et de B.\n2. Garder l’ouverture AM pour placer C au-delà de B.\n3. BC = 3 cm ; AC = 9 cm.')

ex(4138,'Découverte - Deux directions passant par un point','easy',r'''
Reproduire une droite d oblique et un point P extérieur à d, comme sur le croquis. A est un point de d. Préparer la règle et l'équerre.

[IMAGE_1]

1. Construire la perpendiculaire à d passant par P. Expliquer la position de l'équerre.
2. Construire la parallèle à d passant par P. Quel instrument doit rester fixe ?
3. Construire aussi la perpendiculaire à d passant par A. Quels codes ajouter ?
''',[
('Passer par P et couper à angle droit','Utiliser les deux bords du coin droit.',[
('Placer l’équerre','Un bord de l’angle droit est aligné sur d. On glisse l’équerre jusqu’à ce que l’autre bord passe par P. On trace cette droite et on code l’angle droit au croisement avec d.')],
'La droite construite passe par P et est perpendiculaire à d.'),
('Glisser sans tourner','Une règle maintient la direction pendant le déplacement.',[
('Tracer la parallèle','On aligne l’équerre sur d et on cale une règle contre elle. On garde la règle fixe, on fait glisser l’équerre jusqu’à P, puis on trace le long du bord parallèle à d.')],
'La règle reste fixe ; la droite obtenue passe par P sans couper d.'),
('Utiliser un point situé sur d','Le sommet de l’angle droit vient exactement en A.',[
('Coder les deux angles droits','On pose le coin de l’équerre en A et l’un de ses bords sur d. On trace le long de l’autre bord. On ajoute un petit carré en A et au pied de la perpendiculaire issue de P.\n\n[IMAGE_2]')],
'Deux perpendiculaires à d sont tracées ; chaque croisement avec d porte un code d’angle droit.')],
'Un trait qui passe par P ne suffit pas : il doit aussi avoir la direction demandée.',
'1. Équerre alignée sur d, autre bord par P.\n2. Règle fixe et équerre coulissante.\n3. Coin droit en A ; coder les angles droits.')

ex(4142,'Découverte - Remettre un triangle rectangle dans l’ordre','easy',r'''
Voici quatre cartes. Le triangle doit être rectangle en A, avec AB = 4 cm et AC = 3 cm, C au-dessus de la base.

| Carte | Instruction |
|---|---|
| a | Relier B à C et coder l'angle droit en A. |
| b | Tracer le segment [AB] de 4 cm. |
| c | Placer C sur la perpendiculaire, à 3 cm de A, au-dessus de la base. |
| d | Tracer la perpendiculaire à la droite (AB) passant par A. |

[IMAGE_1]

1. Mettre les cartes dans un ordre qui permet la construction. Justifier ce qui doit exister avant de placer C.
2. Exécuter le programme avec la règle et l'équerre, puis contrôler les données.
3. Peut-on échanger les cartes a et b ? Expliquer.
''',[
('Créer les objets avant de les utiliser','C doit être placé sur une droite déjà construite.',[
('Suivre les dépendances','On commence par b pour créer A et B, puis d pour tracer la perpendiculaire en A. La carte c place C sur cette droite. La carte a peut alors relier B à C.')],
'Ordre : b, d, c, a.'),
('Exécuter et contrôler','Le coin droit de l’équerre garantit l’angle en A.',[
('La figure obtenue','On mesure AB = 4 cm. On trace la perpendiculaire en A et on y place C à 3 cm au-dessus de la base. On joint B à C. On vérifie AB, AC et l’angle droit en A.\n\n[IMAGE_2]')],
'Triangle ABC rectangle en A, avec AB = 4 cm et AC = 3 cm.'),
('Vérifier si les points existent','On ne peut relier deux points avant de les avoir placés.',[
('Un échange impossible','Au début, B et C ne sont pas encore placés. La carte a ne peut donc pas devenir la première instruction.')],
'Non : la carte a utilise B et C, créés par les autres cartes.')],
'L’ordre des instructions dépend des objets déjà créés, pas de l’ordre des lettres des cartes.',
'1. b, d, c, a.\n2. Contrôler les deux longueurs et l’angle droit.\n3. Non, B et C doivent exister.')

ex(4140,'Entraînement - Du quadrillage au rectangle construit','medium',r'''
Sur du papier quadrillé à carreaux de 1 cm, A et B sont séparés par quatre intervalles sur une même ligne. Construire le rectangle ABCD, avec D et C deux intervalles au-dessus de A et B.

[IMAGE_1]

1. Placer D et C, relier les sommets dans l'ordre et donner les dimensions du rectangle.
2. Refaire le même rectangle sur papier uni. Décrire comment remplacer les lignes du quadrillage par des tracés à l'équerre.
3. Si un logiciel de géométrie est disponible, refaire ce rectangle avec ses outils de construction. Quels outils utiliser et quelles relations doivent rester vraies quand on déplace la base ? Sinon, décrire ces actions dans l'ordre.
''',[
('Compter les intervalles','Un carreau de côté 1 cm fournit une unité de longueur.',[
('Compléter le rectangle','On place D deux intervalles au-dessus de A, puis C deux intervalles au-dessus de B. On trace [AD], [BC] et [DC]. La base compte quatre intervalles, la largeur deux.\n\n[IMAGE_2]')],
'Rectangle de longueur 4 cm et de largeur 2 cm.'),
('Remplacer le support par les instruments','L’équerre donne les directions perpendiculaires.',[
('Sur papier uni','Tracer [AB] de 4 cm. Tracer les perpendiculaires à (AB) en A et B. Du même côté de (AB), placer D à 2 cm de A et C à 2 cm de B. Joindre D à C. Contrôler quatre angles droits et les dimensions.')],
'Le même rectangle est obtenu sans quadrillage.'),
('Construire des relations dans le logiciel','Les outils doivent imposer les propriétés, pas seulement donner une apparence.',[
('Une suite possible','Créer [AB] de 4 cm ; construire les perpendiculaires en A et B. Le cercle de centre A et de rayon 2 cm place D sur la première ; celui de centre B, même rayon, place C sur la seconde, du même côté. Relier les sommets. Déplacer ou tourner la base en conservant sa longueur : les largeurs restent de 2 cm et les quatre angles restent droits. Les noms exacts des boutons dépendent du logiciel.')],
'Outils segment de longueur donnée, perpendiculaire, cercle, intersection et segment ; contrôler les quatre angles droits et les dimensions.')],
'Compter cinq lignes espacées donne quatre intervalles, pas cinq centimètres.',
'1. Rectangle 4 cm sur 2 cm.\n2. Deux perpendiculaires et deux reports de 2 cm.\n3. Construire les relations avec les outils du logiciel, puis déplacer pour les tester.')

ex(4154,'Entraînement - Un carré incliné sur papier pointé','medium',r'''
Les points du support sont régulièrement espacés. À partir de A, B est deux intervalles à droite et un vers le haut ; D est un intervalle à gauche et deux vers le haut. Il n'est pas nécessaire de calculer la longueur des côtés inclinés.

[IMAGE_1]

1. Compléter C : partir de B et refaire le déplacement de A vers D ; vérifier en partant de D et en refaisant celui de A vers B.
2. Relier A, B, C, D et contrôler avec l'équerre et le compas que la figure est un carré.
3. Écrire un programme court permettant à un camarade de refaire ce carré sur le même support, sans voir le dessin.
''',[
('Réutiliser les mêmes déplacements','Les deux chemins doivent arriver sur le même point.',[
('Placer le sommet manquant','Depuis B, on va un intervalle à gauche et deux vers le haut. Depuis D, on va deux intervalles à droite et un vers le haut. On arrive au même point C.\n\n[IMAGE_2]')],
'C est un intervalle à gauche et deux au-dessus de B, ou deux à droite et un au-dessus de D.'),
('Vérifier la définition du carré','Il faut quatre côtés égaux et quatre angles droits.',[
('Contrôler','On tourne l’équerre pour la poser sur chacun des quatre sommets : les angles sont droits. Le compas réglé sur AB se reporte exactement sur BC, CD et DA. On code les quatre côtés et les quatre angles.')],
'ABCD est un carré incliné : quatre côtés égaux et quatre angles droits.'),
('Décrire les positions puis les segments','Préciser les déplacements dans les deux directions.',[
('Un programme possible','Placer A. Placer B deux intervalles à droite et un au-dessus de A. Placer D un intervalle à gauche et deux au-dessus de A. Depuis B, placer C un intervalle à gauche et deux au-dessus. Relier A, B, C, D, puis contrôler et coder le carré.')],
'Le programme fixe les quatre sommets, leur ordre de liaison et les contrôles.')],
'Les côtés d’un carré n’ont pas besoin d’être horizontaux ou verticaux.',
'1. Les deux déplacements donnent le même C.\n2. Quatre côtés égaux et quatre angles droits.\n3. Donner les déplacements, relier dans l’ordre et contrôler.')

ex(4139,'Entraînement - Un cercle passant par un point donné','medium',r'''
Sur papier uni, placer O et A à 2,5 cm l'un de l'autre. Garder ces deux points pour la construction.

[IMAGE_1]

1. Tracer le cercle de centre O passant par A. Décrire le réglage du compas.
2. Tracer le cercle de centre A passant par O. Faut-il changer l'ouverture ? Justifier.
3. Donner le rayon et le diamètre de chacun des deux cercles.
''',[
('Utiliser le centre et le point','Le rayon est la distance entre ces deux points.',[
('Tracer le premier cercle','Piquer en O, ouvrir jusqu’à A, puis tracer le cercle sans déplacer la pointe sèche ni modifier l’écartement.')],
'Cercle de centre O et de rayon OA = 2,5 cm.'),
('Échanger centre et point de passage','OA et AO désignent la même longueur.',[
('Reporter la même ouverture','On garde l’ouverture de 2,5 cm, on pique cette fois en A et on trace le second cercle ; il passe par O.\n\n[IMAGE_2]')],
'Non : même ouverture de 2,5 cm, avec un autre centre.'),
('Doubler chaque rayon','Un diamètre réunit deux rayons.',[
('Calculer',r'Pour chaque cercle, $2{,}5+2{,}5=5$ cm. Leurs centres sont différents, mais leurs rayons et leurs diamètres sont égaux.')],
'Chaque rayon mesure 2,5 cm et chaque diamètre 5 cm.')],
'Garder le même rayon ne signifie pas garder le même centre : ce sont deux cercles différents.',
'1. Piquer en O, ouvrir jusqu’à A.\n2. Piquer en A avec la même ouverture.\n3. Rayons 2,5 cm ; diamètres 5 cm.')

ex(4156,'Problème - Réparer un programme ambigu','medium',r'''
Deux élèves suivent cette consigne : « Tracer AB = 4 cm. En A et en B, tracer les perpendiculaires à la droite (AB). Placer D à 2 cm de A et C à 2 cm de B sur ces perpendiculaires. Relier A, B, C, D. Tracer un cercle de centre A de 4 cm. »

Ils obtiennent les deux placements représentés. Les longueurs AD et BC sont bien de 2 cm dans les deux cas.

[IMAGE_1]

1. Quel placement donne un rectangle ? Quelle précision manque dans la consigne ?
2. Pourquoi la dernière phrase sur le cercle est-elle ambiguë ? Donner les deux rayons possibles.
3. Réécrire le programme pour obtenir un rectangle et un cercle de rayon 4 cm.
''',[
('Comparer les positions','Les deux largeurs d’un rectangle doivent être du même côté de la base.',[
('Deux choix différents','Dans le placement 1, D et C sont du même côté de (AB) : les quatre côtés forment un rectangle. Dans le placement 2, D est au-dessus et C au-dessous : le tracé se croise et ne donne pas le rectangle demandé.\n\n[IMAGE_2]')],
'Placement 1 ; préciser « du même côté de la droite (AB) ». '),
('Préciser la grandeur','La mesure peut désigner un rayon ou un diamètre.',[
('Comparer les deux sens',r'Si $4$ cm est le rayon, l’ouverture du compas est $4$ cm. Si $4$ cm est le diamètre, le rayon vaut $4\div2=2$ cm.')],
'Rayon possible : 4 cm ou 2 cm, selon le sens choisi.'),
('Écrire sans laisser de choix involontaire','Préciser le côté et le rayon.',[
('Programme réparé','Tracer [AB] de 4 cm. Tracer les perpendiculaires à (AB) en A et B. Sur ces droites, du même côté de (AB), placer D à 2 cm de A et C à 2 cm de B. Relier A, B, C, D et contrôler les angles droits. Tracer le cercle de centre A et de rayon 4 cm.')],
'Le programme précise le placement des deux sommets et le rayon du cercle.')],
'Deux personnes peuvent respecter les mesures et produire des figures différentes si les positions ne sont pas précisées.',
'1. Placement 1 ; même côté de la base.\n2. Rayon 4 cm ou rayon 2 cm.\n3. Préciser « du même côté » et « de rayon 4 cm ».')

ex(4153,'Problème - Un sommet soumis à deux distances','hard',r'''
Construire sur papier uni un triangle ABC avec AB = 6 cm, AC = 4 cm et BC = 5 cm. Choisir C au-dessus de la base [AB] et garder les arcs utiles.

[IMAGE_1]

1. Après la base, quels centres et quels rayons choisir pour les deux arcs ?
2. Exécuter la construction, relier les sommets et contrôler les trois longueurs.
3. Un point placé à 4 cm de A suffit-il pour être C ? Expliquer le rôle du second arc et du choix « au-dessus ».
''',[
('Conserver deux distances différentes','Chaque arc impose une distance à son centre.',[
('Régler les deux ouvertures','Le premier arc est centré en A et a un rayon de 4 cm. Le second est centré en B et a un rayon de 5 cm. On change donc l’ouverture du compas entre les deux arcs.')],
'Centre A, rayon 4 cm ; centre B, rayon 5 cm.'),
('Choisir l’intersection commune','C doit appartenir aux deux arcs.',[
('Construire','Tracer [AB] de 6 cm. Tracer les arcs au-dessus de la base, nommer C leur intersection, puis tracer [AC] et [BC]. Contrôler au compas ou à la règle : AC = 4 cm, BC = 5 cm et AB = 6 cm.\n\n[IMAGE_2]')],
'Le triangle construit respecte les trois longueurs 6 cm, 4 cm et 5 cm.'),
('Utiliser toutes les contraintes','Une seule distance laisse beaucoup de choix.',[
('Pourquoi les deux arcs ?','Un point du premier arc est bien à 4 cm de A, mais pas forcément à 5 cm de B. Seule une intersection impose les deux distances. Les cercles complets se coupent au-dessus et au-dessous de la base : la précision « au-dessus » choisit l’un des deux sommets possibles.')],
'Non : il faut les deux distances et la bonne position par rapport à la base.')],
'Ne pas utiliser le rayon 4 cm pour les deux arcs : les longueurs AC et BC sont différentes.',
'1. Deux arcs : centre A, rayon 4 cm ; centre B, rayon 5 cm.\n2. C à l’intersection au-dessus.\n3. Le second arc impose BC et « au-dessus » choisit la position.')

ex(4143,'Problème - Écrire le programme d’une maison','hard',r'''
Le modèle est formé d'un carré ABCD de côté 4 cm, avec [DC] en haut, et d'un triangle DCT équilatéral à l'extérieur du carré. Les codes indiquent les longueurs égales et les angles droits.

[IMAGE_1]

1. Écrire les instructions pour construire le carré avec la règle et l'équerre.
2. Compléter le programme pour obtenir le toit avec le compas ; préciser l'intersection choisie.
3. Construire la maison et expliquer comment vérifier le toit sans mesurer les angles.
''',[
('Commencer par la partie qui porte le toit','Le segment [DC] doit exister avant le triangle DCT.',[
('Construire le carré','Tracer [AB] horizontal de 4 cm. Tracer les perpendiculaires à (AB) en A et B. Au-dessus de (AB), placer D à 4 cm de A et C à 4 cm de B. Relier D à C ; contrôler et coder le carré.')],
'Carré ABCD de côté 4 cm, avec [DC] en haut.'),
('Construire un triangle équilatéral','Les trois côtés doivent mesurer 4 cm.',[
('Ajouter les deux arcs','Tracer au-dessus de [DC] un arc de centre D et de rayon 4 cm, puis un arc de centre C et de même rayon. Nommer T leur intersection au-dessus de [DC], à l’extérieur du carré. Tracer [DT] et [CT].\n\n[IMAGE_2]')],
'Toit DCT construit à l’extérieur du carré, au-dessus de [DC].'),
('Comparer trois longueurs','Le compas contrôle l’égalité des côtés.',[
('Vérifier et coder','Le côté DC mesure 4 cm, comme le côté du carré. Le premier arc garantit DT = 4 cm et le second CT = 4 cm. On reporte la même ouverture sur les trois côtés et on ajoute les mêmes codes : DCT est équilatéral.')],
'DC = DT = CT = 4 cm : le toit est bien équilatéral.')],
'L’autre intersection des deux cercles est à l’intérieur du carré : elle ne forme pas le toit extérieur demandé.',
'1. Construire le carré de 4 cm.\n2. Deux arcs de rayon 4 cm centrés en D et C ; T au-dessus.\n3. Contrôler DC = DT = CT = 4 cm.')

ex(4151,'Synthèse - Transmettre le programme d’un badge','hard',r'''
On veut reproduire ce badge sur papier uni : un carré ABCD de côté 4 cm, ses deux diagonales qui se coupent en O, et le cercle de centre O et de rayon 1 cm.

[IMAGE_1]

1. Écrire un programme complet, avec les instruments utiles, pour quelqu'un qui ne voit pas le modèle.
2. Exécuter le programme. Quels contrôles permettent de valider le carré et le cercle ?
3. Peut-on tracer le cercle avant de construire les diagonales dans ce programme ? Quel est le diamètre du cercle ?
''',[
('Organiser les constructions','On commence par le carré, puis on crée le centre du cercle.',[
('Une rédaction possible','Avec la règle, tracer [AB] de 4 cm. Avec l’équerre, tracer les perpendiculaires à (AB) en A et B. Du même côté, placer D à 4 cm de A et C à 4 cm de B ; joindre D à C. Tracer les diagonales [AC] et [BD], puis nommer O leur intersection. Au compas, tracer le cercle de centre O et de rayon 1 cm.')],
'Carré → diagonales → intersection O → cercle.'),
('Contrôler chaque objet','Vérifier les données, pas seulement l’apparence.',[
('Contrôler le badge','Les quatre côtés doivent mesurer 4 cm et les quatre angles être droits. Les diagonales joignent les sommets opposés ; O est leur intersection. Le compas piqué en O garde l’ouverture de 1 cm sur tout le cercle. On ajoute les codes du carré.\n\n[IMAGE_2]')],
'Quatre côtés de 4 cm, quatre angles droits, deux diagonales et un cercle de centre O, rayon 1 cm.'),
('Respecter la création du centre','Le point O doit être défini avant de servir de centre.',[
('Ordre et diamètre',r'Non : dans ce programme, les diagonales servent à placer O. Il faut les construire d’abord. Le diamètre du cercle vaut $1+1=2$ cm.')],
'Le cercle vient après les diagonales ; son diamètre mesure 2 cm.')],
'Le rayon du petit cercle n’est pas la moitié du côté du carré : il est fixé à 1 cm par la consigne.',
'1. Carré, diagonales, O, cercle.\n2. Vérifier côtés, angles, centre et ouverture du compas.\n3. Non ; diamètre 2 cm.')
save('exercices.txt','\n===\n\n'.join(EX))
kept={4137,4138,4142,4140,4154,4139,4156,4153,4143,4151}
meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'))
save('exercices_retires.txt','\n'.join(f"{e['id']} # Variante remplacée par une tâche distincte de construction, de contrôle ou de rédaction dans les dix exercices retenus." for e in meta['exercices'] if e['id'] not in kept))
print('305 : cours, fiche, dix exercices et trente questions rédigés localement.')
