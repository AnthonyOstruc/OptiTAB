# -*- coding: utf-8 -*-
"""Modèles chimiques de la notion 440 (force des acides et des bases).

Source unique des données : énoncés, figures (figures.py) et contrôles (verif_440.py).
- pH d'un mélange : électroneutralité exacte avec l'autoprotolyse de l'eau (Ke = 1,0e-14) ;
- fractions des espèces d'un couple (ou d'un acide α-aminé) en fonction du pH.
"""
from math import log10

KE = 1.0e-14

PKA_ETHANOIQUE = 4.8
PKA_HCLO = 7.5        # exercice 6 (piscine)
PKA_LACTIQUE = 3.9    # exercice 10 (Python)
PKA_NH4 = 9.2         # exercices 3 et 7
GLY = (2.3, 9.6)      # glycine, exercice 12

# exercice 7 : titrage de l'ammoniac par l'acide chlorhydrique
E7 = dict(vb=10.0, cb=0.10, ca=0.10)
INDICATEURS = [  # nom, pKa, couleur acide, couleur basique
    ("hélianthine", 3.7, "rouge", "jaune"),
    ("rouge de méthyle", 5.1, "rouge", "jaune"),
    ("bleu de bromothymol", 7.1, "jaune", "bleu"),
    ("phénolphtaléine", 9.4, "incolore", "rose"),
]


def _h_solution(bilan):
    bas, haut = -15.0, 1.0
    for _ in range(120):
        m = (bas + haut) / 2
        if bilan(10 ** m) > 0:
            haut = m
        else:
            bas = m
    return 10 ** ((bas + haut) / 2)


def h_melange(cations_forts=0.0, anions_forts=0.0, acides_faibles=(), bases_faibles=()):
    """[H3O+] d'un mélange : h + cat + sum[BH+] = Ke/h + an + sum[A-]."""
    def bilan(h):
        s = h + cations_forts - KE / h - anions_forts
        for c, ka in bases_faibles:
            s += c * h / (h + ka)
        for c, ka in acides_faibles:
            s -= c * ka / (ka + h)
        return s
    return _h_solution(bilan)


def ph(h):
    return -log10(h)


def ph_ammoniac_par_acide(v):
    vt = E7["vb"] + v
    cl = E7["ca"] * v / vt
    c = E7["cb"] * E7["vb"] / vt
    return ph(h_melange(anions_forts=cl, bases_faibles=[(c, 10 ** -PKA_NH4)]))


def frac_acide(p, pka):
    return 1 / (1 + 10 ** (p - pka))


def fractions_glycine(p):
    """Fractions (cation, amphion, anion) de la glycine au pH p."""
    h = 10 ** -p
    k1, k2 = 10 ** -GLY[0], 10 ** -GLY[1]
    d = h * h + k1 * h + k1 * k2
    return h * h / d, k1 * h / d, k1 * k2 / d


def serie(f, x0, x1, pas):
    n = int(round((x1 - x0) / pas))
    return [(x0 + i * pas, f(x0 + i * pas)) for i in range(n + 1)]
