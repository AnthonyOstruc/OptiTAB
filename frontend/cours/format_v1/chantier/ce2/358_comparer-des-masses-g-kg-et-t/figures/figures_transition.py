# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (n(), rect(), q(), val(), calc(),
B, G du chapitre). Chaque échange, calcul ou comparaison de masses est écrit dans un seul bloc $…$ avec ses unités
(\text{g}, \text{kg}, \text{t}), que verif_358_origine recalcule en grammes ; valeurs recalculées ici (TRX) et
recontrôlées dans verif_transition_358.py."""
import re as _re

TRX = {}
FL = r"$\rightarrow$"
GR = {"g": 1, "kg": 1000, "t": 1000000}


def _pic(L):
    return "\\begin{tikzpicture}\n" + "\n".join(L) + "\n\\end{tikzpicture}"


def _vis(t):
    t = _re.sub(r"\\text\{(\w+)\}", r" \1", t).replace(r"\,", "").replace(FL, ">")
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
    return _pic(L)


def _b(t, c=B):
    return ("b", t, c)


def _o(t, c=B):
    return ("o", t, c)


def _eg(a, ua, b, ub):
    assert a * GR[ua] == b * GR[ub], (a, ua, b, ub)
    return "$" + q(a, ua) + "=" + q(b, ub) + "$"


def _somme(termes, total, u="g"):
    """« a + b = c » (ou « a - b = c ») en grammes : termes = [(nombre, signe)], vérifié."""
    v = 0
    s = ""
    for k, (a, sg) in enumerate(termes):
        v = v + a if sg == "+" else v - a
        s += ("" if k == 0 else sg) + q(a, u)
    assert v == total, (termes, total)
    return "$" + s + "=" + q(total, u) + "$"


def _cmp(a, ua, b, ub):
    x, y = a * GR[ua], b * GR[ub]
    s = ">" if x > y else "<" if x < y else "="
    return "$" + q(a, ua) + s + q(b, ub) + "$"


def _dec(total, gros, reste):
    assert total == gros + reste
    return calc(f"{total:,}".replace(",", r"\,") + "=" + f"{gros:,}".replace(",", r"\,") + "+" + str(reste))


# ====================================================================== COURS
def cours_tr_regrouper():
    TRX["cours_tr_regrouper"] = (3420 // 1000, 3420 % 1000)
    return _rangees("Regrouper les grammes par milliers", [[_b(_dec(3420, 3000, 420))], [_o(FL), _b("3 kg et 420 g", G)]])


def cours_tr_zeros():
    TRX["cours_tr_zeros"] = (1000 + 5, 1000 + 500)
    return _rangees("La place des zéros", [[_b(_somme([(1000, "+"), (5, "+")], 1005)), _o("1 kg et 5 g")],
                                          [_b(_somme([(1000, "+"), (500, "+")], 1500), G), _o("1 kg et 500 g", G)]])


# ================================================================== CORRIGÉS
def tr4833_q2_corrige():
    TRX["4833_q2"] = 3 * 1000
    return _rangees("Trois kilogrammes en grammes", [[_b(_eg(1, "kg", 1000, "g"))], [_b(_eg(3, "kg", 3000, "g"), G)]])


def tr4833_q3_corrige():
    TRX["4833_q3"] = 5 * 1000
    return _rangees("Cinq tonnes en kilogrammes", [[_b(_eg(1, "t", 1000, "kg"))], [_b(_eg(5, "t", 5000, "kg"), G)]])


def tr4834_q1_corrige():
    TRX["4834_q1"] = (6, 450)
    return _rangees("Regrouper les grammes", [[_b(_dec(6450, 6000, 450))], [_o(FL), _b("6 kg et 450 g", G)]])


def tr4834_q3_corrige():
    TRX["4834_q3"] = (6000 + 450, 3000 + 80)
    return _rangees("Revenir aux unités de départ", [[_b(_somme([(6000, "+"), (450, "+")], 6450), G)], [_b(_somme([(3000, "+"), (80, "+")], 3080, "kg"), G)]])


def tr4835_q1_corrige():
    TRX["4835_q1"] = 2000 + 75
    return _rangees("La première masse en grammes", [[_b(_eg(2, "kg", 2000, "g"))], [_b(_somme([(2000, "+"), (75, "+")], 2075), G)]])


def tr4835_q2_corrige():
    TRX["4835_q2"] = 2075 < 2750
    return _rangees("Comparer en grammes", [[_b(_cmp(2075, "g", 2750, "g"), G)]], ["La première masse est la plus légère"])


def tr4836_q1_corrige():
    TRX["4836_q1"] = (1250, 2000, 950, 1050)
    return _rangees("Tout en grammes", [[_b("A : " + val(1250, "g")), _b("B : " + val(2000, "g"), G)],
                                        [_b("C : " + val(950, "g")), _b("D : " + val(1050, "g"), G)]])


def tr4836_q3_corrige():
    TRX["4836_q3"] = "C"
    return _rangees("Taille ou masse ?", [[_b("la plus grosse boîte"), _o(FL), _b("C : " + val(950, "g"), G)]], ["C est la plus légère"])


def tr4837_q1_corrige():
    TRX["4837_q1"] = ("g", "kg")
    return _rangees("Une unité adaptée", [[_b("une feuille"), _o(FL), _b("g", G)], [_b("un adulte"), _o(FL), _b("kg", G)]])


def tr4837_q2_corrige():
    TRX["4837_q2"] = "3 t"
    return _rangees("La masse d'un petit camion", [[_b(val(3, "g")), _o("bien trop léger")], [_b(val(3, "kg")), _o("quelques paquets")],
                                                    [_b(val(3, "t"), G), _o("un camion", G)]])


def tr4838_q3_corrige():
    TRX["4838_q3"] = 1000 - 750
    return _rangees("Compléter jusqu'à 1 kg", [[_b(_somme([(1000, "+"), (750, "-")], 250), G)]], ["Vérification : 750 g et 250 g font 1 kg"])


def tr4839_q3_corrige():
    TRX["4839_q3"] = (1, 350)
    return _rangees("Regrouper, puis vérifier", [[_b(_dec(1350, 1000, 350))], [_b(_somme([(1350, "+"), (650, "+")], 2000), G)]])


def tr4840_q1_corrige():
    TRX["4840_q1"] = 3
    return _rangees("Trois cartons", [[_b(val(750, "g")), _b(val(750, "g")), _b(val(750, "g"))]], ["Chaque carton compté une fois"])


def tr4840_q3_corrige():
    TRX["4840_q3"] = (2, 250)
    return _rangees("Regrouper les grammes", [[_b(_dec(2250, 2000, 250))], [_o(FL), _b("2 kg et 250 g", G)]])


def tr4841_q2_corrige():
    TRX["4841_q2"] = 1000 + 8
    return _rangees("Ajouter seulement 8 g", [[_b(_somme([(1000, "+"), (8, "+")], 1008), G)]], ["Les 8 g restent 8 g"])


NOUVELLES = ("cours_tr_regrouper", "cours_tr_zeros",
             "tr4833_q2_corrige", "tr4833_q3_corrige", "tr4834_q1_corrige", "tr4834_q3_corrige", "tr4835_q1_corrige",
             "tr4835_q2_corrige", "tr4836_q1_corrige", "tr4836_q3_corrige", "tr4837_q1_corrige", "tr4837_q2_corrige",
             "tr4838_q3_corrige", "tr4839_q3_corrige", "tr4840_q1_corrige", "tr4840_q3_corrige", "tr4841_q2_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
