# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (n(), rect(), pic(), B, G du
chapitre). Aucune frise timeline() : verif_363_origine compte exactement les 39 frises de TRACKS. Calculs écrits dans
un seul bloc $…$ (unités \text{h}, \text{min}) recalculé par la vérification ; valeurs recalculées ici (TRX) et
recontrôlées dans verif_transition_363.py."""
import re as _re

TRX = {}
FL = r"$\rightarrow$"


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


def _m(expr):
    """Calcul entier vérifié avant d'être dessiné (× s'écrit \\times)."""
    py = expr.replace(r"\times", "*")
    parts = _re.split(r"(<|>|=)", py)
    for j in range(1, len(parts), 2):
        a, b = eval(parts[j - 1]), eval(parts[j + 1])
        assert {"<": a < b, ">": a > b, "=": a == b}[parts[j]], expr
    return "$" + expr + "$"


def _hm(t):
    return f"{t // 60} h {t % 60:02d}"


# ====================================================================== COURS
def cours_tr_soixante():
    TRX["cours_tr_soixante"] = 4 * 60
    return _rangees("Une heure, soixante minutes", [[_b(r"$1\,\text{h}=60\,\text{min}$", G)], [_b(_m(r"4\times60=240"), G), _o("minutes dans 4 h", G)]])


def cours_tr_reculer():
    t = [920, 900, 840]
    assert t[0] - 20 == t[1] and t[1] - 60 == t[2]
    TRX["cours_tr_reculer"] = _hm(t[2])
    return _rangees("Reculer pour trouver le départ", [[_b(_hm(t[0])), _o("− 20 min")], [_b(_hm(t[1])), _o("− 1 h")], [_b(_hm(t[2]), G), _o("départ", G)]])


def cours_tr_enchainer():
    TRX["cours_tr_enchainer"] = (30 + 50, 1, 20)
    return _rangees("Réunir deux durées", [[_b(_m("30+50=80"))], [_b(_m("80=60+20"), G), _o("1 h 20 min", G)]])


# ================================================================== CORRIGÉS
def tr4878_q1_corrige():
    TRX["4878_q1"] = 2 * 60 + 15
    return _rangees("Deux heures et quinze minutes", [[_b(_m(r"2\times60=120")), _b(_m("120+15=135"), G)]], ["A vaut 135 min"])


def tr4878_q3_corrige():
    TRX["4878_q3"] = 60 + 60 + 15
    return _rangees("Soixante minutes par heure", [[_b("215 min"), _o("faux : 100 min par heure")], [_b(_m("60+60+15=135"), G), _o("minutes", G)]])


def tr4879_q1_corrige():
    TRX["4879_q1"] = 2 * 60 < 130
    return _rangees("Comparer en minutes", [[_b(_m(r"2\times60=120")), _b(_m("120<130"), G)]])


def tr4879_q2_corrige():
    TRX["4879_q2"] = 60 + 45 > 100
    return _rangees("Réunir heures et minutes", [[_b(_m("60+45=105")), _b(_m("105>100"), G)]])


def tr4880_q1_corrige():
    TRX["4880_q1"] = 60 - 20
    return _rangees("Atteindre dix heures", [[_b(_m("60-20=40"), G)]], ["De 9 h 20 à 10 h : 40 min"])


def tr4881_q1_corrige():
    TRX["4881_q1"] = 60 - 48
    return _rangees("Compléter jusqu'à 14 h", [[_b(_m("60-48=12"), G)]], ["De 13 h 48 à 14 h : 12 min"])


def tr4881_q3_corrige():
    TRX["4881_q3"] = 912 - 828
    return _rangees("Depuis minuit", [[_b(_m(r"13\times60+48=828")), _b(_m(r"15\times60+12=912"))], [_b(_m("912-828=84"), G), _o("minutes", G)]])


def tr4882_q3_corrige():
    TRX["4882_q3"] = 875 + 100
    return _rangees("Contrôler en minutes", [[_b(_m("60+40=100")), _b(_m("875+100=975"), G)]], ["975 min depuis minuit : " + _hm(975)])


def tr4883_q3_corrige():
    TRX["4883_q3"] = 585 + 85
    return _rangees("Avancer pour vérifier", [[_b(_m("585+85=670"), G)]], ["670 min depuis minuit : " + _hm(670)])


def tr4884_q1_corrige():
    TRX["4884_q1"] = _hm(438 + 90)
    return _rangees("Le premier trajet", [[_b(_hm(438)), _o("+ 1 h 30 min"), _o(FL), _b(_hm(528), G)]])


def tr4884_q3_corrige():
    TRX["4884_q3"] = 60 + 30 + 42
    return _rangees("La durée totale", [[_b(_m("60+30+42=132")), _b(_m("132=120+12"), G)]], ["2 h 12 min"])


def tr4885_q1_corrige():
    TRX["4885_q1"] = 45 + 25
    return _rangees("Réunir les deux activités", [[_b(_m("45+25=70")), _b(_m("70=60+10"), G)]], ["1 h 10 min"])


def tr4885_q3_corrige():
    t = [690, 665, 620]
    assert t[0] - 25 == t[1] and t[1] - 45 == t[2]
    TRX["4885_q3"] = _hm(t[2])
    return _rangees("Revenir dans l'ordre inverse", [[_b(_hm(t[0])), _o("− 25 min"), _o(FL), _b(_hm(t[1]))],
                                                      [_b(_hm(t[1])), _o("− 45 min"), _o(FL), _b(_hm(t[2]), G)]])


def tr4886_q1_corrige():
    TRX["4886_q1"] = 60 - 50
    return _rangees("Atteindre neuf heures", [[_b(_m("60-50=10"), G)]], ["De 8 h 50 à 9 h : 10 min"])


def tr4886_q3_corrige():
    TRX["4886_q3"] = 10 + 10
    return _rangees("Répondre à Noé", [[_b("60 min"), _o("faux")], [_b(_m("10+10=20"), G), _o("minutes", G)]])


NOUVELLES = ("cours_tr_soixante", "cours_tr_reculer", "cours_tr_enchainer",
             "tr4878_q1_corrige", "tr4878_q3_corrige", "tr4879_q1_corrige", "tr4879_q2_corrige", "tr4880_q1_corrige",
             "tr4881_q1_corrige", "tr4881_q3_corrige", "tr4882_q3_corrige", "tr4883_q3_corrige", "tr4884_q1_corrige",
             "tr4884_q3_corrige", "tr4885_q1_corrige", "tr4885_q3_corrige", "tr4886_q1_corrige", "tr4886_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
