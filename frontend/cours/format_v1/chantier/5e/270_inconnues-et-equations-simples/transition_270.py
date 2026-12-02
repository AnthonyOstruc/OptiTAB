# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 270 (30/11) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES). verif_270_origine interdit les carrés de x et les racines (notions de 4e).
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {2897: "en2897", 2902: "en2902"}

ETAPES = {}

ETAPES[2897] = r"""
## Question 1 : Les nombres 6 et 24 dans $x + 9 = 15$

::: methode
On remplace $x$ par le nombre, puis on compare les deux membres.
:::

::: etape
$6 + 9 = 15$ ; $24 + 9 = 33$.
:::

[IMAGE:tr2897_q1]

::: resultat
$6$ est solution ; $24$ ne l'est pas ($33 \neq 15$).
:::

::: attention Erreur fréquente
Comparer $24$ à $15$ sans calculer le membre de gauche.
:::

## Question 2 : La solution de $7x = 28$ parmi 3, 4 et 5

::: methode
On teste chaque nombre : $7x$ signifie $7 \times x$.
:::

::: etape
$7 \times 3 = 21$ ; $7 \times 4 = 28$ ; $7 \times 5 = 35$.
:::

[IMAGE:tr2897_q2]

::: resultat
La solution est $4$.
:::

::: attention Erreur fréquente
Lire $7x$ comme « $7$ suivi de $x$ » : $74$.
:::

## Question 3 : Le nombre 2,5 dans $4x - 1 = 9$

::: methode
On calcule le membre de gauche avec les priorités.
:::

::: etape
$4 \times 2{,}5 = 10$, puis $10 - 1 = 9$.
:::

::: resultat
$4 \times 2{,}5 - 1 = 9$ : $2{,}5$ est solution.
:::

::: attention Erreur fréquente
Soustraire avant de multiplier : $4 \times 1{,}5$.
:::

## Question 4 : L'équation $3x + 4 = 5x - 2$

::: methode
On calcule séparément chaque membre pour chaque valeur.
:::

::: etape
$x = 2$ : $10$ et $8$. $x = 3$ : $13$ et $13$.
:::

[IMAGE_1]

::: resultat
a) $10 \neq 8$ : $2$ n'est pas solution. b) $13 = 13$ : $3$ est solution.
:::

::: attention Erreur fréquente
Remplacer $x$ dans un seul membre.
:::

## Question 5 : L'affirmation de Lucas

::: methode
On teste $0$ dans chaque équation.
:::

::: etape
$6 \times 0 = 0$ ; mais $0 + 6 = 6$, pas $0$.
:::

[IMAGE:tr2897_q5]

::: resultat
Vrai pour $6x = 0$ ; faux pour $x + 6 = 0$, dont la solution est $-6$.
:::

::: attention Erreur fréquente
Croire que $0$ est solution de toute équation où figure un $0$.
:::

::: retenir
Un nombre est solution si l'égalité devient vraie quand on remplace la lettre par ce nombre.
:::
"""

ETAPES[2896] = r"""
## Question 1 : La balance A

::: methode
On enlève la même masse sur les deux plateaux.
:::

::: etape
$x + 8 = 23$ ; on enlève $8$ g : $23 - 8 = 15$.
:::

[IMAGE_3]

::: resultat
$x + 8 = 23$, donc $x = 15$ g. Vérification : $15 + 8 = 23$.
:::

::: attention Erreur fréquente
Ajouter $8$ au lieu de l'enlever : $31$.
:::

## Question 2 : La balance B

::: methode
Même méthode : on enlève $4{,}5$ g de chaque côté.
:::

::: etape
$12 - 4{,}5 = 7{,}5$.
:::

[IMAGE_4]

::: resultat
$x + 4{,}5 = 12$, donc $x = 7{,}5$ g. Vérification : $7{,}5 + 4{,}5 = 12$.
:::

::: attention Erreur fréquente
Poser mal la soustraction décimale : $12 - 4{,}5$ n'est pas $8{,}5$.
:::

## Question 3 : Trois additions à trou

::: methode
$x + b = c$ donne $x = c - b$.
:::

::: etape
a) $41 - 13 = 28$ ; b) $2 - 0{,}7 = 1{,}3$ ; c) $50 - 27 = 23$.
:::

[IMAGE:tr2896_q3]

::: resultat
a) $x = 28$ ; b) $x = 1{,}3$ ; c) $x = 23$.
:::

::: attention Erreur fréquente
Additionner les deux nombres : $41 + 13$.
:::

## Question 4 : L'équation $x + 11 = 4$

::: methode
Même règle : $x = 4 - 11$ ; on vérifie sur la droite graduée.
:::

::: etape
$4 - 11 = -7$ et $-7 + 11 = 4$.
:::

[IMAGE:tr2896_q4]

::: resultat
$x = -7$ ; non, une masse ne peut pas être négative.
:::

::: attention Erreur fréquente
Calculer $11 - 4 = 7$ et oublier le signe.
:::

## Question 5 : L'équation $x - 8 = 15$

::: methode
Pour défaire une soustraction, on ajoute.
:::

::: etape
$x = 15 + 8$ ; vérification : $23 - 8 = 15$.
:::

::: resultat
$x = 23$.
:::

::: attention Erreur fréquente
Soustraire encore : $15 - 8 = 7$.
:::

::: retenir
$x + b = c$ donne $x = c - b$ ; $x - b = c$ donne $x = c + b$.
:::
"""

ETAPES[2898] = r"""
## Question 1 : La balance

::: methode
Quatre boîtes pèsent $18$ g : une boîte pèse le quart.
:::

::: etape
$4x = 18$ ; $18 \div 4 = 4{,}5$.
:::

[IMAGE_2]

::: resultat
$4x = 18$, donc $x = 4{,}5$ g. Vérification : $4 \times 4{,}5 = 18$.
:::

::: attention Erreur fréquente
Soustraire $4$ : $18 - 4 = 14$.
:::

## Question 2 : Quatre multiplications à trou

::: methode
$ax = c$ donne $x = c \div a$.
:::

::: etape
a) $42 \div 6$ ; b) $13 \div 5$ ; c) $6 \div 8$ ; d) $3 \div 7$ ne s'arrête pas.
:::

[IMAGE:tr2898_q2]

::: resultat
a) $7$ ; b) $2{,}6$ ; c) $0{,}75$ ; d) $\frac{3}{7}$.
:::

::: attention Erreur fréquente
Écrire $\frac{7}{3}$ au d) : le nombre partagé ($3$) va au numérateur.
:::

## Question 3 : Trois divisions à trou

::: methode
$\frac{x}{a} = c$ donne $x = c \times a$.
:::

::: etape
a) $1 \times 6$ ; b) $2{,}4 \times 5$ ; c) $0{,}7 \times 10$.
:::

[IMAGE:tr2898_q3]

::: resultat
a) $6$ ; b) $12$ ; c) $7$.
:::

::: attention Erreur fréquente
Diviser au lieu de multiplier : $2{,}4 \div 5$.
:::

## Question 4 : Les cas avec zéro

::: methode
On utilise les mêmes règles.
:::

::: etape
$9x = 0$ : $x = 0 \div 9 = 0$. $\frac{x}{7} = 0$ : $x = 0 \times 7 = 0$.
:::

::: resultat
Les deux solutions sont égales à $0$.
:::

::: attention Erreur fréquente
Croire qu'il n'y a pas de solution quand le résultat est $0$.
:::

## Question 5 : L'erreur de Tom

::: methode
On vérifie la réponse de Tom dans l'équation.
:::

::: etape
$3 \times 9 = 27$, pas $12$ ; $3x$ est un produit : on divise.
:::

::: resultat
$3 \times 9 = 27 \neq 12$ ; la solution est $x = 12 \div 3 = 4$.
:::

::: attention Erreur fréquente
Soustraire au lieu de diviser.
:::

::: retenir
$ax = c$ donne $x = c \div a$ ; $\frac{x}{a} = c$ donne $x = c \times a$.
:::
"""

ETAPES[2903] = r"""
## Question 1 : Additions et soustractions à trou

::: methode
$x + b = c$ donne $x = c - b$ ; $x - b = c$ donne $x = c + b$.
:::

::: etape
a) $5 - 2{,}75$ ; b) $0{,}5 - 1{,}8$ ; c) $-3 - 7$ ; d) $-1 + 4{,}5$.
:::

[IMAGE:tr2903_q1]

::: resultat
a) $2{,}25$ ; b) $-1{,}3$ ; c) $-10$ ; d) $3{,}5$.
:::

::: attention Erreur fréquente
Oublier le signe $-$ d'une solution négative.
:::

## Question 2 : Diviser par un décimal

::: methode
$ax = c$ donne $x = c \div a$ ; on vérifie en multipliant.
:::

::: etape
a) $10 \div 2{,}5 = 4$ ; b) $3 \div 0{,}4 = 7{,}5$ ; c) $0{,}6 \div 1{,}2 = 0{,}5$.
:::

::: resultat
a) $4$ ; b) $7{,}5$ ; c) $0{,}5$.
:::

::: attention Erreur fréquente
Diviser dans le mauvais sens : $1{,}2 \div 0{,}6 = 2$.
:::

## Question 3 : Avec des fractions

::: methode
On soustrait avec un dénominateur commun ; $3x = 7$ donne $\frac{7}{3}$.
:::

::: etape
a) $1 - \frac{2}{5} = \frac{3}{5}$ ; b) $\frac{10}{12} - \frac{3}{12} = \frac{7}{12}$.
:::

[IMAGE:tr2903_q3]

::: resultat
a) $\frac{3}{5}$ ; b) $\frac{7}{12}$ ; c) $\frac{7}{3}$.
:::

::: attention Erreur fréquente
Soustraire numérateurs et dénominateurs : $\frac{5 - 1}{6 - 4}$.
:::

## Question 4 : Encadrer la solution de $3x = 7$

::: methode
On essaie des entiers jusqu'à dépasser $7$.
:::

::: etape
$3 \times 2 = 6 < 7$ et $3 \times 3 = 9 > 7$.
:::

[IMAGE:tr2903_q4]

::: resultat
La solution est entre $2$ et $3$ ; $\frac{7}{3} \approx 2{,}33$.
:::

::: attention Erreur fréquente
Arrondir $\frac{7}{3}$ à $2{,}3$ au lieu de $2{,}33$ au centième.
:::

::: retenir
Une solution peut être décimale, négative ou en fraction : on la vérifie toujours.
:::
"""

ETAPES[2901] = r"""
## Question 1 : La randonnée

::: methode
Distance faite + distance restante = distance totale.
:::

::: etape
$7{,}8 + d = 12{,}5$ ; $12{,}5 - 7{,}8 = 4{,}7$.
:::

[IMAGE_3]

::: resultat
$7{,}8 + d = 12{,}5$ ; il reste $4{,}7$ km.
:::

::: attention Erreur fréquente
Additionner $12{,}5 + 7{,}8$.
:::

## Question 2 : Le ruban

::: methode
$8$ morceaux égaux font $18$ m : on divise par $8$.
:::

::: etape
$8\ell = 18$ ; $18 \div 8 = 2{,}25$.
:::

[IMAGE_4]

::: resultat
$8\ell = 18$ ; chaque morceau mesure $2{,}25$ m.
:::

::: attention Erreur fréquente
Diviser $8$ par $18$.
:::

## Question 3 : Les stylos

::: methode
$5$ stylos coûtent $7{,}50$ € : un stylo coûte le cinquième.
:::

::: etape
$5p = 7{,}50$ ; $7{,}50 \div 5 = 1{,}50$.
:::

[IMAGE:tr2901_q3]

::: resultat
$5p = 7{,}50$ ; un stylo coûte $1{,}50$ €.
:::

::: attention Erreur fréquente
Écrire $p + 5 = 7{,}50$ : on achète $5$ stylos, on ne paie pas $5$ € de plus.
:::

## Question 4 : La température

::: methode
Température du matin + $9$ = température de midi.
:::

::: etape
$t + 9 = 4$ ; $4 - 9 = -5$.
:::

[IMAGE:tr2901_q4]

::: resultat
$t + 9 = 4$ ; il faisait $-5$ °C.
:::

::: attention Erreur fréquente
Répondre $5$ °C en oubliant le signe.
:::

## Question 5 : Le partage entre quatre amis

::: methode
La somme partagée en $4$ donne la part : $\frac{s}{4}$.
:::

::: etape
$\frac{s}{4} = 12{,}50$ ; $s = 12{,}50 \times 4 = 50$.
:::

::: resultat
$\frac{s}{4} = 12{,}50$ ; la somme est de $50$ €.
:::

::: attention Erreur fréquente
Choisir $4s = 12{,}50$ : $s$ est la somme entière, pas une part.
:::

::: retenir
Pour mettre en équation : nommer l'inconnue avec son unité, traduire, résoudre, vérifier, conclure.
:::
"""

ETAPES[2908] = r"""
## Question 1 : Ana

::: methode
On teste la réponse dans l'équation de départ.
:::

::: etape
$56 + 15 = 71$, pas $41$ : il fallait soustraire.
:::

[IMAGE_1]

::: resultat
$56 + 15 = 71 \neq 41$ ; la solution est $41 - 15 = 26$.
:::

::: attention Erreur fréquente
Ajouter au lieu de soustraire.
:::

## Question 2 : Bilal

::: methode
Une solution n'est pas forcément entière.
:::

::: etape
$33 \div 6 = 5{,}5$ ; vérification : $6 \times 5{,}5 = 33$.
:::

[IMAGE:tr2908_q2]

::: resultat
Faux : $x = 33 \div 6 = 5{,}5$.
:::

::: attention Erreur fréquente
Chercher seulement dans les tables de multiplication.
:::

## Question 3 : Chloé

::: methode
Le nombre partagé ($3$) va au numérateur.
:::

::: etape
$5 \times \frac{5}{3}$ ne fait pas $3$ ; $3 \div 5 = 0{,}6$.
:::

[IMAGE_2]

::: resultat
Faux : $x = \frac{3}{5} = 0{,}6$.
:::

::: attention Erreur fréquente
Inverser la fraction.
:::

## Question 4 : Dylan

::: methode
$\frac{x}{a} = c$ donne $x = c \times a$.
:::

::: etape
$0{,}75 \div 4 = 0{,}1875$, pas $3$ ; $3 \times 4 = 12$.
:::

[IMAGE_3]

::: resultat
$0{,}75 \div 4 \neq 3$ ; la solution est $12$.
:::

::: attention Erreur fréquente
Diviser au lieu de multiplier.
:::

## Question 5 : Emma

::: methode
Une solution peut être négative.
:::

::: etape
$5 - 7 = -2$ ; vérification : $-2 + 7 = 5$.
:::

[IMAGE:tr2908_q5]

::: resultat
Faux : $x = -2$ convient, car $-2 + 7 = 5$.
:::

::: attention Erreur fréquente
Croire qu'une solution est toujours positive.
:::

## Question 6 : Farid

::: methode
Pour défaire $- 2{,}5$, on ajoute $2{,}5$.
:::

::: etape
$1{,}5 - 2{,}5 = -1$, pas $4$ ; $4 + 2{,}5 = 6{,}5$.
:::

::: resultat
$1{,}5 - 2{,}5 = -1 \neq 4$ ; la solution est $6{,}5$.
:::

::: attention Erreur fréquente
Soustraire au lieu d'ajouter.
:::

::: retenir
On vérifie toujours la solution dans l'équation de départ.
:::
"""

ETAPES[2914] = r"""
## Question 1 : La masse de savon

::: methode
Bidon vide + savon = bidon rempli.
:::

::: etape
$m + 1{,}2 = 4{,}8$ ; $4{,}8 - 1{,}2 = 3{,}6$.
:::

[IMAGE_2]

::: resultat
$m + 1{,}2 = 4{,}8$ ; $m = 3{,}6$ kg.
:::

::: attention Erreur fréquente
Additionner les deux masses : $6$ kg.
:::

## Question 2 : Le savon d'un flacon

::: methode
Le savon est partagé en $8$ parts égales.
:::

::: etape
$8x = 3{,}6$ ; $3{,}6 \div 8 = 0{,}45$.
:::

::: resultat
$8x = 3{,}6$ ; $x = 0{,}45$ kg.
:::

::: attention Erreur fréquente
Partager $4{,}8$ kg : le bidon n'est pas du savon.
:::

## Question 3 : Conversion

::: methode
$1$ kg $= 1\,000$ g.
:::

::: etape
$0{,}45 \times 1\,000 = 450$.
:::

::: resultat
$450$ g.
:::

::: attention Erreur fréquente
Multiplier par $100$ : $45$ g.
:::

## Question 4 : Un flacon rempli

::: methode
Flacon vide + savon.
:::

::: etape
$50 + 450 = 500$.
:::

[IMAGE:tr2914_q4]

::: resultat
$500$ g.
:::

::: attention Erreur fréquente
Oublier la masse du flacon vide.
:::

## Question 5 : Dix flacons

::: methode
On calcule le savon nécessaire et on le compare à $3{,}6$ kg.
:::

::: etape
$10 \times 0{,}45 = 4{,}5$ ; $4{,}5 - 3{,}6 = 0{,}9$.
:::

[IMAGE:tr2914_q5]

::: resultat
$4{,}5$ kg ; le bidon ne suffit pas (il manque $0{,}9$ kg).
:::

::: attention Erreur fréquente
Comparer à $4{,}8$ kg, qui compte le bidon vide.
:::

::: retenir
Écrire l'unité de l'inconnue évite de mélanger kg et g.
:::
"""

ETAPES[2904] = r"""
## Question 1 : Le nombre total de billes

::: methode
Inès a $3$ fois la part de Tom : $3t$.
:::

::: etape
Tom : $1$ case $t$ ; Inès : $3$ cases $t$ ; en tout $4$ cases.
:::

[IMAGE_3]

::: resultat
Inès a $3t$ billes ; il y a $4$ cases $t$ en tout : $t + 3t = 4t$.
:::

::: attention Erreur fréquente
Écrire $t + 3$ : « trois fois plus » est une multiplication.
:::

## Question 2 : Résoudre

::: methode
$4t = 64$ : on divise par $4$.
:::

::: etape
$64 \div 4 = 16$ ; $3 \times 16 = 48$.
:::

::: resultat
$4t = 64$ ; Tom a $16$ billes, Inès $48$.
:::

::: attention Erreur fréquente
Diviser $64$ par $3$.
:::

## Question 3 : Vérifier

::: methode
On contrôle les deux conditions de l'énoncé.
:::

::: etape
Total : $16 + 48 = 64$. Triple : $3 \times 16 = 48$.
:::

::: resultat
$16 + 48 = 64$ et $3 \times 16 = 48$.
:::

::: attention Erreur fréquente
Vérifier une seule des deux conditions.
:::

## Question 4 : Les deux parties marquées $x$

::: methode
On enlève la partie de $0{,}6$ m du total.
:::

::: etape
$2{,}4 - 0{,}6 = 1{,}8$.
:::

[IMAGE_4]

::: resultat
$2{,}4 - 0{,}6 = 1{,}8$ m.
:::

::: attention Erreur fréquente
Enlever $0{,}6$ deux fois.
:::

## Question 5 : Les deux morceaux

::: methode
Deux parties $x$ font $1{,}8$ m : on divise par $2$.
:::

::: etape
$1{,}8 \div 2 = 0{,}9$ ; $0{,}9 + 0{,}6 = 1{,}5$ ; vérification : $0{,}9 + 1{,}5 = 2{,}4$.
:::

::: resultat
Petit morceau : $0{,}9$ m ; grand morceau : $1{,}5$ m.
:::

::: attention Erreur fréquente
Couper $2{,}4$ m en deux moitiés égales.
:::

::: retenir
Un schéma en barres montre quelle opération défaire en premier.
:::
"""

ETAPES[2900] = r"""
## Question 1 : Le programme A

::: methode
On défait $\times 6$ en divisant par $6$.
:::

::: etape
$6x = 45$ ; $45 \div 6 = 7{,}5$.
:::

[IMAGE:tr2900_q1]

::: resultat
$6x = 45$ ; $x = 7{,}5$.
:::

::: attention Erreur fréquente
Soustraire $6$ : $39$.
:::

## Question 2 : Le programme B

::: methode
On défait $+ 2{,}5$ en soustrayant $2{,}5$.
:::

::: etape
$x + 2{,}5 = 1$ ; $1 - 2{,}5 = -1{,}5$.
:::

::: resultat
$x + 2{,}5 = 1$ ; $x = -1{,}5$.
:::

::: attention Erreur fréquente
Répondre $1{,}5$ en oubliant le signe.
:::

## Question 3 : Le programme C

::: methode
a) et b) : on applique le programme ; c) : on le remonte, de la dernière étape à la première.
:::

::: etape
a) $4 \times 5 + 7 = 27$. c) $43 - 7 = 36$, puis $36 \div 4 = 9$.
:::

[IMAGE:tr2900_q3]

[IMAGE_2]

::: resultat
a) $27$ ; b) $9$ (car $8 \to 39$, $9 \to 43$, $10 \to 47$) ; c) $43 - 7 = 36$ et $36 \div 4 = 9$.
:::

::: attention Erreur fréquente
Remonter dans le mauvais ordre : $43 \div 4$ d'abord.
:::

## Question 4 : Maé obtient 9

::: methode
On remonte : $- 7$, puis $\div 4$.
:::

::: etape
$9 - 7 = 2$ ; $2 \div 4 = 0{,}5$ ; vérification : $4 \times 0{,}5 + 7 = 9$.
:::

[IMAGE:tr2900_q4]

::: resultat
$9 - 7 = 2$ et $2 \div 4 = 0{,}5$ : Maé a choisi $0{,}5$.
:::

::: attention Erreur fréquente
Diviser $9$ par $4$ avant d'enlever $7$.
:::

## Question 5 : Obtenir 7

::: methode
On remonte le programme depuis $7$.
:::

::: etape
$7 - 7 = 0$ ; $0 \div 4 = 0$.
:::

::: resultat
$0$.
:::

::: attention Erreur fréquente
Croire qu'aucun nombre ne convient.
:::

::: retenir
Pour remonter un programme, on fait les opérations inverses dans l'ordre inverse.
:::
"""

ETAPES[2902] = r"""
## Question 1 : Le nombre d'élèves

::: methode
$n$ élèves paient chacun $18$ € : le total est $18n$.
:::

::: etape
a) $18n = 540$. b) $540 \div 18 = 30$.
:::

[IMAGE:tr2902_q1]

::: resultat
a) $18n = 540$. b) $30$ élèves.
:::

::: attention Erreur fréquente
Écrire $n + 18 = 540$.
:::

## Question 2 : L'affirmation du parent

::: methode
On teste $36$ dans $15n = 540$.
:::

::: etape
$30 + 6 = 36$ élèves ; $15 \times 36 = 540$.
:::

::: resultat
$15n = 540$ ; $15 \times 36 = 540$ : $36$ est solution, le parent a raison.
:::

::: attention Erreur fréquente
Tester $6$ au lieu de $36$.
:::

## Question 3 : Le prix d'une entrée

::: methode
$30$ entrées coûtent $165$ € : on divise par $30$.
:::

::: etape
$30e = 165$ ; $165 \div 30 = 5{,}5$.
:::

::: resultat
$30e = 165$ ; $e = 5{,}50$ €.
:::

::: attention Erreur fréquente
Diviser par $36$ : il y a $30$ élèves.
:::

## Question 4 : Ce qu'il reste à verser

::: methode
Part d'un élève : car + entrée ; acompte + reste = part.
:::

::: etape
$18 + 5{,}5 = 23{,}5$ ; $r + 20 = 23{,}5$ ; $23{,}5 - 20 = 3{,}5$.
:::

[IMAGE_1]

::: resultat
$r + 20 = 23{,}5$ ; $r = 3{,}50$ €.
:::

::: attention Erreur fréquente
Oublier le prix de l'entrée.
:::

## Question 5 : Les barres de céréales

::: methode
$30 \times 2 = 60$ barres ; $8p = 60$ ; on arrondit à l'entier supérieur.
:::

::: etape
a) $60 \div 8 = 7{,}5$. b) $8$ paquets : $8 \times 8 = 64$ ; $64 - 60 = 4$.
:::

[IMAGE:tr2902_q5]

::: resultat
a) $p = 7{,}5$. b) $8$ paquets ; il restera $4$ barres.
:::

::: attention Erreur fréquente
Acheter $7$ paquets : il manquerait des barres.
:::

::: retenir
Une solution doit avoir un sens : un nombre de paquets est entier.
:::
"""

ALT = {
    "en2897": "Balance en équilibre : la boîte x et une masse de 9 g d'un côté, 15 g de l'autre.",
    "en2902": "Trois cartes : car 540 €, entrées 165 €, barres vendues par paquets de 8.",
    "tr2897_q1": "Tests : pour x = 6, 6 + 9 = 15 (oui) ; pour x = 24, 24 + 9 = 33 ≠ 15 (non).",
    "tr2897_q2": "Tests de 7x = 28 : 21, 28 et 35 pour x = 3, 4, 5 ; seul 4 convient.",
    "tr2897_q5": "Avec x = 0 : 6 × 0 = 0 (oui) ; 0 + 6 = 6 ≠ 0 (non).",
    "tr2896_q3": "Barres : 41 = x + 13 donne x = 28 ; 50 = 27 + x donne x = 23.",
    "tr2896_q4": "Droite graduée : de −7, un saut de + 11 mène à 4.",
    "tr2898_q2": "Barre de 42 partagée en 6 parts x : x = 7.",
    "tr2898_q3": "Barre x faite de 5 parts de 2,4 : x = 12.",
    "tr2903_q1": "Droite graduée : de −10, un saut de + 7 mène à −3.",
    "tr2903_q3": "Barre de 1 : 2/5 en orange, x = 3/5 en vert.",
    "tr2903_q4": "Droite de 2 à 3 : 7/3 ≈ 2,33 ; 3 × 2 = 6 < 7 < 9 = 3 × 3.",
    "tr2901_q3": "Barre de 7,50 € partagée en 5 parts p : p = 1,50 €.",
    "tr2901_q4": "Droite graduée : le matin −5 °C, + 9 °C, midi 4 °C.",
    "tr2908_q2": "Barre de 33 partagée en 6 parts x : x = 5,5.",
    "tr2908_q5": "Droite graduée : de −2, un saut de + 7 mène à 5.",
    "tr2914_q4": "Barre : flacon vide 50 g et savon 450 g, flacon rempli 500 g.",
    "tr2914_q5": "Barres : 10 flacons demandent 4,5 kg, le bidon contient 3,6 kg, il manque 0,9 kg.",
    "tr2900_q1": "Programme A : 7,5 × 6 = 45 ; à l'envers : 45 ÷ 6 = 7,5.",
    "tr2900_q3": "Essais du programme C : 8 donne 39, 9 donne 43, 10 donne 47.",
    "tr2900_q4": "Programme C remonté : 9 − 7 = 2, puis 2 ÷ 4 = 0,5.",
    "tr2902_q1": "Barre de 540 € faite de n parts de 18 € : n = 30.",
    "tr2902_q5": "8 paquets de 8 barres : 60 barres données, 4 restent.",
    "cours_inconnue": "Programme : x, puis + 8, donne 20.",
    "cours_moins": "Barre x : il reste 11 après avoir retiré 6, donc x = 11 + 6 = 17.",
    "cours_quotient": "Barre de 2 partagée en 3 parts x : x = 2/3.",
    "cours_division": "Barre x faite de 4 parts de 2,5 : x = 10.",
    "cours_tester": "Tests de 5x − 3 = 2x + 9 : pour x = 4, 17 = 17 ; pour x = 2, 7 ≠ 13.",
    "cours_balance_mul": "Balance : 3 boîtes x pèsent 12 g, une boîte pèse 4 g.",
    "cours_barres_etageres": "Barre de 168 livres partagée en 7 étagères n.",
}
