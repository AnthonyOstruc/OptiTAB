# -*- coding: utf-8 -*-
"""Rédaction originale CM2 : solides, patrons et assemblages, sans base de données."""
from pathlib import Path
import re,json
D=Path(__file__).resolve().parent
def save(n,s):
 s=re.sub(r'(\$[^$\n]+\$|\d) +(cm|cubes)\b',lambda m:m[1]+'\u00a0'+m[2],s.strip()+'\n');(D/n).write_text(s,encoding='utf8')
save('cours_308.txt',r'''
Titre: Solides et patrons

<!-- optitab:1 -->
::: objectifs
- Nommer et décrire les solides usuels.
- Compter aussi les faces, arêtes et sommets cachés.
- Reconnaître des patrons de cube et de pavé ; construire un patron de cube.
- Compter des assemblages de cubes et comprendre leurs différentes vues.
:::

## I. Des objets qui occupent de la place

Un dé, une boîte, une balle et un cornet n'ont pas la même forme. Ce sont des objets de l'espace : on peut les tourner pour voir leurs différents côtés. Leur dessin sur la feuille représente un **solide**.

[IMAGE_1]

::: definition Les sept noms à connaître
- **Cube** : six faces carrées de même taille.
- **Pavé droit** : six faces rectangulaires, égales deux à deux sur les côtés opposés. Le cube est un pavé particulier.
- **Boule** : toute sa surface est courbe.
- **Cylindre** : deux bases en forme de disques superposables et une surface courbe autour.
- **Cône** : une base en forme de disque et une surface courbe qui rejoint une pointe.
- **Pyramide** : une base polygonale et des faces latérales triangulaires qui se rejoignent au sommet principal.
- **Prisme droit** : deux bases polygonales superposables, parallèles, et des faces latérales rectangulaires.
:::

::: retenir
Un **polyèdre** est un solide dont toutes les faces sont des polygones plans. Le cube, le pavé, la pyramide et le prisme droit sont des polyèdres. La boule, le cône et le cylindre ont une surface courbe : ils ne le sont pas.
:::

## II. Décrire un polyèdre

::: definition
Une **face** est l'une des surfaces planes polygonales du polyèdre. Une **arête** est un segment où se rejoignent deux faces. Un **sommet** est un point où se rejoignent des arêtes.
:::

[IMAGE_2]

::: methode Ne rien oublier dans un dessin
Compter les faces en tournant l'objet ou en imaginant son arrière. Compter chaque arête une seule fois. Repérer tous les sommets. En perspective, les arêtes cachées sont tracées **en pointillés** : elles existent même si on ne les voit pas sur l'objet.
:::

| Solide | Description |
|---|---|
| Cube | 6 faces carrées ; 12 arêtes ; 8 sommets |
| Pavé droit | 6 faces rectangulaires ; 12 arêtes ; 8 sommets |
| Prisme droit à bases triangulaires | 5 faces : 2 triangles et 3 rectangles ; 9 arêtes ; 6 sommets |
| Pyramide à base carrée | 5 faces : 1 carré et 4 triangles ; 8 arêtes ; 5 sommets |

[IMAGE_3]

::: attention
Le nombre de faces seul ne donne pas toujours le nom du solide. Le prisme à bases triangulaires et la pyramide à base carrée ont tous deux cinq faces ; leurs faces et leurs sommets sont différents. Sur un dessin en perspective, une face rectangulaire peut paraître inclinée : elle reste rectangulaire dans le solide.
:::

## III. Du solide au patron

::: definition
Un **patron** est un assemblage de faces planes, attachées par des côtés, qui permet de former le solide par pliage. Les faces ferment le solide **sans se superposer et sans laisser de trou**. Les languettes de collage ajoutées à l'extérieur ne sont pas des faces.
:::

::: methode Reconnaître et construire un patron de cube
Il faut six carrés de même taille, disposés de façon à former six faces différentes après pliage. Six carrés ne suffisent pas à garantir un patron : essayer le pliage, mentalement puis avec une maquette si nécessaire. Pour construire, tracer les carrés à la règle et à l'équerre sur quadrillage, vérifier les côtés, découper le contour et plier les lignes intérieures.
:::

[IMAGE_4]

::: exemple Sur ce patron numéroté
Les carrés 1, 2, 3, 4 forment une bande ; 5 est au-dessus de 2 et 6 au-dessous. Au pliage, les faces opposées sont 1 et 3, 2 et 4, 5 et 6. Deux faces opposées sont en face l'une de l'autre dans le cube ; elles n'ont pas d'arête commune.
:::

## IV. Reconnaître un patron de pavé

::: methode
Repérer les six rectangles et leurs dimensions. Chercher les trois paires de faces opposées, superposables deux à deux. Contrôler les longueurs des côtés qui se rejoignent et la disposition des faces. Tester le pliage : le bon nombre de rectangles ne suffit pas.
:::

[IMAGE_5]

::: exemple Pavé de 4 cm sur 3 cm sur 2 cm
Deux faces mesurent 4 cm sur 3 cm ; deux mesurent 4 cm sur 2 cm ; deux mesurent 3 cm sur 2 cm. Dans le patron dessiné, les paires opposées sont A/C, B/D et E/F. Les six rectangles ferment le pavé.
:::

## V. Compter un assemblage de cubes

::: methode
Choisir une organisation : compter **étage par étage** ou **pile par pile**, puis additionner. Inclure les cubes cachés qui portent les cubes du dessus. Une face visible n'est pas un cube : un même cube peut montrer plusieurs faces.
:::

[IMAGE_6]

::: exemple
L'assemblage dessiné occupe quatre places au sol. Trois piles contiennent un cube et la quatrième deux cubes : $1+1+1+2=5$ cubes. Le cube du haut repose sur un autre cube : il ne flotte pas.
:::

## VI. Changer de point de vue

::: definition
La **vue de dessus** indique les places occupées au sol. La **vue de face**, la **vue de gauche** et la **vue de droite** montrent ce que l'on voit en regardant bien en face du côté choisi. Certains cubes peuvent en cacher d'autres.
:::

[IMAGE_7]

::: methode Lire ou construire des vues
Repérer l'avant et l'arrière de l'assemblage. Pour la vue de face, regarder les hauteurs visibles de gauche à droite. Pour une vue de côté, tenir compte de l'ordre avant/arrière indiqué. Pour la vue de dessus, marquer chaque place occupée une seule fois, quelle que soit la hauteur de sa pile. Comparer ensuite toutes les vues : une seule peut laisser plusieurs assemblages possibles.
:::

::: retenir
**Nommer → décrire → compter → vérifier.** Un patron doit se fermer correctement. Une vue ne montre pas tous les cubes : croiser les points de vue et compter aussi ceux qui sont cachés.
:::
''')
save('fiche_246.txt',r'''
Titre: Solides et patrons

<!-- optitab:1 -->
::: retenir Sept solides
Cube, pavé droit, boule, cylindre, cône, pyramide, prisme droit. Un polyèdre a seulement des faces polygonales planes. La boule, le cylindre et le cône ont une surface courbe.
:::

| Polyèdre | Faces | Arêtes | Sommets |
|---|---|---|---|
| Cube ou pavé | 6 | 12 | 8 |
| Prisme à bases triangulaires | 5 | 9 | 6 |
| Pyramide à base carrée | 5 | 8 | 5 |

::: methode Patrons
Cube : six carrés égaux, qui forment six faces différentes au pliage. Pavé : six rectangles, avec trois paires de faces opposées superposables. Vérifier dimensions et positions ; ni trou ni superposition. Les languettes ne sont pas des faces.
:::

::: methode Assemblages et vues
Compter étage par étage ou pile par pile, cubes cachés compris. La vue de dessus montre les places occupées ; les vues de face, de gauche et de droite montrent les hauteurs visibles depuis chaque côté. Repérer l'avant et l'arrière.
:::

::: attention
Une face visible n'est pas un cube. Les pointillés représentent des arêtes cachées. Six carrés ou six rectangles ne garantissent pas, à eux seuls, un patron correct.
:::
''')
EX=[]
def ex(i,title,diff,st,qs,w,sol):
 s=f'=== {title}\nId: {i}\nDifficulté: {diff}\n\nÉnoncé:\n<!-- optitab:1 -->\n{st.strip()}\n\nÉtapes:\n<!-- optitab:1 -->\n'
 for k,(h,m,steps,r) in enumerate(qs,1):
  s+=f'\n## Question {k} : {h}\n\n::: methode\n{m}\n:::\n'
  for sh,t in steps:s+=f'\n::: etape {sh}\n{t}\n:::\n'
  s+=f'\n::: resultat\n{r}\n:::\n'
 s+=f'\n::: attention Erreur fréquente\n{w}\n:::\n\nSolution:\n<!-- optitab:1 -->\n{sol}\n';EX.append(s)

ex(4179,'Découverte - Reconnaître les sept solides','easy',r'''
Les dessins représentent sept solides. Les arêtes cachées de certains solides sont en pointillés.

[IMAGE_1]

1. Nommer A, B et C en donnant une propriété de chacun.
2. Nommer D, E, F et G ; distinguer les bases et les surfaces courbes lorsqu'il y en a.
3. Quels dessins représentent des polyèdres ? Justifier les trois exclusions.
''',[
('Chercher les propriétés','Regarder la nature des faces ou de la surface.',[('Les trois premiers','A est un cube : ses six faces sont des carrés égaux. B est un pavé droit : ses six faces sont rectangulaires, opposées deux à deux. C est une boule : toute sa surface est courbe.')],
'A cube ; B pavé droit ; C boule.'),
('Comparer bases et faces latérales','Des bases en disque ne sont pas des bases polygonales.',[('Les quatre autres','D est un cylindre : deux bases en disque et une surface courbe autour. E est un cône : une base en disque et une surface courbe rejoignant une pointe. F est une pyramide : une base et des faces triangulaires rejoignant un sommet. G est un prisme droit à bases triangulaires : deux triangles superposables et trois faces rectangulaires.\n\n[IMAGE_2]')],
'D cylindre ; E cône ; F pyramide ; G prisme droit.'),
('Garder seulement les faces planes polygonales','Un polyèdre ne comporte pas de surface courbe.',[('Classer','A, B, F et G n’ont que des faces polygonales planes. C, D et E ont une surface courbe : ce ne sont pas des polyèdres.')],
'Polyèdres : A, B, F, G. Exclus : C, D, E.')],
'Le cylindre a deux bases, mais ce sont des disques : ce n’est pas un prisme droit à bases polygonales.',
'1. A cube, B pavé droit, C boule.\n2. D cylindre, E cône, F pyramide, G prisme droit.\n3. A, B, F, G sont des polyèdres.')

ex(4182,'Découverte - Compter aussi les éléments cachés','easy',r'''
Observer le cube et le pavé droit en perspective. Les pointillés indiquent des arêtes cachées.

[IMAGE_1]

1. Sur le cube, compter les faces, les arêtes et les sommets, même cachés.
2. Faire le même inventaire pour le pavé. Qu'est-ce qui change dans la forme des faces ?
3. Sur chaque dessin, trois arêtes sont cachées. Combien d'arêtes sont en trait plein ? Les pointillés sont-ils de vraies arêtes du solide ?
''',[
('Organiser l’inventaire','Compter aussi l’arrière et le dessous.',[('Le cube','Il possède six faces carrées : devant, derrière, gauche, droite, dessus, dessous. On compte quatre arêtes autour de la face de devant, quatre autour de celle de derrière et quatre qui les relient : douze arêtes. Quatre sommets devant et quatre derrière donnent huit sommets.')],
'Cube : 6 faces, 12 arêtes, 8 sommets.'),
('Comparer les deux solides','La forme des faces change, pas leur nombre.',[('Le pavé','On retrouve six faces, douze arêtes et huit sommets. Les faces sont des rectangles, opposés deux à deux ; elles ne sont pas toutes des carrés comme dans le cube.\n\n[IMAGE_2]')],
'Pavé : 6 faces, 12 arêtes, 8 sommets ; faces rectangulaires.'),
('Séparer visible et caché','Toutes les arêtes appartiennent au solide.',[('Soustraire',r'$12-3=9$ arêtes sont en trait plein. Les trois autres existent aussi ; le dessinateur les indique en pointillés car elles sont cachées.')],
'Neuf arêtes visibles et trois cachées sur chaque dessin ; douze au total.')],
'Ne pas compter seulement les trois faces que le dessin laisse voir.',
'1. Cube : 6, 12, 8.\n2. Pavé : 6, 12, 8, faces rectangulaires.\n3. Neuf traits pleins et trois arêtes cachées qui existent bien.')

ex(4180,'Découverte - Comparer un prisme et une pyramide','easy',r'''
Le solide P est un prisme droit à bases triangulaires. Le solide Q est une pyramide à base carrée. Les éléments cachés sont en pointillés.

[IMAGE_1]

1. Décrire les faces de P, puis compter ses arêtes et ses sommets.
2. Faire de même pour Q.
3. Pourquoi « il a cinq faces » ne permet-il pas de choisir entre P et Q ? Quelle information les distingue immédiatement ?
''',[
('Séparer les deux bases des faces latérales','Le prisme garde deux triangles superposables.',[('Inventorier P','Deux bases triangulaires et trois faces rectangulaires donnent cinq faces. Trois sommets sur chaque base donnent six sommets. Trois arêtes sur chaque triangle et trois arêtes reliant les triangles donnent neuf arêtes.')],
'P : 5 faces, 9 arêtes, 6 sommets ; deux bases triangulaires.'),
('Repérer la base et le sommet principal','Chaque côté de la base porte une face triangulaire.',[('Inventorier Q','Une base carrée et quatre faces triangulaires donnent cinq faces. Quatre sommets sur la base et le sommet principal donnent cinq sommets. Quatre arêtes de base et quatre qui montent au sommet donnent huit arêtes.\n\n[IMAGE_2]')],
'Q : 5 faces, 8 arêtes, 5 sommets ; une base carrée et un sommet principal.'),
('Chercher une information qui distingue','Un même nombre de faces peut correspondre à deux solides.',[('Comparer','P et Q ont tous deux cinq faces. En revanche, P a six sommets et Q cinq. La nature des faces distingue aussi deux triangles et trois rectangles d’un carré et quatre triangles.')],
'Le nombre de faces est insuffisant ; le nombre de sommets ou la nature des faces permet de choisir.')],
'Le mot « base » ne signifie pas toujours « face qui repose sur la table » : on peut tourner le solide.',
'1. P : 5 faces, 9 arêtes, 6 sommets.\n2. Q : 5 faces, 8 arêtes, 5 sommets.\n3. Cinq faces ne suffit pas ; comparer sommets ou nature des faces.')

ex(4190,'Entraînement - Six carrés suffisent-ils pour un cube ?','medium',r'''
Chaque disposition contient six carrés égaux. Reproduire les trois dispositions avec des carrés de papier ou sur une feuille, puis imaginer ou essayer le pliage.

[IMAGE_1]

1. La disposition A peut-elle former un cube ? Décrire comment ses faces se placent.
2. Pourquoi la bande B de six carrés ne convient-elle pas ?
3. Pourquoi le rectangle C de deux rangées de trois carrés ne convient-il pas ? Quelle règle générale retenir ?
''',[
('Essayer de former six faces différentes','Une face sert de départ et les autres se relèvent autour.',[('Le patron A','Dans A, on prend comme face de départ le carré de la bande qui touche celui du haut et celui du bas. Ses voisins à gauche, à droite, au-dessus et au-dessous se relèvent. Le dernier carré de la bande ferme la face opposée. Les six faces occupent des places différentes.\n\n[IMAGE_2]')],
'A est un patron de cube.'),
('Contrôler les places après pliage','Une bande qui tourne autour du cube ne fabrique pas les deux faces manquantes.',[('La bande B','Les quatre premiers carrés peuvent faire le tour des quatre faces latérales. Les deux suivants reviennent sur des faces déjà occupées au lieu de fermer le dessus et le dessous : ils se superposent.')],
'B n’est pas un patron : superposition de faces et deux ouvertures.'),
('Observer les coins et tester le pliage','Au sommet d’un cube, trois faces se rencontrent.',[('Le bloc C','Dans C, quatre carrés se touchent autour d’un même coin intérieur. Ces quatre carrés ne peuvent pas devenir quatre faces distinctes autour d’un sommet du cube, où seulement trois faces se rencontrent. Le pliage provoque une superposition.')],
'C n’est pas un patron. Il faut six carrés égaux dans une disposition qui se ferme sans trou ni superposition.')],
'Compter six carrés est nécessaire, mais il faut aussi vérifier la disposition et le pliage.',
'1. A convient.\n2. B se superpose sans fermer deux faces.\n3. C ne se plie pas en cube ; vérifier le pliage, pas seulement le nombre de carrés.')

ex(4183,'Entraînement - Construire un cube de deux centimètres','medium',r'''
Construire un patron du cube dont chaque arête mesure 2 cm. Le modèle indique la disposition et les numéros des six faces ; il n'est pas à mesurer sur l'écran.

[IMAGE_1]

1. Tracer ce patron sur papier quadrillé avec des carrés de 2 cm de côté. Décrire les contrôles à faire avant de découper.
2. Par pliage, trouver les trois paires de faces opposées.
3. Découper puis plier le patron. Quelle sera la longueur de chaque arête du cube ? Une languette de collage est-elle une septième face ?
''',[
('Mesurer les carrés, garder la disposition','Les six faces doivent être des carrés égaux.',[('Tracer et contrôler','Tracer quatre carrés de 2 cm de côté en bande et les numéroter 1, 2, 3, 4. Ajouter le carré 5 au-dessus de 2 et le carré 6 au-dessous. Avec la règle et l’équerre, vérifier chaque côté de 2 cm et tous les angles droits. Ne pas découper les côtés communs, qui seront pliés.')],
'Six carrés de 2 cm, disposés comme le modèle.'),
('Suivre les faces pendant le pliage','Deux faces opposées n’ont pas d’arête commune.',[('Former les paires','En prenant 2 comme face de départ, 1 et 3 se retrouvent face à face ; 5 et 6 aussi. La face 4 ferme le cube en face de 2.\n\n[IMAGE_2]')],
'Faces opposées : 1/3, 2/4 et 5/6.'),
('Former le solide','Les côtés des carrés deviennent les arêtes du cube.',[('Plier et fermer','Découper seulement le contour extérieur, plier les côtés communs et vérifier que les six faces se ferment sans se couvrir. Chaque arête mesure 2 cm. Une languette ajoutée à l’extérieur sert uniquement à coller : elle n’est pas une face.')],
'Arêtes de 2 cm ; le cube garde six faces, sans compter les languettes.')],
'Ne pas découper les lignes intérieures : les six faces doivent rester attachées.',
'1. Six carrés de 2 cm avec angles droits, même disposition.\n2. 1/3, 2/4, 5/6.\n3. Arêtes 2 cm ; une languette n’est pas une face.')

ex(4184,'Entraînement - Lire le patron d’un pavé','medium',r'''
Le dessin représente un patron de pavé droit de dimensions 4 cm, 3 cm et 2 cm. Les dimensions de chaque rectangle sont indiquées.

[IMAGE_1]

1. Classer les six rectangles par dimensions : combien de chaque sorte ?
2. Repérer les trois paires de faces opposées après pliage.
3. Expliquer pourquoi les côtés qui se rejoignent ont la bonne longueur et pourquoi le pavé se ferme.
''',[
('Chercher les rectangles superposables','Les faces opposées d’un pavé ont les mêmes dimensions.',[('Trois tailles','A et C mesurent 4 cm sur 2 cm. B et D mesurent 3 cm sur 2 cm. E et F mesurent 4 cm sur 3 cm. Cela fait deux rectangles de chaque sorte.')],
'Deux faces 4 sur 2 ; deux faces 3 sur 2 ; deux faces 4 sur 3, en centimètres.'),
('Suivre la bande au pliage','Les quatre rectangles de la bande entourent les côtés du pavé.',[('Trois paires','A et C se retrouvent devant et derrière ; B et D sur les deux côtés ; E et F ferment les deux ouvertures restantes. Les faces opposées sont donc A/C, B/D et E/F.\n\n[IMAGE_2]')],
'Paires opposées : A/C, B/D, E/F.'),
('Vérifier les bords qui se rencontrent','Une fermeture correcte ne laisse ni écart ni recouvrement.',[('Fermer le pavé','La bande a partout une largeur de 2 cm : ses côtés communs ont la même longueur. Elle entoure une ouverture de 4 cm sur 3 cm. E et F ont justement ces dimensions ; leurs côtés de 4 cm et 3 cm rejoignent les bords correspondants de la bande.')],
'Les six faces ferment un pavé de dimensions 4 cm, 3 cm et 2 cm, sans trou ni superposition.')],
'Deux rectangles de même aire ne seraient pas forcément superposables : comparer leurs longueurs de côtés.',
'1. Deux rectangles de chaque taille.\n2. A/C, B/D, E/F.\n3. La bande de hauteur 2 cm est fermée par deux rectangles 4 cm sur 3 cm.')

ex(4198,'Problème - Réparer un patron incomplet','hard',r'''
Le patron du pavé de 4 cm sur 3 cm sur 2 cm a perdu sa face F. L'emplacement libre est indiqué en pointillés. Trois pièces sont proposées : X mesure 4 cm sur 3 cm ; Y mesure 3 cm sur 2 cm ; Z mesure 4 cm sur 2 cm.

[IMAGE_1]

1. Quelle paire de faces opposées est incomplète ? En déduire les dimensions de F.
2. Quelle pièce choisir ? Expliquer pourquoi chacune des deux autres ne ferme pas l'ouverture.
3. Placer la bonne pièce à l'emplacement prévu et expliquer pourquoi il faut contrôler aussi sa position, et pas seulement compter six rectangles.
''',[
('Chercher la face qui n’a plus sa partenaire','Les faces opposées doivent être superposables.',[('Retrouver F','A/C et B/D forment déjà deux paires. E reste seule ; F doit donc avoir les mêmes dimensions que E, soit 4 cm sur 3 cm.')],
'La paire E/F est incomplète ; F mesure 4 cm sur 3 cm.'),
('Comparer chaque pièce à l’ouverture','Les deux dimensions doivent convenir.',[('Éliminer Y et Z','X mesure 4 cm sur 3 cm : elle convient. Y n’a que 3 cm sur 2 cm et Z 4 cm sur 2 cm : chacune est trop courte dans une direction et laisserait une partie de l’ouverture découverte.')],
'Choisir X ; Y et Z ne possèdent pas les deux dimensions nécessaires.'),
('Vérifier l’emplacement et le pliage','Une bonne face doit être reliée au bon côté.',[('Refermer','On place X à l’emplacement F en pointillés, avec son côté de 4 cm contre le côté de 4 cm de A. Au pliage, elle se retrouve opposée à E. Dans une autre position, des faces pourraient se superposer ou laisser une ouverture : le nombre six ne suffit pas.\n\n[IMAGE_2]')],
'X remplace F au bord prévu ; les six faces ferment le pavé.')],
'Ne pas choisir une pièce seulement parce qu’elle « ressemble à un rectangle » : contrôler les deux dimensions et le côté de rattachement.',
'1. Paire E/F ; F de 4 cm sur 3 cm.\n2. Pièce X.\n3. Placer son côté de 4 cm contre A à l’emplacement F et contrôler le pliage.')

ex(4199,'Problème - Compter les cubes derrière les faces visibles','hard',r'''
Le rangement est entièrement rempli de petits cubes, sans trou : trois cubes de gauche à droite, deux de l'avant vers l'arrière et deux étages. L'avant est indiqué sur le dessin.

[IMAGE_1]

1. Compter les cubes d'un étage, puis ceux de tout le rangement.
2. Dessiner sur quadrillage la vue de face et la vue de dessus. Combien de colonnes et de rangées chacune montre-t-elle ?
3. Dessiner les vues de gauche et de droite. Pourquoi ne faut-il pas additionner les nombres de carrés visibles dans toutes les vues pour compter les cubes ?
''',[
('Compter par étages complets','Chaque étage contient deux rangées de trois cubes.',[('Un étage puis deux',r'Un étage contient $3+3=6$ cubes. Les deux étages sont complets : $6+6=12$ cubes, y compris ceux qui sont cachés.')],
'Six cubes par étage ; douze cubes au total.'),
('Changer de point de vue','De face on voit les hauteurs ; de dessus les places occupées au sol.',[('Deux dessins','La vue de face est un rectangle de trois colonnes et deux rangées de carrés. La vue de dessus est aussi un rectangle de trois colonnes et deux rangées, mais ses rangées représentent la profondeur, pas les étages.\n\n[IMAGE_2]')],
'Face : 3 colonnes, 2 rangées de hauteur. Dessus : 3 colonnes, 2 rangées de profondeur.'),
('Regarder par les deux côtés','La largeur visible de côté correspond à la profondeur.',[('Gauche et droite','Chaque vue de côté est un carré de deux colonnes et deux rangées. Un même cube peut apparaître dans plusieurs vues, et certains restent cachés : additionner les carrés des vues compterait plusieurs fois certains cubes sans garantir de compter les autres.')],
'Gauche et droite : 2 colonnes sur 2 rangées chacune. On compte les cubes dans l’assemblage, pas les faces vues.')],
'Le dessin de face ne montre pas à lui seul les cubes placés derrière.',
'1. Six par étage, douze au total.\n2. Face 3 sur 2 ; dessus 3 sur 2.\n3. Chaque côté 2 sur 2 ; ne pas additionner les faces des vues.')

ex(4195,'Problème - Le jeu des portraits incomplets','hard',r'''
Quatre solides sont proposés : A un cube ; B un pavé droit non cubique ; C un prisme droit à bases triangulaires ; D une pyramide à base carrée.

[IMAGE_1]

1. « J'ai cinq faces et six sommets. » Quel solide convient ? Justifier.
2. « J'ai cinq faces, huit arêtes et cinq sommets. » Quel solide convient ?
3. « J'ai six faces et huit sommets. » Peut-on choisir un seul solide ? Proposer une question supplémentaire qui distingue les deux possibilités.
''',[
('Croiser deux informations','Le seul nombre de faces ne suffit pas ; le nombre de sommets aide.',[('Le premier portrait','C possède deux triangles et trois rectangles, donc cinq faces, et trois sommets sur chaque base, donc six. D a aussi cinq faces, mais seulement cinq sommets.')],
'Le solide C, prisme droit à bases triangulaires.'),
('Vérifier tout le portrait','La base carrée et le sommet principal donnent l’inventaire.',[('Le deuxième portrait','D possède une face carrée et quatre triangulaires : cinq faces. Quatre arêtes autour de la base et quatre vers le sommet font huit arêtes. Quatre sommets à la base plus le sommet principal font cinq sommets.\n\n[IMAGE_2]')],
'Le solide D, pyramide à base carrée.'),
('Repérer une information insuffisante','Cube et pavé ont le même nombre de faces et de sommets.',[('Compléter le portrait','A et B ont tous deux six faces et huit sommets. On peut demander : « Toutes les faces sont-elles des carrés de même taille ? » Oui pour A ; non pour le pavé non cubique B.')],
'Deux possibilités, A et B. La nature des faces permet de les distinguer.')],
'Un portrait doit donner assez de propriétés pour qu’un seul solide corresponde.',
'1. C.\n2. D.\n3. A et B restent possibles ; demander si toutes les faces sont des carrés égaux.')

ex(4196,'Synthèse - Reconstruire un assemblage à partir de ses vues','hard',r'''
Un assemblage contient des piles verticales de petits cubes posées sur la table, sans cube suspendu ni trou dans une pile. Il n'y a que deux places de gauche à droite et deux de l'avant à l'arrière. Les quatre vues sont données. Dans les vues de côté, les mots « avant » et « arrière » indiquent le sens de lecture.

[IMAGE_1]

1. Combien de places au sol sont occupées ? Quelle hauteur maximale peut avoir une pile de droite, d'après la vue de face ?
2. Retrouver la hauteur de chaque pile et construire l'assemblage avec des cubes ou le dessiner. Justifier la position de la pile de deux cubes.
3. Combien de cubes faut-il ? Vérifier que les quatre vues de l'assemblage reconstruit sont celles données.
''',[
('Croiser dessus et face','La vue de dessus donne les places ; la vue de face borne les hauteurs.',[('Lire les deux premières vues','Les quatre places du carré deux sur deux sont occupées : chaque pile contient au moins un cube. La vue de face ne monte qu’à un cube dans la colonne de droite : chacune des deux piles de droite a donc exactement un cube.')],
'Quatre places occupées ; les deux piles de droite ont chacune un cube.'),
('Utiliser aussi les vues de côté','La vue de gauche distingue les places de l’avant de celles de l’arrière.',[('Déterminer les quatre piles','À l’arrière, la vue de côté ne montre qu’un cube de haut : les deux piles arrière ont chacune un cube. La vue de face exige une hauteur de deux cubes à gauche et la vue de côté l’exige à l’avant. La seule place possible pour cette pile de deux est donc devant à gauche. Les trois autres piles ont un cube.\n\n[IMAGE_2]')],
'Devant à gauche : deux cubes ; devant à droite, derrière à gauche et derrière à droite : un cube chacune.'),
('Compter puis vérifier tous les côtés','Chaque vue doit correspondre, pas seulement la première.',[('Additionner',r'$2+1+1+1=5$ cubes.'),('Comparer les quatre vues','Dessus : quatre places occupées. Face : hauteur deux à gauche et un à droite. Gauche : hauteur deux à l’avant et un à l’arrière. Droite : les mêmes hauteurs dans l’ordre arrière puis avant, comme indiqué. L’assemblage convient aux quatre vues.')],
'Cinq cubes ; les quatre vues sont conformes.')],
'Une seule vue peut cacher plusieurs piles : il faut utiliser le dessus et les deux directions de regard pour fixer les hauteurs.',
'1. Quatre places ; les piles de droite sont de hauteur un.\n2. Deux cubes devant à gauche, un sur chacune des trois autres places.\n3. Cinq cubes ; vérifier dessus, face, gauche et droite.')
save('exercices.txt','\n===\n\n'.join(EX))
kept={4179,4182,4180,4190,4183,4184,4198,4199,4195,4196}
meta=json.loads((D/'source_en_ligne/meta.json').read_text(encoding='utf8'))
save('exercices_retires.txt','\n'.join(f"{e['id']} # Variante remplacée par une tâche distincte d'identification, patron, dénombrement ou vues parmi les dix exercices retenus." for e in meta['exercices'] if e['id'] not in kept))
print('307 : cours, fiche, dix exercices et trente questions rédigés localement.')
