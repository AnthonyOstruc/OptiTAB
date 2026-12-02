# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (n(), rect(), math(), price(),
coins(), pic(), B, G du chapitre). Les calculs sont faits en centimes entiers, chacun dans un seul bloc $…$ recalculé
par verif_360_origine ; les prix s'écrivent avec price() (« 4,07 € »). Valeurs recalculées ici (TRX) et recontrôlées
dans verif_transition_360.py."""
import re as _re

TRX = {}
FL = r"$\rightarrow$"


def _vis(t):
    t = t.replace(r"\times", "x").replace(FL, ">")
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


def _m(expr):
    """Calcul ou comparaison en centimes entiers, vérifié avant d'être dessiné."""
    py = expr.replace(r"\times", "*")
    parts = _re.split(r"(<|>|=)", py)
    for j in range(1, len(parts), 2):
        a, b = eval(parts[j - 1]), eval(parts[j + 1])
        assert {"<": a < b, ">": a > b, "=": a == b}[parts[j]], expr
    return math(expr)


# ====================================================================== COURS
def cours_tr_virgule():
    TRX["cours_tr_virgule"] = (price(507), price(570))
    return _rangees("Écrire un prix", [[_b("5 euros et 7 centimes"), _o(FL), _b(price(507), G)],
                                       [_b("5 euros et 70 centimes"), _o(FL), _b(price(570), G)]], ["7 centimes s'écrivent 07"])


def cours_tr_centimes():
    TRX["cours_tr_centimes"] = 6 * 100 + 12
    return _rangees("Des euros aux centimes", [[_b(_m(r"6\times100=600")), _b(_m("600+12=612"), G)]], [price(612) + " font 612 c"])


def cours_tr_composer():
    vals = [200, 50, 10, 5]
    TRX["cours_tr_composer"] = sum(vals)
    L = [n(3.7, 1.6, "Composer " + price(sum(vals)), B, 16)] + coins(vals, G)
    L.append(n(3.7, -3.4, "200 + 50 + 10 + 5 = 265 c", G, 15))
    return pic(L)


def cours_tr_comparer():
    TRX["cours_tr_comparer"] = 407 < 470
    return _rangees("Comparer en centimes", [[_b(price(407)), _o("et"), _b(price(470))], [_b(_m("407<470"), G)]], ["7 centimes contre 70 centimes"])


# ================================================================== CORRIGÉS
def tr4851_q1_corrige():
    TRX["4851_q1"] = price(308)
    return _rangees("Écrire huit centimes", [[_b("3 euros et 8 centimes"), _o(FL), _b(price(308), G)]], ["8 centimes s'écrivent 08"])


def tr4851_q3_corrige():
    TRX["4851_q3"] = (price(380), price(308))
    return _rangees("Le rôle du zéro", [[_b(price(380)), _o("80 centimes")], [_b(price(308), G), _o("8 centimes", G)]])


def tr4852_q1_corrige():
    TRX["4852_q1"] = 425
    return _rangees("Le prix A en centimes", [[_b(_m(r"4\times100=400")), _b(_m("400+25=425"), G)]], [price(425) + " font 425 c"])


def tr4852_q2_corrige():
    TRX["4852_q2"] = 703
    return _rangees("Le prix B en centimes", [[_b(_m(r"7\times100=700")), _b(_m("700+3=703"), G)]], [price(703) + " font 703 c"])


def tr4853_q1_corrige():
    TRX["4853_q1"] = price(508)
    return _rangees("Former les euros de A", [[_b(_m("508=500+8"))], [_o(FL), _b(price(508), G)]])


def tr4854_q1_corrige():
    TRX["4854_q1"] = 605 < 650
    return _rangees("Comparer les centimes", [[_b(price(605)), _o("et"), _b(price(650))], [_b(_m("605<650"), G)]])


def tr4854_q2_corrige():
    TRX["4854_q2"] = 400 + 80
    return _rangees("La même unité", [[_b(_m("400+80=480"), G)]], [price(480) + " et 480 c : même somme"])


def tr4855_q3_corrige():
    TRX["4855_q3"] = (10 + 10, 5 - 1 + 2)
    return _rangees("Échanger une pièce", [[_b(_m("10+10=20")), _o("même valeur")], [_b(_m("5-1+2=6"), G), _o("pièces", G)]])


def tr4856_q1_corrige():
    TRX["4856_q1"] = 100 - 65
    return _rangees("Compléter jusqu'à 5 €", [[_b(_m("100-65=35"), G)]], ["De " + price(465) + " à 5 € : 35 c"])


def tr4856_q3_corrige():
    TRX["4856_q3"] = 465 + 35
    return _rangees("Vérifier le paiement", [[_b(_m("465+35=500"), G)]], ["On retrouve le billet de 5 €"])


def tr4857_q1_corrige():
    TRX["4857_q1"] = 100 - 85
    return _rangees("Atteindre 8 €", [[_b(_m("100-85=15"), G)]], ["De " + price(785) + " à 8 € : 15 c"])


def tr4857_q3_corrige():
    TRX["4857_q3"] = (200 + 10 + 5, 785 + 215)
    return _rangees("Les pièces, puis le contrôle", [[_b(_m("200+10+5=215"))], [_b(_m("785+215=1000"), G)]])


def tr4858_q3_corrige():
    TRX["4858_q3"] = ("A", "D")
    return _rangees("Comparer au budget de 810 c", [[_b(_m("805<810"), G), _b(_m("809<810"), G)], [_b(_m("850>810")), _b(_m("890>810"))]],
                    ["On peut acheter A ou D"])


def tr4859_q1_corrige():
    TRX["4859_q1"] = 906
    return _rangees("Lire 9,06 €", [[_b(price(906)), _o(FL), _b("9 euros et 6 centimes", G)]], ["906 c"])


def tr4859_q3_corrige():
    TRX["4859_q3"] = 960 - 906
    return _rangees("L'écart entre les deux prix", [[_b(_m("960-906=54"), G)]], ["Le zéro change la valeur"])


NOUVELLES = ("cours_tr_virgule", "cours_tr_centimes", "cours_tr_composer", "cours_tr_comparer",
             "tr4851_q1_corrige", "tr4851_q3_corrige", "tr4852_q1_corrige", "tr4852_q2_corrige", "tr4853_q1_corrige",
             "tr4854_q1_corrige", "tr4854_q2_corrige", "tr4855_q3_corrige", "tr4856_q1_corrige", "tr4856_q3_corrige",
             "tr4857_q1_corrige", "tr4857_q3_corrige", "tr4858_q3_corrige", "tr4859_q1_corrige", "tr4859_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
