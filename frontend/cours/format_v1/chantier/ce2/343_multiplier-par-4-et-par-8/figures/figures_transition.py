# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), n(), rect(), chain(),
groups(), groupes_cmp(), B, G du chapitre). Doubles successifs recalculés ici (TRX), recontrôlés dans
verif_transition_343.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}
O = "otOrange"
X = r"$\times$"


def _vis(t):
    return t.replace(X, "x").replace("$-$", "-").replace(r"$\rightarrow$", ">")


def _rangees(titre, rows, notes=()):
    """Rangées de cases ('b', texte, couleur) et de mots ('o', texte, couleur), lues de gauche à droite."""
    L, maxw = [], 0
    for i, row in enumerate(rows):
        y, x = -i * 1.1, 0
        for kind, t, c in row:
            w = len(_vis(t)) * .22 + (.55 if kind == "b" else .25)
            if kind == "b":
                L += [rect(x, y, w, .7, c), n(x + w / 2, y + .35, t, c, 15)]
            else:
                L.append(n(x + w / 2, y + .35, t, c, 15))
            x += w + .2
        maxw = max(maxw, x)
    L.insert(0, n(maxw / 2, 1.35, titre, B, 15))
    for k, t in enumerate(notes):
        L.append(n(maxw / 2, -len(rows) * 1.1 + .3 - k * .65, t, G, 14))
    return pic(L)


def _b(t, c=G):
    return ("b", t, c)


# ====================================================================== COURS
def cours_tr_16_4():
    TRX["cours_tr_16_4"] = [16 * 2 ** j for j in range(3)]
    return chain(16, 2, True)


def cours_tr_14_8():
    TRX["cours_tr_14_8"] = [14 * 2 ** j for j in range(4)]
    return chain(14, 3, True)


def cours_tr_groupes5():
    TRX["cours_tr_groupes5"] = [5 * 2 ** j for j in range(4)]
    return groups(5, 3, True)


def cours_tr_30_8():
    TRX["cours_tr_30_8"] = [30 * 2 ** j for j in range(4)]
    return chain(30, 3, True)


def cours_tr_ordre():
    TRX["cours_tr_ordre"] = (4 * 17, 17 * 4)
    return _rangees("L'ordre des facteurs", [[_b(f"4 {X} 17 = 68"), ("o", "et", B), _b(f"17 {X} 4 = 68")]],
                    ["Même produit : même chaîne de doubles"])


# ================================================================== CORRIGÉS
def tr4698_q1_corrige():
    TRX["4698_q1"] = 18 + 18
    return _rangees("Deux sachets de 18", [[_b("18", B), ("o", "+", B), _b("18", B), ("o", "=", B), _b("36")]])


def tr4698_q3_corrige():
    TRX["4698_q3"] = (18 * 2, 18 * 4)
    return _rangees("Deux doubles", [[_b("18", B), ("o", r"$\rightarrow$", B), _b("36"), ("o", r"$\rightarrow$", B), _b("72")]],
                    [f"18 {X} 4 = 72"])


def tr4699_q1_corrige():
    TRX["4699_q1"] = (16 * 2, 35 * 2, 75 * 2)
    return _rangees("Les premiers doubles", [[_b("16 + 16 = 32")], [_b("35 + 35 = 70")], [_b("75 + 75 = 150")]])


def tr4703_q1_corrige():
    TRX["4703_q1"] = (4 * 8, 8 * 30, 4 * 26)
    return _rangees("Le chemin le plus court", [[_b(f"4 {X} 8", B), ("o", "table", G)],
                                                [_b(f"8 {X} 30", B), ("o", "dizaines", G)],
                                                [_b(f"4 {X} 26", B), ("o", "deux doubles", G)]])


def tr4703_q3_corrige():
    TRX["4703_q3"] = (26 * 4, 4 * 26)
    return _rangees("Changer l'ordre", [[_b(f"26 {X} 4 = 4 {X} 26 = 104")]], ["Pas besoin de refaire la chaîne"])


NOUVELLES = ("cours_tr_16_4", "cours_tr_14_8", "cours_tr_groupes5", "cours_tr_30_8", "cours_tr_ordre",
             "tr4698_q1_corrige", "tr4698_q3_corrige", "tr4699_q1_corrige", "tr4703_q1_corrige", "tr4703_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
