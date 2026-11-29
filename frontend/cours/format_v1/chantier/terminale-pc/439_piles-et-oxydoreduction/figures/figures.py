# -*- coding: utf-8 -*-
"""Figures de la notion « Piles et oxydoréduction » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Une fonction `pile` dessine une pile à deux béchers, pont salin et circuit extérieur ; les
annotations (pôles, électrons, ions) sont ajoutées selon la figure. Corrigés en vert.
"""

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!85!black},
  verre/.style={draw=otNavy,line width=0.8pt,line join=round},
  fil/.style={draw=otInk!75,line width=0.9pt},
  fleche/.style={line width=1.0pt,-{Stealth[length=2.3mm]}},
}
"""

FIGURES = {}


def becher(x, couleur):
    return (f"\\fill[{couleur}] ({x - 0.95},0.1) rectangle ({x + 0.95},1.55);\n"
            f"\\draw[verre] ({x - 1.0},2.0) -- ({x - 1.0},0) -- ({x + 1.0},0) -- ({x + 1.0},2.0);\n")


def pile(g, d, sol_g, sol_d, col_g="otNavy!8", col_d="otNavy!8", appareil="V", affichage="",
         bornes=("", ""), annot=""):
    """g, d : symboles des électrodes ; sol_g, sol_d : légendes des solutions."""
    s = "\\begin{tikzpicture}\n"
    s += becher(0, col_g) + becher(4.4, col_d)
    # électrodes
    s += r"\filldraw[draw=otInk!70,fill=otMuted!45,line width=0.6pt] (-0.15,0.35) rectangle (0.15,2.55);" "\n"
    s += r"\filldraw[draw=otInk!70,fill=otOrange!45,line width=0.6pt] (4.25,0.35) rectangle (4.55,2.55);" "\n"
    s += f"\\node[leg,anchor=north] at (0,-0.08) {{{sol_g}}};\n"
    s += f"\\node[leg,anchor=north] at (4.4,-0.08) {{{sol_d}}};\n"
    s += f"\\node[leg,anchor=east] at (-0.25,2.3) {{{g}}};\n"
    s += f"\\node[leg,anchor=west] at (4.65,2.3) {{{d}}};\n"
    # pont salin
    s += (r"\draw[otGreen!55!black,line width=5pt,line cap=round,opacity=0.35] (0.55,0.9) -- (0.55,2.35) -- "
          r"(3.85,2.35) -- (3.85,0.9);" "\n")
    s += r"\node[legG,anchor=south] at (2.2,2.42) {pont salin};" "\n"
    # circuit extérieur
    s += r"\draw[fil] (0,2.55) -- (0,3.6) -- (1.6,3.6);" "\n"
    s += r"\draw[fil] (2.8,3.6) -- (4.4,3.6) -- (4.4,2.55);" "\n"
    if appareil == "V":
        s += r"\draw[fil,fill=white] (2.2,3.6) circle (0.38); \node[leg] at (2.2,3.6) {V};" "\n"
        s += r"\draw[fil] (1.6,3.6) -- (1.82,3.6); \draw[fil] (2.58,3.6) -- (2.8,3.6);" "\n"
        if affichage:
            s += f"\\node[legN,anchor=south] at (2.2,4.02) {{{affichage}}};\n"
        if bornes[0]:
            s += f"\\node[legG,anchor=south] at (1.45,3.75) {{{bornes[0]}}};\n"
            s += f"\\node[legG,anchor=south] at (2.95,3.75) {{{bornes[1]}}};\n"
    else:
        s += r"\draw[fil,fill=white] (1.75,3.45) rectangle (2.65,3.75); \draw[fil] (1.6,3.6) -- (1.75,3.6); \draw[fil] (2.65,3.6) -- (2.8,3.6);" "\n"
        s += r"\node[legG,anchor=south] at (2.2,3.8) {conducteur ohmique};" "\n"
    s += annot
    s += "\\end{tikzpicture}"
    return s


def electrons(sens_vers_droite, couleur="otNavy", y=4.35):
    if sens_vers_droite:
        return (f"\\draw[fleche,{couleur}] (0.5,{y}) -- (1.5,{y});"
                f"\\node[leg,text={couleur},anchor=east] at (0.45,{y}) {{électrons}};\n")
    return (f"\\draw[fleche,{couleur}] (3.9,{y}) -- (2.9,{y});"
            f"\\node[leg,text={couleur},anchor=west] at (3.95,{y}) {{électrons}};\n")


def poles(gauche, droite, couleur="otNavy"):
    return (f"\\node[leg,text={couleur},anchor=east] at (-1.15,1.0) {{{gauche}}};\n"
            f"\\node[leg,text={couleur},anchor=west] at (5.55,1.0) {{{droite}}};\n")


# ====================================================================== cours : contact direct
FIGURES["c_contact"] = r"""\begin{tikzpicture}
\fill[otNavy!25] (-0.95,0.1) rectangle (0.95,1.55);
\draw[verre] (-1.0,2.0) -- (-1.0,0) -- (1.0,0) -- (1.0,2.0);
\filldraw[draw=otInk!70,fill=otMuted!45,line width=0.6pt] (-0.15,0.35) rectangle (0.15,2.5);
\foreach \y in {0.45,0.7,0.95,1.2,1.45}{\fill[otOrange!80!black] (-0.24,\y) circle (0.06); \fill[otOrange!80!black] (0.24,\y+0.1) circle (0.06);}
\node[leg,anchor=north] at (0,-0.08) {solution de \cm{Cu^2+}};
\node[leg,anchor=west] at (0.3,2.35) {lame de zinc};
\draw[otMuted,line width=0.45pt] (0.32,0.75) -- (1.3,0.75);
\node[leg,anchor=west,align=left] at (1.35,0.75) {dépôt de cuivre :\\\cm{Cu^2+ + 2 e- -> Cu}};
\draw[otMuted,line width=0.45pt] (0.6,1.4) -- (1.3,1.55);
\node[leg,anchor=west,align=left] at (1.35,1.6) {le bleu pâlit,\\des ions \cm{Zn^2+} apparaissent};
\end{tikzpicture}"""

# ====================================================================== cours et fiche : pile Daniell
annot_c = (poles(r"pôle $-$\\anode", r"pôle $+$\\cathode")
           + electrons(True)
           + r"\draw[fleche,otOrange!85!black] (3.9,4.35) -- (2.9,4.35); \node[legO,anchor=west] at (3.95,4.35) {courant};" "\n"
           + r"\node[leg,anchor=north,text=otMuted] at (0,-0.85) {\cm{Zn -> Zn^2+ + 2 e-}};" "\n"
           + r"\node[leg,anchor=north,text=otMuted] at (4.4,-0.85) {\cm{Cu^2+ + 2 e- -> Cu}};" "\n")
FIGURES["c_pile"] = pile(r"\cm{Zn}", r"\cm{Cu}", r"\cm{Zn^2+}, \cm{SO4^2-}", r"\cm{Cu^2+}, \cm{SO4^2-}",
                         col_d="otNavy!25", appareil="R", annot=annot_c)

# ====================================================================== exercice 3 : pile nickel-argent
FIGURES["ex3_pile"] = pile(r"\cm{Ni}", r"\cm{Ag}", r"\cm{Ni^2+}, \cm{SO4^2-}", r"\cm{Ag+}, \cm{NO3-}",
                           col_g="otGreen!18", appareil="V", affichage=r"$-0{,}98$ V", bornes=("V", "COM"))
FIGURES["ex3_pile_cor"] = pile(r"\cm{Ni}", r"\cm{Ag}", r"\cm{Ni^2+}, \cm{SO4^2-}", r"\cm{Ag+}, \cm{NO3-}",
                               col_g="otGreen!18", appareil="V", affichage=r"$-0{,}98$ V", bornes=("V", "COM"),
                               annot=poles(r"pôle $-$", r"pôle $+$", "otGreenDark") + electrons(True, "otGreenDark", 4.6))

# ====================================================================== exercice 6 : pile Daniell annotée
annot6 = (poles(r"pôle $-$\\anode", r"pôle $+$\\cathode", "otGreenDark")
          + electrons(True, "otGreenDark")
          + r"\draw[fleche,otGreenDark] (3.9,4.35) -- (2.9,4.35); \node[legV,anchor=west] at (3.95,4.35) {courant};" "\n"
          + r"\draw[fleche,otGreenDark] (2.7,2.95) -- (1.7,2.95); \node[legV,anchor=south] at (2.2,3.02) {\cm{NO3-}};" "\n"
          + r"\draw[fleche,otGreenDark] (1.7,2.08) -- (2.7,2.08); \node[legV,anchor=north] at (2.2,1.98) {\cm{K+}};" "\n")
FIGURES["ex6_pile_cor"] = pile(r"\cm{Zn}", r"\cm{Cu}", r"\cm{Zn^2+}, \cm{SO4^2-}", r"\cm{Cu^2+}, \cm{SO4^2-}",
                               col_d="otNavy!25", appareil="R", annot=annot6)

# ====================================================================== exercice 10 : pile de concentration
FIGURES["ex10_concentration"] = pile(r"\cm{Cu}", r"\cm{Cu}", r"\cm{Cu^2+} : $0{,}010$ mol/L",
                                     r"\cm{Cu^2+} : $1{,}0$ mol/L", col_g="otNavy!6", col_d="otNavy!30",
                                     appareil="V", affichage=r"$59$ mV")
FIGURES["ex10_concentration_cor"] = pile(
    r"\cm{Cu}", r"\cm{Cu}", r"\cm{Cu^2+} : $0{,}010$ mol/L", r"\cm{Cu^2+} : $1{,}0$ mol/L",
    col_g="otNavy!6", col_d="otNavy!30", appareil="R",
    annot=(poles(r"pôle $-$\\anode", r"pôle $+$\\cathode", "otGreenDark") + electrons(True, "otGreenDark")
           + r"\node[legV,anchor=north] at (0,-0.85) {\cm{Cu -> Cu^2+ + 2 e-}};" "\n"
           + r"\node[legV,anchor=north] at (4.4,-0.85) {\cm{Cu^2+ + 2 e- -> Cu}};" "\n"))

# ====================================================================== cours : rôle du pont salin (pile Daniell)
annot_pont = (poles(r"pôle $-$\\anode", r"pôle $+$\\cathode")
              + electrons(True)
              + r"\draw[fleche,otOrange!85!black] (3.9,4.35) -- (2.9,4.35); \node[legO,anchor=west] at (3.95,4.35) {courant};" "\n"
              + r"\draw[fleche,otNavy] (2.7,2.95) -- (1.7,2.95); \node[legN,anchor=south] at (2.2,3.02) {\cm{NO3-}};" "\n"
              + r"\draw[fleche,otNavy] (1.7,2.08) -- (2.7,2.08); \node[legN,anchor=north] at (2.2,1.98) {\cm{K+}};" "\n")
FIGURES["c_pont"] = pile(r"\cm{Zn}", r"\cm{Cu}", r"\cm{Zn^2+}, \cm{SO4^2-}", r"\cm{Cu^2+}, \cm{SO4^2-}",
                         col_d="otNavy!25", appareil="R", annot=annot_pont)


# ====================================================================== cours : lire la polarité au voltmètre
FIGURES["c_polarite"] = pile(r"\cm{Zn}", r"\cm{Cu}", r"\cm{Zn^2+}, \cm{SO4^2-}", r"\cm{Cu^2+}, \cm{SO4^2-}",
                             col_d="otNavy!25", appareil="V", affichage=r"$+1{,}10$ V", bornes=("COM", "V"),
                             annot=poles(r"pôle $-$", r"pôle $+$")
                             + r"\node[legV,anchor=north] at (2.2,-0.85) {affichage positif : la borne V est reliée au pôle $+$};" "\n")


# ====================================================================== cours : usure d'une pile
def _u(s_):
    return 1.10 - 0.15 * s_ - 0.95 * s_ ** 30


_pts_u = " ".join(f"({i / 200:.4f},{max(_u(i / 200), 0):.4f})" for i in range(201))
FIGURES["c_usure"] = (r"\begin{tikzpicture}" "\n"
    r"\begin{axis}[otWeb, width=6.6cm, height=4.6cm, xmin=0, xmax=1.08, ymin=0, ymax=1.3, "
    r"axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, "
    r"y label style={at={(rel axis cs:0,1)},anchor=south}, xtick=\empty, ytick={1.1}, yticklabels={$\approx U_{\text{vide}}$}, "
    r"xlabel={durée}, ylabel={tension $U$}, clip=false]" "\n"
    f"\\addplot[otNavy,line width=1.3pt] coordinates {{{_pts_u}}};\n"
    r"\node[legN,anchor=north west,align=left] at (axis cs:0.05,0.88) {$U$ baisse lentement :\\$Q_{\mathrm{r}}$ augmente};" "\n"
    r"\draw[otOrange!85!black,line width=0.7pt,-{Stealth[length=2mm]}] (axis cs:0.70,0.35) -- (axis cs:0.95,0.35);" "\n"
    r"\node[legO,anchor=east,align=right] at (axis cs:0.69,0.35) {réactif limitant\\épuisé : pile usée};" "\n"
    r"\end{axis}" "\n" r"\end{tikzpicture}")

# ====================================================================== exercice 9 : zinc-air, durée en fonction de l'intensité
_pts9 = " ".join(f"({x:.3f},{491.9 / x:.2f})" for x in [0.8 + 5.4 * i / 120 for i in range(121)])
FIGURES["ex9_duree_cor"] = (r"\begin{tikzpicture}" "\n"
    r"\begin{axis}[otWeb, grid=both, width=6.6cm, height=5.0cm, xmin=0, xmax=6.4, ymin=0, ymax=650, "
    r"axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, "
    r"y label style={at={(rel axis cs:0,1)},anchor=south}, xtick={0,1,...,6}, ytick={0,100,...,600}, "
    r"xlabel={$I$ (mA)}, ylabel={$\Delta t$ (h)}, clip=false]" "\n"
    f"\\addplot[otNavy,line width=1.2pt, smooth] coordinates {{{_pts9}}};\n"
    r"\addplot[only marks, mark=*, mark size=2pt, otInk] coordinates {(1,492) (2,246) (5,98)};" "\n"
    r"\addplot[only marks, mark=*, mark size=2.3pt, otGreenDark] coordinates {(1.5,328)};" "\n"
    r"\node[legG,anchor=west] at (axis cs:1.12,505) {$492$ h};" "\n"
    r"\node[legG,anchor=south west] at (axis cs:2.1,250) {$246$ h};" "\n"
    r"\node[legG,anchor=south west] at (axis cs:5.0,110) {$98$ h};" "\n"
    r"\node[legV,anchor=west] at (axis cs:1.65,345) {$1{,}5$ mA : $328$ h};" "\n"
    r"\node[legN,anchor=west] at (axis cs:2.6,520) {$I \times \Delta t = Q$};" "\n"
    r"\end{axis}" "\n" r"\end{tikzpicture}")

# ====================================================================== exercice 8 : pile bouton à l'oxyde d'argent (corrigé)
FIGURES["ex8_bouton_cor"] = r"""\begin{tikzpicture}[x=1cm,y=1cm]
\fill[otMuted!35] (0,0) rectangle (5.2,0.75);
\fill[otNavy!12] (0,0.85) rectangle (5.2,1.6);
\draw[otGreenDark,line width=1.0pt,dash pattern=on 3pt off 2pt] (0,0.8) -- (5.2,0.8);
\draw[otInk,line width=1.6pt,line join=round] (-0.12,1.75) -- (-0.12,-0.12) -- (5.32,-0.12) -- (5.32,1.75);
\draw[otInk,line width=1.6pt,line join=round] (0.15,1.72) -- (0.15,1.9) -- (5.05,1.9) -- (5.05,1.72);
\node[leg] at (2.6,1.22) {zinc : oxydé};
\node[leg] at (2.6,0.38) {oxyde d’argent : réduit};
\node[legV,anchor=north west] at (5.55,0.75) {séparateur\\(électrolyte\\basique)};
\draw[otGreenDark,line width=0.5pt] (5.2,0.8) -- (5.55,0.8);
\node[legN,anchor=south] at (2.6,1.95) {capot : pôle $-$ (anode)};
\node[legO,anchor=north] at (2.6,-0.2) {boîtier : pôle $+$ (cathode)};
\end{tikzpicture}"""

# ====================================================================== cours : électron de valence du sodium
def _atome(cx, couches, valence_orange=False):
    out = [rf"\filldraw[draw=otOrange!85!black,fill=otOrange!25,line width=0.6pt] ({cx},0) circle (0.32);",
           rf"\node[font=\otRegular\fontsize{{8}}{{9}}\selectfont,text=otInk] at ({cx},0) {{$11{{+}}$}};"]
    rayons = [0.54, 0.82, 1.1]
    for k, n in enumerate(couches):
        r = rayons[k]
        out.append(rf"\draw[otMuted,line width=0.5pt] ({cx},0) circle ({r});")
        for i in range(n):
            a = 90 + 360 * i / n if n > 1 else 0
            coul = "otOrange!85!black" if (valence_orange and k == 2) else "otNavy"
            out.append(rf"\fill[{coul}] ({cx},0) ++({a:.1f}:{r}) circle (0.07);")
    return out


_v = [r"\begin{tikzpicture}"]
_v += _atome(0, [2, 8, 1], valence_orange=True)
_v += _atome(4.6, [2, 8])
_v += [r"\draw[fleche,otOrange!85!black] (1.27,0) -- (3.6,0);",
       r"\node[legO,anchor=south] at (2.4,0.1) {cède 1 électron};",
       r"\node[leg,anchor=north] at (2.4,-0.1) {\cm{Na -> Na+ + e-}};",
       r"\node[leg,anchor=north,align=center] at (0,-1.25) {atome \cm{Na}\\$1s^2\,2s^2\,2p^6\,3s^1$};",
       r"\node[leg,anchor=north,align=center] at (4.6,-1.25) {ion \cm{Na+}\\comme le néon\\$1s^2\,2s^2\,2p^6$};",
       r"\end{tikzpicture}"]
FIGURES["c_valence"] = "\n".join(_v)

# ====================================================================== exercice 2 : arbre de Diane (corrigé)
FIGURES["ex2_contact_cor"] = r"""\begin{tikzpicture}
\fill[otNavy!14] (-0.95,0.1) rectangle (0.95,1.55);
\draw[verre] (-1.0,2.0) -- (-1.0,0) -- (1.0,0) -- (1.0,2.0);
\filldraw[draw=otInk!70,fill=otOrange!45,line width=0.6pt] (-0.1,0.35) rectangle (0.1,2.5);
\foreach \y in {0.5,0.8,1.1,1.35}{
  \draw[otMuted!70!black,line width=0.9pt] (0.1,\y) -- (0.42,\y+0.14);
  \draw[otMuted!70!black,line width=0.9pt] (0.27,\y+0.07) -- (0.36,\y-0.06);
  \draw[otMuted!70!black,line width=0.9pt] (-0.1,\y+0.1) -- (-0.42,\y+0.24);
  \draw[otMuted!70!black,line width=0.9pt] (-0.27,\y+0.17) -- (-0.36,\y+0.04);}
\node[leg,anchor=north] at (0,-0.08) {solution de \cm{Ag+}, \cm{NO3-}};
\node[leg,anchor=west] at (0.25,2.35) {fil de cuivre};
\draw[otMuted,line width=0.45pt] (0.5,0.66) -- (1.3,0.66);
\node[legV,anchor=west,align=left] at (1.35,0.66) {aiguilles d’argent :\\\cm{Ag+ + e- -> Ag}};
\draw[otMuted,line width=0.45pt] (0.6,1.75) -- (1.3,1.75);
\node[legV,anchor=west,align=left] at (1.35,1.75) {le cuivre passe en solution,\\qui bleuit : \cm{Cu -> Cu^2+ + 2 e-}};
\end{tikzpicture}"""

# ====================================================================== exercice 12 : pile à combustible (corrigé)
FIGURES["ex12_pac_cor"] = r"""\begin{tikzpicture}
\fill[otRule!45] (0,0) rectangle (2.35,2.6);
\fill[otNavy!12] (2.65,0) rectangle (5.0,2.6);
\draw[otInk!80,line width=0.8pt] (0,0) rectangle (5.0,2.6);
\filldraw[draw=otInk!70,fill=otMuted!45,line width=0.6pt] (0.9,0.2) rectangle (1.2,2.4);
\filldraw[draw=otInk!70,fill=otMuted!45,line width=0.6pt] (3.8,0.2) rectangle (4.1,2.4);
\filldraw[draw=otGreenDark,fill=otGreen!35,line width=0.6pt] (2.35,0.0) rectangle (2.65,2.6);
\draw[fil] (1.05,2.4) -- (1.05,3.5) -- (2.18,3.5);
\draw[fil] (2.82,3.5) -- (3.95,3.5) -- (3.95,2.4);
\draw[fil,fill=white] (2.5,3.5) circle (0.32); \node[leg] at (2.5,3.5) {M};
\draw[fleche,otGreenDark] (1.3,3.85) -- (2.1,3.85);
\node[legV,anchor=east] at (1.25,3.85) {électrons};
\draw[fleche,otGreenDark] (1.4,1.0) -- (3.6,1.0);
\node[legV,anchor=south] at (1.8,1.08) {\cm{H+}};
\draw[fleche,otNavy] (-1.0,1.7) -- (0,1.7); \node[legN,anchor=south east] at (-0.1,1.78) {\cm{H2}};
\draw[fleche,otNavy] (6.0,1.7) -- (5.0,1.7); \node[legN,anchor=south west] at (5.1,1.78) {\cm{O2} (air)};
\draw[fleche,otNavy] (5.0,0.6) -- (6.0,0.6); \node[legN,anchor=north west] at (5.1,0.52) {\cm{H2O}};
\node[leg,anchor=north,align=center] at (0.65,-0.08) {anode\\pôle $-$};
\node[legV,anchor=north] at (2.5,-0.08) {membrane};
\node[leg,anchor=north,align=center] at (4.4,-0.08) {cathode\\pôle $+$};
\end{tikzpicture}"""


# ====================================================================== reprise du 27/11 (audit) : schémas des énoncés
# Énoncé ex. 4 : pile Daniell avec pont salin et voltmètre, sans aucun sens de déplacement
FIGURES["en4_daniell"] = pile(r"\cm{Zn}", r"\cm{Cu}", r"\cm{Zn^2+}, \cm{SO4^2-}", r"\cm{Cu^2+}, \cm{SO4^2-}",
                              col_d="otNavy!25", appareil="V",
                              annot=r"\node[legG,anchor=north] at (2.2,2.16) {(\cm{K+}, \cm{NO3-})};" "\n")

# Énoncé ex. 12 : la pile à combustible, sans le sens des électrons ni des ions
FIGURES["en12_pac"] = r"""\begin{tikzpicture}
\fill[otRule!45] (0,0) rectangle (2.35,2.6);
\fill[otNavy!12] (2.65,0) rectangle (5.0,2.6);
\draw[otInk!80,line width=0.8pt] (0,0) rectangle (5.0,2.6);
\filldraw[draw=otInk!70,fill=otMuted!45,line width=0.6pt] (0.9,0.2) rectangle (1.2,2.4);
\filldraw[draw=otInk!70,fill=otMuted!45,line width=0.6pt] (3.8,0.2) rectangle (4.1,2.4);
\filldraw[draw=otGreenDark,fill=otGreen!35,line width=0.6pt] (2.35,0.0) rectangle (2.65,2.6);
\draw[fil] (1.05,2.4) -- (1.05,3.5) -- (2.18,3.5);
\draw[fil] (2.82,3.5) -- (3.95,3.5) -- (3.95,2.4);
\draw[fil,fill=white] (2.5,3.5) circle (0.32); \node[leg] at (2.5,3.5) {M};
\node[legG,anchor=south] at (2.5,3.85) {moteur};
\draw[fleche,otNavy] (-1.0,1.7) -- (0,1.7); \node[legN,anchor=south east] at (-0.1,1.78) {\cm{H2}};
\draw[fleche,otNavy] (6.0,1.7) -- (5.0,1.7); \node[legN,anchor=south west] at (5.1,1.78) {air};
\draw[fleche,otNavy] (5.0,0.6) -- (6.0,0.6); \node[legN,anchor=north west] at (5.1,0.52) {\cm{H2O}};
\node[leg,anchor=north] at (0.65,-0.08) {anode};
\node[legV,anchor=north] at (2.5,-0.08) {membrane};
\node[leg,anchor=north] at (4.4,-0.08) {cathode};
\end{tikzpicture}"""


# ====================================================================== reprise du 27/11 (audit) : schéma d'énoncé
# Énoncé ex. 2 : le fil de cuivre au moment où on le plonge dans la solution de nitrate d'argent
FIGURES["en2_diane"] = r"""\begin{tikzpicture}
\fill[otRule!22] (-0.95,0.1) rectangle (0.95,1.55);
\draw[verre] (-1.0,2.0) -- (-1.0,0) -- (1.0,0) -- (1.0,2.0);
\filldraw[draw=otInk!70,fill=otOrange!45,line width=0.6pt] (-0.1,0.35) rectangle (0.1,2.5);
\node[leg,anchor=north] at (0,-0.08) {solution incolore de \cm{Ag+}, \cm{NO3-}};
\node[leg,anchor=west] at (0.25,2.35) {fil de cuivre};
\node[legG,anchor=west] at (1.15,0.8) {au début};
\end{tikzpicture}"""
