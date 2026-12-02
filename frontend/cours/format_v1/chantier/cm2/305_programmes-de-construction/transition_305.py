# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 305 (CM2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM2 avait déjà 10 exercices : aucun retrait.
# verif_305_origine : constructions recalculées, une méthode et un résultat par question, « À retenir » par
# exercice, logiciel traité, correspondance des images.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}

ETAPES[4137] = r"""
## Question 1 : Partager en deux

::: methode
Le milieu est sur le segment, à la moitié de sa longueur.
:::

::: etape
$6\div2=3$ : placer M à $3$ cm de A, puis vérifier MB.
:::

[IMAGE:tr4137_q1_corrige]

::: resultat
M à $3$ cm de A et de B.
:::

::: attention Erreur fréquente
Placer M à $3$ cm de A mais hors du segment.
:::

## Question 2 : Reporter sans changer l'écartement

::: methode
Prendre AM au compas, puis piquer en B.
:::

::: etape
Arc sur la demi-droite au-delà de B : il coupe en C.
:::

[IMAGE_2]

::: resultat
C est au-delà de B, avec $BC=AM$.
:::

::: attention Erreur fréquente
Reporter du côté de A : C tomberait sur M.
:::

## Question 3 : Réunir les longueurs

::: methode
Additionner les longueurs bout à bout.
:::

::: etape
$BC=3$ cm ; $AC=6+3=9$.
:::

::: resultat
$BC=3$ cm et $AC=9$ cm.
:::

::: attention Erreur fréquente
Oublier les codes : AM, MB et BC portent le même.
:::

## Question 4 : Un nouveau milieu

::: methode
Calculer MC, puis chercher le point à égale distance.
:::

::: etape
$MC=3+3=6$ ; B est à $3$ cm de M et de C.
:::

[IMAGE_3]

::: resultat
$MC=6$ cm ; B est le milieu de [MC].
:::

::: attention Erreur fréquente
Répondre M : il est une extrémité de [MC].
:::

::: retenir À retenir
Le milieu partage un segment en deux longueurs égales ; le compas reporte une longueur sans la mesurer.
:::
"""

ETAPES[4138] = r"""
## Question 1 : Perpendiculaire par P

::: methode
Un bord de l'angle droit sur d, l'autre bord par P.
:::

::: etape
Glisser l'équerre le long de d jusqu'à P, puis tracer.
:::

::: resultat
Équerre alignée sur d, autre bord passant par P.
:::

::: attention Erreur fréquente
Tracer le long du grand côté de l'équerre.
:::

## Question 2 : Glisser sans tourner

::: methode
Règle fixe, équerre qui glisse contre elle.
:::

::: etape
L'équerre part de d et glisse jusqu'à P, sans tourner.
:::

::: resultat
La règle reste fixe ; l'équerre glisse.
:::

::: attention Erreur fréquente
Laisser tourner l'équerre : la droite n'est plus parallèle.
:::

## Question 3 : Un point situé sur d

::: methode
Coin droit de l'équerre exactement sur A.
:::

::: etape
Un bord sur d, tracer le long de l'autre bord, coder.
:::

[IMAGE_2]

::: resultat
Perpendiculaire en A ; coder les angles droits.
:::

::: attention Erreur fréquente
Oublier le petit carré du codage.
:::

## Question 4 : Deux perpendiculaires à d

::: methode
Utiliser la propriété des perpendiculaires à une même droite.
:::

::: etape
Les deux droites sont perpendiculaires à d.
:::

[IMAGE_3]

::: resultat
Oui, elles sont parallèles.
:::

::: attention Erreur fréquente
Croire qu'elles sont perpendiculaires entre elles.
:::

::: retenir À retenir
Perpendiculaire : angle droit avec d. Parallèle : même direction que d.
:::
"""

ETAPES[4142] = r"""
## Question 1 : Créer avant d'utiliser

::: methode
Un point ou une droite doit exister avant d'être utilisé.
:::

::: etape
[AB] d'abord, puis la perpendiculaire, puis C, enfin [BC].
:::

[IMAGE:tr4142_q1_corrige]

::: resultat
Ordre b, d, c, a.
:::

::: attention Erreur fréquente
Commencer par la carte a : B et C n'existent pas.
:::

## Question 2 : Exécuter et contrôler

::: methode
Construire, puis vérifier chaque donnée.
:::

::: etape
$AB=4$ cm, $AC=3$ cm, angle droit en A à l'équerre.
:::

[IMAGE_2]

::: resultat
Triangle rectangle en A, données vérifiées.
:::

::: attention Erreur fréquente
Placer l'angle droit en B.
:::

## Question 3 : Échanger a et b ?

::: methode
Vérifier que les points de la carte existent.
:::

::: etape
La carte a relie B à C : il faut d'abord [AB] et C.
:::

::: resultat
Non, impossible.
:::

::: attention Erreur fréquente
Penser que l'ordre des cartes est libre.
:::

## Question 4 : Changer une position

::: methode
Trouver la carte qui fixe la position de C.
:::

::: etape
La carte c dit « au-dessus » : on écrit « au-dessous ».
:::

[IMAGE_3]

::: resultat
Modifier la carte c : C au-dessous de la base.
:::

::: attention Erreur fréquente
Changer la carte d : la perpendiculaire reste la même.
:::

::: retenir À retenir
Dans un programme, chaque objet est créé avant d'être utilisé.
:::
"""

ETAPES[4140] = r"""
## Question 1 : Compter les intervalles

::: methode
Compter les intervalles, pas les lignes.
:::

::: etape
AB : $4$ intervalles ; D et C : $2$ intervalles au-dessus.
:::

[IMAGE_2]

::: resultat
Rectangle de $4$ cm sur $2$ cm.
:::

::: attention Erreur fréquente
Compter $5$ lignes au lieu de $4$ intervalles.
:::

## Question 2 : Sur papier uni

::: methode
L'équerre remplace les lignes, le compas les carreaux.
:::

::: etape
Perpendiculaires en A et B ; reporter $2$ cm sur chacune.
:::

[IMAGE:tr4140_q2_corrige]

::: resultat
Deux perpendiculaires et deux reports de $2$ cm.
:::

::: attention Erreur fréquente
Placer D et C de part et d'autre de la base.
:::

## Question 3 : Avec un logiciel

::: methode
Dans le logiciel : outils perpendiculaire, cercle, polygone.
:::

::: etape
Le logiciel garde les relations : on déplace A ou B pour vérifier.
:::

::: resultat
Les angles droits et les largeurs de $2$ cm restent vrais.
:::

::: attention Erreur fréquente
Tracer à vue : la figure se déforme quand on déplace un point.
:::

## Question 4 : Du rectangle au carré

::: methode
Un carré a quatre côtés égaux.
:::

::: etape
AB a $4$ intervalles : AD aussi.
:::

[IMAGE_3]

::: resultat
$4$ intervalles au-dessus de A.
:::

::: attention Erreur fréquente
Garder $2$ intervalles : on obtient encore le rectangle.
:::

::: retenir À retenir
Le support change la façon de construire, pas les propriétés de la figure.
:::
"""

ETAPES[4154] = r"""
## Question 1 : Les mêmes déplacements

::: methode
Refaire depuis B le déplacement de A vers D.
:::

::: etape
Depuis B : $1$ à gauche, $2$ vers le haut. Depuis D : $2$ à droite, $1$ vers le haut.
:::

[IMAGE_2]

::: resultat
Les deux chemins donnent le même point C.
:::

::: attention Erreur fréquente
Compter les points au lieu des intervalles.
:::

## Question 2 : Vérifier le carré

::: methode
Compas pour les côtés, équerre pour les angles.
:::

::: etape
Le compas ouvert à AB passe par D ; l'angle en A est droit.
:::

[IMAGE:tr4154_q2_corrige]

::: resultat
Quatre côtés égaux et quatre angles droits.
:::

::: attention Erreur fréquente
Contrôler un seul sommet.
:::

## Question 3 : Un programme court

::: methode
Décrire les déplacements, puis les tracés.
:::

::: etape
Placer A ; B et D par leurs déplacements ; C ; relier ; contrôler.
:::

[IMAGE:tr4154_q3_corrige]

::: resultat
Déplacements, puis relier A, B, C, D et contrôler.
:::

::: attention Erreur fréquente
Écrire « faire un carré penché » sans déplacement.
:::

## Question 4 : Tourner sans déformer

::: methode
Une rotation ne change ni les longueurs ni les angles.
:::

::: etape
Les côtés gardent leur longueur, les angles restent droits.
:::

[IMAGE_3]

::: resultat
Oui, c'est toujours un carré.
:::

::: attention Erreur fréquente
Le prendre pour un losange parce qu'il est penché.
:::

::: retenir À retenir
Un carré incliné reste un carré : on le contrôle à l'équerre et au compas.
:::
"""

ETAPES[4139] = r"""
## Question 1 : Le centre et le point

::: methode
Pointe sur le centre, crayon sur le point.
:::

::: etape
Piquer en O, ouvrir jusqu'à A, tourner.
:::

[IMAGE:tr4139_q1_corrige]

::: resultat
Écartement OA : le cercle passe par A.
:::

::: attention Erreur fréquente
Piquer en A pour le cercle de centre O.
:::

## Question 2 : Échanger centre et point

::: methode
Le rayon est la distance entre les deux points.
:::

::: etape
AO et OA sont la même longueur : on garde l'écartement, on pique en A.
:::

[IMAGE_2]

::: resultat
Même ouverture, pointe en A.
:::

::: attention Erreur fréquente
Rouvrir le compas « au hasard ».
:::

## Question 3 : Rayon et diamètre

::: methode
Diamètre = deux rayons.
:::

::: etape
Rayon $2{,}5$ cm ; diamètre $2{,}5+2{,}5$ cm.
:::

[IMAGE:tr4139_q3_corrige]

::: resultat
Rayons $2{,}5$ cm ; diamètres $5$ cm.
:::

::: attention Erreur fréquente
Donner $2{,}5$ cm pour le diamètre.
:::

## Question 4 : Les points communs

::: methode
Un point d'un cercle est à la distance du rayon de son centre.
:::

::: etape
Chaque point commun est sur les deux cercles.
:::

[IMAGE_3]

::: resultat
À $2{,}5$ cm de O et à $2{,}5$ cm de A.
:::

::: attention Erreur fréquente
Mesurer sur l'écran au lieu de raisonner.
:::

::: retenir À retenir
Cercle de centre O passant par A : rayon OA.
:::
"""

ETAPES[4156] = r"""
## Question 1 : Comparer les positions

::: methode
Regarder le côté de la base où sont D et C.
:::

::: etape
Placement 1 : du même côté. Placement 2 : de part et d'autre.
:::

[IMAGE_2]

::: resultat
Placement 1 ; il manque « du même côté de (AB) ».
:::

::: attention Erreur fréquente
Accuser les longueurs : elles sont justes.
:::

## Question 2 : Préciser la grandeur

::: methode
« De $4$ cm » : rayon ou diamètre ?
:::

::: etape
Rayon $4$ cm, ou diamètre $4$ cm et rayon $2$ cm.
:::

[IMAGE:tr4156_q2_corrige]

::: resultat
Rayon $4$ cm ou rayon $2$ cm.
:::

::: attention Erreur fréquente
Croire qu'un cercle « de $4$ cm » est clair.
:::

## Question 3 : Écrire sans ambiguïté

::: methode
Ajouter les mots qui suppriment les choix.
:::

::: etape
« D et C du même côté de (AB) » ; « cercle de centre A et de rayon $4$ cm ».
:::

::: resultat
Programme précisé : même côté, rayon $4$ cm.
:::

::: attention Erreur fréquente
Ajouter un dessin au lieu de préciser les mots.
:::

## Question 4 : Les côtés opposés

::: methode
Dans un rectangle, les côtés opposés sont égaux.
:::

::: etape
DC est opposé à AB, qui mesure $4$ cm.
:::

[IMAGE_3]

::: resultat
$DC=4$ cm.
:::

::: attention Erreur fréquente
Mesurer le dessin au lieu de justifier.
:::

::: retenir À retenir
Un bon programme ne laisse aucun choix involontaire : position et rayon sont précisés.
:::
"""

ETAPES[4153] = r"""
## Question 1 : Deux distances

::: methode
Chaque arc garde une distance à une extrémité.
:::

::: etape
Arc de centre A et de rayon $4$ cm ; arc de centre B et de rayon $5$ cm.
:::

::: resultat
Centre A, rayon $4$ cm ; centre B, rayon $5$ cm.
:::

::: attention Erreur fréquente
Inverser les rayons : on obtient un autre triangle.
:::

## Question 2 : L'intersection commune

::: methode
C est sur les deux arcs, au-dessus de [AB].
:::

::: etape
Relier C à A et B ; contrôler $6$, $4$ et $5$ cm.
:::

[IMAGE_2]

::: resultat
C à l'intersection au-dessus ; longueurs vérifiées.
:::

::: attention Erreur fréquente
Effacer les arcs : ils prouvent la construction.
:::

## Question 3 : Toutes les contraintes

::: methode
Une seule distance laisse tout un arc de points.
:::

::: etape
Le second arc garde $2$ points ; « au-dessus » en choisit un.
:::

[IMAGE:tr4153_q3_corrige]

::: resultat
Non : il faut aussi $BC=5$ cm et « au-dessus ».
:::

::: attention Erreur fréquente
Placer C n'importe où à $4$ cm de A.
:::

## Question 4 : Des arcs trop courts

::: methode
Comparer $4+1$ à la base.
:::

::: etape
$4+1=5$, moins que $6$ : les arcs ne se rencontrent pas.
:::

[IMAGE_3]

::: resultat
Non, impossible.
:::

::: attention Erreur fréquente
Forcer le dessin en tordant un côté.
:::

::: retenir À retenir
Un sommet soumis à deux distances : deux arcs, une intersection choisie.
:::
"""

ETAPES[4143] = r"""
## Question 1 : Le carré d'abord

::: methode
Construire la partie qui porte le toit.
:::

::: etape
[AB] de $4$ cm ; perpendiculaires en A et B ; D et C à $4$ cm ; relier.
:::

::: resultat
Carré ABCD de côté $4$ cm.
:::

::: attention Erreur fréquente
Commencer par le toit : D et C n'existent pas.
:::

## Question 2 : Le triangle équilatéral

::: methode
Deux arcs de rayon DC, centrés en D et en C.
:::

::: etape
Écartement $4$ cm ; T est l'intersection hors du carré.
:::

[IMAGE_2]

::: resultat
T au-dessus de [DC], à $4$ cm de D et de C.
:::

::: attention Erreur fréquente
Choisir l'intersection dans le carré.
:::

## Question 3 : Vérifier le toit

::: methode
Comparer trois longueurs au compas.
:::

::: etape
Le compas ouvert à DC donne aussi DT et CT.
:::

::: resultat
$DC=DT=CT=4$ cm.
:::

::: attention Erreur fréquente
Mesurer les angles au lieu des côtés.
:::

## Question 4 : Faire le tour

::: methode
Compter les segments du contour, sans [DC].
:::

::: etape
$5$ segments de $4$ cm : $5\times4=20$.
:::

[IMAGE_3]

::: resultat
$20$ cm.
:::

::: attention Erreur fréquente
Compter [DC] : on trouverait $24$ cm.
:::

::: retenir À retenir
Construire d'abord ce qui porte la suite ; l'équilatéral se fait avec deux arcs de même rayon.
:::
"""

ETAPES[4151] = r"""
## Question 1 : Organiser les constructions

::: methode
Carré, diagonales, centre, cercle : dans cet ordre.
:::

::: etape
Chaque étape utilise un point déjà placé.
:::

[IMAGE:tr4151_q1_corrige]

::: resultat
Carré, diagonales, O, cercle de rayon $1$ cm.
:::

::: attention Erreur fréquente
Oublier la longueur du côté ou le rayon.
:::

## Question 2 : Contrôler chaque objet

::: methode
Équerre, compas, règle.
:::

::: etape
Quatre côtés de $4$ cm, quatre angles droits, O au croisement, rayon $1$ cm.
:::

[IMAGE_2]

::: resultat
Côtés, angles, centre et rayon contrôlés.
:::

::: attention Erreur fréquente
Contrôler le carré et oublier le cercle.
:::

## Question 3 : Le centre d'abord

::: methode
Le centre doit exister avant le cercle.
:::

::: etape
O vient des diagonales ; diamètre $2\times1=2$.
:::

::: resultat
Non ; diamètre $2$ cm.
:::

::: attention Erreur fréquente
Placer O « à peu près » au milieu.
:::

## Question 4 : Le mauvais rayon

::: methode
Comparer OA au rayon demandé.
:::

::: etape
OA va jusqu'au sommet : bien plus que $1$ cm.
:::

[IMAGE_3]

::: resultat
Non : le rayon doit être $1$ cm.
:::

::: attention Erreur fréquente
Choisir un point de passage au lieu du rayon.
:::

::: retenir À retenir
Un programme suit l'ordre de création des points et donne chaque mesure.
:::
"""

ALT = {
    "cours_instruments": "Règle graduée pour mesurer et tracer, équerre pour l'angle droit, compas pour le cercle et le report.",
    "cours_vocabulaire": "Segment [AB] arrêté en A et B, droite (AB) prolongée des deux côtés, demi-droite [AB) d'origine A.",
    "cours_meme_cote": "C et D du même côté de la droite (AB), puis C et D de part et d'autre.",
    "cours_equilateral": "Triangle équilatéral : deux arcs de rayon AB centrés en A et en B se coupent en C.",
    "305_cours_triangle_compas": "Triangle de côtés six, quatre et cinq centimètres construit avec deux arcs de rayons différents.",
    "tr4137_q1_corrige": "Règle graduée sous le segment AB de 6 cm : M à 3 cm de A et de B.",
    "tr4142_q1_corrige": "Les quatre cartes dans l'ordre : base, perpendiculaire en A, point C, côté BC.",
    "tr4140_q2_corrige": "Sur papier uni : perpendiculaires en A et B à l'équerre, D et C reportés au compas à 2 cm.",
    "tr4154_q2_corrige": "Contrôle du carré incliné : arc de compas de A passant par B et D, angle droit en A.",
    "tr4154_q3_corrige": "Déplacements sur papier pointé : de A vers B 2 à droite et 1 en haut, de A vers D 1 à gauche et 2 en haut.",
    "tr4139_q1_corrige": "Compas pointe en O et crayon en A : le cercle de centre O passe par A.",
    "tr4139_q3_corrige": "Cercle de rayon 2,5 cm : son diamètre mesure 2,5 + 2,5 = 5 cm.",
    "tr4156_q2_corrige": "Deux cercles de centre A : rayon 4 cm, et diamètre 4 cm soit rayon 2 cm.",
    "tr4153_q3_corrige": "Tous les points à 4 cm de A forment un arc ; l'arc à 5 cm de B en garde deux, C est au-dessus.",
    "tr4151_q1_corrige": "Programme du badge en quatre étapes : carré, diagonales, centre O, cercle.",
}
