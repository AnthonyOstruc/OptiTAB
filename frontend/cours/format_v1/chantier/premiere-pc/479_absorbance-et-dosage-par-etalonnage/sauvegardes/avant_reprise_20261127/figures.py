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


# ====================================================================== mise à niveau du 2026-11-20 : un schéma par énoncé et par corrigé
def spectro(lam="$525$ nm", cuve="$\\ell = 1{,}00$ cm", affiche="$A$"):
    """Chaîne de mesure d'un spectrophotomètre, vue de dessus."""
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=yellow!40,draw=otInk!70,line width=0.6pt] (0,0) circle (0.28);\n\\node[leg,anchor=north] at (0,-0.35) {lampe};\n"
    s += "\\filldraw[fill=otInk!10,draw=otInk!70,line width=0.6pt] (1.0,-0.35) rectangle (2.4,0.35);\n"
    s += f"\\node[leg,anchor=north,align=center] at (1.7,-0.4) {{sélection\\\\de $\\lambda$ :\\\\{lam}}};\n"
    s += "\\filldraw[fill=otNavy!25,draw=otInk!70,line width=0.6pt] (3.45,-0.45) rectangle (3.95,0.45);\n"
    s += f"\\node[leg,anchor=north,align=center] at (3.7,-0.5) {{cuve\\\\{cuve}}};\n"
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (5.0,-0.3) rectangle (5.5,0.3);\n\\node[leg,anchor=south] at (5.25,0.35) {détecteur};\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.6pt] (6.1,-0.3) rectangle (6.9,0.3);\n"
    s += f"\\node[leg] at (6.5,0) {{{affiche}}};\n\\node[leg,anchor=north] at (6.5,-0.35) {{affichage}};\n"
    s += "\\draw[otOrange!80!black,line width=1.2pt,-{Stealth[length=2mm]}] (0.3,0) -- (1.0,0);\n"
    s += "\\draw[otNavy,line width=1.2pt,-{Stealth[length=2mm]}] (2.4,0) -- (3.45,0);\n"
    s += "\\draw[otNavy!60,line width=0.9pt,-{Stealth[length=2mm]}] (3.95,0) -- (5.0,0);\n"
    s += "\\draw[otInk!70,line width=0.6pt] (5.5,0) -- (6.1,0);\n"
    s += "\\node[legN,anchor=south] at (2.9,0.05) {$I_0$};\n\\node[legN,anchor=south] at (4.45,0.05) {$I$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en2_cuve"] = spectro(lam="$525$ nm", cuve="$\\ell = 1{,}00$ cm", affiche="$A$")
FIGURES["en5_spectro"] = spectro(lam="$430$ ou $480$ nm", cuve="$\\ell = 1{,}00$ cm", affiche="$A$")
FIGURES["en6_spectro"] = spectro(lam="fixée", cuve="$\\ell = 1{,}00$ cm", affiche="$A$")

# exercice 2 : droite A = ε ℓ c (c en 10^-4 mol/L)
FIGURES["ex2_cor"] = etalonnage([(2.0, 0.46)], 0.23, 4.4, 1.0, "0,1,...,4", "0,0.2,...,1",
                                r"$c$ ($10^{-4}$ mol/L)", r"$A$", lecture=(0.69, 3.0, "$A = 0{,}69$ : $c = 3{,}0$"))


def gamme(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += ("\\fill[blue!45] (-0.45,0) rectangle (0.45,0.75);\n"
          "\\draw[otInk!70,line width=0.8pt] (-0.45,1.1) -- (-0.45,0) -- (0.45,0) -- (0.45,1.1);\n"
          "\\node[leg,anchor=north,align=center] at (0,-0.05) {solution mère\\\\$c_0 = 1{,}00 \\times 10^{-3}$};\n")
    concs = [("1{,}0", 10, "5{,}0"), ("2{,}0", 20, "10{,}0"), ("4{,}0", 40, "20{,}0"), ("6{,}0", 60, "30{,}0")]
    for i, (c, teinte, v) in enumerate(concs):
        x = 2.1 + 1.2 * i
        s += f"\\fill[blue!{teinte * 0.7:.0f}] ({x:.2f},0.42) circle (0.4);\n\\fill[blue!{teinte * 0.7:.0f}] ({x - 0.08:.2f},0.7) rectangle ({x + 0.08:.2f},1.3);\n"
        s += (f"\\draw[otInk!70,line width=0.7pt] ({x - 0.08:.2f},1.6) -- ({x - 0.08:.2f},0.8) arc[start angle=101.5,end angle=438.5,radius=0.4] "
              f"-- ({x + 0.08:.2f},1.6);\n")
        s += f"\\draw[otOrange!85!black,line width=0.8pt] ({x - 0.15:.2f},1.3) -- ({x + 0.15:.2f},1.3);\n"
        s += f"\\node[leg,anchor=north] at ({x:.2f},-0.05) {{${c}$}};\n"
        if cor:
            s += f"\\node[legV,anchor=south] at ({x:.2f},1.65) {{${v}$\\\\mL}};\n"
    s += "\\node[legG,anchor=north west] at (1.6,-0.5) {étalons de $50{,}0$ mL (concentrations en $10^{-4}$ mol/L)};\n"
    if cor:
        s += "\\node[legV,anchor=south east] at (1.45,1.65) {$V_0$ :};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_gamme"] = gamme()
FIGURES["ex3_cor"] = gamme(cor=True)


# exercice 5 : spectre de la tartrazine (c = 2,0 × 10^-5 mol/L, ℓ = 1,00 cm)
LARG5 = 50 / (-__import__("math").log(6.0e3 / 2.68e4)) ** 0.5     # largeur telle que ε(480)/ε(430) = 6,0e3 / 2,68e4
FIGURES["ex5_cor"] = tikz(axe(
    "width=6.6cm, height=4.4cm, xmin=380, xmax=600, ymin=0, ymax=0.7, xtick={400,450,...,600}, ytick={0,0.2,...,0.6}, "
    "minor y tick num=1, " + GRILLE + r"yticklabel style={/pgf/number format/fixed}, xlabel={$\lambda$ (nm)}, ylabel={$A$}",
    f"\\addplot[otNavy,line width=1.3pt,domain=380:600,samples=150] {{0.536*exp(-((x-430)/{LARG5:.3f})^2)}};\n"
    f"\\draw[{LECT}] (axis cs:430,0) -- (axis cs:430,0.536);\n\\fill[otGreenDark] (axis cs:430,0.536) circle (2.2pt);\n"
    f"\\draw[{LECT}] (axis cs:480,0) -- (axis cs:480,0.12);\n\\fill[otGreenDark] (axis cs:480,0.12) circle (2.2pt);\n"
    "\\node[legV,anchor=south west] at (axis cs:436,0.55) {$430$ nm : $A = 0{,}54$};\n"
    "\\node[legV,anchor=south west] at (axis cs:486,0.13) {$480$ nm : $A = 0{,}12$};\n"))


def conductimetre(affiche):
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otNavy!10] (0,0) rectangle (1.6,1.0);\n\\draw[otInk!70,line width=0.8pt] (0,1.5) -- (0,0) -- (1.6,0) -- (1.6,1.5);\n"
    s += "\\filldraw[fill=otInk!40,draw=otInk!70,line width=0.5pt] (0.55,0.2) rectangle (0.62,0.85) (0.98,0.2) rectangle (1.05,0.85);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (0.58,0.85) -- (0.58,1.9) -- (1.02,1.9) -- (1.02,0.85);\n"
    s += "\\draw[otInk!70,line width=0.8pt] (0.8,1.9) -- (0.8,2.2) -- (2.6,2.2) -- (2.6,1.7);\n"
    s += "\\filldraw[fill=otInk!12,draw=otInk!70,line width=0.7pt,rounded corners=2pt] (2.0,0.6) rectangle (4.6,1.7);\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] (2.2,0.9) rectangle (4.4,1.5);\n"
    s += f"\\node[font=\\otRegular\\fontsize{{9}}{{10}}\\selectfont] at (3.3,1.2) {{{affiche}}};\n"
    s += "\\node[leg,anchor=north] at (0.8,-0.05) {cellule de mesure};\n\\node[leg,anchor=north] at (3.3,0.55) {conductimètre};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en7_conductimetre"] = conductimetre("$0{,}440$ mS/cm")
FIGURES["en10_conductimetre"] = conductimetre("$0{,}387$ mS/cm")

# exercice 8 : moindres carrés
K8 = sum(c * a for c, a in PTS4) / sum(c * c for c, a in PTS4)
FIGURES["en8_points"] = etalonnage(PTS4, 0.0268, 55, 1.5, "0,10,...,50", "0,0.25,...,1.5", r"$c$ ($\mu$mol/L)", r"$A$",
                                   droite=False)


def residus():
    corps = "\\draw[otInk!70,line width=0.6pt] (axis cs:0,0) -- (axis cs:55,0);\n"
    for c, a in PTS4:
        e = a - K8 * c
        corps += f"\\draw[otNavy,line width=1.6pt] (axis cs:{c},0) -- (axis cs:{c},{e:.5f});\n\\fill[otNavy] (axis cs:{c},{e:.5f}) circle (2pt);\n"
    return tikz(axe(
        "width=6.6cm, height=4.0cm, axis lines=left, scaled y ticks=false, xmin=0, xmax=55, ymin=-0.006, ymax=0.006, "
        "xtick={0,10,...,50}, ytick={-0.005,0,0.005}, yticklabels={$-0{,}005$,$0$,$0{,}005$}, " + GRILLE +
        r"xlabel={$c$ ($\mu$mol/L)}, ylabel={écart $A_i - k\,c_i$}", corps))


FIGURES["ex8_cor"] = residus()


def chaine_dilution(etapes):
    s = "\\begin{tikzpicture}\n"
    for i, txt in enumerate(etapes):
        s += f"\\node[draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=3pt,font=\\otRegular\\fontsize{{9.5}}{{11.5}}\\selectfont,align=center,inner sep=4pt,minimum width=2.2cm] (d{i}) at ({3.15 * i},0) {{{txt}}};\n"
    for i in range(len(etapes) - 1):
        s += f"\\draw[otGreenDark,line width=1.0pt,-{{Stealth[length=2.3mm]}}] (d{i}.east) -- (d{i + 1}.west);\n"
    return s + "\\end{tikzpicture}"


FIGURES["en9_dilution"] = chaine_dilution(["antiseptique\\\\$10$ g/L annoncés", "dilution\\\\au centième", "absorbance\\\\à $450$ nm"])
FIGURES["en12_dilution"] = chaine_dilution(["eau de mer", "dilution\\\\au centième", "conductivité\\\\à $25$ °C"])

FIGURES["ex10_cor"] = etalonnage([(1, 0.126), (2, 0.251), (3, 0.378), (4, 0.503), (5, 0.629)], 0.1257, 5.5, 0.72,
                                 "0,1,...,5", "0,0.2,...,0.6", r"$c$ (mmol/L)", r"$\sigma$ (mS/cm)",
                                 lecture=(0.387, 3.08, "$c = 3{,}08$"), largeur=6.2)
FIGURES["ex11_cor"] = spectre(630, 0.52, 45, "", 0.66, "0,0.1,...,0.6").replace(
    "\\end{tikzpicture}",
    "\\node[legV,anchor=north west,align=left] at ([yshift=-0.85cm]current axis.south west) "
    "{lecture : $A = 0{,}52$ à $630$ nm,\\\\d’où $c = 4{,}0 \\times 10^{-6}$ mol/L};\n\\end{tikzpicture}")
FIGURES["ex12_cor"] = etalonnage([(1, 0.126), (2, 0.251), (3, 0.378), (4, 0.503), (5, 0.629)], 0.126, 6.6, 0.9,
                                 "0,1,...,6", "0,0.2,...,0.8", r"$c$ (mmol/L)", r"$\sigma$ (mS/cm)",
                                 lecture=(0.755, 6.0, "$c = 6{,}0$"), largeur=6.2)
