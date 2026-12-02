# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 360 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_360_origine : calculs en centimes entiers (« = » hors formules seulement dans un calcul entier) ; montant et
# unité (€, c) séparés par une espace insécable, posée ici par _ex().
import re

SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

# Progression Découverte → Entraînement → Problème → Synthèse : 4858 (respecter un budget) arrivait après les deux
# problèmes de monnaie ; c'est lui-même un problème.
REMPLACE = [(4858, "Entraînement - Ranger des étiquettes et respecter un budget", "Problème - Ranger des étiquettes et respecter un budget")]

ETAPES = {}
_NB = chr(160)


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _ex(blocs, retenir):
    s = "".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n"
    return re.sub(r"([\d$]) (€|c)(?!\w)", lambda m: m.group(1) + _NB + m.group(2), s)


ETAPES[4851] = _ex([
    (1, "Huit centimes", "Euros avant la virgule, centimes après, sur deux chiffres.", "3 euros, puis 8 centimes écrits 08.", "[IMAGE:tr4851_q1_corrige]",
     "Le prix A est **3,08 €**.", "Écrire 3,8 €."),
    (2, "Cinquante centimes", "Même méthode.", "12 pour les euros, 50 pour les centimes.", "[IMAGE_2]",
     "Le prix B est **12,50 €**.", "Écrire 12,05 €."),
    (3, "Le rôle du zéro", "Lire les deux chiffres de centimes ensemble.", "3,80 € signifie 80 centimes ; il faut écrire 08 pour 8 centimes.", "[IMAGE:tr4851_q3_corrige]",
     "3,08 € et 3,80 € sont **deux prix différents**.", "Croire que le zéro ne compte pas."),
    (4, "Deux autres prix", "Même méthode.", "5 euros et 90 centimes ; 20 euros et 7 centimes, écrits 07.", "[IMAGE_3]",
     "**5,90 €** et **20,07 €**.", "Écrire 20,7 €."),
], "Après la virgule, on écrit toujours deux chiffres de centimes.")

ETAPES[4852] = _ex([
    (1, "Le prix A", "Multiplier les euros par 100, puis ajouter les centimes.", "4 × 100 = 400 ; 400 + 25 = 425.", "[IMAGE:tr4852_q1_corrige]",
     "4,25 € font **425 c**.", "Écrire 4 025 c."),
    (2, "Le prix B", "Même méthode.", "7 × 100 = 700 ; 700 + 3 = 703.", "[IMAGE:tr4852_q2_corrige]",
     "7,03 € font **703 c**.", "Écrire 730 c."),
    (3, "Le prix C", "Aucun centime en plus.", "10 × 100 = 1 000.", "[IMAGE_2]",
     "10 € font **1 000 c**, et s'écrivent aussi 10,00 €.", "Écrire 100 c."),
    (4, "Le prix de 15,40 €", "Même méthode.", "15 × 100 = 1 500 ; 1 500 + 40 = 1 540.", "[IMAGE_3]",
     "15,40 € font **1 540 c**.", "Écrire 1 504 c."),
], r"$1\,\text{€}=100\,\text{c}$ : on multiplie les euros par 100.")

ETAPES[4853] = _ex([
    (1, "Les euros de A", "Regrouper par centaines.", r"$508=500+8$ : 5 € et 8 c.", "[IMAGE:tr4853_q1_corrige]",
     "A vaut **5,08 €**.", "Écrire 5,8 €."),
    (2, "Les euros de B", "Même méthode.", r"$1260=1200+60$ : 12 € et 60 c.", "",
     "B vaut **12,60 €**.", "Écrire 1,26 €."),
    (3, "Représenter B", "Choisir un billet et des pièces.", "Un billet de 10 € et des pièces de 2 €, 50 c et 10 c : 1 000 + 200 + 50 + 10 = 1 260.", "[IMAGE_2]",
     "La composition donne bien **12,60 €**.", "Oublier de vérifier le total."),
    (4, "Les 2 005 c", "Même méthode.", "2 005 − 2 000 = 5 : 20 € et 5 c.", "[IMAGE_3]",
     "2 005 c font **20,05 €**.", "Écrire 20,50 €."),
], "On regroupe les centimes par centaines pour former des euros.")

ETAPES[4854] = _ex([
    (1, "6,05 € et 6,50 €", "Mêmes euros : comparer les centimes.", r"5 c contre 50 c : $605<650$.", "[IMAGE:tr4854_q1_corrige]",
     "6,05 € est **moins cher**.", "Croire que les deux prix sont égaux."),
    (2, "4,80 € et 480 c", "Écrire les deux sommes en centimes.", "400 + 80 = 480.", "[IMAGE:tr4854_q2_corrige]",
     "Les deux sommes sont **égales**.", "Comparer 4 et 480."),
    (3, "Les porte-monnaie", "Compter la valeur, pas le nombre de pièces.", r"A : 4 × 10 = 40 ; B : 50 c ; $40<50$.", "[IMAGE_2]",
     "**B** contient le plus d'argent.", "Choisir A parce qu'il a plus de pièces."),
    (4, "Deux paires", "Même méthode.", r"$209<290$ ; 7 × 100 = 700.", "[IMAGE_3]",
     "2,09 € est **plus petit** que 2,90 € ; 7 € est **égal** à 700 c.", "Lire 2,09 € comme 2,90 €."),
], "On compare deux prix en centimes.")

ETAPES[4855] = _ex([
    (1, "Cinq pièces", "Commencer par les plus grandes pièces.", "2 €, 1 €, 50 c, 20 c et 5 c.", "",
     "Une composition : **2 €, 1 €, 50 c, 20 c et 5 c**.", "Dépasser 3,75 €."),
    (2, "Le total", "Additionner en centimes.", "200 + 100 + 50 + 20 + 5 = 375.", "[IMAGE_2]",
     "**375 c**, soit 3,75 €.", "Oublier une pièce."),
    (3, "Échanger une pièce", "Même valeur, plus de pièces.", "10 + 10 = 20 ; 5 − 1 + 2 = 6.", "[IMAGE:tr4855_q3_corrige]",
     "Même valeur, **6 pièces**.", "Croire que la somme change."),
    (4, "Former 2,85 €", "Même méthode.", "200 + 50 + 20 + 10 + 5 = 285.", "[IMAGE_3]",
     "**2 €, 50 c, 20 c, 10 c et 5 c**.", "Utiliser six pièces."),
], "On additionne la valeur des pièces, en centimes.")

ETAPES[4856] = _ex([
    (1, "Compléter", "Compléter jusqu'à 5 €.", "De 65 c à 100 c : 100 − 65 = 35.", "[IMAGE:tr4856_q1_corrige]",
     "Il faut rendre **35 c**.", "Calculer seulement 5 − 4."),
    (2, "Les pièces", "Choisir des pièces qui font 35 c.", "20 + 10 + 5 = 35.", "[IMAGE_2]",
     "Par exemple **20 c, 10 c et 5 c**.", "Rendre 45 c."),
    (3, "Vérifier", "Prix plus monnaie.", "465 + 35 = 500.", "[IMAGE:tr4856_q3_corrige]",
     "On retrouve **le billet de 5 €**.", "Oublier de vérifier."),
    (4, "Un autre achat", "Compléter jusqu'à 4 €, puis jusqu'à 5 €.", "340 + 60 = 400, puis 1 € de plus : 60 + 100 = 160.", "[IMAGE_3]",
     "Il faut rendre **1,60 €**.", "Rendre seulement 60 c."),
], "Rendre la monnaie, c'est compléter le prix jusqu'à la somme payée.")

ETAPES[4857] = _ex([
    (1, "Jusqu'à 8 €", "Compléter les centimes.", "100 − 85 = 15.", "[IMAGE:tr4857_q1_corrige]",
     "Le premier complément est de **15 c**.", "Ajouter 85 c."),
    (2, "Jusqu'à 10 €", "Ajouter les euros qui manquent.", "De 8 € à 10 € : 2 € ; 15 + 200 = 215.", "[IMAGE_2]",
     "Il faut rendre **2,15 €**.", "Oublier les 15 c."),
    (3, "Pièces et contrôle", "Choisir les pièces, puis vérifier.", "200 + 10 + 5 = 215 ; 785 + 215 = 1 000.", "[IMAGE:tr4857_q3_corrige]",
     "**2 €, 10 c et 5 c** rendent 2,15 €.", "Oublier de vérifier."),
    (4, "Un jeu à 6,30 €", "Même méthode.", "630 + 70 = 700, puis 3 € : 70 + 300 = 370.", "[IMAGE_3]",
     "Il faut rendre **3,70 €**.", "Rendre 4,70 €."),
], "On complète d'abord jusqu'à l'euro suivant.")

ETAPES[4858] = _ex([
    (1, "En centimes", "Euros fois 100, plus les centimes.", "A : 809 c ; B : 890 c ; C : 850 c ; D : 805 c.", "",
     "Les prix sont **809 c, 890 c, 850 c et 805 c**.", "Confondre 8,09 € et 8,90 €."),
    (2, "Ranger", "Comparer les centimes.", r"$805<809<850<890$.", "[IMAGE_2]",
     "Ordre : **D, A, C, B**.", "Ranger A après C."),
    (3, "Le budget", "Comparer chaque prix à 810 c.", r"$805<810$ et $809<810$ ; $850>810$ et $890>810$.", "[IMAGE:tr4858_q3_corrige]",
     "On peut acheter **A ou D**.", "Choisir C, plus cher que le budget."),
    (4, "L'article E", "Convertir, puis placer.", r"8,10 € font 810 c : $809<810<850$.", "[IMAGE_3]",
     "E se place **entre A et C** ; on peut l'acheter tout juste.", "Placer E après B."),
], "On compare un prix au budget, en centimes.")

ETAPES[4859] = _ex([
    (1, "Lire 9,06 €", "Lire les deux chiffres de centimes.", "9 euros et 6 centimes : 900 + 6 = 906.", "[IMAGE:tr4859_q1_corrige]",
     "9,06 € font **906 c**.", "Lire 60 centimes."),
    (2, "La lecture de Lina", "Écrire soixante centimes.", "9,60 € : 900 + 60 = 960.", "[IMAGE_2]",
     "La lecture de Lina correspond à **9,60 €**.", "Écrire 9,06 €."),
    (3, "L'écart", "Soustraire en centimes.", "960 − 906 = 54.", "[IMAGE:tr4859_q3_corrige]",
     "L'écart est de **54 c** : on lit les deux chiffres ensemble.", "Penser que le zéro ne change rien."),
    (4, "La lecture de Noé", "Même méthode.", "5,08 € font 508 c ; 5,80 € font 580 c ; 580 − 508 = 72.", "[IMAGE_3]",
     "**Cinq euros et huit centimes** ; l'écart est de **72 c**.", "Lire 80 centimes."),
], "Le zéro après la virgule garde la place des dizaines de centimes.")

ALT = {
    "cours_tr_virgule": "5 euros et 7 centimes s'écrivent 5,07 € ; 5 euros et 70 centimes s'écrivent 5,70 €.",
    "cours_tr_centimes": "6 fois 100 donne 600, plus 12 donne 612 : 6,12 € font 612 c.",
    "cours_tr_composer": "Des pièces de 2 €, 50 c, 10 c et 5 c composent 2,65 €.",
    "cours_tr_comparer": "4,07 € et 4,70 € : 407 est plus petit que 470.",
    "tr4851_q1_corrige": "3 euros et 8 centimes s'écrivent 3,08 € : 8 centimes s'écrivent 08.",
    "tr4851_q3_corrige": "3,80 € : 80 centimes ; 3,08 € : 8 centimes.",
    "tr4852_q1_corrige": "4 fois 100 donne 400, plus 25 donne 425 : 4,25 € font 425 c.",
    "tr4852_q2_corrige": "7 fois 100 donne 700, plus 3 donne 703 : 7,03 € font 703 c.",
    "tr4853_q1_corrige": "508 égale 500 plus 8 : 5,08 €.",
    "tr4854_q1_corrige": "6,05 € et 6,50 € : 605 est plus petit que 650.",
    "tr4854_q2_corrige": "400 plus 80 donne 480 : 4,80 € et 480 c sont la même somme.",
    "tr4855_q3_corrige": "10 plus 10 donne 20, même valeur ; 5 moins 1 plus 2 donne 6 pièces.",
    "tr4856_q1_corrige": "100 moins 65 donne 35 : de 4,65 € à 5 €, il manque 35 c.",
    "tr4856_q3_corrige": "465 plus 35 donne 500 : on retrouve le billet de 5 €.",
    "tr4857_q1_corrige": "100 moins 85 donne 15 : de 7,85 € à 8 €, il manque 15 c.",
    "tr4857_q3_corrige": "200 plus 10 plus 5 donne 215 ; 785 plus 215 donne 1000.",
    "tr4858_q3_corrige": "805 et 809 sont plus petits que 810 ; 850 et 890 plus grands : A ou D.",
    "tr4859_q1_corrige": "9,06 € se lit 9 euros et 6 centimes : 906 c.",
    "tr4859_q3_corrige": "960 moins 906 donne 54 : le zéro change la valeur.",
}
