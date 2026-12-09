# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur le second degré (1re) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/second-degre-premiere --planche --jobs 3

Noms de fichiers en mots séparés par des tirets : ils deviennent l'adresse de
l'image (recherche d'images de Google). Toutes les valeurs dessinées sont
calculées ici à partir des données ci-dessous ; ../verifier.py les reprend et
recontrôle les nombres de l'énoncé, du corrigé et de ces figures.

Règles de placement (aucun texte sur un trait) : le nom d'une racine est écrit
du côté de l'axe où la courbe ne passe pas ; pas de graduation sur une racine
ni sur l'axe de symétrie ; les équations sont écrites en légende, sous le repère.
"""
from fractions import Fraction as F
from math import sqrt

# ---------------------------------------------------------------- données (reprises par verifier.py)
EX1_F = (2, -8, 6)                 # f(x) = 2x² − 8x + 6
EX1_G = (-1, 6, -5)                # g(x) = −x² + 6x − 5
EX1_H_SOMMET, EX1_H_POINT = (1, 3), (0, 5)
EX2 = [(2, 5, -3), (9, -12, 4), (1, 1, 1), (2, 1, -3)]   # les quatre équations ax² + bx + c = 0
EX3_F = (-1, 2, 3)                 # signe de −x² + 2x + 3
EX3_Q2 = (1, -4, 1)                # x² − 4x + 1 < 0
EX3_Q3 = ((1, 2, 0), (3, 6))       # x² + 2x < 3x + 6
EX3_P, EX3_D = (1, 0, -1), (1, 1)  # parabole y = x² − 1, droite y = x + 1
EX4_PRIX, EX4_FIXE, EX4_XMAX, EX4_SEUIL = 70, 600, 60, 400   # C(x) = x² + 600, recette 70x


def val(t, x):
    a, b, c = t
    return a * x * x + b * x + c


def sommet(t):
    a, b, c = t
    al = F(-b, 2 * a)
    return al, val((F(a), F(b), F(c)), al)


def racines(t):
    a, b, c = t
    d = b * b - 4 * a * c
    if d < 0:
        return []
    return sorted({(-b - sqrt(d)) / (2 * a), (-b + sqrt(d)) / (2 * a)})


def f4(x):
    return f"{float(x):.4f}"


def domaine(t, x0, x1, y0, y1):
    """Partie de [x0 ; x1] où la parabole reste entre y0 et y1 (pour ne pas sortir du repère)."""
    a, b, c = t
    bord = y1 if a > 0 else y0
    d = b * b - 4 * a * (c - bord)
    if d <= 0:
        return x0, x1
    r = sorted(((-b - sqrt(d)) / (2 * a), (-b + sqrt(d)) / (2 * a)))
    return max(x0, r[0]), min(x1, r[1])


def expr(t):
    """Expression pgfplots de ax² + bx + c."""
    a, b, c = t
    return f"({a})*x^2 + ({b})*x + ({c})"


def axe(x0, x1, y0, y1, xt, yt, w=6.0, h=5.2, autres=""):
    xs = ",".join(str(v) for v in xt)
    ys = ",".join(str(v) for v in yt)
    return (rf"\begin{{axis}}[otWeb, width={w}cm, height={h}cm, xmin={x0}, xmax={x1}, ymin={y0}, ymax={y1}," "\n"
            rf"  xtick={{{xs}}}, ytick={{{ys}}}{autres}]")


def parabole(t, x0, x1, y0, y1, style="courbe"):
    a0, a1 = domaine(t, x0, x1, y0, y1)
    return rf"  \addplot[{style}, domain={f4(a0)}:{f4(a1)}, samples=160] {{{expr(t)}}};"


def noeud(x, y, texte, ancre, coul="otNavy", fond=True):
    f = "fill=white, " if fond else ""
    return rf"  \node[anchor={ancre}, text={coul}, {f}inner sep=1.2pt] at (axis cs:{f4(x)},{f4(y)}) {{{texte}}};"


def racine(x, texte, cote, coul="otGreenDark"):
    """Nom d'une racine, du côté libre : cote = (« au-dessus » ou « dessous », « gauche » ou « droite »)."""
    v, h = cote
    ancre = ("south" if v == "dessus" else "north") + (" east" if h == "gauche" else " west")
    dx = -0.06 if h == "gauche" else 0.06
    return noeud(x + dx, 0.0, texte, ancre, coul=coul, fond=False).replace("inner sep=1.2pt", "inner sep=2pt")


def legende(lignes, decale=5):
    """Lignes écrites sous le repère (hors des traits)."""
    out = []
    for k, (texte, coul) in enumerate(lignes):
        out.append(rf"  \node[anchor=north, text={coul}, inner sep=1pt, yshift=-{decale + 17 * k}pt] at (rel axis cs:0.5,0) {{{texte}}};")
    return out


def figure(corps):
    return "\n".join([r"\begin{tikzpicture}"] + corps + [r"\end{axis}", r"\end{tikzpicture}"])


# ---------------------------------------------------------------------------
# Exercice 1 : forme canonique, sommet, variations
# ---------------------------------------------------------------------------
def h_trinome():
    (al, be), (x, y) = EX1_H_SOMMET, EX1_H_POINT
    a = F(y - be, (x - al) ** 2)
    return (int(a), int(-2 * a * al), int(a * al * al + be))


def ex1_h(corrige):
    t = h_trinome()
    (sx, sy), (ax_, ay) = EX1_H_SOMMET, EX1_H_POINT
    c = [axe(-1.4, 3.4, -0.6, 8.6, [-1, 1, 2, 3], [1, 3, 5, 7], w=5.2, h=5.6)]
    if corrige:
        c.append(rf"  \draw[seuil] (axis cs:{sx},-0.4) -- (axis cs:{sx},8.3);")
        c.append(noeud(sx + 0.08, 7.75, r"$x = 1$", "west", coul="otOrange!80!black"))
        c.append(rf"  \draw[guide] (axis cs:{ax_},{ay}) -- (axis cs:{2 * sx - ax_},{ay});")
    c.append(parabole(t, -1.4, 3.4, -0.6, 8.4))
    c.append(rf"  \pnt[otGreenDark]{{{sx}}}{{{sy}}}")
    c.append(rf"  \pnt[otRed]{{{ax_}}}{{{ay}}}")
    c.append(noeud(sx + 0.14, sy - 0.1, r"$S(1\,;3)$", "north west", coul="otGreenDark"))
    c.append(noeud(ax_ + 0.12, ay + 0.06, r"$A(0\,;5)$", "south west", coul="otRed"))
    if corrige:
        c.append(rf"  \pnt[otMuted]{{{2 * sx - ax_}}}{{{ay}}}")
        c.append(noeud(2 * sx - ax_ + 0.12, ay - 0.06, r"$A'(2\,;5)$", "north west", coul="otMuted"))
        c += legende([(r"$h(x) = 2(x - 1)^2 + 3$", "otNavy")], decale=16)
    else:
        c.append(noeud(2.55, 5.6, r"$\mathcal{P}$", "west"))
    return figure(c)


def ex1_f():
    t = EX1_F
    al, be = sommet(t)
    c = [axe(-0.7, 4.7, -2.9, 6.7, [4], [-2, 2, 4], w=5.8, h=5.4)]
    c.append(rf"  \draw[seuil] (axis cs:{al},-2.75) -- (axis cs:{al},6.5);")
    c.append(parabole(t, -0.7, 4.7, -2.9, 6.5))
    c.append(rf"  \draw[guide] (axis cs:0,{be}) -- (axis cs:{al},{be});")
    c.append(rf"  \pnt[otGreenDark]{{{al}}}{{{be}}}")
    c.append(noeud(al + 0.15, be - 0.05, r"$S(2\,;-2)$", "north west", coul="otGreenDark"))
    c.append(noeud(al + 0.1, 5.9, r"$x = 2$", "west", coul="otOrange!80!black"))
    c.append(racine(1, r"$1$", ("dessous", "gauche"), coul="otMuted"))
    c.append(racine(3, r"$3$", ("dessous", "droite"), coul="otMuted"))
    c.append(noeud(3.98, 4.2, r"$\mathcal{C}_f$", "west", fond=False))
    c += legende([(r"$a = 2 > 0$ : parabole tournée vers le haut", "otMuted")], decale=16)
    return figure(c)


def ex1_g():
    t = EX1_G
    al, be = sommet(t)
    c = [axe(-0.5, 6.5, -3.4, 5.6, [2, 4, 6], [-2, 2, 4], w=6.2, h=5.2)]
    c.append(rf"  \draw[seuil] (axis cs:{al},-3.25) -- (axis cs:{al},5.4);")
    c.append(parabole(t, -0.5, 6.5, -3.3, 5.6))
    c.append(rf"  \draw[guide] (axis cs:0,{be}) -- (axis cs:{al},{be});")
    c.append(rf"  \pnt[otGreenDark]{{{al}}}{{{be}}}")
    c.append(noeud(al + 0.15, be + 0.12, r"$S(3\,;4)$", "south west", coul="otGreenDark"))
    c.append(noeud(al + 0.1, -2.6, r"$x = 3$", "west", coul="otOrange!80!black"))
    c.append(racine(1, r"$1$", ("dessus", "gauche"), coul="otMuted"))
    c.append(racine(5, r"$5$", ("dessus", "droite"), coul="otMuted"))
    c.append(noeud(5.75, -0.6, r"$\mathcal{C}_g$", "west", fond=False))
    c += legende([(r"$a = -1 < 0$ : parabole tournée vers le bas", "otMuted")], decale=16)
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 2 : équations, discriminant
# ---------------------------------------------------------------------------
def trois_cas():
    """Les trois cas du discriminant, sur trois petits repères sans valeurs (méthode, pas de réponse)."""
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    cas = [(0.0, -1.2, r"$\Delta > 0$", "deux racines"), (3.1, 0.0, r"$\Delta = 0$", "une racine double"),
           (6.2, 0.9, r"$\Delta < 0$", "pas de racine")]
    for ox, k, titre, leg in cas:
        t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=1.8mm]}}] ({ox - 1.25:.2f},0) -- ({ox + 1.3:.2f},0);")
        pts = " -- ".join(f"({ox + x:.3f},{0.85 * x * x + k:.3f})" for x in [i / 20 - 1.1 for i in range(45)])
        t.append(rf"\draw[otNavy, line width=1.3pt] {pts};")
        if k < 0:
            r = sqrt(-k / 0.85)
            for s in (-1, 1):
                t.append(rf"\fill[otGreenDark] ({ox + s * r:.3f},0) circle (2.3pt);")
        elif k == 0:
            t.append(rf"\fill[otGreenDark] ({ox:.3f},0) circle (2.3pt);")
        t.append(rf"\node[anchor=north, text=otInk, inner sep=1pt] at ({ox:.2f},-1.45) {{{titre}}};")
        t.append(rf"\node[anchor=north, text=otMuted, inner sep=1pt, font=\otRegular\fontsize{{9}}{{11}}\selectfont] at ({ox:.2f},-1.95) {{{leg}}};")
    t.append(r"\node[anchor=north, text=otMuted, inner sep=1pt, font=\otRegular\fontsize{9}{11}\selectfont] at (3.1,-2.55) {parabole $y = ax^2 + bx + c$ avec $a > 0$};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex2_q1():
    t = EX2[0]
    x1, x2 = racines(t)
    c = [axe(-4.2, 1.8, -6.9, 5.2, [-2, -1], [-6, -4, 2, 4], w=6.0, h=6.0,
             autres=", yticklabel style={anchor=west, xshift=2pt, yshift=0pt}")]
    c.append(parabole(t, -4.2, 1.8, -6.9, 5.0))
    for x in (x1, x2):
        c.append(rf"  \pnt[otGreenDark]{{{f4(x)}}}{{0}}")
    c.append(racine(x1, r"$-3$", ("dessous", "gauche")))
    c.append(racine(x2, r"$\frac{1}{2}$", ("dessous", "droite")))
    c += legende([(r"$y = 2x^2 + 5x - 3$ ; $\Delta = 49 > 0$", "otNavy")])
    return figure(c)


def ex2_q2():
    t = EX2[1]
    c = [axe(-0.7, 3.0, -0.9, 4.5, [1, 2], [1, 2, 3], w=5.0, h=5.2)]
    c.append(parabole(t, -0.7, 3.0, -0.9, 4.3))
    c.append(rf"  \pnt[otGreenDark]{{{f4(F(2, 3))}}}{{0}}")
    c.append(noeud(F(2, 3), -0.15, r"$\frac{2}{3}$", "north", coul="otGreenDark", fond=False))
    c += legende([(r"$y = 9x^2 - 12x + 4$ ; $\Delta = 0$", "otNavy")], decale=18)
    return figure(c)


def ex2_q3():
    t = EX2[2]
    al, be = sommet(t)
    c = [axe(-2.7, 1.7, -0.9, 4.5, [-2, -1, 1], [1, 2, 3, 4], w=5.0, h=5.2)]
    c.append(parabole(t, -2.7, 1.7, -0.9, 4.3))
    c.append(rf"  \draw[guide] (axis cs:{f4(al)},0) -- (axis cs:{f4(al)},{f4(be)});")
    c.append(rf"  \pnt[otGreenDark]{{{f4(al)}}}{{{f4(be)}}}")
    c.append(noeud(al + 0.12, be - 0.05, r"$\frac{3}{4}$", "north west", coul="otGreenDark"))
    c += legende([(r"$y = x^2 + x + 1$ ; $\Delta = -3 < 0$", "otNavy")], decale=16)
    return figure(c)


def ex2_q4():
    t = EX2[3]
    x1, x2 = racines(t)
    c = [axe(-2.4, 2.0, -3.7, 4.5, [-1], [-2, -1, 1, 2, 3, 4], w=5.0, h=5.6)]
    c.append(parabole(t, -2.4, 2.0, -3.7, 4.3))
    c.append(rf"  \pnt[otRed]{{{f4(x2)}}}{{0}}")
    c.append(rf"  \pnt[otGreenDark]{{{f4(x1)}}}{{0}}")
    c.append(racine(x2, r"$1$", ("dessous", "droite"), coul="otRed"))
    c.append(racine(x1, r"$-\frac{3}{2}$", ("dessous", "gauche")))
    c += legende([(r"$y = 2x^2 + x - 3$", "otNavy"), (r"$x_1 \times x_2 = -\frac{3}{2}$, donc $x_2 = -\frac{3}{2}$", "otGreenDark")])
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 3 : signe, inéquations, position relative
# ---------------------------------------------------------------------------
def regle_du_signe():
    """La règle du signe d'un trinôme qui a deux racines (méthode, pas de réponse)."""
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    for ox, sgn, titre in ((0.0, 1, r"$a > 0$"), (4.3, -1, r"$a < 0$")):
        t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=1.8mm]}}] ({ox - 1.7:.2f},0) -- ({ox + 1.8:.2f},0);")
        pts = " -- ".join(f"({ox + x:.3f},{sgn * (0.8 * x * x - 0.9):.3f})" for x in [i / 20 - 1.5 for i in range(61)])
        t.append(rf"\draw[otNavy, line width=1.3pt] {pts};")
        r = sqrt(0.9 / 0.8)
        for s in (-1, 1):
            t.append(rf"\fill[otNavy] ({ox + s * r:.3f},0) circle (2.1pt);")
        haut, bas = ("+", "-") if sgn > 0 else ("-", "+")
        coul_ext, coul_int = ("otGreenDark", "otRed") if sgn > 0 else ("otRed", "otGreenDark")
        y_s = 0.32 if sgn > 0 else -0.32
        for x in (-1.45, 1.45):
            t.append(rf"\node[text={coul_ext}, inner sep=1pt, font=\large] at ({ox + x:.2f},{y_s:.2f}) {{${haut}$}};")
        t.append(rf"\node[text={coul_int}, inner sep=1pt, font=\large] at ({ox:.2f},{-y_s:.2f}) {{${bas}$}};")
        for s, nm in ((-1, "x_1"), (1, "x_2")):
            if sgn > 0:
                t.append(rf"\node[anchor=north {'east' if s < 0 else 'west'}, text=otNavy, inner sep=1.5pt] at ({ox + s * r + 0.06 * s:.3f},-0.04) {{${nm}$}};")
            else:
                t.append(rf"\node[anchor=south {'east' if s < 0 else 'west'}, text=otNavy, inner sep=1.5pt] at ({ox + s * r + 0.06 * s:.3f},0.04) {{${nm}$}};")
        t.append(rf"\node[anchor=north, text=otInk, inner sep=1pt] at ({ox:.2f},-1.75) {{{titre}}};")
    t.append(r"\node[anchor=north, text=otMuted, inner sep=1pt, font=\otRegular\fontsize{9}{11}\selectfont, align=center] at (2.15,-2.3) {signe de $a$ à l’extérieur des racines,\\signe contraire entre les racines};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def axe_signes(x0, x1, rac, sgn):
    """Axe des abscisses coloré : vert où le trinôme est positif, rouge où il est négatif."""
    r1, r2 = rac
    pos, neg = ("otGreen", "otRed") if sgn > 0 else ("otRed", "otGreen")
    out = [rf"  \draw[{pos}, line width=3pt, line cap=butt, opacity=0.85] (axis cs:{f4(x0)},0) -- (axis cs:{f4(r1)},0);",
           rf"  \draw[{neg}, line width=3pt, line cap=butt, opacity=0.85] (axis cs:{f4(r1)},0) -- (axis cs:{f4(r2)},0);",
           rf"  \draw[{pos}, line width=3pt, line cap=butt, opacity=0.85] (axis cs:{f4(r2)},0) -- (axis cs:{f4(x1)},0);"]
    return out


def ex3_q1():
    t = EX3_F
    c = [axe(-2.3, 4.3, -3.6, 5.2, [-2, 1, 2, 4], [-2, 2, 4], w=6.0, h=5.2,
             autres=", yticklabel style={anchor=west, xshift=2pt, yshift=0pt}")]
    c += axe_signes(-2.3, 4.2, (-1, 3), -1)
    c.append(parabole(t, -2.3, 4.3, -3.5, 5.2))
    for x in (-1, 3):
        c.append(rf"  \pnt[otNavy]{{{x}}}{{0}}")
    c.append(racine(-1, r"$-1$", ("dessus", "gauche"), coul="otNavy"))
    c.append(racine(3, r"$3$", ("dessus", "droite"), coul="otNavy"))
    c.append(noeud(1.0, 1.3, r"$+$", "center", coul="otGreenDark", fond=False).replace("inner sep", "font=\\Large, inner sep"))
    c.append(noeud(-1.85, 0.55, r"$-$", "center", coul="otRed", fond=False).replace("inner sep", "font=\\Large, inner sep"))
    c.append(noeud(3.85, 0.55, r"$-$", "center", coul="otRed", fond=False).replace("inner sep", "font=\\Large, inner sep"))
    c.append(noeud(2.55, 2.6, r"$\mathcal{C}_f$", "west", fond=False))
    c += legende([(r"$f(x) > 0$ entre $-1$ et $3$, $f(x) < 0$ ailleurs", "otNavy")])
    return figure(c)


def ex3_q2():
    t = EX3_Q2
    x1, x2 = racines(t)
    c = [axe(-0.9, 4.9, -3.7, 4.3, [1, 2, 3, 4], [-3, -2, -1, 2, 4], w=6.0, h=5.4,
             autres=", yticklabel style={anchor=west, xshift=2pt, yshift=0pt}")]
    c.append(rf"  \sol{{{f4(x1)}}}{{{f4(x2)}}}")
    c.append(parabole(t, -0.9, 4.9, -3.7, 4.2))
    c.append(rf"  \borneO{{{f4(x1)}}}")
    c.append(rf"  \borneO{{{f4(x2)}}}")
    c.append(racine(x1 + 0.04, r"$2 - \sqrt{3}$", ("dessus", "droite")))
    c.append(racine(x2 - 0.04, r"$2 + \sqrt{3}$", ("dessus", "gauche")))
    c += legende([(r"$x^2 - 4x + 1 < 0$ pour $2 - \sqrt{3} < x < 2 + \sqrt{3}$", "otGreenDark")])
    return figure(c)


def ex3_q3():
    (a, b, c0), (m, p) = EX3_Q3
    t = (a, b - m, c0 - p)
    c = [axe(-3.3, 4.3, -7.0, 4.2, [-1, 1, 2, 4], [-4, -2, 2], w=6.0, h=5.4)]
    c.append(r"  \sol{-2}{3}")
    c.append(parabole(t, -3.3, 4.3, -7.0, 4.1))
    c.append(r"  \borneO{-2}")
    c.append(r"  \borneO{3}")
    c.append(racine(-2, r"$-2$", ("dessous", "gauche")))
    c.append(racine(3, r"$3$", ("dessous", "droite")))
    c += legende([(r"$y = x^2 - x - 6$ : négatif pour $-2 < x < 3$", "otNavy")])
    return figure(c)


def ex3_q4():
    c = [axe(-2.5, 3.1, -1.7, 5.6, [-2, 2, 3], [2, 3, 4, 5], w=5.8, h=5.6)]
    c.append(r"  \addplot[name path=D0, draw=none, domain=-1:2] {x + 1};")
    c.append(r"  \addplot[name path=P0, draw=none, domain=-1:2, samples=80] {x^2 - 1};")
    c.append(r"  \addplot[otGreen!22] fill between[of=D0 and P0];")
    c.append(parabole(EX3_P, -2.5, 3.1, -1.7, 5.5))
    c.append(r"  \addplot[otOrange, line width=1.3pt, domain=-2.5:3.1] {x + 1};")
    c.append(r"  \pnt[otGreenDark]{-1}{0}")
    c.append(r"  \pnt[otGreenDark]{2}{3}")
    c.append(noeud(-1.45, 0.42, r"$(-1\,;0)$", "east", coul="otGreenDark"))
    c.append(noeud(2.15, 2.85, r"$(2\,;3)$", "north west", coul="otGreenDark"))
    c.append(noeud(2.25, 5.1, r"$\mathcal{P}$", "east"))
    c.append(noeud(2.9, 3.55, r"$\mathcal{D}$", "north west", coul="otOrange!80!black"))
    c += legende([(r"zone verte : $\mathcal{P}$ sous $\mathcal{D}$, pour $-1 < x < 2$", "otGreenDark")])
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 4 : type bac, le bénéfice d'un artisan
# ---------------------------------------------------------------------------
B4 = (-1, EX4_PRIX, -EX4_FIXE)       # B(x) = −x² + 70x − 600


def ex4_situation():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    boites = [(0.0, "otNavy", "otSky", r"$x$ lampes vendues", r"$0 \leqslant x \leqslant 60$"),
              (2.95, "otGreenDark", "otGreen!14", "recette", r"$70$ € par lampe"),
              (5.9, "otOrange!80!black", "otOrange!14", "coût", r"$C(x) = x^2 + 600$")]
    for x, coul, fond, l1, l2 in boites:
        t.append(rf"\draw[{coul}, fill={fond}, line width=0.9pt, rounded corners=4pt] ({x:.2f},0) rectangle ({x + 2.7:.2f},1.5);")
        t.append(rf"\node[anchor=base, text={coul}, inner sep=0pt] at ({x + 1.35:.3f},0.95) {{{l1}}};")
        t.append(rf"\node[anchor=base, text=otInk, inner sep=0pt] at ({x + 1.35:.3f},0.35) {{{l2}}};")
    t.append(r"\node[anchor=north, text=otInk, inner sep=1pt] at (4.3,-0.25) {bénéfice $=$ recette $-$ coût (en euros)};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


ETIQ_AXES = (", xlabel={$x$}, ylabel={€}, "
             "every axis x label/.style={at={(current axis.right of origin)},anchor=west,font=\\normalsize,text=otMuted}, "
             "every axis y label/.style={at={(current axis.above origin)},anchor=south,font=\\normalsize,text=otMuted}")


def ex4_recette_cout():
    c = [axe(0, 64, 0, 4700, [10, 20, 30, 40, 50, 60], [1000, 2000, 3000, 4000], w=6.4, h=5.2,
             autres=", axis lines=left" + ETIQ_AXES)]
    c.append(r"  \addplot[name path=R0, draw=none, domain=10:60] {70*x};")
    c.append(r"  \addplot[name path=C0, draw=none, domain=10:60, samples=80] {x^2 + 600};")
    c.append(r"  \addplot[otGreen!22] fill between[of=R0 and C0];")
    c.append(r"  \addplot[otGreenDark, line width=1.3pt, domain=0:62] {70*x};")
    c.append(r"  \addplot[otOrange, line width=1.3pt, domain=0:62, samples=120] {x^2 + 600};")
    c.append(r"  \pnt{10}{700}")
    c.append(r"  \pnt{60}{4200}")
    c.append(noeud(24, 2000, r"recette $70x$", "south east", coul="otGreenDark"))
    c.append(noeud(33, 1500, r"coût $x^2 + 600$", "north west", coul="otOrange!80!black"))
    c += legende([(r"zone verte : la recette dépasse le coût", "otGreenDark")], decale=20)
    return figure(c)


def ex4_benefice(mode):
    al, be = sommet(B4)
    xt = {"signe": [20, 30, 40, 50], "max": [20, 35, 50], "seuil": [20, 50]}[mode]
    yt = [-400, -200, 200, 400] if mode == "max" else [-400, -200, 200, 400, 600]
    c = [axe(0, 64, -700, 860, xt, yt, w=6.4, h=5.4, autres=ETIQ_AXES)]
    if mode == "signe":
        c += axe_signes(0, 62, (10, 60), -1)
    if mode == "seuil":
        c.append(rf"  \draw[seuil] (axis cs:0,{EX4_SEUIL}) -- (axis cs:62,{EX4_SEUIL});")
        c.append(r"  \sol{20}{50}")
    c.append(rf"  \addplot[courbe, domain=0:60, samples=120] {{{expr(B4)}}};")
    if mode in ("signe", "max"):
        c.append(racine(10, r"$10$", ("dessus", "gauche"), coul="otMuted"))
        c.append(racine(60, r"$60$", ("dessus", "droite"), coul="otMuted"))
    if mode == "signe":
        for x in (10, 60):
            c.append(rf"  \pnt{{{x}}}{{0}}")
        c.append(noeud(35, 150, r"$+$", "center", coul="otGreenDark", fond=False).replace("inner sep", "font=\\Large, inner sep"))
        c.append(noeud(4.5, 130, r"$-$", "center", coul="otRed", fond=False).replace("inner sep", "font=\\Large, inner sep"))
        c += legende([(r"$B(x) > 0$ pour $10 < x < 60$", "otGreenDark")], decale=16)
    if mode == "max":
        c.append(rf"  \draw[guide] (axis cs:{al},0) -- (axis cs:{al},{be}) -- (axis cs:0,{be});")
        c.append(rf"  \pnt[otGreenDark]{{{al}}}{{{be}}}")
        c.append(noeud(al, be + 40, r"maximum $625$ €", "south", coul="otGreenDark"))
        c += legende([(r"$B(x) = -(x - 35)^2 + 625$", "otNavy")], decale=16)
    if mode == "seuil":
        for x in (20, 50):
            c.append(rf"  \draw[guide] (axis cs:{x},0) -- (axis cs:{x},{EX4_SEUIL});")
            c.append(rf"  \pnt[otGreenDark]{{{x}}}{{{EX4_SEUIL}}}")
            c.append(rf"  \borneF{{{x}}}")
        c.append(noeud(57, EX4_SEUIL + 25, r"$400$ €", "south", coul="otOrange!80!black"))
        c += legende([(r"$B(x) \geqslant 400$ pour $20 \leqslant x \leqslant 50$", "otGreenDark")], decale=16)
    c.append(noeud(52, -330, r"$\mathcal{C}_B$", "west", fond=False))
    return figure(c)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Second degré};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 1re spécialité};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Forme canonique, sommet", "Discriminant, racines", "Signe, inéquations", "Type bac : bénéfice"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    ox, oy, s = 6.95, 1.35, 0.55
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=1.6mm]}}] ({ox - 1.55:.2f},{oy:.2f}) -- ({ox + 1.6:.2f},{oy:.2f});")
    pts = " -- ".join(f"({ox + x * s:.3f},{oy + (x * x - 2) * s * 0.5:.3f})" for x in [i / 20 - 2.6 for i in range(105)])
    t.append(rf"\draw[otNavy, line width=1.3pt] {pts};")
    r = sqrt(2)
    for sg in (-1, 1):
        t.append(rf"\fill[otGreenDark] ({ox + sg * r * s:.3f},{oy:.2f}) circle (0.07);")
    t.append(rf"\fill[otOrange] ({ox:.3f},{oy - s:.3f}) circle (0.07);")
    t.append(r"\node[anchor=south, text=otNavy, inner sep=0pt, font=\fontsize{12}{14}\selectfont] at (7.45,4.6) {$\Delta = b^2 - 4ac$};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "parabole-p-sommet-s-1-3-passant-par-a-0-5": ex1_h(False),
    "parabole-f-sommet-s-2-moins-2-minimum-axe-x-egal-2": ex1_f(),
    "parabole-g-tournee-vers-le-bas-maximum-4-en-x-egal-3": ex1_g(),
    "fonction-h-2-x-moins-1-au-carre-plus-3-point-symetrique": ex1_h(True),
    "trois-cas-du-discriminant-positif-nul-negatif-parabole": trois_cas(),
    "racines-moins-3-et-un-demi-discriminant-49": ex2_q1(),
    "racine-double-deux-tiers-discriminant-nul": ex2_q2(),
    "aucune-racine-discriminant-negatif-minimum-trois-quarts": ex2_q3(),
    "racine-evidente-1-produit-des-racines-moins-trois-demis": ex2_q4(),
    "regle-du-signe-d-un-trinome-signe-de-a-a-l-exterieur-des-racines": regle_du_signe(),
    "signe-de-moins-x2-plus-2x-plus-3-positif-entre-moins-1-et-3": ex3_q1(),
    "inequation-x2-moins-4x-plus-1-negatif-entre-2-moins-et-2-plus-racine-3": ex3_q2(),
    "inequation-x2-moins-x-moins-6-negatif-entre-moins-2-et-3": ex3_q3(),
    "position-parabole-et-droite-p-sous-d-entre-moins-1-et-2": ex3_q4(),
    "artisan-lampes-recette-70-euros-par-lampe-cout-x2-plus-600": ex4_situation(),
    "recette-et-cout-benefice-nul-pour-10-et-60-lampes": ex4_recette_cout(),
    "signe-du-benefice-positif-entre-10-et-60-lampes": ex4_benefice("signe"),
    "benefice-maximal-625-euros-pour-35-lampes": ex4_benefice("max"),
    "benefice-au-moins-400-euros-entre-20-et-50-lampes": ex4_benefice("seuil"),
    "carte-exercices-second-degre-premiere": carte(),
}
