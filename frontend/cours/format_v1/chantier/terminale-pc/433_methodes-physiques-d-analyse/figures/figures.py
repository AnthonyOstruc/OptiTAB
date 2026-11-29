# -*- coding: utf-8 -*-
"""Figures de la notion « Méthodes physiques d'analyse » (Terminale, physique-chimie), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Repris et adapté du livre OptiTAB de physique-chimie de Terminale
(livre/livre-physique/livre-pc-terminale : figures/02-*.tex, réglages de pc-livre.sty :
verrerie en « pics », spectres \\bandeIR / \\bandeUV). Préambule chimie (mhchem, \\cm)
repris de la notion 432. Polices agrandies pour le téléphone (figure affichée à la
moitié de ses pixels : 10 pt dans la figure = texte du site).
Énoncés : figure sans la réponse ; corrigés : éléments de réponse en vert (otGreenDark).
Toutes les données tracées sont celles des énoncés (contrôlées dans verif_433.py).
"""
import math

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
% formules chimiques en mode mathématique (Libertinus, comme MathJax sur le site)
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\definecolor{otNavyDark}{HTML}{122A66}
\colorlet{otGreenTint}{otGreen!13}
\colorlet{otNavyTint}{otNavy!6}
\colorlet{pcEau}{otNavy!9}
\colorlet{pcViolet}{magenta!55!otNavy!55}
% ------------------------------------------------------------ styles
\tikzset{
  leg/.style={font=\otRegular\fontsize{8.5}{10.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legP/.style={font=\otRegular\fontsize{8}{9.5}\selectfont,text=otMuted,inner sep=1.2pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legO/.style={leg,text=otOrange!75!black},
  titreF/.style={font=\otMedium\fontsize{9}{11}\selectfont,text=otInk,inner sep=1.4pt},
  fil/.style={draw=otMuted,line width=0.45pt},
  pcVerre/.style={draw=otNavy,line width=0.7pt,line join=round,line cap=round},
  pcSurface/.style={draw=otNavy!45,line width=0.4pt},
  pcAppareil/.style={draw=otInk!75,line width=0.6pt,fill=otRule!35,line join=round},
  pcFil/.style={draw=otInk!70,line width=0.8pt,line cap=round},
  boite/.style={draw=otInk!70,fill=otRule!35,line width=0.6pt,rounded corners=1.2mm,align=center,
    font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk,inner sep=1.2mm},
  guideO/.style={otOrange!90!black,line width=0.7pt,dash pattern=on 2.5pt off 1.6pt},
  guideV/.style={otGreenDark,line width=0.75pt,dash pattern=on 2.5pt off 1.6pt},
  mesure/.style={circle,fill=otInk,inner sep=0pt,minimum size=4pt},
}
% ------------------------------------------------------------ verrerie (d'après pc-livre.sty)
\pgfkeys{/pc/.is family,/pc,
  largeur/.store in=\pcL,hauteur/.store in=\pcH,niveau/.store in=\pcN,
  liquide/.store in=\pcC,texte/.store in=\pcT}
\newcommand{\pcDefauts}[1]{\pgfkeys{/pc,largeur=1.6,hauteur=2,niveau=1.1,liquide=pcEau,texte={},#1}}
\tikzset{
  pics/becher/.style={code={%
    \pcDefauts{#1}%
    \pgfmathsetmacro\pcl{\pcL/2}%
    \fill[\pcC] ({-\pcl+0.05},\pcN) -- ({-\pcl+0.05},0.15) arc[start angle=180,end angle=270,radius=0.1]
      -- ({\pcl-0.15},0.05) arc[start angle=270,end angle=360,radius=0.1] -- ({\pcl-0.05},\pcN) -- cycle;
    \draw[pcSurface] ({-\pcl+0.05},\pcN) -- ({\pcl-0.05},\pcN);
    \draw[pcVerre] ({-\pcl-0.15},{\pcH+0.07}) -- ({-\pcl},{\pcH-0.1}) -- ({-\pcl},0.14)
      arc[start angle=180,end angle=270,radius=0.14] -- ({\pcl-0.14},0)
      arc[start angle=270,end angle=360,radius=0.14] -- ({\pcl},\pcH) -- ++(0.07,0.05);}},
  pics/becher/.default={},
  pics/erlen/.style={code={%
    \pcDefauts{hauteur=2.4,niveau=0.7,#1}%
    \def\pcErlContour{(-0.24,\pcH) -- (-0.24,1.55) -- (-0.92,0.16) .. controls (-0.98,0.03) and (-0.9,0) .. (-0.78,0)
      -- (0.78,0) .. controls (0.9,0) and (0.98,0.03) .. (0.92,0.16) -- (0.24,1.55) -- (0.24,\pcH)}%
    \begin{scope}\clip \pcErlContour -- cycle; \fill[\pcC] (-1,0) rectangle (1,\pcN);\end{scope}
    \draw[pcVerre] \pcErlContour;}},
  pics/erlen/.default={},
  pics/bulles/.style={code={%
    \foreach \bx/\by/\br in {0/0/0.06,0.22/0.18/0.05,-0.2/0.26/0.045,0.08/0.42/0.055,-0.1/0.56/0.04,0.25/0.52/0.04}{%
      \draw[otNavy!60,line width=0.4pt,fill=white] (\bx,\by) circle (\br);}}},
  pics/afficheur/.style={code={%
    \pcDefauts{largeur=2.1,hauteur=1.35,texte={7,00},#1}%
    \pgfmathsetmacro\pcl{\pcL/2}%
    \filldraw[pcAppareil,rounded corners=1.5mm] ({-\pcl},0) rectangle ({\pcl},\pcH);
    \filldraw[fill=otNavyDark,draw=otInk,line width=0.5pt,rounded corners=0.6mm]
      ({-\pcl+0.16},{\pcH-0.64}) rectangle ({\pcl-0.16},{\pcH-0.13});
    \node[text=white,font=\otMedium\fontsize{9.5}{10}\selectfont] at (0,{\pcH-0.385}) {\pcT};
    \foreach \xx in {-0.4,0,0.4}{\filldraw[fill=white,draw=otInk!70,line width=0.4pt] (\xx,0.28) circle (0.08);}}},
  pics/afficheur/.default={},
  pics/cuve/.style={code={%
    \pcDefauts{hauteur=1.5,niveau=1.1,#1}%
    \fill[\pcC] (-0.42,0.06) rectangle (0.42,\pcN);
    \draw[pcSurface] (-0.42,\pcN) -- (0.42,\pcN);
    \draw[pcVerre] (-0.48,\pcH) -- (-0.48,0) -- (0.48,0) -- (0.48,\pcH);
    \draw[otNavy!45,line width=0.4pt] (-0.42,0.06) -- (-0.42,\pcH) (0.42,0.06) -- (0.42,\pcH);}},
  pics/cuve/.default={},
}
% appareil rond (A, V, générateur)
\newcommand{\pcRond}[2]{%
  \filldraw[fill=white,draw=otInk!80,line width=0.75pt] #1 circle (0.36);
  \node[font=\otMedium\fontsize{10}{11}\selectfont,text=otInk] at #1 {#2};}
% ------------------------------------------------------------ spectres
\newcommand{\bandeIR}[3]{-(#3)*exp(-min(((x-(#1))/(#2))^2,60))}
\newcommand{\bandeUV}[3]{+(#3)*exp(-min(((x-(#1))/(#2))^2,60))}
\pgfplotsset{
  otIR/.style={scale only axis,width=66mm,height=25mm,xmin=500,xmax=4000,x dir=reverse,ymin=0,ymax=110,
    axis lines=box,axis line style={otMuted,line width=0.5pt},
    xtick={4000,3500,3000,2500,2000,1500,1000,500},ytick={0,50,100},
    xticklabels={4\,000,,3\,000,,2\,000,,1\,000,},
    tick style={otMuted,line width=0.45pt},major tick length=2.5pt,tick align=outside,
    xtick pos=bottom,ytick pos=left,
    ticklabel style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted},
    /pgf/number format/use comma,/pgf/number format/1000 sep={\,},
    xlabel={nombre d'onde $\sigma$ (cm$^{-1}$)},ylabel={$T$ (\%)},
    label style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk},
    every axis y label/.style={at={(axis description cs:-0.1,0.5)},rotate=90,anchor=south},
    every axis x label/.style={at={(axis description cs:0.5,-0.2)},anchor=north},
    title style={font=\otMedium\fontsize{9}{11}\selectfont,text=otInk,yshift=-1.2mm},
    domain=500:4000,samples=701,clip=true},
  otSpectre/.style={otNavy,line width=0.8pt},
  otUV/.style={scale only axis,width=62mm,height=32mm,ymin=0,
    axis lines=left,axis line style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
    tick style={otMuted,line width=0.45pt},major tick length=2.5pt,
    ticklabel style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted},
    /pgf/number format/use comma,/pgf/number format/1000 sep={\,},
    xlabel={$\lambda$ (nm)},ylabel={$A$},
    label style={font=\normalsize,text=otInk},
    every axis x label/.style={at={(axis description cs:1,0)},anchor=west,xshift=1.5mm},
    every axis y label/.style={at={(axis description cs:0,1)},anchor=south,yshift=1mm},
    samples=351,clip=false},
  otMes/.style={scale only axis,width=60mm,height=42mm,
    axis lines=left,axis line style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
    grid=major,grid style={otRule!80,line width=0.35pt},
    tick style={otMuted,line width=0.45pt},major tick length=2.5pt,
    ticklabel style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted},
    /pgf/number format/use comma,/pgf/number format/1000 sep={\,},
    label style={font=\normalsize,text=otInk},
    every axis x label/.style={at={(axis description cs:1,0)},anchor=north east,yshift=-6mm},
    every axis y label/.style={at={(axis description cs:0,1)},anchor=south west,xshift=-2mm,yshift=1.5mm},
    clip=false},
}
% bande des couleurs du visible (380 à 750 nm), sous l'axe des longueurs d'onde
\pgfdeclarehorizontalshading{visible}{100bp}{color(0bp)=(violet!70!black);color(13.5bp)=(violet!75!blue);
  color(27bp)=(blue!85);color(35bp)=(cyan!85!blue);color(40bp)=(cyan!70!green);color(48bp)=(green!70!black);
  color(57bp)=(yellow!90!green);color(62bp)=(yellow!95!orange);color(68bp)=(orange);color(75bp)=(red!90);
  color(100bp)=(red!60!black)}
"""


# ====================================================================== outils
def bandes_ir(bandes):
    return "100 " + " ".join(f"\\bandeIR{{{c}}}{{{w}}}{{{d}}}" for c, w, d in bandes)


def bandes_uv(bandes):
    return "0 " + " ".join(f"\\bandeUV{{{c}}}{{{w}}}{{{h}}}" for c, w, h in bandes)


def t_ir(bandes, s):
    """Transmittance (en %) du spectre schématique au nombre d'onde s (pour placer les étiquettes)."""
    return 100 - sum(d * math.exp(-min(((s - c) / w) ** 2, 60)) for c, w, d in bandes)


def a_uv(bandes, lam):
    return sum(h * math.exp(-min(((lam - c) / w) ** 2, 60)) for c, w, h in bandes)


def lambda_max(bandes, a=300, b=800):
    best = max(range(a * 10, b * 10), key=lambda k: a_uv(bandes, k / 10))
    return best / 10


def axe_ir(bandes, titre="", nom=None, place="", etiquettes=(), xlabel=True, extra=""):
    """Un spectre infrarouge schématique (pgfplots). etiquettes : (sigma, T, texte, ancre, style)."""
    opts = ["otIR"]
    if nom:
        opts.append(f"name={nom}")
    if place:
        opts.append(place)
    if titre:
        opts.append(f"title={{{titre}}}")
    if not xlabel:
        opts.append("xlabel={}")
    lignes = [r"\begin{axis}[" + ",".join(opts) + "]",
              r"\addplot[otSpectre] {" + bandes_ir(bandes) + "};"]
    lignes.append(extra)
    for s, t, txt, ancre, style in etiquettes:
        lignes.append(f"\\node[{style},anchor={ancre}] at (axis cs:{s},{t}) {{{txt}}};")
    lignes.append(r"\end{axis}")
    return "\n".join(lignes)


def bande_visible(x0=380, x1=750, y0=-0.07, y1=-0.025):
    """Bande colorée du visible dans un axe UV-visible (coordonnées d'axe)."""
    return (f"\\shade[shading=visible] (axis cs:{x0},{y0}) rectangle (axis cs:{x1},{y1});")


FIGURES = {}
TOLERE = {}

# ====================================================================== COURS
# --- Principe du spectrophotomètre (sur une ligne, ≤ 9 cm)
FIGURES["c_spectrophotometre"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm,faisceau/.style={line width=2.2pt,-{Stealth[length=2.4mm,width=3.6mm]}}]
\node[boite,minimum width=13mm,minimum height=11mm] (s) at (0,0) {source\\de\\lumière};
\node[boite,minimum width=17mm,minimum height=11mm] (m) at (2.35,0) {mono-\\chromateur\\(choix de $\lambda$)};
\pic at (4.62,-0.75) {cuve={hauteur=1.5,niveau=1.15,liquide=pcViolet!70}};
\node[boite,minimum width=13mm,minimum height=11mm] (d) at (6.95,0) {détecteur};
\draw[faisceau,otOrange!80] (s.east) -- (m.west);
\draw[faisceau,otGreen] (m.east) -- (4.1,0);
\node[leg,anchor=south] at (3.68,0.12) {$I_0$};
\draw[faisceau,otGreen!55] (5.14,0) -- (d.west);
\node[leg,anchor=south] at (5.6,0.12) {$I$};
\draw[otMuted,line width=0.45pt,{Stealth[length=1.4mm]}-{Stealth[length=1.4mm]}] (4.2,-0.98) -- (5.04,-0.98);
\node[leg,anchor=north] at (4.62,-1.05) {$\ell$};
\node[leg,anchor=south] at (4.62,0.85) {cuve};
\pic at (6.95,-2.55) {afficheur={largeur=1.9,hauteur=1.2,texte={0,62}}};
\draw[pcFil] (d.south) -- (6.95,-1.35);
\node[leg,anchor=east,align=right] at (5.85,-1.95) {absorbance\\affichée $A$};
\end{tikzpicture}"""

# --- Spectre d'absorption du permanganate (cours) : λmax = 525 nm
UV_PERMANGANATE = [(525, 30, 0.93), (548, 12, 0.10), (505, 12, 0.08), (312, 18, 0.30), (350, 16, 0.22)]
LMAX_P = lambda_max(UV_PERMANGANATE, 400, 750)
assert abs(LMAX_P - 525) <= 2, LMAX_P
AMAX_P = a_uv(UV_PERMANGANATE, LMAX_P)
FIGURES["c_spectre_uv"] = rf"""
\begin{{tikzpicture}}
\begin{{axis}}[otUV,xmin=380,xmax=760,ymax=1.15,xtick={{400,450,500,550,600,650,700,750}},ytick={{0,0.5,1}},
  xticklabel style={{yshift=-1.6mm}}]
{bande_visible()}
\addplot[otNavy,line width=1.2pt,domain=380:750] {{{bandes_uv(UV_PERMANGANATE)}}};
\draw[guideV] (axis cs:{LMAX_P},0) -- (axis cs:{LMAX_P},{AMAX_P:.3f});
\fill[otGreenDark] (axis cs:{LMAX_P},{AMAX_P:.3f}) circle (1.8pt);
\node[legV,anchor=west] at (axis cs:{LMAX_P + 12},{AMAX_P + 0.04:.3f}) {{$\lambda_{{\max}} = 525$ nm}};
\node[legP,anchor=west] at (axis cs:572,0.72) {{la lumière verte\\est très absorbée}};
\end{{axis}}
\end{{tikzpicture}}"""

# --- Cercle chromatique
FIGURES["c_cercle"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
\foreach \a/\c in {90/red!80,150/magenta!75,210/blue!75,270/cyan!70,330/green!65!black,30/yellow!85!orange}{%
  \fill[\c] (0,0) -- (\a-30:1.55) arc[start angle=\a-30,end angle=\a+30,radius=1.55] -- cycle;}
\fill[white] (0,0) circle (0.5);
\draw[otInk,line width=0.9pt,{Stealth[length=2.2mm]}-{Stealth[length=2.2mm]}] (90:0.56) -- (270:0.56);
\node[leg,font=\otMedium\fontsize{9}{10}\selectfont,anchor=south] at (90:1.6) {rouge};
\node[legP,anchor=south] at (0,2.02) {620 – 750 nm};
\node[leg,font=\otMedium\fontsize{9}{10}\selectfont,anchor=north] at (270:1.6) {cyan};
\node[legP,anchor=north] at (0,-2.02) {490 – 500 nm};
\node[leg,font=\otMedium\fontsize{9}{10}\selectfont,anchor=south west] (j) at (1.62,0.62) {jaune};
\node[legP,anchor=north west] at (j.south west) {560 – 590 nm};
\node[leg,font=\otMedium\fontsize{9}{10}\selectfont,anchor=south west] (v) at (1.62,-0.92) {vert};
\node[legP,anchor=north west] at (v.south west) {500 – 560 nm};
\node[leg,font=\otMedium\fontsize{9}{10}\selectfont,anchor=south east] (b) at (-1.62,-0.92) {bleu};
\node[legP,anchor=north east] at (b.south east) {430 – 490 nm};
\node[leg,font=\otMedium\fontsize{9}{10}\selectfont,anchor=south east] (m) at (-1.62,0.62) {magenta};
\node[legP,anchor=north east] at (m.south east) {rouge + bleu};
\end{tikzpicture}"""

# --- Droite d'étalonnage A = f(c) (permanganate, c en mmol/L) : lecture A = 0,600 -> c = 0,250
FIGURES["c_etalonnage_A"] = r"""
\begin{tikzpicture}
\begin{axis}[otMes,xmin=0,xmax=0.46,ymin=0,ymax=1.1,xtick={0,0.1,0.2,0.3,0.4},ytick={0,0.2,0.4,0.6,0.8,1},
  xlabel={$c$ (mmol$\cdot$L$^{-1}$)},ylabel={$A$},
  xticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1},
  yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1}]
\addplot[otNavy,line width=1.1pt,domain=0:0.44,samples=2] {2.401*x};
\addplot[only marks,mark=*,mark size=1.9pt,otInk] coordinates {(0.05,0.121)(0.10,0.238)(0.20,0.482)(0.30,0.718)(0.40,0.962)};
\draw[guideO] (axis cs:0,0.600) -- (axis cs:0.2499,0.600) -- (axis cs:0.2499,0);
\fill[otOrange!90!black] (axis cs:0.2499,0.600) circle (2.1pt);
\node[legO,anchor=south west] at (axis cs:0.005,0.61) {$A = 0{,}600$};
\node[legO,anchor=south west,fill=white] at (axis cs:0.255,0.035) {$c = 0{,}250$};
\node[legP,anchor=west] at (axis cs:0.30,0.33) {droite $A = k\,c$};
\end{axis}
\end{tikzpicture}"""

# --- Gamme d'étalons : cuves de plus en plus colorées, solution inconnue à placer
FIGURES["c_gamme"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
\foreach \x/\p/\t in {0/8/{0,05},1.25/16/{0,10},2.5/32/{0,20},3.75/48/{0,30},5.0/64/{0,40}}{
  \pic at (\x,0) {cuve={liquide=pcViolet!\p}};
  \node[leg,anchor=north] at (\x,-0.12) {\t};}
\node[legP,anchor=north] at (2.5,-0.62) {concentrations des étalons (mmol$\cdot$L$^{-1}$)};
\draw[otMuted,line width=0.7pt,-{Stealth[length=2mm]}] (-0.3,1.95) -- (5.3,1.95);
\node[leg,anchor=south] at (2.5,2.0) {plus concentrée, plus colorée};
\pic at (6.5,0) {cuve={liquide=pcViolet!40}};
\node[legO,anchor=north] at (6.5,-0.12) {$c$ = ?};
\node[legO,anchor=south] at (6.5,1.6) {solution\\inconnue};
\end{tikzpicture}"""

# --- Bilan : choisir une méthode d'analyse
FIGURES["c_choix"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm,
  tete/.style={boite,fill=otNavy!12,draw=otNavy,text width=3.0cm,font=\otMedium\fontsize{9}{11}\selectfont,minimum height=1.0cm},
  fe/.style={boite,fill=white,text width=3.1cm,minimum height=1.3cm,execute at begin node={\hyphenpenalty=10000\exhyphenpenalty=10000}},
  fl/.style={otMuted,line width=0.7pt,-{Stealth[length=1.8mm]}},
  tr/.style={otMuted,line width=0.7pt}]
\node[tete] (I) at (0,0) {Identifier\\une espèce};
\node[tete] (D) at (4.0,0) {Doser une espèce\\(concentration)};
\node[fe] (I1) at (0.6,-1.65) {groupes caractéristiques\\[1pt]{\otMedium spectre IR}\\bandes en cm$^{-1}$};
\node[fe] (I2) at (0.6,-3.3) {espèce colorée ou\\absorbant dans l’UV\\[1pt]{\otMedium spectre UV-visible}};
\node[fe] (D1) at (4.6,-1.65) {espèce colorée\\[1pt]{\otMedium spectrophotométrie}\\$A = \varepsilon\,\ell\,c$};
\node[fe] (D2) at (4.6,-3.3) {ions en solution\\[1pt]{\otMedium conductimétrie}\\$\sigma = \sum \lambda_i\,[X_i]$};
\node[fe] (D3) at (4.6,-4.95) {gaz formé en\\flacon fermé\\[1pt]{\otMedium mesure de pression}};
\draw[tr] (-1.35,-0.5) -- (-1.35,-3.3);
\draw[fl] (-1.35,-1.65) -- (I1.west);
\draw[fl] (-1.35,-3.3) -- (I2.west);
\draw[tr] (2.65,-0.5) -- (2.65,-4.95);
\draw[fl] (2.65,-1.65) -- (D1.west);
\draw[fl] (2.65,-3.3) -- (D2.west);
\draw[fl] (2.65,-4.95) -- (D3.west);
\end{tikzpicture}"""

# --- Exercice 1 (corrigé) : lumière incidente et lumière transmise pour A = 0,60
FIGURES["ex1_transmis"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
\draw[red!75!black,line width=6pt,-{Stealth[length=3.5mm,width=6mm]}] (0,0.75) -- (2.15,0.75);
\node[leg,anchor=south] at (1.0,1.1) {$I_0$ : $100\ \%$};
\pic at (3.0,0) {cuve={liquide=otNavy!35}};
\draw[red!75!black,line width=1.5pt,-{Stealth[length=2.4mm,width=3mm]}] (3.85,0.75) -- (5.9,0.75);
\node[legV,anchor=south] at (4.9,1.1) {$I = 0{,}25\,I_0$ : $25\ \%$};
\node[legV,anchor=north] at (3.0,-0.12) {$A = 0{,}60$};
\node[legP,anchor=north] at (1.0,0.3) {lumière à $800$ nm};
\end{tikzpicture}"""

# --- Exercice 7 (corrigé) : pression de l'air et du dioxyde de carbone, avant et après
FIGURES["ex7_pressions"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
\draw[otInk!70,line width=0.6pt] (-0.4,0) -- (4.3,0);
\filldraw[fill=otNavy!15,draw=otNavy,line width=0.7pt] (0,0) rectangle (1.3,3.383);
\node[leg] at (0.65,1.7) {air};
\filldraw[fill=otNavy!15,draw=otNavy,line width=0.7pt] (2.6,0) rectangle (3.9,3.383);
\node[leg] at (3.25,1.7) {air};
\filldraw[fill=otGreen!30,draw=otGreenDark,line width=0.7pt] (2.6,3.383) rectangle (3.9,4.507);
\node[legV] at (3.25,3.945) {\cm{CO2}};
\draw[guideO] (1.3,3.383) -- (2.6,3.383);
\draw[otGreenDark,line width=0.7pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (4.15,3.383) -- (4.15,4.507);
\node[legV,anchor=west] at (4.25,3.945) {$\Delta p = 337$ hPa};
\node[leg,anchor=south] at (0.65,3.55) {$p_\text{i} = 1\,015$ hPa};
\node[leg,anchor=south] at (3.25,4.6) {$p_\text{f} = 1\,352$ hPa};
\node[leg,anchor=north] at (0.65,-0.1) {avant};
\node[leg,anchor=north] at (3.25,-0.1) {après};
\node[legP,anchor=north] at (1.95,-0.6) {même volume, même température :\\l’air garde la même pression};
\end{tikzpicture}"""

# --- Montage de mesure d'une conductance
FIGURES["c_montage_conductance"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
% bécher et solution
\pic at (4.5,0) {becher={largeur=2.4,hauteur=2.3,niveau=1.75}};
% deux plaques
\fill[otInk!75] (4.06,0.35) rectangle (4.16,1.45);
\fill[otInk!75] (4.84,0.35) rectangle (4.94,1.45);
\draw[pcFil] (4.11,1.45) -- (4.11,3.0);
\draw[pcFil] (4.89,1.45) -- (4.89,3.0);
% circuit
\draw[pcFil] (4.11,3.0) -- (1.0,3.0) -- (1.0,5.0) -- (7.0,5.0) -- (7.0,3.0) -- (4.89,3.0);
\draw[pcFil] (2.4,3.0) -- (2.4,3.95) -- (5.8,3.95) -- (5.8,3.0);
\fill[otInk] (2.4,3.0) circle (0.065) (5.8,3.0) circle (0.065);
\pcRond{(1.0,4.0)}{$\sim$}
\pcRond{(4.0,5.0)}{A}
\pcRond{(4.1,3.95)}{V}
\node[leg,anchor=east,align=right] at (0.55,4.0) {générateur\\de tension\\alternative};
\node[leg,anchor=south] at (4.0,5.38) {ampèremètre : $I$};
\node[leg,anchor=north] at (4.1,3.55) {voltmètre : $U$};
% cote L entre les plaques
\draw[otMuted,line width=0.45pt,{Stealth[length=1.3mm]}-{Stealth[length=1.3mm]}] (4.16,0.62) -- (4.84,0.62);
\node[leg,anchor=south] at (4.5,0.68) {$L$};
\draw[fil] (4.94,1.1) -- (6.15,1.55);
\node[leg,anchor=west,align=left] at (6.15,1.55) {plaques\\d'aire $S$};
\draw[fil] (3.55,1.2) -- (2.7,1.6);
\node[leg,anchor=east,align=right] at (2.7,1.6) {solution\\ionique};
\end{tikzpicture}"""

# --- Droite d'étalonnage conductimétrique (KCl) : lecture σ = 0,75 -> c = 5,1
K_KCL = 0.14745  # pente du modèle (voir verif_433.py)
FIGURES["c_etalonnage_sigma"] = rf"""
\begin{{tikzpicture}}
\begin{{axis}}[otMes,xmin=0,xmax=11.5,ymin=0,ymax=1.65,xtick={{0,2,4,6,8,10}},ytick={{0,0.4,0.8,1.2,1.6}},
  xlabel={{$c$ (mmol$\cdot$L$^{{-1}}$)}},ylabel={{$\sigma$ (mS$\cdot$cm$^{{-1}}$)}},
  yticklabel style={{/pgf/number format/fixed,/pgf/number format/precision=1}}]
\addplot[otNavy,line width=1.1pt,domain=0:11,samples=2] {{{K_KCL}*x}};
\addplot[only marks,mark=*,mark size=1.9pt,otInk] coordinates {{(2,0.30)(4,0.59)(6,0.89)(8,1.18)(10,1.47)}};
\draw[guideO] (axis cs:0,0.75) -- (axis cs:{0.75 / K_KCL:.3f},0.75) -- (axis cs:{0.75 / K_KCL:.3f},0);
\fill[otOrange!90!black] (axis cs:{0.75 / K_KCL:.3f},0.75) circle (2.1pt);
\node[legO,anchor=south west] at (axis cs:0.1,0.765) {{$\sigma = 0{{,}}75$}};
\node[legO,anchor=south west,fill=white] at (axis cs:{0.75 / K_KCL + 0.15:.3f},0.05) {{$c \approx 5{{,}}1$}};
\node[legP,anchor=west] at (axis cs:7.2,0.55) {{droite $\sigma = k\,c$}};
\end{{axis}}
\end{{tikzpicture}}"""

# --- Mesure de pression : réaction produisant un gaz en enceinte fermée
FIGURES["c_capteur_pression"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
\pic at (0,0) {erlen={hauteur=2.4,niveau=0.8}};
\pic at (0.05,0.12) {bulles};
\filldraw[fill=otInk!65,draw=otInk!80,line width=0.4pt] (-0.3,2.4) -- (-0.26,2.85) -- (0.26,2.85) -- (0.3,2.4) -- cycle;
\draw[otInk!70,line width=1.1pt] (0.1,2.85) -- (0.1,3.35) -- (1.55,3.35);
\filldraw[pcAppareil,rounded corners=0.8mm] (1.55,2.98) rectangle (3.05,3.72);
\node[leg] at (2.3,3.35) {capteur};
\draw[pcFil] (3.05,3.35) to[out=0,in=90] (3.95,2.15);
\pic at (3.95,0.95) {afficheur={largeur=1.9,hauteur=1.2,texte={1352}}};
\node[leg,anchor=north] at (3.95,0.88) {pression (hPa)};
\draw[fil] (-0.55,0.42) -- (-1.25,0.85);
\node[leg,anchor=east,align=right] at (-1.25,0.85) {réactifs\\en solution};
\draw[fil] (-0.25,1.95) -- (-1.05,2.45);
\node[leg,anchor=east,align=right] at (-1.05,2.45) {gaz : volume $V$,\\température $T$};
\end{tikzpicture}"""

# --- Spectres IR
IR_ETHANOL = [(3340, 160, 55), (2975, 30, 45), (2890, 25, 25), (1450, 25, 20), (1380, 15, 15), (1090, 25, 40),
              (1050, 20, 65), (880, 15, 25)]
IR_ACIDE_ETH = [(3000, 330, 45), (1710, 22, 80), (1410, 20, 25), (1290, 25, 50), (940, 30, 30)]
IR_PROPANONE = [(3005, 20, 15), (2925, 20, 12), (1715, 18, 85), (1420, 15, 25), (1365, 15, 50), (1220, 18, 60),
                (560, 15, 30)]  # bande d'empreinte décalée pour rester entière dans le cadre (axe jusqu'à 500)
IR_ESTER_ETH = [(2985, 25, 30), (1742, 16, 85), (1375, 15, 35), (1240, 25, 85), (1047, 20, 60)]


def accolade_haut(x0, x1, texte, y=110):
    return (f"\\draw[otMuted,line width=0.5pt,decorate,decoration={{brace,amplitude=4pt}}] "
            f"(axis cs:{x0},{y + 3}) -- (axis cs:{x1},{y + 3});\n"
            f"\\node[legP,anchor=south] at (axis cs:{(x0 + x1) / 2},{y + 10}) {{{texte}}};")


FIGURES["c_ir_lecture"] = r"\begin{tikzpicture}" + "\n" + axe_ir(
    IR_ETHANOL, nom="a", place="clip=false",
    extra="\n".join([
        r"\fill[otRule!45] (axis cs:1500,0) rectangle (axis cs:500,110);",
        r"\addplot[otSpectre] {" + bandes_ir(IR_ETHANOL) + "};",
        accolade_haut(4000, 1500, "groupes caractéristiques"),
        accolade_haut(1500, 500, "zone d'empreinte"),
    ]),
    etiquettes=[
        (3340, t_ir(IR_ETHANOL, 3340) - 3, r"O–H lié\\bande large", "north", "legV"),
        (2600, t_ir(IR_ETHANOL, 2900) - 3, r"C–H", "north", "legV"),
    ]) + "\n" + r"\end{tikzpicture}"
# L'axe est retracé par-dessus la zone grisée : on enlève le premier \addplot (doublon) proprement.
FIGURES["c_ir_lecture"] = FIGURES["c_ir_lecture"].replace(
    r"\addplot[otSpectre] {" + bandes_ir(IR_ETHANOL) + "};\n", "", 1)


def pile_ir(spectres, ecart="-15mm"):
    """Spectres IR empilés verticalement : [(bandes, titre, etiquettes)]."""
    out = [r"\begin{tikzpicture}"]
    for k, (bandes, titre, etiq) in enumerate(spectres):
        place = "" if k == 0 else f"at={{(s{k - 1}.south)}},anchor=north,yshift={ecart}"
        out.append(axe_ir(bandes, titre=titre, nom=f"s{k}", place=place, etiquettes=etiq,
                          xlabel=(k == len(spectres) - 1)))
    out.append(r"\end{tikzpicture}")
    return "\n".join(out)


FIGURES["c_ir_familles"] = pile_ir([
    (IR_ACIDE_ETH, "Acide éthanoïque (acide carboxylique)",
     [(3000, t_ir(IR_ACIDE_ETH, 3000) - 3, r"O–H d'acide : très large", "north", "legV"),
      (1675, t_ir(IR_ACIDE_ETH, 1710) + 2, r"C=O", "west", "legV")]),
    (IR_PROPANONE, "Propanone (cétone)",
     [(1680, t_ir(IR_PROPANONE, 1715) + 2, r"C=O", "west", "legV"),
      (3000, 60, r"pas de bande O–H", "north", "legP")]),
    (IR_ESTER_ETH, "Éthanoate d'éthyle (ester)",
     [(1710, t_ir(IR_ESTER_ETH, 1742) + 2, r"C=O", "west", "legV"),
      (1205, t_ir(IR_ESTER_ETH, 1240) + 2, r"C–O", "west", "legV")]),
])

# ====================================================================== EXERCICES
# --- Exercice 3 (nouveau-3) : colorant orangé, λmax = 482 nm
UV_E110 = [(482, 48, 0.82), (395, 30, 0.06)]
LMAX_3 = lambda_max(UV_E110, 380, 750)
assert abs(LMAX_3 - 482) <= 2, LMAX_3
A3 = a_uv(UV_E110, LMAX_3)


def spectre_e110(corrige):
    rep = ""
    if corrige:
        rep = (f"\\draw[guideV] (axis cs:{LMAX_3},0) -- (axis cs:{LMAX_3},{A3:.3f});\n"
               f"\\fill[otGreenDark] (axis cs:{LMAX_3},{A3:.3f}) circle (1.8pt);\n"
               f"\\node[legV,anchor=west] at (axis cs:{LMAX_3 + 14},{A3 + 0.03:.3f}) {{$\\lambda_{{\\max}} \\approx 480$ nm}};\n"
               f"\\node[legV,anchor=west] at (axis cs:560,0.42) {{bleu-cyan absorbé\\\\$\\Rightarrow$ solution orangée}};")
    return rf"""
\begin{{tikzpicture}}
\begin{{axis}}[otUV,xmin=380,xmax=760,ymax=1.0,xtick={{400,450,500,550,600,650,700,750}},ytick={{0,0.2,0.4,0.6,0.8}},
  minor xtick={{425,475,525,575,625,675,725}},
  xticklabel style={{yshift=-1.6mm}},yticklabel style={{/pgf/number format/fixed,/pgf/number format/precision=1}},
  grid=both,grid style={{otRule!70,line width=0.3pt}},minor grid style={{otRule!45,line width=0.25pt}}]
{bande_visible(380, 750, -0.06, -0.022)}
\addplot[otNavy,line width=1.2pt,domain=380:750] {{{bandes_uv(UV_E110)}}};
{rep}
\end{{axis}}
\end{{tikzpicture}}"""


FIGURES["ex3_spectre"] = spectre_e110(False)
FIGURES["ex3_spectre_cor"] = spectre_e110(True)

# --- Exercice 4 (nouveau-4) : droite d'étalonnage du E133, lecture A = 0,62
K4 = 15.79 / 121
FIGURES["ex4_cor"] = rf"""
\begin{{tikzpicture}}
\begin{{axis}}[otMes,xmin=0,xmax=9,ymin=0,ymax=1.2,xtick={{0,1,2,3,4,5,6,7,8}},ytick={{0,0.2,0.4,0.6,0.8,1,1.2}},
  xlabel={{$c$ ($\mu$mol$\cdot$L$^{{-1}}$)}},ylabel={{$A$ à 630 nm}},
  yticklabel style={{/pgf/number format/fixed,/pgf/number format/precision=1}}]
\addplot[otGreenDark,line width=1.1pt,domain=0:8.7,samples=2] {{{K4:.5f}*x}};
\addplot[only marks,mark=*,mark size=1.9pt,otInk] coordinates {{(1,0.13)(2,0.26)(4,0.52)(6,0.79)(8,1.04)}};
\draw[guideV] (axis cs:0,0.62) -- (axis cs:{0.62 / K4:.3f},0.62) -- (axis cs:{0.62 / K4:.3f},0);
\fill[otGreenDark] (axis cs:{0.62 / K4:.3f},0.62) circle (2.1pt);
\node[legV,anchor=south west] at (axis cs:0.08,0.635) {{$A = 0{{,}}62$}};
\node[legV,anchor=south west,fill=white] at (axis cs:{0.62 / K4 + 0.12:.3f},0.04) {{$c \approx 4{{,}}8$}};
\node[legV,anchor=west] at (axis cs:5.6,0.42) {{$A = 0{{,}}130\,c$}};
\end{{axis}}
\end{{tikzpicture}}"""

# --- Exercice 5 (nouveau-5) : G = f(c), lecture G = 0,936 mS
G5 = [0.369 / 1.5, 0.732 / 1.5, 1.09 / 1.5, 1.44 / 1.5, 1.79 / 1.5]
K5 = sum(c * g for c, g in zip([2, 4, 6, 8, 10], G5)) / sum(c * c for c in [2, 4, 6, 8, 10])
FIGURES["ex5_cor"] = rf"""
\begin{{tikzpicture}}
\begin{{axis}}[otMes,xmin=0,xmax=11.5,ymin=0,ymax=1.4,xtick={{0,2,4,6,8,10}},ytick={{0,0.2,0.4,0.6,0.8,1,1.2,1.4}},
  xlabel={{$c$ (mmol$\cdot$L$^{{-1}}$)}},ylabel={{$G$ (mS)}},
  yticklabel style={{/pgf/number format/fixed,/pgf/number format/precision=1}}]
\addplot[otGreenDark,line width=1.1pt,domain=0:11.2,samples=2] {{{K5:.5f}*x}};
\addplot[only marks,mark=*,mark size=1.9pt,otInk] coordinates {{{"".join(f"({c},{g:.4f})" for c, g in zip([2, 4, 6, 8, 10], G5))}}};
\draw[guideV] (axis cs:0,0.936) -- (axis cs:{0.936 / K5:.3f},0.936) -- (axis cs:{0.936 / K5:.3f},0);
\fill[otGreenDark] (axis cs:{0.936 / K5:.3f},0.936) circle (2.1pt);
\node[legV,anchor=south west] at (axis cs:0.1,0.95) {{$G = 0{{,}}936$}};
\node[legV,anchor=south west,fill=white] at (axis cs:{0.936 / K5 + 0.15:.3f},0.04) {{$c \approx 7{{,}}79$}};
\node[legV,anchor=west] at (axis cs:8.4,0.55) {{$G = 0{{,}}120\,c$}};
\end{{axis}}
\end{{tikzpicture}}"""

# --- Exercice 6 (nouveau-6) : trois isomères C3H6O
IR_A6 = IR_PROPANONE
IR_B6 = [(3330, 150, 55), (3085, 15, 25), (2870, 25, 30), (1645, 15, 30), (1420, 15, 25), (1030, 20, 70),
         (995, 12, 40), (920, 12, 45)]
IR_C6 = [(2980, 25, 40), (2900, 20, 25), (2820, 12, 32), (2720, 12, 32), (1730, 18, 85), (1460, 15, 25),
         (1390, 15, 20), (1100, 20, 25), (850, 15, 20)]
FIGURES["ex6_ir"] = pile_ir([(IR_A6, "Spectre A", []), (IR_B6, "Spectre B", []), (IR_C6, "Spectre C", [])])
FIGURES["ex6_ir_cor"] = pile_ir([
    (IR_A6, "Spectre A : propanone",
     [(1680, t_ir(IR_A6, 1715) + 2, r"C=O", "west", "legV"),
      (3950, 72, r"ni O–H,\\ni C–H d'aldéhyde", "north west", "legV")]),
    (IR_B6, "Spectre B : prop-2-én-1-ol",
     [(3330, t_ir(IR_B6, 3330) - 3, r"O–H lié", "north", "legV"),
      (1645, t_ir(IR_B6, 1645) - 4, r"C=C", "north", "legV"),
      (1000, t_ir(IR_B6, 1030) - 3, r"C–O", "north west", "legV")]),
    (IR_C6, "Spectre C : propanal",
     [(1765, t_ir(IR_C6, 1730) + 2, r"C=O", "east", "legV"),
      (2770, 52, r"C–H d'aldéhyde", "north", "legV")]),
])

# --- Exercice 8 (nouveau-8) : sirop de menthe dilué (E102 + E131)
CJ8, CB8 = 0.495, 0.53
UV_J8 = [(427, 45, CJ8)]
UV_B8 = [(638, 30, CB8), (410, 30, 0.02)]
UV_S8 = UV_J8 + UV_B8


def spectres_sirop(corrige):
    rep = ""
    if corrige:
        rep = (r"\draw[guideV] (axis cs:427,0) -- (axis cs:427,0.51);" "\n"
               r"\draw[guideV] (axis cs:638,0) -- (axis cs:638,0.53);" "\n"
               r"\node[legV,anchor=south] at (axis cs:427,0.62) {$A_{427} = 0{,}51$};" "\n"
               r"\node[legV,anchor=south] at (axis cs:638,0.62) {$A_{638} = 0{,}53$};" "\n"
               r"\node[legV,anchor=north,fill=white] at (axis cs:532,0.30) {vert transmis};")
    return rf"""
\begin{{tikzpicture}}
\begin{{axis}}[otUV,xmin=360,xmax=760,ymax=0.72,xtick={{400,450,500,550,600,650,700,750}},ytick={{0,0.2,0.4,0.6}},
  xticklabel style={{yshift=-1.6mm}},yticklabel style={{/pgf/number format/fixed,/pgf/number format/precision=1}}]
{bande_visible(380, 750, -0.045, -0.016)}
\addplot[draw=none,fill=otOrange!30,domain=360:750] {{{bandes_uv(UV_J8)}}} \closedcycle;
\addplot[draw=none,fill=otNavy!18,domain=360:750] {{{bandes_uv(UV_B8)}}} \closedcycle;
\addplot[otInk,line width=1.3pt,domain=360:750] {{{bandes_uv(UV_S8)}}};
{rep}
\end{{axis}}
\node[leg,anchor=west,align=left] at (0.1,-1.55) {{\tikz\draw[otInk,line width=1.3pt] (0,0) -- (0.55,0); sirop dilué}};
\node[leg,anchor=west,align=left] at (2.75,-1.55) {{\tikz\fill[otOrange!30] (0,-0.1) rectangle (0.4,0.12); part de la tartrazine}};
\node[leg,anchor=west,align=left] at (0.1,-2.1) {{\tikz\fill[otNavy!18] (0,-0.1) rectangle (0.4,0.12); part du bleu patenté}};
\end{{tikzpicture}}"""


FIGURES["ex8_spectres"] = spectres_sirop(False)
FIGURES["ex8_spectres_cor"] = spectres_sirop(True)

# --- Exercice 9 (nouveau-9) : contributions des ions à la conductivité (mS/m)
CONTRIB9 = [("\\cm{HCO3-}", 26.25), ("\\cm{Ca^2+}", 23.75), ("\\cm{Mg^2+}", 11.34), ("\\cm{SO4^2-}", 2.33),
            ("\\cm{Cl-}", 2.15), ("\\cm{Na+}", 1.42)]
FIGURES["ex9_cor"] = r"""
\begin{tikzpicture}
\begin{axis}[otBarres,width=70mm,height=40mm,ymax=30,ytick={0,10,20,30},bar width=17pt,
  symbolic x coords={a,b,c,d,e,f},xtick=data,
  xticklabels={""" + ",".join("{" + n + "}" for n, _ in CONTRIB9) + r"""},
  xticklabel style={font=\normalsize,text=otInk},
  ylabel={$\lambda_i\,[X_i]$ (mS$\cdot$m$^{-1}$)},
  ylabel style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otInk},
  nodes near coords,nodes near coords style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otGreenDark,
    /pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/use comma}]
\addplot[fill=otGreen!70,draw=otGreenDark] coordinates {""" + "".join(
    f"({s},{v})" for s, (_, v) in zip("abcdef", CONTRIB9)) + r"""};
\end{axis}
\end{tikzpicture}"""

# --- Exercice 10 (nouveau-10) : modèle affine σ = a c + b, lecture σ = 0,712
A10, B10 = 0.1186, 0.0121
C10 = (0.712 - B10) / A10
FIGURES["ex10_cor"] = rf"""
\begin{{tikzpicture}}
\begin{{axis}}[otMes,xmin=0,xmax=11.5,ymin=0,ymax=1.4,xtick={{0,2,4,6,8,10}},ytick={{0,0.2,0.4,0.6,0.8,1,1.2,1.4}},
  xlabel={{$c$ (mmol$\cdot$L$^{{-1}}$)}},ylabel={{$\sigma$ (mS$\cdot$cm$^{{-1}}$)}},
  yticklabel style={{/pgf/number format/fixed,/pgf/number format/precision=1}}]
\addplot[otGreenDark,line width=1.1pt,domain=0:11.2,samples=2] {{{A10}*x+{B10}}};
\addplot[only marks,mark=*,mark size=1.9pt,otInk] coordinates {{(2,0.246)(4,0.488)(6,0.727)(8,0.962)(10,1.195)}};
\draw[guideV] (axis cs:0,0.712) -- (axis cs:{C10:.3f},0.712) -- (axis cs:{C10:.3f},0);
\fill[otGreenDark] (axis cs:{C10:.3f},0.712) circle (2.1pt);
\node[legV,anchor=south west] at (axis cs:0.1,0.727) {{$\sigma = 0{{,}}712$}};
\node[legV,anchor=south west,fill=white] at (axis cs:{C10 + 0.15:.3f},0.04) {{$c \approx 5{{,}}90$}};
\node[legV,anchor=west] at (axis cs:6.9,0.4) {{$\sigma = 0{{,}}1186\,c + 0{{,}}012$}};
\end{{axis}}
\end{{tikzpicture}}"""

# --- Exercice 11 (nouveau-11) : spectres du permanganate et de l'hypochlorite ; étalonnage
UV_MNO4 = [(525, 30, 0.93), (548, 12, 0.10), (505, 12, 0.08), (312, 18, 0.30), (350, 16, 0.22)]
UV_CLO = [(292, 24, 0.95)]
FIGURES["ex11_spectres"] = rf"""
\begin{{tikzpicture}}
\begin{{axis}}[otUV,width=60mm,xmin=240,xmax=760,ymax=1.12,xtick={{250,300,350,400,450,500,550,600,650,700,750}},
  xticklabels={{250,,350,,450,,550,,650,,750}},ytick={{0,0.5,1}},
  xticklabel style={{yshift=-1.6mm}},ylabel={{$A$ (allure)}}]
{bande_visible(380, 750, -0.07, -0.025)}
\addplot[otNavy,line width=1.2pt,domain=240:750] {{{bandes_uv(UV_MNO4)}}};
\addplot[otOrange!90!black,line width=1.2pt,dash pattern=on 3.5pt off 1.8pt,domain=240:750,samples=401] {{{bandes_uv(UV_CLO)}}};
\node[leg,text=otNavy,anchor=west] at (axis cs:565,0.82) {{ion permanganate}};
\node[leg,text=otOrange!75!black,anchor=west] at (axis cs:315,0.98) {{ion hypochlorite}};
\draw[otMuted,line width=0.5pt,decorate,decoration={{brace,mirror,amplitude=3pt}}] (axis cs:242,-0.27) -- (axis cs:378,-0.27);
\draw[otMuted,line width=0.5pt,decorate,decoration={{brace,mirror,amplitude=3pt}}] (axis cs:382,-0.27) -- (axis cs:750,-0.27);
\node[legP,anchor=north] at (axis cs:310,-0.33) {{ultraviolet}};
\node[legP,anchor=north] at (axis cs:566,-0.33) {{visible}};
\end{{axis}}
\end{{tikzpicture}}"""
K11 = 2.40e-3   # pente arrondie à 3 chiffres significatifs (52,86 / 22 000), utilisée dans le corrigé
FIGURES["ex11_cor"] = rf"""
\begin{{tikzpicture}}
\begin{{axis}}[otMes,xmin=0,xmax=115,ymin=0,ymax=0.28,xtick={{0,20,40,60,80,100}},ytick={{0,0.05,0.1,0.15,0.2,0.25}},
  xlabel={{$c$ ($\mu$mol$\cdot$L$^{{-1}}$)}},ylabel={{$A$ à 525 nm}},
  yticklabel style={{/pgf/number format/fixed,/pgf/number format/precision=2}}]
\addplot[otGreenDark,line width=1.1pt,domain=0:110,samples=2] {{{K11:.7f}*x}};
\addplot[only marks,mark=*,mark size=1.9pt,otInk] coordinates {{(20,0.049)(40,0.095)(60,0.145)(80,0.191)(100,0.241)}};
\draw[guideV] (axis cs:0,0.150) -- (axis cs:{0.150 / K11:.3f},0.150) -- (axis cs:{0.150 / K11:.3f},0);
\fill[otGreenDark] (axis cs:{0.150 / K11:.3f},0.150) circle (2.1pt);
\node[legV,anchor=south west] at (axis cs:1,0.153) {{$\bar{{A}} = 0{{,}}150$}};
\node[legV,anchor=south west,fill=white] at (axis cs:{0.150 / K11 + 1.5:.3f},0.008) {{$c \approx 62{{,}}5$}};
\node[legV,anchor=west] at (axis cs:72,0.10) {{$A = 2{{,}}40 \times 10^{{-3}}\,c$}};
\end{{axis}}
\end{{tikzpicture}}"""

# --- Exercice 12 (nouveau-12) : arôme de banane
IR_ALC12 = [(3330, 150, 58), (2960, 25, 60), (2875, 20, 40), (1465, 15, 30), (1385, 12, 20), (1055, 20, 65)]
IR_ACI12 = IR_ACIDE_ETH
IR_EST12 = [(2960, 25, 50), (2875, 20, 30), (1740, 16, 85), (1465, 15, 25), (1370, 15, 40), (1240, 25, 85),
            (1050, 20, 45)]
IR_BRUT12 = IR_EST12 + [(3400, 140, 18)]
FIGURES["ex12_ir"] = pile_ir([(IR_ALC12, "Spectre 1", []), (IR_ACI12, "Spectre 2", []), (IR_EST12, "Spectre 3", [])])
FIGURES["ex12_ir_cor"] = pile_ir([
    (IR_ALC12, "Spectre 1 : 3-méthylbutan-1-ol",
     [(3330, t_ir(IR_ALC12, 3330) - 3, r"O–H lié", "north", "legV"),
      (1025, t_ir(IR_ALC12, 1055) + 2, r"C–O", "west", "legV")]),
    (IR_ACI12, "Spectre 2 : acide éthanoïque",
     [(3000, t_ir(IR_ACI12, 3000) - 3, r"O–H d'acide : très large", "north", "legV"),
      (1745, t_ir(IR_ACI12, 1710) + 2, r"C=O vers 1 710", "east", "legV")]),
    (IR_EST12, "Spectre 3 : ester",
     [(1775, t_ir(IR_EST12, 1740) + 2, r"C=O vers 1 740", "east", "legV"),
      (3980, 42, r"pas de bande O–H", "north west", "legV")]),
])
FIGURES["ex12_brut"] = pile_ir([(IR_BRUT12, "Produit brut, après lavage", [])])
FIGURES["ex12_brut_cor"] = pile_ir([
    (IR_BRUT12, "Produit brut, après lavage",
     [(3450, 78, r"O–H :\\alcool\\restant", "north", "legV"),
      (1775, t_ir(IR_BRUT12, 1740) + 2, r"C=O d'ester", "east", "legV")]),
])


# ====================================================================== reprise du 27/11 (audit)
# Énoncé ex. 4 : gamme d'étalons du colorant E133 (teinte croissante avec c) et boisson diluée à placer
FIGURES["en4_gamme"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
\foreach \x/\p/\t in {0/10/{1,0},1.25/20/{2,0},2.5/40/{4,0},3.75/60/{6,0},5.0/80/{8,0}}{
  \pic at (\x,0) {cuve={liquide=blue!\p}};
  \node[leg,anchor=north] at (\x,-0.12) {\t};}
\node[legP,anchor=north] at (2.5,-0.62) {étalons : $c$ en $\mu$mol$\cdot$L$^{-1}$, absorbances dans le tableau};
\pic at (6.5,0) {cuve={liquide=blue!48}};
\node[legO,anchor=north] at (6.5,-0.12) {boisson};
\node[legO,anchor=south] at (6.5,1.6) {diluée\\deux fois};
\end{tikzpicture}"""

# Corrigé ex. 3, question 2 : couleur absorbée (bleu-cyan, 480 nm) et couleur perçue, diamétralement opposée (orangé)
FIGURES["ex3_cercle_cor"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
\foreach \a/\c in {90/red!80,150/magenta!75,210/blue!75,270/cyan!70,330/green!65!black,30/yellow!85!orange}{%
  \fill[\c] (0,0) -- (\a-30:1.55) arc[start angle=\a-30,end angle=\a+30,radius=1.55] -- cycle;}
\fill[white] (0,0) circle (0.5);
\draw[otInk,line width=1.1pt,-{Stealth[length=2.4mm]}] (240:1.25) -- (60:1.25);
\fill[otInk] (240:1.25) circle (0.07);
\node[leg,font=\otMedium\fontsize{9}{10}\selectfont,anchor=south] at (90:1.6) {rouge};
\node[leg,font=\otMedium\fontsize{9}{10}\selectfont,anchor=north] at (270:1.6) {cyan};
\node[leg,font=\otMedium\fontsize{9}{10}\selectfont,anchor=west] at (1.62,0.9) {jaune};
\node[leg,font=\otMedium\fontsize{9}{10}\selectfont,anchor=west] at (1.62,-0.9) {vert};
\node[leg,font=\otMedium\fontsize{9}{10}\selectfont,anchor=east] at (-1.62,-0.9) {bleu};
\node[leg,font=\otMedium\fontsize{9}{10}\selectfont,anchor=east] at (-1.62,0.9) {magenta};
\node[legO,anchor=north east,align=right] at (-0.75,-1.75) {absorbée :\\bleu-cyan, $480$ nm};
\node[legV,anchor=south west,align=left] at (0.75,1.75) {perçue, complémentaire :\\orangé};
\end{tikzpicture}"""
