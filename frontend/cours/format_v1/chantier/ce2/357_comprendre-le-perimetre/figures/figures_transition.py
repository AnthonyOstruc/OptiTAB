# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (pic(), n(), line(), val(),
formula(), B, G du chapitre). Formes dessinées à l'échelle (côtés proportionnels, triangle constructible vérifié),
cotes hors des traits ; les égalités en formule portent leurs unités (\text{ cm}) et sont recalculées par
verif_357_origine. Valeurs recalculées ici (TRX) et recontrôlées dans verif_transition_357.py."""
import math as _m
import re as _re

TRX = {}
FL = r"$\rightarrow$"


def _vis(t):
    t = _re.sub(r"\\text\{\s*(\w+)\s*\}", r" \1", t)
    return t.replace(FL, ">").replace("$", "").replace("=", " = ")


def _rangees(titre, rows, notes=(), h=.8):
    L, maxw, pas = [], 0, h + .45
    for i, row in enumerate(rows):
        y, x = -i * pas, 0
        for kind, t, c in row:
            w = len(_vis(t)) * .25 + .6 if kind == "b" else len(_vis(t)) * .25 + .55
            if kind == "b":
                L += [rf"\draw[{c},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x + w:.6f},{y + h:.6f});", n(x + w / 2, y + h / 2, t, c, 15)]
            else:
                L.append(n(x + w / 2, y + h / 2, t, c, 15))
            x += w + .2
        maxw = max(maxw, x)
    L.insert(0, n(maxw / 2, h + .75, titre, B, 16))
    cur = -(len(rows) - 1) * pas - .3
    for t in notes:
        L.append(n(maxw / 2, cur - .3, t, G, 15))
        cur -= .8
    return pic(L)


def _b(t, c=B):
    return ("b", t, c)


def _o(t, c=B):
    return ("o", t, c)


def _rect(titre, a, b, unite="cm", w=4.6, x0=0.0, opposes=True, bas=None, L=None):
    """Rectangle (ou carré) à l'échelle : a horizontal, b vertical ; cotes connues en bleu, opposées en vert."""
    h = w * b / a
    own = L is None
    L = [] if own else L
    L += [line(x0, 0, x0 + w, 0, B, "line width=1.4pt"), line(x0 + w, 0, x0 + w, h, B, "line width=1.4pt"),
          line(x0 + w, h, x0, h, B, "line width=1.4pt"), line(x0, h, x0, 0, B, "line width=1.4pt")]
    L += [n(x0 + w / 2, -.45, val(a, unite), B, 15), n(x0 + w + .85, h / 2, val(b, unite), B, 15)]
    if opposes:
        L += [n(x0 + w / 2, h + .45, val(a, unite), G, 15), n(x0 - .85, h / 2, val(b, unite), G, 15)]
    if bas:
        L.append(n(x0 + w / 2, -1.25, bas, G, 16))
    if own:
        L.insert(0, n(x0 + w / 2, h + 1.25, titre, B, 16))
        return pic(L)
    return h


# ====================================================================== COURS
def cours_tr_carre():
    TRX["cours_tr_carre"] = 4 * 8
    return _rect("Un carré de 8 cm", 8, 8, w=3.4, bas="Périmètre : 32 cm")


def cours_tr_triangle():
    a, b, c = 8, 6, 7                     # base AB = 8, AC = 6, BC = 7
    assert a < b + c and b < a + c and c < a + b
    x = (b * b + a * a - c * c) / (2 * a)
    y = _m.sqrt(b * b - x * x)
    s = .6
    A, Bp, C = (0, 0), (a * s, 0), (x * s, y * s)
    assert abs(_m.dist(A, C) / s - b) < 1e-9 and abs(_m.dist(Bp, C) / s - c) < 1e-9
    TRX["cours_tr_triangle"] = a + b + c
    L = [n(a * s / 2, y * s + .8, "Un tour de triangle", B, 16)]
    for P, Q in ((A, Bp), (Bp, C), (C, A)):
        L.append(line(*P, *Q, B, "line width=1.4pt"))
    L += [n(a * s / 2, -.45, val(8), B, 15), n((x * s + a * s) / 2 + .75, y * s / 2, val(7), B, 15),
          n(x * s / 2 - .75, y * s / 2, val(6), B, 15), n(a * s / 2, -1.25, "8 + 7 + 6 = 21 : un tour de 21 cm", G, 16)]
    return pic(L)


def cours_tr_meme():
    TRX["cours_tr_meme"] = (2 * (9 + 3), 4 * 6)
    L = [n(4.2, 3.2, "Même périmètre, formes différentes", B, 16)]
    _rect("", 9, 3, w=4.5, x0=0, opposes=False, bas="24 cm", L=L)
    _rect("", 6, 6, w=2.0, x0=6.2, opposes=False, bas="24 cm", L=L)
    return pic(L)


def cours_tr_compas():
    TRX["cours_tr_compas"] = 3
    return _rangees("Reporter les côtés au compas", [[_b("côté 1"), _o("+"), _b("côté 2"), _o("+"), _b("côté 3")], [_o(FL), _b("tour complet", G)]],
                    ["Bout à bout, sans trou ni chevauchement"])


def cours_tr_oubli():
    TRX["cours_tr_oubli"] = (9 + 4, 9 + 4 + 9 + 4)
    return _rangees("Ne pas oublier de côtés", [[_b("9 + 4 = 13"), _o("deux côtés seulement")], [_b("9 + 4 + 9 + 4 = 26", G), _o("le tour complet", G)]])


def cours_tr_depart():
    TRX["cours_tr_depart"] = (9 + 4 + 9 + 4, 4 + 9 + 4 + 9)
    return _rangees("Le départ ne change rien", [[_b("9 + 4 + 9 + 4 = 26")], [_b("4 + 9 + 4 + 9 = 26", G)]], ["Un rectangle de 9 cm sur 4 cm"])


def cours_tr_terrain():
    TRX["cours_tr_terrain"] = 2 * (15 + 10)
    return _rect("Un terrain de jeu", 15, 10, unite="m", w=4.2, bas="Périmètre : 50 m")


# ================================================================== CORRIGÉS
def tr4824_q1_corrige():
    TRX["4824_q1"] = (6, 3)
    return _rect("Côtés opposés égaux", 6, 3, w=4.6)


def tr4825_q1_corrige():
    TRX["4825_q1"] = (4, 5, 6)
    return _rangees("Les trois côtés", [[_b(val(4)), _b(val(5)), _b(val(6))]], ["Chaque côté une fois"])


def tr4825_q3_corrige():
    TRX["4825_q3"] = 15 + 15
    return _rangees("Deux tours", [[_b("15 + 15 = 30", G), _o("cm pour deux tours", G)]])


def tr4826_q1_corrige():
    TRX["4826_q1"] = 7
    return _rect("Quatre côtés de 7 cm", 7, 7, w=3.0)


def tr4827_q3_corrige():
    TRX["4827_q3"] = "même périmètre"
    return _rangees("Comparer les reports", [[_b("arrivées au même niveau", G)], [_o(FL), _b("même périmètre", G)]], ["Formes différentes, contours égaux"])


def tr4828_q1_corrige():
    TRX["4828_q1"] = 8 * 10
    return _rangees("Tout en millimètres", [[_b(formula(r"8\text{ cm}=80\text{ mm}"), G)]], ["Deux côtés de 80 mm, deux de 25 mm"])


def tr4828_q3_corrige():
    TRX["4828_q3"] = 210 // 10
    return _rangees("Regrouper par dizaines", [[_b(formula(r"210\text{ mm}=21\text{ cm}"), G)]], ["21 groupes de 10 mm"])


def tr4829_q1_corrige():
    TRX["4829_q1"] = 6 + 4 + 6 + 4
    return _rangees("Le tour du rectangle", [[_b("6 + 4 + 6 + 4 = 20", G), _o("cm", G)]])


def tr4829_q3_corrige():
    TRX["4829_q3"] = (2 * (6 + 4), 4 * 5)
    return _rangees("Même contour, figures différentes", [[_b(val(20), G), _o("rectangle de 6 cm sur 4 cm")], [_b(val(20), G), _o("carré de 5 cm")]])


def tr4830_q1_corrige():
    TRX["4830_q1"] = 12 + 8 + 12 + 8
    return _rangees("Le contour entier", [[_b("12 + 8 + 12 + 8 = 40", G), _o("m", G)]])


def tr4830_q3_corrige():
    TRX["4830_q3"] = 38 + 2
    return _rangees("Clôture et ouverture", [[_b("38 + 2 = 40", G), _o("m : tout le contour", G)]])


def tr4831_q1_corrige():
    TRX["4831_q1"] = 4 + 4 + 4 + 4
    return _rangees("Le carré", [[_b("4 + 4 + 4 + 4 = 16", G), _o("cm", G)]], ["Côté du carré : 4 cm"])


def tr4831_q2_corrige():
    TRX["4831_q2"] = 5 + 3 + 5 + 3
    return _rangees("Un rectangle", [[_b("5 + 3 + 5 + 3 = 16", G), _o("cm", G)]], ["Longueur et largeur différentes"])


def tr4832_q1_corrige():
    TRX["4832_q1"] = 5 + 2
    return _rangees("Le tour de Noé", [[_b("5 + 2 = 7"), _o("deux côtés seulement")], [_b("il manque 5 cm et 2 cm", G)]])


def tr4832_q3_corrige():
    TRX["4832_q3"] = (5 + 2 + 5 + 2, 2 + 5 + 2 + 5)
    return _rangees("Changer de départ", [[_b("5 + 2 + 5 + 2 = 14")], [_b("2 + 5 + 2 + 5 = 14", G)]], ["Le même tour complet"])


NOUVELLES = ("cours_tr_carre", "cours_tr_triangle", "cours_tr_meme", "cours_tr_compas", "cours_tr_oubli", "cours_tr_depart",
             "cours_tr_terrain", "tr4824_q1_corrige", "tr4825_q1_corrige", "tr4825_q3_corrige", "tr4826_q1_corrige",
             "tr4827_q3_corrige", "tr4828_q1_corrige", "tr4828_q3_corrige", "tr4829_q1_corrige", "tr4829_q3_corrige",
             "tr4830_q1_corrige", "tr4830_q3_corrige", "tr4831_q1_corrige", "tr4831_q2_corrige", "tr4832_q1_corrige",
             "tr4832_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
