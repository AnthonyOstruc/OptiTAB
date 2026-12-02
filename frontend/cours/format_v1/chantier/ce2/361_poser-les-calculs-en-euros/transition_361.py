# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 361 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_361_origine : contrôles en centimes entiers (« = » hors formules seulement dans un calcul entier) ; montant et
# unité (€, c) séparés par une espace insécable, posée ici par _ex().
import re

SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}
_NB = chr(160)


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _ex(blocs, retenir):
    s = "".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n"
    return re.sub(r"([\d$]) (€|c)(?!\w)", lambda m: m.group(1) + _NB + m.group(2), s)


ETAPES[4860] = _ex([
    (1, "Préparer les colonnes", "Aligner les virgules.", "4,56 € au-dessus de 15,30 € : euros sous euros, centimes sous centimes.", "",
     "L'addition est **bien posée**.", "Aligner les montants à droite sans regarder la virgule."),
    (2, "Calculer", "De droite à gauche.", r"Centimes : $6+0=6$ ; dizaines de centimes : $5+3=8$ ; euros : $4+5=9$ ; il reste la dizaine d'euros.",
     "[IMAGE_2]", "Le prix total est **19,86 €**.", "Commencer par la gauche."),
    (3, "En centimes", "Écrire les prix en centimes.", "456 + 1 530 = 1 986.", "[IMAGE:tr4860_q3_corrige]",
     "On retrouve **19,86 €**.", "Écrire 4 560 c pour 4,56 €."),
    (4, "Un troisième article", "Ajouter 2,75 € au total.", "1 986 + 275 = 2 261.", "[IMAGE_3]",
     "Le nouveau total est **22,61 €**.", "Oublier la retenue des centimes."),
], "On aligne les virgules, puis on calcule de droite à gauche.")

ETAPES[4861] = _ex([
    (1, "Le montant entier", "Écrire deux zéros de centimes.", "68 € s'écrit 68,00 €, virgule sous la virgule de 43,45 €.", "[IMAGE:tr4861_q1_corrige]",
     "Le second montant s'écrit **68,00 €**.", "Placer 68 sous les centimes."),
    (2, "La retenue", "Calculer de droite à gauche.", r"Centimes : 45 c ; euros : $3+8=11$, on écrit 1 et on retient 1 ; dizaines : $4+6+1=11$.", "[IMAGE_2]",
     "Le total est **111,45 €**.", "Oublier la retenue."),
    (3, "En centimes", "Écrire les montants en centimes.", "4 345 + 6 800 = 11 145.", "[IMAGE:tr4861_q3_corrige]",
     "**11 145 c**, soit 111,45 €.", "Écrire 68 c pour 68 €."),
    (4, "Ajouter 9 €", "Même méthode.", "9 € s'écrit 9,00 € : 2 560 + 900 = 3 460.", "[IMAGE_3]",
     "Le total est **34,60 €**.", "Ajouter 9 c."),
], "Un montant entier s'écrit avec deux zéros de centimes.")

ETAPES[4862] = _ex([
    (1, "Les centimes en euros", "Écrire 0 euro et deux chiffres de centimes.", "68 c s'écrivent 0,68 €.", "[IMAGE:tr4862_q1_corrige]",
     "On ajoute **0,68 €**.", "Écrire 68,00 €."),
    (2, "Les deux retenues", "De droite à gauche.", r"$5+8=13$, on écrit 3 et on retient 1 ; $8+6+1=15$, on écrit 5 et on retient 1 € ; $7+0+1=8$.", "[IMAGE_2]",
     "Le nouveau montant est **8,53 €**.", "Oublier la retenue d'un euro."),
    (3, "En centimes", "Ajouter en centimes.", "785 + 68 = 853.", "[IMAGE:tr4862_q3_corrige]",
     "**853 c**, soit 8,53 €.", "Ajouter 680 au lieu de 68."),
    (4, "Ajouter 45 c", "Même méthode.", "370 + 45 = 415.", "[IMAGE_3]",
     "Le nouveau prix est **4,15 €**.", "Écrire 48,70 €."),
], "Des centimes seuls s'écrivent avec 0 euro : 0,68 €.")

ETAPES[4863] = _ex([
    (1, "Préparer", "Écrire les trois montants en euros.", "143 € s'écrit 143,00 € ; 54 c s'écrivent 0,54 € ; 3,67 € ne change pas.", "[IMAGE:tr4863_q1_corrige]",
     "**143,00 €, 3,67 € et 0,54 €**.", "Écrire 54,00 € pour 54 c."),
    (2, "Trois lignes", "De droite à gauche.", r"$0+7+4=11$ ; $0+6+5+1=12$ ; $3+3+0+1=7$ ; puis 4 et 1.", "[IMAGE_2]",
     "La somme est **147,21 €**.", "Oublier une retenue."),
    (3, "En centimes", "Additionner en centimes.", "14 300 + 367 + 54 = 14 721.", "[IMAGE:tr4863_q3_corrige]",
     "**14 721 c**, soit 147,21 €.", "Écrire 143 c pour 143 €."),
    (4, "Trois autres sommes", "Même méthode.", "2 000 + 525 + 80 = 2 605.", "[IMAGE_3]",
     "Le total est **26,05 €**.", "Écrire 80,00 € pour 80 c."),
], "On prépare toutes les sommes en euros avant de poser.")

ETAPES[4864] = _ex([
    (1, "Choisir l'opération", "Un écart se calcule par une soustraction.", "74,56 € moins 15,30 €, virgules alignées.", "",
     "Il faut **une soustraction**.", "Additionner les deux prix."),
    (2, "La différence", "Échanger une dizaine d'euros.", r"$6-0=6$ ; $5-3=2$ ; euros : on échange une dizaine, $14-5=9$ ; dizaines : $6-1=5$.", "[IMAGE_2]",
     "La différence est **59,26 €**.", "Calculer 5 − 4 à l'envers."),
    (3, "Vérifier", "Ajouter le résultat au petit prix.", "5 926 + 1 530 = 7 456.", "[IMAGE:tr4864_q3_corrige]",
     "On retrouve **74,56 €**.", "Vérifier par une autre soustraction."),
    (4, "50 € et 27,35 €", "Même méthode.", "5 000 − 2 735 = 2 265.", "[IMAGE_3]",
     "L'écart est **22,65 €**.", "Mettre le petit montant en haut."),
], "Un écart de prix : une soustraction, vérifiée par une addition.")

ETAPES[4865] = _ex([
    (1, "L'échange", "Regarder les centimes.", "On ne peut pas retirer 50 c de 36 c : on échange 1 € contre 100 c.", "[IMAGE:tr4865_q1_corrige]",
     "On échange **1 € contre 100 c**.", "Retirer 36 de 50."),
    (2, "Soustraire", "Colonne par colonne.", r"$6-0=6$ ; $13-5=8$ ; $3-2=1$ ; $7-1=6$.", "[IMAGE_2]",
     "Le résultat est **61,86 €**.", "Oublier que 74 € sont devenus 73 €."),
    (3, "Vérifier", "Ajouter au montant retiré.", "6 186 + 1 250 = 7 436.", "[IMAGE:tr4865_q3_corrige]",
     "On retrouve **74,36 €**.", "Oublier de vérifier."),
    (4, "30,25 € moins 8,60 €", "Échanger, puis soustraire.", "3 025 − 860 = 2 165.", "[IMAGE_3]",
     "Le résultat est **21,65 €**.", "Calculer 6 − 2 au lieu d'échanger."),
], "Un échange ne change pas la valeur totale.")

ETAPES[4866] = _ex([
    (1, "L'opération", "Le total de deux achats : une addition.", "18,75 € plus 9,85 €, virgules alignées.", "",
     "On contrôle par **une addition**.", "Soustraire les deux prix."),
    (2, "Le vrai total", "De droite à gauche.", r"$5+5=10$ ; $7+8+1=16$ ; $8+9+1=18$ ; puis la dizaine d'euros.", "[IMAGE_2]",
     "Le vrai total est **28,60 €** : le ticket est faux.", "Oublier la retenue d'un euro."),
    (3, "L'erreur", "Chercher la retenue oubliée.", "75 c et 85 c font 160 c, soit 1 € et 60 c ; 2 860 − 2 760 = 100.", "[IMAGE:tr4866_q3_corrige]",
     "Le ticket a oublié **1 €**.", "Chercher l'erreur dans les centimes."),
    (4, "Un autre ticket", "Même méthode.", "1 265 + 755 = 2 020.", "[IMAGE_3]",
     "Le ticket est **faux** : le vrai total est 20,20 €.", "Accepter le total imprimé sans calculer."),
], "On contrôle un ticket en refaisant l'addition.")

ETAPES[4867] = _ex([
    (1, "Le prix total", "Poser l'addition.", "1 245 + 680 = 1 925.", "[IMAGE:tr4867_q1_corrige]",
     "Les achats coûtent **19,25 €**.", "Poser 6,80 € sans aligner les virgules."),
    (2, "La monnaie", "Poser la soustraction 20,00 € moins 19,25 €.", "2 000 − 1 925 = 75.", "[IMAGE_2]",
     "Il faut rendre **0,75 €**, soit 75 c.", "Calculer seulement 20 − 19."),
    (3, "Vérifier", "Prix plus monnaie.", "1 925 + 75 = 2 000.", "[IMAGE:tr4867_q3_corrige]",
     "On retrouve **le billet de 20 €**.", "Oublier de vérifier."),
    (4, "Deux autres objets", "Même méthode.", "835 + 590 = 1 425 ; 2 000 − 1 425 = 575.", "[IMAGE_3]",
     "Total **14,25 €** ; monnaie **5,75 €**.", "Oublier la retenue des centimes."),
], "Pour payer : additionner les prix, puis soustraire du billet.")

ETAPES[4868] = _ex([
    (1, "L'erreur de Noé", "Lire l'unité avant de placer.", "68,00 € font soixante-huit euros ; Noé devait ajouter 68 centimes.", "[IMAGE:tr4868_q1_corrige]",
     "Le second montant est **0,68 €**.", "Écrire 68,00 €."),
    (2, "Réparer", "Poser 43,45 € et 0,68 €.", r"$5+8=13$ ; $4+6+1=11$ ; $3+0+1=4$ ; puis 4.", "[IMAGE_2]",
     "Le bon total est **44,13 €**.", "Oublier la retenue d'un euro."),
    (3, "Vérifier", "Contrôler en centimes.", "4 345 + 68 = 4 413.", "[IMAGE:tr4868_q3_corrige]",
     "On retrouve **44,13 €** : on prépare l'unité avant de poser.", "Additionner 4 345 et 6 800."),
    (4, "L'erreur de Lina", "Même méthode.", "7 c s'écrivent 0,07 € : 1 240 + 7 = 1 247.", "[IMAGE_3]",
     "Le bon total est **12,47 €**.", "Écrire 7,00 €."),
], "Avant de poser, on écrit chaque montant dans la bonne unité.")

ALT = {
    "cours_tr_ecrire": "25 € s'écrit 25,00 € ; 40 c s'écrivent 0,40 € : deux chiffres de centimes.",
    "cours_tr_aligner": "Virgule sous virgule, euros sous euros, centimes sous centimes ; calcul de droite à gauche.",
    "tr4860_q3_corrige": "456 plus 1530 donne 1986 : 1 986 c, soit 19,86 €.",
    "tr4861_q1_corrige": "68 € s'écrit 68,00 €, virgule sous la virgule de 43,45 €.",
    "tr4861_q3_corrige": "4345 plus 6800 donne 11145 : 111,45 €.",
    "tr4862_q1_corrige": "68 c s'écrivent 0,68 €.",
    "tr4862_q3_corrige": "785 plus 68 donne 853 : 8,53 €.",
    "tr4863_q1_corrige": "143 € s'écrit 143,00 € ; 54 c s'écrivent 0,54 € ; 3,67 € ne change pas.",
    "tr4863_q3_corrige": "14300 plus 367 plus 54 donne 14721 : 147,21 €.",
    "tr4864_q3_corrige": "5926 plus 1530 donne 7456 : on retrouve 74,56 €.",
    "tr4865_q1_corrige": "On ne peut pas retirer 50 c de 36 c : 1 € contre 100 c, 73 € et 136 c.",
    "tr4865_q3_corrige": "6186 plus 1250 donne 7436 : on retrouve 74,36 €.",
    "tr4866_q3_corrige": "2860 moins 2760 donne 100 : le ticket a oublié 1 €.",
    "tr4867_q1_corrige": "1245 plus 680 donne 1925 : 19,25 €.",
    "tr4867_q3_corrige": "1925 plus 75 donne 2000 : on retrouve le billet de 20 €.",
    "tr4868_q1_corrige": "68,00 € font 68 euros, c'est faux ; 0,68 € font 68 centimes.",
    "tr4868_q3_corrige": "4345 plus 68 donne 4413 : 44,13 €.",
}
