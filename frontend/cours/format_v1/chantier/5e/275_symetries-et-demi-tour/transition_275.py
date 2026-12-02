# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 275 (01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES) ; verif_275_origine contrôle les figures (isométries) et la structure.
SAUVEGARDE = "avant_transition_20261130"

ETAPES = {}

ETAPES[3000] = r"""
## Question 1 : Le symétrique de $ABCD$ (axe vertical)

::: methode
On compte les carreaux jusqu'à l'axe, horizontalement, puis autant de l'autre côté.
:::

::: etape
$D$ est à $3$ carreaux à gauche de $(d_1)$ : $D'$ à $3$ carreaux à droite, sur la même ligne.
:::

[IMAGE_4]

::: resultat
$D$ est à $3$ carreaux à gauche de $(d_1)$, donc $D'$ est à $3$ carreaux à droite, sur la même ligne ; voir la figure.
:::

::: attention Erreur fréquente
Changer de ligne en reportant le point.
:::

## Question 2 : Le symétrique de $EFG$ (axe horizontal)

::: methode
Axe horizontal : on compte verticalement.
:::

::: etape
$E$, $F$, $G$ sont à $1$, $2$ et $3$ carreaux au-dessus de $(d_2)$.
:::

[IMAGE_5]

::: resultat
$E'$, $F'$ et $G'$ sont à $1$, $2$ et $3$ carreaux sous $(d_2)$ ; voir la figure.
:::

::: attention Erreur fréquente
Compter horizontalement avec un axe horizontal.
:::

## Question 3 : Le symétrique de $KLM$ (axe en diagonale)

::: methode
La perpendiculaire à l'axe suit l'autre diagonale des carreaux.
:::

::: etape
$K$ et $L$ sont à $2$ carreaux en diagonale de l'axe ; $M$ est sur l'axe.
:::

[IMAGE_6]

::: resultat
$K'$ et $L'$ : $2$ carreaux en diagonale de chaque côté de l'axe ; $M' = M$ ; voir la figure.
:::

::: attention Erreur fréquente
Compter horizontalement : l'image est fausse.
:::

## Question 4 : Le point qui ne bouge pas

::: methode
Un point de l'axe est son propre symétrique.
:::

::: etape
$M$ est sur $(d_3)$.
:::

::: resultat
Le point $M$, car il est sur l'axe.
:::

::: attention Erreur fréquente
Chercher un point « au milieu » de la figure.
:::

## Question 5 : Angle et longueur conservés

::: methode
La symétrie axiale conserve les angles et les longueurs.
:::

::: etape
$\widehat{D'A'B'} = \widehat{DAB}$ et $A'D' = AD$.
:::

::: resultat
$\widehat{D'A'B'} = 90^\circ$ et $A'D' = 4$ carreaux (la symétrie conserve angles et longueurs).
:::

::: attention Erreur fréquente
Mesurer au lieu d'utiliser la propriété.
:::

::: retenir
Symétrie axiale : même distance à l'axe, de part et d'autre, perpendiculairement à l'axe.
:::
"""

ETAPES[2999] = r"""
## Question 1 : Le point $A'$

::: methode
On fait le chemin de $A$ à $O$, puis le même chemin à partir de $O$.
:::

::: etape
De $A$ à $O$ : $4$ carreaux à droite, $2$ en bas.
:::

[IMAGE:tr2999_q1]

::: resultat
$4$ carreaux vers la droite et $2$ vers le bas ; $A'$ est à $4$ carreaux à droite et $2$ en dessous de $O$.
:::

::: attention Erreur fréquente
Faire le chemin en sens inverse à partir de $O$.
:::

## Question 2 : Les points $B'$ et $C'$

::: methode
Même méthode pour chaque point.
:::

::: etape
Chemins de $B$ et de $C$ jusqu'à $O$, refaits à partir de $O$.
:::

[IMAGE_2]

::: resultat
$B'$ : $2$ carreaux à gauche et $3$ en dessous de $O$ ; $C'$ : $3$ carreaux à droite et $3$ en dessous de $O$.
:::

::: attention Erreur fréquente
Oublier un des deux déplacements.
:::

## Question 3 : Le symétrique de $O$

::: methode
$O$ doit être le milieu de $[OO']$.
:::

::: etape
Le chemin de $O$ à $O$ est nul.
:::

::: resultat
Le symétrique de $O$ est $O$.
:::

::: attention Erreur fréquente
Chercher un autre point.
:::

## Question 4 : Le point $H$

::: methode
$G$ est l'image de $H$, donc $H$ est l'image de $G$ : même chemin à partir de $G$.
:::

::: etape
De $G$ à $O$ : $4$ carreaux à gauche, $1$ en bas ; on continue de $O$.
:::

[IMAGE:tr2999_q4]

::: resultat
$H$ est à $4$ carreaux à gauche et $1$ en dessous de $O$.
:::

::: attention Erreur fréquente
Placer $H$ du même côté que $G$.
:::

## Question 5 : $O$ milieu de $[BB']$

::: methode
Par construction, le même chemin est fait deux fois.
:::

::: etape
$OB = OB'$, et $B$, $O$, $B'$ sont sur une même droite.
:::

[IMAGE:tr2999_q5]

::: resultat
$OB = OB'$, $B$, $O$, $B'$ alignés : $O$ est le milieu de $[BB']$.
:::

::: attention Erreur fréquente
Dire seulement $OB = OB'$ sans parler d'alignement.
:::

::: retenir
Demi-tour de centre $O$ : $O$ est le milieu de $[AA']$.
:::
"""

ETAPES[3006] = r"""
## Question 1 : Les quatre points images

::: methode
Pour chaque point : chemin jusqu'à $O$, puis le même chemin.
:::

::: etape
$A$ : $4$ à droite, $2$ vers le haut, deux fois ; $C$ : $1$ à droite, $2$ vers le bas, deux fois.
:::

[IMAGE_2]

::: resultat
$A$ : $4$ carreaux à droite et $2$ vers le haut (deux fois) ; $C$ : $1$ carreau à droite et $2$ vers le bas (deux fois) ; voir la figure.
:::

::: attention Erreur fréquente
S'arrêter au centre $O$.
:::

## Question 2 : Le drapeau image

::: methode
Un demi-tour met la figure « tête en bas ».
:::

::: etape
Le mât reste vertical ; le haut passe en bas ; la droite passe à gauche.
:::

::: resultat
Mât vertical, drapeau « tête en bas », fanion tourné vers la gauche.
:::

::: attention Erreur fréquente
Croire que le fanion reste du même côté.
:::

## Question 3 : La longueur du mât

::: methode
Le demi-tour conserve les longueurs.
:::

::: etape
$A'B' = AB$.
:::

::: resultat
$A'B' = 5$ carreaux (longueurs conservées).
:::

::: attention Erreur fréquente
Recompter et se tromper : la propriété suffit.
:::

## Question 4 : L'aire des fanions

::: methode
Aire d'un triangle : base $\times$ hauteur $\div 2$ ; le demi-tour conserve les aires.
:::

::: etape
Base $3$ carreaux, hauteur $2$ carreaux.
:::

[IMAGE:tr3006_q4]

::: resultat
$\frac{2 \times 3}{2} = 3$ carreaux pour chacun des deux fanions.
:::

::: attention Erreur fréquente
Oublier de diviser par $2$.
:::

## Question 5 : L'affirmation de Léo

::: methode
Un miroir retourne la figure ; un demi-tour la fait tourner.
:::

::: etape
Le drapeau image est « tête en bas », pas retourné.
:::

[IMAGE:tr3006_q5]

::: resultat
Non : le drapeau a fait un demi-tour, il n'est pas retourné comme dans un miroir.
:::

::: attention Erreur fréquente
Confondre demi-tour et symétrie axiale.
:::

::: retenir
Le demi-tour conserve longueurs et aires et met la figure tête en bas.
:::
"""

ETAPES[3003] = r"""
## Question 1 : Le point $A'$ avec l'équerre

::: methode
Perpendiculaire à $(d)$ par $A$, puis même distance de l'autre côté.
:::

::: etape
L'équerre donne $H$ sur $(d)$ ; on reporte $HA$ au-delà de $H$.
:::

[IMAGE:tr3003_q1]

::: resultat
Perpendiculaire à $(d)$ passant par $A$, qui coupe $(d)$ en $H$ ; $A'$ de l'autre côté avec $HA' = HA$.
:::

::: attention Erreur fréquente
Tracer une droite qui n'est pas perpendiculaire à $(d)$.
:::

## Question 2 : Le point $B'$ au compas

::: methode
Deux arcs passant par $B$, de centres pris sur $(d)$.
:::

::: etape
Arc de centre $R$ passant par $B$, arc de centre $S$ passant par $B$.
:::

[IMAGE:tr3003_q2]

::: resultat
Arcs de centres $R$ et $S$ (deux points de $(d)$) passant par $B$ : ils se recoupent en $B'$.
:::

::: attention Erreur fréquente
Prendre des centres hors de l'axe.
:::

## Question 3 : Le point $C'$ et le triangle $A'B'C'$

::: methode
Même construction, puis on relie dans le même ordre.
:::

::: etape
$C'$ par l'une des deux méthodes ; on relie $A'$, $B'$, $C'$.
:::

[IMAGE_2]

::: resultat
Voir la figure.
:::

::: attention Erreur fréquente
Relier les points dans un autre ordre.
:::

## Question 4 : Longueurs et angle

::: methode
La symétrie axiale conserve longueurs et angles.
:::

::: etape
$A'B' = AB$, $B'C' = BC$, $\widehat{A'B'C'} = \widehat{ABC}$.
:::

::: resultat
$A'B' = 4$ cm, $B'C' = 3$ cm, $\widehat{A'B'C'} = 60^\circ$.
:::

::: attention Erreur fréquente
Mesurer sur une figure qui n'est pas en vraie grandeur.
:::

## Question 5 : Le point $I$

::: methode
Un point de l'axe est son propre symétrique ; l'alignement est conservé.
:::

::: etape
$B$, $C$, $I$ alignés, donc $B'$, $C'$, $I'$ aussi, avec $I' = I$.
:::

::: resultat
$I$ est sur l'axe donc $I' = I$ ; l'alignement de $B$, $C$, $I$ est conservé, donc $I$ est sur $(B'C')$.
:::

::: attention Erreur fréquente
Oublier que $I$ ne bouge pas.
:::

::: retenir
Sur papier blanc : équerre et règle graduée, ou compas seul.
:::
"""

ETAPES[3001] = r"""
## Question 1 : Le point $E'$

::: methode
Droite $(EO)$, puis report de $OE$ de l'autre côté de $O$.
:::

::: etape
Écartement $OE$ au compas, pointe en $O$, arc sur la droite au-delà de $O$.
:::

[IMAGE:tr3001_q1]

::: resultat
Tracer $(EO)$, puis reporter $OE$ au compas de l'autre côté de $O$ : $OE' = OE$.
:::

::: attention Erreur fréquente
Reporter la longueur du même côté que $E$.
:::

## Question 2 : Les points $F'$ et $G'$

::: methode
Même méthode pour $F$ et pour $G$.
:::

::: etape
Droites $(FO)$ et $(GO)$, reports au compas.
:::

[IMAGE_2]

::: resultat
Même méthode pour $F'$ et $G'$ ; voir la figure.
:::

::: attention Erreur fréquente
Mal relier : $E'$, $F'$, $G'$ dans le même ordre.
:::

## Question 3 : Longueurs et angle

::: methode
Le demi-tour conserve longueurs et angles.
:::

::: etape
Mêmes mesures que $EFG$.
:::

::: resultat
$E'F' = 3{,}5$ cm, $F'G' = 2{,}5$ cm, $\widehat{E'F'G'} = 70^\circ$.
:::

::: attention Erreur fréquente
Penser que l'angle change parce que le triangle est tête en bas.
:::

## Question 4 : Les droites $(EF)$ et $(E'F')$

::: methode
Par un demi-tour, une droite a pour image une droite parallèle.
:::

::: etape
$(E'F')$ est l'image de $(EF)$.
:::

::: resultat
Elles sont parallèles.
:::

::: attention Erreur fréquente
Répondre « perpendiculaires ».
:::

## Question 5 : L'image du cercle

::: methode
Image du centre, même rayon.
:::

::: etape
$K'$ symétrique de $K$ ; rayon $1{,}5$ cm.
:::

[IMAGE:tr3001_q5]

::: resultat
Cercle de centre $K'$ (symétrique de $K$) et de rayon $1{,}5$ cm.
:::

::: attention Erreur fréquente
Construire l'image de quelques points du cercle au lieu du centre.
:::

::: retenir
Demi-tour : $O$ milieu de $[EE']$ ; une droite devient une droite parallèle.
:::
"""

ETAPES[3008] = r"""
## Question 1 : Reconnaître la transformation

::: methode
Retournée : symétrie axiale ; tête en bas : demi-tour ; ni l'un ni l'autre : aucune des deux.
:::

::: etape
On observe chaque forme orange par rapport à la bleue.
:::

::: resultat
Figure 1 : symétrie axiale ; figure 2 : demi-tour ; figure 3 : symétrie axiale ; figure 4 : ni l'une ni l'autre.
:::

::: attention Erreur fréquente
Confondre « retournée » et « tête en bas ».
:::

## Question 2 : Les axes des figures 1 et 3

::: methode
L'axe est la médiatrice d'un segment joignant un point à son image.
:::

::: etape
Figure 1 : à mi-chemin des deux formes ; figure 3 : sur la diagonale.
:::

[IMAGE_2]

::: resultat
Figure 1 : axe vertical à mi-chemin des deux formes ; figure 3 : axe sur la diagonale du quadrillage.
:::

::: attention Erreur fréquente
Placer l'axe contre l'une des formes.
:::

## Question 3 : Le centre du demi-tour (figure 2)

::: methode
Le centre est le milieu commun des segments $[AA']$.
:::

::: etape
On joint deux points à leurs images : les segments se coupent en leur milieu.
:::

::: resultat
$O$ est le milieu commun des segments joignant chaque point à son image.
:::

::: attention Erreur fréquente
Prendre le milieu d'un seul segment sans vérifier.
:::

## Question 4 : La figure 4

::: methode
On regarde si la forme est retournée ou tête en bas.
:::

::: etape
Ni retournée, ni tête en bas : elle a seulement glissé.
:::

[IMAGE:tr3008_q4]

::: resultat
Forme non retournée et pas tête en bas : glissement de $4$ carreaux vers la droite et $2$ vers le haut.
:::

::: attention Erreur fréquente
Forcer une symétrie qui n'existe pas.
:::

::: retenir
Axiale : retournée ; demi-tour : tête en bas, segments $[AA']$ de même milieu.
:::
"""

ETAPES[3005] = r"""
## Question 1 : Les longueurs

::: methode
Le demi-tour conserve les longueurs.
:::

::: etape
Mêmes longueurs que $ABC$.
:::

::: resultat
$A'B' = 6$ cm, $A'C' = 4$ cm, $B'C' \approx 7{,}2$ cm (longueurs conservées).
:::

::: attention Erreur fréquente
Mesurer sur la figure qui n'est pas en vraie grandeur.
:::

## Question 2 : La nature de $A'B'C'$

::: methode
Le demi-tour conserve les angles.
:::

::: etape
L'angle droit en $A$ devient un angle droit en $A'$.
:::

[IMAGE_2]

::: resultat
Rectangle en $A'$ (angles conservés).
:::

::: attention Erreur fréquente
Placer l'angle droit en un autre sommet.
:::

## Question 3 : Les aires

::: methode
Aire d'un triangle rectangle : produit des côtés de l'angle droit $\div 2$ ; aires conservées.
:::

::: etape
$6 \times 4 = 24$, puis $24 \div 2 = 12$.
:::

[IMAGE:tr3005_q3]

::: resultat
$\frac{6 \times 4}{2} = 12$ cm² pour les deux triangles.
:::

::: attention Erreur fréquente
Prendre l'hypoténuse dans le calcul de l'aire.
:::

## Question 4 : Le périmètre

::: methode
Somme des trois côtés.
:::

::: etape
$6 + 4 + 7{,}2 = 17{,}2$.
:::

::: resultat
$\mathcal{P} \approx 6 + 4 + 7{,}2 = 17{,}2$ cm.
:::

::: attention Erreur fréquente
Oublier que $7{,}2$ cm est une valeur arrondie.
:::

## Question 5 : Le point $M'$

::: methode
L'image d'un segment est un segment de même longueur.
:::

::: etape
$M$ sur $[AB]$, donc $M'$ sur $[A'B']$ avec $A'M' = 2$ cm.
:::

[IMAGE:tr3005_q5]

::: resultat
Oui ; $A'M' = 2$ cm, donc $M'B' = 4$ cm.
:::

::: attention Erreur fréquente
Calculer $M'B'$ à partir de $B'$ au lieu de $A'$.
:::

## Question 6 : Les droites parallèles

::: methode
Par un demi-tour, une droite devient une droite parallèle.
:::

::: etape
$(A'B')$ image de $(AB)$, $(A'C')$ image de $(AC)$.
:::

::: resultat
$(AB) \parallel (A'B')$ et $(AC) \parallel (A'C')$.
:::

::: attention Erreur fréquente
Répondre « confondues » : elles ne passent pas par $O$.
:::

::: retenir
Le demi-tour conserve longueurs, angles, aires, et rend les droites parallèles à leur image.
:::
"""

ETAPES[3015] = r"""
## Question 1 : Axes et centres des lettres

::: methode
Axe : pliage qui superpose ; centre : demi-tour qui laisse la lettre inchangée.
:::

::: etape
On teste chaque lettre : pliage vertical, horizontal, puis demi-tour.
:::

[IMAGE_3]

::: resultat
H : $2$ axes, centre ; N : $0$ axe, centre ; E : $1$ axe, pas de centre ; X : $2$ axes, centre ; T : $1$ axe, pas de centre ; Z : $0$ axe, centre.
:::

::: attention Erreur fréquente
Voir un axe dans N ou Z.
:::

## Question 2 : Un centre sans axe

::: methode
On relit le tableau : centre « oui » et $0$ axe.
:::

::: etape
N et Z.
:::

[IMAGE:tr3015_q2]

::: resultat
N et Z.
:::

::: attention Erreur fréquente
Croire qu'un centre entraîne forcément un axe.
:::

## Question 3 : Les mots « NON » et « TOT »

::: methode
Demi-tour du mot entier autour de son milieu.
:::

::: etape
« NON » retourné tête en bas se relit « NON » ; « TOT » non.
:::

::: resultat
« NON » : oui (centre du O) ; « TOT » : non (mais un axe vertical).
:::

::: attention Erreur fréquente
Tester seulement chaque lettre, pas le mot.
:::

## Question 4 : Compléter la figure

::: methode
On ajoute l'image du motif par le demi-tour de centre $O$.
:::

::: etape
Chaque sommet du motif : même chemin à travers $O$.
:::

[IMAGE_4]

::: resultat
Ajouter l'image du motif par le demi-tour de centre $O$ ; voir la figure.
:::

::: attention Erreur fréquente
Faire une symétrie axiale au lieu d'un demi-tour.
:::

## Question 5 : L'aire de la figure complète

::: methode
L'image a la même aire que le motif.
:::

::: etape
$8{,}5 \times 2 = 17$.
:::

::: resultat
$17$ carreaux.
:::

::: attention Erreur fréquente
Ne compter que le motif de départ.
:::

## Question 6 : Un axe de symétrie ?

::: methode
On cherche un pliage qui superpose les deux moitiés.
:::

::: etape
Aucun pliage ne superpose la figure.
:::

::: resultat
Non, elle n'a aucun axe de symétrie.
:::

::: attention Erreur fréquente
Croire qu'une figure à centre a forcément un axe.
:::

::: retenir
Centre et axe de symétrie sont deux notions différentes.
:::
"""

ETAPES[3012] = r"""
## Question 1 : La figure $F_1$ (symétrie axiale)

::: methode
Même distance à l'axe, de l'autre côté, sur la même ligne.
:::

::: etape
$C$ est à $2$ carreaux à gauche de $(d)$.
:::

[IMAGE_2]

::: resultat
$C_1$ : à $2$ carreaux à droite de $(d)$, sur la même ligne que $C$ ; voir la figure.
:::

::: attention Erreur fréquente
Changer de ligne en reportant.
:::

## Question 2 : La figure $F_2$ (demi-tour)

::: methode
Chemin de $C$ jusqu'à $O$, puis le même chemin.
:::

::: etape
$3$ carreaux à droite et $2$ en bas, deux fois.
:::

::: resultat
$C_2$ : à $3$ carreaux à droite et $2$ en dessous de $O$ ; voir la figure.
:::

::: attention Erreur fréquente
Refaire le chemin en sens inverse.
:::

## Question 3 : Les aires

::: methode
On compte les carreaux de $F$ ; les deux symétries conservent les aires.
:::

::: etape
Carreaux entiers et demi-carreaux de $F$.
:::

::: resultat
$7$ carreaux pour $F$, $F_1$ et $F_2$.
:::

::: attention Erreur fréquente
Recompter $F_1$ et $F_2$ au lieu d'utiliser la propriété.
:::

## Question 4 : Quel segment est parallèle à $[CD]$ ?

::: methode
Seul le demi-tour transforme une droite en droite parallèle.
:::

::: etape
$[C_2D_2]$ est l'image de $[CD]$ par le demi-tour.
:::

::: resultat
$[C_2D_2]$.
:::

::: attention Erreur fréquente
Répondre $[C_1D_1]$ : la symétrie axiale change la direction d'un segment oblique.
:::

## Question 5 : Retournée ou tournée ?

::: methode
Axiale : comme dans un miroir ; demi-tour : tête en bas.
:::

::: etape
$F_1$ est le reflet de $F$ ; $F_2$ est $F$ tête en bas.
:::

[IMAGE:tr3012_q5]

::: resultat
$F_1$ est retournée ; $F_2$ a tourné d'un demi-tour.
:::

::: attention Erreur fréquente
Inverser les deux.
:::

## Question 6 : Les points fixes

::: methode
Symétrie axiale : les points de l'axe ; demi-tour : le centre.
:::

::: etape
Points de $(d)$ ; point $O$.
:::

::: resultat
Tous les points de $(d)$ ; seulement le point $O$.
:::

::: attention Erreur fréquente
Dire qu'aucun point ne reste fixe.
:::

::: retenir
Les deux symétries conservent les aires ; seul le demi-tour garde la direction des droites.
:::
"""

ETAPES[3019] = r"""
## Question 1 : Image par la symétrie d'axe $(d)$

::: methode
Chaque carreau du motif : même distance à l'axe, de l'autre côté.
:::

::: etape
Le motif passe dans le quart en haut à droite, retourné.
:::

::: resultat
Image du motif, retournée, dans le quart en haut à droite ; voir la figure.
:::

::: attention Erreur fréquente
Recopier le motif sans le retourner.
:::

## Question 2 : Image par le demi-tour de centre $O$

::: methode
Toute la partie haute fait un demi-tour autour de $O$.
:::

::: etape
Chaque carreau coloré : même chemin à travers $O$.
:::

[IMAGE_2]

::: resultat
Image de la partie haute par le demi-tour, en bas du carreau ; voir la figure.
:::

::: attention Erreur fréquente
Faire une symétrie par rapport à une droite horizontale : le résultat est ici le même, mais ce n'est pas la construction demandée.
:::

## Question 3 : Axes et centre du carreau terminé

::: methode
On teste les pliages et le demi-tour.
:::

::: etape
Pliage horizontal par $O$ : il superpose.
:::

::: resultat
Oui : la droite horizontale passant par $O$ est un deuxième axe ; $O$ est centre de symétrie.
:::

::: attention Erreur fréquente
Oublier le deuxième axe.
:::

## Question 4 : Les carreaux colorés

::: methode
Motif : on compte ; carreau terminé : $4$ copies du motif.
:::

::: etape
$3 \times 4 = 12$.
:::

::: resultat
$3$ carreaux ; $12$ carreaux.
:::

::: attention Erreur fréquente
Ne doubler qu'une fois.
:::

## Question 5 : L'aire réelle

::: methode
Côté d'un petit carreau, puis aire d'un carreau, puis $\times 12$.
:::

::: etape
$20 \div 8 = 2{,}5$ ; $2{,}5 \times 2{,}5 = 6{,}25$.
:::

[IMAGE:tr3019_q5]

::: resultat
$12 \times 6{,}25 = 75$ cm².
:::

::: attention Erreur fréquente
Multiplier $12$ par $2{,}5$ : c'est une longueur, pas une aire.
:::

## Question 6 : La fraction colorée

::: methode
Carreaux colorés sur carreaux en tout ($8 \times 8 = 64$).
:::

::: etape
$\frac{12}{64}$, puis on simplifie par $4$.
:::

::: resultat
$\frac{3}{16}$.
:::

::: attention Erreur fréquente
Écrire $\frac{12}{8}$.
:::

::: retenir
Les symétries conservent les aires : on compte un motif, puis on multiplie.
:::
"""

ALT = {
    "tr2999_q1": "Quadrillage : chemin de A à O (4 à droite, 2 en bas), refait de O à A'.",
    "tr2999_q4": "Quadrillage : chemin de G à O (4 à gauche, 1 en bas), prolongé jusqu'à H.",
    "tr2999_q5": "Segment [BB'] de milieu O, avec OB = OB' codés.",
    "tr3006_q4": "Fanion BCD sur quadrillage : base 3, hauteur 2, aire 3 carreaux.",
    "tr3006_q5": "Lettre F : au départ, au miroir (retournée), après un demi-tour (tête en bas).",
    "tr3003_q1": "Construction à l'équerre : perpendiculaire à (d) par A, pied H, HA' = HA.",
    "tr3003_q2": "Construction au compas : arcs de centres R et S passant par B, qui se recoupent en B'.",
    "tr3001_q1": "Droite (EO) et report au compas : OE' = OE.",
    "tr3001_q5": "Cercle de centre K et son image de centre K', même rayon.",
    "tr3008_q4": "Forme orange obtenue par glissement de 4 carreaux à droite et 2 vers le haut.",
    "tr3005_q3": "Triangle ABC rectangle en A et son image A'B'C' par demi-tour : 12 cm² chacun.",
    "tr3005_q5": "Segment [A'B'] de 6 cm avec M' à 2 cm de A' : M'B' = 4 cm.",
    "tr3015_q2": "Lettres N et Z : un centre, aucun axe ; E : un axe, pas de centre.",
    "tr3012_q5": "Lettre P : au départ, au miroir (retournée), après un demi-tour (tête en bas).",
    "tr3019_q5": "Un carreau de 2,5 cm de côté : 6,25 cm² ; 12 carreaux : 75 cm².",
    "cours_miroir": "Lettre R : au départ, au miroir (retournée), après un demi-tour (tête en bas).",
}
