# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 273 (01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES). verif_273_origine compare chaque « \widehat{XYZ} = … = N° » écrit à la mesure
# de la figure (au moins 25) et recalcule les égalités en degrés : les calculs sont écrits sous cette forme.
SAUVEGARDE = "avant_transition_20261130"

ETAPES = {}

ETAPES[2959] = r"""
## Question 1 : Reconnaître des angles adjacents

::: methode
Adjacents : même sommet, un côté commun, de part et d'autre de ce côté.
:::

::: etape
$\widehat{AOB}$ et $\widehat{BOC}$ : sommet $O$, côté commun $[OB)$, de part et d'autre. $\widehat{AOB}$ et $\widehat{AOC}$ sont du même côté de $[OA)$.
:::

[IMAGE_2]

::: resultat
$\widehat{AOB}$ et $\widehat{BOC}$ sont adjacents ; $\widehat{AOB}$ et $\widehat{AOC}$ ne le sont pas.
:::

::: attention Erreur fréquente
Oublier la condition « de part et d'autre du côté commun ».
:::

## Question 2 : Calculer $\widehat{BOC}$

::: methode
$\widehat{AOB}$ et $\widehat{BOC}$ forment l'angle droit $\widehat{AOC}$.
:::

::: etape
$\widehat{BOC} = 90^\circ - 34^\circ = 56^\circ$.
:::

[IMAGE:tr2959_q2]

::: resultat
$\widehat{BOC} = 56^\circ$ : $\widehat{AOB}$ et $\widehat{BOC}$ sont complémentaires.
:::

::: attention Erreur fréquente
Retirer $34^\circ$ à $180^\circ$ : l'angle $\widehat{AOC}$ est droit.
:::

## Question 3 : Calculer $\widehat{BOD}$

::: methode
$A$, $O$, $D$ alignés : $\widehat{AOB}$ et $\widehat{BOD}$ forment un angle plat.
:::

::: etape
$\widehat{BOD} = 180^\circ - 34^\circ = 146^\circ$.
:::

[IMAGE:tr2959_q3]

::: resultat
$\widehat{BOD} = 146^\circ$ : $\widehat{AOB}$ et $\widehat{BOD}$ sont supplémentaires.
:::

::: attention Erreur fréquente
Confondre complémentaires ($90^\circ$) et supplémentaires ($180^\circ$).
:::

## Question 4 : Complément et supplément de $72^\circ$

::: methode
Complément : $90^\circ$ moins l'angle ; supplément : $180^\circ$ moins l'angle.
:::

::: etape
$90^\circ - 72^\circ = 18^\circ$ ; $180^\circ - 72^\circ = 108^\circ$.
:::

[IMAGE:tr2959_q4]

::: resultat
Complément : $18^\circ$ ; supplément : $108^\circ$.
:::

::: attention Erreur fréquente
Inverser les deux mots.
:::

## Question 5 : Vrai ou faux

::: methode
On additionne les mesures ; « complémentaires » ne parle que des mesures.
:::

::: etape
a) $35^\circ + 55^\circ = 90^\circ$ ; b) $120^\circ + 70^\circ = 190^\circ$ ; c) deux angles peuvent être complémentaires sans se toucher.
:::

::: resultat
a) Vrai ; b) faux ($190^\circ$) ; c) faux.
:::

::: attention Erreur fréquente
Croire que des angles complémentaires sont forcément adjacents.
:::

::: retenir
Complémentaires : somme de $90^\circ$ ; supplémentaires : somme de $180^\circ$.
:::
"""

ETAPES[2957] = r"""
## Question 1 : L'angle opposé par le sommet à $\widehat{AOC}$

::: methode
Opposés par le sommet : côtés dans le prolongement l'un de l'autre ; ils ont la même mesure.
:::

::: etape
$[OB)$ prolonge $[OA)$ et $[OD)$ prolonge $[OC)$ : l'angle opposé est $\widehat{BOD}$.
:::

[IMAGE:tr2957_q1]

::: resultat
$\widehat{BOD}$ ; $\widehat{BOD} = 38^\circ$ (opposés par le sommet).
:::

::: attention Erreur fréquente
Choisir l'angle voisin $\widehat{AOD}$.
:::

## Question 2 : Calculer $\widehat{AOD}$

::: methode
On sait que… Or… Donc… : $C$, $O$, $D$ sont alignés.
:::

::: etape
On sait que $\widehat{AOC}$ et $\widehat{AOD}$ forment l'angle plat $\widehat{COD}$. Or un angle plat mesure $180^\circ$. Donc $\widehat{AOD} = 180^\circ - 38^\circ = 142^\circ$.
:::

[IMAGE:tr2957_q2]

::: resultat
$\widehat{AOD} = 142^\circ$.
:::

::: attention Erreur fréquente
Écrire $90^\circ - 38^\circ$ : l'angle formé est plat.
:::

## Question 3 : En déduire $\widehat{BOC}$

::: methode
$\widehat{BOC}$ est opposé par le sommet à $\widehat{AOD}$.
:::

::: etape
Même mesure que $\widehat{AOD}$.
:::

::: resultat
$\widehat{BOC} = 142^\circ$.
:::

::: attention Erreur fréquente
Refaire tout le calcul au lieu d'utiliser les angles opposés.
:::

## Question 4 : La somme des quatre angles

::: methode
On additionne les quatre mesures.
:::

::: etape
$38^\circ + 142^\circ + 38^\circ + 142^\circ = 360^\circ$.
:::

[IMAGE_2]

::: resultat
$38^\circ + 142^\circ + 38^\circ + 142^\circ = 360^\circ$.
:::

::: attention Erreur fréquente
N'additionner que deux angles : on obtient $180^\circ$.
:::

## Question 5 : Quatre angles égaux

::: methode
Quatre angles égaux qui font $360^\circ$ en tout.
:::

::: etape
$360^\circ \div 4 = 90^\circ$.
:::

[IMAGE:tr2957_q5]

::: resultat
Pour $\widehat{AOC} = 90^\circ$ : les droites sont perpendiculaires.
:::

::: attention Erreur fréquente
Répondre $45^\circ$ en divisant $180^\circ$ par $4$.
:::

::: retenir
Deux angles opposés par le sommet ont la même mesure.
:::
"""

ETAPES[2958] = r"""
## Question 1 : Les angles « internes »

::: methode
Internes : situés entre les deux droites $(d)$ et $(e)$.
:::

::: etape
En $A$, les angles sous $(d)$ ; en $B$, les angles au-dessus de $(e)$.
:::

[IMAGE:tr2958_q1]

::: resultat
Les angles $3$, $4$, $5$ et $6$.
:::

::: attention Erreur fréquente
Prendre les angles situés à l'extérieur de la bande.
:::

## Question 2 : Les angles alternes-internes

::: methode
Entre les droites, de part et d'autre de la sécante, sommets différents.
:::

::: etape
$3$ (à gauche de $(s)$) avec $5$ (à droite) ; $4$ avec $6$.
:::

[IMAGE_2]

::: resultat
$3$ et $5$ ; $4$ et $6$.
:::

::: attention Erreur fréquente
Associer deux angles du même côté de la sécante.
:::

## Question 3 : Les angles correspondants

::: methode
Même côté de la sécante, même position par rapport à leur droite.
:::

::: etape
Même place en $A$ et en $B$ : $1$ et $5$, puis $2$ et $6$…
:::

[IMAGE_3]

::: resultat
$1$ et $5$ ; $2$ et $6$ ; $3$ et $7$ ; $4$ et $8$.
:::

::: attention Erreur fréquente
Associer deux angles de même sommet.
:::

## Question 4 : Les angles opposés par le sommet

::: methode
Même sommet, côtés dans le prolongement l'un de l'autre.
:::

::: etape
En $A$ : $1$ et $3$, $2$ et $4$ ; en $B$ : $5$ et $7$, $6$ et $8$.
:::

[IMAGE:tr2958_q4]

::: resultat
$1$ et $3$ ; $2$ et $4$ ; $5$ et $7$ ; $6$ et $8$.
:::

::: attention Erreur fréquente
Prendre deux angles voisins : ils sont supplémentaires, pas opposés.
:::

## Question 5 : Des mesures

::: methode
Les droites ne sont pas parallèles : les angles correspondants peuvent différer.
:::

::: etape
Angle $3$ opposé à l'angle $1$ ; angle $6$ supplémentaire de l'angle $5$ : $180^\circ - 52^\circ = 128^\circ$.
:::

::: resultat
a) Oui, correspondants, mais $64^\circ \neq 52^\circ$ : les droites ne sont pas parallèles. b) Angle $3$ : $64^\circ$ ; angle $6$ : $128^\circ$.
:::

::: attention Erreur fréquente
Croire que des angles correspondants sont toujours égaux.
:::

::: retenir
« Alternes-internes » et « correspondants » décrivent seulement une position.
:::
"""

ETAPES[2962] = r"""
## Question 1 : Calculer $\widehat{NAS}$

::: methode
$M$, $A$, $N$ alignés : $\widehat{MAS}$ et $\widehat{NAS}$ sont supplémentaires.
:::

::: etape
$\widehat{NAS} = 180^\circ - 118^\circ = 62^\circ$.
:::

[IMAGE:tr2962_q1]

::: resultat
$\widehat{NAS} = 62^\circ$.
:::

::: attention Erreur fréquente
Recopier $118^\circ$ pour l'angle voisin.
:::

## Question 2 : Calculer $\widehat{MAB}$

::: methode
$\widehat{MAB}$ est opposé par le sommet à $\widehat{NAS}$.
:::

::: etape
Même mesure que $\widehat{NAS}$.
:::

::: resultat
$\widehat{MAB} = 62^\circ$.
:::

::: attention Erreur fréquente
Confondre opposés par le sommet et supplémentaires.
:::

## Question 3 : Démontrer que $\widehat{ABQ} = 62^\circ$

::: methode
On sait que… Or… Donc…, avec des angles alternes-internes.
:::

::: etape
On sait que $(d) \parallel (e)$ et que $\widehat{MAB}$ et $\widehat{ABQ}$ sont alternes-internes. Or deux droites parallèles coupées par une sécante forment des angles alternes-internes de même mesure. Donc $\widehat{ABQ} = \widehat{MAB} = 62^\circ$.
:::

[IMAGE:tr2962_q3]

::: resultat
Alternes-internes avec $(d) \parallel (e)$ : $\widehat{ABQ} = 62^\circ$.
:::

::: attention Erreur fréquente
Oublier de citer « $(d) \parallel (e)$ » : sans parallèles, pas d'égalité.
:::

## Question 4 : Calculer $\widehat{PBA}$

::: methode
$\widehat{PBA}$ et $\widehat{MAS}$ sont correspondants, avec $(d) \parallel (e)$.
:::

::: etape
$\widehat{PBA} = \widehat{MAS} = 118^\circ$.
:::

[IMAGE:tr2962_q4]

::: resultat
$\widehat{PBA} = 118^\circ$.
:::

::: attention Erreur fréquente
Prendre l'angle correspondant à $\widehat{NAS}$ : il est de l'autre côté de la sécante.
:::

## Question 5 : Les huit angles

::: methode
Avec deux parallèles, seulement deux mesures, qui sont supplémentaires.
:::

::: etape
$62^\circ + 118^\circ = 180^\circ$.
:::

[IMAGE_2]

::: resultat
Quatre angles de $62^\circ$ et quatre angles de $118^\circ$ : deux mesures.
:::

::: attention Erreur fréquente
Chercher huit mesures différentes.
:::

::: retenir
Droites parallèles : angles alternes-internes égaux et angles correspondants égaux.
:::
"""

ETAPES[2961] = r"""
## Question 1 : La figure 1

::: methode
Alternes-internes : sommets différents, entre les droites, de part et d'autre de la sécante.
:::

::: etape
On sait que les deux angles alternes-internes mesurent $58^\circ$. Or des alternes-internes de même mesure prouvent le parallélisme. Donc $(d) \parallel (e)$.
:::

::: resultat
a) Sommets différents, entre les droites, de part et d'autre de $(s)$. b) Alternes-internes de même mesure : $(d) \parallel (e)$.
:::

::: attention Erreur fréquente
Utiliser la propriété dans le mauvais sens.
:::

## Question 2 : La figure 2

::: methode
Si les droites étaient parallèles, les angles correspondants seraient égaux.
:::

::: etape
Correspondants de $73^\circ$ et $75^\circ$ : $73^\circ \neq 75^\circ$.
:::

[IMAGE_2]

::: resultat
a) Correspondants. b) $73^\circ \neq 75^\circ$ : $(d')$ et $(e')$ ne sont pas parallèles.
:::

::: attention Erreur fréquente
Arrondir et dire « presque égaux, donc parallèles ».
:::

## Question 3 : Répondre à Tom

::: methode
Un dessin ne prouve rien : seules les mesures comptent.
:::

::: etape
Les mesures sont différentes de $2^\circ$ : invisible à l'œil.
:::

::: resultat
Le dessin ne prouve rien : les mesures montrent que les droites ne sont pas parallèles.
:::

::: attention Erreur fréquente
Conclure « parce que ça se voit ».
:::

## Question 4 : La mesure qu'il aurait fallu

::: methode
Pour être parallèles, les correspondants doivent être égaux.
:::

::: etape
Même mesure que l'angle en $C$.
:::

::: resultat
$73^\circ$.
:::

::: attention Erreur fréquente
Répondre $180^\circ - 73^\circ = 107^\circ$.
:::

::: retenir
Pour démontrer un parallélisme, on part d'une égalité d'angles.
:::
"""

ETAPES[2960] = r"""
## Question 1 : Lire le rapporteur

::: methode
On lit la graduation qui part de $0$ sur le côté $[Ox)$.
:::

::: etape
$[Ox)$ passe par le $0$ intérieur : on lit $33$ sur cette graduation ; l'angle est aigu.
:::

[IMAGE_3]

::: resultat
$\widehat{xOy} = 33^\circ$ (graduation intérieure, qui part de $0$ sur $[Ox)$).
:::

::: attention Erreur fréquente
Lire $147$ sur l'autre graduation.
:::

## Question 2 : Construire la parallèle

::: methode
On reproduit en $B$ l'angle de $70^\circ$, en position correspondante.
:::

::: etape
Centre en $B$, zéro sur $(s)$, marquer $70$ du même côté qu'en $A$, puis tracer $(e)$.
:::

[IMAGE_4]

::: resultat
En $B$, reproduire l'angle de $70^\circ$ en position correspondante, puis tracer $(e)$.
:::

::: attention Erreur fréquente
Reporter l'angle de l'autre côté de la sécante.
:::

## Question 3 : Justifier le parallélisme

::: methode
Deux angles correspondants de même mesure prouvent le parallélisme.
:::

::: etape
Angles correspondants de $70^\circ$ en $A$ et en $B$.
:::

::: resultat
Angles correspondants égaux : $(e) \parallel (d)$.
:::

::: attention Erreur fréquente
Dire « ça se voit » au lieu de citer la propriété.
:::

## Question 4 : L'angle obtus en $B$

::: methode
Il est supplémentaire de l'angle de $70^\circ$ en $B$.
:::

::: etape
$180^\circ - 70^\circ = 110^\circ$.
:::

::: resultat
$110^\circ$.
:::

::: attention Erreur fréquente
Recopier $70^\circ$.
:::

::: retenir
Construire une parallèle : reproduire un angle en position correspondante.
:::
"""

ETAPES[2974] = r"""
## Question 1 : La position des angles marqués

::: methode
On vérifie les conditions : entre les droites ? de part et d'autre ? même position ?
:::

::: etape
Ils sont entre les droites, mais du même côté de $(s)$ : ni alternes-internes, ni correspondants.
:::

::: resultat
Ni alternes-internes, ni correspondants.
:::

::: attention Erreur fréquente
Appeler « alternes-internes » deux angles du même côté.
:::

## Question 2 : L'angle adjacent en $A$

::: methode
Les deux angles en $A$ forment un angle plat.
:::

::: etape
$180^\circ - 112^\circ = 68^\circ$.
:::

[IMAGE:tr2974_q2]

::: resultat
$68^\circ$.
:::

::: attention Erreur fréquente
Retirer $112^\circ$ à $90^\circ$.
:::

## Question 3 : Démontrer le parallélisme

::: methode
On sait que… Or… Donc…, avec des alternes-internes.
:::

::: etape
L'angle de $68^\circ$ en $A$ et l'angle de $68^\circ$ en $B$ sont alternes-internes et égaux.
:::

[IMAGE_2]

::: resultat
Angles alternes-internes de $68^\circ$ : $(d) \parallel (e)$.
:::

::: attention Erreur fréquente
Utiliser directement $112^\circ$ et $68^\circ$, qui ne sont pas alternes-internes.
:::

## Question 4 : Avec $70^\circ$ en $B$

::: methode
Les alternes-internes ne seraient plus égaux.
:::

::: etape
$68^\circ$ en $A$ et $70^\circ$ en $B$.
:::

::: resultat
Non : $68^\circ \neq 70^\circ$.
:::

::: attention Erreur fréquente
Négliger un écart de $2^\circ$.
:::

## Question 5 : La règle

::: methode
$112^\circ + 68^\circ$ : on retrouve le cas des parallèles.
:::

::: etape
$112^\circ + 68^\circ = 180^\circ$.
:::

::: resultat
$180^\circ$.
:::

::: attention Erreur fréquente
Répondre $90^\circ$.
:::

::: retenir
Un angle plat mesure $180^\circ$ : il permet de passer d'un angle à son voisin.
:::
"""

ETAPES[2965] = r"""
## Question 1 : Les poteaux sont parallèles

::: methode
Angles correspondants formés avec le sol : deux angles droits.
:::

::: etape
En $P$ et en $Q$, les poteaux font un angle droit avec le sol : correspondants égaux.
:::

::: resultat
Angles correspondants droits en $P$ et en $Q$ : $(d) \parallel (e)$.
:::

::: attention Erreur fréquente
Dire « ils sont verticaux » sans citer la propriété.
:::

## Question 2 : Calculer $\widehat{EBR}$

::: methode
$(d) \parallel (e)$ et la rampe est une sécante : angles correspondants.
:::

::: etape
$\widehat{EBR} = \widehat{DAB} = 56^\circ$.
:::

[IMAGE_2]

::: resultat
$\widehat{EBR} = 56^\circ$ (correspondants, droites parallèles).
:::

::: attention Erreur fréquente
Utiliser l'égalité sans avoir montré que les poteaux sont parallèles.
:::

## Question 3 : Calculer $\widehat{ABE}$

::: methode
$\widehat{ABE}$ et $\widehat{EBR}$ forment un angle plat.
:::

::: etape
$\widehat{ABE} = 180^\circ - 56^\circ = 124^\circ$.
:::

[IMAGE:tr2965_q3]

::: resultat
$\widehat{ABE} = 124^\circ$.
:::

::: attention Erreur fréquente
Répondre $56^\circ$ en confondant les deux angles en $B$.
:::

## Question 4 : L'angle avec l'horizontale

::: methode
$(h)$ est perpendiculaire au poteau : l'angle droit en $A$ se partage en deux.
:::

::: etape
$(h) \parallel (s)$ et $(d) \perp (s)$, donc $(h) \perp (d)$ ; $90^\circ - 56^\circ = 34^\circ$.
:::

[IMAGE:tr2965_q4]

::: resultat
a) Correspondant de l'angle droit en $P$ : $(h) \perp (d)$. b) $34^\circ$.
:::

::: attention Erreur fréquente
Retirer $56^\circ$ à $180^\circ$.
:::

::: retenir
Deux droites perpendiculaires à une même droite sont parallèles entre elles.
:::
"""

ETAPES[2971] = r"""
## Question 1 : L'angle $\widehat{DAB}$

::: methode
$(d) \parallel (BC)$, sécante $(AB)$ : angles alternes-internes.
:::

::: etape
$\widehat{DAB} = \widehat{ABC} = 48^\circ$.
:::

[IMAGE:tr2971_q1]

::: resultat
Alternes-internes ($(d) \parallel (BC)$, sécante $(AB)$) : $\widehat{DAB} = 48^\circ$.
:::

::: attention Erreur fréquente
Choisir la mauvaise sécante.
:::

## Question 2 : L'angle $\widehat{EAC}$

::: methode
$(d) \parallel (BC)$, sécante $(AC)$ : angles alternes-internes.
:::

::: etape
$\widehat{EAC} = \widehat{ACB} = 67^\circ$.
:::

[IMAGE:tr2971_q2]

::: resultat
Alternes-internes ($(d) \parallel (BC)$, sécante $(AC)$) : $\widehat{EAC} = 67^\circ$.
:::

::: attention Erreur fréquente
Associer $\widehat{EAC}$ à $\widehat{ABC}$.
:::

## Question 3 : L'angle $\widehat{BAC}$

::: methode
$D$, $A$, $E$ alignés : les trois angles en $A$ forment un angle plat.
:::

::: etape
$\widehat{BAC} = 180^\circ - 48^\circ - 67^\circ = 65^\circ$.
:::

[IMAGE_2]

::: resultat
$\widehat{BAC} = 65^\circ$.
:::

::: attention Erreur fréquente
Oublier l'un des deux angles à retirer.
:::

## Question 4 : La somme des angles du triangle

::: methode
On additionne les trois angles du triangle.
:::

::: etape
$48^\circ + 67^\circ + 65^\circ = 180^\circ$.
:::

::: resultat
$48^\circ + 67^\circ + 65^\circ = 180^\circ$ : les trois angles forment un angle plat.
:::

::: attention Erreur fréquente
Croire que ce résultat est propre à ce triangle : on le reverra pour tous.
:::

::: retenir
La parallèle à un côté recopie les angles du triangle en son sommet.
:::
"""

ETAPES[2972] = r"""
## Question 1 : La droite $(\Delta)$

::: methode
Deux droites parallèles à une même droite sont parallèles entre elles.
:::

::: etape
$(\Delta) \parallel (d)$ et $(d) \parallel (e)$.
:::

::: resultat
Deux droites parallèles à une même droite sont parallèles : $(\Delta) \parallel (e)$.
:::

::: attention Erreur fréquente
Dire « ça se voit ».
:::

## Question 2 : L'angle $\widehat{AMN}$

::: methode
$(d) \parallel (\Delta)$, sécante $(AM)$ : alternes-internes.
:::

::: etape
$\widehat{AMN} = \widehat{DAM} = 42^\circ$.
:::

[IMAGE_2]

::: resultat
Alternes-internes, $(d) \parallel (\Delta)$ : $\widehat{AMN} = 42^\circ$.
:::

::: attention Erreur fréquente
Oublier de citer la sécante utilisée.
:::

## Question 3 : L'angle $\widehat{NMB}$

::: methode
$(\Delta) \parallel (e)$, sécante $(BM)$ : alternes-internes.
:::

::: etape
$\widehat{NMB} = \widehat{EBM} = 31^\circ$.
:::

::: resultat
Alternes-internes, $(\Delta) \parallel (e)$ : $\widehat{NMB} = 31^\circ$.
:::

::: attention Erreur fréquente
Utiliser $(d)$ au lieu de $(\Delta)$.
:::

## Question 4 : L'angle $\widehat{AMB}$

::: methode
$\widehat{AMB}$ est fait de $\widehat{AMN}$ et $\widehat{NMB}$.
:::

::: etape
$\widehat{AMB} = 42^\circ + 31^\circ = 73^\circ$.
:::

[IMAGE:tr2972_q4]

::: resultat
$\widehat{AMB} = 73^\circ$.
:::

::: attention Erreur fréquente
Soustraire au lieu d'additionner.
:::

## Question 5 : L'angle $\widehat{BMK}$

::: methode
$A$, $M$, $K$ alignés : $\widehat{AMB}$ et $\widehat{BMK}$ sont supplémentaires.
:::

::: etape
$\widehat{BMK} = 180^\circ - 73^\circ = 107^\circ$.
:::

[IMAGE:tr2972_q5]

::: resultat
$\widehat{BMK} = 107^\circ$.
:::

::: attention Erreur fréquente
Recopier $73^\circ$.
:::

## Question 6 : Un angle droit en $M$

::: methode
$\widehat{AMB} = \widehat{DAM} + \widehat{EBM}$ : il faut $90^\circ$ en tout.
:::

::: etape
$\widehat{EBM} = 90^\circ - 42^\circ = 48^\circ$.
:::

::: resultat
$\widehat{EBM} = 48^\circ$.
:::

::: attention Erreur fréquente
Retirer $42^\circ$ à $180^\circ$.
:::

::: retenir
Entre deux parallèles, une parallèle auxiliaire découpe l'angle en deux angles connus.
:::
"""

ALT = {
    "tr2959_q2": "Angle droit AOC partagé : AOB = 34°, BOC = 56°, complémentaires.",
    "tr2959_q3": "Angle plat AOD partagé : AOB = 34°, BOD = 146°, supplémentaires.",
    "tr2959_q4": "Complément de 72° : 18° ; supplément de 72° : 108°.",
    "tr2957_q1": "Droites (AB) et (CD) : AOC = 38° et son opposé BOD = 38°.",
    "tr2957_q2": "AOC = 38° et AOD = 180° − 38° = 142°.",
    "tr2957_q5": "Deux droites perpendiculaires : quatre angles droits.",
    "tr2958_q1": "Bande entre (d) et (e) : les angles internes 3, 4, 5 et 6.",
    "tr2958_q4": "Angles opposés par le sommet : 1 et 3, 2 et 4, 5 et 7, 6 et 8.",
    "tr2962_q1": "En A : MAS = 118° et NAS = 62°, supplémentaires.",
    "tr2962_q3": "Alternes-internes MAB et ABQ : 62° chacun, (d) parallèle à (e).",
    "tr2962_q4": "Correspondants MAS et PBA : 118° chacun.",
    "tr2974_q2": "En A : 112° et l'angle adjacent 68°, qui forment un angle plat.",
    "tr2965_q3": "En B : EBR = 56° et ABE = 124°.",
    "tr2965_q4": "En A : DAB = 56° et l'angle avec l'horizontale (h) = 34°.",
    "tr2971_q1": "Triangle ABC et parallèle (d) : ABC = DAB = 48° (alternes-internes).",
    "tr2971_q2": "Triangle ABC et parallèle (d) : ACB = EAC = 67° (alternes-internes).",
    "tr2972_q4": "Angle AMB = 42° + 31° = 73°.",
    "tr2972_q5": "K sur [AM) : BMK = 180° − 73° = 107°.",
    "cours_types": "Quatre angles : aigu (moins de 90°), droit, obtus, plat (180°).",
    "cours_compl_suppl": "28° et 62° complémentaires ; 28° et 152° supplémentaires.",
    "cours_redaction": "Trois cases : On sait que (données), Or (propriété), Donc (conclusion).",
    "cours_pas_paralleles": "Deux droites et une sécante : correspondants 75° et 78°, droites non parallèles.",
}
