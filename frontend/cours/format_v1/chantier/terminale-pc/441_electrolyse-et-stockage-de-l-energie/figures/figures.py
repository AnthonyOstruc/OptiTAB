# -*- coding: utf-8 -*-
"""Figures de la notion « Électrolyse et stockage de l'énergie » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Fonction `electrolyseur` : un bécher, deux électrodes, un générateur (bornes + et −) et, au choix,
le sens des électrons et des annotations. Corrigés en vert.
"""

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!75!black},
  signe/.style={font=\otMedium\fontsize{11}{12}\selectfont,inner sep=1pt},
  verre/.style={draw=otNavy,line width=0.8pt,line join=round},
  fil/.style={draw=otInk!75,line width=0.9pt},
  fleche/.style={line width=1.0pt,-{Stealth[length=2.3mm]}},
  repere/.style={draw=otMuted,line width=0.45pt},
}
"""

FIGURES = {}
VERT = "otGreenDark"


def generateur(x, y, signes=("+", "−"), nom="générateur", couleur_signes="otInk", dessous=False):
    """Boîte du générateur centrée en (x, y) ; bornes à gauche et à droite."""
    s = (f"\\filldraw[fill=white,draw=otInk!75,line width=0.8pt,rounded corners=1pt] "
         f"({x - 0.55},{y - 0.25}) rectangle ({x + 0.55},{y + 0.25});\n")
    if dessous:
        s += f"\\node[legG,anchor=north] at ({x},{y - 0.3}) {{{nom}}};\n"
    else:
        s += f"\\node[legG,anchor=south] at ({x},{y + 0.3}) {{{nom}}};\n"
    s += f"\\node[signe,text={couleur_signes}] at ({x - 0.33},{y}) {{{signes[0]}}};\n"
    s += f"\\node[signe,text={couleur_signes}] at ({x + 0.33},{y}) {{{signes[1]}}};\n"
    return s


def electrolyseur(nom_g, nom_d, sol, liquide="otNavy!12", col_g="otMuted!45", col_d="otMuted!45",
                  signes=("+", "−"), electrons=False, coul_e="otNavy", annot="", nom_gen="générateur",
                  medaille=False, epais_g=0.26, couleur_signes="otInk"):
    s = "\\begin{tikzpicture}\n"
    s += f"\\fill[{liquide}] (-1.65,0.05) rectangle (1.65,1.75);\n"
    s += r"\draw[otNavy!45,line width=0.4pt] (-1.65,1.75) -- (1.65,1.75);" "\n"
    s += r"\draw[verre] (-1.7,2.3) -- (-1.7,0) -- (1.7,0) -- (1.7,2.3);" "\n"
    eg = epais_g / 2
    s += f"\\filldraw[draw=otInk!70,fill={col_g},line width=0.6pt] ({-0.85 - eg},0.35) rectangle ({-0.85 + eg},2.75);\n"
    if medaille:
        s += r"\draw[otInk!70,line width=0.9pt] (0.85,0.95) -- (0.85,2.75);" "\n"
        s += f"\\filldraw[draw=otInk!70,fill={col_d},line width=0.6pt] (0.85,0.62) circle (0.34);\n"
    else:
        s += f"\\filldraw[draw=otInk!70,fill={col_d},line width=0.6pt] (0.72,0.35) rectangle (0.98,2.75);\n"
    s += r"\draw[fil] (-0.85,2.75) -- (-0.85,3.7) -- (-0.55,3.7);" "\n"
    s += r"\draw[fil] (0.55,3.7) -- (0.85,3.7) -- (0.85,2.75);" "\n"
    s += generateur(0, 3.7, signes, nom_gen, couleur_signes)
    s += f"\\node[leg,anchor=south east] at ({-1.0 - eg},2.38) {{{nom_g}}};\n"
    s += f"\\node[leg,anchor=south west] at (1.1,2.38) {{{nom_d}}};\n"
    s += f"\\node[legG,anchor=north] at (0,-0.08) {{{sol}}};\n"
    if electrons:
        # flèches côté intérieur des fils, entre les électrodes (l'extérieur porte les noms)
        s += f"\\draw[fleche,{coul_e}] (-0.6,2.95) -- (-0.6,3.4);\n"
        s += f"\\node[leg,text={coul_e},anchor=west] at (-0.52,3.12) {{$\\mathrm{{e^-}}$}};\n"
        s += f"\\draw[fleche,{coul_e}] (0.6,3.4) -- (0.6,2.95);\n"
        s += f"\\node[leg,text={coul_e},anchor=east] at (0.52,3.12) {{$\\mathrm{{e^-}}$}};\n"
    s += annot
    return s + "\\end{tikzpicture}"


def bulles(x, y0, y1, cote=1):
    return "".join(f"\\draw[otInk!55,line width=0.4pt,fill=white] ({x + cote * (0.22 + 0.06 * (k % 2))},{y0 + k * (y1 - y0) / 4}) circle (0.055);\n"
                   for k in range(5))


def depot(x, y0, y1, couleur="otOrange!80!black"):
    return "".join(f"\\fill[{couleur}] ({x - 0.17},{y0 + k * (y1 - y0) / 5}) circle (0.05); "
                   f"\\fill[{couleur}] ({x + 0.17},{y0 + 0.08 + k * (y1 - y0) / 5}) circle (0.05);\n"
                   for k in range(6))


# ====================================================================== cours et fiche : électrolyseur
annot_c = (bulles(-0.85, 0.5, 1.5) + depot(0.85, 0.45, 1.55)
           + r"\fill[otOrange!35,opacity=0.8] (-1.6,0.1) rectangle (-1.06,1.7);" "\n"
           + r"\node[leg,anchor=north,align=left] at (0,-0.6) {\textbf{anode} (borne $+$), oxydation :\\"
             r"\quad\cm{2 Br- -> Br2 + 2 e-}\\[3pt]\textbf{cathode} (borne $-$), réduction :\\"
             r"\quad\cm{Cu^2+ + 2 e- -> Cu}};" "\n")
FIGURES["c_electrolyseur"] = electrolyseur(r"anode", r"cathode", r"solution de \cm{Cu^2+}, \cm{Br-}",
                                           electrons=True, annot=annot_c)


# ====================================================================== électrolyse de l'eau
def eau(gaz_g, gaz_d, h_g=1.4, h_d=0.7, signes=("−", "+"), noms=("cathode", "anode")):
    s = "\\begin{tikzpicture}\n"
    s += r"\fill[otNavy!12] (-2.0,0.05) rectangle (2.0,1.1);" "\n"
    s += r"\draw[verre] (-2.05,1.35) -- (-2.05,0) -- (2.05,0) -- (2.05,1.35);" "\n"
    for x, h, gaz, ancre, dx in ((-0.9, h_g, gaz_g, "east", -0.45), (0.9, h_d, gaz_d, "west", 0.45)):
        haut = 3.6
        s += f"\\fill[otNavy!12] ({x - 0.27},0.3) rectangle ({x + 0.27},{haut - h});\n"
        s += f"\\fill[white] ({x - 0.27},{haut - h}) rectangle ({x + 0.27},{haut - 0.05});\n"
        s += f"\\draw[otNavy!45,line width=0.4pt] ({x - 0.27},{haut - h}) -- ({x + 0.27},{haut - h});\n"
        s += (f"\\draw[verre] ({x - 0.3},0.3) -- ({x - 0.3},{haut - 0.3}) arc[start angle=180,end angle=0,radius=0.3] "
              f"-- ({x + 0.3},0.3);\n")
        for k in range(1, 9):
            yy = haut - 0.3 * k
            s += f"\\draw[otNavy!50,line width=0.35pt] ({x + 0.3},{yy:.2f}) -- ({x + 0.16},{yy:.2f});\n"
        s += f"\\filldraw[draw=otInk!70,fill=otMuted!45,line width=0.5pt] ({x - 0.07},0.12) rectangle ({x + 0.07},0.75);\n"
        s += f"\\node[leg,anchor={ancre}] at ({x + dx},{haut - h / 2 + 0.05}) {{{gaz}}};\n"
        s += f"\\draw[fil] ({x},0.12) -- ({x},-0.55) -- ({0.55 if x > 0 else -0.55},-0.55);\n"
    s += generateur(0, -0.55, signes, "générateur", dessous=True)
    if noms[0]:
        s += f"\\node[legG,anchor=east] at (-1.02,-0.32) {{{noms[0]}}};\n"
        s += f"\\node[legG,anchor=west] at (1.02,-0.32) {{{noms[1]}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_eau"] = eau(r"dihydrogène\\\cm{H2}", r"dioxygène\\\cm{O2}")
FIGURES["ex5_eau"] = eau(r"tube 1", r"tube 2", noms=("", ""))


# ====================================================================== accumulateur : décharge et charge
def panneau(x0, titre, charge):
    s = f"\\begin{{scope}}[shift={{({x0},0)}}]\n"
    s += r"\fill[otNavy!12] (-1.15,0.05) rectangle (1.15,1.55);" "\n"
    s += r"\draw[verre] (-1.2,2.0) -- (-1.2,0) -- (1.2,0) -- (1.2,2.0);" "\n"
    s += r"\filldraw[draw=otInk!70,fill=otMuted!45,line width=0.6pt] (-0.68,0.3) rectangle (-0.44,2.4);" "\n"
    s += r"\filldraw[draw=otInk!70,fill=otOrange!40,line width=0.6pt] (0.44,0.3) rectangle (0.68,2.4);" "\n"
    s += r"\draw[fil] (-0.56,2.4) -- (-0.56,3.3) -- (-0.45,3.3);" "\n"
    s += r"\draw[fil] (0.45,3.3) -- (0.56,3.3) -- (0.56,2.4);" "\n"
    if charge:
        s += generateur(0, 3.3, ("−", "+"), "chargeur").replace("-0.55", "-0.45").replace("+ 0.55", "+ 0.45")
    else:
        s += r"\draw[fil] (-0.45,3.3) -- (-0.3,3.3); \draw[fil] (0.3,3.3) -- (0.45,3.3);" "\n"
        s += r"\filldraw[fill=otOrange!25,draw=otInk!75,line width=0.8pt] (0,3.3) circle (0.3);" "\n"
        s += r"\draw[otInk!75,line width=0.7pt] (-0.21,3.09) -- (0.21,3.51) (-0.21,3.51) -- (0.21,3.09);" "\n"
        s += r"\node[legG,anchor=south] at (0,3.62) {lampe};" "\n"
    s += f"\\node[leg,anchor=south,font=\\otMedium\\fontsize{{9.5}}{{11.5}}\\selectfont] at (0,4.15) {{{titre}}};\n"
    if charge:
        s += r"\draw[fleche,otNavy] (0.88,2.55) -- (0.88,3.1); \draw[fleche,otNavy] (-0.88,3.1) -- (-0.88,2.55);" "\n"
        bas_g, bas_d = r"pôle $-$\\\textbf{cathode}\\réduction", r"pôle $+$\\\textbf{anode}\\oxydation"
    else:
        s += r"\draw[fleche,otNavy] (-0.88,2.55) -- (-0.88,3.1); \draw[fleche,otNavy] (0.88,3.1) -- (0.88,2.55);" "\n"
        bas_g, bas_d = r"pôle $-$\\\textbf{anode}\\oxydation", r"pôle $+$\\\textbf{cathode}\\réduction"
    s += r"\node[leg,text=otNavy,anchor=east] at (-0.95,2.82) {$\mathrm{e^-}$};" "\n"
    s += r"\node[leg,text=otNavy,anchor=west] at (0.95,2.82) {$\mathrm{e^-}$};" "\n"
    s += f"\\node[leg,anchor=north east] at (-0.06,-0.1) {{{bas_g}}};\n"
    s += f"\\node[leg,anchor=north west] at (0.06,-0.1) {{{bas_d}}};\n"
    return s + "\\end{scope}\n"


FIGURES["c_accumulateur"] = ("\\begin{tikzpicture}\n" + panneau(0, r"décharge : pile", False)
                             + panneau(4.4, r"charge : électrolyse", True) + "\\end{tikzpicture}")


# ====================================================================== exercice 2 : chlorure de cuivre
FIGURES["ex2_electrolyseur"] = electrolyseur("A", "B", r"solution de \cm{Cu^2+}, \cm{Cl-}")
annot2 = (r"\draw[fleche,otGreenDark] (0.25,1.05) -- (0.62,1.05); \node[legV,anchor=south] at (0.3,1.12) {\cm{Cu^2+}};" "\n"
          r"\draw[fleche,otGreenDark] (-0.25,0.6) -- (-0.62,0.6); \node[legV,anchor=north] at (-0.3,0.52) {\cm{Cl-}};" "\n"
          r"\node[legV,anchor=north] at (0,-0.6) {A : anode (oxydation)\quad B : cathode (réduction)};" "\n"
          + depot(0.85, 0.45, 1.55))
FIGURES["ex2_cor"] = electrolyseur("A", "B", r"solution de \cm{Cu^2+}, \cm{Cl-}", electrons=True, coul_e=VERT,
                                   annot=annot2)

# ====================================================================== exercice 4 : médaille
annot4 = (r"\node[legV,anchor=north] at (0,-0.6) {plaque : anode (oxydation)\\médaille : cathode (réduction)};" "\n")
FIGURES["ex4_medaille_cor"] = electrolyseur(r"plaque\\de cuivre", r"médaille", r"solution de \cm{Cu^2+}, \cm{SO4^2-}",
                                            col_g="otOrange!55", col_d="otOrange!30", medaille=True,
                                            electrons=True, coul_e=VERT, annot=annot4, couleur_signes=VERT)

# ====================================================================== exercice 6 : plomb en charge
annot6 = (r"\node[legV,anchor=north] at (0,-0.6) {électrode $+$ : anode (oxydation)\\"
          r"électrode $-$ : cathode (réduction)};" "\n")
FIGURES["ex6_plomb_cor"] = electrolyseur(r"électrode $+$\\\cm{PbO2}", r"électrode $-$\\\cm{Pb}",
                                         r"acide sulfurique", col_g="otOrange!70!black!60", col_d="otMuted!45",
                                         electrons=True, coul_e=VERT, annot=annot6, nom_gen="chargeur",
                                         couleur_signes=VERT)

# ====================================================================== exercice 9 : affinage
annot9 = ("".join(f"\\fill[otOrange!60!black] ({-0.85 + dx},{0.16 + dy}) circle (0.045);\n"
                  for dx, dy in ((-0.25, 0), (-0.1, 0.05), (0.05, 0), (0.2, 0.06), (0.32, 0), (-0.32, 0.07), (0.12, 0.12)))
          + r"\draw[repere] (-1.12,0.2) -- (-2.05,0.2); \node[leg,anchor=east] at (-2.08,0.2) {boues};" "\n")
FIGURES["ex9_affinage"] = electrolyseur(r"anode :\\cuivre impur", r"cathode :\\cuivre pur",
                                        r"solution de \cm{Cu^2+}, \cm{SO4^2-}, acidifiée", col_g="otOrange!45!otMuted!60",
                                        col_d="otOrange!55", epais_g=0.42, annot=annot9)


# ====================================================================== exercice 10 : aluminium
FIGURES["ex10_alu"] = r"""\begin{tikzpicture}
\filldraw[fill=otMuted!30,draw=otInk!70,line width=0.8pt] (-2.2,0) rectangle (2.2,2.2);
\fill[otOrange!22] (-1.95,0.7) rectangle (1.95,1.95);
\fill[otMuted!55] (-1.95,0.25) rectangle (1.95,0.7);
\draw[otInk!50,line width=0.4pt] (-1.95,0.7) -- (1.95,0.7);
\filldraw[fill=otInk!60,draw=otInk!80,line width=0.6pt] (-1.55,1.05) rectangle (-0.45,2.75);
\filldraw[fill=otInk!60,draw=otInk!80,line width=0.6pt] (0.45,1.05) rectangle (1.55,2.75);
\foreach \x/\y in {-1.65/1.3,-0.35/1.55,0.35/1.25,1.65/1.6,-1.6/1.75,0.4/1.75}{\draw[otInk!55,line width=0.4pt,fill=white] (\x,\y) circle (0.055);}
\draw[fil] (-1.0,2.75) -- (-1.0,3.15) -- (1.0,3.15) -- (1.0,2.75);
\draw[fil] (0,3.15) -- (0,3.45);
\node[signe] at (0,3.62) {$+$};
\draw[fil] (-2.2,0.1) -- (-2.6,0.1) -- (-2.6,-0.35);
\node[signe] at (-2.6,-0.52) {$-$};
\draw[repere] (1.55,2.5) -- (2.5,2.5); \node[leg,anchor=west,align=left] at (2.55,2.5) {anodes en carbone};
\draw[repere] (1.7,1.5) -- (2.5,1.5); \node[leg,anchor=west,align=left] at (2.55,1.5) {bain : \cm{Al2O3}\\dans la cryolithe};
\draw[repere] (1.7,0.47) -- (2.5,0.47); \node[leg,anchor=west,align=left] at (2.55,0.47) {aluminium liquide};
\draw[repere] (2.0,0.12) -- (2.5,-0.35); \node[leg,anchor=west,align=left] at (2.55,-0.35) {cuve : cathode};
\end{tikzpicture}"""


# ====================================================================== exercice 11 : chaîne du dihydrogène
def chaine():
    blocs = [("électrolyseur", r"$\eta_1 = \,?$"), ("stockage sous pression", r"$\eta_2 = 90~\%$"),
             ("pile à combustible", r"$\eta_3 = 50~\%$")]
    s = "\\begin{tikzpicture}\n"
    s += r"\node[leg,font=\otMedium\fontsize{9.5}{11.5}\selectfont] at (0,0) {électricité éolienne};" "\n"
    y = 0
    for k, (nom, eta) in enumerate(blocs):
        y -= 1.75
        depart = y + 1.5 if k == 0 else y + 1.75 - 0.5
        s += f"\\draw[fleche,otNavy] (0,{depart:.2f}) -- (0,{y + 0.52:.2f});\n"
        if k == 1:
            s += f"\\node[legN,anchor=west] at (0.2,{y + 1.0}) {{\\cm{{H2}}}};\n"
        if k == 2:
            s += f"\\node[legN,anchor=west] at (0.2,{y + 1.0}) {{\\cm{{H2}} stocké}};\n"
        s += (f"\\filldraw[fill=otNavy!7,draw=otNavy,line width=0.7pt,rounded corners=2pt] "
              f"(-2.1,{y - 0.48}) rectangle (2.1,{y + 0.48});\n")
        s += f"\\node[leg] at (0,{y}) {{{nom}\\\\{eta}}};\n"
    y -= 1.6
    s += f"\\draw[fleche,otNavy] (0,{y + 1.12}) -- (0,{y + 0.25});\n"
    s += f"\\node[leg,font=\\otMedium\\fontsize{{9.5}}{{11.5}}\\selectfont] at (0,{y}) {{électricité restituée}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex11_chaine"] = chaine()

# ====================================================================== chaîne de rendements avec les énergies (cours, exercice 11 corrigé)
def chaine_valeurs(etas, couleur="otNavy", vert=False):
    noms = ["électrolyseur", "stockage sous pression", "pile à combustible"]
    st_val = "legV" if vert else "legN"
    e = 100.0
    s = "\\begin{tikzpicture}\n"
    s += r"\node[leg,font=\otMedium\fontsize{9.5}{11.5}\selectfont] at (0,0) {électricité consommée : $100$ kWh};" "\n"
    y = 0
    for k, (nom, eta) in enumerate(zip(noms, etas)):
        y -= 1.75
        depart = y + 1.5 if k == 0 else y + 1.75 - 0.5
        s += f"\\draw[fleche,{couleur}] (0,{depart:.2f}) -- (0,{y + 0.52:.2f});\n"
        s += (f"\\filldraw[fill=otNavy!7,draw=otNavy,line width=0.7pt,rounded corners=2pt] "
              f"(-2.1,{y - 0.48}) rectangle (2.1,{y + 0.48});\n")
        s += f"\\node[leg] at (0,{y}) {{{nom}\\\\$\\eta = {nb_pct(eta)}~\\%$}};\n"
        e *= eta
        s += f"\\node[{st_val},anchor=west] at (2.3,{y - 0.75:.2f}) {{reste ${nb_kwh(e)}$ kWh}};\n"
    y -= 1.6
    s += f"\\draw[fleche,{couleur}] (0,{y + 1.12}) -- (0,{y + 0.25});\n"
    s += (f"\\node[{st_val},font=\\otMedium\\fontsize{{9.5}}{{11.5}}\\selectfont] at (0,{y}) "
          f"{{électricité restituée : ${nb_kwh(e)}$ kWh}};\n")
    return s + "\\end{tikzpicture}"


def nb_pct(x):
    return f"{round(100 * x)}"


def nb_kwh(x):
    return (f"{x:.0f}" if abs(x - round(x)) < 0.05 else f"{x:.1f}").replace(".", "{,}")


FIGURES["c_rendements"] = chaine_valeurs([0.70, 0.90, 0.50])
FIGURES["ex11_rendements_cor"] = chaine_valeurs([0.69, 0.90, 0.50], "otGreenDark", vert=True)

# ====================================================================== cours : masse déposée en fonction de la durée
_k = 63.5 * 1.2 / (2 * 96500)
FIGURES["c_masse_temps"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, grid=both, width=6.6cm, height=5.0cm, xmin=0, xmax=3900, ymin=0, ymax=1.75,
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south},
  xtick={0,600,...,3600}, ytick={0,0.4,...,1.6}, scaled x ticks=false,
  xticklabel style={/pgf/number format/1000 sep={\,}},
  yticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill},
  xlabel={$\Delta t$ (s)}, ylabel={$m$ (g)}, clip=false]
\addplot[otNavy,line width=1.2pt,domain=0:3800,samples=2] {""" + f"{_k:.6e}" + r"""*x};
\addplot[only marks, mark=*, mark size=2.1pt, otInk] coordinates {(600,0.24) (1800,0.71) (3600,1.42)};
\node[leg,anchor=west] at (axis cs:700,0.24) {$0{,}24$ g};
\node[leg,anchor=north west] at (axis cs:1850,0.69) {$0{,}71$ g};
\node[leg,anchor=south east] at (axis cs:3530,1.46) {$1{,}42$ g};
\node[legN,anchor=west] at (axis cs:150,1.32) {cuivre, $I = 1{,}2$ A};
\end{axis}
\end{tikzpicture}"""

# ====================================================================== exercice 8 : durée d'argenture en fonction de l'intensité (corrigé)
_pts_t = " ".join(f"({i:.3f},{894.3 / i:.1f})" for i in [0.35 + 2.0 * j / 120 for j in range(121)])
_pts_t9 = " ".join(f"({i:.3f},{894.3 / (0.9 * i):.1f})" for i in [0.4 + 1.95 * j / 120 for j in range(121)])
FIGURES["ex8_duree_cor"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, grid=both, width=6.6cm, height=5.0cm, xmin=0, xmax=2.5, ymin=0, ymax=2700,
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south},
  xtick={0,0.5,...,2.5}, ytick={0,500,...,2500}, scaled y ticks=false,
  xticklabel style={/pgf/number format/fixed,/pgf/number format/precision=1,/pgf/number format/fixed zerofill},
  yticklabel style={/pgf/number format/1000 sep={\,}},
  xlabel={$I$ (A)}, ylabel={$\Delta t$ (s)}, clip=false]
""" + f"\\addplot[otNavy,line width=1.2pt,smooth] coordinates {{{_pts_t}}};\n" + \
      f"\\addplot[otGreenDark,line width=1.0pt,dash pattern=on 3pt off 2pt,smooth] coordinates {{{_pts_t9}}};\n" + r"""\addplot[only marks, mark=*, mark size=2pt, otInk] coordinates {(0.5,1789) (1.0,894) (2.0,447)};
\node[legN,anchor=west] at (axis cs:1.15,1400) {rendement $100~\%$};
\node[legV,anchor=west] at (axis cs:1.15,1900) {rendement $90~\%$};
\end{axis}
\end{tikzpicture}"""

# ====================================================================== exercice 12 : cellule lithium-ion
FIGURES["ex12_liion"] = r"""\begin{tikzpicture}
\fill[otNavy!8] (-1.9,0.05) rectangle (1.9,2.15);
\draw[otNavy,line width=0.8pt] (-2.0,0) rectangle (2.0,2.2);
\filldraw[fill=otMuted!55,draw=otInk!70,line width=0.6pt] (-1.9,0.15) rectangle (-1.2,2.05);
\filldraw[fill=otNavy!30,draw=otInk!70,line width=0.6pt] (1.2,0.15) rectangle (1.9,2.05);
\draw[otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt] (0,0.1) -- (0,2.1);
\draw[fleche,otOrange!85!black] (-1.05,1.5) -- (-0.15,1.5); \draw[fleche,otOrange!85!black] (0.15,1.5) -- (1.05,1.5);
\draw[fleche,otOrange!85!black] (-1.05,0.7) -- (-0.15,0.7); \draw[fleche,otOrange!85!black] (0.15,0.7) -- (1.05,0.7);
\node[legO,anchor=south] at (-0.6,1.56) {\cm{Li+}};
\node[legO,anchor=south] at (0.6,0.76) {\cm{Li+}};
\draw[fil] (-1.55,2.05) -- (-1.55,3.1) -- (-0.32,3.1);
\draw[fil] (0.32,3.1) -- (1.55,3.1) -- (1.55,2.05);
\filldraw[fill=white,draw=otInk!75,line width=0.8pt] (0,3.1) circle (0.32);
\node[leg] at (0,3.1) {M};
\node[legG,anchor=south] at (0,3.45) {moteur};
\draw[fleche,otNavy] (-1.8,2.35) -- (-1.8,2.95); \node[legN,anchor=east] at (-1.88,2.65) {$\mathrm{e^-}$};
\node[leg,anchor=north east] at (-0.1,-0.1) {électrode $-$\\graphite \cm{LiC6}};
\node[leg,anchor=north west] at (0.1,-0.1) {électrode $+$\\\cm{CoO2} / \cm{LiCoO2}};
\node[legG,anchor=south] at (0,2.28) {séparateur};
\end{tikzpicture}"""

# ====================================================================== exercice 12 : recharge (corrigé)
FIGURES["ex12_liion_cor"] = r"""\begin{tikzpicture}
\fill[otNavy!8] (-1.9,0.05) rectangle (1.9,2.15);
\draw[otNavy,line width=0.8pt] (-2.0,0) rectangle (2.0,2.2);
\filldraw[fill=otMuted!55,draw=otInk!70,line width=0.6pt] (-1.9,0.15) rectangle (-1.2,2.05);
\filldraw[fill=otNavy!30,draw=otInk!70,line width=0.6pt] (1.2,0.15) rectangle (1.9,2.05);
\draw[otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt] (0,0.1) -- (0,2.1);
\draw[fleche,otGreenDark] (-0.15,1.5) -- (-1.05,1.5); \draw[fleche,otGreenDark] (1.05,1.5) -- (0.15,1.5);
\draw[fleche,otGreenDark] (-0.15,0.7) -- (-1.05,0.7); \draw[fleche,otGreenDark] (1.05,0.7) -- (0.15,0.7);
\node[legV,anchor=south] at (-0.6,1.56) {\cm{Li+}};
\node[legV,anchor=south] at (0.6,0.76) {\cm{Li+}};
\draw[fil] (-1.55,2.05) -- (-1.55,3.1) -- (-0.55,3.1);
\draw[fil] (0.55,3.1) -- (1.55,3.1) -- (1.55,2.05);
\filldraw[fill=white,draw=otInk!75,line width=0.8pt,rounded corners=1pt] (-0.55,2.85) rectangle (0.55,3.35);
\node[signe,text=otGreenDark] at (-0.33,3.1) {$-$};
\node[signe,text=otGreenDark] at (0.33,3.1) {$+$};
\node[legG,anchor=south] at (0,3.4) {chargeur};
\draw[fleche,otGreenDark] (-1.8,2.95) -- (-1.8,2.35); \node[legV,anchor=east] at (-1.88,2.65) {$\mathrm{e^-}$};
\draw[fleche,otGreenDark] (1.8,2.35) -- (1.8,2.95); \node[legV,anchor=west] at (1.88,2.65) {$\mathrm{e^-}$};
\node[leg,anchor=north east,align=right] at (-0.1,-0.1) {électrode $-$ : cathode\\(réduction)};
\node[leg,anchor=north west,align=left] at (0.1,-0.1) {électrode $+$ : anode\\(oxydation)};
\end{tikzpicture}"""

# ====================================================================== exercice 5 : gaz identifiés (corrigé)
FIGURES["ex5_eau_cor"] = eau(r"tube 1 :\\\cm{H2}", r"tube 2 :\\\cm{O2}")

# ====================================================================== cours : spontané ou forcé
FIGURES["c_force"] = r"""\begin{tikzpicture}
\draw[otMuted,line width=0.8pt,-{Stealth[length=2.4mm]}] (0,0) -- (7.6,0) node[leg,anchor=west] {$Q_{\mathrm{r}}$};
\draw[otNavy,line width=1.3pt] (5.2,-0.22) -- (5.2,0.22);
\node[legN,anchor=north] at (5.2,-0.26) {$K$};
\fill[otInk] (2.6,0) circle (0.085);
\node[leg,anchor=north] at (2.6,-0.26) {état du système};
\draw[otGreenDark,line width=1.1pt,-{Stealth[length=2.4mm]}] (2.75,0.62) -- (5.0,0.62);
\node[legV,anchor=south] at (3.85,0.7) {spontanée (pile)};
\draw[otOrange!85!black,line width=1.1pt,-{Stealth[length=2.4mm]}] (2.45,0.62) -- (0.25,0.62);
\node[legO,anchor=south,align=center] at (1.35,0.7) {forcée\\(électrolyse)};
\end{tikzpicture}"""


# ====================================================================== reprise du 27/11 (audit) : schémas d'énoncé
# Énoncé ex. 3 : argenture d'une cuillère (situation décrite par l'énoncé, sans les réactions)
FIGURES["en3_argenture"] = electrolyseur(r"anode", r"cuillère :\\cathode", r"solution contenant des ions \cm{Ag+}",
                                         annot=r"\node[legG,anchor=north] at (0,-0.6) {$I = 0{,}50$ A pendant $20$ min};" "\n")
# Énoncé ex. 7 : électrozingage d'une tôle d'acier
FIGURES["en7_zingage"] = electrolyseur(r"anode\\en zinc", r"tôle d’acier :\\cathode", r"solution de \cm{Zn^2+}, \cm{SO4^2-}",
                                       col_g="otMuted!65",
                                       annot=r"\node[legG,anchor=north] at (0,-0.6) {$I = 50$ A ; surface à couvrir : $0{,}50$ m$^2$};" "\n")
