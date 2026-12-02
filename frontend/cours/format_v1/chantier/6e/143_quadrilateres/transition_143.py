# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 143 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_143_origine : figures (DONNEES) recalculées, nombres annoncés présents dans les exercices (5,3 ; 3,6 ; 16,6 ;
# 56° ; 14,5 ; 2,9 ; 120 ; 24 ; 28 ; 20), Id gardés, pas de « brevet ».
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3769: "tr3769_enonce", 3770: "tr3770_enonce"}

ETAPES = {}

ETAPES[3776] = r"""
## Question 1 : Les quatre côtés

::: methode
Un côté relie deux sommets qui se suivent sur le contour.
:::

::: etape
On fait le tour : $E$, $F$, $G$, $H$, puis on revient en $E$.
:::

[IMAGE:tr3776_q1_corrige]

::: resultat
$[EF]$, $[FG]$, $[GH]$ et $[HE]$.
:::

::: attention Erreur fréquente
Compter une diagonale parmi les côtés.
:::

## Question 2 : Sommets et côtés consécutifs ou opposés

::: methode
Consécutifs : qui se suivent. Opposés : qui ne se suivent pas.
:::

::: etape
$E$ et $F$ se suivent ; $E$ et $G$ non. $[EF]$ et $[GH]$ n'ont aucun sommet commun.
:::

::: resultat
Par exemple : $E$ et $F$ consécutifs ; $E$ et $G$ opposés ; $[EF]$ et $[GH]$ opposés.
:::

::: attention Erreur fréquente
Dire que $[EF]$ et $[FG]$ sont opposés : ils ont le sommet $F$ en commun.
:::

## Question 3 : Les diagonales

::: methode
Une diagonale joint deux sommets opposés.
:::

::: etape
$E$ et $G$ sont opposés, $F$ et $H$ aussi.
:::

[IMAGE_2]

::: resultat
$[EG]$ et $[FH]$.
:::

::: attention Erreur fréquente
Oublier la seconde diagonale.
:::

## Question 4 : Les bons noms

::: methode
Chaque lettre doit être reliée à la suivante par un côté.
:::

::: etape
$FGHE$ et $GHEF$ suivent le contour, $HGFE$ aussi dans l'autre sens ; dans $EGFH$ et $EFHG$, on traverse la figure.
:::

[IMAGE:tr3776_q4_corrige]

::: resultat
$FGHE$, $HGFE$ et $GHEF$ conviennent ; $EGFH$ et $EFHG$ non.
:::

::: attention Erreur fréquente
Croire que l'ordre des lettres n'a pas d'importance.
:::

## Question 5 : Le tracé de Léa

::: methode
Vérifier si chaque segment tracé est un côté.
:::

::: etape
$[EG]$ et $[FH]$ sont des diagonales : le tracé se croise.
:::

[IMAGE_3]

::: resultat
Non : elle trace les deux diagonales, et la figure obtenue est croisée.
:::

::: attention Erreur fréquente
Ne regarder que les quatre lettres sans suivre le tracé.
:::

::: retenir
On nomme un quadrilatère en suivant son contour, dans un sens ou dans l'autre.
:::
"""

ETAPES[3768] = r"""
## Question 1 : Les figures 1, 2 et 3

::: methode
Petit carré : angle droit. Petits traits : longueurs égales.
:::

::: etape
Figure 1 : quatre carrés. Figure 2 : quatre côtés codés pareil. Figure 3 : les deux.
:::

[IMAGE_2]

::: resultat
Figure 1 : rectangle (quatre angles droits) ; figure 2 : losange (quatre côtés égaux) ; figure 3 : carré (les deux).
:::

::: attention Erreur fréquente
Juger d'après la forme au lieu du codage.
:::

## Question 2 : La figure 4

::: methode
Quatre côtés égaux : losange. Pour un carré, il faut aussi un angle droit.
:::

::: etape
Aucun angle droit n'est codé sur la figure 4.
:::

::: resultat
Un losange ; pas forcément un carré, car aucun angle droit n'est codé.
:::

::: attention Erreur fréquente
Dire « carré » parce qu'un angle semble droit.
:::

## Question 3 : La figure 5

::: methode
Sans codage, on ne peut rien affirmer de plus.
:::

::: etape
La figure 5 n'a ni angle droit codé, ni côtés codés.
:::

::: resultat
Seulement que c'est un quadrilatère.
:::

::: attention Erreur fréquente
Conclure « rectangle » à l'œil.
:::

## Question 4 : La figure 6

::: methode
Rectangle d'abord, puis côtés opposés égaux.
:::

::: etape
Quatre angles droits : rectangle ; ses côtés opposés sont égaux, et deux côtés consécutifs aussi.
:::

[IMAGE:tr3768_q4_corrige]

::: resultat
Quatre angles droits : rectangle ; côtés opposés égaux et deux côtés consécutifs égaux : quatre côtés égaux, donc carré.
:::

::: attention Erreur fréquente
Oublier d'utiliser l'égalité des côtés opposés du rectangle.
:::

## Question 5 : Carré, rectangle et losange

::: methode
Comparer les définitions.
:::

::: etape
Le carré a les angles du rectangle et les côtés du losange.
:::

[IMAGE:tr3768_q5_corrige]

::: resultat
… qui a quatre côtés de même longueur ; … qui a quatre angles droits.
:::

::: attention Erreur fréquente
Inverser les deux compléments.
:::

::: retenir
Un carré est un rectangle et un losange à la fois.
:::
"""

ETAPES[3778] = r"""
## Question 1 : Tout carré est-il un rectangle ?

::: methode
Vérifier la définition du rectangle sur le carré.
:::

::: etape
Un carré a quatre angles droits.
:::

::: resultat
Vrai (quatre angles droits).
:::

::: attention Erreur fréquente
Penser qu'un rectangle doit avoir deux longueurs différentes.
:::

## Question 2 : Tout rectangle est-il un carré ?

::: methode
Un seul contre-exemple suffit pour dire « faux ».
:::

::: etape
Un rectangle de $5$ cm sur $3$ cm : quatre angles droits, mais $5 \neq 3$.
:::

[IMAGE:tr3778_q2_corrige]

::: resultat
Faux (un rectangle de $5$ cm sur $3$ cm).
:::

::: attention Erreur fréquente
Répondre sans donner de contre-exemple.
:::

## Question 3 : Tout carré est-il un losange ?

::: methode
Vérifier la définition du losange sur le carré.
:::

::: etape
Un carré a quatre côtés de même longueur.
:::

::: resultat
Vrai (quatre côtés de même longueur).
:::

::: attention Erreur fréquente
Croire qu'un losange doit être « penché ».
:::

## Question 4 : Un losange qui a quatre angles droits

::: methode
Réunir les deux définitions.
:::

::: etape
Quatre côtés égaux (losange) et quatre angles droits.
:::

[IMAGE_1]

::: resultat
Vrai (c'est la définition du carré).
:::

::: attention Erreur fréquente
Dire « rectangle » sans voir les côtés égaux.
:::

## Question 5 : Les axes de symétrie d'un rectangle

::: methode
Chercher un rectangle qui a plus de deux axes.
:::

::: etape
Le carré est un rectangle : il a quatre axes.
:::

[IMAGE:tr3778_q5_corrige]

::: resultat
Faux : le carré est un rectangle et il a quatre axes.
:::

::: attention Erreur fréquente
Oublier que le carré est un cas particulier de rectangle.
:::

::: retenir
Une affirmation générale est fausse dès qu'un seul contre-exemple existe.
:::
"""

ETAPES[3769] = r"""
## Question 1 : La figure à main levée

::: methode
Coder les quatre angles droits et écrire les longueurs.
:::

::: etape
$AB = 6$ cm et $BC = 4$ cm, petits carrés aux quatre coins.
:::

[IMAGE_1]

::: resultat
Rectangle à main levée, quatre angles droits codés, $AB = 6$ cm, $BC = 4$ cm.
:::

::: attention Erreur fréquente
Placer les sommets hors de l'ordre du contour.
:::

## Question 2 : La construction

::: methode
Un côté, puis deux perpendiculaires à l'équerre.
:::

::: etape
$[AB]$ de $6$ cm ; perpendiculaires en $A$ et en $B$ ; $D$ et $C$ à $4$ cm ; $[DC]$.
:::

[IMAGE_2]

::: resultat
$[AB]$, perpendiculaires en $A$ et $B$, $D$ et $C$ à $4$ cm, puis $[DC]$.
:::

::: attention Erreur fréquente
Tracer les perpendiculaires de part et d'autre de $(AB)$.
:::

## Question 3 : Les longueurs $DC$ et $AD$

::: methode
Dans un rectangle, les côtés opposés ont la même longueur.
:::

::: etape
$[DC]$ est opposé à $[AB]$ ; $[AD]$ est opposé à $[BC]$.
:::

::: resultat
$DC = 6$ cm et $AD = 4$ cm (côtés opposés).
:::

::: attention Erreur fréquente
Échanger les deux longueurs.
:::

## Question 4 : $(AD)$ et $(BC)$ sont parallèles

::: methode
Deux droites perpendiculaires à une même droite sont parallèles.
:::

::: etape
On sait que $(AD) \perp (AB)$ et $(BC) \perp (AB)$.
:::

[IMAGE:tr3769_q4_corrige]

::: resultat
Toutes deux perpendiculaires à $(AB)$, donc parallèles.
:::

::: attention Erreur fréquente
Le justifier par « ça se voit ».
:::

## Question 5 : Le périmètre

::: methode
Additionner les quatre côtés.
:::

::: etape
$6 + 4 + 6 + 4 = 20$ ; ou $2 \times (6 + 4) = 20$.
:::

[IMAGE:tr3769_q5_corrige]

::: resultat
$P = 20$ cm.
:::

::: attention Erreur fréquente
Calculer $6 + 4 = 10$ et oublier les deux autres côtés.
:::

::: retenir
Rectangle : côtés opposés parallèles et de même longueur.
:::
"""

ETAPES[3771] = r"""
## Question 1 : Le point $U$ et les deux cercles

::: methode
Les points à $4$ cm d'un point forment un cercle de rayon $4$ cm.
:::

::: etape
$RU = 4$ cm et $TU = 4$ cm (côtés du losange).
:::

[IMAGE:tr3771_q1_corrige]

::: resultat
$RU = TU = 4$ cm : $U$ est à $4$ cm de $R$ et de $T$.
:::

::: attention Erreur fréquente
Prendre $6$ cm, la diagonale, comme rayon.
:::

## Question 2 : La construction

::: methode
La diagonale, puis des arcs de rayon $4$ cm des deux côtés.
:::

::: etape
$[RT]$ de $6$ cm ; arcs de centres $R$ et $T$ au-dessus ($U$) et au-dessous ($S$).
:::

[IMAGE_2]

::: resultat
$[RT]$ de $6$ cm, puis arcs de centres $R$ et $T$ de rayon $4$ cm, de part et d'autre.
:::

::: attention Erreur fréquente
Tracer les arcs d'un seul côté de $[RT]$.
:::

## Question 3 : C'est bien un losange

::: methode
Vérifier les quatre côtés.
:::

::: etape
$RU = TU = RS = TS = 4$ cm : ce sont des rayons.
:::

::: resultat
Quatre côtés de $4$ cm (rayons) : losange.
:::

::: attention Erreur fréquente
Le conclure sur le dessin.
:::

## Question 4 : La diagonale $[SU]$

::: methode
Mesurer à la règle, au millimètre.
:::

::: etape
On mesure entre $5$ et $5{,}5$ cm.
:::

::: resultat
$SU \approx 5{,}3$ cm.
:::

::: attention Erreur fréquente
Croire que les deux diagonales sont égales.
:::

## Question 5 : Les axes de symétrie

::: methode
Les axes d'un losange sont ses diagonales.
:::

::: etape
On trace les droites $(RT)$ et $(SU)$.
:::

[IMAGE:tr3771_q5_corrige]

::: resultat
Les droites $(RT)$ et $(SU)$.
:::

::: attention Erreur fréquente
Tracer les droites par les milieux des côtés, comme pour un rectangle.
:::

::: retenir
Losange : la diagonale, puis deux arcs de rayon égal au côté, de part et d'autre.
:::
"""

ETAPES[3770] = r"""
## Question 1 : La construction

::: methode
Comme un rectangle, avec $4{,}5$ cm partout.
:::

::: etape
$[AB]$ de $4{,}5$ cm ; perpendiculaires en $A$ et $B$ ; $D$ et $C$ à $4{,}5$ cm ; $[DC]$.
:::

[IMAGE_1]

::: resultat
$[AB]$ de $4{,}5$ cm, perpendiculaires en $A$ et $B$, $D$ et $C$ à $4{,}5$ cm, puis $[DC]$.
:::

::: attention Erreur fréquente
Ne pas vérifier le quatrième angle à l'équerre.
:::

## Question 2 : Rectangle et losange

::: methode
Comparer aux deux définitions.
:::

::: etape
Quatre angles droits et quatre côtés de $4{,}5$ cm.
:::

::: resultat
Quatre angles droits : rectangle ; quatre côtés égaux : losange.
:::

::: attention Erreur fréquente
Ne citer qu'une des deux propriétés.
:::

## Question 3 : Les axes de symétrie

::: methode
Les deux axes du rectangle et les deux du losange.
:::

::: etape
Droites par les milieux des côtés opposés, et les deux diagonales.
:::

[IMAGE_2]

::: resultat
Quatre axes.
:::

::: attention Erreur fréquente
Oublier les diagonales.
:::

## Question 4 : Le périmètre du carré

::: methode
Quatre côtés égaux : $4 \times$ côté.
:::

::: etape
$4 \times 4{,}5 = 18$.
:::

::: resultat
$P = 4 \times 4{,}5 = 18$ cm.
:::

::: attention Erreur fréquente
Calculer $4{,}5 \times 4{,}5$.
:::

## Question 5 : Le rectangle de même périmètre

::: methode
Longueur + largeur = la moitié du périmètre.
:::

::: etape
$18 \div 2 = 9$ ; $9 - 6 = 3$ ; contrôle : $2 \times (6 + 3) = 18$.
:::

[IMAGE:tr3770_q5_corrige]

::: resultat
$9 - 6 = 3$ cm ; deux axes.
:::

::: attention Erreur fréquente
Calculer $18 - 6 = 12$.
:::

::: retenir
Le carré a les quatre axes du rectangle et du losange réunis.
:::
"""

ETAPES[3773] = r"""
## Question 1 : Un trapèze, et même un trapèze rectangle

::: methode
Trapèze : deux côtés opposés parallèles ; rectangle : un angle droit en plus.
:::

::: etape
$(AB) \parallel (DC)$, et l'angle en $A$ est droit.
:::

::: resultat
$(AB)$ et $(DC)$ parallèles : trapèze ; angle droit en $A$ : trapèze rectangle.
:::

::: attention Erreur fréquente
Dire « rectangle » : un seul angle droit est donné.
:::

## Question 2 : La construction

::: methode
Perpendiculaire en $A$, puis perpendiculaire en $D$.
:::

::: etape
$[AB]$ de $6$ cm ; $D$ à $3$ cm sur la perpendiculaire en $A$ ; perpendiculaire à $(AD)$ en $D$ ; $C$ à $4$ cm.
:::

[IMAGE_2]

::: resultat
$[AB]$, perpendiculaire en $A$, $D$ à $3$ cm, perpendiculaire à $(AD)$ en $D$, $C$ à $4$ cm, puis $[CB]$.
:::

::: attention Erreur fréquente
Placer $C$ du côté opposé à $B$.
:::

## Question 3 : L'angle $\widehat{ADC}$

::: methode
Une perpendiculaire à l'une de deux parallèles est perpendiculaire à l'autre.
:::

::: etape
On sait que $(AD) \perp (AB)$ et $(AB) \parallel (DC)$.
:::

[IMAGE:tr3773_q3_corrige]

::: resultat
$(AD) \perp (AB)$ et $(AB) \parallel (DC)$, donc $(AD) \perp (DC)$.
:::

::: attention Erreur fréquente
Le constater à l'équerre au lieu de le justifier.
:::

## Question 4 : $[BC]$ et le périmètre

::: methode
Mesurer $BC$, puis additionner les quatre côtés.
:::

::: etape
$BC \approx 3{,}6$ ; $6 + 3{,}6 + 4 + 3 = 16{,}6$.
:::

::: resultat
$BC \approx 3{,}6$ cm ; $P \approx 16{,}6$ cm.
:::

::: attention Erreur fréquente
Oublier un des quatre côtés.
:::

## Question 5 : L'angle $\widehat{ABC}$

::: methode
Mesurer au rapporteur, puis comparer à $90^\circ$.
:::

::: etape
On lit environ $56^\circ$, et $56 < 90$.
:::

[IMAGE:tr3773_q5_corrige]

::: resultat
$\widehat{ABC} \approx 56^\circ$ : ce n'est pas un rectangle.
:::

::: attention Erreur fréquente
Lire $124^\circ$ sur l'autre graduation.
:::

::: retenir
Trapèze rectangle : deux angles droits, sur le même côté perpendiculaire aux bases.
:::
"""

ETAPES[3779] = r"""
## Question 1 : Le blocage

::: methode
Suivre le programme pas à pas.
:::

::: etape
La perpendiculaire à $(AB)$ passant par $D$ est la droite $(AD)$ elle-même : $C$ ne peut pas être placé à $5$ cm de $D$ « du côté de $B$ ».
:::

[IMAGE:tr3779_q1_corrige]

::: resultat
Étape 4 : la perpendiculaire à $(AB)$ en $D$ est la droite $(AD)$ elle-même.
:::

::: attention Erreur fréquente
Accuser l'étape 5 alors que l'erreur vient de l'étape 4.
:::

## Question 2 : La correction et la construction

::: methode
Il faut une droite par $D$ perpendiculaire à $(AD)$.
:::

::: etape
Perpendiculaire à $(AD)$ en $D$ ; $C$ à $5$ cm de $D$ ; $[DC]$ et $[CB]$.
:::

[IMAGE_2]

::: resultat
Étape 4 corrigée : perpendiculaire à $(AD)$ passant par $D$.
:::

::: attention Erreur fréquente
Garder « perpendiculaire à $(AB)$ ».
:::

## Question 3 : La proposition de Lucie

::: methode
Une parallèle à $(AB)$ est perpendiculaire à $(AD)$.
:::

::: etape
$(AD) \perp (AB)$ : toute parallèle à $(AB)$ est aussi perpendiculaire à $(AD)$.
:::

::: resultat
Oui : la parallèle à $(AB)$ par $D$ est perpendiculaire à $(AD)$.
:::

::: attention Erreur fréquente
Croire qu'une parallèle ne peut pas servir pour un rectangle.
:::

## Question 4 : Le programme de la figure $EFGH$

::: methode
Une instruction par ligne, dans l'ordre du tracé.
:::

::: etape
Le carré, puis ses diagonales et $K$, enfin le cercle.
:::

[IMAGE:tr3779_q4_corrige]

::: resultat
$[EF]$ de $4$ cm ; perpendiculaires en $E$ et $F$ ; $H$ et $G$ à $4$ cm ; $[HG]$ ; diagonales, point $K$ ; cercle de centre $K$ passant par $E$.
:::

::: attention Erreur fréquente
Oublier de nommer $K$ avant de tracer le cercle.
:::

::: retenir
Un programme se relit en le suivant : chaque étape doit être possible.
:::
"""

ETAPES[3775] = r"""
## Question 1 : Les dimensions sur le plan

::: methode
$1$ cm représente $5$ m : on divise par $5$.
:::

::: etape
$40 \div 5 = 8$ et $20 \div 5 = 4$.
:::

[IMAGE:tr3775_q1_corrige]

::: resultat
$8$ cm sur $4$ cm.
:::

::: attention Erreur fréquente
Multiplier par $5$ au lieu de diviser.
:::

## Question 2 : La construction du plan

::: methode
Construire un rectangle de $8$ cm sur $4$ cm.
:::

::: etape
$[AB]$ de $8$ cm, perpendiculaires en $A$ et $B$, $D$ et $C$ à $4$ cm.
:::

::: resultat
Rectangle $ABCD$ de $8$ cm sur $4$ cm.
:::

::: attention Erreur fréquente
Construire $40$ cm sur $20$ cm.
:::

## Question 3 : Placer le joueur $P$

::: methode
Convertir : $20$ m et $30$ m sur le plan, puis deux arcs.
:::

::: etape
$20 \div 5 = 4$ et $30 \div 5 = 6$ : arc de centre $A$ de rayon $4$ cm, arc de centre $B$ de rayon $6$ cm.
:::

[IMAGE_2]

::: resultat
Intersection, dans le rectangle, des arcs de centre $A$ (rayon $4$ cm) et de centre $B$ (rayon $6$ cm).
:::

::: attention Erreur fréquente
Garder le point d'intersection situé hors du terrain.
:::

## Question 4 : La distance du joueur à la ligne $[AB]$

::: methode
Mesurer $PH$ sur la perpendiculaire, puis repasser en mètres.
:::

::: etape
$PH \approx 2{,}9$ cm et $2{,}9 \times 5 = 14{,}5$.
:::

[IMAGE:tr3775_q4_corrige]

::: resultat
$PH \approx 2{,}9$ cm, soit environ $14{,}5$ m.
:::

::: attention Erreur fréquente
Donner $2{,}9$ m sans utiliser l'échelle.
:::

## Question 5 : Le périmètre

::: methode
Calculer en mètres, puis sur le plan.
:::

::: etape
$2 \times (40 + 20) = 120$ ; $2 \times (8 + 4) = 24$ ; contrôle : $120 \div 5 = 24$.
:::

::: resultat
$120$ m ; $24$ cm sur le plan.
:::

::: attention Erreur fréquente
Additionner seulement deux côtés.
:::

::: retenir
Sur un plan à l'échelle, on divise les longueurs réelles, puis on multiplie pour revenir au réel.
:::
"""

ETAPES[3774] = r"""
## Question 1 : Le périmètre du jardin

::: methode
Rectangle : $2 \times$ (longueur + largeur).
:::

::: etape
$2 \times (8 + 6) = 28$.
:::

::: resultat
$28$ m.
:::

::: attention Erreur fréquente
Calculer $8 \times 6 = 48$, une aire.
:::

## Question 2 : Les axes de symétrie du rectangle

::: methode
Ils passent par les milieux des côtés opposés.
:::

::: etape
$I$ et $K$ sont les milieux de $[AB]$ et $[CD]$ ; $L$ et $J$ ceux de $[DA]$ et $[BC]$.
:::

[IMAGE_2]

::: resultat
Les droites $(IK)$ et $(LJ)$.
:::

::: attention Erreur fréquente
Citer les diagonales $(AC)$ et $(BD)$.
:::

## Question 3 : La symétrie d'axe $(IK)$

::: methode
Le pliage le long de $(IK)$ échange les côtés $[BC]$ et $[AD]$.
:::

::: etape
$J$, milieu de $[BC]$, vient sur $L$, milieu de $[AD]$ ; $I$ et $K$ ne bougent pas.
:::

[IMAGE:tr3774_q3_corrige]

::: resultat
Le symétrique de $J$ est $L$ : $IJ = IL$ et $KJ = KL$.
:::

::: attention Erreur fréquente
Oublier que les points de l'axe restent en place.
:::

## Question 4 : La symétrie d'axe $(LJ)$

::: methode
Le pliage le long de $(LJ)$ échange les côtés $[AB]$ et $[DC]$.
:::

::: etape
$I$ vient sur $K$ ; $J$ reste en place.
:::

[IMAGE:tr3774_q4_corrige]

::: resultat
Le symétrique de $I$ est $K$ : $JI = JK$.
:::

::: attention Erreur fréquente
Prendre $L$ pour le symétrique de $I$.
:::

## Question 5 : La nature de $IJKL$

::: methode
Regrouper les égalités des questions 3 et 4.
:::

::: etape
$IJ = IL$, $KJ = KL$ et $JI = JK$ : les quatre côtés sont égaux.
:::

::: resultat
Quatre côtés égaux : $IJKL$ est un losange.
:::

::: attention Erreur fréquente
Dire « carré » sans angle droit justifié.
:::

## Question 6 : La longueur de l'allée

::: methode
Quatre côtés de $5$ m.
:::

::: etape
$4 \times 5 = 20$.
:::

::: resultat
$4 \times 5 = 20$ m.
:::

::: attention Erreur fréquente
Compter $5$ m une seule fois.
:::

::: retenir
Les milieux des côtés d'un rectangle forment un losange.
:::
"""

ALT = {
    "cours_nommer": "À gauche, ABCD : on suit le contour (flèches vertes) ; à droite, ABDC : le tracé se croise (flèches rouges).",
    "cours_paralleles_rect": "Rectangle ABCD : (AD) et (BC), en vert, sont perpendiculaires à (AB), donc parallèles.",
    "cours_perimetre_rect": "Rectangle PQRS de 7 cm sur 4 cm : 7 + 4 + 7 + 4 = 22 cm.",
    "cours_quadrillage": "Losange penché sur un quadrillage : chaque côté avance de 3 carreaux et de 1 carreau.",
    "tr3769_enonce": "Fiche de données : rectangle ABCD, AB = 6 cm, BC = 4 cm.",
    "tr3770_enonce": "Fiche de données : carré ABCD de côté 4,5 cm.",
    "tr3776_q1_corrige": "Le quadrilatère EFGH avec ses quatre côtés en vert.",
    "tr3776_q4_corrige": "Le contour de EFGH parcouru à partir de F : F, G, H, E, puis retour en F.",
    "tr3768_q4_corrige": "Figure 6 : quatre angles droits et deux côtés consécutifs codés égaux ; les deux autres côtés, égaux aux opposés, sont codés en vert.",
    "tr3768_q5_corrige": "Deux familles qui se chevauchent : les rectangles et les losanges ; les carrés sont dans les deux.",
    "tr3778_q2_corrige": "Contre-exemple : un rectangle de 5 cm sur 3 cm n'est pas un carré.",
    "tr3778_q5_corrige": "Un rectangle a 2 axes de symétrie ; le carré, qui est un rectangle, en a 4.",
    "tr3769_q4_corrige": "Rectangle ABCD : (AD) et (BC), perpendiculaires à (AB), sont parallèles.",
    "tr3769_q5_corrige": "Rectangle ABCD de 6 cm sur 4 cm : 6 + 4 + 6 + 4 = 20 cm.",
    "tr3771_q1_corrige": "Cercles de centres R et T, de rayon 4 cm : U et S sont à leurs intersections.",
    "tr3771_q5_corrige": "Le losange RSTU et ses deux axes de symétrie, les diagonales (RT) et (SU).",
    "tr3770_q5_corrige": "Rectangle de 6 cm sur 3 cm, de périmètre 18 cm, avec ses deux axes de symétrie.",
    "tr3773_q3_corrige": "Trapèze rectangle ABCD : (AD) perpendiculaire à (AB), donc aussi à (DC), parallèle à (AB).",
    "tr3773_q5_corrige": "Trapèze ABCD : l'angle en B mesure environ 56°, ce n'est pas un angle droit.",
    "tr3779_q1_corrige": "Programme de Tom : la perpendiculaire à (AB) passant par D est la droite (AD) elle-même.",
    "tr3779_q4_corrige": "Carré EFGH, ses diagonales qui se coupent en K et le cercle de centre K ; les étapes du programme sont numérotées de 1 à 5.",
    "tr3775_q1_corrige": "Échelle 1 cm pour 5 m : 40 m donnent 8 cm, 20 m donnent 4 cm.",
    "tr3775_q4_corrige": "Plan du terrain : le joueur P et sa distance PH ≈ 2,9 cm à la ligne [AB].",
    "tr3774_q3_corrige": "Jardin ABCD : l'axe (IK) envoie J sur L, donc IJ = IL.",
    "tr3774_q4_corrige": "Jardin ABCD : l'axe (LJ) envoie I sur K, donc JI = JK.",
}
