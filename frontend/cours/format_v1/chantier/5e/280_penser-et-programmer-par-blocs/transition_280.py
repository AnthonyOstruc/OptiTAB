# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 280 (01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES) ; verif_280_origine exige un tableau d'exécution (« |---| ») dans chaque
# corrigé : on en garde un, court, par exercice ; les autres exécutions sont montrées par les figures.
SAUVEGARDE = "avant_transition_20261130"

ETAPES = {}

ETAPES[3104] = r"""
## Question 1 : Les blocs du script

::: methode
Le script démarre par un bloc « chapeau » ; « demander » sert à saisir.
:::

::: etape
On lit les blocs de haut en bas.
:::

::: resultat
Le drapeau vert ; « demander » ; les variables nombre et résultat.
:::

::: attention Erreur fréquente
Prendre « réponse » pour une variable créée : c'est le bloc qui reçoit le nombre tapé.
:::

## Question 2 : Avec le nombre 5

::: methode
Tableau d'exécution : une ligne par bloc, la dernière valeur compte.
:::

::: etape
| Bloc exécuté | nombre | résultat |
|---|---|---|
| mettre nombre à réponse | $5$ | — |
| mettre résultat à nombre ∗ 4 | $5$ | $20$ |
| ajouter 6 à résultat | $5$ | $26$ |
:::

::: resultat
Le lutin dit $26$.
:::

::: attention Erreur fréquente
Ajouter $6$ avant de multiplier : l'ordre des blocs compte.
:::

## Question 3 : Avec 2,5 puis avec 0

::: methode
Mêmes blocs, autre nombre de départ.
:::

::: etape
$2{,}5 \times 4 + 6 = 16$ ; $0 \times 4 + 6 = 6$.
:::

::: resultat
$16$ ; $6$.
:::

::: attention Erreur fréquente
Répondre $0$ : le $6$ est ajouté même quand on part de $0$.
:::

## Question 4 : L'expression en fonction de x

::: methode
On applique les blocs à $x$, dans l'ordre.
:::

::: etape
$x$, puis $4x$, puis $4x + 6$.
:::

[IMAGE:tr3104_q4]

::: resultat
$4x + 6$.
:::

::: attention Erreur fréquente
Écrire $4(x + 6)$ : on multiplie avant d'ajouter.
:::

## Question 5 : Pour obtenir 50

::: methode
On remonte le programme avec les opérations inverses.
:::

::: etape
$50 - 6 = 44$ ; $44 \div 4 = 11$.
:::

[IMAGE:tr3104_q5]

::: resultat
$11$.
:::

::: attention Erreur fréquente
Remonter dans le mauvais ordre : diviser d'abord par $4$.
:::

## Question 6 : « mettre » à la place de « ajouter »

::: methode
« ajouter 6 à résultat » revient à remplacer résultat par résultat $+ 6$.
:::

::: etape
Le bloc opérateur « résultat + 6 » utilise l'ancienne valeur.
:::

[IMAGE_2]

::: resultat
« mettre résultat à résultat + 6 ».
:::

::: attention Erreur fréquente
Écrire « mettre résultat à 6 » : l'ancienne valeur serait perdue.
:::

::: retenir
« mettre » remplace la valeur ; « ajouter » l'augmente.
:::
"""

ETAPES[3105] = r"""
## Question 1 : Avant la boucle

::: methode
On lit les blocs un par un, avant le « répéter ».
:::

::: etape
Effacer, aller en $(0\ ;\ 0)$, s'orienter à $90$, stylo en position d'écriture.
:::

::: resultat
Efface la scène, place le lutin en $(0\ ;\ 0)$, l'oriente vers la droite, baisse le stylo.
:::

::: attention Erreur fréquente
Oublier le stylo : sans lui, rien n'est tracé.
:::

## Question 2 : Le nombre d'exécutions

::: methode
« répéter 4 fois » exécute $4$ fois tout son contenu.
:::

::: etape
Un segment par « avancer ».
:::

::: resultat
$4$ fois ; $4$ segments.
:::

::: attention Erreur fréquente
Compter le bloc une seule fois parce qu'il est écrit une seule fois.
:::

## Question 3 : La figure tracée

::: methode
À chaque tour : avancer de $50$, puis tourner d'un quart de tour vers la droite.
:::

::: etape
| Tour | Position | Orientation |
|---|---|---|
| 1 | $(50\ ;\ 0)$ | $180$ |
| 2 | $(50\ ;\ {-50})$ | $-90$ |
| 3 | $(0\ ;\ {-50})$ | $0$ |
| 4 | $(0\ ;\ 0)$ | $90$ |
:::

[IMAGE_2]

::: resultat
$(50\ ;\ 0)$, $(50\ ;\ {-50})$, $(0\ ;\ {-50})$, $(0\ ;\ 0)$ : un carré de côté $50$.
:::

::: attention Erreur fréquente
Faire monter le lutin : ↻ tourne dans le sens des aiguilles d'une montre.
:::

## Question 4 : La longueur tracée

::: methode
Nombre de segments $\times$ longueur d'un segment.
:::

::: etape
$4 \times 50 = 200$.
:::

::: resultat
$200$ pas.
:::

::: attention Erreur fréquente
Compter les rotations comme des longueurs.
:::

## Question 5 : Sans boucle

::: methode
On recopie le contenu de la boucle autant de fois qu'elle tourne.
:::

::: etape
$2$ blocs par tour, $4$ tours : $2 \times 4 = 8$.
:::

::: resultat
$8$ blocs.
:::

::: attention Erreur fréquente
Répondre $4$ en oubliant les blocs « tourner ».
:::

## Question 6 : Sans le stylo

::: methode
Sans stylo, le lutin bouge sans laisser de trace.
:::

::: etape
Le lutin fait le même trajet, stylo relevé.
:::

::: resultat
Rien n'est tracé.
:::

::: attention Erreur fréquente
Croire que le lutin ne bouge plus.
:::

::: retenir
Une boucle évite de recopier des blocs ; le stylo doit être baissé pour tracer.
:::
"""

ETAPES[3110] = r"""
## Question 1 : Le premier déplacement

::: methode
« avancer » suit l'orientation ; ↺ tourne d'un quart de tour vers la gauche.
:::

::: etape
Vers la droite : $0 + 80 = 80$ ; après ↺, il regarde vers le haut.
:::

::: resultat
En $(80\ ;\ 0)$ ; il regarde vers le haut.
:::

::: attention Erreur fréquente
Confondre ↺ et ↻ : le lutin regarderait vers le bas.
:::

## Question 2 : Compléter les cases

::: methode
Côtés opposés de même longueur ; un quart de tour à chaque coin.
:::

::: etape
Après $80$ vient la largeur $40$ ; puis $80$ et $40$ ; chaque rotation vaut $90$.
:::

[IMAGE_2]

::: resultat
A $= 40$, B $= 90$, C $= 80$, D $= 40$.
:::

::: attention Erreur fréquente
Écrire $80$ deux fois de suite.
:::

## Question 3 : Les sommets

::: methode
On note la position après chaque « avancer ».
:::

::: etape
| Côté | Arrivée | Orientation |
|---|---|---|
| 1 | $(80\ ;\ 0)$ | $90$ |
| 2 | $(80\ ;\ 40)$ | $0$ |
| 3 | $(0\ ;\ 40)$ | $-90$ |
| 4 | $(0\ ;\ 0)$ | $180$ |
:::

[IMAGE_3]

::: resultat
$(0\ ;\ 0)$, $(80\ ;\ 0)$, $(80\ ;\ 40)$, $(0\ ;\ 40)$.
:::

::: attention Erreur fréquente
Oublier le point de départ.
:::

## Question 4 : Longueur et orientation finale

::: methode
On additionne les côtés ; on lit l'orientation du dernier tour.
:::

::: etape
$80 + 40 + 80 + 40 = 240$ ; dernier « avancer » vers le bas.
:::

::: resultat
$240$ pas ; vers le bas.
:::

::: attention Erreur fréquente
Compter seulement deux côtés.
:::

## Question 5 : Avec une boucle

::: methode
On répète la suite de blocs qui revient deux fois.
:::

::: etape
Les quatre blocs « 80, tourner, 40, tourner » reviennent $2$ fois.
:::

[IMAGE_4]

::: resultat
Répéter 2 fois : avancer de 80, tourner ↺ de 90, avancer de 40, tourner ↺ de 90.
:::

::: attention Erreur fréquente
Répéter $4$ fois : le rectangle serait parcouru deux fois.
:::

::: retenir
Pour un tracé, on suit position et orientation après chaque bloc.
:::
"""

ETAPES[3108] = r"""
## Question 1 : Avec le nombre 2

::: methode
On calcule d'abord le bloc le plus intérieur.
:::

::: etape
| | bloc intérieur | résultat |
|---|---|---|
| Léa | $2 \times 4 = 8$ | $8 + 3 = 11$ |
| Tom | $2 + 3 = 5$ | $4 \times 5 = 20$ |
:::

::: resultat
Léa : $11$ ; Tom : $20$.
:::

::: attention Erreur fréquente
Lire les blocs de gauche à droite sans regarder l'emboîtement.
:::

## Question 2 : Les calculs avec des parenthèses

::: methode
Le bloc intérieur devient une parenthèse.
:::

::: etape
Léa : $n \times 4$ d'abord ; Tom : $n + 3$ d'abord.
:::

::: resultat
Léa : $(n \times 4) + 3$ ; Tom : $4 \times (n + 3)$.
:::

::: attention Erreur fréquente
Oublier les parenthèses de Tom.
:::

## Question 3 : Le bon script

::: methode
On compare chaque calcul à la consigne : $\times 4$, puis $+ 3$.
:::

::: etape
Léa multiplie puis ajoute ; Tom ajoute avant de multiplier.
:::

[IMAGE_3]

::: resultat
Le script de Léa ; Tom doit calculer $(4 \times n) + 3$.
:::

::: attention Erreur fréquente
Croire que l'ordre des blocs n'a pas d'importance.
:::

## Question 4 : Toujours 9 de plus

::: methode
On développe le calcul de Tom et on le compare à celui de Léa.
:::

::: etape
$4(n + 3) = 4n + 12$, et $4n + 12 = (4n + 3) + 9$.
:::

::: resultat
$4(n + 3) = 4n + 12 = (4n + 3) + 9$.
:::

::: attention Erreur fréquente
Vérifier sur un seul nombre : un exemple ne prouve rien.
:::

## Question 5 : Le script à trous

::: methode
« ajouter $5$, puis multiplier par $2$ » : le $+ 5$ est à l'intérieur.
:::

::: etape
$(4 + 5) \times 2 = 18$.
:::

[IMAGE_4]

::: resultat
Le bloc « nombre + 5 » ; $18$.
:::

::: attention Erreur fréquente
Mettre « nombre ∗ 2 » à l'intérieur : on obtiendrait $13$.
:::

::: retenir
Un bloc emboîté joue le rôle d'une parenthèse : il est calculé en premier.
:::
"""

ETAPES[3117] = r"""
## Question 1 : Le script d'Inès

::: methode
On additionne les rotations, tour après tour.
:::

::: etape
| Tour | Rotation totale |
|---|---|
| 1 | $60^\circ$ |
| 2 | $120^\circ$ |
| 3 | $180^\circ$ |
:::

[IMAGE_3]

::: resultat
$60^\circ$, $120^\circ$, $180^\circ$ : le tracé n'est pas fermé.
:::

::: attention Erreur fréquente
Croire que l'angle intérieur suffit : le lutin tourne de l'angle extérieur.
:::

## Question 2 : L'angle de rotation

::: methode
Pour revenir dans la même direction, le lutin fait un tour complet.
:::

::: etape
$360 \div 3 = 120$.
:::

::: resultat
$360^\circ$ en tout ; $120^\circ$ à chaque coin.
:::

::: attention Erreur fréquente
Diviser $180$ par $3$.
:::

## Question 3 : Le script corrigé

::: methode
On remplace $60$ par $120$ dans « tourner ».
:::

::: etape
Trois côtés de $80$, trois rotations de $120^\circ$ : retour au départ.
:::

[IMAGE_4]

[IMAGE_5]

::: resultat
Tourner de $120$ degrés : triangle équilatéral de côté $80$.
:::

::: attention Erreur fréquente
Changer la longueur au lieu de l'angle.
:::

## Question 4 : L'hexagone régulier

::: methode
Six côtés : répéter $6$ fois, tourner de $360 \div 6$.
:::

::: etape
$360 \div 6 = 60$.
:::

[IMAGE_6]

::: resultat
A $= 6$, B $= 60$.
:::

::: attention Erreur fréquente
Écrire $120$, l'angle intérieur de l'hexagone.
:::

## Question 5 : La longueur tracée

::: methode
Nombre de côtés $\times$ longueur d'un côté.
:::

::: etape
$6 \times 50 = 300$.
:::

[IMAGE_7]

::: resultat
$300$ pas.
:::

::: attention Erreur fréquente
Multiplier par $5$ en oubliant le dernier côté.
:::

::: retenir
Polygone régulier à $n$ côtés : répéter $n$ fois, tourner de $360 \div n$.
:::
"""

ETAPES[3106] = r"""
## Question 1 : Avec l'âge 10

::: methode
On exécute les blocs dans l'ordre ; le « si » ne s'exécute que si la condition est vraie.
:::

::: etape
prix $= 9$, puis $10 < 12$ est vrai, donc prix $= 6$.
:::

::: resultat
$6$ €.
:::

::: attention Erreur fréquente
Garder le premier prix sans regarder la condition.
:::

## Question 2 : Avec l'âge 15

::: methode
On teste la condition « réponse < 12 ».
:::

::: etape
$15 < 12$ est faux : le prix reste $9$.
:::

::: resultat
$9$ €.
:::

::: attention Erreur fréquente
Exécuter le bloc du « si » même quand la condition est fausse.
:::

## Question 3 : Avec l'âge 12

::: methode
« < » est strict : $12$ n'est pas plus petit que $12$.
:::

::: etape
« 12 < 12 » est faux : le prix reste $9$.
:::

[IMAGE:tr3106_q3]

::: resultat
$9$ €, car la condition « 12 < 12 » est fausse.
:::

::: attention Erreur fréquente
Lire « < » comme « inférieur ou égal ».
:::

## Question 4 : Inclure les enfants de 12 ans

::: methode
Pour des âges entiers, « 12 ans ou moins » s'écrit « réponse < 13 ».
:::

::: etape
On change seulement $12$ en $13$.
:::

[IMAGE_2]

::: resultat
Condition « réponse < 13 ».
:::

::: attention Erreur fréquente
Écrire « réponse < 11 » : on exclurait encore plus d'enfants.
:::

## Question 5 : Le tarif à 7 €

::: methode
Un nouveau « si », placé avant « dire prix ».
:::

::: etape
Plus de $64$ ans : « réponse > 64 ».
:::

[IMAGE_3]

::: resultat
« si réponse > 64 alors mettre prix à 7 », avant « dire prix ».
:::

::: attention Erreur fréquente
Le placer après « dire prix » : le lutin aurait déjà parlé.
:::

## Question 6 : La famille

::: methode
On exécute le script pour chaque âge, puis on additionne.
:::

::: etape
| Âge | Prix |
|---|---|
| $8$ | $6$ |
| $12$ | $6$ |
| $40$ | $9$ |
| $70$ | $7$ |
:::

::: resultat
$6 + 6 + 9 + 7 = 28$ €.
:::

::: attention Erreur fréquente
Oublier le tarif à $7$ € pour la personne de $70$ ans.
:::

::: retenir
Les blocs d'un « si » ne s'exécutent que si la condition est vraie.
:::
"""

ETAPES[3114] = r"""
## Question 1 : Les événements

::: methode
Chaque script commence par son événement.
:::

::: etape
« quand le drapeau est cliqué » ; « quand la touche flèche haut est pressée ».
:::

::: resultat
Script 1 ; script 3.
:::

::: attention Erreur fréquente
Croire que tous les scripts démarrent avec le drapeau.
:::

## Question 2 : Le trajet

::: methode
Chaque flèche oriente le lutin, puis le fait avancer de $20$.
:::

::: etape
| Touche | Position |
|---|---|
| droite | $(20\ ;\ 0)$ |
| droite | $(40\ ;\ 0)$ |
| haut | $(40\ ;\ 20)$ |
| haut | $(40\ ;\ 40)$ |
| haut | $(40\ ;\ 60)$ |
| gauche | $(20\ ;\ 60)$ |
:::

[IMAGE_2]

::: resultat
$(20\ ;\ 0)$, $(40\ ;\ 0)$, $(40\ ;\ 20)$, $(40\ ;\ 40)$, $(40\ ;\ 60)$, $(20\ ;\ 60)$.
:::

::: attention Erreur fréquente
Tourner de $90$ au lieu de s'orienter : la flèche fixe la direction.
:::

## Question 3 : La longueur tracée

::: methode
Six déplacements de $20$ pas.
:::

::: etape
$6 \times 20 = 120$.
:::

::: resultat
$120$ pas.
:::

::: attention Erreur fréquente
Compter le clic sur le drapeau comme un déplacement.
:::

## Question 4 : Revenir au départ

::: methode
De $(20\ ;\ 60)$ : $20$ pas à gauche, $60$ pas vers le bas.
:::

::: etape
$20 \div 20 = 1$ appui à gauche ; $60 \div 20 = 3$ appuis en bas.
:::

[IMAGE:tr3114_q4]

::: resultat
Flèche gauche une fois et flèche bas trois fois.
:::

::: attention Erreur fréquente
Refaire tout le trajet à l'envers.
:::

## Question 5 : La touche espace

::: methode
Un nouvel événement « touche espace », puis le bloc de stylo.
:::

::: etape
Le bloc « relever le stylo » arrête le tracé.
:::

[IMAGE_3]

::: resultat
« quand la touche espace est pressée ; relever le stylo ».
:::

::: attention Erreur fréquente
Choisir « effacer tout » : il efface le dessin sans relever le stylo.
:::

::: retenir
Un événement (drapeau, touche) déclenche le script qui le suit.
:::
"""

ETAPES[3122] = r"""
## Question 1 : Le premier tour, pas à pas

::: methode
Après chaque bloc : position et orientation.
:::

::: etape
Avancer de $30$, tourner ↺ (haut), avancer de $20$, tourner ↻ (droite).
:::

::: resultat
$(30\ ;\ 0)$ droite ; $(30\ ;\ 0)$ haut ; $(30\ ;\ 20)$ haut ; $(30\ ;\ 20)$ droite.
:::

::: attention Erreur fréquente
Déplacer le lutin pendant une rotation.
:::

## Question 2 : Les quatre marches

::: methode
Chaque tour ajoute $30$ à l'abscisse et $20$ à l'ordonnée.
:::

::: etape
| Fin du tour | Position |
|---|---|
| 1 | $(30\ ;\ 20)$ |
| 2 | $(60\ ;\ 40)$ |
| 3 | $(90\ ;\ 60)$ |
| 4 | $(120\ ;\ 80)$ |
:::

[IMAGE_2]

::: resultat
$(30\ ;\ 20)$, $(60\ ;\ 40)$, $(90\ ;\ 60)$, $(120\ ;\ 80)$.
:::

::: attention Erreur fréquente
Oublier que chaque tour repart de la fin du précédent.
:::

## Question 3 : La longueur tracée

::: methode
$4$ tours de $30 + 20$ pas.
:::

::: etape
$4 \times (30 + 20) = 200$.
:::

::: resultat
$200$ pas.
:::

::: attention Erreur fréquente
Compter seulement les marches horizontales.
:::

## Question 4 : Un escalier plus haut

::: methode
Chaque marche monte de $20$ ; la scène s'arrête à $x = 240$ et $y = 180$.
:::

::: etape
$140 \div 20 = 7$ ; $240 \div 30 = 8$ et $180 \div 20 = 9$, donc au plus $8$.
:::

[IMAGE_3]

::: resultat
$7$ ; au plus $8$ marches.
:::

::: attention Erreur fréquente
Oublier de vérifier l'abscisse, qui limite avant l'ordonnée.
:::

## Question 5 : Toujours tourner à gauche

::: methode
Quatre quarts de tour vers la gauche ramènent au départ.
:::

::: etape
Un tour trace $30$, $20$, $30$, $20$ : un rectangle ; $4$ tours le parcourent deux fois.
:::

[IMAGE_4]

[IMAGE_5]

::: resultat
Un rectangle de $30$ sur $20$, parcouru deux fois.
:::

::: attention Erreur fréquente
Croire qu'on obtient un escalier vers le haut à gauche.
:::

::: retenir
Le sens de rotation (↻ ou ↺) change complètement le tracé.
:::
"""

ETAPES[3115] = r"""
## Question 1 : Tableau d'exécution

::: methode
Une colonne par tour : semaine augmente de $1$, tirelire de $15$.
:::

::: etape
| semaine | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ |
|---|---|---|---|---|---|---|---|---|---|
| tirelire | $30$ | $45$ | $60$ | $75$ | $90$ | $105$ | $120$ | $135$ | $150$ |
:::

::: resultat
tirelire : $45$, $60$, $75$, $90$, $105$, $120$, $135$, $150$.
:::

::: attention Erreur fréquente
Commencer à $0$ € : la tirelire contient déjà $30$ €.
:::

## Question 2 : Ce que dit le lutin

::: methode
On teste la condition avec la valeur finale, $150$.
:::

::: etape
« 150 > 150 » est faux : le message n'est pas dit.
:::

[IMAGE_2]

::: resultat
Il dit $150$ seulement, car la condition « 150 > 150 » est fausse ; condition « tirelire > 149 ».
:::

::: attention Erreur fréquente
Oublier le cas d'égalité.
:::

## Question 3 : L'expression

::: methode
$30$ au départ, $15$ de plus par semaine.
:::

::: etape
Après $n$ semaines : $n$ fois $15$ ajoutés à $30$.
:::

[IMAGE:tr3115_q3]

::: resultat
$30 + 15 \times n$.
:::

::: attention Erreur fréquente
Écrire $45 \times n$ en additionnant $30$ et $15$.
:::

## Question 4 : Le vélo à 200 €

::: methode
On cherche la plus petite semaine où la tirelire atteint $200$.
:::

::: etape
$30 + 15 \times 11 = 195$ ; $30 + 15 \times 12 = 210$.
:::

[IMAGE_3]

::: resultat
$12$ semaines ; répéter 12 fois et condition « tirelire > 199 ».
:::

::: attention Erreur fréquente
Calculer $200 \div 15$ sans tenir compte des $30$ € du départ.
:::

::: retenir
Une condition « > » est stricte : on vérifie toujours la valeur frontière.
:::
"""

ETAPES[3124] = r"""
## Question 1 : Les variables

::: methode
Une ligne par bloc ; on utilise la dernière valeur.
:::

::: etape
| Bloc | clôture |
|---|---|
| longueur + largeur | $12 + 8 = 20$ |
| clôture ∗ 2 | $20 \times 2 = 40$ |
:::

::: resultat
clôture $= 40$ ; le lutin dit $40$.
:::

::: attention Erreur fréquente
Calculer l'aire $12 \times 8 = 96$ au lieu du périmètre.
:::

## Question 2 : Le dessin à l'échelle

::: methode
$1$ m est représenté par $10$ pas : on multiplie par $10$.
:::

::: etape
$12 \times 10 = 120$ pas ; $8 \times 10 = 80$ pas.
:::

[IMAGE_3]

::: resultat
Échelle : 1 m pour $10$ pas ; sommets $(0\ ;\ 0)$, $(120\ ;\ 0)$, $(120\ ;\ 80)$, $(0\ ;\ 80)$.
:::

::: attention Erreur fréquente
Avancer de $12$ pas : le dessin serait minuscule.
:::

## Question 3 : Le budget

::: methode
prix $=$ clôture $\times 4$ ; message si le prix dépasse $150$.
:::

::: etape
$40 \times 4 = 160$ et $160 > 150$.
:::

[IMAGE_4]

::: resultat
A $= 4$, B $= 150$ ; « Budget dépassé ! » ($160$ €).
:::

::: attention Erreur fréquente
Comparer la clôture ($40$) au budget au lieu du prix.
:::

## Question 4 : Un potager de 15 m sur 3 m

::: methode
On refait le calcul avec $15$ et $3$.
:::

::: etape
$(15 + 3) \times 2 = 36$ ; $36 \times 4 = 144$, moins que $150$.
:::

::: resultat
$36$, sans message ($144$ €).
:::

::: attention Erreur fréquente
Croire qu'un potager plus long coûte forcément plus cher.
:::

::: retenir
Un même script donne des résultats différents selon les réponses tapées.
:::
"""

ALT = {
    "tr3104_q4": "Chaîne x, ×4, 4x, +6, 4x + 6 ; avec 5 : 5 × 4 + 6 = 26.",
    "tr3104_q5": "On remonte le programme : 50, −6, 44, ÷4, 11.",
    "tr3106_q3": "Droite des âges : la condition « réponse < 12 » est vraie avant 12 (6 €), fausse à partir de 12 (9 €).",
    "tr3114_q4": "Trajet du lutin jusqu'en (20 ; 60), puis retour en vert : une fois à gauche, trois fois en bas.",
    "tr3115_q3": "Points de la tirelire 30 + 15 × n de la semaine 0 à 12 ; la ligne des 200 € est dépassée à la semaine 12 (210 €).",
    "cours_carre_trace": "Carré de côté 50 tracé par le lutin avec une boucle « répéter 4 fois ».",
    "cours_si": "Script avec un bloc « si … alors » : les blocs intérieurs ne s'exécutent que si la condition est vraie.",
}
