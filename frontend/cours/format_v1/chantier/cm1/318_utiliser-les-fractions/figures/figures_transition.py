# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), cells(),
axis(), axis_fig(), two_bars(), one_bar(), ruban_fig(), B, G du chapitre). Fractions recalculées ici (TRX, Fraction),
recontrôlées dans verif_transition_318.py. La correspondance du chapitre n'est pas modifiée."""
from fractions import Fraction as _F

TRX = {}
_O = "otOrange!85!black"


def _s(t):
    return r"\small " + t


def _fr(f):
    return rf"\frac{{{f.numerator}}}{{{f.denominator}}}"


def _points(start, end, pts):
    """Points sur axis(start, end, ...) : (fraction, étiquette au-dessus, couleur)."""
    u = 5.6 / (end - start)
    L = []
    for v, t, c in pts:
        x = float(v - start) * u
        L += [rf"\fill[{c}] ({x:.6f},0) circle (2.4pt);", node(x, .55, t, c)]
    return L


def _deux_sauts(titre, d, f, lab_av, lab_ar, legende, nom):
    """Zoom sur [a ; a+1] partagé en 1/d : saut depuis l'entier avant, retour depuis l'entier après."""
    a = int(f)
    u = 5.2
    xf = float(f - a) * u
    L = [node(2.6, 2.05, titre), line(-.3, 0, u + .4, 0, B, "->")]
    for k in range(d + 1):
        h = .12 if k in (0, d) else .08
        L.append(line(k * u / d, -h, k * u / d, h))
    L += [node(0, -.45, str(a)), node(u, -.45, str(a + 1))]
    L += [rf"\fill[{G}] ({xf:.4f},0) circle (2.4pt);", node(xf, -.45, f"${nom}$", G)]
    L.append(rf"\draw[{G},line width=.9pt,->] (.05,.15) .. controls (.3,.85) and ({xf - .3:.4f},.85) .. ({xf - .04:.4f},.15);")
    L.append(rf"\draw[{_O},line width=.9pt,->] ({u - .05:.4f},.15) .. controls ({u - .4:.4f},1.25) and ({xf + .4:.4f},1.25) .. ({xf + .04:.4f},.15);")
    L += [node(xf / 2, 1.0, lab_av, G), node((u + xf) / 2, 1.42, lab_ar, _O)]
    L.append(node(2.6, -1.15, legende, G))
    return pic(L)


# ====================================================================== COURS
def cours_tr_soustraire():
    TRX["cours_tr_soustraire"] = _F(5, 6) - _F(2, 6)
    return one_bar("Retirer des sixièmes", 6, 5, r"$\frac{5}{6}-\frac{2}{6}=\frac{3}{6}$", green={0, 1, 2}, c=B, crossed=(3, 4))


def cours_tr_ordre():
    TRX["cours_tr_ordre"] = sorted([_F(4, 3), _F(1, 3), _F(1), _F(2, 3)])
    L = [node(2.8, 1.4, "Ranger des tiers")] + axis(0, 2, 3)
    L += _points(0, 2, [(_F(1, 3), r"$\frac{1}{3}$", G), (_F(2, 3), r"$\frac{2}{3}$", G), (_F(4, 3), r"$\frac{4}{3}$", G)])
    L.append(node(2.8, -1.05, r"$\frac{1}{3}<\frac{2}{3}<1<\frac{4}{3}$", G))
    return pic(L)


def cours_tr_dixiemes():
    TRX["cours_tr_dixiemes"] = 2 + _F(7, 10)
    return axis_fig("Placer des dixièmes", 2, 3, 10, [("P", 27, 10, False)], r"$2+\frac{7}{10}=\frac{27}{10}$ : sept pas après 2")


# ================================================================== CORRIGÉS
def tr4377_q3_corrige():
    f = _F(9, 4)
    TRX["4377_q3"] = (f == 2 + _F(1, 4), f == 3 - _F(3, 4))
    return _deux_sauts("Deux écritures de l'abscisse de B", 4, f, r"$+\frac{1}{4}$", r"$-\frac{3}{4}$",
                       r"$\frac{9}{4}=2+\frac{1}{4}=3-\frac{3}{4}$", "B")


def tr4378_q2_corrige():
    f = _F(8, 3)
    TRX["4378_q2"] = (f == 2 + _F(2, 3), f == 3 - _F(1, 3))
    return _deux_sauts("Deux écritures de l'abscisse de D", 3, f, r"$+\frac{2}{3}$", r"$-\frac{1}{3}$",
                       r"$\frac{8}{3}=2+\frac{2}{3}=3-\frac{1}{3}$", "D")


def tr4390_q2_corrige():
    TRX["4390_q2"] = (_F(1, 2) == _F(4, 8), 7 * 4, _F(28, 8) == _F(7, 2))
    return two_bars("Une moitié = quatre huitièmes", 2, 1, r"$\frac{1}{2}$", 8, 4, r"$\frac{4}{8}$",
                    r"$7\times4=28$ : $\frac{7}{2}=\frac{28}{8}$")


def tr4386_q2_corrige():
    TRX["4386_q2"] = (_F(7, 4) == _F(21, 12), _F(21, 12) > _F(19, 12))
    L = [node(2.6, 1.95, "En douzièmes, sur deux unités")]
    L += cells(24, 21, y=.5, c=G) + [node(5.95, .8, r"$\frac{21}{12}$", G)]
    L += cells(24, 19, y=-.5, c=B) + [node(5.95, -.2, r"$\frac{19}{12}$", B)]
    L.append(rf"\draw[otInk,line width=1.8pt] (2.6,-.55)--(2.6,1.15);")
    L += [node(0, 1.4, _s("0"), "otMuted"), node(2.6, 1.4, _s("1"), "otMuted"), node(5.2, 1.4, _s("2"), "otMuted")]
    L.append(node(2.6, -1.15, r"$\frac{7}{4}=\frac{21}{12}>\frac{19}{12}$", G))
    return pic(L)


def tr4386_q3_corrige():
    TRX["4386_q3"] = sorted([_F(4, 5), _F(1, 5), _F(7, 5), _F(1)])
    L = [node(2.8, 1.4, "Ranger des cinquièmes")] + axis(0, 2, 5)
    L += _points(0, 2, [(_F(1, 5), r"$\frac{1}{5}$", G), (_F(4, 5), r"$\frac{4}{5}$", G), (_F(7, 5), r"$\frac{7}{5}$", G)])
    L.append(node(2.8, -1.05, r"$\frac{1}{5}<\frac{4}{5}<1<\frac{7}{5}$", G))
    return pic(L)


def tr4382_q2_corrige():
    rows = [(5, 2, 3, r"$=1$"), (4, 1, 1, r"$=\frac{2}{4}=\frac{1}{2}$"), (2, 1, 1, r"$=1$")]
    TRX["4382_q2"] = (_F(2, 5) + _F(3, 5), _F(1, 4) + _F(1, 4), _F(1, 2) + _F(1, 2))
    L = [node(2.4, 1.3, "Mêmes parts : on ajoute les numérateurs")]
    for r, (n, a, b, t) in enumerate(rows):
        y = -r * .95
        L += cells(n, a + b, y=y, w=4.2, c=B, green=set(range(a, a + b))) + [node(5.4, y + .3, t, G)]
    return pic(L)


def tr4382_q3_corrige():
    TRX["4382_q3"] = (_F(3, 2) == _F(6, 4), _F(6, 4) + _F(7, 4), _F(13, 4) == 3 + _F(1, 4))
    L = [node(2.1, 1.3, "Six quarts et sept quarts")]
    for j in range(4):
        k = max(0, min(4, 13 - 4 * j))
        g = {i for i in range(4) if 6 <= 4 * j + i < 13}
        L += cells(4, k, y=-j * .8, w=4.2, h=.55, c=B, green=g)
    L.append(node(2.1, -3.0, r"$\frac{6}{4}+\frac{7}{4}=\frac{13}{4}=3+\frac{1}{4}$", G))
    return pic(L)


def tr4383_q1_corrige():
    TRX["4383_q1"] = 1 - _F(5, 9)
    return one_bar("Compléter jusqu'à 1", 9, 9, r"$\frac{5}{9}+\frac{4}{9}=1$", green=set(range(5, 9)), c=B)


def tr4381_q2_corrige():
    TRX["4381_q2"] = (500 // 10, 10 * 50)
    L = [node(2.6, 1.45, "500 g en dix portions égales")]
    L += cells(10, 1, y=0, c=G)
    for i in range(10):
        L.append(node(.26 + i * .52, .3, _s("50"), G if i == 0 else B))
    L.append(node(2.6, -.55, r"$500\div10=50$ g ; $10\times50=500$", G))
    return pic(L)


def tr4381_q3_corrige():
    TRX["4381_q3"] = (10 / 2, 10 / 4)
    L = [node(2.6, 1.3, "La moitié de la moitié")]
    for r, (n, t) in enumerate([(1, "10 m"), (2, "5 m"), (4, "2 m 50")]):
        y = -r * .85
        L += cells(n, 1 if r == 2 else 0, y=y, c=G)
        for i in range(n):
            L.append(node(5.2 * (i + .5) / n, y + .3, _s(t), G if (r == 2 and i == 0) else B))
    L.append(node(2.6, -2.25, r"$10\div2=5$ ; la moitié de $5$ m : $2$ m $50$ cm", G))
    return pic(L)


def tr4387_q3_corrige():
    TRX["4387_q3"] = (_F(11, 4) + _F(2, 4), _F(13, 4) > 3)
    L = [node(2.8, 1.4, "Prolonger d'une demi-unité")] + axis(0, 4, 4)
    L += _points(0, 4, [(_F(11, 4), r"$\frac{11}{4}$", B), (_F(13, 4), r"$\frac{13}{4}$", G)])
    L.append(node(2.8, -1.05, r"$\frac{11}{4}+\frac{2}{4}=\frac{13}{4}=3+\frac{1}{4}$", G))
    return pic(L)


def tr4389_q3_corrige():
    TRX["4389_q3"] = (_F(9, 6) + _F(3, 6), _F(9, 6) > 1)
    L = [node(2.6, 1.3, "Servi en bleu, reste en vert")]
    L += cells(6, 6, y=0, c=B) + [node(5.85, .3, _s("tarte 1"))]
    L += cells(6, 6, y=-.85, c=B, green={3, 4, 5}) + [node(5.85, -.55, _s("tarte 2"))]
    L.append(node(2.6, -1.45, r"$\frac{9}{6}+\frac{3}{6}=\frac{12}{6}=2$ ; $\frac{9}{6}>1$", G))
    return pic(L)


def tr4391_q3_corrige():
    TRX["4391_q3"] = (24 // 4, 24 // 4, 24 // 2, 6 + 6 + 12)
    return ruban_fig(24, [("Nadia", 1, 4, "otNavy"), ("Sam", 1, 4, "otOrange"), ("Chloé", 1, 2, "otGreenDark")],
                     "Après le don : 6 m, 6 m et 12 m, toujours 24 m")


NOUVELLES = ("cours_tr_soustraire", "cours_tr_ordre", "cours_tr_dixiemes", "tr4377_q3_corrige", "tr4378_q2_corrige",
             "tr4390_q2_corrige", "tr4386_q2_corrige", "tr4386_q3_corrige", "tr4382_q2_corrige", "tr4382_q3_corrige",
             "tr4383_q1_corrige", "tr4381_q2_corrige", "tr4381_q3_corrige", "tr4387_q3_corrige", "tr4389_q3_corrige",
             "tr4391_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
