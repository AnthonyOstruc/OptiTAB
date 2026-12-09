# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur la fonction logarithme népérien : Terminale ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/logarithme-terminale --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Chaque
courbe est tracée point par point à partir de sa fonction Python (points
resserrés près d'une borne où la courbe part vers l'infini) : ../verifier.py
relit ces points et contrôle qu'ils sont sur la bonne courbe, ainsi que les
données ci-dessous, reprises par la page.

La page a 4 exercices : ex1_* (propriétés algébriques, équations simples),
ex2_* (équations et inéquations, domaine, puissances), ex3_* (étude de
x ln x) et ex4_* (type bac : fonction auxiliaire g et position de la courbe
de f par rapport à une droite).
"""
from fractions import Fraction as F
from math import exp, log

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_A = (72, 3, 2)              # ln 72 = 3 ln 2 + 2 ln 3
EX1_B = (F(9, 16), 2, -4)       # ln(9/16) = 2 ln 3 − 4 ln 2
EX1_C = (18, 12)                # ln 18 − ln 12 = ln 3 − ln 2
EX1_D = 3                       # e^(2 ln 3) = 9
EX1_LIN = ((2, -1, 0), (1, 3, 2))   # ln(2x − 1) = 0 et ln(x + 3) = 2 : (a, b, k) pour ln(ax + b) = k
EX1_EXP = (5, (3, 2, -1, 11))       # e^x = 5 et 3e^(2x) − 1 = 11
EX2_SOMME = (3, 4)              # ln x + ln(x − 3) = ln 4
EX2_INEQ = ((2, 1), (1, 4))     # ln(2x + 1) ⩽ ln(x + 4)
EX2_QUAD = (1, -1, -2)          # (ln x)² − ln x − 2 = 0
EX2_PUIS = (F(4, 5), F(1, 100))  # 0,8^n ⩽ 0,01
EX3_K = 1                       # équation x ln x = 1
EX3_ENC = (F(176, 100), F(177, 100))


def f1(x):
    return log(x)


def f_xlnx(x):
    return x * log(x)


def g4(x):
    return x * x - 1 + log(x)


def f4(x):
    return x - 1 - log(x) / x


def dicho(fn, a, b, n=80):
    """Zéro de fn entre a et b (fn change de signe)."""
    fa = fn(a)
    for _ in range(n):
        m = (a + b) / 2
        if (fn(m) > 0) == (fa > 0):
            a, fa = m, fn(m)
        else:
            b = m
    return (a + b) / 2


ALPHA = dicho(lambda x: f_xlnx(x) - EX3_K, 1, 3)
SEUIL_N = next(n for n in range(200) if EX2_PUIS[0] ** n <= EX2_PUIS[1])
E = exp(1)

# ---------------------------------------------------------------------------
# Outils de dessin
# ---------------------------------------------------------------------------
TANG = "otGreenDark, line width=1.1pt"


def r4(x):
    return f"{float(x):.4f}"


def domaine_num(fn, x0, x1, y0, y1, n=4000):
    """Partie de [x0 ; x1] où la courbe est définie et reste entre y0 et y1 (d'un seul tenant)."""
    def dedans_(x):
        try:
            v = fn(x)
        except (ValueError, ZeroDivisionError):
            return False
        return y0 <= v <= y1

    xs = [x0 + (x1 - x0) * i / n for i in range(n + 1)]
    dedans = [dedans_(x) for x in xs]
    i = dedans.index(True)
    j = n - dedans[::-1].index(True)
    assert all(dedans[i:j + 1]), "la courbe sort du repère puis y revient"

    def bord(a, b):
        for _ in range(60):
            m = (a + b) / 2
            if dedans_(m):
                a = m
            else:
                b = m
        return a
    lo = xs[i] if i == 0 else bord(xs[i], xs[i - 1])
    hi = xs[j] if j == n else bord(xs[j], xs[j + 1])
    return lo, hi


def points_courbe(fn, a, b):
    """Points de la courbe entre a et b : 240 réguliers, plus 120 resserrés près de chaque borne."""
    xs = {a + (b - a) * i / 240 for i in range(241)}
    for k in range(1, 121):
        t = (k / 121) ** 3 * 0.15
        xs.add(a + (b - a) * t)
        xs.add(b - (b - a) * t)
    pts, vus = [], set()
    for x in sorted(xs):
        cle = (round(x, 4), round(fn(x), 4))
        if cle not in vus:
            vus.add(cle)
            pts.append((x, fn(x)))
    return pts


def courbe(fn, x0, x1, y0, y1, style="courbe", nom=None):
    a, b = domaine_num(fn, x0, x1, y0, y1)
    pts = " ".join(f"({x:.4f},{y:.4f})" for x, y in points_courbe(fn, a, b))
    n = f", name path={nom}" if nom else ""
    return rf"  \addplot[{style}{n}] coordinates {{{pts}}};"


def axe(x0, x1, y0, y1, xt, yt, w=6.0, h=4.8, autres=""):
    xs = ",".join(str(v) for v in xt)
    ys = ",".join(str(v) for v in yt)
    return (rf"\begin{{axis}}[otWeb, width={w}cm, height={h}cm, xmin={x0}, xmax={x1}, ymin={y0}, ymax={y1}," "\n"
            rf"  xtick={{{xs}}}, ytick={{{ys}}}{autres}]")


def droite(m, p, xa, xb, style):
    return rf"  \draw[{style}] (axis cs:{r4(xa)},{r4(m * xa + p)}) -- (axis cs:{r4(xb)},{r4(m * xb + p)});"


def horiz(y, xa, xb, style="seuil"):
    return rf"  \draw[{style}] (axis cs:{r4(xa)},{r4(y)}) -- (axis cs:{r4(xb)},{r4(y)});"


def noeud(x, y, texte, ancre, coul="otNavy", fond=True):
    f = "fill=white, " if fond else ""
    return rf"  \node[anchor={ancre}, text={coul}, {f}inner sep=1.2pt] at (axis cs:{r4(x)},{r4(y)}) {{{texte}}};"


def legende(lignes, decale=5):
    """Lignes écrites sous le repère (hors des traits)."""
    return [rf"  \node[anchor=north, text={coul}, inner sep=1pt, yshift=-{decale + 17 * k}pt] at (rel axis cs:0.5,0) {{{texte}}};"
            for k, (texte, coul) in enumerate(lignes)]


def figure(corps):
    return "\n".join([r"\begin{tikzpicture}"] + corps + [r"\end{axis}", r"\end{tikzpicture}"])


def deux_panneaux(haut, bas, ecart=2.1):
    """Deux repères l'un sous l'autre (chaque liste commence par son \\begin{axis}[…])."""
    haut = [haut[0].replace("[otWeb,", "[otWeb, name=haut,", 1)] + haut[1:]
    bas = [bas[0].replace("[otWeb,", rf"[otWeb, at={{(haut.south west)}}, anchor=north west, yshift=-{ecart}cm,", 1)] + bas[1:]
    return "\n".join([r"\begin{tikzpicture}"] + haut + [r"\end{axis}"] + bas + [r"\end{axis}", r"\end{tikzpicture}"])


def croix(x, y, coul="otRed"):
    return (rf"  \draw[{coul}, line width=1.6pt] ($(axis cs:{r4(x)},{r4(y)}) + (-3.2pt,-3.2pt)$) -- ($(axis cs:{r4(x)},{r4(y)}) + (3.2pt,3.2pt)$)"
            rf" ($(axis cs:{r4(x)},{r4(y)}) + (-3.2pt,3.2pt)$) -- ($(axis cs:{r4(x)},{r4(y)}) + (3.2pt,-3.2pt)$);")


# ---------------------------------------------------------------------------
# Exercice 1 : propriétés algébriques et équations simples
# ---------------------------------------------------------------------------
def ex1_enonce():
    c = [axe(-0.6, 9.4, -2.4, 2.6, [1, 2, 3, 4, 5, 6, 7, 8, 9], [-2, -1, 1, 2], w=7.0, h=4.4)]
    c.append(courbe(f1, -0.6, 9.4, -2.4, 2.6))
    for x in (2, 3):
        c.append(rf"  \guides{{{x}}}{{{r4(log(x))}}}")
        c.append(rf"  \pnt{{{x}}}{{{r4(log(x))}}}")
    c.append(noeud(1.9, log(2) + 0.12, r"$(2\,;\ln 2)$", "south east"))
    c.append(noeud(3.12, log(3) - 0.1, r"$(3\,;\ln 3)$", "north west"))
    c.append(noeud(8.0, log(8.0) - 0.15, r"$y = \ln x$", "north", fond=False))
    c += legende([(r"$\ln 2 \approx 0{,}69$ et $\ln 3 \approx 1{,}10$", "otMuted")], decale=18)
    return figure(c)


def ex1_regle():
    """ln 72 = 3 ln 2 + 2 ln 3, à l'échelle (1 unité = 1,45 cm)."""
    s = 1.45
    l2, l3 = log(2) * s, log(3) * s
    tot = log(EX1_A[0]) * s
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(rf"\fill[otOrange!16] (0,1.15) rectangle ({tot:.4f},1.75);")
    t.append(rf"\draw[otOrange!85!black, line width=0.9pt] (0,1.15) rectangle ({tot:.4f},1.75);")
    t.append(rf"\node[text=otOrange!80!black] at ({tot / 2:.4f},1.45) {{$\ln 72$}};")
    x = 0.0
    for k in range(EX1_A[1]):
        t.append(rf"\fill[otNavy!12] ({x:.4f},0) rectangle ({x + l2:.4f},0.6);")
        t.append(rf"\draw[otNavy, line width=0.9pt] ({x:.4f},0) rectangle ({x + l2:.4f},0.6);")
        t.append(rf"\node[text=otNavy] at ({x + l2 / 2:.4f},0.3) {{$\ln 2$}};")
        x += l2
    for k in range(EX1_A[2]):
        t.append(rf"\fill[otGreen!16] ({x:.4f},0) rectangle ({x + l3:.4f},0.6);")
        t.append(rf"\draw[otGreenDark, line width=0.9pt] ({x:.4f},0) rectangle ({x + l3:.4f},0.6);")
        t.append(rf"\node[text=otGreenDark] at ({x + l3 / 2:.4f},0.3) {{$\ln 3$}};")
        x += l3
    assert abs(x - tot) < 1e-9
    t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 1.6pt] ({tot:.4f},-0.2) -- ({tot:.4f},1.95);")
    t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 1.6pt] (0,-0.2) -- (0,1.95);")
    t.append(rf"\node[anchor=south, text=otMuted, font=\otRegular\fontsize{{9}}{{10}}\selectfont] at (0,1.98) {{0}};")
    t.append(rf"\node[anchor=south, text=otMuted, font=\otRegular\fontsize{{9}}{{10}}\selectfont] at ({tot:.4f},1.98) {{4,28}};")
    lignes = [("otInk", r"$A = \ln 72 = 3\ln 2 + 2\ln 3 \approx 4{,}28$"),
              ("otNavy", r"$B = 2\ln 3 - 4\ln 2 \approx -0{,}58$"),
              ("otGreenDark", r"$C = \ln 3 - \ln 2 \approx 0{,}41$")]
    for k, (coul, txt) in enumerate(lignes):
        t.append(rf"\node[anchor=north west, text={coul}, inner sep=0pt] at (0,{-0.5 - 0.62 * k:.2f}) {{{txt}}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex1_exp_ln():
    x9 = 2 * log(EX1_D)
    c = [axe(-1.6, 2.8, -0.8, 10.6, [-1, 1], [3, 6, 9], w=5.4, h=5.0)]
    c.append(courbe(exp, -1.6, 2.8, -0.8, 10.6))
    c.append(rf"  \guides{{{r4(x9)}}}{{9}}")
    c.append(rf"  \pnt{{{r4(x9)}}}{{9}}")
    c.append(noeud(x9, -0.25, r"$2\ln 3$", "north"))
    c.append(noeud(x9 + 0.08, 8.6, r"$\mathrm{e}^{2\ln 3} = 9$", "north west", coul="otRed"))
    c.append(noeud(-1.2, 1.4, r"$y = \mathrm{e}^x$", "south", fond=False))
    c += legende([(r"$D = \left(\mathrm{e}^{\ln 3}\right)^2 = 3^2 = 9$", "otRed"),
                  (r"$E = 7 - 2 = 5$ et $F = 1 + \dfrac{1}{2} = \dfrac{3}{2}$", "otNavy")], decale=20)
    return figure(c)


def ex1_equations_ln():
    (a1, b1, k1), (a2, b2, k2) = EX1_LIN
    s1 = (exp(k1) - b1) / a1
    s2 = (exp(k2) - b2) / a2
    h = [axe(-0.4, 3.4, -2.4, 2.4, [1, 2, 3], [-2, -1, 1, 2], w=6.2, h=3.4)]
    h.append(courbe(lambda x: log(a1 * x + b1), -0.4, 3.4, -2.4, 2.4, style="courbe2"))
    h.append(rf"  \pnt[otRed]{{{r4(s1)}}}{{0}}")
    h.append(noeud(s1 - 0.06, 0.12, r"$(1\,;0)$", "south east", coul="otRed"))
    h.append(noeud(2.45, -1.5, r"$y = \ln(2x - 1)$", "center", coul="otGreenDark"))
    h += legende([(r"$\ln(2x - 1) = 0 \iff 2x - 1 = 1 \iff x = 1$", "otRed")], decale=18)
    b = [axe(-3.4, 5.4, -2.4, 2.8, [-3, -2, -1, 1, 2, 3], [-2, 2], w=6.2, h=3.4)]
    b.append(courbe(lambda x: log(a2 * x + b2), -3.4, 5.4, -2.4, 2.8))
    b.append(horiz(k2, -3.4, 5.4))
    b.append(rf"  \guidev{{{r4(s2)}}}{{{k2}}}")
    b.append(rf"  \pnt[otRed]{{{r4(s2)}}}{{{k2}}}")
    b.append(noeud(s2, -0.15, r"$\mathrm{e}^2 - 3$", "north", coul="otRed"))
    b.append(noeud(1.9, -1.15, r"$y = \ln(x + 3)$", "center"))
    b += legende([(r"$\ln(x + 3) = 2 \iff x = \mathrm{e}^2 - 3 \approx 4{,}39$", "otRed")], decale=18)
    return deux_panneaux(h, b, ecart=2.0)


def ex1_equations_exp():
    k1, (c2, a2, b2, k2) = EX1_EXP
    s1 = log(k1)
    s2 = log((k2 - b2) / c2) / a2
    h = [axe(-1.4, 2.4, -0.8, 6.6, [-1, 1, 2], [2, 4, 6], w=6.2, h=3.4)]
    h.append(courbe(exp, -1.4, 2.4, -0.8, 6.6))
    h.append(horiz(k1, -1.4, 2.4))
    h.append(rf"  \guidev{{{r4(s1)}}}{{{k1}}}")
    h.append(rf"  \pnt[otRed]{{{r4(s1)}}}{{{k1}}}")
    h.append(noeud(s1, -0.25, r"$\ln 5$", "north", coul="otRed"))
    h.append(noeud(-0.85, 3.0, r"$y = \mathrm{e}^x$", "center"))
    h += legende([(r"$\mathrm{e}^x = 5 \iff x = \ln 5 \approx 1{,}61$", "otRed")], decale=18)
    b = [axe(-1.4, 1.4, -1.6, 13.6, [-1, 1], [4, 8, 12], w=6.2, h=3.4)]
    b.append(courbe(lambda x: c2 * exp(a2 * x) + b2, -1.4, 1.4, -1.6, 13.6, style="courbe2"))
    b.append(horiz(k2, -1.4, 1.4))
    b.append(rf"  \guidev{{{r4(s2)}}}{{{k2}}}")
    b.append(rf"  \pnt[otRed]{{{r4(s2)}}}{{{k2}}}")
    b.append(noeud(s2, -0.5, r"$\ln 2$", "north", coul="otRed"))
    b.append(noeud(-0.72, 6.0, r"$y = 3\mathrm{e}^{2x} - 1$", "center", coul="otGreenDark"))
    b += legende([(r"$3\mathrm{e}^{2x} - 1 = 11 \iff \mathrm{e}^{2x} = 4 \iff x = \ln 2$", "otRed")], decale=18)
    return deux_panneaux(h, b, ecart=2.0)


# ---------------------------------------------------------------------------
# Exercice 2 : équations et inéquations, domaine, puissances
# ---------------------------------------------------------------------------
def ex2_enonce():
    c = [axe(-3.2, 6.2, -2.6, 2.4, [-3, -2, -1, 1, 2, 3, 4, 5, 6], [-2, -1, 1, 2], w=7.0, h=4.2)]
    c.append(r"  \fill[otRed, fill opacity=0.09] (axis cs:-3.2,-2.6) rectangle (axis cs:0,2.4);")
    c.append(courbe(f1, -3.2, 6.2, -2.6, 2.4))
    c.append(noeud(4.6, 0.55, r"$y = \ln x$", "center"))
    c += legende([(r"zone rouge : $x \leqslant 0$, $\ln x$ n’existe pas", "otRed!85!black"),
                  (r"$\ln$ est définie et strictement croissante sur $]0\,;+\infty[$", "otMuted")], decale=18)
    return figure(c)


def ex2_somme():
    a, k = EX2_SOMME
    y = log(k)
    c = [axe(-6.4, 9.4, -2.4, 4.6, [-6, -3, 3, 6, 9], [-2, 2, 4], w=7.4, h=4.4)]
    c.append(courbe(lambda x: log(x * (x - a)), -6.4, -0.0001, -2.4, 4.6, style="otOrange, line width=1.2pt, dash pattern=on 4pt off 2.5pt"))
    c.append(courbe(lambda x: log(x) + log(x - a), a + 1e-9, 9.4, -2.4, 4.6))
    c.append(horiz(y, -6.4, 9.4, "otMuted, line width=0.8pt"))
    c.append(rf"  \pnt[otGreenDark]{{4}}{{{r4(y)}}}")
    c.append(croix(-1, y))
    c.append(noeud(4.2, y - 0.35, r"$x = 4$", "north west", coul="otGreenDark"))
    c.append(noeud(-1.2, y - 0.35, r"$x = -1$", "north east", coul="otRed"))
    c.append(noeud(9.4, y + 0.1, r"$y = \ln 4$", "south east", coul="otMuted"))
    c += legende([(r"en bleu : $y = \ln x + \ln(x - 3)$, définie pour $x > 3$", "otNavy"),
                  (r"en pointillés : $y = \ln\left(x^2 - 3x\right)$, définie aussi pour $x < 0$", "otOrange!80!black"),
                  (r"$x = 4$ convient ; $x = -1$ n’est pas dans le domaine", "otInk")], decale=18)
    return figure(c)


def ex2_inequation():
    (a1, b1), (a2, b2) = EX2_INEQ
    xs = F(b2 - b1, a1 - a2)
    c = [axe(-4.4, 6.4, -2.6, 2.8, [-4, -3, -2, 1, 2, 3, 4, 5, 6], [1, 2], w=7.2, h=4.2)]
    c.append(courbe(lambda x: log(a2 * x + b2), -4.4, 6.4, -2.6, 2.8))
    c.append(courbe(lambda x: log(a1 * x + b1), -4.4, 6.4, -2.6, 2.8, style="courbe2"))
    c.append(rf"  \sol{{-0.5}}{{{r4(xs)}}}")
    c.append(r"  \borneO{-0.5}")
    c.append(rf"  \borneF{{{r4(xs)}}}")
    c.append(rf"  \guidev{{{r4(xs)}}}{{{r4(log(7))}}}")
    c.append(rf"  \pnt{{{r4(xs)}}}{{{r4(log(7))}}}")
    c.append(noeud(-0.5, -0.12, r"$-\frac{1}{2}$", "north east", coul="otGreenDark"))
    c.append(noeud(2.9, log(7) + 0.12, r"$(3\,;\ln 7)$", "south east"))
    c += legende([(r"en vert : $y = \ln(2x + 1)$ ; en bleu : $y = \ln(x + 4)$", "otInk"),
                  (r"la courbe verte est sous la bleue pour $x \in \left]-\frac{1}{2}\,;3\right]$", "otGreenDark")], decale=18)
    return figure(c)


def ex2_changement():
    c = [axe(-0.6, 8.6, -2.4, 2.8, [1, 2, 3, 4, 5, 6], [-2, -1, 1, 2], w=7.0, h=4.4)]
    c.append(courbe(f1, -0.6, 8.6, -2.4, 2.8))
    c.append(horiz(2, -0.6, 8.6))
    c.append(horiz(-1, -0.6, 8.6))
    c.append(rf"  \guidev{{{r4(E ** 2)}}}{{2}}")
    c.append(rf"  \guidev{{{r4(1 / E)}}}{{-1}}")
    c.append(rf"  \pnt[otRed]{{{r4(E ** 2)}}}{{2}}")
    c.append(rf"  \pnt[otRed]{{{r4(1 / E)}}}{{-1}}")
    c.append(noeud(E ** 2, -0.15, r"$\mathrm{e}^2$", "north", coul="otRed"))
    c.append(noeud(1 / E, 0.12, r"$\frac{1}{\mathrm{e}}$", "south", coul="otRed"))
    c.append(noeud(1.25, 2.1, r"$\ln x = 2$", "south west", coul="otOrange!80!black"))
    c.append(noeud(1.6, -1.12, r"$\ln x = -1$", "north west", coul="otOrange!80!black"))
    c += legende([(r"$\ln x = 2 \iff x = \mathrm{e}^2 \approx 7{,}39$", "otRed"),
                  (r"$\ln x = -1 \iff x = \mathrm{e}^{-1} \approx 0{,}37$", "otRed")], decale=18)
    return figure(c)


def ex2_puissances():
    q, s = EX2_PUIS
    n0, n1 = 15, 24
    dx, ky = 0.62, 100.0           # 0,62 cm par barre, 1 cm pour 0,01
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    for j in range(0, 4):
        y = j * 0.01 * ky
        t.append(rf"\draw[otRule!75, line width=0.35pt] (0,{y:.3f}) -- ({(n1 - n0 + 1) * dx + 0.2:.3f},{y:.3f});")
        lab = "0" if j == 0 else f"0,0{j}"
        t.append(rf"\node[anchor=east, text=otMuted, font=\otRegular\fontsize{{9}}{{10}}\selectfont] at (-0.08,{y:.3f}) {{{lab}}};")
    for i, n in enumerate(range(n0, n1 + 1)):
        v = float(q) ** n
        x = (i + 0.5) * dx
        coul = "otGreen!45" if v <= s else "otNavy!45"
        bord = "otGreenDark" if v <= s else "otNavy"
        t.append(rf"\fill[{coul}] ({x - 0.22:.3f},0) rectangle ({x + 0.22:.3f},{v * ky:.4f});")
        t.append(rf"\draw[{bord}, line width=0.7pt] ({x - 0.22:.3f},0) rectangle ({x + 0.22:.3f},{v * ky:.4f});")
        t.append(rf"\node[anchor=north, text=otInk, font=\otRegular\fontsize{{9}}{{10}}\selectfont] at ({x:.3f},-0.06) {{{n}}};")
    larg = (n1 - n0 + 1) * dx + 0.2
    t.append(rf"\draw[otMuted, line width=0.6pt] (0,0) -- ({larg:.3f},0);")
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=2.3mm]}}] (0,0) -- (0,3.9);")
    t.append(rf"\draw[otRed, line width=1pt, dash pattern=on 4pt off 2.5pt] (0,{float(s) * ky:.3f}) -- ({larg:.3f},{float(s) * ky:.3f});")
    t.append(rf"\node[anchor=west, text=otRed] at ({larg + 0.05:.3f},{float(s) * ky:.3f}) {{$0{{,}}01$}};")
    t.append(r"\node[anchor=south west, text=otMuted] at (0.1,3.9) {$0{,}8^n$};")
    t.append(rf"\node[anchor=west, text=otMuted] at ({larg + 0.05:.3f},-0.3) {{$n$}};")
    t.append(r"\node[anchor=north west, text=otInk, inner sep=0pt] at (-0.9,-0.75) {$0{,}8^{20} \approx 0{,}011\,5 > 0{,}01$};")
    t.append(r"\node[anchor=north west, text=otGreenDark, inner sep=0pt] at (-0.9,-1.37) {$0{,}8^{21} \approx 0{,}009\,2 \leqslant 0{,}01$};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 3 : étude de f(x) = x ln x
# ---------------------------------------------------------------------------
def ex3_enonce():
    c = [axe(-0.4, 4.4, -1.6, 4.4, [1, 2, 3, 4], [-1, 1, 2, 3, 4], w=5.6, h=5.4)]
    c.append(droite(1, 0, -0.4, 4.4, "otOrange, line width=1.3pt"))
    c.append(courbe(f1, -0.4, 4.4, -1.6, 4.4))
    c.append(noeud(3.7, 3.45, r"$y = x$", "north west", coul="otOrange!80!black"))
    c.append(noeud(3.3, log(3.3) - 0.2, r"$y = \ln x$", "north west"))
    c += legende([(r"$f(x) = x \times \ln x$ : le produit des deux", "otInk")], decale=18)
    return figure(c)


def ex3_limites():
    c = [axe(-0.3, 3.6, -0.8, 4.4, [1, 2, 3], [1, 2, 3, 4], w=5.6, h=5.0)]
    c.append(courbe(f_xlnx, 1e-6, 3.6, -0.8, 4.3, style="courbe, -{Stealth[length=2.6mm]}"))
    c.append(r"  \pntv{0}{0}")
    c += legende([(r"en $0$ : $x \ln x \to 0$ (croissances comparées)", "otGreenDark"),
                  (r"en $+\infty$ : $x \to +\infty$ et $\ln x \to +\infty$, donc $f(x) \to +\infty$", "otNavy")], decale=18)
    return figure(c)


def ex3_minimum():
    m = 1 / E
    c = [axe(-0.25, 2.3, -0.7, 1.9, [1, 2], [1], w=5.8, h=4.6)]
    c.append(courbe(f_xlnx, 1e-6, 2.3, -0.7, 1.9))
    c.append(r"  \pntv{0}{0}")
    c.append(horiz(-m, m - 0.3, m + 0.3, TANG))
    c.append(rf"  \guides{{{r4(m)}}}{{{r4(-m)}}}")
    c.append(rf"  \pnt[otRed]{{{r4(m)}}}{{{r4(-m)}}}")
    c.append(noeud(m, 0.08, r"$\frac{1}{\mathrm{e}}$", "south", coul="otRed"))
    c.append(noeud(-0.05, -m, r"$-\frac{1}{\mathrm{e}}$", "east", coul="otRed"))
    c += legende([(r"minimum : $f\left(\frac{1}{\mathrm{e}}\right) = -\frac{1}{\mathrm{e}} \approx -0{,}37$", "otRed")], decale=20)
    return figure(c)


def ex3_tangente():
    c = [axe(-0.3, 3.7, -1.4, 4.7, [1, 2], [-1, 1, 2, 4], w=5.6, h=5.2)]
    c.append(courbe(f_xlnx, 1e-6, 3.7, -1.4, 4.7))
    c.append(r"  \pntv{0}{0}")
    c.append(droite(2, -E, (E - 1.4) / 2, (4.6 + E) / 2, TANG))
    c.append(rf"  \guides{{{r4(E)}}}{{{r4(E)}}}")
    c.append(rf"  \pnt{{{r4(E)}}}{{{r4(E)}}}")
    c.append(noeud(E, -0.12, r"$\mathrm{e}$", "north"))
    c.append(noeud(-0.06, E, r"$\mathrm{e}$", "east"))
    c.append(noeud(E - 0.1, E + 0.12, r"$(\mathrm{e}\,;\mathrm{e})$", "south east"))
    c.append(noeud(3.38, 3.3, r"$T$", "north west", coul="otGreenDark"))
    c += legende([(r"$T$ : $y = 2x - \mathrm{e}$ (coefficient directeur $f'(\mathrm{e}) = 2$)", "otGreenDark")], decale=18)
    return figure(c)


def ex3_alpha():
    a0, a1 = EX3_ENC
    c = [axe(-0.2, 2.4, -0.6, 2.0, [1, 2], [1], w=5.6, h=4.4)]
    c.append(courbe(f_xlnx, 1e-6, 2.4, -0.6, 2.0))
    c.append(r"  \pntv{0}{0}")
    c.append(horiz(EX3_K, -0.2, 2.4))
    c.append(rf"  \guidev{{{r4(ALPHA)}}}{{{EX3_K}}}")
    c.append(rf"  \pnt[otRed]{{{r4(ALPHA)}}}{{{EX3_K}}}")
    c.append(noeud(ALPHA, -0.08, r"$\alpha$", "north", coul="otRed"))
    c.append(noeud(0.25, 1.1, r"$y = 1$", "south", coul="otOrange!80!black"))
    c += legende([(rf"$f(1{{,}}76) \approx {f_xlnx(float(a0)):.3f} < 1$ et $f(1{{,}}77) \approx {f_xlnx(float(a1)):.3f} > 1$".replace(".", "{,}"), "otInk"),
                  (r"donc $1{,}76 < \alpha < 1{,}77$", "otRed")], decale=18)
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 4 : type bac, fonction auxiliaire et position relative
# ---------------------------------------------------------------------------
def ex4_enonce():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    boite = r"draw=otNavy, line width=0.9pt, rounded corners=5pt, fill=otSky, align=center, inner sep=7pt, text width=5.6cm"
    t.append(rf"\node[{boite}] (A) at (0,0) {{\textbf{{Partie A}}\\[3pt] $g(x) = x^2 - 1 + \ln x$\\[3pt] variations et signe de $g(x)$}};")
    t.append(rf"\node[{boite}, below=1.25cm of A] (B) {{\textbf{{Partie B}}\\[3pt] $f(x) = x - 1 - \dfrac{{\ln x}}{{x}}$\\[3pt]"
             r" limites, variations de $f$,\\ position de $\mathcal{C}_f$ et de $D : y = x - 1$};")
    t.append(r"\draw[otNavy, line width=1pt, -{Stealth[length=2.6mm]}] (A.south) -- (B.north)"
             r" node[midway, right=4pt, text=otInk, fill=white, inner sep=1.5pt] {le signe de $f'(x)$ est celui de $g(x)$};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex4_signe_g():
    c = [axe(-0.25, 2.6, -4.4, 5.4, [1], [-4, -2, 2, 4], w=5.6, h=5.0)]
    c.append(courbe(g4, 1e-9, 2.6, -4.4, 5.4))
    c.append(r"  \draw[otRed, line width=3pt, line cap=butt] (axis cs:0.02,0) -- (axis cs:0.98,0);")
    c.append(r"  \draw[otGreen, line width=3pt, line cap=butt] (axis cs:1.02,0) -- (axis cs:2.6,0);")
    c.append(r"  \pnt{1}{0}")
    c.append(noeud(0.5, 0.25, r"$g(x) < 0$", "south", coul="otRed"))
    c.append(noeud(1.95, -0.3, r"$g(x) > 0$", "north", coul="otGreenDark"))
    c += legende([(r"$g$ est strictement croissante et $g(1) = 0$", "otInk")], decale=18)
    return figure(c)


def ex4_limites():
    c = [axe(-0.25, 6.4, -0.8, 6.6, [1, 2, 3, 4, 5, 6], [2, 4, 6], w=6.4, h=5.0)]
    c.append(courbe(f4, 1e-9, 6.4, -0.8, 6.5, style="courbe, {Stealth[length=2.6mm]}-{Stealth[length=2.6mm]}"))
    c += legende([(r"$\displaystyle\lim_{x \to 0^+} f(x) = +\infty$ et $\displaystyle\lim_{x \to +\infty} f(x) = +\infty$", "otNavy"),
                  (r"l’axe des ordonnées est asymptote à $\mathcal{C}_f$", "otMuted")], decale=22)
    return figure(c)


def ex4_variations():
    c = [axe(-0.25, 4.4, -0.6, 4.4, [2, 3, 4], [1, 2, 3, 4], w=6.0, h=4.8)]
    c.append(courbe(f4, 1e-9, 4.4, -0.6, 4.4))
    c.append(horiz(0, 0.6, 1.4, TANG))
    c.append(r"  \pnt[otRed]{1}{0}")
    c.append(noeud(1, -0.1, r"$(1\,;0)$", "north", coul="otRed"))
    c += legende([(r"minimum $f(1) = 0$, donc $f(x) \geqslant 0$ sur $]0\,;+\infty[$", "otRed")], decale=18)
    return figure(c)


def ex4_position():
    a, _ = domaine_num(f4, 1e-9, 6.4, -1.4, 6.5)
    xs1 = [a + (1 - a) * i / 120 for i in range(121)]
    xs2 = [1 + 5.4 * i / 200 for i in range(201)]
    vert = " -- ".join(f"(axis cs:{x:.4f},{f4(x):.4f})" for x in xs1) + " -- " + \
        " -- ".join(f"(axis cs:{x:.4f},{x - 1:.4f})" for x in reversed(xs1)) + " -- cycle"
    orange = " -- ".join(f"(axis cs:{x:.4f},{f4(x):.4f})" for x in xs2) + " -- " + \
        " -- ".join(f"(axis cs:{x:.4f},{x - 1:.4f})" for x in reversed(xs2)) + " -- cycle"
    c = [axe(-0.25, 6.4, -1.4, 6.6, [2, 3, 4, 5, 6], [2, 4, 6], w=6.4, h=5.4)]
    c.append(rf"  \fill[otGreen, fill opacity=0.28] {vert};")
    c.append(rf"  \fill[otOrange, fill opacity=0.32] {orange};")
    c.append(courbe(f4, 1e-9, 6.4, -1.4, 6.5))
    c.append(droite(1, -1, -0.25, 6.4, "otOrange!85!black, line width=1.2pt"))
    c.append(r"  \pnt{1}{0}")
    c.append(noeud(5.2, 4.45, r"$D$", "south east", coul="otOrange!85!black"))
    c.append(noeud(0.62, 4.6, r"$\mathcal{C}_f$", "west"))
    c += legende([(r"sur $]0\,;1[$ : $\mathcal{C}_f$ au-dessus de $D$", "otGreenDark"),
                  (r"sur $]1\,;+\infty[$ : $\mathcal{C}_f$ au-dessous de $D$", "otOrange!80!black")], decale=18)
    return figure(c)


def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Logarithme népérien};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Terminale};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Propriétés et équations", "Domaine et inéquations", "Étude de x ln x", "Sujet type bac"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petite courbe de ln
    ox, oy, s = 6.2, 1.55, 0.55
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=1.8mm]}}] ({ox - 0.2:.2f},{oy:.2f}) -- ({ox + 2.7:.2f},{oy:.2f});")
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=1.8mm]}}] ({ox:.2f},{oy - 1.2:.2f}) -- ({ox:.2f},{oy + 1.9:.2f});")
    pts = " -- ".join(f"({ox + x * s:.3f},{oy + log(x) * s:.3f})" for x in [0.12 + 0.04 * i for i in range(102)])
    t.append(rf"\draw[otNavy, line width=1.6pt] {pts};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "courbe-du-logarithme-neperien-ln-2-et-ln-3": ex1_enonce(),
    "ln-72-egal-3-ln-2-plus-2-ln-3-a-l-echelle": ex1_regle(),
    "exponentielle-de-2-ln-3-egal-9": ex1_exp_ln(),
    "equations-ln-2x-moins-1-egal-0-et-ln-x-plus-3-egal-2": ex1_equations_ln(),
    "equations-exp-x-egal-5-et-3-exp-2x-moins-1-egal-11": ex1_equations_exp(),
    "domaine-du-logarithme-x-strictement-positif": ex2_enonce(),
    "ln-x-plus-ln-x-moins-3-egal-ln-4-solution-4-et-non-moins-1": ex2_somme(),
    "inequation-ln-2x-plus-1-inferieur-a-ln-x-plus-4": ex2_inequation(),
    "ln-x-egal-2-ou-moins-1-solutions-e-carre-et-1-sur-e": ex2_changement(),
    "puissances-de-0-8-sous-0-01-a-partir-de-n-egal-21": ex2_puissances(),
    "fonction-x-ln-x-produit-de-x-et-de-ln-x": ex3_enonce(),
    "limites-de-x-ln-x-en-0-et-en-plus-l-infini": ex3_limites(),
    "minimum-de-x-ln-x-en-1-sur-e": ex3_minimum(),
    "tangente-a-la-courbe-de-x-ln-x-au-point-d-abscisse-e": ex3_tangente(),
    "equation-x-ln-x-egal-1-solution-alpha-entre-1-76-et-1-77": ex3_alpha(),
    "type-bac-fonction-auxiliaire-g-et-fonction-f": ex4_enonce(),
    "signe-de-g-x-egal-x-carre-moins-1-plus-ln-x": ex4_signe_g(),
    "limites-de-f-en-0-et-en-plus-l-infini": ex4_limites(),
    "variations-de-f-minimum-0-en-1": ex4_variations(),
    "position-de-la-courbe-de-f-et-de-la-droite-y-egal-x-moins-1": ex4_position(),
    "carte-exercices-logarithme-terminale": carte(),
}
