# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (pic(), n(), rect(), line(),
frac(), fr(), B, G du chapitre). Les bandes ont toutes la même unité (6 cm de dessin) ; chaque comparaison dessinée
est écrite dans un seul bloc $…$ que verif_353_origine recalcule. Valeurs recalculées ici (TRX) avec Fraction et
recontrôlées dans verif_transition_353.py."""
import re as _re
from fractions import Fraction as _Q

TRX = {}
FL = r"$\rightarrow$"
W = 6.0
_OPS = {"<": lambda a, b: a < b, ">": lambda a, b: a > b, "=": lambda a, b: a == b}


def _vis(t):
    t = _re.sub(r"\\dfrac\{(\w+)\}\{(\w+)\}", lambda m: "x" * max(len(m[1]), len(m[2])), t)
    return t.replace(FL, ">").replace("$", "")


def _rel(*items):
    """_rel((3, 8), '<', (3, 4)) : relation vérifiée, écrite dans un seul bloc mathématique."""
    vals = [_Q(*x) for x in items[0::2]]
    for k, op in enumerate(items[1::2]):
        assert _OPS[op](vals[k], vals[k + 1]), items
    s = frac(*items[0])
    for op, x in zip(items[1::2], items[2::2]):
        s += f" {op} " + frac(*x)
    return "$" + s + "$"


def _rangees(titre, rows, notes=(), h=.75):
    L, maxw, pas = [], 0, h + .45
    for i, row in enumerate(rows):
        y, x = -i * pas, 0
        for kind, t, c in row:
            w = len(_vis(t)) * .25 + .6 if kind == "b" else len(_vis(t)) * .25 + .55
            if kind == "b":
                L += [rect(x, y, w, h, c), n(x + w / 2, y + h / 2, t, c, 15)]
            else:
                L.append(n(x + w / 2, y + h / 2, t, c, 15))
            x += w + .2
        maxw = max(maxw, x)
    L.insert(0, n(maxw / 2, h + .75, titre, B, 16))
    cur = -(len(rows) - 1) * pas - .3
    for t in notes:
        hn = 1.1 if "dfrac" in t else .55
        L.append(n(maxw / 2, cur - hn / 2, t, G, 15))
        cur -= hn + .25
    return pic(L)


def _b(t, c=B):
    return ("b", t, c)


def _o(t, c=B):
    return ("o", t, c)


def _bandes(titre, rows, notes=()):
    """Bandes de même longueur W : (parts prises, parts, couleur, étiquette sous la bande, taille des groupes)."""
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


# ====================================================================== COURS
def cours_tr_cas():
    TRX["cours_tr_cas"] = 3
    return _rangees("Comparer deux fractions", [[_b("même dénominateur"), _o(FL), _b("les numérateurs", G)],
                                               [_b("même numérateur"), _o(FL), _b("la taille des parts", G)],
                                               [_b("sinon"), _o(FL), _b("recouper", G)]])


def cours_tr_recouper():
    TRX["cours_tr_recouper"] = (_Q(1, 4), _Q(3, 12), _Q(5, 12))
    return _bandes("Recouper les quarts en douzièmes", [(1, 4, B, fr(1, 4), 0), (3, 12, G, "chaque quart en 3 : " + fr(3, 12), 3),
                                                        (5, 12, B, fr(5, 12), 0)], [_rel((1, 4), "=", (3, 12), "<", (5, 12))])


def cours_tr_graduation():
    TRX["cours_tr_graduation"] = (_Q(1, 3), _Q(2, 3))
    L = [n(W / 2, 1.6, "Plus à droite, plus grand", B, 16), line(0, 0, W, 0), n(0, -.55, "0", B, 15), n(W, -.55, "1", B, 15)]
    for k in range(4):
        L.append(line(k * W / 3, -.14, k * W / 3, .14))
    for a in (1, 2):
        x = W * a / 3
        L += [rf"\fill[{G}] ({x:.6f},0) circle (.08);", n(x, .75, fr(a, 3), G, 15)]
    L.append(n(W / 2, -1.5, _rel((1, 3), "<", (2, 3)), G, 16))
    return pic(L)


def cours_tr_signes():
    TRX["cours_tr_signes"] = ("<", ">", "=")
    return _rangees("Trois signes", [[_b("$<$"), _o("est plus petit que", G)], [_b("$>$"), _o("est plus grand que", G)],
                                     [_b("$=$"), _o("est égal à", G)]])


# ================================================================== CORRIGÉS
def tr4788_q1_corrige():
    TRX["4788_q1"] = _Q(1, 8) < _Q(1, 4)
    return _bandes("Une seule part", [(1, 4, B, "un quart", 0), (1, 8, G, "un huitième : plus petit", 0)])


def tr4788_q2_corrige():
    TRX["4788_q2"] = _Q(3, 8) < _Q(3, 4)
    return _rangees("Trois parts de chaque", [[_b("3 petites parts"), _o("contre"), _b("3 grandes parts")]], [_rel((3, 8), "<", (3, 4))])


def tr4789_q1_corrige():
    TRX["4789_q1"] = _Q(5, 12) < _Q(8, 12)
    return _rangees("Des parts de même taille", [[_b("5 douzièmes"), _o("contre"), _b("8 douzièmes")]], [_rel((5, 12), "<", (8, 12))])


def tr4790_q1_corrige():
    TRX["4790_q1"] = _Q(2, 3) > _Q(2, 9)
    return _bandes("Regarder une seule part", [(1, 3, B, "un tiers", 0), (1, 9, G, "un neuvième : plus petit", 0)], [_rel((2, 3), ">", (2, 9))])


def tr4790_q2_corrige():
    TRX["4790_q2"] = _Q(5, 8) > _Q(5, 12)
    return _bandes("Même méthode", [(1, 8, B, "un huitième", 0), (1, 12, G, "un douzième : plus petit", 0)], [_rel((5, 8), ">", (5, 12))])


def tr4791_q1_corrige():
    TRX["4791_q1"] = 5 * 2
    return _bandes("Des cinquièmes aux dixièmes", [(0, 5, B, "5 cinquièmes", 0), (0, 10, G, "chaque cinquième en 2 : 10 dixièmes", 2)])


def tr4791_q3_corrige():
    TRX["4791_q3"] = (_Q(5, 10) == _Q(1, 2), _Q(4, 10) < _Q(1, 2))
    return _bandes("Atteindre la moitié ?", [(5, 10, G, "cinq dixièmes : la moitié", 5), (4, 10, B, "quatre dixièmes : avant la moitié", 5)],
                   [_rel((4, 10), "<", (5, 10))])


def tr4792_q1_corrige():
    TRX["4792_q1"] = (_Q(1, 2) == _Q(6, 12), _Q(2, 3) == _Q(8, 12))
    return _rangees("En douzièmes", [[_b(_rel((1, 2), "=", (6, 12)), G)], [_b(_rel((2, 3), "=", (8, 12)), G)]], ["2 × 4 = 8"], h=1.15)


def tr4793_q3_corrige():
    TRX["4793_q3"] = [_Q(4, 4), _Q(3, 4), _Q(2, 4), _Q(1, 4)]
    return _rangees("Ordre décroissant", [[_b(_rel((4, 4), ">", (3, 4), ">", (2, 4), ">", (1, 4)), G)]], ["On lit de droite à gauche"], h=1.15)


def tr4794_q1_corrige():
    TRX["4794_q1"] = _Q(1, 3) == _Q(2, 6)
    return _bandes("Le tiers de Sami en sixièmes", [(1, 3, B, "un tiers", 0), (2, 6, G, "chaque tiers en 2 : deux sixièmes", 2)], [_rel((1, 3), "=", (2, 6))])


def tr4794_q3_corrige():
    TRX["4794_q3"] = _Q(1, 3) == 2 * _Q(1, 6)
    return _rangees("La taille des morceaux", [[_b("Lina : 2 morceaux"), _o("des sixièmes")], [_b("Sami : 1 morceau", G), _o("2 fois plus grand", G)]])


def tr4795_q1_corrige():
    TRX["4795_q1"] = _Q(3, 5) == _Q(6, 10)
    return _bandes("Trois cinquièmes en dixièmes", [(3, 5, B, fr(3, 5), 0), (6, 10, G, "chaque cinquième en 2 : six dixièmes", 2)], ["3 × 2 = 6"])


def tr4795_q3_corrige():
    TRX["4795_q3"] = (1 - _Q(6, 10), 1 - _Q(7, 10))
    return _bandes("Compter le blanc", [(6, 10, B, "4 dixièmes blancs", 0), (7, 10, B, "3 dixièmes blancs", 0)], [_rel((4, 10), ">", (3, 10))])


def tr4796_q2_corrige():
    TRX["4796_q2"] = _Q(4, 6) == _Q(8, 12)
    return _bandes("Quatre sixièmes en douzièmes", [(4, 6, B, fr(4, 6), 0), (8, 12, G, "chaque sixième en 2 : huit douzièmes", 2)], ["4 × 2 = 8"])


NOUVELLES = ("cours_tr_cas", "cours_tr_recouper", "cours_tr_graduation", "cours_tr_signes",
             "tr4788_q1_corrige", "tr4788_q2_corrige", "tr4789_q1_corrige", "tr4790_q1_corrige", "tr4790_q2_corrige",
             "tr4791_q1_corrige", "tr4791_q3_corrige", "tr4792_q1_corrige", "tr4793_q3_corrige", "tr4794_q1_corrige",
             "tr4794_q3_corrige", "tr4795_q1_corrige", "tr4795_q3_corrige", "tr4796_q2_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
