# -*- coding: utf-8 -*-
r"""Figures du quiz « Carrés et racines carrées » (4e, notion 254).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : bleu marine = données, orange = pièges et valeurs
écartées, vert foncé = éléments de réponse (corrigés seulement). Carrés et droites graduées à l'échelle.
Figure du contexte de l'épreuve sans vert et sans réponse ; largeur ≤ 7 cm.
"""
import importlib.util
from math import sqrt
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig254_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, carre, _pile, _rangs, _carre_unite = _cours.f, _cours.carre, _cours._pile, _cours._rangs, _cours._carre_unite
VERT, ORANGE = _cours.VERT, _cours.ORANGE   # otGreenDark, otOrange!85!black

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  cel/.style={text=otInk,inner sep=1pt},
  celP/.style={text=otInk,inner sep=1pt,font=\small},
  tabT/.style={otNavy,line width=.6pt},
}
"""

FIGURES = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py


def tz(*corps):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]", *[c for c in corps if c], r"\end{tikzpicture}"])


def notes(x, y, lignes, dy=.55):
    """lignes : (texte, style) l'une sous l'autre."""
    return "\n".join(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes))


def etiq(x, y, t, coul="otInk", anc="west", st=""):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt%s] at (%s,%s) {%s};" % (anc, coul, ("," + st) if st else "", f(x), f(y), t)


def tableau(lignes, larg, h=.55, verts=(), oranges=(), style="cel"):
    """Tableau : première ligne en en-tête (fond bleu clair) ; cases « verts » en vert, « oranges » en orange."""
    xs = [0.0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = []
    for i, lig in enumerate(lignes):
        for j, t in enumerate(lig):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            st = style
            if (i, j) in verts:
                s.append(r"\fill[otGreen!14] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
                st = style + ",text=otGreenDark"
            elif (i, j) in oranges:
                st = style + ",text=otOrange!85!black"
            elif i == 0:
                s.append(r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
                st = style + ",text=otNavy"
            if t:
                s.append(r"\node[%s] at (%s,%s) {%s};" % (st, f((x0 + x1) / 2), f((y0 + y1) / 2), t))
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s.append(r"\draw[tabT] (0,%s) -- (%s,%s);" % (f(-h * i), f(xs[-1]), f(-h * i)))
    for x in xs:
        s.append(r"\draw[tabT] (%s,0) -- (%s,%s);" % (f(x), f(x), f(bas)))
    return "\n".join(s), xs[-1], bas


def droite(lo, hi, U, pas, labels, x0=.3, y=0.0):
    """Axe de lo à hi (U cm par unité), graduations tous les pas, labels = {valeur: texte} ; renvoie (code, X)."""
    X = lambda v: x0 + U * (v - lo)
    s = [r"\draw[axe] (%s,%s) -- (%s,%s);" % (f(X(lo) - .25), f(y), f(X(hi) + .45), f(y))]
    n = round((hi - lo) / pas)
    for k in range(n + 1):
        v = lo + k * pas
        s.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(X(v)), f(y - .07), f(X(v)), f(y + .07)))
    for v, t in labels.items():
        s.append(r"\node[gradTexte] at (%s,%s) {%s};" % (f(X(v)), f(y - .17), t))
    return "\n".join(s), X


def pt(x, y, coul, r=2.5):
    return r"\fill[%s] (%s,%s) circle (%spt);" % (coul, f(x), f(y), f(r))


def trois_carres(cotes, aires, titres, cotes_txt, k, signes=("$+$", "$=$"), gap=.62, verts=(2,), aire_dessus=()):
    """Trois carrés posés en bas, signes entre eux ; le carré d'indice dans verts est en vert (réponse)."""
    s, x, xs = [], 0.0, []
    for i, (c, a, t, ct) in enumerate(zip(cotes, aires, titres, cotes_txt)):
        cc = c * k
        v = i in verts
        s.append(carre(x, cc, None if i in aire_dessus else a, ct, VERT if v else "otInk",
                       "otGreen!16" if v else "otSky", VERT if v else "otNavy", titre=None, dessous=True))
        haut = cc + .1
        if i in aire_dessus:
            s.append(r"\node[anchor=south,text=otNavy,inner sep=1pt] at (%s,%s) {%s};" % (f(x + cc / 2), f(cc + .08), a))
            haut = cc + .55
        s.append(r"\node[titre,anchor=south] at (%s,%s) {%s};" % (f(x + cc / 2), f(haut), t))
        xs.append((x, cc))
        x += cc + gap
        if i < 2:
            s.append(r"\node[text=otInk,font=\large] at (%s,%s) {%s};" % (f(x - gap / 2), f(.55), signes[i]))
    return s, x - gap


# ====================================================================== épreuve
K_CTX = .58


def f_contexte():
    s, _ = trois_carres([1.6, 3, sqrt(14)], [r"?", r"$9$ m²", r"$14$ m²"], ["potager A", "potager B", "potager C"],
                        [r"$1{,}6$ m", r"côté ?", r"côté ?"], K_CTX, signes=("", ""), gap=.75, verts=())
    DONNEES["contexte"] = {"A": 1.6, "B": 9, "C": 14}
    return tz(*s)


FIGURES["x_contexte"] = f_contexte()


def f_x1():
    k = 1.6
    c, u = 1.6 * k, 1.0 * k
    s = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(c), f(c)),
         r"\fill[otGreen!16] (0,0) rectangle (%s,%s);" % (f(c), f(c)),
         r"\draw[otNavy!60,line width=.6pt] (%s,0) -- (%s,%s) (0,%s) -- (%s,%s);" % (f(u), f(u), f(c), f(u), f(c), f(u)),
         r"\draw[otGreenDark,line width=1pt] (0,0) rectangle (%s,%s);" % (f(c), f(c))]
    for (x, y), t in (((u / 2, u / 2), r"$1$"), (((u + c) / 2, u / 2), r"$0{,}6$"), ((u / 2, (u + c) / 2), r"$0{,}6$"),
                      (((u + c) / 2, (u + c) / 2), r"$0{,}36$")):
        s.append(r"\node[text=otNavy,inner sep=1pt] at (%s,%s) {%s};" % (f(x), f(y), t))
    s.append(r"\draw[cote] (0,-.3) -- (%s,-.3);" % f(u))
    s.append(r"\node[anchor=north,text=otInk,inner sep=1pt] at (%s,-.38) {$1$};" % f(u / 2))
    s.append(r"\draw[cote] (%s,-.3) -- (%s,-.3);" % (f(u), f(c)))
    s.append(r"\node[anchor=north,text=otInk,inner sep=1pt] at (%s,-.38) {$0{,}6$};" % f((u + c) / 2))
    s.append(notes(c + .35, c - .1, [(r"côté $1{,}6$ m", "noteN"), (r"$1 + 0{,}6 + 0{,}6 + 0{,}36$", "noteN"),
                                     (r"$1{,}6^2 = 2{,}56$ m²", "noteV")], dy=.62))
    DONNEES["x1"] = {"cote": 1.6, "morceaux": (1, 0.6, 0.6, 0.36)}
    return tz(*s)


FIGURES["x1_corrige"] = f_x1()


def f_x2():
    k = .7
    c = 3 * k
    s = [r"\fill[otGreen!16] (0,0) rectangle (%s,%s);" % (f(c), f(c))]
    for i in range(1, 3):
        s.append(r"\draw[otNavy!40,line width=.45pt] (%s,0) -- (%s,%s) (0,%s) -- (%s,%s);" % (f(i * k), f(i * k), f(c), f(i * k), f(c), f(i * k)))
    s.append(r"\draw[otGreenDark,line width=1pt] (0,0) rectangle (%s,%s);" % (f(c), f(c)))
    s.append(r"\draw[cote] (0,-.3) -- (%s,-.3);" % f(c))
    s.append(r"\node[anchor=north,text=otGreenDark,inner sep=1pt] at (%s,-.38) {$\sqrt{9} = 3$ m};" % f(c / 2))
    s.append(r"\node[titre,anchor=south] at (%s,%s) {$9$ carrés de $1$ m²};" % (f(c / 2), f(c + .1)))
    s.append(notes(c + .4, c - .15, [(r"$3^2 = 9$ : côté $3$ m", "noteV"),
                                     (r"$4{,}5 = 9 \div 2$ : la moitié,", "noteO"),
                                     (r"et $4{,}5^2 = 20{,}25 \neq 9$", "noteO")], dy=.6))
    DONNEES["x2"] = {"cote": 3, "carreaux": 9}
    return tz(*s)


FIGURES["x2_corrige"] = f_x2()

FIGURES["x3_corrige"] = _rangs(["9", "14", "16"], ["3", r"\sqrt{14}", "4"], cle=1, w=1.7,
                               conclu=r"$3 < \sqrt{14} < 4$")


def zoom_dixieme(lo, r, nom, mi_txt, notes_, U=50.0):
    """Droite de lo à lo + 0,1 graduée au centième ; point vert r ; milieu en orange."""
    hi = lo + .1
    c, X = droite(lo, hi, U, .01, {lo: r"$%s$" % _v(lo, 1), hi: r"$%s$" % _v(hi, 1)})
    s = [c,
         r"\draw[%s,line width=.8pt] (%s,-.13) -- (%s,.13);" % (ORANGE, f(X(lo + .05)), f(X(lo + .05))),
         r"\node[gradTexte,text=%s] at (%s,-.17) {%s};" % (ORANGE, f(X(lo + .05)), mi_txt),
         pt(X(r), 0, VERT, 2.8),
         r"\node[anchor=south,text=%s,inner sep=1.5pt] at (%s,.12) {%s};" % (VERT, f(X(r)), nom)]
    s.append(notes(-.1, -.8, notes_, dy=.62))
    return s


def _v(v, k):
    return (("%." + str(k) + "f") % v).replace(".", "{,}")


FIGURES["x4_corrige"] = tz(*zoom_dixieme(3.7, sqrt(14), r"$\sqrt{14}$", r"$3{,}75$",
                                         [(r"$3{,}7^2 = 13{,}69 < 14 < 14{,}44 = 3{,}8^2$", "noteN"),
                                          (r"$3{,}75^2 = 14{,}062\,5 > 14$ : plus près de $3{,}7$", "noteN"),
                                          (r"$\sqrt{14} \approx 3{,}7$", "noteV")], U=55.0))


def f_x5():
    c, X = droite(-3, 3, .95, 1, {v: r"$%d$" % v for v in range(-3, 4)})
    s = [c, pt(X(-2.7), 0, ORANGE), pt(X(2.7), 0, VERT, 2.8),
         r"\node[anchor=south,text=%s,inner sep=1.5pt] at (%s,.12) {$-2{,}7$};" % (ORANGE, f(X(-2.7))),
         r"\node[anchor=south,text=%s,inner sep=1.5pt] at (%s,.12) {$2{,}7$};" % (VERT, f(X(2.7))),
         notes(-.1, -.7, [(r"$2{,}7^2 = 7{,}29$ et $(-2{,}7)^2 = 7{,}29$", "noteN"),
                          (r"$-2{,}7$ : écarté, une longueur est positive", "noteO"),
                          (r"$c = 2{,}7$ m", "noteV")], dy=.6)]
    DONNEES["x5"] = {"solutions": (-2.7, 2.7)}
    return tz(*s)


FIGURES["x5_corrige"] = f_x5()


def f_x6():
    k = .26
    c = 9 * k
    s = []
    for i in range(2):
        s.append(r"\draw[otNavy,line width=.9pt,fill=otSky] (%s,0) rectangle (%s,%s);" % (f(i * c), f((i + 1) * c), f(c)))
        s.append(r"\node[text=otNavy] at (%s,%s) {$c^2$};" % (f((i + .5) * c), f(c / 2)))
        s.append(r"\draw[cote] (%s,-.3) -- (%s,-.3);" % (f(i * c + .02), f((i + 1) * c - .02)))
        s.append(r"\node[anchor=north,text=otGreenDark,inner sep=1pt] at (%s,-.38) {$c = 9$ m};" % f((i + .5) * c))
    s.append(r"\draw[accol] (0,%s) -- (%s,%s);" % (f(c + .12), f(2 * c), f(c + .12)))
    s.append(r"\node[anchor=south,text=otInk] at (%s,%s) {aire totale $162$ m²};" % (f(c), f(c + .32)))
    s.append(notes(-.1, -1.0, [(r"$2c^2 = 162$, donc $c^2 = 81$", "noteN"),
                               (r"$c = \sqrt{81} = 9$ m ($-9$ écarté)", "noteV")], dy=.6))
    DONNEES["x6"] = {"cote": 9, "nb": 2, "aire": 162}
    return tz(*s)


FIGURES["x6_corrige"] = f_x6()


def f_x7():
    s, w = trois_carres([1.6, 3, 3.4], [r"$2{,}56$", r"$9$", r"$11{,}56$"], ["A", "B", "G"],
                        [r"$1{,}6$", r"$3$", r"$3{,}4$"], .62, aire_dessus=(0,))
    s.append(notes(-.1, -1.05, [(r"aires : $2{,}56 + 9 = 11{,}56$ m²", "noteN"),
                                (r"côté : $\sqrt{11{,}56} = 3{,}4$ m", "noteV"),
                                (r"$1{,}6 + 3 = 4{,}6 \neq 3{,}4$", "noteO")], dy=.58))
    DONNEES["x7"] = {"cotes": (1.6, 3, 3.4)}
    return tz(*s)


FIGURES["x7_corrige"] = f_x7()


def f_x8():
    s, w = trois_carres([3, sqrt(14), sqrt(23)], [r"$9$", r"$14$", r"$23$"], ["B", "C", "H"],
                        [r"$3$", r"$\sqrt{14}$", r"$\sqrt{23} \approx 4{,}8$"], .43)
    s.append(notes(-.1, -1.1, [(r"aires : $9 + 14 = 23$ m²", "noteN"),
                               (r"côté : $\sqrt{23} \approx 4{,}8$ m", "noteV"),
                               (r"$3 + \sqrt{14} \approx 6{,}7 \neq \sqrt{23}$", "noteO")], dy=.6))
    DONNEES["x8"] = {"aires": (9, 14, 23)}
    return tz(*s)


FIGURES["x8_corrige"] = f_x8()


# ====================================================================== quiz 1
FIGURES["a1_corrige"] = _pile([(r"$(-9)^2$", "otNavy"), (r"$(-9) \times (-9)$", "otNavy"), (r"$81$", VERT)],
                              (r"le carré porte sur $-9$", r"même signe : positif"), dy=1.05)

FIGURES["a2_corrige"] = _carre_unite(10, 7, r"$0{,}7$", [(r"$7 \times 7 = 49$ cases", "otInk"), (r"sur $100$ cases", "otInk"),
                                                         (r"$0{,}7^2 = 0{,}49$", VERT)])


def f_a3():
    lignes = [["expression", "calcul", "valeur"],
              [r"$-4^2$", r"$-(4 \times 4)$", r"$-16$"],
              [r"$(-4)^2$", r"$(-4) \times (-4)$", r"$16$"],
              [r"$2 \times 4^2$", r"$2 \times 16$", r"$32$"],
              [r"$(2 \times 4)^2$", r"$8 \times 8$", r"$64$"]]
    c, _, _ = tableau(lignes, [2.0, 2.7, 1.3], h=.6, verts={(i, 2) for i in range(1, 5)})
    DONNEES["a3"] = [(-16, "-4**2"), (16, "(-4)**2"), (32, "2*4**2"), (64, "(2*4)**2")]
    return tz(c)


FIGURES["a3_corrige"] = f_a3()


def f_a4():
    k = 1.9
    s = [carre(0, 1.3 * k, r"aire $1{,}69$", r"$\sqrt{1{,}69} = 1{,}3$", VERT, "otGreen!16", VERT, dessous=True),
         notes(1.3 * k + .4, 1.3 * k - .1, [(r"$13 \times 13 = 169$", "noteN"), (r"$1{,}3 \times 1{,}3 = 1{,}69$", "noteV")], dy=.62)]
    DONNEES["a4"] = {"aire": 1.69, "cote": 1.3}
    return tz(*s)


FIGURES["a4_corrige"] = f_a4()


def f_a5():
    lignes = [["écriture", "ce qu'elle vaut"],
              [r"$\sqrt{-25}$", r"n'existe pas : un carré est $\geq 0$"],
              [r"$\sqrt{0{,}81}$", r"$0{,}9$, car $0{,}9^2 = 0{,}81$"],
              [r"$\sqrt{144 + 25}$", r"$\sqrt{169} = 13$"],
              [r"$\sqrt{144} + \sqrt{25}$", r"$12 + 5 = 17$"],
              [r"$\left(\sqrt{11}\right)^2$", r"$11$"]]
    c, _, _ = tableau(lignes, [2.4, 4.2], h=.66, verts={(1, 1), (3, 1), (5, 1)}, oranges={(2, 1), (4, 1)}, style="celP")
    return tz(c)


FIGURES["a5_corrige"] = f_a5()


# ====================================================================== quiz 2
FIGURES["b1_corrige"] = _rangs(["49", "57", "64"], ["7", r"\sqrt{57}", "8"], cle=1, w=1.7, conclu=r"$7 < \sqrt{57} < 8$")

FIGURES["b2_corrige"] = _rangs(["53", "53{,}29"], [r"\sqrt{53}", "7{,}3"], cle=0, w=2.0, titres=("carrés", "nombres"),
                               conclu=r"$\sqrt{53} < 7{,}3$")

FIGURES["b3_corrige"] = tz(*zoom_dixieme(12.2, sqrt(150), r"$\sqrt{150}$", r"$12{,}25$",
                                         [(r"$12{,}2^2 = 148{,}84 < 150 < 151{,}29 = 12{,}3^2$", "noteN"),
                                          (r"$12{,}25^2 = 150{,}062\,5 > 150$", "noteN"),
                                          (r"$\sqrt{150} \approx 12{,}2$", "noteV")], U=55.0))


def f_b4():
    c, X = droite(6, 7, 5.6, .1, {6: r"$6$", 6.3: r"$6{,}3$", 6.4: r"$6{,}4$", 7: r"$7$"})
    s = [r"\draw[otGreen!45,line width=5pt,line cap=butt] (%s,0) -- (%s,0);" % (f(X(6.3)), f(X(6.4))), c,
         pt(X(sqrt(40)), 0, VERT, 2.8),
         r"\node[anchor=south,text=%s,inner sep=1.5pt] at (%s,.14) {$\sqrt{40}$};" % (VERT, f(X(sqrt(40))))]
    s.append(notes(-.1, -.75, [(r"$6^2 = 36 < 40 < 49 = 7^2$", "noteN"),
                               (r"$6{,}3^2 = 39{,}69 < 40 < 40{,}96 = 6{,}4^2$", "noteN"),
                               (r"$6{,}3 < \sqrt{40} < 6{,}4$", "noteV")], dy=.6))
    DONNEES["b4"] = {"entiers": (6, 7), "dixiemes": (6.3, 6.4)}
    return tz(*s)


FIGURES["b4_corrige"] = f_b4()


def f_b5():
    lignes = [["nombre", "son carré", "comparé à $28$"],
              [r"$5$", r"$25$", r"$< 28$"],
              [r"$5{,}29$", r"$27{,}984\,1$", r"$\neq 28$"],
              [r"$5{,}3$", r"$28{,}09$", r"$> 28$"],
              [r"$\sqrt{29}$", r"$29$", r"$> 28$"]]
    c, _, bas = tableau(lignes, [1.6, 2.2, 2.4], h=.6, oranges={(2, 2)})
    s = [c, notes(-.05, bas - .12, [(r"$5 < \sqrt{28} < 5{,}3$ et $\sqrt{28} < \sqrt{29}$", "noteV"),
                                    (r"$\sqrt{28} \approx 5{,}29$, jamais « $=$ »", "noteV")], dy=.58)]
    DONNEES["b5"] = {"nombres": (5, 5.29, 5.3), "carres": (25, 27.9841, 28.09)}
    return tz(*s)


FIGURES["b5_corrige"] = f_b5()


# ====================================================================== quiz 3
def f_c1():
    c, X = droite(-10, 10, .3, 1, {-9: r"$-9$", 0: r"$0$", 9: r"$9$"})
    s = [c, pt(X(-9), 0, VERT, 2.8), pt(X(9), 0, VERT, 2.8)]
    for a, b in ((-9, 0), (0, 9)):
        s.append(r"\draw[cote] (%s,.35) -- (%s,.35);" % (f(X(a)), f(X(b))))
        s.append(r"\node[anchor=south,text=otInk,inner sep=1pt] at (%s,.42) {distance $9$};" % f((X(a) + X(b)) / 2))
    s.append(notes(-.1, -.7, [(r"$(-9)^2 = 81$ et $9^2 = 81$", "noteV"), (r"deux solutions : $-9$ et $9$", "noteV")], dy=.55))
    DONNEES["c1"] = {"solutions": (-9, 9)}
    return tz(*s)


FIGURES["c1_corrige"] = f_c1()


def f_c2():
    c, X = droite(-20, 20, .15, 4, {-16: r"$-16$", 0: r"$0$", 16: r"$16$"})
    s = [r"\draw[otGreen!45,line width=5pt,line cap=butt] (%s,0) -- (%s,0);" % (f(X(0)), f(X(20) + .3)), c,
         pt(X(-16), 0, ORANGE, 2.8), pt(X(16), 0, "otNavy"),
         r"\node[anchor=south,text=%s,inner sep=1.5pt] at (%s,.14) {les carrés : $x^2 \geq 0$};" % (VERT, f(X(10))),
         r"\node[anchor=south,text=%s,inner sep=1.5pt] at (%s,.14) {aucun carré};" % (ORANGE, f(X(-12)))]
    s.append(notes(-.1, -.7, [(r"$4^2 = 16$ et $(-4)^2 = 16$, jamais $-16$", "noteN"),
                              (r"$x^2 = -16$ : aucune solution", "noteV")], dy=.55))
    return tz(*s)


FIGURES["c2_corrige"] = f_c2()

FIGURES["c3_corrige"] = _pile([(r"$5x^2 = 320$", "otNavy"), (r"$x^2 = 64$", "otNavy"), (r"$x = 8$ ou $x = -8$", "otNavy"),
                               (r"solution positive : $8$", VERT)],
                              (r"diviser par $5$", r"$\sqrt{64} = 8$", r"garder le positif"), dy=1.05)


def f_c4():
    lignes = [["côtés (cm)", "petits carrés", "grand carré", "égal ?"],
              [r"$20$ ; $21$ ; $29$", r"$400 + 441 = 841$", r"$29^2 = 841$", "oui"],
              [r"$6$ ; $7$ ; $9$", r"$36 + 49 = 85$", r"$9^2 = 81$", "non"]]
    c, _, _ = tableau(lignes, [1.65, 2.35, 1.65, .95], h=.62, verts={(1, 3)}, oranges={(2, 3)}, style="celP")
    DONNEES["c4"] = [((20, 21, 29), True), ((6, 7, 9), False)]
    return tz(c)


FIGURES["c4_corrige"] = f_c4()


def f_c5():
    s, w = trois_carres([1.1, 6, 6.1], [r"$1{,}21$", r"$36$", r"$37{,}21$"], ["", "", ""],
                        [r"$1{,}1$", r"$6$", r"$6{,}1$"], .42, aire_dessus=(0,))
    s.append(notes(-.1, -1.05, [(r"aires : $1{,}21 + 36 = 37{,}21$ cm²", "noteN"),
                                (r"côté : $\sqrt{37{,}21} = 6{,}1$ cm", "noteV"),
                                (r"$1{,}1 + 6 = 7{,}1 \neq 6{,}1$", "noteO")], dy=.58))
    DONNEES["c5"] = {"cotes": (1.1, 6, 6.1)}
    return tz(*s)


FIGURES["c5_corrige"] = f_c5()
