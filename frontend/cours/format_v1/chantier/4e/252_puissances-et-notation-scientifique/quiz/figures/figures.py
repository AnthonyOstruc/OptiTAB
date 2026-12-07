# -*- coding: utf-8 -*-
r"""Figures du quiz « Puissances et notation scientifique » (4e, notion 252).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : bleu marine = données, orange = pièges et valeurs
écartées, vert foncé = éléments de réponse (corrigés seulement). Axes gradués à l'échelle (linéaire ou en
puissances de 10). Figure du contexte de l'épreuve sans vert et sans réponse ; largeur ≤ 7 cm.
"""
import importlib.util
from math import log10
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig252_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, _pile, _signe_puissance, sauts = _cours.f, _cours._pile, _cours._signe_puissance, _cours.sauts
_table = _cours._table
VERT, ORANGE = _cours.VERT, _cours.ORANGE   # otGreenDark, otOrange!85!black

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  cel/.style={text=otInk,inner sep=1pt},
  celP/.style={text=otInk,inner sep=1pt,font=\small},
  tabT/.style={otNavy,line width=.6pt},
  gradTexte/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,anchor=north,inner sep=1pt},
  bact/.style={draw=otNavy,fill=otSky,line width=.7pt,rounded corners=2.4pt},
}
"""

FIGURES = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py


def tz(*corps):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]", *[c for c in corps if c], r"\end{tikzpicture}"])


def notes(x, y, lignes, dy=.55):
    """lignes : (texte, style) l'une sous l'autre."""
    return "\n".join(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes))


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


def groupe(nombres, puissances, brut, final, note=None, dx=3.4):
    """Notation scientifique : les nombres ensemble, les puissances de 10 ensemble, puis on corrige (note orange)."""
    s = [r"\node[draw=otNavy,fill=otSky,line width=.8pt,rounded corners=3pt,inner sep=5pt,align=center] (n) at (0,0) {{\small nombres}\\[2pt]%s};" % nombres,
         r"\node[draw=otNavy,fill=otSky,line width=.8pt,rounded corners=3pt,inner sep=5pt,align=center] (p) at (%s,0) {{\small puissances de $10$}\\[2pt]%s};" % (f(dx), puissances),
         r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=5pt] (b) at (%s,-1.55) {%s};" % (f(dx / 2), brut),
         r"\draw[fleche] (n.south) -- (b.north west);", r"\draw[fleche] (p.south) -- (b.north east);",
         r"\node[draw=%s,line width=.9pt,rounded corners=3pt,inner sep=5pt,text=%s] (r) at (%s,-2.85) {%s};" % (VERT, VERT, f(dx / 2), final),
         r"\draw[fleche] (b.south) -- (r.north);"]
    if note:
        s.append(r"\node[anchor=west,text=%s,petit] at (%s,-2.2) {%s};" % (ORANGE, f(dx / 2 + .2), note))
    return tz(*s)


# ====================================================================== épreuve : la culture de bactéries
def bacterie(x, y, w=.52, h=.22):
    return r"\draw[bact] (%s,%s) rectangle (%s,%s);" % (f(x - w / 2), f(y - h / 2), f(x + w / 2), f(y + h / 2))


def f_contexte():
    cols = [(0.0, 1, r"$0$ min", r"$1$ bactérie"), (1.95, 2, r"$20$ min", r"$2$ bactéries"),
            (3.9, 4, r"$40$ min", r"$4$ bactéries")]
    s = []
    for x, nb, t, c in cols:
        ys = [(nb - 1) * .19 - .38 * i for i in range(nb)]
        for y in ys:
            s.append(bacterie(x, y))
        s.append(r"\node[anchor=south,text=otMuted,petit] at (%s,.85) {%s};" % (f(x), t))
        s.append(r"\node[anchor=north,text=otInk,petit] at (%s,-1.0) {%s};" % (f(x), c))
    for x0, x1 in ((0.0, 1.95), (1.95, 3.9)):
        s.append(r"\draw[fleche] (%s,0) -- (%s,0);" % (f(x0 + .42), f(x1 - .42)))
        s.append(r"\node[anchor=south,text=otMuted,petit] at (%s,.05) {$\times 2$};" % f((x0 + x1) / 2))
    s.append(r"\node[text=otMuted,font=\large] at (4.85,0) {$\ldots$};")
    # longueur d'une bactérie (dessin agrandi, pas à l'échelle)
    s.append(r"\draw[otMuted,line width=.5pt,{Stealth[length=1.4mm]}-{Stealth[length=1.4mm]}] (-.26,-.27) -- (.26,-.27);")
    s.append(r"\node[anchor=north,text=otMuted,petit] at (0,-.32) {$3$ µm};")
    DONNEES["contexte"] = {"temps": (0, 20, 40), "nombres": (1, 2, 4), "longueur_um": 3}
    return tz(*s)


FIGURES["x_contexte"] = f_contexte()


def f_x1():
    lignes = [["doublements"] + ["$%d$" % k for k in range(7)],
              ["durée (min)"] + ["$%d$" % (20 * k) for k in range(7)],
              ["bactéries"] + ["$%d$" % 2 ** k for k in range(7)]]
    s = _table(lignes, w0=2.35, w=.62, verts={(2, 6), (1, 6), (0, 6)})
    s.append(notes(0, -1.85, [(r"$2$ h $= 120$ min $= 6 \times 20$ min", "noteN"),
                              (r"$6$ doublements : $2^{6} = 64$ bactéries", "noteV")], dy=.55))
    DONNEES["x1"] = {"bacteries": [2 ** k for k in range(7)], "minutes": [20 * k for k in range(7)]}
    return tz(*s)


FIGURES["x1_corrige"] = f_x1()


def f_x2():
    u = .55
    X = lambda m: u * m / 20
    s = [r"\draw[axe] (-.1,0) -- (%s,0);" % f(X(200) + .4)]
    for k in range(11):
        s.append(r"\draw[grad] (%s,-.07) -- (%s,.07);" % (f(X(20 * k)), f(X(20 * k))))
    for m, t in ((0, r"$0$"), (60, r"$1$ h"), (120, r"$2$ h")):
        s.append(r"\node[gradTexte] at (%s,-.15) {%s};" % (f(X(m)), t))
    s.append(r"\fill[%s] (%s,0) circle (2.6pt);" % (VERT, f(X(200))))
    s.append(r"\node[gradTexte,text=%s] at (%s,-.15) {$3$ h $20$ min};" % (VERT, f(X(200))))
    s.append(r"\draw[decorate,decoration={brace,amplitude=4pt},otNavy,line width=.7pt] (0,.25) -- (%s,.25);" % f(X(200)))
    s.append(r"\node[anchor=south,text=otNavy,petit] at (%s,.42) {$10$ doublements de $20$ min};" % f(X(100)))
    s.append(notes(-.1, -.65, [(r"$10 \times 20 = 200$ min $= 3$ h $20$ min", "noteV"),
                               (r"$2^{10} = 32 \times 32 = 1\,024$", "noteV"),
                               (r"et non « $2$ h $00$ » : $1$ h $= 60$ min", "noteO")], dy=.55))
    DONNEES["x2"] = {"doublements": 10, "minutes": 200}
    return tz(*s)


FIGURES["x2_corrige"] = f_x2()

FIGURES["x3_corrige"] = _pile([(r"$2^{40} = \left(2^{10}\right)^{4}$", "otNavy"), (r"$\approx \left(10^{3}\right)^{4}$", "otNavy"),
                               (r"$= 10^{3 \times 4} = 10^{12}$", VERT)],
                              (r"$2^{10} = 1\,024 \approx 10^{3}$", r"exposants multipliés"), dy=1.2)


def f_x4():
    dy = .85
    rangs = [("milli", "m", -3), ("micro", "µ", -6), ("nano", "n", -9)]
    s = []
    for k, (nom, sym, n) in enumerate(rangs):
        y = -k * dy
        if n == -6:
            s.append(r"\node[pref,draw=%s,fill=otGreen!14] at (0,%s) {%s\enspace(%s)};" % (VERT, f(y), nom, sym))
        else:
            s.append(r"\node[pref] at (0,%s) {%s\enspace(%s)};" % (f(y), nom, sym))
        s.append(r"\node[anchor=west,text=%s] at (1.6,%s) {$10^{%d}$};" % (VERT if n == -6 else "otNavy", f(y), n))
        if k:
            s.append(r"\draw[fleche] (3.05,%s) to[bend left=55] (3.05,%s);" % (f(y + dy - .12), f(y + .12)))
            s.append(r"\node[anchor=west,text=otMuted,petit] at (3.32,%s) {$\div 1\,000$};" % f(y + dy / 2))
    s.append(notes(-1.35, -2.25, [(r"$3$ µm $= 3 \times 10^{-6}$ m $= 0{,}000\,003$ m", "noteV"),
                                  (r"milli : $10^{-3}$ ; nano : $10^{-9}$", "noteO")], dy=.55))
    return tz(*s)


FIGURES["x4_corrige"] = f_x4()

FIGURES["x5_corrige"] = _pile([(r"$L = 1\,024 \times 3 \times 10^{-6}$ m", "otNavy"), (r"$L = 3\,072 \times 10^{-6}$ m", "otNavy"),
                               (r"$L = 3{,}072 \times 10^{3} \times 10^{-6}$ m", "otNavy"), (r"$L = 3{,}072 \times 10^{-3}$ m", VERT)],
                              (r"$1\,024 \times 3 = 3\,072$", r"$3\,072 = 3{,}072 \times 10^{3}$", r"$3 + (-6) = -3$"), dy=1.1)


def f_x6():
    lignes = [["écriture", "notation scientifique ?"],
              [r"$1{,}07 \times 10^{9}$", r"oui : $1 \leq 1{,}07 < 10$"],
              [r"$10{,}7 \times 10^{8}$", r"non : $10{,}7 \geq 10$"]]
    c, _, bas = tableau(lignes, [2.2, 3.7], h=.6, verts={(1, 1)}, oranges={(2, 1)})
    s = [c, notes(-.05, bas - .15, [(r"exposants : $9 > 8$, donc", "noteN"),
                                    (r"$1{,}07 \times 10^{9} > 9{,}9 \times 10^{8}$", "noteV"),
                                    (r"$1{,}07 \times 10^{9} = 1\,070\,000\,000 > 10^{9}$", "noteV")], dy=.56)]
    return tz(*s)


FIGURES["x6_corrige"] = f_x6()

FIGURES["x7_corrige"] = groupe(r"$1{,}07 \times 3 = 3{,}21$", r"$10^{9} \times 10^{-6} = 10^{3}$", r"$3{,}21 \times 10^{3}$ m",
                               r"ordre de grandeur : $10^{3}$ m", note=r"$3{,}21 < 5$")


def f_x8():
    u = .55
    X = lambda e: .1 + u * e
    est, calc = log10(3e3), log10(3.21e9)
    s = [r"\draw[axe] (-.1,0) -- (%s,0);" % f(X(10) + .4)]
    for e in range(11):
        s.append(r"\draw[grad] (%s,-.07) -- (%s,.07);" % (f(X(e)), f(X(e))))
    for e in (0, 3, 6, 9):
        s.append(r"\node[gradTexte] at (%s,-.15) {$10^{%d}$};" % (f(X(e)), e))
    s.append(r"\fill[%s] (%s,0) circle (2.6pt);" % (VERT, f(X(est))))
    s.append(r"\fill[%s] (%s,0) circle (2.6pt);" % (ORANGE, f(X(calc))))
    s.append(r"\node[anchor=south,text=%s,inner sep=1.5pt] at (%s,.12) {$\approx 3 \times 10^{3}$ m};" % (VERT, f(X(est))))
    s.append(r"\node[anchor=south east,text=%s,inner sep=1.5pt] at (%s,.12) {$3{,}21 \times 10^{9}$ m};" % (ORANGE, f(X(calc) + .25)))
    s.append(r"\draw[%s,line width=.8pt,-{Stealth[length=1.8mm]}] (%s,.62) to[bend left=22] (%s,.62);" % (ORANGE, f(X(est)), f(X(calc))))
    s.append(r"\node[anchor=south,text=%s,petit] at (%s,1.2) {$\times 10^{6}$ : un million de fois trop};" % (ORANGE, f((X(est) + X(calc)) / 2)))
    s.append(notes(-.1, -.65, [(r"$10^{9} \times 3 \times 10^{-6} = 3 \times 10^{3}$ m", "noteV"),
                               (r"$10^{6}$ tapé au lieu de $10^{-6}$ : incohérent", "noteO")], dy=.55))
    DONNEES["x8"] = {"estimation": 3e3, "calculatrice": 3.21e9}
    return tz(*s)


FIGURES["x8_corrige"] = f_x8()


# ====================================================================== quiz 1 : puissances d'un nombre relatif
FIGURES["a1_corrige"] = tz(*_signe_puissance("-5", 3, "-125", r"$3$ facteurs négatifs, exposant impair : négatif"),
                           r"\node[anchor=north west,text=%s,petit] at (-.4,-.85) {et non $(-5) \times 3 = -15$};" % ORANGE)


def f_a2():
    vals = [("3^{2}", "9"), ("3^{1}", "3"), ("3^{0}", "1"), ("3^{-1}", r"\dfrac{1}{3}"), ("3^{-2}", r"\dfrac{1}{9}")]
    dx = 1.35
    s = []
    for i, (p, v) in enumerate(vals):
        bord, fond = (VERT, "otGreen!15") if i == 4 else ("otNavy", "otSky")
        s.append(r"\node[draw=%s,fill=%s,rounded corners=3pt,line width=.8pt,minimum width=1.05cm,minimum height=1.05cm,align=center,text=otInk] (b%d) at (%s,0) {$%s$\\[2pt]$= %s$};"
                 % (bord, fond, i, f(i * dx), p, v))
        if i:
            s.append(r"\draw[%s,line width=.8pt,-{Stealth[length=2mm]}] (b%d.north) to[out=50,in=130] (b%d.north);" % (ORANGE, i - 1, i))
            s.append(r"\node[anchor=south,text=%s,font=\small] at (%s,.95) {$\div 3$};" % (ORANGE, f(i * dx - dx / 2)))
    s.append(r"\node[anchor=north,text=%s] at (%s,-.8) {$3^{-2} = \dfrac{1}{3^{2}} = \dfrac{1}{9}$ : un nombre positif};" % (VERT, f(2 * dx)))
    DONNEES["a2"] = {"base": 3, "exposants": (2, 1, 0, -1, -2)}
    return tz(*s)


FIGURES["a2_corrige"] = f_a2()


def f_a3():
    lignes = [["expression", "calcul", "valeur"],
              [r"$-6^2$", r"$-(6 \times 6)$", r"$-36$"],
              [r"$(-6)^2$", r"$(-6) \times (-6)$", r"$36$"],
              [r"$(-1)^{7}$", r"$7$ facteurs $-1$ : impair", r"$-1$"],
              [r"$6^{0}$", r"exposant $0$", r"$1$"]]
    c, _, _ = tableau(lignes, [1.9, 3.55, 1.15], h=.6, verts={(i, 2) for i in range(1, 5)})
    DONNEES["a3"] = [(-36, "-6**2"), (36, "(-6)**2"), (-1, "(-1)**7"), (1, "6**0")]
    return tz(c)


FIGURES["a3_corrige"] = f_a3()

FIGURES["a4_corrige"] = _pile([(r"$E = 6 - 2 \times (-3)^3$", "otNavy"), (r"$E = 6 - 2 \times (-27)$", "otNavy"),
                               (r"$E = 6 - (-54)$", "otNavy"), (r"$E = 6 + 54 = 60$", VERT)],
                              (r"la puissance d'abord", r"puis la multiplication", r"soustraire $-54$, c'est ajouter $54$"), dy=1.05)


def f_a5():
    lignes = [["écriture", "ce qu'elle vaut"],
              [r"$(-7)^{10}$", r"positif : exposant $10$ pair"],
              [r"$(-7)^{9}$", r"négatif : exposant $9$ impair"],
              [r"$2^{-4}$", r"$\dfrac{1}{2^{4}} = \dfrac{1}{16}$, et non $-16$"],
              [r"$(-9)^{0}$", r"$1$, car $-9 \neq 0$"]]
    c, _, _ = tableau(lignes, [1.7, 4.4], h=.72, verts={(1, 1), (3, 1), (4, 1)}, oranges={(2, 1)}, style="celP")
    return tz(c)


FIGURES["a5_corrige"] = f_a5()


# ====================================================================== quiz 2 : puissances de 10 et préfixes
FIGURES["b1_corrige"] = _pile([(r"$10^{8} \times 10^{-5}$", "otNavy"), (r"$10^{8 + (-5)}$", "otNavy"), (r"$10^{3}$", VERT)],
                              (r"produit : on additionne", r"$8 + (-5) = 3$"), dy=1.1)

FIGURES["b2_corrige"] = _pile([(r"$\dfrac{10^{-4}}{10^{-6}}$", "otNavy"), (r"$10^{-4 - (-6)}$", "otNavy"), (r"$10^{2}$", VERT)],
                              (r"quotient : on soustrait", r"$-4 - (-6) = 2$"), dy=1.7)


def f_b3():
    lignes = [["valeur", "préfixe", "en watts"],
              [r"$4$ GW", r"giga : $10^{9}$", r"$4 \times 10^{9}$ W"],
              [r"$4$ MW", r"méga : $10^{6}$", r"$4 \times 10^{6}$ W"],
              [r"$4$ mW", r"milli : $10^{-3}$", r"$4 \times 10^{-3}$ W"],
              [r"$4$ µW", r"micro : $10^{-6}$", r"$4 \times 10^{-6}$ W"]]
    c, _, _ = tableau(lignes, [1.4, 2.3, 2.5], h=.6, verts={(i, 2) for i in range(1, 5)})
    DONNEES["b3"] = {"G": 9, "M": 6, "m": -3, "µ": -6}
    return tz(c)


FIGURES["b3_corrige"] = f_b3()

FIGURES["b4_corrige"] = _pile([(r"$25$ µm", "otNavy"), (r"$25 \times 10^{-6}$ m", "otNavy"),
                               (r"$25 \times 10^{-6} \times 10^{3}$ mm", "otNavy"), (r"$25 \times 10^{-3}$ mm $= 0{,}025$ mm", VERT)],
                              (r"micro $= 10^{-6}$", r"$1$ m $= 10^{3}$ mm", r"$-6 + 3 = -3$"), dy=1.05)

FIGURES["b5_corrige"] = _pile([(r"$F = \dfrac{10^{3} \times \left(10^{-2}\right)^{4}}{10^{-7}}$", "otNavy"),
                               (r"$F = \dfrac{10^{3} \times 10^{-8}}{10^{-7}}$", "otNavy"),
                               (r"$F = \dfrac{10^{-5}}{10^{-7}}$", "otNavy"), (r"$F = 10^{2}$", VERT)],
                              (r"$-2 \times 4 = -8$", r"$3 + (-8) = -5$", r"$-5 - (-7) = 2$"), dy=1.55)


# ====================================================================== quiz 3 : notation scientifique et ordres de grandeur
FIGURES["c1_corrige"] = tz(*sauts(["0", "0", "0", "0", "4", "9"], 1, 5, r"$4$ rangs vers la droite",
                                  r"$0{,}000\,49 = 4{,}9 \times 10^{-4}$\\{\small nombre inférieur à $1$ : exposant négatif}"))

FIGURES["c2_corrige"] = groupe(r"$9 \times 6 = 54$", r"$10^{5} \times 10^{-8} = 10^{-3}$", r"$54 \times 10^{-3}$",
                               r"$5{,}4 \times 10^{-2}$ : $n = -2$", note=r"$54 = 5{,}4 \times 10^{1}$")


def f_c3():
    lignes = [["nombre", "exposant", "rang"],
              [r"$7{,}5 \times 10^{-4}$", r"$-4$", r"$1$"],
              [r"$9{,}6 \times 10^{-3}$", r"$-3$", r"$2$"],
              [r"$8{,}1 \times 10^{-2}$", r"$-2$", r"$3$"],
              [r"$2{,}3 \times 10^{-1}$", r"$-1$", r"$4$"]]
    c, _, bas = tableau(lignes, [2.4, 1.6, 1.2], h=.6, verts={(i, 2) for i in range(1, 5)})
    s = [c, notes(-.05, bas - .15, [(r"l'exposant décide d'abord :", "noteN"),
                                    (r"$-4 < -3 < -2 < -1$", "noteV"),
                                    (r"pas $2{,}3 < 7{,}5 < 8{,}1 < 9{,}6$", "noteO")], dy=.55)]
    DONNEES["c3"] = [(7.5, -4), (9.6, -3), (8.1, -2), (2.3, -1)]
    return tz(*s)


FIGURES["c3_corrige"] = f_c3()


def f_c4():
    u = .55   # cm pour 1 000 kg
    X = lambda m: u * m / 1000
    s = [r"\draw[axe] (-.1,0) -- (%s,0);" % f(X(10000) + .4)]
    for k in range(11):
        s.append(r"\draw[grad] (%s,-.07) -- (%s,.07);" % (f(X(1000 * k)), f(X(1000 * k))))
    s.append(r"\node[gradTexte] at (0,-.15) {$0$};")
    s.append(r"\node[gradTexte] at (%s,-.15) {$10^{3}$};" % f(X(1000)))
    s.append(r"\draw[%s,line width=.8pt] (%s,-.14) -- (%s,.14);" % (ORANGE, f(X(5000)), f(X(5000))))
    s.append(r"\node[gradTexte,text=%s] at (%s,-.15) {$5 \times 10^{3}$};" % (ORANGE, f(X(5000))))
    s.append(r"\node[gradTexte,text=%s] at (%s,-.15) {$10^{4}$};" % (VERT, f(X(10000))))
    s.append(r"\fill[otNavy] (%s,0) circle (2.6pt);" % f(X(6000)))
    s.append(r"\node[anchor=south,text=otNavy,inner sep=1.5pt] at (%s,.12) {$6 \times 10^{3}$};" % f(X(6000)))
    s.append(r"\draw[%s,line width=.8pt,-{Stealth[length=1.8mm]}] (%s,.62) to[bend left=30] (%s,.15);" % (VERT, f(X(6000) + .15), f(X(10000))))
    s.append(r"\fill[%s] (%s,0) circle (2.6pt);" % (VERT, f(X(10000))))
    s.append(notes(-.1, -.7, [(r"$6 \geq 5$ : on passe à $10^{3 + 1}$", "noteN"),
                              (r"ordre de grandeur : $10^{4}$ kg", "noteV")], dy=.55))
    DONNEES["c4"] = {"masse": 6000, "seuil": 5000}
    return tz(*s)


FIGURES["c4_corrige"] = f_c4()


def f_c5():
    u = .95
    X = lambda e: u * (e + 3)
    cocc, imm = log10(8e-3), log10(20)
    s = [r"\draw[axe] (-.1,0) -- (%s,0);" % f(X(2) + .4)]
    for e in range(-3, 3):
        s.append(r"\draw[grad] (%s,-.08) -- (%s,.08);" % (f(X(e)), f(X(e))))
        col = VERT if e in (-2, 1) else "otMuted"
        s.append(r"\node[gradTexte,text=%s] at (%s,-.16) {$10^{%d}$};" % (col, f(X(e)), e))
    for v, t in ((cocc, r"coccinelle"), (imm, r"immeuble")):
        s.append(r"\fill[otNavy] (%s,0) circle (2.4pt);" % f(X(v)))
        s.append(r"\node[anchor=south,text=otNavy,inner sep=1.5pt,petit] at (%s,.12) {%s};" % (f(X(v)), t))
    for e in (-2, -1, 0):
        s.append(r"\draw[%s,line width=.8pt,-{Stealth[length=1.6mm]}] (%s,.6) to[bend left=50] (%s,.6);" % (VERT, f(X(e) + .06), f(X(e + 1) - .06)))
        s.append(r"\node[anchor=south,text=%s,petit] at (%s,.86) {$\times 10$};" % (VERT, f(X(e) + u / 2)))
    s.append(notes(-.1, -.7, [(r"$8$ mm $= 8 \times 10^{-3}$ m : $10^{-2}$ m ($8 \geq 5$)", "noteN"),
                              (r"$20$ m $= 2 \times 10^{1}$ m : $10^{1}$ m", "noteN"),
                              (r"$3$ sauts : environ $10^{3}$ fois plus haut", "noteV")], dy=.55))
    DONNEES["c5"] = {"coccinelle_m": 8e-3, "immeuble_m": 20}
    return tz(*s)


FIGURES["c5_corrige"] = f_c5()
