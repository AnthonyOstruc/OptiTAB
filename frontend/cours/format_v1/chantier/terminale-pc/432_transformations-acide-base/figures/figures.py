# -*- coding: utf-8 -*-
"""Figures de la notion « Transformations acide-base » (Terminale, physique-chimie), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Repris et adapté du livre OptiTAB de physique-chimie de Terminale
(livre/livre-physique/livre-pc-terminale : figures/01-*.tex, corriges/01-acide-base.tex,
réglages chemfig et verrerie de pc-livre.sty). Polices agrandies pour le téléphone
(figure affichée à la moitié de ses pixels : 10 pt dans la figure = texte du site).
Corrigés : ce que l'élève devait trouver (doublets, charges, groupes, valeurs) en vert.

PRÉAMBULE RÉUTILISABLE pour les autres chapitres de chimie : mhchem (\\cm), chemfig
(\\G, \\cplus, \\cmoins, \\dnlVert), légendes (leg, fil, flN, flV, boite) et VERRERIE
(becher, fiole, pipette, tube, agitateur, barreau, sonde, afficheur, bouteille,
pissette, paille, bulles : « pics » dont l'origine est au milieu du fond, en cm).
"""

PREAMBULE_EXTRA = r"""
\usepackage{graphicx}
\usepackage[version=4]{mhchem}
\usepackage{chemfig}
\usetikzlibrary{fit}
% formules chimiques en mode mathématique (Libertinus, comme MathJax sur le site)
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\newfontfamily\otSemi{Montserrat}[Extension=.otf, UprightFont=*-SemiBold, BoldFont=*-Bold]
\newfontfamily\otLight{Montserrat}[Extension=.otf, UprightFont=*-Light, BoldFont=*-Medium]
\newfontfamily\otMono{FiraMono}[Extension=.otf, UprightFont=*-Regular]
\newcommand{\titreF}{\otSemi\fontsize{8}{10}\selectfont}
\newcommand{\otCaps}[2][8]{{\addfontfeature{LetterSpace=#1}\MakeUppercase{#2}}}
\definecolor{otNavyDark}{HTML}{122A66}
\colorlet{otGreenTint}{otGreen!13}
\colorlet{otNavyTint}{otNavy!6}
% ------------------------------------------------------------ schémas de Lewis
\setchemfig{atom sep=2.1em,bond offset=1.5pt,double bond sep=2.8pt,
  bond style={line width=0.75pt,otInk},atom style={text=otInk}}
\setcharge{extra sep=1.2pt,"length=1.5ex,|style={otInk,line width=0.85pt}}
\newcommand{\dnlVert}{\setcharge{extra sep=1.2pt,"length=1.5ex,|style={otGreenDark,line width=1.1pt}}}
\newcommand{\G}[1]{\textcolor{otGreenDark}{#1}}
\newcommand{\cplus}{\scalebox{0.85}{$\oplus$}}
\newcommand{\cmoins}{\scalebox{0.85}{$\ominus$}}
\newcommand{\cplusV}{\textcolor{otGreenDark}{\scalebox{0.9}{$\oplus$}}}
\newcommand{\cmoinsV}{\textcolor{otGreenDark}{\scalebox{0.9}{$\ominus$}}}
\tikzset{pcGroupe/.style={draw=otGreenDark,line width=0.8pt,rounded corners=1.8mm,
  dash pattern=on 2.6pt off 1.6pt}}
% ------------------------------------------------------------ légendes
\tikzset{
  leg/.style={font=\otRegular\fontsize{8.5}{10.5}\selectfont,text=otInk,inner sep=1.4pt,align=left},
  legC/.style={leg,align=center},
  fil/.style={draw=otMuted,line width=0.45pt},
  flN/.style={draw=otNavy,line width=0.9pt,-{Stealth[length=2.3mm]}},
  flV/.style={draw=otGreenDark,line width=1pt,-{Stealth[length=2.4mm]}},
  boite/.style={rounded corners=1.6mm,align=center,inner sep=1.3mm,fill=otNavyTint,draw=otNavy!45,line width=0.6pt},
  titreCol/.style={font=\otSemi\fontsize{8.5}{10}\selectfont,text=otNavy,align=center},
  tagV/.style={font=\otSemi\fontsize{8}{9.5}\selectfont,text=otGreenDark,inner sep=1.2pt},
}
% ------------------------------------------------------------ verrerie (d'après pc-livre.sty, en cm)
\tikzset{
  pcVerre/.style={draw=otNavy,line width=0.7pt,line join=round,line cap=round},
  pcSurface/.style={draw=otNavy!45,line width=0.4pt},
  pcAppareil/.style={draw=otInk!75,line width=0.6pt,fill=otRule!35,line join=round},
  pcFil/.style={draw=otInk!70,line width=0.8pt,line cap=round},
  pcRepere/.style={draw=otMuted,line width=0.45pt},
  pcLegende/.style={font=\otRegular\fontsize{8.5}{10.5}\selectfont,text=otInk,inner sep=1.4pt,align=left},
  pcEtape/.style={font=\otRegular\fontsize{8.5}{10.5}\selectfont,text=otInk,align=center,anchor=north},
  pcFleche/.style={draw=otGreenDark,line width=0.9pt,-{Stealth[length=2.2mm]}}}
\colorlet{pcEau}{otNavy!9}
\colorlet{pcJaune}{yellow!55!orange!45!white}
\colorlet{pcVert}{otGreen!50}
\colorlet{pcBleu}{cyan!45!otNavy!55}
\pgfkeys{/pc/.is family,/pc,
  largeur/.store in=\pcL,hauteur/.store in=\pcH,niveau/.store in=\pcN,
  liquide/.store in=\pcC,texte/.store in=\pcT}
\newcommand{\pcDefauts}[1]{\pgfkeys{/pc,largeur=1.6,hauteur=2,niveau=1.1,liquide=pcEau,texte={},#1}}
\tikzset{
  pics/becher/.style={code={%
    \pcDefauts{#1}%
    \pgfmathsetmacro\pcl{\pcL/2}%
    \ifdim\pcN pt>0pt
      \fill[\pcC] ({-\pcl+0.05},\pcN) -- ({-\pcl+0.05},0.15) arc[start angle=180,end angle=270,radius=0.1]
        -- ({\pcl-0.15},0.05) arc[start angle=270,end angle=360,radius=0.1] -- ({\pcl-0.05},\pcN) -- cycle;
      \draw[pcSurface] ({-\pcl+0.05},\pcN) -- ({\pcl-0.05},\pcN);
    \fi
    \foreach \g in {0.42,0.6,0.78}{\draw[otNavy!40,line width=0.4pt] ({\pcl-0.3},{\g*\pcH}) -- ({\pcl-0.09},{\g*\pcH});}
    \draw[pcVerre] ({-\pcl-0.15},{\pcH+0.07}) -- ({-\pcl},{\pcH-0.1}) -- ({-\pcl},0.14)
      arc[start angle=180,end angle=270,radius=0.14] -- ({\pcl-0.14},0)
      arc[start angle=270,end angle=360,radius=0.14] -- ({\pcl},\pcH) -- ++(0.07,0.05);}},
  pics/becher/.default={},
  pics/fiole/.style={code={%
    \pcDefauts{hauteur=3.1,niveau=1,#1}%
    \def\pcFioleContour{(-0.15,\pcH) -- (-0.15,1.62) .. controls (-0.15,1.36) and (-0.84,1.22) .. (-0.84,0.66)
      .. controls (-0.84,0.3) and (-0.7,0) .. (-0.48,0) -- (0.48,0) .. controls (0.7,0) and (0.84,0.3) .. (0.84,0.66)
      .. controls (0.84,1.22) and (0.15,1.36) .. (0.15,1.62) -- (0.15,\pcH)}%
    \pgfmathsetmacro\pcJauge{\pcH-0.75}%
    \pgfmathsetmacro\pcNiv{\pcN*\pcJauge}%
    \begin{scope}\clip \pcFioleContour -- cycle; \fill[\pcC] (-1,0) rectangle (1,\pcNiv);\end{scope}
    \draw[pcSurface] (-0.15,\pcNiv) -- (0.15,\pcNiv);
    \draw[pcVerre] \pcFioleContour;
    \draw[otNavy,line width=0.55pt] (-0.24,\pcJauge) -- (0.24,\pcJauge);
    \draw[pcVerre] (-0.21,\pcH) -- (0.21,\pcH);}},
  pics/fiole/.default={},
  pics/pipette/.style={code={%
    \pcDefauts{hauteur=4.3,niveau=1,#1}%
    \def\pcPipContour{(-0.015,0) -- (-0.055,0.42) -- (-0.055,1.35) .. controls (-0.055,1.5) and (-0.2,1.52) .. (-0.2,1.72)
      -- (-0.2,2.42) .. controls (-0.2,2.62) and (-0.055,2.64) .. (-0.055,2.8) -- (-0.055,\pcH)
      -- (0.055,\pcH) -- (0.055,2.8) .. controls (0.055,2.64) and (0.2,2.62) .. (0.2,2.42) -- (0.2,1.72)
      .. controls (0.2,1.52) and (0.055,1.5) .. (0.055,1.35) -- (0.055,0.42) -- (0.015,0)}%
    \pgfmathsetmacro\pcJauge{\pcH-0.55}%
    \ifdim\pcN pt>0pt
      \pgfmathsetmacro\pcNiv{\pcN*\pcJauge}%
      \begin{scope}\clip \pcPipContour -- cycle; \fill[\pcC] (-1,0) rectangle (1,\pcNiv);\end{scope}
    \fi
    \draw[pcVerre,line width=0.6pt] \pcPipContour;
    \draw[otNavy,line width=0.55pt] (-0.12,\pcJauge) -- (0.12,\pcJauge);}},
  pics/pipette/.default={},
  pics/tube/.style={code={%
    \pcDefauts{hauteur=2.3,niveau=1.1,#1}%
    \ifdim\pcN pt>0pt
      \fill[\pcC] (-0.2,\pcN) -- (-0.2,0.25) arc[start angle=180,end angle=360,radius=0.2] -- (0.2,\pcN) -- cycle;
      \draw[pcSurface] (-0.2,\pcN) -- (0.2,\pcN);
    \fi
    \draw[pcVerre] (-0.3,{\pcH+0.03}) -- (-0.24,\pcH) -- (-0.24,0.25) arc[start angle=180,end angle=360,radius=0.24]
      -- (0.24,\pcH) -- (0.3,{\pcH+0.03});}},
  pics/tube/.default={},
  pics/agitateur/.style={code={%
    \pcDefauts{largeur=2.6,#1}%
    \pgfmathsetmacro\pcl{\pcL/2}%
    \filldraw[pcAppareil,rounded corners=1.2mm] ({-\pcl},0) rectangle ({\pcl},0.5);
    \draw[otInk!60,line width=0.5pt] ({-\pcl+0.1},0.42) -- ({\pcl-0.1},0.42);
    \filldraw[fill=white,draw=otInk!70,line width=0.5pt] ({\pcl-0.38},0.2) circle (0.12);
    \draw[otInk!70,line width=0.5pt] ({\pcl-0.38},0.2) -- ({\pcl-0.38},0.3);}},
  pics/agitateur/.default={},
  pics/barreau/.style={code={%
    \filldraw[fill=otInk!65,draw=otInk!80,line width=0.3pt,rounded corners=0.5mm] (-0.24,0) rectangle (0.24,0.1);}},
  pics/sonde/.style={code={%
    \pcDefauts{hauteur=2.6,#1}%
    \filldraw[fill=white,draw=otInk!75,line width=0.6pt] (-0.09,0.22) -- (-0.09,\pcH) -- (0.09,\pcH) -- (0.09,0.22) -- cycle;
    \filldraw[fill=otNavyTint,draw=otInk!75,line width=0.6pt] (0,0.15) circle (0.15);
    \filldraw[pcAppareil] (-0.13,{\pcH-0.45}) rectangle (0.13,\pcH);
    \coordinate (-haut) at (0,\pcH);}},
  pics/sonde/.default={},
  pics/afficheur/.style={code={%
    \pcDefauts{largeur=2.1,hauteur=1.35,texte={7,00},#1}%
    \pgfmathsetmacro\pcl{\pcL/2}%
    \filldraw[pcAppareil,rounded corners=1.5mm] ({-\pcl},0) rectangle ({\pcl},\pcH);
    \filldraw[fill=otNavyDark,draw=otInk,line width=0.5pt,rounded corners=0.6mm]
      ({-\pcl+0.18},{\pcH-0.62}) rectangle ({\pcl-0.18},{\pcH-0.14});
    \node[text=white,font=\otMono\fontsize{10}{11}\selectfont] at (0,{\pcH-0.38}) {\pcT};
    \foreach \xx in {-0.45,0,0.45}{\filldraw[fill=white,draw=otInk!70,line width=0.4pt] (\xx,0.3) circle (0.09);}
    \coordinate (-prise) at ({-\pcl},0.35);}},
  pics/afficheur/.default={},
  pics/bouteille/.style={code={%
    \pcDefauts{niveau=0.9,#1}%
    \def\pcBoutContour{(-0.2,3.05) -- (-0.2,2.7) .. controls (-0.2,2.35) and (-0.75,2.25) .. (-0.75,1.8) -- (-0.75,0.12)
      arc[start angle=180,end angle=270,radius=0.12] -- (0.63,0) arc[start angle=270,end angle=360,radius=0.12]
      -- (0.75,1.8) .. controls (0.75,2.25) and (0.2,2.35) .. (0.2,2.7) -- (0.2,3.05)}%
    \begin{scope}\clip \pcBoutContour -- cycle; \fill[\pcC] (-1,0) rectangle (1,\pcN);\end{scope}
    \draw[pcSurface] (-0.75,\pcN) -- (0.75,\pcN);
    \draw[pcVerre] \pcBoutContour;}},
  pics/bouteille/.default={},
  pics/pissette/.style={code={%
    \filldraw[fill=white,draw=otInk!75,line width=0.6pt,rounded corners=1.2mm] (-0.42,0) rectangle (0.42,1.35);
    \fill[pcEau] (-0.36,0.06) rectangle (0.36,0.9);
    \filldraw[pcAppareil] (-0.2,1.35) rectangle (0.2,1.55);
    \draw[otInk!75,line width=0.9pt,line cap=round] (0,1.55) -- (0,1.85) to[out=90,in=150] (0.55,1.9) -- (0.85,1.62);}},
  pics/paille/.style={code={%
    \pcDefauts{hauteur=2.6,#1}%
    \filldraw[fill=white,draw=otOrange!80!black,line width=0.55pt] (-0.06,0) rectangle (0.06,\pcH);
    \foreach \bx/\by/\br in {0.1/0.12/0.06,-0.08/0.32/0.05,0.12/0.5/0.045,-0.02/0.72/0.055}{%
      \draw[otNavy!60,line width=0.4pt,fill=white] (\bx,\by) circle (\br);}}},
  pics/bulles/.style={code={%
    \foreach \bx/\by/\br in {0/0/0.06,0.22/0.18/0.05,-0.2/0.26/0.045,0.08/0.42/0.055,-0.1/0.6/0.04,0.25/0.55/0.04}{%
      \draw[otNavy!60,line width=0.4pt,fill=white] (\bx,\by) circle (\br);}}}}
"""


# ====================================================================== outils
def lewis_ligne(gauche, droite, nom_g, nom_d, groupe_g="", groupe_d=""):
    """Deux schémas de Lewis conjugués reliés par une double flèche (perte / gain d'un ion H+)."""
    def leg(nom, grp):
        g = f"\\\\[0.4mm]{{\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont\\color{{otGreenDark}}{grp}}}" if grp else ""
        return (f"\\begin{{tabular}}[t]{{@{{}}c@{{}}}}{{\\otMedium\\fontsize{{9}}{{11}}\\selectfont\\color{{otInk}}{nom}}}"
                f"{g}\\end{{tabular}}")
    # disposition verticale (lecture sur téléphone) : acide en haut, base en bas
    fleche = (r"\begin{tikzpicture}"
              r"\draw[otNavy,line width=0.8pt,-{Stealth[length=2mm]}] (-1mm,4mm) -- (-1mm,-4mm);"
              r"\draw[otNavy,line width=0.8pt,-{Stealth[length=2mm]}] (1mm,-4mm) -- (1mm,4mm);"
              r"\node[left,font=\fontsize{9}{10}\selectfont] at (-1.8mm,0) {$-\,$\cm{H+}};"
              r"\node[right,font=\fontsize{9}{10}\selectfont] at (1.8mm,0) {$+\,$\cm{H+}};"
              r"\end{tikzpicture}")
    return (r"{\renewcommand{\arraystretch}{1}\begin{tabular}{@{}c@{}}" "\n"
            f"{gauche}\\\\[2.5mm]\n{leg(nom_g, groupe_g)}\\\\[2mm]\n"
            f"{fleche}\\\\[2mm]\n"
            f"{droite}\\\\[2.5mm]\n{leg(nom_d, groupe_d)}\n"
            r"\end{tabular}}")


def chaine_couples(especes, amphoteres, couples, titre="", legende=True, x0=12, dy=22, larg=22, xl=15):
    """Colonne d'espèces reliées par des flèches « cède un ion H+ » (du haut vers le bas).

    especes : formules mhchem du haut vers le bas ; amphoteres : indices des espèces
    amphotères (encadré vert + étiquette) ; couples : légendes des flèches (texte TikZ).
    Renvoie le code TikZ (sans tikzpicture) ; unité : mm.
    """
    n = len(especes)
    out = []
    if titre:
        out.append(f"\\node[titreCol,anchor=south] at ({x0},{(n - 1) * dy + 6.5}) {{{titre}}};")
    for k, e in enumerate(especes):
        y = (n - 1 - k) * dy
        st = "amph" if k in amphoteres else "esp"
        tag = r"\\[0.6mm]{\otSemi\fontsize{7.5}{9}\selectfont\color{otGreenDark}\otCaps[5]{amphotère}}" if k in amphoteres else ""
        out.append(f"\\node[{st},minimum width={larg}mm] (s{x0}_{k}) at ({x0},{y}) {{\\cm{{{e}}}{tag}}};")
    for k in range(n - 1):
        out.append(f"\\draw[flN] (s{x0}_{k}.south) -- (s{x0}_{k + 1}.north);")
        y = (n - 1 - k) * dy - dy / 2
        out.append(f"\\node[leg,anchor=west] at ({x0 + xl - 12},{y}) {{{couples[k]}}};")
    return "\n".join(out)


STYLES_CHAINE = (r"[x=1mm,y=1mm,esp/.style={boite,minimum height=9mm,font=\normalsize},"
                 r"amph/.style={esp,fill=otGreenTint,draw=otGreenDark,line width=0.9pt}]")

FIGURES = {}
TOLERE = {"ex_n6_bbt": "faux positif : dans la version sans texte, les remplissages colorés des « pics » de verrerie (liquide, paille) deviennent transparents ; aucun texte posé sur un trait (vérifié à l’œil)"}

# ====================================================================== cours (et fiche)
# I. Situation d'ouverture : la « fumée blanche » entre deux flacons ouverts
FIGURES["c_fumee"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
\pic at (1.3,0) {bouteille={niveau=1.25}};
\pic at (6.7,0) {bouteille={niveau=1.25}};
\begin{scope}[xshift=-2.5mm]
\foreach \cx/\cy/\r in {3.55/4.05/0.36,4.0/4.3/0.45,4.6/4.42/0.42,5.1/4.2/0.4,4.35/3.85/0.38,4.95/3.85/0.33,5.5/4.0/0.28,3.7/3.7/0.25}
  {\fill[otInk!14] (\cx,\cy) circle (\r);}
\end{scope}
\draw[otNavy,line width=0.9pt,dash pattern=on 3pt off 2pt,-{Stealth[length=2.3mm]}] (1.3,3.25) to[out=80,in=180] (2.85,4.05);
\draw[otNavy,line width=0.9pt,dash pattern=on 3pt off 2pt,-{Stealth[length=2.3mm]}] (6.7,3.25) to[out=100,in=0] (5.55,4.0);
\node[leg,anchor=east] at (1.15,3.6) {\cm{HCl(g)}};
\node[leg,anchor=west] at (6.85,3.6) {\cm{NH3(g)}};
\node[legC,anchor=south] at (4.25,4.9) {fumée blanche de chlorure\\d'ammonium \cm{NH4Cl(s)}};
\node[pcEtape,text width=3.3cm] at (1.3,-0.25) {acide chlorhydrique\\concentré};
\node[pcEtape,text width=3.3cm] at (6.7,-0.25) {solution concentrée\\d'ammoniac};
\end{tikzpicture}"""

FIGURES["c_transfert"] = r"""
\begin{tikzpicture}[x=1mm,y=1mm,esp/.style={boite,minimum width=27mm,minimum height=13mm}]
\node[esp] (a1) at (0,32) {{\titreF\color{otNavy}\otCaps[6]{acide 1}}\\[0.8mm]\cm{CH3COOH}};
\node[esp] (b1) at (58,32) {{\titreF\color{otNavy}\otCaps[6]{base 1}}\\[0.8mm]\cm{CH3COO-}};
\node[esp,fill=otGreenTint,draw=otGreen] (b2) at (0,0) {{\titreF\color{otGreenDark}\otCaps[6]{base 2}}\\[0.8mm]\cm{NH3}};
\node[esp,fill=otGreenTint,draw=otGreen] (a2) at (58,0) {{\titreF\color{otGreenDark}\otCaps[6]{acide 2}}\\[0.8mm]\cm{NH4+}};
\draw[flN] (a1) -- (b1);
\node[leg,anchor=north,text=otNavy] at (29,30.2) {cède un ion \cm{H+}};
\draw[flV] (b2) -- (a2);
\node[leg,anchor=south,text=otGreenDark] at (29,1.8) {capte un ion \cm{H+}};
\draw[otOrange!85!black,line width=1.3pt,-{Stealth[length=2.6mm]}] (a1.south) -- (b2.north);
\node[anchor=west,font=\fontsize{10}{11}\selectfont,text=otOrange!80!black] at (1.5,16) {\cm{H+}};
\node[leg,text=otMuted,anchor=south] at (29,40.5) {couple 1 : \cm{CH3COOH}/\cm{CH3COO-}};
\node[leg,text=otMuted,anchor=north] at (29,-8.5) {couple 2 : \cm{NH4+}/\cm{NH3}};
\end{tikzpicture}"""

# III. Deux espèces amphotères : l'eau et l'ion hydrogénocarbonate
FIGURES["c_amphotere"] = (
    r"\begin{tikzpicture}" + STYLES_CHAINE + "\n"
    + chaine_couples(["H3O+", "H2O", "HO-"], {1},
                     [r"couple\\\cm{H3O+}/\cm{H2O}", r"couple\\\cm{H2O}/\cm{HO-}"], titre="l'eau", x0=12)
    + "\n"
    + chaine_couples(["CO2,H2O", "HCO3-", "CO3^2-"], {1},
                     [r"couple\\\cm{CO2,H2O}/\cm{HCO3-}", r"couple\\\cm{HCO3-}/\cm{CO3^2-}"],
                     titre="l'ion hydrogénocarbonate", x0=56)
    + "\n" + r"\node[leg,anchor=north,align=center,text width=84mm,text=otMuted] at (36,-9) "
             r"{Chaque flèche : l'espèce du haut cède un ion \cm{H+}\\et devient l'espèce du bas.};"
    + "\n" + r"\end{tikzpicture}")

# Groupe caractéristique en vert (atomes et liaisons). Les cadres \chemmove de chemfig
# demandent deux compilations : ils ne sont pas utilisés ici.
VB = ",,,,draw=otGreenDark"   # liaison verte
LEWIS_ACIDE_ETH = (r"\chemfig{H-C(-[2]H)(-[6]H)-\G{C}(=[1" + VB + r"]\charge{0=\|,90=\|}{\G{O}})"
                   r"-[7" + VB + r"]\charge{180=\|,270=\|}{\G{O}}-[" + VB + r"]\G{H}}")
LEWIS_ETHANOATE = (r"\chemfig{H-C(-[2]H)(-[6]H)-\G{C}(=[1" + VB + r"]\charge{0=\|,90=\|}{\G{O}})"
                   r"-[7" + VB + r"]\charge{0=\|,180=\|,270=\|,60:4.4pt=\cmoins}{\G{O}}}")
LEWIS_METHYLAMMONIUM = (r"\chemfig{H-C(-[2]H)(-[6]H)-\charge{45:4.8pt=\cplus}{\G{N}}(-[2" + VB + r"]\G{H})"
                        r"(-[6" + VB + r"]\G{H})-[" + VB + r"]\G{H}}")
LEWIS_METHYLAMINE = (r"\chemfig{H-C(-[2]H)(-[6]H)-\charge{90=\|}{\G{N}}(-[6" + VB + r"]\G{H})-[" + VB + r"]\G{H}}")

FIGURES["c_lewis_acide"] = lewis_ligne(LEWIS_ACIDE_ETH, LEWIS_ETHANOATE,
                                       "acide éthanoïque", "ion éthanoate", "groupe carboxyle", "groupe carboxylate")
FIGURES["c_lewis_amine"] = lewis_ligne(LEWIS_METHYLAMMONIUM, LEWIS_METHYLAMINE,
                                       "ion méthylammonium", "méthylamine", "groupe ammonium", "groupe amino")


def echelle_ph(exemples, u=4.6, L=6, couleur="otInk", zones=True):
    """Échelle de pH verticale (pH 0 en bas), exemples à droite reliés par des filets coudés.

    exemples : [(pH, texte, hauteur de l'étiquette en unités de pH)].
    """
    # une ombre pgf de 100 bp est étirée pour que sa partie centrale (25 à 75 bp) couvre le rectangle
    out = [r"\pgfdeclareverticalshading{echPH}{100bp}{color(0bp)=(otRed!85);color(25bp)=(otRed!85);"
           r"color(37.5bp)=(otOrange!90);color(50bp)=(otGreen!75);color(62.5bp)=(cyan!45!otNavy!75);"
           r"color(75bp)=(otNavyDark);color(100bp)=(otNavyDark)}",
           r"\begin{tikzpicture}[x=1mm,y=1mm]",
           f"\\shade[shading=echPH] (0,0) rectangle ({L},{14 * u});",
           f"\\draw[otInk!45,line width=0.4pt] (0,0) rectangle ({L},{14 * u});"]
    for k in range(15):
        out.append(f"\\draw[otInk!60,line width=0.45pt] (0,{k * u}) -- (-1.4,{k * u});")
        out.append(f"\\node[anchor=east,font=\\otMedium\\fontsize{{8.5}}{{10}}\\selectfont,text=otInk,inner sep=1pt] "
                   f"at (-1.7,{k * u}) {{{k}}};")
    for ph, txt, ylab in exemples:
        y, yl = ph * u, ylab * u
        out.append(f"\\fill[{couleur}] ({L},{y}) circle (0.6mm);")
        out.append(f"\\draw[fil] ({L},{y}) -- ({L + 3},{y}) -- ({L + 7},{yl}) -- ({L + 9},{yl});")
        out.append(f"\\node[leg,anchor=west,text={couleur}] at ({L + 9.2},{yl}) {{{txt}}};")
    x = -9
    if zones:
        out += [f"\\draw[otRed!80!black,line width=0.9pt] ({x},{0.15 * u}) -- ({x},{6.75 * u});",
                f"\\draw[otNavy,line width=0.9pt] ({x},{7.25 * u}) -- ({x},{13.85 * u});",
                f"\\fill[otGreenDark] ({x},{7 * u}) circle (0.7mm);",
                f"\\node[leg,anchor=east,align=right,text=otRed!80!black] at ({x - 1.2},{3.5 * u}) {{solution\\\\acide}};",
                f"\\node[leg,anchor=east,align=right,text=otGreenDark] at ({x - 1.2},{7 * u}) {{neutre}};",
                f"\\node[leg,anchor=east,align=right,text=otNavy] at ({x - 1.2},{10.5 * u}) {{solution\\\\basique}};"]
    out += [f"\\node[anchor=south,font=\\otSemi\\fontsize{{8.5}}{{10}}\\selectfont] at ({L / 2},{14 * u + 1.2}) {{pH}};",
            r"\end{tikzpicture}"]
    return "\n".join(out)


FIGURES["c_echelle_ph"] = echelle_ph([
    (1.5, r"suc gastrique (≈ 1,5)", 1.2),
    (2.4, r"jus de citron (≈ 2,4)", 2.6),
    (5.0, r"café (≈ 5)", 5.0),
    (7.0, r"eau pure à 25 °C (7,0)", 6.6),
    (7.4, r"sang (≈ 7,4)", 7.9),
    (8.1, r"eau de mer (≈ 8,1)", 9.2),
    (12.0, r"eau de Javel (≈ 12)", 11.9),
    (13.5, r"déboucheur (≈ 13,5)", 13.3),
])

# VI. Dilution d'un facteur 10 puis mesure du pH (2 × 2 étapes, lisible sur téléphone)
FIGURES["c_dilution"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
% 1. prélèvement à la pipette jaugée
\pic at (2.2,5.6) {becher={largeur=1.5,hauteur=1.8,niveau=1.0}};
\pic at (2.3,5.85) {pipette={hauteur=4.0,niveau=1}};
\node[pcLegende] at (1.75,6.05) {S$_0$};
\node[pcEtape,text width=4.1cm] at (2.2,5.35) {{\otSemi\color{otGreenDark}1.}\enspace Prélever 10,0 mL de S$_0$\\à la pipette jaugée\\(avec une propipette).};
% 2. transfert dans la fiole jaugée
\pic at (6.8,5.6) {fiole={hauteur=3.1,niveau=0.18}};
\pic at (6.8,8.15) {pipette={hauteur=2.6,niveau=0.35}};
\draw[pcRepere] (6.02,6.3) -- (5.4,6.8) node[pcLegende,anchor=south east] {fiole\\de 100,0 mL};
\node[pcEtape,text width=4.1cm] at (6.8,5.35) {{\otSemi\color{otGreenDark}2.}\enspace Verser dans une fiole\\jaugée de 100,0 mL.};
% 3. compléter au trait de jauge
\pic at (2.6,0) {fiole={hauteur=3.1,niveau=1}};
\pic at (1.2,1.4) {pissette};
\draw[pcRepere] (2.86,2.35) -- (3.4,2.75) node[pcLegende,anchor=west] {trait\\de jauge};
\node[pcLegende] at (2.6,0.5) {S$_1$};
\node[pcEtape,text width=4.1cm] at (2.2,-0.25) {{\otSemi\color{otGreenDark}3.}\enspace Compléter à l'eau distillée\\jusqu'au trait de jauge,\\boucher, agiter.};
% 4. mesure du pH
\pic at (6.25,0) {agitateur={largeur=2.2}};
\pic at (6.05,0.5) {becher={largeur=1.4,hauteur=1.7,niveau=0.95}};
\pic at (5.9,0.58) {barreau};
\pic (sd) at (6.3,0.72) {sonde={hauteur=2.3}};
\pic (af) at (8.25,1.55) {afficheur={largeur=1.5,hauteur=1.1,texte={2,05}}};
\draw[pcFil] (sd-haut) to[out=90,in=180] (af-prise);
\node[pcEtape,text width=4.1cm] at (6.8,-0.25) {{\otSemi\color{otGreenDark}4.}\enspace Mesurer le pH de S$_1$\\avec un \mbox{pH-mètre}\\étalonné.};
\end{tikzpicture}"""

# Cours VI : pH mesuré et pH attendu en fonction de -log(c/c°)
FIGURES["c_ph_mesures"] = r"""
\begin{tikzpicture}
\begin{axis}[otWeb, grid=both, width=6.7cm, height=6.0cm,
  axis x line=bottom, axis y line=left,
  x label style={at={(rel axis cs:1,0)},anchor=west},
  xmin=0, xmax=4.6, ymin=0, ymax=4.8,
  xtick={1,2,3,4}, ytick={0,1,...,4},
  xticklabels={$10^{-1}$,$10^{-2}$,$10^{-3}$,$10^{-4}$},
  yticklabel style={anchor=east,xshift=-1.5pt},
  xlabel={$c$ ($\mathrm{mol\cdot L^{-1}}$)}, ylabel={pH},
  clip=false]
\addplot[otGreenDark,line width=1.1pt,domain=0.4:4.5,samples=2] {x};
\addplot[only marks, mark=*, mark size=2.2pt, otNavy] coordinates {(1,1.08) (2,2.05) (3,3.03) (4,3.98)};
\node[leg,anchor=west,text=otGreenDark] at (axis cs:0.3,3.55) {pH attendu :};
\node[leg,anchor=west,text=otGreenDark] at (axis cs:0.3,3.15) {$-\log\left(\frac{c}{c^\circ}\right)$};
\fill[otNavy] (axis cs:2.55,0.9) circle (2.2pt);
\node[leg,anchor=west,text=otNavy] at (axis cs:2.62,0.9) {pH mesuré};
\draw[otMuted,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt] (axis cs:2,2) -- (axis cs:3,2);
\draw[otMuted,line width=0.7pt,-{Stealth[length=1.8mm]}] (axis cs:3,2) -- (axis cs:3,2.9);
\node[leg,anchor=north] at (axis cs:2.55,1.9) {$c \div 10$};
\node[leg,anchor=west] at (axis cs:3.07,2.45) {pH $+1$};
\end{axis}
\end{tikzpicture}"""

# ====================================================================== exercices (en vert : ce que l'élève trouve)
# Exercice 5571 : éthylamine et ion éthylammonium
FIGURES["ex_lewis_ethylamine"] = lewis_ligne(
    r"{\setchemfig{atom sep=1.8em}\dnlVert"
    r"\chemfig{H-C(-[2]H)(-[6]H)-C(-[2]H)(-[6]H)-\charge{45:4.8pt=\cplusV}{N}(-[2]H)(-[6]H)-H}}",
    r"{\setchemfig{atom sep=1.8em}\dnlVert"
    r"\chemfig{H-C(-[2]H)(-[6]H)-C(-[2]H)(-[6]H)-\charge{90=\|}{N}(-[6]H)-H}}",
    "ion éthylammonium", "éthylamine", "charge $+1$ sur l’azote", "doublet non liant de N")

# Découverte, pH ↔ concentration : les six solutions placées sur l'échelle
FIGURES["ex_n2_echelle"] = echelle_ph([
    (2.0, r"2a : pH = 2,0", 1.7),
    (3.0, r"1a : pH = 3,00", 3.0),
    (4.4, r"1b : pH = 4,40", 4.4),
    (7.4, r"2b : pH = 7,40", 7.4),
    (8.7, r"1c : pH = 8,70", 8.7),
    (11.3, r"2c : pH = 11,3", 11.3),
], couleur="otGreenDark")

# Découverte, acide méthanoïque et ion méthanoate
FIGURES["ex_n3_lewis"] = lewis_ligne(
    r"\chemfig{H-\G{C}(=[1" + VB + r"]\charge{0=\|,90=\|}{\G{O}})-[7" + VB + r"]\charge{180=\|,270=\|}{\G{O}}-["
    + VB + r"]\G{H}}",
    r"\chemfig{H-\G{C}(=[1" + VB + r"]\charge{0=\|,90=\|}{\G{O}})-[7" + VB
    + r"]\charge{0=\|,180=\|,270=\|,60:4.4pt=\cmoinsV}{\G{O}}}",
    "acide méthanoïque", "ion méthanoate", "H de la liaison O–H, très polarisée : cédé",
    "charge $-1$ sur l’oxygène (3 doublets)")

# Entraînement, espèces amphotères : les ions phosphate
FIGURES["ex_n5_phosphates"] = (
    r"\begin{tikzpicture}" + STYLES_CHAINE + "\n"
    + chaine_couples(["H3PO4", "H2PO4-", "HPO4^2-", "PO4^3-"], {1, 2},
                     [r"couple\\\cm{H3PO4}/\cm{H2PO4-}", r"couple\\\cm{H2PO4-}/\cm{HPO4^2-}",
                      r"couple\\\cm{HPO4^2-}/\cm{PO4^3-}"], x0=12, larg=24)
    + "\n" + r"\node[leg,anchor=north,align=left,text=otMuted] at (30,-8) "
             r"{Chaque flèche : l'espèce du haut\\cède un ion \cm{H+} et devient\\l'espèce du bas.};"
    + "\n" + r"\end{tikzpicture}")

# Découverte, couple ou pas couple : acide sulfurique, ion hydrogénosulfate, ion sulfate (corrigé)
FIGURES["ex_n1_sulfate"] = (
    r"\begin{tikzpicture}" + STYLES_CHAINE + "\n"
    + r"\draw[otOrange!80!black,line width=0.8pt] (25,44) -- (50,44) -- (50,0) -- (25,0);" + "\n"
    + chaine_couples(["H2SO4", "HSO4-", "SO4^2-"], {1},
                     [r"couple\\\cm{H2SO4}/\cm{HSO4-}", r"couple\\\cm{HSO4-}/\cm{SO4^2-}"], x0=12, larg=24)
    + "\n" + r"\node[leg,anchor=west,align=left,text=otOrange!80!black] at (52,22) "
             r"{deux ions \cm{H+}\\d’écart :\\pas un couple};"
    + "\n" + r"\node[leg,anchor=north,align=left,text=otMuted] at (30,-8) "
             r"{Chaque flèche : l’espèce du haut\\cède un ion \cm{H+} et devient\\l’espèce du bas.};"
    + "\n" + r"\end{tikzpicture}")

# Entraînement, bleu de bromothymol : l'expérience (énoncé)
FIGURES["ex_n6_bbt"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
\pic at (0.9,0) {becher={largeur=1.5,hauteur=1.8,niveau=1.1,liquide=pcVert}};
\pic at (1.05,0.22) {paille={hauteur=2.6}};
\draw[pcRepere] (1.13,2.45) -- (1.6,2.75) node[pcLegende,anchor=west] {paille};
\node[pcEtape,text width=2.6cm] at (0.9,-0.25) {\mbox{eau + BBT :}\\on souffle\\à la paille};
\draw[pcFleche] (2.05,1.0) -- (2.75,1.0);
\pic at (3.6,0) {tube={niveau=1.15,liquide=pcVert}};
\pic at (5.6,0) {tube={niveau=1.15,liquide=pcJaune}};
\pic at (7.45,0) {tube={niveau=1.15,liquide=pcBleu}};
\node[pcEtape,text width=1.9cm] at (3.6,-0.25) {avant\\(verte)};
\node[pcEtape,text width=1.9cm] at (5.6,-0.25) {après avoir\\soufflé\\(jaune)};
\node[pcEtape,text width=2.1cm] at (7.45,-0.25) {après ajout\\de soude\\(bleue)};
\end{tikzpicture}"""

# Entraînement, bleu de bromothymol : zones de virage et évolutions du pH (corrigé)
FIGURES["ex_n6_zones"] = r"""
\begin{tikzpicture}[x=1.3cm,y=1cm]
\fill[pcJaune] (4,0) rectangle (6,0.6);
\fill[pcVert] (6,0) rectangle (7.6,0.6);
\fill[pcBleu] (7.6,0) rectangle (10,0.6);
\draw[otInk!45,line width=0.4pt] (4,0) rectangle (10,0.6);
\node[leg,anchor=south] at (5,0.68) {jaune};
\node[leg,anchor=south] at (6.8,0.68) {vert};
\node[leg,anchor=south] at (8.8,0.68) {bleu};
\foreach \x in {4,5,7,9,10}{\draw[otInk!60,line width=0.45pt] (\x,0) -- (\x,-0.12);
  \node[anchor=north,font=\otMedium\fontsize{8.5}{10}\selectfont,inner sep=1pt] at (\x,-0.15) {\x};}
\foreach \x/\t in {6/{6,0},7.6/{7,6}}{\draw[otInk!80,line width=0.7pt] (\x,0) -- (\x,-0.12);
  \node[anchor=north,font=\otSemi\fontsize{8.5}{10}\selectfont,inner sep=1pt] at (\x,-0.15) {\t};}
\node[anchor=west,font=\otSemi\fontsize{8.5}{10}\selectfont] at (10.08,0.3) {pH};
\fill[otInk] (6.8,-0.95) circle (0.6mm);
\draw[flV] (6.8,-0.95) -- (5.1,-0.95);
\node[leg,anchor=north,text=otGreenDark] at (5.95,-1.1) {on souffle : le pH diminue};
\draw[flN] (5.1,-1.95) -- (8.8,-1.95);
\fill[otInk] (5.1,-1.95) circle (0.6mm);
\node[leg,anchor=north,text=otNavy] at (6.95,-2.1) {ions \cm{HO-} ajoutés : le pH augmente};
\end{tikzpicture}"""

# Problème, ballon qui se gonfle (énoncé)
FIGURES["ex_n7_ballon"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm,baudruche/.style={fill=otOrange!35,draw=otOrange!80!black,line width=0.6pt}]
\pic at (2.4,0) {bouteille={niveau=0.9}};
\draw[baudruche,rotate around={-15:(1.55,3.05)}] (1.55,3.05) ellipse (0.72 and 0.42);
\draw[baudruche] (2.18,3.0) rectangle (2.62,3.3);
\foreach \px/\py in {1.3/2.95,1.42/3.05,1.22/3.12,1.55/2.98,1.38/3.2,1.65/3.1,1.75/2.95}{\fill[otInk!60] (\px,\py) circle (0.035);}
\draw[pcRepere] (1.3,3.38) -- (1.3,3.75) node[pcLegende,anchor=south,align=center] {hydrogénocarbonate\\de sodium (poudre)};
\draw[pcRepere] (3.0,0.45) -- (3.45,0.75) node[pcLegende,anchor=west] {vinaigre};
\node[pcEtape,text width=3cm] at (2.4,-0.25) {avant};
\begin{scope}[xshift=-4mm]
\pic at (6.0,0) {bouteille={niveau=0.9}};
\pic at (6.05,0.25) {bulles};
\draw[baudruche] (5.8,3.0) -- (5.8,3.3) .. controls (5.2,3.5) and (4.9,4.2) .. (5.15,4.8)
  .. controls (5.45,5.55) and (6.55,5.55) .. (6.85,4.8) .. controls (7.1,4.2) and (6.8,3.5) .. (6.2,3.3) -- (6.2,3.0) -- cycle;
\draw[pcRepere] (6.9,4.55) -- (7.25,4.85) node[pcLegende,anchor=west] {ballon\\gonflé};
\draw[pcRepere] (6.65,0.6) -- (7.0,0.9) node[pcLegende,anchor=west] {effervescence};
\node[pcEtape,text width=3.4cm] at (6.0,-0.25) {après avoir redressé\\le ballon};
\end{scope}
\end{tikzpicture}"""

# Problème, test de la relation pH-concentration : quotient |pH mesuré − pH attendu| / u(pH)
FIGURES["ex_n8_quotient"] = r"""
\begin{tikzpicture}
\begin{axis}[otBarres,width=70mm,height=52mm,ymin=0,ymax=7.2,bar width=12pt,
  symbolic x coords={a,b,c,d,e,f},xtick={a,b,c,d,e,f},
  xticklabels={$10^{-1}$,$10^{-2}$,$10^{-3}$,$10^{-4}$,$10^{-5}$,$10^{-6}$},
  ytick={0,1,...,7},
  xlabel={$c$ ($\mathrm{mol\cdot L^{-1}}$)},
  ylabel={quotient $z$},
  ylabel style={rotate=-90,at={(axis description cs:0,1)},anchor=south,yshift=1.5mm,text=otInk},
  xlabel style={text=otInk},
  nodes near coords,nodes near coords style={/pgf/number format/.cd,fixed,precision=1,use comma},
  enlarge x limits=0.11, clip=false]
\addplot[fill=otOrange!75,draw=otOrange!80!black,bar shift=0pt] coordinates {(a,3.3) (f,6.3)};
\addplot[fill=otGreen!70,draw=otGreenDark,bar shift=0pt] coordinates {(b,1.3) (c,0.7) (d,0.3) (e,0.7)};
\draw[seuil] (rel axis cs:0,0.27778) -- (rel axis cs:1,0.27778);
\node[leg,anchor=west,text=otOrange!80!black] at (rel axis cs:1,0.27778) {$z = 2$};
\end{axis}
\end{tikzpicture}"""

# Problème, acidification des océans : le document (énoncé)
FIGURES["ex_n9_ocean"] = r"""
\begin{tikzpicture}[x=0.95mm,y=1mm,
  esp/.style={font=\fontsize{10}{11}\selectfont,text=otNavyDark,fill=white,rounded corners=1mm,inner sep=1.3mm}]
\fill[otNavy!10] (0,0) rectangle (92,30);
\fill[otNavy!10] (0,30) \foreach \k in {0,...,11}{-- ++(3.833,1.1) -- ++(3.833,-1.1)} -- (92,0) -- cycle;
\draw[otNavy!55,line width=0.7pt] (0,30) \foreach \k in {0,...,11}{-- ++(3.833,1.1) -- ++(3.833,-1.1)};
\node[leg,anchor=west] at (1,44) {atmosphère};
\node[leg,anchor=west] at (1,25.5) {océan};
\node[esp,fill=otRule!40] (co2) at (34,44) {\cm{CO2(g)}};
\draw[flN] (co2.south) -- (34,22.5);
\node[leg,anchor=west] at (35.5,35.5) {dissolution};
\node[esp] at (34,17) {\cm{CO2,H2O}};
\node[esp] at (58,17) {\cm{HCO3-}};
\node[esp] at (80,17) {\cm{CO3^2-}};
\node[esp] at (44,5) {\cm{Ca^2+}};
\begin{scope}[shift={(84,1.5)}]
  \filldraw[fill=otOrange!25,draw=otOrange!80!black,line width=0.6pt] (0,0) -- (60:8.5) arc[start angle=60,end angle=120,radius=8.5] -- cycle;
  \foreach \a in {68,76,...,112}{\draw[otOrange!80!black,line width=0.35pt] (0,0) -- (\a:8.2);}
  \filldraw[fill=otOrange!25,draw=otOrange!80!black,line width=0.6pt] (-1.8,-1) rectangle (1.8,0.5);
\end{scope}
\node[leg,anchor=east,align=right] at (78,5) {coquille\\en \cm{CaCO3}};
\draw[otGreenDark!80,line width=1.3pt,line cap=round] (8,0) -- (8,9) -- (5,14) (8,6) -- (12,11) -- (13,15) (12,11) -- (16,12);
\node[leg,anchor=west] at (17,5) {corail};
\end{tikzpicture}"""

# Problème, acidification des océans : pH 1985, 2024, 2100 (corrigé)
FIGURES["ex_n9_ph"] = r"""
\begin{tikzpicture}[x=5.85cm,y=1cm]
\draw[otMuted,line width=0.6pt,-{Stealth[length=2.3mm]}] (7.0,0) -- (8.32,0);
\node[anchor=west,font=\otSemi\fontsize{8.5}{10}\selectfont] at (8.33,0) {pH};
\foreach \x/\t in {7.0/{7,0},7.2/{7,2},7.4/{7,4},7.6/{7,6},7.8/{7,8},8.0/{8,0},8.2/{8,2}}{
  \draw[otInk!60,line width=0.45pt] (\x,0.08) -- (\x,-0.08);
  \node[anchor=north,font=\otMedium\fontsize{8.5}{10}\selectfont,inner sep=1pt] at (\x,-0.12) {\t};}
\draw[otGreen,line width=4pt,opacity=0.9] (7.54,0) -- (7.89,0);
\node[leg,anchor=north,text=otGreenDark] at (7.715,-0.6) {2100 : entre 7,54 et 7,89};
\fill[otNavy] (8.11,0) circle (0.65mm);
\fill[otNavy] (8.04,0) circle (0.65mm);
\draw[fil] (8.11,0) -- (8.11,1.3);
\node[leg,anchor=south] at (8.11,1.3) {1985 : 8,11};
\draw[fil] (8.04,0) -- (8.04,0.55);
\node[leg,anchor=south east] at (8.03,0.55) {2024 : 8,04};
\fill[otGreenDark] (7.0,0) circle (0.7mm);
\node[leg,anchor=south,text=otGreenDark] at (7.0,0.2) {neutre};
\draw[otNavy,line width=0.9pt,-{Stealth[length=2.3mm]}] (7.03,-1.5) -- (8.3,-1.5);
\node[leg,anchor=north,text=otNavy] at (7.66,-1.6) {pH $>7$ : l'eau de mer reste basique};
\end{tikzpicture}"""

# Type bac, l'odeur du poisson : triméthylamine et ion triméthylammonium (corrigé)
FIGURES["ex_n10_lewis"] = lewis_ligne(
    r"{\setchemfig{atom sep=1.9em}"
    r"\chemfig{H-C(-[2]H)(-[5]H)-\charge{45:4.8pt=\cplusV}{N}(-[2" + VB + r"]\G{H})(-[6]C(-[5]H)(-[7]H)-[6]H)"
    r"-C(-[2]H)(-[7]H)-H}}",
    r"{\setchemfig{atom sep=1.9em}\dnlVert"
    r"\chemfig{H-C(-[2]H)(-[5]H)-\charge{90=\|}{N}(-[6]C(-[5]H)(-[7]H)-[6]H)-C(-[2]H)(-[7]H)-H}}",
    "ion triméthylammonium", "triméthylamine", "H$^+$ fixé sur l’azote, charge $+1$",
    "doublet non liant de l’azote : site basique")

# Type bac, acide lactique : le sang (document de l'énoncé, puis version complétée du corrigé)
def sang(corrige=False):
    def X(ph):
        return round((ph - 6.9) * 10.0, 3)
    out = [r"\begin{tikzpicture}[x=1cm,y=1cm]",
           f"\\fill[otOrange!30] ({X(6.9)},0) rectangle ({X(7.35)},0.55);",
           f"\\fill[otGreen!45] ({X(7.35)},0) rectangle ({X(7.45)},0.55);",
           f"\\fill[otNavy!22] ({X(7.45)},0) rectangle ({X(7.7)},0.55);",
           f"\\draw[otInk!45,line width=0.4pt] ({X(6.9)},0) rectangle ({X(7.7)},0.55);",
           f"\\node[leg,anchor=south,align=center] at ({X(7.12)},0.62) {{acidose}};",
           f"\\node[leg,anchor=south,align=center,text=otGreenDark] at ({X(7.40)},0.62) {{normal\\\\7,35 à 7,45}};",
           f"\\node[leg,anchor=south,align=center] at ({X(7.585)},0.62) {{alcalose}};",
           f"\\node[anchor=west,font=\\otSemi\\fontsize{{8.5}}{{10}}\\selectfont] at ({X(7.7) + 0.08},0.27) {{pH}};"]
    for ph in (6.9, 7.0, 7.1, 7.2, 7.3, 7.4, 7.5, 7.6, 7.7):
        t = f"{ph:.1f}".replace(".", ",")
        out.append(f"\\draw[otInk!60,line width=0.45pt] ({X(ph)},0) -- ({X(ph)},-0.12);")
        out.append(f"\\node[anchor=north,font=\\otMedium\\fontsize{{8.5}}{{10}}\\selectfont,inner sep=1pt] at ({X(ph)},-0.15) {{{t}}};")
    if corrige:
        out += [f"\\fill[otGreenDark] ({X(7.40)},-0.85) circle (0.65mm);",
                f"\\fill[otOrange!80!black] ({X(7.20)},-0.85) circle (0.65mm);",
                f"\\draw[flV] ({X(7.37)},-0.85) -- ({X(7.23)},-0.85);",
                f"\\node[leg,anchor=north,align=center,text=otGreenDark] at ({X(7.40)},-1.0) {{repos\\\\\\cm{{[H3O+]}} = $4{{,}}0\\times10^{{-8}}$}};",
                f"\\node[leg,anchor=north,align=center,text=otOrange!80!black] at ({X(7.08)},-1.0) {{après l'effort\\\\\\cm{{[H3O+]}} = $6{{,}}3\\times10^{{-8}}$}};",
                f"\\node[leg,anchor=north,align=center,text=otMuted] at ({X(7.30)},-2.05) {{concentrations en $\\mathrm{{mol\\cdot L^{{-1}}}}$ : facteur $10^{{0{{,}}2}} \\approx 1{{,}}6$}};"]
    out.append(r"\end{tikzpicture}")
    return "\n".join(out)


FIGURES["ex_n11_sang"] = sang(False)
FIGURES["ex_n11_sang_cor"] = sang(True)

# Type bac, acide lactique et ion lactate (corrigé)
FIGURES["ex_n11_lactate"] = lewis_ligne(
    r"{\setchemfig{atom sep=1.9em}"
    r"\chemfig{H-C(-[2]H)(-[6]H)-C(-[2]H)(-[6]\charge{180=\|,0=\|}{O}-[6]H)-\G{C}(=[1" + VB
    + r"]\charge{0=\|,90=\|}{\G{O}})-[7" + VB + r"]\charge{180=\|,270=\|}{\G{O}}-[" + VB + r"]\G{H}}}",
    r"{\setchemfig{atom sep=1.9em}"
    r"\chemfig{H-C(-[2]H)(-[6]H)-C(-[2]H)(-[6]\charge{180=\|,0=\|}{O}-[6]H)-\G{C}(=[1" + VB
    + r"]\charge{0=\|,90=\|}{\G{O}})-[7" + VB + r"]\charge{0=\|,180=\|,270=\|,60:4.4pt=\cmoinsV}{\G{O}}}}",
    "acide lactique", "ion lactate", "groupe carboxyle : son H est cédé",
    "groupe carboxylate ; le groupe hydroxyle est conservé")


# ====================================================================== reprise du 27/11 (audit) : énoncé de l'exercice « Tester la relation »
FIGURES["en_n8_chaine"] = r"""
\begin{tikzpicture}[x=1cm,y=1cm]
""" + "".join(
    f"\\begin{{scope}}[shift={{({1.6 * k:.2f},0)}},scale=0.62,transform shape]\\pic at (0,0) {{fiole}};\\end{{scope}}\n\\node[pcLegende] at ({1.6 * k:.2f},-0.3) {{S$_{k}$}};\n"
    + (f"\\draw[otGreenDark,line width=0.8pt,-{{Stealth[length=2mm]}}] ({1.6 * k + 0.32:.2f},1.75) -- ({1.6 * k + 1.28:.2f},1.75);\n"
       f"\\node[pcLegende,text=otGreenDark] at ({1.6 * k + 0.8:.2f},2.05) {{$\\div 10$}};\n" if k < 5 else "")
    for k in range(6)) + r"""\node[pcLegende,anchor=north west,align=left] at (-0.6,-0.65) {S$_0$ : $c_0 = 1{,}0 \times 10^{-1}$ mol$\cdot$L$^{-1}$ ; chaque solution\\est dix fois plus diluée que la précédente};
\end{tikzpicture}"""


# ====================================================================== reprise du 27/11 (schéma par question)
def lewis_seul(formule, nom, grp=""):
    g = f"\\\\[0.4mm]{{\\otRegular\\fontsize{{8.5}}{{10}}\\selectfont\\color{{otGreenDark}}{grp}}}" if grp else ""
    leg = (f"\\begin{{tabular}}[t]{{@{{}}c@{{}}}}{{\\otMedium\\fontsize{{9}}{{11}}\\selectfont\\color{{otInk}}{nom}}}"
           f"{g}\\end{{tabular}}")
    return (r"{\renewcommand{\arraystretch}{1}\begin{tabular}{@{}c@{}}" "\n"
            f"{formule}\\\\[2.5mm]\n{leg}\n" r"\end{tabular}}")


FIGURES["ex_n3_paire_cor"] = FIGURES["ex_n3_lewis"]
FIGURES["ex_n3_lewis"] = lewis_seul(
    r"\chemfig{H-\G{C}(=[1" + VB + r"]\charge{0=\|,90=\|}{\G{O}})-[7" + VB + r"]\charge{180=\|,270=\|}{\G{O}}-["
    + VB + r"]\G{H}}",
    "acide méthanoïque", "groupe carboxyle en vert")

FIGURES["ex_ethylamine_paire_cor"] = FIGURES["ex_lewis_ethylamine"]
FIGURES["ex_lewis_ethylamine"] = lewis_seul(
    r"{\setchemfig{atom sep=1.8em}\dnlVert"
    r"\chemfig{H-C(-[2]H)(-[6]H)-C(-[2]H)(-[6]H)-\charge{90=\|}{N}(-[6]H)-H}}",
    "éthylamine", "doublet non liant de N")

FIGURES["ex_n10_paire_cor"] = FIGURES["ex_n10_lewis"]
FIGURES["ex_n10_lewis"] = lewis_seul(
    r"{\setchemfig{atom sep=1.9em}\dnlVert"
    r"\chemfig{H-C(-[2]H)(-[5]H)-\charge{90=\|}{N}(-[6]C(-[5]H)(-[7]H)-[6]H)-C(-[2]H)(-[7]H)-H}}",
    "triméthylamine", "doublet non liant de l’azote : site basique")
