# -*- coding: utf-8 -*-
r"""Figures du quiz « Algorithmes du programme de Première » (mathématiques Première, notion 163).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles du cours (../../figures/figures.py : repère otSuite, arbre pondéré) + étiquettes du quiz. Toutes les valeurs
sont calculées ici en exécutant les mêmes boucles que les programmes des questions (relues par verif_quiz.py via
POINTS). Énoncés sans réponse et sans vert ; corrigés en vert ; explications sous la figure ; aucun texte sur un trait.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig163_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,inner sep=1.2pt},
  cel/.style={draw=otNavy!70,line width=0.7pt,minimum height=0.62cm,inner sep=0pt,
    font=\otRegular\fontsize{10}{12}\selectfont,text=otInk},
  celV/.style={cel,draw=otGreenDark,line width=1.1pt,text=otGreenDark},
  celG/.style={cel,draw=otMuted!60,text=otMuted,dash pattern=on 2pt off 1.5pt},
  pointille/.style={otMuted,line width=0.6pt,dash pattern=on 2.5pt off 2pt},
  seuilO/.style={otOrange!85!black,line width=0.9pt,dash pattern=on 5pt off 3pt},
  crb/.style={otNavy,line width=1.1pt},
  tgV/.style={otGreenDark,line width=1.05pt},
  secO/.style={otOrange!85!black,line width=1.05pt},
  fl/.style={otNavy!70,line width=0.7pt,-{Stealth[length=2mm]}},
  num/.style={circle,draw=otOrange!85!black,fill=white,line width=0.7pt,inner sep=1.1pt,
    font=\otMedium\fontsize{8.5}{9}\selectfont,text=otOrange!85!black},
  zone/.style={fill=otGreen!20},
  bord/.style={otNavy,line width=1pt},
}
\newcommand{\numo}[1]{\tikz[baseline=(s.base)]\node[num](s){#1};}
"""
FIGURES = {}
POINTS = {}


def f(v):
    s = f"{v:.5f}"
    return "0.00000" if s == "-0.00000" else s


def tex(v, nd=4):
    """Écriture française : 0.35 → 0{,}35 ; -4 → -4."""
    s = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def notes_ax(lignes, pas=0.55, dy=0.2, ax="ax"):
    """Lignes d'explication sous l'axe pgfplots nommé ax."""
    return "".join(f"\\node[{st},anchor=north west,align=left] at ([yshift={-dy - pas * i:.2f}cm]{ax}.outer south west) {{{t}}};\n"
                   for i, (t, st) in enumerate(lignes))


def notes(x, y, lignes, pas=0.55):
    return "".join(f"\\node[{st},anchor=north west,align=left,yshift={-pas * i:.2f}cm] at ({f(x)},{f(y)}) {{{t}}};\n"
                   for i, (t, st) in enumerate(lignes))


def tikz(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}"


def axe(opts, corps, notes_txt=None):
    s = f"\\begin{{axis}}[otSuite, name=ax, {opts}]\n{corps}\\end{{axis}}\n"
    if notes_txt:
        s += notes_ax(notes_txt)
    return tikz(s)


def pt(x, y, col="otNavy", r=2.1):
    return f"\\fill[{col}] (axis cs:{f(x)},{f(y)}) circle ({r}pt);\n"


def ligne(points, style):
    return f"\\draw[{style}] " + " -- ".join(f"(axis cs:{f(x)},{f(y)})" for x, y in points) + ";\n"


# ====================================================================== quiz 1 : outils et suites
def a1_corrige():
    w = 0.9
    s = "".join(f"\\node[celV, minimum width={w}cm] at ({f(w / 2 + w * i)},0) {{${k}$}};\n" for i, k in enumerate(range(3, 9)))
    x9 = 6 * w + 0.5 + w / 2
    s += f"\\node[celG, minimum width={w}cm] at ({f(x9)},0) {{$9$}};\n"
    s += f"\\node[legG, anchor=south] at ({f(3 * w)},0.45) {{valeurs prises par $k$}};\n"
    s += (f"\\draw[decorate, decoration={{brace, mirror, amplitude=5pt}}, otGreenDark, line width=0.8pt] "
          f"(0.05,-0.42) -- ({f(6 * w - 0.05)},-0.42);\n")
    s += f"\\node[legV, anchor=north] at ({f(3 * w)},-0.66) {{$6$ tours ; au dernier tour, $k = 8$}};\n"
    s += f"\\node[legO, anchor=north] at ({f(x9)},-0.42) {{$9$ exclu}};\n"
    POINTS["a1"] = list(range(3, 9))
    return tikz(s)


def terme_a3(n):
    u = 1
    for _ in range(n):
        u = 3 * u + 2
    return u


def a3_corrige():
    w, g = 0.9, 0.62
    vals = [terme_a3(n) for n in range(5)]
    s = ""
    for i, v in enumerate(vals):
        x = i * (w + g)
        st = "celV" if i == 4 else "cel"
        s += f"\\node[{st}, minimum width={w}cm] at ({f(x)},0) {{${v}$}};\n"
        s += f"\\node[legG, anchor=south] at ({f(x)},0.4) {{$u_{i}$}};\n"
        if i < 4:
            a, b = x + w / 2 + 0.08, x + w + g - w / 2 - 0.08
            s += f"\\draw[fl] ({f(a)},0) -- ({f(b)},0);\n"
    s += notes(-0.45, -0.6, [(r"chaque flèche : $\times 3 + 2$ (un tour de boucle)", "legG"),
                             (r"\texttt{terme(4)} : $4$ tours, donc $u_4 = 161$", "legV")])
    POINTS["a3"] = vals
    return tikz(s)


def a4_corrige():
    w = 0.74
    vals = [1 + 3 * k for k in range(11)]
    s = ""
    for i, v in enumerate(vals):
        x = w / 2 + w * i
        s += f"\\node[cel, minimum width={w}cm] at ({f(x)},0) {{${v}$}};\n"
        s += f"\\node[legG, petit, anchor=north] at ({f(x)},-0.36) {{$u_{{{i}}}$}};\n"
    s += (f"\\draw[decorate, decoration={{brace, amplitude=5pt}}, otGreenDark, line width=0.8pt] "
          f"(0.04,0.42) -- ({f(11 * w - 0.04)},0.42);\n")
    s += f"\\node[legV, anchor=south] at ({f(5.5 * w)},0.66) {{$11$ termes, de $u_0$ à $u_{{10}}$ : $11$ tours, donc \\texttt{{range(11)}}}};\n"
    s += notes(-0.05, -0.85, [(r"$S = 1 + 4 + 7 + \dots + 31 = 176$", "legV")])
    POINTS["a4"] = {"termes": vals, "somme": sum(vals)}
    return tikz(s)


def seuil_a5(A, maxi=1000):
    n, u = 0, 0
    while u <= A and n < maxi:
        u = 0.6 * u + 4
        n += 1
    return n if u > A else None


def a5_corrige():
    u = [10 - 10 * 0.6 ** n for n in range(8)]
    corps = (f"\\draw[seuilO] (axis cs:-0.4,12) -- (axis cs:7.6,12);\n"
             f"\\node[legO, anchor=south east] at (axis cs:7.6,12.2) {{seuil $12$ : jamais dépassé}};\n"
             f"\\draw[otGreenDark, line width=0.9pt, dash pattern=on 4pt off 2.5pt] (axis cs:-0.4,10) -- (axis cs:7.6,10);\n"
             f"\\node[legV, anchor=south west] at (axis cs:0.2,10.2) {{$u_n < 10$ pour tout $n$}};\n"
             f"\\draw[seuilO] (axis cs:-0.4,9) -- (axis cs:7.6,9);\n"
             f"\\node[legO, anchor=north east] at (axis cs:7.6,8.75) {{seuil $9$}};\n")
    corps += "".join(pt(n, v, "otGreenDark", 2.7) if n == 5 else pt(n, v) for n, v in enumerate(u))
    POINTS["a5"] = {"u5": u[5], "u4": u[4], "seuil9": seuil_a5(9), "seuil10": seuil_a5(10), "seuil12": seuil_a5(12)}
    return axe("width=6.6cm, height=5.4cm, xmin=-0.4, xmax=7.8, ymin=0, ymax=13.4, grid=none, "
               "xtick={0,1,...,7}, ytick={0,2,...,12}, xlabel={$n$}, ylabel={$u_n$}", corps,
               [(r"en vert : $u_5 \approx 9{,}22 > 9$, donc \texttt{seuil(9)} renvoie $5$", "legV"),
                (r"$u_n = 10 - 10 \times 0{,}6^n < 10$ : boucle infinie dès que $A \geqslant 10$", "legV")])


# ====================================================================== quiz 2 : fonctions, sécantes, Newton, Euler
def fb1(x):
    return 2 * x * x - 3 * x - 4


def b1_corrige():
    corps = (f"\\addplot[crb, domain=-2.1:3.15, samples=120] {{2*x^2-3*x-4}};\n"
             f"\\sol{{2}}{{3}}\n"
             f"\\draw[otNavy!45, line width=3pt] (axis cs:-1,0) -- (axis cs:0,0);\n")
    for x in range(-2, 4):
        corps += pt(x, fb1(x), "otGreenDark" if x in (2, 3) else "otNavy", 2.5 if x in (2, 3) else 2.1)
    corps += f"\\node[legN, anchor=west] at (axis cs:-1.75,10.6) {{$y = f(x)$}};\n"
    POINTS["b1"] = {x: fb1(x) for x in range(-2, 4)}
    return tikz(f"\\begin{{axis}}[otWeb, name=ax, width=6.4cm, height=5.2cm, xmin=-2.6, xmax=3.6, ymin=-6.2, ymax=11.8, "
                f"grid=none, xtick={{-2,-1,1,2,3}}, ytick={{4,8}}]\n{corps}\\end{{axis}}\n"
                + notes_ax([(r"$f(2) = -2 < 0$ et $f(3) = 5 > 0$ : une solution entre $2$ et $3$", "legV"),
                            (r"(autre changement de signe entre $-1$ et $0$)", "legG")]))


def balayage_b2(a, pas):
    x = a
    while (x + pas) ** 2 - 7 < 0:
        x = x + pas
    return round(x, 6), round(x + pas, 6)


def b2_corrige():
    corps = (f"\\draw[otMuted, line width=0.6pt] (axis cs:1.95,0) -- (axis cs:3.05,0);\n"
             f"\\addplot[crb, domain=1.95:3.05, samples=80] {{x^2-7}};\n"
             f"\\draw[otGreenDark, line width=3pt] (axis cs:2.6,0) -- (axis cs:2.7,0);\n")
    for k in range(8):
        x = 2 + k / 10
        corps += pt(x, x * x - 7, "otGreenDark" if k == 7 else "otNavy", 2.5 if k >= 6 else 1.9)
    corps += (f"\\node[legV, anchor=south east] at (axis cs:2.68,0.36) {{$f(2{{,}}7) = 0{{,}}29 > 0$}};\n"
              f"\\node[legN, anchor=north west] at (axis cs:2.63,-0.3) {{$f(2{{,}}6) = -0{{,}}24 < 0$}};\n")
    POINTS["b2"] = {"pas01": balayage_b2(2, 0.1), "pas001": balayage_b2(2, 0.01)}
    return axe("width=6.6cm, height=4.6cm, xmin=1.95, xmax=3.05, ymin=-3.2, ymax=2.5, grid=none, "
               "xtick={2,2.1,...,3}, xticklabels={$2$,,,,,$2{,}5$,,,,,$3$}, ytick={-3,-2,-1,0,1,2}, "
               "xlabel={$x$}, ylabel={$f(x)$}", corps,
               [(r"pas de $0{,}1$ : $f(2{,}6) < 0 \leqslant f(2{,}7)$, la boucle s'arrête à $x = 2{,}6$", "legV"),
                (r"pas de $0{,}01$ : encadrement $[2{,}64\,;2{,}65]$, et $\sqrt{7} \approx 2{,}6458$", "legV")])


def b3_corrige():
    h = 1
    yM = (2 + h) ** 2 + 3 * (2 + h)
    corps = (f"\\addplot[crb, domain=1.55:3.04, samples=80] {{x^2+3*x}};\n"
             f"\\addplot[tgV, dash pattern=on 4pt off 2.5pt, domain=1.62:3.16] {{7*x-4}};\n"
             f"\\addplot[secO, domain=1.66:3.14] {{{7 + h}*(x-2)+10}};\n"
             f"\\draw[otMuted, line width=0.7pt] (axis cs:2,10) -- (axis cs:3,10) -- (axis cs:3,{yM});\n"
             + pt(2, 10) + pt(3, yM, "otOrange!85!black") +
             f"\\node[legN, anchor=south east] at (axis cs:1.95,10.35) {{$A$}};\n"
             f"\\node[legO, anchor=south east] at (axis cs:2.95,{yM + 0.35}) {{$M$}};\n"
             f"\\node[leg, anchor=north] at (axis cs:2.5,9.75) {{$h$}};\n"
             f"\\node[leg, anchor=west] at (axis cs:3.04,13.4) {{$f(2 + h) - f(2)$}};\n"
             f"\\node[legO, anchor=west] at (axis cs:3.17,19.3) {{sécante : pente $7 + h$}};\n"
             f"\\node[legV, anchor=west] at (axis cs:3.19,17.1) {{tangente : pente $7$}};\n")
    POINTS["b3"] = {"pente": ((2.01 ** 2 + 3 * 2.01) - 10) / 0.01}
    return axe("width=4.2cm, height=5.6cm, xmin=1.5, xmax=3.3, ymin=5, ymax=20.5, grid=none, "
               "xtick={2,3}, ytick={10,15,20}, xlabel={$x$}, ylabel={$y$}", corps,
               [(r"$f(x) = x^2 + 3x$ ; pas $h = 1$ ici, pour la lecture", "legG"),
                (r"avec $h = 0{,}01$ : pente $7{,}01$, proche de $f'(2) = 7$", "legV")])


def b4_corrige():
    x1 = 3 - 4 / 6
    y1 = x1 * x1 - 5
    corps = (f"\\addplot[crb, domain=1.9:3.22, samples=80] {{x^2-5}};\n"
             f"\\addplot[tgV, domain={f(x1)}:3.13] {{6*x-14}};\n"
             f"\\draw[pointille] (axis cs:3,0) -- (axis cs:3,4);\n"
             f"\\draw[pointille] (axis cs:{f(x1)},0) -- (axis cs:{f(x1)},{f(y1)});\n"
             + pt(3, 4) + pt(x1, 0, "otGreenDark", 2.5) + pt(x1, y1) +
             f"\\node[legN, anchor=south east] at (axis cs:2.95,4.15) {{$M_0$}};\n"
             f"\\node[num, anchor=west] at (axis cs:3.08,4) {{1}};\n"
             f"\\node[num, anchor=north west] at (axis cs:2.74,1.95) {{2}};\n"
             f"\\node[legG, anchor=north] at (axis cs:3,-0.12) {{$x_0 = 3$}};\n"
             f"\\node[legV, anchor=north] at (axis cs:{f(x1)},-0.12) {{$x_1$}};\n"
             f"\\node[num, anchor=north] at (axis cs:{f(x1)},-0.72) {{3}};\n"
             f"\\node[num, anchor=south east] at (axis cs:{f(x1 - 0.025)},{f(y1 + 0.16)}) {{4}};\n")
    POINTS["b4"] = {"x1": x1}
    return tikz(f"\\begin{{axis}}[otWeb, name=ax, width=6.6cm, height=5.6cm, xmin=1.9, xmax=3.35, ymin=-1.6, ymax=5.4, "
                f"axis y line=none, xtick=\\empty, ytick=\\empty, ylabel={{}}]\n{corps}\\end{{axis}}\n"
                + notes_ax([(r"\numo{1} $M_0(3\,;4)$ ; \numo{2} tangente $y = 6x - 14$ (pente $f'(3) = 6$)", "legG"),
                            (r"\numo{3} $x_1 = 3 - \frac{4}{6} = \frac{7}{3}$ ; \numo{4} on recommence depuis $M_1$", "legG")], pas=0.62))


def euler(h, n):
    x, y, pts = 0.0, 1.0, [(0.0, 1.0)]
    for _ in range(n):
        x = x + h
        y = y + h * y
        pts.append((x, y))
    return pts


def b5_corrige():
    p = euler(0.2, 5)
    corps = (f"\\addplot[crb, domain=0:1, samples=80] {{exp(x)}};\n" + ligne(p, "euler")
             + "".join(pt(x, y, "otGreenDark") for x, y in p) + pt(1, math.e)
             + f"\\node[legN, anchor=south west] at (axis cs:1.03,{f(math.e)}) {{$e \\approx 2{{,}}718$}};\n"
             + f"\\node[legV, anchor=north west] at (axis cs:1.03,{f(p[-1][1])}) {{$y_5 = 1{{,}}2^5 \\approx 2{{,}}488$}};\n")
    POINTS["b5"] = [y for _, y in p]
    return axe("width=5.4cm, height=4.8cm, xmin=-0.05, xmax=1.12, ymin=0.8, ymax=3.1, grid=none, "
               "xtick={0.2,0.4,...,1}, xticklabels={$0{,}2$,$0{,}4$,$0{,}6$,$0{,}8$,$1$}, ytick={1,1.5,2,2.5,3}, "
               "yticklabels={$1$,$1{,}5$,$2$,$2{,}5$,$3$}, xlabel={$x$}, ylabel={$y$}", corps,
               [(r"en vert : Euler au pas $0{,}2$, sous la courbe de $\exp$", "legV"),
                (r"$y_5 \approx 2{,}488 < e$ ; au pas $0{,}1$ : $1{,}1^{10} \approx 2{,}594$, plus proche", "legV")])


# ====================================================================== quiz 3 : Archimède et simulations
def c1_corrige():
    w = 0.62
    s = "".join(f"\\node[celV, minimum width={w}cm] at ({f(w / 2 + w * k)},0) {{${k}$}};\n" for k in range(10))
    s += f"\\node[legV, anchor=south] at ({f(5 * w)},0.42) {{\\texttt{{randint(0, 9)}} : $10$ valeurs, $0$ et $9$ inclus}};\n"
    s += "".join(f"\\node[cel, draw=otMuted!70, text=otMuted, minimum width={w}cm] at ({f(w / 2 + w * k)},-1.45) {{${k}$}};\n"
                 for k in range(9))
    s += f"\\node[legG, anchor=south] at ({f(5 * w)},-1.03) {{à comparer : \\texttt{{range(0, 9)}} donne $9$ valeurs, $9$ exclu}};\n"
    POINTS["c1"] = len(range(0, 10))
    return tikz(s)


R_C2 = 2.6


def c2_fig(cor):
    R = R_C2
    pol = lambda n, dep: " -- ".join(f"({f(R * math.cos(math.radians(dep + 360 * k / n)))},{f(R * math.sin(math.radians(dep + 360 * k / n)))})"
                                     for k in range(n)) + " -- cycle"
    A, B = (R, 0), (0, R)
    C = (R * math.cos(math.radians(45)), R * math.sin(math.radians(45)))
    I = (R / 2, R / 2)
    m8 = (R * math.cos(math.radians(22.5)) * math.cos(math.radians(22.5)), R * math.cos(math.radians(22.5)) * math.sin(math.radians(22.5)))
    lab8 = ((R + 0.55) * math.cos(math.radians(22.5)), (R + 0.55) * math.sin(math.radians(22.5)))
    s = (f"\\draw[otNavy!45, line width=0.8pt] (0,0) circle ({R}cm);\n"
         f"\\draw[otOrange!85!black, line width=0.9pt, dash pattern=on 4pt off 2pt] {pol(8, 0)};\n"
         f"\\draw[geoTrait] {pol(4, 0)};\n"
         f"\\draw[otMuted, line width=0.6pt] (0,0) -- ({-R},0);\n"
         f"\\node[legG, anchor=south] at ({f(-R / 2)},0.05) {{$1$}};\n"
         f"\\node[legN, anchor=north west] at ({f(-R / 2 + 0.12)},{f(R / 2 - 0.12)}) {{$c_4 = \\sqrt{{2}}$}};\n"
         f"\\draw[otOrange!85!black, line width=0.5pt] ({f(m8[0])},{f(m8[1])}) -- ({f(lab8[0] - 0.08)},{f(lab8[1] - 0.03)});\n")
    if cor:
        s += (f"\\draw[otNavy, line width=0.7pt] (0,0) -- ({f(A[0])},0);\n"
              f"\\draw[pointille] (0,0) -- ({f(C[0])},{f(C[1])});\n"
              f"\\draw[otGreenDark, line width=1.8pt] ({f(A[0])},{f(A[1])}) -- ({f(C[0])},{f(C[1])});\n"
              f"\\coordinate (O) at (0,0); \\coordinate (I) at ({f(I[0])},{f(I[1])}); \\coordinate (A) at ({f(A[0])},0);\n"
              f"\\angledroit[0.18]{{O}}{{I}}{{A}}\n"
              f"\\foreach \\p in {{(0,0),({f(A[0])},0),(0,{f(R)}),({f(I[0])},{f(I[1])}),({f(C[0])},{f(C[1])})}} \\fill[otNavy] \\p circle (1.8pt);\n"
              f"\\node[legN, anchor=north east] at (-0.05,-0.05) {{$O$}};\n"
              f"\\node[legN, anchor=north west] at ({f(A[0] + 0.05)},-0.05) {{$A$}};\n"
              f"\\node[legN, anchor=south east] at (-0.05,{f(R + 0.05)}) {{$B$}};\n"
              f"\\node[legN, anchor=south] at ({f(I[0])},{f(I[1] + 0.08)}) {{$I$}};\n"
              f"\\node[legN, anchor=south west] at ({f(C[0] + 0.03)},{f(C[1] + 0.03)}) {{$C$}};\n"
              f"\\node[legV, anchor=south west] at ({f(lab8[0])},{f(lab8[1])}) {{$c_8 = AC$}};\n")
        s += notes(-R - 0.3, -R - 0.25, [(r"$c_8 = \sqrt{2 - \sqrt{4 - c_4^2}} = \sqrt{2 - \sqrt{2}} \approx 0{,}7654$", "legV"),
                                         (r"$p_8 = \dfrac{8 \times c_8}{2} \approx 3{,}06 < \pi$", "legV")], pas=0.85)
    else:
        s += (f"\\fill[otNavy] (0,0) circle (1.8pt);\n"
              f"\\node[legN, anchor=north east] at (-0.05,-0.05) {{$O$}};\n"
              f"\\node[legO, anchor=south west] at ({f(lab8[0])},{f(lab8[1])}) {{$c_8$}};\n")
        s += notes(-R - 0.3, -R - 0.25, [(r"cercle de rayon $1$ ; carré inscrit (en bleu)", "legG"),
                                         (r"octogone régulier inscrit (en orange)", "legG")])
    c8 = math.sqrt(2 - math.sqrt(4 - 2))
    POINTS["c2"] = {"c8": c8, "p8": 8 * c8 / 2}
    return tikz(s)


def c3_corrige():
    w = 0.72
    s = ""
    for i in range(4):
        s += f"\\node[legG, anchor=south] at ({f(w * i + w / 2)},{f(4 * w + 0.05)}) {{${i + 1}$}};\n"
        s += f"\\node[legG, anchor=east] at (-0.06,{f(w * (3 - i) + w / 2)}) {{${i + 1}$}};\n"
        for j in range(4):
            x0, y0 = w * j, w * (3 - i)
            if i == j:
                s += f"\\fill[otGreen!28] ({f(x0)},{f(y0)}) rectangle ({f(x0 + w)},{f(y0 + w)});\n"
            s += f"\\draw[otNavy!60, line width=0.6pt] ({f(x0)},{f(y0)}) rectangle ({f(x0 + w)},{f(y0 + w)});\n"
    s += f"\\node[legN, anchor=south] at ({f(2 * w)},{f(4 * w + 0.45)}) {{$d_2$}};\n"
    s += f"\\node[legN, anchor=east] at (-0.45,{f(2 * w)}) {{$d_1$}};\n"
    s += notes(4 * w + 0.45, 3.2 * w, [(r"$16$ issues équiprobables", "legG"),
                                       (r"$d_1 = d_2$ : $4$ cases (en vert)", "legV"),
                                       (r"$P = \frac{4}{16} = 0{,}25$", "legV")])
    POINTS["c3"] = {"favorables": sum(1 for a in range(1, 5) for b in range(1, 5) if a == b), "total": 16}
    return tikz(s)


C4 = [(r"x + y <= 1", "triangle", 0.5), (r"y <= x / 2", "demi", 0.25), (r"x <= 0.4", "bande", 0.4),
      (r"x**2 + y**2 <= 0.25", "quart", math.pi / 16)]


def c4_corrige():
    c = 2.2
    s = ""
    for k, (cond, z, aire) in enumerate(C4):
        ox, oy = (k % 2) * (c + 1.6), -(k // 2) * (c + 1.55)
        sh = f"shift={{({f(ox)},{f(oy)})}}"
        if z == "triangle":
            s += f"\\fill[zone, {sh}] (0,0) -- ({c},0) -- (0,{c}) -- cycle;\n\\draw[bord, {sh}] ({c},0) -- (0,{c});\n"
        elif z == "demi":
            s += f"\\fill[zone, {sh}] (0,0) -- ({c},0) -- ({c},{f(c / 2)}) -- cycle;\n\\draw[bord, {sh}] (0,0) -- ({c},{f(c / 2)});\n"
        elif z == "bande":
            s += f"\\fill[zone, {sh}] (0,0) rectangle ({f(0.4 * c)},{c});\n\\draw[bord, {sh}] ({f(0.4 * c)},0) -- ({f(0.4 * c)},{c});\n"
        else:
            s += (f"\\fill[zone, {sh}] (0,0) -- ({f(c / 2)},0) arc[start angle=0, end angle=90, radius={f(c / 2)}] -- cycle;\n"
                  f"\\draw[bord, {sh}] ({f(c / 2)},0) arc[start angle=0, end angle=90, radius={f(c / 2)}];\n")
        s += f"\\draw[otMuted, line width=0.6pt, {sh}] (0,0) rectangle ({c},{c});\n"
        s += f"\\node[leg, anchor=south, {sh}] at ({f(c / 2)},{f(c + 0.06)}) {{\\texttt{{{cond}}}}};\n"
        val = r"$\frac{\pi}{16} \approx 0{,}2$" if z == "quart" else f"${tex(aire)}$"
        s += f"\\node[legV, anchor=north, {sh}] at ({f(c / 2)},-0.08) {{aire {val}}};\n"
    POINTS["c4"] = [a for _, _, a in C4]
    return tikz(s)


def c5_corrige():
    t = _c.arbre([
        _c.N("B", "0{,}7", _c.N("R", "0{,}2", droite=r"$0{,}7 \times 0{,}2 = 0{,}14$"), _c.N(r"\overline{R}", "0{,}8")),
        _c.N("V", "0{,}3", _c.N("R", "0{,}5", droite=r"$0{,}3 \times 0{,}5 = 0{,}15$"), _c.N(r"\overline{R}", "0{,}5")),
    ], L=2.3, dy=0.95, couleur_poids="poids", couleur_droite="issueV")
    fin = notes(-0.2, -3.25, [(r"$B$ : bus, $V$ : vélo, $R$ : en retard", "legG"),
                              (r"$P(R) = 0{,}14 + 0{,}15 = 0{,}29$", "legV")])
    POINTS["c5"] = 0.7 * 0.2 + 0.3 * 0.5
    return t.replace(r"\end{tikzpicture}", fin + r"\end{tikzpicture}")


# ====================================================================== épreuve : temps de doublement
def ex_enonce():
    a = math.log(2)
    corps = (f"\\addplot[crb, domain=0:1.25, samples=80] {{exp(x)}};\n"
             f"\\draw[seuilO] (axis cs:0,2) -- (axis cs:1.33,2);\n"
             f"\\node[legO, anchor=south west] at (axis cs:0.02,2.06) {{masse doublée}};\n"
             f"\\draw[pointille] (axis cs:{f(a)},0) -- (axis cs:{f(a)},2);\n"
             + pt(0, 1) + f"\\draw[otNavy, fill=white, line width=0.9pt] (axis cs:{f(a)},2) circle (2.4pt);\n"
             f"\\node[legN, anchor=north west] at (axis cs:0.03,0.95) {{$f(0) = 1$}};\n"
             f"\\node[legN, anchor=north] at (axis cs:{f(a)},-0.12) {{$\\alpha$ ?}};\n"
             f"\\node[legN, anchor=west] at (axis cs:1.26,3.45) {{$y = e^t$}};\n")
    return axe("width=5.8cm, height=4.6cm, xmin=-0.05, xmax=1.38, ymin=0, ymax=3.7, grid=none, "
               "xtick={0.5,1}, xticklabels={$0{,}5$,$1$}, ytick={1,2,3}, xlabel={$t$ (h)}, ylabel={masse (g)}", corps)


def x1_corrige():
    t, h = 0.4, 0.5
    y = math.exp(t)
    yB = y + h * y
    corps = (f"\\addplot[crb, domain=0.05:1.12, samples=80] {{exp(x)}};\n"
             f"\\addplot[tgV, domain={t - 0.25}:{t + h + 0.12}] {{{f(y)}*(x-{t})+{f(y)}}};\n"
             f"\\draw[otMuted, line width=0.7pt] (axis cs:{t},{f(y)}) -- (axis cs:{t + h},{f(y)}) -- (axis cs:{t + h},{f(yB)});\n"
             f"\\draw[pointille] (axis cs:{t},0.75) -- (axis cs:{t},{f(y)});\n"
             f"\\draw[pointille] (axis cs:{t + h},0.75) -- (axis cs:{t + h},{f(y)});\n"
             + pt(t, y) + pt(t + h, yB, "otGreenDark", 2.6) +
             f"\\node[legN, anchor=south east] at (axis cs:{t - 0.02},{f(y + 0.04)}) {{$A$}};\n"
             f"\\node[legV, anchor=north west] at (axis cs:{t + h + 0.02},{f(yB - 0.02)}) {{$B$}};\n"
             f"\\node[leg, anchor=north] at (axis cs:{t + h / 2},{f(y - 0.03)}) {{$h$}};\n"
             f"\\node[legV, anchor=west] at (axis cs:{t + h + 0.03},{f((y + yB) / 2 - 0.05)}) {{$h \\times y$}};\n"
             f"\\node[legN, anchor=west] at (axis cs:1.13,{f(math.exp(1.12))}) {{$y = e^t$}};\n")
    return axe(f"width=5.6cm, height=4.6cm, xmin=0, xmax=1.2, ymin=0.75, ymax=3.25, grid=none, "
               f"xtick={{{t},{t + h}}}, xticklabels={{$t$,$t + h$}}, ytick={{{f(y)},{f(yB)}}}, yticklabels={{$y$,$y + h y$}}, "
               f"xlabel={{}}, ylabel={{}}", corps,
               [(r"pente de la tangente en $A$ : $f'(t) = f(t) = y$", "legG"),
                (r"montée $h \times y$ ($h$ agrandi pour la lecture)", "legV")])


def x2_corrige():
    p = euler(0.1, 3)
    corps = (f"\\addplot[crb, domain=0:0.34, samples=60] {{exp(x)}};\n" + ligne(p, "euler")
             + "".join(pt(x, y, "otGreenDark") for x, y in p))
    for k, (x, y) in enumerate(p[1:], 1):
        corps += f"\\node[legV, anchor=north west] at (axis cs:{f(x + 0.004)},{f(y - 0.008)}) {{${tex(y)}$}};\n"
    corps += f"\\node[legN, anchor=south east] at (axis cs:0.33,{f(math.exp(0.33) + 0.01)}) {{$y = e^t$}};\n"
    POINTS["x2"] = [y for _, y in p]
    return axe("width=5.8cm, height=4.6cm, xmin=-0.02, xmax=0.38, ymin=0.95, ymax=1.45, grid=none, "
               "xtick={0,0.1,0.2,0.3}, xticklabels={$0$,$0{,}1$,$0{,}2$,$0{,}3$}, "
               "ytick={1,1.1,1.2,1.3,1.4}, yticklabels={$1$,$1{,}1$,$1{,}2$,$1{,}3$,$1{,}4$}, xlabel={$t$}, ylabel={$y$}", corps,
               [(r"à chaque pas : $y \leftarrow y + 0{,}1\,y = 1{,}1\,y$", "legV"),
                (r"$y_3 = 1{,}1^3 = 1{,}331$ (et $e^{0{,}3} \approx 1{,}350$)", "legV")])


def doublement(h):
    t, y, k = 0.0, 1.0, 0
    while y <= 2:
        t = t + h
        y = y + h * y
        k = k + 1
    return k


def x3_corrige():
    corps = (f"\\draw[seuilO] (axis cs:-0.4,2) -- (axis cs:9.4,2);\n"
             f"\\node[legO, anchor=south west] at (axis cs:0.1,2.04) {{seuil : $y > 2$}};\n")
    for k in range(9):
        corps += pt(k, 1.1 ** k, "otGreenDark" if k == 8 else "otNavy", 2.6 if k == 8 else 2.1)
    corps += (f"\\node[legV, anchor=south east] at (axis cs:7.85,{f(1.1 ** 8 + 0.03)}) {{$y_8 \\approx 2{{,}}14$}};\n"
              f"\\node[legN, anchor=north west] at (axis cs:7.1,{f(1.1 ** 7 - 0.03)}) {{$y_7 \\approx 1{{,}}95$}};\n")
    POINTS["x3"] = {"k": doublement(0.1), "k001": doublement(0.01)}
    return axe("width=6.4cm, height=4.4cm, xmin=-0.4, xmax=9.6, ymin=0.8, ymax=2.5, grid=none, "
               "xtick={0,1,...,8}, ytick={1,1.5,2}, yticklabels={$1$,$1{,}5$,$2$}, xlabel={$k$}, ylabel={$y_k$}", corps,
               [(r"$8$ tours : $y_7 \leqslant 2 < y_8$, donc \texttt{doublement(0.1)} renvoie $8$", "legV"),
                (r"modèle d'Euler : doublement à $t = 8 \times 0{,}1 = 0{,}8$ h", "legV")])


def x4_corrige():
    a = math.log(2)
    p = euler(0.1, 10)
    corps = (f"\\addplot[crb, domain=0:1.05, samples=80] {{exp(x)}};\n" + ligne(p, "euler")
             + "".join(pt(x, y, "otGreenDark", 1.7) for x, y in p) +
             f"\\draw[seuilO] (axis cs:0,2) -- (axis cs:1.1,2);\n"
             f"\\draw[pointille] (axis cs:{f(a)},0.8) -- (axis cs:{f(a)},2);\n"
             f"\\draw[otGreenDark, line width=0.7pt, dash pattern=on 2.5pt off 2pt] (axis cs:0.8,0.8) -- (axis cs:0.8,{f(p[8][1])});\n"
             f"\\node[legN, anchor=north] at (axis cs:{f(a)},0.76) {{$\\alpha$}};\n"
             f"\\node[legV, anchor=north] at (axis cs:0.8,0.76) {{$0{{,}}8$}};\n"
             f"\\node[legN, anchor=west] at (axis cs:1.06,{f(math.exp(1.05))}) {{$y = e^t$}};\n"
             f"\\node[legV, anchor=west] at (axis cs:1.03,{f(p[-1][1] - 0.08)}) {{Euler}};\n"
             f"\\node[legO, anchor=south west] at (axis cs:0.02,2.03) {{$2$ g}};\n")
    return axe("width=5.4cm, height=4.6cm, xmin=-0.03, xmax=1.12, ymin=0.8, ymax=3.0, grid=none, "
               "xtick={0.5,1}, xticklabels={$0{,}5$,$1$}, ytick={1,2,3}, xlabel={$t$}, ylabel={$y$}", corps,
               [(r"Euler reste sous la courbe : il atteint $2$ plus tard", "legV"),
                (r"doublement : $0{,}8$ h $> \alpha \approx 0{,}69$ h (surestimé)", "legV")])


def balayage_x5(a, pas):
    t, tours = a, 0
    while math.exp(t + pas) < 2:
        t = t + pas
        tours += 1
    return round(t, 6), round(t + pas, 6), tours


def x5_corrige():
    corps = (f"\\addplot[crb, domain=0.666:0.712, samples=40] {{exp(x)}};\n"
             f"\\draw[seuilO] (axis cs:0.665,2) -- (axis cs:0.715,2);\n"
             f"\\draw[otGreenDark, line width=3pt] (axis cs:0.69,1.93) -- (axis cs:0.70,1.93);\n")
    for t in (0.67, 0.68, 0.69, 0.70):
        corps += pt(t, math.exp(t), "otGreenDark" if t == 0.70 else "otNavy", 2.5)
    corps += (f"\\node[legN, anchor=north west] at (axis cs:0.6905,{f(math.exp(0.69) - 0.002)}) {{$e^{{0{{,}}69}} \\approx 1{{,}}994 < 2$}};\n"
              f"\\node[legV, anchor=south east] at (axis cs:0.6995,{f(math.exp(0.70) + 0.002)}) {{$e^{{0{{,}}7}} \\approx 2{{,}}014 > 2$}};\n"
              f"\\node[legO, anchor=south west] at (axis cs:0.6655,2.002) {{$y = 2$}};\n")
    POINTS["x5"] = {"pas01": balayage_x5(0, 0.1), "pas001": balayage_x5(0, 0.01), "pas0001": balayage_x5(0, 0.001)}
    return axe("width=6.4cm, height=4.6cm, xmin=0.665, xmax=0.715, ymin=1.93, ymax=2.06, grid=none, "
               "xtick={0.67,0.68,0.69,0.70,0.71}, xticklabels={$0{,}67$,$0{,}68$,$0{,}69$,$0{,}70$,$0{,}71$}, "
               "ytick={1.95,2,2.05}, yticklabels={$1{,}95$,$2$,$2{,}05$}, xlabel={$t$}, ylabel={$e^t$}", corps,
               [(r"boucle tant que $e^{t + 0{,}01} < 2$ : arrêt à $t = 0{,}69$", "legV"),
                (r"résultat $(0{,}69\,;0{,}7)$ : $0{,}69 < \alpha < 0{,}70$", "legV")])


def newton_x(t, n):
    for _ in range(n):
        t = t - (math.exp(t) - 2) / math.exp(t)
    return t


def x6_corrige():
    g1 = math.e - 2
    t1 = newton_x(1, 1)
    a = math.log(2)
    corps = (f"\\addplot[crb, domain=0.45:1.12, samples=80] {{exp(x)-2}};\n"
             f"\\addplot[tgV, domain={f(t1)}:1.09] {{{f(math.e)}*(x-1)+{f(g1)}}};\n"
             f"\\draw[pointille] (axis cs:1,0) -- (axis cs:1,{f(g1)});\n"
             + pt(1, g1) + pt(t1, 0, "otGreenDark", 2.5) +
             f"\\node[legN, anchor=south east] at (axis cs:0.98,{f(g1 + 0.04)}) {{$M_0$}};\n"
             f"\\node[legG, anchor=north] at (axis cs:1,-0.05) {{$t_0 = 1$}};\n"
             f"\\node[legV, anchor=north] at (axis cs:{f(t1)},-0.05) {{$t_1$}};\n"
             f"\\node[legN, anchor=south east] at (axis cs:{f(a - 0.006)},0.03) {{$\\alpha$}};\n"
             f"\\node[legN, anchor=west] at (axis cs:1.125,{f(math.exp(1.12) - 2)}) {{$y = e^t - 2$}};\n")
    POINTS["x6"] = {"t1": t1, "suite": [newton_x(1, n) for n in range(5)]}
    return tikz(f"\\begin{{axis}}[otWeb, name=ax, width=6cm, height=4.8cm, xmin=0.45, xmax=1.16, ymin=-0.5, ymax=1.2, "
                f"axis y line=none, xtick=\\empty, ytick=\\empty, ylabel={{}}]\n{corps}\\end{{axis}}\n"
                + notes_ax([(r"tangente en $M_0$ : pente $g'(1) = e^1 = e$", "legG"),
                            (r"$t_1 = 1 - \frac{e - 2}{e} = \frac{2}{e} \approx 0{,}736$", "legV")]))


# ====================================================================== tableau des figures
FIGURES["a1_corrige"] = a1_corrige()
FIGURES["a3_corrige"] = a3_corrige()
FIGURES["a4_corrige"] = a4_corrige()
FIGURES["a5_corrige"] = a5_corrige()
FIGURES["b1_corrige"] = b1_corrige()
FIGURES["b2_corrige"] = b2_corrige()
FIGURES["b3_corrige"] = b3_corrige()
FIGURES["b4_corrige"] = b4_corrige()
FIGURES["b5_corrige"] = b5_corrige()
FIGURES["c1_corrige"] = c1_corrige()
FIGURES["c2_enonce"], FIGURES["c2_corrige"] = c2_fig(False), c2_fig(True)
FIGURES["c3_corrige"] = c3_corrige()
FIGURES["c4_corrige"] = c4_corrige()
FIGURES["c5_corrige"] = c5_corrige()
FIGURES["ex_enonce"] = ex_enonce()
for _n in ("x1", "x2", "x3", "x4", "x5", "x6"):
    FIGURES[f"{_n}_corrige"] = globals()[f"{_n}_corrige"]()

for _n in FIGURES:
    if not _n.endswith("_corrige"):
        assert not any(m in FIGURES[_n] for m in ("otGreen", "legV", "celV", "euler", "tgV")), _n
# styles verts écrits en clair dans les corrigés (repérés par le contrôle commun : otGreenDark)
for _n in list(FIGURES):
    if _n.endswith("_corrige"):
        FIGURES[_n] = (FIGURES[_n].replace("[legV", "[leg,text=otGreenDark")
                       .replace("[celV", "[cel,draw=otGreenDark,line width=1.1pt,text=otGreenDark"))
