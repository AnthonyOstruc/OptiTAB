# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (clock(), n(), pic(), B, G du
chapitre). Les cadrans ajoutés sont dessinés par clock() SANS passer par group()/add() : ils n'entrent pas dans SPECS,
dont verif_362_origine compte exactement 57 cadrans. Calculs écrits dans un seul bloc $…$ recalculé ; valeurs
recalculées ici (TRX) et recontrôlées dans verif_transition_362.py."""
import re as _re

TRX = {}
FL = r"$\rightarrow$"


def _vis(t):
    t = t.replace(r"\times", "x").replace(FL, ">")
    if "$" in t:
        t = _re.sub(r"\s*([<>=+-])\s*", r" \1 ", t.replace("$", ""))
    return t


def _rect(x, y, w, h, c):
    return rf"\draw[{c},line width=.8pt] ({x:.5f},{y:.5f}) rectangle ({x + w:.5f},{y + h:.5f});"


def _rangees(titre, rows, notes=(), h=.8):
    L, maxw, pas = [], 0, h + .45
    for i, row in enumerate(rows):
        y, x = -i * pas, 0
        for kind, t, c in row:
            w = len(_vis(t)) * .25 + .6 if kind == "b" else len(_vis(t)) * .25 + .55
            if kind == "b":
                L += [_rect(x, y, w, h, c), n(x + w / 2, y + h / 2, t, c, 15)]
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


def _m(expr):
    py = expr.replace(r"\times", "*")
    parts = _re.split(r"(<|>|=)", py)
    for j in range(1, len(parts), 2):
        a, b = eval(parts[j - 1]), eval(parts[j + 1])
        assert {"<": a < b, ">": a > b, "=": a == b}[parts[j]], expr
    return "$" + expr + "$"


def _horloges(titre, cadrans):
    """cadrans : liste de (h, m, légende, options) dessinés côte à côte par clock() (hors SPECS)."""
    L = [n(3.6, 4.4, titre, B, 17)]
    for j, (h, m, legende, opt) in enumerate(cadrans):
        cx, cy = 3.6, -10.0 * j
        L += clock(cx, cy, h, m, **opt)
        if legende:
            L.append(n(cx, cy - 4.2, legende, G, 21))
    return pic(L)


# ====================================================================== COURS
def cours_tr_lire():
    TRX["cours_tr_lire"] = (9, 25, 5 * 5)
    return _horloges("Lire les deux aiguilles", [(9, 25, "9 h 25", dict(corr=True))])


def cours_tr_graduations():
    TRX["cours_tr_graduations"] = 7 * 5 + 3
    return _horloges("Compter les minutes", [(0, 38, "7 × 5 = 35, puis 3 : 38 min", dict(corr=True, minute_only=True, highlight=True))])


def cours_tr_petite():
    TRX["cours_tr_petite"] = ((3, 10), (3, 50))
    return _horloges("La petite aiguille avance", [(3, 10, "3 h 10 : près du 3", dict(corr=True)), (3, 50, "3 h 50 : près du 4", dict(corr=True))])


def cours_tr_demie():
    TRX["cours_tr_demie"] = (10, 30)
    return _horloges("Dix heures et demie", [(10, 30, "10 h 30", dict(corr=True))])


def cours_tr_digital():
    TRX["cours_tr_digital"] = "17:26"
    return _rangees("Un affichage digital", [[_b("17 h 26"), _o(FL), _b("17:26", G)]], ["17 : les heures ; 26 : les minutes"])


def cours_tr_ajouter12():
    TRX["cours_tr_ajouter12"] = (5 + 12, 10 + 12)
    return _rangees("Après midi, on ajoute 12", [[_b("5 h de l'après-midi"), _o(FL), _b("17 h", G)], [_b("10 h du soir"), _o(FL), _b("22 h", G)]])


# ================================================================== CORRIGÉS
def tr4869_q1_corrige():
    TRX["4869_q1"] = 4 * 5
    return _rangees("Lire l'horloge A", [[_b(_m(r"4\times5=20"), G), _o("minutes", G)]], ["Petite aiguille entre 8 et 9 : 8 h 20"])


def tr4870_q1_corrige():
    TRX["4870_q1"] = 8 * 5 + 2
    return _rangees("Compter après le 8", [[_b(_m(r"8\times5=40")), _b(_m("40+2=42"), G)]], ["42 minutes"])


def tr4870_q3_corrige():
    TRX["4870_q3"] = "15:42"
    return _rangees("L'affichage digital", [[_b("15 h 42"), _o(FL), _b("15:42", G)]], ["15 : les heures ; 42 : les minutes"])


def tr4871_q1_corrige():
    TRX["4871_q1"] = 5 * 5
    return _rangees("Placer les minutes", [[_b(_m(r"5\times5=25"), G)]], ["Grande aiguille sur le 5"])


def tr4871_q3_corrige():
    TRX["4871_q3"] = 25 < 30
    return _rangees("Avant ou après le milieu ?", [[_b(_m("25<30"), G)]], ["Avant le milieu entre 1 et 2"])


def tr4872_q1_corrige():
    TRX["4872_q1"] = 18 - 15
    return _rangees("La 18e graduation", [[_b(_m("18-15=3"), G)]], ["Trois graduations après le 3"])


def tr4873_q1_corrige():
    TRX["4873_q1"] = 60 - 15
    return _rangees("Neuf heures moins le quart", [[_b(_m("60-15=45"), G)]], ["8 h 45"])


def tr4873_q2_corrige():
    TRX["4873_q2"] = 60 - 20
    return _rangees("Quatre heures moins vingt", [[_b(_m("60-20=40"), G)]], ["3 h 40"])


def tr4874_q1_corrige():
    TRX["4874_q1"] = 2 + 12
    return _rangees("Deux heures de l'après-midi", [[_b(_m("2+12=14"), G)]], ["14 h 10"])


def tr4874_q2_corrige():
    TRX["4874_q2"] = 7 + 12
    return _rangees("Sept heures du soir", [[_b(_m("7+12=19"), G)]], ["19 h 50"])


def tr4875_q1_corrige():
    TRX["4875_q1"] = 11 * 5
    return _rangees("Juste avant midi", [[_b(_m(r"11\times5=55"), G), _o("minutes", G)]], ["Il est 11 h 55"])


def tr4876_q1_corrige():
    TRX["4876_q1"] = "sept heures et quart"
    return _rangees("Quinze minutes", [[_b("7 h 15"), _o(FL), _b("sept heures et quart", G)]])


def tr4876_q2_corrige():
    TRX["4876_q2"] = "neuf heures et demie"
    return _rangees("Trente minutes", [[_b("9 h 30"), _o(FL), _b("neuf heures et demie", G)]], ["Petite aiguille au milieu entre 9 et 10"])


def tr4877_q1_corrige():
    TRX["4877_q1"] = 10 * 5
    return _rangees("Vérifier la grande aiguille", [[_b(_m(r"10\times5=50"), G), _o("minutes", G)]], ["La grande aiguille est bien placée"])


def tr4877_q2_corrige():
    TRX["4877_q2"] = "près du 5"
    return _rangees("Corriger la petite aiguille", [[_b("sur le 4"), _o("faux : 50 minutes sont passées")], [_b("entre 4 et 5, près du 5", G)]])


NOUVELLES = ("cours_tr_lire", "cours_tr_graduations", "cours_tr_petite", "cours_tr_demie", "cours_tr_digital", "cours_tr_ajouter12",
             "tr4869_q1_corrige", "tr4870_q1_corrige", "tr4870_q3_corrige", "tr4871_q1_corrige", "tr4871_q3_corrige",
             "tr4872_q1_corrige", "tr4873_q1_corrige", "tr4873_q2_corrige", "tr4874_q1_corrige", "tr4874_q2_corrige",
             "tr4875_q1_corrige", "tr4876_q1_corrige", "tr4876_q2_corrige", "tr4877_q1_corrige", "tr4877_q2_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
