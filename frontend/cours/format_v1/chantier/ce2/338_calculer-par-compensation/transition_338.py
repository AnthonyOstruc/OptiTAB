# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 338 (CE2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_338_origine : au moins 80 calculs extraits des phrases et recalculés, une méthode et un résultat par
# question, « À retenir » par exercice, correspondance des images.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}

ETAPES[4653] = r"""
## Question 1 : Les jetons en trop

::: methode
Comparer le plateau et l'ajout voulu.
:::

::: etape
20 − 18 = 2.
:::

[IMAGE_3]

::: resultat
Il faut reprendre **2 jetons**.
:::

::: attention Erreur fréquente
Reprendre 8 jetons.
:::

## Question 2 : Le total

::: methode
Ajouter 20, puis corriger.
:::

::: etape
37 + 20 = 57 ; 57 − 2 = 55.
:::

[IMAGE_2]

::: resultat
37 + 18 = **55** jetons.
:::

::: attention Erreur fréquente
S'arrêter à 57.
:::

## Question 3 : Ajouter 19

::: methode
Un jeton de plus que 18.
:::

::: etape
37 + 20 = 57 ; 57 − 1 = 56.
:::

[IMAGE:tr4653_q3_corrige]

::: resultat
37 + 19 = **56** jetons.
:::

::: attention Erreur fréquente
Retirer encore 2.
:::

## Question 4 : Ajouter 28

::: methode
Détour par 30.
:::

::: etape
37 + 30 = 67 ; 67 − 2 = 65.
:::

[IMAGE_4]

::: resultat
**65** jetons.
:::

::: attention Erreur fréquente
Écrire 67 + 2.
:::

::: retenir À retenir
On ajoute un nombre rond, puis on retire ce qu'on a mis en trop.
:::
"""

ETAPES[4654] = r"""
## Question 1 : Associer

::: methode
Chercher la dizaine entière juste au-dessus.
:::

::: etape
10 − 8 = 2 ; 30 − 28 = 2 ; 40 − 38 = 2.
:::

::: resultat
+10, +30, +40, puis toujours **−2**.
:::

::: attention Erreur fréquente
Corriger de 8 au lieu de 2.
:::

## Question 2 : Les trois sommes

::: methode
Deux étapes par calcul.
:::

::: etape
1 475 + 10 − 2 = 1 483 ; 3 206 + 30 − 2 = 3 234 ; 4 582 + 40 − 2 = 4 620.
:::

[IMAGE_2]

::: resultat
**1 483 ; 3 234 ; 4 620**.
:::

::: attention Erreur fréquente
Oublier la correction.
:::

## Question 3 : L'erreur de l'élève

::: methode
Comparer avec la bonne correction.
:::

::: etape
3 206 + 30 + 2 = 3 238 ; 3 238 − 3 234 = 4.
:::

[IMAGE:tr4654_q3_corrige]

::: resultat
Il a ajouté 2 au lieu de retirer 2 : **4 de trop**.
:::

::: attention Erreur fréquente
Corriger dans le mauvais sens.
:::

## Question 4 : 2 594 + 18

::: methode
Détour par 20.
:::

::: etape
2 594 + 20 = 2 614 ; 2 614 − 2 = 2 612.
:::

[IMAGE_3]

::: resultat
**2 612** ; on franchit 2 600.
:::

::: attention Erreur fréquente
Écrire 2 512.
:::

::: retenir À retenir
Ajouter 8, 18, 28 : une dizaine entière, puis −2.
:::
"""

ETAPES[4655] = r"""
## Question 1 : Les détours

::: methode
Dizaine entière juste au-dessus.
:::

::: etape
10 − 9 = 1 ; 20 − 19 = 1 ; 30 − 29 = 1 ; 40 − 39 = 1.
:::

::: resultat
+10, +20, +30, +40, puis toujours **−1**.
:::

::: attention Erreur fréquente
Corriger de 9.
:::

## Question 2 : Les quatre sommes

::: methode
Ajouter, puis retirer 1.
:::

::: etape
2 368 + 10 − 1 = 2 377 ; 5 407 + 20 − 1 = 5 426 ; 2 478 + 30 − 1 = 2 507 ; 6 291 + 40 − 1 = 6 330.
:::

[IMAGE_2]

::: resultat
**2 377 ; 5 426 ; 2 507 ; 6 330**.
:::

::: attention Erreur fréquente
Oublier de passer la centaine dans 2 507.
:::

## Question 3 : 9 960 + 39

::: methode
Un de moins que 40.
:::

::: etape
9 960 + 40 = 10 000 ; 10 000 − 1 = 9 999.
:::

[IMAGE:tr4655_q3_corrige]

::: resultat
**9 999**.
:::

::: attention Erreur fréquente
Répondre 10 001.
:::

## Question 4 : 3 995 + 29

::: methode
Détour par 30.
:::

::: etape
3 995 + 30 = 4 025 ; 4 025 − 1 = 4 024.
:::

[IMAGE_3]

::: resultat
**4 024** : le chiffre des milliers devient 4.
:::

::: attention Erreur fréquente
Écrire 3 024.
:::

::: retenir À retenir
Ajouter 9, 19, 29 : une dizaine entière, puis −1.
:::
"""

ETAPES[4656] = r"""
## Question 1 : Le sens

::: methode
On a retiré 1 de trop : on le rend.
:::

::: etape
3 207 − 20 = 3 187 ; 3 187 + 1 = 3 188.
:::

[IMAGE:tr4656_q1_corrige]

::: resultat
−10, −20, −30, −40, puis **+1**.
:::

::: attention Erreur fréquente
Retirer encore 1.
:::

## Question 2 : Les quatre différences

::: methode
Retirer, puis rendre 1.
:::

::: etape
1 504 − 10 + 1 = 1 495 ; 3 207 − 20 + 1 = 3 188 ; 6 432 − 30 + 1 = 6 403 ; 4 001 − 40 + 1 = 3 962.
:::

[IMAGE_2]

::: resultat
**1 495 ; 3 188 ; 6 403 ; 3 962**.
:::

::: attention Erreur fréquente
Écrire 3 960 pour la dernière.
:::

## Question 3 : Vérifier

::: methode
Ajouter ce qu'on a retiré.
:::

::: etape
3 962 + 39 = 4 001.
:::

[IMAGE:tr4656_q3_corrige]

::: resultat
On retrouve 4 001 : juste.
:::

::: attention Erreur fréquente
Vérifier par une soustraction.
:::

## Question 4 : 5 010 − 19

::: methode
Détour par 20.
:::

::: etape
5 010 − 20 = 4 990 ; 4 990 + 1 = 4 991 ; 4 991 + 19 = 5 010.
:::

[IMAGE_3]

::: resultat
**4 991**.
:::

::: attention Erreur fréquente
Écrire 4 989.
:::

::: retenir À retenir
Pour un retrait, on rend ce qu'on a retiré en trop.
:::
"""

ETAPES[4657] = r"""
## Question 1 : Les détours

::: methode
Nombre rond, puis sens de la correction.
:::

::: etape
A : 40 − 39 = 1, à rendre. B : 20 − 18 = 2, à retirer.
:::

::: resultat
A : −40 puis +1. B : +20 puis −2.
:::

::: attention Erreur fréquente
Mêmes corrections pour A et B.
:::

## Question 2 : A et B

::: methode
Calculer, puis comparer au départ.
:::

::: etape
4 100 − 40 + 1 = 4 061 ; 2 798 + 20 − 2 = 2 816.
:::

[IMAGE_2]

::: resultat
A = **4 061**, plus petit ; B = **2 816**, plus grand.
:::

::: attention Erreur fréquente
Trouver A plus grand que 4 100.
:::

## Question 3 : C

::: methode
20 est déjà une dizaine entière.
:::

::: etape
3 400 + 20 = 3 420.
:::

[IMAGE:tr4657_q3_corrige]

::: resultat
C = **3 420**, sans correction.
:::

::: attention Erreur fréquente
Corriger sans raison.
:::

## Question 4 : 7 000 − 9

::: methode
Détour par 10.
:::

::: etape
7 000 − 10 = 6 990 ; 6 990 + 1 = 6 991.
:::

[IMAGE_3]

::: resultat
**6 991** ; plus rapide que poser.
:::

::: attention Erreur fréquente
Écrire 6 989.
:::

::: retenir À retenir
On compense seulement si le nombre est proche d'une dizaine entière.
:::
"""

ETAPES[4658] = r"""
## Question 1 : Compléter jusqu'à 2 900

::: methode
Ajouter 30, puis corriger.
:::

::: etape
2 871 + 30 = 2 901 ; 30 − 1 = 29.
:::

[IMAGE_2]

::: resultat
2 871 + **29** = 2 900.
:::

::: attention Erreur fréquente
Répondre 30.
:::

## Question 2 : Retirer jusqu'à 6 371

::: methode
Retirer 30, puis corriger.
:::

::: etape
6 400 − 30 = 6 370 ; 30 − 1 = 29.
:::

[IMAGE_3]

::: resultat
6 400 − **29** = 6 371.
:::

::: attention Erreur fréquente
Répondre 31.
:::

## Question 3 : Comparer

::: methode
Regarder le sens de chaque correction.
:::

::: etape
2 871 + 29 = 2 900 ; 6 400 − 29 = 6 371.
:::

[IMAGE:tr4658_q3_corrige]

::: resultat
Même nombre **29** ; corrections opposées.
:::

::: attention Erreur fréquente
Croire que les nombres manquants diffèrent.
:::

## Question 4 : 1 562 + … = 1 600

::: methode
Ajouter 40, puis corriger.
:::

::: etape
1 562 + 40 = 1 602 ; 40 − 2 = 38.
:::

[IMAGE_4]

::: resultat
Nombre manquant : **38**.
:::

::: attention Erreur fréquente
Répondre 42.
:::

::: retenir À retenir
Pour un nombre manquant, le détour se corrige aussi.
:::
"""

ETAPES[4659] = r"""
## Question 1 : L'opération

::: methode
Recevoir : additionner.
:::

::: etape
On ajoute les 38 livres reçus au stock.
:::

::: resultat
Opération : **3 487 + 38**.
:::

::: attention Erreur fréquente
Soustraire les livres reçus.
:::

## Question 2 : Le détour par 40

::: methode
Ajouter 40, puis retirer 2.
:::

::: etape
3 487 + 40 = 3 527 ; 3 527 − 2 = 3 525.
:::

[IMAGE_2]

[IMAGE_3]

::: resultat
**3 525** livres.
:::

::: attention Erreur fréquente
Garder 3 527.
:::

## Question 3 : Vérifier

::: methode
Ajouter 30, puis 8.
:::

::: etape
3 487 + 30 = 3 517 ; 3 517 + 8 = 3 525.
:::

[IMAGE:tr4659_q3_corrige]

::: resultat
Total confirmé : **3 525**.
:::

::: attention Erreur fréquente
Ajouter 3 au lieu de 30.
:::

## Question 4 : Prêter 29 livres

::: methode
Retirer 30, puis rendre 1.
:::

::: etape
3 525 − 30 = 3 495 ; 3 495 + 1 = 3 496.
:::

[IMAGE_4]

::: resultat
**3 496** livres.
:::

::: attention Erreur fréquente
Écrire 3 494.
:::

::: retenir À retenir
Deux chemins différents doivent donner le même total.
:::
"""

ETAPES[4660] = r"""
## Question 1 : L'opération

::: methode
Utiliser des feuilles : les retirer du stock.
:::

::: etape
Le stock diminue de 19 feuilles.
:::

::: resultat
Opération : **2 604 − 19**.
:::

::: attention Erreur fréquente
Additionner.
:::

## Question 2 : Retirer 20, puis corriger

::: methode
Rendre la feuille retirée en trop.
:::

::: etape
2 604 − 20 = 2 584 ; 2 584 + 1 = 2 585.
:::

[IMAGE_2]

[IMAGE_3]

::: resultat
Il reste **2 585** feuilles.
:::

::: attention Erreur fréquente
Écrire 2 583.
:::

## Question 3 : Avec 20 feuilles

::: methode
Comparer les deux stocks.
:::

::: etape
2 604 − 20 = 2 584 ; 2 585 − 2 584 = 1.
:::

[IMAGE:tr4660_q3_corrige]

::: resultat
**2 584** : une feuille de moins.
:::

::: attention Erreur fréquente
Croire que le stock est le même.
:::

## Question 4 : 9 feuilles rapportées

::: methode
Rapporter : ajouter.
:::

::: etape
2 585 + 10 = 2 595 ; 2 595 − 1 = 2 594.
:::

[IMAGE_4]

::: resultat
**2 594** feuilles.
:::

::: attention Erreur fréquente
Retirer les feuilles rapportées.
:::

::: retenir À retenir
Utiliser : retirer ; rapporter : ajouter.
:::
"""

ETAPES[4661] = r"""
## Question 1 : Le résultat de Noé

::: methode
Suivre ses deux actions.
:::

::: etape
1 450 − 30 − 1 = 1 419 ; 30 + 1 = 31.
:::

[IMAGE:tr4661_q1_corrige]

::: resultat
Noé trouve 1 419 : il a retiré **31**.
:::

::: attention Erreur fréquente
Croire que retirer encore 1 corrige.
:::

## Question 2 : Corriger

::: methode
On a retiré 1 de trop : on le rend.
:::

::: etape
1 450 − 30 + 1 = 1 421.
:::

[IMAGE_2]

::: resultat
1 450 − 29 = **1 421**.
:::

::: attention Erreur fréquente
Garder −1.
:::

## Question 3 : Comparer et vérifier

::: methode
Écart, puis addition.
:::

::: etape
1 421 − 1 419 = 2 ; 1 421 + 29 = 1 450.
:::

[IMAGE:tr4661_q3_corrige]

::: resultat
Écart de 2 ; **1 421** confirmé.
:::

::: attention Erreur fréquente
Vérifier avec 1 419.
:::

## Question 4 : 2 300 − 39

::: methode
Retirer 40, puis rendre 1.
:::

::: etape
2 300 − 40 + 1 = 2 261 ; 2 261 + 39 = 2 300.
:::

[IMAGE_3]

::: resultat
**2 261**.
:::

::: attention Erreur fréquente
Écrire 2 259.
:::

::: retenir À retenir
Retrait : la correction se fait en rendant.
:::
"""

ALT = {
    "cours_tr_argent": "45 euros, plus 20, donne 65, moins 1 donne 64.",
    "cours_tr_centaine": "Sur une ligne : 495 plus 10 donne 505, moins 2 donne 503.",
    "cours_tr_millier": "2 996 plus 10 donne 3 006, moins 1 donne 3 005.",
    "cours_tr_retrait8": "Sur une ligne : 732 moins 20 donne 712, plus 2 donne 714.",
    "cours_tr_retrait39": "5 020 moins 40 donne 4 980, plus 1 donne 4 981.",
    "cours_tr_verifier": "4 981 + 39 = 5 020 : on retrouve le départ.",
    "cours_tr_famille": "Ajouter 8, 18, 28 : dizaine puis moins 2 ; ajouter 9, 19, 29 : dizaine puis moins 1.",
    "tr4653_q3_corrige": "37 plus 20 donne 57, moins 1 donne 56.",
    "tr4654_q3_corrige": "3 206 + 30 + 2 = 3 238 en orange ; 3 206 + 30 − 2 = 3 234 en vert.",
    "tr4655_q3_corrige": "9 960 plus 40 donne 10 000, moins 1 donne 9 999.",
    "tr4656_q1_corrige": "Sur une ligne : 3 207 moins 20 donne 3 187, plus 1 donne 3 188.",
    "tr4656_q3_corrige": "3 962 + 39 = 4 001.",
    "tr4657_q3_corrige": "3 400 plus 20 donne 3 420, sans correction.",
    "tr4658_q3_corrige": "Plus 30 puis moins 1 donne plus 29 ; moins 30 puis plus 1 donne moins 29.",
    "tr4659_q3_corrige": "3 487 plus 30 donne 3 517, plus 8 donne 3 525.",
    "tr4660_q3_corrige": "2 604 moins 19 donne 2 585 ; moins 20 donne 2 584.",
    "tr4661_q1_corrige": "Calcul de Noé : 1 450 moins 30 donne 1 420, moins 1 donne 1 419.",
    "tr4661_q3_corrige": "1 419 et 1 421 : écart de 2 ; 1 421 + 29 = 1 450.",
}
