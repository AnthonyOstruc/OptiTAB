# -*- coding: utf-8 -*-
"""Figures de la notion « Premier principe de la thermodynamique » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Système en bleu clair, transferts reçus en vert, cédés en orange ; corrigés en vert.
"""

PREAMBULE_EXTRA = r"""
\colorlet{eau}{otNavy!12}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  mol/.style={circle,fill=otNavy,inner sep=0pt,minimum size=2.2mm},
  vit/.style={otOrange!85!black,line width=0.8pt,-{Stealth[length=1.7mm]}},
  recu/.style={otGreenDark,line width=1.3pt,-{Stealth[length=2.8mm]}},
  cede/.style={otOrange!85!black,line width=1.3pt,-{Stealth[length=2.8mm]}},
  paroi/.style={otInk!70,line width=0.9pt},
  boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=2pt,
    font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,align=center,inner sep=4pt},
}
"""

FIGURES = {}


# ====================================================================== cours : énergie mécanique et interne
FIGURES["c_energie"] = r"""\begin{tikzpicture}
\filldraw[fill=otOrange!15,draw=otOrange!80!black,line width=0.9pt] (0,0) circle (0.75);
\draw[otNavy,line width=1.3pt,-{Stealth[length=2.8mm]}] (0.85,0) -- (2.0,0);
\node[legN,anchor=south] at (1.45,0.05) {$\vec{v}$};
\node[legN,anchor=north] at (0.5,-0.95) {mouvement\\d’ensemble :\\énergie\\mécanique $E_{\mathrm{m}}$};
\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0.25,0.45) -- (3.55,1.2);
\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0.25,-0.25) -- (3.55,-0.9);
\filldraw[fill=otNavy!6,draw=otMuted,line width=0.7pt] (4.6,0.15) circle (1.1);
\foreach \x/\y/\dx/\dy in {4.1/0.6/0.3/0.15, 4.75/0.75/-0.25/0.25, 5.15/0.2/0.3/-0.2, 4.4/-0.1/-0.3/-0.2, 4.95/-0.45/0.15/-0.3, 4.2/-0.55/0.28/0.08}{
  \draw[vit] (\x,\y) -- (\x+\dx,\y+\dy);
  \node[mol] at (\x,\y) {};
}
\node[legO,anchor=north] at (4.6,-1.05) {agitation et\\interactions des\\particules :\\énergie interne $U$};
\end{tikzpicture}"""


# ====================================================================== cours : conventions de signe
FIGURES["c_conventions"] = r"""\begin{tikzpicture}
\filldraw[fill=otNavy!8,draw=otNavy,line width=0.9pt,rounded corners=3pt] (0,0) rectangle (2.8,1.3);
\node[legN] at (1.4,0.65) {système\\$\Delta U = W + Q$};
\draw[recu] (0.55,2.2) -- (0.55,1.38);
\node[legV,anchor=south] at (0.55,2.25) {reçu :\\$W > 0$};
\draw[recu] (2.25,2.2) -- (2.25,1.38);
\node[legV,anchor=south] at (2.25,2.25) {reçu :\\$Q > 0$};
\draw[cede] (1.4,-0.08) -- (1.4,-0.9);
\node[legO,anchor=north] at (1.4,-0.95) {cédé : $W < 0$ ou $Q < 0$};
\end{tikzpicture}"""


# ====================================================================== calorimètre
def calorimetre(texte_eau=None):
    s = r"""\begin{tikzpicture}
\filldraw[fill=otRule!45,draw=otInk!70,line width=0.9pt] (-1.6,-0.15) rectangle (1.6,2.6);
\filldraw[fill=white,draw=otInk!70,line width=0.7pt] (-1.25,0.2) rectangle (1.25,2.6);
\fill[eau] (-1.25,0.2) rectangle (1.25,1.85);
\draw[otNavy!45,line width=0.5pt] (-1.25,1.85) -- (1.25,1.85);
\filldraw[fill=otRule!80,draw=otInk!70,line width=0.8pt] (-1.75,2.6) rectangle (1.75,2.9);
\filldraw[fill=white,draw=otInk!70,line width=0.6pt] (-0.92,0.55) rectangle (-0.78,3.8);
\fill[otOrange!85!black] (-0.85,0.62) circle (0.11);
\fill[otOrange!85!black] (-0.88,0.62) rectangle (-0.82,1.5);
\draw[otInk!70,line width=1.1pt] (0.6,0.5) -- (0.6,3.6);
\draw[otInk!70,line width=1.1pt] (0.25,0.5) -- (0.95,0.5);
\draw[otInk!70,line width=0.7pt] (0.42,3.6) -- (0.78,3.6);
"""
    s += r"\node[leg,anchor=east] at (-1.05,3.4) {thermomètre};" "\n"
    s += r"\node[leg,anchor=west] at (0.85,3.4) {agitateur};" "\n"
    s += r"\node[leg,anchor=west,align=left] at (1.9,2.75) {couvercle};" "\n"
    s += r"\node[leg,anchor=west,align=left] at (1.9,1.2) {paroi isolante\\(double paroi)};" "\n"
    s += r"\draw[otMuted,line width=0.4pt] (1.88,1.2) -- (1.45,1.2);" "\n"
    if texte_eau:
        s += f"\\node[legN] at (-0.08,1.1) {{{texte_eau}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_calorimetre"] = calorimetre()
FIGURES["ex6_calorimetre"] = calorimetre(r"eau\\$18{,}0\ ^\circ$C")


# ====================================================================== exercice 4 : bilan de la bouilloire
FIGURES["ex4_cor"] = r"""\begin{tikzpicture}
\node[boite,minimum width=2.6cm] (e) at (0,0) {énergie électrique\\$4{,}62 \times 10^{5}$ J};
\node[boite,draw=otGreenDark,fill=otGreen!12,minimum width=2.6cm] (u) at (4.2,0.75) {eau : $\Delta U$\\$4{,}26 \times 10^{5}$ J};
\node[boite,draw=otOrange!80!black,fill=otOrange!12,minimum width=2.6cm] (p) at (4.2,-0.85) {pertes\\$3{,}6 \times 10^{4}$ J};
\draw[recu] (e.east) -- ++(0.35,0) |- (u.west);
\draw[cede] (e.east) -- ++(0.35,0) |- (p.west);
\node[legV,anchor=south] at (4.2,1.4) {utile : 92 \%};
\end{tikzpicture}"""


# ====================================================================== exercice 9 : chaîne du freinage
FIGURES["ex9_cor"] = r"""\begin{tikzpicture}
\node[boite,minimum width=2.4cm] (v) at (0,0) {voiture à 90 km/h\\$E_{\mathrm{c}} = 3{,}75 \times 10^{5}$ J};
\node[boite,draw=otGreenDark,fill=otGreen!12,minimum width=2.4cm] (d) at (0,-2.1) {disques de frein\\$\Delta U = +3{,}75 \times 10^{5}$ J};
\node[boite,draw=otOrange!80!black,fill=otOrange!12,minimum width=2.4cm] (a) at (0,-4.2) {air extérieur};
\draw[recu] (v.south) -- (d.north);
\node[legV,anchor=west] at (0.15,-1.05) {travail des frottements};
\draw[cede] (d.south) -- (a.north);
\node[legO,anchor=west] at (0.15,-3.15) {transfert thermique, ensuite};
\end{tikzpicture}"""


# ====================================================================== exercice 10 : dispositif de Joule
FIGURES["ex10_joule"] = r"""\begin{tikzpicture}
\filldraw[fill=otRule!45,draw=otInk!70,line width=0.9pt] (-1.4,0) rectangle (1.4,2.2);
\fill[eau] (-1.15,0.25) rectangle (1.15,1.75);
\draw[otNavy!45,line width=0.5pt] (-1.15,1.75) -- (1.15,1.75);
\draw[otInk!70,line width=1.1pt] (0,0.45) -- (0,3.3);
\foreach \y in {0.6,1.0,1.4}{\filldraw[fill=otInk!40,draw=otInk!70,line width=0.6pt] (-0.75,\y-0.07) rectangle (0.75,\y+0.07);}
\filldraw[fill=otRule!80,draw=otInk!70,line width=0.8pt] (-0.3,3.05) rectangle (0.3,3.45);
\draw[otInk!70,line width=0.6pt] (0.3,3.25) -- (3.2,3.25);
\filldraw[fill=white,draw=otInk!70,line width=0.8pt] (3.2,3.0) circle (0.25);
\draw[otInk!70,line width=0.6pt] (3.45,3.0) -- (3.45,1.3);
\filldraw[fill=otOrange!30,draw=otOrange!80!black,line width=0.8pt] (3.2,0.7) rectangle (3.7,1.3);
\draw[otNavy,line width=1.1pt,-{Stealth[length=2.4mm]}] (4.05,1.3) -- (4.05,0.3);
\node[legN,anchor=west] at (4.15,0.8) {descente $h$};
\node[legO,anchor=east] at (3.1,1.0) {masse $M$};
\node[leg,anchor=north] at (0,-0.1) {eau et palettes\\dans un récipient isolé};
\node[leg,anchor=south] at (1.75,3.3) {ficelle};
\node[leg,anchor=west] at (3.5,3.35) {poulie};
\end{tikzpicture}"""


# ====================================================================== refonte du 2026-11-11
def _f(x):
    return f"{x:.3f}"


# exercice 8 (corrigé) : température de l'eau du chauffe-eau en fonction du temps
def chauffe_eau():
    ex, ey = 0.025, 0.05            # cm par minute, cm par degré
    T = 200 * 4180 * 45 / 3000 / 60  # 209 min
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}] (0,0) -- (6.0,0) node[legG,anchor=west] {$t$ (min)};\n"
    s += "\\draw[otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}] (0,0) -- (0,3.55) node[legG,anchor=south] {$\\theta$ (°C)};\n"
    for x in (60, 120, 180):
        s += f"\\draw[otMuted,line width=0.5pt] ({_f(x * ex)},0) -- ({_f(x * ex)},-0.08);\n"
        s += f"\\node[legG,anchor=north] at ({_f(x * ex)},-0.1) {{{x}}};\n"
    for y in (15, 30, 45, 60):
        s += f"\\draw[otMuted,line width=0.5pt] (0,{_f(y * ey)}) -- (-0.08,{_f(y * ey)});\n"
        s += f"\\node[legG,anchor=east] at (-0.1,{_f(y * ey)}) {{{y}}};\n"
    s += f"\\draw[otGreenDark,line width=1.2pt] (0,{_f(15 * ey)}) -- ({_f(T * ex)},{_f(60 * ey)});\n"
    s += f"\\fill[otGreenDark] ({_f(T * ex)},{_f(60 * ey)}) circle (2.2pt);\n"
    s += f"\\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({_f(T * ex)},{_f(60 * ey)}) -- ({_f(T * ex)},0);\n"
    s += f"\\node[legV,anchor=south east] at ({_f(T * ex - 0.1)},{_f(60 * ey + 0.08)}) {{$60\\ ^\\circ$C au bout de $209$ min}};\n"
    s += f"\\node[legV,anchor=north west,align=left] at (1.4,1.2) {{puissance constante :\\\\droite de pente $\\dfrac{{P}}{{m\\,c}}$}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex8_cor"] = chauffe_eau()


# exercice 11 (corrigé) : bilan d'énergie des glaçons dans le soda (barres en kJ, 0,15 cm par kJ)
def glacons():
    k = 0.15
    fus, rech, soda = 13.36, 1.76, 15.12
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[otNavy!25] (0,0) rectangle (1.2,{_f(fus * k)});\n"
    s += f"\\fill[otNavy!55] (0,{_f(fus * k)}) rectangle (1.2,{_f((fus + rech) * k)});\n"
    s += f"\\draw[otNavy,line width=0.7pt] (0,0) rectangle (1.2,{_f((fus + rech) * k)});\n"
    s += f"\\fill[otOrange!30] (2.4,0) rectangle (3.6,{_f(soda * k)});\n"
    s += f"\\draw[otOrange!80!black,line width=0.7pt] (2.4,0) rectangle (3.6,{_f(soda * k)});\n"
    s += "\\draw[otInk!60,line width=0.6pt] (-0.4,0) -- (4.0,0);\n"
    s += f"\\node[legN,anchor=east,align=right] at (-0.1,{_f(fus * k / 2)}) {{fusion\\\\$13{{,}}4$ kJ}};\n"
    s += f"\\node[legN,anchor=east,align=right] at (-0.1,{_f((fus + rech / 2) * k + 0.25)}) {{eau de fonte\\\\$1{{,}}8$ kJ}};\n"
    s += f"\\node[legO,anchor=west] at (3.7,{_f(soda * k / 2)}) {{$15{{,}}1$ kJ}};\n"
    s += "\\node[legN,anchor=north] at (0.6,-0.1) {reçu par\\\\la glace};\n"
    s += "\\node[legO,anchor=north] at (3.0,-0.1) {cédé par\\\\le soda};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex11_cor"] = glacons()


# ====================================================================== reprise du 2026-11-19
# ---------------------------------------------------------------------- cours : fondre puis chauffer 500 g de glace
FIGURES["c_fusion"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, grid=both, width=6.6cm, height=4.6cm, xmin=0, xmax=440, ymin=-8, ymax=110,
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south},
  xtick={0,100,...,400}, ytick={0,20,...,100}, xlabel={$Q$ (kJ)}, ylabel={$\theta$ ($^\circ$C)}, clip=false]
\addplot[otNavy,line width=1.3pt] coordinates {(0,0) (167,0) (376,100)};
\addplot[only marks,mark=*,mark size=2.2pt,otGreenDark] coordinates {(167,0) (208.8,20)};
\node[legO,anchor=south,align=center] at (axis cs:92,3) {fusion :\\$m\,L_{\mathrm{f}} = 167$ kJ};
\node[legN,anchor=south east,align=right] at (axis cs:255,58) {eau liquide :\\pente $\dfrac{1}{m\,c}$};
\node[legV,anchor=north west] at (axis cs:218,17) {$20~^\circ$C : $209$ kJ};
\end{axis}
\end{tikzpicture}"""

# ---------------------------------------------------------------------- cours : vers l'équilibre thermique (mélange 200 g à 20 °C + 100 g à 80 °C)
FIGURES["c_melange"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, grid=both, width=6.6cm, height=4.6cm, xmin=0, xmax=60, ymin=0, ymax=92,
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south},
  xtick={0,20,40,60}, xticklabels={0,,,}, ytick={0,20,...,80}, xlabel={temps}, ylabel={$\theta$ ($^\circ$C)}, clip=false]
\addplot[otOrange!85!black,line width=1.3pt,domain=0:60,samples=60] {40+40*exp(-x/10)};
\addplot[otNavy,line width=1.3pt,domain=0:60,samples=60] {40-20*exp(-x/10)};
\addplot[otGreenDark,line width=0.8pt,dash pattern=on 4pt off 2.5pt,domain=0:60] {40};
\node[legO,anchor=south west] at (axis cs:4,72) {eau chaude ($100$ g) : elle cède de l’énergie};
\node[legN,anchor=north west] at (axis cs:4,18) {eau froide ($200$ g) : elle en reçoit};
\node[legV,anchor=south east] at (axis cs:59,41) {équilibre : $40~^\circ$C};
\end{axis}
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 3 : eau et cuivre (corrigé)
FIGURES["ex3_cuivre_cor"] = r"""\begin{tikzpicture}
\fill[otNavy!55] (0,0.55) rectangle (5.2,1.05); \node[leg,anchor=east] at (-0.1,0.8) {$250$ g d’eau};
\node[legN,anchor=west] at (5.3,0.8) {$52$ kJ};
\fill[otOrange!60] (0,-0.25) rectangle (0.48,0.25); \node[leg,anchor=east] at (-0.1,0) {$250$ g de cuivre};
\node[legO,anchor=west] at (0.58,0) {$4{,}8$ kJ, soit $11$ fois moins};
\draw[otMuted,line width=0.6pt] (0,1.3) -- (0,-0.5);
\node[legG,anchor=north] at (2.2,-0.55) {énergie pour chauffer de $20$ à $70~^\circ$C};
\end{tikzpicture}"""

# ---------------------------------------------------------------------- exercice 5 : la pompe en deux étapes (corrigé)
def _pompe():
    s = "\\begin{tikzpicture}\n"
    for X, titre, W, Q, dU in ((0.0, "1. compression rapide", "$W = +30$ J", "$Q = 0$", "$\\Delta U = +30$ J"),
                               (4.1, "2. refroidissement", "$W = 0$", "$Q = -30$ J", "$\\Delta U = -30$ J")):
        s += f"\\node[boite,minimum width=2.3cm,minimum height=1.2cm] (b{int(X)}) at ({X + 1.15},0) {{air\\\\{dU}}};\n"
        s += f"\\node[leg,anchor=south] at ({X + 1.15},1.55) {{{titre}}};\n"
        if "+30" in W:
            s += f"\\draw[recu] ({X + 1.15},1.4) -- ({X + 1.15},0.65); \\node[legV,anchor=west] at ({X + 1.25},1.05) {{{W}}};\n"
        else:
            s += f"\\node[legG,anchor=west] at ({X + 1.25},1.05) {{{W}}};\n"
        if "-30" in Q:
            s += f"\\draw[cede] ({X + 2.4},0) -- ({X + 3.05},0); \\node[legO,anchor=south west] at ({X + 2.42},0.12) {{{Q}}};\n"
        else:
            s += f"\\node[legG,anchor=west] at ({X + 2.45},0) {{{Q}}};\n"
    s += "\\node[legV,anchor=north,align=center] at (3.5,-0.85) {sur les deux étapes : $\\Delta U = 0$,\\\\l’air retrouve sa température};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex5_pompe_cor"] = _pompe()

# ---------------------------------------------------------------------- exercice 12 : le mélange du bain (corrigé)
FIGURES["ex12_bain_cor"] = r"""\begin{tikzpicture}
\filldraw[fill=otOrange!25,draw=otOrange!80!black,line width=0.7pt,rounded corners=2pt] (0,1.6) rectangle (1.9,2.6);
\node[leg,align=center] at (0.95,2.1) {$77$ L\\à $60~^\circ$C};
\filldraw[fill=otNavy!15,draw=otNavy,line width=0.7pt,rounded corners=2pt] (0,0) rectangle (1.9,1.0);
\node[leg,align=center] at (0.95,0.5) {$73$ L\\à $15~^\circ$C};
\draw[recu,otOrange!85!black] (1.95,2.1) -- (3.0,1.45);
\draw[recu,otNavy] (1.95,0.5) -- (3.0,1.15);
\filldraw[fill=otGreen!20,draw=otGreenDark,line width=0.7pt,rounded corners=2pt] (3.1,0.6) rectangle (5.1,2.0);
\node[leg,align=center] at (4.1,1.3) {bain : $150$ L\\à $38~^\circ$C};
\node[legG,anchor=north,align=center] at (2.55,-0.15) {$22$ degrés de refroidissement pour l’eau chaude,\\$23$ degrés de réchauffement pour l’eau froide};
\end{tikzpicture}"""


# ====================================================================== reprise du 27/11 (audit) : schémas d'énoncé
FIGURES["en5_pompe"] = r"""\begin{tikzpicture}
\fill[otNavy!5] (0,0) rectangle (3.0,1.2);
\draw[paroi] (0,0) -- (4.4,0) (0,1.2) -- (4.4,1.2) (0,0) -- (0,1.2);
\filldraw[fill=otInk!70,draw=otInk!70] (-0.35,0.45) rectangle (0,0.75);
\node[leg,anchor=east,align=right] at (-0.45,0.6) {sortie\\bouchée};
\filldraw[fill=otRule!80,draw=otInk!70,line width=0.8pt] (3.0,0.04) rectangle (3.25,1.16);
\draw[otInk!70,line width=2.2pt] (3.25,0.6) -- (4.8,0.6);
\draw[otInk!70,line width=1.4pt] (4.8,0.15) -- (4.8,1.05);
\node[leg,anchor=north] at (1.5,-0.12) {air};
\draw[otNavy,line width=1.0pt,-{Stealth[length=2.2mm]}] (5.4,1.5) -- (4.5,1.5);
\node[legN,anchor=south] at (4.95,1.6) {poussée brusque};
\end{tikzpicture}"""


def _calorimetre_bloc():
    s = calorimetre(r"eau")
    s = s.replace("\\end{tikzpicture}",
                  "\\filldraw[fill=otMuted!60,draw=otInk!70,line width=0.7pt] (-0.6,0.3) rectangle (-0.05,0.72);\n"
                  "\\node[leg,anchor=west] at (1.9,0.35) {bloc de métal, $150$ g};\n"
                  "\\draw[otMuted,line width=0.4pt] (1.88,0.35) -- (-0.03,0.4);\n"
                  "\\end{tikzpicture}")
    return s


FIGURES["en7_metal"] = _calorimetre_bloc()
