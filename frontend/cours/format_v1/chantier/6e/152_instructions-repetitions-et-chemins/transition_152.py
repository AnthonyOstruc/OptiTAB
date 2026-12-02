# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 152 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_152_origine : scripts exécutés (scratch.executer), chemins recalculés (marcher), blocs dessinés contrôlés.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3608: "tr3608_enonce"}

ETAPES = {}

ETAPES[3608] = r"""
## Question 1 : La phrase qui n'est pas une instruction

::: methode
Une instruction dit exactement quoi faire.
:::

::: etape
« Fais quelque chose de bon » ne dit ni quelle action ni avec quoi.
:::

::: resultat
La phrase c n'est pas une instruction précise.
:::

::: attention Erreur fréquente
Garder c parce qu'elle commence par un verbe.
:::

## Question 2 : L'ordre des instructions

::: methode
Ce qui est nécessaire vient avant : le pain et le pot ouvert avant d'étaler.
:::

::: etape
b, d, a, puis e pour refermer.
:::

[IMAGE_1]

::: resultat
b, d, a, e.
:::

::: attention Erreur fréquente
Étaler avant d'ouvrir le pot.
:::

## Question 3 : Échanger des instructions

::: methode
Tester chaque échange : la séquence reste-t-elle possible ?
:::

::: etape
d, b, a, e : possible. b, a, d, e : on étale avant d'ouvrir.
:::

[IMAGE:tr3608_q3_corrige]

::: resultat
On peut échanger b et d, pas a et d.
:::

::: attention Erreur fréquente
Croire que l'ordre ne compte jamais, ou toujours.
:::

## Question 4 : La séquence obtenue

::: methode
Compter les instructions gardées.
:::

::: etape
b, d, a, e.
:::

::: resultat
$4$ instructions ; première : prendre le pain ; dernière : refermer le pot.
:::

::: attention Erreur fréquente
Compter aussi la phrase c, écartée.
:::

## Question 5 : Ajouter le beurre

::: methode
Placer la nouvelle instruction là où elle est utile.
:::

::: etape
Le beurre se met sur le pain, avant la confiture.
:::

[IMAGE:tr3608_q5_corrige]

::: resultat
« Étaler le beurre sur le pain », entre b et a.
:::

::: attention Erreur fréquente
Le mettre après la confiture.
:::

::: retenir
Des instructions **précises**, dans un **ordre** qui fonctionne.
:::
"""

ETAPES[3611] = r"""
## Question 1 : Le mur

::: methode
Regarder la ligne du robot.
:::

::: etape
Un mur gris de $3$ cases barre la quatrième colonne, en partant du bas.
:::

::: resultat
Le robot doit passer au-dessus du mur.
:::

::: attention Erreur fréquente
Passer à travers une case grise.
:::

## Question 2 : Un programme

::: methode
Monter, traverser, redescendre.
:::

::: etape
$3\uparrow$, puis $6\rightarrow$, puis $2\downarrow$.
:::

[IMAGE_2]

::: resultat
$\uparrow\uparrow\uparrow\rightarrow\rightarrow\rightarrow\rightarrow\rightarrow\rightarrow\downarrow\downarrow$.
:::

::: attention Erreur fréquente
Ne monter que de $2$ : le robot heurte le haut du mur.
:::

## Question 3 : Le nombre d'instructions

::: methode
Compter les flèches de chaque sorte.
:::

::: etape
$3 + 6 + 2 = 11$.
:::

[IMAGE:tr3611_q3_corrige]

::: resultat
$11$ instructions ; version courte : $3\uparrow\ 6\rightarrow\ 2\downarrow$.
:::

::: attention Erreur fréquente
Compter $3$ instructions dans la version courte.
:::

## Question 4 : L'exécution à la main

::: methode
Suivre le chemin du doigt, flèche par flèche.
:::

::: etape
Les $6$ flèches $\rightarrow$ passent au-dessus des cases grises.
:::

::: resultat
Le robot arrive en A sans case grise.
:::

::: attention Erreur fréquente
Vérifier seulement l'arrivée.
:::

## Question 5 : Moins de $11$ ?

::: methode
Compter le minimum dans chaque direction.
:::

::: etape
$6$ vers la droite, $3$ pour monter, $2$ pour redescendre.
:::

::: resultat
Non : au moins $11$ instructions.
:::

::: attention Erreur fréquente
Oublier qu'il faut redescendre jusqu'à A.
:::

::: retenir
Tracer le chemin, le traduire en flèches, puis vérifier.
:::
"""

ETAPES[3609] = r"""
## Question 1 : Entrée et sortie

::: methode
L'entrée est la donnée fournie ; la sortie, le résultat affiché.
:::

::: etape
« demander » attend un nombre ; « dire r » affiche r.
:::

::: resultat
Entrée : le nombre tapé. Sortie : la valeur de r, dite par le lutin.
:::

::: attention Erreur fréquente
Prendre la question posée pour l'entrée.
:::

## Question 2 : Avec l'entrée $5$

::: methode
Suivre la valeur de r après chaque bloc.
:::

::: etape
r vaut $15$, puis $19$.
:::

[IMAGE:tr3609_q2_corrige]

::: resultat
Le lutin dit $19$.
:::

::: attention Erreur fréquente
Ajouter $4$ avant de multiplier.
:::

## Question 3 : Avec $0$ et $2{,}5$

::: methode
Même suivi de r.
:::

::: etape
$0$ : $0$, puis $4$. $2{,}5$ : $7{,}5$, puis $11{,}5$.
:::

[IMAGE:tr3609_q3_corrige]

::: resultat
$4$ et $11{,}5$.
:::

::: attention Erreur fréquente
Croire que $0 \times 3 + 4$ fait $0$.
:::

## Question 4 : En phrases

::: methode
Traduire chaque bloc.
:::

::: etape
Choisir un nombre ; $\times 3$ ; $+ 4$.
:::

::: resultat
« Choisir un nombre, le multiplier par $3$, puis ajouter $4$. »
:::

::: attention Erreur fréquente
Inverser les deux étapes.
:::

## Question 5 : Obtenir $31$

::: methode
Remonter : $- 4$, puis $\div 3$.
:::

::: etape
$31 - 4 = 27$ ; $27 \div 3 = 9$.
:::

[IMAGE_2]

::: resultat
Répondre $9$.
:::

::: attention Erreur fréquente
Diviser par $3$ avant d'enlever $4$.
:::

::: retenir
Entrée, calculs, sortie ; une variable change à chaque instruction qui la vise.
:::
"""

ETAPES[3613] = r"""
## Question 1 : Le point de départ

::: methode
« aller à » place le lutin ; « s'orienter à $90$ » le tourne vers la droite.
:::

::: etape
$(20 ; 40)$, regard vers la droite.
:::

[IMAGE:tr3613_q1_corrige]

::: resultat
Départ : $(20 ; 40)$, vers la droite.
:::

::: attention Erreur fréquente
Partir de $(0 ; 0)$.
:::

## Question 2 : La première avancée

::: methode
Vers la droite, seul $x$ change.
:::

::: etape
$20 + 60 = 80$.
:::

::: resultat
$(80 ; 40)$.
:::

::: attention Erreur fréquente
Changer $y$ au lieu de $x$.
:::

## Question 3 : Les deux virages

::: methode
Tourner change seulement la direction.
:::

::: etape
Vers le bas : $(80 ; 10)$. Vers la gauche : $(20 ; 10)$.
:::

::: resultat
Fin en $(20 ; 10)$, regard vers la gauche.
:::

::: attention Erreur fréquente
Croire que tourner fait avancer.
:::

## Question 4 : Le tracé et sa longueur

::: methode
Additionner les avancées.
:::

::: etape
$60 + 30 + 60$.
:::

[IMAGE_2]

::: resultat
$150$ pas ; un rectangle ouvert à gauche.
:::

::: attention Erreur fréquente
Compter les virages comme des longueurs.
:::

## Question 5 : Fermer le rectangle

::: methode
Regarder vers le haut, puis avancer de la hauteur.
:::

::: etape
Tourner de $90$ degrés à droite, avancer de $30$.
:::

[IMAGE:tr3613_q5_corrige]

::: resultat
Le côté orange ferme le rectangle.
:::

::: attention Erreur fréquente
Avancer de $60$ au lieu de $30$.
:::

::: retenir
Avancer change la position ; tourner change la direction.
:::
"""

ETAPES[3615] = r"""
## Question 1 : Les instructions répétées

::: methode
Lire ce qui est dans le bloc « répéter ».
:::

::: etape
« avancer de $50$ », « tourner de $90$ degrés ».
:::

::: resultat
Ces deux instructions, $4$ fois.
:::

::: attention Erreur fréquente
Croire que tout le programme est répété.
:::

## Question 2 : La figure tracée

::: methode
Quatre côtés égaux et quatre quarts de tour.
:::

::: etape
$4 \times 50 = 200$.
:::

[IMAGE_2]

::: resultat
Un carré de côté $50$ ; $200$ pas.
:::

::: attention Erreur fréquente
Répondre $50$ pour tout le tracé.
:::

## Question 3 : Sans répétition

::: methode
Écrire $4$ fois les $2$ instructions.
:::

::: etape
$2 \times 4 = 8$.
:::

[IMAGE:tr3615_q3_corrige]

::: resultat
$8$ instructions de mouvement.
:::

::: attention Erreur fréquente
Compter $2 + 4 = 6$.
:::

## Question 4 : La position finale

::: methode
Quatre quarts de tour font un tour complet.
:::

::: etape
Le lutin revient au départ.
:::

::: resultat
$(0 ; 0)$, orienté à $90$.
:::

::: attention Erreur fréquente
Croire qu'il regarde vers le haut.
:::

## Question 5 : Un rectangle

::: methode
Deux côtés différents, répétés $2$ fois.
:::

::: etape
Répéter $2$ fois : avancer $80$, tourner, avancer $40$, tourner.
:::

[IMAGE_3]

[IMAGE_4]

::: resultat
Un rectangle de $80$ sur $40$.
:::

::: attention Erreur fréquente
Répéter $4$ fois le bloc de $4$ instructions.
:::

::: retenir
« répéter » raccourcit et se modifie en changeant un nombre.
:::
"""

ETAPES[3616] = r"""
## Question 1 : Les côtés tracés

::: methode
Compter les segments du tracé.
:::

::: etape
Bas, droite, haut ; le côté gauche manque.
:::

::: resultat
$3$ côtés ; il en faut $4$.
:::

::: attention Erreur fréquente
Compter $4$ en ajoutant le côté imaginé.
:::

## Question 2 : L'exécution à la main

::: methode
Noter la position après chaque côté.
:::

::: etape
$(60 ; 20)$, $(60 ; 60)$, $(20 ; 60)$.
:::

[IMAGE:tr3616_q2_corrige]

::: resultat
Fin en $(20 ; 60)$, regard vers le bas.
:::

::: attention Erreur fréquente
Oublier le virage à la fin de chaque tour.
:::

## Question 3 : La correction

::: methode
Un carré : $4$ côtés, donc $4$ tours.
:::

::: etape
« répéter $3$ fois » devient « répéter $4$ fois ».
:::

[IMAGE_3]

::: resultat
Remplacer $3$ par $4$.
:::

::: attention Erreur fréquente
Changer la longueur $40$.
:::

## Question 4 : La proposition de Ninon

::: methode
Exécuter sa version, puis comparer la fin.
:::

::: etape
« avancer de $40$ » trace le côté gauche, sans virage final.
:::

[IMAGE:tr3616_q4_corrige]

::: resultat
Carré fermé, mais le lutin regarde vers le bas.
:::

::: attention Erreur fréquente
Juger seulement le dessin, pas la direction finale.
:::

## Question 5 : La situation finale corrigée

::: methode
Après $4$ quarts de tour : la direction de départ.
:::

::: etape
Retour au départ.
:::

::: resultat
$(20 ; 20)$, vers la droite.
:::

::: attention Erreur fréquente
Donner la position de la question 2.
:::

::: retenir
Déboguer : exécuter, comparer, changer **une** chose.
:::
"""

ETAPES[3612] = r"""
## Question 1 : Avant la répétition

::: methode
Lire le bloc « mettre x à ».
:::

::: etape
« mettre x à $0$ ».
:::

::: resultat
x vaut $0$.
:::

::: attention Erreur fréquente
Croire que x vaut déjà $5$.
:::

## Question 2 : Les tours

::: methode
Chaque tour ajoute $5$ à la valeur précédente.
:::

::: etape
$5$, $10$, $15$, $20$, $25$, $30$.
:::

[IMAGE_2]

::: resultat
x vaut $30$ après $6$ tours.
:::

::: attention Erreur fréquente
Repartir de $0$ à chaque tour.
:::

## Question 3 : Ce que dit le lutin

::: methode
Lire x à la fin.
:::

::: etape
$6$ fois $5$ ajoutés à $0$.
:::

::: resultat
$30$ : le programme calcule $6 \times 5$.
:::

::: attention Erreur fréquente
Dire $5$, la valeur ajoutée.
:::

## Question 4 : Calculer $7 \times 4$

::: methode
Changer les deux nombres.
:::

::: etape
Répéter $7$ fois : ajouter $4$ à x.
:::

[IMAGE:tr3612_q4_corrige]

::: resultat
Le lutin dit $28$.
:::

::: attention Erreur fréquente
Ne changer que le nombre de tours : $35$.
:::

## Question 5 : La $20$e valeur

::: methode
Au tour $n$, x vaut $5 \times n$.
:::

::: etape
$5 \times 20 = 100$.
:::

[IMAGE:tr3612_q5_corrige]

::: resultat
$100$.
:::

::: attention Erreur fréquente
Répondre $25$ en ajoutant $5$ à $20$.
:::

::: retenir
Une variable **accumule** : chaque tour part de la valeur précédente.
:::
"""

ETAPES[3617] = r"""
## Question 1 : Le premier tour

::: methode
Noter position et direction après chaque instruction.
:::

::: etape
$(20 ; 0)$, vers le haut, $(20 ; 20)$, de nouveau vers la droite.
:::

[IMAGE:tr3617_q1_corrige]

::: resultat
$(20 ; 20)$, vers la droite.
:::

::: attention Erreur fréquente
Oublier le second virage, vers la droite.
:::

## Question 2 : Après les $4$ tours

::: methode
Chaque tour ajoute $20$ à $x$ et à $y$.
:::

::: etape
$(20 ; 20)$, $(40 ; 40)$, $(60 ; 60)$, $(80 ; 80)$.
:::

[IMAGE_2]

::: resultat
Un escalier de $4$ marches ; arrivée en $(80 ; 80)$.
:::

::: attention Erreur fréquente
Tourner deux fois à gauche.
:::

## Question 3 : La longueur du tracé

::: methode
Deux segments de $20$ par tour.
:::

::: etape
$4 \times 2 \times 20$.
:::

::: resultat
$160$ pas.
:::

::: attention Erreur fréquente
Compter un seul segment par tour : $80$.
:::

## Question 4 : Six marches

::: methode
Une marche $=$ un tour.
:::

::: etape
« répéter $6$ fois ».
:::

[IMAGE:tr3617_q4_corrige]

::: resultat
$6$ marches ; arrivée en $(120 ; 120)$.
:::

::: attention Erreur fréquente
Changer la longueur des pas.
:::

## Question 5 : Marches de $30$ de haut

::: methode
Le 1er « avancer » donne la largeur, le 2e la hauteur.
:::

::: etape
Le second devient « avancer de $30$ ».
:::

[IMAGE:tr3617_q5_corrige]

::: resultat
Largeur $20$, hauteur $30$ ; arrivée en $(80 ; 120)$.
:::

::: attention Erreur fréquente
Modifier le premier « avancer ».
:::

::: retenir
Chaque tour doit remettre le lutin dans **la même direction**.
:::
"""

ETAPES[3623] = r"""
## Question 1 : Sans obstacle

::: methode
$3$ instructions par tour, $4$ tours.
:::

::: etape
$4 \times 3 = 12$ : $8$ à droite, $4$ en haut.
:::

[IMAGE:tr3623_q1_corrige]

::: resultat
$12$ instructions ; arrivée sur A.
:::

::: attention Erreur fréquente
Compter $4 + 3 = 7$.
:::

## Question 2 : Le programme de Sami

::: methode
Suivre le robot case par case.
:::

::: etape
Au 3e tour, la deuxième flèche $\rightarrow$ tombe sur une case grise.
:::

[IMAGE_2]

::: resultat
Oui : le programme ne convient pas.
:::

::: attention Erreur fréquente
Vérifier seulement l'arrivée.
:::

## Question 3 : Un autre programme

::: methode
Changer l'ordre des flèches dans le bloc.
:::

::: etape
« répéter $4$ fois : $\rightarrow\ \uparrow\ \rightarrow$ ».
:::

::: resultat
Ce programme convient.
:::

::: attention Erreur fréquente
Changer le nombre de flèches : on n'arrive plus en A.
:::

## Question 4 : La vérification

::: methode
Exécuter case par case.
:::

::: etape
Au 3e tour, le robot passe au-dessus de la case grise.
:::

[IMAGE_3]

::: resultat
Arrivée en A sans obstacle.
:::

::: attention Erreur fréquente
Ne vérifier que le premier tour.
:::

## Question 5 : Sans répétition

::: methode
Écrire $4$ fois les $3$ flèches.
:::

::: etape
$\rightarrow\uparrow\rightarrow$ quatre fois.
:::

[IMAGE:tr3623_q5_corrige]

::: resultat
$12$ instructions.
:::

::: attention Erreur fréquente
Additionner : $4 + 3 = 7$.
:::

::: retenir
L'**ordre** dans la répétition change le chemin, pas l'arrivée.
:::
"""

ETAPES[3628] = r"""
## Question 1 : La répétition intérieure

::: methode
Exécuter le bloc intérieur seul.
:::

::: etape
$4$ côtés de $30$, $4$ quarts de tour.
:::

[IMAGE:tr3628_q1_corrige]

::: resultat
Un carré de côté $30$ ; retour au départ, vers la droite.
:::

::: attention Erreur fréquente
Croire que le lutin finit en haut du carré.
:::

## Question 2 : « avancer de $40$ pas »

::: methode
Elle est après le bloc intérieur.
:::

::: etape
Le lutin avance de $40$ vers la droite.
:::

::: resultat
Il se place au départ du carré suivant.
:::

::: attention Erreur fréquente
La répéter $4$ fois avec les côtés.
:::

## Question 3 : Le nombre de carrés

::: methode
Un carré par tour extérieur.
:::

::: etape
Départs en $x = 0$, $40$, $80$ ; puis $x = 120$.
:::

[IMAGE_2]

::: resultat
$3$ carrés ; arrivée en $(120 ; 0)$.
:::

::: attention Erreur fréquente
Compter $4$ carrés.
:::

## Question 4 : Les instructions exécutées

::: methode
$4$ fois par tour, $3$ tours.
:::

::: etape
$3 \times 4 = 12$ ; $3 \times (4 \times 30 + 40) = 480$.
:::

::: resultat
$12$ fois ; $480$ pas.
:::

::: attention Erreur fréquente
Compter $3 + 4 = 7$.
:::

## Question 5 : Cinq carrés de côté $20$

::: methode
Garder un écart de $10$ entre les carrés.
:::

::: etape
Répéter $5$ fois : (répéter $4$ fois : avancer $20$, tourner), avancer $30$.
:::

[IMAGE:tr3628_q5_corrige]

::: resultat
Cinq carrés ; arrivée en $(150 ; 0)$.
:::

::: attention Erreur fréquente
Avancer de $20$ seulement : carrés collés.
:::

::: retenir
La répétition intérieure s'exécute **en entier** à chaque tour extérieur.
:::
"""

ALT = {
    "cours_orientation": "Orientations du lutin : 90 vers la droite, 0 vers le haut, −90 vers la gauche, 180 vers le bas.",
    "cours_repere": "Repère de la scène : le point (60 ; 40), à 60 vers la droite et 40 vers le haut.",
    "cours_variable": "La variable x vaut 0, puis 5, 10, 15 : chaque « ajouter 5 à x » augmente sa valeur.",
    "cours_compter": "Répéter 4 fois avancer et tourner : 4 tours de 2 instructions, 8 instructions exécutées.",
    "tr3608_enonce": "Les cinq phrases de Lina, dans le désordre, sur des cartes a à e.",
    "tr3608_q3_corrige": "d, b, a, e : possible ; b, a, d, e : impossible, on étale avant d'ouvrir le pot.",
    "tr3608_q5_corrige": "Séquence : prendre le pain, étaler le beurre (nouvelle), ouvrir le pot, étaler la confiture, refermer le pot.",
    "tr3611_q3_corrige": "3 flèches vers le haut, 6 vers la droite, 2 vers le bas : 11 instructions.",
    "tr3609_q2_corrige": "Entrée 5 : r vaut 15, puis 19 ; le lutin dit 19.",
    "tr3609_q3_corrige": "Entrée 0 : 0 puis 4. Entrée 2,5 : 7,5 puis 11,5.",
    "tr3613_q1_corrige": "Le lutin au point (20 ; 40), tourné vers la droite.",
    "tr3613_q5_corrige": "Le rectangle fermé : le côté ajouté, en orange, monte de (20 ; 10) à (20 ; 40).",
    "tr3615_q3_corrige": "Le programme sans répétition : quatre fois avancer de 50 et tourner de 90 degrés.",
    "tr3616_q2_corrige": "Tracé de Tom avec les positions (60 ; 20), (60 ; 60), (20 ; 60) ; le lutin finit tourné vers le bas.",
    "tr3616_q4_corrige": "Proposition de Ninon : le côté gauche ajouté en orange ferme le carré, mais le lutin regarde vers le bas.",
    "tr3612_q4_corrige": "Programme modifié : mettre x à 0, répéter 7 fois ajouter 4 à x, dire x.",
    "tr3612_q5_corrige": "x vaut 5 au tour 1, 10 au tour 2, 15 au tour 3… et 100 au tour 20.",
    "tr3617_q1_corrige": "Premier tour : une marche, de (0 ; 0) à (20 ; 20), le lutin de nouveau tourné vers la droite.",
    "tr3617_q4_corrige": "Escalier de 6 marches de 20, arrivée en (120 ; 120).",
    "tr3617_q5_corrige": "Escalier de 4 marches de 20 de large et 30 de haut, arrivée en (80 ; 120).",
    "tr3623_q1_corrige": "Sans obstacle, le programme de Sami mène de D à A en escalier : 8 cases à droite et 4 en haut.",
    "tr3623_q5_corrige": "Le programme écrit sans répétition : quatre fois flèche droite, haut, droite ; 12 instructions.",
    "tr3628_q1_corrige": "La répétition intérieure trace un carré de côté 30 ; le lutin revient en (0 ; 0), tourné vers la droite.",
    "tr3628_q5_corrige": "Cinq carrés de côté 20 séparés de 10 pas ; le lutin finit en (150 ; 0).",
}
