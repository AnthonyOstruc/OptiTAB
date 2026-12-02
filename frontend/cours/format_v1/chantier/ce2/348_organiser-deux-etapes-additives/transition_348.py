# -*- coding: utf-8 -*-
# Transition texte → images du chapitre 348 (CE2, 02/12) : appliqué par outils/chaine/transition.py à partir de
# sauvegardes/avant_transition_20261130/ (relançable). Le chapitre a 9 exercices (≤ 10) : aucun retrait.
# verif_348_origine : chaque signe « = » doit être une égalité numérique extraite et juste (sommes d'argent
# calculées en centimes).
SAUVEGARDE = "avant_transition_20261130"

ENONCE = {}

ETAPES = {}


def _bloc(q, titre, methode, etape, img, resultat, erreur):
    return (f"## Question {q} : {titre}\n\n::: methode\n{methode}\n:::\n\n::: etape\n{etape}\n:::\n\n"
            + (f"{img}\n\n" if img else "") + f"::: resultat\n{resultat}\n:::\n\n::: attention Erreur fréquente\n{erreur}\n:::\n\n")


def _ex(blocs, retenir):
    return "".join(_bloc(*b) for b in blocs) + f"::: retenir À retenir\n{retenir}\n:::\n"


ETAPES[4743] = _ex([
    (1, "Le premier inconnu", "Lire la question finale, puis ce qui manque avant.", "Pour réunir les images, il faut d'abord celles de Noé ; 146 et 28 ne sont pas deux collections.",
     "[IMAGE:tr4743_q1_corrige]", "D'abord les **images de Noé**.", "Additionner 146 et 28 pour répondre au total."),
    (2, "Les images de Noé", "Ajouter l'écart.", "146 + 28 = 174.", "[IMAGE:tr4743_q2_corrige]", "Noé possède **174 images**.", "Croire que 174 est le total."),
    (3, "Le total", "Réunir les deux collections.", "146 + 174 = 320.", "[IMAGE_2]", "**320 images** ensemble.", "Oublier les images de Lina."),
    (4, "Noé et Zoé", "D'abord Zoé, puis le total.", "174 − 52 = 122 ; 174 + 122 = 296.", "[IMAGE_3]", "**296 images** ensemble.", "Partir des images de Lina."),
], "Le résultat intermédiaire n'est pas la réponse finale.")

ETAPES[4744] = _ex([
    (1, "La petite collection", "Repérer qui a le plus.", "Mila a 47 cartes de plus : Sami a la petite collection.", "[IMAGE:tr4744_q1_corrige]",
     "D'abord **Sami**, puis le total.", "Ajouter 47 parce qu'on lit « de plus »."),
    (2, "Les cartes de Sami", "Grande moins écart.", "215 − 47 = 168.", "[IMAGE:tr4744_q2_corrige]", "Sami possède **168 cartes**.", "Écrire 262."),
    (3, "Le total", "Réunir, puis vérifier.", "215 + 168 = 383 ; 383 − 215 = 168.", "[IMAGE_2]", "**383 cartes** en tout.", "Oublier de vérifier."),
    (4, "Sami et Tom", "D'abord Tom, puis le total.", "168 + 36 = 204 ; 168 + 204 = 372.", "[IMAGE_3]", "**372 cartes** ensemble.", "Partir de 215."),
], "On cherche d'abord qui a le plus, puis on réunit.")

ETAPES[4745] = _ex([
    (1, "L'ordre des actions", "Suivre l'histoire.", "On reçoit d'abord, on utilise ensuite : il faut le stock après la livraison.", "[IMAGE:tr4745_q1_corrige]",
     "Livraison, puis utilisation.", "Retirer avant d'ajouter."),
    (2, "Le stock intermédiaire", "Ajouter la livraison.", "2 450 + 875 = 3 325.", "[IMAGE:tr4745_q2_corrige]", "**3 325 feuilles**.", "Écrire 3 225."),
    (3, "Le stock final", "Retirer, puis contrôler.", "3 325 − 1 268 = 2 057 ; 2 057 + 1 268 = 3 325.", "[IMAGE_2]", "Il reste **2 057 feuilles**.", "Retirer 1 268 de 2 450."),
    (4, "Le lendemain", "Même ordre.", "2 057 + 640 = 2 697 ; 2 697 − 1 125 = 1 572.", "[IMAGE_3]", "Il reste **1 572 feuilles**.", "Repartir de 2 450."),
], "On traite les actions dans l'ordre de l'histoire.")

ETAPES[4746] = _ex([
    (1, "Une action de plus", "Vérifier toutes les actions.", "438 − 125 traite les descentes ; les 87 montées restent à ajouter.", "[IMAGE:tr4746_q1_corrige]",
     "Non : il faut encore **ajouter 87**.", "S'arrêter après la première action."),
    (2, "Après les descentes", "Retirer.", "438 − 125 = 313.", "[IMAGE:tr4746_q2_corrige]", "**313 passagers**.", "Écrire 323."),
    (3, "Après les montées", "Ajouter, puis vérifier.", "313 + 87 = 400 ; 400 − 87 = 313.", "[IMAGE_2]", "**400 passagers**.", "Retirer les montées."),
    (4, "Deuxième arrêt", "Même ordre.", "400 − 156 = 244 ; 244 + 38 = 282.", "[IMAGE_3]", "**282 passagers**.", "Partir de 438."),
], "Chaque action change la quantité : on les traite toutes.")

ETAPES[4747] = _ex([
    (1, "Un plan", "Réunir ce qui est retiré.", "On peut réunir les deux morceaux coupés, puis les retirer du ruban.", "[IMAGE:tr4747_q1_corrige]",
     "Longueur coupée, puis longueur restante.", "Retirer un seul morceau."),
    (2, "La longueur coupée", "Additionner les morceaux.", "175 + 248 = 423.", "[IMAGE:tr4747_q2_corrige]", "**423 cm** coupés.", "Écrire 413 cm."),
    (3, "Ce qui reste", "Retirer, puis vérifier.", "850 − 423 = 427 ; 427 + 423 = 850.", "[IMAGE_2]", "Il reste **427 cm**.", "Additionner tout."),
    (4, "Un ruban de 900 cm", "Même plan.", "260 + 315 = 575 ; 900 − 575 = 325.", "[IMAGE_3]", "Il reste **325 cm**.", "Écrire 425 cm."),
], "On peut réunir ce qui est retiré avant de calculer le reste.")

ETAPES[4748] = _ex([
    (1, "Que compte 178 ?", "Lire la composition.", "178 compte les romans et les 35 documentaires : il faut d'abord les romans.", "[IMAGE:tr4748_q1_corrige]",
     "D'abord **tous les romans** reçus.", "Croire que 178 compte seulement des romans."),
    (2, "Les romans reçus", "Retirer les documentaires.", "178 − 35 = 143.", "[IMAGE:tr4748_q2_corrige]", "**143 romans**.", "Écrire 153."),
    (3, "Les romans à ranger", "Retirer les romans rangés.", "143 − 75 = 68 ; 68 + 75 + 35 = 178.", "[IMAGE_2]", "**68 romans** à ranger.", "Retirer 75 de 178."),
    (4, "Une nouvelle livraison", "Même plan.", "96 − 41 = 55 ; 55 − 30 = 25.", "[IMAGE_3]", "**25 romans** à ranger.", "Retirer 30 de 96."),
], "On sépare d'abord ce que l'on cherche du reste.")

ETAPES[4749] = _ex([
    (1, "Pourquoi B d'abord ?", "On compare C à B.", "La masse de B n'est pas donnée : on la calcule avant de comparer.", "[IMAGE:tr4749_q1_corrige]",
     "Il faut **connaître B** avant la comparaison.", "Comparer C à A."),
    (2, "La masse de B", "Ajouter l'écart à A.", "40 + 15 = 55.", "[IMAGE:tr4749_q2_corrige]", "B pèse **55 g**.", "Écrire 25 g."),
    (3, "L'écart", "C moins B, puis vérifier.", "90 − 55 = 35 ; 55 + 35 = 90.", "[IMAGE_2]", "C est plus lourd de **35 g**.", "Calculer 90 − 40."),
    (4, "Le sachet D", "D'abord D, puis l'écart avec B.", "90 − 25 = 65 ; 65 − 55 = 10.", "[IMAGE_3]", "D est plus lourd que B de **10 g**.", "Comparer D à A."),
], "Avant de comparer, on calcule la quantité qui manque.")

ETAPES[4750] = _ex([
    (1, "La plus petite somme", "Repérer qui a moins.", "Sami a 3,25 euros de moins que Lina : Sami a la plus petite somme.", "[IMAGE:tr4750_q1_corrige]",
     "D'abord **Sami**, puis les deux ensemble.", "Ajouter 3,25 euros à Lina."),
    (2, "La somme de Sami", "Calculer en centimes.", "12,50 euros font 1 250 centimes : 1 250 − 325 = 925.", "", "Sami possède **925 centimes**, soit 9,25 €.",
     "Mal placer la virgule."),
    (3, "Ensemble", "Réunir, puis vérifier.", "1 250 + 925 = 2 175 ; 2 175 − 925 = 1 250.", "[IMAGE_2]", "Ils possèdent **21,75 €**.", "Écrire 21,075 €."),
    (4, "Sami et Zoé", "D'abord Zoé, puis le total.", "925 + 175 = 1 100 ; 925 + 1 100 = 2 025.", "[IMAGE_3]", "Ils possèdent **20,25 €**.", "Partir de la somme de Lina."),
], "Les sommes d'argent se calculent en centimes.")

ETAPES[4751] = _ex([
    (1, "Que compte 163 ?", "Nommer le résultat.", "128 + 35 = 163 : ce sont les cartes de Sami.", "", "163 compte **les cartes de Sami**, pas le total.",
     "Prendre un résultat intermédiaire pour la réponse."),
    (2, "Terminer", "Réunir les deux collections.", "128 + 163 = 291.", "[IMAGE_2]", "Ils possèdent **291 cartes**.", "Répondre 163."),
    (3, "Vérifier", "Retirer une collection du total.", "291 − 128 = 163.", "", "Écrire à chaque étape le nombre, l'unité et **ce qu'il compte**.",
     "Ne pas nommer les résultats."),
    (4, "La réponse de Tom", "D'abord Lou, puis le total.", "128 − 54 = 74 ; 128 + 74 = 202.", "[IMAGE_3]", "Tom a tort : 74 compte Lou ; ensemble **202 cartes**.",
     "S'arrêter à 74."),
], "Le milieu du problème n'est pas sa fin.")

ALT = {
    "cours_tr_jardin": "500 graines, plus 120 donne 620, moins 240 donne 380.",
    "cours_tr_billes": "Paul 64 billes, Jade 82 : ensemble 146.",
    "cours_tr_plan": "Étape 1 : résultat intermédiaire ; étape 2 : réponse finale.",
    "cours_tr_milieu": "82 billes de Jade en orange ; 146 billes des deux enfants en vert.",
    "tr4743_q1_corrige": "Lina 146, Noé 146 + 28, ensemble inconnu.",
    "tr4743_q2_corrige": "146 plus 28 donne 174 images de Noé.",
    "tr4744_q1_corrige": "Mila 215, la plus grande ; Sami 215 − 47.",
    "tr4744_q2_corrige": "215 moins 47 donne 168 cartes de Sami.",
    "tr4745_q1_corrige": "2 450, plus 875, stock intermédiaire, moins 1 268.",
    "tr4745_q2_corrige": "2 450 plus 875 donne 3 325 feuilles.",
    "tr4746_q1_corrige": "438 − 125 : descentes ; plus 87 : montées à ajouter.",
    "tr4746_q2_corrige": "438 moins 125 donne 313 passagers.",
    "tr4747_q1_corrige": "175 + 248 : longueur coupée ; 850 moins cette longueur : reste.",
    "tr4747_q2_corrige": "175 cm plus 248 cm donne 423 cm.",
    "tr4748_q1_corrige": "178 livres : des romans et 35 documentaires.",
    "tr4748_q2_corrige": "178 moins 35 donne 143 romans.",
    "tr4749_q1_corrige": "A 40 g, B 40 g + 15 g, C 90 g.",
    "tr4749_q2_corrige": "40 g plus 15 g donne 55 g.",
    "tr4750_q1_corrige": "Lina 12,50 euros ; Sami 3,25 euros de moins.",
}
