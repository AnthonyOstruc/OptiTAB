# -*- coding: utf-8 -*-
"""Figures de la notion « Effet Doppler » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Fronts d'onde calculés (centres successifs de l'émetteur) ; corrigés en vert.
"""
from math import pi, sin

PREAMBULE_EXTRA = r"""
\pgfdeclarehorizontalshading{arcenciel}{100bp}{color(0bp)=(violet!80!black);color(25bp)=(violet!80!black);color(33bp)=(blue!80);color(41bp)=(cyan!80);color(50bp)=(green!70!black);color(58bp)=(yellow!90!orange);color(66bp)=(orange);color(75bp)=(red!80!black);color(100bp)=(red!80!black)}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!65!black},
  paroi/.style={otInk!70,line width=0.9pt},
  cote/.style={otMuted,line width=0.5pt,<->},
  guide/.style={otMuted,line width=0.4pt},
}
"""

FIGURES = {}


# ====================================================================== fronts d'onde d'un émetteur mobile
def fronts(beta, n=5, vt=0.5, legendes=True, titre=None):
    """beta = vE / v ; crêtes émises aux instants -k T, de rayon k v T, centrées en -k vE T."""
    s = "\\begin{tikzpicture}\n"
    for k in range(1, n + 1):
        cx = -k * beta * vt
        s += f"\\draw[otNavy,line width=0.7pt] ({cx:.3f},0) circle ({k * vt:.3f});\n"
    s += "\\fill[otOrange!85!black] (0,0) circle (2.6pt);\n"
    s += f"\\draw[otOrange!85!black,line width=1.1pt,-{{Stealth[length=2.2mm]}}] (0.12,0) -- (0.75,0);\n"
    s += f"\\node[legO,anchor=south,fill=white,inner sep=0.8pt] at (0.5,0.08) {{$\\vec{{v}}_{{\\mathrm{{E}}}}$}};\n"
    if legendes:
        xr = n * vt * (1 - beta) + 0.35
        xl = -n * vt * (1 + beta) - 0.35
        yb = -n * vt - 0.1
        s += f"\\node[leg,anchor=north west,align=left] at ({-n * beta * vt + 0.1:.3f},{yb:.3f}) {{devant : crêtes serrées,\\\\son plus aigu}};\n"
        s += f"\\node[leg,anchor=north east,align=right] at ({-n * beta * vt - 0.1:.3f},{yb:.3f}) {{derrière : crêtes espacées,\\\\son plus grave}};\n"
    if titre:
        s += f"\\node[legG,anchor=south] at ({-n * beta * vt:.3f},{n * vt + 0.1:.3f}) {{{titre}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_fronts"] = fronts(0.4)
FIGURES["ex9_cor"] = fronts(1.0, n=6, legendes=False, titre="$v_{\\mathrm{E}} = v$ : les crêtes s’accumulent devant l’avion")


# ====================================================================== spectres : décalage vers le rouge
def spectre():
    s = "\\begin{tikzpicture}\n"
    raies = [0.9, 2.3, 3.4]  # positions en cm sur un spectre de 5,5 cm
    for y, nom, dec in ((1.2, "laboratoire", 0.0), (0.0, "galaxie qui\\\\s’éloigne", 0.45)):
        s += f"\\shade[shading=arcenciel] (0,{y}) rectangle (5.0,{y + 0.6});\n"
        for x in raies:
            s += f"\\fill[black] ({x + dec - 0.03:.3f},{y}) rectangle ({x + dec + 0.03:.3f},{y + 0.6});\n"
        s += f"\\node[leg,anchor=west,align=left] at (5.15,{y + 0.3}) {{{nom}}};\n"
    s += "\\draw[otGreenDark,line width=0.9pt,-{Stealth[length=2mm]}] (3.4,-0.25) -- (3.85,-0.25);\n"
    s += "\\node[legV,anchor=north] at (3.62,-0.3) {décalage vers le rouge};\n"
    s += "\\node[legG,anchor=south] at (0.3,1.85) {violet};\n\\node[legG,anchor=south] at (4.7,1.85) {rouge};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_spectre"] = spectre()


# ====================================================================== exercice 3 : établir la formule
FIGURES["ex3_cor"] = r"""\begin{tikzpicture}
\draw[otMuted,line width=0.5pt] (-0.3,0) -- (6.4,0);
\fill[otOrange!85!black] (0,0) circle (2.4pt);
\node[legO,anchor=north] at (0,-0.3) {E ($t = 0$)};
\fill[otOrange!85!black] (1.6,0) circle (2.4pt);
\node[legO,anchor=north] at (1.75,-0.3) {E ($t = T_{\mathrm{E}}$)};
\draw[otNavy,line width=1.6pt] (5.0,-0.25) -- (5.0,0.25);
\node[legN,anchor=north] at (5.0,-0.3) {1$^{\text{re}}$ crête};
\draw[otNavy,line width=1.6pt] (1.6,-0.25) -- (1.6,0.25);
\fill[otInk!70] (6.2,-0.2) rectangle (6.4,0.2);
\node[leg,anchor=north] at (6.3,-0.3) {R};
\draw[cote] (0,0.55) -- (5.0,0.55);
\node[legN,anchor=south] at (2.5,0.6) {$v\,T_{\mathrm{E}}$};
\draw[cote] (0,-1.05) -- (1.6,-1.05);
\node[legO,anchor=north] at (0.8,-1.1) {$v_{\mathrm{E}}\,T_{\mathrm{E}}$};
\draw[otGreenDark,line width=0.6pt,<->] (1.6,-1.75) -- (5.0,-1.75);
\node[legV,anchor=north] at (3.3,-1.8) {$\lambda_{\mathrm{R}} = (v - v_{\mathrm{E}})\,T_{\mathrm{E}}$};
\end{tikzpicture}"""


# ====================================================================== exercice 6 : échographie
FIGURES["ex6_echo"] = r"""\begin{tikzpicture}
\fill[otOrange!12] (-0.5,-1.6) rectangle (5.2,0);
\draw[otInk!60,line width=0.6pt] (-0.5,0) -- (5.2,0);
\node[legG,anchor=south west] at (3.4,0.05) {peau};
\fill[red!18] (-0.5,-1.45) rectangle (5.2,-0.95);
\draw[red!60!black,line width=0.6pt] (-0.5,-0.95) -- (5.2,-0.95) (-0.5,-1.45) -- (5.2,-1.45);
\draw[red!65!black,line width=1.1pt,-{Stealth[length=2.2mm]}] (3.3,-1.2) -- (4.4,-1.2);
\node[legR,anchor=west] at (4.45,-1.2) {sang};
\begin{scope}[rotate around={-30:(0.6,0.45)}]
\filldraw[fill=otInk!60,draw=otInk!80] (0.25,0.2) rectangle (0.95,0.7);
\end{scope}
\draw[otNavy,line width=0.8pt,dash pattern=on 3pt off 2pt] (0.75,0.05) -- (1.62,-1.2);
\draw[otGreenDark,line width=0.7pt] (1.62,-1.2) ++(125:0.5) arc[start angle=125,end angle=180,radius=0.5];
\draw[otGreenDark,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (1.62,-1.2) -- (0.9,-1.2);
\node[legV] at (1.0,-0.72) {$\alpha$};
\node[leg,anchor=south] at (0.6,0.85) {sonde};
\node[legN,anchor=north west] at (-0.4,-1.65) {artère};
\end{tikzpicture}"""


# ====================================================================== exercice 11 : tornade
FIGURES["ex11_cor"] = r"""\begin{tikzpicture}
\filldraw[fill=otInk!60,draw=otInk!80] (-0.3,-0.25) rectangle (0.1,0.25);
\node[leg,anchor=north] at (-0.1,-0.3) {radar};
\draw[otMuted,line width=0.4pt,dash pattern=on 2pt off 1.5pt] (0.1,0) -- (4.2,0.65) (0.1,0) -- (4.2,-0.65);
\filldraw[fill=otGreen!20,draw=otGreenDark,line width=0.6pt] (4.6,0.65) circle (0.42);
\filldraw[fill=otOrange!20,draw=otOrange!80!black,line width=0.6pt] (4.6,-0.65) circle (0.42);
\draw[otGreenDark,line width=1.1pt,-{Stealth[length=2mm]}] (4.85,0.65) -- (4.3,0.65);
\draw[otOrange!85!black,line width=1.1pt,-{Stealth[length=2mm]}] (4.35,-0.65) -- (4.9,-0.65);
\node[legV,anchor=west] at (5.1,0.65) {zone 1 : $+30$ m/s};
\node[legO,anchor=west] at (5.1,-0.65) {zone 2 : $-30$ m/s};
\draw[otNavy,line width=0.8pt,-{Stealth[length=2mm]}] (5.25,0.15) arc[start angle=60,end angle=-60,radius=0.17];
\node[legN,anchor=west] at (5.45,0) {rotation};
\end{tikzpicture}"""


# ====================================================================== exercice 12 : vitesse radiale de 51 Pegasi
def axe(options, corps):
    return (r"\begin{axis}[otWeb, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
            + options + "]\n" + corps + "\\end{axis}\n")


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


K, P = 56, 4.23


def pegasi(cor):
    corps = ""
    if cor:
        for j in range(3):
            a = P / 2 + j * P
            b = min(a + P / 2, 10)
            if a < 10:
                corps += f"\\fill[blue!12] (axis cs:{a:.3f},-80) rectangle (axis cs:{b:.3f},80);\n"
        corps += r"\node[leg,text=blue!70!black,anchor=north] at (axis cs:3.17,-62) {vers le bleu};" "\n"
        corps += f"\\draw[otGreenDark,line width=0.7pt,<->] (axis cs:0,68) -- (axis cs:{P},68);\n"
        corps += f"\\node[legV,anchor=south] at (axis cs:{P / 2:.3f},69) {{période $\\approx 4{{,}}2$ j}};\n"
    corps += f"\\addplot[otNavy,line width=1.3pt,domain=0:10,samples=200] {{{K}*sin(deg(2*pi*x/{P}))}};\n"
    return tikz(axe(
        r"width=6.6cm, height=4.4cm, xmin=0, xmax=10.5, ymin=-80, ymax=80, xtick={0,1,...,10}, "
        r"ytick={-75,-50,...,75}, minor y tick num=1, grid=both, minor grid style={otRule!45,line width=0.25pt}, "
        r"xlabel={$t$ (jours)}, ylabel={$v_{\mathrm{r}}$ (m/s)}", corps))


FIGURES["ex12_vr"] = pegasi(False)
FIGURES["ex12_cor"] = pegasi(True)


# ====================================================================== refonte du 2026-11-12 : nouvelles figures
# cours : fréquences perçues en fonction de la vitesse de l'émetteur (fE = 440 Hz)
FIGURES["c_courbe"] = tikz(axe(
    r"width=6.8cm, height=4.8cm, xmin=0, xmax=62, ymin=350, ymax=560, xtick={0,10,...,60}, "
    r"ytick={360,400,...,560}, minor y tick num=1, grid=both, minor grid style={otRule!45,line width=0.25pt}, "
    r"xlabel={$v_{\mathrm{E}}$ (m/s)}, ylabel={$f_{\mathrm{R}}$ (Hz)}",
    r"\addplot[otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt,domain=0:62] {440};" "\n"
    r"\addplot[otOrange!85!black,line width=1.3pt,domain=0:60,samples=60] {440*340/(340-x)};" "\n"
    r"\addplot[otNavy,line width=1.3pt,domain=0:60,samples=60] {440*340/(340+x)};" "\n"
    r"\fill[otOrange!85!black] (axis cs:25,474.9) circle (1.8pt);" "\n"
    r"\fill[otNavy] (axis cs:25,409.9) circle (1.8pt);" "\n"
    r"\node[legO,fill=white,anchor=south east] at (axis cs:24,477) {$475$ Hz};" "\n"
    r"\node[legN,fill=white,anchor=north east] at (axis cs:24,408) {$410$ Hz};" "\n"
    r"\node[legO,fill=white,anchor=south east] at (axis cs:46,523) {approche};" "\n"
    r"\node[legN,fill=white,anchor=north east] at (axis cs:34,382) {éloignement};" "\n"
    r"\node[legG,fill=white,anchor=south east] at (axis cs:61,441) {$f_{\mathrm{E}} = 440$ Hz};" "\n"))

# cours : radar routier, double effet Doppler
FIGURES["c_radar"] = r"""\begin{tikzpicture}
\filldraw[fill=otInk!60,draw=otInk!80] (-0.45,-0.35) rectangle (0,0.35);
\node[leg,anchor=north] at (-0.22,-0.45) {radar};
\draw[otNavy,line width=1.0pt,-{Stealth[length=2.2mm]}] (0.15,0.15) -- (4.35,0.15);
\node[legN,fill=white,anchor=south] at (2.25,0.22) {onde émise : $f_{\mathrm{E}}$};
\draw[otGreenDark,line width=1.0pt,-{Stealth[length=2.2mm]}] (4.35,-0.2) -- (0.15,-0.2);
\node[legV,anchor=north] at (2.25,-0.27) {onde réfléchie : $f_{\mathrm{E}} + \Delta f$};
\filldraw[fill=otOrange!25,draw=otOrange!85!black,line width=0.7pt] (4.5,-0.35) rectangle (6.1,0.05);
\filldraw[fill=otOrange!25,draw=otOrange!85!black,line width=0.7pt] (4.85,0.05) -- (5.05,0.38) -- (5.65,0.38) -- (5.85,0.05) -- cycle;
\filldraw[fill=otInk!75,draw=otInk] (4.85,-0.37) circle (0.14) (5.75,-0.37) circle (0.14);
\draw[otOrange!85!black,line width=1.1pt,-{Stealth[length=2.2mm]}] (5.9,0.7) -- (5.0,0.7);
\node[legO,fill=white,anchor=south] at (5.45,0.75) {$\vec{v}$};
\node[leg,anchor=north] at (5.3,-0.6) {voiture};
\end{tikzpicture}"""

# exercice 4 : fréquence enregistrée au passage de la voiture
FIGURES["ex4_f"] = tikz(axe(
    r"width=6.6cm, height=4.4cm, xmin=0, xmax=6, ymin=395, ymax=495, xtick={0,1,...,6}, "
    r"ytick={400,420,...,480}, minor y tick num=1, grid=both, minor grid style={otRule!45,line width=0.25pt}, "
    r"xlabel={$t$ (s)}, ylabel={$f$ (Hz)}",
    r"\addplot[otNavy,line width=1.3pt,domain=0:6,samples=200] {443-33*tanh((x-3)/0.25)};" "\n"
    r"\draw[otMuted,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (axis cs:3,395) -- (axis cs:3,495);" "\n"
    r"\node[legN,fill=white,anchor=north west,align=left] at (axis cs:0.15,471) {approche :\\ $476$ Hz};" "\n"
    r"\node[legN,fill=white,anchor=south east,align=right] at (axis cs:5.85,416) {éloignement :\\ $410$ Hz};" "\n"
    r"\node[legG,fill=white,anchor=west] at (axis cs:3.1,462) {passage};" "\n"))


# ====================================================================== reprise du 2026-11-19

# ---------------------------------------------------------------------- cours : détecter une exoplanète
FIGURES["c_exoplanete"] = r"""\begin{tikzpicture}
\draw[otNavy!70,line width=0.6pt,dash pattern=on 3pt off 2pt] (0,0) circle (2.0);
\draw[otOrange!80!black,line width=0.6pt,dash pattern=on 2pt off 1.5pt] (0,0) circle (0.4);
\fill[otOrange] (-0.4,0) circle (0.22);
\fill[otNavy] (2.0,0) circle (0.11);
\draw[otNavy,line width=1.0pt,-{Stealth[length=2.2mm]}] (2.0,0.12) -- (2.0,0.95);
\draw[otOrange!85!black,line width=1.0pt,-{Stealth[length=2.2mm]}] (-0.4,-0.24) -- (-0.4,-0.95);
\node[legO,anchor=east] at (-0.7,0.15) {étoile};
\node[legN,anchor=west] at (2.2,-0.15) {planète};
\draw[otMuted,line width=1.0pt,-{Stealth[length=2.4mm]}] (0,-2.25) -- (0,-2.95);
\node[legG,anchor=west] at (0.12,-2.6) {vers la Terre};
\node[leg,anchor=north,align=center] at (0,-3.1) {ici, l’étoile s’approche de la Terre : raies décalées vers le bleu ;\\une demi-période plus tard, elle s’éloigne : décalage vers le rouge};
\end{tikzpicture}"""


# ---------------------------------------------------------------------- exercice 2 : crêtes devant et derrière la moto (corrigé)
def _moto():
    k = 0.7
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[otOrange!85!black] (0,0) circle (0.15);\n"
    s += "\\draw[otOrange!85!black,line width=1.0pt,-{Stealth[length=2mm]}] (0.2,0) -- (0.85,0);\n"
    s += "\\node[legO,anchor=south] at (0.52,0.06) {$\\vec{v}_{\\mathrm{E}}$};\n"
    s += "\\node[leg,anchor=north] at (0,-0.2) {moto};\n"
    for i in (1, 2, 3):
        x = i * 1.55 * k
        s += f"\\draw[otNavy,line width=1.1pt] ({x:.3f},-0.6) to[bend right=30] ({x:.3f},0.6);\n"
        x = -i * 1.85 * k
        s += f"\\draw[otNavy,line width=1.1pt] ({x:.3f},-0.6) to[bend left=30] ({x:.3f},0.6);\n"
    a1, a2 = 1.55 * k, 3.10 * k
    s += f"\\draw[cote] ({a1:.3f},-0.85) -- ({a2:.3f},-0.85);\n"
    s += f"\\node[legG,anchor=north] at ({(a1 + a2) / 2:.3f},-0.9) {{$1{{,}}55$ m}};\n"
    b1, b2 = -3.70 * k, -1.85 * k
    s += f"\\draw[cote] ({b1:.3f},-0.85) -- ({b2:.3f},-0.85);\n"
    s += f"\\node[legG,anchor=north] at ({(b1 + b2) / 2:.3f},-0.9) {{$1{{,}}85$ m}};\n"
    s += "\\node[leg,anchor=north] at (-2.3,-1.45) {derrière : $f_{\\mathrm{R}} \\approx 184$ Hz};\n"
    s += "\\node[leg,anchor=north] at (2.2,-1.45) {devant : $f_{\\mathrm{R}} \\approx 219$ Hz};\n"
    s += "\\node[legG,anchor=south] at (0,0.75) {à l’arrêt : $\\lambda = 1{,}70$ m};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex2_moto_cor"] = _moto()

# ---------------------------------------------------------------------- exercice 12 : orbites à la même échelle (corrigé)
FIGURES["ex12_orbite_cor"] = r"""\begin{tikzpicture}
\draw[otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt] (0,0) circle (2.6);
\draw[otNavy,line width=1.0pt] (0,0) circle (0.354);
\fill[otOrange] (0,0) circle (0.11);
\fill[otNavy] (0.354,0) circle (0.065);
\node[legG,anchor=south] at (0,2.7) {pointillés : orbite de Mercure, $5{,}8 \times 10^{10}$ m};
\node[legN,anchor=north] at (0,-2.7) {trait plein : orbite de la planète de 51 Pegasi, $7{,}9 \times 10^{9}$ m};
\node[leg,anchor=north] at (0,-3.15) {(même échelle)};
\end{tikzpicture}"""


# ====================================================================== reprise du 27/11 (audit) : schéma d'énoncé
FIGURES["en10_train"] = r"""\begin{tikzpicture}
\draw[otInk!60,line width=0.8pt] (-0.4,0) -- (6.6,0);
\draw[otInk!40,line width=0.5pt] (-0.4,-0.12) -- (6.6,-0.12);
\filldraw[draw=otNavy,fill=otNavy!20,line width=0.7pt,rounded corners=2pt] (0,0.08) rectangle (1.4,0.62);
\fill[otInk!70] (0.3,0.04) circle (0.08) (1.1,0.04) circle (0.08);
\filldraw[draw=otOrange!85!black,fill=otOrange!50,line width=0.6pt] (0.55,0.62) rectangle (0.85,0.84);
\node[legO,anchor=south] at (0.7,0.88) {buzzer $2\,500$ Hz};
\draw[otNavy,line width=1.0pt,-{Stealth[length=2.2mm]}] (1.55,0.35) -- (2.6,0.35);
\node[legN,anchor=south] at (2.1,0.42) {$v_{\mathrm{E}}$};
\draw[otInk!70,line width=0.8pt] (5.6,0) -- (5.6,0.7);
\filldraw[draw=otInk!70,fill=otInk!40,line width=0.6pt] (5.48,0.7) rectangle (5.72,1.05);
\node[leg,anchor=south] at (5.6,1.1) {micro fixe};
\draw[otMuted,line width=0.5pt] (5.72,0.88) -- (6.3,0.88) -- (6.3,-0.6);
\node[legG,anchor=north] at (6.0,-0.62) {vers le logiciel};
\end{tikzpicture}"""
