# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 357 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_357_origine : échanges d'unités dans un bloc $…$ avec \text{ cm}… ; hors formules, « = » seulement dans un
# calcul entier simple.
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _ex(blocs, retenir):
    return "".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n"


ETAPES[4824] = _ex([
    (1, "Les côtés opposés", "Dans un rectangle, les côtés opposés sont égaux.", "Opposé au côté de 6 cm : 6 cm ; opposé au côté de 3 cm : 3 cm.", "[IMAGE:tr4824_q1_corrige]",
     "Les deux autres côtés mesurent **6 cm et 3 cm**.", "Croire que les quatre côtés sont différents."),
    (2, "Le tour complet", "Suivre les quatre côtés.", "6 + 3 + 6 + 3 = 18.", "[IMAGE_2]",
     "Le périmètre est de **18 cm**.", "Calculer seulement 6 + 3."),
    (3, "Sur papier", "Tracer avec règle et équerre, puis mesurer.", "Deux côtés de 6 cm, deux de 3 cm : la somme doit être proche de 18 cm.", "",
     "Le rectangle tracé a un périmètre de **18 cm**.", "Mesurer le dessin à l'écran."),
    (4, "Un rectangle de 8 cm sur 3 cm", "Même méthode.", "8 + 3 + 8 + 3 = 22 ; 22 − 18 = 4.", "[IMAGE_3]",
     "**22 cm**, soit 4 cm de plus.", "Ajouter seulement 2 cm."),
], "Rectangle : deux longueurs, chacune comptée deux fois.")

ETAPES[4825] = _ex([
    (1, "Les trois côtés", "Un tour passe par chaque côté une fois.", "4 cm, 5 cm et 6 cm, sans traverser le triangle.", "[IMAGE:tr4825_q1_corrige]",
     "On compte **les trois côtés**.", "Oublier un côté."),
    (2, "Un tour", "Additionner les trois côtés.", "4 + 5 + 6 = 15.", "[IMAGE_2]",
     "Le périmètre est de **15 cm**.", "Écrire 15 sans unité."),
    (3, "Deux tours", "Doubler un tour.", "15 + 15 = 30.", "[IMAGE:tr4825_q3_corrige]",
     "La voiture parcourt **30 cm**.", "Ajouter 2 à 15."),
    (4, "Trois côtés égaux", "Même méthode.", "5 + 5 + 5 = 15, ou 3 × 5 = 15.", "[IMAGE_3]",
     "**15 cm**, comme le premier triangle.", "Compter quatre côtés."),
], "Triangle : on additionne ses trois côtés.")

ETAPES[4826] = _ex([
    (1, "Les autres côtés", "Un carré a quatre côtés égaux.", "Le côté connu mesure 7 cm : les trois autres aussi.", "[IMAGE:tr4826_q1_corrige]",
     "Quatre côtés de **7 cm**.", "Croire qu'il manque des mesures."),
    (2, "Le tour", "Additionner les quatre côtés.", "7 + 7 + 7 + 7 = 28.", "[IMAGE_2]",
     "Le périmètre est de **28 cm**.", "Calculer seulement 7 + 7."),
    (3, "Une mesure suffit", "Utiliser l'égalité des côtés.", "Une mesure donne les quatre côtés ; on compte quand même les quatre.", "",
     "Une mesure suffit, mais **quatre côtés** forment le contour.", "Compter le côté connu une seule fois."),
    (4, "Un carré de 9 cm", "Même méthode.", "9 + 9 + 9 + 9 = 36, ou 4 × 9 = 36.", "[IMAGE_3]",
     "Le périmètre est de **36 cm**.", "Calculer 9 + 9 + 9."),
], "Carré : quatre fois la longueur du côté.")

ETAPES[4827] = _ex([
    (1, "Préparer", "Reproduire, puis aligner les origines.", "Sommets sur les nœuds du quadrillage ; deux demi-droites aux origines au même niveau.", "",
     "Les deux reports partiront **du même niveau**.", "Placer les origines n'importe où."),
    (2, "Reporter", "Côté après côté, au compas.", "Trois côtés pour A, quatre pour B, bout à bout.", "[IMAGE_2]",
     "Chaque report donne **tout un contour**.", "Laisser un trou entre deux reports."),
    (3, "Comparer", "Regarder les arrivées.", "Les deux reports arrivent au même niveau.", "[IMAGE:tr4827_q3_corrige]",
     "A et B ont **le même périmètre**.", "Croire que des formes différentes ont des périmètres différents."),
    (4, "Le rectangle C", "Ajouter les quatre côtés.", "5 + 1 + 5 + 1 = 12 ; pour le carré B : 3 + 3 + 3 + 3 = 12.", "[IMAGE_3]",
     "C et B ont le même périmètre : **12 cm**.", "Calculer seulement 5 + 1."),
], "Le compas transporte des longueurs sans les mesurer.")

ETAPES[4828] = _ex([
    (1, "Une unité commune", "Tout écrire en millimètres.", r"$8\text{ cm}=80\text{ mm}$ : deux côtés de 80 mm, deux de 25 mm.", "[IMAGE:tr4828_q1_corrige]",
     "On calcule avec **80 mm et 25 mm**.", "Ajouter 8 et 25."),
    (2, "Le tour", "Additionner les quatre côtés.", "80 + 25 + 80 + 25 = 210.", "[IMAGE_2]",
     "Le périmètre est de **210 mm**.", "Oublier deux côtés."),
    (3, "En centimètres", "Regrouper par 10 mm.", r"21 × 10 = 210, donc $210\text{ mm}=21\text{ cm}$.", "[IMAGE:tr4828_q3_corrige]",
     "Le périmètre est aussi de **21 cm**.", "Écrire 210 cm."),
    (4, "Un autre rectangle", "Même méthode.", "6 × 10 = 60 ; puis 60 + 15 + 60 + 15 = 150.", "[IMAGE_3]",
     "**150 mm**, soit **15 cm**.", "Ajouter 6 et 15."),
], "On additionne des longueurs dans une même unité.")

ETAPES[4829] = _ex([
    (1, "Le rectangle", "Suivre les quatre côtés.", "6 + 4 + 6 + 4 = 20.", "[IMAGE:tr4829_q1_corrige]",
     "Le rectangle a un périmètre de **20 cm**.", "Calculer seulement 6 + 4."),
    (2, "Le carré", "Quatre côtés de 5 cm.", "5 + 5 + 5 + 5 = 20.", "[IMAGE_2]",
     "Le carré a aussi **20 cm** de périmètre.", "Calculer seulement 5 + 5."),
    (3, "Interpréter", "Comparer périmètres et formes.", "Même périmètre, mais un rectangle et un carré : leurs côtés ne sont pas les mêmes.", "[IMAGE:tr4829_q3_corrige]",
     "Périmètres égaux, **figures différentes**.", "Croire que même périmètre veut dire même figure."),
    (4, "Un rectangle de 8 cm sur 2 cm", "Même méthode.", "8 + 2 + 8 + 2 = 20.", "[IMAGE_3]",
     "Oui, **20 cm** ; mais ce n'est pas la même figure.", "Dire qu'il est identique au carré."),
], "Un même périmètre peut entourer des formes différentes.")

ETAPES[4830] = _ex([
    (1, "Le contour", "Faire le tour complet.", "12 + 8 + 12 + 8 = 40.", "[IMAGE:tr4830_q1_corrige]",
     "Le contour mesure **40 m**.", "Calculer seulement 12 + 8."),
    (2, "La clôture", "Retirer l'ouverture.", "40 − 2 = 38.", "[IMAGE_2]",
     "Il faut **38 m** de clôture.", "Ajouter l'ouverture."),
    (3, "Vérifier", "Clôture plus ouverture.", "38 + 2 = 40.", "[IMAGE:tr4830_q3_corrige]",
     "On retrouve **les 40 m** du contour.", "Oublier l'ouverture."),
    (4, "Une ouverture de 3 m", "Le contour ne change pas.", "40 − 3 = 37.", "[IMAGE_3]",
     "Il faut **37 m** de clôture.", "Repartir de 38 m."),
], "Clôture : le contour moins les ouvertures.")

ETAPES[4831] = _ex([
    (1, "Le carré", "Partager 16 en quatre côtés égaux.", "4 + 4 + 4 + 4 = 16.", "[IMAGE:tr4831_q1_corrige]",
     "Le carré a des côtés de **4 cm**.", "Prendre 16 cm de côté."),
    (2, "Un rectangle", "Deux longueurs différentes qui font 8 ensemble.", "5 + 3 = 8 et 5 + 3 + 5 + 3 = 16 ; 6 et 2, ou 7 et 1, conviennent aussi.",
     "[IMAGE:tr4831_q2_corrige]", "Par exemple **5 cm sur 3 cm**.", "Choisir 4 cm et 4 cm : c'est un carré."),
    (3, "Tracer et mesurer", "Règle et équerre, puis mesure.", "On mesure les quatre côtés de chaque figure : 16 cm pour chacune.", "[IMAGE_2]",
     "Les deux contours mesurent **16 cm**.", "Tracer les angles sans équerre."),
    (4, "Un autre rectangle", "Longueur et largeur font 8 ensemble.", "6 + 2 = 8 et 6 + 2 + 6 + 2 = 16.", "[IMAGE_3]",
     "Un rectangle de **6 cm sur 2 cm**.", "Choisir 8 cm sur 8 cm."),
], "Pour un rectangle, longueur plus largeur font la moitié du périmètre.")

ETAPES[4832] = _ex([
    (1, "Les côtés oubliés", "Vérifier qu'on revient au départ.", "Noé ne compte que deux côtés voisins : il manque 5 cm et 2 cm.", "[IMAGE:tr4832_q1_corrige]",
     "Il manque **deux côtés**.", "Croire que 5 + 2 fait le tour."),
    (2, "Le tour complet", "Compter les quatre côtés.", "5 + 2 + 5 + 2 = 14.", "[IMAGE_2]",
     "Le périmètre est de **14 cm**.", "Écrire 7 cm."),
    (3, "Un autre départ", "Repartir d'un autre sommet.", "2 + 5 + 2 + 5 = 14.", "[IMAGE:tr4832_q3_corrige]",
     "Le périmètre reste de **14 cm**.", "Croire que le départ change le résultat."),
    (4, "Le calcul de Lina", "Compter les quatre côtés.", "Il manque 4 cm : 6 + 4 + 6 + 4 = 20.", "[IMAGE_3]",
     "Le bon périmètre est **20 cm**.", "Compter trois côtés seulement."),
], "Un tour complet revient au point de départ.")

ALT = {
    "cours_tr_carre": "Un carré de 8 cm de côté : quatre côtés de 8 cm, périmètre 32 cm.",
    "cours_tr_triangle": "Un triangle de côtés 8 cm, 7 cm et 6 cm : un tour de 21 cm.",
    "cours_tr_meme": "Un rectangle de 9 cm sur 3 cm et un carré de 6 cm : tous deux 24 cm de périmètre.",
    "cours_tr_compas": "Côté 1, côté 2 et côté 3 reportés bout à bout : le tour complet.",
    "cours_tr_oubli": "9 plus 4 donne 13, deux côtés seulement ; 9 + 4 + 9 + 4 donne 26, le tour complet.",
    "cours_tr_depart": "9 + 4 + 9 + 4 et 4 + 9 + 4 + 9 donnent tous deux 26.",
    "cours_tr_terrain": "Un terrain de 15 m sur 10 m : périmètre de 50 m.",
    "tr4824_q1_corrige": "Rectangle de 6 cm sur 3 cm : les côtés opposés mesurent aussi 6 cm et 3 cm.",
    "tr4825_q1_corrige": "Les trois côtés du triangle : 4 cm, 5 cm et 6 cm, chacun une fois.",
    "tr4825_q3_corrige": "15 plus 15 donne 30 cm pour deux tours.",
    "tr4826_q1_corrige": "Un carré dont les quatre côtés mesurent 7 cm.",
    "tr4827_q3_corrige": "Les reports arrivent au même niveau : même périmètre, formes différentes.",
    "tr4828_q1_corrige": "8 cm égalent 80 mm : deux côtés de 80 mm, deux de 25 mm.",
    "tr4828_q3_corrige": "210 mm égalent 21 cm : 21 groupes de 10 mm.",
    "tr4829_q1_corrige": "6 + 4 + 6 + 4 donne 20 cm pour le rectangle.",
    "tr4829_q3_corrige": "20 cm pour le rectangle de 6 cm sur 4 cm et 20 cm pour le carré de 5 cm.",
    "tr4830_q1_corrige": "12 + 8 + 12 + 8 donne 40 m de contour.",
    "tr4830_q3_corrige": "38 plus 2 donne 40 m : la clôture et l'ouverture font tout le contour.",
    "tr4831_q1_corrige": "4 + 4 + 4 + 4 donne 16 cm : côté du carré 4 cm.",
    "tr4831_q2_corrige": "5 + 3 + 5 + 3 donne 16 cm : longueur et largeur différentes.",
    "tr4832_q1_corrige": "5 plus 2 donne 7 : deux côtés seulement, il manque 5 cm et 2 cm.",
    "tr4832_q3_corrige": "5 + 2 + 5 + 2 et 2 + 5 + 2 + 5 donnent tous deux 14.",
}
