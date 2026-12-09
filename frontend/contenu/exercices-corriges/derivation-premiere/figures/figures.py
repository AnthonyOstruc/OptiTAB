# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur la dérivation (1re) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/derivation-premiere --planche --jobs 3

Noms de fichiers en mots séparés par des tirets : ils deviennent l'adresse de
l'image (recherche d'images de Google). Toutes les valeurs dessinées sont
calculées ici à partir des données ci-dessous ; ../verifier.py les reprend et
recontrôle les nombres de l'énoncé, du corrigé et de ces figures.

Règles de placement (aucun texte sur un trait) : chaque nom est posé du côté où
ni la courbe ni une droite ne passent ; pas de graduation sous un point où
passent une courbe ou une tangente ; les équations sont écrites en légende,
sous le repère.
"""
from fractions import Fraction as F
from math import sqrt

# ---------------------------------------------------------------- données (reprises par verifier.py)
EX1_F = (1, 1, 0)                 # f(x) = x² + x
EX1_A = 1                         # nombre dérivé de f en 1
EX1_H = (1, F(1, 2))              # sécantes dessinées : h = 1 et h = 0,5
EX1_G = (1, -3, 0, 2)             # g(x) = x³ − 3x² + 2
EX1_PG = (0, 1)                   # points A(0 ; g(0)) et B(1 ; g(1)) de la courbe de g
EX1_PENTE = 5                     # tangente parallèle à la droite y = 5x
EX3_F = (1, -3, -9, 5)            # f(x) = x³ − 3x² − 9x + 5
EX3_I = (-2, 4)                   # intervalle de la question 3
EX4_COTE = 30                     # feuille carrée de 30 cm de côté
EX4_VOLUME = 1568                 # volume demandé à la question 4 (cm³)


def val(c, x):
    """Valeur en x du polynôme de coefficients c (puissances décroissantes)."""
    n = len(c) - 1
    return sum(a * x ** (n - i) for i, a in enumerate(c))


def deriv(c):
    n = len(c) - 1
    return tuple(a * (n - i) for i, a in enumerate(c[:-1]))


def expr(c):
    """Expression pgfplots du polynôme c."""
    n = len(c) - 1
    morceaux = []
    for i, a in enumerate(c):
        d = n - i
        if a == 0:
            continue
        morceaux.append(f"({a})" + ("" if d == 0 else "*x" if d == 1 else f"*x^{d}"))
    return " + ".join(morceaux)


def f4(x):
    return f"{float(x):.4f}"


def domaine_num(fn, x0, x1, y0, y1, n=4000):
    """Partie de [x0 ; x1] où la courbe reste entre y0 et y1 (elle ne doit pas sortir puis revenir)."""
    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    dedans = [y0 <= fn(x) <= y1 for x in xs]
    i = dedans.index(True)
    j = n - dedans[::-1].index(True)
    assert all(dedans[i:j + 1]), "la courbe sort du repère puis y revient"

    def bord(a, b):
        for _ in range(60):
            m = (a + b) / 2
            if y0 <= fn(m) <= y1:
                a = m
            else:
                b = m
        return a
    lo = xs[i] if i == 0 else bord(xs[i], xs[i - 1])
    hi = xs[j] if j == n else bord(xs[j], xs[j + 1])
    return lo, hi


def axe(x0, x1, y0, y1, xt, yt, w=6.0, h=5.2, autres=""):
    xs = ",".join(str(v) for v in xt)
    ys = ",".join(str(v) for v in yt)
    return (rf"\begin{{axis}}[otWeb, width={w}cm, height={h}cm, xmin={x0}, xmax={x1}, ymin={y0}, ymax={y1}," "\n"
            rf"  xtick={{{xs}}}, ytick={{{ys}}}{autres}]")


def grille(xs, ys, x0, x1, y0, y1):
    """Lignes de quadrillage sans graduation (là où un nombre gênerait la lecture)."""
    return ([rf"  \draw[otRule!75, line width=0.35pt] (axis cs:{v},{y0}) -- (axis cs:{v},{y1});" for v in xs]
            + [rf"  \draw[otRule!75, line width=0.35pt] (axis cs:{x0},{v}) -- (axis cs:{x1},{v});" for v in ys])


def courbe(fn, texte, x0, x1, y0, y1, style="courbe"):
    a, b = domaine_num(fn, x0, x1, y0, y1)
    return rf"  \addplot[{style}, domain={f4(a)}:{f4(b)}, samples=200] {{{texte}}};"


def droite(m, p, xa, xb, style):
    """Segment de la droite y = mx + p entre les abscisses xa et xb."""
    return rf"  \draw[{style}] (axis cs:{f4(xa)},{f4(m * xa + p)}) -- (axis cs:{f4(xb)},{f4(m * xb + p)});"


def noeud(x, y, texte, ancre, coul="otNavy", fond=True):
    f = "fill=white, " if fond else ""
    return rf"  \node[anchor={ancre}, text={coul}, {f}inner sep=1.2pt] at (axis cs:{f4(x)},{f4(y)}) {{{texte}}};"


def legende(lignes, decale=5):
    """Lignes écrites sous le repère (hors des traits)."""
    return [rf"  \node[anchor=north, text={coul}, inner sep=1pt, yshift=-{decale + 17 * k}pt] at (rel axis cs:0.5,0) {{{texte}}};"
            for k, (texte, coul) in enumerate(lignes)]


def figure(corps):
    return "\n".join([r"\begin{tikzpicture}"] + corps + [r"\end{axis}", r"\end{tikzpicture}"])


TANG = "otGreenDark, line width=1.1pt"
SEC1 = "otOrange, line width=1pt"
SEC2 = "otOrange!80!black, line width=1pt, dash pattern=on 4pt off 2.5pt"


# ---------------------------------------------------------------------------
# Exercice 1 : nombre dérivé et tangente
# ---------------------------------------------------------------------------
def fE1(x):
    return val(EX1_F, x)


def gE1(x):
    return val(EX1_G, x)


def tangente(c, a):
    """(pente, ordonnée à l'origine) de la tangente en a à la courbe du polynôme c."""
    m = val(deriv(c), a)
    return m, val(c, a) - m * a


def ex1_g(corrige):
    (xa, xb) = EX1_PG
    ma, pa = tangente(EX1_G, xa)
    mb, pb = tangente(EX1_G, xb)
    c = [axe(-1.4, 3.4, -3.6, 3.7, [-1, 2, 3], [-3, -2, -1, 1, 3], w=6.0, h=5.8)]
    c += grille([1], [2], -1.4, 3.4, -3.6, 3.7)
    c.append(courbe(gE1, expr(EX1_G), -1.4, 3.4, -3.5, 3.5))
    c.append(droite(ma, pa, -1.0, 0.9, TANG))
    c.append(droite(mb, pb, 0.05, 2.05, TANG))
    if corrige:
        c.append(rf"  \draw[otOrange, line width=0.9pt] (axis cs:0,{pb}) -- (axis cs:1,{pb}) -- (axis cs:1,{mb + pb});")
        c.append(noeud(0.5, pb + 0.05, r"$+1$", "south", coul="otOrange!80!black"))
        c.append(noeud(1.06, (pb + mb + pb) / 2, f"${mb}$", "west", coul="otOrange!80!black"))
    c.append(rf"  \pnt{{{xa}}}{{{gE1(xa)}}}")
    c.append(rf"  \pnt{{{xb}}}{{{gE1(xb)}}}")
    c.append(noeud(-0.1, gE1(xa) + 0.15, rf"$A({xa}\,;{gE1(xa)})$", "south east"))
    c.append(noeud(1.1, gE1(xb) + 0.1, rf"$B({xb}\,;{gE1(xb)})$", "south west"))
    c.append(noeud(-1.06, pa - 0.08, r"$T_A$", "north east", coul="otGreenDark"))
    c.append(noeud(2.08, mb * 2.05 + pb + 0.2, r"$T_B$", "west", coul="otGreenDark"))
    c.append(noeud(2.75, 1.2, r"$\mathcal{C}_g$", "east", fond=False))
    if corrige:
        c += legende([(rf"$g'({xa}) = {ma}$ (tangente horizontale) ; $g'({xb}) = {mb}$", "otNavy")], decale=18)
    return figure(c)


def ex1_secantes():
    a = EX1_A
    ya = fE1(a)
    m, p = tangente(EX1_F, a)
    c = [axe(-0.7, 2.6, -0.8, 7.4, [1, 2], [2, 4, 6], w=5.6, h=6.0)]
    c.append(courbe(fE1, expr(EX1_F), -0.7, 2.6, -0.8, 7.2))
    styles = (SEC1, SEC2)
    for h, st in zip(EX1_H, styles):
        xm = a + h
        pente = (fE1(xm) - ya) / h
        c.append(droite(pente, ya - pente * a, 0.32, min(2.4, (7.2 - ya) / pente + a), st))
    c.append(droite(m, p, 0.2, 2.6, TANG))
    for h in EX1_H:
        c.append(rf"  \pnt[otOrange]{{{f4(a + h)}}}{{{f4(fE1(a + h))}}}")
    c.append(rf"  \pnt{{{a}}}{{{ya}}}")
    c.append(noeud(a + 0.08, ya - 0.1, r"$A$", "north west"))
    c.append(noeud(1.9, 6.1, r"$M_1$", "east", coul="otOrange!80!black"))
    c.append(noeud(1.42, 3.95, r"$M_2$", "east", coul="otOrange!80!black"))
    c += legende([(r"$M_1$ : $h = 1$, pente $4$ ; $M_2$ : $h = 0{,}5$, pente $3{,}5$", "otOrange!80!black"),
                  (r"tangente en $A$ : pente $f'(1) = 3$", "otGreenDark")])
    return figure(c)


def ex1_tangente():
    a = EX1_A
    m, p = tangente(EX1_F, a)
    c = [axe(-1.6, 2.4, -4.4, 6.6, [-1, 1, 2], [-4, -2, 2, 4, 6], w=5.6, h=6.0)]
    c.append(courbe(fE1, expr(EX1_F), -1.6, 2.4, -4.4, 6.4))
    c.append(droite(m, p, -1.1, 2.4, TANG))
    c.append(rf"  \pnt{{{a}}}{{{fE1(a)}}}")
    c.append(noeud(0.9, fE1(a) + 0.12, r"$A$", "south east"))
    c.append(noeud(2.0, m * 2.0 + p - 0.7, r"$T$", "north west", coul="otGreenDark"))
    c.append(noeud(-1.35, 0.9, r"$\mathcal{C}_f$", "south", fond=False))
    c += legende([(rf"$T$ : $y = {m}x - {-p}$", "otGreenDark")])
    return figure(c)


def ex1_parallele():
    m = EX1_PENTE
    # f'(x) = 2x + 1 = 5  ⟹  x = 2
    xp = F(m - EX1_F[1], 2 * EX1_F[0])
    yp = fE1(xp)
    pt = yp - m * xp
    c = [axe(-1.4, 2.8, -2.4, 9.6, [-1, 1, 2], [2, 4, 6, 8], w=5.6, h=6.2)]
    c.append(courbe(fE1, expr(EX1_F), -1.4, 2.8, -2.4, 9.4))
    c.append(droite(m, 0, -0.45, 1.85, "otOrange, line width=1pt, dash pattern=on 4pt off 2.5pt"))
    c.append(droite(m, pt, 0.35, 2.65, TANG))
    c.append(rf"  \pnt{{{xp}}}{{{yp}}}")
    c.append(noeud(xp + 0.08, yp - 0.1, r"$P$", "north west"))
    c.append(noeud(1.6, 8.4, r"$\mathcal{D}$", "east", coul="otOrange!80!black"))
    c.append(noeud(0.5, m * 0.5 + pt - 0.25, r"$T$", "north west", coul="otGreenDark"))
    c += legende([(rf"$T$ : $y = {m}x - {-pt}$, parallèle à $\mathcal{{D}}$ : $y = {m}x$", "otNavy")])
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 2 : calculer des dérivées
# ---------------------------------------------------------------------------
def formules():
    """Les formules de dérivation du programme de 1re (méthode, pas de réponse)."""
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=0.9pt, rounded corners=5pt, fill=otSky] (0,0) rectangle (3.55,5.2);")
    t.append(r"\draw[otGreenDark, line width=0.9pt, rounded corners=5pt, fill=otGreen!10] (3.75,0) rectangle (8.85,5.2);")
    t.append(r"\node[anchor=base, text=otNavy, inner sep=0pt, font=\otRegular\bfseries] at (1.775,4.7) {Dérivées usuelles};")
    t.append(r"\node[anchor=base, text=otGreenDark, inner sep=0pt, font=\otRegular\bfseries] at (6.3,4.7) {Opérations};")
    usuelles = [r"$(x^n)' = nx^{n-1}$", r"$(\sqrt{x})' = \dfrac{1}{2\sqrt{x}}$", r"$\left(\dfrac{1}{x}\right)' = -\dfrac{1}{x^2}$", r"$(k)' = 0$"]
    for k, s in enumerate(usuelles):
        t.append(rf"\node[anchor=center, text=otInk, inner sep=0pt] at (1.775,{3.85 - 1.0 * k:.2f}) {{{s}}};")
    operations = [r"$(u + v)' = u' + v'$", r"$(ku)' = k\,u'$", r"$(uv)' = u'v + uv'$",
                  r"$\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$", r"$\big(g(ax + b)\big)' = a\,g'(ax + b)$"]
    for k, s in enumerate(operations):
        t.append(rf"\node[anchor=center, text=otInk, inner sep=0pt] at (6.3,{3.95 - 0.86 * k:.2f}) {{{s}}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def boites(lignes_u, lignes_v, regle, calcul):
    """Schéma « on repère u et v, on dérive, on applique la formule »."""
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    for x0, coul, fond, (l1, l2) in ((0.0, "otNavy", "otSky", lignes_u), (4.4, "otGreenDark", "otGreen!12", lignes_v)):
        t.append(rf"\draw[{coul}, fill={fond}, line width=0.9pt, rounded corners=4pt] ({x0},0) rectangle ({x0 + 4.0},2.0);")
        t.append(rf"\node[anchor=center, text=otInk, inner sep=0pt] at ({x0 + 2.0},1.45) {{{l1}}};")
        t.append(rf"\node[anchor=center, text=otInk, inner sep=0pt] at ({x0 + 2.0},0.6) {{{l2}}};")
    t.append(r"\draw[otMuted, line width=0.8pt, -{Stealth[length=2mm]}] (4.2,-0.1) -- (4.2,-0.55);")
    t.append(rf"\node[anchor=north, text=otNavy, inner sep=1pt] at (4.2,-0.65) {{{regle}}};")
    for k, s in enumerate(calcul):
        t.append(rf"\node[anchor=north, text=otInk, inner sep=1pt] at (4.2,{-1.55 - 1.05 * k:.2f}) {{{s}}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex2_produit():
    return boites((r"$u(x) = 2x + 1$", r"$u'(x) = 2$"), (r"$v(x) = \sqrt{x}$", r"$v'(x) = \dfrac{1}{2\sqrt{x}}$"),
                  r"$g' = u'v + uv'$",
                  [r"$g'(x) = 2\sqrt{x} + \dfrac{2x + 1}{2\sqrt{x}}$", r"$g'(x) = \dfrac{6x + 1}{2\sqrt{x}}$"])


def ex2_quotient():
    return boites((r"$u(x) = 3x - 1$", r"$u'(x) = 3$"), (r"$v(x) = x + 2$", r"$v'(x) = 1$"),
                  r"$k' = \dfrac{u'v - uv'}{v^2}$",
                  [r"$k'(x) = \dfrac{3(x + 2) - (3x - 1)}{(x + 2)^2}$", r"$k'(x) = \dfrac{7}{(x + 2)^2}$"])


def ex2_composee():
    return boites((r"$g(X) = X^3$", r"$g'(X) = 3X^2$"), (r"$ax + b = 2x - 5$", r"$a = 2$"),
                  r"$m'(x) = a\,g'(ax + b)$",
                  [r"$m'(x) = 2 \times 3(2x - 5)^2$", r"$m'(x) = 6(2x - 5)^2$"])


# ---------------------------------------------------------------------------
# Exercice 3 : variations et extremums
# ---------------------------------------------------------------------------
def fE3(x):
    return val(EX3_F, x)


def gE3(x):
    return (x * x + 3) / (x - 1)


def signe_variations():
    """Signe de la dérivée et sens de variation (méthode, sans valeur)."""
    t = [r"\begin{tikzpicture}[x=1.3cm,y=1cm, every node/.style={font=\fontsize{10}{12}\selectfont}]"]
    pts = [(i / 40 - 2.1, 0.5 * ((i / 40 - 2.1) ** 3 - 3 * (i / 40 - 2.1))) for i in range(169)]
    for (a, b, coul) in ((-2.1, -1, "otGreenDark"), (-1, 1, "otRed"), (1, 2.1, "otGreenDark")):
        seg = " -- ".join(f"({x:.3f},{y:.3f})" for x, y in pts if a - 1e-9 <= x <= b + 1e-9)
        t.append(rf"\draw[{coul}, line width=1.5pt] {seg};")
    for x0, y0 in ((-1, 1), (1, -1)):
        t.append(rf"\draw[otOrange, line width=1pt] ({x0 - 0.45},{y0}) -- ({x0 + 0.45},{y0});")
        t.append(rf"\fill[otNavy] ({x0},{y0}) circle (2.2pt);")
    t.append(r"\node[anchor=north west, text=otGreenDark, inner sep=1pt, align=left] at (-1.8,-0.45) {$f'(x) > 0$\\$f$ croissante};")
    t.append(r"\node[anchor=south west, text=otRed, inner sep=1pt, align=left] at (0.05,0.15) {$f'(x) < 0$\\$f$ décroissante};")
    t.append(r"\node[anchor=north west, text=otGreenDark, inner sep=1pt, align=left] at (1.85,-0.3) {$f'(x) > 0$\\$f$ croissante};")
    t.append(r"\node[anchor=south, text=otOrange!80!black, inner sep=1pt] at (-1,1.12) {$f'(x) = 0$ : maximum};")
    t.append(r"\node[anchor=north, text=otOrange!80!black, inner sep=1pt] at (1,-1.45) {$f'(x) = 0$ : minimum};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def axe_signes(x0, x1, rac, sgn):
    """Axe des abscisses coloré : vert où l'expression est positive, rouge où elle est négative."""
    r1, r2 = rac
    pos, neg = ("otGreen", "otRed") if sgn > 0 else ("otRed", "otGreen")
    return [rf"  \draw[{pos}, line width=3pt, line cap=butt, opacity=0.85] (axis cs:{f4(x0)},0) -- (axis cs:{f4(r1)},0);",
            rf"  \draw[{neg}, line width=3pt, line cap=butt, opacity=0.85] (axis cs:{f4(r1)},0) -- (axis cs:{f4(r2)},0);",
            rf"  \draw[{pos}, line width=3pt, line cap=butt, opacity=0.85] (axis cs:{f4(r2)},0) -- (axis cs:{f4(x1)},0);"]


def racine(x, texte, cote, coul="otGreenDark"):
    v, h = cote
    ancre = ("south" if v == "dessus" else "north") + (" east" if h == "gauche" else " west")
    dx = -0.06 if h == "gauche" else 0.06
    return rf"  \node[anchor={ancre}, text={coul}, inner sep=2pt] at (axis cs:{f4(x + dx)},0) {{{texte}}};"


def ex3_derivee():
    d = deriv(EX3_F)          # 3x² − 6x − 9
    c = [axe(-2.3, 4.3, -13.6, 14.5, [-2, 1, 2, 4], [-8, 4, 8, 12], w=6.0, h=5.6,
             autres=", yticklabel style={anchor=west, xshift=2pt, yshift=0pt}")]
    c += axe_signes(-2.2, 4.2, (-1, 3), 1)
    c.append(courbe(lambda x: val(d, x), expr(d), -2.3, 4.3, -13.6, 13.8))
    for x in (-1, 3):
        c.append(rf"  \pnt{{{x}}}{{0}}")
    c.append(racine(-1, r"$-1$", ("dessous", "gauche"), coul="otNavy"))
    c.append(racine(3, r"$3$", ("dessous", "droite"), coul="otNavy"))
    c.append(noeud(3.75, 2.0, r"$+$", "center", coul="otGreenDark", fond=False).replace("inner sep", "font=\\Large, inner sep"))
    c.append(noeud(-1.75, 2.0, r"$+$", "center", coul="otGreenDark", fond=False).replace("inner sep", "font=\\Large, inner sep"))
    c.append(noeud(1.5, -2.6, r"$-$", "center", coul="otRed", fond=False).replace("inner sep", "font=\\Large, inner sep"))
    c += legende([(r"$f'(x) = 3(x + 1)(x - 3)$", "otNavy")])
    return figure(c)


def ex3_courbe(intervalle):
    autres = ", yticklabel style={anchor=west, xshift=2pt, yshift=0pt}"
    c = [axe(-2.6, 4.6, -26, 15, [-2, 1, 2, 4], [-20, -10, 10], w=6.2, h=6.0, autres=autres)]
    if intervalle:
        a, b = EX3_I
        c.append(courbe(fE3, expr(EX3_F), -2.6, a, -26, 15, style="pale"))
        c.append(courbe(fE3, expr(EX3_F), b, 4.6, -26, 15, style="pale"))
        c.append(courbe(fE3, expr(EX3_F), a, b, -26, 15))
    else:
        c.append(courbe(fE3, expr(EX3_F), -2.6, 4.6, -26, 15))
    for x in (-1, 3):
        c.append(rf"  \draw[otOrange, line width=1pt] (axis cs:{x - 0.45},{fE3(x)}) -- (axis cs:{x + 0.45},{fE3(x)});")
        c.append(rf"  \pnt{{{x}}}{{{fE3(x)}}}")
    c.append(noeud(-1, fE3(-1) + 0.8, rf"$(-1\,;{fE3(-1)})$", "south"))
    c.append(noeud(3, fE3(3) - 0.8, rf"$(3\,;{fE3(3)})$", "north"))
    if intervalle:
        a, b = EX3_I
        c.append(rf"  \pnt[otGreenDark]{{{a}}}{{{fE3(a)}}}")
        c.append(rf"  \pnt[otGreenDark]{{{b}}}{{{fE3(b)}}}")
        c.append(noeud(a + 0.1, fE3(a) - 0.6, rf"$({a}\,;{fE3(a)})$", "north west", coul="otGreenDark"))
        c.append(noeud(b - 0.05, fE3(b) + 0.7, rf"$({b}\,;{fE3(b)})$", "south east", coul="otGreenDark"))
        c += legende([(rf"sur $[{a}\,;{b}]$ : maximum ${fE3(-1)}$, minimum ${fE3(3)}$", "otNavy")], decale=8)
    else:
        c.append(noeud(4.05, 2.0, r"$\mathcal{C}_f$", "west", fond=False))
        c += legende([(rf"maximum local ${fE3(-1)}$ en $-1$ ; minimum local ${fE3(3)}$ en $3$", "otNavy")], decale=8)
    return figure(c)


def ex3_g():
    c = [axe(0, 9.6, 0, 14.5, [1, 2, 4, 6, 8], [2, 4, 8, 10, 12], w=6.2, h=5.4)]
    c.append(r"  \draw[asymptote] (axis cs:1,0) -- (axis cs:1,14.2);")
    c.append(r"  \draw[seuil] (axis cs:1,6) -- (axis cs:9.4,6);")
    c.append(courbe(gE3, "(x^2 + 3)/(x - 1)", 1.001, 9.3, 0, 13.8))
    c.append(r"  \pnt[otGreenDark]{3}{6}")
    c.append(noeud(3, 5.55, r"$(3\,;6)$", "north", coul="otGreenDark"))
    c.append(noeud(9.4, 6.3, r"$y = 6$", "south east", coul="otOrange!80!black"))
    c.append(noeud(8.0, 12.2, r"$\mathcal{C}_g$", "east", fond=False))
    c += legende([(r"$g(x) \geqslant 6$ pour tout $x > 1$ ; $1$ est une valeur interdite", "otNavy")], decale=16)
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 4 : type bac, la boîte sans couvercle
# ---------------------------------------------------------------------------
def V(x):
    return x * (EX4_COTE - 2 * x) ** 2


V_POLY = (4, -4 * EX4_COTE, EX4_COTE ** 2, 0)      # 4x³ − 120x² + 900x


def patron(corrige):
    s, k = 5.2, 1.0          # côté de la feuille (dessin), côté des carrés découpés (dessin)
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(rf"\draw[otNavy, line width=1pt, fill=otSky] ({k},0) -- ({s - k},0) -- ({s - k},{k}) -- ({s},{k}) -- ({s},{s - k}) -- ({s - k},{s - k}) -- ({s - k},{s}) -- ({k},{s}) -- ({k},{s - k}) -- (0,{s - k}) -- (0,{k}) -- ({k},{k}) -- cycle;")
    for (x, y) in ((0, 0), (s - k, 0), (0, s - k), (s - k, s - k)):
        t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 1.6pt, pattern=north east lines, pattern color=otMuted!45] ({x},{y}) rectangle ({x + k},{y + k});")
    t.append(rf"\draw[otOrange, line width=0.8pt, dash pattern=on 4pt off 2.5pt] ({k},{k}) rectangle ({s - k},{s - k});")
    if corrige:
        t.append(rf"\fill[otGreen!18] ({k + 0.03},{k + 0.03}) rectangle ({s - k - 0.03},{s - k - 0.03});")
        t.append(rf"\node[text=otGreenDark, inner sep=1pt, align=center] at ({s / 2},{s / 2}) {{fond carré\\de côté $30 - 2x$}};")
        t.append(rf"\node[text=otNavy, inner sep=1pt] at ({s / 2},{k / 2}) {{hauteur $x$}};")
    # cotes
    t.append(rf"\draw[cote] (0,-0.35) -- ({s},-0.35);")
    t.append(rf"\node[anchor=north, text=otInk, inner sep=1.5pt] at ({s / 2},-0.42) {{$30$ cm}};")
    t.append(rf"\draw[cote] ({s + 0.35},{s - k}) -- ({s + 0.35},{s});")
    t.append(rf"\node[anchor=west, text=otInk, inner sep=1.5pt] at ({s + 0.42},{s - k / 2}) {{$x$}};")
    t.append(rf"\draw[cote] ({s - k},{s + 0.35}) -- ({s},{s + 0.35});")
    t.append(rf"\node[anchor=south, text=otInk, inner sep=1.5pt] at ({s - k / 2},{s + 0.42}) {{$x$}};")
    t.append(rf"\node[anchor=west, text=otMuted, inner sep=1pt, align=left, font=\otRegular\fontsize{{9}}{{11}}\selectfont] at ({s + 0.8},{s / 2 + 0.6}) {{carrés hachurés :\\découpés}};")
    t.append(rf"\node[anchor=west, text=otOrange!80!black, inner sep=1pt, align=left, font=\otRegular\fontsize{{9}}{{11}}\selectfont] at ({s + 0.8},{s / 2 - 0.6}) {{pointillés :\\on plie les bords}};")
    if corrige:
        t.append(rf"\node[anchor=north, text=otNavy, inner sep=1pt] at ({s / 2},-1.15) {{$V(x) = x(30 - 2x)^2$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex4_derivee():
    d = deriv(V_POLY)          # 12x² − 240x + 900
    c = [axe(0, 16.5, -420, 1080, [10], [-300, 300, 600, 900], w=6.2, h=5.4)]
    c += axe_signes(0, 15, (5, 15), 1)[:2]
    c.append(rf"  \addplot[courbe, domain=0:15, samples=120] {{{expr(d)}}};")
    for x in (5, 15):
        c.append(rf"  \pnt{{{x}}}{{0}}")
    c.append(racine(5, r"$5$", ("dessous", "gauche"), coul="otNavy"))
    c.append(racine(15, r"$15$", ("dessus", "droite"), coul="otNavy"))
    c.append(noeud(2.2, 120, r"$+$", "center", coul="otGreenDark", fond=False).replace("inner sep", "font=\\Large, inner sep"))
    c.append(noeud(11.5, 110, r"$-$", "center", coul="otRed", fond=False).replace("inner sep", "font=\\Large, inner sep"))
    c += legende([(r"$V'(x) = 12(x - 5)(x - 15)$ sur $[0\,;15]$", "otNavy")])
    return figure(c)


ETIQ_V = (", xlabel={$x$}, ylabel={cm³}, "
          "every axis y label/.style={at={(current axis.above origin)},anchor=south,font=\\normalsize,text=otMuted}")


def ex4_volume(mode):
    xm = 5
    c = [axe(0, 16.4, 0, 2380, [10, 15] if mode == "max" else [5, 10, 15], [500, 1000, 1500] if mode == "max" else [500, 1000, 2000],
             w=6.2, h=5.4, autres=ETIQ_V)]
    c.append(rf"  \addplot[courbe, domain=0:15, samples=160] {{{expr(V_POLY)}}};")
    if mode == "max":
        c.append(rf"  \guides{{{xm}}}{{{V(xm)}}}")
        c.append(rf"  \pnt[otGreenDark]{{{xm}}}{{{V(xm)}}}")
        c.append(noeud(xm, V(xm) + 70, r"$(5\,;2\,000)$", "south", coul="otGreenDark"))
        c.append(racine(xm, r"$5$", ("dessous", "droite"), coul="otNavy").replace("north west", "north").replace(f"{f4(xm + 0.06)}", f4(xm)))
        c += legende([(r"maximum : $2\,000$ cm³ pour $x = 5$ cm", "otGreenDark")], decale=16)
    else:
        x1 = 11 - 6 * sqrt(2)
        c.append(rf"  \draw[seuil] (axis cs:0,{EX4_VOLUME}) -- (axis cs:15.6,{EX4_VOLUME});")
        for x in (x1, 8):
            c.append(rf"  \guidev{{{f4(x)}}}{{{EX4_VOLUME}}}")
            c.append(rf"  \pnt[otGreenDark]{{{f4(x)}}}{{{EX4_VOLUME}}}")
        c.append(rf"  \node[anchor=north, text=otGreenDark, inner sep=1.5pt] at (axis cs:{f4(x1)},0) {{$2{{,}}51$}};")
        c.append(rf"  \node[anchor=north, text=otGreenDark, inner sep=1.5pt] at (axis cs:8,0) {{$8$}};")
        c.append(noeud(15.6, EX4_VOLUME + 40, r"$1\,568$", "south east", coul="otOrange!80!black"))
        c += legende([(r"$V(x) = 1\,568$ pour $x = 11 - 6\sqrt{2} \approx 2{,}51$ ou $x = 8$", "otNavy")], decale=16)
    return figure(c)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Dérivation};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 1re spécialité};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Nombre dérivé, tangente", "Produit, quotient", "Variations, extremums", "Type bac : boîte"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    ox, oy, s = 6.9, 1.0, 0.5
    pts = " -- ".join(f"({ox + x * s:.3f},{oy + (x * x * 0.45) * s:.3f})" for x in [i / 20 - 2.6 for i in range(105)])
    t.append(rf"\draw[otNavy, line width=1.3pt] {pts};")
    xa = 1.2
    m = 2 * 0.45 * xa
    ya = 0.45 * xa * xa
    t.append(rf"\draw[otGreenDark, line width=1.1pt] ({ox + (xa - 1.3) * s:.3f},{oy + (ya - 1.3 * m) * s:.3f}) -- ({ox + (xa + 1.2) * s:.3f},{oy + (ya + 1.2 * m) * s:.3f});")
    t.append(rf"\fill[otOrange] ({ox + xa * s:.3f},{oy + ya * s:.3f}) circle (0.07);")
    t.append(r"\node[anchor=south, text=otNavy, inner sep=0pt, font=\fontsize{12}{14}\selectfont] at (7.35,4.6) {$(uv)' = u'v + uv'$};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "courbe-de-g-tangentes-en-a-0-2-et-en-b-1-0": ex1_g(False),
    "secantes-vers-la-tangente-nombre-derive-f-prime-1-egal-3": ex1_secantes(),
    "tangente-y-egal-3x-moins-1-au-point-a-1-2": ex1_tangente(),
    "tangente-parallele-a-y-egal-5x-au-point-p-2-6": ex1_parallele(),
    "lecture-graphique-g-prime-0-egal-0-et-g-prime-1-egal-moins-3": ex1_g(True),
    "formules-de-derivation-produit-quotient-et-g-ax-plus-b": formules(),
    "derivee-du-produit-2x-plus-1-fois-racine-de-x": ex2_produit(),
    "derivee-du-quotient-3x-moins-1-sur-x-plus-2": ex2_quotient(),
    "derivee-de-2x-moins-5-au-cube-fonction-composee-affine": ex2_composee(),
    "signe-de-la-derivee-et-sens-de-variation": signe_variations(),
    "derivee-f-prime-3-x-plus-1-x-moins-3-signe": ex3_derivee(),
    "courbe-de-f-maximum-local-10-minimum-local-moins-22": ex3_courbe(False),
    "extremums-de-f-sur-l-intervalle-moins-2-4": ex3_courbe(True),
    "fonction-g-minimum-6-en-x-egal-3-sur-1-plus-infini": ex3_g(),
    "boite-sans-couvercle-feuille-30-cm-carres-de-cote-x": patron(False),
    "patron-de-la-boite-fond-30-moins-2x-hauteur-x": patron(True),
    "derivee-du-volume-v-prime-12-x-moins-5-x-moins-15": ex4_derivee(),
    "volume-maximal-2000-cm3-pour-x-egal-5": ex4_volume("max"),
    "volume-1568-cm3-pour-x-egal-8-ou-11-moins-6-racine-2": ex4_volume("seuil"),
    "carte-exercices-derivation-premiere": carte(),
}
