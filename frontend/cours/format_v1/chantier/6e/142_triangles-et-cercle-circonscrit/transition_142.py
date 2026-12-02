# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 142 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_142_origine : relations des textes recalculées (≥ 70 au total), « EF \approx 4{,}6 » et « ST \approx 5{,}8 »
# dans les exercices, énoncés sans la réponse, cours sans les exemples des exercices (« KL = 7 », « ST = 5 »…).
SAUVEGARDE = "avant_transition_20261130"

ETAPES = {}

ETAPES[3509] = r"""
## Question 1 : La nature des cinq triangles

::: methode
Lire les codages : petits traits (côtés égaux), petit carré (angle droit).
:::

::: etape
$ABC$ : deux côtés codés en $A$. $DEF$ : trois côtés codés. $GHI$ : carré en $H$. $JKL$ : carré et deux côtés codés en $J$. $XYZ$ : aucun codage.
:::

[IMAGE_2]

::: resultat
$ABC$ isocèle en $A$ ; $DEF$ équilatéral ; $GHI$ rectangle en $H$ ; $JKL$ rectangle isocèle en $J$ ; $XYZ$ : on ne peut pas conclure.
:::

::: attention Erreur fréquente
Conclure « à l'œil » pour $XYZ$.
:::

## Question 2 : Sommet principal, base et angles à la base

::: methode
Le sommet principal est commun aux deux côtés égaux ; la base lui est opposée.
:::

::: etape
$AB = AC$ : les deux côtés égaux partent de $A$.
:::

::: resultat
a) Sommet principal $A$, base $[BC]$. b) $\widehat{ABC}$ et $\widehat{ACB}$.
:::

::: attention Erreur fréquente
Prendre l'angle en $A$ pour un angle à la base.
:::

## Question 3 : Hypoténuse et côté opposé dans $GHI$

::: methode
L'hypoténuse est opposée à l'angle droit.
:::

::: etape
L'angle droit est en $H$ ; le côté qui ne passe pas par $G$ est $[HI]$.
:::

[IMAGE:tr3509_q3_corrige]

::: resultat
a) L'hypoténuse est $[GI]$. b) Le côté opposé à $G$ est $[HI]$.
:::

::: attention Erreur fréquente
Prendre pour hypoténuse un côté de l'angle droit.
:::

## Question 4 : Deux figures à main levée codées

::: methode
Reporter chaque donnée : longueurs, traits, angle, carré.
:::

::: etape
$MNP$ : $MN = MP = 5$ cm codés, arc de $40^\circ$ en $M$. $UVW$ : carré en $V$, $3$ cm et $4$ cm.
:::

[IMAGE_3]

::: resultat
Les deux figures codées sont dessinées ci-dessus.
:::

::: attention Erreur fréquente
Oublier de coder $MP = 5$ cm, égal à $MN$.
:::

## Question 5 : Vrai ou faux ?

::: methode
Revenir aux définitions ; le dessin ne prouve rien.
:::

::: etape
a) Trois côtés égaux, donc deux aussi. b) $JKL$ en est un exemple. c) Aucun codage sur $XYZ$.
:::

[IMAGE:tr3509_q5_corrige]

::: resultat
a) Vrai. b) Vrai. c) Faux.
:::

::: attention Erreur fréquente
Croire qu'un équilatéral n'est pas isocèle.
:::

::: retenir
La nature d'un triangle se lit sur les données et le codage, jamais sur le dessin.
:::
"""

ETAPES[3503] = r"""
## Question 1 : Où se trouve le point $M$ ?

::: methode
Les points à une distance donnée d'un point forment un cercle.
:::

::: etape
$KM = 4{,}5$ cm : cercle de centre $K$. $LM = 5$ cm : cercle de centre $L$.
:::

[IMAGE:tr3503_q1_corrige]

::: resultat
Sur le cercle de centre $K$ de rayon $4{,}5$ cm, et sur le cercle de centre $L$ de rayon $5$ cm.
:::

::: attention Erreur fréquente
Inverser les rayons : l'arc de centre $K$ a le rayon $KM$.
:::

## Question 2 : La construction au compas

::: methode
$M$ est sur les deux cercles : à l'intersection des deux arcs.
:::

::: etape
Tracer $[KL]$ de $7$ cm, puis les deux arcs ; laisser les arcs visibles.
:::

[IMAGE_2]

::: resultat
$[KL]$, puis deux arcs (centre $K$, rayon $4{,}5$ cm ; centre $L$, rayon $5$ cm) : $M$ est à leur intersection.
:::

::: attention Erreur fréquente
Effacer les arcs : ce sont les traits de construction.
:::

## Question 3 : Deux points possibles

::: methode
Comparer les deux triangles obtenus.
:::

::: etape
Les deux triangles ont les mêmes longueurs : $7$, $4{,}5$ et $5$ cm.
:::

[IMAGE:tr3503_q3_corrige]

::: resultat
L'un ou l'autre : les deux triangles sont superposables.
:::

::: attention Erreur fréquente
Croire qu'un seul des deux points est juste.
:::

## Question 4 : Le triangle équilatéral $EFG$

::: methode
Les trois côtés mesurent $4{,}5$ cm.
:::

::: etape
Tracer $[EF]$ de $4{,}5$ cm, puis deux arcs de rayon $4{,}5$ cm centrés en $E$ et en $F$.
:::

[IMAGE_3]

::: resultat
Écartement de $4{,}5$ cm pour les deux arcs.
:::

::: attention Erreur fréquente
Changer d'écartement entre les deux arcs.
:::

## Question 5 : Le triangle isocèle $RST$

::: methode
Isocèle en $R$ : $RS = RT = 6$ cm.
:::

::: etape
Tracer $[ST]$ de $4$ cm, puis deux arcs de rayon $6$ cm centrés en $S$ et en $T$.
:::

[IMAGE:tr3503_q5_corrige]

::: resultat
$[ST]$ de $4$ cm, puis deux arcs de rayon $6$ cm centrés en $S$ et en $T$.
:::

::: attention Erreur fréquente
Prendre $[RS]$ pour la base.
:::

::: retenir
Trois longueurs : un côté, puis deux arcs ; le sommet est à leur intersection.
:::
"""

ETAPES[3506] = r"""
## Question 1 : Pourquoi les arcs ne se coupent pas

::: methode
Comparer $AC + BC$ à $AB$.
:::

::: etape
$3 + 4 = 7$ et $7 < 8$ : il manque $8 - 7 = 1$ cm.
:::

[IMAGE:tr3506_q1_corrige]

::: resultat
$3 + 4 = 7$ et $7 < 8$ : les arcs ne peuvent pas se rejoindre.
:::

::: attention Erreur fréquente
Croire qu'il suffit d'écarter davantage le compas.
:::

## Question 2 : Les cinq cas

::: methode
La plus grande longueur doit être plus petite que la somme des deux autres.
:::

::: etape
a) $5 + 6 = 11$ et $7 < 11$. b) $2 + 3 = 5$ et $6 > 5$. c) $4 + 4 = 8$ et $9 > 8$. d) $3 + 5 = 8$ : égalité. e) $6 + 6 = 12$ et $6 < 12$.
:::

[IMAGE_2]

::: resultat
a) Oui. b) Non. c) Non. d) Non, le triangle est aplati. e) Oui.
:::

::: attention Erreur fréquente
Comparer avec une autre longueur que la plus grande.
:::

## Question 3 : Le troisième côté

::: methode
Tester chaque longueur avec la règle de la plus grande.
:::

::: etape
$3 + 3 = 6$ et $7 > 6$ : non. $3 + 5 = 8$ et $7 < 8$ : oui. $3 + 7 = 10$ et $9 < 10$ : oui. $3 + 7 = 10$ : aplati. $11 > 10$ : non.
:::

[IMAGE:tr3506_q3_corrige]

::: resultat
$5$ cm et $9$ cm.
:::

::: attention Erreur fréquente
Garder $10$ cm, qui donne un triangle aplati.
:::

## Question 4 : La ficelle de $12$ cm

::: methode
Les deux autres côtés se partagent ce qui reste.
:::

::: etape
$12 - 6 = 6$ : les deux autres côtés font $6$ cm en tout, autant que le grand côté.
:::

[IMAGE:tr3506_q4_corrige]

::: resultat
Non : le triangle serait aplati.
:::

::: attention Erreur fréquente
Oublier que l'égalité donne un triangle aplati.
:::

::: retenir
Plus grande longueur $<$ somme des deux autres : le triangle existe.
:::
"""

ETAPES[3505] = r"""
## Question 1 : Construire le triangle $DEF$

::: methode
Côté, angle compris, puis la seconde longueur.
:::

::: etape
$[DE]$ de $6$ cm ; angle de $50^\circ$ en $D$ au rapporteur ; $F$ à $4$ cm de $D$ ; tracer $[EF]$.
:::

[IMAGE_2]

::: resultat
$[DE]$ de $6$ cm, angle de $50^\circ$ en $D$, $F$ à $4$ cm de $D$, puis $[EF]$.
:::

::: attention Erreur fréquente
Construire l'angle en $E$ au lieu de $D$.
:::

## Question 2 : Mesurer $EF$

::: methode
Mesurer à la règle, au millimètre.
:::

::: etape
On lit un peu plus de $4{,}5$ cm : $4{,}6$ cm.
:::

::: resultat
$EF \approx 4{,}6$ cm.
:::

::: attention Erreur fréquente
Calculer $6 - 4 = 2$ : une longueur se mesure.
:::

## Question 3 : Le triangle isocèle $ABC$

::: methode
Isocèle en $A$ : $AC = AB$ ; l'angle de $30^\circ$ est compris.
:::

::: etape
$AC = 4$ cm ; angles à la base : $180 - 30 = 150$ et $150 \div 2 = 75$.
:::

[IMAGE_3]

::: resultat
a) $AC = 4$ cm. c) $\widehat{ABC} = \widehat{ACB} \approx 75^\circ$ : les angles à la base sont égaux.
:::

::: attention Erreur fréquente
Placer l'angle de $30^\circ$ en $B$.
:::

## Question 4 : Le triangle rectangle $RST$

::: methode
Angle droit en $R$ à l'équerre, puis les deux longueurs.
:::

::: etape
$[RS]$ de $5$ cm, perpendiculaire en $R$, $T$ à $3$ cm de $R$ ; on mesure $ST$.
:::

[IMAGE_4]

::: resultat
$ST \approx 5{,}8$ cm.
:::

::: attention Erreur fréquente
Additionner $5 + 3 = 8$.
:::

::: retenir
Deux longueurs et l'angle compris : le côté, l'angle, la seconde longueur.
:::
"""

ETAPES[3512] = r"""
## Question 1 : Construire le triangle $GHI$

::: methode
Côté, puis les deux angles du même côté.
:::

::: etape
$[GH]$ de $6$ cm ; $40^\circ$ en $G$ ; $65^\circ$ en $H$ ; $I$ à l'intersection.
:::

[IMAGE_2]

::: resultat
$[GH]$ de $6$ cm, angles de $40^\circ$ en $G$ et de $65^\circ$ en $H$ du même côté ; $I$ à l'intersection.
:::

::: attention Erreur fréquente
Construire les angles de part et d'autre de $[GH]$.
:::

## Question 2 : Mesurer

::: methode
Mesurer à la règle et au rapporteur.
:::

::: etape
On lit $GI$, $HI$, puis l'angle en $I$.
:::

::: resultat
$GI \approx 5{,}6$ cm, $HI \approx 4$ cm, $\widehat{GIH} \approx 75^\circ$.
:::

::: attention Erreur fréquente
Lire la mauvaise graduation du rapporteur.
:::

## Question 3 : Calculer $\widehat{GIH}$

::: methode
Somme des angles : $180^\circ$.
:::

::: etape
$40 + 65 = 105$ et $180 - 105 = 75$.
:::

::: resultat
$\widehat{GIH} = 180^\circ - (40^\circ + 65^\circ) = 75^\circ$.
:::

::: attention Erreur fréquente
Oublier les parenthèses : $180 - 40 + 65$.
:::

## Question 4 : Le triangle $MNP$

::: methode
Calculer le troisième angle.
:::

::: etape
$180 - (60 + 60) = 60$ : trois angles égaux.
:::

[IMAGE_3]

::: resultat
Trois côtés de $5$ cm ; $\widehat{MPN} = 60^\circ$ : triangle équilatéral.
:::

::: attention Erreur fréquente
Dire seulement « isocèle ».
:::

## Question 5 : Le triangle de Nora

::: methode
La somme des deux angles doit rester sous $180^\circ$.
:::

::: etape
$100 + 85 = 185$ et $185 > 180$.
:::

[IMAGE_4]

::: resultat
Non : $100^\circ + 85^\circ = 185^\circ$, les demi-droites ne se coupent pas.
:::

::: attention Erreur fréquente
Croire qu'un dessin plus grand finira par fermer le triangle.
:::

::: retenir
Un côté et deux angles : construire les angles du même côté ; leur somme doit être inférieure à $180^\circ$.
:::
"""

ETAPES[3515] = r"""
## Question 1 : Le triangle $ABC$

::: methode
Somme des angles : $180^\circ$.
:::

::: etape
$48 + 77 = 125$ et $180 - 125 = 55$.
:::

[IMAGE:tr3515_q1_corrige]

::: resultat
$\widehat{C} = 55^\circ$.
:::

::: attention Erreur fréquente
Mesurer sur la figure, qui n'est pas en vraie grandeur.
:::

## Question 2 : Le triangle rectangle $DEF$

::: methode
Les deux angles aigus ont pour somme $90^\circ$.
:::

::: etape
$90 - 34 = 56$ ; contrôle : $34 + 90 + 56 = 180$.
:::

::: resultat
$\widehat{F} = 56^\circ$.
:::

::: attention Erreur fréquente
Oublier l'angle droit : $180 - 34 = 146$.
:::

## Question 3 : Le triangle isocèle $GHI$

::: methode
$\widehat{G}$ est au sommet principal : les deux angles à la base sont égaux.
:::

::: etape
$180 - 50 = 130$ et $130 \div 2 = 65$.
:::

::: resultat
$\widehat{H} = \widehat{I} = 65^\circ$.
:::

::: attention Erreur fréquente
Prendre $50^\circ$ pour un angle à la base.
:::

## Question 4 : Le triangle isocèle $JKL$

::: methode
$\widehat{K}$ est un angle à la base : $\widehat{L}$ lui est égal.
:::

::: etape
$2 \times 35 = 70$ et $180 - 70 = 110$.
:::

[IMAGE_2]

::: resultat
$\widehat{L} = 35^\circ$ et $\widehat{J} = 110^\circ$.
:::

::: attention Erreur fréquente
Partager $180 - 35$ en deux.
:::

## Question 5 : Le triangle équilatéral

::: methode
Il est isocèle en chaque sommet : trois angles égaux.
:::

::: etape
$180 \div 3 = 60$ ; contrôle : $3 \times 60 = 180$.
:::

::: resultat
Trois angles égaux de somme $180^\circ$ : $180^\circ \div 3 = 60^\circ$.
:::

::: attention Erreur fréquente
Diviser $360$ par $3$.
:::

## Question 6 : Deux angles obtus ou deux angles droits ?

::: methode
Additionner les deux angles et comparer à $180^\circ$.
:::

::: etape
Deux obtus : plus de $90 + 90 = 180$. Deux droits : déjà $180^\circ$, il ne reste rien.
:::

[IMAGE:tr3515_q6_corrige]

::: resultat
Non : la somme dépasserait (ou atteindrait déjà) $180^\circ$.
:::

::: attention Erreur fréquente
Penser qu'un très grand triangle pourrait y arriver.
:::

::: retenir
$\widehat{A} + \widehat{B} + \widehat{C} = 180^\circ$ ; dans un isocèle, les angles à la base sont égaux.
:::
"""

ETAPES[3518] = r"""
## Question 1 : Construire $ABC$

::: methode
Trois longueurs : un côté puis deux arcs.
:::

::: etape
$[AB]$ de $6$ cm ; arc de centre $A$ de rayon $5$ cm ; arc de centre $B$ de rayon $4$ cm.
:::

[IMAGE_2]

::: resultat
$[AB]$ de $6$ cm, arcs de rayons $5$ cm (centre $A$) et $4$ cm (centre $B$).
:::

::: attention Erreur fréquente
Inverser les rayons des deux arcs.
:::

## Question 2 : Deux médiatrices au compas

::: methode
Deux arcs de même rayon, de part et d'autre du côté.
:::

::: etape
Médiatrice de $[AB]$, puis médiatrice de $[BC]$ ; elles se coupent en $O$.
:::

[IMAGE_3]

::: resultat
$O$ est l'intersection des médiatrices de $[AB]$ et de $[BC]$.
:::

::: attention Erreur fréquente
Prendre un rayon plus petit que la moitié du côté : les arcs ne se coupent pas.
:::

## Question 3 : $OA = OB = OC$

::: methode
Un point de la médiatrice d'un segment est à égale distance de ses extrémités.
:::

::: etape
$O$ est sur la médiatrice de $[AB]$, puis sur celle de $[BC]$.
:::

::: resultat
$OA = OB$ (médiatrice de $[AB]$) et $OB = OC$ (médiatrice de $[BC]$).
:::

::: attention Erreur fréquente
Le constater sur le dessin au lieu de le justifier.
:::

## Question 4 : La troisième médiatrice

::: methode
Utiliser $OA = OB = OC$.
:::

::: etape
$OA = OC$ : $O$ est à égale distance de $A$ et de $C$.
:::

::: resultat
$OA = OC$, donc $O$ est sur la médiatrice de $[AC]$.
:::

::: attention Erreur fréquente
Croire qu'il faut la tracer pour le savoir.
:::

## Question 5 : Le cercle circonscrit

::: methode
Centre $O$, rayon $OA$.
:::

::: etape
Le cercle passe par $A$, $B$ et $C$ ; on mesure $OA$.
:::

::: resultat
Cercle de centre $O$, de rayon $OA \approx 3$ cm.
:::

::: attention Erreur fréquente
Tracer un cercle qui passe par les milieux des côtés.
:::

## Question 6 : Le triangle $DEF$

::: methode
Même méthode ; regarder la nature des angles.
:::

::: etape
$5 + 3 = 8$ et $7 < 8$ : $DEF$ existe ; son angle en $F$ est obtus.
:::

[IMAGE_4]

::: resultat
Le centre est à l'extérieur du triangle $DEF$ ; rayon d'environ $4$ cm.
:::

::: attention Erreur fréquente
Croire que le centre est toujours à l'intérieur.
:::

::: retenir
Le centre du cercle circonscrit est le point de concours des médiatrices.
:::
"""

ETAPES[3521] = r"""
## Question 1 : Pourquoi $OA = OB = OC$

::: methode
Les points du bord d'une assiette ronde sont sur un cercle.
:::

::: etape
$A$, $B$, $C$ sont sur le bord, cercle de centre $O$.
:::

::: resultat
$A$, $B$, $C$ sont sur le bord, cercle de centre $O$ : $OA = OB = OC$ (le rayon).
:::

::: attention Erreur fréquente
Penser que $O$ est le milieu de $[AC]$.
:::

## Question 2 : Deux médiatrices

::: methode
Égale distance de deux points : sur la médiatrice.
:::

::: etape
$OA = OB$, puis $OB = OC$.
:::

::: resultat
$OA = OB$ : médiatrice de $[AB]$ ; $OB = OC$ : médiatrice de $[BC]$.
:::

::: attention Erreur fréquente
Confondre médiatrice et hauteur.
:::

## Question 3 : Construire le point $O$

::: methode
Intersection des deux médiatrices, sur le quadrillage.
:::

::: etape
Les deux médiatrices se coupent sur la verticale de $B$.
:::

[IMAGE_2]

::: resultat
$O$ est $5$ carreaux au-dessus de $B$.
:::

::: attention Erreur fréquente
Mal compter les carreaux à partir de $B$.
:::

## Question 4 : Rayon et diamètre de l'assiette

::: methode
Un carreau représente $2$ cm.
:::

::: etape
$5 \times 2 = 10$ et $2 \times 10 = 20$.
:::

[IMAGE:tr3521_q4_corrige]

::: resultat
$OB = 5$ carreaux ; rayon $10$ cm ; diamètre $20$ cm.
:::

::: attention Erreur fréquente
Donner le rayon en carreaux sans l'échelle.
:::

## Question 5 : Le contrôle

::: methode
Tracer le cercle et regarder s'il passe par les trois points.
:::

::: etape
Le cercle de centre $O$ passant par $A$ passe aussi par $B$ et $C$.
:::

::: resultat
Le cercle passe par $A$, $B$, $C$ et suit le bord de l'assiette.
:::

::: attention Erreur fréquente
Ne pas faire ce contrôle.
:::

::: retenir
Trois points d'un cercle suffisent pour retrouver son centre.
:::
"""

ETAPES[3517] = r"""
## Question 1 : L'angle $\widehat{EFG}$

::: methode
Un triangle équilatéral a trois angles de $60^\circ$.
:::

::: etape
$180 \div 3 = 60$.
:::

::: resultat
$\widehat{EFG} = 60^\circ$ (triangle équilatéral).
:::

::: attention Erreur fréquente
Mesurer sur la figure à main levée.
:::

## Question 2 : L'angle $\widehat{GFI}$

::: methode
$FGI$ isocèle en $F$ : les angles en $G$ et en $I$ sont égaux.
:::

::: etape
$2 \times 30 = 60$ et $180 - 60 = 120$.
:::

::: resultat
$\widehat{FIG} = 30^\circ$ et $\widehat{GFI} = 180^\circ - 60^\circ = 120^\circ$.
:::

::: attention Erreur fréquente
Prendre l'angle en $F$ pour un angle à la base.
:::

## Question 3 : Les points sont-ils alignés ?

::: methode
$E$, $F$, $I$ sont alignés si $\widehat{EFI} = 180^\circ$.
:::

::: etape
$60 + 120 = 180$ : un angle plat.
:::

[IMAGE:tr3517_q3_corrige]

::: resultat
$\widehat{EFI} = 60^\circ + 120^\circ = 180^\circ$ : $E$, $F$, $I$ sont alignés.
:::

::: attention Erreur fréquente
Conclure en regardant le dessin.
:::

## Question 4 : La figure en vraie grandeur

::: methode
Construire $EFG$, puis $I$.
:::

::: etape
$EFG$ équilatéral de côté $4$ cm ; $I$ à $4$ cm de $F$, avec un angle de $120^\circ$ en $F$.
:::

[IMAGE_2]

::: resultat
$EFG$ équilatéral de côté $4$ cm, puis $I$ à $4$ cm de $F$ avec $\widehat{GFI} = 120^\circ$.
:::

::: attention Erreur fréquente
Placer $I$ à $4$ cm de $G$.
:::

## Question 5 : Avec un angle de $35^\circ$

::: methode
Refaire le calcul avec $35^\circ$.
:::

::: etape
$180 - 2 \times 35 = 110$ et $60 + 110 = 170$.
:::

[IMAGE_3]

::: resultat
$\widehat{EFI} = 60^\circ + 110^\circ = 170^\circ$ : non alignés ; seul le calcul le prouve.
:::

::: attention Erreur fréquente
Se fier au dessin : $170^\circ$ ressemble à un angle plat.
:::

::: retenir
Trois points sont alignés quand l'angle qu'ils forment est plat : on le prouve par un calcul.
:::
"""

ETAPES[3520] = r"""
## Question 1 : La figure à main levée

::: methode
Coder les côtés égaux et reporter les données.
:::

::: etape
$RS = RT$ codés ; base $[ST]$ de $5$ cm ; arc de $65^\circ$ en $S$.
:::

[IMAGE_1]

::: resultat
$RS = RT$ codés, $ST = 5$ cm, angle de $65^\circ$ en $S$.
:::

::: attention Erreur fréquente
Coder $ST$ comme les deux autres côtés.
:::

## Question 2 : Les angles du triangle

::: methode
Angles à la base égaux, somme $180^\circ$.
:::

::: etape
$2 \times 65 = 130$ et $180 - 130 = 50$.
:::

[IMAGE:tr3520_q2_corrige]

::: resultat
$\widehat{RTS} = 65^\circ$ et $\widehat{SRT} = 50^\circ$.
:::

::: attention Erreur fréquente
Prendre $65^\circ$ pour l'angle au sommet.
:::

## Question 3 : La construction

::: methode
Un côté et deux angles adjacents.
:::

::: etape
$[ST]$ de $5$ cm, $65^\circ$ en $S$ et en $T$ du même côté ; $R$ à l'intersection.
:::

::: resultat
$RS \approx 5{,}9$ cm.
:::

::: attention Erreur fréquente
Construire $50^\circ$ en $S$.
:::

## Question 4 : $R$ et la médiatrice de $[ST]$

::: methode
Un point à égale distance de $S$ et $T$ est sur la médiatrice de $[ST]$.
:::

::: etape
Le triangle est isocèle en $R$ : $RS = RT$.
:::

::: resultat
$RS = RT$, donc $R$ est sur la médiatrice de $[ST]$.
:::

::: attention Erreur fréquente
Le vérifier seulement sur le dessin.
:::

## Question 5 : Le cercle circonscrit

::: methode
Deux médiatrices ; leur intersection est le centre.
:::

::: etape
Médiatrices de $[ST]$ et de $[RS]$ ; centre $O$ ; cercle passant par $R$, $S$, $T$.
:::

[IMAGE_2]

::: resultat
$O$ à l'intersection des médiatrices de $[ST]$ et de $[RS]$ ; rayon d'environ $3{,}3$ cm.
:::

::: attention Erreur fréquente
Prendre pour centre le milieu de $[ST]$.
:::

## Question 6 : Position du centre

::: methode
Regarder si les trois angles sont aigus.
:::

::: etape
$65 < 90$ et $50 < 90$ : trois angles aigus.
:::

::: resultat
Oui : les trois angles sont aigus.
:::

::: attention Erreur fréquente
Penser que le centre est toujours sur un côté.
:::

::: retenir
Triangle aux trois angles aigus : le centre du cercle circonscrit est à l'intérieur.
:::
"""

ALT = {
    "cours_isocele_angles": "Triangle isocèle ABC : angle de 36° au sommet A, deux angles de 72° à la base ; 180 − 36 = 144 et 144 ÷ 2 = 72.",
    "tr3509_q3_corrige": "Triangle GHI rectangle en H : l'hypoténuse [GI] en vert, le côté [HI] opposé à G en orange.",
    "tr3509_q5_corrige": "À gauche, un triangle équilatéral, aussi isocèle ; à droite, un triangle rectangle et isocèle.",
    "tr3503_q1_corrige": "Segment [KL] et deux cercles : centre K et rayon 4,5 cm, centre L et rayon 5 cm ; M est sur les deux.",
    "tr3503_q3_corrige": "Les deux triangles KLM et KLM', symétriques par rapport à (KL), sont superposables.",
    "tr3503_q5_corrige": "Triangle RST isocèle en R : base [ST] de 4 cm, arcs de rayon 6 cm centrés en S et en T.",
    "tr3506_q1_corrige": "Segment [AB] de 8 cm : 3 cm depuis A et 4 cm depuis B laissent un trou de 1 cm.",
    "tr3506_q3_corrige": "Droite graduée : le troisième côté doit être entre 4 et 10 cm ; 5 et 9 conviennent, 3, 10 et 11 non.",
    "tr3506_q4_corrige": "Le côté de 6 cm et, dessous, les deux autres côtés (par exemple 2,5 et 3,5 cm) qui le recouvrent exactement : triangle aplati.",
    "tr3515_q1_corrige": "Les trois angles 48°, 77° et 55° accolés forment un angle plat de 180°.",
    "tr3515_q6_corrige": "Deux angles de 100° aux extrémités d'un segment : les côtés s'écartent et ne se coupent pas.",
    "tr3521_q4_corrige": "Cinq carreaux de 2 cm : rayon 5 × 2 = 10 cm, diamètre 20 cm.",
    "tr3517_q3_corrige": "Angles en F : 60° (EFG) et 120° (GFI) forment un angle plat ; E, F et I sont alignés.",
    "tr3520_q2_corrige": "Triangle RST isocèle en R : 65° en S et en T, 50° en R.",
}
