# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), n(), line(), rect(),
fmt(), collections(), tree(), double_parts(), B, G du chapitre). Doubles, moitiés et repères recalculés ici (TRX),
recontrôlés dans verif_transition_340.py. La correspondance du chapitre n'est pas modifiée."""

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
def cours_tr_double16():
    TRX["cours_tr_double16"] = 16 + 16
    return collections(16, True)


def cours_tr_moitie130():
    TRX["cours_tr_moitie130"] = (100 // 2, 30 // 2, 130 // 2)
    return tree(130, 100, 30)


def cours_tr_double450():
    TRX["cours_tr_double450"] = 2 * 450
    return double_parts(450, 300, True)


def cours_tr_vingtcinq():
    TRX["cours_tr_vingtcinq"] = (4 * 25, 6 * 25)
    return _rangees("Des groupes de 25", [[_b(f"4 {X} 25 = 100")], [_b(f"6 {X} 25 = 150")]], ["Deux groupes de 25 font 50"])


def cours_tr_ordre60():
    TRX["cours_tr_ordre60"] = (4 * 15, 15 * 4)
    return _rangees("Une paire, deux ordres", [[_b(f"4 {X} 15 = 60"), ("o", "et", B), _b(f"15 {X} 4 = 60")]],
                    ["C'est la même paire : 4 et 15"])


def cours_tr_verifier():
    TRX["cours_tr_verifier"] = 65 + 65
    return _rangees("Vérifier une moitié en doublant", [[_b("65 + 65 = 130")]], ["65 est bien la moitié de 130"])


# ================================================================== CORRIGÉS
def tr4671_q2_corrige():
    TRX["4671_q2"] = (35 * 2, 60 * 2, 75 * 2)
    return _rangees("Trois doubles", [[_b("35 + 35 = 70")], [_b("60 + 60 = 120")], [_b("75 + 75 = 150")]])


def tr4671_q3_corrige():
    TRX["4671_q3"] = (2 * 36, 2 * 36 - 2 * 35)
    return double_parts(36, 30, True)


def tr4672_q3_corrige():
    TRX["4672_q3"] = (60 + 90, 75 + 75)
    return _rangees("Deux moitiés de 150 ?", [[_b("60", O), _b("90", O), ("o", "parts différentes", O)],
                                              [_b("75"), _b("75"), ("o", "deux moitiés", G)]])


def tr4673_q2_corrige():
    TRX["4673_q2"] = (800 // 2, 200 // 2, 1000 // 2)
    return tree(1000, 800, 200)


def tr4673_q3_corrige():
    TRX["4673_q3"] = (400 + 50, 400 + 100)
    return _rangees("Doubler 250 = 200 + 50", [[_b("400 + 50 = 450", O), ("o", "50 doublé oublié", O)],
                                               [_b("400 + 100 = 500"), ("o", "les deux parties doublées", G)]])


def tr4674_q2_corrige():
    TRX["4674_q2"] = (75 // 25, 100 // 25)
    return _rangees("Combien de groupes de 25 ?", [[_b(f"75 = 3 {X} 25")], [_b(f"100 = 4 {X} 25")]])


def tr4674_q3_corrige():
    TRX["4674_q3"] = (100 // 2, 100 // 4)
    L = [n(3, 1.5, "La moitié de 100", B, 13)]
    for j in range(2):
        L += [rect(j * 3, 0, 3, .8, G), n(j * 3 + 1.5, .4, "50", G, 16)]
    L += [n(3, -.6, "100 = 50 + 50 ; 25 n'est qu'un quart", G, 13)]
    return pic(L)


def tr4675_q1_corrige():
    TRX["4675_q1"] = [60 // k for k in (2, 3, 4, 5, 6)]
    return _rangees("Former 60 avec des groupes égaux", [[_b(f"2 {X} 30 = 60"), _b(f"3 {X} 20 = 60")],
                                                          [_b(f"4 {X} 15 = 60"), _b(f"5 {X} 12 = 60")],
                                                          [_b(f"6 {X} 10 = 60")]])


def tr4675_q3_corrige():
    TRX["4675_q3"] = (7 * 9, 7 * 9 - 60)
    return _rangees("Sept groupes de neuf ?", [[_b(f"7 {X} 9 = 63", O), ("o", "3 de trop", O)]], ["7 n'est pas un facteur de 60"])


def tr4677_q3_corrige():
    TRX["4677_q3"] = (2 * 75, 200 - 2 * 75)
    s = 6 / 200
    L = [n(3, 1.5, "Objectif : 200 piles", B, 13), rect(0, 0, 150 * s, .8, G), n(75 * s, .4, "150 piles", G, 15),
         rf"\draw[{O},line width=.8pt,dashed] ({150 * s:.6f},0) rectangle (6,.8);", n(175 * s, .4, "50", O, 15)]
    L.append(n(3, -.6, "Il manque 50 piles", G, 13))
    return pic(L)


def tr4678_q3_corrige():
    TRX["4678_q3"] = (600 - 400, 2 * (600 - 400))
    return _rangees("Comparer les parts", [[_b("400", B), ("o", r"$\rightarrow$", B), _b("600"), ("o", "+200 par classe", G)]],
                    ["200 + 200 = 400 feuilles ajoutées"])


def tr4679_q1_corrige():
    TRX["4679_q1"] = 200 + 200
    return _rangees("Vérifier en doublant", [[_b("200 + 200 = 400", O), ("o", "pas 500", O)]], ["200 n'est pas la moitié de 500"])


def tr4679_q3_corrige():
    TRX["4679_q3"] = (50 == 100, 400 == 400, 600 == 600)
    return _rangees("Deux moitiés ?", [[_b("150 = 50 + 100", O), ("o", "parts différentes", O)],
                                       [_b("800 = 400 + 400"), ("o", "deux moitiés", G)],
                                       [_b("1 200 = 600 + 600"), ("o", "deux moitiés", G)]])


NOUVELLES = ("cours_tr_double16", "cours_tr_moitie130", "cours_tr_double450", "cours_tr_vingtcinq", "cours_tr_ordre60",
             "cours_tr_verifier",
             "tr4671_q2_corrige", "tr4671_q3_corrige", "tr4672_q3_corrige", "tr4673_q2_corrige", "tr4673_q3_corrige",
             "tr4674_q2_corrige", "tr4674_q3_corrige", "tr4675_q1_corrige", "tr4675_q3_corrige", "tr4677_q3_corrige",
             "tr4678_q3_corrige", "tr4679_q1_corrige", "tr4679_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
