# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), cells(),
band(), disk_k(), B, G du chapitre). Fractions recalculées ici (TRX, Fraction), recontrôlées dans
verif_transition_317.py. La correspondance du chapitre n'est pas modifiée."""
from fractions import Fraction as _F

TRX = {}
_O = "otOrange!85!black"


def _p(x, y, t, c=B):
    return node(x, y, r"\small " + t, c)


def _axe(a, b, u, pts, y=0):
    """Demi-droite graduée de a à b (entiers), unité u cm ; pts = (valeur, étiquette, couleur)."""
    L = [line(-.15, y, (b - a) * u + .35, y, B, "->")]
    for v in range(a, b + 1):
        x = (v - a) * u
        L += [line(x, y - .1, x, y + .1, B), _p(x, y - .42, str(v), "otMuted")]
    for v, t, c in pts:
        x = float(v - a) * u
        L += [rf"\fill[{c}] ({x:.4f},{y:.4f}) circle (2.6pt);", node(x, y + .6, t, c)]
    return L


# ====================================================================== COURS
def cours_droite():
    TRX["cours_droite"] = (_F(11, 4), 2 < _F(11, 4) < 3)
    L = [node(2.7, 1.55, "Placer onze quarts")]
    u = 1.35
    L += [line(-.15, 0, 4 * u + .35, 0, B, "->")]
    for q in range(17):
        x = q * u / 4
        h = .12 if q % 4 == 0 else .07
        L.append(line(x, -h, x, h, B))
    for v in range(5):
        L.append(_p(v * u, -.42, str(v), "otMuted"))
    x = 11 * u / 4
    L += [rf"\fill[{G}] ({x:.4f},0) circle (2.6pt);", node(x, .6, r"$\frac{11}{4}$", G)]
    L.append(node(2.7, -1.05, r"$2<\frac{11}{4}<3$", G))
    return pic(L)


def cours_entier():
    TRX["cours_entier"] = _F(8, 4)
    L = [node(2.6, 1.45, "Huit quarts font deux unités")]
    L += cells(4, 4, y=0, w=4.2, c=G) + cells(4, 4, y=-1.0, w=4.2, c=G)
    L += [_p(5.1, .33, "1", G), _p(5.1, -.67, "1", G)]
    L.append(node(2.1, -1.65, r"$\frac{8}{4}=2$", G))
    return pic(L)


# ================================================================== CORRIGÉS
def tr4362_q2_corrige():
    TRX["4362_q2"] = (_F(3, 4), _F(8, 6))
    L = [_p(-.3, .33, "trois quarts", B)]
    L = [node(2.1, 1.45, "Lire, puis écrire en chiffres")]
    L += cells(4, 3, y=0, w=4.2, c=G) + [node(5.2, .33, r"$\frac{3}{4}$", G)]
    L += cells(6, 6, y=-1.0, w=4.2, c=G) + cells(6, 2, y=-1.8, w=4.2, c=G) + [node(5.2, -1.07, r"$\frac{8}{6}$", G)]
    L.append(_p(2.1, -2.45, "huit sixièmes : une unité et deux sixièmes", G))
    return pic(L)


def tr4362_q3_corrige():
    TRX["4362_q3"] = _F(8 - 3, 8)
    return disk_k(8, 3, 5, r"$8-3=5$ parts blanches (en vert) : $\frac{5}{8}$")


def tr4363_q3_corrige():
    TRX["4363_q3"] = (_F(5 - 2, 5), 5 - 2)
    L = [node(2.6, 1.45, "Ce qui reste à colorier")]
    L += cells(5, y=0, c=G, chosen={2, 3, 4}) + cells(5, 2, y=0, c=B)
    L += [line(2.08, -.3, 5.2, -.3, G), line(2.08, -.38, 2.08, -.22, G), line(5.2, -.38, 5.2, -.22, G)]
    L.append(node(3.64, -.75, r"\small 3 cases", G))
    L.append(node(2.6, -1.4, r"$\frac{2}{5}+\frac{3}{5}=\frac{5}{5}$", G))
    return pic(L)


def tr4365_q1_corrige():
    TRX["4365_q1"] = (_F(26, 52), _F(1, 3))
    L = [_p(2.6, 1.15, "trois morceaux, mais pas de même aire", B)]
    L.append(rf"\fill[{B}!23] (0,0) rectangle (2.6,.7);")
    for a, b in [(0, 2.6), (2.6, 3.9), (3.9, 5.2)]:
        L.append(rf"\draw[{B},line width=.8pt] ({a},0) rectangle ({b},.7);")
    L.append(_p(2.6, -.55, "un tiers : trois parts de même aire", G))
    L += cells(3, 1, y=-1.75, h=.7, c=G)
    L.append(node(2.6, -2.4, r"le bleu n'est pas $\frac{1}{3}$", G))
    return pic(L)


def tr4365_q2_corrige():
    TRX["4365_q2"] = (_F(1, 2), _F(1, 4))
    L = [node(2.6, 1.45, "Comparer les morceaux")]
    L.append(rf"\fill[{B}!23] (0,0) rectangle (2.6,.8);")
    L.append(rf"\draw[{B},line width=.8pt] (0,0) rectangle (2.6,.8);")
    L.append(node(3.1, .4, "$=$"))
    for a, b in [(3.6, 4.9), (4.9, 6.2)]:
        L.append(rf"\draw[{B},line width=.8pt] ({a},0) rectangle ({b},.8);")
    L += [_p(1.3, -.4, "la zone bleue", B), _p(4.9, -.4, "les deux blancs", B)]
    L.append(node(3.1, -1.1, r"bleu : $\frac{1}{2}$ ; chaque blanc : $\frac{1}{4}$", G))
    return pic(L)


def tr4366_q3_corrige():
    data = [(9, 8), (5, 6), (12, 12), (20, 19)]
    res = []
    L = [_p(0, .4, "fraction"), _p(1.9, .4, "haut et bas"), _p(4.2, .4, "par rapport à 1")]
    L.append(line(-.6, .1, 5.2, .1, B))
    for i, (a, d) in enumerate(data):
        y = -.45 - i * .75
        s = ">" if a > d else ("<" if a < d else "=")
        res.append(s)
        L += [node(0, y, rf"$\frac{{{a}}}{{{d}}}$"), node(1.9, y, f"${a}{s}{d}$", B), node(4.2, y, rf"$\frac{{{a}}}{{{d}}}{s}1$", G)]
    TRX["4366_q3"] = res
    return pic(L)


def tr4368_q2_corrige():
    TRX["4368_q2"] = (divmod(23, 6), _F(23, 6) == 3 + _F(5, 6))
    return band(6, 23, True, r"$\frac{23}{6}=3+\frac{5}{6}$", 4)


def tr4368_q3_corrige():
    TRX["4368_q3"] = (_F(15, 5), _F(0, 5))
    L = [node(2.1, 1.45, "Paquets complets, aucune part en plus")]
    for j in range(3):
        L += cells(5, 5, y=-j * .85, w=4.2, c=G)
    L.append(node(5.3, -.52, r"$\frac{15}{5}=3$", G))
    L += cells(5, 0, y=-3.0, w=4.2)
    L.append(node(5.3, -2.67, r"$\frac{0}{5}=0$", G))
    return pic(L)


def tr4369_q2_corrige():
    TRX["4369_q2"] = ((_F(17, 5), 3 < _F(17, 5) < 4), (_F(16, 3), 5 < _F(16, 3) < 6))
    L = [node(2.9, 1.5, "Placer entre deux entiers")]
    L += _axe(0, 6, .95, [(_F(17, 5), r"$\frac{17}{5}$", G), (_F(16, 3), r"$\frac{16}{3}$", G)])
    L.append(node(2.9, -1.05, r"$3<\frac{17}{5}<4$ et $5<\frac{16}{3}<6$", G))
    return pic(L)


def tr4370_q3_corrige():
    TRX["4370_q3"] = (4 * _F(7, 4), 4 * 7)
    L = []
    for r in range(4):
        y = -r * .75
        L.append(_p(-.95, y + .27, f"enfant {r + 1}", B))
        L += cells(4, 4, y=y, w=2.0, h=.55, c=G) + cells(4, 3, x=2.3, y=y, w=2.0, h=.55, c=G)
        L.append(node(5.05, y + .27, r"$\frac{7}{4}$", G))
    L.append(node(2.0, -3.25, r"$4\times\frac{7}{4}=\frac{28}{4}=7$ galettes", G))
    return pic(L)


def tr4373_q3_corrige():
    TRX["4373_q3"] = (20 - 5, _F(15, 20) == _F(3, 4))
    L = [node(2.6, 1.25, "Ce qui reste blanc")]
    L += cells(20, 5, y=0, h=.26, c=B)
    for g in (1, 2, 3):
        a, b = g * 1.3 + .04, (g + 1) * 1.3 - .04
        L += [line(a, -.28, b, -.28, G), line(a, -.36, a, -.2, G), line(b, -.36, b, -.2, G)]
    L.append(node(3.25, -.7, r"\small 3 groupes de 5 : 15 carreaux", G))
    L.append(node(2.6, -1.35, r"$\frac{15}{20}=\frac{3}{4}$", G))
    return pic(L)


def tr4376_q3_corrige():
    TRX["4376_q3"] = (12 // 2, 12 // 4)
    L = [node(2.9, 2.75, "La même plaque B")]
    for k, (titre, n) in enumerate([("moitié : 6 carreaux", 6), ("quart : 3 carreaux", 3)]):
        x0 = k * 3.3
        for j in range(3):
            L += cells(4, x=x0, y=j * .6, w=2.4, h=.6, c=G, chosen={i for i in range(4) if j * 4 + i < n})
        L.append(_p(x0 + 1.2, -.4, titre, G))
    L.append(node(2.9, -1.05, r"$6>3$ : $\frac{1}{2}>\frac{1}{4}$", G))
    return pic(L)


def tr4374_q3_corrige():
    TRX["4374_q3"] = (_F(23, 4), 5 < _F(23, 4) < 6, _F(8, 4))
    L = [node(2.9, 1.5, "Le ruban et la proposition de Noé")]
    L += _axe(0, 6, .95, [(_F(23, 4), r"$\frac{23}{4}$", G), (_F(8, 4), r"$\frac{8}{4}$", _O)])
    L.append(node(2.9, -1.05, r"$5<\frac{23}{4}<6$ ; $\frac{8}{4}=2$ oublie les 5 unités", G))
    return pic(L)


NOUVELLES = ("cours_droite", "cours_entier", "tr4362_q2_corrige", "tr4362_q3_corrige", "tr4363_q3_corrige",
             "tr4365_q1_corrige", "tr4365_q2_corrige", "tr4366_q3_corrige", "tr4368_q2_corrige", "tr4368_q3_corrige",
             "tr4369_q2_corrige", "tr4370_q3_corrige", "tr4373_q3_corrige", "tr4376_q3_corrige", "tr4374_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
