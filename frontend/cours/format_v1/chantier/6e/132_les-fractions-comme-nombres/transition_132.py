# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 132 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_132_origine recalcule toute relation écrite (=, \lt, \gt, \neq ; au moins 150) et interdit de reprendre dans
# les exercices les exemples du cours (11/4, 6/9, 15/10, 7/8, 12/4, 13/3, 14/10, 75/100, « de 20 € », « 18 L »…).
SAUVEGARDE = "avant_transition_20261130"

ETAPES = {}

ETAPES[3272] = r"""
## Question 1 : Lire les fractions coloriées

::: methode
Dénominateur : nombre de parts égales ; numérateur : parts coloriées.
:::

::: etape
a) $2$ parts sur $3$ ; b) $7$ sur $10$ ; c) $6$ sur $8$ ; d) un disque entier et $1$ quart.
:::

[IMAGE_2]

::: resultat
a) $\dfrac{2}{3}$ ; b) $\dfrac{7}{10}$ ; c) $\dfrac{6}{8}$ ; d) $\dfrac{5}{4}$.
:::

::: attention Erreur fréquente
Compter les parts blanches au dénominateur.
:::

## Question 2 : Écrire en lettres

::: methode
À partir de $5$ parts, on dit « -ième ».
:::

::: etape
Tiers, dixièmes, huitièmes, quarts.
:::

::: resultat
Deux tiers, sept dixièmes, six huitièmes, cinq quarts.
:::

::: attention Erreur fréquente
Dire « deux troisièmes » au lieu de « deux tiers ».
:::

## Question 3 : Comparer à 1

::: methode
Numérateur plus petit que le dénominateur : moins que $1$.
:::

::: etape
$\dfrac{2}{3} \lt 1$ ; $\dfrac{7}{10} \lt 1$ ; $\dfrac{6}{8} \lt 1$ ; $\dfrac{5}{4} \gt 1$.
:::

[IMAGE:tr3272_q3]

::: resultat
Les trois premières sont inférieures à $1$ ; $\dfrac{5}{4}$ est supérieure à $1$.
:::

::: attention Erreur fréquente
Croire qu'une fraction est toujours plus petite que $1$.
:::

## Question 4 : Quarts, demis et unité

::: methode
On raisonne sur la bande en quatre quarts.
:::

::: etape
$\dfrac{2}{4} = \dfrac{1}{2}$ ; $\dfrac{1}{2} + \dfrac{1}{2} = 1$ ; $1 - \dfrac{1}{4} = \dfrac{3}{4}$ ; $\dfrac{1}{2} + \dfrac{1}{4} = \dfrac{3}{4}$ ; $\dfrac{3}{4} + \dfrac{1}{4} = 1$.
:::

[IMAGE_3]

::: resultat
a) un demi ; b) $1$ ; c) $\dfrac{3}{4}$ ; d) $\dfrac{3}{4}$ ; e) $1$.
:::

::: attention Erreur fréquente
Additionner les dénominateurs : $\dfrac{1}{2} + \dfrac{1}{4}$ ne fait pas $\dfrac{2}{6}$.
:::

## Question 5 : L'erreur de Léo

::: methode
Une fraction n'a de sens que si les parts sont égales.
:::

::: etape
La part coloriée est un demi-disque, soit $180$ degrés sur $360$.
:::

[IMAGE:tr3272_q5]

::: resultat
Non, les parts ne sont pas égales : on a colorié $\dfrac{1}{2}$ du disque.
:::

::: attention Erreur fréquente
Compter les morceaux sans vérifier leur taille.
:::

::: retenir
Une fraction se lit sur des parts égales.
:::
"""

ETAPES[3274] = r"""
## Question 1 : La méthode de Nina

::: methode
Une bande coupée en $5$ : chaque part vaut $\dfrac{1}{5}$.
:::

::: etape
Une part de chaque bande : $3$ parts d'un cinquième.
:::

[IMAGE_2]

::: resultat
a) $\dfrac{1}{5}$ de bande ; b) $3$ parts, soit $\dfrac{3}{5}$ de bande.
:::

::: attention Erreur fréquente
Répondre $\dfrac{1}{5}$ pour toute la part de l'enfant.
:::

## Question 2 : La méthode de Tom

::: methode
On partage la longueur totale, $3$ bandes, en $5$.
:::

::: etape
Le cinquième de $3$ unités.
:::

[IMAGE:tr3274_q2]

::: resultat
Le cinquième de $3$ unités, c'est-à-dire $3 \div 5$.
:::

::: attention Erreur fréquente
Partager une seule bande en $5$.
:::

## Question 3 : Comparer les deux méthodes

::: methode
Le quotient $\dfrac{3}{5}$ est le nombre qui, multiplié par $5$, donne $3$.
:::

::: etape
Les deux parts ont la même longueur.
:::

::: resultat
Oui : $3 \div 5 = \dfrac{3}{5}$ et $5 \times \dfrac{3}{5} = 3$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{5}{3}$.
:::

## Question 4 : Vérifier le partage

::: methode
On multiplie la part par le nombre d'enfants.
:::

::: etape
$5 \times \dfrac{3}{5} = \dfrac{15}{5} = 3$.
:::

::: resultat
$5 \times \dfrac{3}{5} = \dfrac{15}{5} = 3$ bandes.
:::

::: attention Erreur fréquente
Multiplier aussi le dénominateur.
:::

## Question 5 : Écriture décimale

::: methode
On cherche une fraction de dénominateur $10$.
:::

::: etape
$\dfrac{3}{5} = \dfrac{3 \times 2}{5 \times 2} = \dfrac{6}{10} = 0{,}6$.
:::

[IMAGE:tr3274_q5]

::: resultat
$\dfrac{3}{5} = \dfrac{6}{10} = 0{,}6$.
:::

::: attention Erreur fréquente
Écrire $3{,}5$.
:::

## Question 6 : Sept bandes pour cinq enfants

::: methode
$7$ est plus grand que $5$ : plus d'une bande chacun.
:::

::: etape
$\dfrac{7}{5} = \dfrac{5}{5} + \dfrac{2}{5} = 1 + \dfrac{2}{5}$.
:::

[IMAGE_3]

::: resultat
Plus d'une bande : $\dfrac{7}{5} = 1 + \dfrac{2}{5}$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{5}{7}$.
:::

::: retenir
$\dfrac{a}{b} = a \div b$ et $b \times \dfrac{a}{b} = a$.
:::
"""

ETAPES[3273] = r"""
## Question 1 : L'unité et ses intervalles

::: methode
On compte les intervalles entre $0$ et $1$.
:::

::: etape
$3$ intervalles égaux de $0$ à $1$.
:::

::: resultat
$3$ intervalles ; un intervalle vaut $\dfrac{1}{3}$.
:::

::: attention Erreur fréquente
Compter $4$ traits.
:::

## Question 2 : Lire des abscisses

::: methode
On compte les tiers depuis $0$.
:::

::: etape
$A$ : $1$ tiers ; $B$ : $5$ tiers ; $C$ : $8$ tiers.
:::

[IMAGE_2]

::: resultat
$A\left(\dfrac{1}{3}\right)$ ; $B\left(\dfrac{5}{3}\right)$ ; $C\left(\dfrac{8}{3}\right)$.
:::

::: attention Erreur fréquente
Repartir de $0$ après chaque unité.
:::

## Question 3 : Placer des points

::: methode
Numérateur : nombre de tiers à compter depuis $0$.
:::

::: etape
$D$ : $2$ tiers ; $E$ : $6$ tiers ; $F$ : $7$ tiers.
:::

::: resultat
$D$ à $2$ intervalles, $E$ à $6$ intervalles (en $2$), $F$ à $7$ intervalles.
:::

::: attention Erreur fréquente
Placer $\dfrac{6}{3}$ en $6$.
:::

## Question 4 : Exploiter la demi-droite

::: methode
Plus de $3$ tiers : plus que $1$.
:::

::: etape
$\dfrac{6}{3} = 2$ ; $2 \lt \dfrac{8}{3} \lt 3$.
:::

::: resultat
a) $B$, $C$, $E$, $F$ ; b) $2$ ; c) entre $2$ et $3$.
:::

::: attention Erreur fréquente
Oublier $E$, dont l'abscisse est entière.
:::

## Question 5 : L'erreur de Sam

::: methode
On compte les intervalles, pas les traits.
:::

::: etape
De $0$ à $B$ : $6$ traits mais $5$ intervalles.
:::

[IMAGE:tr3273_q5]

::: resultat
Il a compté $6$ traits au lieu de $5$ intervalles : $B$ a pour abscisse $\dfrac{5}{3}$.
:::

::: attention Erreur fréquente
Compter le trait de $0$.
:::

::: retenir
Sur une demi-droite, on compte les intervalles depuis $0$.
:::
"""

ETAPES[3275] = r"""
## Question 1 : Compléter par une fraction

::: methode
Le résultat du produit va en haut.
:::

::: etape
$4 \times \dfrac{3}{4} = 3$ ; $9 \times \dfrac{2}{9} = 2$ ; $\dfrac{5}{6} \times 6 = 5$ ; $3 \times \dfrac{10}{3} = 10$.
:::

[IMAGE:tr3275_q1]

::: resultat
a) $\dfrac{3}{4}$ ; b) $\dfrac{2}{9}$ ; c) $\dfrac{5}{6}$ ; d) $\dfrac{10}{3}$.
:::

::: attention Erreur fréquente
Inverser : $\dfrac{4}{3}$ au lieu de $\dfrac{3}{4}$.
:::

## Question 2 : Une fraction qui est un entier ou un décimal

::: methode
On écrit le quotient, puis on le simplifie.
:::

::: etape
$\dfrac{35}{5} = 7$ ; $\dfrac{2}{8} = \dfrac{1}{4} = 0{,}25$ ; $\dfrac{6}{4} = \dfrac{3}{2} = 1{,}5$.
:::

::: resultat
a) $\dfrac{35}{5} = 7$ ; b) $\dfrac{2}{8} = 0{,}25$ ; c) $\dfrac{6}{4} = 1{,}5$.
:::

::: attention Erreur fréquente
Écrire $4$ pour $8 \times \ldots = 2$.
:::

## Question 3 : Écrire un quotient

::: methode
$a \div b = \dfrac{a}{b}$.
:::

::: etape
$13 \div 13 = 1$.
:::

::: resultat
a) $\dfrac{7}{9}$ ; b) $\dfrac{12}{5}$ ; c) $\dfrac{13}{13} = 1$.
:::

::: attention Erreur fréquente
Écrire le diviseur en haut.
:::

## Question 4 : Vrai ou faux

::: methode
On effectue le produit.
:::

::: etape
$7 \times \dfrac{2}{7} = 2$ ; $3 \times \dfrac{3}{5} = \dfrac{9}{5}$ et $\dfrac{9}{5} \neq 5$ ; $6 \times 0{,}5 = 3$.
:::

::: resultat
a) Vrai ; b) Faux : $3 \times \dfrac{3}{5} = \dfrac{9}{5}$ ; c) Vrai : $6 \times 0{,}5 = 3$.
:::

::: attention Erreur fréquente
Multiplier le dénominateur par $3$.
:::

## Question 5 : La réponse d'Inès

::: methode
On vérifie par une multiplication.
:::

::: etape
$5 \times \dfrac{5}{2} = 12{,}5$ ; $5 \times \dfrac{2}{5} = 2$.
:::

[IMAGE:tr3275_q5]

::: resultat
$5 \times \dfrac{5}{2} = 12{,}5$ : faux. La réponse est $\dfrac{2}{5}$.
:::

::: attention Erreur fréquente
Ne pas vérifier sa réponse.
:::

## Question 6 : Le quart de 7

::: methode
Une part $= 7 \div 4$.
:::

::: etape
$4 \times \dfrac{7}{4} = 7$ ; $\dfrac{7}{4} = \dfrac{4}{4} + \dfrac{3}{4} = 1 + \dfrac{3}{4} = 1{,}75$.
:::

[IMAGE_2]

::: resultat
a) $\dfrac{7}{4}$ ; b) $4 \times \dfrac{7}{4} = 7$ ; c) $1 + \dfrac{3}{4} = 1{,}75$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{4}{7}$.
:::

::: retenir
$b \times \ldots = a$ : le nombre cherché est $\dfrac{a}{b}$.
:::
"""

ETAPES[3285] = r"""
## Question 1 : Comparer à 1

::: methode
On compare le numérateur au dénominateur.
:::

::: etape
$9 \gt 7$ ; $5 \lt 12$ ; $8 = 8$ ; $13 \gt 10$.
:::

::: resultat
$\dfrac{9}{7} \gt 1$ ; $\dfrac{5}{12} \lt 1$ ; $\dfrac{8}{8} = 1$ ; $\dfrac{13}{10} \gt 1$.
:::

::: attention Erreur fréquente
Comparer le numérateur à $1$.
:::

## Question 2 : Écrire des nombres mixtes

::: methode
Division euclidienne du numérateur par le dénominateur.
:::

::: etape
$9 = 4 \times 2 + 1$ ; $17 = 5 \times 3 + 2$ ; $23 = 6 \times 3 + 5$ ; $30 = 7 \times 4 + 2$.
:::

[IMAGE:tr3285_q2]

::: resultat
a) $2 + \dfrac{1}{4}$ ; b) $3 + \dfrac{2}{5}$ ; c) $3 + \dfrac{5}{6}$ ; d) $4 + \dfrac{2}{7}$.
:::

::: attention Erreur fréquente
Garder une fraction plus grande que $1$ : $\dfrac{17}{5} = 2 + \dfrac{7}{5}$ n'est pas fini.
:::

## Question 3 : Encadrer entre deux entiers

::: methode
L'entier du nombre mixte et le suivant.
:::

::: etape
$2 \lt \dfrac{9}{4} \lt 3$ ; $3 \lt \dfrac{17}{5} \lt 4$ ; $3 \lt \dfrac{23}{6} \lt 4$ ; $4 \lt \dfrac{30}{7} \lt 5$.
:::

::: resultat
Entre $2$ et $3$ ; entre $3$ et $4$ ; entre $3$ et $4$ ; entre $4$ et $5$.
:::

::: attention Erreur fréquente
Encadrer par le numérateur et le dénominateur.
:::

## Question 4 : D'un nombre mixte à une fraction

::: methode
L'entier s'écrit avec le même dénominateur.
:::

::: etape
$2 + \dfrac{1}{3} = \dfrac{6}{3} + \dfrac{1}{3} = \dfrac{7}{3}$ ; $5 + \dfrac{3}{4} = \dfrac{20}{4} + \dfrac{3}{4} = \dfrac{23}{4}$ ; $1 + \dfrac{7}{10} = \dfrac{17}{10}$.
:::

::: resultat
a) $\dfrac{7}{3}$ ; b) $\dfrac{23}{4}$ ; c) $\dfrac{17}{10}$.
:::

::: attention Erreur fréquente
Ajouter l'entier au numérateur et trouver $\dfrac{3}{3}$.
:::

## Question 5 : Placer des points

::: methode
On écrit chaque abscisse en quarts.
:::

::: etape
$1 + \dfrac{3}{4} = \dfrac{7}{4}$ ; $\dfrac{6}{4} = 1 + \dfrac{1}{2}$.
:::

[IMAGE_2]

::: resultat
$R$ à $6$ intervalles, $Q$ à $7$ intervalles, $P$ à $9$ intervalles d'un quart.
:::

::: attention Erreur fréquente
Placer $Q$ à $3$ quarts.
:::

## Question 6 : Le ruban

::: methode
$\dfrac{13}{4}$ en nombre mixte.
:::

::: etape
$\dfrac{13}{4} = 3 + \dfrac{1}{4}$ ; $\dfrac{1}{4} \times 100 = 25$.
:::

[IMAGE_3]

::: resultat
$3$ morceaux ; il reste $\dfrac{1}{4}$ m $= 25$ cm.
:::

::: attention Erreur fréquente
Répondre $4$ morceaux.
:::

::: retenir
Une fraction plus grande que $1$ s'écrit comme un entier plus une fraction plus petite que $1$.
:::
"""

ETAPES[3279] = r"""
## Question 1 : Lire la bande A

::: methode
Parts coloriées sur parts égales.
:::

::: etape
$3$ parts sur $5$.
:::

::: resultat
$\dfrac{3}{5}$.
:::

::: attention Erreur fréquente
Compter les parts blanches.
:::

## Question 2 : La même longueur sur la bande B

::: methode
Chaque cinquième est partagé en $2$ dixièmes.
:::

::: etape
$3 \times 2 = 6$ dixièmes.
:::

[IMAGE_2]

::: resultat
$6$ parts : $\dfrac{3}{5} = \dfrac{6}{10}$.
:::

::: attention Erreur fréquente
Colorier $3$ dixièmes.
:::

## Question 3 : Écriture décimale

::: methode
Une fraction de dénominateur $10$ s'écrit avec une virgule.
:::

::: etape
$\dfrac{6}{10} = 0{,}6$.
:::

::: resultat
$\dfrac{3}{5} = 0{,}6$.
:::

::: attention Erreur fréquente
Écrire $3{,}5$.
:::

## Question 4 : Compléter

::: methode
Même multiplication en haut et en bas.
:::

::: etape
$\dfrac{1}{2} = \dfrac{5}{10}$ ; $\dfrac{2}{3} = \dfrac{2 \times 4}{3 \times 4} = \dfrac{8}{12}$ ; $\dfrac{5}{4} = \dfrac{15}{12}$ ; $\dfrac{7}{10} = \dfrac{70}{100}$.
:::

::: resultat
a) $\dfrac{5}{10}$ ; b) $\dfrac{8}{12}$ ; c) $\dfrac{15}{12}$ ; d) $\dfrac{70}{100}$.
:::

::: attention Erreur fréquente
Multiplier seulement le dénominateur.
:::

## Question 5 : Simplifier

::: methode
On divise en haut et en bas par un diviseur commun.
:::

::: etape
$\dfrac{4}{10} = \dfrac{4 \div 2}{10 \div 2} = \dfrac{2}{5}$ ; $\dfrac{9}{12} = \dfrac{3}{4}$ ; $\dfrac{15}{20} = \dfrac{3}{4}$ ; $\dfrac{14}{7} = 2$.
:::

[IMAGE:tr3279_q5]

::: resultat
a) $\dfrac{2}{5}$ ; b) $\dfrac{3}{4}$ ; c) $\dfrac{3}{4}$ ; d) $2$.
:::

::: attention Erreur fréquente
Diviser le numérateur et le dénominateur par deux nombres différents.
:::

## Question 6 : L'affirmation de Léa

::: methode
On compare les longueurs sur deux bandes égales.
:::

::: etape
$\dfrac{2}{3} = \dfrac{8}{12}$ et $\dfrac{3}{4} = \dfrac{9}{12}$, donc $\dfrac{2}{3} \lt \dfrac{3}{4}$.
:::

[IMAGE_3]

::: resultat
Les longueurs coloriées sont différentes : $\dfrac{2}{3}$ n'est pas égal à $\dfrac{3}{4}$.
:::

::: attention Erreur fréquente
Ajouter le même nombre en haut et en bas.
:::

::: retenir
Fractions égales : on multiplie ou on divise, on n'ajoute jamais.
:::
"""

ETAPES[3278] = r"""
## Question 1 : Fractions décimales

::: methode
Le dénominateur donne le rang du dernier chiffre.
:::

::: etape
$\dfrac{7}{10} = 0{,}7$ ; $\dfrac{45}{100} = 0{,}45$ ; $\dfrac{3}{1\,000} = 0{,}003$ ; $\dfrac{128}{100} = 1{,}28$.
:::

::: resultat
a) $0{,}7$ ; b) $0{,}45$ ; c) $0{,}003$ ; d) $1{,}28$.
:::

::: attention Erreur fréquente
Écrire $0{,}3$ pour $\dfrac{3}{1\,000}$.
:::

## Question 2 : Chercher une fraction décimale égale

::: methode
On multiplie pour obtenir $10$ ou $100$ au dénominateur.
:::

::: etape
$\dfrac{9}{2} = \dfrac{45}{10}$ ; $\dfrac{4}{5} = \dfrac{8}{10}$ ; $\dfrac{7}{4} = \dfrac{175}{100}$ ; $\dfrac{11}{25} = \dfrac{44}{100}$.
:::

::: resultat
a) $\dfrac{45}{10} = 4{,}5$ ; b) $\dfrac{8}{10} = 0{,}8$ ; c) $\dfrac{175}{100} = 1{,}75$ ; d) $\dfrac{44}{100} = 0{,}44$.
:::

::: attention Erreur fréquente
Recopier numérateur et dénominateur autour d'une virgule ($9{,}2$).
:::

## Question 3 : Entier, décimal ou non décimal

::: methode
On divise : la division s'arrête-t-elle ?
:::

::: etape
$\dfrac{18}{6} = 3$ ; $\dfrac{28}{7} = 4$ ; $\dfrac{5}{8} = 0{,}625$ ; $\dfrac{13}{20} = 0{,}65$ ; $7 \div 3$ ne s'arrête pas.
:::

[IMAGE:tr3278_q3]

::: resultat
Entiers : $\dfrac{18}{6} = 3$, $\dfrac{28}{7} = 4$ ; décimaux : $\dfrac{5}{8} = 0{,}625$, $\dfrac{13}{20} = 0{,}65$ ; non décimal : $\dfrac{7}{3}$.
:::

::: attention Erreur fréquente
Croire qu'une fraction n'est jamais un entier.
:::

## Question 4 : Le nombre deux tiers

::: methode
On pose la division et on teste des décimaux.
:::

::: etape
Le reste $2$ revient toujours ; $3 \times 0{,}6 = 1{,}8$ ; $3 \times 0{,}67 = 2{,}01$ ; $3 \times 0{,}667 = 2{,}001$.
:::

[IMAGE_1]

::: resultat
a) Le reste $2$ revient toujours : $0{,}666\ldots$ b) $1{,}8$ ; $2{,}01$ ; $2{,}001$. c) Non décimal ; $\dfrac{2}{3} \approx 0{,}67$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{2}{3} = 0{,}67$ : c'est une valeur approchée.
:::

## Question 5 : L'affichage de la calculatrice

::: methode
On multiplie l'affichage par $6$.
:::

::: etape
$6 \times 0{,}8333333333 = 4{,}9999999998$.
:::

[IMAGE:tr3278_q5]

::: resultat
Non : $6 \times 0{,}8333333333 = 4{,}9999999998$ ; c'est une valeur approchée.
:::

::: attention Erreur fréquente
Croire tout ce qu'affiche la calculatrice.
:::

::: retenir
Une fraction est décimale si la division s'arrête.
:::
"""

ETAPES[3280] = r"""
## Question 1 : Mesurer à la règle ?

::: methode
On divise $30$ mm par $7$.
:::

::: etape
$30 = 7 \times 4 + 2$ ; $7 \times \dfrac{3}{7} = 3$.
:::

[IMAGE:tr3280_q1]

::: resultat
a) Non : $30 = 7 \times 4 + 2$. b) $\dfrac{3}{7}$ cm, car $7 \times \dfrac{3}{7} = 3$.
:::

::: attention Erreur fréquente
Arrondir à $4$ mm par part.
:::

## Question 2 : Placer B sur le guide-âne

::: methode
Pour $7$ parts, le segment traverse $7$ intervalles.
:::

::: etape
$A$ sur la droite $0$, $B$ sur la droite $7$.
:::

[IMAGE_2]

::: resultat
Sur la droite $7$ : la bande traverse $7$ intervalles.
:::

::: attention Erreur fréquente
Placer $B$ sur la droite $9$, la dernière.
:::

## Question 3 : Les points de partage

::: methode
$7$ parts : un point de moins.
:::

::: etape
$7 - 1 = 6$.
:::

::: resultat
$6$ points de partage.
:::

::: attention Erreur fréquente
Compter $7$ points.
:::

## Question 4 : Abscisses et longueurs

::: methode
L'unité $AB$ est partagée en $7$ septièmes.
:::

::: etape
$AM_4 = 4 \times \dfrac{3}{7} = \dfrac{12}{7}$ ; $\dfrac{12}{7} = \dfrac{7}{7} + \dfrac{5}{7} = 1 + \dfrac{5}{7}$.
:::

[IMAGE:tr3280_q4]

::: resultat
a) $\dfrac{1}{7}$ et $\dfrac{4}{7}$ ; b) $AM_4 = \dfrac{12}{7}$ cm $= 1 + \dfrac{5}{7}$ cm.
:::

::: attention Erreur fréquente
Confondre abscisse (en unités $AB$) et longueur en cm.
:::

## Question 5 : La proposition de Léon

::: methode
On vérifie en multipliant par $7$.
:::

::: etape
$7 \times 0{,}43 = 3{,}01$, et $3{,}01 \neq 3$.
:::

::: resultat
$7 \times 0{,}43 = 3{,}01$ : $0{,}43$ cm est seulement une valeur approchée.
:::

::: attention Erreur fréquente
Prendre une valeur approchée pour la valeur exacte.
:::

::: retenir
Le guide-âne partage un segment en parts égales sans mesurer.
:::
"""

ETAPES[3286] = r"""
## Question 1 : Les œufs

::: methode
On divise par le dénominateur, puis on multiplie par le numérateur.
:::

::: etape
$12 \div 3 = 4$ ; $4 \times 2 = 8$.
:::

[IMAGE_2]

::: resultat
$12 \div 3 \times 2 = 8$ œufs.
:::

::: attention Erreur fréquente
Diviser par $2$.
:::

## Question 2 : Le ruban de la guirlande

::: methode
Diviser puis multiplier, ou l'inverse.
:::

::: etape
$10 \div 4 \times 3 = 7{,}5$ ; $3 \times 10 \div 4 = 7{,}5$.
:::

[IMAGE:tr3286_q2]

::: resultat
$10 \div 4 \times 3 = 7{,}5$ m, ou $3 \times 10 \div 4 = 7{,}5$ m.
:::

::: attention Erreur fréquente
Diviser par $3$ au lieu de $4$.
:::

## Question 3 : Les stands

::: methode
$28 \div 7$, puis $\times 3$ ; le reste de la classe : $1 - \dfrac{3}{7}$.
:::

::: etape
$28 \div 7 = 4$ ; $3 \times 4 = 12$ ; $1 - \dfrac{3}{7} = \dfrac{4}{7}$ ; $4 \times 4 = 16$.
:::

[IMAGE_4]

::: resultat
a) $12$ élèves ; b) $\dfrac{4}{7}$ de la classe, soit $16$ élèves.
:::

::: attention Erreur fréquente
Oublier de vérifier : $12 + 16 = 28$.
:::

## Question 4 : Les ballons

::: methode
$\dfrac{2}{5}$ de $45$.
:::

::: etape
$45 \div 5 = 9$ ; $2 \times 9 = 18$ ; $45 - 18 = 27$.
:::

[IMAGE:tr3286_q4]

::: resultat
$18$ € de ballons ; il reste $27$ €.
:::

::: attention Erreur fréquente
Calculer $45 \div 2$.
:::

## Question 5 : La banderole

::: methode
$3$ cinquièmes font $9$ m : un cinquième fait $9 \div 3$.
:::

::: etape
$9 \div 3 = 3$ ; $5 \times 3 = 15$ ; $15 - 9 = 6$.
:::

[IMAGE_3]

::: resultat
$15$ m ; il reste $6$ m à peindre.
:::

::: attention Erreur fréquente
Calculer $\dfrac{3}{5}$ de $9$.
:::

::: retenir
$\dfrac{a}{b}$ d'une quantité : diviser par $b$, multiplier par $a$.
:::
"""

ETAPES[3291] = r"""
## Question 1 : Placer la fontaine et le belvédère

::: methode
Fractions égales : on multiplie en haut et en bas.
:::

::: etape
$\dfrac{5}{2} = \dfrac{5 \times 2}{2 \times 2} = \dfrac{10}{4}$.
:::

[IMAGE_2]

::: resultat
a) $\dfrac{5}{2} = \dfrac{5 \times 2}{2 \times 2} = \dfrac{10}{4}$. b) $F$ à $7$ quarts, $V$ à $10$ quarts.
:::

::: attention Erreur fréquente
Placer $V$ à $5$ quarts.
:::

## Question 2 : La fontaine

::: methode
Nombre mixte, puis écriture décimale.
:::

::: etape
$\dfrac{7}{4} = 1 + \dfrac{3}{4} = 1{,}75$ ; $1 \lt \dfrac{7}{4} \lt 2$.
:::

::: resultat
$\dfrac{7}{4} = 1 + \dfrac{3}{4} = 1{,}75$ : entre $1$ et $2$ km.
:::

::: attention Erreur fréquente
Lire la fraction comme un nombre à virgule ($7{,}4$).
:::

## Question 3 : De la fontaine au belvédère

::: methode
On compte les quarts entre les deux points.
:::

::: etape
$10 - 7 = 3$ ; $\dfrac{10}{4} - \dfrac{7}{4} = \dfrac{3}{4}$ ; $\dfrac{3}{4} \times 1\,000 = 750$.
:::

::: resultat
$3$ intervalles : $\dfrac{3}{4}$ km $= 750$ m.
:::

::: attention Erreur fréquente
Oublier de convertir en mètres.
:::

## Question 4 : Les gourdes

::: methode
$5$ L partagés en $4$ : $5 \div 4$.
:::

::: etape
$4 \times \dfrac{5}{4} = 5$ ; $\dfrac{5}{4} = 1{,}25$.
:::

[IMAGE:tr3291_q4]

::: resultat
a) $\dfrac{5}{4}$ L ; b) $4 \times \dfrac{5}{4} = 5$ ; $1{,}25$ L.
:::

::: attention Erreur fréquente
Écrire $\dfrac{4}{5}$ L.
:::

## Question 5 : Le sentier

::: methode
$5 \div 3$ en fraction, puis en nombre mixte.
:::

::: etape
$\dfrac{5}{3} = \dfrac{3}{3} + \dfrac{2}{3} = 1 + \dfrac{2}{3}$ ; $5 \div 3$ ne s'arrête pas.
:::

[IMAGE:tr3291_q5]

::: resultat
a) $\dfrac{5}{3}$ km $= 1 + \dfrac{2}{3}$ km ; b) non décimal ; environ $1{,}667$ km.
:::

::: attention Erreur fréquente
Écrire $1{,}6$ km.
:::

## Question 6 : Enfants et adultes

::: methode
$\dfrac{2}{5}$ de $30$ ; le reste pour les adultes.
:::

::: etape
$30 \div 5 = 6$ ; $2 \times 6 = 12$ ; $30 - 12 = 18$.
:::

[IMAGE_3]

::: resultat
$12$ enfants et $18$ adultes.
:::

::: attention Erreur fréquente
Diviser $30$ par $2$.
:::

## Question 7 : Les baguettes

::: methode
$30$ quarts de baguette.
:::

::: etape
$\dfrac{30}{4} = 7 + \dfrac{1}{2}$ ; $30 - 7 \times 4 = 2$ quarts restent.
:::

[IMAGE_4]

::: resultat
a) $\dfrac{30}{4} = 7 + \dfrac{1}{2}$ ; b) $8$ baguettes.
:::

::: attention Erreur fréquente
Acheter $7$ baguettes : il en manquerait une moitié.
:::

::: retenir
Une fraction peut décrire un partage, une position ou une quantité.
:::
"""

ALT = {
    "tr3272_q3": "Bandes : 2/3, 7/10, 6/8 sont moins que 1 ; 5/4 dépasse une unité.",
    "tr3272_q5": "Disque : une moitié coloriée et trois parts de 60° ; les parts ne sont pas égales, la part coloriée vaut 1/2.",
    "tr3274_q2": "Trois bandes bout à bout ; un cinquième des trois bandes vaut 3/5 de bande.",
    "tr3274_q5": "Bandes de même longueur : 3/5 et 6/10 = 0,6.",
    "tr3273_q5": "Demi-droite en tiers : de 0 à B, 6 traits mais 5 intervalles, B(5/3).",
    "tr3275_q1": "Trois unités en quarts, coloriées par groupes de 3 quarts : 4 × 3/4 = 3.",
    "tr3275_q5": "Deux unités en cinquièmes, par groupes de 2 cinquièmes : 5 × 2/5 = 2.",
    "tr3285_q2": "Trois unités en quarts, 9 quarts coloriés : 9/4 = 2 + 1/4.",
    "tr3279_q5": "Bandes de même longueur : 9/12 et 3/4 coloriés à l'identique.",
    "tr3278_q3": "Classement : 18/6 et 28/7 entiers ; 5/8 et 13/20 décimaux ; 7/3 non décimal.",
    "tr3278_q5": "Affichage 0,8333333333 : 6 × 0,8333333333 = 4,9999999998, pas 5.",
    "tr3280_q1": "Bande de 30 mm : 7 parts de 4 mm et un reste de 2 mm.",
    "tr3280_q4": "Segment AB partagé en 7 : M1 à 1/7, M4 à 4/7 ; AM4 = 12/7 cm.",
    "tr3286_q2": "Ruban de 10 m en 4 parts de 2,5 m ; 3 parts pour la guirlande : 7,5 m.",
    "tr3286_q4": "Budget de 45 € en 5 parts de 9 € ; ballons 18 €, reste 27 €.",
    "tr3291_q4": "Cinq litres en quarts, groupés par 5 quarts : chaque gourde reçoit 5/4 L = 1,25 L.",
    "tr3291_q5": "Cinq kilomètres en tiers, groupés par 5 tiers : 5/3 km = 1 + 2/3 km.",
    "cours_egal_1": "Bandes en quarts : 3/4 moins que 1, 4/4 = 1, 5/4 plus que 1.",
    "cours_decimal": "Quadrillage de 100 cases dont 75 coloriées : 3/4 = 0,75.",
    "cours_non_decimal": "Demi-droite de 0 à 1 en tiers : 1/3 = 0,333…, les 3 se répètent sans fin.",
}
