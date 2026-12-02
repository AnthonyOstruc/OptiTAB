# -*- coding: utf-8 -*-
"""Figures du quiz « Méthodes physiques d'analyse » (physique-chimie Terminale, notion 433).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Outils et styles du cours (../../figures/figures.py : axes otMes, spectres IR schématiques). Données dans POINTS,
recoupées par verif_quiz.py ; réponses en vert ; énoncés sans réponse ; aucun texte sur un trait.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig433_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
POINTS = {}


def etalonnage(k, cs, As, ymax, xmax, xtick, ytick, lecture, sous=False, unite=r"mmol$\cdot$L$^{-1}$"):
    """Droite d'étalonnage A = k c (c en mmol/L ou µmol/L), points de la gamme, lecture de la solution inconnue en vert."""
    pts = "".join(f"({c},{k * c:.3f})" for c in cs)
    c_lu = As / k
    return rf"""
\begin{{tikzpicture}}
\begin{{axis}}[otMes,xmajorgrids=false,xmin=0,xmax={xmax},ymin=0,ymax={ymax},xtick={{{xtick}}},ytick={{{ytick}}},
  xlabel={{$c$ ({unite})}},ylabel={{$A$}},
  xticklabel style={{/pgf/number format/fixed,/pgf/number format/precision=1}},
  yticklabel style={{/pgf/number format/fixed,/pgf/number format/precision=1}}]
\addplot[otNavy,line width=1.1pt,domain=0:{xmax * 0.96:.3f},samples=2] {{{k}*x}};
\addplot[only marks,mark=*,mark size=1.9pt,otInk] coordinates {{{pts}}};
\draw[guideV] (axis cs:0,{As}) -- (axis cs:{c_lu:.4f},{As}) -- (axis cs:{c_lu:.4f},0);
\fill[otGreenDark] (axis cs:{c_lu:.4f},{As}) circle (2.1pt);
\node[legV,anchor={'north' if sous else 'south'} west] at (axis cs:{xmax * 0.01:.4f},{As - ymax * 0.01 if sous else As + ymax * 0.01:.3f}) {{$A = {str(As).replace('.', '{,}')}$}};
\node[legV,anchor=south west,fill=white] at (axis cs:{c_lu + xmax * 0.012:.4f},{ymax * 0.03:.4f}) {{$c = {lecture}$}};
\end{{axis}}
\end{{tikzpicture}}"""


# --------------------------------------------------------------- a1 : cercle chromatique du cours (aide, sans réponse)
FIGURES["a1_enonce"] = _c.FIGURES["c_cercle"]

# --------------------------------------------------------------- a3 : gamme k = 1,80 L/mmol ; A_s = 0,495 -> c = 0,275 mmol/L
POINTS["a3"] = (1.80, 0.495)
FIGURES["a3_corrige"] = etalonnage(1.80, [0.1, 0.2, 0.3, 0.4, 0.5], 0.495, 1.05, 0.58, "0,0.1,0.2,0.3,0.4,0.5",
                                   "0,0.2,0.4,0.6,0.8,1", "0{,}275")

# --------------------------------------------------------------- c1 : spectre IR d'un alcool (propan-1-ol schématique)
IR_ALCOOL = [(3330, 170, 72), (2960, 45, 55), (2880, 35, 35), (1460, 22, 30), (1380, 18, 22), (1060, 28, 70), (970, 20, 30)]
POINTS["c1"] = IR_ALCOOL
t_oh = _c.t_ir(IR_ALCOOL, 3330)
FIGURES["c1_enonce"] = r"\begin{tikzpicture}" + "\n" + _c.axe_ir(IR_ALCOOL) + "\n" + r"\end{tikzpicture}"
FIGURES["c1_corrige"] = r"\begin{tikzpicture}" + "\n" + _c.axe_ir(
    IR_ALCOOL, extra=rf"\draw[otGreenDark,line width=1pt] (axis cs:3600,{t_oh - 6:.1f}) -- (axis cs:3060,{t_oh - 6:.1f});",
    etiquettes=[(3330, t_oh - 9, r"O{-}H lié (large)", "north", "legV")]) + "\n" + r"\end{tikzpicture}"

# --------------------------------------------------------------- épreuve : E124, k = 0,0260 L/µmol ; A = 0,468 -> 18,0 µmol/L
# (la lecture tombe entre deux étalons, pas sur un point de la gamme)
POINTS["ex"] = (0.0260, 0.468)
FIGURES["x3_corrige"] = etalonnage(0.0260, [5, 10, 15, 20, 25, 30], 0.468, 0.92, 33, "0,5,10,15,20,25,30",
                                   "0,0.2,0.4,0.6,0.8", "18{,}0", unite=r"$\mu$mol$\cdot$L$^{-1}$")

# ====================================================================== schémas ajoutés (consigne du 02/12 : schémas
# nécessaires dans les énoncés et les corrigés de physique-chimie)

# a2 : A = 1 -> 10 % de la lumière transmise (faisceaux d'épaisseurs proportionnelles)
FIGURES["a2_corrige"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
\draw[red!75!black,line width=6pt,-{Stealth[length=3.5mm,width=6mm]}] (0,0.75) -- (2.15,0.75);
\node[leg,anchor=south] at (1.0,1.1) {$I_0$ : $100\ \%$};
\pic at (3.0,0) {cuve={liquide=otNavy!35}};
\draw[red!75!black,line width=0.9pt,-{Stealth[length=2mm,width=2.4mm]}] (3.85,0.75) -- (5.9,0.75);
\node[legV,anchor=south] at (4.9,1.1) {$I = 0{,}10\,I_0$ : $10\ \%$};
\node[leg,text=otGreenDark,anchor=north] at (3.0,-0.12) {$A = 1$ : $\dfrac{I_0}{I} = 10^{1}$};
\end{tikzpicture}"""

# b1 : montage de mesure de la conductance (mesures de l'énoncé) ; b2 : même montage, tension alternative en vert
_MONTAGE_G = _c.FIGURES["c_montage_conductance"]
for _a, _b in ((r"{ampèremètre : $I$}", r"{ampèremètre : $I = 2{,}5$ mA}"),
               (r"{voltmètre : $U$}", r"{voltmètre : $U = 1{,}00$ V}")):
    assert _a in _MONTAGE_G, _a
    _MONTAGE_G = _MONTAGE_G.replace(_a, _b)
FIGURES["b1_enonce"] = _MONTAGE_G
_gen = r"\node[leg,anchor=east,align=right] at (0.55,4.0) {générateur\\de tension\\alternative};"
assert _gen in _c.FIGURES["c_montage_conductance"]
FIGURES["b2_corrige"] = _c.FIGURES["c_montage_conductance"].replace(
    _gen, r"\node[leg,text=otGreenDark,anchor=east,align=right] at (0.55,4.0) {tension\\alternative :\\évite\\l'électrolyse};")

# c3, c4 : zones de la table infrarouge (une ligne par liaison) et nombre d'onde calculé en c3
_ZIR = [(r"O{-}H d'acide", 2500, 3200), (r"N{-}H d'amine", 3100, 3500), (r"C{-}H d'aldéhyde", 2650, 2800),
        (r"C{=}O d'ester", 1700, 1740)]
POINTS["zir"] = _ZIR
_X = lambda s: (4000 - s) / 3500 * 5.4  # noqa: E731
_o = [r"\begin{tikzpicture}[x=1cm,y=1cm]",
      r"\draw[otInk,line width=0.7pt,-{Stealth[length=2mm]}] (0,0) -- (5.8,0);",
      r"\node[leg,anchor=west] at (5.85,0) {$\sigma$ (cm$^{-1}$)};"]
for s in range(4000, 499, -500):
    _o.append(f"\\draw[otInk,line width=0.6pt] ({_X(s):.3f},0) -- ({_X(s):.3f},-0.08);")
    if s % 1000 == 0:
        _o.append(f"\\node[leg,anchor=north,font=\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont] at ({_X(s):.3f},-0.1) {{{s}}};")
for k, (nom, lo, hi) in enumerate(_ZIR):
    y = 2.4 - 0.6 * k
    _o.append(f"\\filldraw[fill=otGreen!30,draw=otGreenDark,line width=0.6pt] ({_X(hi):.3f},{y - 0.16:.2f}) rectangle ({_X(lo):.3f},{y + 0.16:.2f});")
    _o.append(f"\\node[leg,anchor=east] at (-0.15,{y:.2f}) {{{nom}}};")
    _o.append(f"\\draw[otRule,line width=0.4pt] (-0.1,{y:.2f}) -- ({_X(hi) - 0.08:.3f},{y:.2f});")
_s3 = 1 / 5.80e-4
_o += [f"\\draw[otGreenDark,line width=0.8pt,dash pattern=on 2.5pt off 1.8pt] ({_X(_s3):.3f},0) -- ({_X(_s3):.3f},2.9);",
       f"\\node[legV,anchor=south] at ({_X(_s3):.3f},2.92) {{$\\sigma = 1\\,724$ cm$^{{-1}}$}};",
       r"\end{tikzpicture}"]
FIGURES["c34_corrige"] = "\n".join(_o)

# épreuve : spectre d'absorption du ponceau 4R (E124), λmax = 507 nm ; corrigés x1 (λmax) et x2 (cercle)
UV_E124 = [(507, 52, 0.80), (395, 30, 0.07)]
LMAX_E124 = _c.lambda_max(UV_E124, 380, 750)
AMAX_E124 = _c.a_uv(UV_E124, LMAX_E124)
POINTS["e124"] = (LMAX_E124, AMAX_E124)


def spectre_e124(corrige):
    rep = ""
    if corrige:
        rep = (f"\\draw[guideV] (axis cs:{LMAX_E124},0) -- (axis cs:{LMAX_E124},{AMAX_E124:.3f});\n"
               f"\\fill[otGreenDark] (axis cs:{LMAX_E124},{AMAX_E124:.3f}) circle (1.8pt);\n"
               f"\\node[legV,anchor=west] at (axis cs:{LMAX_E124 + 14},{AMAX_E124 + 0.03:.3f}) {{$\\lambda_{{\\max}} = 507$ nm}};\n")
    return rf"""
\begin{{tikzpicture}}
\begin{{axis}}[otUV,xmin=380,xmax=760,ymax=1.0,xtick={{400,450,500,550,600,650,700,750}},ytick={{0,0.2,0.4,0.6,0.8}},
  minor xtick={{425,475,525,575,625,675,725}},
  xticklabel style={{yshift=-1.6mm}},yticklabel style={{/pgf/number format/fixed,/pgf/number format/precision=1}},
  grid=both,grid style={{otRule!70,line width=0.3pt}},minor grid style={{otRule!45,line width=0.25pt}}]
{_c.bande_visible(380, 750, -0.06, -0.022)}
\addplot[otNavy,line width=1.2pt,domain=380:750] {{{_c.bandes_uv(UV_E124)}}};
{rep}
\end{{axis}}
\end{{tikzpicture}}"""


FIGURES["ex_enonce"] = spectre_e124(False)
FIGURES["x1_corrige"] = spectre_e124(True)
FIGURES["x2_corrige"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
\foreach \a/\c in {90/red!80,150/magenta!75,210/blue!75,270/cyan!70,330/green!65!black,30/yellow!85!orange}{%
  \fill[\c] (0,0) -- (\a-30:1.55) arc[start angle=\a-30,end angle=\a+30,radius=1.55] -- cycle;}
\fill[white] (0,0) circle (0.5);
\draw[otInk,line width=1.1pt,-{Stealth[length=2.4mm]}] (300:1.25) -- (120:1.25);
\fill[otInk] (300:1.25) circle (0.07);
\node[leg,font=\otMedium\fontsize{9}{10}\selectfont,anchor=south] at (90:1.6) {rouge};
\node[leg,font=\otMedium\fontsize{9}{10}\selectfont,anchor=north] at (270:1.6) {cyan};
\node[leg,font=\otMedium\fontsize{9}{10}\selectfont,anchor=west] at (1.62,0.9) {jaune};
\node[leg,font=\otMedium\fontsize{9}{10}\selectfont,anchor=west] at (1.62,-0.9) {vert};
\node[leg,font=\otMedium\fontsize{9}{10}\selectfont,anchor=east] at (-1.62,-0.9) {bleu};
\node[leg,font=\otMedium\fontsize{9}{10}\selectfont,anchor=east] at (-1.62,0.9) {magenta};
\node[legO,anchor=north west,align=left] at (0.75,-1.75) {absorbée :\\vers $507$ nm (bleu-vert)};
\node[leg,text=otGreenDark,anchor=south east,align=right] at (-0.75,1.75) {transmise et perçue :\\rouge};
\end{tikzpicture}"""
