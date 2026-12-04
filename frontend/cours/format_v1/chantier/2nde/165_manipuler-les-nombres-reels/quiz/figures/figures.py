# -*- coding: utf-8 -*-
r"""Figures du quiz « Manipuler les nombres réels » (mathématiques Seconde, notion 165).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Droites graduées à l'échelle (x = (v − vmin) × k), intervalles dessinés avec leurs vrais crochets (tournés vers la
partie coloriée si la borne est incluse), distances et zooms calculés ; valeurs exportées dans POINTS et contrôlées
par verif_quiz.py. Énoncés sans vert ; corrigés complétés en vert foncé ; aucun texte sur un trait.
"""
from fractions import Fraction
from math import sqrt

PREAMBULE_EXTRA = r"""
\usetikzlibrary{decorations.pathreplacing}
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
BL = "otNavy"
FLECHE = "-{Stealth[length=1.6mm]}"
DFLECHE = "{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}"


def f(v):
    return f"{v:.3f}"


def fr(v, d):
    return f"{v:.{d}f}".replace(".", "{,}")


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def boite(x, y, t, w, h=0.55, verte=False):
    if verte:
        cadre, stc = f"fill=otGreen!16,draw={VD}", CV
    else:
        cadre, stc = "fill=white,draw=otNavy!60", "cel"
    return (f"\\filldraw[{cadre},line width=0.6pt,rounded corners=2pt] ({f(x - w / 2)},{f(y - h / 2)}) rectangle "
            f"({f(x + w / 2)},{f(y + h / 2)});\n" + noeud(x, y, t, stc))


def pile(items, w, ecart=0.32):
    s, y = "", 0.0
    for i, (t, v, h) in enumerate(items):
        yc = y - h / 2
        s += boite(0, yc, t, w, h, v)
        y = yc - h / 2
        if i < len(items) - 1:
            s += f"\\draw[otMuted,line width=0.6pt,{FLECHE}] (0,{f(y)}) -- (0,{f(y - ecart)});\n"
            y -= ecart
    return s


def tableau(x0, y0, larg, h, lignes, styles=None):
    styles = styles or {}
    xs = [x0]
    for w in larg:
        xs.append(xs[-1] + w)
    n = len(lignes)
    s = f"\\fill[otNavy!8] ({f(x0)},{f(y0 - h)}) rectangle ({f(xs[-1])},{f(y0)});\n"
    for i in range(n + 1):
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x0)},{f(y0 - i * h)}) -- ({f(xs[-1])},{f(y0 - i * h)});\n"
    for x in xs:
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x)},{f(y0)}) -- ({f(x)},{f(y0 - n * h)});\n"
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            st = styles.get((i, j), "cel,text=otNavy" if i == 0 else "cel")
            s += noeud((xs[j] + xs[j + 1]) / 2, y0 - (i + 0.5) * h, "\\strut " + t, st)
    return s


def droite(vmin, vmax, k, etiquettes, d=0, y=0.0, graduations=None, mineures=None):
    """Droite graduée orientée ; x = (v − vmin) × k."""
    X = lambda v: (v - vmin) * k
    s = f"\\draw[otInk!80,line width=0.7pt,{FLECHE}] ({f(X(vmin) - 0.15)},{f(y)}) -- ({f(X(vmax) + 0.3)},{f(y)});\n"
    for v in mineures or []:
        s += f"\\draw[otInk!60,line width=0.4pt] ({f(X(v))},{f(y - 0.06)}) -- ({f(X(v))},{f(y + 0.06)});\n"
    for v in graduations if graduations is not None else etiquettes:
        s += f"\\draw[otInk!80,line width=0.6pt] ({f(X(v))},{f(y - 0.1)}) -- ({f(X(v))},{f(y + 0.1)});\n"
    for v in etiquettes:
        s += noeud(X(v), y - 0.25, f"${fr(v, d)}$", "leg", "north")
    return s, X


def crochet(x, y, cote, inclus, coul, h=0.17):
    sens = 1 if (cote == "g") == inclus else -1
    return (f"\\draw[{coul},line width=1.4pt] ({f(x + sens * 0.1)},{f(y + h)}) -- ({f(x)},{f(y + h)}) -- "
            f"({f(x)},{f(y - h)}) -- ({f(x + sens * 0.1)},{f(y - h)});\n")


def bande(X, a, b, y, coul, ga=True, db=True, xmin=None, xmax=None, ep=4.5):
    """Intervalle de a à b (None = infini) ; ga, db : bornes incluses ; xmin/xmax : extrémités du dessin."""
    x1 = X(a) if a is not None else xmin
    x2 = X(b) if b is not None else xmax
    s = f"\\draw[{coul},line width={ep}pt,opacity=0.55] ({f(x1)},{f(y)}) -- ({f(x2)},{f(y)});\n"
    if a is not None:
        s += crochet(X(a), y, "g", ga, coul)
    if b is not None:
        s += crochet(X(b), y, "d", db, coul)
    return s


def point(x, y, coul=BL, r=0.07):
    return f"\\fill[{coul}] ({f(x)},{f(y)}) circle ({r});\n"


def ensembles(exemples, vert):
    """Ensembles emboîtés N ⊂ Z ⊂ D ⊂ Q ⊂ R ; exemples gris, nombre étudié en vert."""
    cadres = [("\\mathbb{R}", 0.0, 7.8, 3.4, "white"), ("\\mathbb{Q}", 0.15, 6.4, 2.9, "otNavy!4"),
              ("\\mathbb{D}", 0.3, 4.9, 2.4, "otNavy!8"), ("\\mathbb{Z}", 0.45, 2.5, 1.9, "otNavy!12"),
              ("\\mathbb{N}", 0.6, 1.5, 1.4, "otNavy!17")]
    s = ""
    for nom, a, b, h, coul in cadres:
        s += f"\\filldraw[fill={coul},draw=otNavy!60,line width=0.6pt,rounded corners=3pt] ({f(a)},{f(a)}) rectangle ({f(b)},{f(h)});\n"
        s += noeud(b - 0.08, h - 0.06, f"${nom}$", "leg,text=otNavy", "north east")
    for (x, y, t) in exemples:
        s += noeud(x, y, t, "legG")
    x, y, t = vert
    s += noeud(x, y, t, LV)
    return s


# ================================================================ quiz 1
FIGURES["a1_corrige"] = fig(ensembles([(1.05, 0.85, "$5$"), (2.0, 1.0, "$-3$"), (5.65, 1.3, "$\\dfrac{1}{3}$"),
                                       (7.1, 1.4, "$\\sqrt{2}$")], (3.7, 1.15, "$\\dfrac{21}{28} = 0{,}75$")))
POINTS["a1"] = Fraction(21, 28)

FIGURES["a2_corrige"] = fig(pile([
    ("$40 = 2^{3} \\times 5$ : facteurs $2$ et $5$ seulement", False, 0.55),
    ("$\\dfrac{9}{40} = \\dfrac{9 \\times 25}{40 \\times 25} = \\dfrac{225}{1\\,000}$", False, 0.95),
    ("$\\dfrac{9}{40} = 0{,}225$ : nombre décimal", True, 0.8)], 6.4))
POINTS["a2"] = Fraction(9, 40)

FIGURES["a3_corrige"] = fig(pile([
    ("$1\\,000x = 135{,}135\\,135\\ldots$\\\\$x = \\phantom{13}0{,}135\\,135\\ldots$", False, 0.95),
    ("on soustrait : $999x = 135$", False, 0.55),
    ("$x = \\dfrac{135}{999} = \\dfrac{27 \\times 5}{27 \\times 37} = \\dfrac{5}{37}$", True, 0.95)], 6.4))
POINTS["a3"] = Fraction(135, 999)

A4 = [("$\\cap$", (-2, 3, True, True), (0, 5, False, False), (0, 3, False, True), "${]0\\,;3]}$"),
      ("$\\cup$", (-2, 3, True, True), (0, 5, False, False), (-2, 5, True, False), "${[-2\\,;5[}$"),
      ("$\\cap$", (None, 1, True, False), (1, 4, True, True), None, "$\\varnothing$"),
      ("$\\cup$", (None, 1, True, True), (1, 4, True, True), (None, 4, True, True), "${]{-\\infty}\\,;4]}$")]


def a4_corrige():
    s = ""
    k, vmin, vmax = 0.6, -3, 6
    for r, (op, I, J, R, txt) in enumerate(A4):
        y = -1.85 * r
        d, X = droite(vmin, vmax, k, list(range(-3, 7)), y=y)
        s += d
        xmin, xmax = X(vmin) - 0.1, X(vmax) + 0.1
        s += bande(X, I[0], I[1], y + 0.95, OR, I[2], I[3], xmin, xmax, 3)
        s += bande(X, J[0], J[1], y + 0.5, BL, J[2], J[3], xmin, xmax, 3)
        if R:
            s += bande(X, R[0], R[1], y, VD, R[2], R[3], xmin, xmax)
        s += noeud(-0.45, y + 0.72, op, "leg", "east")
        s += noeud(X(vmax) + 0.5, y + 0.1, "$=$ " + txt, LV, "west")
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()
POINTS["a4"] = A4


def a5(cor):
    d, X = droite(-4, 5, 0.75, list(range(-4, 6)))
    s = d + bande(X, -2, 3.5, 0, VD if cor else BL, False, True)
    if not cor:
        s += noeud(X(3.5), 0.26, "$3{,}5$", "leg", "south")
    else:
        for n in range(-1, 4):
            s += point(X(n), 0, VD, 0.075)
        x10 = X(sqrt(10))
        s += f"\\draw[{VD},line width=0.7pt] ({f(x10)},0.25) -- ({f(x10)},0.72);\n"
        s += noeud(x10 + 0.02, 0.75, "$\\sqrt{10} \\approx 3{,}16$", LV, "south east")
        s += noeud(X(3.5) + 0.05, 0.3, "$\\dfrac{7}{2} = 3{,}5$ (incluse)", LV, "south west")
        s += noeud(X(0.5), -0.87, "$-2$ exclu ; entiers de $I$ : $-1$, $0$, $1$, $2$, $3$ ($5$ entiers)", LV, "north")
    return fig(s)


FIGURES["a5_enonce"] = a5(False)
FIGURES["a5_corrige"] = a5(True)
POINTS["a5"] = (-2, 3.5)


# ================================================================ quiz 2
def b1_corrige():
    d, X = droite(-4, 5, 0.75, list(range(-4, 6)))
    s = d
    for v, t in ((-2.5, "$-2{,}5$"), (4, "$4$")):
        s += point(X(v), 0, BL, 0.08) + noeud(X(v), 0.15, t, "leg", "south")
    s += f"\\draw[{VD},line width=0.9pt,{DFLECHE}] ({f(X(-2.5))},0.75) -- ({f(X(4))},0.75);\n"
    s += noeud(X(0.75), 0.8, "distance : $|4 - (-2{,}5)| = 6{,}5$", LV, "south")
    for a, b, t in ((-2.5, 0, "$2{,}5$"), (0, 4, "$4$")):
        s += (f"\\draw[decorate,decoration={{brace,amplitude=4pt,mirror}},otMuted,line width=0.6pt] "
              f"({f(X(a) + 0.03)},-0.72) -- ({f(X(b) - 0.03)},-0.72);\n")
        s += noeud((X(a) + X(b)) / 2, -0.9, t, "legG", "north")
    POINTS["b1"] = abs(4 - (-2.5))
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()


def b2_corrige():
    d, X = droite(-8, 1, 0.7, list(range(-8, 2)))
    s = d + point(X(-4), 0, BL, 0.08) + point(X(-1.5), 0, BL, 0.08)
    s += noeud(X(-4), 0.15, "$-4$", "leg", "south") + noeud(X(-1.5), 0.15, "$x$", "leg", "south")
    s += f"\\draw[{VD},line width=0.9pt,{DFLECHE}] ({f(X(-4))},0.75) -- ({f(X(-1.5))},0.75);\n"
    s += noeud(X(-2.75), 0.8, "$|x + 4|$", LV, "south")
    s += noeud(X(-3.5), -0.82, "$|x + 4|$ est une distance : toujours $\\ge 0$, jamais égale à $-2$", LV, "north")
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()


def b3_corrige():
    d, X = droite(-7, 1, 0.75, list(range(-7, 2)))
    s = d + bande(X, -5.5, -0.5, 0, VD, False, False)
    for n in range(-5, 0):
        s += point(X(n), 0, VD, 0.075)
    s += point(X(-3), 0.62, BL, 0.07)
    for a, b in ((-5.5, -3), (-3, -0.5)):
        s += f"\\draw[{VD},line width=0.8pt,{DFLECHE}] ({f(X(a))},0.62) -- ({f(X(b))},0.62);\n"
        s += noeud((X(a) + X(b)) / 2, 0.67, "$2{,}5$", LV, "south")
    s += noeud(X(-3), 1.12, "centre $-3$", "leg", "south")
    s += noeud(X(-5.5), -0.74, "$-5{,}5$", LV, "north") + noeud(X(-0.5), -0.74, "$-0{,}5$", LV, "north")
    s += noeud(X(-3), -1.22, "$5$ entiers : $-5$, $-4$, $-3$, $-2$, $-1$", LV, "north")
    POINTS["b3"] = [n for n in range(-10, 10) if abs(n + 3) < 2.5]
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()


def b4_corrige():
    d, X = droite(-7, 2, 0.7, list(range(-7, 3)))
    xmin, xmax = X(-7) - 0.1, X(2) + 0.25
    s = d + bande(X, None, -4, 0, VD, True, True, xmin, xmax) + bande(X, -1, None, 0, VD, True, True, xmin, xmax)
    s += point(X(-2.5), 0.62, BL, 0.07)
    for a, b in ((-4, -2.5), (-2.5, -1)):
        s += f"\\draw[otMuted,line width=0.8pt,{DFLECHE}] ({f(X(a))},0.62) -- ({f(X(b))},0.62);\n"
        s += noeud((X(a) + X(b)) / 2, 0.67, "$1{,}5$", "legG", "south")
    s += noeud(X(-2.5), 1.12, "centre $-2{,}5$", "leg", "south")
    s += noeud(X(-2.5), -0.82, "$x \\in {]{-\\infty}\\,;-4]} \\cup {[-1\\,;+\\infty[}$ : au moins $1{,}5$ de $-2{,}5$", LV, "north")
    POINTS["b4"] = (-2.5 - 1.5, -2.5 + 1.5)
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()


def b5_corrige():
    vals = [round(2.640 + 0.001 * i, 3) for i in range(11)]
    d, X = droite(2.640, 2.650, 600, [2.640, 2.645, 2.650], 3, graduations=vals)
    r7 = sqrt(7)
    s = d + bande(X, 2.645, 2.646, 0, VD, True, True)
    s += point(X(r7), 0, VD, 0.08)
    s += f"\\draw[{VD},line width=0.7pt] ({f(X(r7))},0.28) -- ({f(X(r7))},0.6);\n"
    s += noeud(X(r7), 0.62, "$\\sqrt{7} \\approx 2{,}645\\,75$", LV, "south")
    s += noeud(X(2.640), -0.74, "troncature\\\\$2{,}64$", "legG", "north")
    s += noeud(X(2.650), -0.74, "arrondi\\\\$2{,}65$", LV, "north")
    s += noeud(X(2.645), -0.74, "encadrement\\\\$[2{,}645\\,;2{,}646]$", LV, "north")
    POINTS["b5"] = r7
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()


# ================================================================ quiz 3
def c1_corrige():
    chiffres = ["0", ",", "0", "3", "0", "4", "0"]
    s, x = "", 0.0
    for i, c in enumerate(chiffres):
        if c == ",":
            s += noeud(x + 0.12, -0.18, "$,$", "leg")
            x += 0.3
            continue
        sig = i >= 3
        coul = f"fill=otGreen!16,draw={VD}" if sig else "fill=otNavy!6,draw=otMuted"
        s += f"\\filldraw[{coul},line width=0.6pt,rounded corners=2pt] ({f(x)},-0.3) rectangle ({f(x + 0.55)},0.3);\n"
        s += noeud(x + 0.275, 0, f"${c}$", CV if sig else "legG")
        x += 0.65
    s += (f"\\draw[decorate,decoration={{brace,amplitude=4pt}},otMuted,line width=0.6pt] (0,0.42) -- ({f(1.5)},0.42);\n")
    s += noeud(0.75, 0.58, "zéros de tête : non significatifs", "legG", "south")
    s += (f"\\draw[decorate,decoration={{brace,amplitude=4pt,mirror}},{VD},line width=0.6pt] ({f(1.6)},-0.42) -- ({f(x - 0.1)},-0.42);\n")
    s += noeud((1.6 + x - 0.1) / 2, -0.6, "$4$ chiffres significatifs", LV, "north")
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()
FIGURES["c2_corrige"] = fig(ensembles([(1.05, 0.85, "$5$"), (2.0, 1.0, "$-3$"), (3.7, 1.15, "$0{,}25$"),
                                       (7.1, 1.4, "$\\pi$")], (5.65, 1.3, "$\\dfrac{1}{3}$")))

FIGURES["c3_corrige"] = fig(pile([
    ("$3$ h $10$ min $= 3 + \\dfrac{10}{60} = \\dfrac{19}{6}$ h", False, 0.95),
    ("$v = \\dfrac{12{,}4}{19/6} = \\dfrac{74{,}4}{19} \\approx 3{,}915\\,8$ km/h", False, 0.95),
    ("trois chiffres significatifs : $v \\approx 3{,}92$ km/h", True, 0.55)], 6.6))
POINTS["c3"] = 12.4 / (19 / 6)


def zoom(a, b, k, etiq, d, x, nom_x, y=0.0, gauche="", droite_="", vert_droite=True, pas=None):
    grads = [round(a + pas * i, 6) for i in range(int(round((b - a) / pas)) + 1)] if pas else None
    s, X = droite(a, b, k, etiq, d, y=y, graduations=grads)
    s += point(X(x), y, VD, 0.08)
    s += f"\\draw[{VD},line width=0.7pt] ({f(X(x))},{f(y + 0.12)}) -- ({f(X(x))},{f(y + 0.45)});\n"
    s += noeud(X(x), y + 0.47, nom_x, LV, "south")
    if gauche:
        s += noeud(X(a), y - 0.74, gauche, "legG" if vert_droite else LV, "north")
    if droite_:
        s += noeud(X(b), y - 0.74, droite_, LV if vert_droite else "legG", "north")
    return s, X


def c4_corrige():
    x = 2 / 7
    s1, _ = zoom(0.28, 0.29, 560, [0.28, 0.285, 0.29], 3, x, "$\\dfrac{2}{7} \\approx 0{,}285\\,71$", 0.0,
                 "troncature\\\\$0{,}28$", "arrondi\\\\$0{,}29$", pas=0.001)
    s2, _ = zoom(0.285, 0.286, 5600, [0.285, 0.2855, 0.286], 4, x, "$\\dfrac{2}{7}$", -2.6,
                 "troncature\\\\$0{,}285$", "arrondi\\\\$0{,}286$", pas=0.0001)
    s = s1 + s2
    s += noeud(-0.3, 0.0, "au centième", "legG", "east") + noeud(-0.3, -2.6, "au millième", "legG", "east")
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()


def c5_corrige():
    x = 5 / 3
    s, X = zoom(1.66, 1.67, 600, [1.66, 1.665, 1.67], 3, x, "$\\dfrac{5}{3} = 1{,}666\\ldots$", 0.0,
                "\\texttt{t} vaut $1{,}66$\\\\(troncature)", "\\texttt{a} vaut $1{,}67$\\\\(arrondi)", pas=0.001)
    s += noeud(X(1.665), -0.9, "$5/3$ : plus proche\\\\de $1{,}67$ que de $1{,}66$", LV, "north")
    return fig(s)


FIGURES["c5_corrige"] = c5_corrige()

# ================================================================ épreuve : la chambre froide
RELEVES = [-19.6, -17.2, -20.8, -15.5, -16.9, -21.0]
FIGURES["ex_enonce"] = fig(tableau(0, 0, [1.5] + [0.95] * 6, 0.6, [
    ["heure"] + [f"{h} h" for h in range(1, 7)],
    ["$\\theta$ (°C)"] + [f"${fr(t, 1)}$" for t in RELEVES]]))
POINTS["releves"] = RELEVES


def x1_corrige():
    d, X = droite(-22, -14, 0.8, list(range(-22, -13, 2)), graduations=list(range(-22, -13)))
    s = d + bande(X, -20.5, -15.5, 0, VD, True, True)
    s += point(X(-18), 0, BL, 0.08)
    s += noeud(X(-20.5), 0.26, "$-20{,}5$", LV, "south") + noeud(X(-15.5), 0.26, "$-15{,}5$", LV, "south")
    for a, b in ((-20.5, -18), (-18, -15.5)):
        s += f"\\draw[otMuted,line width=0.8pt,{DFLECHE}] ({f(X(a))},0.85) -- ({f(X(b))},0.85);\n"
        s += noeud((X(a) + X(b)) / 2, 0.9, "$2{,}5$", "legG", "south")
    s += noeud(X(-18), 1.3, "centre $-18$, rayon $2{,}5$", "leg", "south")
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    d, X = droite(-17, -14, 2.0, [-17, -16, -15, -14])
    s = d + bande(X, None, -15.5, 0, VD, True, True, X(-17) - 0.1, None)
    s += point(X(-15.5), 0, VD, 0.09)
    s += noeud(X(-15.5), 0.3, "$-15{,}5$ : borne incluse,\\\\le relevé est conforme", LV, "south")
    s += noeud(X(-16.3), -0.82, "$\\lvert -15{,}5 + 18 \\rvert = 2{,}5 \\le 2{,}5$", LV, "north")
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def x3_corrige():
    k = 0.8
    X = lambda v: (v + 22) * k
    top = 0.45 * 6 + 0.2
    s = f"\\fill[otGreen!12] ({f(X(-20.5))},0) rectangle ({f(X(-15.5))},{f(top)});\n"
    for v in (-20.5, -15.5):
        s += f"\\draw[{VD},line width=0.7pt,dash pattern=on 3pt off 2pt] ({f(X(v))},0) -- ({f(X(v))},{f(top)});\n"
    d, _ = droite(-22, -14, k, list(range(-22, -13, 2)), graduations=list(range(-22, -13)))
    s += d
    ok = []
    for i, t in enumerate(RELEVES):
        y = top - 0.2 - 0.45 * i
        c = abs(t + 18) <= 2.5
        ok.append(c)
        s += noeud(-0.3, y, f"{i + 1} h", "legG", "east")
        s += point(X(t), y, VD if c else OR, 0.09)
    s += noeud(X(-18), -0.82, f"${sum(ok)}$ relevés conformes (en vert)", LV, "north")
    POINTS["x3"] = ok
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()


def x4_corrige():
    d, X = droite(-22, -17, 1.2, list(range(-22, -16)))
    s = d + point(X(-18), 0, BL, 0.08) + point(X(-20.8), 0, OR, 0.09)
    s += crochet(X(-20.5), 0, "g", True, "otMuted")
    s += noeud(X(-20.5), -0.74, "limite\\\\$-20{,}5$", "legG", "north")
    s += f"\\draw[{VD},line width=0.9pt,{DFLECHE}] ({f(X(-20.8))},0.6) -- ({f(X(-18))},0.6);\n"
    s += noeud(X(-19.4), 0.65, "écart : $\\lvert -20{,}8 + 18 \\rvert = 2{,}8 > 2{,}5$", LV, "south")
    s += noeud(X(-20.8), 0.15, "$-20{,}8$", f"leg,text={OR}", "south east")
    POINTS["x4"] = abs(-20.8 + 18)
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()

FIGURES["x5_corrige"] = fig(pile([
    ("$m' = -\\dfrac{53}{3}$ : quotient d'entiers : $m' \\in \\mathbb{Q}$", False, 0.95),
    ("dénominateur $3$ : $m' = -17{,}666\\ldots$ non décimal", False, 0.55),
    ("$|m' + 18| = 0{,}333\\ldots \\le 2{,}5$ : conforme", True, 0.55)], 7.6))
POINTS["x5"] = Fraction(-53, 3)


def x6_corrige():
    m = -53 / 3
    s, X = droite(-17.8, -17.5, 20, [-17.8, -17.7, -17.6, -17.5], 1,
                  graduations=[round(-17.8 + 0.05 * i, 2) for i in range(7)])
    s += point(X(m), 0, VD, 0.08)
    s += noeud(X(m), -0.74, "$m' = -17{,}666\\ldots$", LV, "north")
    s += f"\\draw[{VD},line width=0.9pt,{DFLECHE}] ({f(X(-17.7))},0.45) -- ({f(X(m))},0.45);\n"
    s += noeud((X(-17.7) + X(m)) / 2, 0.5, "$0{,}033$", LV, "south")
    s += f"\\draw[otMuted,line width=0.9pt,{DFLECHE}] ({f(X(m))},0.95) -- ({f(X(-17.6))},0.95);\n"
    s += noeud((X(-17.6) + X(m)) / 2, 1.0, "$0{,}067$", "legG", "south")
    s += noeud(X(-17.65), -1.27, "le plus proche : $-17{,}7$ (arrondi au dixième)", LV, "north")
    POINTS["x6"] = (abs(m + 17.7), abs(m + 17.6))
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()


def x7_corrige():
    d, X = droite(-23, -13, 0.62, list(range(-22, -13, 2)), graduations=list(range(-23, -12)))
    xmin = X(-23) - 0.1
    s = d
    s += bande(X, -20.5, -15.5, 1.05, BL, True, True, xmin, None, 3)
    s += noeud(X(-15.5) + 0.2, 1.05, "conforme", "leg,text=otNavy", "west")
    s += bande(X, None, -17, 0.55, OR, True, True, xmin, None, 3)
    s += noeud(X(-17) + 0.2, 0.55, "$\\theta \\le -17$", f"leg,text={OR}", "west")
    s += bande(X, -20.5, -17, 0, VD, True, True)
    s += noeud(X(-18.75), -0.74, "à la fois : $[-20{,}5\\,;-17]$", LV, "north")
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()


def x8_corrige():
    lignes = [["relevé", "\\texttt{abs(t + 18)}", "\\texttt{< 2.5}", "\\texttt{<= 2.5}"]]
    styles = {}
    for i, t in enumerate(RELEVES, start=1):
        e = abs(t + 18)
        lignes.append([f"${fr(t, 1)}$", f"${fr(e, 1)}$", "\\texttt{True}" if e < 2.5 else "\\texttt{False}",
                       "\\texttt{True}" if e <= 2.5 else "\\texttt{False}"])
        if t == -15.5:
            styles.update({(i, j): CV for j in range(4)})
    s = tableau(0, 0, [1.4, 2.3, 1.4, 1.5], 0.5, lignes, styles)
    s += noeud(3.3, -3.75, "seul $-15{,}5$ change : compté avec \\texttt{<=}, oublié avec \\texttt{<}", LV, "north")
    POINTS["x8"] = [(abs(t + 18) < 2.5, abs(t + 18) <= 2.5) for t in RELEVES]
    return fig(s)


FIGURES["x8_corrige"] = x8_corrige()
