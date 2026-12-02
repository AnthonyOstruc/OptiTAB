# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 141 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_141_origine : arcs des figures recalculés (sympy), rapporteurs, égalités écrites (≥ 40), mesures nommées
# $\widehat{…} = …$ comparées à la table VALEURS (≥ 40 ; n'écrire que des angles de la table), un seul résultat par
# question, pas de « complémentaire », « alterne », « correspondant », « brevet ».
SAUVEGARDE = "avant_transition_20261130"

ETAPES = {}

ETAPES[3482] = r"""
## Question 1 : Le sommet et les côtés de $\widehat{AOB}$

::: methode
La lettre du milieu est le sommet ; les côtés partent du sommet.
:::

::: etape
Dans $\widehat{AOB}$, la lettre du milieu est $O$ ; les côtés passent par $A$ et par $B$.
:::

[IMAGE:tr3482_q1_corrige]

::: resultat
Sommet $O$ ; côtés $[OA)$ et $[OB)$.
:::

::: attention Erreur fréquente
Prendre $A$, la première lettre, pour le sommet.
:::

## Question 2 : Pourquoi pas $\widehat{O}$ ?

::: methode
$\widehat{O}$ ne convient que s'il y a un seul angle de sommet $O$.
:::

::: etape
Ici, $\widehat{AOB}$, $\widehat{AOC}$, $\widehat{COD}$… ont tous le sommet $O$.
:::

::: resultat
Plusieurs angles ont le sommet $O$ : $\widehat{O}$ ne dit pas lequel.
:::

::: attention Erreur fréquente
Écrire $\widehat{O}$ par habitude, sans regarder la figure.
:::

## Question 3 : La nature de chaque angle

::: methode
Comparer chaque angle à l'angle droit $\widehat{AOC}$ et à l'angle plat $\widehat{AOE}$.
:::

::: etape
$[OB)$ est entre $[OA)$ et $[OC)$ ; $[OD)$ est entre $[OC)$ et $[OE)$.
:::

[IMAGE_2]

::: resultat
$\widehat{AOB}$ aigu, $\widehat{AOC}$ droit, $\widehat{AOD}$ obtus, $\widehat{AOE}$ plat, $\widehat{COD}$ aigu.
:::

::: attention Erreur fréquente
Dire que $\widehat{COD}$ est obtus parce que $D$ est à gauche.
:::

## Question 4 : Tourner autour de $O$

::: methode
Un tour complet vaut $360^\circ$.
:::

::: etape
$360 \div 4 = 90$ ; $360 \div 2 = 180$ : $\widehat{AOC} = 90^\circ$ et $\widehat{AOE} = 180^\circ$.
:::

[IMAGE:tr3482_q4_corrige]

::: resultat
Quart de tour : $90^\circ$ ; demi-tour : $180^\circ$ ; tour complet : $360^\circ$.
:::

::: attention Erreur fréquente
Confondre demi-tour et quart de tour.
:::

::: retenir
Droit : $90^\circ$ ; plat : $180^\circ$ ; plein : $360^\circ$.
:::
"""

ETAPES[3483] = r"""
## Question 1 : L'affirmation de Lucas

::: methode
Un angle ne dépend que de son ouverture.
:::

::: etape
$\widehat{D}$ a des côtés courts, mais il est plus ouvert que $\widehat{A}$.
:::

::: resultat
Non : la longueur des côtés ne compte pas.
:::

::: attention Erreur fréquente
Comparer la longueur des traits au lieu de l'ouverture.
:::

## Question 2 : Le calque de $\widehat{A}$ sur $\widehat{C}$

::: methode
Deux angles qui se superposent exactement sont égaux.
:::

::: etape
Le deuxième côté du calque tombe exactement sur celui de $\widehat{C}$.
:::

[IMAGE_2]

::: resultat
$\widehat{A} = \widehat{C}$.
:::

::: attention Erreur fréquente
Oublier de poser sommet sur sommet.
:::

## Question 3 : Le calque de $\widehat{A}$ sur $\widehat{B}$

::: methode
Si le côté du calque tombe à l'intérieur, l'angle du calque est plus petit.
:::

::: etape
Le deuxième côté du calque de $\widehat{A}$ est à l'intérieur de $\widehat{B}$.
:::

[IMAGE:tr3483_q3_corrige]

::: resultat
$\widehat{A} < \widehat{B}$.
:::

::: attention Erreur fréquente
Inverser le sens de la comparaison.
:::

## Question 4 : La nature des angles

::: methode
Le coin d'une feuille est un angle droit.
:::

::: etape
Dans le coin : plus petit qu'un angle droit. Hors du coin : plus grand.
:::

::: resultat
$\widehat{A}$, $\widehat{B}$, $\widehat{C}$ sont aigus ; $\widehat{D}$ est obtus.
:::

::: attention Erreur fréquente
Dire « droit » dès que l'angle est proche du coin.
:::

## Question 5 : Ranger les angles

::: methode
Regrouper les comparaisons des questions 2, 3 et 4.
:::

::: etape
$\widehat{A} = \widehat{C}$, $\widehat{A} < \widehat{B}$, et seul $\widehat{D}$ est obtus.
:::

[IMAGE:tr3483_q5_corrige]

::: resultat
$\widehat{A} = \widehat{C} < \widehat{B} < \widehat{D}$.
:::

::: attention Erreur fréquente
Ranger d'après la taille du dessin.
:::

::: retenir
On compare des angles par superposition : seule l'ouverture compte.
:::
"""

ETAPES[3485] = r"""
## Question 1 : Aigu ou obtus ?

::: methode
Comparer l'ouverture avec un angle droit.
:::

::: etape
$[Oy)$ est loin de la verticale, près de $[Ox)$ : l'angle est plus petit qu'un angle droit.
:::

::: resultat
L'angle $\widehat{xOy}$ est aigu.
:::

::: attention Erreur fréquente
Mesurer avant d'estimer.
:::

## Question 2 : Quelle graduation ?

::: methode
On lit la graduation dont le $0$ est sur le côté $[Ox)$.
:::

::: etape
$[Ox)$ part vers la droite, où se trouve le $0$ de la graduation extérieure.
:::

::: resultat
Graduation extérieure.
:::

::: attention Erreur fréquente
Prendre toujours la graduation intérieure.
:::

## Question 3 : Lire la mesure de $\widehat{xOy}$

::: methode
Suivre la graduation extérieure depuis $0$ jusqu'à $[Oy)$.
:::

::: etape
On lit $30$ ; l'angle est aigu, c'est cohérent : $\widehat{xOy} = 30^\circ$.
:::

[IMAGE_3]

::: resultat
$\widehat{xOy} = 30^\circ$.
:::

::: attention Erreur fréquente
Lire $150$ sur l'autre graduation.
:::

## Question 4 : Lire la mesure de $\widehat{uSv}$

::: methode
$[Su)$ est à gauche, sur le $0$ de la graduation intérieure.
:::

::: etape
On suit la graduation intérieure : $\widehat{uSv} = 180^\circ - 70^\circ = 110^\circ$.
:::

[IMAGE_4]

::: resultat
$\widehat{uSv} = 110^\circ$, lue sur la graduation intérieure.
:::

::: attention Erreur fréquente
Partir du $0$ qui n'est pas sur un côté de l'angle.
:::

## Question 5 : L'erreur de Malo

::: methode
Contrôler la lecture avec l'estimation.
:::

::: etape
$70$ est sur l'autre graduation, et $180 - 110 = 70$ ; or l'angle est obtus.
:::

[IMAGE:tr3485_q5_corrige]

::: resultat
Malo a lu l'autre graduation ; l'angle est obtus, donc $70^\circ$ est impossible.
:::

::: attention Erreur fréquente
Ne pas vérifier « aigu ou obtus » après la lecture.
:::

::: retenir
On lit la graduation qui part de $0$ sur un côté de l'angle.
:::
"""

ETAPES[3488] = r"""
## Question 1 : Aigu ou obtus ?

::: methode
Comparer chaque angle à un angle droit.
:::

::: etape
$\widehat{RST}$ et $\widehat{KLM}$ sont moins ouverts qu'un coin de feuille ; les deux autres le sont plus.
:::

::: resultat
$\widehat{RST}$ et $\widehat{KLM}$ sont aigus ; $\widehat{EFG}$ et $\widehat{UVW}$ sont obtus.
:::

::: attention Erreur fréquente
Juger d'après la longueur des côtés.
:::

## Question 2 : Associer les mesures

::: methode
Utiliser les repères $45^\circ$, $90^\circ$ et $135^\circ$.
:::

::: etape
$32 < 45 < 72 < 90 < 132 < 135 < 166$ : $\widehat{RST} = 32^\circ$, $\widehat{KLM} = 72^\circ$.
:::

[IMAGE_4]

::: resultat
$\widehat{RST} = 32^\circ$, $\widehat{KLM} = 72^\circ$, $\widehat{EFG} = 132^\circ$, $\widehat{UVW} = 166^\circ$.
:::

::: attention Erreur fréquente
Associer $166^\circ$ à un angle aigu.
:::

## Question 3 : Vérifier au rapporteur

::: methode
Lire la graduation qui part du $0$ du côté posé sur la ligne du zéro.
:::

::: etape
$\widehat{KLM} = 72^\circ$ sur la graduation extérieure ; $\widehat{EFG} = 180^\circ - 48^\circ = 132^\circ$ sur l'intérieure.
:::

[IMAGE_5]

[IMAGE_6]

::: resultat
$\widehat{KLM} = 72^\circ$ (graduation extérieure) et $\widehat{EFG} = 132^\circ$ (graduation intérieure).
:::

::: attention Erreur fréquente
Lire $48^\circ$ pour $\widehat{EFG}$.
:::

## Question 4 : Ranger les angles

::: methode
Comparer les mesures.
:::

::: etape
$32 < 72 < 132 < 166$.
:::

[IMAGE:tr3488_q4_corrige]

::: resultat
$\widehat{RST} < \widehat{KLM} < \widehat{EFG} < \widehat{UVW}$.
:::

::: attention Erreur fréquente
Ranger du plus grand au plus petit.
:::

::: retenir
Estimer d'abord avec $45^\circ$, $90^\circ$, $135^\circ$ : la mesure doit être cohérente.
:::
"""

ETAPES[3489] = r"""
## Question 1 : Construire $\widehat{xOy} = 50^\circ$

::: methode
Centre sur $O$, zéro sur $[Ox)$, croix sur la graduation qui part de ce zéro.
:::

::: etape
$[Ox)$ va vers la droite : croix à $50$ sur la graduation extérieure, puis tracer $[Oy)$.
:::

[IMAGE_2]

::: resultat
Centre sur $O$, zéro sur $[Ox)$, croix à $50$ sur la graduation extérieure, tracer $[Oy)$.
:::

::: attention Erreur fréquente
Placer le bord du rapporteur, et non son centre, sur $O$.
:::

## Question 2 : Construire $\widehat{ABC} = 130^\circ$

::: methode
Le sommet est $B$ : centre sur $B$, zéro sur $[BA)$.
:::

::: etape
$[BA)$ va vers la gauche : croix à $130$ sur la graduation intérieure ; l'angle est obtus.
:::

[IMAGE_3]

::: resultat
Centre sur $B$, zéro sur $[BA)$, croix à $130$ sur la graduation intérieure, tracer $[BC)$.
:::

::: attention Erreur fréquente
Mettre le centre sur $A$ au lieu du sommet $B$.
:::

## Question 3 : L'erreur de Chloé

::: methode
Contrôler la nature de l'angle construit.
:::

::: etape
$180^\circ - 130^\circ = 50^\circ$ : elle a lu l'autre graduation.
:::

[IMAGE_4]

::: resultat
Elle a lu la graduation extérieure ; un angle de $130^\circ$ devait être obtus.
:::

::: attention Erreur fréquente
Ne pas comparer le tracé à un angle droit.
:::

::: retenir
Construire : centre sur le sommet, zéro sur le côté tracé, croix, puis contrôle.
:::
"""

ETAPES[3491] = r"""
## Question 1 : La définition

::: methode
Bissectrice : deux angles adjacents de même mesure.
:::

::: etape
$[Oz)$ est entre $[Ox)$ et $[Oy)$ et les deux angles obtenus sont égaux.
:::

::: resultat
$[Oz)$ partage $\widehat{xOy}$ en deux angles adjacents de même mesure.
:::

::: attention Erreur fréquente
Dire seulement « au milieu », sans parler des mesures égales.
:::

## Question 2 : Les deux moitiés

::: methode
Chaque moitié mesure la moitié de l'angle.
:::

::: etape
$\widehat{xOz} = \widehat{zOy} = 134^\circ \div 2 = 67^\circ$ ; contrôle : $67 + 67 = 134$.
:::

::: resultat
$\widehat{xOz} = 67^\circ$ et $\widehat{zOy} = 67^\circ$.
:::

::: attention Erreur fréquente
Multiplier par $2$ au lieu de diviser.
:::

## Question 3 : Construction au rapporteur

::: methode
Centre sur $O$, zéro sur $[Ox)$, croix à la moitié.
:::

::: etape
Croix à $67$ sur la graduation qui part du zéro de $[Ox)$, puis tracer $[Oz)$.
:::

[IMAGE_2]

::: resultat
Centre sur $O$, zéro sur $[Ox)$, croix à $67$, tracer $[Oz)$.
:::

::: attention Erreur fréquente
Placer la croix à $67$ sur l'autre graduation : on trouve $113^\circ$.
:::

## Question 4 : Par pliage

::: methode
On plie pour amener un côté sur l'autre.
:::

::: etape
Le pli passe par $O$ et partage l'angle en deux moitiés superposées.
:::

[IMAGE:tr3491_q4_corrige]

::: resultat
Plier pour amener $[Ox)$ sur $[Oy)$ : le pli est la bissectrice, un axe de symétrie de l'angle.
:::

::: attention Erreur fréquente
Plier sans que le pli passe par le sommet.
:::

## Question 5 : La demi-droite de Tom

::: methode
Comparer les deux angles obtenus.
:::

::: etape
$\widehat{xOt} = 60^\circ$ et $\widehat{tOy} = 74^\circ$ : $60 + 74 = 134$, mais $60 \neq 74$.
:::

[IMAGE_3]

::: resultat
Non : les deux angles ne sont pas égaux, ce n'est pas la bissectrice.
:::

::: attention Erreur fréquente
Vérifier seulement que la somme fait $134^\circ$.
:::

::: retenir
Bissectrice : deux angles égaux, chacun la moitié de l'angle.
:::
"""

ETAPES[3494] = r"""
## Question 1 : Angles adjacents ?

::: methode
Adjacents : même sommet, un côté commun, de part et d'autre.
:::

::: etape
$\widehat{AOB}$ et $\widehat{BOC}$ ont le côté $[OB)$ et sont de part et d'autre ; $\widehat{AOB}$ est dans $\widehat{AOC}$.
:::

::: resultat
Oui pour $\widehat{AOB}$ et $\widehat{BOC}$ ; non pour $\widehat{AOB}$ et $\widehat{AOC}$, l'un est dans l'autre.
:::

::: attention Erreur fréquente
Oublier la condition « de part et d'autre ».
:::

## Question 2 : L'angle $\widehat{AOC}$

::: methode
Deux angles adjacents s'additionnent.
:::

::: etape
$\widehat{AOC} = 42^\circ + 63^\circ = 105^\circ$, entre $90^\circ$ et $180^\circ$.
:::

::: resultat
$\widehat{AOC} = 105^\circ$ : c'est un angle obtus.
:::

::: attention Erreur fréquente
Soustraire au lieu d'additionner.
:::

## Question 3 : L'angle $\widehat{COE}$

::: methode
$E$, $O$, $A$ alignés : $\widehat{AOE} = 180^\circ$.
:::

::: etape
$\widehat{COE} = 180^\circ - 105^\circ = 75^\circ$.
:::

[IMAGE_2]

::: resultat
$\widehat{COE} = 75^\circ$.
:::

::: attention Erreur fréquente
Retirer seulement $63^\circ$.
:::

## Question 4 : L'angle $\widehat{BOE}$, de deux façons

::: methode
Avec l'angle plat, ou en additionnant deux angles adjacents.
:::

::: etape
$\widehat{BOE} = 180^\circ - 42^\circ = 138^\circ$ ; $\widehat{BOE} = 63^\circ + 75^\circ = 138^\circ$.
:::

[IMAGE:tr3494_q4_corrige]

::: resultat
$\widehat{BOE} = 138^\circ$, par les deux calculs.
:::

::: attention Erreur fréquente
Ne faire qu'un calcul : le second sert de contrôle.
:::

## Question 5 : Le pliage de Léa

::: methode
Partager $180^\circ$ en $6$ angles égaux.
:::

::: etape
$180 \div 6 = 30$ ; $90 \div 30 = 3$.
:::

[IMAGE_3]

::: resultat
Chaque angle mesure $30^\circ$ ; $3$ petits angles forment un angle droit.
:::

::: attention Erreur fréquente
Partager $360^\circ$ : le demi-disque ne fait qu'un angle plat.
:::

::: retenir
Deux angles adjacents qui forment un angle plat sont supplémentaires : leur somme vaut $180^\circ$.
:::
"""

ETAPES[3497] = r"""
## Question 1 : L'angle opposé par le sommet

::: methode
Ses côtés prolongent ceux de $\widehat{AOC}$ ; même mesure.
:::

::: etape
$[OB)$ prolonge $[OA)$ et $[OD)$ prolonge $[OC)$ : $\widehat{BOD} = 48^\circ$.
:::

::: resultat
$\widehat{BOD}$, qui mesure $48^\circ$.
:::

::: attention Erreur fréquente
Choisir l'angle voisin $\widehat{COB}$.
:::

## Question 2 : Les angles $\widehat{COB}$ et $\widehat{AOD}$

::: methode
$A$, $O$, $B$ alignés : angles supplémentaires ; puis angles opposés.
:::

::: etape
$\widehat{COB} = 180^\circ - 48^\circ = 132^\circ$ ; $\widehat{AOD} = 132^\circ$, opposé à $\widehat{COB}$.
:::

[IMAGE_2]

::: resultat
$\widehat{COB} = 132^\circ$ et $\widehat{AOD} = 132^\circ$.
:::

::: attention Erreur fréquente
Prendre $\widehat{COB}$ pour l'opposé de $\widehat{AOC}$ et lui donner $48^\circ$.
:::

## Question 3 : Le tour complet

::: methode
Les quatre angles font le tour du point $O$.
:::

::: etape
$48 + 132 + 48 + 132 = 360$.
:::

::: resultat
$48^\circ + 132^\circ + 48^\circ + 132^\circ = 360^\circ$ : un angle plein.
:::

::: attention Erreur fréquente
Attendre $180^\circ$ au lieu de $360^\circ$.
:::

## Question 4 : Les deux bissectrices forment un angle plat

::: methode
Chaque bissectrice partage un angle de $48^\circ$ en deux.
:::

::: etape
$\widehat{COx} = 48^\circ \div 2 = 24^\circ$ et $\widehat{yOB} = 24^\circ$ ; $\widehat{xOy} = 24^\circ + 132^\circ + 24^\circ = 180^\circ$.
:::

[IMAGE_3]

::: resultat
$\widehat{xOy}$ est plat : $[Ox)$ et $[Oy)$ sont dans le prolongement l'une de l'autre.
:::

::: attention Erreur fréquente
Oublier l'angle de $132^\circ$ entre les deux bissectrices.
:::

## Question 5 : Quatre angles égaux

::: methode
Quatre angles égaux font un tour complet.
:::

::: etape
$360 \div 4 = 90$.
:::

[IMAGE:tr3497_q5_corrige]

::: resultat
Chaque angle mesure $90^\circ$ : les droites sont perpendiculaires.
:::

::: attention Erreur fréquente
Diviser $180^\circ$ par $4$.
:::

::: retenir
Angles opposés par le sommet : même mesure ; angles voisins : supplémentaires.
:::
"""

ETAPES[3500] = r"""
## Question 1 : Les rotations de la grande aiguille

::: methode
En $1$ heure, la grande aiguille fait un tour : $360^\circ$.
:::

::: etape
$360 \div 2 = 180$ ; $360 \div 4 = 90$ ; $360 \div 12 = 30$.
:::

[IMAGE:tr3500_q1_corrige]

::: resultat
$360^\circ$ (angle plein), $180^\circ$ (angle plat), $90^\circ$ (angle droit), $30^\circ$.
:::

::: attention Erreur fréquente
Compter $5$ minutes comme $5^\circ$.
:::

## Question 2 : À $3$ h, $6$ h et midi

::: methode
D'une heure à la suivante : $30^\circ$.
:::

::: etape
$3 \times 30 = 90$ ; $6 \times 30 = 180$ ; à midi, les aiguilles sont l'une sur l'autre.
:::

[IMAGE:tr3500_q2_corrige]

::: resultat
$3$ h : $90^\circ$, droit ; $6$ h : $180^\circ$, plat ; midi : $0^\circ$, nul.
:::

::: attention Erreur fréquente
Donner $360^\circ$ à midi.
:::

## Question 3 : À $4$ h

::: methode
Compter les intervalles d'une heure entre les aiguilles.
:::

::: etape
De $12$ à $4$ : $4$ intervalles, $4 \times 30 = 120$.
:::

::: resultat
$120^\circ$ : un angle obtus.
:::

::: attention Erreur fréquente
Compter $5$ intervalles en comptant aussi le $12$.
:::

## Question 4 : La bissectrice

::: methode
La bissectrice partage $120^\circ$ en deux angles de $60^\circ$.
:::

::: etape
De $12$ à $2$ : $2 \times 30 = 60$ ; de $2$ à $4$ : $2 \times 30 = 60$.
:::

[IMAGE_2]

::: resultat
$60^\circ$ de chaque côté du « $2$ » : c'est la bissectrice.
:::

::: attention Erreur fréquente
Choisir le « $3$ », qui donne $90^\circ$ et $30^\circ$.
:::

## Question 5 : Un angle de $150^\circ$

::: methode
$150^\circ$, c'est $5$ intervalles d'une heure.
:::

::: etape
$150 \div 30 = 5$ : $5$ h, et aussi $12 - 5 = 7$, soit $7$ h.
:::

[IMAGE_3]

::: resultat
À $5$ h et à $7$ h.
:::

::: attention Erreur fréquente
Oublier $7$ h, symétrique de $5$ h.
:::

::: retenir
Sur une horloge, l'écart d'une heure vaut $30^\circ$.
:::
"""

ETAPES[3502] = r"""
## Question 1 : Réaliser la figure

::: methode
Suivre le programme dans l'ordre, au rapporteur.
:::

::: etape
Croix à $64$ depuis $[Ox)$ pour $[Oz)$ ; croix à $58$ depuis $[Oy)$ pour $[Ot)$ ; croix à $32$ depuis $[Ox)$ pour $[Ou)$.
:::

[IMAGE_1]

::: resultat
$[Oz)$ avec une croix à $64$ ; $[Ot)$ avec une croix à $58$ à partir de $[Oy)$ ; $[Ou)$ avec une croix à $32$ à partir de $[Ox)$.
:::

::: attention Erreur fréquente
Mesurer $[Ot)$ depuis $[Ox)$.
:::

## Question 2 : L'angle $\widehat{zOy}$

::: methode
$x$, $O$, $y$ alignés : supplémentaire de $\widehat{xOz}$.
:::

::: etape
$\widehat{zOy} = 180^\circ - 64^\circ = 116^\circ$.
:::

::: resultat
$\widehat{zOy} = 116^\circ$ : un angle obtus.
:::

::: attention Erreur fréquente
Donner à $\widehat{zOy}$ la mesure $64^\circ$ de $\widehat{xOz}$.
:::

## Question 3 : Les angles $\widehat{zOt}$ et $\widehat{tOy}$

::: methode
$[Ot)$ est la bissectrice de $\widehat{zOy}$.
:::

::: etape
$\widehat{zOt} = \widehat{tOy} = 116^\circ \div 2 = 58^\circ$.
:::

::: resultat
$\widehat{zOt} = 58^\circ$ et $\widehat{tOy} = 58^\circ$.
:::

::: attention Erreur fréquente
Partager $180^\circ$ au lieu de $116^\circ$.
:::

## Question 4 : L'angle $\widehat{uOt}$

::: methode
Additionner les deux moitiés voisines.
:::

::: etape
$\widehat{uOz} = 64^\circ \div 2 = 32^\circ$ ; $\widehat{uOt} = 32^\circ + 58^\circ = 90^\circ$.
:::

[IMAGE_2]

::: resultat
Il semble droit ; $\widehat{uOt} = 90^\circ$ : c'est un angle droit.
:::

::: attention Erreur fréquente
Ajouter les angles entiers $64^\circ$ et $116^\circ$.
:::

## Question 5 : L'angle $\widehat{yOz'}$

::: methode
$\widehat{yOz'}$ et $\widehat{xOz}$ sont opposés par le sommet.
:::

::: etape
$[Oz')$ prolonge $[Oz)$ et $[Oy)$ prolonge $[Ox)$ : $\widehat{yOz'} = 64^\circ$.
:::

[IMAGE:tr3502_q5_corrige]

::: resultat
$\widehat{yOz'} = 64^\circ$, opposé par le sommet à $\widehat{xOz}$.
:::

::: attention Erreur fréquente
Calculer $180^\circ - 64^\circ$ : c'est l'angle voisin.
:::

::: retenir
Les bissectrices de deux angles supplémentaires forment un angle droit.
:::
"""

ALT = {
    "cours_reperes": "Repères pour estimer : rayons à 45°, 90° (angle droit), 135° et 180° ; un angle orange un peu plus ouvert que 45°, environ 50°.",
    "tr3482_q1_corrige": "L'angle AOB : le sommet O en orange, les côtés [OA) et [OB) en vert.",
    "tr3482_q4_corrige": "Trois rotations : quart de tour 90°, demi-tour 180°, tour complet 360°.",
    "tr3483_q3_corrige": "Le calque de l'angle A posé sur l'angle B : son deuxième côté, en pointillés orange, tombe à l'intérieur de B.",
    "tr3483_q5_corrige": "Les angles A (égal à C), B et D tracés à partir d'un même côté : A = C < B < D.",
    "tr3485_q5_corrige": "L'angle uSv de 110° comparé à un angle droit en pointillés : il est obtus, il ne peut pas mesurer 70°.",
    "tr3488_q4_corrige": "Les quatre angles tracés à partir d'un même côté : 32°, 72°, 132° et 166°.",
    "tr3491_q4_corrige": "Pliage de l'angle de 134° : le pli [Oz) amène [Ox) sur [Oy) ; deux angles de 67° codés égaux.",
    "tr3494_q4_corrige": "L'angle BOE de 138° en vert et l'angle AOB de 42° en orange, sur l'angle plat AOE.",
    "tr3497_q5_corrige": "Deux droites sécantes qui forment quatre angles droits : 360 ÷ 4 = 90.",
    "tr3500_q1_corrige": "Cadran : la grande aiguille tourne de 30° en 5 min, 90° en 15 min, 180° en 30 min, 360° en 1 h.",
    "tr3500_q2_corrige": "Trois horloges : 3 h (angle droit), 6 h (angle plat), midi (angle nul).",
    "tr3502_q5_corrige": "La droite (xy) et la droite (zz') : les angles xOz et yOz' opposés par le sommet mesurent 64°.",
}
