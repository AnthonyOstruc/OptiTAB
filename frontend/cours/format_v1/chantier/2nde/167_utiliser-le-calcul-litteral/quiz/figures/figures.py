# -*- coding: utf-8 -*-
r"""Figures du quiz « Utiliser le calcul littéral » (mathématiques Seconde, notion 167).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Calculs pas à pas en étapes encadrées, tableaux de contrôle (valeurs calculées ici), paraboles tracées point par
point dans un repère à l'échelle, droite des solutions, trapèze et bassin à l'échelle, tableau de signes construit
à partir des racines. Valeurs exportées dans POINTS et contrôlées par verif_quiz.py. Énoncé (bassin) sans vert ;
corrigés complétés en vert foncé ; aucun texte sur un trait.
"""
from math import sqrt

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
LV = f"leg,text={VD}"
CV = f"cel,text={VD}"
OR = "otOrange!85!black"
LO = f"leg,text={OR}"
BL = "otNavy"
FLECHE = "-{Stealth[length=1.6mm]}"
DFLECHE = "{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}"


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def boite(x, y, t, w, h=0.55, style="neutre"):
    cadres = {"neutre": ("fill=white,draw=otNavy!60", "cel"), "vert": (f"fill=otGreen!16,draw={VD}", CV),
              "gris": ("fill=otNavy!6,draw=otMuted", "cel,text=otMuted"),
              "orange": (f"fill=otOrange!12,draw={OR}", f"cel,text={OR}")}
    cadre, stc = cadres[style]
    return (f"\\filldraw[{cadre},line width=0.6pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle "
            f"({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, stc))


def pile(items, w, ecart=0.32, x0=0.0, y0=0.0):
    s, y = "", y0
    for i, (t, st, h) in enumerate(items):
        yc = y - h / 2
        s += boite(x0, yc, t, w, h, st)
        y = yc - h / 2
        if i < len(items) - 1:
            s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] ({f(x0)},{f(y)}) -- ({f(x0)},{f(y - ecart)});\n"
            y -= ecart
    return s


def tableau(x0, y0, larg, h, lignes, styles=None, fonds=None):
    styles, fonds = styles or {}, fonds or {}
    xs = [x0]
    for w in larg:
        xs.append(xs[-1] + w)
    n = len(lignes)
    s = f"\\fill[otNavy!8] ({f(x0)},{f(y0 - h)}) rectangle ({f(xs[-1])},{f(y0)});\n"
    for (i, j), coul in fonds.items():
        s += f"\\fill[{coul}] ({f(xs[j])},{f(y0 - (i + 1) * h)}) rectangle ({f(xs[j + 1])},{f(y0 - i * h)});\n"
    for i in range(n + 1):
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x0)},{f(y0 - i * h)}) -- ({f(xs[-1])},{f(y0 - i * h)});\n"
    for x in xs:
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x)},{f(y0)}) -- ({f(x)},{f(y0 - n * h)});\n"
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            st = styles.get((i, j), "cel,text=otNavy" if i == 0 else "cel")
            s += noeud((xs[j] + xs[j + 1]) / 2, y0 - (i + 0.5) * h, "\\strut " + t, st)
    return s


def repere(xmin, xmax, ymin, ymax, kx, ky, gx, gy, lx=(), ly=()):
    """Repère orthogonal : x ↦ x·kx, y ↦ y·ky ; graduations tous les gx, gy ; étiquettes lx, ly."""
    s = ""
    v = xmin
    while v <= xmax + 1e-9:
        if abs(v) > 1e-9:
            s += f"\\draw[otInk!70,line width=0.5pt] ({f(v * kx)},-0.06) -- ({f(v * kx)},0.06);\n"
        v += gx
    v = ymin
    while v <= ymax + 1e-9:
        if abs(v) > 1e-9:
            s += f"\\draw[otInk!70,line width=0.5pt] (-0.06,{f(v * ky)}) -- (0.06,{f(v * ky)});\n"
        v += gy
    s += f"\\draw[otInk!80,line width=0.6pt,{FLECHE}] ({f(xmin * kx)},0) -- ({f(xmax * kx + 0.3)},0);\n"
    s += f"\\draw[otInk!80,line width=0.6pt,{FLECHE}] (0,{f(ymin * ky)}) -- (0,{f(ymax * ky + 0.3)});\n"
    for v in lx:
        s += noeud(v * kx, -0.08, f"${fmt(v)}$", "legG", "north")
    for v in ly:
        s += noeud(-0.08, v * ky, f"${fmt(v)}$", "legG", "east")
    return s


def fmt(v):
    if abs(v - round(v)) < 1e-9:
        return str(int(round(v)))
    return f"{v:.1f}".replace(".", "{,}")


def courbe(fn, a, b, kx, ky, coul=BL, n=80, ep=1.1):
    pts = [(a + (b - a) * i / n) for i in range(n + 1)]
    chemin = " -- ".join(f"({f(x * kx)},{f(fn(x) * ky)})" for x in pts)
    return f"\\draw[{coul},line width={ep}pt] {chemin};\n"


def point(x, y, coul=VD, r=0.07):
    return f"\\fill[{coul}] ({f(x)},{f(y)}) circle ({r});\n"


# ================================================================ quiz 1
FIGURES["a1_corrige"] = fig(pile([
    ("$7^{4} \\times 7^{-9} = 7^{4 + (-9)} = 7^{-5}$", "neutre", 0.6),
    ("$\\dfrac{7^{-5}}{7^{-6}} = 7^{-5 - (-6)} = 7^{-5 + 6} = 7^{1}$", "neutre", 1.0),
    ("$\\dfrac{7^{4} \\times 7^{-9}}{7^{-6}} = 7$", "vert", 1.0)], 6.2))
POINTS["a1"] = 4 - 9 - (-6)

FIGURES["a2_corrige"] = fig(pile([
    ("$(4 \\times 5) \\times (10^{-3} \\times 10^{7}) = 20 \\times 10^{4}$", "neutre", 0.6),
    ("$20 = 2 \\times 10^{1}$ : $20 \\times 10^{4} = 2 \\times 10^{1} \\times 10^{4}$", "neutre", 0.6),
    ("$2 \\times 10^{5}$, avec $1 \\leq 2 < 10$", "vert", 0.6)], 6.6))
POINTS["a2"] = (4e-3 * 5e7)

FIGURES["a3_corrige"] = fig(pile([
    ("$98 = 49 \\times 2$ : $\\sqrt{98} = \\sqrt{49} \\times \\sqrt{2} = 7\\sqrt{2}$", "neutre", 0.62),
    ("$32 = 16 \\times 2$ : $\\sqrt{32} = \\sqrt{16} \\times \\sqrt{2} = 4\\sqrt{2}$", "neutre", 0.62),
    ("$7\\sqrt{2} - 4\\sqrt{2} = 3\\sqrt{2} \\approx 4{,}24$", "vert", 0.62),
    ("et non $\\sqrt{98 - 32} = \\sqrt{66} \\approx 8{,}12$", "orange", 0.62)], 6.6))
POINTS["a3"] = (sqrt(98) - sqrt(32), 3 * sqrt(2), sqrt(66))

A4 = [("$\\sqrt{(-6)^{2}}$", "$\\sqrt{36}$", "$6$", sqrt((-6) ** 2)),
      ("$\\sqrt{\\dfrac{25}{49}}$", "$\\dfrac{\\sqrt{25}}{\\sqrt{49}}$", "$\\dfrac{5}{7}$", sqrt(25 / 49)),
      ("$\\dfrac{6}{\\sqrt{3}}$", "$\\dfrac{6\\sqrt{3}}{3}$", "$2\\sqrt{3}$", 6 / sqrt(3)),
      ("$\\sqrt{6} \\times \\sqrt{24}$", "$\\sqrt{144}$", "$12$", sqrt(6) * sqrt(24))]


def a4_corrige():
    lignes = [["expression", "calcul", "valeur"]] + [[e, c, v] for e, c, v, _ in A4]
    styles = {(i, 2): CV for i in range(1, 5)}
    hs = 0.95
    s = tableau(0, 0, [2.4, 2.2, 1.7], hs, lignes, styles)
    POINTS["a4"] = [v for *_, v in A4]
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()

A5 = [("$2^{10} \\times 5^{10}$", "$(2 \\times 5)^{10} = 10^{10}$", True),
      ("$2^{3} + 2^{3}$", "$2 \\times 2^{3} = 2^{4}$", True),
      ("$\\sqrt{36 + 64}$", "$\\sqrt{100} = 10 \\neq 14$", False),
      ("$(5x)^{2}$", "$25x^{2} \\neq 5x^{2}$", False),
      ("$\\dfrac{2}{\\sqrt{2}}$", "$\\dfrac{\\sqrt{2} \\times \\sqrt{2}}{\\sqrt{2}} = \\sqrt{2}$", True)]


def a5_corrige():
    lignes = [["calcul", "vérification", "verdict"]]
    styles, fonds = {}, {}
    for i, (e, v, ok) in enumerate(A5, start=1):
        lignes.append([e, v, "vraie" if ok else "fausse"])
        styles[(i, 2)] = CV if ok else f"cel,text={OR}"
        if not ok:
            fonds[(i, 2)] = "otOrange!15"
    s = tableau(0, 0, [2.0, 3.6, 1.4], 0.9, lignes, styles, fonds)
    POINTS["a5"] = [ok for *_, ok in A5]
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()

# ================================================================ quiz 2
FIGURES["b1_corrige"] = fig(pile([
    ("$\\dfrac{3}{x} - \\dfrac{1}{x - 2} = \\dfrac{3(x - 2)}{x(x - 2)} - \\dfrac{x}{x(x - 2)}$", "neutre", 1.0),
    ("$3(x - 2) - x = 3x - 6 - x = 2x - 6$", "neutre", 0.6),
    ("$\\dfrac{2x - 6}{x(x - 2)}$ pour $x \\neq 0$ et $x \\neq 2$", "vert", 1.0)], 6.6))

FIGURES["b2_corrige"] = fig(pile([
    ("$\\dfrac{3}{4} \\div \\dfrac{9}{8} = \\dfrac{3}{4} \\times \\dfrac{8}{9}$ (inverse de la seconde)", "neutre", 1.0),
    ("$\\dfrac{3 \\times 8}{4 \\times 9} = \\dfrac{24}{36}$", "neutre", 1.0),
    ("$\\dfrac{24}{36} = \\dfrac{2 \\times 12}{3 \\times 12} = \\dfrac{2}{3}$", "vert", 1.0)], 6.6))
POINTS["b2"] = (3 / 4) / (9 / 8)

FIGURES["b3_corrige"] = fig(pile([
    ("$(3x - 2)^{2} = 9x^{2} - 12x + 4$", "neutre", 0.6),
    ("$(x + 4)(x - 4) = x^{2} - 16$", "neutre", 0.6),
    ("$9x^{2} - 12x + 4 - (x^{2} - 16)$\\\\$= 9x^{2} - 12x + 4 - x^{2} + 16$", "neutre", 0.95),
    ("$8x^{2} - 12x + 20$", "vert", 0.6)], 6.2))

B4 = [0, 1, 2, -1]


def b4_corrige():
    lignes = [["$x$", "$(3x - 1)^{2} - 16$", "$3(3x - 5)(x + 1)$"]]
    vals = []
    for x in B4:
        g, d = (3 * x - 1) ** 2 - 16, 3 * (3 * x - 5) * (x + 1)
        vals.append((g, d))
        lignes.append([f"${x}$", f"${g}$", f"${d}$"])
    styles = {(i, 2): CV for i in range(1, len(B4) + 1)}
    s = tableau(0, 0, [1.0, 2.8, 2.8], 0.58, lignes, styles)
    s += noeud(3.3, -0.58 * (len(B4) + 1) - 0.15, "mêmes valeurs : la factorisation est cohérente", LV, "north")
    POINTS["b4"] = vals
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()


def fb5(x):
    return (x + 2) ** 2 - 9


def b5_corrige():
    kx, ky = 0.68, 0.26
    s = repere(-6, 2, -10, 6, kx, ky, 1, 1, lx=(-4, -2), ly=(4,))
    s += noeud(0.08, -9 * ky, "$-9$", LV, "west")
    s += noeud(-5 * kx - 0.04, -0.04, "$-5$", LV, "north east")
    s += noeud(1 * kx + 0.04, -0.04, "$1$", LV, "north west")
    s += f"\\draw[{OR},line width=0.9pt,dash pattern=on 4pt off 2pt] ({f(-6 * kx)},{f(-5 * ky)}) -- ({f(2 * kx)},{f(-5 * ky)});\n"
    s += f"\\draw[{VD},line width=0.6pt,dash pattern=on 2pt off 1.5pt] ({f(-2 * kx)},{f(-9 * ky)}) -- (0,{f(-9 * ky)});\n"
    s += courbe(fb5, -5.75, 1.75, kx, ky)
    for x, y in ((-5, 0), (1, 0)):
        s += point(x * kx, y * ky)
    s += point(-2 * kx, -9 * ky)
    s += point(0, -5 * ky, OR) + point(-4 * kx, -5 * ky, OR)
    s += noeud(-6 * kx, -10 * ky - 0.2, "racines $-5$ et $1$ ; minimum $-9$ atteint en $x = -2$", LV, "north west")
    s += noeud(-6 * kx, -10 * ky - 0.7, "droite $y = -5$ : deux points, $x = -4$ et $x = 0$", LO, "north west")
    POINTS["b5"] = {"sommet": (-2, fb5(-2)), "racines": [x for x in (-5, 1) if fb5(x) == 0],
                    "f0": fb5(0), "egal_m5": [x for x in range(-10, 10) if fb5(x) == -5]}
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()


# ================================================================ quiz 3
def c1_corrige():
    kx, ky = 1.35, 0.33
    s = repere(-2, 2, 0, 12, kx, ky, 0.5, 1, lx=(-1.5, 1.5))
    s += courbe(lambda x: 4 * x * x, -1.73, 1.73, kx, ky)
    s += f"\\draw[{OR},line width=0.9pt] ({f(-2 * kx)},{f(9 * ky)}) -- ({f(2 * kx)},{f(9 * ky)});\n"
    for x in (-1.5, 1.5):
        s += f"\\draw[{VD},line width=0.7pt,dash pattern=on 2pt off 1.5pt] ({f(x * kx)},{f(9 * ky)}) -- ({f(x * kx)},0);\n"
        s += point(x * kx, 9 * ky) + point(x * kx, 0)
    s += noeud(2 * kx + 0.1, 9 * ky, "$y = 9$", LO, "west")
    s += noeud(1.73 * kx + 0.05, 12 * ky, "$y = 4x^{2}$", "leg,text=otNavy", "west")
    s += noeud(0, -0.55, "deux solutions : $-1{,}5$ et $1{,}5$", LV, "north")
    POINTS["c1"] = [x for x in (-1.5, 1.5) if abs(4 * x * x - 9) < 1e-12]
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()


def c2_corrige():
    k = 0.75
    X = lambda v: (v + 6) * k  # noqa: E731
    s = f"\\draw[otInk!80,line width=0.7pt,{FLECHE}] ({f(X(-6) - 0.15)},0) -- ({f(X(2) + 0.3)},0);\n"
    for v in range(-6, 3):
        s += f"\\draw[otInk!80,line width=0.6pt] ({f(X(v))},-0.1) -- ({f(X(v))},0.1);\n"
        s += noeud(X(v), -0.25, f"${v}$", "leg", "north")
    s += f"\\draw[{VD},line width=4.5pt,opacity=0.55] ({f(X(-3))},0) -- ({f(X(2) + 0.25)},0);\n"
    s += (f"\\draw[{VD},line width=1.4pt] ({f(X(-3) + 0.1)},0.17) -- ({f(X(-3))},0.17) -- ({f(X(-3))},-0.17) -- "
          f"({f(X(-3) + 0.1)},-0.17);\n")
    s += f"\\draw[{BL},line width=0.6pt] ({f(X(0))},0.12) -- ({f(X(0))},0.58);\n"
    s += point(X(0), 0, BL)
    s += noeud(X(0), 0.65, "test $x = 0$ : $-4 \\times 0 = 0 \\leq 12$", "leg", "south")
    s += noeud(X(-2), -0.95, "solutions : $x \\geq -3$ (le sens a changé)", LV, "north")
    POINTS["c2"] = -3
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()


def c3_corrige():
    k = 0.55
    B, b, h = 7, 5, 6
    x0 = 0.6
    pts = [(0, 0), (B * k, 0), ((x0 + b) * k, h * k), (x0 * k, h * k)]
    s = "\\filldraw[fill=otNavy!8,draw=otNavy,line width=0.9pt] " + " -- ".join(f"({f(x)},{f(y)})" for x, y in pts) + " -- cycle;\n"
    s += (f"\\draw[otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt] ({f(x0 * k + 0.9)},{f(h * k)}) -- "
          f"({f(x0 * k + 0.9)},0);\n")
    s += f"\\draw[otMuted,line width=0.5pt] ({f(x0 * k + 0.9)},0.22) -- ({f(x0 * k + 1.12)},0.22) -- ({f(x0 * k + 1.12)},0);\n"
    s += noeud(x0 * k + 1.0, h * k / 2, "$h = 6$", "leg", "west")
    s += noeud(B * k / 2, -0.1, "$B = 7$", "leg", "north")
    s += noeud((x0 + b / 2) * k, h * k + 0.1, "$b = 5$", LV, "south")
    s += noeud(B * k + 0.35, h * k * 0.62, "$36 = \\dfrac{(7 + b) \\times 6}{2}$", "leg", "west")
    s += noeud(B * k + 0.35, h * k * 0.18, "$7 + b = 12$, $b = 5$", LV, "west")
    POINTS["c3"] = 2 * 36 / 6 - 7
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()


def c4_corrige():
    """Tableau de signes de (x − 1)(x + 4) et (x − 1)/(x + 4)."""
    w0, wc = 2.3, 1.25
    xs = [w0 + i * wc for i in range(6)]  # bords : −∞ | ... | −4 | ... | 1 | ... | +∞
    h = 0.55
    lignes = ["$x$", "$x + 4$", "$x - 1$", "produit", "quotient"]
    larg_tot = w0 + 5 * wc
    s = f"\\fill[otNavy!8] (0,{f(-h)}) rectangle ({f(larg_tot)},0);\n"
    for i in range(len(lignes) + 1):
        s += f"\\draw[otMuted,line width=0.5pt] (0,{f(-i * h)}) -- ({f(larg_tot)},{f(-i * h)});\n"
    s += f"\\draw[otMuted,line width=0.5pt] (0,0) -- (0,{f(-len(lignes) * h)});\n"
    s += f"\\draw[otMuted,line width=0.5pt] ({f(w0)},0) -- ({f(w0)},{f(-len(lignes) * h)});\n"
    s += f"\\draw[otMuted,line width=0.5pt] ({f(larg_tot)},0) -- ({f(larg_tot)},{f(-len(lignes) * h)});\n"
    for i, t in enumerate(lignes):
        s += noeud(w0 / 2, -(i + 0.5) * h, "\\strut " + t, "cel,text=otNavy" if i == 0 else "cel")
    # abscisses : −∞ en xs[0]+0.3, −4 en xs[2]-ish, 1 en xs[4]-ish, +∞ en fin
    xm4, x1 = w0 + 1.75 * wc, w0 + 3.6 * wc
    s += noeud(w0 + 0.3, -0.5 * h, "$-\\infty$", "cel,text=otNavy")
    s += noeud(xm4, -0.5 * h, "$-4$", "cel,text=otNavy")
    s += noeud(x1, -0.5 * h, "$1$", "cel,text=otNavy")
    s += noeud(larg_tot - 0.3, -0.5 * h, "$+\\infty$", "cel,text=otNavy")
    zones = [(w0 + xm4) / 2, (xm4 + x1) / 2, (x1 + larg_tot) / 2]
    signes = {1: ["$-$", "$+$", "$+$"], 2: ["$-$", "$-$", "$+$"], 3: ["$+$", "$-$", "$+$"], 4: ["$+$", "$-$", "$+$"]}
    for r, sg in signes.items():
        y = -(r + 0.5) * h
        for z, t in zip(zones, sg):
            st = CV if (r >= 3 and t == "$+$") else ("cel,text=" + OR if r >= 3 else "cel")
            s += noeud(z, y, t, st)
        for xv in (xm4, x1):
            s += f"\\draw[otMuted,line width=0.4pt,dash pattern=on 1.5pt off 1.5pt] ({f(xv)},{f(-r * h)}) -- ({f(xv)},{f(-(r + 1) * h)});\n"
    # zéros
    for r, xv in ((1, xm4), (2, x1), (3, xm4), (3, x1), (4, x1)):
        s += noeud(xv, -(r + 0.5) * h, "$0$", "cel,fill=white")
    # double barre : valeur interdite −4 pour le quotient
    y_h, y_b = -4 * h, -5 * h
    s += f"\\fill[white] ({f(xm4 - 0.09)},{f(y_b + 0.02)}) rectangle ({f(xm4 + 0.09)},{f(y_h - 0.02)});\n"
    s += f"\\draw[{OR},line width=0.7pt] ({f(xm4 - 0.05)},{f(y_h)}) -- ({f(xm4 - 0.05)},{f(y_b)});\n"
    s += f"\\draw[{OR},line width=0.7pt] ({f(xm4 + 0.05)},{f(y_h)}) -- ({f(xm4 + 0.05)},{f(y_b)});\n"
    s += noeud(larg_tot / 2, -5 * h - 0.15, "double barre : $-4$ est interdite pour le quotient", LO, "north")
    POINTS["c4"] = (-4, 1)
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()

C5 = [("$a < b \\Rightarrow \\dfrac{1}{a} > \\dfrac{1}{b}$", "$a = -1$, $b = 2$ :\\\\$-1 < 0{,}5$", False),
      ("$\\sqrt{x^{2}} = x$", "$x = -2$ : $\\sqrt{4} = 2$", False),
      ("$(x - 3)^{2} \\geq 0$", "un carré est positif", True),
      ("$0 < a < b \\Rightarrow a^{2} < b^{2}$", "$b^{2} - a^{2} =$\\\\$(b - a)(b + a) > 0$", True),
      ("$\\dfrac{x + 6}{2} = \\dfrac{x}{2} + 3$", "$\\dfrac{6}{2} = 3$", True)]


def c5_corrige():
    lignes = [["affirmation", "justification", "verdict"]]
    styles, fonds = {}, {}
    for i, (a, j, ok) in enumerate(C5, start=1):
        lignes.append([a, j, "vraie" if ok else "fausse"])
        styles[(i, 2)] = CV if ok else f"cel,text={OR}"
        if not ok:
            fonds[(i, 2)] = "otOrange!15"
            styles[(i, 1)] = f"cel,text={OR}"
    s = tableau(0, 0, [3.0, 3.5, 1.4], 0.9, lignes, styles, fonds)
    POINTS["c5"] = [ok for *_, ok in C5]
    return fig(s)


FIGURES["c5_corrige"] = c5_corrige()

# ================================================================ épreuve : le bassin et son allée
KB = 0.36   # cm par mètre ; dessin avec x = 9 m


def bassin(x=9, allée=3, corrige=False):
    T = x + 2 * allée
    s = f"\\filldraw[fill=otNavy!10,draw=otNavy,line width=0.9pt] (0,0) rectangle ({f(T * KB)},{f(T * KB)});\n"
    s += (f"\\filldraw[fill=blue!14,draw=otNavy,line width=0.9pt] ({f(allée * KB)},{f(allée * KB)}) rectangle "
          f"({f((allée + x) * KB)},{f((allée + x) * KB)});\n")
    if not corrige:
        s += noeud(T * KB / 2, T * KB / 2, "bassin", "leg,text=otNavy")
        s += noeud(T * KB / 2, (allée + x) * KB - 0.08, "$x$", "leg", "north")
        s += noeud(T * KB / 2, allée * KB / 2, "allée", "legG")
        s += f"\\draw[otMuted,line width=0.6pt,{DFLECHE}] ({f((allée + x) * KB)},{f(T * KB * 0.3)}) -- ({f(T * KB)},{f(T * KB * 0.3)});\n"
        s += noeud((allée + x / 2 + allée / 2 + x / 2) * KB, T * KB * 0.3 + 0.05, "$3$ m", "leg", "south")
        s += f"\\draw[otMuted,line width=0.6pt,{DFLECHE}] (0,-0.3) -- ({f(T * KB)},-0.3);\n"
        s += noeud(T * KB / 2, -0.38, "$x + 6$", "leg", "north")
    return s


FIGURES["ex_enonce"] = fig(bassin())


def x1_corrige():
    x, a = 9, 3
    T = x + 2 * a
    s = ""
    # 4 rectangles 3 × x (vert) et 4 coins 3 × 3 (orange)
    rects = [(a, 0, x, a), (a, a + x, x, a), (0, a, a, x), (a + x, a, a, x)]
    for (rx, ry, w, hh) in rects:
        s += (f"\\filldraw[fill=otGreen!22,draw={VD},line width=0.6pt] ({f(rx * KB)},{f(ry * KB)}) rectangle "
              f"({f((rx + w) * KB)},{f((ry + hh) * KB)});\n")
        s += noeud((rx + w / 2) * KB, (ry + hh / 2) * KB, "$3x$", CV)
    for (cx, cy) in ((0, 0), (a + x, 0), (0, a + x), (a + x, a + x)):
        s += (f"\\filldraw[fill=otOrange!20,draw={OR},line width=0.6pt] ({f(cx * KB)},{f(cy * KB)}) rectangle "
              f"({f((cx + a) * KB)},{f((cy + a) * KB)});\n")
        s += noeud((cx + a / 2) * KB, (cy + a / 2) * KB, "$9$", f"cel,text={OR}")
    s += (f"\\filldraw[fill=blue!14,draw=otNavy,line width=0.9pt] ({f(a * KB)},{f(a * KB)}) rectangle "
          f"({f((a + x) * KB)},{f((a + x) * KB)});\n")
    s += noeud(T * KB / 2, T * KB / 2, "bassin\\\\$x^{2}$", "leg,text=otNavy")
    s += noeud(T * KB + 0.3, T * KB * 0.62, "$4 \\times 3x = 12x$", LV, "west")
    s += noeud(T * KB + 0.3, T * KB * 0.38, "$4 \\times 9 = 36$", LO, "west")
    s += noeud(T * KB / 2, -0.15, "allée : $12x + 36$", LV, "north")
    POINTS["x1"] = [((v + 6) ** 2 - v * v, 12 * v + 36) for v in (1, 5, 9, 10)]
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()

FIGURES["x2_corrige"] = fig(pile([
    ("$12x + 36 = 156$", "neutre", 0.55),
    ("$12x = 156 - 36 = 120$", "neutre", 0.55),
    ("$x = \\dfrac{120}{12} = 10$", "vert", 0.95),
    ("contrôle : $12 \\times 10 + 36 = 156$", "gris", 0.55)], 5.6))
POINTS["x2"] = (156 - 36) / 12


def x3_corrige():
    c = 2.4
    s = f"\\filldraw[fill=blue!14,draw=otNavy,line width=0.9pt] (0,0) rectangle ({f(c)},{f(c)});\n"
    s += noeud(c / 2, c / 2, "aire\\\\$80$ m²", "leg,text=otNavy")
    s += noeud(c / 2, -0.1, "$x = 4\\sqrt{5} \\approx 8{,}94$ m", LV, "north")
    s += pile([("$x^{2} = 80$ et $x > 0$", "neutre", 0.55),
               ("$x = \\sqrt{80} = \\sqrt{16 \\times 5}$", "neutre", 0.55),
               ("$x = 4\\sqrt{5}$ : $a = 4$", "vert", 0.55)], 3.9, x0=c + 2.45, y0=c + 0.05)
    POINTS["x3"] = (sqrt(80), 4 * sqrt(5))
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()

FIGURES["x4_corrige"] = fig(pile([
    ("$V = 80 \\times 1{,}5 = 120$ m³", "neutre", 0.55),
    ("$120$ m³ $= 120 \\times 10^{3}$ L $= 1{,}2 \\times 10^{2} \\times 10^{3}$ L", "neutre", 0.6),
    ("$V = 1{,}2 \\times 10^{5}$ L", "vert", 0.55)], 6.8))
POINTS["x4"] = 80 * 1.5 * 1000

FIGURES["x5_corrige"] = fig(pile([
    ("$\\dfrac{12x + 36}{x^{2}} = \\dfrac{12x}{x^{2}} + \\dfrac{36}{x^{2}}$", "neutre", 1.0),
    ("$\\dfrac{12x}{x^{2}} = \\dfrac{12}{x}$ car $x \\neq 0$", "neutre", 1.0),
    ("$\\dfrac{12}{x} + \\dfrac{36}{x^{2}}$ ; avec $x = 6$ : $2 + 1 = 3 = \\dfrac{108}{36}$", "vert", 1.0)], 6.8))
POINTS["x5"] = [((12 * v + 36) / v ** 2, 12 / v + 36 / v ** 2) for v in (1, 2, 6, 7.5)]


def x6_corrige():
    s = pile([("$25(12x + 36) \\leq 3\\,000$", "neutre", 0.55),
              ("$12x + 36 \\leq 120$ (division par $25 > 0$)", "neutre", 0.55),
              ("$12x \\leq 84$, donc $x \\leq 7$", "vert", 0.55)], 6.0, x0=3.4)
    k = 0.62
    y = -3.1
    s += f"\\draw[otInk!80,line width=0.7pt,{FLECHE}] (-0.15,{f(y)}) -- ({f(11 * k)},{f(y)});\n"
    for v in range(0, 11):
        s += f"\\draw[otInk!80,line width=0.6pt] ({f(v * k)},{f(y - 0.1)}) -- ({f(v * k)},{f(y + 0.1)});\n"
        s += noeud(v * k, y - 0.25, f"${v}$", "leg", "north")
    s += f"\\draw[{VD},line width=4.5pt,opacity=0.55] (0,{f(y)}) -- ({f(7 * k)},{f(y)});\n"
    s +=(f"\\draw[{VD},line width=1.4pt] ({f(-0.1)},{f(y + 0.17)}) -- (0,{f(y + 0.17)}) -- (0,{f(y - 0.17)}) -- "
          f"({f(-0.1)},{f(y - 0.17)});\n")
    s += (f"\\draw[{VD},line width=1.4pt] ({f(7 * k - 0.1)},{f(y + 0.17)}) -- ({f(7 * k)},{f(y + 0.17)}) -- "
          f"({f(7 * k)},{f(y - 0.17)}) -- ({f(7 * k - 0.1)},{f(y - 0.17)});\n")
    s += noeud(3.5 * k, y + 0.3, "$x \\in {]0\\,;7]}$", LV, "south")
    POINTS["x6"] = (3000 / 25 - 36) / 12
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()

X7 = [("$(x + 6)^{2} = x^{2} + 36$", "oubli de $12x$", False),
      ("$12x + 36 = 12(x + 3)$", "on redéveloppe", True),
      ("$x^{2} = 80$ : $x = 4\\sqrt{5}$", "côté positif", True),
      ("$12x \\leq 84 \\iff x \\leq 7$", "$12 > 0$", True),
      ("$\\sqrt{x^{2} + 36} = x + 6$", "$x = 8$ : $10 \\neq 14$", False)]


def x7_corrige():
    lignes = [["étape", "contrôle", "verdict"]]
    styles, fonds = {}, {}
    for i, (e, c, ok) in enumerate(X7, start=1):
        lignes.append([e, c, "correcte" if ok else "fausse"])
        styles[(i, 2)] = CV if ok else f"cel,text={OR}"
        if not ok:
            fonds[(i, 2)] = "otOrange!15"
    s = tableau(0, 0, [3.45, 2.95, 1.65], 0.62, lignes, styles, fonds)
    POINTS["x7"] = [ok for *_, ok in X7]
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()


def x8_corrige():
    s = pile([("$(x + 6)^{2} = 196 = 14^{2}$", "neutre", 0.6),
              ("$x + 6 = 14$ ou $x + 6 = -14$", "neutre", 0.55),
              ("$x = 8$ ou $x = -20$", "neutre", 0.55),
              ("côté positif : $x = 8$ m", "vert", 0.55)], 5.0, x0=2.5)
    POINTS["x8"] = [v for v in (8, -20) if (v + 6) ** 2 == 196]
    return fig(s)


FIGURES["x8_corrige"] = x8_corrige()
