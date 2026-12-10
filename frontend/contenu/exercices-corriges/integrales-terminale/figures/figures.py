# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les primitives et les intégrales : Terminale ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/integrales-terminale --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Chaque
courbe est tracée point par point à partir de sa fonction Python, et chaque
aire coloriée est un polygone calculé sur la courbe : ../verifier.py compare
ces fonctions à celles de la page et relit les données ci-dessous.

La page a 4 exercices : ex1_* (primitives, intégrales simples), ex2_* (aires,
valeur moyenne, signe), ex3_* (intégration par parties, suite d'intégrales)
et ex4_* (type bac : (x + 2)e^(−x), primitive, aire, seuil).
"""
from fractions import Fraction as F
from math import cos, e, exp, log, sin

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
EQ = r"\fontsize{11.5}{14}\selectfont"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_C = (1, 5)                 # F(1) = 5 pour F primitive de 6x² − 2
EX1_I = (1, 3)                 # ∫ de 1 à 3 de (2x − 1)
EX2_INTER = (0, 3)             # −x² + 4x = x
EX2_MOY = F(8, 3)              # valeur moyenne de f sur [0 ; 4]
EX3_N = (1, 2, 5, 10)          # courbes de xⁿ/(1 + x)
EX4_LAMBDA = 3                 # λ dessiné dans l'énoncé
EX4_SEUIL = (F(1, 100), 7)     # (n + 3)e^(−n) ⩽ 0,01 à partir de n = 7


def f1(x):
    return 4 * x ** 3 - 6 * x + 1


def F1(x):
    return x ** 4 - 3 * x ** 2 + x


def fam1(c):
    return lambda x: 2 * x ** 3 - 2 * x + c


def d1(x):
    return 2 * x - 1


def q1(x):
    return 3 / x


def f2(x):
    return -x ** 2 + 4 * x


def g2(x):
    return x


def a3(x):
    return (2 * x + 1) * exp(x)


def b3(x):
    return x ** 2 * log(x)


def i3(n):
    return lambda x: x ** n / (1 + x)


def f4(x):
    return (x + 2) * exp(-x)


def F4(x):
    return -(x + 3) * exp(-x)


def A4(t):
    return 3 - (t + 3) * exp(-t)


def r4n(n):
    return (n + 3) * exp(-n)


# ---------------------------------------------------------------------------
# Outils de dessin
# ---------------------------------------------------------------------------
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


def courbe(fn, x0, x1, y0, y1, style="courbe"):
    a, b = domaine_num(fn, x0, x1, y0, y1)
    pts = " ".join(f"({x:.4f},{y:.4f})" for x, y in points_courbe(fn, a, b))
    return rf"  \addplot[{style}] coordinates {{{pts}}};"


def axe(x0, x1, y0, y1, xt, yt, w=6.0, h=4.8, autres=""):
    xs = ",".join(str(v) for v in xt)
    ys = ",".join(str(v) for v in yt)
    return (rf"\begin{{axis}}[otWeb, width={w}cm, height={h}cm, xmin={x0}, xmax={x1}, ymin={y0}, ymax={y1}," "\n"
            rf"  xtick={{{xs}}}, ytick={{{ys}}}{autres}]")


def droite(m, p, xa, xb, style):
    return rf"  \draw[{style}] (axis cs:{r4(xa)},{r4(m * xa + p)}) -- (axis cs:{r4(xb)},{r4(m * xb + p)});"


def horiz(y, xa, xb, style="asymptote"):
    return rf"  \draw[{style}] (axis cs:{r4(xa)},{r4(y)}) -- (axis cs:{r4(xb)},{r4(y)});"


def vert(x, ya, yb, style="guide"):
    return rf"  \draw[{style}] (axis cs:{r4(x)},{r4(ya)}) -- (axis cs:{r4(x)},{r4(yb)});"


def noeud(x, y, texte, ancre, coul="otNavy", fond=False):
    f = "fill=white, " if fond else ""
    return rf"  \node[anchor={ancre}, text={coul}, {f}inner sep=1.2pt] at (axis cs:{r4(x)},{r4(y)}) {{{texte}}};"


def grad(x, y, texte, ancre):
    return rf"  \node[anchor={ancre}, text=otMuted, fill=white, inner sep=1pt, font=\otRegular\fontsize{{9}}{{10}}\selectfont] at (axis cs:{r4(x)},{r4(y)}) {{{texte}}};"


def legende(lignes, decale=8, pas=17):
    return [rf"  \node[anchor=north, text={coul}, inner sep=1pt, yshift=-{decale + pas * k}pt] at (rel axis cs:0.5,0) {{{texte}}};"
            for k, (texte, coul) in enumerate(lignes)]


def figure(corps):
    return "\n".join([r"\begin{tikzpicture}"] + corps + [r"\end{axis}", r"\end{tikzpicture}"])


def deux_panneaux(haut, bas, ecart=2.1):
    haut = [haut[0].replace("[otWeb,", "[otWeb, name=haut,", 1)] + haut[1:]
    bas = [bas[0].replace("[otWeb,", rf"[otWeb, at={{(haut.south west)}}, anchor=north west, yshift=-{ecart}cm,", 1)] + bas[1:]
    return "\n".join([r"\begin{tikzpicture}"] + haut + [r"\end{axis}"] + bas + [r"\end{axis}", r"\end{tikzpicture}"])


def aire(fn, a, b, gn=lambda x: 0, coul="otGreen", opac=0.3, n=160):
    """Zone entre les courbes de fn (en haut ou en bas) et de gn, pour x de a à b."""
    xs = [a + (b - a) * i / n for i in range(n + 1)]
    haut = " -- ".join(f"(axis cs:{x:.4f},{fn(x):.4f})" for x in xs)
    bas = " -- ".join(f"(axis cs:{x:.4f},{gn(x):.4f})" for x in reversed(xs))
    return rf"  \fill[{coul}, fill opacity={opac}] {haut} -- {bas} -- cycle;"


FLECHE2 = "courbe, {Stealth[length=2.6mm]}-{Stealth[length=2.6mm]}"


# ---------------------------------------------------------------------------
# Exercice 1 : primitives et intégrales simples
# ---------------------------------------------------------------------------
def ex1_enonce():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(rf"\node[anchor=west, text=otNavy, font={GRAS}, inner sep=0pt] at (0,4.15) {{Primitives à connaître}};")
    lignes = [(r"$x^n$ \ ($n \neq -1$)", r"$\dfrac{x^{n+1}}{n + 1}$"),
              (r"$\dfrac{1}{x}$ \ ($x > 0$)", r"$\ln x$"),
              (r"$\mathrm{e}^{ax}$ \ ($a \neq 0$)", r"$\dfrac{1}{a}\,\mathrm{e}^{ax}$"),
              (r"$u'\,\mathrm{e}^{u}$", r"$\mathrm{e}^{u}$"),
              (r"$\dfrac{u'}{u}$ \ ($u > 0$)", r"$\ln u$")]
    t.append(r"\draw[otNavy, line width=0.8pt] (0,3.7) -- (6.6,3.7);")
    t.append(rf"\node[anchor=west, text=otMuted, font={PETIT}, inner sep=0pt] at (0.1,3.45) {{fonction $f$}};")
    t.append(rf"\node[anchor=west, text=otMuted, font={PETIT}, inner sep=0pt] at (3.6,3.45) {{une primitive $F$}};")
    for k, (a, b) in enumerate(lignes):
        y = 2.85 - 0.68 * k
        if k:
            t.append(rf"\draw[otRule, line width=0.5pt] (0,{y + 0.34:.2f}) -- (6.6,{y + 0.34:.2f});")
        t.append(rf"\node[anchor=west, text=otInk, inner sep=0pt] at (0.1,{y:.2f}) {{{a}}};")
        t.append(rf"\draw[otGreenDark, line width=0.9pt, -{{Stealth[length=2mm]}}] (2.6,{y:.2f}) -- (3.35,{y:.2f});")
        t.append(rf"\node[anchor=west, text=otGreenDark, inner sep=0pt] at (3.6,{y:.2f}) {{{b}}};")
    t.append(rf"\node[anchor=west, text=otMuted, font={PETIT}, inner sep=0pt] at (0,-0.55) {{On vérifie toujours en dérivant : $F' = f$.}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def zero(fn, a, b):
    """Zéro de fn sur [a ; b] (changement de signe), par dichotomie."""
    for _ in range(80):
        m = (a + b) / 2
        if (fn(a) < 0) == (fn(m) < 0):
            a = m
        else:
            b = m
    return (a + b) / 2


RAC1 = tuple(zero(f1, a, b) for a, b in ((-2, -1), (0, 0.5), (1, 1.5)))    # zéros de 4x³ − 6x + 1


def ex1_primitive():
    c = [axe(-1.9, 1.9, -6, 8, [-1, 1], [-4, 4], w=6.0, h=5.2, autres=", xticklabels={}")]
    for r in RAC1:
        c.append(vert(r, 0, F1(r)))
        c.append(rf"  \pnt[otRed]{{{r4(r)}}}{{{r4(F1(r))}}}")
    c.append(courbe(f1, -1.9, 1.9, -6, 8, style="courbe2"))
    c.append(courbe(F1, -1.9, 1.9, -6, 8))
    c.append(grad(-1, 0, r"$-1$", "north"))
    c.append(grad(1, 0.15, r"$1$", "south"))
    c.append(noeud(-1.75, 0.9, r"$\mathcal{C}_F$", "south"))
    c.append(noeud(1.6, 5.6, r"$\mathcal{C}_f$", "west", coul="otGreenDark"))
    c += legende([(r"en vert $f(x) = 4x^3 - 6x + 1$, en bleu $F(x) = x^4 - 3x^2 + x$", "otInk"),
                  (r"là où $f$ s’annule, la courbe de $F$ a une tangente horizontale", "otRed")])
    return figure(c)


def ex1_formes():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    boite = r"draw=otNavy, line width=0.8pt, rounded corners=4pt, fill=otSky, inner sep=5pt"
    fl = r"\draw[otNavy, line width=1pt, -{Stealth[length=2.2mm]}]"
    rangs = [(1.6, r"$u = x^2 + 1$, \ $u' = 2x$", r"$h = \dfrac{u'}{u}$", r"$H = \ln\left(x^2 + 1\right)$"),
             (0.0, r"$u = \sin x$, \ $u' = \cos x$", r"$k = u'\,\mathrm{e}^{u}$", r"$K = \mathrm{e}^{\sin x}$")]
    for k, (y, a, b, c_) in enumerate(rangs):
        t.append(rf"\node[{boite}, anchor=west] (A{k}) at (0,{y}) {{{a}}};")
        t.append(rf"\node[{boite}, right=0.4cm of A{k}] (B{k}) {{{b}}};")
        t.append(rf"\node[{boite}, right=0.4cm of B{k}, fill=otGreen!12, draw=otGreenDark] (C{k}) {{{c_}}};")
        t.append(rf"{fl} (A{k}.east) -- (B{k}.west);")
        t.append(rf"{fl} (B{k}.east) -- (C{k}.west);")
    t.append(rf"\node[anchor=west, text=otMuted, font={PETIT}, inner sep=0pt] at (0,-0.95) {{repérer $u$ et $u'$, reconnaître la forme, lire la primitive}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex1_famille():
    c = [axe(-1.7, 1.7, -7, 11, [-1, 1], [-5, 5, 10], w=6.0, h=5.0)]
    for cte in (-2, 0, 2):
        c.append(courbe(fam1(cte), -1.7, 1.7, -7, 11, style="pale"))
    c.append(courbe(fam1(5), -1.7, 1.7, -7, 11, style=FLECHE2))
    c.append(r"  \guides{1}{5}")
    c.append(r"  \pnt[otRed]{1}{5}")
    c.append(noeud(0.94, 5.5, r"$(1\,;5)$", "south east", coul="otRed"))
    c.append(noeud(-0.62, 7.4, r"$C = 5$", "south", coul="otNavy"))
    c += legende([(r"les primitives $2x^3 - 2x + C$ ne diffèrent que d’une constante", "otMuted"),
                  (r"une seule passe par le point $(1\,;5)$ : celle où $C = 5$", "otRed")])
    return figure(c)


def ex1_integrales():
    haut = [axe(0, 3.6, -1.2, 6.5, [1, 2, 3], [1, 3, 5], w=6.0, h=3.6)]
    haut.append(aire(d1, 1, 3))
    haut.append(droite(2, -1, 0, 3.6, "courbe"))
    haut.append(vert(1, 0, 1))
    haut.append(vert(3, 0, 5))
    haut.append(noeud(2.25, 1.45, r"$6$", "center", coul="otGreenDark"))
    haut += legende([(r"aire du trapèze : $\frac{(1 + 5) \times 2}{2} = 6$", "otGreenDark")], decale=8)
    bas = [axe(0, 3.6, -0.4, 4.4, [1, 2, 3], [1, 2, 3, 4], w=6.0, h=3.4)]
    bas.append(aire(q1, 1, e, coul="otOrange", opac=0.32))
    bas.append(courbe(q1, 0.6, 3.6, -0.4, 4.4))
    bas.append(vert(1, 0, 3))
    bas.append(vert(e, 0, 3 / e))
    bas.append(grad(e, 0, r"$\mathrm{e}$", "north"))
    bas.append(noeud(1.62, 0.85, r"$3$", "center", coul="otOrange!80!black"))
    bas += legende([(r"aire sous $y = \frac{3}{x}$ entre $1$ et $\mathrm{e}$ : $3\ln\mathrm{e} - 3\ln 1 = 3$", "otOrange!80!black")], decale=8)
    return deux_panneaux(haut, bas, ecart=1.9)


# ---------------------------------------------------------------------------
# Exercice 2 : aires, valeur moyenne, signe
# ---------------------------------------------------------------------------
def repere2(h=4.6, y0=-5.5, x1=5.4):
    return axe(-0.6, x1, y0, 5.2, [1, 2, 3, 4, 5], [2, 4], w=6.2, h=h)


def ex2_enonce():
    c = [repere2()]
    c.append(courbe(f2, -0.6, 5.4, -5.5, 5.2, style=FLECHE2))
    c.append(droite(1, 0, -0.6, 5.1, "courbe2"))
    c.append(noeud(1.0, 3.6, r"$\mathcal{C}_f$", "south east"))
    c.append(noeud(4.55, 4.75, r"$D$", "north west", coul="otGreenDark"))
    c += legende([(r"$\mathcal{C}_f$ : $y = -x^2 + 4x$ \quad $D$ : $y = x$", "otInk")])
    return figure(c)


def ex2_aire():
    c = [axe(-0.6, 4.8, -0.8, 5.2, [1, 2, 3, 4], [2, 4], w=6.0, h=4.2)]
    c.append(aire(f2, 0, 4))
    c.append(courbe(f2, -0.25, 4.25, -0.8, 5.2))
    c.append(noeud(2.5, 1.0, r"$\mathcal{A}$", "center", coul="otGreenDark"))
    c += legende([(r"$\mathcal{A} = \int_0^4 f(x)\,\mathrm{d}x = \frac{32}{3} \approx 10{,}67$ u.a.", "otGreenDark")])
    return figure(c)


def ex2_entre():
    c = [axe(-0.6, 4.8, -0.8, 5.2, [1, 2, 3, 4], [2, 3, 4], w=6.0, h=4.2)]
    c.append(aire(f2, 0, 3, g2, coul="otOrange", opac=0.32))
    c.append(courbe(f2, -0.25, 4.25, -0.8, 5.2))
    c.append(droite(1, 0, -0.5, 4.6, "courbe2"))
    c.append(r"  \guides{3}{3}")
    c.append(r"  \pnt[otRed]{0}{0}")
    c.append(r"  \pnt[otRed]{3}{3}")
    c += legende([(r"points communs $(0\,;0)$ et $(3\,;3)$", "otRed"),
                  (r"entre $0$ et $3$, $\mathcal{C}_f$ est au-dessus de $D$ : aire $= 4{,}5$ u.a.", "otOrange!80!black")])
    return figure(c)


def ex2_moyenne():
    c = [axe(-0.6, 4.8, -0.8, 5.2, [1, 2, 3, 4], [4], w=6.0, h=4.2)]
    c.append(aire(f2, 0, 4, opac=0.22))
    mu = float(EX2_MOY)
    c.append(rf"  \draw[otOrange!90!black, line width=1.1pt, dash pattern=on 4pt off 2.5pt] (axis cs:0,{r4(mu)}) rectangle (axis cs:4,0);")
    c.append(courbe(f2, -0.25, 4.25, -0.8, 5.2))
    c.append(grad(-0.06, mu, r"$\frac{8}{3}$", "east"))
    c += legende([(r"rectangle de hauteur $\mu = \frac{8}{3}$ : même aire que le domaine vert", "otOrange!80!black")])
    return figure(c)


def ex2_signe():
    c = [axe(-0.6, 5.6, -5.8, 5.2, [1, 2, 3, 4, 5], [-4, 2, 4], w=6.2, h=4.8, autres=", xticklabels={}")]
    c.append(aire(f2, 0, 4))
    c.append(aire(f2, 4, 5, coul="otOrange", opac=0.35))
    c.append(courbe(f2, -0.25, 5.25, -5.8, 5.2))
    c.append(vert(5, f2(5), 0))
    for v in (1, 2, 3):
        c.append(grad(v, 0, f"${v}$", "north"))
    c.append(grad(4, 0, "$4$", "south west"))
    c.append(grad(5, 0, "$5$", "south"))
    c.append(noeud(2.5, 1.0, r"$\frac{32}{3}$", "center", coul="otGreenDark"))
    c.append(noeud(4.62, -1.05, r"$\frac{7}{3}$", "center", coul="otOrange!80!black"))
    c += legende([(r"$\int_0^5 f(x)\,\mathrm{d}x = \frac{32}{3} - \frac{7}{3} = \frac{25}{3}$", "otInk"),
                  (r"aire totale : $\frac{32}{3} + \frac{7}{3} = 13$ u.a.", "otRed")], pas=21)
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 3 : intégration par parties, suite d'intégrales
# ---------------------------------------------------------------------------
def ex3_enonce():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(rf"\node[anchor=west, text=otNavy, font={GRAS}, inner sep=0pt] at (0,2.6) {{Intégration par parties}};")
    t.append(r"\node[draw=otGreenDark, line width=0.9pt, rounded corners=4pt, fill=otGreen!10, inner sep=7pt, anchor=north west] at (0,2.2) "
             r"{$\displaystyle\int_a^b u\,v' = \Big[u\,v\Big]_a^b - \int_a^b u'\,v$};")
    t.append(rf"\node[anchor=west, text=otInk, font={TXT}, inner sep=0pt] at (0,0.25) {{$u$ : le facteur qui se simplifie en le dérivant ;}};")
    t.append(rf"\node[anchor=west, text=otInk, font={TXT}, inner sep=0pt] at (0,-0.3) {{$v'$ : le facteur facile à primitiver.}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex3_exp():
    c = [axe(-0.4, 1.35, -0.6, 9.5, [0.5, 1], [2, 4, 6, 8], w=5.6, h=4.6)]
    c.append(aire(a3, 0, 1))
    c.append(courbe(a3, -0.4, 1.35, -0.6, 9.5))
    c.append(vert(1, 0, a3(1)))
    c.append(noeud(0.75, 3.0, r"$\mathrm{e} + 1$", "center", coul="otGreenDark"))
    c += legende([(r"$\int_0^1 (2x + 1)\,\mathrm{e}^{x}\,\mathrm{d}x = \mathrm{e} + 1 \approx 3{,}72$", "otGreenDark")])
    return figure(c)


def ex3_ln():
    c = [axe(0, 3.15, -0.6, 10, [1, 2, 3], [2, 4, 6, 8], w=5.6, h=4.6, autres=", xticklabels={}")]
    c.append(aire(b3, 1, e))
    c.append(courbe(b3, 0.3, 3.15, -0.6, 10))
    c.append(vert(e, 0, b3(e)))
    for v in (1, 2, 3):
        c.append(grad(v, 0, f"${v}$", "north"))
    c.append(grad(e, 0, r"$\mathrm{e}$", "north"))
    c += legende([(r"$\int_1^{\mathrm{e}} x^2\ln x\,\mathrm{d}x = \frac{2\mathrm{e}^3 + 1}{9} \approx 4{,}57$", "otGreenDark")], pas=20)
    return figure(c)


def ex3_somme():
    c = [axe(0, 1.25, 0, 1.3, [0.5, 1], [0.5, 1], w=5.0, h=5.0)]
    c.append(aire(lambda x: 1.0, 0, 1, i3(0), coul="otOrange", opac=0.35))
    c.append(aire(i3(0), 0, 1))
    c.append(courbe(i3(0), 0, 1, 0, 1.3))
    c.append(horiz(1, 0, 1, "guide"))
    c.append(vert(1, 0, 1))
    c.append(noeud(0.25, 0.3, r"$I_0 = \ln 2$", "center", coul="otGreenDark"))
    c.append(noeud(0.62, 0.86, r"$I_1$", "center", coul="otOrange!80!black"))
    c.append(noeud(1.04, 0.75, r"$y = \frac{1}{1 + x}$", "west"))
    c += legende([(r"$\frac{1}{1 + x} + \frac{x}{1 + x} = 1$ : $I_0 + I_1$ est l’aire du carré, $1$", "otInk")])
    return figure(c)


def ex3_suite():
    c = [axe(0, 1.12, 0, 0.62, [0.5, 1], [0.25, 0.5], w=6.0, h=4.2)]
    styles = {1: "courbe", 2: "courbe2", 5: "otOrange, line width=1.3pt", 10: "otRed!85, line width=1.3pt"}
    for n in EX3_N:
        c.append(courbe(i3(n), 0, 1, 0, 0.62, style=styles[n]))
    c.append(vert(1, 0, 0.5))
    c.append(noeud(1.02, 0.5, r"$\frac{1}{2}$", "west", coul="otMuted"))
    for n, (x, y, anc) in zip(EX3_N, ((0.62, 0.42, "south east"), (0.74, 0.29, "south east"), (0.86, 0.17, "south east"), (0.95, 0.045, "south east"))):
        coul = {1: "otNavy", 2: "otGreenDark", 5: "otOrange!80!black", 10: "otRed"}[n]
        c.append(noeud(x, y, rf"$n = {n}$", anc, coul=coul))
    c += legende([(r"courbes de $y = \frac{x^n}{1 + x}$ : l’aire $I_n$ sous chacune diminue", "otInk"),
                  (r"et $0 \leqslant I_n \leqslant \frac{1}{n + 1}$, donc $I_n$ tend vers $0$", "otRed")], pas=20)
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 4 : type bac
# ---------------------------------------------------------------------------
def repere4(h=4.2, x1=8.4, y0=-0.4, y1=2.4, yt=(1, 2), autres=""):
    return axe(0, x1, y0, y1, [2, 4, 6, 8], list(yt), w=6.4, h=h, autres=autres)


def ex4_enonce():
    c = [repere4()]
    c.append(aire(f4, 0, EX4_LAMBDA))
    c.append(courbe(f4, 0, 8.4, -0.4, 2.4, style="courbe, -{Stealth[length=2.6mm]}"))
    c.append(vert(EX4_LAMBDA, 0, f4(EX4_LAMBDA)))
    c.append(grad(EX4_LAMBDA, 0, r"$\lambda$", "north"))
    c.append(noeud(1.0, 0.5, r"$A(\lambda)$", "center", coul="otGreenDark"))
    c.append(noeud(4.4, 0.62, r"$\mathcal{C}_f$", "south west"))
    c += legende([(r"$A(\lambda)$ : aire du domaine entre $\mathcal{C}_f$ et l’axe, pour $0 \leqslant x \leqslant \lambda$", "otInk")])
    return figure(c)


def ex4_variations():
    c = [repere4()]
    c.append(courbe(f4, 0, 8.4, -0.4, 2.4, style="courbe, -{Stealth[length=2.6mm]}"))
    c.append(r"  \pnt[otRed]{0}{2}")
    c.append(noeud(0.2, 2.1, r"$(0\,;2)$", "south west", coul="otRed"))
    c += legende([(r"$f'(x) = -(x + 1)\,\mathrm{e}^{-x} < 0$ : $f$ décroît de $2$ vers $0$", "otRed")])
    return figure(c)


def ex4_primitive():
    haut = [repere4(h=2.6, y0=-0.3, y1=2.3, yt=(1, 2))]
    haut.append(courbe(f4, 0, 8.4, -0.3, 2.3, style="courbe, -{Stealth[length=2.6mm]}"))
    haut.append(noeud(1.3, 1.05, r"$\mathcal{C}_f$", "south west"))
    bas = [repere4(h=3.2, y0=-3.3, y1=0.3, yt=(-3, -2, -1), autres=", xticklabels={}")]
    bas.append(courbe(F4, 0, 8.4, -3.3, 0.3, style="courbe2, -{Stealth[length=2.6mm]}"))
    for v in (2, 4, 6, 8):
        bas.append(grad(v, 0, f"${v}$", "south"))
    bas.append(r"  \pnt[otRed]{0}{-3}")
    bas.append(noeud(2.1, -1.2, r"$\mathcal{C}_F$", "north west", coul="otGreenDark"))
    bas += legende([(r"$F(x) = -(x + 3)\,\mathrm{e}^{-x}$ : $F' = f$ et $F(0) = -3$", "otGreenDark")])
    return deux_panneaux(haut, bas, ecart=1.3)


def ex4_aire():
    c = [axe(0, 10.5, -0.3, 3.6, [2, 4, 6, 8, 10], [1, 2, 3], w=6.4, h=4.0)]
    c.append(horiz(3, 0, 10.5))
    c.append(courbe(A4, 0, 10.5, -0.3, 3.6, style="courbe, -{Stealth[length=2.6mm]}"))
    c.append(noeud(10.7, 3, r"$y = 3$", "west", coul="otRed"))
    c.append(noeud(1.6, 1.3, r"$y = A(\lambda)$", "west"))
    c += legende([(r"$A(\lambda) = 3 - (\lambda + 3)\,\mathrm{e}^{-\lambda}$ tend vers $3$", "otRed")])
    return figure(c)


def ex4_seuil():
    c = [axe(4.4, 9.6, 0, 0.062, [5, 6, 7, 8, 9], [0.02, 0.04], w=6.2, h=4.0,
             autres=", scaled y ticks=false, yticklabel style={/pgf/number format/fixed, /pgf/number format/precision=2}")]
    s = float(EX4_SEUIL[0])
    c.append(horiz(s, 4.4, 9.6, "seuil"))
    for n in (5, 6, 7, 8, 9):
        v = r4n(n)
        coul = "otGreen" if v <= s else "otNavy!55"
        c.append(rf"  \fill[{coul}] (axis cs:{n - 0.22},0) rectangle (axis cs:{n + 0.22},{r4(v)});")
    c.append(noeud(9.7, s, r"$0{,}01$", "west", coul="otOrange!80!black"))
    c += legende([(r"barres : $(n + 3)\,\mathrm{e}^{-n}$ ; sous $0{,}01$ à partir de $n = 7$", "otInk")], decale=18)
    return figure(c)


def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Intégrales et primitives};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Terminale};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Primitives", "Aires et valeur moyenne", "Intégration par parties", "Sujet type bac"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petite aire sous une courbe en cloche
    x0, x1, y0 = 6.1, 8.6, 0.6
    fn = lambda u: y0 + 2.1 * exp(-((u - 7.35) / 0.62) ** 2)  # noqa: E731
    xs = [x0 + (x1 - x0) * i / 60 for i in range(61)]
    a, b = 6.75, 7.95
    xa = [a + (b - a) * i / 40 for i in range(41)]
    t.append(r"\fill[otGreen, fill opacity=0.35] " + " -- ".join(f"({u:.3f},{fn(u):.3f})" for u in xa) + f" -- ({b},{y0}) -- ({a},{y0}) -- cycle;")
    t.append(rf"\draw[otMuted, line width=0.8pt] ({x0},{y0}) -- ({x1},{y0});")
    t.append(r"\draw[otNavy, line width=1.6pt] " + " -- ".join(f"({u:.3f},{fn(u):.3f})" for u in xs) + ";")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "tableau-des-primitives-usuelles": ex1_enonce(),
    "fonction-4x3-moins-6x-plus-1-et-sa-primitive": ex1_primitive(),
    "primitives-de-2x-sur-x2-plus-1-et-de-cos-x-exp-sin-x": ex1_formes(),
    "primitives-de-6x2-moins-2-et-celle-qui-passe-par-1-5": ex1_famille(),
    "integrales-de-2x-moins-1-et-de-3-sur-x-aires": ex1_integrales(),
    "parabole-moins-x2-plus-4x-et-droite-y-egal-x": ex2_enonce(),
    "aire-sous-la-parabole-entre-0-et-4": ex2_aire(),
    "aire-entre-la-parabole-et-la-droite-y-egal-x": ex2_entre(),
    "valeur-moyenne-8-sur-3-rectangle-de-meme-aire": ex2_moyenne(),
    "integrale-et-aire-quand-la-fonction-change-de-signe": ex2_signe(),
    "formule-de-l-integration-par-parties": ex3_enonce(),
    "integrale-de-2x-plus-1-exp-x-entre-0-et-1": ex3_exp(),
    "integrale-de-x2-ln-x-entre-1-et-e": ex3_ln(),
    "i0-plus-i1-egal-1-aire-du-carre-unite": ex3_somme(),
    "suite-d-integrales-xn-sur-1-plus-x-tend-vers-0": ex3_suite(),
    "aire-a-lambda-sous-la-courbe-de-x-plus-2-exp-moins-x": ex4_enonce(),
    "variations-de-x-plus-2-exp-moins-x-decroissante": ex4_variations(),
    "primitive-moins-x-plus-3-exp-moins-x": ex4_primitive(),
    "aire-a-lambda-tend-vers-3": ex4_aire(),
    "seuil-n-plus-3-exp-moins-n-sous-0-01-a-partir-de-7": ex4_seuil(),
    "carte-exercices-integrales-terminale": carte(),
}
