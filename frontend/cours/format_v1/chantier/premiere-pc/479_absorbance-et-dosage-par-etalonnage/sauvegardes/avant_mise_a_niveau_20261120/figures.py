# -*- coding: utf-8 -*-
"""Figures de la notion « Absorbance et dosage par étalonnage » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Spectres et droites d'étalonnage calculés ; mesures en bleu marine, lectures des corrigés en vert.
"""

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
}
"""

FIGURES = {}


def axe(options, corps):
    return (r"\begin{axis}[otWeb, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
            + options + "]\n" + corps + "\\end{axis}\n")


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


GRILLE = r"grid=both, minor grid style={otRule!45,line width=0.25pt}, "
LECT = r"otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt"


# ====================================================================== spectres d'absorption
def spectre(lmax, amax, larg, titre, ymax, yticks):
    corps = (f"\\addplot[otNavy,line width=1.3pt,domain=400:750,samples=150] {{{amax}*exp(-((x-{lmax})/{larg})^2)}};\n"
             f"\\draw[{LECT}] (axis cs:{lmax},0) -- (axis cs:{lmax},{amax});\n"
             f"\\node[legV,anchor=south,fill=white] at (axis cs:{lmax},{amax * 1.04:.3f}) {{$\\lambda_{{\\max}} = {lmax}$ nm}};\n")
    if titre:
        corps += f"\\node[legG,anchor=north west,align=left] at (axis cs:408,{ymax * 0.97:.3f}) {{{titre}}};\n"
    return tikz(axe(
        f"width=6.6cm, height=4.4cm, xmin=400, xmax=750, ymin=0, ymax={ymax}, xtick={{400,450,...,750}}, "
        f"ytick={{{yticks}}}, minor y tick num=1, " + GRILLE +
        r"yticklabel style={/pgf/number format/fixed}, xlabel={$\lambda$ (nm)}, ylabel={$A$}", corps))


FIGURES["c_spectre"] = spectre(630, 1.0, 45, "bleu brillant\\\\(E133)", 1.25, "0,0.25,...,1")
FIGURES["ex1_spectre"] = spectre(525, 0.80, 38, "", 1.0, "0,0.2,...,0.8")
FIGURES["ex11_spectre"] = spectre(630, 0.52, 45, "", 0.66, "0,0.1,...,0.6")


# ====================================================================== cercle chromatique
def cercle():
    couleurs = [(0, "red!80", "rouge", "west"), (60, "yellow!85!orange", "jaune", "south west"),
                (120, "green!60!black", "vert", "south east"), (180, "cyan!85!blue", "cyan", "east"),
                (240, "blue!75", "bleu", "north east"), (300, "magenta!85", "magenta", "north west")]
    s = "\\begin{tikzpicture}\n"
    for a, col, nom, anc in couleurs:
        s += (f"\\fill[{col}] (0,0) -- ({a - 30}:1.25) arc[start angle={a - 30},end angle={a + 30},radius=1.25] -- cycle;\n")
    s += "\\draw[white,line width=1.2pt] (0,0) circle (1.25);\n"
    for a, col, nom, anc in couleurs:
        s += f"\\node[leg,anchor={anc}] at ({a}:1.38) {{{nom}}};\n"
    s += "\\fill[white] (0,0) circle (0.42);\n"
    s += "\\draw[otInk,line width=0.9pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (120:0.47) -- (300:0.47);\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_cercle"] = cercle()


# ====================================================================== droites d'étalonnage
def etalonnage(pts, k, xmax, ymax, xticks, yticks, xlabel, ylabel, lecture=None, droite=True, fin=None,
               ecart=None, nb_dec=2, largeur=6.6):
    corps = ""
    if droite:
        xf = fin if fin is not None else xmax * 0.97
        corps += f"\\addplot[otNavy,line width=1.0pt,domain=0:{xf},samples=2] {{{k}*x}};\n"
    for x, y in pts:
        corps += f"\\fill[otNavy] (axis cs:{x},{y}) circle (2.1pt);\n"
    if ecart:
        x, y = ecart
        corps += f"\\fill[otOrange!85!black] (axis cs:{x},{y}) circle (2.4pt);\n"
        corps += f"\\node[legO,anchor=north west,fill=white] at (axis cs:{x * 0.83:.3f},{y * 0.86:.3f}) {{écart à la loi}};\n"
    if lecture:
        ya, xa, txt = lecture
        corps += (f"\\draw[{LECT}] (axis cs:0,{ya}) -- (axis cs:{xa},{ya}) -- (axis cs:{xa},0);\n"
                  f"\\fill[otGreenDark] (axis cs:{xa},{ya}) circle (2.2pt);\n"
                  f"\\node[legV,anchor=south west,fill=white] at (axis cs:{xa + xmax * 0.02:.4f},{ya - ymax * 0.15:.4f}) {{{txt}}};\n")
    return tikz(axe(
        f"width={largeur}cm, height=4.4cm, xmin=0, xmax={xmax}, ymin=0, ymax={ymax}, xtick={{{xticks}}}, "
        f"ytick={{{yticks}}}, minor x tick num=1, minor y tick num=1, " + GRILLE +
        r"yticklabel style={/pgf/number format/fixed}, xticklabel style={/pgf/number format/fixed}, "
        f"xlabel={{{xlabel}}}, ylabel={{{ylabel}}}", corps))


# cours : permanganate
FIGURES["c_etalonnage"] = etalonnage([(50, 0.12), (100, 0.23), (200, 0.46), (300, 0.69)], 0.0023, 330, 0.8,
                                     "0,50,...,300", "0,0.2,...,0.8", r"$c$ ($\mu$mol/L)", r"$A$",
                                     lecture=(0.35, 152, "$A = 0{,}35$ : $c \\approx 152$"))
# cours : chlorure de sodium
FIGURES["c_kohlrausch"] = etalonnage([(1, 0.126), (2, 0.251), (3, 0.378), (4, 0.503), (5, 0.629)], 0.1257, 5.5, 0.72,
                                     "0,1,...,5", "0,0.2,...,0.6", r"$c$ (mmol/L)", r"$\sigma$ (mS/cm)",
                                     lecture=(0.315, 2.5, "$\\sigma = 0{,}315$ : $c = 2{,}5$"), largeur=6.2)
# exercice 4 : tartrazine
PTS4 = [(10, 0.27), (20, 0.54), (30, 0.80), (40, 1.07), (50, 1.34)]
FIGURES["ex4_gamme"] = etalonnage(PTS4, 0.0268, 55, 1.5, "0,10,...,50", "0,0.25,...,1.5",
                                  r"$c$ ($\mu$mol/L)", r"$A$", droite=False)
FIGURES["ex4_cor"] = etalonnage(PTS4, 0.0268, 55, 1.5, "0,10,...,50", "0,0.25,...,1.5",
                                r"$c$ ($\mu$mol/L)", r"$A$", lecture=(0.67, 25, "$c = 25{,}0$"))
# exercice 6 : domaine de validité
FIGURES["ex6_cor"] = etalonnage([(0.10, 0.12), (0.20, 0.24), (0.40, 0.48), (0.80, 0.95)], 1.2, 1.75, 2.2,
                                "0,0.4,...,1.6", "0,0.5,...,2", r"$c$ (mmol/L)", r"$A$", fin=1.72,
                                ecart=(1.60, 1.62))
# exercice 7 : bouillon salé
FIGURES["ex7_cor"] = etalonnage([(1, 0.126), (2, 0.251), (3, 0.378), (4, 0.503), (5, 0.629)], 0.1257, 5.5, 0.72,
                                "0,1,...,5", "0,0.2,...,0.6", r"$c$ (mmol/L)", r"$\sigma$ (mS/cm)",
                                lecture=(0.440, 3.5, "$c = 3{,}50$"), largeur=6.2)
# exercice 9 : Bétadine
FIGURES["ex9_cor"] = etalonnage([(0.2, 0.15), (0.4, 0.30), (0.6, 0.45), (0.8, 0.60), (1.0, 0.75)], 0.75, 1.1, 0.85,
                                "0,0.2,...,1", "0,0.2,...,0.8", r"$c$ (mmol/L)", r"$A$",
                                lecture=(0.30, 0.40, "$c = 0{,}40$"))
