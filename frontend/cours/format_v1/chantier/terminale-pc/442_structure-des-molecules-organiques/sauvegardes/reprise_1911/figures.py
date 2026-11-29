# -*- coding: utf-8 -*-
"""Figures de la notion « Structure des molécules organiques » (Terminale, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Formules topologiques en chemfig (sans \\chemmove, qui demanderait deux compilations), rangées en
grille par `grille` (molécule au-dessus, légende en dessous). Groupes caractéristiques des corrigés
en vert : atomes avec \\G{…}, liaisons avec l'option VB.
"""

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\usepackage{chemfig}
\newcommand{\cm}[1]{\ensuremath{\ce{#1}}}
\setchemfig{atom sep=2.35em,bond offset=1.6pt,double bond sep=2.8pt,
  bond style={line width=0.9pt,otInk},atom style={text=otInk,font=\fontsize{11.5}{13}\selectfont}}
\newcommand{\G}[1]{\textcolor{otGreenDark}{#1}}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legG/.style={leg,text=otMuted},
  lettre/.style={font=\otMedium\fontsize{10.5}{12}\selectfont,text=otNavy,inner sep=1pt},
}
"""

FIGURES = {}
VB = ",,,,draw=otGreenDark,line width=1.1pt"   # liaison verte (groupe caractéristique)


def cf(code):
    return "\\chemfig{" + code + "}"


def grille(items, cols=2, dx=None, dy=None, vert=False, col_sep="7mm", row_sep="6mm"):
    """items : liste de (code chemfig, légende). Matrice TikZ : chaque cellule empile la molécule et sa
    légende ; les hauteurs de rangées sont calculées par TikZ (aucun chevauchement possible)."""
    couleur = r"\color{otGreenDark}" if vert else ""
    # Chaque molécule est composée dans une boîte AVANT le dessin : une formule chemfig placée
    # directement dans une cellule de \matrix hérite des réglages de la matrice et sa boîte est fausse.
    s = ""
    for k, (code, _) in enumerate(items):
        nom = "\\mol" + chr(65 + k)
        s += f"\\newsavebox{{{nom}}}\\sbox{{{nom}}}{{{cf(code)}}}\n"
    s += "\\begin{tikzpicture}\n" + f"\\matrix[column sep={col_sep},row sep={row_sep}]{{\n"
    for k, (code, leg) in enumerate(items):
        cell = "\\node[inner sep=1pt]{\\begin{tabular}{@{}c@{}}\\usebox{\\mol" + chr(65 + k) + "}"
        if leg:
            # \noalign{\vskip} : l'espace de \\[…] serait absorbé quand la molécule descend sous sa ligne
            cell += (r"\\\noalign{\vskip 6pt}{" + couleur + "\\otRegular\\fontsize{9.5}{11.5}\\selectfont "
                     + "\\begin{tabular}{@{}c@{}}" + leg + "\\end{tabular}}")
        cell += "\\end{tabular}};"
        fin = k % cols == cols - 1 or k == len(items) - 1
        s += cell + (" \\\\\n" if fin else " &\n")
    return s + "};\n\\end{tikzpicture}"


# ====================================================================== cours : lire une formule topologique
FIGURES["c_topologique"] = r"""\begin{tikzpicture}
\draw[otInk,line width=0.9pt,line join=round] (0,0) -- (0.85,0.5) -- (1.7,0) -- (2.55,0.5) -- (3.3,0.08);
\node[font=\fontsize{11}{12}\selectfont,text=otInk,anchor=west,inner sep=1pt] at (3.28,0.0) {OH};
\foreach \x/\y in {0/0,0.85/0.5,1.7/0,2.55/0.5}{\fill[otNavy] (\x,\y) circle (1.6pt);}
\node[legG,anchor=north] at (0,-0.12) {\cm{CH3}};
\node[legG,anchor=south] at (0.85,0.62) {\cm{CH2}};
\node[legG,anchor=north] at (1.7,-0.12) {\cm{CH2}};
\node[legG,anchor=south] at (2.55,0.62) {\cm{CH2}};
\node[leg,anchor=north] at (1.65,-0.75) {butan-1-ol : chaque point bleu\\est un atome de carbone ; en gris,\\les hydrogènes sous-entendus};
\end{tikzpicture}"""

FIGURES["c_squelettes"] = grille([
    ("-[:30]-[:-30]-[:30]-[:-30]-[:30]", r"saturé, linéaire\\(hexane)"),
    ("-[:30](-[:90])-[:-30]-[:30]-[:-30]", r"saturé, ramifié\\(2-méthylpentane)"),
    ("-[:30]=[:-30]-[:30]-[:-30]", r"insaturé\\(pent-2-ène)"),
    ("*6(------)", r"cyclique\\(cyclohexane)"),
])

FAMILLES = [
    ("-[:30]-[:-30]-[:30" + VB + r"]\G{OH}", r"alcool\\propan-1-ol"),
    ("-[:30]-[:-30]=[:30" + VB + r"]\G{O}", r"aldéhyde\\propanal"),
    ("-[:30](=[:90" + VB + r"]\G{O})-[:-30]", r"cétone\\propanone"),
    ("-[:30]-[:-30](=[:-90" + VB + r"]\G{O})-[:30" + VB + r"]\G{OH}", r"acide carboxylique\\acide propanoïque"),
    ("-[:30](=[:90" + VB + r"]\G{O})-[:-30" + VB + r"]\G{O}-[:30]", r"\textbf{ester}\\éthanoate de méthyle"),
    ("-[:30]-[:-30]-[:30" + VB + r"]\G{NH_2}", r"\textbf{amine}\\propan-1-amine"),
    ("-[:30]-[:-30](=[:-90" + VB + r"]\G{O})-[:30" + VB + r"]\G{NH_2}", r"\textbf{amide}\\propanamide"),
    ("-[:30]-[:-30]-[:30" + VB + r"]\G{Cl}", r"\textbf{halogénoalcane}\\1-chloropropane"),
]
FIGURES["c_familles"] = grille(FAMILLES, dy=2.75)

FIGURES["c_isomeres"] = grille([
    ("-[:30]-[:-30]-[:30]-[:-30]OH", "butan-1-ol"),
    ("-[:30]-[:-30](-[:-90]OH)-[:30]", "butan-2-ol"),
    ("-[:30](-[:90])-[:-30]-[:30]OH", "2-méthylpropan-1-ol"),
    ("-[:30](-[:90])(-[:-90]OH)-[:-30]", "2-méthylpropan-2-ol"),
    ("-[:30]-[:-30]O-[:30]-[:-30]", r"éthoxyéthane\\(pas un alcool)"),
], dy=2.7)

# ====================================================================== cours : les isomères de C4H8
FIGURES["c_c4h8"] = grille([
    ("=[:30]-[:-30]-[:30]", "but-1-ène"),
    ("-[:30]=[:-30]-[:30]", "but-2-ène"),
    ("=[:30](-[:90])-[:-30]", "2-méthylpropène"),
    ("*4(----)", "cyclobutane"),
    ("-[:30]*3(---)", "méthylcyclopropane"),
], cols=3, col_sep="6mm")

# ====================================================================== exercice 1
FIGURES["ex1_topo"] = grille([
    ("HO-[:-30]-[:30]-[:-30](-[:-90])-[:30]", "A"),
    ("=[:30]-[:-30]-[:30]", "B"),
    ("*6(-----(-OH)-)", "C"),
], cols=3, col_sep="3mm")

# ====================================================================== exercice 2
EX2 = [
    ("-[:30](=[:90]O)-[:-30]O-[:30]-[:-30]", "A"),
    ("-[:30]-[:-30]-[:30]NH_2", "B"),
    ("-[:30](=[:90]O)-[:-30]N(-[:-90]H)-[:30]", "C"),
    ("-[:30](-[:90]Br)-[:-30]-[:30]", "D"),
    ("-[:30]-[:-30]-[:30](=[:90]O)-[:-30]OH", "E"),
]
FIGURES["ex2_molecules"] = grille(EX2, dy=2.5)
FIGURES["ex2_cor"] = grille([
    ("-[:30](=[:90" + VB + r"]\G{O})-[:-30" + VB + r"]\G{O}-[:30]-[:-30]", r"A : \textbf{ester}"),
    ("-[:30]-[:-30]-[:30" + VB + r"]\G{NH_2}", r"B : \textbf{amine}"),
    ("-[:30](=[:90" + VB + r"]\G{O})-[:-30" + VB + r"]\G{N}(-[:-90" + VB + r"]\G{H})-[:30]", r"C : \textbf{amide}"),
    ("-[:30](-[:90" + VB + r"]\G{Br})-[:-30]-[:30]", r"D : \textbf{halogénoalcane}"),
    ("-[:30]-[:-30]-[:30](=[:90" + VB + r"]\G{O})-[:-30" + VB + r"]\G{OH}", r"E : \textbf{acide carboxylique}"),
], vert=True)

# ====================================================================== exercice 3
FIGURES["ex3_noms"] = grille([
    ("-[:30](-[:90])-[:-30]-[:30]OH", "a"),
    ("-[:30]-[:-30](=[:-90]O)-[:30]-[:-30]", "b"),
    ("-[:30](-[:90]Cl)(-[:-30])-[:30]", "c"),
    ("-[:30]-[:-30](=[:-90]O)-[:30]O-[:-30]-[:30]", "d"),
], dy=2.4)
FIGURES["ex3_dessins_cor"] = grille([
    ("-[:30]-[:-30]-[:30](=[:90]O)-[:-30]NH_2", "butanamide"),
    ("=[:30]-[:-30]-[:30]-[:-30]", "pent-1-ène"),
    ("-[:30]-[:-30](=[:-90]O)-[:30]O-[:-30]", "propanoate de méthyle"),
], dy=2.4)

# ====================================================================== exercice 4
FIGURES["ex4_isomeres_cor"] = grille([
    ("-[:30]-[:-30]-[:30]-[:-30]", r"pentane\\36 °C"),
    ("-[:30](-[:90])-[:-30]-[:30]", r"2-méthylbutane\\28 °C"),
    ("-[:0](-[:90])(-[:-90])-[:0]", r"2,2-diméthyl-\\propane\\10 °C"),
], cols=3, col_sep="2mm")

# ====================================================================== exercice 5
FIGURES["ex5_isomeres_cor"] = grille([
    ("-[:30]-[:-30]-[:30](=[:90]O)-[:-30]OH", r"acide butanoïque"),
    ("-[:30](-[:90])-[:-30](=[:-90]O)-[:30]OH", r"acide 2-méthyl-\\propanoïque"),
    ("-[:30]-[:-30](=[:-90]O)-[:30]O-[:-30]", r"propanoate\\de méthyle"),
    ("-[:30](=[:90]O)-[:-30]O-[:30]-[:-30]", r"éthanoate d’éthyle"),
    ("O=[:-30]-[:30]O-[:-30]-[:30]-[:-30]", r"méthanoate de propyle"),
    ("O=[:-30]-[:30]O-[:-30](-[:-90])-[:30]", r"méthanoate de\\1-méthyléthyle"),
], dy=2.7)

# ====================================================================== exercice 6
FIGURES["ex6_banane"] = grille([("-[:30](=[:90]O)-[:-30]O-[:30]-[:-30]-[:30](-[:90])-[:-30]", "")], cols=1)
FIGURES["ex6_cor"] = grille([
    ("-[:30](=[:90]O)-[:-30]OH", r"acide éthanoïque"),
    ("HO-[:-30]-[:30]-[:-30](-[:-90])-[:30]", r"3-méthylbutan-1-ol"),
    ("-[:30]-[:-30]-[:30](=[:90]O)-[:-30]O-[:30]-[:-30]", r"butanoate d’éthyle"),
], cols=1, dy=2.6)

# ====================================================================== exercice 10 : paracétamol
PARA = r"HO-*6(-=-(-N(-[:90]H)-(=[:-90]O)-)=-=)"
FIGURES["ex10_paracetamol"] = grille([(PARA, "")], cols=1)
PARA_V = (r"\G{HO}-[" + VB.replace(",,,,", ":0,,,,") + r"]*6(-=-(-[" + VB.replace(",,,,", ":0,,,,")
          + r"]\G{N}(-[:90" + VB + r"]\G{H})-[" + VB.replace(",,,,", ":0,,,,") + r"](=[:-90" + VB
          + r"]\G{O})-)=-=)")
FIGURES["ex10_cor"] = grille([(PARA_V, r"à gauche : groupe hydroxyle\\à droite : groupe amide")], cols=1,
                             vert=True)

# ====================================================================== exercice 11 : PLA
FIGURES["ex11_lactique"] = grille([("-[:30](-[:90]OH)-[:-30](=[:-90]O)-[:30]OH", r"acide lactique")], cols=1)
FIGURES["ex11_isomere_cor"] = grille([("HO-[:30]-[:-30]-[:30](=[:90]O)-[:-30]OH",
                                       r"acide 3-hydroxypropanoïque")], cols=1, vert=True)
FIGURES["ex11_pla"] =grille([(
    r"\cdots-[:-30]O-[:30](-[:90])-[:-30](=[:-90]O)-[:30]O-[:-30](-[:-90])-[:30](=[:90]O)"
    r"-[:-30]O-[:30](-[:90])-[:-30](=[:-90]O)-[:30]\cdots", r"fragment d’une chaîne de PLA")], cols=1)

# ====================================================================== exercice 12 : halogénoalcanes
FIGURES["ex12_cor"] = grille([
    ("-[:30]-[:-30]-[:30]Cl", "1-chloropropane"),
    ("-[:30](-[:90]Cl)-[:-30]", "2-chloropropane"),
    ("-[:30](-[:90]Cl)-[:-30]Cl", "1,1-dichloroéthane"),
    ("Cl-[:-30]-[:30]-[:-30]Cl", "1,2-dichloroéthane"),
], dy=2.4)

