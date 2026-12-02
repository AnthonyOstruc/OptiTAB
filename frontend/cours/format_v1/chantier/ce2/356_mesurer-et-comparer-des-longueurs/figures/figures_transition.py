# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (pic(), n(), rect(), q(), math(),
val(), B, G du chapitre). Chaque calcul ou comparaison de longueurs est écrit dans un seul bloc $…$ avec ses unités
(\text{mm}, \text{cm}…), que verif_356_origine recalcule en millimètres ; les valeurs sont recalculées ici (TRX) et
recontrôlées dans verif_transition_356.py."""
import re as _re

TRX = {}
MM = {"mm": 1, "cm": 10, "dm": 100, "m": 1000, "km": 1000000}


def _vis(t):
    t = _re.sub(r"\\text\{(\w+)\}", r" \1", t).replace(r"\,", "")
    if "$" in t:
        t = _re.sub(r"\s*([<>=+-])\s*", r" \1 ", t.replace("$", ""))
    return t


def _rangees(titre, rows, notes=(), h=.8):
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
        L.append(n(maxw / 2, cur - .3, t, G, 15))
        cur -= .8
    return pic(L)


def _b(t, c=B):
    return ("b", t, c)


def _o(t, c=B):
    return ("o", t, c)


def _lg(a, u):
    return a * MM[u]


def _op(a, ua, op, b, ub, r, ur):
    """« a ua op b ub = r ur », vérifié en millimètres."""
    x, y, z = _lg(a, ua), _lg(b, ub), _lg(r, ur)
    assert (x + y if op == "+" else x - y) == z, (a, op, b, r)
    return math(q(a, ua), op, q(b, ub), "=", q(r, ur))


def _eg(a, ua, b, ub):
    assert _lg(a, ua) == _lg(b, ub), (a, ua, b, ub)
    return math(q(a, ua), "=", q(b, ub))


def _cmp(a, ua, b, ub):
    x, y = _lg(a, ua), _lg(b, ub)
    s = ">" if x > y else "<" if x < y else "="
    return math(q(a, ua), s, q(b, ub))


# ================================================================== CORRIGÉS
def tr4815_q1_corrige():
    TRX["4815_q1"] = 63 - 10
    return _rangees("La longueur du segment A", [[_b(_op(63, "mm", "-", 10, "mm", 53, "mm"), G)]], ["Arrivée moins départ"])


def tr4815_q3_corrige():
    TRX["4815_q3"] = 72 - 53
    return _rangees("Comparer A et B", [[_b(_cmp(72, "mm", 53, "mm"))], [_b(_op(72, "mm", "-", 53, "mm", 19, "mm"), G)]])


def tr4816_q1_corrige():
    TRX["4816_q1"] = 6 * 10
    return _rangees("Des centimètres aux millimètres", [[_b(_eg(1, "cm", 10, "mm"))], [_b(_eg(6, "cm", 60, "mm"), G)]], ["6 fois 10 millimètres"])


def tr4816_q2_corrige():
    TRX["4816_q2"] = 3 * 10
    return _rangees("Des décimètres aux centimètres", [[_b(_eg(1, "dm", 10, "cm"))], [_b(_eg(3, "dm", 30, "cm"), G)]], ["3 fois 10 centimètres"])


def tr4817_q1_corrige():
    TRX["4817_q1"] = 7 * 1000
    return _rangees("Le premier trajet en mètres", [[_b(_eg(1, "km", 1000, "m"))], [_b(_eg(7, "km", 7000, "m"), G)]])


def tr4817_q3_corrige():
    TRX["4817_q3"] = 7000 - 3250
    return _rangees("L'écart entre les trajets", [[_b(_cmp(7000, "m", 3250, "m"))], [_b(_op(7000, "m", "-", 3250, "m", 3750, "m"), G)]])


def tr4818_q1_corrige():
    TRX["4818_q1"] = (200 // 100, 48)
    return _rangees("Former des mètres", [[_b(math("248=200+48"))], [_b(_eg(200, "cm", 2, "m"), G)]], ["2 m et 48 cm"])


def tr4819_q1_corrige():
    TRX["4819_q1"] = 80 + 5
    return _rangees("Comparer en millimètres", [[_b(_op(8, "cm", "+", 5, "mm", 85, "mm"))], [_b(_cmp(85, "mm", 84, "mm"), G)]])


def tr4819_q2_corrige():
    TRX["4819_q2"] = 2 * 100
    return _rangees("Comparer en centimètres", [[_b(_eg(2, "m", 200, "cm"))], [_b(_cmp(200, "cm", 195, "cm"), G)]])


def tr4820_q1_corrige():
    TRX["4820_q1"] = 50 + 7
    return _rangees("La longueur de A", [[_b(_eg(5, "cm", 50, "mm"))], [_b(_op(5, "cm", "+", 7, "mm", 57, "mm"), G)]])


def tr4820_q3_corrige():
    TRX["4820_q3"] = 68 - 57
    return _rangees("L'écart entre B et A", [[_b(_op(68, "mm", "-", 57, "mm", 11, "mm"), G)]], ["B est le plus long"])


def tr4821_q3_corrige():
    TRX["4821_q3"] = 35 + 28 + 37
    assert _lg(35, "cm") + _lg(28, "cm") + _lg(37, "cm") == _lg(1, "m")
    return _rangees("Retrouver le ruban entier", [[_b(math(q(35, "cm"), "+", q(28, "cm"), "+", q(37, "cm"), "=", q(100, "cm")), G)]],
                    ["On retrouve 1 m"])


def tr4822_q1_corrige():
    TRX["4822_q1"] = "2 mm"
    return _rangees("L'épaisseur d'une pièce", [[_b(val(2, "mm"), G), _o("une pièce est très mince", G)], [_b(val(2, "cm")), _o("bien trop épais")],
                                                 [_b(val(2, "m")), _o("beaucoup trop grand")]])


def tr4823_q1_corrige():
    TRX["4823_q1"] = ("cm", "mm")
    return _rangees("Deux unités différentes", [[_b(val(5, "cm")), _o("des centimètres")], [_b(val(4, "mm")), _o("des millimètres")]],
                    ["On n'ajoute pas 5 et 4 directement"])


def tr4823_q2_corrige():
    TRX["4823_q2"] = 50 + 4
    return _rangees("Tout en millimètres", [[_b(_eg(5, "cm", 50, "mm"))], [_b(_op(50, "mm", "+", 4, "mm", 54, "mm"), G)]])


NOUVELLES = ("tr4815_q1_corrige", "tr4815_q3_corrige", "tr4816_q1_corrige", "tr4816_q2_corrige", "tr4817_q1_corrige",
             "tr4817_q3_corrige", "tr4818_q1_corrige", "tr4819_q1_corrige", "tr4819_q2_corrige", "tr4820_q1_corrige",
             "tr4820_q3_corrige", "tr4821_q3_corrige", "tr4822_q1_corrige", "tr4823_q1_corrige", "tr4823_q2_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
