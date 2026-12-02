# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 151 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_151_origine : barres, balances, motifs et périodes recalculés ; ni « brevet » ni « équation ».
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3335: "tr3335_enonce", 3336: "tr3336_enonce", 3337: "tr3337_enonce", 3341: "tr3341_enonce",
          3349: "tr3349_enonce"}

ETAPES = {}

ETAPES[3335] = r"""
## Question 1 : La quantité inconnue

::: methode
Chercher ce que l'on ne connaît pas.
:::

::: etape
On connaît le total ($29$) et les billes à côté ($5$), pas une boîte.
:::

::: resultat
L'inconnue : le nombre de billes d'une boîte, une barre « boîte ».
:::

::: attention Erreur fréquente
Prendre le total $29$ pour l'inconnue.
:::

## Question 2 : Le schéma en barres

::: methode
Trois barres égales, une barre « $5$ », une accolade.
:::

::: etape
Trois « boîte » et « $5$ » : $29$ en tout.
:::

[IMAGE_1]

::: resultat
Trois boîtes et $5$ billes font $29$ billes.
:::

::: attention Erreur fréquente
Dessiner des boîtes de longueurs différentes.
:::

## Question 3 : Les trois boîtes réunies

::: methode
Enlever d'abord les billes qui ne sont dans aucune boîte.
:::

::: etape
$29 - 5 = 24$.
:::

[IMAGE:tr3335_q3_corrige]

::: resultat
$24$ billes dans les trois boîtes.
:::

::: attention Erreur fréquente
Diviser $29$ par $3$ tout de suite.
:::

## Question 4 : Une boîte

::: methode
Partager $24$ entre $3$ boîtes.
:::

::: etape
$24 \div 3 = 8$.
:::

[IMAGE:tr3335_q4_corrige]

::: resultat
$8$ billes par boîte.
:::

::: attention Erreur fréquente
Partager $24$ en $4$, en comptant les billes à côté comme une boîte.
:::

## Question 5 : Vérification et $4$ boîtes

::: methode
Reprendre l'énoncé avec $8$, puis changer le nombre de boîtes.
:::

::: etape
$3 \times 8 + 5 = 29$. Puis $4 \times 8 + 5 = 37$.
:::

[IMAGE:tr3335_q5_corrige]

::: resultat
Vérifié ; avec $4$ boîtes : $37$ billes.
:::

::: attention Erreur fréquente
Oublier les $5$ billes à côté : $32$.
:::

::: retenir
On **enlève** le connu, on **partage**, on **vérifie**.
:::
"""

ETAPES[3336] = r"""
## Question 1 : Qui a le plus ?

::: methode
« $3$ fois plus » : Léo a trois fois la quantité de Nina.
:::

::: etape
Nina : une part ; Léo : trois parts.
:::

::: resultat
Léo ; la collection de Nina est une barre.
:::

::: attention Erreur fréquente
Croire que Nina en a $3$ de moins.
:::

## Question 2 : Le schéma

::: methode
Une barre pour Nina, trois pour Léo, une accolade.
:::

::: etape
Quatre barres égales valent $48$.
:::

[IMAGE_1]

::: resultat
$4$ barres égales pour $48$ cartes.
:::

::: attention Erreur fréquente
Dessiner pour Léo une barre « $3$ ».
:::

## Question 3 : Le nombre de parts

::: methode
Compter toutes les barres.
:::

::: etape
$3 + 1 = 4$ parts.
:::

::: resultat
On partage $48$ en $4$ parts.
:::

::: attention Erreur fréquente
Oublier la part de Nina et partager en $3$.
:::

## Question 4 : Les cartes de chacun

::: methode
Une part, puis trois parts.
:::

::: etape
$48 \div 4 = 12$ ; $3 \times 12 = 36$.
:::

[IMAGE:tr3336_q4_corrige]

::: resultat
Nina $12$ cartes, Léo $36$.
:::

::: attention Erreur fréquente
Donner $12$ à Léo et $36$ à Nina.
:::

## Question 5 : Autant chacun

::: methode
Vérifier, puis chercher la moitié du total.
:::

::: etape
$12 + 36 = 48$. Moitié : $24$ ; $36 - 24 = 12$.
:::

[IMAGE:tr3336_q5_corrige]

::: resultat
Léo donne $12$ cartes à Nina.
:::

::: attention Erreur fréquente
Donner tout l'écart, $24$ cartes.
:::

::: retenir
« $k$ fois plus » : $k + 1$ parts en tout.
:::
"""

ETAPES[3337] = r"""
## Question 1 : Le schéma

::: methode
Les Loups : une barre ; les Aigles : la même barre et l'écart.
:::

::: etape
Deux barres « petit » et la barre $14$ font $50$.
:::

[IMAGE_1]

::: resultat
Les Aigles ont le plus de points.
:::

::: attention Erreur fréquente
Dessiner deux barres sans écart.
:::

## Question 2 : Le sens de $50 - 14$

::: methode
Enlever l'écart du schéma.
:::

::: etape
Il reste deux barres égales.
:::

[IMAGE:tr3337_q2_corrige]

::: resultat
$36$, deux fois les points des Loups.
:::

::: attention Erreur fréquente
Croire que $36$ est le score des Aigles.
:::

## Question 3 : Les Loups

::: methode
Partager $36$ en deux.
:::

::: etape
$36 \div 2 = 18$.
:::

::: resultat
$18$ points.
:::

::: attention Erreur fréquente
Partager $50$ directement : $25$ et $25$.
:::

## Question 4 : Les Aigles

::: methode
Ajouter l'écart.
:::

::: etape
$18 + 14 = 32$.
:::

[IMAGE:tr3337_q4_corrige]

::: resultat
$32$ points.
:::

::: attention Erreur fréquente
Soustraire l'écart : $4$.
:::

## Question 5 : La vérification

::: methode
Vérifier la somme et l'écart.
:::

::: etape
$18 + 32 = 50$ ; $32 - 18 = 14$.
:::

::: resultat
Les deux conditions sont respectées.
:::

::: attention Erreur fréquente
Ne vérifier que la somme.
:::

::: retenir
Petite $=$ (somme $-$ écart) $\div 2$ ; grande $=$ petite $+$ écart.
:::
"""

ETAPES[3338] = r"""
## Question 1 : Les deux plateaux

::: methode
Compter sacs et masses de chaque côté.
:::

::: etape
Gauche : $2$ sacs et $3$ kg. Droite : $1$ sac et $7$ kg.
:::

::: resultat
Les deux plateaux ont la même masse.
:::

::: attention Erreur fréquente
Oublier le sac du plateau de droite.
:::

## Question 2 : Un sac de moins de chaque côté

::: methode
Enlever la même chose des deux côtés.
:::

::: etape
Gauche : $1$ sac et $3$ kg. Droite : $7$ kg.
:::

[IMAGE_2]

::: resultat
Toujours en équilibre.
:::

::: attention Erreur fréquente
Enlever un sac d'un seul côté.
:::

## Question 3 : Trois kilos de moins

::: methode
Enlever encore la même masse des deux côtés.
:::

::: etape
$7 - 3 = 4$.
:::

[IMAGE:tr3338_q3_corrige]

::: resultat
$1$ sac contre $4$ kg.
:::

::: attention Erreur fréquente
Enlever $3$ kg à gauche seulement.
:::

## Question 4 : La masse d'un sac

::: methode
En équilibre : même masse des deux côtés.
:::

::: etape
Un sac pèse autant que $4$ kg.
:::

::: resultat
$4$ kg.
:::

::: attention Erreur fréquente
Répondre $7$ kg en lisant trop vite.
:::

## Question 5 : La vérification

::: methode
Calculer chaque plateau de départ.
:::

::: etape
$2 \times 4 + 3 = 11$ ; $4 + 7 = 11$.
:::

[IMAGE:tr3338_q5_corrige]

::: resultat
$11$ kg de chaque côté : équilibre.
:::

::: attention Erreur fréquente
Ne vérifier qu'un plateau.
:::

::: retenir
Une égalité est une balance : **la même chose des deux côtés**.
:::
"""

ETAPES[3339] = r"""
## Question 1 : Les premières étapes

::: methode
Compter verticales et horizontales.
:::

::: etape
$4$ ; $3 + 4 = 7$ ; $4 + 6 = 10$.
:::

::: resultat
| Carrés | $1$ | $2$ | $3$ |
|---|---|---|---|
| Allumettes | $4$ | $7$ | $10$ |
:::

::: attention Erreur fréquente
Compter deux fois l'allumette partagée.
:::

## Question 2 : L'augmentation

::: methode
Calculer l'écart, puis l'expliquer sur le dessin.
:::

::: etape
$+3$ : le côté gauche du nouveau carré est déjà posé.
:::

[IMAGE_2]

::: resultat
$+3$ allumettes par carré.
:::

::: attention Erreur fréquente
Penser qu'un carré de plus coûte $4$ allumettes.
:::

## Question 3 : La règle

::: methode
Partie fixe : la première allumette ; puis $3$ par carré.
:::

::: etape
$1 + 3 \times n$.
:::

::: resultat
$3 \times n + 1$ ; contrôle : $4$, $7$, $10$.
:::

::: attention Erreur fréquente
Écrire $4 \times n$.
:::

## Question 4 : $10$ et $50$ carrés

::: methode
Appliquer la règle.
:::

::: etape
$3 \times 10 + 1 = 31$ ; $3 \times 50 + 1 = 151$.
:::

[IMAGE:tr3339_q4_corrige]

::: resultat
$31$ et $151$ allumettes.
:::

::: attention Erreur fréquente
Oublier le $+1$ : $30$.
:::

## Question 5 : Avec $61$ allumettes

::: methode
Remonter la règle.
:::

::: etape
$61 - 1 = 60$ ; $60 \div 3 = 20$.
:::

[IMAGE:tr3339_q5_corrige]

::: resultat
$20$ carrés ; $3 \times 20 + 1 = 61$.
:::

::: attention Erreur fréquente
Diviser $61$ par $3$ sans enlever $1$.
:::

::: retenir
Séparer le **fixe** et ce qui **se répète**, puis vérifier.
:::
"""

ETAPES[3340] = r"""
## Question 1 : Le tableau

::: methode
Compter les chaises sur chaque dessin.
:::

::: etape
$4$ ; $6$ ; $8$.
:::

::: resultat
| Tables | $1$ | $2$ | $3$ |
|---|---|---|---|
| Chaises | $4$ | $6$ | $8$ |
:::

::: attention Erreur fréquente
Mettre des chaises entre deux tables collées.
:::

## Question 2 : Pourquoi $2$ de plus

::: methode
Regarder ce qu'apporte une table.
:::

::: etape
Une chaise devant, une derrière ; celles des bouts se déplacent.
:::

[IMAGE_2]

::: resultat
$+2$ chaises par table.
:::

::: attention Erreur fréquente
Penser qu'une table apporte $4$ chaises.
:::

## Question 3 : La règle

::: methode
$2$ par table, plus $2$ aux bouts.
:::

::: etape
$n + n + 2$.
:::

::: resultat
$2 \times n + 2$ ; contrôle : $4$, $6$, $8$.
:::

::: attention Erreur fréquente
Oublier les $2$ chaises des bouts.
:::

## Question 4 : $12$ tables

::: methode
Appliquer la règle.
:::

::: etape
$2 \times 12 + 2 = 26$.
:::

[IMAGE:tr3340_q4_corrige]

::: resultat
$26$ chaises.
:::

::: attention Erreur fréquente
$4 \times 12 = 48$.
:::

## Question 5 : $40$ personnes

::: methode
Remonter : $- 2$, puis $\div 2$.
:::

::: etape
$40 - 2 = 38$ ; $38 \div 2 = 19$.
:::

[IMAGE:tr3340_q5_corrige]

::: resultat
$19$ tables.
:::

::: attention Erreur fréquente
$40 \div 2 = 20$ tables, donc $42$ chaises.
:::

::: retenir
Une règle se lit dans les deux sens.
:::
"""

ETAPES[3341] = r"""
## Question 1 : L'inconnue de départ

::: methode
Chercher la quantité qui sert à décrire les autres.
:::

::: etape
Le 2e et le 3e sont décrits à partir du 1er.
:::

::: resultat
La part du premier frère.
:::

::: attention Erreur fréquente
Partir du troisième : il faudrait des demi-barres.
:::

## Question 2 : Le schéma

::: methode
Une barre « 1er », réutilisée pour les autres.
:::

::: etape
1er : une barre. 2e : une barre et $5$. 3e : deux barres.
:::

[IMAGE_1]

::: resultat
$4$ barres « 1er » et $5$ € font $46$ €.
:::

::: attention Erreur fréquente
Une seule barre pour le 3e.
:::

## Question 3 : Les barres « premier »

::: methode
Enlever d'abord les $5$ €.
:::

::: etape
$46 - 5 = 41$.
:::

::: resultat
$4$ barres valent $41$ €.
:::

::: attention Erreur fréquente
Compter $3$ barres au lieu de $4$.
:::

## Question 4 : Les trois parts

::: methode
Partager en $4$, puis calculer.
:::

::: etape
$41 \div 4 = 10{,}25$ ; $+ 5$ ; $\times 2$.
:::

[IMAGE:tr3341_q4_corrige]

::: resultat
$10{,}25$ € ; $15{,}25$ € ; $20{,}50$ €.
:::

::: attention Erreur fréquente
Arrêter la division à $10{,}2$.
:::

## Question 5 : Vérification et comparaison

::: methode
Vérifier le total, puis comparer.
:::

::: etape
Total : $46$. Les deux premiers : $25{,}50$ €.
:::

[IMAGE:tr3341_q5_corrige]

::: resultat
Non : $20{,}50 < 25{,}50$.
:::

::: attention Erreur fréquente
Croire que « le double » est forcément la plus grosse part de toutes réunies.
:::

::: retenir
Choisir la barre qui décrit toutes les autres.
:::
"""

ETAPES[3349] = r"""
## Question 1 : Les deux lignes

::: methode
Une barre par paquet, une barre pour les crayons seuls.
:::

::: etape
Inès : $5$ paquets et $4$. Frère : $2$ paquets et $25$.
:::

[IMAGE_1]

::: resultat
Deux lignes de même longueur.
:::

::: attention Erreur fréquente
Dessiner des paquets de longueurs différentes.
:::

## Question 2 : Ce que l'on peut enlever

::: methode
Comme une balance : la même chose des deux côtés.
:::

::: etape
$2$ paquets de chaque ligne.
:::

[IMAGE:tr3349_q2_corrige]

::: resultat
$3$ paquets et $4$ crayons contre $25$ crayons.
:::

::: attention Erreur fréquente
Enlever $2$ paquets chez Inès seulement.
:::

## Question 3 : Trois paquets

::: methode
Enlever les $4$ crayons des deux côtés.
:::

::: etape
$25 - 4 = 21$.
:::

::: resultat
$3$ paquets $= 21$ crayons.
:::

::: attention Erreur fréquente
Ajouter $4$ au lieu de l'enlever.
:::

## Question 4 : Un paquet

::: methode
Partager en $3$.
:::

::: etape
$21 \div 3 = 7$.
:::

::: resultat
$7$ crayons.
:::

::: attention Erreur fréquente
Partager $25$ en $5$.
:::

## Question 5 : Le total de chacun

::: methode
Remplacer chaque paquet par $7$.
:::

::: etape
$5 \times 7 + 4 = 39$ ; $2 \times 7 + 25 = 39$.
:::

[IMAGE:tr3349_q5_corrige]

::: resultat
$39$ crayons chacun.
:::

::: attention Erreur fréquente
Ne calculer qu'un des deux totaux.
:::

::: retenir
Enlever les mêmes inconnues, puis les mêmes quantités connues.
:::
"""

ETAPES[3354] = r"""
## Question 1 : Le tableau

::: methode
Ligne du dessus, ligne du dessous, puis les deux bouts.
:::

::: etape
$3 + 3 + 2$ ; $4 + 4 + 2$ ; $5 + 5 + 2$.
:::

::: resultat
| Gris | $1$ | $2$ | $3$ |
|---|---|---|---|
| Blancs | $8$ | $10$ | $12$ |
:::

::: attention Erreur fréquente
Oublier les carreaux des coins.
:::

## Question 2 : L'augmentation

::: methode
Ce qu'apporte un carreau gris de plus.
:::

::: etape
Un blanc au-dessus, un au-dessous.
:::

[IMAGE_2]

::: resultat
$+2$ par carreau gris.
:::

::: attention Erreur fréquente
Ajouter aussi des carreaux aux bouts.
:::

## Question 3 : La règle

::: methode
Partie fixe et partie qui grandit.
:::

::: etape
$(n + 2) + (n + 2) + 2$.
:::

::: resultat
$2 \times n + 6$ ; contrôle : $8$, $10$, $12$.
:::

::: attention Erreur fréquente
Trouver $2 \times n + 2$ sans les coins.
:::

## Question 4 : $20$ gris, $40$ blancs

::: methode
Appliquer la règle, puis la remonter.
:::

::: etape
$2 \times 20 + 6 = 46$. Puis $40 - 6 = 34$ ; $34 \div 2 = 17$.
:::

[IMAGE:tr3354_q4_corrige]

::: resultat
$46$ blancs ; $17$ gris.
:::

::: attention Erreur fréquente
Diviser $40$ par $2$ sans enlever $6$.
:::

## Question 5 : Exactement $51$ ?

::: methode
Regarder les nombres que la règle peut donner.
:::

::: etape
$2 \times n + 6$ est toujours pair ; $51$ est impair.
:::

[IMAGE:tr3354_q5_corrige]

::: resultat
Non : $51 - 6 = 45$, et $45 \div 2 = 22{,}5$.
:::

::: attention Erreur fréquente
Répondre « $22{,}5$ carreaux gris ».
:::

::: retenir
Une règle peut **prouver** qu'un nombre est impossible.
:::
"""

ETAPES[3351] = r"""
## Question 1 : La période et la $12$e perle

::: methode
Diviser le rang par la longueur du groupe ; lire le reste.
:::

::: etape
Groupe de $5$. $12 = 5 \times 2 + 2$.
:::

[IMAGE:tr3351_q1_corrige]

::: resultat
$5$ perles ; la $12$e est rouge.
:::

::: attention Erreur fréquente
Compter les couleurs (deux) au lieu des perles.
:::

## Question 2 : Les $47$e et $50$e perles

::: methode
Même division par $5$.
:::

::: etape
$47 = 5 \times 9 + 2$ ; $50 = 5 \times 10 + 0$.
:::

[IMAGE_2]

::: resultat
$47$e rouge ; $50$e bleue.
:::

::: attention Erreur fréquente
Reste $0$ : croire que c'est la première du groupe.
:::

## Question 3 : Les perles bleues

::: methode
Compter les groupes complets.
:::

::: etape
$50 \div 5 = 10$ groupes de $3$ bleues.
:::

::: resultat
$30$ perles bleues.
:::

::: attention Erreur fréquente
Diviser $50$ par $2$ couleurs.
:::

## Question 4 : $24$ perles rouges

::: methode
D'abord le nombre de groupes.
:::

::: etape
$24 \div 2 = 12$ ; $12 \times 5 = 60$.
:::

::: resultat
$60$ perles.
:::

::: attention Erreur fréquente
$24 \times 5 = 120$.
:::

## Question 5 : $18$ bleues de plus

::: methode
Chaque groupe : une bleue de plus que de rouges.
:::

::: etape
Écart $18$ : $18$ groupes ; $54 - 36 = 18$.
:::

[IMAGE:tr3351_q5_corrige]

::: resultat
$18$ groupes, $90$ perles.
:::

::: attention Erreur fréquente
Répondre $18$ perles.
:::

::: retenir
Période, division, **reste** ; puis raisonner groupe par groupe.
:::
"""

ALT = {
    "cours_fois_plus": "Tom : quatre parts ; Zoé : une part ; 5 parts = 35 billes, une part vaut 7.",
    "cours_de_ou_fois": "4 de plus : la barre de Zoé suivie d'une petite barre 4 ; 4 fois plus : quatre barres comme celle de Zoé.",
    "cours_balance_etapes": "3 sacs et 1 kg = 1 sac et 9 kg ; moins 1 sac ; moins 1 kg : 2 sacs = 8 kg ; divisé par 2 : 1 sac = 4 kg.",
    "cours_triangles": "Frise de triangles en allumettes : 3, 5 puis 7 allumettes ; 2 de plus par triangle.",
    "cours_croix_regle": "Croix de l'étape 3 : un carré central orange et quatre bras verts de 3 carrés ; 1 + 4 × 3 = 13.",
    "tr3335_enonce": "Trois boîtes fermées au contenu inconnu et 5 billes à côté : 29 billes en tout.",
    "tr3336_enonce": "Paquets de cartes de Léo et de Nina ; Léo a 3 fois plus que Nina ; ensemble 48 cartes.",
    "tr3337_enonce": "Aigles et Loups, points inconnus ; ensemble 50 points ; les Aigles ont 14 points de plus.",
    "tr3341_enonce": "Trois enveloppes, 1er, 2e, 3e ; 46 € à partager ; le 2e reçoit 5 € de plus que le 1er, le 3e le double du 1er.",
    "tr3349_enonce": "Inès : 5 paquets et 4 crayons ; son frère : 2 paquets et 25 crayons ; autant de crayons chacun.",
    "tr3335_q3_corrige": "29 billes : 24 dans les boîtes et 5 à côté ; 29 − 5 = 24.",
    "tr3335_q4_corrige": "Trois boîtes de 8 billes : 24 ÷ 3 = 8.",
    "tr3335_q5_corrige": "Quatre barres de 8 et une barre de 5 : 4 × 8 + 5 = 37.",
    "tr3336_q4_corrige": "48 cartes en 4 paquets de 12 : un pour Nina, trois pour Léo, soit 36.",
    "tr3336_q5_corrige": "Léo 36 et Nina 12 : Léo donne les 12 cartes en pointillés, chacun en a 24.",
    "tr3337_q2_corrige": "Aigles : une barre et l'écart 14 en pointillés ; Loups : une barre ; sans l'écart, deux barres égales, 36.",
    "tr3337_q4_corrige": "Loups 18 ; Aigles 18 + 14 = 32 ; ensemble 50.",
    "tr3338_q3_corrige": "Balance en équilibre : un sac d'un côté, 4 masses de 1 kg de l'autre.",
    "tr3338_q5_corrige": "Plateau de gauche 4 + 4 + 3 = 11 kg ; plateau de droite 4 + 7 = 11 kg.",
    "tr3339_q4_corrige": "Rangée de 10 carrés d'allumettes : 11 verticales et 20 horizontales, 31.",
    "tr3339_q5_corrige": "On remonte : 61 − 1 = 60, puis 60 ÷ 3 = 20 carrés.",
    "tr3340_q4_corrige": "12 tables alignées : 12 chaises de chaque côté et 2 aux bouts, 26.",
    "tr3340_q5_corrige": "On remonte : 40 − 2 = 38, puis 38 ÷ 2 = 19 tables.",
    "tr3341_q4_corrige": "Les trois parts à l'échelle : 10,25 €, 15,25 € et 20,50 €.",
    "tr3341_q5_corrige": "1er et 2e réunis : 25,50 € ; 3e : 20,50 €.",
    "tr3349_q2_corrige": "Les 2 premiers paquets de chaque ligne en pointillés : il reste 3 paquets et 4 crayons contre 25 crayons.",
    "tr3349_q5_corrige": "Inès : cinq paquets de 7 et 4 crayons, 39 ; son frère : deux paquets de 7 et 25 crayons, 39.",
    "tr3354_q4_corrige": "On remonte : 40 − 6 = 34, puis 34 ÷ 2 = 17 carreaux gris.",
    "tr3354_q5_corrige": "12 carreaux blancs en 6 paires ; 51 laisserait un carreau seul : 2 × n + 6 est toujours pair.",
    "tr3351_q1_corrige": "Les 12 premières perles en groupes de 5 ; la 12e, entourée, est la 2e de son groupe, rouge.",
    "tr3351_q5_corrige": "Chaque groupe de 2 rouges et 3 bleues donne une bleue de plus ; écart 18 : 18 groupes, 90 perles.",
}
