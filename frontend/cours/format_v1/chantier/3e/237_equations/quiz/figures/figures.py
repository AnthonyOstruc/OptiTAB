# -*- coding: utf-8 -*-
r"""Figures du quiz « Équations » (3e, notion 237).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : résolutions en colonne (une équation par cadre,
l'opération faite des deux côtés en orange à droite de la flèche), arbres du produit nul, courbe y = x²,
schémas en barres, repères pgfplots ; vert foncé = éléments de réponse (corrigés seulement).
Deux figures d'énoncé (x6 et c5) : des courbes à lire, sans vert et sans aucune réponse marquée.
Largeur ≤ 6,5 cm.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig237_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, PETIT, ORANGE, axe = _cours._f, _cours.PETIT, _cours.ORANGE, _cours.axe

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteG/.style={text=otMuted,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  fl/.style={otMuted,line width=.8pt,-{Stealth[length=2mm]}},
}
"""

FIGURES = {}
DONNEES = {}   # équations et nombres dessinés, relus par verif_quiz.py
XLAB = {}


def tz(*corps):
    out = []
    for c in corps:
        if isinstance(c, (list, tuple)):
            out += [x for x in c if x]
        elif c:
            out.append(c)
    return "\n".join([r"\begin{tikzpicture}", *out, r"\end{tikzpicture}"])


def notes(x, y, lignes, dy=.5):
    """lignes : (texte, style) l'une sous l'autre."""
    return [r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes)]


def pile(etapes, ops=None, dy=1.2, x=0.0):
    """Résolution en colonne : boîtes reliées par des flèches, la dernière en vert ; l'opération (orange) à droite."""
    s = []
    for i, e in enumerate(etapes):
        c = "otGreenDark" if i == len(etapes) - 1 else "otNavy"
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (p%d) at (%s,%s) {%s};" % (c, c, i, f(x), f(-dy * i), e))
    for i in range(len(etapes) - 1):
        s.append(r"\draw[fl] (p%d.south) -- (p%d.north);" % (i, i + 1))
        if ops and ops[i]:
            s.append(r"\node[anchor=west,text=%s] at (%s,%s) {%s};" % (ORANGE, f(x + .25), f(-dy * i - dy / 2), ops[i]))
    return s


def branches(haut, g1, g2, d1, d2, y0=0.0, e=2.1):
    """Produit nul : le produit en haut, un facteur nul par branche, la solution de chaque branche en vert."""
    return [
        r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=otInk] (h) at (0,%s) {%s};" % (f(y0), haut),
        r"\node[draw=otNavy,line width=.7pt,rounded corners=3pt,inner sep=4pt,text=otInk] (g) at (%s,%s) {%s};" % (f(-e), f(y0 - 1.3), g1),
        r"\node[draw=otNavy,line width=.7pt,rounded corners=3pt,inner sep=4pt,text=otInk] (d) at (%s,%s) {%s};" % (f(e), f(y0 - 1.3), d1),
        r"\node[draw=otGreenDark,line width=.8pt,rounded corners=3pt,inner sep=4pt,text=otGreenDark] (g2) at (%s,%s) {%s};" % (f(-e), f(y0 - 2.6), g2),
        r"\node[draw=otGreenDark,line width=.8pt,rounded corners=3pt,inner sep=4pt,text=otGreenDark] (d2) at (%s,%s) {%s};" % (f(e), f(y0 - 2.6), d2),
        r"\draw[fl] (h.south) -- (g.north);", r"\draw[fl] (h.south) -- (d.north);",
        r"\draw[fl] (g.south) -- (g2.north);", r"\draw[fl] (d.south) -- (d2.north);",
        r"\node[text=%s] at (0,%s) {ou};" % (ORANGE, f(y0 - 1.3)),
    ]


def tableau(cx, larg, entetes, lignes, hauteurs, couleurs):
    """Tableau sans cadre : en-têtes gris, filet, lignes séparées par des filets clairs ; couleurs[k][j] par case."""
    s = [r"\node[anchor=base,text=otMuted,font=%s] at (%s,-.12) {%s};" % (PETIT, f(x), t) for x, t in zip(cx, entetes)]
    y = -.35
    s.append(r"\draw[otRule,line width=.6pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    for k, (ligne, h) in enumerate(zip(lignes, hauteurs)):
        for j, (x, t) in enumerate(zip(cx, ligne)):
            s.append(r"\node[anchor=base,text=%s] at (%s,%s) {%s};" % (couleurs[k][j], f(x), f(y - h / 2 - .1), t))
        y -= h
        if k < len(lignes) - 1:
            s.append(r"\draw[otRule,line width=.4pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    return s, y


def rect(L, H, haut, gauche, fond="otSky"):
    """Rectangle coté au-dessus (longueur) et à gauche (largeur)."""
    return [r"\filldraw[fill=%s,draw=otNavy,line width=.9pt] (0,0) rectangle (%s,%s);" % (fond, f(L), f(H)),
            r"\draw[cote] (.04,%s) -- (%s,%s);" % (f(H + .3), f(L - .04), f(H + .3)),
            r"\node[anchor=south,text=otInk] at (%s,%s) {%s};" % (f(L / 2), f(H + .36), haut),
            r"\draw[cote] (-.3,.04) -- (-.3,%s);" % f(H - .04),
            r"\node[anchor=east,text=otInk] at (-.38,%s) {%s};" % (f(H / 2), gauche)]


def bloc(x, y, w, h, txt, fond, bord, nom=None):
    s = [r"\filldraw[fill=%s,draw=%s,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (fond, bord, f(x), f(y), f(x + w), f(y + h))]
    if txt:
        s.append(r"\node[text=otInk] at (%s,%s) {%s};" % (f(x + w / 2), f(y + h / 2), txt))
    return s


def accolade(x0, y0, x1, y1, txt, coul="otMuted", ancre="north", miroir=True, dx=0.0, dy=-.38):
    s = [r"\draw[decorate,decoration={brace,amplitude=5pt%s},%s,line width=.7pt] (%s,%s) -- (%s,%s);"
         % (",mirror" if miroir else "", coul, f(x0), f(y0), f(x1), f(y1))]
    if txt:
        s.append(r"\node[anchor=%s,text=%s,align=center] at (%s,%s) {%s};"
                 % (ancre, coul, f((x0 + x1) / 2 + dx), f((y0 + y1) / 2 + dy), txt))
    return s


# ====================================================================== épreuve : le nouveau terrain du club
FIGURES["x1_corrige"] = tz(
    rect(4.5, 3.0, r"$45$ m", r"$30$ m"),
    r"\node[align=center,text=otNavy] at (2.25,1.5) {longueur\\$30 + 15 = 45$ m};",
    notes(-.85, -.35, [(r"$2 \times (30 + 45) = 150$ m", "noteN"), (r"$150 \neq 130$", "noteO"),
                       (r"la largeur n'est pas $30$ m", "noteV")]))
DONNEES["x1"] = {"largeur": 30, "longueur": 45, "perimetre": 150, "dessin": (4.5, 3.0)}

FIGURES["x2_corrige"] = tz(
    rect(4.0, 2.5, r"$x + 15$", r"$x$"),
    r"\node[align=center,text=otNavy] at (2.0,1.25) {périmètre\\$130$ m};",
    notes(-.75, -.35, [(r"tour : $x + (x + 15) + x + (x + 15)$", "noteN"), (r"$= 2(x + x + 15) = 130$", "noteV")]))
DONNEES["x2"] = {"dessin": (4.0, 2.5), "vrai": (25, 40)}

FIGURES["x3_corrige"] = tz(
    pile([r"$2(x + x + 15) = 130$", r"$4x + 30 = 130$", r"$4x = 100$", r"$x = 25$"],
         [r"on développe", r"$-30$ des deux côtés", r"$\div 4$ des deux côtés"], dy=1.15),
    notes(-1.7, -3.85, [(r"longueur : $25 + 15 = 40$ m", "noteN"), (r"contrôle : $2 \times (25 + 40) = 130$", "noteG")]))
DONNEES["x3"] = {"etapes": ["2*(x + x + 15) = 130", "4*x + 30 = 130", "4*x = 100", "x = 25"]}

FIGURES["x4_corrige"] = tz(
    r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (0,0) rectangle (2.4,2.4);",
    r"\draw[cote] (.04,2.7) -- (2.36,2.7);", r"\node[anchor=south,text=otInk] at (1.2,2.76) {$c$};",
    r"\draw[cote] (-.3,.04) -- (-.3,2.36);", r"\node[anchor=east,text=otInk] at (-.38,1.2) {$c$};",
    r"\node[align=center,text=otNavy] at (1.2,1.2) {aire\\$196$ m²};",
    notes(-.75, -.35, [(r"$c^2 = 196$ et $196 > 0$", "noteN"), (r"$c = \sqrt{196} = 14$ ou $c = -14$", "noteN"),
                       (r"un côté est positif : $14$ m", "noteV")]))
DONNEES["x4"] = {"aire": 196, "cote": 14}

FIGURES["x5_corrige"] = tz(
    branches(r"$5t(3 - t) = 0$", r"$5t = 0$", r"$t = 0$", r"$3 - t = 0$", r"$t = 3$"),
    notes(-2.9, -3.15, [(r"$t = 0$ : l'instant de la frappe", "noteN"), (r"$t = 3$ : le ballon retombe au sol", "noteV")]))
DONNEES["x5"] = {"produit": "5*t*(3 - t)", "solutions": (0, 3)}


def f_x6(corr):
    c = [r"\addplot[courbe,domain=0:3] {5*x*(3-x)};"]
    if corr:
        c += [r"\draw[seuil] (axis cs:0,10) -- (axis cs:3.5,10);",
              r"\node[anchor=west,text=%s,inner sep=1pt] at (axis cs:3.55,10) {$h = 10$};" % ORANGE,
              r"\draw[guide] (axis cs:1,10) -- (axis cs:1,0);",
              r"\draw[guide] (axis cs:2,10) -- (axis cs:2,0);",
              r"\draw[otGreenDark,line width=2.4pt] (axis cs:1,0) -- (axis cs:2,0);",
              r"\fill[otGreenDark] (axis cs:1,10) circle (2.6pt);",
              r"\fill[otGreenDark] (axis cs:2,10) circle (2.6pt);",
              r"\node[anchor=north,text=otGreenDark,align=center] at (axis cs:1.6,-1.75) {plus de $10$ m entre $1$ s et $2$ s :\\pendant $1$ s};"]
    return axe(r"width=4.6cm, height=4.4cm, xmin=0, xmax=3.5, ymin=0, ymax=13, xtick={0.5,1,1.5,2,2.5,3}, ytick={2,4,6,8,10,12},"
               r"xlabel={$t$ (s)}, ylabel={$h$ (m)}", c)


FIGURES["x6_enonce"] = f_x6(False)
FIGURES["x6_corrige"] = f_x6(True)
DONNEES["x6"] = {"h": "5*t*(3 - t)", "seuil": 10, "instants": (1, 2)}


def f_x7():
    k, H = .12, .6
    s = bloc(0, 0, 18 * k, H, r"$18$ €", "otSky", "otNavy")
    for i in range(3):
        s += bloc(18 * k + i * 7 * k, 0, 7 * k, H, r"$7$ €", "otOrange!20", ORANGE)
    s += [r"\node[anchor=south,text=otNavy] at (%s,%s) {1 ballon};" % (f(9 * k), f(H + .1)),
          r"\node[anchor=south,text=%s] at (%s,%s) {3 chasubles};" % (ORANGE, f(18 * k + 10.5 * k), f(H + .1))]
    s += accolade(0, -.12, 39 * k, -.12, r"un lot : $18 + 3 \times 7 = 39$ €")
    s += notes(-.3, -1.05, [(r"$x$ lots : $39x = 429$", "noteN"), (r"$x = 429 \div 39 = 11$ ballons", "noteV")])
    return tz(s)


FIGURES["x7_corrige"] = f_x7()
DONNEES["x7"] = {"ballon": 18, "chasuble": 7, "lot": 39, "total": 429, "x": 11}


def f_x8():
    V, O = "otGreenDark", ORANGE
    s, _ = tableau((1.15, 3.05, 4.9), 6.0, ["équation", "solutions", "on garde"],
                   [[r"$4x + 30 = 130$", r"$25$", r"$40$ m de long"],
                    [r"$c^2 = 196$", r"$14$ ; \textcolor{%s}{$-14$}" % O, r"côté $14$ m"],
                    [r"$5t(3 - t) = 0$", r"\textcolor{%s}{$0$} ; $3$" % O, r"sol à $3$ s"],
                    [r"$39x = 429$", r"$11$", r"$33$ chasubles"]],
                   [.6, .6, .6, .6], [["otInk", "otInk", V]] * 4)
    s += notes(-.1, -3.0, [(r"$-14$ (une longueur) et $0$ (la frappe) sont écartés", "noteO"),
                           (r"aire du terrain : $25 \times 40 = 1\,000$ m²", "noteV")])
    return tz(s)


FIGURES["x8_corrige"] = f_x8()
DONNEES["x8"] = {"largeur": 25, "longueur": 40, "aire": 1000, "cote": 14, "sol": 3, "chasubles": 33}

# ====================================================================== quiz 1 : solutions et premier degré
FIGURES["a1_corrige"] = tz(
    r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=5pt,align=center,text=otInk,minimum width=2.3cm] (g) at (0,0) {\textcolor{otMuted}{à gauche}\\$3 \times 8 + 7$\\$= 31$};",
    r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=5pt,align=center,text=otInk,minimum width=2.3cm] (d) at (3.7,0) {\textcolor{otMuted}{à droite}\\$5 \times 8 - 9$\\$= 31$};",
    r"\node[text=otGreenDark,font=\Large] at (1.85,0) {$=$};",
    notes(-1.15, -1.15, [(r"les deux membres sont égaux :", "noteN"), (r"$8$ est solution", "noteV"),
                         (r"par le calcul : $2x = 16$, donc $x = 8$", "noteG")]))
DONNEES["a1"] = {"equation": "3*x + 7 = 5*x - 9", "x": 8, "membres": (31, 31)}

FIGURES["a2_corrige"] = tz(
    pile([r"$7 - 2x = 15$", r"$-2x = 8$", r"$x = -4$"], [r"$-7$ des deux côtés", r"$\div (-2)$ des deux côtés"]),
    notes(-1.3, -2.85, [(r"contrôle : $7 - 2 \times (-4) = 7 + 8 = 15$", "noteG")]))
DONNEES["a2"] = {"etapes": ["7 - 2*x = 15", "-2*x = 8", "x = -4"]}

FIGURES["a3_corrige"] = tz(
    pile([r"$4(x - 3) = x + 9$", r"$4x - 12 = x + 9$", r"$3x - 12 = 9$", r"$3x = 21$", r"$x = 7$"],
         [r"on développe", r"$-x$ des deux côtés", r"$+12$ des deux côtés", r"$\div 3$ des deux côtés"], dy=1.1),
    notes(-1.5, -4.75, [(r"contrôle : $4 \times 4 = 16$ et $7 + 9 = 16$", "noteG")]))
DONNEES["a3"] = {"etapes": ["4*(x - 3) = x + 9", "4*x - 12 = x + 9", "3*x - 12 = 9", "3*x = 21", "x = 7"]}


def f_a4():
    V, O = "otGreenDark", ORANGE
    s, _ = tableau((1.05, 3.3, 5.5), 6.2, ["équation", "des deux côtés", "solution"],
                   [[r"$x - 9 = -3$", r"$+9$", r"$6$"],
                    [r"$-4x = 10$", r"$\div (-4)$", r"$-\dfrac{5}{2}$"],
                    [r"$3x + 4 = x$", r"$-x$ ; $-4$ ; $\div 2$", r"$-2$"],
                    [r"$\dfrac{x}{6} = 7$", r"$\times 6$", r"$42$"]],
                   [.6, .95, .6, .95], [["otInk", O, V]] * 4)
    return tz(s)


FIGURES["a4_corrige"] = f_a4()
DONNEES["a4"] = {"paires": [("x - 9 = -3", "6"), ("-4*x = 10", "-5/2"), ("3*x + 4 = x", "-2"), ("x/6 = 7", "42")]}

FIGURES["a5_corrige"] = tz(
    pile([r"$7x - 4 = 3x + 8$", r"$4x - 4 = 8$", r"$4x = 12$", r"$x = 3$"],
         [r"$-3x$ des deux côtés", r"$+4$ des deux côtés", r"$\div 4$ des deux côtés"], dy=1.15),
    notes(-1.6, -3.85, [(r"pour $3$ : $17 = 17$, solution", "noteV"), (r"pour $0$ : $-4 \neq 8$", "noteO")]))
DONNEES["a5"] = {"etapes": ["7*x - 4 = 3*x + 8", "4*x - 4 = 8", "4*x = 12", "x = 3"]}

# ====================================================================== quiz 2 : produit nul et x² = a
FIGURES["b1_corrige"] = tz(branches(r"$(3x - 12)(x + 5) = 0$", r"$3x - 12 = 0$", r"$x = 4$", r"$x + 5 = 0$", r"$x = -5$"))
DONNEES["b1"] = {"produit": "(3*x - 12)*(x + 5)", "solutions": (4, -5)}


def parab(U, V, xm, ybas, yhaut, dom):
    """Axes et courbe de y = x² (x de -dom à dom) ; U, V : cm par unité."""
    return [r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (%s,0) -- (%s,0);" % (f(-xm * U), f(xm * U + .25)),
            r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (0,%s) -- (0,%s);" % (f(ybas * V), f(yhaut * V)),
            r"\draw[otNavy,line width=1.3pt,domain=%s:%s,samples=80] plot ({\x*%s},{\x*\x*%s});" % (f(-dom), f(dom), f(U), f(V)),
            r"\node[anchor=south west,text=otNavy,font=%s] at (%s,%s) {$y = x^2$};" % (PETIT, f(dom * U + .05), f(dom * dom * V - .1))]


def f_b2():
    U, V = .38, .055
    s = parab(U, V, 6.2, -29, 35, 5.7)
    s += [r"\draw[otNavy,line width=.8pt,dash pattern=on 4pt off 2.5pt] (%s,%s) -- (%s,%s);" % (f(-6.2 * U), f(25 * V), f(6.2 * U), f(25 * V)),
          r"\draw[%s,line width=.8pt,dash pattern=on 4pt off 2.5pt] (%s,%s) -- (%s,%s);" % (ORANGE, f(-6.2 * U), f(-25 * V), f(6.2 * U), f(-25 * V)),
          r"\node[anchor=west,text=otNavy,font=%s] at (%s,%s) {$y = 25$};" % (PETIT, f(6.3 * U), f(25 * V)),
          r"\node[anchor=west,text=%s,font=%s] at (%s,%s) {$y = -25$};" % (ORANGE, PETIT, f(6.3 * U), f(-25 * V))]
    for x in (-5, 5):
        s += [r"\draw[otMuted,line width=.5pt,dash pattern=on 2pt off 1.6pt] (%s,%s) -- (%s,0);" % (f(x * U), f(25 * V), f(x * U)),
              r"\fill[otNavy] (%s,%s) circle (2.3pt);" % (f(x * U), f(25 * V)),
              r"\node[anchor=north,text=otMuted,font=%s] at (%s,-.08) {$%d$};" % (PETIT, f(x * U), x)]
    s.append(r"\node[anchor=north,text=otGreenDark,align=center] at (0,%s) {un carré n'est jamais négatif :\\$x^2 = -25$ n'a aucune solution};" % f(-29 * V - .2))
    return tz(s)


FIGURES["b2_corrige"] = f_b2()
DONNEES["b2"] = {"a": -25, "contraste": 25}

FIGURES["b3_corrige"] = tz(
    pile([r"$4x^2 = 100$", r"$x^2 = 25$", r"$x = 5$ ou $x = -5$"], [r"$\div 4$ des deux côtés", r"$25 > 0$ : deux solutions"]),
    notes(-1.6, -2.85, [(r"solution positive : $5$", "noteV"), (r"contrôle : $4 \times 5^2 = 100$", "noteG")]))
DONNEES["b3"] = {"etapes": ["4*x**2 = 100", "x**2 = 25"], "solutions": (5, -5)}

FIGURES["b4_corrige"] = tz(
    r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=otInk] (h0) at (0,1.45) {$9x^2 - 16 = 0$};",
    r"\node[anchor=west,text=%s] at (.25,.92) {$(3x)^2 - 4^2$ : on factorise};" % ORANGE,
    branches(r"$(3x - 4)(3x + 4) = 0$", r"$3x - 4 = 0$", r"$x = \dfrac{4}{3}$", r"$3x + 4 = 0$", r"$x = -\dfrac{4}{3}$"),
    r"\draw[fl] (h0.south) -- (h.north);")
DONNEES["b4"] = {"produit": "(3*x - 4)*(3*x + 4)", "developpe": "9*x**2 - 16", "solutions": ("4/3", "-4/3")}


def f_b5():
    U, V = .36, .05
    r30 = 30 ** .5
    s = parab(U, V, 6.3, -5, 37, 5.9)
    s += [r"\draw[otGreenDark,line width=.8pt,dash pattern=on 4pt off 2.5pt] (%s,%s) -- (%s,%s);" % (f(-6.3 * U), f(30 * V), f(6.3 * U), f(30 * V)),
          r"\node[anchor=west,text=otGreenDark,font=%s] at (%s,%s) {$y = 30$};" % (PETIT, f(6.4 * U), f(30 * V)),
          r"\fill[%s] (0,0) circle (2.5pt);" % ORANGE]
    for x in (-r30, r30):
        s += [r"\draw[otGreenDark,line width=.5pt,dash pattern=on 2pt off 1.6pt] (%s,%s) -- (%s,0);" % (f(x * U), f(30 * V), f(x * U)),
              r"\fill[otGreenDark] (%s,%s) circle (2.5pt);" % (f(x * U), f(30 * V))]
    s += [r"\node[anchor=north,text=otGreenDark,font=%s] at (%s,-.1) {$-\sqrt{30}$};" % (PETIT, f(-r30 * U)),
          r"\node[anchor=north,text=otGreenDark,font=%s] at (%s,-.1) {$\sqrt{30}$};" % (PETIT, f(r30 * U)),
          r"\node[anchor=north,text=%s,font=%s] at (0,-.1) {$0$};" % (ORANGE, PETIT),
          r"\node[anchor=north,text=otGreenDark] at (0,%s) {$x^2 = 30$ : deux solutions, $\pm\sqrt{30}$};" % f(-5 * V - .45),
          r"\node[anchor=north,text=%s] at (0,%s) {$x^2 = 0$ : une seule solution, $0$};" % (ORANGE, f(-5 * V - .95))]
    return tz(s)


FIGURES["b5_corrige"] = f_b5()
DONNEES["b5"] = {"a": 30}

# ====================================================================== quiz 3 : mise en équation et lecture graphique


def f_c1():
    k, H, g = .11, .45, .15
    x = 14
    s = bloc(0, 0, x * k, H, r"$x$", "otSky", "otNavy")
    x0 = x * k + g
    s += [r"\filldraw[fill=otOrange!18,draw=%s,line width=.8pt] (%s,0) rectangle (%s,%s);" % (ORANGE, f(x0), f(x0 + (2 * x + 8) * k), f(H))]
    for i, (w, t) in enumerate(((x, r"$x$"), (x, r"$x$"), (8, r"$8$"))):
        a = x0 + sum((x, x, 8)[:i]) * k
        if i:
            s.append(r"\draw[%s,line width=.5pt,dash pattern=on 2pt off 1.5pt] (%s,0) -- (%s,%s);" % (ORANGE, f(a), f(a), f(H)))
        s.append(r"\node[text=otInk] at (%s,%s) {%s};" % (f(a + w * k / 2), f(H / 2), t))
    fin = x0 + (2 * x + 8) * k
    s += accolade(0, H + .12, fin, H + .12, r"$50$ m", coul="otInk", ancre="south", miroir=False, dy=.3)
    s += accolade(0, -.12, x * k, -.12, r"le plus court")
    s += accolade(x0, -.12, fin, -.12, r"le plus long : $2x + 8$")
    s += notes(-.2, -1.0, [(r"$x + (2x + 8) = 50$, donc $3x = 42$", "noteN"), (r"$x = 14$ : morceaux de $14$ m et $36$ m", "noteV")])
    return tz(s)


FIGURES["c1_corrige"] = f_c1()
DONNEES["c1"] = {"equation": "x + (2*x + 8) = 50", "x": 14, "morceaux": (14, 36)}


def f_c2():
    s = []
    for i, (e, v) in enumerate(((r"$n$", r"$24$"), (r"$n + 1$", r"$25$"), (r"$n + 2$", r"$26$"))):
        X = i * 1.9
        s += [r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=4pt,minimum width=1.4cm,text=otInk] at (%s,0) {%s};" % (f(X), e),
              r"\node[text=otGreenDark] at (%s,-.75) {%s};" % (f(X), v)]
        if i:
            s.append(r"\node[text=otMuted] at (%s,0) {$+$};" % f(X - .95))
    s += accolade(-.7, -1.1, 4.5, -1.1, r"somme : $75$")
    s += notes(-.7, -1.95, [(r"$3n + 3 = 75$, donc $3n = 72$", "noteN"), (r"$n = 24$ : $24 + 25 + 26 = 75$", "noteV")])
    return tz(s)


FIGURES["c2_corrige"] = f_c2()
DONNEES["c2"] = {"somme": 75, "entiers": (24, 25, 26)}


def f_c3():
    k, H = .15, .5
    s = [r"\node[anchor=east,text=otMuted] at (-.12,%s) {2 adultes};" % f(H / 2),
         r"\node[anchor=east,text=otMuted] at (-.12,%s) {3 enfants};" % f(-.75 + H / 2)]
    x = 0.0
    for _ in range(2):
        s += bloc(x, 0, 7 * k, H, r"$x$", "otSky", "otNavy")
        s += bloc(x + 7 * k, 0, 4 * k, H, r"$4$", "otOrange!20", ORANGE)
        x += 11 * k
    for i in range(3):
        s += bloc(i * 7 * k, -.75, 7 * k, H, r"$x$", "otSky", "otNavy")
    xb = 22 * k + .15
    s += [r"\draw[decorate,decoration={brace,amplitude=5pt},otInk,line width=.7pt] (%s,%s) -- (%s,%s);" % (f(xb), f(H), f(xb), f(-.75)),
          r"\node[anchor=west,text=otInk] at (%s,%s) {$43$ €};" % (f(xb + .25), f((H - .75) / 2))]
    s += notes(-1.45, -1.05, [(r"$2(x + 4) + 3x = 5x + 8 = 43$", "noteN"), (r"$x = 7$ : enfant $7$ €, adulte $11$ €", "noteV")])
    return tz(s)


FIGURES["c3_corrige"] = f_c3()
DONNEES["c3"] = {"equation": "2*(x + 4) + 3*x = 43", "x": 7, "adulte": 11}


def f_c4():
    c = [r"\addplot[courbe,domain=-0.9:3.6] {2*x+1};",
         r"\addplot[%s,line width=1.35pt,domain=-0.5:6.8] {-x+7};" % ORANGE,
         r"\draw[guide] (axis cs:2,5) -- (axis cs:2,0);",
         r"\fill[otGreenDark] (axis cs:2,5) circle (2.6pt);",
         r"\node[text=otGreenDark,anchor=north,inner sep=1pt,yshift=-2.5pt] at (axis cs:2,0) {$2$};",
         r"\draw[otNavy,line width=1.35pt] (axis cs:-0.9,-2.6) -- (axis cs:0.1,-2.6);",
         r"\node[text=otNavy,anchor=west] at (axis cs:0.25,-2.6) {$y = 2x + 1$};",
         r"\draw[%s,line width=1.35pt] (axis cs:-0.9,-3.6) -- (axis cs:0.1,-3.6);" % ORANGE,
         r"\node[text=%s,anchor=west] at (axis cs:0.25,-3.6) {$y = -x + 7$};" % ORANGE,
         r"\node[anchor=west,text=otGreenDark] at (axis cs:-1,-4.75) {abscisse du point commun : $x = 2$};"]
    return axe(r"width=4.9cm, height=4.6cm, xmin=-1, xmax=7, ymin=-1.2, ymax=8.8, xtick={1,3,4,5,6}, ytick={2,4,6,8}", c)


FIGURES["c4_corrige"] = f_c4()
DONNEES["c4"] = {"d1": "2*x + 1", "d2": "-x + 7", "x": 2, "y": 5}


def f_c5(corr):
    c = [r"\addplot[courbe,domain=-0.39:6.39] {(x-1)*(x-5)};",
         r"\addplot[%s,line width=1.35pt,domain=0.5:7.25] {2*x-7};" % ORANGE]
    if corr:
        c += [r"\draw[%s,line width=.8pt,dash pattern=on 4pt off 2.5pt] (axis cs:-1,-4) -- (axis cs:7.4,-4);" % ORANGE,
              r"\draw[otGreenDark,line width=.8pt,dash pattern=on 4pt off 2.5pt] (axis cs:-1,-5) -- (axis cs:7.4,-5);",
              r"\node[anchor=north west,text=%s] at (axis cs:-1,-6.4) {$y = -4$ : une seule solution, $x = 3$};" % ORANGE,
              r"\node[anchor=north west,text=otGreenDark] at (axis cs:-1,-7.6) {$y = -5$ : aucune solution};",
              r"\fill[%s] (axis cs:3,-4) circle (2.3pt);" % ORANGE,
              r"\draw[otGreenDark,line width=.5pt,dash pattern=on 2pt off 1.6pt] (axis cs:2,-3) -- (axis cs:2,0);",
              r"\draw[otGreenDark,line width=.5pt,dash pattern=on 2pt off 1.6pt] (axis cs:6,5) -- (axis cs:6,0);",
              r"\fill[otGreenDark] (axis cs:2,-3) circle (2.6pt);",
              r"\fill[otGreenDark] (axis cs:6,5) circle (2.6pt);",
              r"\fill[otGreenDark] (axis cs:1,0) circle (2.3pt);",
              r"\fill[otGreenDark] (axis cs:5,0) circle (2.3pt);"]
    return axe(r"width=4.9cm, height=5.6cm, xmin=-1, xmax=7.4, ymin=-6, ymax=8, xtick={1,2,3,4,5,6,7}, xticklabels={},"
               r"ytick={-4,-2,2,4}, minor ytick={-5,-3,...,7}, grid=both, minor grid style={otRule!45,line width=.3pt},"
               r"extra y ticks={6}, extra y tick style={grid=major,yticklabel style={anchor=south west,xshift=3.5pt}}", c)


FIGURES["c5_enonce"] = f_c5(False)
FIGURES["c5_corrige"] = f_c5(True)
_V = r"\textcolor{otGreenDark}"
XLAB["c5_enonce"] = [(1, "g", "1"), (2, "c", "2"), (3, "h", "3"), (4, "c", "4"), (5, "d", "5"), (6, "c", "6"), (7, "c", "7")]
XLAB["c5_corrige"] = [(1, "g", _V + "{1}"), (2, "h", _V + "{2}"), (3, "h", "3"), (4, "c", "4"), (5, "d", _V + "{5}"),
                      (6, "c", _V + "{6}"), (7, "c", "7")]
DONNEES["c5"] = {"f": "(x - 1)*(x - 5)", "g": "2*x - 7", "racines": (1, 5), "intersections": ((2, -3), (6, 5)), "sommet": (3, -4)}
