# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (pic absent : tikzpicture
écrit ici ; n(), rect(), line(), f(), fr(), B, G du chapitre). Les bandes ont toutes la même unité (6 cm de dessin) ;
chaque calcul dessiné est écrit dans un seul bloc $…$ (fractions au plus égales à 1, dénominateur ≤ 12) que
verif_355_origine recalcule. Valeurs recalculées ici (TRX) avec Fraction et recontrôlées dans
verif_transition_355.py."""
import re as _re
from fractions import Fraction as _Q

TRX = {}
FL = r"$\rightarrow$"
WB = 6.0


def _pic(L):
    return "\\begin{tikzpicture}\n" + "\n".join(L) + "\n\\end{tikzpicture}"


def _vis(t):
    t = _re.sub(r"\\dfrac\{(\w+)\}\{(\w+)\}", lambda m: "x" * max(len(m[1]), len(m[2])), t)
    t = t.replace(FL, ">")
    if "$" in t:
        t = _re.sub(r"\s*([<>=+-])\s*", r" \1 ", t.replace("$", ""))
    return t


def _rel(expr):
    """Vérifie une chaîne « a op b = c … » de fractions (texte LaTeX) avant de la dessiner."""
    s = _re.sub(r"\\dfrac\{(\d+)\}\{(\d+)\}", r"_Q(\1,\2)", expr)
    parts = _re.split(r"(<|>|=)", s)
    for j in range(1, len(parts), 2):
        a, b = eval(parts[j - 1], {"_Q": _Q}), eval(parts[j + 1], {"_Q": _Q})
        assert {"<": a < b, ">": a > b, "=": a == b}[parts[j]], expr
    return "$" + expr + "$"


def _rangees(titre, rows, notes=(), h=.75):
    L, maxw, pas = [], 0, h + .45
    for i, row in enumerate(rows):
        y, x = -i * pas, 0
        for kind, t, c in row:
            w = len(_vis(t)) * .25 + .6 if kind == "b" else len(_vis(t)) * .25 + .55
            if kind == "b":
                L += [rect(x, y, w, h, c, "white"), n(x + w / 2, y + h / 2, t, c, 15)]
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
    return _pic(L)


def _b(t, c=B):
    return ("b", t, c)


def _o(t, c=B):
    return ("o", t, c)


def _bandes(titre, rows, notes=()):
    """Bandes de même longueur : (pris, parts, couleur, étiquette, groupes[, pris2, couleur2])."""
    L = [n(WB / 2, .75, titre, B, 16)]
    haut = lambda t: 1.1 if "dfrac" in t else .55
    cur = 0
    for row in rows:
        a, d, col, label, groupe = row[:5]
        a2, col2 = (row[5], row[6]) if len(row) > 5 else (0, col)
        y = cur - .7
        for k in range(d):
            c = col if k < a else col2 if k < a + a2 else col
            fill = c + "!15" if k < a + a2 else "white"
            L.append(rect(k * WB / d, y, WB / d, .7, c, fill))
        if groupe:
            for g in range(groupe, d, groupe):
                L.append(rf"\draw[{col},line width=2.4pt] ({g * WB / d:.6f},{y - .06:.6f})--({g * WB / d:.6f},{y + .76:.6f});")
        h = haut(label)
        L.append(n(WB / 2, y - .2 - h / 2, label, col2 if a2 else col, 15))
        cur = y - .2 - h - .45
    for t in notes:
        h = haut(t)
        L.append(n(WB / 2, cur + .2 - h / 2, t, G, 16))
        cur -= h + .25
    return _pic(L)


# ====================================================================== COURS
def cours_tr_reunir():
    TRX["cours_tr_reunir"] = _Q(1, 5) + _Q(3, 10)
    return _bandes("Recouper, puis réunir", [(1, 5, B, fr(1, 5), 0), (3, 10, B, fr(3, 10), 0), (2, 10, G, "un cinquième recoupé : " + fr(2, 10), 2),
                                            (5, 10, G, "total : " + fr(5, 10), 0)],
                   [_rel(r"\dfrac{1}{5}+\dfrac{3}{10}=\dfrac{2}{10}+\dfrac{3}{10}=\dfrac{5}{10}")])


def cours_tr_quart():
    TRX["cours_tr_quart"] = _Q(1, 4) + _Q(1, 8)
    return _bandes("Un quart et un huitième", [(1, 4, B, fr(1, 4), 0), (1, 8, B, fr(1, 8), 0), (3, 8, G, "deux huitièmes et un huitième", 0)],
                   [_rel(r"\dfrac{2}{8}+\dfrac{1}{8}=\dfrac{3}{8}")])


def cours_tr_reste():
    TRX["cours_tr_reste"] = 1 - _Q(3, 8)
    return _bandes("Ce qui reste de l'unité", [(3, 8, B, "3 huitièmes pris, 5 restent", 0, 5, G)], [_rel(r"\dfrac{8}{8}-\dfrac{3}{8}=\dfrac{5}{8}")])


def cours_tr_methode():
    TRX["cours_tr_methode"] = 2
    return _rangees("Additionner ou soustraire", [[_b("mêmes parts"), _o(FL), _b("compter", G)],
                                                  [_b("parts différentes"), _o(FL), _b("recouper", G)]])


def cours_tr_erreur():
    TRX["cours_tr_erreur"] = _Q(1, 5) + _Q(1, 5)
    return _rangees("Garder la taille des parts", [[_b(_rel(r"\dfrac{1}{5}+\dfrac{1}{5}=\dfrac{2}{5}"), G)]],
                    ["On garde des cinquièmes"], h=1.15)


def cours_tr_verif():
    TRX["cours_tr_verif"] = _Q(5, 10) + _Q(2, 10)
    return _rangees("Vérifier une soustraction", [[_b(_rel(r"\dfrac{7}{10}-\dfrac{2}{10}=\dfrac{5}{10}")), _o(FL),
                                                    _b(_rel(r"\dfrac{5}{10}+\dfrac{2}{10}=\dfrac{7}{10}"), G)]],
                    ["On retrouve le départ"], h=1.15)


# ================================================================== CORRIGÉS
def tr4806_q3_corrige():
    TRX["4806_q3"] = _Q(8, 12)
    return _bandes("Paquets de quatre douzièmes", [(8, 12, G, "8 douzièmes : 2 paquets de 4", 4)], [_rel(r"\dfrac{8}{12}=\dfrac{2}{3}")])


def tr4807_q2_corrige():
    TRX["4807_q2"] = _Q(5, 10) + _Q(4, 10)
    return _bandes("Remettre le morceau coupé", [(5, 10, B, "5 dixièmes restent, 4 sont remis", 0, 4, G)], [_rel(r"\dfrac{5}{10}+\dfrac{4}{10}=\dfrac{9}{10}")])


def tr4807_q3_corrige():
    TRX["4807_q3"] = _Q(5, 10)
    return _bandes("Le reste est une moitié", [(5, 10, G, "cinq dixièmes : la moitié", 5)], [_rel(r"\dfrac{5}{10}=\dfrac{1}{2}")])


def tr4808_q1_corrige():
    TRX["4808_q1"] = _Q(2, 6)
    return _bandes("Le tiers en sixièmes", [(1, 3, B, "un tiers", 0), (2, 6, G, "deux sixièmes", 2)], [_rel(r"\dfrac{1}{3}=\dfrac{2}{6}")])


def tr4808_q2_corrige():
    TRX["4808_q2"] = _Q(1, 3) + _Q(1, 6)
    return _rangees("Réunir des sixièmes", [[_b(_rel(r"\dfrac{1}{3}+\dfrac{1}{6}=\dfrac{2}{6}+\dfrac{1}{6}=\dfrac{3}{6}"), G)]],
                    [_rel(r"\dfrac{3}{6}=\dfrac{1}{2}")], h=1.15)


def tr4809_q1_corrige():
    TRX["4809_q1"] = (_Q(4, 8), _Q(6, 8))
    return _bandes("En huitièmes", [(4, 8, G, "une moitié : 4 huitièmes", 0), (6, 8, G, "trois quarts : 6 huitièmes", 0)])


def tr4809_q2_corrige():
    TRX["4809_q2"] = _Q(5, 8) - _Q(4, 8)
    return _bandes("Ce qui manque", [(4, 8, B, "4 huitièmes, plus 1 huitième", 0, 1, G)], [_rel(r"\dfrac{4}{8}+\dfrac{1}{8}=\dfrac{5}{8}")])


def tr4810_q1_corrige():
    TRX["4810_q1"] = (_Q(4, 12), _Q(3, 12))
    return _rangees("Tout en douzièmes", [[_b(_rel(r"\dfrac{1}{3}=\dfrac{4}{12}"), G), _b(_rel(r"\dfrac{1}{4}=\dfrac{3}{12}"), G)]],
                    ["12 est dans la table de 3 et dans celle de 4"], h=1.15)


def tr4811_q1_corrige():
    TRX["4811_q1"] = _Q(4, 4)
    return _bandes("L'unité en quarts", [(4, 4, G, "4 quarts sur 4", 0)], [_rel(r"\dfrac{4}{4}=1")])


def tr4811_q2_corrige():
    TRX["4811_q2"] = 1 - _Q(3, 4)
    return _bandes("Compléter le bleu", [(3, 4, B, "3 quarts bleus, 1 quart vert", 0, 1, G)], [_rel(r"\dfrac{3}{4}+\dfrac{1}{4}=1")])


def tr4812_q1_corrige():
    TRX["4812_q1"] = _Q(1, 4) + _Q(3, 8)
    return _rangees("Les portions mangées", [[_b(_rel(r"\dfrac{1}{4}=\dfrac{2}{8}"))], [_b(_rel(r"\dfrac{2}{8}+\dfrac{3}{8}=\dfrac{5}{8}"), G)]], h=1.15)


def tr4812_q3_corrige():
    TRX["4812_q3"] = _Q(5, 8) + _Q(3, 8)
    return _bandes("Tout le gâteau", [(5, 8, B, "5 huitièmes mangés, 3 restent", 0, 3, G)], [_rel(r"\dfrac{5}{8}+\dfrac{3}{8}=1")])


def tr4813_q3_corrige():
    TRX["4813_q3"] = 1 - (_Q(2, 6) + _Q(1, 6))
    return _rangees("Réunir les morceaux coupés", [[_b(_rel(r"\dfrac{2}{6}+\dfrac{1}{6}=\dfrac{3}{6}"))],
                                                    [_b(_rel(r"\dfrac{6}{6}-\dfrac{3}{6}=\dfrac{3}{6}"), G)]], h=1.15)


def tr4814_q1_corrige():
    TRX["4814_q1"] = _Q(1, 4) < _Q(1, 2)
    return _bandes("Deux tailles de parts", [(1, 2, B, "une moitié", 0), (1, 4, G, "un quart : plus petit", 0)])


def tr4814_q3_corrige():
    TRX["4814_q3"] = _Q(1, 2) < _Q(3, 4) < 1
    return _rangees("Un résultat cohérent", [[_b(_rel(r"\dfrac{1}{2}<\dfrac{3}{4}<1"), G)]], ["Plus qu'une moitié, moins qu'une unité"], h=1.15)


NOUVELLES = ("cours_tr_reunir", "cours_tr_quart", "cours_tr_reste", "cours_tr_methode", "cours_tr_erreur", "cours_tr_verif",
             "tr4806_q3_corrige", "tr4807_q2_corrige", "tr4807_q3_corrige", "tr4808_q1_corrige", "tr4808_q2_corrige",
             "tr4809_q1_corrige", "tr4809_q2_corrige", "tr4810_q1_corrige", "tr4811_q1_corrige", "tr4811_q2_corrige",
             "tr4812_q1_corrige", "tr4812_q3_corrige", "tr4813_q3_corrige", "tr4814_q1_corrige", "tr4814_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
