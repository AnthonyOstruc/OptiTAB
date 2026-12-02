# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01-02/12), exécutées à la fin de figures.py (pic(), n(), rect(), dots(),
share(), groups(), parts_bar(), B, G du chapitre). Parts, groupes et restes recalculés ici (TRX), recontrôlés dans
verif_transition_346.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}
O = "otOrange"
X = r"$\times$"
DIV = r"$\div$"


def _vis(t):
    return t.replace(X, "x").replace(DIV, "/").replace("$-$", "-").replace(r"$\rightarrow$", ">").replace(r"$<$", "<")


def _rangees(titre, rows, notes=()):
    """Rangées de cases ('b', texte, couleur) et de mots ('o', texte, couleur), lues de gauche à droite."""
    L, maxw = [], 0
    for i, row in enumerate(rows):
        y, x = -i * 1.15, 0
        for kind, t, c in row:
            w = len(_vis(t)) * .22 + (.6 if kind == "b" else .25)
            if kind == "b":
                L += [rect(x, y, w, .75, c), n(x + w / 2, y + .375, t, c, 15)]
            else:
                L.append(n(x + w / 2, y + .375, t, c, 15))
            x += w + .2
        maxw = max(maxw, x)
    L.insert(0, n(maxw / 2, 1.45, titre, B, 16))
    for k, t in enumerate(notes):
        L.append(n(maxw / 2, -len(rows) * 1.15 + .3 - k * .7, t, G, 14))
    return pic(L)


def _b(t, c=G):
    return ("b", t, c)


# ====================================================================== COURS
def cours_tr_partage36():
    TRX["cours_tr_partage36"] = divmod(36, 4)
    return share(36, 4, "36 jetons en 4 parts égales")


def cours_tr_groupes20():
    TRX["cours_tr_groupes20"] = divmod(20, 5)
    return groups(20, 5, "20 jetons par groupes de 5")


def cours_tr_reste23():
    TRX["cours_tr_reste23"] = divmod(23, 5)
    return groups(23, 5, "23 jetons par groupes de 5")


def cours_tr_centimes():
    TRX["cours_tr_centimes"] = divmod(800, 4)
    return parts_bar(800, 4, "800 centimes en 4 parts égales", "c")


# ================================================================== CORRIGÉS
def tr4725_q1_corrige():
    TRX["4725_q1"] = (48 // 6, 48 // 8)
    return _rangees(f"8 {X} 6 = 48 donne deux divisions", [[_b(f"48 {DIV} 6 = 8")], [_b(f"48 {DIV} 8 = 6")]])


def tr4726_q1_corrige():
    TRX["4726_q1"] = (35 // 5, 63 // 7, 72 // 9)
    return _rangees("Les facteurs manquants", [[_b(f"5 {X} 7 = 35")], [_b(f"7 {X} 9 = 63")], [_b(f"9 {X} 8 = 72")]])


def tr4729_q2_corrige():
    TRX["4729_q2"] = (29 % 4, 4)
    return _rangees("Le reste et le nombre d'enfants", [[_b("1 jeton", B), ("o", "pour", B), _b("4 enfants", B)]],
                    ["1 est plus petit que 4 : pas de nouveau tour"])


def tr4730_q3_corrige():
    TRX["4730_q3"] = (5 * 8, 5 * 8 - 35)
    return _rangees("Les emplacements vides", [[_b(f"5 {X} 8 = 40", B), ("o", "emplacements", B)], [_b("40 $-$ 35 = 5"), ("o", "vides", G)]])


def tr4731_q2_corrige():
    TRX["4731_q2"] = (53 % 6, 6 - 53 % 6)
    return _rangees("Encore un bracelet ?", [[_b("5 perles", B), ("o", "pour", B), _b("6 perles", B), ("o", "nécessaires", B)]],
                    ["Il manque 1 perle"])


def tr4732_q1_corrige():
    TRX["4732_q1"] = 9 * 100 + 60
    return _rangees("9,60 euros en centimes", [[_b("9 euros = 900 c", B), ("o", "+", B), _b("60 c", B), ("o", "=", B), _b("960 c")]])


def tr4732_q2_corrige():
    TRX["4732_q2"] = divmod(960, 3)
    return parts_bar(960, 3, "960 centimes en 3 parts égales", "c")


def tr4733_q2_corrige():
    TRX["4733_q2"] = (7, 5, 7 - 5)
    return _rangees("Le groupement de Lina", [[_b("7 objets à côté", O), ("o", "plus que 5", O)]],
                    ["On peut former un groupe de plus"])


NOUVELLES = ("cours_tr_partage36", "cours_tr_groupes20", "cours_tr_reste23", "cours_tr_centimes",
             "tr4725_q1_corrige", "tr4726_q1_corrige", "tr4729_q2_corrige", "tr4730_q3_corrige", "tr4731_q2_corrige",
             "tr4732_q1_corrige", "tr4732_q2_corrige", "tr4733_q2_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
