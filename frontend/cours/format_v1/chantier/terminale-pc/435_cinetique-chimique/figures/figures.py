# -*- coding: utf-8 -*-
"""Figures de la notion « Cinétique chimique » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Toutes les courbes sont calculées par cinetique_435.py, la même source que les énoncés et
que verif_435.py : ce que l'élève lit sur une figure est exactement ce que dit le texte.

Conventions : courbe mesurée ou modélisée en bleu marine ; constructions du cours en gris ;
dans les corrigés, ce que l'élève trace ou trouve est en vert (otGreenDark).
Polices agrandies pour le téléphone (figure affichée à la moitié de ses pixels).
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cinetique_435 import (CATA, COURS, DEMI, EX2, EX3, EX4, EX5, EX7, EX8, EX9, EX10, EX12, FACT,  # noqa: E402
                           LN2, PY_COURS, TAN, ordre1, produit_ordre1, vitesses_centrees)

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=left},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!85!black},
  et/.style={font=\fontsize{10}{12}\selectfont,inner sep=1.5pt},
}
"""

FIGURES = {}


# ====================================================================== outils
def coords(points, fx="{:.3f}", fy="{:.4f}"):
    return " ".join("(" + fx.format(x) + "," + fy.format(y) + ")" for x, y in points)


def nb(x, dec):
    return f"{x:.{dec}f}".replace(".", "{,}")


def axe(options, corps):
    return (r"\begin{axis}[otWeb, grid=both, minor grid style={otRule!45,line width=0.25pt}, "
            + r"yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
            + options + "]\n" + corps + "\\end{axis}\n")


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def serie(f, t0, t1, n=160):
    return [(t0 + (t1 - t0) * i / n, f(t0 + (t1 - t0) * i / n)) for i in range(n + 1)]


def courbe(points, style=r"otNavy,line width=1.3pt"):
    return f"\\addplot[{style}, smooth] coordinates {{{coords(points)}}};\n"


def points(pts, style=r"only marks, mark=*, mark size=1.8pt, otNavy"):
    return f"\\addplot[{style}] coordinates {{{coords(pts)}}};\n"


def segment(x0, y0, x1, y1, style):
    return f"\\draw[{style}] (axis cs:{x0:.4f},{y0:.4f}) -- (axis cs:{x1:.4f},{y1:.4f});\n"


def point(x, y, couleur="otGreenDark", r="2.2pt"):
    return f"\\fill[{couleur}] (axis cs:{x:.4f},{y:.4f}) circle ({r});\n"


def texte(x, y, contenu, style="leg", ancre="west"):
    return f"\\node[{style},anchor={ancre}] at (axis cs:{x},{y}) {{{contenu}}};\n"


GUIDE_V = r"otGreenDark,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"
GUIDE_G = r"otMuted,line width=0.6pt,dash pattern=on 2.5pt off 1.8pt"
TANG = r"otMuted,line width=0.9pt"
TANG_V = r"otGreenDark,line width=0.9pt"
COURBE = r"otNavy,line width=1.3pt"
COURBE_O = r"otOrange!85!black,line width=1.3pt"
COURBE_V = r"otGreen!70!black,line width=1.3pt"
COURBE_G = r"otMuted,line width=1.3pt"

XT_MIN = r"xlabel={$t$ (min)}"
YR = r"ylabel={$[\mathrm{R}]$ (mmol$\cdot$L$^{-1}$)}"
YP = r"ylabel={$[\mathrm{P}]$ (mmol$\cdot$L$^{-1}$)}"

# ====================================================================== cours
# Tangentes (k = 0,10 min-1) : à t = 0 et à t = 10 min.
fT = lambda t: ordre1(TAN["c0"], TAN["k"], t)  # noqa: E731
y10 = fT(10)
FIGURES["c_tangente"] = tikz(axe(
    r"width=6.6cm, height=5.2cm, xmin=0, xmax=31, ymin=0, ymax=11.5, xtick={0,5,...,30}, ytick={0,2,...,10}, "
    r"minor x tick num=4, minor y tick num=1, " + XT_MIN + ", " + YR,
    courbe(serie(fT, 0, 30))
    + segment(0, 10, 10, 0, TANG)
    # tangente en t = 10 : pente -k·[R](10), elle coupe l'axe des temps en t = 20
    + segment(4, y10 + TAN["k"] * y10 * 6, 20, 0, TANG)
    + point(0, 10, "otInk", "1.8pt") + point(10, y10, "otInk", "1.8pt")
    + texte(1.2, 10.3, r"tangente à $t = 0$", "legG")
    + texte(11.2, y10 + 0.9, r"tangente à $t = 10$ min", "legG")
    + texte(19.5, 7.2, r"$[\mathrm{R}]$ diminue de plus\\en plus lentement", "legN")))

# temps de demi-réaction
fD = lambda t: produit_ordre1(DEMI["cf"], DEMI["k"], t)  # noqa: E731
FIGURES["c_demi"] = tikz(axe(
    r"width=6.6cm, height=5.0cm, xmin=0, xmax=41, ymin=0, ymax=9.6, xtick={0,5,...,40}, ytick={0,2,...,8}, "
    r"minor x tick num=4, minor y tick num=1, " + XT_MIN + ", " + YP,
    courbe(serie(fD, 0, 40))
    + segment(0, 8, 40, 8, GUIDE_G)
    + segment(0, 4, DEMI["t12"], 4, GUIDE_V) + segment(DEMI["t12"], 4, DEMI["t12"], 0, GUIDE_V)
    + point(DEMI["t12"], 4)
    + texte(14, 8.55, r"palier : $[\mathrm{P}]_\mathrm{f}$", "legG")
    + texte(9, 3.3, r"$\dfrac{[\mathrm{P}]_\mathrm{f}}{2}$ atteint à $t = t_{1/2}$", "legV")
    + texte(DEMI["t12"] + 0.4, 0.55, r"$t_{1/2}$", "legV")))

# facteurs cinétiques : deux températures
f20 = lambda t: produit_ordre1(FACT["cf"], LN2 / FACT["t12_froid"], t)  # noqa: E731
f40 = lambda t: produit_ordre1(FACT["cf"], LN2 / FACT["t12_chaud"], t)  # noqa: E731
FIGURES["c_facteurs"] = tikz(axe(
    r"width=6.6cm, height=5.0cm, xmin=0, xmax=61, ymin=0, ymax=9.6, xtick={0,10,...,60}, ytick={0,2,...,8}, "
    r"minor x tick num=1, minor y tick num=1, " + XT_MIN + ", " + YP,
    courbe(serie(f40, 0, 60), COURBE_O) + courbe(serie(f20, 0, 60), COURBE)
    + segment(0, 8, 60, 8, GUIDE_G)
    + texte(7.5, 8.6, r"$40\ ^\circ$C : plus rapide", "legO")
    + texte(24, 4.6, r"$20\ ^\circ$C", "legN")
    + texte(40, 6.4, r"même état final", "legG")))

# catalyse
fsans = lambda t: produit_ordre1(CATA["cf"], LN2 / CATA["t12_sans"], t)  # noqa: E731
favec = lambda t: produit_ordre1(CATA["cf"], LN2 / CATA["t12_avec"], t)  # noqa: E731
FIGURES["c_catalyse"] = tikz(axe(
    r"width=6.6cm, height=5.0cm, xmin=0, xmax=61, ymin=0, ymax=7.4, xtick={0,10,...,60}, ytick={0,1,...,6}, "
    r"minor x tick num=1, " + XT_MIN + ", " + YP,
    courbe(serie(favec, 0, 60), COURBE_V) + courbe(serie(fsans, 0, 60), COURBE)
    + segment(0, 6, 60, 6, GUIDE_G)
    + texte(9, 6.6, r"avec catalyseur", "legV")
    + texte(34, 1.4, r"sans catalyseur", "legN")
    + texte(37, 6.6, r"même état final", "legG")))

# ordre 1 : divisions successives par deux
fO = lambda t: ordre1(COURS["c0"], COURS["k"], t)  # noqa: E731
corps = courbe(serie(fO, 0, 25))
for i, lab in [(1, r"$t_{1/2}$"), (2, r"$2\,t_{1/2}$"), (3, r"$3\,t_{1/2}$")]:
    t = i * COURS["t12"]
    c = fO(t)
    corps += segment(0, c, t, c, GUIDE_G) + segment(t, c, t, 0, GUIDE_G) + point(t, c, "otInk", "1.8pt")
corps += (texte(5.6, 5.55, r"$\dfrac{[\mathrm{R}]_0}{2}$", "legG")
          + texte(10.6, 3.05, r"$\dfrac{[\mathrm{R}]_0}{4}$", "legG")
          + texte(15.6, 1.8, r"$\dfrac{[\mathrm{R}]_0}{8}$", "legG")
          + texte(13.5, 7.6, r"$[\mathrm{R}] = [\mathrm{R}]_0\,\mathrm{e}^{-k\,t}$", "legN"))
FIGURES["c_ordre1"] = tikz(axe(
    r"width=6.6cm, height=5.0cm, xmin=0, xmax=26, ymin=0, ymax=11.2, xtick={5,10,15}, "
    r"xticklabels={$t_{1/2}$,$2\,t_{1/2}$,$3\,t_{1/2}$}, ytick={0,2,...,10}, minor y tick num=1, "
    + XT_MIN + ", " + YR, corps))

# test de l'ordre 1 (programme du cours)
V, C = vitesses_centrees(PY_COURS["t"], PY_COURS["c"])
FIGURES["c_tests"] = tikz(axe(
    r"width=6.2cm, height=5.0cm, xmin=0, xmax=10.5, ymin=0, ymax=0.3, xtick={0,2,...,10}, "
    r"ytick={0,0.05,...,0.25}, minor x tick num=1, "
    r"yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=2,/pgf/number format/fixed zerofill}, "
    r"xlabel={$[\mathrm{R}]$ (mmol$\cdot$L$^{-1}$)}, ylabel={$v_\mathrm{disp}$ (mmol$\cdot$L$^{-1}\cdot$min$^{-1}$)}",
    segment(0, 0, 10.2, 0.0277 * 10.2, TANG_V)
    + points(list(zip(C, V)))
    + texte(5.6, 0.06, r"$v_\mathrm{disp} = k\,[\mathrm{R}]$", "legV")))

# ====================================================================== exercice 2 : diiode
f2 = lambda t: produit_ordre1(EX2["cf"], EX2["k"], t)  # noqa: E731
OPT2 = (r"width=6.6cm, height=5.0cm, xmin=0, xmax=61, ymin=0, ymax=6.2, xtick={0,10,...,60}, ytick={0,1,...,6}, "
        r"minor x tick num=1, minor y tick num=1, " + XT_MIN + r", ylabel={$[\cm{I2}]$ (mmol$\cdot$L$^{-1}$)}")
FIGURES["ex2_courbe"] = tikz(axe(OPT2, courbe(serie(f2, 0, 60))))
FIGURES["ex2_courbe_cor"] = tikz(axe(OPT2,
    courbe(serie(f2, 0, 60))
    + segment(0, 5, 60, 5, GUIDE_V)
    + segment(0, 2.5, 10, 2.5, GUIDE_V) + segment(10, 2.5, 10, 0, GUIDE_V) + point(10, 2.5)
    + point(20, f2(20), "otInk", "1.8pt")
    + texte(31, 5.45, r"$[\cm{I2}]_\mathrm{f} = 5{,}0$ mmol$\cdot$L$^{-1}$", "legV")
    + texte(11, 1.75, r"$2{,}5$ mmol$\cdot$L$^{-1}$ à $t_{1/2} = 10$ min", "legV")
    + texte(21, 3.25, r"$\approx 3{,}8$ à $20$ min", "leg")))

# ====================================================================== exercice 3 : quatre expériences
corps = ""
styles = {1: COURBE, 2: COURBE_O, 3: COURBE_V, 4: r"otGreenDark,line width=1.3pt,dash pattern=on 4pt off 2pt"}
for e in (1, 2, 3, 4):
    k = LN2 / EX3["t12"][e]
    corps += courbe(serie(lambda t, k=k: produit_ordre1(EX3["cf"], k, t), 0, 40), styles[e])
    corps += f"\\addlegendentry{{expérience {e}}}\n"
corps += (r"\draw[otMuted,line width=0.6pt,dash pattern=on 2.5pt off 1.8pt] (axis cs:0,1) -- (axis cs:40,1);" "\n"
          + texte(17, 1.12, r"même état final : $1{,}0$ mmol$\cdot$L$^{-1}$", "legG"))
FIGURES["ex3_courbes"] = tikz(axe(
    r"width=6.4cm, height=5.0cm, xmin=0, xmax=41, ymin=0, ymax=1.25, xtick={0,10,...,40}, ytick={0,0.2,...,1.0}, "
    r"minor x tick num=1, legend cell align=left, "
    r"legend style={at={(axis cs:40,0.04)},anchor=south east,draw=none,fill=white,fill opacity=0.9,text opacity=1,"
    r"font=\otRegular\fontsize{9}{11}\selectfont,row sep=-1pt}, "
    r"yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill}, "
    + XT_MIN + r", ylabel={$[\cm{I2}]$ (mmol$\cdot$L$^{-1}$)}", corps))

# ====================================================================== exercice 4 : tangentes
f4 = lambda t: ordre1(EX4["c0"], EX4["k"], t)  # noqa: E731
t12 = EX4["t12"]
OPT4 = (r"width=6.6cm, height=5.2cm, xmin=0, xmax=41, ymin=0, ymax=22.5, xtick={0,5,...,40}, ytick={0,2,...,20}, "
        r"minor x tick num=4, minor y tick num=1, " + XT_MIN + ", " + YR)
base4 = (courbe(serie(f4, 0, 40))
         + segment(0, 20, 20, 0, TANG) + segment(t12 - 5, 10 + 0.5 * 5, t12 + 20, 0, TANG))
FIGURES["ex4_tangentes"] = tikz(axe(OPT4, base4
    + texte(3.2, 19.6, r"$T_0$", "legG") + texte(9.4, 14.1, r"$T_{1/2}$", "legG")))
FIGURES["ex4_tangentes_cor"] = tikz(axe(OPT4, base4
    + point(0, 20) + point(20, 0) + point(t12, 10) + point(t12 + 20, 0)
    + segment(0, 10, t12, 10, GUIDE_V) + segment(t12, 10, t12, 0, GUIDE_V)
    + texte(3.2, 19.6, r"$T_0$", "legG") + texte(9.4, 14.1, r"$T_{1/2}$", "legG")
    + texte(20.6, 1.6, r"$(20\,;0)$", "legV") + texte(34.4, 1.5, r"$(34\,;0)$", "legV")
    + texte(t12 + 0.8, 11.4, r"$(14\,;10)$", "legV")
    + texte(25, 15.5, r"$t_{1/2} \approx 14$ min", "legV")))

# ====================================================================== exercice 5 : diiode (corrigé)
f5 = lambda t: 1e3 * produit_ordre1(EX5["I2f"], EX5["k"], t)  # noqa: E731
pts5 = [(t, a / EX5["kA"] * 1e3) for t, a in zip(EX5["t"], EX5["A"])]
tx = 2.0 / (EX5["v0"] * 1e3)
FIGURES["ex5_courbe"] = tikz(axe(
    r"width=6.3cm, height=5.0cm, xmin=0, xmax=52, ymin=0, ymax=2.6, xtick={0,10,...,50}, ytick={0,0.5,...,2.0}, "
    r"minor x tick num=1, "
    r"yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill}, "
    + XT_MIN + r", ylabel={$[\cm{I2}]$ ($10^{-3}$ mol$\cdot$L$^{-1}$)}",
    courbe(serie(f5, 0, 50)) + points(pts5)
    + segment(0, 0, tx, 2.0, TANG_V) + segment(0, 2.0, 50, 2.0, GUIDE_V)
    + segment(0, 1.0, 10, 1.0, GUIDE_V) + segment(10, 1.0, 10, 0, GUIDE_V) + point(10, 1.0) + point(tx, 2.0)
    + r"\node[legV,anchor=south west] at (axis cs:12,2.04) {palier : $2{,}0 \times 10^{-3}$ mol$\cdot$L$^{-1}$};" "\n"
    + texte(10.6, 0.22, r"$t_{1/2} = 10$ min", "legV")
    + r"\node[legV,anchor=north west] at (axis cs:24,0.95) {tangente à l'origine :\\elle atteint $2{,}0$ vers $14$ min};" "\n"))

# ====================================================================== exercice 7 : titrages (corrigé)
pts7 = [(t, h * 100) for t, h in zip(EX7["t"], EX7["H2O2"])]
f7 = lambda t: 100 * EX7["coef"] * EX7["VE0"] * math.exp(-EX7["k"] * t)  # noqa: E731
FIGURES["ex7_courbe"] = tikz(axe(
    r"width=6.1cm, height=5.0cm, xmin=0, xmax=62, ymin=0, ymax=9, xtick={0,10,...,60}, ytick={0,1,...,8}, "
    r"minor x tick num=1, " + XT_MIN + r", ylabel={$[\cm{H2O2}]$ ($10^{-2}$ mol$\cdot$L$^{-1}$)}",
    courbe(serie(f7, 0, 60)) + points(pts7)
    + segment(0, 4, 12, 4, GUIDE_V) + segment(12, 4, 12, 0, GUIDE_V) + point(12, 4)
    + texte(13, 4.6, r"$\dfrac{[\cm{H2O2}]_0}{2} = 4{,}0 \times 10^{-2}$ mol$\cdot$L$^{-1}$", "legV")
    + texte(12.6, 0.6, r"$t_{1/2} \approx 12$ min", "legV")))

# ====================================================================== exercice 8 : caféine (corrigé)
lnC = [(t, math.log(c)) for t, c in zip(EX8["t"], EX8["C"])]
a8 = (lnC[-1][1] - lnC[0][1]) / (lnC[-1][0] - lnC[0][0])
b8 = lnC[0][1] - a8 * lnC[0][0]
FIGURES["ex8_ln"] = tikz(axe(
    r"width=6.6cm, height=5.2cm, xmin=0, xmax=13.2, ymin=-0.6, ymax=1.6, xtick={0,2,...,12}, "
    r"ytick={-0.5,0,0.5,1,1.5}, minor x tick num=1, minor y tick num=1, "
    r"yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill}, "
    r"xlabel={$t$ (h)}, ylabel={$\ln C$}",
    segment(0.3, a8 * 0.3 + b8, 12.8, a8 * 12.8 + b8, TANG_V) + points(lnC)
    + texte(5.2, 1.25, r"points alignés : $\ln C$ affine en $t$\\coefficient directeur $\approx -0{,}139$ h$^{-1}$", "legV")))

# ====================================================================== exercice 9 : cristal violet (corrigé)
V9, C9 = vitesses_centrees(EX9["t"], EX9["c"])
FIGURES["ex9_vitesse"] = tikz(axe(
    r"width=5.6cm, height=5.0cm, xmin=0, xmax=21, ymin=0, ymax=0.56, xtick={0,4,...,20}, ytick={0,0.1,...,0.5}, "
    r"minor x tick num=1, "
    r"yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill}, "
    r"xlabel={$[\cm{CV+}]$ ($\mu$mol$\cdot$L$^{-1}$)}, ylabel={$v$ ($\mu$mol$\cdot$L$^{-1}\cdot$min$^{-1}$)}",
    segment(0, 0, 20.4, 0.025 * 20.4, TANG_V) + points(list(zip(C9, V9)))
    + texte(0.8, 0.47, r"droite passant par l'origine :\\$v = k\,[\cm{CV+}]$, $k = 0{,}025$ min$^{-1}$", "legV")))

# ====================================================================== exercice 10 : catalase
f10 = {e: (lambda t, k=LN2 / EX10["t12"][e]: produit_ordre1(EX10["VO2f"], k, t)) for e in ("B", "C")}
fA = lambda t: produit_ordre1(EX10["VO2f"], LN2 / 1500.0, t)  # noqa: E731
OPT10 = (r"width=6.6cm, height=5.0cm, xmin=0, xmax=21, ymin=0, ymax=56, xtick={0,2,...,20}, ytick={0,8,...,48}, "
         r"minor x tick num=1, " + XT_MIN + r", ylabel={$V(\cm{O2})$ (mL)}")
base10 = (courbe(serie(fA, 0, 20), COURBE_G) + courbe(serie(f10["B"], 0, 20), COURBE)
          + courbe(serie(f10["C"], 0, 20, 400), COURBE_V))
FIGURES["ex10_courbes"] = tikz(axe(OPT10, base10
    + texte(1.4, 50.5, r"C", "legV") + texte(9, 40.5, r"B", "legN") + texte(14, 4.2, r"A et D", "legG")))
FIGURES["ex10_courbes_cor"] = tikz(axe(OPT10, base10
    + segment(0, 48, 20, 48, GUIDE_G) + segment(0, 24, 6, 24, GUIDE_V) + segment(6, 24, 6, 0, GUIDE_V)
    + segment(0.5, 24, 0.5, 0, GUIDE_V) + point(0.5, 24) + point(6, 24)
    + texte(1.4, 50.5, r"C", "legV") + texte(9, 40.5, r"B", "legN") + texte(14, 4.2, r"A et D", "legG")
    + texte(6.6, 19, r"B : $t_{1/2} \approx 6$ min", "legN")
    + texte(1.1, 36.5, r"C : $t_{1/2} \approx 0{,}5$ min", "legV")
    + texte(11.5, 51.5, r"$48{,}0$ mL", "legG")))

# ====================================================================== exercice 11 : étui de trempage
FIGURES["ex11_etui"] = r"""\begin{tikzpicture}[line join=round]
% godet
\fill[otNavy!8] (0,0.15) -- (0,2.6) -- (2.4,2.6) -- (2.4,0.15) arc[start angle=0,end angle=-90,radius=0.15]
  -- (0.15,0) arc[start angle=270,end angle=180,radius=0.15] -- cycle;
\draw[otNavy!45,line width=0.4pt] (0,2.6) -- (2.4,2.6);
\draw[otNavy,line width=0.8pt] (0,3.2) -- (0,0.15) arc[start angle=180,end angle=270,radius=0.15] -- (2.25,0)
  arc[start angle=270,end angle=360,radius=0.15] -- (2.4,3.2);
% couvercle et évent
\filldraw[draw=otInk!75,fill=otRule!40,line width=0.7pt] (-0.15,3.2) rectangle (2.55,3.55);
\filldraw[draw=otInk!75,fill=white,line width=0.6pt] (1.05,3.55) rectangle (1.35,3.8);
\draw[otInk!75,line width=0.6pt] (1.2,3.2) -- (1.2,2.75);
% panier porte-lentilles
\draw[otInk!60,line width=0.6pt,rounded corners=2pt] (0.55,0.75) rectangle (1.85,2.5);
\draw[otNavy!70,line width=0.9pt] (0.75,1.95) arc[start angle=200,end angle=340,radius=0.5];
\draw[otNavy!70,line width=0.9pt] (0.75,1.2) arc[start angle=200,end angle=340,radius=0.5];
% disque de platine
\fill[otMuted!70] (0.7,0.18) rectangle (1.7,0.32);
% bulles de dioxygène
\foreach \x/\y/\r in {0.3/0.9/0.06,0.25/1.6/0.05,0.35/2.2/0.07,2.1/1.0/0.06,2.15/1.8/0.05,2.05/2.35/0.06}{
  \draw[otNavy!60,line width=0.4pt,fill=white] (\x,\y) circle (\r);}
% légendes
\draw[otMuted,line width=0.45pt] (1.35,3.75) -- (2.9,4.15);
\node[leg,anchor=west] at (2.95,4.15) {évent (sortie du gaz)};
\draw[otMuted,line width=0.45pt] (2.55,3.4) -- (2.95,3.4);
\node[leg,anchor=west] at (3.0,3.4) {couvercle};
\draw[otMuted,line width=0.45pt] (1.85,2.1) -- (2.95,2.6);
\node[leg,anchor=west] at (3.0,2.6) {lentilles dans leur panier};
\draw[otMuted,line width=0.45pt] (2.25,1.8) -- (2.95,1.75);
\node[leg,anchor=west] at (3.0,1.75) {bulles de dioxygène};
\draw[otMuted,line width=0.45pt] (2.3,0.9) -- (2.95,0.95);
\node[leg,anchor=west] at (3.0,0.95) {solution de \cm{H2O2} à $3\ \%$};
\draw[otMuted,line width=0.45pt] (1.7,0.25) -- (2.95,0.2);
\node[leg,anchor=west] at (3.0,0.2) {disque recouvert de platine};
\end{tikzpicture}"""

# ====================================================================== exercice 12 : conductimétrie
pts12 = [(0, 0)] + list(zip(EX12["t"], EX12["s"]))
OPT12 = (r"width=6.6cm, height=5.0cm, xmin=0, xmax=1320, ymin=0, ymax=1.9, xtick={0,200,...,1200}, "
         r"ytick={0,0.2,...,1.8}, minor x tick num=1, "
         r"yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill}, "
         r"xticklabel style={/pgf/number format/1000 sep={}}, "
         r"xlabel={$t$ (s)}, ylabel={$\sigma$ (mS$\cdot$cm$^{-1}$)}")
base12 = segment(0, EX12["sinf"], 1300, EX12["sinf"], GUIDE_G) + points(pts12)
FIGURES["ex12_sigma"] = tikz(axe(OPT12, base12
    + texte(560, 1.74, r"$\sigma_\infty = 1{,}62$ mS$\cdot$cm$^{-1}$", "legG")))
FIGURES["ex12_sigma_cor"] = tikz(axe(OPT12, base12
    + segment(0, 0.81, 300, 0.81, GUIDE_V) + segment(300, 0.81, 300, 0, GUIDE_V) + point(300, 0.81)
    + texte(560, 1.74, r"$\sigma_\infty = 1{,}62$ mS$\cdot$cm$^{-1}$", "legG")
    + texte(360, 0.62, r"$\dfrac{\sigma_\infty}{2} = 0{,}81$ atteint vers $300$ s", "legV")))


# ====================================================================== reprise du 19/11 : schémas ajoutés
# cours : les trois montages de suivi
FIGURES["c_montages"] = r"""\begin{tikzpicture}[line join=round,line cap=round]
% ---------- spectrophotomètre
\node[legN,anchor=west] at (0,5.8) {\textbf{spectrophotomètre} : absorbance $A$};
\fill[otOrange!35] (0.3,4.6) circle (0.2);
\draw[otOrange!85!black,line width=0.6pt] (0.3,4.6) circle (0.2);
\draw[otOrange!85!black,line width=1.1pt,-{Stealth[length=1.6mm]}] (0.55,4.6) -- (0.95,4.6);
\draw[otNavy,line width=0.7pt,fill=otNavy!6] (1.0,4.25) rectangle (1.6,4.95);
\node[et] at (1.3,4.6) {$\lambda$};
\draw[otOrange!85!black,line width=1.1pt,-{Stealth[length=1.6mm]}] (1.65,4.6) -- (2.05,4.6);
\fill[otNavy!25] (2.1,4.2) rectangle (2.5,4.85);
\draw[otInk,line width=0.7pt] (2.1,5.0) -- (2.1,4.2) -- (2.5,4.2) -- (2.5,5.0);
\draw[otOrange!70!black,line width=1.0pt,-{Stealth[length=1.6mm]}] (2.55,4.6) -- (2.95,4.6);
\draw[otNavy,line width=0.7pt,fill=otNavy!6] (3.0,4.35) rectangle (3.35,4.85);
\draw[otMuted,line width=0.5pt] (3.35,4.6) -- (3.7,4.6);
\draw[otNavy,line width=0.7pt,fill=white,rounded corners=2pt] (3.7,4.3) rectangle (5.4,4.9);
\node[et] at (4.55,4.6) {$A = 0{,}250$};
\node[legG,anchor=north] at (0.3,4.3) {lampe};
\node[legG,anchor=north] at (1.3,4.15) {filtre};
\node[legG,anchor=south] at (2.3,5.05) {cuve};
\node[legG,anchor=north] at (3.17,4.25) {capteur};
% ---------- conductimètre
\node[legN,anchor=west] at (0,3.5) {\textbf{conductimètre} : conductivité $\sigma$};
\fill[otNavy!12] (0.6,1.55) rectangle (2.2,2.5);
\draw[otInk,line width=0.8pt] (0.6,3.0) -- (0.6,1.55) -- (2.2,1.55) -- (2.2,3.0);
\draw[otInk,line width=0.7pt] (1.25,3.15) -- (1.25,1.85);
\draw[otInk,line width=0.7pt] (1.55,3.15) -- (1.55,1.85);
\fill[otMuted] (1.18,1.85) rectangle (1.32,2.25);
\fill[otMuted] (1.48,1.85) rectangle (1.62,2.25);
\draw[otMuted,line width=0.5pt] (1.4,3.15) -- (1.4,3.25) -- (4.5,3.25) -- (4.5,2.65);
\draw[otNavy,line width=0.7pt,fill=white,rounded corners=2pt] (3.4,2.05) rectangle (5.6,2.65);
\node[et] at (4.5,2.35) {$1{,}2$ mS$\cdot$cm$^{-1}$};
\node[legG,anchor=west] at (2.35,1.7) {cellule de mesure};
% ---------- capteur de pression
\node[legN,anchor=west] at (0,1.0) {\textbf{capteur de pression} : pression $p$};
\fill[otNavy!12] (0.55,-0.9) -- (1.0,-0.2) -- (1.6,-0.2) -- (2.05,-0.9) -- cycle;
\draw[otInk,line width=0.8pt] (1.05,0.35) -- (1.05,-0.1) -- (0.5,-0.9) -- (2.1,-0.9) -- (1.55,-0.1) -- (1.55,0.35);
\fill[otInk!70] (0.98,0.25) rectangle (1.62,0.55);
\foreach \x/\y in {0.95/-0.7,1.3/-0.5,1.6/-0.75,1.15/-0.35}{\draw[otNavy!60,line width=0.4pt,fill=white] (\x,\y) circle (0.06);}
\draw[otMuted,line width=0.6pt] (1.3,0.55) -- (1.3,0.75) -- (4.5,0.75) -- (4.5,0.2);
\draw[otNavy,line width=0.7pt,fill=white,rounded corners=2pt] (3.4,-0.4) rectangle (5.6,0.2);
\node[et] at (4.5,-0.1) {$108$ kPa};
\node[legG,anchor=west] at (2.35,-0.68) {le gaz formé fait};
\node[legG,anchor=west] at (2.35,-1.08) {monter la pression};
\end{tikzpicture}"""

# cours : mettre en évidence les facteurs cinétiques (expérience de la croix, vue de dessus)
FIGURES["c_croix"] = r"""\begin{tikzpicture}[line join=round]
\draw[otRule,line width=0.6pt,fill=white] (-0.3,-2.0) rectangle (5.9,1.35);
% à t = 0
\draw[otInk,line width=0.8pt,fill=otNavy!5] (1.2,0) circle (1.0);
\draw[otInk,line width=2.2pt] (0.75,-0.45) -- (1.65,0.45);
\draw[otInk,line width=2.2pt] (0.75,0.45) -- (1.65,-0.45);
\node[leg,anchor=north,align=center] at (1.2,-1.05) {$t = 0$\\croix visible};
% à t = tau
\draw[otInk,line width=0.8pt,fill=otOrange!12] (4.4,0) circle (1.0);
\draw[otInk!12,line width=2.2pt] (3.95,-0.45) -- (4.85,0.45);
\draw[otInk!12,line width=2.2pt] (3.95,0.45) -- (4.85,-0.45);
\fill[otOrange!25,opacity=0.85] (4.4,0) circle (0.98);
\node[leg,anchor=north,align=center] at (4.4,-1.05) {$t = \tau$\\croix masquée};
\draw[otGreenDark,line width=1pt,-{Stealth[length=2mm]}] (2.35,0) -- (3.25,0);
\node[legV,anchor=south] at (2.8,0.08) {soufre};
\node[legV,anchor=north] at (2.8,-0.08) {formé};
\end{tikzpicture}"""

# cours : déterminer k par régression linéaire (données du programme du cours)
_pts_ln = [(t, math.log(c / PY_COURS["c0"])) for t, c in zip(PY_COURS["t"], [10.0, 8.71, 7.58, 6.6, 5.74, 5.0, 4.35, 3.79, 3.3])]
FIGURES["c_regression"] = tikz(axe(
    r"width=6.6cm, height=5.0cm, axis x line=bottom, axis y line=left, x label style={at={(rel axis cs:1,0)},anchor=west}, xmin=0, xmax=43, ymin=-1.25, ymax=0.1, xtick={0,10,...,40}, "
    r"ytick={-1.2,-1,...,0}, minor x tick num=1, "
    r"yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/use comma}, "
    + XT_MIN + r", ylabel={$\ln\left(\dfrac{[\mathrm{R}]}{[\mathrm{R}]_0}\right)$}",
    segment(0, 0, 42, -PY_COURS["k"] * 42, TANG_V)
    + points(_pts_ln)
    + texte(14, -1.1, r"droite de pente $-k$", "legV")))

# ====================================================================== exercice 6 : choisir un capteur
FIGURES["ex6_capteurs"] = r"""\begin{tikzpicture}[line join=round,
  indic/.style={draw=otNavy,line width=0.6pt,fill=otNavy!5,rounded corners=2pt,text width=3.15cm,align=left,
              font=\otRegular\fontsize{9}{10.5}\selectfont,execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000},text=otInk,inner sep=3pt,minimum height=0.9cm},
  capt/.style={draw=otGreenDark,line width=0.7pt,fill=otGreen!12,rounded corners=2pt,text width=2.15cm,align=center,
              font=\otRegular\fontsize{9}{10.5}\selectfont,execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000},text=otInk,inner sep=3pt,minimum height=0.9cm}]
\node[legG,anchor=south] at (1.75,0.8) {dans l’équation…};
\node[legG,anchor=south] at (4.95,0.8) {capteur};
\node[indic] (i1) at (1.75,0) {une espèce colorée apparaît ou disparaît};
\node[indic] (i2) at (1.75,-1.35) {des ions apparaissent ou sont remplacés};
\node[indic] (i3) at (1.75,-2.6) {un gaz se forme, flacon fermé};
\node[indic] (i4) at (1.75,-3.8) {des ions \cm{H3O+} ou \cm{HO-} sont formés ou consommés};
\node[capt] (c1) at (4.95,0) {spectro-\\photomètre};
\node[capt] (c2) at (4.95,-1.35) {conducti-\\mètre};
\node[capt] (c3) at (4.95,-2.6) {capteur de\\pression};
\node[capt] (c4) at (4.95,-3.8) {pH-mètre};
\foreach \k in {1,2,3,4}{\draw[otMuted,line width=0.7pt,-{Stealth[length=1.8mm]}] (i\k.east) -- (c\k.west);}
\node[legV,anchor=west] at (6.15,0) {C};
\node[legV,anchor=west] at (6.15,-1.35) {A, D};
\node[legV,anchor=west] at (6.15,-2.6) {B};
\node[legV,anchor=west] at (6.15,-3.8) {A};
\end{tikzpicture}"""

# ====================================================================== exercice 7 : prélèvement, trempe, titrage
FIGURES["ex7_trempe"] = r"""\begin{tikzpicture}[line join=round,line cap=round]
% erlenmeyer du mélange réactionnel
\fill[otNavy!12] (0.15,0) -- (0.55,0.75) -- (1.25,0.75) -- (1.65,0) -- cycle;
\draw[otInk,line width=0.8pt] (0.65,1.6) -- (0.65,1.0) -- (0.1,0) -- (1.7,0) -- (1.15,1.0) -- (1.15,1.6);
% pipette
\draw[otInk,line width=0.7pt,fill=white] (0.86,3.0) rectangle (0.94,1.9);
\draw[otInk,line width=0.7pt,fill=white] (0.9,2.2) ellipse (0.13 and 0.28);
\draw[otInk,line width=0.7pt] (0.9,1.9) -- (0.9,0.55);
\fill[otNavy!35] (0.88,0.55) rectangle (0.92,1.7);
\node[legG,anchor=north] at (0.9,-0.08) {mélange};
\node[legG,anchor=north] at (0.9,-0.45) {réactionnel};
\node[legN,anchor=south] at (0.9,3.05) {$10{,}0$ mL};
% flèche 1
\draw[otGreenDark,line width=1pt,-{Stealth[length=2mm]}] (1.85,1.1) -- (2.45,1.1);
% bécher d'eau glacée
\fill[otNavy!8] (2.6,0) rectangle (3.9,0.95);
\draw[otInk,line width=0.8pt] (2.6,1.5) -- (2.6,0) -- (3.9,0) -- (3.9,1.5);
\foreach \x/\y in {2.85/0.75,3.25/0.82,3.6/0.7,3.0/0.45}{\draw[otNavy!55,line width=0.5pt,fill=white] (\x-0.1,\y-0.1) rectangle (\x+0.1,\y+0.1);}
\node[legG,anchor=north] at (3.25,-0.08) {eau glacée};
\node[legV,anchor=south] at (3.25,1.55) {trempe};
% flèche 2
\draw[otGreenDark,line width=1pt,-{Stealth[length=2mm]}] (4.05,1.1) -- (4.6,1.1);
% titrage : burette au-dessus d'un bécher
\draw[otInk,line width=0.7pt,fill=otOrange!10] (5.3,3.2) rectangle (5.5,1.55);
\fill[otOrange!55!otNavy] (5.31,3.0) rectangle (5.49,2.2);
\draw[otInk,line width=0.7pt] (5.3,1.55) -- (5.37,1.35) -- (5.43,1.35) -- (5.5,1.55);
\draw[otInk,line width=0.7pt] (5.4,1.35) -- (5.4,1.15);
\fill[otNavy!8] (4.8,0) rectangle (6.0,0.6);
\draw[otInk,line width=0.8pt] (4.8,1.05) -- (4.8,0) -- (6.0,0) -- (6.0,1.05);
\node[legG,anchor=north] at (5.4,-0.08) {titrage par};
\node[legG,anchor=north] at (5.4,-0.45) {\cm{MnO4-}};
\node[legN,anchor=south] at (5.4,3.25) {burette};
\end{tikzpicture}"""

# ====================================================================== exercice 11 : teneur au cours du temps (échelle log)
_w = lambda t, t12: 3 * 2 ** (-t / t12)  # noqa: E731


def _courbe_log(f, style):
    pts = " ".join("(%.2f,%.6e)" % (t, f(t)) for t in [420 * i / 120 for i in range(121)])
    return "\\addplot[%s] coordinates {%s};\n" % (style, pts)
_t_neuf, _t_use = 30 * math.log(300) / LN2, 45 * math.log(300) / LN2
FIGURES["ex11_courbes"] = tikz(axe(
    r"width=6.6cm, height=5.4cm, ymode=log, xmin=0, xmax=430, ymin=1e-4, ymax=10, xtick={0,60,...,420}, "
    r"ytick={1e-4,1e-3,1e-2,1e-1,1,10}, yticklabels={$10^{-4}$,$10^{-3}$,$10^{-2}$,$10^{-1}$,$1$,$10$}, "
    r"log basis y=10, grid=major, axis x line=bottom, axis y line=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south,yshift=7pt}, minor x tick num=1, xlabel={$t$ (min)}, ylabel={teneur (\%)}",
    _courbe_log(lambda t: _w(t, 30), COURBE_V)
    + _courbe_log(lambda t: _w(t, 45), COURBE_O)
    + segment(0, 0.01, 425, 0.01, GUIDE_G)
    + segment(360, 1e-4, 360, 10, GUIDE_G)
    + point(_t_neuf, 0.01) + point(_t_use, 0.01, "otOrange!85!black")
    + texte(8, 0.018, r"seuil $0{,}01\ \%$", "legG", "south west")
    + texte(368, 3, r"$6$ h", "legG", "west")
    + texte(100, 0.004, r"disque neuf", "legV")
    + texte(200, 0.4, r"disque usagé", "legO")))


# ====================================================================== reprise du 27/11 (audit) : caféine
# Énoncé ex. 8 : les mesures C(t) du document 2 (sans modèle)
FIGURES["en8_cafeine"] = tikz(axe(
    r"width=6.6cm, height=4.8cm, xmin=0, xmax=13.2, ymin=0, ymax=4.2, xtick={0,2,...,12}, ytick={0,1,...,4}, "
    r"minor x tick num=1, minor y tick num=1, xlabel={$t$ (h)}, ylabel={$C$ (mg$\cdot$L$^{-1}$)}",
    points(list(zip(EX8["t"], EX8["C"])))))

# Corrigé ex. 8, questions 4 et 5 : modèle C = Cmax·e^(-k(t-1)) ; moitié à t = 6 h (23 h), dixième à t ≈ 17,6 h
K8 = 0.139
_c8 = lambda t: EX8["C"][0] * math.exp(-K8 * (t - 1))
T8_DIXIEME = 1 + math.log(10) / K8
FIGURES["ex8_cor45"] = tikz(axe(
    r"width=7.0cm, height=4.8cm, xmin=0, xmax=20.5, ymin=0, ymax=4.2, xtick={0,2,...,20}, ytick={0,1,...,4}, "
    r"minor y tick num=1, xlabel={$t$ (h)}, ylabel={$C$ (mg$\cdot$L$^{-1}$)}",
    courbe(serie(_c8, 1, 20)) + points(list(zip(EX8["t"], EX8["C"])))
    + segment(6, 0, 6, _c8(6), GUIDE_V) + point(6, _c8(6))
    + segment(T8_DIXIEME, 0, T8_DIXIEME, _c8(T8_DIXIEME), GUIDE_V) + point(T8_DIXIEME, _c8(T8_DIXIEME))
    + texte(6.4, 2.5, r"23 h : $C = 1{,}80 = C_{\max}/2$", "legV")
    + texte(11.0, 1.35, r"$C_{\max}/10$ vers $t \approx 17{,}6$ h", "legV")))
