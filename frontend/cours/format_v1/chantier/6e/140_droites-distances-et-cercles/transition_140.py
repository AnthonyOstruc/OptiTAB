# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 140 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_140_origine : géométrie recalculée (sympy) sur DONNEES, calculs écrits relus (≥ 40), questions = parties du
# corrigé = réponses courtes, figures d'énoncé sans vert, ni « médiatrice » ni « équidistant » dans les exercices.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3452: "tr3452_enonce"}

ETAPES = {}

ETAPES[3440] = r"""
## Question 1 : Le tracé qui part de $B$

::: methode
Une droite ne s'arrête jamais, une demi-droite d'un seul côté, un segment des deux côtés.
:::

::: etape
Le tracé commence en $B$, passe par $E$ et continue : son origine est $B$.
:::

[IMAGE:tr3440_q1_corrige]

::: resultat
C'est la demi-droite $[BE)$. On ne peut pas la noter $[EB)$ : celle-ci part de $E$, dans l'autre sens.
:::

::: attention Erreur fréquente
Mettre le crochet du côté opposé à l'origine.
:::

## Question 2 : Des points alignés

::: methode
Des points alignés sont sur une même droite.
:::

::: etape
$A$, $B$, $C$ sont sur $(d)$ ; $E$, $F$, $C$ sont sur $[EC]$.
:::

[IMAGE_2]

::: resultat
$A$, $B$, $C$ sont alignés ; $E$, $F$, $C$ sont alignés.
:::

::: attention Erreur fréquente
Choisir trois points proches qui ne sont pas sur un même tracé.
:::

## Question 3 : Les noms de la droite $(d)$

::: methode
Deux points de $(d)$ suffisent pour la nommer.
:::

::: etape
$A$, $B$ et $C$ sont sur $(d)$ : on en choisit deux.
:::

::: resultat
$(d) = (AB) = (AC) = (BC)$.
:::

::: attention Erreur fréquente
Nommer $(d)$ avec le point $E$, qui n'est pas sur $(d)$.
:::

## Question 4 : $\in$ ou $\notin$

::: methode
Regarder si le point est sur l'objet, en respectant ses limites.
:::

::: etape
$G$ est hors du segment ; $A$ est sur $(d)$ mais pas sur $[BE)$, qui part vers le haut.
:::

::: resultat
a) $A \in (d)$ ; b) $E \notin (d)$ ; c) $F \in [EC]$ ; d) $G \notin [EC]$ ; e) $B \in [BE)$ ; f) $A \notin [BE)$.
:::

::: attention Erreur fréquente
Oublier que l'origine $B$ appartient à la demi-droite $[BE)$.
:::

## Question 5 : Les phrases de Hugo

::: methode
$[EC]$ est un objet, $EC$ est un nombre ; une droite est illimitée.
:::

::: etape
On écrit $EC = 5{,}2$ cm. Le trait de $7$ cm n'est qu'un morceau de $(d)$.
:::

[IMAGE:tr3440_q5_corrige]

::: resultat
On écrit « $EC = 5{,}2$ cm » ; la droite $(d)$ n'a pas de longueur.
:::

::: attention Erreur fréquente
Mettre des crochets autour d'une longueur.
:::

::: retenir
$(AB)$ droite, $[AB]$ segment, $[AB)$ demi-droite d'origine $A$, $AB$ longueur.
:::
"""

ETAPES[3446] = r"""
## Question 1 : Deux droites parallèles

::: methode
Deux droites qui suivent deux lignes horizontales du quadrillage gardent le même écart.
:::

::: etape
$(d_1)$ et $(d_2)$ restent à $3$ carreaux d'écart partout.
:::

[IMAGE_2]

::: resultat
$(d_1) \mathbin{//} (d_2)$.
:::

::: attention Erreur fréquente
Écrire $(d_1) = (d_2)$ au lieu du symbole $\mathbin{//}$.
:::

## Question 2 : Des droites perpendiculaires

::: methode
Les lignes horizontales et verticales du quadrillage forment des angles droits.
:::

::: etape
$(d_3)$ est verticale ; $(d_1)$ et $(d_2)$ sont horizontales.
:::

::: resultat
$(d_3) \perp (d_1)$ et $(d_3) \perp (d_2)$.
:::

::: attention Erreur fréquente
Citer $(d_4)$, qui est en biais.
:::

## Question 3 : $(d_1)$ et $(d_4)$

::: methode
Sécantes : un point commun. Perpendiculaires : en plus, un angle droit.
:::

::: etape
$(d_4)$ coupe $(d_1)$ en un nœud, mais elle suit les diagonales : pas d'angle droit.
:::

[IMAGE:tr3446_q3_corrige]

::: resultat
$(d_1)$ et $(d_4)$ sont sécantes, mais pas perpendiculaires.
:::

::: attention Erreur fréquente
Croire que deux droites sécantes sont toujours perpendiculaires.
:::

## Question 4 : $(d_2)$ et $(d_5)$

::: methode
Deux parallèles gardent le même écart.
:::

::: etape
Écart : $2$, $3$, puis $4$ carreaux. Vers la gauche, il diminue jusqu'à $0$, $12$ carreaux après le bord.
:::

[IMAGE:tr3446_q4_corrige]

::: resultat
Non : $(d_2)$ et $(d_5)$ se coupent, en dehors du dessin.
:::

::: attention Erreur fréquente
Dire « parallèles » parce qu'elles ne se coupent pas sur la feuille.
:::

## Question 5 : Vrai ou faux

::: methode
Perpendiculaires veut dire sécantes **et** avec un angle droit.
:::

::: etape
a) Un angle droit suppose un point commun. b) $(d_1)$ et $(d_4)$ sont un contre-exemple.
:::

::: resultat
a) Vrai. b) Faux.
:::

::: attention Erreur fréquente
Répondre au b) sans chercher de contre-exemple.
:::

::: retenir
Parallèles : écart constant, aucun point commun. Perpendiculaires : un angle droit.
:::
"""

ETAPES[3455] = r"""
## Question 1 : Rayons, diamètre, corde

::: methode
Rayon : du centre au cercle. Corde : entre deux points du cercle. Diamètre : corde qui passe par le centre.
:::

::: etape
$[OE]$, $[OA]$, $[OB]$ partent de $O$ ; $[AB]$ passe par $O$ ; $[CD]$ non.
:::

[IMAGE_2]

::: resultat
Rayons : $[OE]$, $[OA]$, $[OB]$. Diamètre : $[AB]$. Corde : $[CD]$.
:::

::: attention Erreur fréquente
Appeler « diamètre » n'importe quelle corde.
:::

## Question 2 : Les longueurs

::: methode
Tout point du cercle est à $2{,}5$ cm de $O$ ; diamètre $= 2 \times$ rayon.
:::

::: etape
$AB = 2 \times 2{,}5 = 5$.
:::

::: resultat
$OE = 2{,}5$ cm, $OA = 2{,}5$ cm et $AB = 5$ cm.
:::

::: attention Erreur fréquente
Donner à $AB$ la longueur du rayon.
:::

## Question 3 : La corde $[CD]$

::: methode
Le diamètre est la plus longue corde.
:::

::: etape
$[CD]$ ne passe pas par $O$ : elle est plus courte que le diamètre de $5$ cm.
:::

::: resultat
$CD < 5$ cm.
:::

::: attention Erreur fréquente
Mesurer sur l'écran au lieu d'utiliser la propriété.
:::

## Question 4 : Cercle ou disque ?

::: methode
Comparer la distance à $O$ avec le rayon $2{,}5$ cm.
:::

::: etape
$1{,}8 < 2{,}5$ ; $3{,}1 > 2{,}5$ ; $OH = 2{,}5$ cm.
:::

[IMAGE:tr3455_q4_corrige]

::: resultat
$F$ : pas sur le cercle, dans le disque. $G$ : ni sur le cercle, ni dans le disque. $H$ : sur le cercle et dans le disque.
:::

::: attention Erreur fréquente
Oublier que le cercle fait partie du disque.
:::

## Question 5 : Les arcs d'extrémités $C$ et $D$

::: methode
Deux points d'un cercle le partagent en deux parties.
:::

::: etape
De $C$ à $D$, on tourne dans un sens ou dans l'autre.
:::

[IMAGE:tr3455_q5_corrige]

::: resultat
Deux arcs ont pour extrémités $C$ et $D$.
:::

::: attention Erreur fréquente
Ne voir que le petit arc.
:::

::: retenir
Cercle : $OM = r$ ; disque : $OM \leqslant r$ ; diamètre $= 2 \times r$.
:::
"""

ETAPES[3447] = r"""
## Question 1 : La perpendiculaire à $(d)$ passant par $A$

::: methode
Un côté de l'angle droit de l'équerre le long de $(d)$, l'angle droit en $A$.
:::

::: etape
$A$ est sur $(d)$ : on trace le long de l'autre côté de l'angle droit.
:::

::: resultat
$(d_1)$ passe par $A$ et $(d_1) \perp (d)$ ; l'angle droit est codé en $A$.
:::

::: attention Erreur fréquente
Oublier de coder l'angle droit.
:::

## Question 2 : La perpendiculaire à $(d)$ passant par $B$

::: methode
Faire glisser l'équerre le long de $(d)$ jusqu'au point $B$.
:::

::: etape
Un côté reste sur $(d)$, l'autre touche $B$ : on trace $(d_2)$, qui coupe $(d)$ en $H$.
:::

[IMAGE:tr3447_q2_corrige]

::: resultat
$(d_2)$ passe par $B$ et coupe $(d)$ en $H$, avec $(d_2) \perp (d)$.
:::

::: attention Erreur fréquente
Poser l'équerre sur le point au lieu de la poser sur la droite.
:::

## Question 3 : La perpendiculaire à $(d_2)$ passant par $B$

::: methode
C'est maintenant $(d_2)$ qui sert d'appui à l'équerre.
:::

::: etape
Un côté de l'angle droit sur $(d_2)$, l'angle droit en $B$.
:::

[IMAGE_2]

::: resultat
$(d_3)$ passe par $B$ et $(d_3) \perp (d_2)$.
:::

::: attention Erreur fréquente
Prendre encore $(d)$ comme appui.
:::

## Question 4 : $(d_1)$ et $(d_2)$

::: methode
Deux droites perpendiculaires à une même droite sont parallèles.
:::

::: etape
On sait que $(d_1) \perp (d)$ et $(d_2) \perp (d)$.
:::

::: resultat
Donc $(d_1) \mathbin{//} (d_2)$.
:::

::: attention Erreur fréquente
Justifier par « ça se voit ».
:::

## Question 5 : $(d_3)$ et $(d)$

::: methode
Même propriété, avec la droite $(d_2)$.
:::

::: etape
On sait que $(d_3) \perp (d_2)$ et $(d) \perp (d_2)$.
:::

[IMAGE:tr3447_q5_corrige]

::: resultat
Donc $(d_3) \mathbin{//} (d)$ : c'est la parallèle à $(d)$ passant par $B$.
:::

::: attention Erreur fréquente
Citer une propriété des parallèles alors qu'on a deux perpendiculaires.
:::

## Question 6 : $(d_3)$ et $(d_1)$

::: methode
Une perpendiculaire à l'une de deux parallèles est perpendiculaire à l'autre.
:::

::: etape
$(d_3) \mathbin{//} (d)$ (question 5) et $(d_1) \perp (d)$.
:::

::: resultat
Donc $(d_1) \perp (d_3)$.
:::

::: attention Erreur fréquente
Oublier d'utiliser le résultat de la question 5.
:::

::: retenir
Parallèle à $(d)$ par $B$ : deux perpendiculaires successives.
:::
"""

ETAPES[3448] = r"""
## Question 1 : Trois cas

::: methode
Reconnaître l'une des trois propriétés des droites.
:::

::: etape
a) Deux perpendiculaires à $(d_3)$. b) $(e_3)$ est perpendiculaire à l'une de deux parallèles. c) Deux parallèles à $(f_2)$.
:::

[IMAGE:tr3448_q1_corrige]

::: resultat
a) $(d_1) \mathbin{//} (d_2)$ ; b) $(e_3) \perp (e_2)$ ; c) $(f_1) \mathbin{//} (f_3)$.
:::

::: attention Erreur fréquente
Conclure sans citer la propriété utilisée.
:::

## Question 2 : Dans le quadrilatère $ABCD$

::: methode
Chaque angle droit codé donne deux droites perpendiculaires.
:::

::: etape
a) $(AD) \perp (AB)$ et $(BC) \perp (AB)$. b) $(AD) \mathbin{//} (BC)$ et $(DE) \perp (BC)$.
:::

[IMAGE_2]

::: resultat
a) $(AD) \mathbin{//} (BC)$. b) $(DE) \perp (AD)$.
:::

::: attention Erreur fréquente
Utiliser au b) un angle droit en $D$, qui n'est pas codé.
:::

## Question 3 : La justification de Léa

::: methode
Une figure à main levée ne prouve rien : on part des angles droits codés.
:::

::: etape
Angles droits en $B$ et en $E$ : $(AB) \perp (BC)$ et $(DE) \perp (BC)$.
:::

[IMAGE:tr3448_q3_corrige]

::: resultat
On sait que $(AB) \perp (BC)$ et $(DE) \perp (BC)$, donc $(AB) \mathbin{//} (DE)$.
:::

::: attention Erreur fréquente
Justifier par « ça se voit » ou « j'ai mesuré ».
:::

::: retenir
On sait que… (données) ; or… (propriété) ; donc… (conclusion).
:::
"""

ETAPES[3452] = r"""
## Question 1 : Le milieu $M$

::: methode
$M$ est sur le segment et $AM = AB \div 2$.
:::

::: etape
$7{,}4 \div 2 = 3{,}7$ ; contrôle : $3{,}7 + 3{,}7 = 7{,}4$.
:::

[IMAGE:tr3452_q1_corrige]

::: resultat
$M$ est sur $[AB]$ à $3{,}7$ cm de $A$ : $AM = MB = 3{,}7$ cm.
:::

::: attention Erreur fréquente
Calculer la moitié sans placer $M$ sur le segment.
:::

## Question 2 : Le point $C$

::: methode
$C$ est sur le segment : $AC + CB = AB$.
:::

::: etape
$7{,}4 - 2{,}5 = 4{,}9$ ; $3{,}7 - 2{,}5 = 1{,}2$.
:::

[IMAGE_1]

::: resultat
a) $CB = 4{,}9$ cm. b) Non, $C$ n'est pas le milieu ; $CM = 1{,}2$ cm.
:::

::: attention Erreur fréquente
Additionner $2{,}5$ et $3{,}7$ pour trouver $CM$.
:::

## Question 3 : Le point de Lucas

::: methode
Sur le segment, $PA + PB = AB$ ; sinon, la somme est plus grande.
:::

::: etape
$4 + 4 = 8$ et $8 > 7{,}4$.
:::

[IMAGE_2]

::: resultat
a) $PA + PB = 8$ cm, plus que $AB = 7{,}4$ cm. b) Lucas a tort : $P$ n'est pas sur $[AB]$.
:::

::: attention Erreur fréquente
Croire que $PA = PB$ suffit pour un milieu.
:::

## Question 4 : Les points $D$ et $E$

::: methode
Comparer la somme des distances aux extrémités avec $7{,}4$ cm.
:::

::: etape
$3 + 4{,}4 = 7{,}4$ ; $3 + 5 = 8$.
:::

[IMAGE:tr3452_q4_corrige]

::: resultat
C'est le point $D$ qui est sur le segment $[AB]$ ; $E$ n'y est pas.
:::

::: attention Erreur fréquente
Comparer seulement $DA$ et $EA$, qui sont égales.
:::

## Question 5 : Le segment $[RS]$

::: methode
Le milieu partage le segment en deux : $RS = 2 \times RI$.
:::

::: etape
$2 \times 2{,}8 = 5{,}6$.
:::

[IMAGE:tr3452_q5_corrige]

::: resultat
$RS = 5{,}6$ cm.
:::

::: attention Erreur fréquente
Diviser par $2$ au lieu de multiplier.
:::

::: retenir
Milieu : $M \in [AB]$ et $AM = MB$. Un point $C$ est sur $[AB]$ si $AC + CB = AB$.
:::
"""

ETAPES[3451] = r"""
## Question 1 : Ranger les longueurs

::: methode
Comparer les nombres $3$, $3{,}4$ et $5$.
:::

::: etape
$3 < 3{,}4 < 5$.
:::

[IMAGE:tr3451_q1_corrige]

::: resultat
$AH < AM < AN$.
:::

::: attention Erreur fréquente
Ranger dans l'ordre décroissant.
:::

## Question 2 : La distance de $A$ à $(d)$

::: methode
Elle se mesure sur la perpendiculaire à $(d)$ passant par $A$.
:::

::: etape
$(AH) \perp (d)$ et la coupe en $H$.
:::

[IMAGE_2]

::: resultat
La distance du point $A$ à la droite $(d)$ est $AH = 3$ cm.
:::

::: attention Erreur fréquente
Prendre $AM$, qui n'est pas perpendiculaire à $(d)$.
:::

## Question 3 : Un point $K$ tel que $AK = 2{,}8$ cm ?

::: methode
$AH$ est la plus courte distance de $A$ à un point de $(d)$.
:::

::: etape
Tout point de $(d)$ est à au moins $3$ cm de $A$, et $2{,}8 < 3$.
:::

[IMAGE:tr3451_q3_corrige]

::: resultat
Non : aucun point de $(d)$ n'est à $2{,}8$ cm de $A$.
:::

::: attention Erreur fréquente
Placer $K$ entre $H$ et $M$ sans vérifier.
:::

## Question 4 : Les points de $(d)$ à $5$ cm de $A$

::: methode
Ils sont sur le cercle de centre $A$ et de rayon $5$ cm.
:::

::: etape
$5 > 3$ : le compas coupe $(d)$ de chaque côté de $H$, en $N$ et $N'$.
:::

::: resultat
Il y a deux points de $(d)$ à $5$ cm de $A$ : $N$ et $N'$, construits au compas.
:::

::: attention Erreur fréquente
Oublier le point $N'$, de l'autre côté de $H$.
:::

## Question 5 : Le nageur

::: methode
Le plus court chemin de $A$ jusqu'à $(d)$ est le segment $[AH]$.
:::

::: etape
$3$ cm sur le plan : $3 \times 10 = 30$.
:::

::: resultat
Il doit nager vers le point $H$ ; il parcourt $30$ m.
:::

::: attention Erreur fréquente
Nager vers $M$ ou $N$, plus loin.
:::

::: retenir
La distance d'un point à une droite se mesure sur la perpendiculaire : c'est la plus courte.
:::
"""

ETAPES[3458] = r"""
## Question 1 : La carte

::: methode
Tracer $[PR]$, puis la perpendiculaire à $(PR)$ en $P$ à l'équerre.
:::

::: etape
$[PR]$ de $6$ cm ; perpendiculaire en $P$ ; $C$ à $3$ cm de $P$.
:::

::: resultat
La carte est construite : $PR = 6$ cm, $PC = 3$ cm, $(PC) \perp (PR)$.
:::

::: attention Erreur fréquente
Placer $C$ à $3$ cm de $R$.
:::

## Question 2 : Les distances sur la carte

::: methode
$1$ cm représente $50$ m : on divise par $50$.
:::

::: etape
$200 \div 50 = 4$ ; $250 \div 50 = 5$ ; $150 \div 50 = 3$.
:::

[IMAGE:tr3458_q2_corrige]

::: resultat
Sur la carte : $4$ cm du palmier, $5$ cm du rocher, moins de $3$ cm de la cabane.
:::

::: attention Erreur fréquente
Multiplier par $50$ au lieu de diviser.
:::

## Question 3 : Les deux positions possibles

::: methode
À $4$ cm de $P$ : cercle de centre $P$ ; à $5$ cm de $R$ : cercle de centre $R$.
:::

::: etape
On trace les arcs des deux côtés de $(PR)$ : ils se coupent en $T_1$ et $T_2$.
:::

[IMAGE_2]

::: resultat
Le trésor est en $T_1$ ou en $T_2$, les deux points communs aux deux cercles.
:::

::: attention Erreur fréquente
Ne construire qu'un seul des deux points.
:::

## Question 4 : Le dernier indice

::: methode
À moins de $3$ cm de $C$ : dans le disque de centre $C$ et de rayon $3$ cm.
:::

::: etape
On mesure $CT_1 \approx 2{,}3$ cm et $CT_2 \approx 6{,}7$ cm : $2{,}3 < 3$ et $6{,}7 > 3$.
:::

::: resultat
Le trésor est au point $T_1$, du même côté de $(PR)$ que la cabane.
:::

::: attention Erreur fréquente
Prendre le cercle au lieu du disque.
:::

## Question 5 : Les coffres de l'autre pirate

::: methode
Pour tout point $X$ : $PX + XR \geqslant PR$.
:::

::: etape
$4 + 1 = 5$ et $5 < 6$ : impossible. $4 + 2 = 6$ : un seul point, sur $[PR]$.
:::

[IMAGE_3]

::: resultat
Premier coffre : impossible. Second coffre : possible, en un seul point $K$ du segment $[PR]$, à $200$ m du palmier.
:::

::: attention Erreur fréquente
Croire que deux cercles se coupent toujours.
:::

::: retenir
Deux conditions de distance : deux cercles, et deux, un ou aucun point commun.
:::
"""

ETAPES[3456] = r"""
## Question 1 : Le plan

::: methode
$1$ cm pour $1$ m : $12$ m sont représentés par $12$ cm.
:::

::: etape
Rectangle de $12$ cm sur $8$ cm à l'équerre ; $P$ à $12 \div 2 = 6$ cm de $A$.
:::

::: resultat
Plan : rectangle de $12$ cm sur $8$ cm, $P$ au milieu de $[AB]$, à $6$ cm de $A$.
:::

::: attention Erreur fréquente
Tracer les angles du rectangle sans équerre.
:::

## Question 2 : Le coin $A$

::: methode
La chèvre atteint les points à $5$ m au plus de $P$.
:::

::: etape
$PA = 12 \div 2 = 6$ et $6 > 5$.
:::

[IMAGE:tr3456_q2_corrige]

::: resultat
$PA = 6$ m. La chèvre ne peut pas atteindre le coin $A$ (ni le coin $B$).
:::

::: attention Erreur fréquente
Comparer $12$ m à $5$ m au lieu de $PA$.
:::

## Question 3 : La zone où elle broute

::: methode
Points à $5$ m au plus de $P$ : un disque, coupé par le côté $[AB]$.
:::

::: etape
$PA = PB = 6$ m et $P$ est à $8$ m de $(CD)$ : le demi-disque reste dans l'enclos.
:::

[IMAGE_2]

::: resultat
La chèvre broute dans le demi-disque de centre $P$ et de rayon $5$ m, dans l'enclos.
:::

::: attention Erreur fréquente
Hachurer seulement le cercle, sans l'intérieur.
:::

## Question 4 : L'abreuvoir

::: methode
La distance d'un point à une droite se mesure sur la perpendiculaire : ici $PQ$.
:::

::: etape
$(PQ) \perp (CD)$ : la distance est $8$ m, et $8 > 5$.
:::

[IMAGE:tr3456_q4_corrige]

::: resultat
a) $8$ m. b) Non, elle ne peut pas boire ; il faudrait une corde d'au moins $8$ m.
:::

::: attention Erreur fréquente
Mesurer de $P$ jusqu'à $C$ ou $D$ au lieu de $Q$.
:::

## Question 5 : Une corde de $6$ m

::: methode
La chèvre atteint les points à $6$ m au plus de $P$.
:::

::: etape
$PA = PB = 6$ m : coins atteints tout juste. $6 < 8$ : pas l'abreuvoir.
:::

[IMAGE:tr3456_q5_corrige]

::: resultat
Avec $6$ m de corde, la chèvre atteint juste les coins $A$ et $B$, mais elle ne peut toujours pas boire.
:::

::: attention Erreur fréquente
Penser qu'un point à exactement $6$ m n'est pas atteint.
:::

::: retenir
« Au plus $r$ » : un disque. Distance à une droite : sur la perpendiculaire.
:::
"""

ETAPES[3457] = r"""
## Question 1 : La construction

::: methode
Suivre les instructions dans l'ordre, avec le bon instrument.
:::

::: etape
Règle : $[AB]$, puis $O$ à $3$ cm de $A$. Compas : pointe en $O$, jusqu'à $A$. Équerre : $(d)$, puis $(\Delta)$.
:::

[IMAGE_2]

::: resultat
La figure est construite (en vert sur la figure du corrigé).
:::

::: attention Erreur fréquente
Tracer $(\Delta)$ à l'œil au lieu de deux perpendiculaires.
:::

## Question 2 : Le rayon et le segment $[AB]$

::: methode
Le rayon est la distance du centre à un point du cercle.
:::

::: etape
$OA = 6 \div 2 = 3$ et $OB = 3$ cm aussi.
:::

::: resultat
Le rayon est $3$ cm ; $B \in \mathcal{C}$ ; $[AB]$ est un diamètre de $\mathcal{C}$.
:::

::: attention Erreur fréquente
Prendre $6$ cm pour le rayon.
:::

## Question 3 : La longueur $CD$

::: methode
$C$ et $D$ sont sur le cercle, de part et d'autre de $O$.
:::

::: etape
$OC = OD = 3$ cm : $3 + 3 = 6$.
:::

[IMAGE:tr3457_q3_corrige]

::: resultat
$CD = 6$ cm : $[CD]$ est aussi un diamètre.
:::

::: attention Erreur fréquente
Mesurer au lieu d'utiliser les rayons.
:::

## Question 4 : $(\Delta)$ et $(d)$

::: methode
Une perpendiculaire à l'une de deux parallèles est perpendiculaire à l'autre.
:::

::: etape
On sait que $(\Delta) \mathbin{//} (AB)$ et $(d) \perp (AB)$.
:::

::: resultat
Donc $(d) \perp (\Delta)$.
:::

::: attention Erreur fréquente
Prendre la conclusion pour une donnée.
:::

## Question 5 : La distance de $O$ à $(\Delta)$

::: methode
Elle se mesure sur la perpendiculaire à $(\Delta)$ passant par $O$.
:::

::: etape
$(d)$ passe par $O$ et coupe $(\Delta)$ en $C$, à angle droit.
:::

::: resultat
La distance du point $O$ à la droite $(\Delta)$ est $OC = 3$ cm.
:::

::: attention Erreur fréquente
Choisir un autre point de $(\Delta)$ que le pied $C$.
:::

## Question 6 : Les points communs à $(\Delta)$ et $\mathcal{C}$

::: methode
Un point $M$ est sur le cercle seulement si $OM = 3$ cm.
:::

::: etape
Pour $M$ sur $(\Delta)$, autre que $C$ : $OM > OC$, donc $OM > 3$ cm.
:::

[IMAGE:tr3457_q6_corrige]

::: resultat
Non : $C$ est le seul point commun à la droite $(\Delta)$ et au cercle $\mathcal{C}$.
:::

::: attention Erreur fréquente
Croire que la droite traverse le cercle.
:::

## Question 7 : Écrire le programme

::: methode
Quels objets, dans quel ordre, avec quelles longueurs.
:::

::: etape
$EF = 5$ cm, $I$ est le milieu : $IE = IF = 2{,}5$ cm, le rayon des trois cercles.
:::

[IMAGE_3]

::: resultat
Tracer un segment $[EF]$ de $5$ cm ; placer son milieu $I$ ; tracer le cercle de centre $I$ passant par $E$ ; tracer les cercles de centres $E$ et $F$ passant par $I$.
:::

::: attention Erreur fréquente
Écrire « un rond » ou oublier une longueur.
:::

::: retenir
Un programme : une instruction par ligne, un verbe, toutes les longueurs.
:::
"""

ALT = {
    "cours_milieu": "Segment [AB] de 6,8 cm et son milieu M en vert ; les deux moitiés de 3,4 cm sont codées par le même petit trait.",
    "tr3452_enonce": "Segment [AB] de 7,4 cm.",
    "tr3440_q1_corrige": "À gauche, la demi-droite [BE) qui part de B et passe par E ; à droite, la demi-droite [EB) qui part de E, dans l'autre sens.",
    "tr3440_q5_corrige": "Le segment [EC] mesure 5,2 cm ; la droite (d) se prolonge en pointillés des deux côtés : elle n'a pas de longueur.",
    "tr3446_q3_corrige": "Sur le quadrillage, (d4) coupe (d1) en un nœud ; la perpendiculaire à (d1) en ce point, en pointillés orange, n'est pas (d4).",
    "tr3446_q4_corrige": "(d2) et (d5) prolongées : l'écart passe de 4 à 3 puis 2 carreaux et devient nul hors du dessin, 12 carreaux à gauche.",
    "tr3455_q4_corrige": "Droite graduée des distances à O : F à 1,8 cm dans le disque, H à 2,5 cm sur le cercle, G à 3,1 cm dehors.",
    "tr3455_q5_corrige": "Le cercle partagé par C et D en deux arcs : le petit en orange, le grand en vert.",
    "tr3447_q2_corrige": "L'équerre glisse le long de (d) jusqu'à toucher B ; la perpendiculaire (d2) coupe (d) en H.",
    "tr3447_q5_corrige": "(d) et (d3), en vert, sont toutes deux perpendiculaires à (d2), en H et en B : elles sont parallèles.",
    "tr3448_q1_corrige": "Trois petites figures : a) deux perpendiculaires à (d3), parallèles ; b) (e3) perpendiculaire à (e1) et à (e2) ; c) (f1) et (f3) parallèles à (f2).",
    "tr3448_q3_corrige": "Figure à main levée : (AB) et (DE), en vert, sont perpendiculaires à (BC), angles droits codés en B et en E.",
    "tr3452_q1_corrige": "Segment [AB] de 7,4 cm et son milieu M : 3,7 cm de chaque côté.",
    "tr3452_q4_corrige": "En haut, D sur [AB] : 3 + 4,4 = 7,4 ; en bas, E hors du segment : 3 + 5 = 8, plus que 7,4.",
    "tr3452_q5_corrige": "Segment [RS] et son milieu I : 2,8 cm de chaque côté, RS = 5,6 cm.",
    "tr3451_q1_corrige": "Trois barres comparées : AH = 3 cm, AM = 3,4 cm, AN = 5 cm.",
    "tr3451_q3_corrige": "Cercle de centre A et de rayon 2,8 cm : il ne touche pas (d), qui est à 3 cm de A.",
    "tr3458_q2_corrige": "Conversions à l'échelle 1 cm pour 50 m : 200 m donnent 4 cm, 250 m donnent 5 cm, 150 m donnent 3 cm.",
    "tr3456_q2_corrige": "Demi-cercle de rayon 5 m autour du piquet P : le coin A, à 6 m, reste dehors.",
    "tr3456_q4_corrige": "Enclos vu de dessus : la zone broutée (rayon 5 m) n'atteint pas le côté [CD], à 8 m de P.",
    "tr3456_q5_corrige": "Avec une corde de 6 m, le demi-disque touche les coins A et B mais pas le côté [CD], à 8 m.",
    "tr3457_q3_corrige": "Cercle de centre O et de rayon 3 cm : les diamètres [AB] et [CD] mesurent 3 + 3 = 6 cm.",
    "tr3457_q6_corrige": "La droite (Δ) touche le cercle en C seulement : tout autre point M de (Δ) est plus loin de O que 3 cm.",
}
