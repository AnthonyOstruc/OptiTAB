# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), n(), line(), rect(),
fmt(), sub(), addition(), reste(), B, G du chapitre). Différences et contrôles recalculés ici (TRX), recontrôlés
dans verif_transition_337.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}


def _boites(titre, vals, vert, note, sep=""):
    L = [n((len(vals) - 1) * .95 + .7, 1.4, titre, B, 12)]
    for j, v in enumerate(vals):
        x = j * 1.9
        c = G if j in vert else B
        L += [rect(x, 0, 1.4, .65, c), n(x + .7, .325, v, c, 14)]
        if sep and j:
            L.append(n(x - .25, .325, sep, B, 14))
    L.append(n((len(vals) - 1) * .95 + .7, -.6, note, G, 13))
    return pic(L)


def _aligner(titre, a, b, note):
    """Deux nombres rangés en colonnes M C D U ; les chiffres du second terme en vert."""
    L = [n(1.5, 1.9, titre, B, 12)] + [n(j, 1.1, c, B, 12) for j, c in enumerate("MCDU")]
    for i, k in enumerate((a, b)):
        y = -i * .9
        if i:
            L.append(n(-.8, y + .3, "$-$", B, 16))
        for j, d in enumerate(str(k).rjust(4)):
            if d != " ":
                c = G if i else B
                L += [rect(j - .35, y, .7, .6, c), n(j, y + .3, d, c, 15)]
    L.append(n(1.5, -1.9, note, G, 12))
    return pic(L)


# ====================================================================== COURS
def cours_tr_termes():
    TRX["cours_tr_termes"] = 2764 - 1321
    L = [n(2.9, 1.5, "Les mots de la soustraction", B, 12)]
    for k, (v, lab, c) in enumerate([("2 764", "terme", B), ("1 321", "terme", B), ("1 443", "différence", G)]):
        x = k * 2.4
        L += [rect(x, 0, 1.4, .65, c), n(x + .7, .325, v, c, 14), n(x + .7, -.45, lab, c, 12)]
    L += [n(1.9, .325, "$-$", B, 16), n(4.3, .325, "=", B, 16)]
    return pic(L)


def cours_tr_complement():
    TRX["cours_tr_complement"] = 2764 - 1321
    return reste(2764, 1321, True, titre="Quantité de départ")


def cours_tr_controle():
    TRX["cours_tr_controle"] = 1443 + 1321
    return addition([1443, 1321], True)


def cours_tr_estimer():
    TRX["cours_tr_estimer"] = (5000 - 2800, 5003 - 2768)
    return reste(5000, 2800, True, titre="Estimer 5 003 − 2 768 avec")


def cours_tr_milliers():
    TRX["cours_tr_milliers"] = 4000 - 1257
    return sub(4000, 1257, True)


def cours_tr_aligner():
    TRX["cours_tr_aligner"] = 5041 - 368
    return sub(5041, 368, True)


# ================================================================== CORRIGÉS
def tr4644_q2_corrige():
    TRX["4644_q2"] = 3522 + 2345
    return addition([3522, 2345], True)


def tr4645_q1_corrige():
    TRX["4645_q1"] = 4300 - 1800
    return reste(4300, 1800, True, titre="Estimer avec")


def tr4645_q3_corrige():
    TRX["4645_q3"] = 2539 + 1786
    return addition([2539, 1786], True)


def tr4647_q1_corrige():
    TRX["4647_q1"] = (8000 - 4000, 8000 - 3486, 8000 - 3000)
    return _boites("Où est la différence ?", ["4 000", "4 514", "5 000"], {1}, "3 486 est entre 3 000 et 4 000", sep="<")


def tr4648_q1_corrige():
    TRX["4648_q1"] = list(str(876).rjust(4))
    return _aligner("Aligner 876 par la droite", 7041, 876, "6 sous 1, 7 sous 4, 8 sous le 0")


def tr4648_q3_corrige():
    TRX["4648_q3"] = 876 + 6165
    return addition([876, 6165], True)


def tr4649_q3_corrige():
    TRX["4649_q3"] = 4818 + 2487
    return addition([4818, 2487], True)


def tr4651_q3_corrige():
    TRX["4651_q3"] = 775 - 100
    L = [n(2.6, 1.4, "Encore 100 m de parcourus", B, 12)]
    for k, (v, c) in enumerate([("775 m", B), ("100 m", B), ("675 m", G)]):
        L += [rect(k * 2.0, 0, 1.4, .65, c), n(k * 2.0 + .7, .325, v, c, 14)]
    L += [n(1.7, .325, "$-$", B, 16), n(3.7, .325, "=", B, 16), n(2.6, -.6, "Il reste 675 m", G, 13)]
    return pic(L)


def tr4652_q3_corrige():
    TRX["4652_q3"] = (2324 + 1678, 3324 - 2324)
    return addition([2324, 1678], True)


NOUVELLES = ("cours_tr_termes", "cours_tr_complement", "cours_tr_controle", "cours_tr_estimer", "cours_tr_milliers",
             "cours_tr_aligner", "tr4644_q2_corrige", "tr4645_q1_corrige", "tr4645_q3_corrige", "tr4647_q1_corrige",
             "tr4648_q1_corrige", "tr4648_q3_corrige", "tr4649_q3_corrige", "tr4651_q3_corrige", "tr4652_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
