# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (n(), rect(), q(), val(), calc(),
pic(), B, G du chapitre). Chaque échange, calcul ou comparaison de contenances est écrit dans un seul bloc $…$ avec
ses unités (\text{cL}, \text{dL}, \text{L}), que verif_359_origine recalcule en centilitres ; valeurs recalculées ici
(TRX) et recontrôlées dans verif_transition_359.py."""
import re as _re

TRX = {}
FL = r"$\rightarrow$"
CL = {"cL": 1, "dL": 10, "L": 100}


def _vis(t):
    t = _re.sub(r"\\text\{(\w+)\}", r" \1", t).replace(r"\,", "").replace(r"\times", "x").replace(FL, ">")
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


def _eg(a, ua, b, ub):
    assert a * CL[ua] == b * CL[ub], (a, ua, b, ub)
    return "$" + q(a, ua) + "=" + q(b, ub) + "$"


def _cmp(a, ua, b, ub):
    x, y = a * CL[ua], b * CL[ub]
    s = ">" if x > y else "<" if x < y else "="
    return "$" + q(a, ua) + s + q(b, ub) + "$"


def _calc(expr):
    """Calcul entier « … = r » vérifié avant d'être dessiné (× s'écrit \\times)."""
    gauche, droite = expr.split("=")
    assert eval(gauche.replace(r"\times", "*")) == eval(droite.replace(r"\times", "*")), expr
    return calc(expr)


# ====================================================================== COURS
def cours_tr_regrouper():
    TRX["cours_tr_regrouper"] = (520 // 100, 520 % 100)
    return _rangees("Regrouper les centilitres par centaines", [[_b(_calc("520=500+20"))], [_o(FL), _b("5 L et 20 cL", G)]])


def cours_tr_verres():
    TRX["cours_tr_verres"] = 300 // 50
    return _rangees("Combien de verres de 50 cL ?", [[_b(_eg(3, "L", 300, "cL"))], [_b(_calc("50+50+50+50+50+50=300"), G)]], ["6 verres de 50 cL"])


def cours_tr_quantite():
    TRX["cours_tr_quantite"] = 2
    return _rangees("Quantité ou contenance ?", [[_b("niveau de l'eau"), _o(FL), _b("quantité", G)],
                                                 [_b("plein jusqu'en haut"), _o(FL), _b("contenance", G)]])


# ================================================================== CORRIGÉS
def tr4842_q2_corrige():
    TRX["4842_q2"] = 4 * 100
    return _rangees("Des litres aux centilitres", [[_b(_eg(1, "L", 100, "cL"))], [_b(_eg(4, "L", 400, "cL"), G)]])


def tr4842_q3_corrige():
    TRX["4842_q3"] = (6 * 10, 2 * 10)
    return _rangees("Avec des décilitres", [[_b(_eg(6, "dL", 60, "cL"), G)], [_b(_eg(2, "L", 20, "dL"), G)]])


def tr4843_q1_corrige():
    TRX["4843_q1"] = 5 * 20
    return _rangees("Lire le niveau de A", [[_b(_calc(r"5\times20=100"), G), _o("cL dans A", G)]], ["Cinq intervalles de 20 cL"])


def tr4843_q3_corrige():
    TRX["4843_q3"] = "pas pleins"
    return _rangees("L'eau présente", [[_b("A : " + val(100, "cL")), _o("pas plein")], [_b("B : " + val(60, "cL")), _o("pas plein")]],
                    ["On lit l'eau présente, pas la contenance"])


def tr4844_q1_corrige():
    TRX["4844_q1"] = (7, 80)
    return _rangees("Former des litres", [[_b(_calc("780=700+80"))], [_b(_eg(700, "cL", 7, "L"))], [_o(FL), _b("7 L et 80 cL", G)]])


def tr4844_q3_corrige():
    TRX["4844_q3"] = 700 + 80
    return _rangees("Retrouver les centilitres", [[_b(_eg(7, "L", 700, "cL")), _b(_eg(8, "dL", 80, "cL"))], [_b(_calc("700+80=780"), G)]])


def tr4845_q1_corrige():
    TRX["4845_q1"] = 100 > 90
    return _rangees("Comparer en centilitres", [[_b(_eg(1, "L", 100, "cL"))], [_b(_cmp(100, "cL", 90, "cL"), G)]])


def tr4845_q2_corrige():
    TRX["4845_q2"] = 30 < 35
    return _rangees("Transformer les décilitres", [[_b(_eg(3, "dL", 30, "cL"))], [_b(_cmp(30, "cL", 35, "cL"), G)]])


def tr4846_q1_corrige():
    TRX["4846_q1"] = (75, 100, 80, 200)
    return _rangees("Tout en centilitres", [[_b("A : " + val(75, "cL")), _b("B : " + val(100, "cL"), G)],
                                            [_b("C : " + val(80, "cL"), G), _b("D : " + val(200, "cL"), G)]])


def tr4846_q3_corrige():
    TRX["4846_q3"] = 80 - 75
    return _rangees("L'écart entre A et C", [[_b(_calc("80-75=5"), G)]], ["C contient 5 cL de plus que A"])


def tr4847_q3_corrige():
    TRX["4847_q3"] = 100 - 3 * 25
    return _rangees("Après trois verres", [[_b(_calc(r"3\times25=75"))], [_b(_calc("100-75=25"), G)]], ["Il reste un verre étalon"])


def tr4848_q3_corrige():
    TRX["4848_q3"] = (1, 75)
    return _rangees("Regrouper, puis vérifier", [[_b(_calc("175=100+75"))], [_b(_calc("175+125=300"), G)]], ["1 L et 75 cL"])


def tr4849_q1_corrige():
    TRX["4849_q1"] = "arrosoir"
    return _rangees("Le verre ou l'arrosoir ?", [[_b("le verre"), _o("petite contenance")], [_b("l'arrosoir", G), _o("plus grande contenance", G)]],
                    ["Pour le verre : 20 cL"])


def tr4849_q2_corrige():
    TRX["4849_q2"] = "10 L"
    return _rangees("La contenance de l'arrosoir", [[_b(val(10, "cL")), _o("bien trop peu")], [_b(val(10, "L"), G), _o("un grand arrosoir", G)]])


def tr4850_q3_corrige():
    TRX["4850_q3"] = ("A", "C", "B")
    return _rangees("Ranger les contenances", [[_b("A"), _o(FL), _b("C"), _o(FL), _b("B", G)]], ["La plus haute n'est pas la plus grande"])


NOUVELLES = ("cours_tr_regrouper", "cours_tr_verres", "cours_tr_quantite",
             "tr4842_q2_corrige", "tr4842_q3_corrige", "tr4843_q1_corrige", "tr4843_q3_corrige", "tr4844_q1_corrige",
             "tr4844_q3_corrige", "tr4845_q1_corrige", "tr4845_q2_corrige", "tr4846_q1_corrige", "tr4846_q3_corrige",
             "tr4847_q3_corrige", "tr4848_q3_corrige", "tr4849_q1_corrige", "tr4849_q2_corrige", "tr4850_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
