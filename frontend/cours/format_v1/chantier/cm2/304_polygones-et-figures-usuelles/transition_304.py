# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 304 (CM2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM2 avait déjà 10 exercices : aucun retrait.
# verif_304_origine : égalités des textes, propriétés des figures recalculées en fractions exactes, une méthode et un
# résultat par question, correspondance des images.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}

ETAPES[4116] = r"""
## Question 1 : Reconnaître un contour fermé

::: methode
Un polygone est fermé et formé uniquement de segments.
:::

::: etape
A, B, C et D sont fermés et faits de segments. E est ouvert ; F est courbe.
:::

::: resultat
Polygones : A, B, C, D. E est ouvert, F est un cercle.
:::

::: attention Erreur fréquente
Prendre le cercle pour un polygone : son contour est courbe.
:::

## Question 2 : Compter en suivant le bord

::: methode
Suivre le contour et compter les segments.
:::

::: etape
A : $3$, B : $4$, C : $5$, D : $6$ côtés, autant de sommets.
:::

[IMAGE_2]

::: resultat
Triangle, quadrilatère, pentagone, hexagone.
:::

::: attention Erreur fréquente
Compter deux fois le point de départ.
:::

## Question 3 : Le creux et la rotation

::: methode
Numéroter les côtés, puis recompter après rotation.
:::

::: etape
C a $5$ côtés avec son creux ; tourné, il en a toujours $5$.
:::

[IMAGE:tr4116_q3_corrige]

::: resultat
Non : ni le creux ni la rotation ne changent le nombre de côtés.
:::

::: attention Erreur fréquente
Oublier les deux côtés du creux.
:::

## Question 4 : Huit sommets

::: methode
Un polygone a autant de côtés que de sommets.
:::

::: etape
$8$ sommets, donc $8$ côtés.
:::

[IMAGE_3]

::: resultat
$8$ côtés : un octogone.
:::

::: attention Erreur fréquente
Confondre octogone ($8$) et hexagone ($6$).
:::

::: retenir
Polygone : contour fermé de segments ; on le nomme d'après son nombre de côtés.
:::
"""

ETAPES[4123] = r"""
## Question 1 : Contrôler le parallélisme

::: methode
Équerre sur une droite, règle fixe, faire glisser l'équerre.
:::

::: etape
L'équerre glisse de d à e sans tourner : même direction.
:::

[IMAGE_2]

::: resultat
d et e sont parallèles.
:::

::: attention Erreur fréquente
Juger à l'œil sur l'écran.
:::

## Question 2 : Contrôler les angles droits

::: methode
Coin de l'équerre au point commun, un bord sur f.
:::

::: etape
L'autre bord suit d ; de même pour e.
:::

[IMAGE:tr4123_q2_corrige]

::: resultat
d et e sont perpendiculaires à f.
:::

::: attention Erreur fréquente
Poser le coin à côté du point d'intersection.
:::

## Question 3 : Mettre les relations en mots

::: methode
Traduire chaque symbole par une phrase.
:::

::: etape
$d//e$ : même direction, jamais de point commun. $d\perp f$ : elles se coupent à angle droit.
:::

::: resultat
Parallèles : même direction. Perpendiculaires : angle droit.
:::

::: attention Erreur fréquente
Croire que deux droites qui ne se coupent pas sur le dessin sont parallèles.
:::

## Question 4 : Deux perpendiculaires

::: methode
Utiliser $d\perp f$ et $e\perp f$.
:::

::: etape
Deux droites perpendiculaires à la même droite ont la même direction.
:::

[IMAGE_3]

::: resultat
Oui, d et e sont parallèles.
:::

::: attention Erreur fréquente
Penser que d et e sont perpendiculaires entre elles.
:::

::: retenir
Deux droites perpendiculaires à une même droite sont parallèles.
:::
"""

ETAPES[4117] = r"""
## Question 1 : Relier les codes aux définitions

::: methode
Lire chaque code : petit carré, traits égaux.
:::

::: etape
T1 : un angle droit. T2 : deux côtés codés. T3 : trois côtés codés.
:::

::: resultat
T1 rectangle, T2 isocèle, T3 équilatéral.
:::

::: attention Erreur fréquente
Nommer d'après l'allure, sans lire les codes.
:::

## Question 2 : Les angles égaux

::: methode
Isocèle : angles de la base égaux. Équilatéral : trois angles égaux.
:::

::: etape
Dans T2, les angles aux extrémités de la base ; dans T3, les trois.
:::

[IMAGE_2]

::: resultat
T2 : deux angles à la base. T3 : trois angles.
:::

::: attention Erreur fréquente
Coder l'angle du sommet principal de T2.
:::

## Question 3 : Cumuler les noms

::: methode
Vérifier chaque définition séparément.
:::

::: etape
Trois côtés égaux : il y en a au moins deux. Un angle droit et deux côtés égaux sont compatibles.
:::

[IMAGE:tr4117_q3_corrige]

::: resultat
Oui aux deux : équilatéral donc isocèle ; rectangle isocèle possible.
:::

::: attention Erreur fréquente
Croire qu'un triangle n'a qu'un seul nom.
:::

## Question 4 : Deux angles droits ?

::: methode
Imaginer deux côtés perpendiculaires à la même base.
:::

::: etape
Ils seraient parallèles : ils ne se rejoindraient jamais.
:::

[IMAGE_3]

::: resultat
Non, pas de troisième sommet.
:::

::: attention Erreur fréquente
Dessiner un « triangle » ouvert en haut.
:::

::: retenir
Les codes donnent la famille ; un triangle peut avoir deux noms, jamais deux angles droits.
:::
"""

ETAPES[4118] = r"""
## Question 1 : Utiliser toutes les conditions

::: methode
Lire les angles droits puis les côtés égaux.
:::

::: etape
A : $4$ angles droits. B : $4$ côtés égaux. C : les deux.
:::

[IMAGE_2]

::: resultat
A rectangle, B losange, C carré.
:::

::: attention Erreur fréquente
Appeler B un carré : il n'a pas d'angle droit.
:::

## Question 2 : Comparer les définitions

::: methode
Tester C avec chaque définition.
:::

::: etape
C a $4$ angles droits et $4$ côtés égaux. A n'a pas $4$ côtés égaux ; B n'a pas d'angle droit.
:::

[IMAGE:tr4118_q2_corrige]

::: resultat
C est rectangle et losange ; ni A ni B.
:::

::: attention Erreur fréquente
Penser qu'un carré n'est pas un rectangle.
:::

## Question 3 : Lire les propriétés

::: methode
Comparer les côtés opposés, puis les angles de B.
:::

::: etape
Les trois figures ont leurs côtés opposés parallèles et égaux. Dans B, les angles opposés portent le même code.
:::

::: resultat
Côtés opposés parallèles et égaux ; angles opposés de B égaux.
:::

::: attention Erreur fréquente
Dire que les quatre angles du losange sont égaux.
:::

## Question 4 : Rectangle et losange

::: methode
Chercher un rectangle sans quatre côtés égaux.
:::

::: etape
Un rectangle de $6$ cm sur $3$ cm n'a pas $4$ côtés égaux.
:::

[IMAGE_3]

::: resultat
Non, sauf si c'est un carré.
:::

::: attention Erreur fréquente
Généraliser à partir du carré.
:::

::: retenir
Le carré est à la fois rectangle et losange ; les autres non.
:::
"""

ETAPES[4119] = r"""
## Question 1 : Repérer les côtés parallèles

::: methode
Chercher une paire de côtés opposés parallèles.
:::

::: etape
AB // DC et EF // HG ; les autres côtés ne sont pas parallèles.
:::

::: resultat
Bases AB et DC, EF et HG : deux trapèzes.
:::

::: attention Erreur fréquente
Prendre deux côtés voisins pour des bases.
:::

## Question 2 : Le trapèze rectangle

::: methode
Chercher deux angles droits.
:::

::: etape
ABCD a des angles droits en A et en D ; EFGH n'en a pas.
:::

[IMAGE_2]

::: resultat
ABCD est un trapèze rectangle.
:::

::: attention Erreur fréquente
Se fier à l'orientation au lieu des codes.
:::

## Question 3 : Ne pas confondre

::: methode
Contrôler les quatre angles et les deux bases.
:::

::: etape
L'angle en C est obtus ; AB mesure $6$ cm et DC $4$ cm.
:::

[IMAGE:tr4119_q3_corrige]

::: resultat
Non, pas un rectangle ; les bases peuvent être différentes.
:::

::: attention Erreur fréquente
Croire qu'un trapèze rectangle a quatre angles droits.
:::

## Question 4 : Le rectangle, un trapèze ?

::: methode
Appliquer la définition : au moins une paire parallèle.
:::

::: etape
Le rectangle en a deux paires.
:::

[IMAGE_3]

::: resultat
Oui, c'est un trapèze particulier.
:::

::: attention Erreur fréquente
Penser que « au moins une » interdit deux paires.
:::

::: retenir
Trapèze : au moins deux côtés opposés parallèles ; rectangle : en plus deux angles droits.
:::
"""

ETAPES[4120] = r"""
## Question 1 : Comparer au rayon

::: methode
Sur le cercle : distance au centre égale au rayon.
:::

::: etape
$OM=2$ cm, $ON=3$ cm, $OP=4$ cm ; seul N est à $3$ cm.
:::

[IMAGE:tr4120_q1_corrige]

::: resultat
Seul N appartient au cercle.
:::

::: attention Erreur fréquente
Juger sur le dessin au lieu des distances.
:::

## Question 2 : Le disque

::: methode
Disque : distance au centre inférieure ou égale au rayon.
:::

::: etape
M, N et O conviennent ; P est à $4$ cm. O est à $0$ cm.
:::

[IMAGE_2]

::: resultat
M, N et O dans le disque ; O pas sur le cercle.
:::

::: attention Erreur fréquente
Exclure N du disque : le contour en fait partie.
:::

## Question 3 : Les symboles

::: methode
$\in$ : appartient ; $\notin$ : n'appartient pas.
:::

::: etape
M est à $2$ cm : pas sur le cercle. N : dans le disque. P : dehors.
:::

::: resultat
M $\notin$ cercle ; N $\in$ disque ; P $\notin$ disque.
:::

::: attention Erreur fréquente
Inverser $\in$ et $\notin$.
:::

## Question 4 : Le point R

::: methode
Comparer $OR$ au rayon.
:::

::: etape
$OR=3$ cm, égal au rayon.
:::

[IMAGE_3]

::: resultat
R est sur le cercle et dans le disque.
:::

::: attention Erreur fréquente
Choisir l'un ou l'autre : le cercle fait partie du disque.
:::

::: retenir
On décide avec la distance au centre : égale au rayon, sur le cercle ; inférieure ou égale, dans le disque.
:::
"""

ETAPES[4129] = r"""
## Question 1 : Partir des définitions

::: methode
Rayon : du centre au cercle. Diamètre : corde par le centre.
:::

::: etape
[OD] part du centre ; [AB] passe par O ; [AC] relie deux points sans passer par O.
:::

[IMAGE_2]

::: resultat
Rayon [OD], diamètre [AB], corde [AC].
:::

::: attention Erreur fréquente
Appeler diamètre une corde qui ne passe pas par O.
:::

## Question 2 : Réunir deux rayons

::: methode
Le diamètre est fait de deux rayons.
:::

::: etape
$OA=4$ cm et $OB=4$ cm, donc $4+4=8$.
:::

::: resultat
$AB=8$ cm.
:::

::: attention Erreur fréquente
Donner $4$ cm : c'est le rayon.
:::

## Question 3 : Segment et courbe

::: methode
Comparer la forme, puis lire le rayon.
:::

::: etape
[AC] est droite, l'arc est courbe. C est sur le cercle : $OC=4$ cm.
:::

[IMAGE:tr4129_q3_corrige]

::: resultat
Deux objets différents ; $OC=4$ cm.
:::

::: attention Erreur fréquente
Confondre la corde et l'arc.
:::

## Question 4 : La plus longue corde

::: methode
Une corde qui passe par le centre est la plus longue.
:::

::: etape
C'est un diamètre : $2\times4=8$.
:::

[IMAGE_3]

::: resultat
Un diamètre, $8$ cm.
:::

::: attention Erreur fréquente
Choisir une corde qui ne passe pas par O.
:::

::: retenir
Le diamètre vaut deux rayons ; c'est la plus longue corde.
:::
"""

ETAPES[4132] = r"""
## Question 1 : Chercher une condition

::: methode
Rectangle : quatre angles droits.
:::

::: etape
L'angle en B est obtus : une condition manque.
:::

[IMAGE_2]

::: resultat
Non : c'est un contre-exemple à la phrase de Sami.
:::

::: attention Erreur fréquente
Se contenter des côtés opposés égaux.
:::

## Question 2 : Toute la définition

::: methode
Contrôler chaque angle avec l'équerre.
:::

::: etape
Phrase juste : « un quadrilatère qui a quatre angles droits est un rectangle ».
:::

::: resultat
Vérifier les quatre angles droits à l'équerre.
:::

::: attention Erreur fréquente
Mesurer les côtés à la règle pour trouver un angle droit.
:::

## Question 3 : Les angles de ABCD

::: methode
Poser l'équerre à chaque sommet.
:::

::: etape
A et C sont aigus ; B et D sont obtus.
:::

[IMAGE:tr4132_q3_corrige]

::: resultat
Aucun angle droit.
:::

::: attention Erreur fréquente
Tester un seul angle et conclure pour les quatre.
:::

## Question 4 : Le carré

::: methode
Vérifier les deux conditions sur le carré.
:::

::: etape
Côtés opposés égaux : oui. Quatre angles droits : oui.
:::

[IMAGE_3]

::: resultat
Oui et oui : un carré est un rectangle.
:::

::: attention Erreur fréquente
Croire qu'un carré ne peut pas être un rectangle.
:::

::: retenir
Une seule propriété ne suffit pas : on vérifie toute la définition.
:::
"""

ETAPES[4135] = r"""
## Question 1 : Deux distances imposées

::: methode
Ouvrir le compas à $5$ cm sur la règle.
:::

::: etape
Arc centré en A, puis arc centré en B, sans changer l'écartement.
:::

[IMAGE:tr4135_q1_corrige]

::: resultat
Centres A et B ; rayon $5$ cm.
:::

::: attention Erreur fréquente
Ouvrir le compas à $4$ cm, la longueur de la base.
:::

## Question 2 : Joindre puis vérifier

::: methode
Joindre l'intersection du haut à A et à B.
:::

::: etape
$AC=5$ cm et $BC=5$ cm : deux côtés égaux.
:::

[IMAGE_2]

::: resultat
Triangle isocèle en C.
:::

::: attention Erreur fréquente
Effacer les arcs : ils prouvent la construction.
:::

## Question 3 : L'autre intersection

::: methode
Contrôler les deux distances au compas.
:::

::: etape
Le point du bas est aussi à $5$ cm de A et de B.
:::

[IMAGE_3]

::: resultat
Oui, il convient aussi.
:::

::: attention Erreur fréquente
Croire qu'il n'existe qu'une solution.
:::

## Question 4 : Des arcs trop petits

::: methode
Comparer $2+2$ à la base.
:::

::: etape
$2+2=4$ : les arcs se touchent sur la base.
:::

[IMAGE_4]

::: resultat
Non, on n'obtient pas de vrai triangle.
:::

::: attention Erreur fréquente
Prendre le point de contact pour un sommet.
:::

::: retenir
Deux côtés de même longueur : deux arcs de même rayon, centrés aux extrémités de la base.
:::
"""

ETAPES[4136] = r"""
## Question 1 : Les quatre angles droits

::: methode
Base à la règle, perpendiculaires à l'équerre.
:::

::: etape
$AB=6$ cm ; perpendiculaires en A et B ; $AD=BC=4$ cm ; tracer [DC].
:::

::: resultat
Rectangle de $6$ cm sur $4$ cm, quatre angles droits codés.
:::

::: attention Erreur fréquente
Tracer le quatrième côté sans contrôler son angle droit.
:::

## Question 2 : Diagonales et milieu

::: methode
Joindre les sommets opposés ; partager [AB] en deux.
:::

::: etape
Diagonales [AC] et [BD]. $6\div2=3$ : M à $3$ cm de A.
:::

::: resultat
$AM=MB=3$ cm.
:::

::: attention Erreur fréquente
Prendre le croisement des diagonales pour M.
:::

## Question 3 : Le rayon

::: methode
Le rayon est la distance du centre à A.
:::

::: etape
$MA=3$ cm et $MB=3$ cm : même distance.
:::

[IMAGE_2]

::: resultat
Rayon $3$ cm ; le cercle passe aussi par B.
:::

::: attention Erreur fréquente
Prendre $6$ cm : c'est le diamètre.
:::

## Question 4 : Centre, cercle et disque

::: methode
Comparer la distance de M à lui-même au rayon.
:::

::: etape
M est à $0$ cm, moins que $3$ cm.
:::

[IMAGE_3]

::: resultat
M est dans le disque, pas sur le cercle.
:::

::: attention Erreur fréquente
Placer le centre sur le cercle.
:::

::: retenir
Construire, puis justifier : angles droits à l'équerre, distances au compas.
:::
"""

ALT = {
    "cours_codes": "Les codes : petit carré pour l'angle droit, traits pour des longueurs égales, flèches pour des parallèles.",
    "cours_familles": "Les rectangles et les losanges se recoupent : les carrés sont dans les deux familles.",
    "cours_compas": "Tracer un cercle : pointe du compas sur O, écartement égal au rayon.",
    "cours_perpendiculaire": "Perpendiculaire à (d) par A : un bord de l'équerre sur (d), l'autre passe par A.",
    "304_cours_cercle_disque": "Cercle de centre O : contour seul ; disque : intérieur et contour, même centre et même rayon.",
    "tr4116_q3_corrige": "Le pentagone C, avec son creux puis tourné : toujours 5 côtés numérotés.",
    "tr4123_q2_corrige": "Équerre posée au point commun de d et f : un bord sur f, l'autre suit d.",
    "tr4117_q3_corrige": "Triangle équilatéral : deux de ses côtés égaux suffisent, il est aussi isocèle.",
    "tr4118_q2_corrige": "Le carré C vérifie les quatre angles droits du rectangle et les quatre côtés égaux du losange.",
    "tr4119_q3_corrige": "Trapèze ABCD : angle obtus en C, bases de 6 cm et 4 cm, ce n'est pas un rectangle.",
    "tr4120_q1_corrige": "Demi-droite graduée depuis O : M à 2 cm, N à 3 cm sur le cercle, P à 4 cm.",
    "tr4129_q3_corrige": "Corde AC droite et arc orange courbe ; OC mesure 4 cm, le rayon.",
    "tr4132_q3_corrige": "Quadrilatère ABCD : angles A et C aigus, B et D obtus, aucun angle droit.",
    "tr4135_q1_corrige": "Compas ouvert à 5 cm sur la règle, écartement gardé pour les deux arcs.",
}
