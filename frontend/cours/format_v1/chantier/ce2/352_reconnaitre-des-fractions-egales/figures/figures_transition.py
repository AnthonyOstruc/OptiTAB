# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (pic(), n(), rect(), line(),
fr(), B, G du chapitre). Les bandes ont toutes la même unité (6 cm de dessin) ; les égalités dessinées n'utilisent
que des fractions de dénominateur au plus 12 et des entiers, comme l'exige verif_352_origine. Les fractions sont
recalculées avec fractions.Fraction (TRX) et recontrôlées dans verif_transition_352.py."""
import re as _re
from fractions import Fraction as _Q

TRX = {}
FL = r"$\rightarrow$"
W = 6.0


def _vis(t):
    t = _re.sub(r"\$\\dfrac\{(\w+)\}\{(\w+)\}\$", lambda m: "x" * max(len(m[1]), len(m[2])), t)
    return t.replace(FL, ">")


def _rangees(titre, rows, notes=(), h=.75):
    """Rangées de cases ('b', texte, couleur) et de mots ('o', texte, couleur), lues de gauche à droite."""
    L, maxw, pas = [], 0, h + .45
    for i, row in enumerate(rows):
        y, x = -i * pas, 0
        for kind, t, c in row:
            w = len(_vis(t)) * .22 + .6 if kind == "b" else len(_vis(t)) * .235 + .55
            if kind == "b":
                L += [rect(x, y, w, h, c), n(x + w / 2, y + h / 2, t, c, 15)]
            else:
                L.append(n(x + w / 2, y + h / 2, t, c, 15))
            x += w + .2
        maxw = max(maxw, x)
    L.insert(0, n(maxw / 2, h + .75, titre, B, 16))
    for k, t in enumerate(notes):
        L.append(n(maxw / 2, -len(rows) * pas + h - .1 - k * .8, t, G, 15))
    return pic(L)


def _b(t, c=B):
    return ("b", t, c)


def _o(t, c=B):
    return ("o", t, c)


def _bandes(titre, rows, notes=()):
    """Bandes de même longueur W : (parts prises, parts, couleur, étiquette sous la bande, taille des groupes).
    Placement vertical selon la hauteur réelle des textes (une fraction est deux fois plus haute qu'une ligne)."""
    L = [n(W / 2, .75, titre, B, 16)]
    haut = lambda t: 1.1 if "dfrac" in t else .55
    cur = 0
    for a, d, col, label, groupe in rows:
        y = cur - .7
        for k in range(d):
            L.append(rect(k * W / d, y, W / d, .7, col, k < a))
        if groupe:
            for g in range(groupe, d, groupe):
                L.append(line(g * W / d, y - .06, g * W / d, y + .76, col, "line width=2.4pt"))
        h = haut(label)
        L.append(n(W / 2, y - .2 - h / 2, label, col, 15))
        cur = y - .2 - h - .45
    for t in notes:
        h = haut(t)
        L.append(n(W / 2, cur + .2 - h / 2, t, G, 16))
        cur -= h + .25
    return pic(L)


def _eg(a, d, b, e):
    assert _Q(a, d) == _Q(b, e)
    return fr(a, d) + " = " + fr(b, e)


# ====================================================================== COURS
def cours_tr_recouper():
    TRX["cours_tr_recouper"] = (_Q(1, 5), _Q(2, 10))
    return _bandes("Chaque cinquième coupé en deux", [(1, 5, B, "un cinquième", 0), (2, 10, G, "deux dixièmes", 2)], [_eg(1, 5, 2, 10)])


def cours_tr_regrouper():
    TRX["cours_tr_regrouper"] = (_Q(10, 12), _Q(5, 6))
    return _bandes("Regrouper les douzièmes par deux", [(10, 12, G, "6 groupes, dont 5 coloriés", 2)], [_eg(10, 12, 5, 6)])


def cours_tr_methode():
    TRX["cours_tr_methode"] = 3
    return _rangees("Vérifier une égalité", [[_b("1. même unité")], [_b("2. recouper ou regrouper")], [_b("3. même longueur coloriée", G)]])


def cours_tr_comparer():
    TRX["cours_tr_comparer"] = (_Q(3, 5), _Q(3, 10))
    assert _Q(3, 10) < _Q(3, 5)
    return _bandes("Même numérateur, parts différentes", [(3, 5, B, fr(3, 5), 0), (3, 10, B, fr(3, 10), 0)],
                   ["Un dixième est plus petit qu'un cinquième"])


# ================================================================== CORRIGÉS
def tr4779_q1_corrige():
    TRX["4779_q1"] = (_Q(1, 2), _Q(5, 10))
    return _rangees("Compter les parts", [[_b("1 part sur 2"), _o(FL), _b(fr(1, 2), G)], [_b("5 parts sur 10"), _o(FL), _b(fr(5, 10), G)]], h=1.15)


def tr4779_q2_corrige():
    TRX["4779_q2"] = 2 * 5
    return _bandes("Chaque moitié en 5 parts", [(5, 10, G, "une moitié : 5 dixièmes", 5)], ["2 × 5 = 10 parts"])


def tr4780_q1_corrige():
    TRX["4780_q1"] = (2, 2 * 2, 4 * 2)
    return _bandes("Un pli de plus, deux fois plus de parts", [(0, 2, G, "2 parts", 0), (0, 4, G, "2 × 2 = 4 parts", 0), (0, 8, G, "4 × 2 = 8 parts", 0)])


def tr4780_q3_corrige():
    TRX["4780_q3"] = (_Q(3, 8), _Q(4, 8))
    return _bandes("Trois huitièmes ou quatre ?", [(3, 8, B, "Noé : " + fr(3, 8), 0), (4, 8, G, "la moitié : " + fr(4, 8), 0)], ["Il manque un huitième"])


def tr4781_q1_corrige():
    TRX["4781_q1"] = (_Q(1, 4), _Q(3, 12))
    return _bandes("Chaque quart coupé en trois", [(3, 12, G, "un quart : 3 douzièmes", 3)], ["4 × 3 = 12 parts"])


def tr4781_q2_corrige():
    TRX["4781_q2"] = (_Q(2, 3), _Q(6, 9))
    return _bandes("Chaque tiers coupé en trois", [(6, 9, G, "deux tiers : 6 neuvièmes", 3)], ["3 × 3 = 9 parts"])


def tr4782_q3_corrige():
    TRX["4782_q3"] = _Q(6, 12)
    return _bandes("Une moitié en douzièmes", [(6, 12, G, fr(6, 12), 6)], ["2 × 6 = 12 parts"])


def tr4783_q2_corrige():
    TRX["4783_q2"] = (_Q(3, 5), _Q(6, 10))
    return _bandes("Compter les parts blanches", [(2, 5, B, "3 parts blanches sur 5", 0), (4, 10, B, "6 parts blanches sur 10", 2)], [_eg(3, 5, 6, 10)])


def tr4784_q1_corrige():
    TRX["4784_q1"] = (12 // 4, 8 // 4)
    return _bandes("Regrouper par quatre", [(8, 12, G, "3 groupes, dont 2 coloriés", 4)], ["3 × 4 = 12", "2 × 4 = 8"])


def tr4784_q2_corrige():
    TRX["4784_q2"] = (_Q(8, 12), _Q(2, 3))
    return _rangees("Lire des tiers", [[_b(fr(8, 12)), _o(FL), _b("3 groupes de 4"), _o(FL), _b(fr(2, 3), G)]], h=1.15)


def tr4785_q1_corrige():
    TRX["4785_q1"] = (_Q(1, 2), _Q(1, 2))
    return _rangees("Une part sur deux", [[_b("A : 1 part sur 2"), _o(FL), _b(fr(1, 2), G)], [_b("B : 1 part sur 2"), _o(FL), _b(fr(1, 2), G)]], h=1.15)


def tr4786_q1_corrige():
    TRX["4786_q1"] = (_Q(5, 5), _Q(9, 9), _Q(12, 12))
    return _rangees("Toutes les parts", [[_b("5 sur 5"), _o(FL), _b(fr(5, 5), G)], [_b("9 sur 9"), _o(FL), _b(fr(9, 9), G)],
                                         [_b("12 sur 12"), _o(FL), _b(fr(12, 12), G)]], h=1.15)


def tr4786_q3_corrige():
    TRX["4786_q3"] = _Q(8, 8)
    return _bandes("Toute la bande en huitièmes", [(8, 8, G, "8 parts prises sur 8", 0)], [fr(8, 8) + " = 1"])


def tr4787_q3_corrige():
    TRX["4787_q3"] = (_Q(3, 4), _Q(6, 8))
    return _bandes("Chaque quart coupé en deux", [(6, 8, G, "trois quarts : 6 huitièmes", 2)], ["4 × 2 = 8", "3 × 2 = 6"])


NOUVELLES = ("cours_tr_recouper", "cours_tr_regrouper", "cours_tr_methode", "cours_tr_comparer",
             "tr4779_q1_corrige", "tr4779_q2_corrige", "tr4780_q1_corrige", "tr4780_q3_corrige", "tr4781_q1_corrige",
             "tr4781_q2_corrige", "tr4782_q3_corrige", "tr4783_q2_corrige", "tr4784_q1_corrige", "tr4784_q2_corrige",
             "tr4785_q1_corrige", "tr4786_q1_corrige", "tr4786_q3_corrige", "tr4787_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
