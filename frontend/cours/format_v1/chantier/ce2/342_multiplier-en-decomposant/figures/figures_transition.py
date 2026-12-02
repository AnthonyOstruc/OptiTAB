# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), n(), rect(), split(),
split_parts(), oubli(), encadre(), B, G du chapitre). Produits partiels et totaux recalculés ici (TRX),
recontrôlés dans verif_transition_342.py. La correspondance du chapitre n'est pas modifiée."""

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
            w = len(_vis(t)) * .2 + (.5 if kind == "b" else .25)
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


def _b(t, c=G):
    return ("b", t, c)


# ====================================================================== COURS
def cours_tr_35_4():
    TRX["cours_tr_35_4"] = (30 * 4, 5 * 4, 35 * 4)
    return split(35, 4, True)


def cours_tr_62_3():
    TRX["cours_tr_62_3"] = (3 * 60, 3 * 2, 3 * 62)
    return split(62, 3, True, title=f"3 {X} 62 : trois fois 60, plus trois fois 2")


def cours_tr_oubli():
    TRX["cours_tr_oubli"] = (40 * 5 + 1, 41 * 5)
    return oubli(41, 5)


def cours_tr_encadre():
    TRX["cours_tr_encadre"] = (30 * 4, 37 * 4, 40 * 4)
    return encadre(37, 4)


# ================================================================== CORRIGÉS
def tr4689_q3_corrige():
    TRX["4689_q3"] = (30 * 7 + 4 * 7, 34 * 7)
    return split_parts(30, 4, 7, title="Les deux parties forment les 34 colonnes")


def tr4690_q1_corrige():
    TRX["4690_q1"] = [(20, 3), (40, 2), (60, 1), (90, 9)]
    return _rangees("Dizaines et unités", [[_b("23 = 20 + 3"), _b("42 = 40 + 2")], [_b("61 = 60 + 1"), _b("99 = 90 + 9")]])


def tr4690_q3_corrige():
    TRX["4690_q3"] = (61 * 4, 60 * 4, 61 * 4 - 60 * 4)
    return _rangees("Une colonne de moins", [[_b(f"61 {X} 4 = 244", B), ("o", "$-$ 4", O), ("o", r"$\rightarrow$", B), _b(f"60 {X} 4 = 240")]])


def tr4691_q1_corrige():
    TRX["4691_q1"] = (30 * 7, 6 * 7)
    return split(36, 7, True)


def tr4691_q3_corrige():
    TRX["4691_q3"] = (40 * 6, 8 * 6, 48 * 6)
    return split(48, 6, True)


def tr4694_q1_corrige():
    TRX["4694_q1"] = (50 * 6, 9 * 8, 27 * 5)
    return _rangees("Une méthode courte pour chaque calcul", [[_b(f"50 {X} 6", B), ("o", "dizaines", G)],
                                                              [_b(f"9 {X} 8", B), ("o", "table", G)],
                                                              [_b(f"27 {X} 5", B), ("o", "décomposition", G)]])


def tr4694_q3_corrige():
    TRX["4694_q3"] = (27 * 0, 27 * 1)
    return _rangees("Zéro et un", [[_b(f"27 {X} 0 = 0")], [_b(f"27 {X} 1 = 27")]], ["Pas besoin de décomposer"])


NOUVELLES = ("cours_tr_35_4", "cours_tr_62_3", "cours_tr_oubli", "cours_tr_encadre",
             "tr4689_q3_corrige", "tr4690_q1_corrige", "tr4690_q3_corrige", "tr4691_q1_corrige", "tr4691_q3_corrige",
             "tr4694_q1_corrige", "tr4694_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
