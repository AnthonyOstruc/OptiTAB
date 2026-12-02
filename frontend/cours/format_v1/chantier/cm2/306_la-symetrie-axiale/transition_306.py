# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 306 (CM2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM2 avait déjà 10 exercices : aucun retrait.
# verif_306_origine : symétries recalculées sur quadrillage, une méthode et un résultat par question, « À retenir »
# par exercice, correspondance des images.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}

ETAPES[4158] = r"""
## Question 1 : Rester sur la même ligne

::: methode
Axe vertical : même ligne, même nombre d'intervalles.
:::

::: etape
A est à $2$ intervalles à gauche de l'axe : A' à $2$ intervalles à droite.
:::

::: resultat
A' sur la même ligne, $2$ intervalles à droite de l'axe.
:::

::: attention Erreur fréquente
Compter depuis le bord du quadrillage au lieu de l'axe.
:::

## Question 2 : Reporter la même distance

::: methode
Compter jusqu'à l'axe, puis autant de l'autre côté.
:::

::: etape
B est à $3$ intervalles : B' aussi, sur la même ligne.
:::

[IMAGE_2]

::: resultat
B et B' sont tous deux à $3$ intervalles de l'axe.
:::

::: attention Erreur fréquente
Changer de ligne en traversant l'axe.
:::

## Question 3 : Un point de l'axe

::: methode
Plier le long de l'axe et regarder M.
:::

::: etape
M est sur le pli : il tombe sur lui-même.
:::

[IMAGE:tr4158_q3_corrige]

::: resultat
Le symétrique de M est M.
:::

::: attention Erreur fréquente
Déplacer M d'un intervalle « pour changer de côté ».
:::

## Question 4 : Un point plus loin

::: methode
Même distance, de l'autre côté, même ligne.
:::

::: etape
$5$ intervalles à gauche ; $5+5=10$ entre E et E'.
:::

[IMAGE_3]

::: resultat
E' à $5$ intervalles à gauche ; $10$ intervalles entre E et E'.
:::

::: attention Erreur fréquente
Répondre $5$ : c'est la distance à l'axe, pas entre E et E'.
:::

::: retenir À retenir
Axe vertical : même ligne et même distance à l'axe ; un point de l'axe ne bouge pas.
:::
"""

ETAPES[4159] = r"""
## Question 1 : Suivre les colonnes

::: methode
Axe horizontal : même colonne, même distance.
:::

::: etape
S est $1$ au-dessus, T $3$ au-dessus : S' $1$ en dessous, T' $3$ en dessous.
:::

::: resultat
S' à $1$ intervalle sous l'axe, T' à $3$.
:::

::: attention Erreur fréquente
Faire glisser le mât vers le bas sans le retourner.
:::

## Question 2 : Reproduire le triangle

::: methode
Construire U' et V', puis relier T', U', V'.
:::

::: etape
U' à $3$ et V' à $2$ intervalles sous l'axe, mêmes colonnes.
:::

[IMAGE_2]

::: resultat
Le drapeau image est tracé, retourné.
:::

::: attention Erreur fréquente
Relier les points dans un autre ordre.
:::

## Question 3 : Comparer les distances

::: methode
Comparer les distances à l'axe.
:::

::: etape
S' est à $1$ intervalle ; T' à $3$, tout en bas.
:::

[IMAGE:tr4159_q3_corrige]

::: resultat
S' est le plus proche ; le haut du mât passe en bas.
:::

::: attention Erreur fréquente
Croire que le drapeau garde son haut en haut.
:::

## Question 4 : La longueur du mât

::: methode
La symétrie conserve les longueurs.
:::

::: etape
[ST] mesure $2$ intervalles : $3-1=2$ aussi pour [S'T'].
:::

[IMAGE_3]

::: resultat
[S'T'] mesure $2$ intervalles.
:::

::: attention Erreur fréquente
Penser que le retournement allonge le mât.
:::

::: retenir À retenir
Axe horizontal : même colonne ; la figure est retournée mais garde ses longueurs.
:::
"""

ETAPES[4160] = r"""
## Question 1 : Échanger les directions

::: methode
Diagonale montante : droite et haut s'échangent.
:::

::: etape
A : $3$ à droite, $1$ en haut. A' : $3$ en haut, $1$ à droite.
:::

::: resultat
Depuis O : $3$ vers le haut, $1$ à droite.
:::

::: attention Erreur fréquente
Garder la même ligne comme pour un axe vertical.
:::

## Question 2 : Placer et vérifier

::: methode
Partir du même point O de l'axe.
:::

::: etape
Placer A', puis plier ou décalquer : A tombe sur A'.
:::

[IMAGE_2]

::: resultat
A' placé et contrôlé par pliage.
:::

::: attention Erreur fréquente
Partir d'un point qui n'est pas sur l'axe.
:::

## Question 3 : Les points fixes

::: methode
Un point de l'axe reste en place.
:::

::: etape
M et O sont sur la diagonale : le pliage ne les déplace pas.
:::

::: resultat
M' est M ; O sert de repère avant et après.
:::

::: attention Erreur fréquente
Chercher un symétrique de M ailleurs.
:::

## Question 4 : Un point qui ne bouge pas

::: methode
Échanger les déplacements de B.
:::

::: etape
$2$ à droite et $2$ en haut deviennent $2$ en haut et $2$ à droite.
:::

[IMAGE_3]

::: resultat
B' est B : B est sur l'axe.
:::

::: attention Erreur fréquente
Ne pas voir que les deux trajets arrivent au même point.
:::

::: retenir À retenir
Diagonale montante : depuis un point de l'axe, droite et haut s'échangent.
:::
"""

ETAPES[4161] = r"""
## Question 1 : Les bons échanges

::: methode
Diagonale descendante : droite et bas s'échangent, gauche et haut aussi.
:::

::: etape
A : $2$ à gauche, $1$ en bas. A' : $1$ à droite, $2$ en haut. B' : $1$ à droite.
:::

[IMAGE:tr4161_q1_corrige]

::: resultat
A' : $1$ à droite et $2$ en haut de O ; B' : $1$ à droite.
:::

::: attention Erreur fréquente
Utiliser les échanges de la diagonale montante.
:::

## Question 2 : Relier les images

::: methode
Relier A' et B', puis compter les intervalles.
:::

::: etape
[A'B'] est vertical et mesure $2$ intervalles, comme [AB].
:::

[IMAGE_2]

::: resultat
$2$ intervalles : même longueur que AB.
:::

::: attention Erreur fréquente
Compter les points au lieu des intervalles.
:::

## Question 3 : Direction et longueur

::: methode
Séparer la direction et la longueur.
:::

::: etape
Le segment horizontal devient vertical ; sa longueur reste $2$.
:::

::: resultat
Il devient vertical ; même longueur.
:::

::: attention Erreur fréquente
Croire qu'un segment image a toujours la même direction.
:::

## Question 4 : Un seul déplacement

::: methode
Droite devient bas.
:::

::: etape
E est $1$ à droite de O : E' est $1$ en dessous de O.
:::

[IMAGE_3]

::: resultat
E' un intervalle sous O.
:::

::: attention Erreur fréquente
Placer E' à gauche de O.
:::

::: retenir À retenir
Diagonale descendante : depuis un point de l'axe, droite et bas s'échangent.
:::
"""

ETAPES[4172] = r"""
## Question 1 : Chaque sommet

::: methode
Axe vertical : même ligne, même distance.
:::

::: etape
A à $4$, B à $1$, C à $3$ intervalles : idem à droite.
:::

[IMAGE_2]

::: resultat
A' à $4$, B' à $1$, C' à $3$ intervalles à droite.
:::

::: attention Erreur fréquente
Mesurer depuis A au lieu de l'axe.
:::

## Question 2 : Garder les correspondances

::: methode
Relier dans le même ordre : A'B', B'C', C'A'.
:::

::: etape
AB mesure $3$ intervalles : A'B' aussi.
:::

::: resultat
A'B' mesure $3$ intervalles.
:::

::: attention Erreur fréquente
Relier A' à C' au lieu de B'.
:::

## Question 3 : Contrôler au calque

::: methode
Décalquer ABC et l'axe, retourner le calque.
:::

::: etape
Le calque retourné recouvre exactement A'B'C'.
:::

[IMAGE:tr4172_q3_corrige]

::: resultat
Même taille, mêmes angles.
:::

::: attention Erreur fréquente
Faire glisser le calque sans le retourner.
:::

## Question 4 : Une longueur oblique

::: methode
La symétrie conserve toutes les longueurs.
:::

::: etape
[BC] et [B'C'] se superposent par pliage.
:::

[IMAGE_3]

::: resultat
Oui, sans mesurer.
:::

::: attention Erreur fréquente
Compter des intervalles sur un côté oblique.
:::

::: retenir À retenir
Une figure et son symétrique se superposent : longueurs et angles sont conservés.
:::
"""

ETAPES[4162] = r"""
## Question 1 : Carré et rectangle

::: methode
Tester chaque pliage possible.
:::

::: etape
Carré : $2$ médianes et $2$ diagonales. Rectangle : $2$ médianes.
:::

::: resultat
Carré : $4$ axes ; rectangle non carré : $2$.
:::

::: attention Erreur fréquente
Donner au rectangle les mêmes axes que le carré.
:::

## Question 2 : Triangle et cercle

::: methode
Chercher les pliages par les sommets ou par le centre.
:::

::: etape
Triangle : de chaque sommet au milieu du côté opposé. Cercle : toute droite par le centre.
:::

[IMAGE_2]

::: resultat
Triangle équilatéral : $3$ axes ; cercle : une infinité.
:::

::: attention Erreur fréquente
Compter seulement les axes vertical et horizontal.
:::

## Question 3 : La diagonale du rectangle

::: methode
Plier et vérifier tout le contour.
:::

::: etape
Plié sur la diagonale, le rectangle dépasse : rien ne se superpose.
:::

[IMAGE:tr4162_q3_corrige]

::: resultat
Non, ce n'est pas un axe.
:::

::: attention Erreur fréquente
Se fier à deux sommets qui semblent bien placés.
:::

## Question 4 : Le losange

::: methode
Tester les diagonales et les médianes.
:::

::: etape
Pliés sur une diagonale, les côtés égaux se superposent.
:::

[IMAGE_3]

::: resultat
Deux axes : ses diagonales.
:::

::: attention Erreur fréquente
Prendre les droites par les milieux des côtés.
:::

::: retenir À retenir
Un axe superpose toute la figure à elle-même ; on vérifie tout le contour.
:::
"""

ETAPES[4177] = r"""
## Question 1 : Comparer les distances

::: methode
Compter les intervalles de P et de R jusqu'à l'axe.
:::

::: etape
P : $1$ intervalle. R : $3$ intervalles.
:::

[IMAGE:tr4177_q1_corrige]

::: resultat
Distances différentes : la proposition est fausse.
:::

::: attention Erreur fréquente
Comparer les formes sans compter les distances.
:::

## Question 2 : Le bon point

::: methode
Même ligne, même distance de l'autre côté.
:::

::: etape
P' à $1$ intervalle à droite de l'axe.
:::

::: resultat
P' est collé à l'axe, à $1$ intervalle.
:::

::: attention Erreur fréquente
Garder R comme image de P.
:::

## Question 3 : Toute la figure

::: methode
Construire chaque sommet, puis relier.
:::

::: etape
Les deux autres sommets passent à $3$ intervalles à droite.
:::

[IMAGE_2]

::: resultat
La pointe P' est tournée vers l'axe : la figure est retournée.
:::

::: attention Erreur fréquente
Recopier la figure en la faisant glisser.
:::

## Question 4 : Même aire

::: methode
Distinguer aire égale et superposition.
:::

::: etape
Les deux copies ont la même aire, mais seule l'une se superpose par pliage.
:::

[IMAGE_3]

::: resultat
Même aire ; cela ne suffit pas.
:::

::: attention Erreur fréquente
Conclure à la symétrie à partir de l'aire.
:::

::: retenir À retenir
Le symétrique est retourné : chaque point reste à la même distance de l'axe.
:::
"""

ETAPES[4175] = r"""
## Question 1 : Repartir des points connus

::: methode
Même colonne, même distance, de l'autre côté.
:::

::: etape
A' et B' sont $3$ sous l'axe : A et B $3$ au-dessus.
:::

[IMAGE:tr4175_q1_corrige]

::: resultat
A et B à $3$ intervalles au-dessus de l'axe.
:::

::: attention Erreur fréquente
Placer A et B à côté de A' et B'.
:::

## Question 2 : Compléter le contour

::: methode
Même méthode pour C et D, puis relier.
:::

::: etape
C' et D' sont $1$ sous l'axe : C et D $1$ au-dessus.
:::

[IMAGE_2]

::: resultat
ABCD est tracé, dans le même ordre.
:::

::: attention Erreur fréquente
Relier A à C : le contour se croise.
:::

## Question 3 : Le retour

::: methode
Refaire le même pliage.
:::

::: etape
Le symétrique de A' est A : le pliage marche dans les deux sens.
:::

[IMAGE:tr4175_q3_corrige]

::: resultat
Deux passages avec le même axe ramènent au départ.
:::

::: attention Erreur fréquente
Changer d'axe pour revenir.
:::

## Question 4 : Les longueurs

::: methode
La symétrie conserve les longueurs.
:::

::: etape
AB et A'B' ont la même longueur ; CD et C'D' aussi.
:::

[IMAGE_3]

::: resultat
AB : $3$ intervalles ; CD : $2$ intervalles.
:::

::: attention Erreur fréquente
Recompter et se tromper d'un intervalle.
:::

::: retenir À retenir
Retrouver la figure de départ, c'est refaire la symétrie avec le même axe.
:::
"""

ETAPES[4174] = r"""
## Question 1 : Refléter chaque case

::: methode
Diagonale montante : échanger les déplacements, case par case.
:::

::: etape
Chaque case bleue a son image de l'autre côté de l'axe.
:::

[IMAGE_2]

::: resultat
Quatre cases images ajoutées ; contrôle par pliage.
:::

::: attention Erreur fréquente
Recopier les cases en les faisant glisser.
:::

## Question 2 : Compter sans chevauchement

::: methode
Vérifier qu'aucune case ne touche l'axe.
:::

::: etape
Les $4$ images sont toutes nouvelles : $4+4=8$.
:::

[IMAGE:tr4174_q2_corrige]

::: resultat
$8$ cases différentes.
:::

::: attention Erreur fréquente
Compter deux fois une case posée sur l'axe.
:::

## Question 3 : L'aire

::: methode
Une case vaut $1$ cm².
:::

::: etape
Ajout : $4$ cm². Total : $4+4=8$.
:::

::: resultat
$4$ cm² ajoutés ; $8$ cm² au total.
:::

::: attention Erreur fréquente
Écrire $8$ cm au lieu de $8$ cm².
:::

## Question 4 : Un motif plus grand

::: methode
Chaque case a une image.
:::

::: etape
$6$ cases ajoutées : $6+6=12$.
:::

[IMAGE_3]

::: resultat
$6$ cases ajoutées ; $12$ cm².
:::

::: attention Erreur fréquente
Ajouter seulement les cases visibles d'un côté.
:::

::: retenir À retenir
La symétrie conserve l'aire : le logo complet a deux fois l'aire du motif.
:::
"""

ETAPES[4178] = r"""
## Question 1 : Le haut d'abord

::: methode
Axe vertical : même ligne, même distance.
:::

::: etape
Les $3$ cases ont leurs images en haut à gauche.
:::

::: resultat
$3$ cases ajoutées en haut à gauche.
:::

::: attention Erreur fréquente
Commencer par l'axe horizontal avec $3$ cases seulement.
:::

## Question 2 : Tout le haut

::: methode
Axe horizontal : même colonne, même distance.
:::

::: etape
Les $6$ cases du haut ont leurs images en bas.
:::

[IMAGE_2]

::: resultat
$6$ cases ajoutées en bas.
:::

::: attention Erreur fréquente
Oublier les cases ajoutées à la question 1.
:::

## Question 3 : Compter et contrôler

::: methode
Compter, puis plier selon chaque axe.
:::

::: etape
$6+6=12$ cases ; pli vertical, puis pli horizontal.
:::

[IMAGE:tr4178_q3_corrige]

::: resultat
$12$ cases ; deux pliages réussis.
:::

::: attention Erreur fréquente
Contrôler un seul axe.
:::

## Question 4 : Aire et fraction

::: methode
Une case vaut $1$ cm² ; comparer bleu et total.
:::

::: etape
$12$ cm² ; $3$ cases bleues sur $12$.
:::

[IMAGE_3]

::: resultat
$12$ cm² ; un quart était bleu.
:::

::: attention Erreur fréquente
Répondre « un tiers » : $3$ sur $12$ fait un quart.
:::

::: retenir À retenir
Deux axes : on construit pour l'un, puis pour l'autre, et on contrôle les deux pliages.
:::
"""

ALT = {
    "cours_pliage": "Une feuille pliée le long de l'axe : la forme bleue et sa copie verte se superposent.",
    "cours_conserve": "Triangle rectangle et son symétrique par rapport à un axe vertical : mêmes longueurs, même angle droit.",
    "cours_lettres": "Axes des lettres : A un axe vertical, E un axe horizontal, H deux axes, F aucun.",
    "cours_glissement": "Drapeau retourné par l'axe, symétrique, et drapeau seulement glissé, pas symétrique.",
    "tr4158_q3_corrige": "M est sur l'axe vertical : en pliant, il tombe sur lui-même.",
    "tr4159_q3_corrige": "Drapeau et image : S' à 1 intervalle de l'axe, T' à 3, en bas.",
    "tr4161_q1_corrige": "Depuis O : A à 2 à gauche et 1 en bas, A' à 1 à droite et 2 en haut.",
    "tr4172_q3_corrige": "Le calque du triangle ABC, retourné, se pose exactement sur A'B'C'.",
    "tr4162_q3_corrige": "Rectangle plié sur sa diagonale : l'image ne se superpose pas, pas d'axe.",
    "tr4177_q1_corrige": "P à 1 intervalle de l'axe, R à 3 : R n'est pas l'image de P.",
    "tr4175_q1_corrige": "A' et B' à 3 intervalles sous l'axe, A et B à 3 au-dessus.",
    "tr4175_q3_corrige": "P et P' : le même pliage fait l'aller et le retour.",
    "tr4174_q2_corrige": "Logo de 8 cases numérotées, aucune case sur l'axe.",
    "tr4178_q3_corrige": "Motif de 12 cases contrôlé par deux pliages, vertical puis horizontal.",
}
