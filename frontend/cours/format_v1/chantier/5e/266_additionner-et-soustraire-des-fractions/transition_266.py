# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 266 (30/11) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES). Contraintes de verif_266_origine : toute égalité écrite est recalculée (les
# erreurs d'élèves s'écrivent avec \neq), aucun produit de fractions, dénominateurs égaux ou multiples ;
# 2811 n'a plus d'en-têtes « ## Partie » dans les étapes.
SAUVEGARDE = "avant_transition_20261130"

ETAPES = {}

ETAPES[2812] = r"""
## Question 1 : Lire et additionner des neuvièmes

::: methode
Même dénominateur : on additionne les numérateurs et on garde le dénominateur.
:::

::: etape
$\dfrac{2}{9} + \dfrac{4}{9} = \dfrac{2 + 4}{9} = \dfrac{6}{9}$, puis $\dfrac{6}{9} = \dfrac{2}{3}$ (on divise par $3$).
:::

[IMAGE_2]

::: resultat
a) $\dfrac{2}{9}$ en bleu, $\dfrac{4}{9}$ en orange ; b) $\dfrac{2}{9} + \dfrac{4}{9} = \dfrac{6}{9} = \dfrac{2}{3}$.
:::

::: attention Erreur fréquente
Additionner aussi les dénominateurs : $\dfrac{2}{9} + \dfrac{4}{9} \neq \dfrac{6}{18}$.
:::

## Question 2 : Calculer avec un même dénominateur

::: methode
On garde le dénominateur, on calcule sur les numérateurs, puis on simplifie.
:::

::: etape
b) $\dfrac{13}{7} - \dfrac{6}{7} = \dfrac{7}{7} = 1$ ; d) $\dfrac{17}{15} - \dfrac{8}{15} = \dfrac{9}{15} = \dfrac{3}{5}$.
:::

[IMAGE:tr2812_q2]

::: resultat
a) $\dfrac{9}{11}$ ; b) $1$ ; c) $\dfrac{2}{3}$ ; d) $\dfrac{3}{5}$.
:::

::: attention Erreur fréquente
Oublier de simplifier : $\dfrac{8}{12}$ s'écrit $\dfrac{2}{3}$.
:::

## Question 3 : Retirer une fraction de $1$

::: methode
On écrit $1$ en dixièmes : $1 = \dfrac{10}{10}$.
:::

::: etape
$1 - \dfrac{3}{10} = \dfrac{10}{10} - \dfrac{3}{10} = \dfrac{7}{10}$
:::

[IMAGE:tr2812_q3]

::: resultat
$\dfrac{10}{10} - \dfrac{3}{10} = \dfrac{7}{10}$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{1 - 3}{10}$ : on écrit d'abord $1$ en dixièmes.
:::

## Question 4 : L'erreur de Lina

::: methode
Une somme de deux nombres positifs est plus grande que chacun d'eux.
:::

::: etape
$\dfrac{2}{5} = \dfrac{4}{10}$ et $\dfrac{3}{10}$ est plus petit : c'est impossible.
:::

[IMAGE_3]

::: resultat
$\dfrac{3}{10} < \dfrac{2}{5}$ : impossible pour une somme. $\dfrac{2}{5} + \dfrac{1}{5} = \dfrac{3}{5}$.
:::

::: attention Erreur fréquente
Additionner les dénominateurs, comme Lina.
:::

::: retenir
Même dénominateur : on additionne (ou soustrait) les numérateurs et on garde le dénominateur.
:::
"""

ETAPES[2814] = r"""
## Question 1 : Lire les barres

::: methode
Parts coloriées sur nombre de parts de chaque barre.
:::

::: etape
A : $1$ part sur $4$ ; B : $3$ parts sur $8$.
:::

::: resultat
Barre A : $\dfrac{1}{4}$ ; barre B : $\dfrac{3}{8}$.
:::

::: attention Erreur fréquente
Comparer des parts de tailles différentes : un quart vaut deux huitièmes.
:::

## Question 2 : Un quart en huitièmes

::: methode
On multiplie le numérateur et le dénominateur par $2$.
:::

::: etape
$\dfrac{1}{4} = \dfrac{1 \times 2}{4 \times 2} = \dfrac{2}{8}$
:::

[IMAGE_2]

::: resultat
$\dfrac{1}{4} = \dfrac{2}{8}$.
:::

::: attention Erreur fréquente
Multiplier seulement le dénominateur : $\dfrac{1}{8} \neq \dfrac{1}{4}$.
:::

## Question 3 : Additionner des quarts et des huitièmes

::: methode
On écrit les deux fractions en huitièmes.
:::

::: etape
$\dfrac{1}{4} + \dfrac{3}{8} = \dfrac{2}{8} + \dfrac{3}{8}$
:::

::: resultat
$\dfrac{2}{8} + \dfrac{3}{8} = \dfrac{5}{8}$.
:::

::: attention Erreur fréquente
Additionner directement : $\dfrac{1}{4} + \dfrac{3}{8} \neq \dfrac{4}{12}$.
:::

## Question 4 : Calculer de la même façon

::: methode
On transforme la fraction au plus petit dénominateur ; $2 = \dfrac{8}{4}$.
:::

::: etape
b) $\dfrac{7}{10} - \dfrac{5}{10} = \dfrac{2}{10} = \dfrac{1}{5}$ ; c) $\dfrac{9}{12} - \dfrac{5}{12} = \dfrac{4}{12} = \dfrac{1}{3}$ ; d) $\dfrac{8}{4} - \dfrac{3}{4} = \dfrac{5}{4}$.
:::

[IMAGE:tr2814_q4]

::: resultat
a) $\dfrac{9}{10}$ ; b) $\dfrac{1}{5}$ ; c) $\dfrac{1}{3}$ ; d) $\dfrac{5}{4}$.
:::

::: attention Erreur fréquente
En d), soustraire $3$ de $2$ : on écrit d'abord $2$ en quarts.
:::

::: retenir
Un dénominateur multiple de l'autre : on transforme la fraction qui a le plus petit dénominateur.
:::
"""

ETAPES[2810] = r"""
## Question 1 : Un quart en douzièmes

::: methode
$12 = 4 \times 3$ : on multiplie les deux termes par $3$.
:::

::: etape
$\dfrac{1 \times 3}{4 \times 3} = \dfrac{3}{12}$
:::

::: resultat
$\dfrac{1}{4} = \dfrac{3}{12}$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{1}{12}$ : on multiplie aussi le numérateur.
:::

## Question 2 : La fraction utilisée dans la journée

::: methode
On additionne les douzièmes, puis on simplifie.
:::

::: etape
$\dfrac{3}{12} + \dfrac{5}{12} = \dfrac{8}{12}$, et $\dfrac{8}{12} = \dfrac{2}{3}$ (on divise par $4$).
:::

[IMAGE_2]

::: resultat
$\dfrac{3}{12} + \dfrac{5}{12} = \dfrac{8}{12} = \dfrac{2}{3}$.
:::

::: attention Erreur fréquente
Additionner $\dfrac{1}{4}$ et $\dfrac{5}{12}$ sans les écrire en douzièmes.
:::

## Question 3 : La fraction restante

::: methode
Toute la réserve vaut $1 = \dfrac{3}{3}$.
:::

::: etape
$1 - \dfrac{2}{3} = \dfrac{3}{3} - \dfrac{2}{3} = \dfrac{1}{3}$
:::

::: resultat
$1 - \dfrac{2}{3} = \dfrac{1}{3}$.
:::

::: attention Erreur fréquente
Répondre $\dfrac{2}{3}$ : c'est la part utilisée.
:::

## Question 4 : Le volume restant

::: methode
Le tiers de $60$ L : on divise par $3$.
:::

::: etape
$60 \div 3 = 20$
:::

[IMAGE:tr2810_q4]

::: resultat
$20$ L.
:::

::: attention Erreur fréquente
Calculer $60 \div 12 = 5$ : ce n'est qu'une part.
:::

## Question 5 : Vérification avec les litres

::: methode
On calcule les litres de chaque moment, puis ce qui reste.
:::

::: etape
Matin : $60 \div 4 = 15$ L ; après-midi : $60 \div 12 = 5$ et $5 \times 5 = 25$ L ; $15 + 25 = 40$.
:::

::: resultat
Matin $15$ L, après-midi $25$ L : $60 - 40 = 20$ L.
:::

::: attention Erreur fréquente
Prendre les $\dfrac{5}{12}$ de ce qui reste après le matin : c'est de la réserve de $60$ L.
:::

::: retenir
Pour additionner des fractions d'une même quantité, on les écrit avec le même dénominateur.
:::
"""

ETAPES[2817] = r"""
## Question 1 : Même dénominateur

::: methode
On calcule sur les numérateurs, puis on simplifie.
:::

::: etape
a) $\dfrac{5}{12} + \dfrac{1}{12} = \dfrac{6}{12} = \dfrac{1}{2}$ ; c) $\dfrac{13}{15} - \dfrac{4}{15} = \dfrac{9}{15} = \dfrac{3}{5}$.
:::

[IMAGE:tr2817_q1]

::: resultat
a) $\dfrac{1}{2}$ ; b) $1$ ; c) $\dfrac{3}{5}$.
:::

::: attention Erreur fréquente
S'arrêter à $\dfrac{6}{12}$ sans simplifier.
:::

## Question 2 : Un dénominateur multiple de l'autre

::: methode
On transforme la fraction au plus petit dénominateur.
:::

::: etape
a) $\dfrac{6}{14} + \dfrac{9}{14} = \dfrac{15}{14}$ ; b) $\dfrac{5}{6} - \dfrac{4}{6} = \dfrac{1}{6}$ ; c) $\dfrac{7}{9} + \dfrac{3}{9} = \dfrac{10}{9}$ ; d) $\dfrac{11}{12} - \dfrac{3}{12} = \dfrac{8}{12} = \dfrac{2}{3}$.
:::

[IMAGE:tr2817_q2]

::: resultat
a) $\dfrac{15}{14}$ ; b) $\dfrac{1}{6}$ ; c) $\dfrac{10}{9}$ ; d) $\dfrac{2}{3}$ ; e) $\dfrac{9}{8}$.
:::

::: attention Erreur fréquente
Changer le dénominateur sans le numérateur : $\dfrac{2}{3} \neq \dfrac{2}{6}$.
:::

## Question 3 : Avec un nombre entier

::: methode
On écrit l'entier comme une fraction : $3 = \dfrac{12}{4}$ et $1 = \dfrac{3}{3}$.
:::

::: etape
a) $\dfrac{12}{4} - \dfrac{5}{4} = \dfrac{7}{4}$ ; b) $\dfrac{4}{3} - \dfrac{3}{3} = \dfrac{1}{3}$.
:::

[IMAGE:tr2817_q3]

::: resultat
a) $\dfrac{7}{4}$ ; b) $\dfrac{1}{3}$.
:::

::: attention Erreur fréquente
Écrire $3$ comme $3$ quarts : $3$ unités font $12$ quarts.
:::

## Question 4 : Les résultats supérieurs à $1$

::: methode
Numérateur plus grand que le dénominateur : on sépare une unité.
:::

::: etape
$\dfrac{15}{14} = \dfrac{14}{14} + \dfrac{1}{14}$ ; $\dfrac{7}{4} = \dfrac{4}{4} + \dfrac{3}{4}$.
:::

::: resultat
$\dfrac{15}{14} = 1 + \dfrac{1}{14}$ ; $\dfrac{10}{9} = 1 + \dfrac{1}{9}$ ; $\dfrac{9}{8} = 1 + \dfrac{1}{8}$ ; $\dfrac{7}{4} = 1 + \dfrac{3}{4}$.
:::

::: attention Erreur fréquente
Oublier $\dfrac{7}{4}$, qui dépasse aussi $1$.
:::

::: retenir
Un entier s'écrit comme une fraction : $1 = \dfrac{4}{4}$ et $3 = \dfrac{12}{4}$.
:::
"""

ETAPES[2818] = r"""
## Question 1 : Compléter des égalités

::: methode
On cherche ce qu'il manque au numérateur, avec le même dénominateur.
:::

::: etape
b) $\dfrac{1}{3} = \dfrac{2}{6}$ ; c) $1 = \dfrac{5}{5}$ ; d) $\dfrac{1}{2} = \dfrac{5}{10}$.
:::

[IMAGE:tr2818_q1]

::: resultat
a) $\dfrac{4}{8}$ ; b) $\dfrac{3}{6}$ ; c) $\dfrac{4}{5}$ ; d) $\dfrac{4}{10}$.
:::

::: attention Erreur fréquente
En b), soustraire sans écrire $\dfrac{1}{3}$ en sixièmes.
:::

## Question 2 : Enchaîner les calculs

::: methode
On écrit tout avec le plus grand dénominateur, puis on calcule de gauche à droite.
:::

::: etape
$A = \dfrac{4}{8} + \dfrac{6}{8} - \dfrac{5}{8} = \dfrac{5}{8}$ ; $B = \dfrac{12}{6} - \dfrac{2}{6} - \dfrac{5}{6} = \dfrac{5}{6}$.
:::

[IMAGE:tr2818_q2]

::: resultat
$A = \dfrac{5}{8}$ ; $B = \dfrac{5}{6}$.
:::

::: attention Erreur fréquente
Oublier d'écrire $2$ en sixièmes dans $B$.
:::

## Question 3 : La pyramide

::: methode
Chaque brique est la somme des deux briques du dessous.
:::

::: etape
Sommet : $\dfrac{1}{2} + \dfrac{3}{4} = \dfrac{2}{4} + \dfrac{3}{4} = \dfrac{5}{4}$.
:::

[IMAGE_2]

::: resultat
Deuxième étage : $\dfrac{1}{2}$ et $\dfrac{3}{4}$ ; sommet : $\dfrac{5}{4}$.
:::

::: attention Erreur fréquente
Oublier de simplifier les briques intermédiaires.
:::

::: retenir
Dans un enchaînement, on écrit toutes les fractions avec le même dénominateur.
:::
"""

ETAPES[2819] = r"""
## Question 1 : La copie de Tom

::: methode
On met au même dénominateur avant d'additionner.
:::

::: etape
$\dfrac{3}{4} = \dfrac{6}{8}$ ; Tom a additionné les dénominateurs.
:::

[IMAGE_1]

::: resultat
Faux (dénominateurs additionnés) : $\dfrac{6}{8} + \dfrac{1}{8} = \dfrac{7}{8}$.
:::

::: attention Erreur fréquente
Additionner les dénominateurs.
:::

## Question 2 : La copie de Sara

::: methode
On écrit $\dfrac{1}{3} = \dfrac{2}{6}$, puis on soustrait les numérateurs.
:::

::: etape
Sara a soustrait les dénominateurs ($6 - 3 = 3$).
:::

[IMAGE:tr2819_q2]

::: resultat
Faux (dénominateurs soustraits) : $\dfrac{5}{6} - \dfrac{2}{6} = \dfrac{3}{6} = \dfrac{1}{2}$.
:::

::: attention Erreur fréquente
Soustraire les dénominateurs.
:::

## Question 3 : La copie de Noé

::: methode
On vérifie chaque égalité de la ligne.
:::

::: etape
$\dfrac{3}{5} = \dfrac{6}{10}$ : Noé a oublié de multiplier le numérateur.
:::

[IMAGE:tr2819_q3]

::: resultat
Faux ($\dfrac{3}{5} \neq \dfrac{3}{10}$) : $\dfrac{6}{10} + \dfrac{1}{10} = \dfrac{7}{10}$.
:::

::: attention Erreur fréquente
Multiplier le dénominateur sans multiplier le numérateur.
:::

## Question 4 : L'affirmation d'Inès

::: methode
On calcule la somme, puis on la compare à $1$.
:::

::: etape
$\dfrac{5}{6} + \dfrac{2}{6} = \dfrac{7}{6}$ et $7 > 6$.
:::

[IMAGE:tr2819_q4]

::: resultat
Faux : la somme vaut $\dfrac{7}{6}$, plus grand que $1$.
:::

::: attention Erreur fréquente
Juger « à l'œil » sans calculer.
:::

## Question 5 : La copie de Malo

::: methode
On écrit $1 = \dfrac{7}{7}$.
:::

::: etape
$\dfrac{7}{7} - \dfrac{3}{7} = \dfrac{4}{7}$
:::

::: resultat
Juste : $\dfrac{7}{7} - \dfrac{3}{7} = \dfrac{4}{7}$.
:::

::: attention Erreur fréquente
Croire tous les calculs faux : on vérifie chacun.
:::

::: retenir
On n'additionne jamais les dénominateurs : on met d'abord les fractions au même dénominateur.
:::
"""

ETAPES[2830] = r"""
## Question 1 : Écrire en huitièmes

::: methode
On multiplie les deux termes par $4$.
:::

::: etape
$\dfrac{1}{2} = \dfrac{1 \times 4}{2 \times 4} = \dfrac{4}{8}$ et $\dfrac{3}{2} = \dfrac{12}{8}$.
:::

::: resultat
$\dfrac{1}{2} = \dfrac{4}{8}$ ; $\dfrac{3}{2} = \dfrac{12}{8}$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{3}{2}$ comme $3$ huitièmes : on multiplie aussi le numérateur.
:::

## Question 2 : Le volume servi

::: methode
On additionne les huitièmes.
:::

::: etape
$\dfrac{4}{8} + \dfrac{3}{8} = \dfrac{7}{8}$
:::

::: resultat
$\dfrac{4}{8} + \dfrac{3}{8} = \dfrac{7}{8}$ L.
:::

::: attention Erreur fréquente
Additionner $\dfrac{1}{2}$ et $\dfrac{3}{8}$ sans les écrire en huitièmes.
:::

## Question 3 : Le volume restant

::: methode
On retire le volume servi du contenu de la bouteille.
:::

::: etape
$\dfrac{12}{8} - \dfrac{7}{8} = \dfrac{5}{8}$
:::

[IMAGE_2]

::: resultat
$\dfrac{12}{8} - \dfrac{7}{8} = \dfrac{5}{8}$ L.
:::

::: attention Erreur fréquente
Partir de $1$ L : la bouteille contient $\dfrac{3}{2}$ L.
:::

## Question 4 : Des verres de $\dfrac{1}{4}$ L

::: methode
$\dfrac{1}{4} = \dfrac{2}{8}$ : chaque verre retire $2$ huitièmes.
:::

::: etape
$\dfrac{5}{8} - \dfrac{2}{8} - \dfrac{2}{8} = \dfrac{1}{8}$ ; un troisième verre demanderait $\dfrac{2}{8}$.
:::

[IMAGE:tr2830_q4]

::: resultat
$2$ verres ($\dfrac{4}{8}$ L) ; il reste $\dfrac{1}{8}$ L.
:::

::: attention Erreur fréquente
Compter $3$ verres : il ne reste qu'un huitième.
:::

## Question 5 : Conversion en centilitres

::: methode
$1$ L $= 100$ cL : un huitième de litre, c'est $100 \div 8$ cL.
:::

::: etape
$100 \div 8 = 12{,}5$
:::

::: resultat
$100 \div 8 = 12{,}5$ cL.
:::

::: attention Erreur fréquente
Répondre $8$ cL : on divise $100$ par $8$.
:::

::: retenir
Pour additionner ou soustraire, on écrit d'abord toutes les fractions avec le même dénominateur.
:::
"""

ETAPES[2824] = r"""
## Question 1 : Lundi ou mardi ?

::: methode
On écrit les deux fractions en douzièmes.
:::

::: etape
$\dfrac{1}{3} = \dfrac{4}{12}$ et $4 < 5$.
:::

::: resultat
Oui : $\dfrac{1}{3} = \dfrac{4}{12} < \dfrac{5}{12}$.
:::

::: attention Erreur fréquente
Croire lundi plus grand parce que $3 < 12$.
:::

## Question 2 : Lundi et mardi

::: methode
On additionne les douzièmes, puis on simplifie.
:::

::: etape
$\dfrac{4}{12} + \dfrac{5}{12} = \dfrac{9}{12}$ et $\dfrac{9}{12} = \dfrac{3}{4}$.
:::

[IMAGE_2]

::: resultat
$\dfrac{4}{12} + \dfrac{5}{12} = \dfrac{9}{12} = \dfrac{3}{4}$.
:::

::: attention Erreur fréquente
Additionner les dénominateurs : $\dfrac{1}{3} + \dfrac{5}{12} \neq \dfrac{6}{15}$.
:::

## Question 3 : Le nombre de pages

::: methode
Les trois quarts de $240$ : on divise par $4$, puis on multiplie par $3$.
:::

::: etape
$240 \div 4 = 60$ ; $3 \times 60 = 180$.
:::

::: resultat
$180$ pages.
:::

::: attention Erreur fréquente
Calculer $240 \div 3$.
:::

## Question 4 : Mercredi

::: methode
Pages lues sur pages du livre, puis on simplifie.
:::

::: etape
$\dfrac{40}{240} = \dfrac{4}{24} = \dfrac{1}{6}$ et $\dfrac{1}{6} = \dfrac{2}{12}$.
:::

::: resultat
$\dfrac{40}{240} = \dfrac{1}{6} = \dfrac{2}{12}$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{1}{40}$ : on rapporte $40$ pages aux $240$ pages.
:::

## Question 5 : Ce qui reste à lire

::: methode
On retire du livre entier ce qui est lu.
:::

::: etape
$\dfrac{12}{12} - \dfrac{9}{12} - \dfrac{2}{12} = \dfrac{1}{12}$ ; $240 \div 12 = 20$.
:::

[IMAGE:tr2824_q5]

::: resultat
$\dfrac{1}{12}$ du livre, soit $20$ pages.
:::

::: attention Erreur fréquente
Oublier les pages lues mercredi.
:::

::: retenir
Des fractions d'une même quantité s'additionnent une fois écrites au même dénominateur.
:::
"""

ETAPES[2815] = r"""
## Question 1 : Écrire en huitièmes

::: methode
$8 = 2 \times 4 = 4 \times 2$ : on transforme chaque fraction.
:::

::: etape
$\dfrac{1}{2} = \dfrac{4}{8}$ ; $\dfrac{1}{4} = \dfrac{2}{8}$ ; $\dfrac{1}{8}$ ne change pas.
:::

::: resultat
$\dfrac{4}{8}$, $\dfrac{2}{8}$ et $\dfrac{1}{8}$.
:::

::: attention Erreur fréquente
Écrire un demi comme $2$ huitièmes : il en vaut $4$.
:::

## Question 2 : Sport, théâtre ou musique

::: methode
On additionne les huitièmes.
:::

::: etape
$\dfrac{4}{8} + \dfrac{2}{8} + \dfrac{1}{8} = \dfrac{7}{8}$
:::

[IMAGE_2]

::: resultat
$\dfrac{7}{8}$.
:::

::: attention Erreur fréquente
Additionner les dénominateurs : $\dfrac{1}{2} + \dfrac{1}{4} + \dfrac{1}{8} \neq \dfrac{3}{14}$.
:::

## Question 3 : Les échecs

::: methode
Les échecs complètent jusqu'à $1 = \dfrac{8}{8}$.
:::

::: etape
$\dfrac{8}{8} - \dfrac{7}{8} = \dfrac{1}{8}$ ; $40 \div 8 = 5$.
:::

::: resultat
$\dfrac{1}{8}$ des élèves, soit $5$ élèves.
:::

::: attention Erreur fréquente
Répondre $\dfrac{7}{8}$ : c'est la part des trois autres activités.
:::

## Question 4 : Sport et théâtre

::: methode
On écrit en quarts : $\dfrac{1}{2} = \dfrac{2}{4}$.
:::

::: etape
$\dfrac{2}{4} - \dfrac{1}{4} = \dfrac{1}{4}$ ; $40 \div 4 = 10$.
:::

[IMAGE:tr2815_q4]

::: resultat
$\dfrac{1}{4}$ : l'écart entre le sport et le théâtre, soit $10$ élèves.
:::

::: attention Erreur fréquente
Y voir une activité : c'est un écart entre deux activités.
:::

## Question 5 : Vérification

::: methode
On calcule chaque effectif, puis le total.
:::

::: etape
$40 \div 2 = 20$ ; $40 \div 4 = 10$ ; $40 \div 8 = 5$ ; échecs $5$.
:::

::: resultat
Sport $20$, théâtre $10$, musique $5$, échecs $5$ : total $40$.
:::

::: attention Erreur fréquente
Oublier les échecs dans le total.
:::

::: retenir
Les fractions de toutes les parts d'un tout ont pour somme $1$.
:::
"""

ETAPES[2811] = r"""
## Question 1 : Un tiers en neuvièmes

::: methode
$9 = 3 \times 3$ : on multiplie les deux termes par $3$.
:::

::: etape
$\dfrac{1 \times 3}{3 \times 3} = \dfrac{3}{9}$
:::

::: resultat
$\dfrac{1}{3} = \dfrac{3}{9}$.
:::

::: attention Erreur fréquente
Écrire un neuvième : on multiplie aussi le numérateur.
:::

## Question 2 : Avant le goûter

::: methode
On additionne les neuvièmes.
:::

::: etape
$\dfrac{4}{9} + \dfrac{3}{9} = \dfrac{7}{9}$
:::

::: resultat
$\dfrac{4}{9} + \dfrac{3}{9} = \dfrac{7}{9}$.
:::

::: attention Erreur fréquente
Additionner les dénominateurs : $\dfrac{4}{9} + \dfrac{1}{3} \neq \dfrac{5}{12}$.
:::

## Question 3 : Après le goûter

::: methode
Le reste complète jusqu'à $\dfrac{9}{9}$ ; une part vaut $18 \div 9 = 2$ km.
:::

::: etape
$\dfrac{9}{9} - \dfrac{7}{9} = \dfrac{2}{9}$ ; $2 \times 2 = 4$ km.
:::

[IMAGE_2]

::: resultat
$\dfrac{2}{9}$ du parcours, soit $4$ km.
:::

::: attention Erreur fréquente
Oublier de convertir en kilomètres.
:::

## Question 4 : L'affirmation de Léna

::: methode
On compare la distance du matin à la moitié du parcours.
:::

::: etape
Matin : $4 \times 2 = 8$ km ; moitié : $18 \div 2 = 9$ km.
:::

::: resultat
Non : $8$ km le matin, moins que $9$ km.
:::

::: attention Erreur fréquente
Conclure sans calculer les distances.
:::

## Question 5 : L'eau bue avant le goûter

::: methode
On écrit en dixièmes : $\dfrac{1}{2} = \dfrac{5}{10}$.
:::

::: etape
$\dfrac{3}{10} + \dfrac{5}{10} = \dfrac{8}{10}$ et $\dfrac{8}{10} = \dfrac{4}{5}$.
:::

::: resultat
$\dfrac{3}{10} + \dfrac{5}{10} = \dfrac{8}{10} = \dfrac{4}{5}$ L.
:::

::: attention Erreur fréquente
Oublier de simplifier.
:::

## Question 6 : L'eau qui reste

::: methode
On retire de $1$ L ce qui est bu ; $1$ L $= 100$ cL.
:::

::: etape
$\dfrac{5}{5} - \dfrac{4}{5} = \dfrac{1}{5}$ ; $100 \div 5 = 20$.
:::

::: resultat
$\dfrac{1}{5}$ L, soit $20$ cL.
:::

::: attention Erreur fréquente
Répondre $\dfrac{4}{5}$ : c'est l'eau bue.
:::

## Question 7 : Assez d'eau ?

::: methode
On convertit un quart de litre en centilitres et on compare.
:::

::: etape
$100 \div 4 = 25$ et $25 > 20$.
:::

[IMAGE:tr2811_q7]

::: resultat
Non : $\dfrac{1}{4}$ L $= 25$ cL, plus que $20$ cL.
:::

::: attention Erreur fréquente
Croire qu'un quart est plus petit qu'un cinquième parce que $4 < 5$.
:::

::: retenir
Pour comparer avec ce qui reste, on convertit dans la même unité.
:::
"""

ALT = {
    "tr2812_q2": "Barres : 5/11 + 4/11 = 9/11 et 7/12 + 1/12 = 8/12 = 2/3.",
    "tr2812_q3": "Barre de 10 dixièmes : on retire 3 dixièmes, il en reste 7.",
    "tr2814_q4": "Barres : 1/5 = 2/10, puis 2/10 + 7/10 = 9/10.",
    "tr2810_q4": "Réserve de 60 L en 12 parts de 5 L : matin 3 parts, après-midi 5 parts, reste 4 parts = 20 L.",
    "tr2817_q1": "Deux unités en huitièmes : 11/8 − 3/8 = 8/8 = 1.",
    "tr2817_q2": "Deux unités en huitièmes : 4/8 + 3/8 + 2/8 = 9/8.",
    "tr2817_q3": "Trois unités en quarts : on retire 5 quarts de 12 quarts, il en reste 7.",
    "tr2818_q1": "Barres : 1/5 + 4/5 = 1 et 5/10 + 4/10 = 9/10.",
    "tr2818_q2": "Barres en huitièmes : 4/8 + 6/8 = 10/8, puis 10/8 − 5/8 = 5/8.",
    "tr2819_q2": "Barre en sixièmes : 5/6 − 2/6 = 3/6 = 1/2.",
    "tr2819_q3": "Barres : 3/5 = 6/10, à côté de 3/10, bien plus court.",
    "tr2819_q4": "Barre en sixièmes : 5/6 + 2/6 = 7/6 dépasse l'unité.",
    "tr2830_q4": "Les 5/8 L restants : deux verres de 2/8 L, il reste 1/8 L.",
    "tr2824_q5": "Livre en 12 parts de 20 pages : lundi 4, mardi 5, mercredi 2, reste 1 part = 20 pages.",
    "tr2815_q4": "Barres en quarts : sport 2/4, théâtre 1/4, écart 1/4 = 10 élèves.",
    "tr2811_q7": "Gourde de 1 L en 10 parts : matin 3, après-midi 5, reste 20 cL, moins que 1/4 L = 25 cL.",
    "cours_soustraction": "Barre en huitièmes : 7/8 − 3/8 = 4/8 = 1/2.",
    "cours_un_moins": "Barre en dixièmes : 1 − 3/10 = 10/10 − 3/10 = 7/10.",
    "cours_entier": "Deux unités en quarts : 2 − 3/4 = 8/4 − 3/4 = 5/4.",
    "cours_erreur": "Barres : 2/5 + 1/5 = 3/5, et 3/10 plus petit que 2/5 ne peut pas être la somme.",
    "cours_superieur1": "Deux unités en quarts : 3/4 + 2/4 = 5/4 = 1 + 1/4.",
    "cours_simplifier": "Barres : 6/9 = 2/3.",
    "cours_meme_den": "Barre en huitièmes : 3/8 + 2/8 = 5/8.",
    "cours_multiple": "Barres : 2/3 = 4/6, puis 4/6 + 1/6 = 5/6.",
    "cours_gateau": "Gâteau en sixièmes : Léa 1/6, Hugo 1/3 = 2/6, reste 3/6 = 1/2.",
    "cours_terrain": "Terrain de 300 m² en dixièmes : potager 4/10, pelouse 3/10, fleurs 3/10.",
}
