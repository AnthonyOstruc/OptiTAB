# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 364 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_364_origine : « = » hors formules seulement dans un calcul entier ; nombre et « cm » liés par une espace
# insécable (posée ici par _ex()) ; ni Pythagore, ni degrés, ni parallélogramme.
# 4893 était « Problème » avant un « Entraînement » (4894) : il devient « Entraînement » (ordre des types).
import re

SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

REMPLACE = [(4893, "Problème - Vérifier si les longueurs suffisent", "Entraînement - Vérifier si les longueurs suffisent")]

ETAPES = {}
_NB = chr(160)


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _cm(s):
    return re.sub(r"([\d$]) (cm)(?!\w)", lambda m: m.group(1) + _NB + m.group(2), s)


def _ex(blocs, retenir):
    return _cm("".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n")


ETAPES[4887] = _ex([
    (1, "Reconnaître A", "Vérifier les côtés et les angles, pas la position.", "A a quatre côtés de même longueur et quatre angles droits, même posé sur une pointe.",
     "[IMAGE:tr4887_q1_corrige]", "A est un **carré**.", "Appeler A un losange parce qu'il est tourné."),
    (2, "Reconnaître B", "Contrôler les angles avec l'équerre.", "Quatre angles droits ; côtés opposés égaux. Le grand côté est la longueur, le petit la largeur.",
     "[IMAGE:tr4887_q2_corrige]", "B est un **rectangle**, pas un carré.", "Appeler largeur le grand côté."),
    (3, "Reconnaître C", "Comparer les quatre côtés.", "Les quatre côtés de C ont la même longueur ; ses angles ne sont pas droits.", "[IMAGE_2]",
     "C est un **losange**.", "Juger un angle d'après la longueur des traits."),
    (4, "La figure D", "Relier les propriétés au nom.", "Côtés égaux : losange ; angles droits : rectangle. Les deux à la fois : carré.", "[IMAGE_3]",
     "D est un **carré**.", "Répondre seulement « losange » ou « rectangle »."),
], "Carré : côtés égaux et angles droits ; rectangle : angles droits ; losange : côtés égaux.")

ETAPES[4888] = _ex([
    (1, "Faire le tour de P", "Marquer un départ et faire un seul tour.", "On compte 5 côtés et 5 sommets.", "[IMAGE:tr4888_q1_corrige]",
     "P est un **pentagone**.", "Compter deux fois le sommet de départ."),
    (2, "Faire le tour de H", "Même méthode.", "On compte 6 côtés et 6 sommets.", "[IMAGE_2]",
     "H est un **hexagone**.", "Oublier le côté qui ferme le contour."),
    (3, "Relier côtés et sommets", "Suivre le contour.", "Chaque côté mène au sommet suivant, jusqu'au retour au départ.", "",
     "Autant de sommets que de côtés ; un **quadrilatère** a 4 côtés et 4 sommets.", "Croire qu'un quadrilatère est forcément un carré."),
    (4, "Le polygone O", "Autant de côtés que de sommets.", "8 sommets donnent 8 côtés.", "[IMAGE_3]",
     "O a **8 côtés** : c'est un **octogone**.", "Confondre octogone et hexagone."),
], "Un polygone a autant de sommets que de côtés.")

ETAPES[4889] = _ex([
    (1, "Comparer A à un angle droit", "Poser le coin de l'équerre sur le sommet.", "Le second côté de A reste à l'intérieur du coin : A est plus fermé.",
     "[IMAGE:tr4889_q1_corrige]", "A est un angle **aigu**.", "Juger à l'œil, sans l'équerre."),
    (2, "Vérifier B", "Même méthode.", "Le second côté de B suit exactement l'autre bord de l'équerre.", "[IMAGE:tr4889_q2_corrige]",
     "B est un angle **droit** ; on le code par un **petit carré**.", "Coder un angle sans l'avoir vérifié."),
    (3, "Comparer C à un angle droit", "Comparer l'ouverture, pas les traits.", "Le second côté de C sort du coin : C est plus ouvert. Allonger les traits ne change rien.",
     "[IMAGE_2]", "C est un angle **obtus**.", "Croire qu'un angle aux longs côtés est plus grand."),
    (4, "L'angle D", "Oublier la position du dessin.", "Les côtés de D suivent les deux bords de l'équerre, même penchée.", "[IMAGE_3]",
     "D est un angle **droit**.", "Penser qu'un angle penché ne peut pas être droit."),
], "Le type d'un angle dépend de son ouverture.")

ETAPES[4890] = _ex([
    (1, "Placer l'angle droit", "Utiliser l'équerre.", "Coin droit sur A, un bord le long de [AB] : l'autre bord donne la direction de [AC].",
     "[IMAGE:tr4890_q1_corrige]", "L'**équerre** trace l'angle droit en A.", "Placer le coin de l'équerre en B."),
    (2, "Placer C et fermer le triangle", "Reporter la longueur avec la règle.", "Sur cette direction, AC mesure 3 cm ; on relie C à B.", "[IMAGE_2]",
     "Le triangle ABC est **rectangle en A**.", "Mesurer sur l'écran au lieu du cahier."),
    (3, "Nommer les éléments", "Lire la figure terminée.", "Trois côtés, trois sommets et le petit carré en A.", "[IMAGE:tr4890_q3_corrige]",
     "Côtés **[AB], [BC], [CA]** ; sommets **A, B, C** ; angle droit en **A**.", "Coder l'angle droit en B ou en C."),
    (4, "Le triangle DEF", "Même construction, angle droit en D.", "DE de 5 cm, équerre en D, DF de 2 cm, puis on relie E et F.", "[IMAGE_3]",
     "DEF est **rectangle en D**, angle codé en D.", "Oublier de coder l'angle droit."),
], "Un triangle rectangle se construit à l'équerre ; on code ensuite l'angle droit.")

ETAPES[4891] = _ex([
    (1, "Décrire le carré", "Rappeler la définition.", "Les quatre côtés ont la même longueur ; les quatre angles sont droits.", "",
     "**4 côtés égaux** et **4 angles droits**.", "Oublier les angles droits."),
    (2, "Vérifier la propriété du rectangle", "Comparer avec la définition du rectangle.", "Un rectangle a quatre angles droits : le carré les a.",
     "[IMAGE:tr4891_q2_corrige]", "Le carré est **aussi un rectangle**.", "Croire qu'un rectangle doit avoir des côtés différents."),
    (3, "Vérifier la propriété du losange", "Comparer avec la définition du losange.", "Un losange a quatre côtés de même longueur : le carré les a.", "[IMAGE_2]",
     "Le carré est **aussi un losange**.", "Croire qu'un losange ne peut pas avoir d'angle droit."),
    (4, "Un rectangle", "Comparer les côtés.", "6 cm et 3 cm : les quatre côtés ne sont pas égaux.", "[IMAGE_3]",
     "**Non**, ce n'est pas un carré.", "Dire « carré » parce qu'il a quatre angles droits."),
], "Un carré est à la fois un rectangle et un losange.")

ETAPES[4892] = _ex([
    (1, "Repérer les sommets opposés", "Chercher les sommets non voisins.", "A est voisin de B et de D : il est opposé à C. De même, B est opposé à D.",
     "[IMAGE:tr4892_q1_corrige]", "**A et C** ; **B et D**.", "Prendre deux sommets voisins."),
    (2, "Relier les deux couples", "Relier à la règle.", "On trace [AC] et [BD] à l'intérieur du rectangle.", "[IMAGE_2]",
     "Les diagonales sont **[AC]** et **[BD]**.", "Écrire les lettres sans crochets."),
    (3, "Distinguer côté et diagonale", "Regarder si les sommets sont voisins.", "A et B se suivent sur le contour.", "[IMAGE:tr4892_q3_corrige]",
     "**Non** : [AB] est un **côté**.", "Appeler diagonale tout segment entre deux sommets."),
    (4, "Le carré EFGH", "Même méthode.", "E est opposé à G ; F est opposé à H.", "[IMAGE_3]",
     "**[EG]** et **[FH]**.", "Donner [EF], qui est un côté."),
], "Une diagonale relie deux sommets opposés.")

ETAPES[4893] = _ex([
    (1, "Comparer les côtés opposés", "Associer les côtés opposés.", "AB et CD mesurent 6 cm ; BC et DA mesurent 4 cm.", "[IMAGE:tr4893_q1_corrige]",
     "Les côtés opposés ont **la même longueur**.", "Comparer deux côtés voisins."),
    (2, "Chercher la propriété manquante", "Relire la définition du rectangle.", "Les longueurs ne disent rien des angles ; un rectangle a quatre angles droits.",
     "[IMAGE:tr4893_q2_corrige]", "**Non** : il faut **vérifier les quatre angles** à l'équerre.", "Conclure avec les longueurs seules."),
    (3, "Comprendre un contre-exemple", "Chercher une propriété fausse.", "Un angle aigu n'est pas un angle droit.", "[IMAGE_2]",
     "**Non**, cette figure n'est pas un rectangle.", "Croire que de bonnes longueurs suffisent."),
    (4, "Quatre côtés de 5 cm", "Lire les propriétés données.", "Quatre côtés égaux, mais aucun angle droit.", "[IMAGE_3]",
     "Ce n'est pas un rectangle : c'est un **losange**.", "Répondre « carré » sans angle droit."),
], "Pour reconnaître un rectangle, on vérifie toujours les angles.")

ETAPES[4894] = _ex([
    (1, "Distinguer contour et surface", "Regarder si l'intérieur fait partie de la figure.", "Figure 1 : le contour seul. Figure 2 : la surface colorée et son contour.",
     "[IMAGE:tr4894_q1_corrige]", "1 : **cercle** ; 2 : **disque**.", "Appeler cercle une surface coloriée."),
    (2, "Décrire le rayon", "Partir du centre.", "O est le centre ; [OA] va de O à un point du cercle.", "[IMAGE:tr4894_q2_corrige]",
     "Centre **O** ; **[OA]** est un rayon.", "Appeler rayon un segment qui ne part pas du centre."),
    (3, "Passer par le centre", "Prolonger [AO] au-delà de O.", "B est sur le cercle, à l'opposé de A : [AB] passe par O.", "[IMAGE_2]",
     "Le diamètre est **[AB]**.", "Tracer un segment qui ne passe pas par O."),
    (4, "Rayon et diamètre", "Un diamètre vaut deux rayons.", "3 + 3 = 6.", "[IMAGE_3]",
     "Le diamètre mesure **6 cm**.", "Répondre 3 cm, la longueur du rayon."),
], "Le cercle est un contour ; le disque est une surface.")

ETAPES[4895] = _ex([
    (1, "Vérifier les longueurs", "Comparer les quatre côtés.", "Avec la règle ou une bande de papier, les quatre côtés ont toujours la même longueur.", "",
     "Les **quatre côtés** restent **égaux**.", "Croire que tourner change les longueurs."),
    (2, "Vérifier les angles", "Poser l'équerre à chaque sommet.", "Les quatre angles sont encore droits.", "[IMAGE:tr4895_q2_corrige]",
     "**Quatre angles droits**.", "Juger les angles d'après la position."),
    (3, "Justifier le nom de la figure", "Comparer avec les définitions.", "Côtés égaux et angles droits : c'est un carré, donc aussi un rectangle et un losange.",
     "[IMAGE_2]", "Noé a **tort** : carré, rectangle et losange.", "Croire qu'un losange ne peut pas avoir d'angle droit."),
    (4, "Le losange tourné", "Même raisonnement.", "Ses quatre côtés gardent la même longueur.", "[IMAGE_3]",
     "**Oui**, c'est toujours un losange.", "Changer le nom d'une figure selon sa position."),
], "Tourner une figure ne change ni ses côtés ni ses angles.")

ALT = {k: _cm(v) for k, v in {
    "cours_tr_ouvert": "Un quadrilatère fermé est un polygone ; une ligne ouverte n'en est pas un.",
    "cours_tr_polygones": "3 côtés : triangle ; 4 : quadrilatère ; 5 : pentagone ; 6 : hexagone.",
    "cours_tr_angles": "Trois angles posés sur un trait : aigu, droit codé d'un petit carré, obtus.",
    "cours_tr_equerre": "Plus fermé que le coin de l'équerre : aigu ; juste le coin : droit ; plus ouvert : obtus.",
    "cours_tr_triangle": "Triangle RST rectangle en R, avec RS de 6 cm et RT de 4 cm, angle droit codé.",
    "cours_tr_diagonales": "Losange KLMN et ses deux diagonales vertes [KM] et [LN].",
    "cours_tr_disque": "Un cercle, simple contour, et un disque colorié : contour et intérieur.",
    "cours_tr_cercle": "Cercle de centre P ; un rayon de P à M ; le diamètre [MN] vaut deux rayons.",
    "tr4887_q1_corrige": "A a quatre côtés égaux et quatre angles droits : c'est un carré.",
    "tr4887_q2_corrige": "B a quatre angles droits et des côtés opposés égaux : c'est un rectangle.",
    "tr4888_q1_corrige": "P a 5 côtés et 5 sommets : c'est un pentagone.",
    "tr4889_q1_corrige": "L'angle A est plus fermé que le coin de l'équerre : angle aigu.",
    "tr4889_q2_corrige": "L'angle B a l'ouverture du coin de l'équerre : angle droit, codé d'un petit carré.",
    "tr4890_q1_corrige": "Coin droit de l'équerre sur A, un bord le long de [AB] : direction de [AC].",
    "tr4890_q3_corrige": "Côtés [AB], [BC], [CA] ; sommets A, B, C ; angle droit codé en A.",
    "tr4891_q2_corrige": "Quatre angles droits : le carré est aussi un rectangle.",
    "tr4892_q1_corrige": "Sommets opposés du rectangle : A et C, puis B et D.",
    "tr4892_q3_corrige": "A et B sont voisins : [AB] est un côté, pas une diagonale.",
    "tr4893_q1_corrige": "AB et CD mesurent 6 cm, BC et DA 4 cm : côtés opposés de même longueur.",
    "tr4893_q2_corrige": "Les longueurs ne disent rien des angles : il faut vérifier les 4 angles.",
    "tr4894_q1_corrige": "Figure 1, le contour : cercle ; figure 2, l'intérieur colorié : disque.",
    "tr4894_q2_corrige": "O est le centre ; [OA] relie le centre au cercle : c'est un rayon.",
    "tr4895_q2_corrige": "L'équerre aux 4 sommets montre 4 angles droits ; tourner ne change pas les angles.",
}.items()}
