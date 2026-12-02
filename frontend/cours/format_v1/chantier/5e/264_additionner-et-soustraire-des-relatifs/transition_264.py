# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 264 (30/11) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). La 5e avait déjà 10 exercices : aucun retrait.
# Corrigés réécrits courts (ETAPES).
SAUVEGARDE = "avant_transition_20261130"

REMPLACE = [
    (2786, "\n\n1. Traduire chaque opération", "\n\n[IMAGE:en2786]\n\n1. Traduire chaque opération"),
]

ETAPES = {}

ETAPES[2772] = r"""
## Question 1 : Calculer avec les droites graduées

::: methode
On part du premier terme ; un positif fait avancer, un négatif fait reculer.
:::

::: etape
a) de $-3$, on avance de $5$ ; b) de $2$, on recule de $6$ ; c) de $-1$, on recule de $4$.
:::

[IMAGE_2]

::: resultat
a) $2$ ; b) $-4$ ; c) $-5$.
:::

::: attention Erreur fréquente
Avancer pour un nombre négatif : $-6$ fait reculer.
:::

## Question 2 : Calculer $(-7) + (+7)$

::: methode
On part de $-7$ et on avance de $7$.
:::

::: etape
On arrive à l'origine : la somme vaut $0$.
:::

[IMAGE:tr2772_q2]

::: resultat
$(-7) + (+7) = 0$ : ce sont des nombres **opposés**.
:::

::: attention Erreur fréquente
Répondre $14$ ou $-14$ : les deux déplacements s'annulent.
:::

## Question 3 : Calculer sans droite graduée

::: methode
Même signe : on additionne les distances à zéro. Signes contraires : on les soustrait, avec le signe du plus éloigné de zéro.
:::

::: etape
a) $12 + 9 = 21$ ; b) $23 - 15 = 8$ ; c) $8{,}2 - 3{,}5 = 4{,}7$.
:::

[IMAGE:tr2772_q3]

::: resultat
a) $-21$ ; b) $-8$ ; c) $4{,}7$.
:::

::: attention Erreur fréquente
Oublier le signe : en b), $-23$ est plus loin de zéro, donc $-8$.
:::

## Question 4 : L'erreur de Tom

::: methode
On part de $-6$ et on recule encore de $4$.
:::

::: etape
Deux négatifs : on additionne $6 + 4 = 10$ et on garde le signe $-$.
:::

[IMAGE:tr2772_q4]

::: resultat
$(-6) + (-4) = -10$ : la somme de deux négatifs est négative.
:::

::: attention Erreur fréquente
Appliquer « moins par moins donne plus » à une addition : cette règle n'existe pas ici.
:::

::: retenir
Même signe : on additionne les distances à zéro et on garde le signe. Signes contraires : on soustrait, et on prend le signe du plus éloigné de zéro.
:::
"""

ETAPES[2773] = r"""
## Question 1 : Compléter

::: methode
L'opposé change le signe ; soustraire, c'est ajouter l'opposé.
:::

::: etape
L'opposé de $-4$ est $+4$ ; celui de $+9$ est $-9$.
:::

::: resultat
a) $+4$ ; $-9$. b) $7 + 4 = 11$. c) $-6 + (-2) = -8$.
:::

::: attention Erreur fréquente
Changer l'opération sans changer le nombre : $7 - (-4) \neq 7 + (-4)$.
:::

## Question 2 : Transformer, puis calculer

::: methode
$a - b = a + (\text{opposé de } b)$.
:::

::: etape
On remplace chaque « $- (\ldots)$ » par « $+$ l'opposé ».
:::

[IMAGE:tr2773_q2]

::: resultat
a) $5$ ; b) $-3{,}5$ ; c) $0$ ; d) $-5$.
:::

::: attention Erreur fréquente
En c), répondre $-2{,}4$ : soustraire un nombre à lui-même donne $0$.
:::

## Question 3 : Les déplacements

::: methode
Soustraire $-4$, c'est ajouter $4$ (on avance) ; soustraire $+4$, c'est ajouter $-4$ (on recule).
:::

::: etape
De $1$, on avance de $4$ ; de $1$, on recule de $4$.
:::

[IMAGE_2]

::: resultat
$1 - (-4) = 5$ ; $1 - (+4) = -3$.
:::

::: attention Erreur fréquente
Reculer pour $1 - (-4)$ : soustraire un négatif fait avancer.
:::

## Question 4 : Calculer $4 - 9$ et $9 - 4$

::: methode
On transforme en addition : $4 - 9 = 4 + (-9)$.
:::

::: etape
$4 + (-9) = -5$ et $9 + (-4) = 5$.
:::

[IMAGE:tr2773_q4]

::: resultat
$4 - 9 = -5$ et $9 - 4 = 5$ : les résultats sont opposés.
:::

::: attention Erreur fréquente
Croire que $4 - 9$ est impossible : avec les relatifs, le résultat est négatif.
:::

::: retenir
Soustraire un nombre, c'est ajouter son opposé : $a - (-b) = a + b$.
:::
"""

ETAPES[2768] = r"""
## Question 1 : Lire la température à 6 h

::: methode
On lit la graduation en face du trait ; sous $0$, le nombre est négatif.
:::

::: etape
Le trait est $4$ graduations sous $0$.
:::

::: resultat
$-4$ °C.
:::

::: attention Erreur fréquente
Lire $4$ °C en oubliant le signe.
:::

## Question 2 : Traduire par des nombres relatifs

::: methode
Une hausse est positive, une baisse est négative.
:::

::: etape
Hausse de $7$ °C, puis baisse de $5$ °C.
:::

::: resultat
$+7$ °C et $-5$ °C.
:::

::: attention Erreur fréquente
Écrire $+5$ pour la baisse.
:::

## Question 3 : Les températures à midi et à 18 h

::: methode
On ajoute chaque variation à la température précédente.
:::

::: etape
$-4 + 7 = 3$, puis $3 + (-5) = -2$.
:::

[IMAGE_2]

::: resultat
Midi : $3$ °C ; 18 h : $-2$ °C.
:::

::: attention Erreur fréquente
Partir de $0$ au lieu de $-4$ °C.
:::

## Question 4 : La variation entre 6 h et 18 h

::: methode
Variation $=$ valeur finale $-$ valeur initiale.
:::

::: etape
$-2 - (-4) = -2 + 4 = 2$ ; ou $+7 + (-5) = +2$.
:::

::: resultat
$+2$ °C : c'est une hausse.
:::

::: attention Erreur fréquente
Calculer initiale $-$ finale : on obtiendrait $-2$, une baisse.
:::

## Question 5 : La variation pendant la nuit

::: methode
Variation $=$ valeur finale $-$ valeur initiale.
:::

::: etape
$-6 - (-2) = -6 + 2 = -4$.
:::

[IMAGE:tr2768_q5]

::: resultat
$-4$ °C : la température baisse de $4$ °C.
:::

::: attention Erreur fréquente
Répondre $-8$ : on ajoute l'opposé de $-2$, c'est-à-dire $+2$.
:::

## Question 6 : L'écart entre la plus haute et la plus basse température

::: methode
Écart $=$ plus grande $-$ plus petite : il est toujours positif.
:::

::: etape
La plus haute : $3$ °C ; la plus basse : $-6$ °C ; $3 - (-6) = 3 + 6$.
:::

[IMAGE:tr2768_q6]

::: resultat
$3 - (-6) = 9$ °C.
:::

::: attention Erreur fréquente
Calculer $3 - 6 = -3$ : on oublie le signe de $-6$.
:::

::: retenir
Variation $=$ valeur finale $-$ valeur initiale ; écart $=$ plus grand $-$ plus petit.
:::
"""

ETAPES[2779] = r"""
## Question 1 : Écriture simplifiée, puis calcul

::: methode
$+(+a) = +a$ ; $+(-a) = -a$ ; $-(+a) = -a$ ; $-(-a) = +a$.
:::

::: etape
$A = 5 - 8 + 3$ ; $B = -4 - 6 - 2 + 9$ ; $C = 2{,}5 - 4 - 1{,}5 + 7$.
:::

[IMAGE:cours_simplifiee]

::: resultat
$A = 0$ ; $B = -3$ ; $C = 4$.
:::

::: attention Erreur fréquente
Écrire $-(-3) = -3$ : deux signes pareils donnent $+$, donc $+3$.
:::

## Question 2 : Regrouper les positifs et les négatifs

::: methode
Chaque terme se déplace avec son signe.
:::

::: etape
Positifs : $4 + 12 + 1 = 17$ ; négatifs : $-7 - 9 - 3 = -19$.
:::

[IMAGE:tr2779_q2]

::: resultat
$D = 17 + (-19) = -2$.
:::

::: attention Erreur fréquente
Déplacer un nombre sans son signe.
:::

## Question 3 : Repérer les opposés

::: methode
Deux termes opposés ont une somme nulle.
:::

::: etape
$13{,}6 - 13{,}6 = 0$ et $-8 + 8 = 0$ ; il reste $5 - 11$.
:::

[IMAGE:tr2779_q3]

::: resultat
$E = -6$.
:::

::: attention Erreur fréquente
Calculer de gauche à droite avec les décimaux : c'est long, et on se trompe plus souvent.
:::

## Question 4 : L'erreur de Mila

::: methode
$-(-5)$ devient $+5$.
:::

::: etape
$(-3) - (-5) = -3 + 5 = 2$.
:::

[IMAGE_1]

::: resultat
$-(-5)$ devient $+5$ : $(-3) - (-5) = 2$.
:::

::: attention Erreur fréquente
Garder $-5$ : Mila n'a changé que l'écriture, pas le nombre.
:::

::: retenir
Dans une somme algébrique, chaque terme se déplace avec son signe.
:::
"""

ETAPES[2780] = r"""
## Question 1 : Calculer $F = 8 - (3 - 5)$

::: methode
On calcule d'abord la parenthèse.
:::

::: etape
$3 - 5 = -2$, puis $8 - (-2) = 8 + 2$.
:::

[IMAGE:tr2780_q1]

::: resultat
$F = 10$.
:::

::: attention Erreur fréquente
Écrire $8 - 3 - 5$ : on supprime la parenthèse sans la calculer.
:::

## Question 2 : Calculer $G = (-4 + 9) - (2 - 10)$

::: methode
On calcule chaque parenthèse, puis la soustraction.
:::

::: etape
$-4 + 9 = 5$ et $2 - 10 = -8$ ; puis $5 - (-8) = 5 + 8$.
:::

[IMAGE:tr2780_q2]

::: resultat
$G = 13$.
:::

::: attention Erreur fréquente
Calculer $5 - 8 = -3$ : soustraire $-8$, c'est ajouter $8$.
:::

## Question 3 : Calculer $H = -6{,}5 + (1{,}5 - 4) - (-3)$

::: methode
La parenthèse d'abord, puis l'écriture simplifiée.
:::

::: etape
$1{,}5 - 4 = -2{,}5$ ; $H = -6{,}5 - 2{,}5 + 3 = -9 + 3$.
:::

::: resultat
$H = -6$.
:::

::: attention Erreur fréquente
Oublier que $-(-3)$ donne $+3$.
:::

## Question 4 : Comparer $K$ et $L$

::: methode
On calcule chacun ; dans $L$, la parenthèse d'abord.
:::

::: etape
$K = 8 - 3 = 5$ ; $L = 15 - 4 = 11$.
:::

[IMAGE:tr2780_q4]

::: resultat
a) $K = 5$ et $L = 11$. b) Non : on ne peut pas ajouter de parenthèses à sa guise.
:::

::: attention Erreur fréquente
Croire que les parenthèses ne changent rien dans une suite de soustractions.
:::

## Question 5 : L'erreur de Lucas

::: methode
On compare son calcul au bon calcul de $F$.
:::

::: etape
Lucas a écrit $8 - 3 - 5$ : il a enlevé la parenthèse sans changer le signe de $-5$.
:::

::: resultat
Il a supprimé la parenthèse sans la calculer : en fait $F = 10$.
:::

::: attention Erreur fréquente
Enlever une parenthèse précédée de $-$ en gardant les signes.
:::

::: retenir
On calcule d'abord les parenthèses ; on n'en ajoute pas, on n'en enlève pas à sa guise.
:::
"""

ETAPES[2769] = r"""
## Question 1 : La pyramide 1

::: methode
Chaque case est la somme des deux cases juste en dessous : on complète du bas vers le haut.
:::

::: etape
On additionne deux à deux, ligne par ligne, avec les règles des relatifs.
:::

::: resultat
$2$, $-3$, $-6$ ; $-1$, $-9$ ; sommet $-10$.
:::

::: attention Erreur fréquente
Soustraire au lieu d'additionner les deux cases du dessous.
:::

## Question 2 : La pyramide 2

::: methode
Une case vide en bas : on cherche le terme manquant par une soustraction.
:::

::: etape
Case de la base : $-2 - 4 = -6$ ; puis on complète vers le haut.
:::

[IMAGE_2]

::: resultat
Case de la base : $-6$ ; puis $-13$ ; sommet $-15$.
:::

::: attention Erreur fréquente
Additionner pour trouver la case du bas : on cherche ce qu'il faut ajouter.
:::

## Question 3 : La pyramide 1 modifiée

::: methode
On recalcule la pyramide, puis variation $=$ nouveau sommet $-$ ancien sommet.
:::

::: etape
Nouveau sommet $-14$ ; $-14 - (-10) = -4$.
:::

[IMAGE_3]

::: resultat
Nouveau sommet $-14$ : variation $-4$.
:::

::: attention Erreur fréquente
Calculer ancien $-$ nouveau : on obtiendrait $+4$.
:::

## Question 4 : Les termes manquants

::: methode
Le terme manquant d'une somme est une différence.
:::

::: etape
a) $2 - (-5)$ ; b) $-3 - (-8)$ ; c) $-10 + 6$.
:::

[IMAGE:tr2769_q4]

::: resultat
a) $7$ ; b) $5$ ; c) $-4$.
:::

::: attention Erreur fréquente
En c), calculer $-10 - 6 = -16$ : on cherche le nombre dont on retire $6$.
:::

::: retenir
Pour trouver un terme manquant, on calcule une différence, puis on vérifie.
:::
"""

ETAPES[2787] = r"""
## Question 1 : Traduire les déplacements

::: methode
Une descente est négative, une montée positive.
:::

::: etape
Descente de $12$, montée de $7$, descente de $18$.
:::

::: resultat
$-12$ ; $+7$ ; $-18$.
:::

::: attention Erreur fréquente
Écrire $+12$ pour une descente.
:::

## Question 2 : Les altitudes successives

::: methode
On ajoute chaque déplacement à l'altitude précédente.
:::

::: etape
$-15 - 12 = -27$ ; $-27 + 7 = -20$ ; $-20 - 18 = -38$.
:::

[IMAGE_2]

::: resultat
$-27$ m ; $-20$ m ; $-38$ m.
:::

::: attention Erreur fréquente
Calculer $-15 - 12 = -3$ : deux négatifs, on additionne $15 + 12$.
:::

## Question 3 : La variation totale

::: methode
Variation $=$ altitude finale $-$ altitude initiale, ou somme des déplacements.
:::

::: etape
$-38 - (-15) = -23$ et $-12 + 7 - 18 = -23$.
:::

::: resultat
Variation de $-23$ m : le sous-marin finit $23$ m plus bas.
:::

::: attention Erreur fréquente
Prendre $-38$, l'altitude finale, pour la variation.
:::

## Question 4 : La distance parcourue

::: methode
La distance compte chaque trajet, montée ou descente, sans signe.
:::

::: etape
$12 + 7 + 18 = 37$.
:::

[IMAGE:tr2787_q4]

::: resultat
$37$ m : la variation tient compte du sens, la distance non.
:::

::: attention Erreur fréquente
Confondre distance parcourue et variation.
:::

## Question 5 : L'écart avec le goéland

::: methode
Écart $=$ plus grande altitude $-$ plus petite.
:::

::: etape
$8 - (-38) = 8 + 38$.
:::

[IMAGE:tr2787_q5]

::: resultat
$46$ m.
:::

::: attention Erreur fréquente
Calculer $38 - 8 = 30$ : le goéland est au-dessus de la mer.
:::

## Question 6 : La remontée à la surface

::: methode
Variation $=$ $0$ (la surface) $-$ altitude de départ.
:::

::: etape
$0 - (-38) = 38$.
:::

::: resultat
$+38$ m : c'est une montée.
:::

::: attention Erreur fréquente
Donner $-38$ : une remontée est une variation positive.
:::

::: retenir
Une variation a un signe (montée ou descente) ; une distance et un écart sont toujours positifs.
:::
"""

ETAPES[2786] = r"""
## Question 1 : Traduire les opérations

::: methode
Ce qui entre sur le compte est positif, ce qui en sort est négatif.
:::

::: etape
Cotisations et gâteaux entrent ; maquillage et costumes sortent.
:::

::: resultat
$+18{,}75$ ; $-9{,}40$ ; $-14{,}60$ ; $+6{,}25$.
:::

::: attention Erreur fréquente
Écrire un achat en positif.
:::

## Question 2 : Les soldes successifs

::: methode
On ajoute chaque opération au solde précédent.
:::

::: etape
$-12{,}50 + 18{,}75 = 6{,}25$ ; $6{,}25 - 9{,}40 = -3{,}15$ ; $-3{,}15 - 14{,}60 = -17{,}75$ ; $-17{,}75 + 6{,}25 = -11{,}50$.
:::

[IMAGE:tr2786_q2]

::: resultat
$6{,}25$ € ; $-3{,}15$ € ; $-17{,}75$ € ; $-11{,}50$ €.
:::

::: attention Erreur fréquente
Calculer $6{,}25 - 9{,}40 = 3{,}15$ : le résultat est négatif.
:::

## Question 3 : Le solde le plus bas

::: methode
On cherche le plus petit des soldes.
:::

::: etape
$-17{,}75$ est le plus loin de zéro parmi les négatifs.
:::

::: resultat
Le 9 mars ($-17{,}75$ €).
:::

::: attention Erreur fréquente
Choisir $-3{,}15$ parce que $3{,}15$ est petit.
:::

## Question 4 : La variation du solde

::: methode
Variation $=$ solde final $-$ solde initial ; on vérifie avec la somme des opérations.
:::

::: etape
$-11{,}50 - (-12{,}50) = 1$ ; et $18{,}75 - 9{,}40 - 14{,}60 + 6{,}25 = 1$.
:::

::: resultat
$+1$ € : le solde a augmenté de $1$ €.
:::

::: attention Erreur fréquente
Calculer $-11{,}50 - 12{,}50 = -24$ : on oublie le signe du solde initial.
:::

## Question 5 : Le versement minimal

::: methode
Pour ne plus être négatif, il faut atteindre au moins $0$.
:::

::: etape
$0 - (-11{,}50) = 11{,}50$.
:::

::: resultat
$11{,}50$ €.
:::

::: attention Erreur fréquente
Répondre $-11{,}50$ € : un versement est positif.
:::

## Question 6 : Atteindre un solde de 20 €

::: methode
Versement $=$ solde voulu $-$ solde actuel.
:::

::: etape
$20 - (-11{,}50) = 20 + 11{,}50$.
:::

[IMAGE:tr2786_q6]

::: resultat
$31{,}50$ €.
:::

::: attention Erreur fréquente
Répondre $20$ € : il faut d'abord combler la dette de $11{,}50$ €.
:::

::: retenir
Un solde négatif est une dette ; une opération ajoute un relatif au solde.
:::
"""

ETAPES[2770] = r"""
## Question 1 : Lire le thermomètre

::: methode
On lit la graduation en face du trait.
:::

::: etape
Le trait est $6$ graduations sous $0$.
:::

[IMAGE_2]

::: resultat
$-6$ °C.
:::

::: attention Erreur fréquente
Lire $6$ °C en oubliant le signe.
:::

## Question 2 : Les amplitudes

::: methode
Amplitude $=$ maximale $-$ minimale.
:::

::: etape
$3 - (-8) = 11$ ; $-1 - (-11{,}5) = 10{,}5$ ; $4{,}5 - (-5) = 9{,}5$ ; $6 - (-2{,}5) = 8{,}5$ ; $2 - (-6) = 8$.
:::

[IMAGE:tr2770_q2]

::: resultat
$11$ ; $10{,}5$ ; $9{,}5$ ; $8{,}5$ ; $8$ (en °C).
:::

::: attention Erreur fréquente
Calculer $3 - 8 = -5$ : une amplitude est un écart, toujours positif.
:::

## Question 3 : Le jour qui a le plus varié

::: methode
On cherche la plus grande amplitude.
:::

::: etape
$11$ est la plus grande.
:::

::: resultat
Lundi ($11$ °C).
:::

::: attention Erreur fréquente
Choisir le jour le plus froid : on compare les amplitudes.
:::

## Question 4 : Les variations de la minimale

::: methode
Variation $=$ valeur finale $-$ valeur initiale.
:::

::: etape
$-11{,}5 - (-8) = -3{,}5$ ; $-5 - (-11{,}5) = 6{,}5$.
:::

::: resultat
$-3{,}5$ °C, puis $+6{,}5$ °C.
:::

::: attention Erreur fréquente
Inverser l'ordre : lundi est la valeur initiale.
:::

## Question 5 : A-t-il gelé toute la journée mardi ?

::: methode
Si la maximale est négative, toutes les températures du jour le sont.
:::

::: etape
Maximale de mardi : $-1$ °C, sous $0$.
:::

::: resultat
Oui : la maximale de mardi est $-1$ °C, donc toutes les températures sont négatives.
:::

::: attention Erreur fréquente
Regarder seulement la minimale : elle ne suffit pas.
:::

## Question 6 : Les températures de samedi

::: methode
Minimale : $4{,}5$ °C de moins que vendredi ; maximale : minimale $+$ amplitude.
:::

::: etape
$-6 - 4{,}5 = -10{,}5$ ; $-10{,}5 + 9 = -1{,}5$.
:::

[IMAGE:tr2770_q6]

::: resultat
Minimale $-10{,}5$ °C ; maximale $-1{,}5$ °C.
:::

::: attention Erreur fréquente
Calculer $-6 + 4{,}5$ : « plus basse » veut dire qu'on retire $4{,}5$.
:::

::: retenir
L'amplitude d'une journée est un écart : maximale $-$ minimale, toujours positive.
:::
"""

ETAPES[2771] = r"""
## Question 1 : Le parcours d'Anaïs

::: methode
On ajoute chaque carte à la case précédente.
:::

::: etape
$0 + 4 = 4$ ; $4 - 7 = -3$ ; $-3 - 2 = -5$ ; $-5 + 6 = 1$.
:::

[IMAGE_2]

::: resultat
$4$ ; $-3$ ; $-5$ ; $1$.
:::

::: attention Erreur fréquente
Repartir de $0$ à chaque carte.
:::

## Question 2 : Bastien après trois cartes

::: methode
La case est la somme des cartes tirées.
:::

::: etape
$(-3) + (+5) = 2$, puis $2 + (-8) = -6$.
:::

::: resultat
$(-3) + (+5) + (-8) = -6$.
:::

::: attention Erreur fréquente
Calculer $2 + (-8) = 6$ : $-8$ l'emporte, le résultat est négatif.
:::

## Question 3 : La carte cachée

::: methode
Carte $=$ case finale $-$ case avant la carte.
:::

::: etape
$-2 - (-6) = -2 + 6$.
:::

[IMAGE:tr2771_q3]

::: resultat
La quatrième carte est $+4$.
:::

::: attention Erreur fréquente
Calculer $-6 - (-2) = -4$ : on inverse finale et initiale.
:::

## Question 4 : La distance entre les pions

::: methode
Distance $=$ plus grande case $-$ plus petite case.
:::

::: etape
$1 - (-2) = 1 + 2$.
:::

[IMAGE:tr2771_q4]

::: resultat
$3$ cases.
:::

::: attention Erreur fréquente
Calculer $1 - 2 = -1$ : une distance est positive.
:::

## Question 5 : Le gagnant

::: methode
On compare les distances à zéro des deux cases.
:::

::: etape
Anaïs : $1$ ; Bastien : $2$.
:::

::: resultat
Anaïs (distance $1$ à zéro, contre $2$ pour Bastien).
:::

::: attention Erreur fréquente
Choisir Bastien parce que $-2 < 1$ : on compare des distances.
:::

## Question 6 : L'ordre des cartes

::: methode
La case d'arrivée est la somme des cartes ; on peut changer l'ordre des termes.
:::

::: etape
$4 - 7 - 2 + 6 = 1$, dans n'importe quel ordre.
:::

::: resultat
Oui : la case d'arrivée est la somme des cartes, qui ne dépend pas de l'ordre.
:::

::: attention Erreur fréquente
Penser que les cases intermédiaires comptent : seule l'arrivée est demandée.
:::

::: retenir
Une suite de déplacements revient à calculer une somme de relatifs.
:::
"""

ALT = {
    "tr2772_q2": "Droite graduée : de −7, on avance de 7 et on arrive à 0.",
    "tr2772_q3": "Barres : a) 12 + 9 = 21, donc −21 ; b) 23 − 15 = 8, donc −8.",
    "tr2772_q4": "Droite graduée : de 0 on recule de 6, puis encore de 4 : on arrive à −10.",
    "tr2773_q2": "Quatre soustractions transformées en additions de l'opposé : 5, −3,5, 0 et −5.",
    "tr2773_q4": "Droite graduée : 4 − 9 = −5 et 9 − 4 = 5 sont opposés.",
    "tr2768_q5": "Thermomètre : de −2 °C à 18 h à −6 °C la nuit, une baisse de 4 °C.",
    "tr2768_q6": "Thermomètre : de 3 °C à midi à −6 °C la nuit, un écart de 9 °C.",
    "tr2779_q2": "Barres : positifs 4 + 12 + 1 = 17, négatifs 7 + 9 + 3 = 19 ; D = −2.",
    "tr2779_q3": "Les termes 13,6 et −13,6, −8 et +8 s'annulent ; il reste 5 − 11 = −6.",
    "tr2780_q1": "F = 8 − (3 − 5) : la parenthèse vaut −2, puis 8 + 2 = 10.",
    "tr2780_q2": "G = (−4 + 9) − (2 − 10) : 5 et −8, puis 5 + 8 = 13.",
    "tr2780_q4": "K = 15 − 7 − 3 = 5 et L = 15 − (7 − 3) = 11 : résultats différents.",
    "tr2769_q4": "Termes manquants : 2 − (−5) = 7, −3 − (−8) = 5, −10 + 6 = −4.",
    "tr2787_q4": "Barres des déplacements −12, +7, −18 : distance 37 m, variation −23 m.",
    "tr2787_q5": "Échelle des altitudes : goéland à 8 m, sous-marin à −38 m, écart 46 m.",
    "tr2786_q2": "Diagramme des soldes du 1er au 12 mars ; le plus bas, −17,75 €, le 9 mars.",
    "tr2786_q6": "Échelle des soldes : de −11,50 € à 20 €, un versement de 31,50 €.",
    "en2786": "Le solde du compte le 1er mars : −12,50 €, sous le compte vide (0 €).",
    "tr2770_q2": "Barres de la minimale à la maximale de chaque jour, avec les amplitudes 11, 10,5, 9,5, 8,5 et 8.",
    "tr2770_q6": "Échelle des températures : vendredi −6, samedi minimale −10,5 et maximale −1,5.",
    "tr2771_q3": "Droite graduée : de −6 à −2, la carte cachée vaut +4.",
    "tr2771_q4": "Droite graduée : Anaïs en 1, Bastien en −2, 3 cases entre eux.",
    "cours_meme_signe": "Barres : (−6) + (−3), on additionne 6 + 3 = 9 et on garde le signe : −9.",
    "cours_signes_contraires": "Barres : (−9) + (+4), on soustrait 9 − 4 = 5 et on prend le signe de −9 : −5.",
    "cours_simplifiee": "Écriture simplifiée : +(+5) donne +5, +(−5) donne −5, −(+5) donne −5, −(−5) donne +5.",
    "cours_terme_manquant": "Droite graduée : … + (−4) = 3, on part de 7 et on recule de 4.",
    "cours_parentheses": "10 − (2 − 6) : la parenthèse vaut −4, puis 10 + 4 = 14.",
    "cours_addition": "Deux droites graduées : (−2) + (+5) = 3 et (+1) + (−4) = −3.",
    "cours_soustraction": "Deux droites graduées : 2 − (−3) = 5 et −1 − (+4) = −5.",
    "cours_thermometre": "Thermomètre : −7 °C à 7 h, 5 °C à 14 h, −1 °C à 22 h.",
    "cours_altitudes": "Altitudes : une mouette à 12 m et un poisson à −9 m, écart 21 m.",
    "cours_regrouper": "Jetons : 9 − 4 − 7 + 3, positifs 12 et négatifs −11, total 1.",
}
