# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 362 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_362_origine : « = » hors formules seulement dans un calcul entier ; nombre et unité (h, min) liés par une espace
# insécable, et « 8 h 05 » tenu sur une ligne (insécable aussi entre h et les minutes) : posés ici par _ex().
import re

SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

# Progression Découverte → Entraînement → Problème → Synthèse : 4875 (lire l'horloge avant midi) arrivait avant
# l'exercice « Entraînement » 4876 ; c'est une lecture d'horloge, donc un entraînement.
REMPLACE = [(4875, "Problème - Lire l’horloge juste avant midi", "Entraînement - Lire l’horloge juste avant midi")]

ETAPES = {}
_NB = chr(160)


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _ex(blocs, retenir):
    s = "".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n"
    s = re.sub(r"([\d$]) (h|min)(?!\w)", lambda m: m.group(1) + _NB + m.group(2), s)
    return re.sub(r"(\d" + _NB + r"h) (\d)", lambda m: m.group(1) + _NB + m.group(2), s)


ETAPES[4869] = _ex([
    (1, "Lire A", "Petite aiguille : l'heure ; grande aiguille : les minutes.", "La petite aiguille a dépassé le 8 ; la grande est sur le 4 : 4 × 5 = 20.",
     "[IMAGE:tr4869_q1_corrige]", "A indique **8 h 20**.", "Inverser les deux aiguilles et lire 4 h 40."),
    (2, "Lire B", "Même méthode.", "Petite aiguille entre 10 et 11 ; grande aiguille sur le 7 : 7 × 5 = 35.", "[IMAGE_2]",
     "B indique **10 h 35**.", "Lire 11 h 35 parce que la petite aiguille est près du 11."),
    (3, "La petite aiguille de B", "Comparer à la demi-heure.", "35 minutes, c'est plus qu'une demi-heure : la petite aiguille a passé le milieu entre 10 et 11.", "",
     "Elle est **entre 10 et 11**, un peu après le milieu.", "La laisser exactement sur le 10."),
    (4, "L'horloge C", "Même méthode.", "Petite aiguille après le 7 ; grande aiguille deux graduations après le 10 : 10 × 5 = 50 et 50 + 2 = 52.", "[IMAGE_3]",
     "C indique **7 h 52**.", "Lire 8 h 52 parce que la petite aiguille est près du 8."),
], "On lit le dernier nombre dépassé par la petite aiguille.")

ETAPES[4870] = _ex([
    (1, "Les minutes", "Compter de 5 en 5, puis les graduations.", "8 × 5 = 40 ; 40 + 2 = 42.", "[IMAGE:tr4870_q1_corrige]",
     "La grande aiguille indique **42 min**.", "Lire 8 minutes."),
    (2, "L'heure de l'après-midi", "Ajouter 12 aux heures.", "3 heures de l'après-midi : 3 + 12 = 15.", "[IMAGE_2]",
     "Il est **15 h 42**.", "Écrire 3 h 42 sans tenir compte de l'après-midi."),
    (3, "L'affichage digital", "Les heures, puis les minutes.", "15:42 : 15 pour les heures, 42 pour les minutes.", "[IMAGE:tr4870_q3_corrige]",
     "L'affichage est **15:42**.", "Écrire 42:15."),
    (4, "Une autre horloge", "Même méthode.", "5 × 5 = 25 ; 25 + 3 = 28 ; 4 + 12 = 16.", "[IMAGE_3]",
     "Il est **16 h 28**, affiché 16:28.", "Oublier d'ajouter 12 l'après-midi."),
], "Après midi, on ajoute 12 aux heures.")

ETAPES[4871] = _ex([
    (1, "Les minutes", "5 minutes d'un nombre au suivant.", "5 × 5 = 25 : la grande aiguille va sur le 5.", "[IMAGE:tr4871_q1_corrige]",
     "La grande aiguille pointe **vers le 5**.", "Mettre la grande aiguille sur le 1 à cause de 13 h."),
    (2, "Les heures", "13 h, c'est 1 heure de l'après-midi.", "La petite aiguille a dépassé le 1 sans atteindre le 2.", "[IMAGE_2]",
     "Le cadran représente **13 h 25**.", "Chercher un 13 sur le cadran."),
    (3, "Avant ou après le milieu ?", "Comparer 25 à 30.", r"$25<30$ : la moitié de l'heure n'est pas encore passée.", "[IMAGE:tr4871_q3_corrige]",
     "La petite aiguille est **avant le milieu** entre 1 et 2.", "La placer au milieu."),
    (4, "Placer 14 h 35", "Même méthode.", "7 × 5 = 35 : grande aiguille sur le 7 ; 14 h, c'est 2 h de l'après-midi.", "[IMAGE_3]",
     "Grande aiguille sur le 7, petite **un peu après le milieu** entre 2 et 3.", "Mettre la petite aiguille sur le 2."),
], "On place d'abord la grande aiguille, puis la petite.")

ETAPES[4872] = _ex([
    (1, "La 18e graduation", "15 minutes au 3, puis les graduations.", "18 − 15 = 3 : trois graduations après le 3.", "[IMAGE:tr4872_q1_corrige]",
     "La grande aiguille va **trois graduations après le 3**.", "Mettre la grande aiguille sur le 6 parce qu'il est 6 heures."),
    (2, "La petite aiguille", "Elle avance avec les minutes.", "18 minutes, c'est moins d'une demi-heure : entre 6 et 7, plus près du 6.", "[IMAGE_2]",
     "Les aiguilles représentent **6 h 18**.", "Mettre la petite aiguille sur le 7."),
    (3, "Pourquoi pas sur le 6 ?", "La petite aiguille n'est sur le 6 qu'à 6 h 00.", "À 6 h 18, elle a déjà un peu avancé vers le 7.", "",
     "Il faut la placer **après le 6**.", "Laisser la petite aiguille immobile."),
    (4, "Placer 9 h 43", "Même méthode.", "8 × 5 = 40 ; 40 + 3 = 43 : trois graduations après le 8.", "[IMAGE_3]",
     "Grande aiguille trois graduations après le 8, petite **plus près du 10**.", "Placer la petite aiguille sur le 9."),
], "La grande aiguille se place à la graduation près.")

ETAPES[4873] = _ex([
    (1, "Neuf heures moins le quart", "Retirer 15 minutes à 60.", "60 − 15 = 45 : il est encore 8 heures passées.", "[IMAGE:tr4873_q1_corrige]",
     "A correspond à **8 h 45**.", "Écrire 9 h 15."),
    (2, "Quatre heures moins vingt", "Retirer 20 minutes à 60.", "60 − 20 = 40 : il est encore 3 heures passées.", "[IMAGE:tr4873_q2_corrige]",
     "B correspond à **3 h 40**.", "Écrire 4 h 20."),
    (3, "Les aiguilles", "La grande aiguille, puis la petite.", "A : grande aiguille sur le 9, petite près du 9 ; B : grande aiguille sur le 8, petite près du 4.", "[IMAGE_2]",
     "A a dépassé **8 heures** ; B a dépassé **3 heures**.", "Mettre la petite aiguille de A exactement sur le 9."),
    (4, "Onze heures moins dix", "Même méthode.", "60 − 10 = 50 : il est 10 h 50.", "[IMAGE_3]",
     "Onze heures moins dix, c'est **10 h 50**.", "Écrire 11 h 10."),
], "« Moins » : on retire les minutes à l'heure annoncée.")

ETAPES[4874] = _ex([
    (1, "Deux heures de l'après-midi", "Ajouter 12.", "2 + 12 = 14.", "[IMAGE:tr4874_q1_corrige]",
     "A correspond à **14 h 10**.", "Écrire 2 h 10."),
    (2, "Sept heures du soir", "Ajouter 12.", "7 + 12 = 19.", "[IMAGE:tr4874_q2_corrige]",
     "B correspond à **19 h 50**.", "Écrire 17 h 50."),
    (3, "Midi et minuit", "Même position, moments différents.", "Midi s'écrit 12 h 00 et minuit 0 h 00 ; les deux aiguilles pointent vers le 12.", "[IMAGE_2]",
     "Même position, **deux moments différents**.", "Écrire 24 h 00 pour midi."),
    (4, "Huit heures trente-cinq du soir", "Ajouter 12.", "8 + 12 = 20.", "[IMAGE_3]",
     "Il est **20 h 35**.", "Écrire 8 h 35."),
], "On précise le moment de la journée en ajoutant 12 après midi.")

ETAPES[4875] = _ex([
    (1, "Lire l'horloge", "La petite aiguille n'a pas atteint le 12.", "Grande aiguille sur le 11 : 11 × 5 = 55.", "[IMAGE:tr4875_q1_corrige]",
     "Il est **11 h 55**.", "Lire 12 h 55."),
    (2, "Avec le mot moins", "Compter ce qui manque avant midi.", "60 − 55 = 5.", "[IMAGE_2]",
     "On dit **midi moins cinq**.", "Dire onze heures moins cinq."),
    (3, "La petite aiguille", "55 minutes sont déjà passées.", "Elle a dépassé le 11 sans atteindre le 12 : elle est tout près du 12.", "",
     "**Entre 11 et 12**, tout près du 12.", "La mettre exactement sur le 12."),
    (4, "Peu avant minuit", "Ajouter 12, puis compter ce qui manque.", "11 + 12 = 23 ; 60 − 50 = 10.", "[IMAGE_3]",
     "**23 h 50**, minuit moins dix.", "Écrire 11 h 50 pour une heure du soir."),
], "On lit l'heure déjà commencée, pas l'heure suivante.")

ETAPES[4876] = _ex([
    (1, "Le quart", "15 minutes font un quart d'heure.", "7 h 15 : la grande aiguille est sur le 3.", "[IMAGE:tr4876_q1_corrige]",
     "A : **sept heures et quart**.", "Dire sept heures moins le quart."),
    (2, "La demie", "30 minutes font une demi-heure.", "9 h 30 : la petite aiguille est au milieu entre 9 et 10.", "[IMAGE:tr4876_q2_corrige]",
     "B : **neuf heures et demie**.", "Mettre la petite aiguille sur le 9."),
    (3, "Midi moins le quart", "Compter ce qui manque avant midi.", "60 − 45 = 15 : un quart d'heure avant midi.", "[IMAGE_2]",
     "C : **midi moins le quart**.", "Dire onze heures moins le quart."),
    (4, "Six heures quarante-cinq", "Même méthode.", "60 − 45 = 15 : un quart d'heure avant 7 heures.", "[IMAGE_3]",
     "6 h 45 se dit **sept heures moins le quart**.", "Dire six heures moins le quart."),
], "Et quart : 15 minutes ; et demie : 30 minutes ; moins le quart : 15 minutes avant.")

ETAPES[4877] = _ex([
    (1, "La grande aiguille", "5 minutes d'un nombre au suivant.", "10 × 5 = 50 : la grande aiguille sur le 10 indique 50 minutes.", "[IMAGE:tr4877_q1_corrige]",
     "La grande aiguille est **bien placée**.", "Croire qu'elle indique 10 minutes."),
    (2, "La petite aiguille", "50 minutes sont passées depuis 4 heures.", "Elle doit être entre 4 et 5, très près du 5.", "[IMAGE:tr4877_q2_corrige]",
     "On la déplace **près du 5**, sans l'atteindre.", "La laisser sur le 4."),
    (3, "Le cadran corrigé", "Garder la grande aiguille, corriger la petite.", "La petite aiguille avance sans cesse : elle ne saute pas d'un nombre au suivant.", "[IMAGE_2]",
     "Le cadran corrigé représente **4 h 50**.", "Placer la petite aiguille exactement sur le 5."),
    (4, "Placer 7 h 30", "Même méthode.", "6 × 5 = 30 : grande aiguille sur le 6 ; petite au milieu entre 7 et 8.", "[IMAGE_3]",
     "Grande aiguille sur le 6, petite **au milieu** entre 7 et 8.", "Mettre la petite aiguille sur le 7."),
], "La petite aiguille avance un peu à chaque minute.")

ALT = {
    "cours_tr_lire": "Une horloge à 9 h 25 : petite aiguille juste après le 9, grande aiguille sur le 5.",
    "cours_tr_graduations": "La grande aiguille sur 38 minutes : 7 fois 5 donne 35, puis 3 graduations.",
    "cours_tr_petite": "À 3 h 10, la petite aiguille est près du 3 ; à 3 h 50, près du 4.",
    "cours_tr_demie": "Une horloge à 10 h 30 : petite aiguille au milieu entre 10 et 11, grande sur le 6.",
    "cours_tr_digital": "17 h 26 s'affiche 17:26 : 17 pour les heures, 26 pour les minutes.",
    "cours_tr_ajouter12": "5 h de l'après-midi s'écrivent 17 h ; 10 h du soir s'écrivent 22 h.",
    "tr4869_q1_corrige": "4 fois 5 donne 20 minutes ; petite aiguille entre 8 et 9 : 8 h 20.",
    "tr4870_q1_corrige": "8 fois 5 donne 40, plus 2 donne 42 minutes.",
    "tr4870_q3_corrige": "15 h 42 s'affiche 15:42 : 15 pour les heures, 42 pour les minutes.",
    "tr4871_q1_corrige": "5 fois 5 donne 25 : la grande aiguille va sur le 5.",
    "tr4871_q3_corrige": "25 est plus petit que 30 : avant le milieu entre 1 et 2.",
    "tr4872_q1_corrige": "18 moins 15 donne 3 : trois graduations après le 3.",
    "tr4873_q1_corrige": "60 moins 15 donne 45 : neuf heures moins le quart, c'est 8 h 45.",
    "tr4873_q2_corrige": "60 moins 20 donne 40 : quatre heures moins vingt, c'est 3 h 40.",
    "tr4874_q1_corrige": "2 plus 12 donne 14 : deux heures de l'après-midi, 14 h 10.",
    "tr4874_q2_corrige": "7 plus 12 donne 19 : sept heures du soir, 19 h 50.",
    "tr4875_q1_corrige": "11 fois 5 donne 55 minutes : il est 11 h 55.",
    "tr4876_q1_corrige": "7 h 15 se dit sept heures et quart.",
    "tr4876_q2_corrige": "9 h 30 se dit neuf heures et demie ; petite aiguille au milieu entre 9 et 10.",
    "tr4877_q1_corrige": "10 fois 5 donne 50 minutes : la grande aiguille est bien placée.",
    "tr4877_q2_corrige": "La petite aiguille sur le 4 est fausse ; elle va entre 4 et 5, près du 5.",
}
