# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 294 (CM2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le CM2 avait déjà 10 exercices : aucun retrait.
# verif_294_origine : toutes les égalités et comparaisons de fractions des textes (\frac), bandes dessinées,
# une méthode et un résultat par question, une erreur fréquente et un « À retenir » par exercice.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {3910: "tr3910_enonce"}

ETAPES = {}

ETAPES[3909] = r"""
## Question 1 : Couper les quarts en deux

::: methode
Couper chaque quart en deux huitièmes.
:::

::: etape
$4\times2=8$ et $3\times2=6$.
:::

[IMAGE_2]

::: resultat
$\frac34=\frac68$ : six huitièmes, la même longueur.
:::

::: attention Erreur fréquente
Colorier trois huitièmes : les parts sont deux fois plus petites, il en faut deux fois plus.
:::

## Question 2 : Trouver le partage manquant

::: methode
Chercher par quoi on passe de $3$ à $15$.
:::

::: etape
$3\times5=15$, donc $4\times5=20$.
:::

::: resultat
$\frac{15}{20}=\frac34$.
:::

::: attention Erreur fréquente
Ajouter $12$ en haut et en bas : on multiplie, on n'ajoute pas.
:::

## Question 3 : Examiner la proposition

::: methode
Comparer les deux longueurs.
:::

::: etape
$\frac64$, c'est six quarts : plus d'une unité.
:::

[IMAGE:tr3909_q3_corrige]

::: resultat
Non : $\frac64$ est le double de $\frac34$.
:::

::: attention Erreur fréquente
Multiplier un seul des deux nombres.
:::

## Question 4 : Deux autres égalités

::: methode
Le même facteur en haut et en bas.
:::

::: etape
$4\times3=12$ et $3\times3=9$ ; $3\times10=30$ et $4\times10=40$.
:::

[IMAGE_3]

::: resultat
$\frac34=\frac9{12}$ ; $\frac34=\frac{30}{40}$.
:::

::: attention Erreur fréquente
Oublier de multiplier le dénominateur par $10$.
:::

::: retenir
On multiplie le numérateur et le dénominateur par le même nombre.
:::
"""

ETAPES[3906] = r"""
## Question 1 : Comparer des parts identiques

::: methode
Même dénominateur : comparer les numérateurs.
:::

::: etape
$3<5$.
:::

[IMAGE_2]

::: resultat
$\frac38<\frac58$.
:::

::: attention Erreur fréquente
Colorier des parts de tailles différentes.
:::

## Question 2 : Calculer l'écart

::: methode
Retirer le nombre de parts.
:::

::: etape
$5-3=2$ huitièmes ; deux huitièmes font un quart.
:::

[IMAGE:tr3906_q2_corrige]

::: resultat
$\frac58-\frac38=\frac28=\frac14$.
:::

::: attention Erreur fréquente
Soustraire aussi les dénominateurs.
:::

## Question 3 : Compléter l'unité

::: methode
L'unité vaut $\frac88$.
:::

::: etape
$8-5=3$.
:::

::: resultat
$\frac38$.
:::

::: attention Erreur fréquente
Répondre $\frac58$ : c'est ce qu'on a déjà.
:::

## Question 4 : Ranger des huitièmes

::: methode
Même dénominateur : ranger les numérateurs.
:::

::: etape
$1<3<5<8$.
:::

[IMAGE_3]

::: resultat
$\frac18<\frac38<\frac58<\frac88$.
:::

::: attention Erreur fréquente
Oublier que $\frac88$ est l'unité entière, la plus grande.
:::

::: retenir
Des parts de même taille se comparent et se comptent comme des objets.
:::
"""

ETAPES[3907] = r"""
## Question 1 : Comparer trois parts

::: methode
Même nombre de parts : comparer leur taille.
:::

::: etape
Un cinquième est plus grand qu'un huitième.
:::

[IMAGE_2]

::: resultat
$\frac35>\frac38$.
:::

::: attention Erreur fréquente
Choisir $\frac38$ parce que $8>5$.
:::

## Question 2 : Comparer sept parts

::: methode
Même numérateur $7$ : comparer les parts.
:::

::: etape
Un sixième vaut deux douzièmes.
:::

[IMAGE:tr3907_q2_corrige]

::: resultat
$\frac76>\frac7{12}$.
:::

::: attention Erreur fréquente
Choisir $\frac7{12}$ parce que $12>6$.
:::

## Question 3 : Ranger trois fractions de même numérateur

::: methode
Les plus petites parts donnent la plus petite fraction.
:::

::: etape
Neuvièmes, puis cinquièmes, puis tiers.
:::

::: resultat
$\frac29<\frac25<\frac23$.
:::

::: attention Erreur fréquente
Ranger comme les dénominateurs : $3$, $5$, $9$.
:::

## Question 4 : Le plus proche de $1$

::: methode
Ce qui manque pour atteindre $1$.
:::

::: etape
Il manque $\frac14=\frac5{20}$ à $\frac34$ et $\frac25=\frac8{20}$ à $\frac35$.
:::

[IMAGE_3]

::: resultat
$\frac34$ : il lui manque moins.
:::

::: attention Erreur fréquente
Comparer les numérateurs, égaux ici.
:::

::: retenir
À numérateur égal, la plus grande fraction a les plus grandes parts.
:::
"""

ETAPES[3910] = r"""
## Question 1 : Utiliser des vingtièmes

::: methode
$20$ est dans les tables de $4$ et de $10$.
:::

::: etape
$\frac74=\frac{35}{20}$ (fois $5$) ; $\frac{17}{10}=\frac{34}{20}$ (fois $2$).
:::

::: resultat
$\frac74>\frac{17}{10}$.
:::

::: attention Erreur fréquente
Multiplier seulement les dénominateurs.
:::

## Question 2 : Utiliser des soixantièmes

::: methode
$60$ est dans les tables de $15$ et de $20$.
:::

::: etape
$\frac{13}{15}=\frac{52}{60}$ (fois $4$) ; $\frac{17}{20}=\frac{51}{60}$ (fois $3$).
:::

::: resultat
$\frac{13}{15}>\frac{17}{20}$.
:::

::: attention Erreur fréquente
Choisir $\frac{17}{20}$ parce que $17>13$.
:::

## Question 3 : Avec des dix-huitièmes

::: methode
$18$ est dans les tables de $6$ et de $9$.
:::

::: etape
$\frac56=\frac{15}{18}$ ; $\frac79=\frac{14}{18}$.
:::

[IMAGE:tr3910_q3_corrige]

::: resultat
$\frac56>\frac79$.
:::

::: attention Erreur fréquente
Croire qu'il faut $6\times9=54$ parts : $18$ suffit.
:::

## Question 4 : Ranger avec un entier

::: methode
Écrire aussi $2$ en vingtièmes.
:::

::: etape
$2=\frac{40}{20}$ et $34<35<40$.
:::

[IMAGE_1]

::: resultat
$\frac{17}{10}<\frac74<2$.
:::

::: attention Erreur fréquente
Laisser $2$ de côté sans l'écrire en vingtièmes.
:::

::: retenir
Partage commun : un nombre des deux tables, puis on compare les numérateurs.
:::
"""

ETAPES[3912] = r"""
## Question 1 : Additionner des huitièmes

::: methode
Même dénominateur : ajouter les parts.
:::

::: etape
$3+2=5$.
:::

[IMAGE:tr3912_q1_corrige]

::: resultat
$\frac38+\frac28=\frac58$.
:::

::: attention Erreur fréquente
Ajouter les dénominateurs : on garde des huitièmes.
:::

## Question 2 : Retirer des huitièmes

::: methode
Retirer les parts.
:::

::: etape
$11-7=4$ ; quatre huitièmes font une moitié.
:::

[IMAGE:tr3912_q2_corrige]

::: resultat
$\frac{11}8-\frac78=\frac48=\frac12$.
:::

::: attention Erreur fréquente
Soustraire aussi les dénominateurs.
:::

## Question 3 : Corriger Mehdi

::: methode
Deux quarts restent des quarts.
:::

::: etape
Un quart plus un quart font deux quarts, la moitié.
:::

[IMAGE_2]

::: resultat
$\frac14+\frac14=\frac24=\frac12$.
:::

::: attention Erreur fréquente
Écrire $\frac28$ : ce n'est qu'un quart de l'unité.
:::

## Question 4 : Retirer de l'unité

::: methode
Écrire l'unité en huitièmes.
:::

::: etape
$1=\frac88$ et $8-3=5$.
:::

[IMAGE_3]

::: resultat
$1-\frac38=\frac58$.
:::

::: attention Erreur fréquente
Calculer $1-3$ au numérateur.
:::

::: retenir
On compte des parts de même taille et on garde le dénominateur.
:::
"""

ETAPES[3919] = r"""
## Question 1 : Additionner en huitièmes

::: methode
Un demi contient quatre huitièmes.
:::

::: etape
$\frac32=\frac{12}8$ ; $12+7=19$ ; $19=2\times8+3$.
:::

[IMAGE_2]

::: resultat
$\frac32+\frac78=\frac{19}8=2+\frac38$.
:::

::: attention Erreur fréquente
Ajouter aussi les dénominateurs $2$ et $8$.
:::

## Question 2 : Soustraire en douzièmes

::: methode
Un sixième contient deux douzièmes.
:::

::: etape
$\frac56=\frac{10}{12}$ ; $10-1=9$.
:::

[IMAGE:tr3919_q2_corrige]

::: resultat
$\frac56-\frac1{12}=\frac9{12}=\frac34$.
:::

::: attention Erreur fréquente
Changer seulement le dénominateur : $\frac5{12}$.
:::

## Question 3 : Soustraire en quarantièmes

::: methode
Un huitième contient cinq quarantièmes.
:::

::: etape
$\frac18=\frac5{40}$ ; $11-5=6$.
:::

::: resultat
$\frac{11}{40}-\frac18=\frac6{40}$.
:::

::: attention Erreur fréquente
Calculer $11-1$ sans changer le partage.
:::

## Question 4 : Des tiers et des sixièmes

::: methode
Un tiers contient deux sixièmes.
:::

::: etape
$\frac13=\frac26$ ; $2+5=7$ ; $7=1\times6+1$.
:::

[IMAGE_3]

::: resultat
$\frac13+\frac56=\frac76=1+\frac16$.
:::

::: attention Erreur fréquente
Ne pas voir que le résultat dépasse l'unité.
:::

::: retenir
On change le partage de la fraction qui a les plus grandes parts.
:::
"""

ETAPES[3921] = r"""
## Question 1 : Retirer le premier morceau

::: methode
Un quart contient deux huitièmes.
:::

::: etape
$\frac14=\frac28$ ; $7-2=5$.
:::

[IMAGE_2]

::: resultat
$\frac78-\frac14=\frac58$ de mètre.
:::

::: attention Erreur fréquente
Retirer un seul huitième, sans changer le partage.
:::

## Question 2 : Prévoir la seconde coupe

::: methode
Comparer, puis retirer.
:::

::: etape
$\frac12=\frac48<\frac58$ ; $5-4=1$.
:::

[IMAGE:tr3921_q2_corrige]

::: resultat
Oui ; il restera $\frac18$ de mètre.
:::

::: attention Erreur fréquente
Retirer $\frac12$ du ruban de départ au lieu du ruban restant.
:::

## Question 3 : Des morceaux d'un huitième

::: methode
Combien de huitièmes dans $\frac78$ ?
:::

::: etape
Sept parts d'un huitième.
:::

::: resultat
$7$ morceaux.
:::

::: attention Erreur fréquente
Répondre $8$ : le ruban ne mesure pas un mètre.
:::

## Question 4 : Une autre coupe

::: methode
Trois quarts font six huitièmes.
:::

::: etape
$\frac34=\frac68$ ; $7-6=1$.
:::

[IMAGE_3]

::: resultat
$\frac78-\frac34=\frac18$ de mètre.
:::

::: attention Erreur fréquente
Soustraire le haut et le bas et obtenir $\frac44$.
:::

::: retenir
Avant de retirer, on met les deux fractions dans le même partage.
:::
"""

ETAPES[3922] = r"""
## Question 1 : Choisir sans calcul compliqué

::: methode
Comparer chaque bouteille à $1$ litre.
:::

::: etape
$\frac{11}{12}<1$ : A tient dans la gourde ; $\frac76>1$ : B déborde.
:::

[IMAGE_2]

::: resultat
La bouteille A : $\frac{11}{12}<1<\frac76$.
:::

::: attention Erreur fréquente
Choisir B parce que $7<11$.
:::

## Question 2 : Calculer ce qui manque

::: methode
Ce qui manque pour faire $1$.
:::

::: etape
$1=\frac{12}{12}$ ; $12-11=1$.
:::

[IMAGE:tr3922_q2_corrige]

::: resultat
$\frac1{12}$ de litre.
:::

::: attention Erreur fréquente
Répondre $\frac{11}{12}$ : c'est ce qu'on a versé.
:::

## Question 3 : Calculer l'eau en trop

::: methode
Ce qui dépasse $1$.
:::

::: etape
$1=\frac66$ ; $7-6=1$.
:::

::: resultat
$\frac16$ de litre.
:::

::: attention Erreur fréquente
Répondre $\frac76$ : c'est tout le contenu de B.
:::

## Question 4 : Compléter avec la bouteille B

::: methode
On prend dans B ce qui manque à la gourde.
:::

::: etape
$\frac76=\frac{14}{12}$ ; $14-1=13$.
:::

[IMAGE_3]

::: resultat
$\frac{13}{12}$ de litre.
:::

::: attention Erreur fréquente
Retirer $\frac16$ au lieu de $\frac1{12}$.
:::

::: retenir
Le repère $1$ dit si l'on déborde ; la différence dit de combien.
:::
"""

ETAPES[3924] = r"""
## Question 1 : Comparer les avancées

::: methode
Tout écrire en vingtièmes.
:::

::: etape
$\frac35=\frac{12}{20}$, $\frac7{10}=\frac{14}{20}$, $\frac34=\frac{15}{20}$.
:::

[IMAGE_2]

::: resultat
$\frac35<\frac7{10}<\frac34$ : Chloé est la plus avancée.
:::

::: attention Erreur fréquente
Ranger selon les numérateurs $3$, $7$, $3$.
:::

## Question 2 : Vérifier le seuil pour chacun

::: methode
Comparer chaque fraction à $\frac23$, avec un partage commun.
:::

::: etape
$\frac35=\frac9{15}<\frac{10}{15}=\frac23$ ; $\frac7{10}=\frac{21}{30}>\frac{20}{30}=\frac23$ ; $\frac34=\frac9{12}>\frac8{12}=\frac23$.
:::

::: resultat
Bilal et Chloé.
:::

::: attention Erreur fréquente
Accepter Ana parce que $\frac35$ dépasse la moitié : le seuil est $\frac23$.
:::

## Question 3 : Ce qu'il reste à Ana

::: methode
Le livre entier, c'est $\frac55$.
:::

::: etape
$5-3=2$.
:::

[IMAGE:tr3924_q3_corrige]

::: resultat
$\frac25$ du livre.
:::

::: attention Erreur fréquente
Répondre $\frac35$ : c'est ce qu'elle a déjà lu.
:::

## Question 4 : Bilal rattrape-t-il Chloé ?

::: methode
Ajouter, puis comparer en vingtièmes.
:::

::: etape
$\frac7{10}+\frac1{10}=\frac8{10}=\frac{16}{20}$ ; $\frac34=\frac{15}{20}$.
:::

[IMAGE_3]

::: resultat
Oui : $\frac{16}{20}>\frac{15}{20}$.
:::

::: attention Erreur fréquente
Comparer $\frac8{10}$ et $\frac34$ sans partage commun.
:::

::: retenir
Un seuil se compare comme une fraction : même partage, puis les numérateurs.
:::
"""

ETAPES[3926] = r"""
## Question 1 : Réunir les deux étapes

::: methode
Un demi contient quatre huitièmes.
:::

::: etape
$\frac38+\frac48=\frac78$.
:::

[IMAGE:tr3926_q1_corrige]

::: resultat
$\frac78$ de kilomètre.
:::

::: attention Erreur fréquente
Ajouter le haut et le bas et obtenir $\frac4{10}$.
:::

## Question 2 : Calculer la distance restante

::: methode
La promenade moins le parcours.
:::

::: etape
$\frac54=\frac{10}8$ ; $10-7=3$. Contrôle : $\frac78+\frac38=\frac{10}8$.
:::

[IMAGE_2]

::: resultat
$\frac38$ de kilomètre.
:::

::: attention Erreur fréquente
Oublier d'écrire $\frac54$ en huitièmes.
:::

## Question 3 : Comparer les deux classes

::: methode
Tout en vingt-quatrièmes.
:::

::: etape
$\frac78=\frac{21}{24}$ ; $\frac{11}{12}=\frac{22}{24}$.
:::

[IMAGE:tr3926_q3_corrige]

::: resultat
La deuxième classe : $\frac{21}{24}<\frac{22}{24}$.
:::

::: attention Erreur fréquente
Comparer seulement $7$ et $11$.
:::

## Question 4 : Ce qu'il reste à la deuxième classe

::: methode
En douzièmes.
:::

::: etape
$\frac54=\frac{15}{12}$ ; $15-11=4$ ; $\frac4{12}=\frac13$.
:::

[IMAGE_3]

::: resultat
$\frac13$ de kilomètre.
:::

::: attention Erreur fréquente
Retirer $\frac{11}{12}$ de $1$ au lieu de $\frac54$.
:::

::: retenir
Somme, reste, comparaison : le même partage et la même unité.
:::
"""

ALT = {
    "cours_regrouper": "Dix quinzièmes et deux tiers d'une même bande ont la même longueur.",
    "cours_demi": "Trois huitièmes s'arrêtent avant la moitié, quatre septièmes la dépassent.",
    "cours_meme_den": "Cinq douzièmes et sept douzièmes : mêmes parts, deux parts de plus.",
    "cours_dixiemes": "Deux dixièmes et trois dixièmes font ensemble cinq dixièmes.",
    "cours_retirer": "Neuf dixièmes moins quatre dixièmes : il reste cinq dixièmes, une moitié.",
    "cours_temps": "Une heure en quatre quarts d'heure : un quart lundi, deux quarts mardi, trois quarts en tout, 45 minutes.",
    "294_cours_somme": "Un quart fait deux huitièmes ; avec trois huitièmes, cinq huitièmes.",
    "tr3910_enonce": "Tables de 4 et 10 jusqu'à 20, de 15 et 20 jusqu'à 60, de 6 et 9 jusqu'à 18.",
    "tr3909_q3_corrige": "Trois quarts et six quarts : six quarts sont deux fois plus longs.",
    "tr3906_q2_corrige": "Cinq huitièmes moins trois huitièmes : deux huitièmes, un quart.",
    "tr3907_q2_corrige": "Sept sixièmes dépassent l'unité ; sept douzièmes n'y arrivent pas.",
    "tr3910_q3_corrige": "Cinq sixièmes valent quinze dix-huitièmes, sept neuvièmes quatorze dix-huitièmes.",
    "tr3912_q1_corrige": "Trois huitièmes et deux huitièmes font cinq huitièmes.",
    "tr3912_q2_corrige": "Onze huitièmes moins sept huitièmes : quatre huitièmes, une moitié.",
    "tr3919_q2_corrige": "Dix douzièmes moins un douzième : neuf douzièmes, trois quarts.",
    "tr3921_q2_corrige": "Ruban de cinq huitièmes de mètre, coupe de quatre huitièmes : il reste un huitième.",
    "tr3922_q2_corrige": "Onze douzièmes de litre ; il manque un douzième pour faire un litre.",
    "tr3924_q3_corrige": "Ana a lu trois cinquièmes du livre ; il lui reste deux cinquièmes.",
    "tr3926_q1_corrige": "Trois huitièmes de km puis quatre huitièmes : sept huitièmes en tout.",
    "tr3926_q3_corrige": "Vingt et un vingt-quatrièmes contre vingt-deux vingt-quatrièmes : la deuxième classe est devant.",
}
