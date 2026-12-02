# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 144 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_144_origine : figures (DONNEES) recalculées ; nombres présents dans les exercices : 4,6 ; 18,4 ; 2,8 ; 5,4 ;
# 4,9 ; 420 ; 42 ; 9,0 ; 22 ; 19 ; 16 (2,8, 5,4 et 9,0 ne sont que dans les étapes : les garder).
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3462: "tr3462_enonce", 3467: "tr3467_enonce", 3470: "tr3470_enonce", 3468: "tr3468_enonce",
          3476: "tr3476_enonce"}

ETAPES = {}

ETAPES[3461] = r"""
## Question 1 : La figure 1

::: methode
Médiatrice : perpendiculaire **et** par le milieu.
:::

::: etape
L'angle droit est codé, mais les deux morceaux mesurent $1$ cm et $2$ cm.
:::

[IMAGE:tr3461_q1_corrige]

::: resultat
Non : perpendiculaire à $[AB]$, mais pas par son milieu ($1$ cm et $2$ cm).
:::

::: attention Erreur fréquente
Conclure dès qu'il y a un angle droit.
:::

## Question 2 : La figure 2

::: methode
Chercher le codage de l'angle droit.
:::

::: etape
Le milieu est codé, mais la droite est penchée : pas d'angle droit.
:::

[IMAGE:tr3461_q2_corrige]

::: resultat
Non : par le milieu de $[CD]$, mais pas perpendiculaire.
:::

::: attention Erreur fréquente
Se contenter du milieu.
:::

## Question 3 : La figure 3

::: methode
Vérifier les deux codages.
:::

::: etape
Milieu codé et angle droit codé.
:::

::: resultat
Oui : perpendiculaire à $[EF]$ et par son milieu.
:::

::: attention Erreur fréquente
Oublier de citer les deux codages dans la justification.
:::

## Question 4 : La figure 4

::: methode
Sans codage, on ne conclut pas.
:::

::: etape
La droite « semble » perpendiculaire et au milieu, mais rien n'est codé.
:::

[IMAGE_2]

::: resultat
Non, on ne peut pas l'affirmer : aucun codage.
:::

::: attention Erreur fréquente
Conclure « à l'œil ».
:::

## Question 5 : Compléter le codage de la figure 4

::: methode
Vérifier aux instruments, puis coder.
:::

::: etape
Règle graduée pour le milieu, équerre pour l'angle droit.
:::

[IMAGE:tr3461_q5_corrige]

::: resultat
Les deux petits traits du milieu et le petit carré de l'angle droit, après vérification.
:::

::: attention Erreur fréquente
Coder sans avoir vérifié.
:::

::: retenir
Médiatrice : les deux codages, milieu et angle droit.
:::
"""

ETAPES[3462] = r"""
## Question 1 : La position du milieu

::: methode
Le milieu est à la moitié de la longueur.
:::

::: etape
$7 \div 2 = 3{,}5$.
:::

[IMAGE:tr3462_q1_corrige]

::: resultat
$7 \div 2 = 3{,}5$ : $M$ est à $3{,}5$ cm de $A$.
:::

::: attention Erreur fréquente
Placer $M$ à $3{,}7$ cm en lisant mal la règle.
:::

## Question 2 : Placer et vérifier le milieu

::: methode
Mesurer l'autre moitié.
:::

::: etape
$7 - 3{,}5 = 3{,}5$.
:::

::: resultat
$MA = MB = 3{,}5$ cm.
:::

::: attention Erreur fréquente
Ne mesurer qu'un côté.
:::

## Question 3 : Tracer et coder la médiatrice

::: methode
Équerre posée sur $[AB]$, angle droit en $M$.
:::

::: etape
On trace la perpendiculaire des deux côtés de $[AB]$, puis on code.
:::

[IMAGE_1]

::: resultat
Perpendiculaire à $[AB]$ en $M$, prolongée des deux côtés ; codage du milieu et de l'angle droit.
:::

::: attention Erreur fréquente
Tracer seulement une demi-droite au-dessus du segment.
:::

## Question 4 : Les distances $NA$ et $NB$

::: methode
Mesurer, puis comparer.
:::

::: etape
On mesure environ $4{,}6$ cm de chaque côté.
:::

[IMAGE:tr3462_q4_corrige]

::: resultat
$NA = NB \approx 4{,}6$ cm : $N$ est à égale distance de $A$ et de $B$.
:::

::: attention Erreur fréquente
Mesurer $NM$ au lieu de $NA$.
:::

## Question 5 : L'erreur de Tom

::: methode
Vérifier si la droite passe par le milieu.
:::

::: etape
$7 - 3 = 4$ et $3 \neq 4$.
:::

[IMAGE:tr3462_q5_corrige]

::: resultat
Elle ne passe pas par le milieu ($3$ cm d'un côté, $4$ cm de l'autre).
:::

::: attention Erreur fréquente
Croire qu'une perpendiculaire suffit.
:::

::: retenir
À l'équerre : d'abord le milieu, puis la perpendiculaire.
:::
"""

ETAPES[3464] = r"""
## Question 1 : La longueur $MB$

::: methode
Un point de la médiatrice est à égale distance des extrémités.
:::

::: etape
On sait que $M$ est sur la médiatrice de $[AB]$, donc $MB = MA$.
:::

::: resultat
$M$ est sur la médiatrice de $[AB]$, donc $MB = MA = 5$ cm.
:::

::: attention Erreur fréquente
Mesurer sur la figure au lieu de justifier.
:::

## Question 2 : La longueur $NA$

::: methode
Même propriété avec $N$.
:::

::: etape
On sait que $N$ est sur la médiatrice de $[AB]$, donc $NA = NB$.
:::

[IMAGE_2]

::: resultat
$N$ est sur la médiatrice de $[AB]$, donc $NA = NB = 4{,}2$ cm.
:::

::: attention Erreur fréquente
Écrire $NA = MA$.
:::

## Question 3 : Le triangle $MAB$

::: methode
Deux côtés égaux : triangle isocèle.
:::

::: etape
$MA = MB = 5$ cm ; $5 + 5 + 6 = 16$.
:::

[IMAGE:tr3464_q3_corrige]

::: resultat
Isocèle en $M$ ; périmètre $5 + 5 + 6 = 16$ cm.
:::

::: attention Erreur fréquente
Oublier le côté $[AB]$ de $6$ cm.
:::

## Question 4 : L'affirmation de Léo

::: methode
$PA = PB$ seulement si $P$ est sur la médiatrice.
:::

::: etape
$P$ n'est pas sur $(d)$ ; on mesure $PA \approx 2{,}8$ cm et $PB \approx 5{,}4$ cm.
:::

[IMAGE:tr3464_q4_corrige]

::: resultat
Non : $P$ n'est pas sur la médiatrice, donc $PA \neq PB$ ; $P$ est plus proche de $A$.
:::

::: attention Erreur fréquente
Croire que tout point « au-dessus » de $[AB]$ est équidistant.
:::

## Question 5 : Le périmètre de $AMBN$

::: methode
Additionner les quatre côtés.
:::

::: etape
$5 + 5 + 4{,}2 + 4{,}2 = 18{,}4$.
:::

::: resultat
$5 + 5 + 4{,}2 + 4{,}2 = 18{,}4$ cm.
:::

::: attention Erreur fréquente
Compter $[AB]$, qui est une diagonale de $AMBN$.
:::

::: retenir
Sur la médiatrice de $[AB]$ : $PA = PB$.
:::
"""

ETAPES[3467] = r"""
## Question 1 : Un écartement trop petit

::: methode
L'écartement doit dépasser la moitié du segment.
:::

::: etape
$9 \div 2 = 4{,}5$ et $4 < 4{,}5$ : $4 + 4 = 8$ et $8 < 9$.
:::

[IMAGE_2]

::: resultat
$4$ cm est moins que la moitié de $9$ cm ($4{,}5$ cm) : les arcs ne se coupent pas.
:::

::: attention Erreur fréquente
Croire que n'importe quel écartement convient.
:::

## Question 2 : La construction

::: methode
Même écartement pour les quatre arcs.
:::

::: etape
Deux arcs de centre $A$, deux de centre $B$, de rayon $6$ cm ; ils se coupent en $P$ et $Q$.
:::

[IMAGE_1]

::: resultat
Quatre arcs de rayon $6$ cm (deux de centre $A$, deux de centre $B$), puis la droite $(PQ)$.
:::

::: attention Erreur fréquente
Changer d'écartement entre $A$ et $B$.
:::

## Question 3 : Pourquoi $(PQ)$ est la médiatrice

::: methode
Deux points équidistants de $A$ et $B$ suffisent.
:::

::: etape
$PA = PB = 6$ cm et $QA = QB = 6$ cm (rayons).
:::

[IMAGE:tr3467_q3_corrige]

::: resultat
$PA = PB = 6$ cm et $QA = QB = 6$ cm : $P$ et $Q$ sont sur la médiatrice, qui est donc $(PQ)$.
:::

::: attention Erreur fréquente
Se servir d'un seul point.
:::

## Question 4 : Vérifier avec les instruments

::: methode
Règle pour le milieu, équerre pour l'angle.
:::

::: etape
$9 \div 2 = 4{,}5$ : on lit $4{,}5$ cm de chaque côté de $M$.
:::

::: resultat
$MA = MB = 4{,}5$ cm et l'angle en $M$ est droit.
:::

::: attention Erreur fréquente
Vérifier seulement l'angle droit.
:::

## Question 5 : Un autre écartement

::: methode
Les nouveaux points sont aussi équidistants de $A$ et $B$.
:::

::: etape
$5 > 4{,}5$ : les arcs se coupent en d'autres points, tous sur la médiatrice.
:::

[IMAGE:tr3467_q5_corrige]

::: resultat
D'autres points, mais la même droite : la médiatrice de $[AB]$.
:::

::: attention Erreur fréquente
Croire qu'on obtient une autre médiatrice.
:::

::: retenir
Au compas : même écartement, plus grand que la moitié du segment.
:::
"""

ETAPES[3470] = r"""
## Question 1 : Le point $D$

::: methode
Comparer $DA$ et $DB$.
:::

::: etape
$D$ est le milieu : $8 \div 2 = 4$.
:::

::: resultat
Oui : $DA = DB = 4$ cm.
:::

::: attention Erreur fréquente
Oublier que le milieu est sur la médiatrice.
:::

## Question 2 : Le point $E$

::: methode
Comparer $EA$ et $EB$.
:::

::: etape
$EA = 3$ et $EB = 8 - 3 = 5$.
:::

::: resultat
Non : $EA = 3$ cm et $EB = 5$ cm.
:::

::: attention Erreur fréquente
Croire qu'un point de $[AB]$ est toujours sur la médiatrice.
:::

## Question 3 : Les points $F$ et $G$

::: methode
Égalité des distances : sur la médiatrice.
:::

::: etape
$FA = FB = 6$ ; $GA = 6$ et $GB = 6{,}5$.
:::

[IMAGE:tr3470_q3_corrige]

::: resultat
$F$ oui ($FA = FB = 6$ cm) ; $G$ non ($6 \neq 6{,}5$).
:::

::: attention Erreur fréquente
Trouver $G$ « presque » équidistant et dire oui.
:::

## Question 4 : Le point $C$

::: methode
Définition de la médiatrice, puis propriété.
:::

::: etape
$C$ est sur la perpendiculaire au milieu : sur la médiatrice ; on mesure $CA = 5$ cm.
:::

[IMAGE:tr3470_q4_corrige]

::: resultat
Oui, par définition de la médiatrice ; donc $CA = CB$, et l'on mesure $5$ cm.
:::

::: attention Erreur fréquente
Mesurer $CD = 3$ cm à la place de $CA$.
:::

## Question 5 : La construction

::: methode
Tracer la médiatrice, puis placer chaque point.
:::

::: etape
$C$, $D$, $F$ tombent sur la médiatrice ; $E$ et $G$ à côté.
:::

[IMAGE_1]

::: resultat
$C$, $D$, $F$ sur la médiatrice ; $E$ et $G$ en dehors.
:::

::: attention Erreur fréquente
Placer $F$ au jugé au lieu du compas.
:::

::: retenir
Sur la médiatrice de $[AB]$ $\Leftrightarrow$ même distance à $A$ et à $B$.
:::
"""

ETAPES[3468] = r"""
## Question 1 : Pourquoi $A$ est sur la médiatrice

::: methode
Égale distance de $B$ et $C$ : sur la médiatrice de $[BC]$.
:::

::: etape
$AB = AC = 6$ cm.
:::

::: resultat
$AB = AC$ : $A$ est à égale distance de $B$ et de $C$, donc sur la médiatrice de $[BC]$.
:::

::: attention Erreur fréquente
Le justifier par le dessin.
:::

## Question 2 : La construction

::: methode
La base, sa médiatrice, puis un arc de rayon $6$ cm.
:::

::: etape
$[BC]$ de $7$ cm ; médiatrice ; arc de centre $B$ de rayon $6$ cm qui coupe la médiatrice en $A$.
:::

[IMAGE_1]

::: resultat
Base $[BC]$, médiatrice, arc de centre $B$ et de rayon $6$ cm.
:::

::: attention Erreur fréquente
Placer $A$ au jugé sur la médiatrice.
:::

## Question 3 : Le nombre de positions de $A$

::: methode
L'arc coupe la médiatrice des deux côtés de $[BC]$.
:::

::: etape
Un point au-dessus, un point au-dessous.
:::

[IMAGE:tr3468_q3_corrige]

::: resultat
Deux positions, de part et d'autre de $[BC]$.
:::

::: attention Erreur fréquente
N'en voir qu'une.
:::

## Question 4 : La longueur $AH$

::: methode
Mesurer sur la figure construite.
:::

::: etape
$H$ est le milieu de $[BC]$ ; on mesure $AH$.
:::

[IMAGE:tr3468_q4_corrige]

::: resultat
$AH \approx 4{,}9$ cm.
:::

::: attention Erreur fréquente
Confondre $AH$ et $AB$.
:::

## Question 5 : Le périmètre

::: methode
Additionner les trois côtés.
:::

::: etape
$6 + 6 + 7 = 19$.
:::

::: resultat
$6 + 6 + 7 = 19$ cm.
:::

::: attention Erreur fréquente
Compter $AH$ dans le périmètre.
:::

::: retenir
Le sommet principal d'un triangle isocèle est sur la médiatrice de la base.
:::
"""

ETAPES[3473] = r"""
## Question 1 : Traduire la condition

::: methode
Égale distance de deux points : la médiatrice.
:::

::: etape
Les points à égale distance de $A$ et $B$ forment la médiatrice de $[AB]$.
:::

::: resultat
La borne est sur la médiatrice de $[AB]$.
:::

::: attention Erreur fréquente
Penser au milieu de $[AB]$ seulement.
:::

## Question 2 : Construire la médiatrice

::: methode
Au compas, écartement plus grand que la moitié de $AB$.
:::

::: etape
$AB \approx 5{,}4$ cm ; la moitié vaut environ $2{,}7$ cm ; $4$ cm convient.
:::

::: resultat
Médiatrice au compas (rayon $4$ cm par exemple).
:::

::: attention Erreur fréquente
Prendre un rayon de $2$ cm, trop petit.
:::

## Question 3 : Placer la borne $K$

::: methode
Deux conditions : la médiatrice et la route.
:::

::: etape
On cherche le point commun aux deux droites.
:::

[IMAGE_2]

::: resultat
$K$ est le point d'intersection de la médiatrice et de la route.
:::

::: attention Erreur fréquente
Oublier la condition « au bord de la route ».
:::

## Question 4 : Les distances réelles

::: methode
Mesurer, puis utiliser l'échelle ($1$ cm pour $100$ m).
:::

::: etape
On mesure $4{,}2$ cm ; $4{,}2 \times 100 = 420$.
:::

::: resultat
$KA = KB \approx 4{,}2$ cm, soit environ $420$ m.
:::

::: attention Erreur fréquente
Donner $4{,}2$ m.
:::

## Question 5 : Un seul emplacement ?

::: methode
Compter les points communs de deux droites sécantes.
:::

::: etape
La médiatrice n'est pas parallèle à la route : un seul point commun.
:::

[IMAGE:tr3473_q5_corrige]

::: resultat
Non : deux droites sécantes n'ont qu'un point commun.
:::

::: attention Erreur fréquente
Chercher un second point de l'autre côté de $[AB]$.
:::

## Question 6 : Le milieu de $[AB]$

::: methode
Vérifier les deux conditions.
:::

::: etape
Le milieu est à $3$ cm de la route : il n'est pas au bord.
:::

[IMAGE:tr3473_q6_corrige]

::: resultat
Le milieu de $[AB]$ n'est pas au bord de la route.
:::

::: attention Erreur fréquente
Confondre « équidistant » et « milieu ».
:::

::: retenir
Équidistant de $A$ et $B$ avec une autre condition : intersection de la médiatrice et d'une autre ligne.
:::
"""

ETAPES[3476] = r"""
## Question 1 : Les points équidistants de $A$ et $B$

::: methode
Propriété de la médiatrice.
:::

::: etape
$MA = MB$ : $M$ est sur la médiatrice de $[AB]$.
:::

::: resultat
Sur la médiatrice de $[AB]$.
:::

::: attention Erreur fréquente
Répondre « au milieu ».
:::

## Question 2 : Les points à $5$ cm de $A$

::: methode
Distance donnée à un point : un cercle.
:::

::: etape
Tous les points à $5$ cm de $A$.
:::

::: resultat
Sur le cercle de centre $A$ et de rayon $5$ cm.
:::

::: attention Erreur fréquente
Penser à un seul point.
:::

## Question 3 : Avec $MA = 5$ cm

::: methode
Intersection du cercle et de la médiatrice.
:::

::: etape
$5 > 8 \div 2 = 4$ : le cercle coupe la médiatrice deux fois.
:::

[IMAGE_1]

::: resultat
Deux points, avec $MA = MB = 5$ cm.
:::

::: attention Erreur fréquente
Oublier le point situé sous $[AB]$.
:::

## Question 4 : Avec $MA = 4$ cm

::: methode
Comparer le rayon à la moitié de $AB$.
:::

::: etape
$4 = 8 \div 2$ : le cercle touche la médiatrice au milieu.
:::

[IMAGE:tr3476_q4_corrige]

::: resultat
Un seul point : le milieu de $[AB]$.
:::

::: attention Erreur fréquente
Chercher deux points comme avant.
:::

## Question 5 : Avec $MA = 3$ cm

::: methode
Même comparaison.
:::

::: etape
$3 < 4$ : le cercle n'atteint pas la médiatrice.
:::

[IMAGE:tr3476_q5_corrige]

::: resultat
Aucun point.
:::

::: attention Erreur fréquente
Dessiner un point « presque » sur la médiatrice.
:::

## Question 6 : Le cas général

::: methode
Comparer la distance à $4$ cm, moitié de $AB$.
:::

::: etape
Plus que $4$ : deux points ; $4$ : un point ; moins : aucun.
:::

::: resultat
Deux points au-delà de $4$ cm, un point pour $4$ cm, aucun en dessous.
:::

::: attention Erreur fréquente
Comparer à $8$ cm au lieu de $4$ cm.
:::

::: retenir
Une médiatrice et un cercle : deux, un ou aucun point commun.
:::
"""

ETAPES[3479] = r"""
## Question 1 : Le point $C$

::: methode
Égale distance de $A$ et $B$ : sur la médiatrice.
:::

::: etape
On sait que $CA = CB = 4$ cm.
:::

::: resultat
$CA = CB = 4$ cm, donc $C$ est sur la médiatrice de $[AB]$.
:::

::: attention Erreur fréquente
Le dire « parce que c'est au milieu ».
:::

## Question 2 : Le point $D$

::: methode
Même propriété.
:::

::: etape
On sait que $DA = DB = 7$ cm.
:::

::: resultat
$DA = DB = 7$ cm, donc $D$ est sur la médiatrice de $[AB]$.
:::

::: attention Erreur fréquente
Confondre $DA$ et $DC$.
:::

## Question 3 : La droite $(CD)$

::: methode
Deux points de la médiatrice la déterminent.
:::

::: etape
$C$ et $D$ sont deux points distincts de la médiatrice de $[AB]$.
:::

[IMAGE:tr3479_q3_corrige]

::: resultat
$(CD)$ est la médiatrice de $[AB]$ : $(CD) \perp (AB)$ et passe par le milieu de $[AB]$.
:::

::: attention Erreur fréquente
Oublier de conclure sur la perpendicularité.
:::

## Question 4 : La construction en vraie grandeur

::: methode
Base $[AB]$, puis arcs.
:::

::: etape
$[AB]$ de $6$ cm ; arcs de rayon $4$ cm (pour $C$, en dessous) et $7$ cm (pour $D$, au-dessus).
:::

[IMAGE_2]

::: resultat
$[AB]$ de $6$ cm, puis arcs de rayon $4$ cm (pour $C$) et $7$ cm (pour $D$).
:::

::: attention Erreur fréquente
Placer $C$ et $D$ du même côté.
:::

## Question 5 : La baguette $CD$ et le périmètre

::: methode
Mesurer $CD$ ; additionner les quatre côtés.
:::

::: etape
On mesure $CD \approx 9{,}0$ cm ; $4 + 4 + 7 + 7 = 22$.
:::

[IMAGE:tr3479_q5_corrige]

::: resultat
$CD \approx 9$ cm ; périmètre $22$ cm.
:::

::: attention Erreur fréquente
Compter $CD$ dans le périmètre.
:::

::: retenir
Deux points équidistants de $A$ et $B$ suffisent pour tracer la médiatrice.
:::
"""

ETAPES[3475] = r"""
## Question 1 : Le plan à l'échelle

::: methode
$1$ cm représente $10$ m.
:::

::: etape
$60 \div 10 = 6$.
:::

::: resultat
Carré de $6$ cm de côté.
:::

::: attention Erreur fréquente
Multiplier par $10$.
:::

## Question 2 : Les points équidistants

::: methode
Égale distance de deux points : la médiatrice.
:::

::: etape
De $A$ et $B$ : médiatrice de $[AB]$ ; de $B$ et $C$ : médiatrice de $[BC]$.
:::

::: resultat
Sur la médiatrice de $[AB]$ ; sur la médiatrice de $[BC]$.
:::

::: attention Erreur fréquente
Citer les diagonales du carré.
:::

## Question 3 : Le point $O$

::: methode
Intersection des deux médiatrices.
:::

::: etape
$O$ est sur les deux : $OA = OB$ et $OB = OC$.
:::

[IMAGE_2]

::: resultat
$O$ est le point d'intersection des deux médiatrices ; $OA = OB$ et $OB = OC$.
:::

::: attention Erreur fréquente
Ne tracer qu'une médiatrice.
:::

## Question 4 : Le quatrième coin et les distances

::: methode
Même raisonnement pour $[DC]$, puis l'échelle.
:::

::: etape
$OD = OC$ ; on mesure $4{,}2$ cm ; $4{,}2 \times 10 = 42$.
:::

[IMAGE:tr3475_q4_corrige]

::: resultat
$OD = OC$ (médiatrice de $[DC]$) ; $OA \approx 4{,}2$ cm, soit environ $42$ m.
:::

::: attention Erreur fréquente
Oublier de repasser en mètres.
:::

## Question 5 : Le banc $S$

::: methode
Médiatrice de $[AB]$ et cercle de centre $A$ de rayon $5$ cm.
:::

::: etape
$50 \div 10 = 5$ ; l'intersection dans le square est à $4$ cm de $[AB]$, soit $40$ m.
:::

[IMAGE:tr3475_q5_corrige]

::: resultat
$S$ : intersection de la médiatrice de $[AB]$ et de l'arc de centre $A$ de rayon $5$ cm ; $SB = 50$ m ; $40$ m du côté $[AB]$.
:::

::: attention Erreur fréquente
Garder le point situé hors du square.
:::

::: retenir
Équidistant de trois points : intersection de deux médiatrices.
:::
"""

ALT = {
    "cours_reconnaitre": "Trois droites qui coupent [EF] : (d1) par le milieu avec un angle droit, médiatrice ; (d2) par le milieu à 80°, non ; (d3) perpendiculaire à 2 cm de E, non.",
    "cours_equerre": "L'équerre posée sur [RS], l'angle droit au milieu I : 2,5 cm de chaque côté ; la médiatrice en vert.",
    "cours_regions": "La médiatrice de [AB] partage le plan : à gauche, plus près de A ; à droite, plus près de B.",
    "cours_test_points": "Segment [UV] et sa médiatrice : R, à 4 cm de U et de V, est dessus ; S, à 3 cm et 3,5 cm, n'y est pas.",
    "cours_isocele_base": "Base [EF] et sa médiatrice : G, 4 cm au-dessus du milieu, donne un triangle isocèle ; un autre sommet plus haut en pointillés.",
    "tr3462_enonce": "Segment [AB] de 7 cm.",
    "tr3467_enonce": "Segment [AB] de 9 cm, penché.",
    "tr3470_enonce": "Segment [AB] de 8 cm.",
    "tr3468_enonce": "Base [BC] de 7 cm ; on veut AB = AC = 6 cm.",
    "tr3476_enonce": "Segment [AB] de 8 cm.",
    "tr3461_q1_corrige": "Figure 1 agrandie : droite perpendiculaire à [AB] à 1 cm de A et 2 cm de B, pas au milieu.",
    "tr3461_q2_corrige": "Figure 2 agrandie : droite par le milieu de [CD] mais penchée ; la vraie perpendiculaire en pointillés verts.",
    "tr3461_q5_corrige": "Figure 4 avec les codages ajoutés en vert : milieu et angle droit.",
    "tr3462_q1_corrige": "Segment [AB] de 7 cm et son milieu M : 3,5 cm de chaque côté.",
    "tr3462_q4_corrige": "N sur la médiatrice, à 3 cm de M : NA et NB mesurent environ 4,6 cm.",
    "tr3462_q5_corrige": "La droite de Tom coupe [AB] à 3 cm de A et 4 cm de B : elle ne passe pas par le milieu.",
    "tr3464_q3_corrige": "Triangle MAB isocèle en M : 5 cm, 5 cm et 6 cm, périmètre 16 cm.",
    "tr3464_q4_corrige": "P est du côté de A par rapport à la médiatrice (d) : PA < PB.",
    "tr3467_q3_corrige": "P et Q sont à 6 cm de A et de B : la droite (PQ) est la médiatrice de [AB].",
    "tr3467_q5_corrige": "Arcs de rayon 6 cm (vert) et 5 cm (orange) : les quatre points sont sur la même droite, la médiatrice.",
    "tr3470_q3_corrige": "F est à 6 cm de A et de B : sur la médiatrice ; G est à 6 cm de A et 6,5 cm de B : non.",
    "tr3470_q4_corrige": "C sur la médiatrice, à 3 cm de [AB] : CA = CB = 5 cm.",
    "tr3468_q3_corrige": "Deux positions du sommet : A au-dessus de [BC], A' au-dessous, sur la médiatrice.",
    "tr3468_q4_corrige": "Triangle ABC isocèle en A et la hauteur [AH] sur la médiatrice : AH ≈ 4,9 cm.",
    "tr3473_q5_corrige": "La médiatrice de [AB] coupe la route en un seul point K.",
    "tr3473_q6_corrige": "Le milieu M de [AB] est à 3 cm de la route : il n'est pas au bord.",
    "tr3476_q4_corrige": "Cercle de centre A et de rayon 4 cm : il touche la médiatrice en un seul point, le milieu M.",
    "tr3476_q5_corrige": "Cercle de centre A et de rayon 3 cm : il n'atteint pas la médiatrice.",
    "tr3479_q3_corrige": "Cerf-volant ACBD : la droite (CD) est perpendiculaire à (AB) en son milieu I.",
    "tr3479_q5_corrige": "Cerf-volant : côtés de 4 cm et de 7 cm, périmètre 22 cm ; baguette CD d'environ 9 cm.",
    "tr3475_q4_corrige": "Square ABCD : O est à la même distance des quatre coins, environ 4,2 cm, soit 42 m.",
    "tr3475_q5_corrige": "Le banc S : sur la médiatrice de [AB] et sur l'arc de centre A de rayon 5 cm, à 4 cm de [AB].",
}
