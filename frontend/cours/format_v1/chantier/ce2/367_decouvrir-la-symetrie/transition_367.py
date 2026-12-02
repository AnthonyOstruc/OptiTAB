# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 367 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_367_origine : aucun « = » dans les textes ; une erreur fréquente par question ; pas le mot « seconde ».
# Types déjà dans l'ordre (Découverte, Entraînement, Problème).

SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _ex(blocs, retenir):
    s = "".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n"
    assert "=" not in s and "seconde" not in s
    return s


ETAPES[4916] = _ex([
    (1, "Le point A", "Regarder si le point est sur l'axe.", "A est sur le trait orange : quand on plie, il ne bouge pas.", "[IMAGE:tr4916_q1_corrige]",
     "Le correspondant de A est **A lui-même**.", "Déplacer A de l'autre côté de l'axe."),
    (2, "Le point B", "Compter les carreaux jusqu'à l'axe.", "B est à 3 carreaux à gauche de l'axe : on compte 3 carreaux à droite, sur la même ligne.",
     "[IMAGE:tr4916_q2_corrige]", "B' est **à 3 carreaux à droite** de l'axe, **même ligne**.", "Changer de ligne en reportant."),
    (3, "Les points C et D", "Même méthode pour chaque point.", "C est à 1 carreau à gauche : C' à 1 carreau à droite. D est sur l'axe.", "[IMAGE_2]",
     "C' à **1 carreau à droite** ; D reste ; on relie A, B', C', D.", "Relier les points dans le désordre."),
    (4, "Le point de Noé", "Comparer les distances à l'axe.", "B est à 3 carreaux de l'axe ; Noé n'en a compté que 2.", "[IMAGE_3]",
     "**Non** : B' doit être à **3 carreaux** de l'axe.", "Compter les traits au lieu des carreaux."),
], "Avec un axe vertical, on reste sur la même ligne et l'on compte le même nombre de carreaux.")

ETAPES[4915] = _ex([
    (1, "Les plis du milieu", "Plier et regarder si tout se recouvre.", "Plié par le milieu, verticalement puis horizontalement, le carré a deux moitiés qui se recouvrent.",
     "[IMAGE:tr4915_q1_corrige]", "**Oui** : les plis 1 et 2 sont des **axes**.", "Tester un seul des deux plis."),
    (2, "La première diagonale", "Plier d'un coin au coin opposé.", "Les deux triangles obtenus se recouvrent exactement.", "[IMAGE:tr4915_q2_corrige]",
     "**Oui**, la diagonale 3 est un **axe**.", "Croire qu'une diagonale n'est jamais un axe."),
    (3, "Le nombre d'axes", "Tester la dernière diagonale, puis compter.", "La diagonale 4 marche aussi : 2 plis du milieu et 2 diagonales.", "[IMAGE_2]",
     "Le carré a **4 axes** de symétrie.", "Oublier les diagonales."),
    (4, "Le carré posé sur une pointe", "Tourner ne change pas la figure.", "Le carré tourné garde ses côtés et ses angles : ses plis marchent encore.", "[IMAGE_3]",
     "**Oui**, toujours **4 axes**.", "Croire que la position change le nombre d'axes."),
], "Le carré a 4 axes : les 2 plis du milieu et les 2 diagonales.")

ETAPES[4914] = _ex([
    (1, "Le pli vertical", "Plier par le milieu.", "La moitié gauche recouvre exactement la moitié droite.", "[IMAGE:tr4914_q1_corrige]",
     "**Oui**, c'est un axe.", "Juger à l'œil sans plier."),
    (2, "Le pli horizontal", "Même méthode.", "La moitié du haut recouvre exactement la moitié du bas.", "[IMAGE_2]",
     "**Oui**, c'est un axe.", "Confondre les plis 1 et 2."),
    (3, "La diagonale", "Plier d'un coin au coin opposé.", "Les coins ne se superposent pas : un morceau dépasse de chaque côté.", "[IMAGE_3]",
     "**Non**, la diagonale n'est pas un axe.", "Penser que la diagonale marche comme pour le carré."),
    (4, "Comparer avec le carré", "Compter les axes trouvés.", "Le rectangle garde les 2 plis du milieu ; le carré a en plus ses 2 diagonales.", "[IMAGE_4]",
     "Rectangle : **2 axes** ; carré : **4 axes**.", "Donner 4 axes au rectangle."),
], "Le rectangle a 2 axes ; ses diagonales ne sont pas des axes.")

ETAPES[4919] = _ex([
    (1, "Le point A", "Regarder si le point est sur l'axe.", "A est sur l'axe horizontal.", "",
     "A **reste en A**.", "Déplacer A sous l'axe."),
    (2, "Le point B", "Compter les carreaux jusqu'à l'axe.", "B est 3 carreaux au-dessus : on compte 3 carreaux au-dessous, dans la même colonne.", "[IMAGE:tr4919_q2_corrige]",
     "B' est **à 3 carreaux au-dessous**, **même colonne**.", "Changer de colonne."),
    (3, "Les points C et D", "Même méthode.", "C est 1 carreau au-dessus : C' à 1 carreau au-dessous. D est sur l'axe.", "[IMAGE_2]",
     "C' à **1 carreau au-dessous** ; D reste ; on relie A, B', C', D.", "Relier dans un autre ordre."),
    (4, "Le triangle PQR", "Reporter les trois sommets.", "P, Q et R sont à 2, 3 et 1 carreaux au-dessus de l'axe.", "[IMAGE_3]",
     "P', Q', R' à **2, 3 et 1 carreaux** sous l'axe.", "Oublier de fermer le triangle."),
], "Avec un axe horizontal, on reste dans la même colonne.")

ETAPES[4917] = _ex([
    (1, "Les points A et B", "Compter les carreaux jusqu'à l'axe.", "A est 2 carreaux au-dessus de l'axe, B 1 carreau au-dessus.", "[IMAGE:tr4917_q1_corrige]",
     "A' **2 carreaux** et B' **1 carreau** au-dessous de l'axe.", "Reporter du même côté de l'axe."),
    (2, "Le point C", "Un point sous l'axe se reporte au-dessus.", "C est 3 carreaux au-dessous de l'axe.", "[IMAGE:tr4917_q2_corrige]",
     "C' est **3 carreaux au-dessus**, même colonne.", "Croire qu'on reporte toujours vers le bas."),
    (3, "Le point E", "Regarder si le point est sur l'axe.", "E est sur l'axe.", "[IMAGE_2]",
     "E **reste en E** ; on place A', B' et C'.", "Déplacer E."),
    (4, "Lignes ou intervalles", "Compter les carreaux.", "Entre A et l'axe : 2 carreaux, mais 3 traits si l'on compte ceux de A et de l'axe.", "[IMAGE_3]",
     "On compte **les intervalles** : 2 pour A.", "Compter les traits du quadrillage."),
], "On compte les carreaux entre le point et l'axe, jamais les traits.")

ETAPES[4920] = _ex([
    (1, "Des côtés égaux", "Distinguer longueurs et pliage.", "Des côtés de même longueur ne disent pas si les deux moitiés se recouvrent.", "[IMAGE:tr4920_q1_corrige]",
     "**Non**, il faut tester des plis.", "Conclure sans plier."),
    (2, "Le pli vertical", "Plier par le milieu.", "La partie repliée dépasse : les coins penchés ne se recouvrent pas.", "[IMAGE_2]",
     "**Non**, ce n'est pas un axe.", "Juger à l'œil."),
    (3, "Le pli horizontal", "Même méthode.", "La moitié du haut, repliée, ne recouvre pas celle du bas.", "[IMAGE_3]",
     "**Non**, ce n'est pas un axe.", "Confondre avec le rectangle."),
    (4, "La diagonale AC", "Plier de A à C.", "B et D ne se superposent pas.", "[IMAGE_4]",
     "**Non** : cette figure n'a **aucun axe** de symétrie.", "Croire que toute figure a un axe."),
], "Une figure peut n'avoir aucun axe : on le vérifie en testant les plis.")

ETAPES[4918] = _ex([
    (1, "Les points A et B", "Regarder si les points sont sur l'axe.", "A et B sont sur le trait orange.", "[IMAGE:tr4918_q1_corrige]",
     "A et B **restent à leur place**.", "Les déplacer de l'autre côté."),
    (2, "Le segment AB", "Un segment posé sur l'axe.", "Tous ses points sont sur l'axe.", "",
     "Le segment AB **reste en place**.", "Dessiner un second segment."),
    (3, "Le point C", "Compter les carreaux jusqu'à l'axe.", "C est 2 carreaux à gauche : on compte 2 carreaux à droite, sur la même ligne.", "[IMAGE_2]",
     "C' est **à 2 carreaux à droite** de l'axe.", "Changer de ligne."),
    (4, "Le point D", "Même méthode, dans l'autre sens.", "D est 1 carreau à droite de l'axe.", "[IMAGE_3]",
     "D' est **à 1 carreau à gauche** de l'axe.", "Reporter D encore vers la droite."),
], "Un point ou un segment posé sur l'axe reste à sa place.")

ETAPES[4922] = _ex([
    (1, "Le côté", "Regarder de quel côté de l'axe est Q.", "P est à gauche de l'axe, Q à droite.", "",
     "**Oui**, le côté est bon.", "Chercher l'erreur dans le côté."),
    (2, "La ligne", "Comparer les lignes de P et de Q.", "P et Q sont sur la même ligne du quadrillage.", "[IMAGE:tr4922_q2_corrige]",
     "**Oui**, la ligne est bonne.", "Comparer les colonnes au lieu des lignes."),
    (3, "La distance", "Compter les carreaux de chaque côté.", "P est à 3 carreaux de l'axe, Q à 2 carreaux.", "[IMAGE_2]",
     "**Non** : déplacer Q **d'un carreau vers la droite**.", "Déplacer Q vers l'axe."),
    (4, "Le point R", "Contrôler le côté, la ligne, puis la distance.", "Le point de Lina est un carreau plus bas que R.", "[IMAGE_3]",
     "La **ligne** est fausse : remonter le point **d'un carreau**.", "Ne contrôler que la distance."),
], "Pour corriger un point, on contrôle le côté, la ligne, puis la distance.")

ETAPES[4921] = _ex([
    (1, "La figure", "Relier les trois points.", "On obtient un triangle ; on compare AC et BC avec une bande de papier.", "[IMAGE:tr4921_q1_corrige]",
     "Un **triangle** ; **AC et BC ont la même longueur**.", "Comparer AB et AC."),
    (2, "Le pli vertical", "Plier par C et le milieu de AB.", "A vient sur B, et C ne bouge pas.", "[IMAGE_2]",
     "**Oui**, c'est un axe.", "Plier ailleurs qu'au milieu de AB."),
    (3, "Un pli horizontal", "Tester le pli.", "La pointe C, repliée, ne recouvre pas la base AB.", "[IMAGE_3]",
     "**Non**, ce n'est pas un axe.", "Croire qu'une figure a toujours deux axes."),
    (4, "Une maison", "Chercher les plis qui marchent.", "Seul le pli vertical par la pointe du toit superpose les deux moitiés.", "[IMAGE_4]",
     "**Un seul axe**, vertical.", "Compter aussi un pli horizontal."),
], "Certaines figures n'ont qu'un seul axe de symétrie.")

ALT = {
    "cours_tr_pli": "Plier le long de l'axe : les deux moitiés se recouvrent ; l'axe est la ligne du pli.",
    "cours_tr_tester": "Tester un pli : plier sur la ligne, regarder si tout se recouvre ; oui, c'est un axe ; non, ce n'en est pas un.",
    "cours_tr_lettres": "Lettres en carreaux : T avec un axe vertical, E avec un axe horizontal, L sans aucun axe.",
    "cours_tr_reporter": "Axe vertical : même ligne ; axe horizontal : même colonne ; même nombre de carreaux, de l'autre côté.",
    "cours_tr_intervalles": "Sur quadrillage, K est à 4 carreaux à gauche de l'axe vertical, K' à 4 carreaux à droite.",
    "cours_tr_calque": "Avec du calque : décalquer la figure et l'axe, retourner le calque sur l'axe, repasser les traits.",
    "cours_tr_verifier": "Un point et son symétrique : même distance à l'axe, de part et d'autre de l'axe.",
    "cours_tr_pieges": "Trois pièges : changer de ligne ou de colonne, compter les traits, rester du même côté de l'axe.",
    "cours_tr_objets": "Papillon, visage, feuille : un axe partage l'objet en deux moitiés qui se recouvrent.",
    "tr4916_q1_corrige": "A est sur l'axe : il reste en A.",
    "tr4916_q2_corrige": "B est à 3 carreaux à gauche de l'axe ; B' à 3 carreaux à droite, sur la même ligne.",
    "tr4915_q1_corrige": "Les plis 1 et 2 du milieu sont des axes : les deux moitiés se recouvrent.",
    "tr4915_q2_corrige": "Le pli 3, une diagonale, est un axe : les coins se recouvrent.",
    "tr4914_q1_corrige": "Le pli 1, vertical, est un axe : la gauche recouvre la droite.",
    "tr4919_q2_corrige": "B est à 3 carreaux au-dessus de l'axe ; B' à 3 carreaux au-dessous, même colonne.",
    "tr4917_q1_corrige": "A à 2 carreaux au-dessus donne A' à 2 au-dessous ; B à 1 au-dessus donne B' à 1 au-dessous.",
    "tr4917_q2_corrige": "C à 3 carreaux au-dessous de l'axe donne C' à 3 carreaux au-dessus.",
    "tr4920_q1_corrige": "Deux côtés de même longueur ne prouvent pas un axe : il faut tester des plis.",
    "tr4918_q1_corrige": "A et B sont sur l'axe : ils restent à leur place.",
    "tr4922_q2_corrige": "P et Q sont sur la même ligne : la ligne choisie par Lina est bonne.",
    "tr4921_q1_corrige": "A, B et C reliés forment un triangle ; AC et BC ont la même longueur.",
}
