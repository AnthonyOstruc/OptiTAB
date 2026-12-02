# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 145 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_145_origine : figures (DONNEES) recalculées ; textes des exercices : 12 ; 6 ; 2,5 ; 160 ; 80 ; 45° ; « 5$ cm ».
SAUVEGARDE = "avant_transition_20261130"

ETAPES = {}

ETAPES[3524] = r"""
## Question 1 : Le point $A'$

::: methode
Compter les carreaux jusqu'à l'axe, horizontalement, puis autant de l'autre côté.
:::

::: etape
$A$ est à $2$ carreaux à gauche de $(d)$ : on avance de $2$ carreaux, puis encore de $2$.
:::

[IMAGE:tr3524_q1_corrige]

::: resultat
$A'$ : même ligne que $A$, $2$ carreaux à droite de $(d)$.
:::

::: attention Erreur fréquente
Compter depuis le bord du quadrillage au lieu de l'axe.
:::

## Question 2 : Le point $B'$

::: methode
Même méthode, sur la ligne de $B$.
:::

::: etape
$B$ est à $4$ carreaux à gauche de $(d)$.
:::

::: resultat
$B'$ : même ligne que $B$, $4$ carreaux à droite de $(d)$.
:::

::: attention Erreur fréquente
Changer de ligne en traversant l'axe.
:::

## Question 3 : Le point $C'$

::: methode
Un point de l'axe est son propre symétrique.
:::

::: etape
$C$ est à $0$ carreau de $(d)$.
:::

::: resultat
$C' = C$, car $C$ est sur l'axe.
:::

::: attention Erreur fréquente
Déplacer $C$ d'un côté ou de l'autre.
:::

## Question 4 : Le point $D'$

::: methode
$D$ est à droite : son symétrique est à gauche.
:::

::: etape
$D$ est à $2$ carreaux à droite de $(d)$.
:::

[IMAGE_2]

::: resultat
$D'$ : même ligne que $D$, $2$ carreaux à gauche de $(d)$.
:::

::: attention Erreur fréquente
Le placer encore à droite.
:::

## Question 5 : $(d)$ est la médiatrice de $[AA']$

::: methode
Vérifier l'angle droit et le milieu.
:::

::: etape
$[AA']$ est horizontal, $(d)$ vertical ; $2 + 2 = 4$ et le milieu est sur $(d)$.
:::

[IMAGE:tr3524_q5_corrige]

::: resultat
$[AA']$ est perpendiculaire à $(d)$ et son milieu est sur $(d)$ ; $AA' = 4$ carreaux.
:::

::: attention Erreur fréquente
Répondre $2$ carreaux, la distance à l'axe.
:::

::: retenir
Sur quadrillage : même nombre de carreaux de part et d'autre de l'axe, sur la même ligne.
:::
"""

ETAPES[3530] = r"""
## Question 1 : Les points $A$ et $A'$

::: methode
Les deux conditions : perpendiculaire et milieu sur l'axe.
:::

::: etape
L'angle droit et le milieu sont codés.
:::

[IMAGE:tr3530_q1_corrige]

::: resultat
Oui : angle droit et milieu codés, $(d)$ est la médiatrice de $[AA']$.
:::

::: attention Erreur fréquente
Ne vérifier qu'une condition.
:::

## Question 2 : Les points $B$ et $B'$

::: methode
Comparer les distances à l'axe.
:::

::: etape
$1{,}5$ cm d'un côté, $2{,}5$ cm de l'autre : $1{,}5 \neq 2{,}5$.
:::

[IMAGE:tr3530_q2_corrige]

::: resultat
Non : distances différentes ($1{,}5$ cm et $2{,}5$ cm).
:::

::: attention Erreur fréquente
Se contenter de la perpendicularité.
:::

## Question 3 : Les points $C$ et $C'$

::: methode
$[CC']$ doit être perpendiculaire à l'axe.
:::

::: etape
$C'$ est plus haut que $C$ : $[CC']$ est penché.
:::

[IMAGE:tr3530_q3_corrige]

::: resultat
Non : $[CC']$ n'est pas perpendiculaire à $(d)$.
:::

::: attention Erreur fréquente
Conclure « oui » parce que les distances à l'axe sont égales.
:::

## Question 4 : Le point $E$

::: methode
Un point de l'axe ne bouge pas.
:::

::: etape
$E$ est sur $(d)$.
:::

::: resultat
$E' = E$.
:::

::: attention Erreur fréquente
Chercher un autre point.
:::

## Question 5 : Le vrai symétrique de $B$

::: methode
Même perpendiculaire, même distance de l'autre côté.
:::

::: etape
$B$ est à $1{,}5$ cm à gauche : on reporte $1{,}5$ cm à droite.
:::

[IMAGE_2]

::: resultat
Sur $[BB']$, à $1{,}5$ cm à droite de $(d)$.
:::

::: attention Erreur fréquente
Garder $2{,}5$ cm.
:::

::: retenir
Symétriques : perpendiculaire à l'axe **et** même distance de part et d'autre.
:::
"""

ETAPES[3543] = r"""
## Question 1 : Les figures 1 et 3

::: methode
Imaginer un pliage qui superpose les deux moitiés.
:::

::: etape
Chaque figure a deux moitiés identiques de part et d'autre d'une verticale.
:::

[IMAGE_2]

::: resultat
Oui : un axe vertical chacune, au milieu de la figure.
:::

::: attention Erreur fréquente
Chercher seulement des axes horizontaux.
:::

## Question 2 : La figure 2

::: methode
Tester les pliages verticaux, horizontaux et en diagonale.
:::

::: etape
Aucun pliage ne superpose les deux moitiés : la figure est penchée.
:::

::: resultat
Aucun axe.
:::

::: attention Erreur fréquente
Croire qu'une figure régulière a toujours un axe.
:::

## Question 3 : La figure 4

::: methode
Penser aussi aux diagonales.
:::

::: etape
La croix se superpose par la verticale, l'horizontale et les deux diagonales du milieu.
:::

[IMAGE:tr3543_q3_corrige]

::: resultat
$4$ axes : la verticale, l'horizontale et les deux diagonales du milieu.
:::

::: attention Erreur fréquente
Oublier les diagonales.
:::

## Question 4 : La figure 5

::: methode
Chercher la droite qui échange les deux branches.
:::

::: etape
Les deux branches de l'angle ont la même longueur : la diagonale qui part de l'angle les échange.
:::

::: resultat
Un axe : la diagonale qui part de l'angle.
:::

::: attention Erreur fréquente
Tester seulement verticale et horizontale.
:::

## Question 5 : La figure 6

::: methode
Tester verticale, horizontale, diagonales.
:::

::: etape
La verticale et l'horizontale du milieu conviennent ; les diagonales non.
:::

[IMAGE:tr3543_q5_corrige]

::: resultat
$2$ axes : la verticale et l'horizontale du milieu.
:::

::: attention Erreur fréquente
Compter les diagonales comme pour la croix.
:::

::: retenir
Un axe n'est pas toujours vertical : on teste aussi les diagonales.
:::
"""

ETAPES[3527] = r"""
## Question 1 : Les points qui ne bougent pas

::: methode
Un point de l'axe est son propre symétrique.
:::

::: etape
$S$ et $F$ sont sur $(d)$.
:::

[IMAGE:tr3527_q1_corrige]

::: resultat
$S$ et $F$, qui sont sur l'axe.
:::

::: attention Erreur fréquente
Placer un $S'$ à côté de $S$.
:::

## Question 2 : Les points $A'$ et $B'$

::: methode
Même ligne, même nombre de carreaux de l'autre côté.
:::

::: etape
$A$ est à $3$ carreaux de l'axe, $B$ à $1$ carreau.
:::

::: resultat
$A'$ à $3$ carreaux à droite de $(d)$, $B'$ à $1$ carreau à droite, sur les mêmes lignes.
:::

::: attention Erreur fréquente
Compter depuis $A$ jusqu'au bord.
:::

## Question 3 : Les points $C'$, $D'$ et $E'$

::: methode
Même méthode pour chaque point.
:::

::: etape
$C$, $D$, $E$ sont à $4$, $1$ et $1$ carreau(x) de l'axe.
:::

::: resultat
$C'$, $D'$, $E'$ à $4$, $1$ et $1$ carreau(x) à droite de $(d)$.
:::

::: attention Erreur fréquente
Monter ou descendre d'une ligne.
:::

## Question 4 : Tracer la moitié droite

::: methode
Relier les symétriques dans le même ordre.
:::

::: etape
On suit l'ordre de la moitié gauche : $S$, $A$, $B$, $C$, $D$, $E$, $F$.
:::

[IMAGE_2]

::: resultat
Chemin $S$, $A'$, $B'$, $C'$, $D'$, $E'$, $F$.
:::

::: attention Erreur fréquente
Relier les points dans un autre ordre.
:::

## Question 5 : La largeur de la branche du bas

::: methode
Distance de $C$ à l'axe, puis de l'axe à $C'$.
:::

::: etape
$4 + 4 = 8$.
:::

[IMAGE:tr3527_q5_corrige]

::: resultat
$CC' = 8$ carreaux.
:::

::: attention Erreur fréquente
Répondre $4$ carreaux.
:::

::: retenir
Compléter par symétrie : les symétriques des sommets, reliés dans le même ordre.
:::
"""

ETAPES[3533] = r"""
## Question 1 : La direction perpendiculaire à l'axe

::: methode
L'axe suit une diagonale : la perpendiculaire suit l'autre diagonale.
:::

::: etape
Vers l'axe, chaque pas fait $1$ carreau à droite et $1$ vers le bas.
:::

[IMAGE:tr3533_q1_corrige]

::: resultat
Le long des diagonales de carreaux perpendiculaires à $(d)$ : $1$ carreau à droite et $1$ vers le bas à chaque pas.
:::

::: attention Erreur fréquente
Se déplacer horizontalement.
:::

## Question 2 : Le point $B'$

::: methode
Compter les pas jusqu'à l'axe, puis autant après.
:::

::: etape
$1$ pas jusqu'à l'axe, $1$ pas après : en tout $2$ à droite et $2$ vers le bas.
:::

[IMAGE:tr3533_q2_corrige]

::: resultat
$B'$ : $2$ carreaux à droite et $2$ plus bas que $B$.
:::

::: attention Erreur fréquente
Compter $2$ pas avant l'axe.
:::

## Question 3 : Les points $A'$ et $C'$

::: methode
Même méthode, avec les diagonales.
:::

::: etape
$A$ : $5$ pas en tout ; $C$ : $3$ pas en tout.
:::

::: resultat
$A'$ : $5$ à droite et $5$ plus bas que $A$ ; $C'$ : $3$ à droite et $3$ plus bas que $C$.
:::

::: attention Erreur fréquente
Arrêter au milieu, sur l'axe.
:::

## Question 4 : Le triangle $A'B'C'$

::: methode
La symétrie conserve les longueurs.
:::

::: etape
$AB$ et $A'B'$ mesurent $3$ carreaux.
:::

[IMAGE_2]

::: resultat
$AB = A'B' = 3$ carreaux.
:::

::: attention Erreur fréquente
Trouver une longueur différente à cause d'un point mal placé.
:::

## Question 5 : Le point $D$

::: methode
Un point de l'axe ne bouge pas.
:::

::: etape
$D$ est sur $(d)$.
:::

::: resultat
$D' = D$.
:::

::: attention Erreur fréquente
Déplacer $D$ en diagonale.
:::

::: retenir
Axe en diagonale : on se déplace en diagonale, perpendiculairement à l'axe.
:::
"""

ETAPES[3525] = r"""
## Question 1 : La perpendiculaire

::: methode
Équerre posée le long de $(d)$, glissée jusqu'à $M$.
:::

::: etape
On trace la perpendiculaire à $(d)$ par $M$ ; elle coupe $(d)$ en $H$.
:::

::: resultat
Perpendiculaire à $(d)$ passant par $M$ ; elle coupe $(d)$ en $H$.
:::

::: attention Erreur fréquente
Poser l'équerre sur le point au lieu de la droite.
:::

## Question 2 : Construire $M'$

::: methode
Reporter $HM$ au compas de l'autre côté.
:::

::: etape
$HM = 2{,}5$ ; $2{,}5 + 2{,}5 = 5$.
:::

[IMAGE_1]

::: resultat
Report de $HM$ au compas à partir de $H$ ; $MM' = 5$ cm.
:::

::: attention Erreur fréquente
Reporter $2{,}5$ cm à partir de $M$.
:::

## Question 3 : Justifier la construction

::: methode
Vérifier les deux conditions de la médiatrice.
:::

::: etape
$[MM'] \perp (d)$ et $HM = HM' = 2{,}5$ cm.
:::

[IMAGE:tr3525_q3_corrige]

::: resultat
$[MM'] \perp (d)$ et $H$, sur $(d)$, est le milieu de $[MM']$ : $(d)$ est la médiatrice.
:::

::: attention Erreur fréquente
Oublier de citer le milieu.
:::

## Question 4 : La méthode au compas seul

::: methode
Deux arcs centrés sur l'axe.
:::

::: etape
Arc de centre $E$ de rayon $EM$, arc de centre $F$ de rayon $FM$.
:::

[IMAGE_2]

::: resultat
Arcs de centre $E$ (rayon $EM$) et de centre $F$ (rayon $FM$) : ils se coupent en $M'$.
:::

::: attention Erreur fréquente
Prendre le même rayon pour les deux arcs.
:::

## Question 5 : Pourquoi le compas seul fonctionne

::: methode
Deux points équidistants de $M$ et $M'$ déterminent la médiatrice.
:::

::: etape
$EM = EM'$ et $FM = FM'$.
:::

::: resultat
$EM = EM'$ et $FM = FM'$ : $E$ et $F$ sont sur la médiatrice de $[MM']$, qui est donc $(d)$.
:::

::: attention Erreur fréquente
Ne citer qu'un des deux points.
:::

::: retenir
Sur papier uni : $(d)$ doit être la médiatrice de $[MM']$.
:::
"""

ETAPES[3536] = r"""
## Question 1 : Les longueurs

::: methode
La symétrie conserve les longueurs.
:::

::: etape
Chaque côté a pour symétrique un côté de même longueur.
:::

[IMAGE_2]

::: resultat
$A'B' = 3$ cm, $A'C' = 4$ cm, $B'C' = 5$ cm (conservation des longueurs).
:::

::: attention Erreur fréquente
Construire et mesurer au lieu de raisonner.
:::

## Question 2 : L'angle $\widehat{B'A'C'}$

::: methode
La symétrie conserve les angles.
:::

::: etape
$\widehat{BAC} = 90^\circ$, donc son symétrique aussi.
:::

::: resultat
$\widehat{B'A'C'} = 90^\circ$ : $A'B'C'$ est rectangle en $A'$.
:::

::: attention Erreur fréquente
Croire que l'angle change car la figure est retournée.
:::

## Question 3 : Le périmètre

::: methode
Additionner les trois côtés.
:::

::: etape
$3 + 4 + 5 = 12$.
:::

::: resultat
$3 + 4 + 5 = 12$ cm.
:::

::: attention Erreur fréquente
Oublier l'hypoténuse de $5$ cm.
:::

## Question 4 : L'aire

::: methode
Un triangle rectangle est la moitié d'un rectangle.
:::

::: etape
$3 \times 4 = 12$ et $12 \div 2 = 6$.
:::

[IMAGE:tr3536_q4_corrige]

::: resultat
$3 \times 4 \div 2 = 6$ cm².
:::

::: attention Erreur fréquente
Oublier de diviser par $2$.
:::

## Question 5 : Le milieu $M'$

::: methode
La symétrie conserve alignement et longueurs.
:::

::: etape
$BM = MC = 5 \div 2 = 2{,}5$ cm, donc $B'M' = M'C' = 2{,}5$ cm.
:::

[IMAGE:tr3536_q5_corrige]

::: resultat
Oui : alignement et longueurs conservés, $B'M' = M'C' = 2{,}5$ cm.
:::

::: attention Erreur fréquente
Ne parler que des longueurs, sans l'alignement.
:::

::: retenir
Le symétrique d'une figure a les mêmes longueurs, les mêmes angles, la même aire.
:::
"""

ETAPES[3539] = r"""
## Question 1 : Le symétrique du cercle

::: methode
Symétrique du centre, même rayon.
:::

::: etape
On construit $O'$, symétrique de $O$, puis le cercle de rayon $1{,}5$ cm.
:::

[IMAGE:tr3539_q1_corrige]

::: resultat
Le cercle de centre $O'$ (symétrique de $O$) et de rayon $1{,}5$ cm.
:::

::: attention Erreur fréquente
Changer le rayon.
:::

## Question 2 : La distance $OO'$ et les points communs

::: methode
$O$ et $O'$ sont à $2{,}5$ cm de l'axe, de part et d'autre.
:::

::: etape
$2{,}5 + 2{,}5 = 5$ ; $1{,}5 + 1{,}5 = 3$ et $3 < 5$.
:::

[IMAGE:tr3539_q2_corrige]

::: resultat
$OO' = 5$ cm ; aucun point commun.
:::

::: attention Erreur fréquente
Prendre $OO' = 2{,}5$ cm.
:::

## Question 3 : Le symétrique de $[AB]$

::: methode
Symétriques des extrémités, puis le segment.
:::

::: etape
On construit $A'$ et $B'$, puis $[A'B']$.
:::

[IMAGE_2]

::: resultat
$[A'B']$, avec $A'B' = AB$.
:::

::: attention Erreur fréquente
Oublier que la longueur est conservée.
:::

## Question 4 : Le point $I$

::: methode
Point de l'axe et conservation de l'alignement.
:::

::: etape
$I$ est sur $(d)$ : $I' = I$ ; $I$ est sur $[AB]$, donc $I'$ est sur $[A'B']$.
:::

::: resultat
$I$ est son propre symétrique et l'alignement est conservé : $[A'B']$ passe par $I$.
:::

::: attention Erreur fréquente
Le vérifier seulement sur le dessin.
:::

## Question 5 : Un cercle centré sur l'axe

::: methode
Le centre ne bouge pas, le rayon non plus.
:::

::: etape
Le centre est sur $(d)$ : il ne bouge pas, et le rayon reste le même.
:::

::: resultat
Le cercle lui-même.
:::

::: attention Erreur fréquente
Dessiner un second cercle à côté.
:::

::: retenir
Symétrique d'un cercle : symétrique du centre, même rayon.
:::
"""

ETAPES[3540] = r"""
## Question 1 : Pourquoi la médiatrice de $[AA']$

::: methode
Définition du symétrique d'un point.
:::

::: etape
$A'$ est le symétrique de $A$ : l'axe est la médiatrice de $[AA']$.
:::

::: resultat
Par définition, $(d)$ est la médiatrice de $[AA']$.
:::

::: attention Erreur fréquente
Chercher l'axe « à l'œil ».
:::

## Question 2 : Construire $(d)$

::: methode
Médiatrice au compas.
:::

::: etape
Même écartement depuis $A$ et $A'$, arcs de part et d'autre, puis la droite.
:::

[IMAGE_2]

::: resultat
Médiatrice de $[AA']$ au compas.
:::

::: attention Erreur fréquente
Changer d'écartement entre $A$ et $A'$.
:::

## Question 3 : Vérifier avec $C$ et $C'$

::: methode
L'axe doit aussi être la médiatrice de $[CC']$.
:::

::: etape
$[CC']$ est perpendiculaire à $(d)$ et son milieu est sur $(d)$.
:::

[IMAGE:tr3540_q3_corrige]

::: resultat
$(d)$ est perpendiculaire à $[CC']$ et passe par son milieu.
:::

::: attention Erreur fréquente
Ne pas faire de contrôle.
:::

## Question 4 : La proposition de Lucas

::: methode
$A$ et $B'$ ne sont pas symétriques.
:::

::: etape
Le symétrique de $A$ est $A'$, pas $B'$.
:::

[IMAGE:tr3540_q4_corrige]

::: resultat
Non : $A$ et $B'$ ne sont pas symétriques.
:::

::: attention Erreur fréquente
Associer deux points au hasard.
:::

## Question 5 : Les distances depuis $K$

::: methode
Un point de la médiatrice est à égale distance des extrémités.
:::

::: etape
$K$ est sur la médiatrice de $[AA']$ et sur celle de $[CC']$.
:::

::: resultat
$KA = KA'$ et $KC = KC'$.
:::

::: attention Erreur fréquente
Comparer $KA$ et $KC$.
:::

::: retenir
Pour retrouver un axe : médiatrice du segment qui joint deux points symétriques.
:::
"""

ETAPES[3538] = r"""
## Question 1 : Les dimensions de la table

::: methode
$1$ carreau représente $10$ cm.
:::

::: etape
$16 \times 10 = 160$ et $8 \times 10 = 80$.
:::

::: resultat
$160$ cm sur $80$ cm.
:::

::: attention Erreur fréquente
Donner la réponse en carreaux.
:::

## Question 2 : Le point $T'$

::: methode
La bande est l'axe : même colonne, même distance de l'autre côté.
:::

::: etape
$T$ est à $4$ carreaux sous la bande : $T'$ à $4$ au-dessus.
:::

::: resultat
$T'$ : même colonne que $T$, $4$ carreaux au-dessus de la bande.
:::

::: attention Erreur fréquente
Placer $T'$ sur la bande.
:::

## Question 3 : Le point de rebond $R$

::: methode
Intersection de $[BT']$ et de la bande.
:::

::: etape
$[BT']$ suit les diagonales des carreaux et coupe la bande $6$ carreaux à droite de $B$.
:::

[IMAGE_2]

::: resultat
$R$ : sur la bande, $6$ carreaux à droite de la colonne de $B$.
:::

::: attention Erreur fréquente
Viser directement $T$ sans rebond.
:::

## Question 4 : $RT = RT'$ et la longueur du trajet

::: methode
$R$ est sur l'axe ; les longueurs sont conservées.
:::

::: etape
$RT = RT'$, donc $BR + RT = BR + RT' = BT'$.
:::

[IMAGE:tr3538_q4_corrige]

::: resultat
$R$ est sur l'axe et les longueurs sont conservées : $RT = RT'$, donc $BR + RT = BT'$.
:::

::: attention Erreur fréquente
Additionner $BT$ et $TT'$.
:::

## Question 5 : Les diagonales et les angles

::: methode
Compter les diagonales, puis comparer les angles.
:::

::: etape
$6 + 4 = 10$ ; chaque diagonale fait $45^\circ$ avec la bande.
:::

[IMAGE:tr3538_q5_corrige]

::: resultat
$6 + 4 = 10$ diagonales ; deux angles de $45^\circ$ avec la bande.
:::

::: attention Erreur fréquente
Penser que les deux angles sont différents.
:::

::: retenir
Une bande de billard agit comme un axe de symétrie : on vise le symétrique de la cible.
:::
"""

ALT = {
    "cours_equerre_compas": "P à 3 cm de (d) ; la perpendiculaire coupe (d) en H ; P' à 3 cm de l'autre côté : PP' = 6 cm.",
    "cours_diagonale": "Axe en diagonale partant de O : le point (2 ; 5) a pour symétrique le point (5 ; 2).",
    "cours_triangle_conserve": "Triangle RST de côtés 4, 6, 5 et son symétrique R'S'T' : mêmes longueurs, périmètre 15.",
    "cours_coeur": "Moitié gauche d'un cœur P, Q, R, S, U complétée par symétrie : Q', R', S' de l'autre côté de l'axe.",
    "tr3524_q1_corrige": "A est à 2 carreaux de l'axe : on avance de 2 carreaux jusqu'à l'axe, puis de 2 encore pour A'.",
    "tr3524_q5_corrige": "[AA'] perpendiculaire à (d), milieu sur (d) : AA' = 4 carreaux.",
    "tr3530_q1_corrige": "A et A' : angle droit et milieu codés sur (d), ils sont symétriques.",
    "tr3530_q2_corrige": "B à 1,5 cm de l'axe, B' à 2,5 cm : pas symétriques.",
    "tr3530_q3_corrige": "[CC'] est penché par rapport à l'horizontale : il n'est pas perpendiculaire à (d).",
    "tr3543_q3_corrige": "La croix (figure 4) et ses 4 axes : verticale, horizontale et deux diagonales.",
    "tr3543_q5_corrige": "La figure en H (figure 6) et ses 2 axes : verticale et horizontale du milieu.",
    "tr3527_q1_corrige": "Moitié de sapin : S et F, sur l'axe, sont leurs propres symétriques.",
    "tr3527_q5_corrige": "C est à 4 carreaux de l'axe, C' aussi de l'autre côté : CC' = 8 carreaux.",
    "tr3533_q1_corrige": "Axe en diagonale : vers l'axe, chaque pas fait 1 carreau à droite et 1 vers le bas.",
    "tr3533_q2_corrige": "B : 1 pas jusqu'à l'axe, 1 pas après ; B' est 2 carreaux à droite et 2 plus bas.",
    "tr3525_q3_corrige": "[MM'] perpendiculaire à (d) en H, avec HM = HM' = 2,5 cm.",
    "tr3536_q4_corrige": "Le triangle A'B'C' rectangle est la moitié d'un rectangle de 3 cm sur 4 cm : aire 6 cm².",
    "tr3536_q5_corrige": "M milieu de [BC] et son symétrique M' milieu de [B'C'].",
    "tr3539_q1_corrige": "Le cercle de centre O et son symétrique de centre O', même rayon 1,5 cm.",
    "tr3539_q2_corrige": "OO' = 5 cm, plus que 1,5 + 1,5 = 3 cm : les deux cercles n'ont aucun point commun.",
    "tr3540_q3_corrige": "L'axe (d) retrouvé est perpendiculaire à [CC'] en son milieu.",
    "tr3540_q4_corrige": "La médiatrice de [AB'], en rouge, n'est pas l'axe (d) des deux triangles.",
    "tr3538_q4_corrige": "Billard : T' symétrique de T par rapport à la bande ; B, R, T' alignés et RT = RT'.",
    "tr3538_q5_corrige": "Trajet de 6 puis 4 diagonales de carreaux ; deux angles de 45° avec la bande en R.",
}
