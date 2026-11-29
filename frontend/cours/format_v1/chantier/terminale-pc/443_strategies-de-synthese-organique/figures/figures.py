# -*- coding: utf-8 -*-
"""Figures de la notion « Stratégies de synthèse organique » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Montage à reflux repris du livre (figures/12-montage.tex), schémas de stratégie en boîtes, réactions en
chemfig (boîtes \\savebox composées hors de la tikzpicture, comme au chapitre 442). Corrigés en vert.
"""

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\usepackage{chemfig}
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\setchemfig{atom sep=2.2em,bond offset=1.6pt,double bond sep=2.8pt,
  bond style={line width=0.9pt,otInk},atom style={text=otInk,font=\fontsize{11}{12.5}\selectfont}}
\colorlet{pcEau}{otNavy!12}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  repere/.style={draw=otMuted,line width=0.45pt},
  pcVerre/.style={draw=otNavy,line width=0.8pt,line join=round,line cap=round},
  pcAppareil/.style={draw=otInk!75,line width=0.7pt,fill=otRule!45,line join=round},
  pcFil/.style={draw=otInk!70,line width=0.9pt,line cap=round},
  fleche/.style={line width=1pt,-{Stealth[length=2.4mm]}},
  boite/.style={draw=otNavy,fill=otNavy!7,line width=0.7pt,rounded corners=2pt,align=center,
    font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=4pt},
  boiteV/.style={boite,draw=otGreenDark,fill=otGreen!12},
}
"""

FIGURES = {}


# ====================================================================== montage à reflux
def reflux(legendes, vert=False):
    """legendes : 5 textes (ballon, réfrigérant, entrée d'eau, sortie d'eau, chauffe-ballon)."""
    st = "legV" if vert else "leg"
    a, b, c, d, e = legendes
    return r"""\begin{tikzpicture}[x=1cm,y=1cm]
\filldraw[pcAppareil,rounded corners=1.6mm] (-1.15,-0.1) rectangle (1.15,0.85);
\filldraw[fill=white,draw=otInk!70,line width=0.5pt] (0.72,0.18) circle (0.13);
\fill[pcEau] (-0.72,0.9) arc[start angle=180,end angle=360,radius=0.72] -- cycle;
\draw[pcVerre] (-0.26,2.0) -- (-0.26,1.52) (-0.72,0.9) arc[start angle=180,end angle=360,radius=0.72] (0.26,2.0) -- (0.26,1.52);
\draw[pcVerre] (-0.72,0.9) .. controls (-0.5,1.35) .. (-0.26,1.52) (0.72,0.9) .. controls (0.5,1.35) .. (0.26,1.52);
\filldraw[fill=otInk!65,draw=otInk!80,line width=0.3pt,rounded corners=0.5mm] (-0.22,0.27) rectangle (0.22,0.36);
\filldraw[fill=white,draw=otNavy,line width=0.8pt] (-0.34,2.0) rectangle (0.34,4.6);
\draw[pcVerre] (-0.16,2.0) -- (-0.16,4.6) (0.16,2.0) -- (0.16,4.6);
\fill[pcEau] (-0.34,2.0) rectangle (-0.16,4.6) (0.16,2.0) rectangle (0.34,4.6);
\draw[pcFil] (0.34,2.35) -- (0.95,2.35);
\draw[pcFil] (-0.34,4.25) -- (-0.95,4.25);
\draw[fleche,otNavy] (1.55,2.35) -- (1.05,2.35);
\draw[fleche,otNavy] (-1.05,4.25) -- (-1.55,4.25);
""" + f"""\\node[{st},anchor=west] at (1.6,2.35) {{{c}}};
\\node[{st},anchor=east] at (-1.6,4.25) {{{d}}};
\\draw[repere] (0.34,3.6) -- (1.6,3.8); \\node[{st},anchor=west] at (1.65,3.8) {{{b}}};
\\draw[repere] (0.66,1.1) -- (1.6,1.35); \\node[{st},anchor=west] at (1.65,1.35) {{{a}}};
\\draw[repere] (1.15,0.4) -- (1.6,0.45); \\node[{st},anchor=west] at (1.65,0.45) {{{e}}};
\\end{{tikzpicture}}"""


FIGURES["c_reflux"] = reflux([r"ballon : réactifs\\et catalyseur", r"réfrigérant\\à eau", r"entrée\\d’eau froide",
                              r"sortie\\d’eau", "chauffe-ballon"])
FIGURES["ex2_reflux"] = reflux(["A", "B", "C", "D", "E"])
FIGURES["ex2_reflux_cor"] = reflux([r"A : ballon", r"B : réfrigérant", r"C : entrée\\d’eau froide",
                                    r"D : sortie\\d’eau", "E : chauffe-ballon"], vert=True)


# ====================================================================== chaînes de boîtes
def chaine(etapes, fleches, vert_idx=(), ecart=1.0, largeur="6.2cm"):
    """etapes : textes des boîtes (de haut en bas) ; fleches : textes à droite des flèches.
    Chaque boîte est placée SOUS la précédente (écart fixe), quelle que soit sa hauteur."""
    s = "\\begin{tikzpicture}\n"
    for k, t in enumerate(etapes):
        st = "boiteV" if k in vert_idx else "boite"
        pos = "at (0,0)" if k == 0 else f"[anchor=north] at ($(b{k - 1}.south)+(0,-{ecart})$)"
        s += f"\\node[{st},text width={largeur}] (b{k}) {pos} {{\\hyphenpenalty=10000 {t}}};\n"
    for k, t in enumerate(fleches):
        s += f"\\draw[fleche,otNavy] (b{k}.south) -- (b{k + 1}.north);\n"
        if t:
            s += (f"\\node[legN,anchor=west] at ($(b{k}.south)!0.5!(b{k + 1}.north)+(0.15,0)$) "
                  f"{{{t}}};\n")
    return s + "\\end{tikzpicture}"


# ====================================================================== cours : les étapes d'une synthèse
FIGURES["c_etapes_synthese"] = chaine(
    [r"\textbf{1. Transformation}\\réactifs, catalyseur, chauffage à reflux, agitation",
     r"\textbf{2. Séparation}\\filtration sous vide (Büchner), extraction (ampoule à décanter)",
     r"\textbf{3. Purification}\\recristallisation, distillation, lavages",
     r"\textbf{4. Identification et pureté}\\température de fusion (banc Kofler), CCM, spectroscopie IR"],
    ["mélange réactionnel", "produit brut", "produit purifié"], ecart=0.8, largeur="6.0cm")

# ====================================================================== cours : montage de Dean-Stark
FIGURES["c_dean_stark"] = r"""\begin{tikzpicture}[x=1cm,y=1cm]
\filldraw[pcAppareil,rounded corners=1.6mm] (-1.15,-0.1) rectangle (1.15,0.85);
\fill[otOrange!18] (-0.72,0.9) arc[start angle=180,end angle=360,radius=0.72] -- cycle;
\draw[pcVerre] (-0.72,0.9) arc[start angle=180,end angle=360,radius=0.72];
\draw[pcVerre] (-0.72,0.9) .. controls (-0.5,1.35) .. (-0.16,1.52) (0.72,0.9) .. controls (0.5,1.35) .. (0.16,1.52);
\draw[pcVerre] (-0.16,1.52) -- (-0.16,3.35) -- (1.5,3.35);
\draw[pcVerre] (0.16,1.52) -- (0.16,3.05) -- (1.2,3.05);
% piège gradué
\fill[otNavy!28] (1.2,1.05) rectangle (1.5,1.95);
\fill[otOrange!14] (1.2,1.95) rectangle (1.5,3.05);
\draw[pcVerre] (1.2,3.05) -- (1.2,1.05) -- (1.5,1.05) -- (1.5,3.35);
\foreach \y in {1.25,1.45,...,2.85}{\draw[otNavy!60,line width=0.4pt] (1.5,\y) -- (1.4,\y);}
\draw[pcVerre] (1.35,1.05) -- (1.35,0.8);
\filldraw[fill=otInk!60,draw=otInk!80,line width=0.4pt] (1.22,0.83) rectangle (1.48,0.93);
% réfrigérant au-dessus du piège
\filldraw[fill=white,draw=otNavy,line width=0.8pt] (1.03,3.6) rectangle (1.67,5.4);
\fill[pcEau] (1.03,3.6) rectangle (1.2,5.4) (1.5,3.6) rectangle (1.67,5.4);
\draw[pcVerre] (1.2,3.35) -- (1.2,5.7) (1.5,3.35) -- (1.5,5.7);
\draw[pcFil] (1.67,3.85) -- (2.15,3.85);
\draw[pcFil] (1.67,5.15) -- (2.15,5.15);
\draw[fleche,otNavy] (2.65,3.85) -- (2.2,3.85);
\draw[fleche,otNavy] (2.2,5.15) -- (2.65,5.15);
\node[leg,anchor=west] at (2.7,3.85) {eau froide};
\node[leg,anchor=west] at (2.7,5.15) {sortie d’eau};
\draw[repere] (1.67,4.5) -- (2.2,4.5); \node[leg,anchor=west] at (2.25,4.5) {réfrigérant};
\draw[repere] (1.5,1.5) -- (2.2,1.5); \node[leg,anchor=west,text=otNavy] at (2.25,1.5) {eau piégée,\\plus dense};
\draw[repere] (1.5,2.5) -- (2.2,2.5); \node[leg,anchor=west] at (2.25,2.5) {cyclohexane\\qui reflue};
\draw[repere] (-0.66,1.1) -- (-1.3,1.45); \node[leg,anchor=east] at (-1.35,1.45) {acide, alcool,\\cyclohexane,\\catalyseur};
\node[leg,anchor=north] at (0,-0.15) {chauffe-ballon};
\end{tikzpicture}"""

# ====================================================================== cours et exercice 4 : rendement et excès d'alcool (K = 4)
import math as _m


def _rdt(r, K=4.0):
    a, b, c = K - 1, -K * (1 + r), K * r
    return (-b - _m.sqrt(b * b - 4 * a * c)) / (2 * a)


_pts_ex = " ".join(f"({r:.3f},{100 * _rdt(r):.3f})" for r in [1 + 5 * i / 100 for i in range(101)])
FIGURES["c_exces"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, grid=both, width=6.2cm, height=5.0cm, xmin=0.8, xmax=6.3, ymin=60, ymax=104,
  axis lines=left, x label style={at={(rel axis cs:1,0)},anchor=west}, y label style={at={(rel axis cs:0,1)},anchor=south},
  xtick={1,2,...,6}, ytick={60,70,...,100},
  xlabel={$\dfrac{n(\text{alcool})}{n(\text{acide})}$}, ylabel={rendement (\%)}, clip=false]
\draw[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt] (axis cs:0.8,100) -- (axis cs:6.3,100);
""" + f"\\addplot[otNavy,line width=1.3pt,smooth] coordinates {{{_pts_ex}}};\n" + r"""\addplot[only marks, mark=*, mark size=2.2pt, otGreenDark] coordinates {(1,66.67) (3,90.28)};
\node[legV,anchor=west] at (axis cs:1.12,65.5) {$67~\%$ (mélange équimolaire)};
\node[legV,anchor=north west] at (axis cs:3.05,89.5) {$90~\%$ (alcool triplé)};
\node[legG,anchor=south] at (axis cs:4.8,100.3) {jamais $100~\%$};
\end{axis}
\end{tikzpicture}"""

# ====================================================================== exercice 5 : contrôle par CCM (corrigé)
FIGURES["ex5_ccm_cor"] = r"""\begin{tikzpicture}[x=1cm,y=1cm]
\filldraw[fill=otRule!25,draw=otInk!70,line width=0.7pt] (0,0) rectangle (3.0,4.2);
\draw[otMuted,line width=0.6pt,dash pattern=on 2pt off 2pt] (0.15,0.6) -- (2.85,0.6);
\draw[otNavy,line width=0.6pt,dash pattern=on 3pt off 2pt] (0.15,3.75) -- (2.85,3.75);
\foreach \x in {0.7,1.5,2.3}{\fill[otMuted] (\x,0.6) circle (1.4pt);}
\fill[otGreenDark] (0.7,2.6) ellipse (0.16 and 0.11);
\fill[otOrange!80!black] (1.5,1.65) ellipse (0.16 and 0.11);
\fill[otNavy] (2.3,2.6) ellipse (0.16 and 0.11);
\node[legV,anchor=north] at (0.7,-0.05) {P};
\node[leg,anchor=north,text=otOrange!80!black] at (1.5,-0.05) {AS};
\node[legN,anchor=north] at (2.3,-0.05) {A};
\draw[repere] (3.0,3.75) -- (3.35,3.75); \node[leg,anchor=west] at (3.4,3.75) {front de l’éluant};
\draw[repere] (3.0,0.6) -- (3.35,0.6); \node[leg,anchor=west] at (3.4,0.6) {ligne de dépôt};
\node[legV,anchor=west,align=left] at (3.4,2.25) {P : une seule tache,\\à la hauteur de A ;\\rien à la hauteur de AS :\\produit pur};
\node[legG,anchor=north,align=center] at (1.5,-0.55) {P : produit ; AS : acide salicylique ;\\A : aspirine pure};
\end{tikzpicture}"""

# ====================================================================== exercice 11 : déchets des deux procédés (corrigé)
FIGURES["ex11_dechets_cor"] = r"""\begin{tikzpicture}[x=3.2cm,y=1cm]
\draw[otMuted,line width=0.6pt] (0,0.45) -- (0,2.45);
\fill[otOrange!45] (0,1.6) rectangle (1.5,2.15); \node[leg,anchor=east] at (-0.03,1.875) {Boots};
\node[leg,anchor=west,text=otOrange!80!black] at (1.53,1.875) {$1{,}5$ kg};
\fill[otGreen!45] (0,0.65) rectangle (0.30,1.2); \node[leg,anchor=east] at (-0.03,0.925) {BHC};
\node[legV,anchor=west] at (0.33,0.925) {$0{,}30$ kg : cinq fois moins};
\node[legG,anchor=north] at (0.85,0.35) {déchets formés par kilogramme d’ibuprofène};
\end{tikzpicture}"""

FIGURES["c_protection"] = chaine(
    [r"molécule avec deux groupes : $X$ et $Y$\\(on veut modifier $Y$ seulement)",
     r"$X$ protégé, $Y$ libre",
     r"$X$ protégé, $Y$ modifié",
     r"$X$ retrouvé, $Y$ modifié"],
    ["protection de $X$", "réaction sur $Y$", "déprotection de $X$"], vert_idx=(3,))

FIGURES["ex9_sequence"] = chaine(
    [r"glycine et alanine",
     r"Boc-Gly (amine protégée)\\et Ala-OMe (carboxyle protégé)",
     r"Boc-Gly-Ala-OMe",
     r"Gly-Ala-OMe",
     r"Gly-Ala"],
    ["2 protections (R2, R3)", "couplage (R1)", "déprotection de l’amine", "déprotection du carboxyle"],
    vert_idx=(4,)).replace("\\node[legN", "\\node[legV").replace("fleche,otNavy", "fleche,otGreenDark")


def procedes():
    s = "\\begin{tikzpicture}\n"
    for col, (nom, n, ea, x) in enumerate((("procédé Boots (1960)", 6, "40", 0), ("procédé BHC (1990)", 3, "77", 4.4))):
        s += f"\\node[leg,font=\\otMedium\\fontsize{{9.5}}{{11.5}}\\selectfont] at ({x},0.6) {{{nom}}};\n"
        s += f"\\node[boite,text width=2.2cm] (p{col}0) at ({x},-0.2) {{réactifs}};\n"
        for k in range(1, n + 1):
            y = -0.2 - k * 0.95
            s += f"\\node[boite,fill=white,text width=2.2cm,inner sep=2.5pt] (p{col}{k}) at ({x},{y:.2f}) {{étape {k}}};\n"
            s += f"\\draw[fleche,otNavy] (p{col}{k - 1}.south) -- (p{col}{k}.north);\n"
        y = -0.2 - (n + 1) * 0.95
        s += f"\\node[boiteV,text width=2.2cm] (p{col}f) at ({x},{y:.2f}) {{ibuprofène}};\n"
        s += f"\\draw[fleche,otNavy] (p{col}{n}.south) -- (p{col}f.north);\n"
        s += f"\\node[legN,anchor=north] at ({x},{y - 0.45:.2f}) {{économie d’atomes : {ea}~\\%}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["ex11_procedes"] = procedes()


# ====================================================================== réactions en chemfig
def reaction_verticale(lignes, vert=False):
    """lignes : liste de (code chemfig ou None, légende, texte de flèche) empilées verticalement."""
    s = ""
    for k, (code, _, _) in enumerate(lignes):
        s += f"\\newsavebox{{\\mol{chr(65 + k)}}}\\sbox{{\\mol{chr(65 + k)}}}{{\\chemfig{{{code}}}}}\n"
    st = "legV" if vert else "leg"
    s += "\\begin{tikzpicture}\n\\matrix[row sep=3mm]{\n"
    for k, (code, leg, fl) in enumerate(lignes):
        s += (f"\\node[inner sep=1pt]{{\\begin{{tabular}}{{@{{}}c@{{}}}}\\usebox{{\\mol{chr(65 + k)}}}"
              f"\\\\\\noalign{{\\vskip 5pt}}{{\\otRegular\\fontsize{{9.5}}{{11.5}}\\selectfont "
              f"{'\\color{otGreenDark}' if vert else ''}{leg}}}\\end{{tabular}}}}; \\\\\n")
        if fl:
            s += (f"\\node[inner sep=1pt]{{\\tikz{{\\draw[fleche,{'otGreenDark' if vert else 'otNavy'}] (0,0) -- (0,-0.8);"
                  f"\\node[{st},anchor=west] at (0.15,-0.4) {{{fl}}};}}}}; \\\\\n")
    return s + "};\n\\end{tikzpicture}"


FIGURES["ex10_reaction"] = reaction_verticale([
    ("HO-*6(-=-(-NH_2)=-=)", r"4-aminophénol \quad + \quad anhydride éthanoïque", "80 °C, dans l’eau"),
    ("HO-*6(-=-(-N(-[:90]H)-(=[:-90]O)-)=-=)", r"paracétamol \quad + \quad acide éthanoïque", ""),
])

# ====================================================================== rendement global selon le nombre d'étapes
def _pts(r, n_max=10):
    return " ".join(f"({n},{100 * r ** n:.2f})" for n in range(0, n_max + 1))


AXE_REND = (r"\begin{axis}[otWeb, grid=both, minor grid style={otRule!45,line width=0.25pt}, "
            r"yticklabel style={anchor=east,xshift=-1.5pt}, width=6.6cm, height=5.0cm, "
            r"xmin=0, xmax=10.5, ymin=0, ymax=105, xtick={0,2,...,10}, ytick={0,20,...,100}, "
            r"minor x tick num=1, xlabel={nombre d’étapes}, ylabel={rendement global (\%)}]")
FIGURES["c_etapes"] = ("\\begin{tikzpicture}\n" + AXE_REND + "\n"
    + f"\\addplot[otGreenDark,line width=1.2pt,mark=*,mark size=1.3pt] coordinates {{{_pts(0.95)}}};\n"
    + f"\\addplot[otNavy,line width=1.2pt,mark=*,mark size=1.3pt] coordinates {{{_pts(0.90)}}};\n"
    + f"\\addplot[otOrange!85!black,line width=1.2pt,mark=*,mark size=1.3pt] coordinates {{{_pts(0.80)}}};\n"
    + r"\node[legV,anchor=west] at (axis cs:6.3,82) {$95\ \%$ par étape};" "\n"
    + r"\node[legN,anchor=west] at (axis cs:7.3,57) {$90\ \%$};" "\n"
    + r"\node[legN,anchor=west,text=otOrange!85!black] at (axis cs:4.4,19) {$80\ \%$};" "\n"
    + "\\end{axis}\n\\end{tikzpicture}")

FIGURES["ex8_rendement_cor"] = ("\\begin{tikzpicture}\n"
    + AXE_REND.replace("xmin=0, xmax=10.5", "xmin=0.3, xmax=8.7").replace("xtick={0,2,...,10}", "xtick={1,2,...,8}")
      .replace("minor x tick num=1,", "") + "\n"
    + "\\addplot[ybar,bar width=7pt,fill=otNavy!35,draw=otNavy] coordinates {"
    + " ".join(f"({n},{100 * 0.9 ** n:.2f})" for n in range(1, 7)) + "};\n"
    + "\\addplot[ybar,bar width=7pt,fill=otOrange!35,draw=otOrange!85!black] coordinates {"
    + " ".join(f"({n},{100 * 0.9 ** n:.2f})" for n in range(7, 9)) + "};\n"
    + r"\draw[otGreenDark,line width=0.9pt,dash pattern=on 3pt off 2pt] (axis cs:0.3,50) -- (axis cs:8.7,50);" "\n"
    + r"\node[legV,anchor=south east] at (axis cs:8.6,51) {seuil de $50\ \%$};" "\n"
    + "\\end{axis}\n\\end{tikzpicture}")

FIGURES["ex12_cor"] = reaction_verticale([
    ("=[:30]-[:-30]", "propène", r"R1 : addition d’eau"),
    ("-[:30](-[:90]OH)-[:-30]", "propan-2-ol", r"R2 : oxydation"),
    ("-[:30](=[:90]O)-[:-30]", "propanone", ""),
], vert=True)
