# -*- coding: utf-8 -*-
"""Figures de la notion « Photons et effet photoélectrique » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Photons en flèches ondulées, électrons en bleu marine ; droites E_c = h nu - W calculées.
"""
H_EV = 6.63e-34 / 1.60e-19  # h en eV.s

PREAMBULE_EXTRA = r"""
\usetikzlibrary{decorations.pathmorphing}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legR/.style={leg,text=red!65!black},
  photon/.style={line width=1.0pt,decorate,decoration={snake,amplitude=1.2pt,segment length=5pt,post length=2.4mm},-{Stealth[length=2.3mm]}},
  elec/.style={circle,fill=otNavy,inner sep=0pt,minimum size=2.2mm},
  velec/.style={otNavy,line width=1.0pt,-{Stealth[length=2mm]}},
  metal/.style={fill=otRule!80,draw=otInk!70,line width=0.8pt},
}
"""

FIGURES = {}


# ====================================================================== cours : effet photoélectrique
FIGURES["c_photoelec"] = r"""\begin{tikzpicture}
\filldraw[metal] (-0.2,0) rectangle (5.8,0.6);
\node[legG,anchor=north] at (2.8,-0.05) {métal (travail d’extraction $W_{\mathrm{ext}}$)};
\draw[photon,red!70!black] (0.0,2.2) -- (0.8,0.65);
\node[legR,anchor=south] at (0.0,2.25) {$\nu < \nu_{\mathrm{s}}$};
\node[leg,anchor=west,align=left] at (0.75,1.35) {aucun\\électron};
\draw[photon,violet!80!black] (3.4,2.2) -- (4.2,0.65);
\node[leg,text=violet!80!black,anchor=south] at (3.4,2.25) {$\nu \ge \nu_{\mathrm{s}}$};
\node[elec] at (4.4,0.75) {};
\draw[velec] (4.5,0.85) -- (5.2,1.7);
\node[legN,anchor=west,align=left] at (5.25,1.75) {électron émis :\\$E_{\mathrm{c,max}} = h\nu - W_{\mathrm{ext}}$};
\end{tikzpicture}"""


# ====================================================================== graphiques
def axe(options, corps):
    return (r"\begin{axis}[otWeb, yticklabel style={anchor=east,xshift=-1.5pt,yshift=0pt}, "
            + options + "]\n" + corps + "\\end{axis}\n")


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def droite(W, xmax, style):
    ns = W / H_EV / 1e14
    return (f"\\addplot[{style}, domain={ns:.4f}:{xmax}, samples=2] {{{H_EV * 1e14:.6f}*x - {W}}};\n", ns)


d_cs, ns_cs = droite(1.9, 10.1, r"otNavy,line width=1.3pt")
d_zn, ns_zn = droite(4.3, 14, r"otOrange!85!black,line width=1.3pt")
FIGURES["c_ec_nu"] = tikz(axe(
    r"width=6.4cm, height=4.2cm, xmin=0, xmax=15, ymin=0, ymax=2.4, xtick={0,2,...,14}, "
    r"ytick={0,0.5,...,2}, yticklabel style={/pgf/number format/fixed}, "
    r"xlabel={$\nu$ ($10^{14}$ Hz)}, ylabel={$E_{\mathrm{c,max}}$ (eV)}",
    d_cs + d_zn
    + f"\\fill[otNavy] (axis cs:{ns_cs:.3f},0) circle (2pt);\n\\fill[otOrange!85!black] (axis cs:{ns_zn:.3f},0) circle (2pt);\n"
    + f"\\node[legN,anchor=north] at (axis cs:{ns_cs:.3f},-0.28) {{$\\nu_{{\\mathrm{{s}}}}$}};\n"
    + r"\node[legN,anchor=north west] at (axis cs:9.3,1.5) {césium};" "\n"
    + r"\node[legO,anchor=north west] at (axis cs:12.2,0.45) {zinc};" "\n"
    + r"\node[legG,anchor=north west,align=left] at (axis cs:0.4,2.35) {même pente $h$\\pour tous les métaux};" "\n"))

NU6 = [6.0, 7.0, 8.0, 9.0, 10.0]
EC6 = [0.19, 0.60, 1.02, 1.43, 1.84]
FIGURES["ex6_cor"] = tikz(axe(
    r"width=6.4cm, height=4.2cm, xmin=0, xmax=11, ymin=0, ymax=2.2, xtick={0,1,...,10}, "
    r"ytick={0,0.5,...,2}, yticklabel style={/pgf/number format/fixed}, "
    r"xlabel={$\nu$ ($10^{14}$ Hz)}, ylabel={$E_{\mathrm{c,max}}$ (eV)}",
    r"\addplot[otGreenDark,line width=1.2pt,domain=5.54:10.6,samples=2] {0.4125*(x-5.54)};" "\n"
    + "".join(f"\\fill[otNavy] (axis cs:{n},{e}) circle (2.1pt);\n" for n, e in zip(NU6, EC6))
    + r"\fill[otGreenDark] (axis cs:5.54,0) circle (2.2pt);" "\n"
    + r"\node[legV,anchor=north] at (axis cs:5.54,-0.25) {$\nu_{\mathrm{s}} \approx 5{,}5$};" "\n"
    + r"\node[legV,anchor=south east,align=right] at (axis cs:7.6,1.15) {pente :\\$0{,}413$ eV par $10^{14}$ Hz};" "\n"))


# ====================================================================== exercice 4 : électroscope de Hertz
FIGURES["ex4_hertz"] = r"""\begin{tikzpicture}
\draw[otInk!70,line width=0.9pt] (0,0) circle (1.0);
\draw[otInk!70,line width=1.2pt] (0,0.95) -- (0,-0.2);
\draw[otInk!70,line width=1.0pt] (0,-0.2) -- (-0.45,-0.75);
\draw[otInk!70,line width=1.0pt] (0,-0.2) -- (0.45,-0.75);
\draw[otInk!70,line width=1.2pt] (0,1.0) -- (0,1.5);
\filldraw[metal] (-0.9,1.5) rectangle (0.9,1.7);
\node[legG,anchor=west] at (1.0,1.6) {plaque de zinc ($-$)};
\node[legG,anchor=west] at (1.05,-0.45) {feuilles écartées};
\filldraw[fill=otInk!60,draw=otInk!80] (-3.2,2.5) rectangle (-2.4,2.9);
\node[leg,anchor=south] at (-2.8,2.95) {lampe};
\draw[photon,violet!80!black] (-2.3,2.55) -- (-1.0,1.85);
\draw[photon,violet!80!black] (-2.3,2.35) -- (-0.6,1.75);
\node[legG,anchor=north] at (0,-1.1) {électroscope};
\end{tikzpicture}"""


# ====================================================================== exercice 7 : bilan du panneau
FIGURES["ex7_cor"] = r"""\begin{tikzpicture}
\tikzset{boite/.style={draw=otNavy,line width=0.8pt,fill=otNavy!7,rounded corners=2pt,font=\otRegular\fontsize{9.5}{11.5}\selectfont,align=center,inner sep=4pt}}
\node[boite,draw=otOrange!80!black,fill=otOrange!12,minimum width=2.4cm] (l) at (0,0) {lumière reçue\\1 650 W};
\node[boite,draw=otGreenDark,fill=otGreen!12,minimum width=2.4cm] (e) at (4.0,0.75) {électricité\\342 W};
\node[boite,draw=otMuted,fill=otRule!40,minimum width=2.4cm] (p) at (4.0,-0.85) {pertes (chaleur,\\réflexion) 1 308 W};
\draw[otGreenDark,line width=1.2pt,-{Stealth[length=2.6mm]}] (l.east) -- ++(0.3,0) |- (e.west);
\draw[otMuted,line width=1.2pt,-{Stealth[length=2.6mm]}] (l.east) -- ++(0.3,0) |- (p.west);
\node[legV,anchor=south] at (4.0,1.4) {$\eta \approx 21\ \%$};
\end{tikzpicture}"""


# ====================================================================== exercice 8 : seuil du césium
def seuil():
    k = 0.0125  # cm par nm
    s = "\\begin{tikzpicture}\n"
    x0 = 350
    s += f"\\fill[otGreen!25] (0,0) rectangle ({(654 - x0) * k:.3f},0.5);\n"
    s += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({(760 - x0) * k:.3f},0);\n"
    s += f"\\node[legG,anchor=west] at ({(762 - x0) * k:.3f},0) {{$\\lambda$ (nm)}};\n"
    for lam in (400, 500, 600, 700):
        x = (lam - x0) * k
        s += f"\\draw[otMuted,line width=0.45pt] ({x:.3f},0) -- ({x:.3f},-0.1);\n"
        s += f"\\node[legG,anchor=north,font=\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont] at ({x:.3f},-0.12) {{{lam}}};\n"
        col = "otGreenDark" if lam < 654 else "red!65!black"
        s += f"\\fill[{col}] ({x:.3f},0.25) circle (2.2pt);\n"
    xs = (654 - x0) * k
    s += f"\\draw[otGreenDark,line width=1.0pt] ({xs:.3f},-0.05) -- ({xs:.3f},0.85);\n"
    s += f"\\node[legV,anchor=south] at ({xs:.3f},0.9) {{$\\lambda_{{\\mathrm{{s}}}} \\approx 654$ nm}};\n"
    s += f"\\node[legV,anchor=south] at ({(500 - x0) * k:.3f},0.55) {{effet photoélectrique}};\n"
    s += f"\\node[legR,anchor=south west] at ({(662 - x0) * k:.3f},0.55) {{pas d’effet}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex8_cor"] = seuil()


# ====================================================================== exercice 9 : trois expériences
def experiences():
    s = "\\begin{tikzpicture}\n"
    lignes = [("A : 600 nm,\\\\faible", "orange!90!black", 1, 1), ("B : 600 nm,\\\\intense", "orange!90!black", 3, 3),
              ("C : 700 nm,\\\\très intense", "red!70!black", 4, 0)]
    for i, (titre, col, nph, nel) in enumerate(lignes):
        y = -i * 1.35
        s += f"\\filldraw[metal] (2.6,{y - 0.45:.2f}) rectangle (2.85,{y + 0.45:.2f});\n"
        s += f"\\node[leg,anchor=east] at (0.15,{y:.2f}) {{{titre}}};\n"
        for j in range(nph):
            yy = y + 0.3 - j * 0.2
            s += f"\\draw[photon,{col}] (0.4,{yy:.2f}) -- (2.55,{yy:.2f});\n"
        for j in range(nel):
            yy = y + 0.3 - j * 0.3
            s += f"\\node[elec] at (3.05,{yy:.2f}) {{}};\n\\draw[velec] (3.15,{yy:.2f}) -- (3.85,{yy:.2f});\n"
        if nel == 0:
            s += f"\\node[legR,anchor=west] at (3.0,{y:.2f}) {{aucun électron}};\n"
    s += "\\node[legN,anchor=west,align=left] at (4.0,-0.5) {A et B : même\\\\vitesse ;\\\\B : plus\\\\d’électrons};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex9_cor"] = experiences()


# ====================================================================== exercice 11 : énergies de gap
def gaps():
    k = 0.85  # cm par eV
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otMuted,line width=0.6pt,-{Stealth[length=2mm]}] (0,0) -- (0,3.0);\n"
    s += "\\draw[otMuted,line width=0.6pt] (0,0) -- (4.6,0);\n"
    s += "\\node[legG,anchor=south] at (0,3.05) {$E_{\\mathrm{g}}$ (eV)};\n"
    for v in (1, 2, 3):
        s += f"\\draw[otMuted,line width=0.45pt] (0,{v * k:.3f}) -- (-0.1,{v * k:.3f});\n"
        s += f"\\node[legG,anchor=east] at (-0.12,{v * k:.3f}) {{{v}}};\n"
    for i, (nom, val, coul) in enumerate((("bleue", 2.64, "blue!55"), ("rouge", 1.97, "red!55"),
                                          ("infrarouge", 1.32, "otInk!35"))):
        x = 0.5 + i * 1.45
        s += f"\\filldraw[fill={coul},draw=otInk!60,line width=0.5pt] ({x:.2f},0) rectangle ({x + 0.8:.2f},{val * k:.3f});\n"
        s += f"\\node[leg,anchor=south] at ({x + 0.4:.2f},{val * k + 0.03:.3f}) {{{str(val).replace('.', '{,}')}}};\n"
        s += f"\\node[leg,anchor=north] at ({x + 0.4:.2f},-0.06) {{{nom}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex11_cor"] = gaps()


# ====================================================================== exercice 12 : niveaux de l'hydrogène
def niveaux(fleches=False):
    k = 0.3  # cm par eV (niveaux à l'échelle)
    s = "\\begin{tikzpicture}\n"
    for n, nom in ((1, "$n = 1$"), (2, "$n = 2$"), (3, "$n = 3$"), (4, "$n = 4$")):
        y = (13.6 - 13.6 / n ** 2) * k
        s += f"\\draw[otNavy,line width=1.0pt] (0,{y:.3f}) -- (3.2,{y:.3f});\n"
        if n != 4:
            s += f"\\node[legN,anchor=west] at (3.3,{y:.3f}) {{{nom}}};\n"
    y_inf = 13.6 * k
    s += f"\\draw[otNavy,line width=1.0pt,dash pattern=on 3pt off 2pt] (0,{y_inf:.3f}) -- (3.2,{y_inf:.3f});\n"
    s += f"\\node[legN,anchor=west] at (3.3,{y_inf:.3f}) {{$n \\to \\infty$ : $0$ eV}};\n"
    y3, y2, y1 = [(13.6 - 13.6 / n ** 2) * k for n in (3, 2, 1)]
    if fleches:
        s += f"\\draw[red!70!black,line width=1.1pt,-{{Stealth[length=2.2mm]}}] (0.9,{y3:.3f}) -- (0.9,{y2 + 0.04:.3f});\n"
        s += f"\\node[legR,anchor=east] at (0.82,{(y3 + y2) / 2:.3f}) {{H$\\alpha$ : $1{{,}}89$ eV}};\n"
        s += f"\\draw[violet!80!black,line width=1.1pt,-{{Stealth[length=2.2mm]}}] (1.9,{y2:.3f}) -- (1.9,{y1 + 0.04:.3f});\n"
        s += f"\\node[leg,text=violet!80!black,anchor=east,align=right] at (1.82,1.5) {{émission UV :\\\\$10{{,}}2$ eV}};\n"
        s += f"\\draw[otGreenDark,line width=1.1pt,-{{Stealth[length=2.2mm]}}] (2.9,{y1:.3f}) -- (2.9,{13.6 * k - 0.04:.3f});\n"
        s += f"\\node[legV,anchor=west,align=left] at (2.98,1.0) {{ionisation :\\\\$13{{,}}6$ eV}};\n"
    s += f"\\node[legG,anchor=north] at (1.6,-0.1) {{niveau fondamental}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex12_niveaux"] = niveaux()


# ====================================================================== refonte du 2026-11-12 : nouvelles figures
# cours : cellule photoélectrique (ampoule, cathode, anode, générateur, microampèremètre)
FIGURES["c_cellule"] = r"""\begin{tikzpicture}
\draw[otMuted,line width=0.8pt] (0,0) ellipse (1.75 and 1.15);
\draw[otInk!75,line width=2.4pt] (-0.6,0.7) .. controls (-0.98,0.3) and (-0.98,-0.3) .. (-0.6,-0.7);
\draw[otInk!75,line width=2.0pt] (0.45,-0.4) -- (0.45,0.4);
\draw[photon,violet!80!black] (-0.4,2.1) -- (-0.7,0.5);
\draw[photon,violet!80!black] (0.05,2.1) -- (-0.78,0.15);
\node[leg,text=violet!80!black,anchor=south] at (-0.18,2.15) {lumière};
\node[elec] at (-0.66,-0.2) {};
\draw[velec] (-0.55,-0.2) -- (0.3,-0.1);
\node[elec] at (-0.56,-0.48) {};
\draw[velec] (-0.45,-0.47) -- (0.3,-0.33);
\node[elec] at (-2.35,-1.45) {};
\node[legN,anchor=west] at (-2.22,-1.45) {électron};
\node[leg,anchor=west] at (0.55,-0.3) {anode};
\node[leg,anchor=east] at (-1.85,0.3) {cathode};
\draw[otInk,line width=0.7pt] (-0.6,-0.7) -- (-0.6,-2.0) -- (0.9,-2.0);
\draw[otInk,line width=0.7pt] (1.05,-2.0) -- (2.6,-2.0) -- (2.6,-1.11);
\draw[otInk,line width=0.7pt] (2.6,-0.49) -- (2.6,0.4) -- (0.45,0.4);
\draw[otInk,line width=0.7pt] (2.6,-0.8) circle (0.31);
\node[leg] at (2.6,-0.8) {$\mu$A};
\draw[otInk,line width=1.4pt] (0.9,-1.85) -- (0.9,-2.15);
\draw[otInk,line width=0.9pt] (1.05,-1.72) -- (1.05,-2.28);
\node[legG,anchor=north] at (0.98,-2.32) {générateur};
\node[leg,anchor=south] at (1.13,-1.72) {$+$};
\node[leg,anchor=south] at (0.8,-1.85) {$-$};
\end{tikzpicture}"""

# cours : absorption et émission d'un photon
FIGURES["c_absem"] = r"""\begin{tikzpicture}
\draw[otNavy,line width=1.0pt] (0,0) -- (1.6,0);
\draw[otNavy,line width=1.0pt] (0,1.4) -- (1.6,1.4);
\node[legN,anchor=west] at (1.65,0) {$E_1$};
\node[legN,anchor=west] at (1.65,1.4) {$E_2$};
\draw[photon,otOrange!85!black] (-1.3,0.7) -- (0.6,0.7);
\node[legO,anchor=south] at (-0.55,0.8) {$h\nu$};
\draw[otGreenDark,line width=1.1pt,-{Stealth[length=2.2mm]}] (0.9,0.06) -- (0.9,1.34);
\node[leg,anchor=south] at (0.8,1.55) {absorption};
\draw[otNavy,line width=1.0pt] (3.6,0) -- (5.2,0);
\draw[otNavy,line width=1.0pt] (3.6,1.4) -- (5.2,1.4);
\node[legN,anchor=east] at (3.55,0) {$E_1$};
\node[legN,anchor=east] at (3.55,1.4) {$E_2$};
\draw[otGreenDark,line width=1.1pt,-{Stealth[length=2.2mm]}] (3.9,1.34) -- (3.9,0.06);
\draw[photon,otOrange!85!black] (4.2,0.7) -- (6.1,0.7);
\node[legO,anchor=south] at (5.3,0.8) {$h\nu = E_2 - E_1$};
\node[leg,anchor=south] at (4.4,1.55) {émission};
\end{tikzpicture}"""


# ====================================================================== reprise du 2026-11-19
FIGURES["ex12_cor"] = niveaux(fleches=True)


def _bilan(nums=None):
    """Bilan d'énergie de l'effet photoélectrique ; nums = (h nu, W, Ec) en eV pour la version chiffrée."""
    k = 1.0 if nums is None else 1.15
    W, E = (1.8, 3.0) if nums is None else (nums[1] * k, nums[0] * k)
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otNavy,line width=1.0pt] (0,0) -- (2.6,0);\n"
    s += "\\node[legN,anchor=west,align=left] at (2.7,0) {électron dans le métal\\\\(le moins lié)};\n"
    s += f"\\draw[otNavy,line width=0.9pt,dash pattern=on 3pt off 2pt] (0,{W:.3f}) -- (2.6,{W:.3f});\n"
    s += f"\\node[legN,anchor=west,align=left] at (2.7,{W:.3f}) {{électron juste sorti,\\\\immobile}};\n"
    s += f"\\draw[otNavy,line width=0.9pt,dash pattern=on 1pt off 1.5pt] (0,{E:.3f}) -- (2.6,{E:.3f});\n"
    s += f"\\node[legN,anchor=west,align=left] at (2.7,{E:.3f}) {{électron libre,\\\\le plus rapide}};\n"
    s += f"\\draw[violet!80!black,line width=1.2pt,-{{Stealth[length=2.4mm]}}] (0.6,0) -- (0.6,{E - 0.03:.3f});\n"
    hv = "$h\\nu$" if nums is None else f"$h\\nu = {nums[0]:.2f}$ eV".replace(".", "{,}")
    s += f"\\node[leg,text=violet!80!black,anchor=east] at (0.5,{E / 2:.3f}) {{{hv}}};\n"
    s += f"\\draw[cote] (1.9,0) -- (1.9,{W:.3f});\n"
    w = "$W_{\\mathrm{ext}}$" if nums is None else f"$W_{{\\mathrm{{ext}}}} = {nums[1]:.1f}$ eV".replace(".", "{,}")
    s += f"\\node[legG,anchor=west] at (1.98,{W / 2:.3f}) {{{w}}};\n"
    s += f"\\draw[cote] (1.9,{W:.3f}) -- (1.9,{E:.3f});\n"
    ec = "$E_{\\mathrm{c,max}}$" if nums is None else f"$E_{{\\mathrm{{c,max}}}} = {nums[2]:.2f}$ eV".replace(".", "{,}")
    s += f"\\node[legV,anchor=west] at (1.98,{(W + E) / 2:.3f}) {{{ec}}};\n"
    s += "\\node[leg,anchor=north] at (1.6,-0.45) {un photon, un électron : $h\\nu = W_{\\mathrm{ext}} + E_{\\mathrm{c,max}}$};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_bilan"] = _bilan()
FIGURES["ex5_bilan_cor"] = _bilan((3.11, 1.9, 1.21))


# ---------------------------------------------------------------------- exercice 10 : partage de l'énergie d'un photon (corrigé)
def _partage():
    L = 6.0
    a = 0.50 / 2.26 * L
    s = "\\begin{tikzpicture}\n"
    s += f"\\filldraw[fill=otGreen!35,draw=otGreenDark,line width=0.7pt] (0,0) rectangle ({a:.3f},0.7);\n"
    s += f"\\filldraw[fill=otRule!70,draw=otInk!60,line width=0.7pt] ({a:.3f},0) rectangle ({L},0.7);\n"
    s += f"\\node[legG] at ({(a + L) / 2:.3f},0.35) {{énergie interne : $1{{,}}76$ eV}};\n"
    s += f"\\draw[cote] (0,1.0) -- ({L},1.0);\n"
    s += f"\\node[leg,anchor=south] at ({L / 2},1.05) {{énergie d’un photon : $2{{,}}26$ eV}};\n"
    s += f"\\node[legV,anchor=north,align=center] at ({a / 2:.3f},-0.1) {{au circuit :\\\\$e\\,U = 0{{,}}50$ eV}};\n"
    s += f"\\node[leg,anchor=north west,align=left] at ({a + 0.75:.3f},-0.1) {{le reste chauffe la cellule ;\\\\au mieux $\\dfrac{{0{{,}}50}}{{2{{,}}26}} \\approx 22\\ \\%$ de l’énergie\\\\lumineuse va au circuit}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex10_partage_cor"] = _partage()


# ====================================================================== reprise du 27/11 (audit) : schéma d'énoncé
FIGURES["en5_cesium"] = r"""\begin{tikzpicture}
\filldraw[metal] (-0.2,0) rectangle (4.2,0.6);
\node[legG,anchor=north] at (2.0,-0.05) {cathode en césium ($W_{\mathrm{ext}} = 1{,}9$ eV)};
\draw[photon,violet!80!black] (1.0,2.2) -- (1.8,0.65);
\draw[photon,violet!80!black] (2.2,2.2) -- (3.0,0.65);
\node[leg,text=violet!80!black,anchor=south] at (1.6,2.25) {lumière de longueur d’onde $400$ nm};
\end{tikzpicture}"""
