# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 269 (30/11) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES). verif_269_origine interdit « )( » (double distributivité, 4e) et les produits
# par un relatif (« - 2( », « (-3 ») : les textes n'en contiennent aucun.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {2881: "en2881", 2887: "en2887"}

ETAPES = {}

ETAPES[2875] = r"""
## Question 1 : Lire le quadrillage

::: methode
On compte les rangées, puis les colonnes de chaque couleur.
:::

::: etape
$4$ rangées ; colonnes : $6$ bleues et $3$ orange.
:::

::: resultat
$4$ rangées ; $6$ colonnes bleues et $3$ orange.
:::

::: attention Erreur fréquente
Compter des carreaux au lieu des colonnes.
:::

## Question 2 : Le total en une seule multiplication

::: methode
Nombre de rangées $\times$ nombre total de colonnes.
:::

::: etape
$6 + 3 = 9$ colonnes en tout.
:::

::: resultat
$4 \times (6 + 3) = 4 \times 9 = 36$ carreaux.
:::

::: attention Erreur fréquente
Écrire $4 \times 6 + 3$ : sans parenthèses, le $3$ n'est pas multiplié.
:::

## Question 3 : Compter morceau par morceau

::: methode
On compte chaque couleur, puis on additionne.
:::

::: etape
$4 \times 6 = 24$ ; $4 \times 3 = 12$.
:::

[IMAGE_2]

::: resultat
$24$ bleus et $12$ orange : $24 + 12 = 36$.
:::

::: attention Erreur fréquente
Oublier l'une des deux couleurs.
:::

## Question 4 : L'égalité

::: methode
Les deux calculs comptent les mêmes carreaux.
:::

::: etape
Les questions 2 et 3 donnent toutes deux $36$.
:::

::: resultat
$4 \times (6 + 3) = 4 \times 6 + 4 \times 3$.
:::

::: attention Erreur fréquente
Écrire $4 \times 6 + 3$ : le $4$ multiplie aussi le $3$.
:::

## Question 5 : Deux autres exemples

::: methode
On calcule la parenthèse d'abord, puis chaque produit séparément.
:::

::: etape
a) $7 \times 12 = 84$ et $70 + 14 = 84$. b) $5 \times 5 = 25$ et $40 - 15 = 25$.
:::

[IMAGE:tr2875_q5]

::: resultat
a) $84$ et $84$ ; b) $25$ et $25$.
:::

::: attention Erreur fréquente
Dans b), oublier de multiplier le $3$ par $5$.
:::

## Question 6 : Somme, différence ou produit ?

::: methode
La dernière opération effectuée donne la nature de l'expression.
:::

::: etape
$A$ finit par $\times$ ; $B$ par $+$ ; $C$ par $-$.
:::

[IMAGE:tr2875_q6]

::: resultat
Produits : $A$, $E$ ; sommes : $B$, $D$ ; différence : $C$.
:::

::: attention Erreur fréquente
Regarder la première opération écrite au lieu de la dernière effectuée.
:::

::: retenir
$k \times (a + b) = k \times a + k \times b$ : le facteur $k$ multiplie chaque terme.
:::
"""

ETAPES[2873] = r"""
## Question 1 : L'aire du grand rectangle

::: methode
Aire : hauteur $\times$ largeur ; ici, la largeur est une somme.
:::

::: etape
Largeur $x + 3$ ; aire $4 \times (x + 3)$.
:::

::: resultat
Largeur $x + 3$ ; aire $4(x + 3)$ cm².
:::

::: attention Erreur fréquente
Oublier les parenthèses : $4 \times x + 3$.
:::

## Question 2 : L'aire des deux morceaux

::: methode
Chaque morceau est un rectangle de hauteur $4$.
:::

::: etape
$4 \times x$ et $4 \times 3$.
:::

[IMAGE_2]

::: resultat
$4x$ cm² et $12$ cm².
:::

::: attention Erreur fréquente
Écrire $3$ au lieu de $4 \times 3 = 12$.
:::

## Question 3 : Une égalité

::: methode
Le grand rectangle est fait des deux morceaux.
:::

::: etape
$4(x + 3)$ et $4x + 12$ sont deux écritures de la même aire.
:::

::: resultat
$4(x + 3) = 4x + 12$.
:::

::: attention Erreur fréquente
Écrire $4x + 3$ pour $4(x + 3)$.
:::

## Question 4 : Calculer l'aire pour x = 5

::: methode
On remplace $x$ par $5$ dans les deux expressions.
:::

::: etape
$4 \times 8 = 32$ ; $4 \times 5 + 12 = 32$.
:::

[IMAGE:tr2873_q4]

::: resultat
$32$ cm² avec les deux expressions.
:::

::: attention Erreur fréquente
Calculer $4 \times 5 + 3$ : on oublie un morceau.
:::

## Question 5 : L'erreur de Tom

::: methode
On repère le morceau oublié, puis on cherche une valeur qui donne deux résultats différents.
:::

::: etape
Pour $x = 5$ : $4 \times 8 = 32$, mais $4 \times 5 + 3 = 23$.
:::

[IMAGE:tr2873_q5]

::: resultat
Tom a oublié $4 \times 3 = 12$ ; pour $x = 5$ : $32 \neq 23$.
:::

::: attention Erreur fréquente
Croire qu'un seul essai réussi prouverait l'égalité de Tom.
:::

## Question 6 : Développer

::: methode
On multiplie le facteur par chaque terme de la parenthèse.
:::

::: etape
$5 \times x + 5 \times 2$ ; $2 \times x + 2 \times 7$.
:::

::: resultat
$5x + 10$ et $2x + 14$.
:::

::: attention Erreur fréquente
Écrire $5x + 2$ : le $5$ multiplie aussi le $2$.
:::

::: retenir
Développer : $k(a + b) = ka + kb$.
:::
"""

ETAPES[2877] = r"""
## Question 1 : Regrouper les termes en x

::: methode
On compte les $x$ : $ax + bx = (a + b)x$.
:::

::: etape
$3 + 5 = 8$ ; $6 + 1 = 7$ ; $9 - 4 = 5$ ; $1 + 1 + 1 + 1 = 4$.
:::

[IMAGE:tr2877_q1]

::: resultat
a) $8x$ ; b) $7a$ ; c) $5y$ ; d) $4x$.
:::

::: attention Erreur fréquente
Oublier que $a = 1a$ et répondre $6a$ pour $6a + a$.
:::

## Question 2 : Deux sortes de termes

::: methode
On regroupe d'un côté les termes en lettre, de l'autre les nombres.
:::

::: etape
Pour b) : $5x + 2x = 7x$ et $1 + 6 = 7$.
:::

[IMAGE:tr2877_q2]

::: resultat
a) $6a + 3$ ; b) $7x + 7$ ; c) $4x + 6$ ; d) $2x + 2{,}4$.
:::

::: attention Erreur fréquente
Additionner un nombre et un terme en $x$ : $7x + 7$ n'est pas $14x$.
:::

## Question 3 : Réduire si c'est possible

::: methode
$x + x$ est une somme de termes en $x$ ; $x \times x$ est un carré.
:::

::: etape
$x + x = 2x$ ; $x \times x = x^2$.
:::

::: resultat
$2x$ ; $x^2$ ; $3x + 5$ ne se réduit pas.
:::

::: attention Erreur fréquente
Écrire $8x$ pour $3x + 5$.
:::

## Question 4 : Le périmètre du triangle

::: methode
Périmètre : somme des trois côtés, puis on réduit.
:::

::: etape
$x + 2x + x + 3$.
:::

[IMAGE_2]

::: resultat
$P = 4x + 3$.
:::

::: attention Erreur fréquente
Oublier le $3$ du côté $x + 3$.
:::

## Question 5 : Le périmètre pour x = 4

::: methode
On remplace $x$ par $4$ dans $4x + 3$.
:::

::: etape
$4 \times 4 + 3 = 19$.
:::

[IMAGE:tr2877_q5]

::: resultat
$P = 19$ cm.
:::

::: attention Erreur fréquente
Coller le $4$ et la valeur de $x$ : $44 + 3$.
:::

## Question 6 : La conclusion de Lina

::: methode
Un essai réussi ne prouve rien ; on cherche un contre-exemple.
:::

::: etape
$x = 2$ : $4 \times 2 + 3 = 11$ et $7 \times 2 = 14$.
:::

[IMAGE:tr2877_q6]

::: resultat
Non : pour $x = 2$, $11 \neq 14$.
:::

::: attention Erreur fréquente
Conclure « toujours vraie » après un seul essai.
:::

::: retenir
On ne regroupe que des termes de même sorte : $3x + 5x = 8x$, mais $3x + 5$ reste ainsi.
:::
"""

ETAPES[2880] = r"""
## Question 1 : Développer

::: methode
On multiplie le facteur par chaque terme de la parenthèse.
:::

::: etape
a) $5 \times x + 5 \times 4$ ; b) $3 \times 2x - 3 \times 1$ ; e) $6 \times 7 - 6 \times y$.
:::

[IMAGE:tr2880_q1]

::: resultat
a) $5x + 20$ ; b) $6x - 3$ ; c) $2{,}5x + 10$ ; d) $12 + 8a$ ; e) $42 - 6y$.
:::

::: attention Erreur fréquente
Ne multiplier que le premier terme : $5x + 4$.
:::

## Question 2 : Développer, puis réduire

::: methode
On développe d'abord, puis on regroupe les termes de même sorte.
:::

::: etape
a) $6x + 3 + x$ ; b) $18 + 6x - 2x$ ; c) $2x + 10 + 3x + 3$ ; d) $8x + 12 - 5$.
:::

::: resultat
a) $7x + 3$ ; b) $4x + 18$ ; c) $5x + 13$ ; d) $8x + 7$.
:::

::: attention Erreur fréquente
Réduire avant d'avoir développé la parenthèse.
:::

## Question 3 : La copie de Sami

::: methode
On contrôle le développement : le $5$ multiplie chaque terme.
:::

::: etape
$5(x + 3) = 5x + 15$, puis $5x + 15 + 2x = 7x + 15$.
:::

[IMAGE_1]

::: resultat
Le $3$ n'a pas été multiplié par $5$ : $5(x + 3) + 2x = 7x + 15$.
:::

::: attention Erreur fréquente
Oublier de multiplier le second terme.
:::

## Question 4 : Contrôler pour x = 10

::: methode
On remplace $x$ par $10$ dans l'expression de départ et dans le résultat.
:::

::: etape
$3 \times 21 + 10 = 73$ ; $7 \times 10 + 3 = 73$.
:::

[IMAGE:tr2880_q4]

::: resultat
$73$ dans les deux cas.
:::

::: attention Erreur fréquente
Calculer seulement le résultat, sans l'expression de départ.
:::

::: retenir
Développer, puis réduire ; contrôler avec une valeur de $x$.
:::
"""

ETAPES[2882] = r"""
## Question 1 : Lire la factorisation sur la figure

::: methode
Largeur d'un rectangle : aire $\div$ hauteur.
:::

::: etape
$6x \div 6 = x$ ; $18 \div 6 = 3$.
:::

[IMAGE_2]

::: resultat
a) $x$ et $3$ ; b) $6x + 18 = 6(x + 3)$.
:::

::: attention Erreur fréquente
Écrire $6(x + 18)$ : il faut diviser $18$ par $6$.
:::

## Question 2 : Factoriser

::: methode
On cherche un facteur commun à chaque terme et on l'écrit devant la parenthèse.
:::

::: etape
a) $5 \times x + 5 \times 3$ ; c) $5 \times 3x - 5 \times 2$ ; d) $8 \times x + 8 \times 1$.
:::

[IMAGE:tr2882_q2]

::: resultat
a) $5(x + 3)$ ; b) $9(a + b)$ ; c) $5(3x - 2)$ ; d) $8(x + 1)$ ; e) $4(3 + y)$.
:::

::: attention Erreur fréquente
Oublier le $1$ dans d) : $8 = 8 \times 1$.
:::

## Question 3 : Réduire, puis factoriser

::: methode
On réduit d'abord, puis on cherche le facteur commun.
:::

::: etape
$4x + 2x = 6x$ ; $12 + 6 = 18$ ; $6x + 18 = 6 \times x + 6 \times 3$.
:::

[IMAGE:tr2882_q3]

::: resultat
$6x + 18 = 6(x + 3)$.
:::

::: attention Erreur fréquente
S'arrêter à $2(3x + 9)$ : on peut encore sortir un $3$.
:::

## Question 4 : L'erreur d'Hugo

::: methode
On contrôle en développant le produit.
:::

::: etape
$5 \times 2x$ donne $10x$ seulement ; $5(2x + 1) = 10x + 5$.
:::

[IMAGE:tr2882_q4]

::: resultat
Il manque le $1$ : $10x + 5 = 5(2x + 1)$.
:::

::: attention Erreur fréquente
Ne pas contrôler la factorisation en développant.
:::

::: retenir
Factoriser : $ka + kb = k(a + b)$ ; on contrôle en développant.
:::
"""

ETAPES[2881] = r"""
## Question 1 : Décomposer, puis développer

::: methode
On décompose le second facteur ($100 + 2$, $100 - 1$…), puis on développe.
:::

::: etape
a) $700 + 14$ ; b) $1\,500 - 15$ ; c) $180 + 9$ ; d) $130 + 13$.
:::

[IMAGE_1]

::: resultat
a) $714$ ; b) $1\,485$ ; c) $189$ ; d) $143$.
:::

::: attention Erreur fréquente
Écrire $700 + 2$ : on oublie de multiplier le $2$ par $7$.
:::

## Question 2 : Factoriser, puis calculer

::: methode
On repère le facteur commun, puis on additionne ce qui reste.
:::

::: etape
a) $37 \times 10$ ; b) $8{,}5 \times 10$ ; c) $1{,}7 \times 100$ ; d) $5 \times 100$.
:::

[IMAGE_2]

::: resultat
a) $370$ ; b) $85$ ; c) $170$ ; d) $500$.
:::

::: attention Erreur fréquente
Dans d), oublier que $5 = 5 \times 1$ : on additionne $99 + 1$.
:::

## Question 3 : Les maillots et les shorts

::: methode
Même nombre d'articles ($12$) : on factorise par $12$.
:::

::: etape
$12 \times 19 + 12 \times 11 = 12 \times (19 + 11) = 12 \times 30$.
:::

[IMAGE:tr2881_q3]

::: resultat
$12 \times (19 + 11) = 360$ €.
:::

::: attention Erreur fréquente
Additionner $19 + 11$ sans multiplier par $12$.
:::

## Question 4 : Le calcul de Léo

::: methode
Le $6$ multiplie chaque terme de $10 + 4$.
:::

::: etape
$6 \times 10 + 6 \times 4 = 60 + 24$.
:::

[IMAGE:tr2881_q4]

::: resultat
$6 \times 14 = 60 + 24 = 84$.
:::

::: attention Erreur fréquente
Oublier de multiplier le $4$ par $6$.
:::

::: retenir
La distributivité aide à calculer de tête : $7 \times 102 = 7 \times 100 + 7 \times 2$.
:::
"""

ETAPES[2874] = r"""
## Question 1 : Tester pour x = 2

::: methode
On remplace $x$ par $2$ et on calcule chaque membre séparément.
:::

::: etape
(2) : $3 \times 6 = 18$ et $3 \times 2 + 4 = 10$ ; (5) : $10 - 2 = 8$ et $5$.
:::

[IMAGE:tr2874_q1]

::: resultat
Vraies : (1), (3), (4) ; fausses : (2), (5).
:::

::: attention Erreur fréquente
Remplacer $x$ dans un seul des deux membres.
:::

## Question 2 : Tester pour x = 5

::: methode
Même méthode avec $x = 5$.
:::

::: etape
(4) : $2 \times 5 + 4 = 14$ et $5 + 6 = 11$.
:::

[IMAGE:tr2874_q2]

::: resultat
(1) et (3) vraies ; (4) fausse ($14 \neq 11$).
:::

::: attention Erreur fréquente
Croire (4) toujours vraie parce qu'elle l'était pour $x = 2$.
:::

## Question 3 : Les égalités qui ne sont pas toujours vraies

::: methode
Un seul contre-exemple suffit.
:::

::: etape
(2) et (5) sont fausses pour $x = 2$ ; (4) est fausse pour $x = 5$.
:::

::: resultat
(2), (4) et (5) : contre-exemples $x = 2$, $x = 5$, $x = 2$.
:::

::: attention Erreur fréquente
Oublier (4), vraie pour $x = 2$ mais pas toujours.
:::

## Question 4 : Démontrer (1) et (3)

::: methode
On transforme le membre de gauche, avec la lettre.
:::

::: etape
$2(x + 3) = 2x + 2 \times 3$ ; $x + x + x = 1x + 1x + 1x$.
:::

[IMAGE_1]

::: resultat
$2(x + 3) = 2x + 6$ ; $x + x + x = (1 + 1 + 1)x = 3x$.
:::

::: attention Erreur fréquente
Croire que des essais réussis suffisent à démontrer.
:::

## Question 5 : Corriger (2) et (5)

::: methode
On développe ou on réduit le membre de gauche.
:::

::: etape
$3(x + 4) = 3x + 12$ ; $5x - x = (5 - 1)x$.
:::

::: resultat
$3(x + 4) = 3x + 12$ ; $5x - x = 4x$.
:::

::: attention Erreur fréquente
Croire que $5x - x$ vaut $5$ : on enlève un $x$, pas la lettre.
:::

## Question 6 : Pourquoi un test ne suffit pas

::: methode
Une égalité peut être vraie pour une valeur et fausse pour une autre.
:::

::: etape
(4) : $8 = 8$ pour $x = 2$, mais $14 \neq 11$ pour $x = 5$.
:::

::: resultat
(4) est vraie pour $x = 2$ mais fausse pour $x = 5$.
:::

::: attention Erreur fréquente
Confondre « vraie pour une valeur » et « vraie pour toutes ».
:::

::: retenir
« Toujours vraie » : une démonstration avec une lettre. « Fausse » : un seul contre-exemple.
:::
"""

ETAPES[2893] = r"""
## Question 1 : Deux essais

::: methode
On suit chaque programme dans l'ordre.
:::

::: etape
Avec $2$ : A : $2 \times 10 = 20$ ; B : $6 \times 3 + 2 = 20$.
:::

[IMAGE:tr2893_q1]

::: resultat
Avec $2$ : $20$ et $20$ ; avec $5$ : $38$ et $38$.
:::

::: attention Erreur fréquente
Changer l'ordre des étapes.
:::

## Question 2 : Des essais suffisent-ils ?

::: methode
Des essais ne couvrent pas tous les nombres.
:::

::: etape
Deux essais réussis ne disent rien des autres nombres.
:::

::: resultat
Non, des essais ne prouvent pas une propriété générale.
:::

::: attention Erreur fréquente
Conclure « toujours » après deux essais.
:::

## Question 3 : Avec la lettre x

::: methode
On écrit chaque étape avec $x$ ; parenthèses avant de multiplier une somme.
:::

::: etape
A : $3x$, $3x + 4$, $2(3x + 4)$. B : $x + 1$, $6(x + 1)$, $6(x + 1) + 2$.
:::

[IMAGE_2]

[IMAGE_3]

::: resultat
A : $2(3x + 4)$ ; B : $6(x + 1) + 2$.
:::

::: attention Erreur fréquente
Écrire $2 \times 3x + 4$ sans parenthèses.
:::

## Question 4 : Démontrer

::: methode
On développe, puis on réduit chaque expression.
:::

::: etape
$2(3x + 4) = 6x + 8$ ; $6(x + 1) + 2 = 6x + 6 + 2$.
:::

::: resultat
Les deux valent $6x + 8$ : Malik a raison.
:::

::: attention Erreur fréquente
Oublier le $+ 2$ final du programme B.
:::

## Question 5 : Le programme C

::: methode
On teste avec un nombre simple : $0$.
:::

::: etape
A : $3 \times 0 + 4 = 4$, puis $8$. C : $0 + 4 = 4$, puis $24$.
:::

[IMAGE:tr2893_q5]

::: resultat
Non : avec $0$, A donne $8$ et C donne $24$.
:::

::: attention Erreur fréquente
Croire que les mêmes nombres ($4$, $6$…) donnent le même programme.
:::

## Question 6 : Obtenir 50 avec le programme A

::: methode
On remonte le programme avec les opérations inverses.
:::

::: etape
$50 \div 2 = 25$ ; $25 - 4 = 21$ ; $21 \div 3 = 7$.
:::

[IMAGE:tr2893_q6]

::: resultat
Il faut choisir $7$.
:::

::: attention Erreur fréquente
Remonter dans le même ordre au lieu de l'ordre inverse.
:::

::: retenir
Des essais ne prouvent rien ; un calcul avec la lettre $x$ démontre.
:::
"""

ETAPES[2887] = r"""
## Question 1 : Trois exemples

::: methode
On calcule chaque somme et on la compare au nombre du milieu.
:::

::: etape
$7 + 8 + 9 = 24 = 3 \times 8$.
:::

[IMAGE:tr2887_q1]

::: resultat
$24$, $39$, $93$ : multiples de $3$ (triple du nombre du milieu).
:::

::: attention Erreur fréquente
Croire la propriété démontrée après trois exemples.
:::

## Question 2 : Écrire les trois entiers avec une lettre

::: methode
Des entiers consécutifs augmentent de $1$.
:::

::: etape
$n$, puis $n + 1$, puis $n + 2$.
:::

::: resultat
$n + 1$ et $n + 2$.
:::

::: attention Erreur fréquente
Écrire $n$, $2n$, $3n$.
:::

## Question 3 : La démonstration

::: methode
On réduit la somme, puis on factorise par $3$.
:::

::: etape
$n + n + 1 + n + 2 = 3n + 3$.
:::

[IMAGE_1]

::: resultat
$n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1)$, multiple de $3$.
:::

::: attention Erreur fréquente
Oublier les $1$ et $2$ : écrire $n + n + n$.
:::

## Question 4 : Une somme de 141

::: methode
La somme vaut $3$ fois le nombre du milieu : on divise par $3$.
:::

::: etape
$141 \div 3 = 47$.
:::

[IMAGE:tr2887_q4]

::: resultat
$46$, $47$ et $48$.
:::

::: attention Erreur fréquente
Prendre $47$ comme le plus petit des trois nombres.
:::

## Question 5 : Une somme de 100 ?

::: methode
La somme doit être un multiple de $3$.
:::

::: etape
$99 = 3 \times 33$ et $102 = 3 \times 34$ : $100$ est entre les deux.
:::

[IMAGE:tr2887_q5]

::: resultat
Non, car $100$ n'est pas un multiple de $3$.
:::

::: attention Erreur fréquente
Chercher au hasard au lieu d'utiliser la démonstration.
:::

## Question 6 : L'affirmation de Zoé

::: methode
Un seul contre-exemple suffit.
:::

::: etape
$1 + 2 + 3 + 4 = 10$, et $10$ n'est pas dans la table de $4$.
:::

::: resultat
Non : $1 + 2 + 3 + 4 = 10$.
:::

::: attention Erreur fréquente
Étendre la règle des trois entiers à quatre entiers sans vérifier.
:::

::: retenir
Pour démontrer, on écrit les nombres avec une lettre : $n$, $n + 1$, $n + 2$.
:::
"""

ETAPES[2888] = r"""
## Question 1 : La longueur du jardin

::: methode
On additionne les longueurs des trois parties.
:::

::: etape
$x + x + 3$.
:::

[IMAGE:tr2888_q1]

::: resultat
$2x + 3$ m.
:::

::: attention Erreur fréquente
Écrire $x + 3$ en oubliant une parcelle.
:::

## Question 2 : L'aire de deux façons

::: methode
Largeur $\times$ longueur, puis on développe ; ou bien on additionne les aires des parties.
:::

::: etape
$5(2x + 3) = 10x + 15$ ; $5x + 5x + 15 = 10x + 15$.
:::

[IMAGE_2]

::: resultat
a) $5(2x + 3)$ ; b) et c) $10x + 15$ m².
:::

::: attention Erreur fréquente
Écrire $5 \times 2x + 3$ sans parenthèses.
:::

## Question 3 : Le périmètre

::: methode
Deux largeurs et deux longueurs, puis on développe et on réduit.
:::

::: etape
$2 \times 5 + 2(2x + 3) = 10 + 4x + 6$.
:::

[IMAGE:tr2888_q3]

::: resultat
$P = 4x + 16$.
:::

::: attention Erreur fréquente
Oublier de doubler le $3$ : écrire $10 + 4x + 3$.
:::

## Question 4 : Pour x = 4

::: methode
On remplace $x$ par $4$ dans les deux formules.
:::

::: etape
$10 \times 4 + 15 = 55$ ; $4 \times 4 + 16 = 32$.
:::

[IMAGE:tr2888_q4]

::: resultat
Aire $55$ m², périmètre $32$ m.
:::

::: attention Erreur fréquente
Confondre les m² d'une aire et les m d'un périmètre.
:::

## Question 5 : Doubler x

::: methode
On calcule l'aire pour $x = 8$ et on la compare au double de $55$.
:::

::: etape
$10 \times 8 + 15 = 95$ et $2 \times 55 = 110$.
:::

[IMAGE:tr2888_q5]

::: resultat
Non : pour $x = 8$, l'aire vaut $95$ m², pas $110$ m².
:::

::: attention Erreur fréquente
Oublier que le compost ($15$ m²) ne change pas.
:::

## Question 6 : Un multiple de 4

::: methode
On factorise le périmètre par $4$.
:::

::: etape
$4x + 16 = 4 \times x + 4 \times 4$.
:::

::: resultat
$P = 4x + 16 = 4(x + 4)$, multiple de $4$.
:::

::: attention Erreur fréquente
Tester seulement quelques valeurs de $x$.
:::

::: retenir
Une écriture $4 \times (\ldots)$ montre qu'un nombre est un multiple de $4$.
:::
"""

ALT = {
    "tr2875_q5": "Modèles d'aire : 7 × 12 = 70 + 14 = 84 ; 5 × 8 − 5 × 3 = 40 − 15 = 25.",
    "tr2875_q6": "Cartes : produits A et E, sommes B et D, différence C.",
    "tr2873_q4": "Rectangle de 4 sur 5 + 3 : morceaux 20 et 12, aire 32.",
    "tr2873_q5": "Rectangle 4 × (x + 3) : Tom a oublié le morceau 4 × 3 = 12 ; pour x = 5, 32 ≠ 23.",
    "tr2877_q1": "Barres : 3x + 5x = 8x ; 6a + a = 7a ; 9y − 4y = 5y.",
    "tr2877_q2": "Barres 5x, 1, 2x, 6 regroupées en 7x et 7 : 7x + 7.",
    "tr2877_q5": "Triangle de côtés 4 cm, 8 cm et 7 cm : P = 19 cm.",
    "tr2877_q6": "Balances : pour x = 1, 7 et 7 ; pour x = 2, 11 et 14.",
    "tr2880_q1": "Flèches de développement : 5(x + 4) = 5x + 20 ; 3(2x − 1) = 6x − 3 ; 6(7 − y) = 42 − 6y.",
    "tr2880_q4": "Balance en équilibre pour x = 10 : 73 de chaque côté.",
    "tr2882_q2": "Modèles d'aire : 5x + 15 = 5(x + 3) et 8x + 8 = 8(x + 1).",
    "tr2882_q3": "Étapes : 4x + 12 + 2x + 6, réduit en 6x + 18, factorisé en 6(x + 3).",
    "tr2882_q4": "Rectangle 5 × (2x + 1) : morceaux 10x et 5 ; Hugo a oublié le 1.",
    "en2881": "Étiquettes : un maillot 19 €, un short 11 € ; le club en achète 12 de chaque.",
    "tr2881_q3": "Rectangle 12 × (19 + 11) : 12 × 30 = 360 €.",
    "tr2881_q4": "Rectangle 6 × (10 + 4) : morceaux 60 et 24, total 84.",
    "tr2874_q1": "Tableau pour x = 2 : (1), (3), (4) vraies ; (2), (5) fausses.",
    "tr2874_q2": "Tableau pour x = 5 : (1) et (3) vraies ; (4) fausse, 14 et 11.",
    "tr2893_q1": "Tableau : avec 2, les programmes donnent 20 et 20 ; avec 5, 38 et 38.",
    "tr2893_q5": "Chaînes avec 0 : le programme A donne 8, le programme C donne 24.",
    "tr2893_q6": "On remonte : 50, 25, 21, 7 ; contrôle : 7, 21, 25, 50.",
    "en2887": "Droite graduée de 4 à 12 : 7, 8 et 9 sont trois entiers qui se suivent.",
    "tr2887_q1": "Tableau : 7 + 8 + 9 = 24 = 3 × 8 ; 39 = 3 × 13 ; 93 = 3 × 31.",
    "tr2887_q4": "Droite graduée : 46 + 47 + 48 = 141 ; le milieu est 141 ÷ 3 = 47.",
    "tr2887_q5": "Droite graduée : 99 et 102 sont des multiples de 3 ; 100 est entre les deux.",
    "tr2888_q1": "Bande x, x, 3 : la longueur est 2x + 3.",
    "tr2888_q3": "Rectangle 5 sur 2x + 3 : P = 4x + 16.",
    "tr2888_q4": "Jardin pour x = 4 : parties de 20, 20 et 15 m², aire 55 m², périmètre 32 m.",
    "tr2888_q5": "Jardin pour x = 8 : 40 + 40 + 15 = 95 m², et non 110 m² ; le compost ne double pas.",
    "cours_6x13": "Rectangle 6 × (10 + 3) : morceaux 60 et 18, total 78.",
    "cours_5x20": "Rectangle 5 × (x + 4) : morceaux 5x et 20, donc 5x + 20 = 5(x + 4).",
    "cours_8x103": "Rectangle 8 × (100 + 3) : morceaux 800 et 24, total 824.",
    "cours_reduire": "Barres : 2a + 3 + 4a regroupées en 6a + 3.",
    "cours_balance": "Balances : 2x + 3 = 5x vraie pour x = 1 (5 et 5), fausse pour x = 2 (7 et 10).",
    "cours_pairs": "Points en deux rangées : 2p + 2q = 2(p + q), la somme de deux nombres pairs est paire.",
    "c_kab": "Rectangle de hauteur k et de largeur a + b : aires k × a et k × b.",
}
