# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), n(), line(), rect(),
fmt(), route(), axis(), B, G du chapitre). Détours et corrections recalculés ici (TRX), recontrôlés dans
verif_transition_338.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}
O = "otOrange"
FL = r"$\rightarrow$"


def _rangees(titre, rows, notes=()):
    """Rangées de cases ('b', texte, couleur) et de signes ('o', texte, couleur), lues de gauche à droite."""
    L, maxw = [], 0
    for i, row in enumerate(rows):
        y, x = -i * 1.1, 0
        for kind, t, c in row:
            vis = t.replace("$-$", "-").replace(FL, ">")
            w = (len(vis) * .2 + .5) if kind == "b" else len(vis) * .2 + .25
            if kind == "b":
                L += [rect(x, y, w, .65, c), n(x + w / 2, y + .325, t, c, 14)]
            else:
                L.append(n(x + w / 2, y + .325, t, c, 14))
            x += w + .2
        maxw = max(maxw, x)
    L.insert(0, n(maxw / 2, 1.3, titre, B, 13))
    for k, t in enumerate(notes):
        L.append(n(maxw / 2, -len(rows) * 1.1 + .3 - k * .6, t, G, 13))
    return pic(L)


def _chemin(a, pas, couleur_fin=G):
    """Rangée départ → résultats successifs, avec l'opération au-dessus de chaque flèche."""
    row, v = [("b", fmt(a), B)], a
    for p in pas:
        v += p
        row += [("o", ("+" if p > 0 else "$-$") + str(abs(p)), B), ("o", FL, B), ("b", fmt(v), couleur_fin)]
    return row, v


# ====================================================================== COURS
def cours_tr_argent():
    TRX["cours_tr_argent"] = 45 + 20 - 1
    return route(45, 20, -1, True, titre="45 euros + 19 euros")


def cours_tr_centaine():
    TRX["cours_tr_centaine"] = 495 + 10 - 2
    return axis(495, 10, -2)


def cours_tr_millier():
    TRX["cours_tr_millier"] = 2996 + 10 - 1
    return route(2996, 10, -1, True, titre="Passer un millier : 2 996 + 9")


def cours_tr_retrait8():
    TRX["cours_tr_retrait8"] = 732 - 20 + 2
    return axis(732, -20, 2)


def cours_tr_retrait39():
    TRX["cours_tr_retrait39"] = 5020 - 40 + 1
    return route(5020, -40, 1, True, titre="Retirer 39 : 5 020 − 39")


def cours_tr_verifier():
    TRX["cours_tr_verifier"] = 4981 + 39
    return _rangees("Vérifier un retrait par une addition", [[("b", "4 981", G), ("o", "+", B), ("b", "39", B), ("o", "=", B), ("b", "5 020", B)]],
                    ["On retrouve le nombre de départ"])


def cours_tr_famille():
    TRX["cours_tr_famille"] = {8: -2, 9: -1}
    return _rangees("Deux familles d’ajouts", [[("b", "+8, +18, +28", B), ("o", FL, B), ("b", "dizaine entière, puis $-$2", G)],
                                               [("b", "+9, +19, +29", B), ("o", FL, B), ("b", "dizaine entière, puis $-$1", G)]])


# ================================================================== CORRIGÉS
def tr4653_q3_corrige():
    TRX["4653_q3"] = 37 + 20 - 1
    return route(37, 20, -1, True, titre="Ajouter 19 jetons")


def tr4654_q3_corrige():
    faux, juste = 3206 + 30 + 2, 3206 + 30 - 2
    TRX["4654_q3"] = (faux, juste, faux - juste)
    r1, _ = _chemin(3206, [30, 2], O)
    r2, _ = _chemin(3206, [30, -2], G)
    return _rangees("Ajouter 28 : +30, puis $-$2", [r1, r2], ["3 238 au lieu de 3 234 : 4 de trop"])


def tr4655_q3_corrige():
    TRX["4655_q3"] = 9960 + 40 - 1
    return route(9960, 40, -1, True, titre="9 960 + 39")


def tr4656_q1_corrige():
    TRX["4656_q1"] = 3207 - 20 + 1
    return axis(3207, -20, 1)


def tr4656_q3_corrige():
    TRX["4656_q3"] = 3962 + 39
    return _rangees("Vérifier par une addition", [[("b", "3 962", G), ("o", "+", B), ("b", "39", B), ("o", "=", B), ("b", "4 001", B)]],
                    ["On retrouve 4 001 : la différence est juste"])


def tr4657_q3_corrige():
    TRX["4657_q3"] = 3400 + 20
    r, _ = _chemin(3400, [20])
    return _rangees("C : déjà une dizaine entière", [r], ["Pas de correction : 3 420"])


def tr4658_q3_corrige():
    TRX["4658_q3"] = (2900 - 2871, 6400 - 6371)
    return _rangees("La même quantité : 29", [[("b", "+30, puis $-$1", B), ("o", FL, B), ("b", "+29", G)],
                                              [("b", "$-$30, puis +1", B), ("o", FL, B), ("b", "$-$29", G)]],
                    ["Les corrections vont en sens opposés"])


def tr4659_q3_corrige():
    TRX["4659_q3"] = 3487 + 30 + 8
    return route(3487, 30, 8, True, titre="Vérifier : +30, puis +8")


def tr4660_q3_corrige():
    TRX["4660_q3"] = (2604 - 19, 2604 - 20)
    r1, _ = _chemin(2604, [-19])
    r2, _ = _chemin(2604, [-20])
    return _rangees("19 ou 20 feuilles utilisées", [r1, r2], ["Avec 20 feuilles : une de moins dans la réserve"])


def tr4661_q1_corrige():
    TRX["4661_q1"] = (1450 - 30 - 1, 30 + 1)
    r, _ = _chemin(1450, [-30, -1], O)
    return _rangees("Le calcul de Noé", [r], ["Noé a retiré 31, pas 29"])


def tr4661_q3_corrige():
    TRX["4661_q3"] = (1421 - 1419, 1421 + 29)
    return _rangees("Comparer, puis vérifier", [[("b", "1 419", O), ("o", "et", B), ("b", "1 421", G), ("o", ":", B), ("o", "écart de 2", B)],
                                                 [("b", "1 421", G), ("o", "+", B), ("b", "29", B), ("o", "=", B), ("b", "1 450", B)]],
                    ["La bonne différence est 1 421"])


NOUVELLES = ("cours_tr_argent", "cours_tr_centaine", "cours_tr_millier", "cours_tr_retrait8", "cours_tr_retrait39",
             "cours_tr_verifier", "cours_tr_famille",
             "tr4653_q3_corrige", "tr4654_q3_corrige", "tr4655_q3_corrige", "tr4656_q1_corrige", "tr4656_q3_corrige",
             "tr4657_q3_corrige", "tr4658_q3_corrige", "tr4659_q3_corrige", "tr4660_q3_corrige", "tr4661_q1_corrige",
             "tr4661_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
