# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 284 (6e, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 6e avait déjà 10 exercices : aucun retrait.
# verif_284_origine : égalités, comparaisons, sommes, produits et fractions de quantités en fractions exactes.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3294: "tr3294_enonce", 3296: "tr3296_enonce", 3293: "tr3293_enonce", 3299: "tr3299_enonce",
          3301: "tr3301_enonce", 3306: "tr3306_enonce", 3295: "tr3295_enonce", 3297: "tr3297_enonce",
          3300: "tr3300_enonce", 3312: "tr3312_enonce"}

ETAPES = {}

ETAPES[3294] = r"""
## Question 1 : Compléter des égalités

::: methode
Multiplier en haut et en bas par le même nombre.
:::

::: etape
$3 \times 4 = 12$, donc $2 \times 4 = 8$. $5 \times 3 = 15$, donc $4 \times 3 = 12$.
:::

[IMAGE_1]

::: resultat
$\dfrac{2}{3} = \dfrac{8}{12}$ et $\dfrac{5}{4} = \dfrac{15}{12}$.
:::

::: attention Erreur fréquente
Multiplier seulement le dénominateur.
:::

## Question 2 : Simplifier

::: methode
Diviser en haut et en bas par un diviseur commun.
:::

::: etape
$12$ et $18$ : par $6$. $15$ et $25$ : par $5$.
:::

::: resultat
$\dfrac{12}{18} = \dfrac{2}{3}$ ; $\dfrac{15}{25} = \dfrac{3}{5}$.
:::

::: attention Erreur fréquente
S'arrêter à $\dfrac{6}{9}$ sans finir.
:::

## Question 3 : Simplifier $\dfrac{24}{36}$

::: methode
Une étape avec le plus grand diviseur, ou plusieurs petites.
:::

::: etape
$\div 12$ ; ou $\div 2$, $\div 2$, $\div 3$.
:::

[IMAGE:tr3294_q3_corrige]

::: resultat
$\dfrac{24}{36} = \dfrac{2}{3}$.
:::

::: attention Erreur fréquente
Diviser le numérateur et le dénominateur par deux nombres différents.
:::

## Question 4 : Égales à $\dfrac{2}{3}$

::: methode
Simplifier chaque fraction.
:::

::: etape
$\dfrac{6}{9}$, $\dfrac{10}{15}$, $\dfrac{14}{21}$ donnent $\dfrac{2}{3}$ ; $\dfrac{4}{5}$ non.
:::

::: resultat
$\dfrac{6}{9}$, $\dfrac{10}{15}$ et $\dfrac{14}{21}$.
:::

::: attention Erreur fréquente
Garder $\dfrac{4}{5}$ parce que $4$ est pair.
:::

## Question 5 : L'égalité de Tom

::: methode
Seules la multiplication et la division conservent la fraction.
:::

::: etape
$\dfrac{3}{5} = 0{,}6$ et $\dfrac{5}{7}$ dépasse $0{,}7$.
:::

[IMAGE_2]

::: resultat
Non : on ne peut pas ajouter le même nombre.
:::

::: attention Erreur fréquente
Croire qu'ajouter en haut et en bas ne change rien.
:::

::: retenir
$\dfrac{a}{b} = \dfrac{a \times k}{b \times k}$ : multiplier ou diviser, jamais ajouter.
:::
"""

ETAPES[3296] = r"""
## Question 1 : Même dénominateur

::: methode
Comparer les numérateurs.
:::

::: etape
$5 > 4$.
:::

::: resultat
$\dfrac{5}{7} > \dfrac{4}{7}$.
:::

::: attention Erreur fréquente
Croire qu'elles sont égales parce que le dénominateur est le même.
:::

## Question 2 : Même numérateur

::: methode
Le plus petit dénominateur donne les plus grandes parts.
:::

::: etape
Les cinquièmes sont plus grands que les huitièmes.
:::

[IMAGE_2]

::: resultat
$\dfrac{3}{5} > \dfrac{3}{8}$.
:::

::: attention Erreur fréquente
Choisir $\dfrac{3}{8}$ parce que $8 > 5$.
:::

## Question 3 : Comparer à $1$

::: methode
Numérateur plus grand que le dénominateur : plus grand que $1$.
:::

::: etape
$\dfrac{7}{6} > 1$ et $\dfrac{9}{10} < 1$.
:::

[IMAGE_3]

::: resultat
$\dfrac{7}{6} > \dfrac{9}{10}$.
:::

::: attention Erreur fréquente
Comparer $7$ et $9$.
:::

## Question 4 : Même dénominateur à fabriquer

::: methode
$12$ est un multiple de $3$.
:::

::: etape
$\dfrac{2}{3} = \dfrac{8}{12}$, et $8 > 7$.
:::

[IMAGE:tr3296_q4_corrige]

::: resultat
$\dfrac{2}{3} > \dfrac{7}{12}$.
:::

::: attention Erreur fréquente
Multiplier seulement le dénominateur : $\dfrac{2}{12}$.
:::

## Question 5 : Ranger quatre fractions

::: methode
Tout écrire en douzièmes.
:::

::: etape
$\dfrac{10}{12}$, $\dfrac{8}{12}$, $\dfrac{9}{12}$, $\dfrac{7}{12}$.
:::

[IMAGE_1]

::: resultat
$\dfrac{7}{12} < \dfrac{2}{3} < \dfrac{3}{4} < \dfrac{5}{6}$.
:::

::: attention Erreur fréquente
Ranger selon les dénominateurs.
:::

::: retenir
Choisir la méthode : même dénominateur, même numérateur, comparer à $1$.
:::
"""

ETAPES[3293] = r"""
## Question 1 : Un quart

::: methode
Partager $60$ en $4$.
:::

::: etape
$60 \div 4 = 15$.
:::

::: resultat
$15$ L.
:::

::: attention Erreur fréquente
Diviser par $2$ deux fois de travers : $60 \div 2 = 30$, puis s'arrêter.
:::

## Question 2 : Les trois quarts

::: methode
Un quart, puis trois quarts.
:::

::: etape
$15 \times 3 = 45$.
:::

[IMAGE_1]

::: resultat
$45$ L.
:::

::: attention Erreur fréquente
Répondre $15$ : ce n'est qu'un quart.
:::

## Question 3 : Les deux cinquièmes

::: methode
$60 \div 5$, puis $\times 2$.
:::

::: etape
$12 \times 2 = 24$.
:::

[IMAGE_2]

::: resultat
$24$ L.
:::

::: attention Erreur fréquente
Calculer $60 \div 2 \times 5$.
:::

## Question 4 : Lundi ou mardi ?

::: methode
En litres, ou en douzièmes.
:::

::: etape
$40$ L et $45$ L ; $\dfrac{8}{12} < \dfrac{9}{12}$.
:::

[IMAGE:tr3293_q4_corrige]

::: resultat
Mardi.
:::

::: attention Erreur fréquente
Choisir lundi parce que $3 > 4$ est faux… et comparer les dénominateurs.
:::

## Question 5 : $50$ L

::: methode
$50$ sur $60$, puis simplifier.
:::

::: etape
$\dfrac{50}{60} = \dfrac{5}{6}$.
:::

[IMAGE_3]

::: resultat
$\dfrac{5}{6}$ du réservoir.
:::

::: attention Erreur fréquente
Écrire $\dfrac{60}{50}$.
:::

::: retenir
$\dfrac{a}{b}$ de $N$ : $(N \div b) \times a$.
:::
"""

ETAPES[3299] = r"""
## Question 1 : Même dénominateur

::: methode
Additionner ou soustraire les numérateurs ; garder le dénominateur.
:::

::: etape
$2 + 3 = 5$ ; $5 - 2 = 3$, et $\dfrac{3}{9} = \dfrac{1}{3}$.
:::

::: resultat
$\dfrac{5}{7}$ ; $\dfrac{1}{3}$.
:::

::: attention Erreur fréquente
Additionner aussi les dénominateurs : $\dfrac{5}{14}$.
:::

## Question 2 : $\dfrac{1}{2} + \dfrac{1}{4}$

::: methode
Écrire $\dfrac{1}{2}$ en quarts.
:::

::: etape
$\dfrac{2}{4} + \dfrac{1}{4}$.
:::

[IMAGE_1]

::: resultat
$\dfrac{3}{4}$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{2}{6}$.
:::

## Question 3 : $\dfrac{5}{6} - \dfrac{1}{3}$

::: methode
Écrire $\dfrac{1}{3}$ en sixièmes.
:::

::: etape
$\dfrac{5}{6} - \dfrac{2}{6} = \dfrac{3}{6}$.
:::

[IMAGE_2]

::: resultat
$\dfrac{1}{2}$.
:::

::: attention Erreur fréquente
Oublier de simplifier $\dfrac{3}{6}$.
:::

## Question 4 : $\dfrac{3}{4} + \dfrac{3}{8}$

::: methode
Écrire $\dfrac{3}{4}$ en huitièmes.
:::

::: etape
$\dfrac{6}{8} + \dfrac{3}{8} = \dfrac{9}{8}$.
:::

[IMAGE_3]

::: resultat
$\dfrac{9}{8}$, plus grand que $1$.
:::

::: attention Erreur fréquente
Croire qu'une somme de fractions reste plus petite que $1$.
:::

## Question 5 : L'erreur de Léo

::: methode
Comparer son résultat à l'une des deux fractions.
:::

::: etape
$\dfrac{2}{6}$ est plus petit que $\dfrac{1}{2}$ : impossible pour une somme.
:::

[IMAGE:tr3299_q5_corrige]

::: resultat
Il a additionné les dénominateurs ; la réponse est $\dfrac{3}{4}$.
:::

::: attention Erreur fréquente
Ne pas contrôler l'ordre de grandeur.
:::

::: retenir
On additionne des parts **de même taille** : le dénominateur ne s'additionne pas.
:::
"""

ETAPES[3301] = r"""
## Question 1 : Tout en quarts

::: methode
$1 = \dfrac{4}{4}$, $2 = \dfrac{8}{4}$.
:::

::: etape
$1 + \dfrac{1}{2} = \dfrac{4}{4} + \dfrac{2}{4}$ ; $2 + \dfrac{1}{4} = \dfrac{8}{4} + \dfrac{1}{4}$.
:::

[IMAGE:tr3301_q1_corrige]

::: resultat
$\dfrac{7}{4}$, $\dfrac{6}{4}$, $\dfrac{5}{4}$, $\dfrac{9}{4}$, $\dfrac{11}{4}$.
:::

::: attention Erreur fréquente
Écrire $1 + \dfrac{1}{2} = \dfrac{2}{4}$.
:::

## Question 2 : L'ordre croissant

::: methode
Comparer les numérateurs.
:::

::: etape
$5 < 6 < 7 < 9 < 11$.
:::

::: resultat
$\dfrac{5}{4} < 1 + \dfrac{1}{2} < \dfrac{7}{4} < 2 + \dfrac{1}{4} < \dfrac{11}{4}$.
:::

::: attention Erreur fréquente
Ranger selon l'écriture au lieu de la valeur.
:::

## Question 3 : Sur la demi-droite

::: methode
Chaque graduation vaut un quart.
:::

::: etape
De $\dfrac{5}{4}$ à $\dfrac{11}{4}$ : entre $1$ et $3$.
:::

[IMAGE_1]

::: resultat
Les cinq points, rangés de gauche à droite.
:::

::: attention Erreur fréquente
Compter les graduations depuis $1$ au lieu de $0$.
:::

## Question 4 : $\dfrac{11}{4}$

::: methode
Division euclidienne : $11 = 4 \times 2 + 3$.
:::

::: etape
$\dfrac{11}{4} = 2 + \dfrac{3}{4}$.
:::

::: resultat
Entre $2$ et $3$.
:::

::: attention Erreur fréquente
Écrire $11 + \dfrac{1}{4}$.
:::

## Question 5 : Entre $\dfrac{7}{4}$ et $\dfrac{9}{4}$

::: methode
Chercher un numérateur entre $7$ et $9$.
:::

::: etape
$8$ : $\dfrac{8}{4}$.
:::

[IMAGE:tr3301_q5_corrige]

::: resultat
$\dfrac{8}{4} = 2$.
:::

::: attention Erreur fréquente
Proposer $\dfrac{8}{8}$, qui vaut $1$.
:::

::: retenir
Un même dénominateur permet de ranger et de placer facilement.
:::
"""

ETAPES[3306] = r"""
## Question 1 : Deux produits

::: methode
Multiplier le numérateur seulement.
:::

::: etape
$\dfrac{6}{5}$ ; $\dfrac{12}{8} = \dfrac{3}{2}$.
:::

::: resultat
$\dfrac{6}{5}$ et $\dfrac{3}{2}$.
:::

::: attention Erreur fréquente
Multiplier aussi le dénominateur.
:::

## Question 2 : Une addition répétée

::: methode
$3 \times$ : trois fois la même fraction.
:::

::: etape
$\dfrac{2}{5} + \dfrac{2}{5} + \dfrac{2}{5} = \dfrac{6}{5}$.
:::

[IMAGE_1]

::: resultat
Trois fois deux cinquièmes font six cinquièmes.
:::

::: attention Erreur fréquente
Écrire $\dfrac{6}{15}$.
:::

## Question 3 : Fraction d'un nombre

::: methode
Diviser par le dénominateur, puis multiplier.
:::

::: etape
$12 \div 3 \times 2 = 8$ ; $10 \div 4 \times 3 = 7{,}5$.
:::

[IMAGE_2]

::: resultat
$8$ et $7{,}5$.
:::

::: attention Erreur fréquente
Diviser par le numérateur.
:::

## Question 4 : Six bouteilles

::: methode
$6 \times \dfrac{3}{4}$.
:::

::: etape
$\dfrac{18}{4} = \dfrac{9}{2} = 4{,}5$.
:::

[IMAGE:tr3306_q4_corrige]

::: resultat
$4{,}5$ L.
:::

::: attention Erreur fréquente
Répondre $\dfrac{18}{24}$.
:::

## Question 5 : La méthode d'Inès

::: methode
Tester : $\dfrac{10}{35}$ se simplifie en $\dfrac{2}{7}$.
:::

::: etape
Elle n'a rien multiplié du tout.
:::

::: resultat
Non : $5 \times \dfrac{2}{7} = \dfrac{10}{7}$.
:::

::: attention Erreur fréquente
Multiplier le dénominateur aussi.
:::

::: retenir
$k \times \dfrac{a}{b} = \dfrac{k \times a}{b}$.
:::
"""

ETAPES[3295] = r"""
## Question 1 : Le jour le plus gourmand

::: methode
Tout en huitièmes.
:::

::: etape
$\dfrac{3}{8}$, $\dfrac{2}{8}$, $\dfrac{1}{8}$.
:::

::: resultat
Lundi.
:::

::: attention Erreur fréquente
Choisir mardi parce que $4 < 8$.
:::

## Question 2 : Le total

::: methode
Additionner en huitièmes.
:::

::: etape
$\dfrac{3}{8} + \dfrac{2}{8} + \dfrac{1}{8} = \dfrac{6}{8}$.
:::

[IMAGE_1]

::: resultat
$\dfrac{3}{4}$ du réservoir.
:::

::: attention Erreur fréquente
Additionner les dénominateurs.
:::

## Question 3 : Ce qui reste

::: methode
$1$ moins la part utilisée.
:::

::: etape
$\dfrac{4}{4} - \dfrac{3}{4}$.
:::

::: resultat
$\dfrac{1}{4}$.
:::

::: attention Erreur fréquente
Répondre la part utilisée.
:::

## Question 4 : En litres

::: methode
$\dfrac{3}{4}$ et $\dfrac{1}{4}$ de $80$.
:::

::: etape
$80 \div 4 = 20$ ; $20 \times 3 = 60$.
:::

::: resultat
$60$ L utilisés, $20$ L restants.
:::

::: attention Erreur fréquente
Oublier de vérifier : $60 + 20 = 80$.
:::

## Question 5 : Jeudi

::: methode
Comparer ce qu'il faut et ce qui reste.
:::

::: etape
$\dfrac{3}{8}$ de $80 = 30$ L ; il reste $\dfrac{2}{8}$, $20$ L.
:::

[IMAGE:tr3295_q5_corrige]

::: resultat
Non, sans remplir le réservoir.
:::

::: attention Erreur fréquente
Comparer $\dfrac{3}{8}$ au réservoir plein.
:::

::: retenir
Le tout vaut $1$ : ce qui reste, c'est $1$ moins ce qui est pris.
:::
"""

ETAPES[3297] = r"""
## Question 1 : La serre C

::: methode
$1$ moins les deux parts, en dixièmes.
:::

::: etape
$\dfrac{10}{10} - \dfrac{4}{10} - \dfrac{3}{10}$.
:::

[IMAGE_1]

::: resultat
$\dfrac{3}{10}$.
:::

::: attention Erreur fréquente
Additionner $\dfrac{2}{5} + \dfrac{3}{10}$ en $\dfrac{5}{15}$.
:::

## Question 2 : Le classement

::: methode
Tout en dixièmes.
:::

::: etape
$\dfrac{4}{10}$, $\dfrac{3}{10}$, $\dfrac{3}{10}$.
:::

::: resultat
A, puis B et C à égalité.
:::

::: attention Erreur fréquente
Croire que C reçoit le plus parce qu'il « reçoit le reste ».
:::

## Question 3 : En litres

::: methode
$500 \div 10 = 50$ L par dixième.
:::

::: etape
$4 \times 50$ ; $3 \times 50$ ; $3 \times 50$.
:::

::: resultat
$200$ L, $150$ L, $150$ L.
:::

::: attention Erreur fréquente
Oublier de vérifier le total : $500$ L.
:::

## Question 4 : Plus d'eau pour A

::: methode
Moitié plus : $\dfrac{4}{10} + \dfrac{2}{10}$.
:::

::: etape
A : $\dfrac{6}{10}$, B : $\dfrac{3}{10}$, C : $\dfrac{1}{10}$.
:::

[IMAGE_2]

::: resultat
C reçoit $\dfrac{1}{10}$, soit $50$ L.
:::

::: attention Erreur fréquente
Doubler la part de A au lieu d'ajouter sa moitié.
:::

## Question 5 : $\dfrac{3}{4}$ et $\dfrac{3}{10}$ ?

::: methode
Additionner et comparer à $1$.
:::

::: etape
$0{,}75 + 0{,}3 = 1{,}05$.
:::

[IMAGE:tr3297_q5_corrige]

::: resultat
Non : $1{,}05 > 1$.
:::

::: attention Erreur fréquente
Oublier que toutes les parts réunies valent $1$.
:::

::: retenir
Les parts d'un même tout ont une somme **égale à $1$**.
:::
"""

ETAPES[3300] = r"""
## Question 1 : Encadrer $\dfrac{17}{5}$

::: methode
Division euclidienne de $17$ par $5$.
:::

::: etape
$17 = 5 \times 3 + 2$.
:::

[IMAGE_2]

::: resultat
$3 < \dfrac{17}{5} < 4$ ; $3 + \dfrac{2}{5}$.
:::

::: attention Erreur fréquente
Encadrer entre $17$ et $18$.
:::

## Question 2 : En huitièmes

::: methode
Multiplier en haut et en bas.
:::

::: etape
$\times 4$ et $\times 2$.
:::

::: resultat
$\dfrac{4}{8}$ et $\dfrac{6}{8}$.
:::

::: attention Erreur fréquente
Écrire $\dfrac{1}{8}$ et $\dfrac{3}{8}$.
:::

## Question 3 : Entre $\dfrac{1}{2}$ et $\dfrac{3}{4}$

::: methode
Un numérateur entre $4$ et $6$.
:::

::: etape
$5$.
:::

[IMAGE_1]

::: resultat
$\dfrac{5}{8}$.
:::

::: attention Erreur fréquente
Proposer $\dfrac{2}{3}$ sans le justifier.
:::

## Question 4 : Entre $\dfrac{1}{2}$ et $\dfrac{5}{8}$

::: methode
Doubler le dénominateur pour faire de la place.
:::

::: etape
$\dfrac{8}{16}$ et $\dfrac{10}{16}$ ; $\dfrac{16}{32}$ et $\dfrac{20}{32}$.
:::

[IMAGE_3]

::: resultat
$\dfrac{9}{16}$ ; $\dfrac{17}{32}$ et $\dfrac{19}{32}$.
:::

::: attention Erreur fréquente
Croire qu'il n'y a rien entre deux fractions « voisines ».
:::

## Question 5 : Toujours possible ?

::: methode
Agrandir le dénominateur.
:::

::: etape
En doublant, on crée toujours une place entre les deux.
:::

::: resultat
Oui, avec un dénominateur assez grand.
:::

::: attention Erreur fréquente
Penser que deux fractions proches sont « collées ».
:::

::: retenir
Entre deux fractions différentes, il y en a toujours une autre.
:::
"""

ETAPES[3312] = r"""
## Question 1 : Avant la pause

::: methode
Additionner en sixièmes.
:::

::: etape
$\dfrac{3}{6} + \dfrac{1}{6} = \dfrac{4}{6}$.
:::

::: resultat
$\dfrac{2}{3}$ du trajet.
:::

::: attention Erreur fréquente
Écrire $\dfrac{2}{8}$.
:::

## Question 2 : Ce qui reste

::: methode
$1$ moins la part parcourue.
:::

::: etape
$\dfrac{6}{6} - \dfrac{4}{6} = \dfrac{2}{6}$.
:::

[IMAGE_1]

::: resultat
$\dfrac{1}{3}$.
:::

::: attention Erreur fréquente
Répondre la part parcourue.
:::

## Question 3 : En kilomètres

::: methode
$18 \div 6 = 3$ km par sixième.
:::

::: etape
$9$ km ; $3$ km ; reste $6$ km.
:::

[IMAGE_2]

::: resultat
$9$ km, $3$ km, et $6$ km restants.
:::

::: attention Erreur fréquente
Oublier de vérifier : $9 + 3 + 6 = 18$.
:::

## Question 4 : Les deux tiers

::: methode
Comparer à $\dfrac{2}{3}$.
:::

::: etape
$\dfrac{4}{6} = \dfrac{2}{3}$ ; $12$ km.
:::

[IMAGE:tr3312_q4_corrige]

::: resultat
Exactement les deux tiers.
:::

::: attention Erreur fréquente
Comparer $4$ et $2$ sans même dénominateur.
:::

## Question 5 : Inventer un problème

::: methode
Partir du calcul, imaginer une question.
:::

::: etape
« Quelle distance représentent les deux tiers du trajet ? »
:::

::: resultat
$18 \div 3 \times 2 = 12$ km.
:::

::: attention Erreur fréquente
Inventer une question dont la réponse n'est pas ce calcul.
:::

::: retenir
Repérer le tout, écrire les parts, calculer, vérifier.
:::
"""

ALT = {
    "cours_simplifier": "Six neuvièmes et deux tiers d'une même bande ont la même longueur.",
    "cours_meme_num": "Deux tiers et deux cinquièmes : deux parts chaque fois, mais les tiers sont plus grands.",
    "cours_mixte": "Sept quarts : une unité entière et trois quarts de la suivante ; 7/4 = 1 + 3/4.",
    "cours_soustraire_entier": "Une unité en 8 parts : 3 huitièmes enlevés, il reste 5 huitièmes.",
    "cours_duree": "Cadran partagé en quatre quarts d'heure de 15 min ; trois quarts colorés : 45 minutes.",
    "tr3294_enonce": "Deux bandes de même longueur, partagées en 3 et en 12 parts égales.",
    "tr3296_enonce": "Quatre bandes de même longueur partagées en sixièmes, tiers, quarts et douzièmes.",
    "tr3293_enonce": "Le réservoir plein contient 60 litres.",
    "tr3299_enonce": "Le mur des fractions : l'unité partagée en demis, quarts, huitièmes, tiers et sixièmes.",
    "tr3301_enonce": "Demi-droite graduée en quarts, de 0 à 3.",
    "tr3306_enonce": "Six bouteilles de trois quarts de litre de jus.",
    "tr3295_enonce": "Réservoir de 80 litres ; lundi 3/8, mardi 1/4, mercredi 1/8.",
    "tr3297_enonce": "Trois serres A, B, C : 2/5 pour A, 3/10 pour B, le reste pour C ; 500 litres par jour.",
    "tr3300_enonce": "Demi-droite de 0 à 1 graduée en quarts, avec les points 1/2 et 3/4.",
    "tr3312_enonce": "Le chemin de la randonnée, du départ à l'arrivée : 18 km.",
    "tr3294_q3_corrige": "24/36 divisé par 2, par 2 puis par 3 donne 12/18, 6/9 puis 2/3 ; ou directement par 12.",
    "tr3296_q4_corrige": "Deux bandes en douzièmes : 2/3 = 8/12 dépasse 7/12.",
    "tr3293_q4_corrige": "Lundi 2/3 du réservoir, 40 L ; mardi 3/4, 45 L ; mardi contient le plus.",
    "tr3299_q5_corrige": "1/2 + 1/4 font 3 quarts d'une bande ; 2/6 est plus court que 1/2 seul : le résultat de Léo est faux.",
    "tr3301_q1_corrige": "Bandes en quarts : 1 + 1/2 = 6/4 et 2 + 1/4 = 9/4.",
    "tr3301_q5_corrige": "Demi-droite en quarts : 8/4 = 2 se place entre 7/4 et 9/4.",
    "tr3306_q4_corrige": "Dix-huit quarts colorés sur cinq unités : 6 × 3/4 = 18/4 = 4,5 L.",
    "tr3295_q5_corrige": "Il reste 2/8 du réservoir, mais jeudi demande 3/8 : impossible sans remplir.",
    "tr3297_q5_corrige": "A 0,75 et B 0,3 : ensemble 1,05, au-delà de la ligne de l'unité.",
    "tr3312_q4_corrige": "Quatre sixièmes et deux tiers ont la même longueur : exactement les deux tiers, 12 km.",
}
