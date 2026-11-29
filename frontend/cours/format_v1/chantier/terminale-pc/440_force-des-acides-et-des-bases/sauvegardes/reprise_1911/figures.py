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
