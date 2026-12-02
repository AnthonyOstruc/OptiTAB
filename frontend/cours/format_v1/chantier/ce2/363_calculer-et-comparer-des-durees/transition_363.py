# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 363 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_363_origine : « = » hors formules seulement dans un calcul entier ; nombre et unité (h, min) liés par une espace
# insécable, et « 8 h 05 » tenu sur une ligne : posés ici par _ex().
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
    s = re.sub(r"([\d$]) (h|min)(?!\w)", lambda m: m.group(1) + _NB + m.group(2), s)
    return re.sub(r"(\d" + _NB + r"h) (\d)", lambda m: m.group(1) + _NB + m.group(2), s)


ETAPES[4878] = _ex([
    (1, "Deux heures en minutes", "Une heure vaut 60 minutes.", "2 × 60 = 120 ; 120 + 15 = 135.", "[IMAGE:tr4878_q1_corrige]",
     "A vaut **135 min**.", "Écrire 215 min en comptant 100 minutes par heure."),
    (2, "Former une heure", "Retirer 60 minutes.", "95 − 60 = 35 : une heure et 35 minutes.", "[IMAGE_2]",
     "B vaut **1 h 35 min**.", "Écrire 9 h 5 min."),
    (3, "L'erreur de Noé", "Soixante minutes par heure.", "Noé compte 100 minutes par heure ; 60 + 60 + 15 = 135 et 60 + 35 = 95.", "[IMAGE:tr4878_q3_corrige]",
     "Les bonnes conversions sont **135 min** et **1 h 35 min**.", "Lire 2 h 15 min comme le nombre 215."),
    (4, "Deux autres échanges", "Même méthode.", "3 × 60 = 180 ; 180 + 10 = 190 ; 125 − 120 = 5.", "[IMAGE_3]",
     "**190 min** ; 125 min font **2 h 5 min**.", "Écrire 1 h 25 min pour 125 min."),
], "Une heure vaut 60 minutes, jamais 100.")

ETAPES[4879] = _ex([
    (1, "2 h et 130 min", "Comparer dans la même unité.", "2 × 60 = 120, et 120 est plus petit que 130.", "[IMAGE:tr4879_q1_corrige]",
     "2 h est **moins long** que 130 min.", "Comparer 2 et 130."),
    (2, "1 h 45 min et 100 min", "Réunir heures et minutes.", "60 + 45 = 105, et 105 est plus grand que 100.", "[IMAGE:tr4879_q2_corrige]",
     "1 h 45 min est **plus long** que 100 min.", "Lire 145 min."),
    (3, "Les deux intervalles", "Compter par bonds.", "A : 50 − 30 = 20 ; B : 60 − 40 = 20, puis 20 + 5 = 25.", "[IMAGE_2]",
     "A dure 20 min, B **25 min** : B est le plus long.", "Soustraire les heures entre elles."),
    (4, "L'intervalle C", "Même méthode.", "60 − 45 = 15 jusqu'à 11 h, puis 20 min : 15 + 20 = 35.", "[IMAGE_3]",
     "C dure **35 min**, plus que B.", "Calculer 20 − 45."),
], "On compare des durées dans la même unité.")

ETAPES[4880] = _ex([
    (1, "Jusqu'à 10 h", "Compléter jusqu'à l'heure entière.", "60 − 20 = 40.", "[IMAGE:tr4880_q1_corrige]",
     "Le premier bond dure **40 min**.", "Calculer 20 − 10."),
    (2, "Les dernières minutes", "De l'heure entière à l'arrivée.", "De 10 h à 10 h 05 : 5 minutes.", "",
     "Le second bond dure **5 min**.", "Compter une heure entière."),
    (3, "Réunir", "Additionner les bonds, puis contrôler.", "40 + 5 = 45 ; depuis 9 h 20, 40 min mènent à 10 h, puis 5 min à 10 h 05.", "[IMAGE_2]",
     "L'activité dure **45 min**.", "Soustraire les deux horaires comme des nombres ordinaires."),
    (4, "Passer par midi", "Même méthode.", "60 − 35 = 25 jusqu'à midi, puis 15 min : 25 + 15 = 40.", "[IMAGE_3]",
     "L'activité dure **40 min**.", "Oublier les 15 minutes après midi."),
], "On passe par l'heure entière pour compter.")

ETAPES[4881] = _ex([
    (1, "Jusqu'à 14 h", "Compléter jusqu'à l'heure entière.", "60 − 48 = 12.", "[IMAGE:tr4881_q1_corrige]",
     "Le premier bond dure **12 min**.", "Calculer 48 − 13."),
    (2, "Trois bonds", "Réunir les durées.", "12 + 60 + 12 = 84 ; 84 − 60 = 24.", "[IMAGE_2]",
     "La séance dure **1 h 24 min**.", "Oublier l'heure entière du milieu."),
    (3, "Depuis minuit", "Écrire les instants en minutes.", "13 × 60 + 48 = 828 ; 15 × 60 + 12 = 912 ; 912 − 828 = 84.", "[IMAGE:tr4881_q3_corrige]",
     "On retrouve **84 min**.", "Oublier d'ajouter les minutes."),
    (4, "Une autre séance", "Même méthode.", "60 − 37 = 23 ; 23 + 60 + 5 = 88 ; 88 − 60 = 28.", "[IMAGE_3]",
     "La séance dure **1 h 28 min**.", "Écrire 1 h 68 min."),
], "Pour plus d'une heure, on compte les bonds jusqu'aux heures entières.")

ETAPES[4882] = _ex([
    (1, "Une heure après", "Ajouter une heure.", "Une heure après 14 h 35, il est 15 h 35.", "",
     "On arrive à **15 h 35**.", "Ajouter 1 aux minutes."),
    (2, "Les 40 minutes", "Passer par 16 h.", "60 − 35 = 25 jusqu'à 16 h ; 40 − 25 = 15.", "[IMAGE_2]",
     "Le film finit à **16 h 15**.", "Écrire 15 h 75."),
    (3, "Contrôler", "Calculer en minutes depuis minuit.", "60 + 40 = 100 ; 14 × 60 + 35 = 875 ; 875 + 100 = 975 ; 16 × 60 + 15 = 975.", "[IMAGE:tr4882_q3_corrige]",
     "Le film dure **100 min** et finit à 16 h 15.", "Écrire 140 min pour 1 h 40 min."),
    (4, "Un film du soir", "Même méthode.", "Une heure après 20 h 50 : 21 h 50 ; 10 min jusqu'à 22 h, puis 15 min.", "[IMAGE_3]",
     "Le film finit à **22 h 15**.", "Écrire 21 h 75."),
], "Pour une heure de fin, on avance depuis le départ.")

ETAPES[4883] = _ex([
    (1, "Une heure avant", "Retirer une heure.", "Une heure avant 11 h 10 : 10 h 10.", "",
     "L'instant intermédiaire est **10 h 10**.", "Retirer l'heure aux minutes."),
    (2, "Encore 25 minutes", "Passer par 10 h.", "10 minutes jusqu'à 10 h ; 25 − 10 = 15 ; 15 minutes avant 10 h : 9 h 45.", "[IMAGE_2]",
     "La sortie commence à **9 h 45**.", "Écrire 10 h 15 en ajoutant au lieu de retirer."),
    (3, "Vérifier", "Avancer du départ à l'arrivée.", "585 + 85 = 670 : 670 minutes depuis minuit, c'est 11 h 10.", "[IMAGE:tr4883_q3_corrige]",
     "On retrouve **11 h 10**.", "Oublier de vérifier."),
    (4, "Une autre sortie", "Même méthode.", "15 minutes avant 16 h 40 : 16 h 25 ; deux heures avant : 14 h 25.", "[IMAGE_3]",
     "La sortie commence à **14 h 25**.", "Ajouter la durée au lieu de la retirer."),
], "Pour un départ, on recule depuis l'arrivée.")

ETAPES[4884] = _ex([
    (1, "Le premier trajet", "Ajouter 1 h, puis 30 min.", "Une heure après 7 h 18 : 8 h 18 ; trente minutes après : 8 h 48.", "[IMAGE:tr4884_q1_corrige]",
     "Le premier trajet finit à **8 h 48**.", "Écrire 8 h 78."),
    (2, "Le second trajet", "Passer par 9 h.", "60 − 48 = 12 ; 42 − 12 = 30.", "[IMAGE_2]",
     "Le train arrive à **9 h 30**.", "Écrire 8 h 90."),
    (3, "La durée totale", "Réunir les durées.", "60 + 30 + 42 = 132 ; 132 − 120 = 12 ; 438 + 132 = 570.", "[IMAGE:tr4884_q3_corrige]",
     "Durée totale : **2 h 12 min**.", "Écrire 1 h 72 min."),
    (4, "Un bus", "Même méthode.", "15 minutes après 13 h 45 : 14 h ; 35 minutes après : 14 h 35 ; puis 1 h 15 min : 15 h 50.", "[IMAGE_3]",
     "Le bus arrive à **15 h 50**.", "Oublier l'un des deux trajets."),
], "On enchaîne les trajets depuis l'instant intermédiaire.")

ETAPES[4885] = _ex([
    (1, "Réunir", "Additionner les durées.", "45 + 25 = 70 ; 70 − 60 = 10.", "[IMAGE:tr4885_q1_corrige]",
     "Les activités durent **1 h 10 min**.", "Écrire 70 h."),
    (2, "La fin", "Avancer depuis 10 h 20.", "Une heure après 10 h 20 : 11 h 20 ; 10 minutes de plus : 11 h 30.", "[IMAGE_2]",
     "Fin à **11 h 30**.", "Écrire 10 h 90."),
    (3, "Vérifier", "Retirer la marche, puis la visite.", "25 minutes avant 11 h 30 : 11 h 05 ; 45 minutes avant : 10 h 20.", "[IMAGE:tr4885_q3_corrige]",
     "On retrouve **10 h 20**.", "Oublier de retirer la visite."),
    (4, "Lecture et jeu", "Même méthode.", "35 + 40 = 75 ; 75 − 60 = 15 ; 1 h 15 min après 15 h 30 : 16 h 45.", "[IMAGE_3]",
     "**1 h 15 min** ; fin à **16 h 45**.", "Écrire 15 h 105."),
], "On peut réunir les durées avant d'avancer.")

ETAPES[4886] = _ex([
    (1, "Jusqu'à 9 h", "Compléter jusqu'à l'heure entière.", "60 − 50 = 10.", "[IMAGE:tr4886_q1_corrige]",
     "Le premier bond dure **10 min**.", "Compter 60 minutes parce qu'on change d'heure."),
    (2, "Le total", "Réunir les bonds.", "De 9 h à 9 h 10 : 10 min ; 10 + 10 = 20.", "[IMAGE_2]",
     "La durée totale est de **20 min**.", "Soustraire 850 de 910."),
    (3, "Répondre à Noé", "Vérifier en avançant.", "Depuis 8 h 50, 10 min mènent à 9 h, puis 10 min à 9 h 10.", "[IMAGE:tr4886_q3_corrige]",
     "Noé a tort : **20 min**, pas 60 min.", "Confondre changement d'heure et heure entière."),
    (4, "La réponse de Lina", "Même méthode.", "60 − 55 = 5 ; puis 5 min ; 5 + 5 = 10.", "[IMAGE_3]",
     "Il s'écoule **10 minutes**.", "Écrire 50 minutes."),
], "Changer d'heure ne veut pas dire qu'une heure entière est passée.")

ALT = {
    "cours_tr_soixante": "1 h égale 60 min ; 4 fois 60 donne 240 minutes dans 4 h.",
    "cours_tr_reculer": "Depuis 15 h 20, on recule de 20 min jusqu'à 15 h 00, puis d'une heure : départ 14 h 00.",
    "cours_tr_enchainer": "30 plus 50 donne 80 minutes ; 80 égale 60 plus 20 : 1 h 20 min.",
    "tr4878_q1_corrige": "2 fois 60 donne 120, plus 15 donne 135 : A vaut 135 min.",
    "tr4878_q3_corrige": "215 min est faux ; 60 plus 60 plus 15 donne 135 minutes.",
    "tr4879_q1_corrige": "2 fois 60 donne 120 ; 120 est plus petit que 130.",
    "tr4879_q2_corrige": "60 plus 45 donne 105 ; 105 est plus grand que 100.",
    "tr4880_q1_corrige": "60 moins 20 donne 40 : de 9 h 20 à 10 h, 40 min.",
    "tr4881_q1_corrige": "60 moins 48 donne 12 : de 13 h 48 à 14 h, 12 min.",
    "tr4881_q3_corrige": "828 et 912 minutes depuis minuit ; 912 moins 828 donne 84 minutes.",
    "tr4882_q3_corrige": "60 plus 40 donne 100 ; 875 plus 100 donne 975 minutes : 16 h 15.",
    "tr4883_q3_corrige": "585 plus 85 donne 670 minutes depuis minuit : 11 h 10.",
    "tr4884_q1_corrige": "7 h 18 plus 1 h 30 min mène à 8 h 48.",
    "tr4884_q3_corrige": "60 plus 30 plus 42 donne 132 ; 132 égale 120 plus 12 : 2 h 12 min.",
    "tr4885_q1_corrige": "45 plus 25 donne 70 ; 70 égale 60 plus 10 : 1 h 10 min.",
    "tr4885_q3_corrige": "11 h 30 moins 25 min donne 11 h 05 ; moins 45 min donne 10 h 20.",
    "tr4886_q1_corrige": "60 moins 50 donne 10 : de 8 h 50 à 9 h, 10 min.",
    "tr4886_q3_corrige": "60 min est faux ; 10 plus 10 donne 20 minutes.",
}
