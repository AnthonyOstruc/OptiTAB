# -*- coding: utf-8 -*-
"""Figures de la notion « Force des acides et des bases » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Toutes les courbes sont CALCULÉES à partir de acides_440.py (source unique, aussi lue par
verif_440.py). Diagrammes de prédominance en TikZ (fonction `predominance`), diagrammes de
distribution et courbe de titrage en pgfplots. Corrigés : ce que l'élève trouve est en vert.
"""
from acides_440 import (E7, GLY, PKA_ETHANOIQUE, PKA_HCLO, PKA_LACTIQUE, PKA_NH4,
                        frac_acide, ph_ammoniac_par_acide, serie)

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\colorlet{zA}{otNavy!13}
\colorlet{zB}{otOrange!26}
\colorlet{zM}{otGreen!20}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!75!black},
  gradu/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted,inner sep=1pt},
  num/.style={circle,draw=otNavy,line width=0.7pt,fill=white,text=otNavy,
    font=\otMedium\fontsize{8.5}{10}\selectfont,inner sep=0.6pt,minimum size=4.4mm},
}
"""

FIGURES = {}


def nb(x, dec=1):
    return f"{x:.{dec}f}".replace(".", "{,}")


# ====================================================================== prédominance
def predominance(bornes, especes, couleurs, noms_pka=None, u=0.42, gradue=True, vert=False):
    """Axe de pH de 0 à 14, bandes colorées des espèces prédominantes, pKa marqués au-dessus."""
    x14 = 14 * u
    trait = "otGreenDark" if vert else "otInk!70"
    out = "\\begin{tikzpicture}\n"
    lim = [0.0] + [b * u for b in bornes] + [x14]
    for i, (esp, coul) in enumerate(zip(especes, couleurs)):
        a, b = lim[i], lim[i + 1]
        out += f"\\fill[{coul}] ({a:.3f},0.12) rectangle ({b:.3f},0.92);\n"
        out += f"\\node[leg] at ({(a + b) / 2:.3f},0.52) {{{esp}}};\n"
    out += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.3mm]}}] (0,0) -- ({x14 + 0.55:.3f},0);\n"
    out += f"\\node[gradu,anchor=west,font=\\otMedium\\fontsize{{9.5}}{{11}}\\selectfont] at ({x14 + 0.6:.3f},0) {{pH}};\n"
    if gradue:
        for k in range(15):
            out += f"\\draw[otMuted,line width=0.45pt] ({k * u:.3f},0) -- ({k * u:.3f},-0.1);\n"
            if k % 2 == 0:
                out += f"\\node[gradu,anchor=north] at ({k * u:.3f},-0.12) {{{k}}};\n"
    for j, pk in enumerate(bornes):
        x = pk * u
        out += f"\\draw[{trait},line width=0.8pt,dash pattern=on 2.5pt off 1.8pt] ({x:.3f},-0.05) -- ({x:.3f},1.08);\n"
        nom = noms_pka[j] if noms_pka else r"$\mathrm{p}K_{\mathrm{A}}$"
        val = f" $= {nb(pk)}$" if gradue else ""
        st = "legV" if vert else "leg"
        out += f"\\node[{st},anchor=south] at ({x:.3f},1.1) {{{nom}{val}}};\n"
    return out + "\\end{tikzpicture}"


FIGURES["c_predominance"] = predominance(
    [PKA_ETHANOIQUE], [r"\cm{CH3COOH}\\prédomine", r"\cm{CH3COO-} prédomine"], ["zA", "zB"])
FIGURES["f_predominance"] = predominance(
    [7], [r"l’acide AH\\prédomine", r"la base A$^-$\\prédomine"], ["zA", "zB"], gradue=False, u=0.42)
FIGURES["ex3_predominance_cor"] = predominance(
    [PKA_NH4], [r"\cm{NH4+} prédomine", r"\cm{NH3}\\prédomine"], ["zA", "zB"], vert=True)
FIGURES["ex11_predominance_cor"] = predominance(
    [6.1], [r"\cm{CO2,H2O}\\prédomine", r"\cm{HCO3-} prédomine"], ["zA", "zB"], vert=True)
FIGURES["ex12_predominance_cor"] = predominance(
    list(GLY), [r"G$^+$", r"l’amphion G$^{\pm}$\\prédomine", r"G$^-$"], ["zA", "zM", "zB"],
    noms_pka=[r"$\mathrm{p}K_{\mathrm{A1}}$", r"$\mathrm{p}K_{\mathrm{A2}}$"], vert=True)


# ====================================================================== cours : échelle des pKa
_COUPLES = [(0.0, r"\cm{H3O+}", r"\cm{H2O}"), (3.8, r"\cm{HCOOH}", r"\cm{HCOO-}"),
            (4.8, r"\cm{CH3COOH}", r"\cm{CH3COO-}"), (6.4, r"\cm{CO2,H2O}", r"\cm{HCO3-}"),
            (9.2, r"\cm{NH4+}", r"\cm{NH3}"), (10.3, r"\cm{HCO3-}", r"\cm{CO3^2-}"), (14.0, r"\cm{H2O}", r"\cm{HO-}")]


def _echelle_pka():
    u = 0.5
    o = [r"\begin{tikzpicture}[x=1cm,y=1cm]",
         rf"\draw[otMuted,line width=0.8pt,-{{Stealth[length=2.4mm]}}] (0,-0.3) -- (0,{14 * u + 0.6:.2f});",
         rf"\node[leg,anchor=south] at (0,{14 * u + 0.62:.2f}) {{$\mathrm{{p}}K_{{\mathrm{{A}}}}$}};",
         r"\node[legN,anchor=south] at (-1.15,7.75) {acides};",
         r"\node[legO,anchor=south] at (1.15,7.75) {bases};"]
    for pk, ac, ba in _COUPLES:
        y = pk * u
        o.append(rf"\draw[otInk!70,line width=0.7pt] (-0.12,{y:.2f}) -- (0.12,{y:.2f});")
        o.append(rf"\node[legN,anchor=east] at (-0.25,{y:.2f}) {{{ac}}};")
        o.append(rf"\node[legO,anchor=west] at (0.25,{y:.2f}) {{{ba}}};")
        o.append(rf"\node[leg,text=otMuted,anchor=west] at (2.15,{y:.2f}) {{{nb(pk)}}};")
    o += [r"\draw[otNavy,line width=1.0pt,-{Stealth[length=2.4mm]}] (-2.75,6.6) -- (-2.75,0.3);",
          r"\node[legN,rotate=90,anchor=south] at (-2.85,3.45) {acide de plus en plus fort};",
          r"\draw[otOrange!75!black,line width=1.0pt,-{Stealth[length=2.4mm]}] (3.35,0.3) -- (3.35,6.6);",
          r"\node[legO,rotate=90,anchor=north] at (3.45,3.45) {base de plus en plus forte};",
          r"\end{tikzpicture}"]
    return "\n".join(o)


FIGURES["c_echelle_pka"] = _echelle_pka()

# ====================================================================== cours : acide fort et acide faible à la dilution
import math as _m


def _ph_faible(c, ka):
    x = (-ka + _m.sqrt(ka * ka + 4 * ka * c)) / 2
    return -_m.log10(x)


_cs = [10 ** (-1 - 3.2 * i / 100) for i in range(101)]
_fort = " ".join(f"({c:.6e},{-_m.log10(c):.4f})" for c in _cs)
_faible = " ".join(f"({c:.6e},{_ph_faible(c, 1.8e-4):.4f})" for c in _cs)
OPT_FF = (r"otWeb, grid=both, width=6.6cm, height=5.0cm, xmode=log, x dir=reverse, xmin=5e-5, xmax=0.15, "
          r"ymin=0, ymax=4.8, axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, "
          r"y label style={at={(rel axis cs:0,1)},anchor=south}, xtick={1e-1,1e-2,1e-3,1e-4}, ytick={0,1,...,4}, "
          r"xlabel={$c$ (mol$\cdot$L$^{-1}$)}, ylabel={pH}, clip=false")
FIGURES["c_fort_faible"] = ("\\begin{tikzpicture}\n\\begin{axis}[" + OPT_FF + "]\n"
    + f"\\addplot[otOrange!80!black,line width=1.3pt] coordinates {{{_fort}}};\n"
    + f"\\addplot[otNavy,line width=1.3pt,smooth] coordinates {{{_faible}}};\n"
    + r"\node[legO,anchor=west] at (axis cs:8e-3,1.4) {acide fort : $-\log c$};" "\n"
    + r"\node[legN,anchor=west] at (axis cs:3e-2,3.7) {acide faible};" "\n"
    + r"\node[legN,anchor=west] at (axis cs:3e-2,3.3) {($\mathrm{p}K_{\mathrm{A}} = 3{,}8$)};" "\n"
    + "\\end{axis}\n\\end{tikzpicture}")

# ====================================================================== exercice 2 : taux d'avancement (corrigé)
FIGURES["ex2_tau_cor"] = "\n".join([
    r"\begin{tikzpicture}[x=5.0cm,y=1cm]",
    r"\draw[otMuted,line width=0.6pt] (0,0.4) -- (0,3.6);",
    r"\draw[otNavy,line width=0.9pt,dash pattern=on 3pt off 2pt] (1,0.4) -- (1,3.6) node[legN,anchor=south] {$\tau = 1$ : acide fort};",
    r"\fill[otGreen!45] (0,2.75) rectangle (1.0,3.25); \node[leg,anchor=east] at (-0.02,3.0) {nitrique};",
    r"\node[legV,anchor=west] at (1.03,3.0) {$1{,}0$};",
    r"\fill[otOrange!45] (0,1.75) rectangle (0.13,2.25); \node[leg,anchor=east] at (-0.02,2.0) {méthanoïque};",
    r"\node[legO,anchor=west] at (0.16,2.0) {$0{,}13$};",
    r"\fill[otOrange!45] (0,0.75) rectangle (0.04,1.25); \node[leg,anchor=east] at (-0.02,1.0) {éthanoïque};",
    r"\node[legO,anchor=west] at (0.07,1.0) {$0{,}040$ : acides faibles};",
    r"\end{tikzpicture}"])

# ====================================================================== exercice 8 : diluer l'acide éthanoïque (corrigé)
_pka8 = 4.8
_cs8 = [10 ** (-1 - 3.2 * i / 100) for i in range(101)]
_exact8 = " ".join(f"({c:.6e},{_ph_faible(c, 10 ** -_pka8):.4f})" for c in _cs8)
_appr8 = " ".join(f"({c:.6e},{0.5 * (_pka8 - _m.log10(c)):.4f})" for c in _cs8)
FIGURES["ex8_dilution_cor"] = ("\\begin{tikzpicture}\n\\begin{axis}[" + OPT_FF.replace("ymax=4.8", "ymax=5.0") + "]\n"
    + f"\\addplot[otOrange!80!black,line width=1.1pt] coordinates {{{_fort}}};\n"
    + f"\\addplot[otNavy,line width=1.3pt,smooth] coordinates {{{_exact8}}};\n"
    + f"\\addplot[otGreenDark,line width=1.0pt,dash pattern=on 3pt off 2pt] coordinates {{{_appr8}}};\n"
    + r"\addplot[only marks, mark=*, mark size=2pt, otNavy] coordinates {(1e-1,2.90) (1e-2,3.41) (1e-3,3.93) (1e-4,4.49)};" "\n"
    + r"\node[legO,anchor=west] at (axis cs:2.5e-3,1.75) {acide fort};" "\n"
    + r"\node[legN,anchor=west] at (axis cs:9e-2,4.6) {calcul exact};" "\n"
    + r"\node[legV,anchor=west] at (axis cs:9e-2,4.2) {approximation};" "\n"
    + "\\end{axis}\n\\end{tikzpicture}")

# ====================================================================== exercice 9 : tampon et eau pure (corrigé)
FIGURES["ex9_tampon_cor"] = "\n".join([
    r"\begin{tikzpicture}[x=0.75cm,y=1cm]",
    r"\draw[otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}] (0,0) -- (8.6,0) node[leg,anchor=west] {pH};",
    r"\foreach \k in {0,...,8}{\draw[otMuted,line width=0.45pt] (\k,0) -- (\k,-0.1); \node[gradu,anchor=north] at (\k,-0.12) {\k};}",
    r"\fill[otNavy] (7.0,0.75) circle (2.3pt); \fill[otOrange!80!black] (2.0,0.75) circle (2.3pt);",
    r"\draw[otOrange!80!black,line width=1.2pt,-{Stealth[length=2.4mm]}] (6.85,0.75) -- (2.2,0.75);",
    r"\node[legO,anchor=south] at (4.5,0.85) {eau pure : de $7{,}0$ à $2{,}0$};",
    r"\fill[otNavy] (4.80,1.75) circle (2.3pt); \fill[otGreenDark] (4.71,1.75) circle (2.3pt);",
    r"\node[legV,anchor=south] at (4.75,1.9) {tampon : de $4{,}80$ à $4{,}71$};",
    r"\node[leg,anchor=north,text=otMuted] at (4.3,-0.55) {après l’ajout de $0{,}010$ mol d’ions \cm{H3O+} dans $1{,}0$ L};",
    r"\end{tikzpicture}"])

# ====================================================================== cours : zone de virage du bleu de bromothymol
def virage():
    u, p0, p1 = 0.8, 4, 10
    X = lambda p: (p - p0) * u  # noqa: E731
    out = "\\begin{tikzpicture}\n"
    for a, b, coul, nom in ((4, 6.0, "yellow!30", "jaune"), (6.0, 7.6, "otGreen!22", "vert"),
                            (7.6, 10, "blue!13", "bleu")):
        out += f"\\fill[{coul}] ({X(a):.3f},0.12) rectangle ({X(b):.3f},0.92);\n"
        out += f"\\node[leg] at ({(X(a) + X(b)) / 2:.3f},0.52) {{{nom}}};\n"
    out += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.3mm]}}] (0,0) -- ({X(p1) + 0.55:.3f},0);\n"
    out += f"\\node[gradu,anchor=west,font=\\otMedium\\fontsize{{9.5}}{{11}}\\selectfont] at ({X(p1) + 0.6:.3f},0) {{pH}};\n"
    for k in range(p0, p1 + 1):
        out += f"\\draw[otMuted,line width=0.45pt] ({X(k):.3f},0) -- ({X(k):.3f},-0.1);\n"
        out += f"\\node[gradu,anchor=north] at ({X(k):.3f},-0.12) {{{k}}};\n"
    out += f"\\draw[otNavy,line width=0.9pt] ({X(7.1):.3f},0.95) -- ({X(7.1):.3f},1.12);\n"
    out += f"\\node[legN,anchor=south] at ({X(7.1):.3f},1.14) {{$\\mathrm{{p}}K_{{\\mathrm{{A}}}} = 7{{,}}1$}};\n"
    out += f"\\draw[otGreenDark,line width=0.8pt] ({X(6.0):.3f},-0.62) -- ({X(7.6):.3f},-0.62);\n"
    out += f"\\draw[otGreenDark,line width=0.8pt] ({X(6.0):.3f},-0.54) -- ({X(6.0):.3f},-0.7);\n"
    out += f"\\draw[otGreenDark,line width=0.8pt] ({X(7.6):.3f},-0.54) -- ({X(7.6):.3f},-0.7);\n"
    out += f"\\node[legV,anchor=north] at ({X(6.8):.3f},-0.74) {{zone de virage : de $6{{,}}0$ à $7{{,}}6$}};\n"
    return out + "\\end{tikzpicture}"


FIGURES["c_virage"] = virage()


# ====================================================================== distribution
def axe(options, corps):
    return (r"\begin{axis}[otWeb, grid=both, minor grid style={otRule!45,line width=0.25pt}, "
            r"yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
            + options + "]\n" + corps + "\\end{axis}\n")


# Diagrammes de distribution : axes en bas et à gauche, décalés sous 0 % et au-dessus de 100 %,
# pour que les paliers des courbes (0 % et 100 %) ne se confondent pas avec un axe.
AXES_BAS = (r"axis x line=bottom, axis y line=left, ymin=-7, ymax=110, "
            r"every axis x label/.style={at={(current axis.south east)},anchor=west,xshift=4pt,font=\normalsize,text=otMuted}, "
            r"every axis y label/.style={at={(current axis.north west)},anchor=south,font=\normalsize,text=otMuted}, ")


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


GUIDE_V = r"otGreenDark,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"
GUIDE_G = r"otMuted,line width=0.6pt,dash pattern=on 2.5pt off 1.8pt"
C_A = r"otNavy,line width=1.2pt"
C_B = r"otOrange!85!black,line width=1.2pt"


def distribution(pka, nom_a, nom_b, xmin, xmax, xtick, largeur="6.4cm", lectures=(), vert_pka=False,
                 ytick="0,20,...,100", minor_y=1, pos_a=None, pos_b=None):
    opts = (AXES_BAS + f"width={largeur}, height=4.4cm, xmin={xmin}, xmax={xmax}, "
            f"xtick={{{xtick}}}, ytick={{{ytick}}}, minor y tick num={minor_y}, "
            r"xlabel={pH}, ylabel={\%}")
    corps = (f"\\addplot[{C_A}, domain={xmin}:{xmax}, samples=200] {{100/(1+10^(x-{pka}))}};\n"
             f"\\addplot[{C_B}, domain={xmin}:{xmax}, samples=200] {{100-100/(1+10^(x-{pka}))}};\n")
    pa = pos_a if pos_a is not None else xmin + 0.22 * (xmax - xmin)
    pb = pos_b if pos_b is not None else xmax - 0.22 * (xmax - xmin)
    corps += f"\\node[legN,anchor=south] at (axis cs:{pa},113) {{{nom_a}}};\n"
    corps += f"\\node[legO,anchor=south] at (axis cs:{pb},113) {{{nom_b}}};\n"
    g = GUIDE_V if vert_pka else GUIDE_G
    corps += f"\\draw[{g}] (axis cs:{pka},50) -- (axis cs:{pka},-7);\n"
    corps += f"\\fill[{'otGreenDark' if vert_pka else 'otInk'}] (axis cs:{pka},50) circle (1.9pt);\n"
    for x in lectures:
        y = 100 * frac_acide(x, pka)
        corps += (f"\\draw[{GUIDE_V}] (axis cs:{x},-7) -- (axis cs:{x},{y:.2f}) -- (axis cs:{xmin},{y:.2f});\n"
                  f"\\fill[otGreenDark] (axis cs:{x},{y:.2f}) circle (2.1pt);\n")
    return tikz(axe(opts, corps))


FIGURES["c_distribution"] = distribution(PKA_ETHANOIQUE, r"\cm{CH3COOH}", r"\cm{CH3COO-}", 0, 14,
                                         "0,2,...,14")
FIGURES["ex6_distribution"] = distribution(PKA_HCLO, r"\cm{HClO}", r"\cm{ClO-}", 4, 11, "4,5,...,11",
                                           largeur="6.8cm", ytick="0,10,...,100", minor_y=0)
FIGURES["ex6_distribution_cor"] = distribution(PKA_HCLO, r"\cm{HClO}", r"\cm{ClO-}", 4, 11, "4,5,...,11",
                                               largeur="6.8cm", ytick="0,10,...,100", minor_y=0,
                                               lectures=(7.2, 8.0), vert_pka=True)
FIGURES["ex10_lactique_cor"] = distribution(PKA_LACTIQUE, r"acide lactique AH", r"ion lactate A$^-$", 0, 8,
                                            "0,1,...,8", lectures=(2.9, 4.9), vert_pka=True,
                                            pos_a=2.3, pos_b=6.4)


# ====================================================================== glycine
def glycine():
    k1, k2 = 10 ** -GLY[0], 10 ** -GLY[1]
    d = f"(10^(-2*x)+{k1:.6e}*10^(-x)+{k1 * k2:.6e})"
    opts = (AXES_BAS + r"width=7.2cm, height=4.4cm, xmin=0, xmax=14, xtick={0,2,...,14}, "
            r"ytick={0,20,...,100}, minor y tick num=1, xlabel={pH}, ylabel={\%}")
    corps = (f"\\addplot[{C_A}, domain=0:14, samples=300] {{100*10^(-2*x)/{d}}};\n"
             f"\\addplot[otGreenDark,line width=1.2pt, domain=0:14, samples=300] {{100*{k1:.6e}*10^(-x)/{d}}};\n"
             f"\\addplot[{C_B}, domain=0:14, samples=300] {{100*{k1 * k2:.6e}/{d}}};\n")
    for x, n, c in ((1.2, 1, "otNavy"), (6.0, 2, "otGreenDark"), (12.8, 3, "otOrange!85!black")):
        corps += f"\\node[num,draw={c},text={c}] at (axis cs:{x},119) {{{n}}};\n"
    return tikz(axe(opts, corps))


FIGURES["ex12_glycine"] = glycine()


# ====================================================================== titrage (exercice 7)
def titrage(corrige=False):
    pts = serie(ph_ammoniac_par_acide, 0, 20, 0.05)
    coords = " ".join(f"({v:.2f},{p:.3f})" for v, p in pts)
    opts = (r"width=5.8cm, height=4.8cm, xmin=0, xmax=20, ymin=0, ymax=14, xtick={0,5,10,15,20}, "
            r"ytick={0,2,...,12}, minor x tick num=4, minor y tick num=1, "
            r"xlabel={$V_\mathrm{A}$ (mL)}, ylabel={pH}")
    corps = ""
    if corrige:
        corps += r"\fill[otRed!22] (axis cs:0,4.1) rectangle (axis cs:20,6.1);" + "\n"
        corps += (r"\node[legV,anchor=west,align=left] at (axis cs:20.6,5.1) "
                  r"{rouge de\\méthyle\\4,1 – 6,1};" + "\n")
    corps += f"\\addplot[otNavy,line width=1.1pt] coordinates {{{coords}}};\n"
    if corrige:
        phe = ph_ammoniac_par_acide(E7["cb"] * E7["vb"] / E7["ca"])
        corps += (f"\\draw[{GUIDE_V}] (axis cs:10,{phe:.3f}) -- (axis cs:10,0);\n"
                  f"\\draw[{GUIDE_V}] (axis cs:10,{phe:.3f}) -- (axis cs:0,{phe:.3f});\n"
                  f"\\fill[otGreenDark] (axis cs:10,{phe:.3f}) circle (2.3pt);\n")
    return tikz(axe(opts, corps))


FIGURES["ex7_titrage"] = titrage(False)
FIGURES["ex7_titrage_cor"] = titrage(True)
