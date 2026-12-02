# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 327 (CM1, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre avait déjà 10 exercices : aucun retrait.
# verif_327_origine : au moins 5 calculs extraits et recalculés, une méthode et un résultat par question,
# « À retenir » par exercice, correspondance des images.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}

ETAPES[4512] = r"""
## Question 1 : Nommer les trois triangles

::: methode
Lire les codes de chaque triangle séparément.
:::

::: etape
1 : un angle droit codé ; 2 : deux côtés codés égaux ; 3 : trois côtés codés égaux.
:::

::: resultat
1 rectangle ; 2 isocèle ; 3 équilatéral.
:::

::: attention Erreur fréquente
Nommer d'après l'apparence au lieu des codes.
:::

## Question 2 : Des angles égaux

::: methode
Isocèle : deux angles à la base égaux ; équilatéral : trois.
:::

::: etape
Avec un gabarit, on superpose les sommets et un côté, puis on compare l'ouverture.
:::

[IMAGE_2]

::: resultat
Deux angles égaux dans le 2 ; trois dans le 3.
:::

::: attention Erreur fréquente
Croire que le triangle rectangle a forcément deux angles égaux.
:::

## Question 3 : Un triangle sans code

::: methode
Sans code, on ne peut rien affirmer : on vérifie.
:::

::: etape
Équerre pour un angle droit ; compas ou règle graduée pour comparer les côtés.
:::

[IMAGE:tr4512_q3_corrige]

::: resultat
Non ; équerre et compas ou règle graduée.
:::

::: attention Erreur fréquente
Conclure « ni rectangle ni isocèle » à l'œil.
:::

## Question 4 : Le triangle KLM

::: methode
Un angle droit et deux côtés égaux.
:::

::: etape
Angle droit en K ; KL $=$ KM.
:::

[IMAGE_3]

::: resultat
Triangle **rectangle isocèle** en K.
:::

::: attention Erreur fréquente
Ne donner qu'un seul des deux noms.
:::

::: retenir À retenir
Un triangle se nomme d'après ses codes : angle droit, côtés égaux.
:::
"""

ETAPES[4515] = r"""
## Question 1 : Nommer les figures

::: methode
Angles droits ? Côtés égaux ? Les deux ?
:::

::: etape
1 : quatre angles droits ; 2 : quatre côtés égaux ; 3 : les deux.
:::

[IMAGE_2]

::: resultat
1 rectangle ; 2 losange ; 3 carré, aussi rectangle et losange.
:::

::: attention Erreur fréquente
Croire qu'un carré n'est pas un rectangle.
:::

## Question 2 : Côtés et angles

::: methode
Propriétés de chaque famille.
:::

::: etape
Côtés opposés parallèles dans les trois ; rectangle : opposés égaux ; losange : angles opposés égaux.
:::

[IMAGE:tr4515_q2_corrige]

::: resultat
Côtés opposés parallèles et égaux ; angles droits dans 1 et 3, angles opposés égaux dans 2.
:::

::: attention Erreur fréquente
Penser que le losange a des angles droits.
:::

## Question 3 : Le rectangle ABCD

::: methode
Côtés : sommets voisins ; diagonales : sommets opposés.
:::

::: etape
[AB], [BC], [CD], [DA] ; [AC] et [BD] ; $6$ cm et $3$ cm diffèrent.
:::

[IMAGE:tr4515_q3_corrige]

::: resultat
Diagonales [AC] et [BD] ; longueur $6$ cm, largeur $3$ cm ; pas un carré.
:::

::: attention Erreur fréquente
Prendre [AB] pour une diagonale.
:::

## Question 4 : La figure 4

::: methode
Rectangle dont deux côtés voisins sont égaux.
:::

::: etape
Quatre angles droits et côtés opposés égaux : les quatre côtés valent $4$ cm.
:::

[IMAGE_3]

::: resultat
C'est un **carré** de côté $4$ cm.
:::

::: attention Erreur fréquente
Répondre seulement « rectangle ».
:::

::: retenir À retenir
Le carré a toutes les propriétés du rectangle et du losange.
:::
"""

ETAPES[4513] = r"""
## Question 1 : Le croquis codé

::: methode
Coder seulement les côtés égaux.
:::

::: etape
MN $=$ MP : même code ; NP différent.
:::

[IMAGE:tr4513_q1_corrige]

::: resultat
Triangle isocèle en M ; base [NP] ; MN $=$ MP.
:::

::: attention Erreur fréquente
Coder les trois côtés égaux.
:::

## Question 2 : Construire

::: methode
La base d'abord, puis deux arcs.
:::

::: etape
[NP] de $6$ cm ; arcs de rayon $5$ cm depuis N et P ; M à leur intersection.
:::

[IMAGE_2]

::: resultat
Deux arcs de rayon $5$ cm ; triangle isocèle construit.
:::

::: attention Erreur fréquente
Effacer les arcs de construction.
:::

## Question 3 : Angles et périmètre

::: methode
Gabarit sur les angles ; somme des côtés.
:::

::: etape
Angles en N et P égaux ; $5+5+6=16$.
:::

[IMAGE:tr4513_q3_corrige]

::: resultat
Angles en N et P égaux ; périmètre $16$ cm.
:::

::: attention Erreur fréquente
Compter un seul côté de $5$ cm.
:::

## Question 4 : Le triangle ABC

::: methode
Même méthode, base [BC].
:::

::: etape
$4+4+3=11$.
:::

[IMAGE_3]

::: resultat
Triangle isocèle en A ; périmètre **$11$ cm**.
:::

::: attention Erreur fréquente
Prendre la base de $4$ cm.
:::

::: retenir À retenir
Un triangle isocèle se construit avec deux arcs de même rayon.
:::
"""

ETAPES[4514] = r"""
## Question 1 : L'ordre des actions

::: methode
Il faut une base avant de tracer les arcs.
:::

::: etape
Tracer [BC], régler le compas, tracer les arcs, joindre A.
:::

[IMAGE:tr4514_q1_corrige]

::: resultat
b, d, c, a.
:::

::: attention Erreur fréquente
Tracer les arcs avant la base.
:::

## Question 2 : Construire

::: methode
Arcs de rayon $5$ cm depuis B et C.
:::

::: etape
A est l'intersection au-dessus de la base ; on garde les arcs et on code.
:::

[IMAGE_2]

::: resultat
Triangle ABC équilatéral de côté $5$ cm.
:::

::: attention Erreur fréquente
Choisir l'intersection sous la base.
:::

## Question 3 : Justifier

::: methode
Les arcs donnent AB et AC ; la base donne BC.
:::

::: etape
AB $=$ AC $=5$ cm (rayon) et BC $=5$ cm. Ouvert à $4$ cm : côtés $5$, $4$, $4$.
:::

[IMAGE:tr4514_q3_corrige]

::: resultat
Trois côtés de $5$ cm et trois angles égaux ; rayon $4$ cm incorrect.
:::

::: attention Erreur fréquente
Garder une ouverture différente de la base.
:::

## Question 4 : Côté 4 cm

::: methode
L'ouverture du compas vaut le côté.
:::

::: etape
$3\times4=12$.
:::

[IMAGE_3]

::: resultat
Ouverture **$4$ cm** ; périmètre **$12$ cm**.
:::

::: attention Erreur fréquente
Ouvrir le compas de $8$ cm.
:::

::: retenir À retenir
Pour un triangle équilatéral, le compas s'ouvre de la longueur de la base.
:::
"""

ETAPES[4517] = r"""
## Question 1 : L'angle droit en R

::: methode
Coin de l'équerre en R, un bord sur une demi-droite.
:::

::: etape
On trace [RS), puis la perpendiculaire [RT) le long de l'autre bord.
:::

[IMAGE:tr4517_q1_corrige]

::: resultat
Deux directions perpendiculaires d'origine R.
:::

::: attention Erreur fréquente
Placer le coin de l'équerre ailleurs qu'en R.
:::

## Question 2 : Placer S et T

::: methode
Reporter les longueurs sur chaque demi-droite.
:::

::: etape
RS $=8$ cm, RT $=6$ cm ; on ferme avec [ST].
:::

[IMAGE_2]

::: resultat
RS $=8$ cm, RT $=6$ cm et angle droit en R : [RS] et [RT] sont perpendiculaires.
:::

::: attention Erreur fréquente
Inverser S et T.
:::

## Question 3 : Mesurer [ST]

::: methode
Mesurer, puis comparer les trois côtés.
:::

::: etape
ST mesure environ $10$ cm ; $8$, $6$ et $10$ sont différents.
:::

::: resultat
ST environ $10$ cm ; triangle non isocèle.
:::

::: attention Erreur fréquente
Conclure sur l'apparence.
:::

## Question 4 : Le triangle UVW

::: methode
Lire les longueurs données.
:::

::: etape
UV $=$ UW $=4$ cm et angle droit en U.
:::

[IMAGE_3]

::: resultat
**Oui**, rectangle et isocèle en U.
:::

::: attention Erreur fréquente
Oublier que l'angle droit n'empêche pas d'être isocèle.
:::

::: retenir À retenir
Un triangle rectangle se construit à partir de l'angle droit, puis des longueurs.
:::
"""

ETAPES[4519] = r"""
## Question 1 : Croquis et construction

::: methode
Base, perpendiculaires aux extrémités, puis report de la largeur.
:::

::: etape
[AB] de $7$ cm ; perpendiculaires en A et B ; D et C à $3$ cm ; on joint D et C.
:::

[IMAGE:tr4519_q1_corrige]

::: resultat
Rectangle de $7$ cm sur $3$ cm.
:::

::: attention Erreur fréquente
Tracer les angles droits à l'œil.
:::

## Question 2 : Codes et parallèles

::: methode
Coder angles et côtés, puis repérer les côtés opposés.
:::

::: etape
[AB] et [DC] parallèles ; [AD] et [BC] parallèles ; le quatrième angle dépend des tracés : on le contrôle.
:::

[IMAGE:tr4519_q2_corrige]

::: resultat
Quatre angles droits ; côtés opposés égaux et parallèles.
:::

::: attention Erreur fréquente
Supposer le dernier angle droit sans le vérifier.
:::

## Question 3 : Les diagonales

::: methode
Une diagonale relie deux sommets opposés.
:::

::: etape
[AC] et [BD] ; [AB] et [CD] sont des côtés. $7+3+7+3=20$.
:::

[IMAGE_2]

::: resultat
Diagonales [AC] et [BD] ; périmètre $20$ cm.
:::

::: attention Erreur fréquente
Ajouter les diagonales au périmètre.
:::

## Question 4 : Le carré EFGH

::: methode
Mêmes règles ; quatre côtés égaux.
:::

::: etape
Diagonales [EG] et [FH] ; $4\times5=20$.
:::

[IMAGE_3]

::: resultat
Diagonales **[EG]** et **[FH]** ; périmètre **$20$ cm**.
:::

::: attention Erreur fréquente
Prendre [EF] pour une diagonale.
:::

::: retenir À retenir
Les diagonales relient les sommets opposés ; elles ne comptent pas dans le périmètre.
:::
"""

ETAPES[4520] = r"""
## Question 1 : Le carré incliné

::: methode
Perpendiculaires à [KL] en K et en L, à l'équerre.
:::

::: etape
N et M à $6$ cm sur ces perpendiculaires, du même côté ; on joint N et M.
:::

[IMAGE:tr4520_q1_corrige]

::: resultat
Carré KLMN de côté $6$ cm.
:::

::: attention Erreur fréquente
Prendre le bord de la feuille comme direction.
:::

## Question 2 : Le cercle de diamètre [KL]

::: methode
Le centre est le milieu du diamètre.
:::

::: etape
O milieu de [KL] ; $6\div2=3$.
:::

[IMAGE_2]

::: resultat
Centre O, milieu de [KL] ; rayon $3$ cm.
:::

::: attention Erreur fréquente
Prendre K comme centre.
:::

## Question 3 : Codes et position du cercle

::: methode
Lire les propriétés et regarder les deux côtés de (KL).
:::

::: etape
Quatre angles droits, quatre côtés égaux ; le cercle déborde de l'autre côté de (KL).
:::

::: resultat
Oui, rectangle et losange ; cercle non entièrement contenu.
:::

::: attention Erreur fréquente
Croire que le cercle reste dans le carré.
:::

## Question 4 : Diamètre et erreur

::: methode
Diamètre : KL ; centre K : rayon KL.
:::

::: etape
Diamètre $6$ cm ; cercle de centre K passant par L : rayon $6$ cm.
:::

[IMAGE_3]

::: resultat
Diamètre **$6$ cm** ; cercle de l'élève de rayon **$6$ cm**, incorrect.
:::

::: attention Erreur fréquente
Confondre diamètre et rayon.
:::

::: retenir À retenir
Un carré se construit sans le bord de la feuille : perpendiculaires et reports.
:::
"""

ETAPES[4521] = r"""
## Question 1 : Le sommet C

::: methode
C est à $5$ cm de B et à $5$ cm de D.
:::

::: etape
Arcs de rayon $5$ cm depuis B et D : deux intersections, A et C.
:::

[IMAGE:tr4521_q1_corrige]

::: resultat
C est la seconde intersection, différente de A.
:::

::: attention Erreur fréquente
Garder A comme quatrième sommet.
:::

## Question 2 : Le losange codé

::: methode
Quatre côtés égaux.
:::

::: etape
AB $=$ BC $=$ CD $=$ DA $=5$ cm ; côtés opposés parallèles ; angles A et C égaux, B et D égaux.
:::

[IMAGE_2]

::: resultat
Quatre côtés de $5$ cm ; côtés opposés parallèles ; angles opposés égaux.
:::

::: attention Erreur fréquente
Coder des angles droits.
:::

## Question 3 : Un carré ?

::: methode
Un carré exige des angles droits.
:::

::: etape
L'angle en A n'est pas droit ; on compare B et D avec un gabarit.
:::

::: resultat
Pas un carré ; comparer les angles B et D avec un gabarit.
:::

::: attention Erreur fréquente
Croire que quatre côtés égaux font un carré.
:::

## Question 4 : Le périmètre

::: methode
Quatre côtés de $5$ cm.
:::

::: etape
$4\times5=20$.
:::

[IMAGE_3]

::: resultat
Périmètre **$20$ cm**.
:::

::: attention Erreur fréquente
Compter seulement deux côtés.
:::

::: retenir À retenir
Un losange se complète au compas : son quatrième sommet est à la même distance des deux voisins.
:::
"""

ETAPES[4524] = r"""
## Question 1 : Le modèle 1

::: methode
Compter les intervalles dans chaque direction.
:::

::: etape
A vers B : $5$ à droite ; B vers C : $3$ vers le haut ; A vers C : $5$ à droite et $3$ vers le haut.
:::

::: resultat
Rectangle de $5$ intervalles sur $3$, avec [AC].
:::

::: attention Erreur fréquente
Compter les points au lieu des intervalles.
:::

## Question 2 : Le modèle 2

::: methode
Compter les intervalles, puis les points.
:::

::: etape
EF : $4$ ; EG : $3$ ; angle droit en E ; $4+1=5$ points.
:::

[IMAGE_2]

::: resultat
EF : $4$ intervalles ; EG : $3$ ; angle droit en E ; $5$ points.
:::

::: attention Erreur fréquente
Répondre $4$ points pour $4$ intervalles.
:::

## Question 3 : Sur papier uni

::: methode
$1$ intervalle $=1$ cm ; règle graduée et équerre.
:::

::: etape
Rectangle $5$ cm sur $3$ cm ; triangle rectangle en E, EF $=4$ cm, EG $=3$ cm.
:::

[IMAGE:tr4524_q3_corrige]

::: resultat
Rectangle $5$ cm sur $3$ cm ; triangle rectangle de côtés EF $=4$ cm et EG $=3$ cm.
:::

::: attention Erreur fréquente
Oublier les codes d'angle droit.
:::

## Question 4 : Un carré sur quadrillage

::: methode
Un côté de $4$ intervalles contient $5$ points.
:::

::: etape
$4+1=5$.
:::

[IMAGE_3]

::: resultat
Carré de $4$ intervalles ; **$5$ points** par côté.
:::

::: attention Erreur fréquente
Confondre intervalles et points.
:::

::: retenir À retenir
Sur quadrillage, on compte les intervalles ; il y a toujours un point de plus.
:::
"""

ETAPES[4522] = r"""
## Question 1 : Croquis et carré

::: methode
Croquis codé, puis construction contrôlée.
:::

::: etape
Carré de $4$ cm : quatre angles droits et quatre côtés de $4$ cm vérifiés.
:::

::: resultat
Carré ABCD de côté $4$ cm vérifié.
:::

::: attention Erreur fréquente
Construire le triangle sur un carré mal fermé.
:::

## Question 2 : Le point E

::: methode
Arcs de rayon $4$ cm depuis A et B.
:::

::: etape
On garde l'intersection située hors du carré.
:::

[IMAGE_2]

::: resultat
E extérieur au carré ; AE $=$ BE $=4$ cm.
:::

::: attention Erreur fréquente
Prendre l'intersection à l'intérieur du carré.
:::

## Question 3 : Le contour

::: methode
Le côté [AB] partagé n'est plus sur le contour.
:::

::: etape
A-E-B-C-D-A : cinq côtés de $4$ cm ; $5\times4=20$.
:::

::: resultat
Contour A-E-B-C-D-A ; cinq côtés ; périmètre $20$ cm.
:::

::: attention Erreur fréquente
Compter le côté [AB] dans le contour.
:::

## Question 4 : Rectangle et triangle

::: methode
Triangle équilatéral de côté $6$ cm sur [AB].
:::

::: etape
$6+6+4+6+4=26$.
:::

[IMAGE_3]

::: resultat
Périmètre **$26$ cm**.
:::

::: attention Erreur fréquente
Ajouter les $6$ cm de [AB].
:::

::: retenir À retenir
Dans un assemblage, le côté commun ne fait plus partie du contour.
:::
"""

ALT = {
    "cours_tr_isocele": "Triangle isocèle ABC : côtés AB et AC codés égaux, base [BC], angles à la base égaux.",
    "cours_tr_losange": "Losange aux quatre côtés codés égaux, deux angles opposés marqués égaux.",
    "cours_tr_famille": "Le carré relié au rectangle et au losange : il est les deux à la fois.",
    "tr4512_q3_corrige": "Triangle sans code : coin d'équerre et arc de compas pour vérifier.",
    "tr4515_q2_corrige": "Rectangle aux côtés opposés codés et angles droits ; losange aux angles opposés égaux.",
    "tr4515_q3_corrige": "Rectangle ABCD de 6 cm sur 3 cm avec ses diagonales [AC] et [BD].",
    "tr4513_q1_corrige": "Croquis codé du triangle MNP isocèle en M, base [NP].",
    "tr4513_q3_corrige": "Triangle MNP aux angles en N et P égaux : périmètre 16 cm.",
    "tr4514_q1_corrige": "Les quatre actions dans l'ordre : b, d, c, a.",
    "tr4514_q3_corrige": "Compas ouvert à 4 cm : triangle de côtés 5, 4, 4, non équilatéral.",
    "tr4517_q1_corrige": "Angle droit en R : demi-droites [RS) et [RT) perpendiculaires.",
    "tr4519_q1_corrige": "Croquis codé du rectangle ABCD de 7 cm sur 3 cm.",
    "tr4519_q2_corrige": "Rectangle ABCD : [AB] et [DC] parallèles en vert, [AD] et [BC] en orange.",
    "tr4520_q1_corrige": "Carré KLMN incliné construit avec les perpendiculaires en K et en L.",
    "tr4521_q1_corrige": "Arcs de rayon 5 cm depuis B et D : leur intersection C complète le losange.",
    "tr4524_q3_corrige": "Rectangle de 5 cm sur 3 cm et triangle rectangle de 4 cm et 3 cm sur papier uni.",
}
