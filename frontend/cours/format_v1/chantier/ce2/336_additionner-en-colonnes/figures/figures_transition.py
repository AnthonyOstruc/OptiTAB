# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), n(), line(), rect(),
column(), B, G du chapitre). Sommes, estimations et sauts recalculés ici (TRX), recontrôlés dans
verif_transition_336.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}
O = "otOrange"


def _f(v):
    return f"{v:,}".replace(",", " ")


def _barres(titre, parts, note, objectif=None):
    tot = sum(v for v, _ in parts)
    s = 6 / max(tot, objectif or 0)
    L = [n(3, 1.6, titre, B, 12)]
    x = 0
    for v, lab in parts:
        w = v * s
        L += [rect(x, 0, w, .7), n(x + w / 2, .35, lab, B, 13)]
        x += w
    y = -.6
    if objectif:
        xo = objectif * s
        L += [line(xo, -.25, xo, 1.05, O, "dashed"), n(xo, -.6, "objectif " + _f(objectif), O, 11)]
        y = -1.3
    L.append(n(3, y, note, G, 13))
    return pic(L)


def _sauts(titre, depart, pas, note):
    vals = [depart]
    for p in pas:
        vals.append(vals[-1] + p)
    L = [n(1.3 * len(pas) + .6, 1.7, titre, B, 12)]
    for k, v in enumerate(vals):
        x = k * 2.6
        c = G if k == len(vals) - 1 else B
        L += [rect(x, 0, 1.3, .65, c), n(x + .65, .325, _f(v), c, 13)]
        if k:
            L += [line(x - 1.15, .325, x - .15, .325, B, "->"), n(x - .65, .8, "+" + _f(pas[k - 1]), B, 12)]
    L.append(n(1.3 * len(pas) + .6, -.6, note, G, 13))
    return pic(L), vals


def _cases(titre, lignes, note, cols="MCDU"):
    """Chiffres rangés en colonnes : lignes = (nombre, chiffres mis en vert)."""
    L = [n(1.5, 1.9, titre, B, 12)] + [n(j, 1.1, c, B, 12) for j, c in enumerate(cols)]
    for i, (k, vert) in enumerate(lignes):
        y = -i * .9
        s = str(k).rjust(len(cols))
        if i:
            L.append(n(-.8, y + .3, "+", B, 16))
        for j, d in enumerate(s):
            if d != " ":
                c = G if j in vert else B
                L += [rect(j - .35, y, .7, .6, c), n(j, y + .3, d, c, 15)]
    L.append(n(1.5, -len(lignes) * .9 - .2, note, G, 12))
    return pic(L)


# ====================================================================== COURS
def cours_tr_termes():
    TRX["cours_tr_termes"] = 2134 + 1425
    L = [n(2.9, 1.5, "Les mots de l’addition", B, 12)]
    for k, (v, lab, c) in enumerate([("2 134", "terme", B), ("1 425", "terme", B), ("3 559", "somme", G)]):
        x = k * 2.4
        L += [rect(x, 0, 1.4, .65, c), n(x + .7, .325, v, c, 14), n(x + .7, -.45, lab, c, 12)]
    L += [n(1.9, .325, "+", B, 16), n(4.3, .325, "=", B, 16)]
    return pic(L)


def cours_tr_sens():
    TRX["cours_tr_sens"] = "UDCM"
    L = [n(1.5, 1.8, "On calcule de droite à gauche", B, 12)]
    for j, c in enumerate("MCDU"):
        L += [rect(j - .35, 0, .7, .6), n(j, .3, c, B, 14)]
    L += [line(3.3, -.45, -.3, -.45, G, "->"), n(1.5, -1.0, "unités, dizaines, centaines, milliers", G, 12)]
    return pic(L)


def cours_tr_zeros():
    TRX["cours_tr_zeros"] = 5007 + 68
    return column([5007, 68], True, "Garder les zéros à leur rang")


def cours_tr_estimer():
    TRX["cours_tr_estimer"] = (2800 + 1500, 2786 + 1457)
    return _barres("Estimer avant de calculer", [(2800, "2 800"), (1500, "1 500")], "Environ 4 300 ; somme exacte 4 243")


def cours_tr_mental():
    fig, vals = _sauts("Calculer de tête", 3999, [1], "3 999 + 1 = 4 000")
    TRX["cours_tr_mental"] = vals
    return fig


# ================================================================== CORRIGÉS
def tr4635_q3_corrige():
    TRX["4635_q3"] = 2144 + 1425
    return column([2144, 1425], True, "Premier terme + 10 : somme + 10")


def tr4636_q1_corrige():
    TRX["4636_q1"] = 3700 + 2500
    return _barres("Estimer 3 678 + 2 547", [(3700, "3 700"), (2500, "2 500")], "Environ 6 200")


def tr4636_q3_corrige():
    TRX["4636_q3"] = 2547 + 3678
    return column([2547, 3678], True, "Changer l’ordre : même somme")


def tr4637_q1_corrige():
    TRX["4637_q1"] = [str(875).rjust(4)[j] for j in range(4)]
    return _cases("Aligner les unités", [(4006, set()), (875, {1, 2, 3})], "5 sous 6 ; 7 et 8 sous les zéros")


def tr4637_q3_corrige():
    TRX["4637_q3"] = (4006 + 800, 4006 + 875, 4006 + 900)
    L = [n(2.3, 1.4, "Encadrer la somme", B, 12)]
    for k, (v, c) in enumerate([("4 806", B), ("4 881", G), ("4 906", B)]):
        L += [rect(k * 1.9, 0, 1.3, .65, c), n(k * 1.9 + .65, .325, v, c, 14)]
        if k:
            L.append(n(k * 1.9 - .3, .325, "<", B, 14))
    L.append(n(2.3, -.6, "4 881 est bien entre les bornes", G, 13))
    return pic(L)


def tr4638_q3_corrige():
    TRX["4638_q3"] = 1485 + 2039
    return column([1485, 2039], True, "D’abord 1 485 + 2 039")


def tr4639_q2_corrige():
    TRX["4639_q2"] = str(6579 + 2421)
    return _cases("9 000 : trois rangs vides", [(9000, {1, 2, 3})], "Chaque rang donne 10, donc 0 et une retenue")


def tr4640_q1_corrige():
    f1, v1 = _sauts("De tête", 7998, [2], "7 998 + 2 = 8 000")
    f2, v2 = _sauts("De tête", 4800, [700], "4 800 + 700 = 5 500")
    TRX["4640_q1"] = (v1[-1], v2[-1])
    L1 = f1.replace(r"\begin{tikzpicture}", "").replace(r"\end{tikzpicture}", "")
    L2 = f2.replace(r"\begin{tikzpicture}", "").replace(r"\end{tikzpicture}", "")
    return pic([r"\begin{scope}", L1, r"\end{scope}", r"\begin{scope}[yshift=-3.2cm]", L2, r"\end{scope}"])


def tr4640_q3_corrige():
    TRX["4640_q3"] = (3300 + 1800, 3256 + 1847)
    return _barres("Estimer 3 256 + 1 847", [(3300, "3 300"), (1800, "1 800")], "Environ 5 100 ; exact : 5 103")


def tr4641_q1_corrige():
    TRX["4641_q1"] = 1785 + 2468
    return _barres("Réunir : une addition", [(1785, "1 785"), (2468, "2 468")], "Total avant le don : 1 785 + 2 468")


def tr4642_q1_corrige():
    TRX["4642_q1"] = 2800 + 2000 + 900
    return _barres("Estimer la collecte", [(2800, "2 800"), (2000, "2 000"), (900, "900")], "Environ 5 700 : une estimation, pas une preuve")


def tr4642_q3_corrige():
    TRX["4642_q3"] = (2768 + 1957 + 875, 2768 + 1957 + 875 - 5500)
    return _barres("Total et objectif", [(5600, "5 600 bouchons")], "Objectif dépassé de 100", objectif=5500)


def tr4643_q3_corrige():
    fig, vals = _sauts("Un autre chemin", 3486, [50, 7], "3 486 + 50 + 7 = 3 543")
    TRX["4643_q3"] = vals
    return fig


NOUVELLES = ("cours_tr_termes", "cours_tr_sens", "cours_tr_zeros", "cours_tr_estimer", "cours_tr_mental",
             "tr4635_q3_corrige", "tr4636_q1_corrige", "tr4636_q3_corrige", "tr4637_q1_corrige", "tr4637_q3_corrige",
             "tr4638_q3_corrige", "tr4639_q2_corrige", "tr4640_q1_corrige", "tr4640_q3_corrige", "tr4641_q1_corrige",
             "tr4642_q1_corrige", "tr4642_q3_corrige", "tr4643_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
