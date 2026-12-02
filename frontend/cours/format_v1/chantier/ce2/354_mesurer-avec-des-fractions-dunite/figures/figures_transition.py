# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (pic(), n(), rect(), line(),
axis(), segment(), bracket(), f(), fr(), length(), W, B, G du chapitre). Les fractions dessinées restent au plus
égales à 1 (unités entières écrites à part, « 2u + 3/4 u ») et chaque relation est écrite dans un seul bloc $…$
que verif_354_origine recalcule avec u = 1. Valeurs recalculées ici (TRX) et recontrôlées dans
verif_transition_354.py."""
import re as _re
from fractions import Fraction as _Q

TRX = {}
FL = r"$\rightarrow$"


def _vis(t):
    t = _re.sub(r"\\dfrac\{(\w+)\}\{(\w+)\}", lambda m: "x" * max(len(m[1]), len(m[2])), t)
    t = t.replace(FL, ">")
    if "$" in t:
        t = _re.sub(r"\s*([<>=+])\s*", r" \1 ", t.replace("$", ""))
    return t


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


def _regle(titre, den, units, notes=(), seg=None, accolade=None):
    """Règle (axis du chapitre) ; seg = (début, fin) en unités, tracé en vert ; accolade = (début, fin, texte)."""
    L = [n(W / 2, 3.2, titre, B, 16)] + axis(den, units)
    if seg:
        a, b = (W * float(v) / units for v in seg)
        L += segment(a, b, 1.1, G)
    if accolade:
        a, b, t = accolade
        xa, xb = (W * float(v) / units for v in (a, b))
        L += bracket(xa, xb, 1.1, G) + [n((xa + xb) / 2, 1.85, t, G, 15)]
    for k, t in enumerate(notes):
        hn = 1.1 if "dfrac" in t else .55
        L.append(n(W / 2, -1.7 - hn / 2 - k * 1.0, t, G, 16))
    return pic(L)


# ====================================================================== COURS
def cours_tr_intervalles():
    TRX["cours_tr_intervalles"] = (4 + 1, 4)
    return _regle("Compter les intervalles", 4, 1, ["5 traits, mais 4 intervalles : des quarts"], accolade=(0, _Q(1, 4), length(0, 1, 4)))


def cours_tr_zero():
    TRX["cours_tr_zero"] = _Q(5, 8)
    return _regle("Partir du trait 0", 8, 1, [length(0, 5, 8)], seg=(0, _Q(5, 8)))


def cours_tr_unites():
    TRX["cours_tr_unites"] = 2 + _Q(3, 4)
    return _regle("Deux unités, puis trois quarts", 4, 3, [length(2, 3, 4)], seg=(0, 2 + _Q(3, 4)))


# ================================================================== CORRIGÉS
def tr4797_q1_corrige():
    TRX["4797_q1"] = 4
    return _regle("Quatre intervalles par unité", 4, 1, ["Une petite part : un quart"], accolade=(0, _Q(1, 4), length(0, 1, 4)))


def tr4797_q3_corrige():
    TRX["4797_q3"] = 1 < 1 + _Q(3, 4) < 2
    return _rangees("Entre deux repères", [[_b(r"$1u<1u+\dfrac{3}{4}u<2u$", G)]], ["Après le repère 1, avant le repère 2"], h=1.15)


def tr4798_q1_corrige():
    TRX["4798_q1"] = 2 * 2
    return _rangees("Deux pliages", [[_b("plier en 2"), _o(FL), _b("2 moitiés")], [_b("plier encore en 2"), _o(FL), _b("4 quarts", G)]])


def tr4798_q3_corrige():
    TRX["4798_q3"] = (4 // 4, 3 * (4 // 4))
    c = 1.6
    L = [n(2 * c, 2.3, "Trois quarts d'une unité de 4 cm", B, 16)]
    for k in range(4):
        L += [rect(k * c, 0, c, .7, G, k < 3), n(k * c + c / 2, -.45, "1 cm", G, 14)]
    L += bracket(0, 3 * c, 1.0, G) + [n(1.5 * c, 1.55, "3 quarts", G, 15), n(2 * c, -1.3, "3 quarts : 3 cm", G, 16)]
    return pic(L)


def tr4799_q3_corrige():
    TRX["4799_q3"] = (2 * 4, 8 + 1)
    return _rangees("Vérifier en centimètres", [[_b("2 × 4 = 8", G), _o("cm pour 2 unités", G)], [_b("8 + 1 = 9", G), _o("cm en tout", G)]])


def tr4800_q1_corrige():
    TRX["4800_q1"] = _Q(1, 10)
    return _regle("Dix intervalles égaux", 10, 1, ["Un petit intervalle : un dixième"], accolade=(0, _Q(1, 10), length(0, 1, 10)))


def tr4800_q2_corrige():
    TRX["4800_q2"] = _Q(5, 10) == _Q(1, 2)
    return _regle("La moitié de dix intervalles", 10, 1, [r"$\dfrac{1}{2}u=\dfrac{5}{10}u$"], accolade=(0, _Q(5, 10), "5 intervalles"))


def tr4801_q1_corrige():
    TRX["4801_q1"] = _Q(3, 5) == _Q(6, 10)
    return _rangees("Des cinquièmes aux dixièmes", [[_b(length(0, 3, 5)), _o(FL), _b(length(0, 6, 10), G)]], ["3 × 2 = 6"], h=1.15)


def tr4801_q3_corrige():
    TRX["4801_q3"] = 1 < 1 + _Q(3, 5) < 2
    return _rangees("Entre deux repères", [[_b(r"$1u<1u+\dfrac{3}{5}u<2u$", G)]], ["La portion ajoutée est plus petite qu'une unité"], h=1.15)


def tr4802_q3_corrige():
    TRX["4802_q3"] = _Q(3, 4) == _Q(6, 8)
    return _rangees("Les mêmes longueurs", [[_b(r"$\dfrac{3}{4}u=\dfrac{6}{8}u$", G)]], ["Même unité, même début, fins alignées"], h=1.15)


def tr4803_q1_corrige():
    TRX["4803_q1"] = (_Q(7, 10), _Q(8, 10))
    return _rangees("Les deux traits voisins", [[_b("septième trait"), _o(FL), _b(length(0, 7, 10), G)],
                                                [_b("huitième trait"), _o(FL), _b(length(0, 8, 10), G)]], h=1.15)


def tr4803_q3_corrige():
    TRX["4803_q3"] = "encadrement"
    return _rangees("Une mesure ou un encadrement ?", [[_b(length(0, 7, 10)), _o("trop court : la bande dépasse")],
                                                        [_b("encadrement", G), _o("la seule réponse juste", G)]], h=1.15)


def tr4804_q3_corrige():
    TRX["4804_q3"] = (4 * 2, 2 * 2)
    return _rangees("En centimètres", [[_b("4 × 2 = 8", G), _o("cm pour l'unité", G)], [_b("2 × 2 = 4", G), _o("cm pour la demi-unité", G)]])


def tr4805_q1_corrige():
    TRX["4805_q1"] = "zéro"
    return _rangees("D'où partir ?", [[_b("départ au bord"), _o(FL), _b("un morceau en trop")], [_b("départ au zéro", G), _o(FL), _b("bonne longueur", G)]])


def tr4805_q3_corrige():
    TRX["4805_q3"] = (4 // 4, 3)
    return _rangees("Contrôler en centimètres", [[_b("1 quart : 1 cm"), _b("3 quarts : 3 cm", G)]], ["Départ au zéro et unité de 4 cm"])


NOUVELLES = ("cours_tr_intervalles", "cours_tr_zero", "cours_tr_unites",
             "tr4797_q1_corrige", "tr4797_q3_corrige", "tr4798_q1_corrige", "tr4798_q3_corrige", "tr4799_q3_corrige",
             "tr4800_q1_corrige", "tr4800_q2_corrige", "tr4801_q1_corrige", "tr4801_q3_corrige", "tr4802_q3_corrige",
             "tr4803_q1_corrige", "tr4803_q3_corrige", "tr4804_q3_corrige", "tr4805_q1_corrige", "tr4805_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
