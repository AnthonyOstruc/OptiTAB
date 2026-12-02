# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 337 (CE2, 01/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_337_origine : au moins 65 calculs extraits et recalculés ; la seule égalité fausse autorisée est la
# proposition de Lina dans l'énoncé de 4652 (jamais recopiée dans les étapes).
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}

ETAPES[4644] = r"""
## Question 1 : Calculer

::: methode
De droite à gauche, rang par rang.
:::

::: etape
7 − 5 = 2 ; 6 − 4 = 2 ; 8 − 3 = 5 ; 5 − 2 = 3.
:::

[IMAGE_2]

::: resultat
Termes 5 867 et 2 345 ; différence **3 522**.
:::

::: attention Erreur fréquente
Commencer par les milliers.
:::

## Question 2 : Vérifier

::: methode
Différence + second terme = premier terme.
:::

::: etape
3 522 + 2 345 = 5 867 ; chaque chiffre du haut était assez grand.
:::

[IMAGE:tr4644_q2_corrige]

::: resultat
Vérification juste ; aucun échange.
:::

::: attention Erreur fréquente
Vérifier en soustrayant encore.
:::

## Question 3 : Retirer 1 de moins

::: methode
On retire 1 de moins : il reste 1 de plus.
:::

::: etape
5 867 − 2 344 = 3 523.
:::

::: resultat
**3 523**.
:::

::: attention Erreur fréquente
Répondre 3 521.
:::

## Question 4 : 9 876 − 4 532

::: methode
Comparer les chiffres de chaque rang.
:::

::: etape
6 − 2 = 4 ; 7 − 3 = 4 ; 8 − 5 = 3 ; 9 − 4 = 5.
:::

[IMAGE_3]

::: resultat
9 876 − 4 532 = **5 344**, sans échange.
:::

::: attention Erreur fréquente
Faire un échange inutile.
:::

::: retenir À retenir
Sans échange, on retire rang par rang depuis les unités.
:::
"""

ETAPES[4645] = r"""
## Question 1 : Estimer

::: methode
Arrondir les termes.
:::

::: etape
4 300 − 1 800 = 2 500.
:::

[IMAGE:tr4645_q1_corrige]

::: resultat
Environ **2 500**.
:::

::: attention Erreur fréquente
Prendre l'estimation pour le résultat.
:::

## Question 2 : Trois échanges

::: methode
Ouvrir un groupe du rang de gauche quand il en manque.
:::

::: etape
15 − 6 = 9 ; 11 − 8 = 3 ; 12 − 7 = 5 ; 3 − 1 = 2.
:::

[IMAGE_2]

::: resultat
4 325 − 1 786 = **2 539**.
:::

::: attention Erreur fréquente
Oublier de retirer le groupe ouvert.
:::

## Question 3 : Inverser ?

::: methode
On retire toujours le chiffre du bas.
:::

::: etape
6 − 5 serait faux ; on vérifie : 2 539 + 1 786 = 4 325.
:::

[IMAGE:tr4645_q3_corrige]

::: resultat
Non ; la différence **2 539** est confirmée.
:::

::: attention Erreur fréquente
Écrire 6 − 5 aux unités.
:::

## Question 4 : 6 152 − 2 847

::: methode
Échanger seulement où il manque.
:::

::: etape
12 − 7 = 5 ; 4 − 4 = 0 ; 11 − 8 = 3 ; 5 − 2 = 3.
:::

[IMAGE_3]

::: resultat
6 152 − 2 847 = **3 305** ; deux échanges.
:::

::: attention Erreur fréquente
Oublier le zéro des dizaines.
:::

::: retenir À retenir
Un échange : un groupe de moins à gauche, dix de plus à droite.
:::
"""

ETAPES[4646] = r"""
## Question 1 : Les échanges

::: methode
Ouvrir un millier, une centaine, puis une dizaine.
:::

::: etape
5 000 + 900 + 90 + 14 = 6 004.
:::

[IMAGE_3]

::: resultat
5 M, 9 C, 9 D, 14 U : toujours **6 004**.
:::

::: attention Erreur fréquente
Croire que la quantité change.
:::

## Question 2 : Calculer et vérifier

::: methode
Retirer, puis additionner pour contrôler.
:::

::: etape
14 − 8 = 6 ; 9 − 5 = 4 ; 9 − 7 = 2 ; 5 − 2 = 3 ; 3 246 + 2 758 = 6 004.
:::

[IMAGE_2]

::: resultat
6 004 − 2 758 = **3 246**.
:::

::: attention Erreur fréquente
Écrire 10 au lieu de 9 aux centaines.
:::

## Question 3 : 5 milliers

::: methode
Suivre le millier ouvert.
:::

::: etape
Un millier est devenu 10 centaines : 6 − 1 = 5.
:::

::: resultat
Il reste 5 milliers ; le sixième a été ouvert.
:::

::: attention Erreur fréquente
Garder 6 milliers.
:::

## Question 4 : 7 005 − 3 869

::: methode
Même cascade d'échanges.
:::

::: etape
15 − 9 = 6 ; 9 − 6 = 3 ; 9 − 8 = 1 ; 6 − 3 = 3.
:::

[IMAGE_4]

::: resultat
7 005 − 3 869 = **3 136**.
:::

::: attention Erreur fréquente
Écrire 4 136.
:::

::: retenir À retenir
À travers des zéros, on ouvre les groupes un par un.
:::
"""

ETAPES[4647] = r"""
## Question 1 : Encadrer

::: methode
Retirer 3 000, puis 4 000.
:::

::: etape
8 000 − 4 000 = 4 000 ; 8 000 − 3 000 = 5 000.
:::

[IMAGE:tr4647_q1_corrige]

::: resultat
4 000 < différence < 5 000.
:::

::: attention Erreur fréquente
Inverser les bornes.
:::

## Question 2 : Poser

::: methode
Préparer 7 M, 9 C, 9 D, 10 U.
:::

::: etape
10 − 6 = 4 ; 9 − 8 = 1 ; 9 − 4 = 5 ; 7 − 3 = 4.
:::

[IMAGE_2]

[IMAGE_3]

::: resultat
8 000 − 3 486 = **4 514**, dans l'encadrement.
:::

::: attention Erreur fréquente
Écrire 5 514 en gardant 8 milliers.
:::

## Question 3 : Deux retraits

::: methode
Retirer rien, ou tout.
:::

::: etape
8 000 − 0 = 8 000 ; 8 000 − 8 000 = 0.
:::

::: resultat
**8 000** et **0**.
:::

::: attention Erreur fréquente
Confondre les deux.
:::

## Question 4 : 6 000 − 2 715

::: methode
Préparer, puis retirer.
:::

::: etape
6 000 − 2 715 = 3 285 ; 3 285 + 2 715 = 6 000.
:::

[IMAGE_4]

::: resultat
**3 285**, entre 3 000 et 4 000.
:::

::: attention Erreur fréquente
Écrire 4 285.
:::

::: retenir À retenir
On estime avant de poser pour contrôler.
:::
"""

ETAPES[4648] = r"""
## Question 1 : Aligner

::: methode
Aligner par la droite.
:::

::: etape
6 sous 1, 7 sous 4, 8 sous le 0.
:::

[IMAGE:tr4648_q1_corrige]

::: resultat
876 sous les trois derniers chiffres.
:::

::: attention Erreur fréquente
Aligner par la gauche.
:::

## Question 2 : Calculer

::: methode
Ouvrir les groupes nécessaires.
:::

::: etape
6 M, 9 C, 13 D, 11 U : 11 − 6 = 5 ; 13 − 7 = 6 ; 9 − 8 = 1.
:::

[IMAGE_2]

::: resultat
7 041 − 876 = **6 165**.
:::

::: attention Erreur fréquente
Oublier les milliers.
:::

## Question 3 : Vérifier

::: methode
Compléter l'addition.
:::

::: etape
876 + 6 165 = 7 041.
:::

[IMAGE:tr4648_q3_corrige]

::: resultat
Nombre manquant : **6 165**.
:::

::: attention Erreur fréquente
Additionner 7 041 et 876.
:::

## Question 4 : 5 032 − 947

::: methode
7 sous 2, 4 sous 3, 9 sous 0.
:::

::: etape
5 032 − 947 = 4 085 ; 4 085 + 947 = 5 032.
:::

[IMAGE_3]

::: resultat
**4 085**.
:::

::: attention Erreur fréquente
Placer 947 sous 503.
:::

::: retenir À retenir
Un terme plus court s'aligne par la droite.
:::
"""

ETAPES[4649] = r"""
## Question 1 : De tête

::: methode
Retirer peu à un nombre rond.
:::

::: etape
10 000 − 1 = 9 999 ; 9 998 − 8 = 9 990.
:::

::: resultat
**9 999** et **9 990**.
:::

::: attention Erreur fréquente
Poser ces calculs simples.
:::

## Question 2 : Poser

::: methode
Ouvrir à travers le zéro.
:::

::: etape
15 − 7 = 8 ; 9 − 8 = 1 ; 12 − 4 = 8 ; 6 − 2 = 4.
:::

[IMAGE_2]

::: resultat
7 305 − 2 487 = **4 818**.
:::

::: attention Erreur fréquente
Écrire 5 818.
:::

## Question 3 : Vérifier

::: methode
Additionner différence et second terme.
:::

::: etape
4 818 + 2 487 = 7 305.
:::

[IMAGE:tr4649_q3_corrige]

::: resultat
Différence **4 818** confirmée.
:::

::: attention Erreur fréquente
Additionner les deux termes.
:::

## Question 4 : 6 204 − 3 579

::: methode
Poser avec les échanges.
:::

::: etape
14 − 9 = 5 ; 9 − 7 = 2 ; 11 − 5 = 6 ; 5 − 3 = 2.
:::

[IMAGE_3]

::: resultat
6 204 − 3 579 = **2 625**.
:::

::: attention Erreur fréquente
Écrire 3 625.
:::

::: retenir À retenir
De tête pour les nombres ronds ; posé quand il y a des échanges.
:::
"""

ETAPES[4650] = r"""
## Question 1 : L'opération

::: methode
Vendre, c'est retirer.
:::

::: etape
On part de 3 204 et on enlève les 1 875 vendues.
:::

::: resultat
Opération : **3 204 − 1 875**.
:::

::: attention Erreur fréquente
Additionner les deux nombres.
:::

## Question 2 : Le stock

::: methode
Poser avec les échanges.
:::

::: etape
3 204 − 1 875 = 1 329 ; 1 329 + 1 875 = 3 204.
:::

[IMAGE_2]

[IMAGE_4]

::: resultat
Il reste **1 329** enveloppes.
:::

::: attention Erreur fréquente
Écrire 2 329.
:::

## Question 3 : La livraison

::: methode
Ajouter la livraison.
:::

::: etape
1 329 + 171 = 1 500.
:::

[IMAGE_3]

::: resultat
Oui : **1 500** enveloppes.
:::

::: attention Erreur fréquente
Retirer la livraison.
:::

## Question 4 : Une nouvelle vente

::: methode
Retirer la vente.
:::

::: etape
1 500 − 638 = 862 ; 862 + 638 = 1 500.
:::

[IMAGE_5]

::: resultat
**862** enveloppes.
:::

::: attention Erreur fréquente
Écrire 962.
:::

::: retenir À retenir
Vendre : soustraire ; recevoir : additionner.
:::
"""

ETAPES[4651] = r"""
## Question 1 : L'égalité

::: methode
Parcouru + restant = trajet.
:::

::: etape
1 675 + … = 2 450, donc on calcule 2 450 − 1 675.
:::

::: resultat
Distance restante : **2 450 − 1 675**.
:::

::: attention Erreur fréquente
Calculer 2 450 + 1 675.
:::

## Question 2 : La distance restante

::: methode
Soustraire, puis additionner pour vérifier.
:::

::: etape
2 450 − 1 675 = 775 ; 1 675 + 775 = 2 450.
:::

[IMAGE_2]

[IMAGE_3]

::: resultat
Il reste **775 m**.
:::

::: attention Erreur fréquente
Écrire 1 775.
:::

## Question 3 : 100 m de plus

::: methode
Retirer 100 m au reste.
:::

::: etape
775 − 100 = 675.
:::

[IMAGE:tr4651_q3_corrige]

::: resultat
Il reste **675 m**.
:::

::: attention Erreur fréquente
Ajouter les 100 m.
:::

## Question 4 : Un autre trajet

::: methode
Trajet moins partie parcourue.
:::

::: etape
3 000 − 1 245 = 1 755 ; 1 755 + 1 245 = 3 000.
:::

[IMAGE_4]

::: resultat
Il reste **1 755 m**.
:::

::: attention Erreur fréquente
Écrire 2 755.
:::

::: retenir À retenir
Ce qui reste = total − partie connue.
:::
"""

ETAPES[4652] = r"""
## Question 1 : Contrôler Lina

::: methode
Additionner sa différence et le second terme.
:::

::: etape
3 324 + 1 678 = 5 002, pas 4 002.
:::

[IMAGE_2]

::: resultat
La proposition de Lina est **fausse**.
:::

::: attention Erreur fréquente
Croire un résultat sans le vérifier.
:::

## Question 2 : Reposer

::: methode
Préparer 3 M, 9 C, 9 D, 12 U.
:::

::: etape
12 − 8 = 4 ; 9 − 7 = 2 ; 9 − 6 = 3 ; 3 − 1 = 2.
:::

[IMAGE_3]

::: resultat
4 002 − 1 678 = **2 324**.
:::

::: attention Erreur fréquente
Garder 4 milliers après l'échange.
:::

## Question 3 : L'erreur

::: methode
Comparer les deux résultats.
:::

::: etape
3 324 − 2 324 = 1 000 ; 2 324 + 1 678 = 4 002.
:::

[IMAGE:tr4652_q3_corrige]

::: resultat
1 000 en trop ; différence correcte **2 324**.
:::

::: attention Erreur fréquente
Oublier de retirer le millier ouvert.
:::

## Question 4 : Le résultat de Noé

::: methode
Contrôler par une addition.
:::

::: etape
5 547 + 2 456 = 8 003 ; 4 547 + 2 456 = 7 003.
:::

[IMAGE_4]

::: resultat
Noé se trompe ; la bonne différence est **4 547**.
:::

::: attention Erreur fréquente
Garder les 7 milliers.
:::

::: retenir À retenir
On vérifie toujours une différence par une addition.
:::
"""

ALT = {
    "cours_tr_termes": "2 764 − 1 321 = 1 443 : deux termes et la différence.",
    "cours_tr_complement": "Barre de 2 764 : partie retirée 1 321, partie restante 1 443.",
    "cours_tr_controle": "Addition 1 443 + 1 321 = 2 764 pour vérifier.",
    "cours_tr_estimer": "Barre de 5 000 : 2 800 retirés, 2 200 restent.",
    "cours_tr_milliers": "Soustraction 4 000 − 1 257 = 2 743 après échanges.",
    "cours_tr_aligner": "Soustraction 5 041 − 368 = 4 673, 368 aligné à droite.",
    "tr4644_q2_corrige": "Addition 3 522 + 2 345 = 5 867.",
    "tr4645_q1_corrige": "Barre de 4 300 : 1 800 retirés, environ 2 500 restent.",
    "tr4645_q3_corrige": "Addition 2 539 + 1 786 = 4 325.",
    "tr4647_q1_corrige": "4 000 < 4 514 < 5 000.",
    "tr4648_q1_corrige": "876 aligné à droite sous 7 041.",
    "tr4648_q3_corrige": "Addition 876 + 6 165 = 7 041.",
    "tr4649_q3_corrige": "Addition 4 818 + 2 487 = 7 305.",
    "tr4651_q3_corrige": "775 m moins 100 m : il reste 675 m.",
    "tr4652_q3_corrige": "Addition 2 324 + 1 678 = 4 002.",
}
