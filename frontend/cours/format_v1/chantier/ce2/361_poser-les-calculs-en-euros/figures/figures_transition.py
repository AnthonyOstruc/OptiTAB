# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (n(), rect(), price(), pic(),
B, G du chapitre). Les contrôles se font en centimes entiers, chacun dans un seul bloc $…$ recalculé par
verif_361_origine ; les montants s'écrivent avec price() (« 0,68 € »). Valeurs recalculées ici (TRX) et recontrôlées
dans verif_transition_361.py."""
import re as _re

TRX = {}
FL = r"$\rightarrow$"


def _vis(t):
    t = _re.sub(r"\\text\{(.)\}", r"\1", t).replace(r"\,", "").replace(FL, ">")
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
    """Calcul en centimes entiers, vérifié avant d'être dessiné."""
    gauche, droite = expr.split("=")
    assert eval(gauche) == eval(droite), expr
    return "$" + expr + "$"


# ====================================================================== COURS
def cours_tr_ecrire():
    TRX["cours_tr_ecrire"] = (price(2500), price(40))
    return _rangees("Préparer les montants en euros", [[_b("25 €"), _o(FL), _b(price(2500), G)], [_b("40 c"), _o(FL), _b(price(40), G)]],
                    ["Deux chiffres de centimes, toujours"])


def cours_tr_aligner():
    TRX["cours_tr_aligner"] = 3
    return _rangees("Poser le calcul", [[_b("virgule sous virgule", G)], [_b("euros sous euros", G)], [_b("centimes sous centimes", G)]],
                    ["On calcule de droite à gauche"])


# ================================================================== CORRIGÉS
def tr4860_q3_corrige():
    TRX["4860_q3"] = 456 + 1530
    return _rangees("Contrôler en centimes", [[_b(_m("456+1530=1986"), G)]], ["1 986 c, soit " + price(1986)])


def tr4861_q1_corrige():
    TRX["4861_q1"] = price(6800)
    return _rangees("Compléter le montant entier", [[_b("68 €"), _o(FL), _b(price(6800), G)]], ["Virgule sous la virgule de " + price(4345)])


def tr4861_q3_corrige():
    TRX["4861_q3"] = 4345 + 6800
    return _rangees("Contrôler en centimes", [[_b(_m("4345+6800=11145"), G)]], ["11 145 c, soit " + price(11145)])


def tr4862_q1_corrige():
    TRX["4862_q1"] = price(68)
    return _rangees("Des centimes en euros", [[_b("68 c"), _o(FL), _b(price(68), G)]], ["On ajoute " + price(68)])


def tr4862_q3_corrige():
    TRX["4862_q3"] = 785 + 68
    return _rangees("Contrôler en centimes", [[_b(_m("785+68=853"), G)]], ["853 c, soit " + price(853)])


def tr4863_q1_corrige():
    TRX["4863_q1"] = (price(14300), price(54))
    return _rangees("Préparer les trois sommes", [[_b("143 €"), _o(FL), _b(price(14300), G)], [_b("54 c"), _o(FL), _b(price(54), G)]],
                    [price(367) + " garde son écriture"])


def tr4863_q3_corrige():
    TRX["4863_q3"] = 14300 + 367 + 54
    return _rangees("Contrôler en centimes", [[_b(_m("14300+367+54=14721"), G)]], ["14 721 c, soit " + price(14721)])


def tr4864_q3_corrige():
    TRX["4864_q3"] = 5926 + 1530
    return _rangees("Vérifier par une addition", [[_b(_m("5926+1530=7456"), G)]], ["On retrouve " + price(7456)])


def tr4865_q1_corrige():
    TRX["4865_q1"] = (7300, 136)
    return _rangees("Échanger un euro", [[_b("36 c"), _o("on ne peut pas retirer 50 c")], [_b("1 € contre 100 c", G), _o("73 € et 136 c", G)]])


def tr4865_q3_corrige():
    TRX["4865_q3"] = 6186 + 1250
    return _rangees("Contrôler avec l'addition", [[_b(_m("6186+1250=7436"), G)]], ["On retrouve " + price(7436)])


def tr4866_q3_corrige():
    TRX["4866_q3"] = 2860 - 2760
    return _rangees("L'écart avec le ticket", [[_b(_m("2860-2760=100"), G)]], ["Le ticket a oublié 1 €"])


def tr4867_q1_corrige():
    TRX["4867_q1"] = 1245 + 680
    return _rangees("Le prix total", [[_b(_m("1245+680=1925"), G)]], ["1 925 c, soit " + price(1925)])


def tr4867_q3_corrige():
    TRX["4867_q3"] = 1925 + 75
    return _rangees("Retrouver le billet", [[_b(_m("1925+75=2000"), G)]], ["On retrouve le billet de 20 €"])


def tr4868_q1_corrige():
    TRX["4868_q1"] = price(68)
    return _rangees("Lire l'unité", [[_b(price(6800)), _o("68 euros : faux")], [_b(price(68), G), _o("68 centimes", G)]])


def tr4868_q3_corrige():
    TRX["4868_q3"] = 4345 + 68
    return _rangees("Contrôler en centimes", [[_b(_m("4345+68=4413"), G)]], ["4 413 c, soit " + price(4413)])


NOUVELLES = ("cours_tr_ecrire", "cours_tr_aligner",
             "tr4860_q3_corrige", "tr4861_q1_corrige", "tr4861_q3_corrige", "tr4862_q1_corrige", "tr4862_q3_corrige",
             "tr4863_q1_corrige", "tr4863_q3_corrige", "tr4864_q3_corrige", "tr4865_q1_corrige", "tr4865_q3_corrige",
             "tr4866_q3_corrige", "tr4867_q1_corrige", "tr4867_q3_corrige", "tr4868_q1_corrige", "tr4868_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
