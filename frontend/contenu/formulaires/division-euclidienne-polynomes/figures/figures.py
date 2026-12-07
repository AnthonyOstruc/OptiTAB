# -*- coding: utf-8 -*-
"""Figures originales du formulaire « Division euclidienne de polynômes ».

Les calculs affichés sont recalculés par ../verifier.py (sympy)."""

# 1. Les quatre polynômes et les deux conditions.
VOCABULAIRE = r"""
\begin{tikzpicture}[every node/.style={inner sep=1pt}]
  \node[text=otNavy,font=\LARGE] at (0,1.4) {$A$};
  \node[font=\LARGE] at (.8,1.4) {$=$};
  \node[text=otNavy,font=\LARGE] at (1.6,1.4) {$B$};
  \node[font=\LARGE] at (2.3,1.4) {$\times$};
  \node[text=otGreenDark,font=\LARGE] at (3,1.4) {$Q$};
  \node[font=\LARGE] at (3.7,1.4) {$+$};
  \node[text=otOrange!70!black,font=\LARGE] at (4.4,1.4) {$R$};
  \foreach \x in {0,1.6,3,4.4} {\draw[otMuted,line width=.6pt,-{Stealth[length=1.6mm]}] (\x,1.02) -- (\x,.62);}
  \node[font=\small,anchor=base] at (0,.25) {dividende};
  \node[font=\small,anchor=base] at (1.6,.25) {diviseur};
  \node[font=\small,anchor=base] at (3,.25) {quotient};
  \node[font=\small,anchor=base] at (4.4,.25) {reste};
  \node[text=otMuted,font=\small] at (1.6,-.05) {$B \neq 0$};
  \node[text=otGreenDark] at (2.2,-.75) {$\deg R < \deg B$};
\end{tikzpicture}"""

# 2. Division posée réelle : (2X^4 + 3X^3 - X^2 + 4X - 5) par (X^2 + X - 2).
#    On écrit sous chaque ligne l'OPPOSÉ du produit, puis on additionne.
POSEE_REELLE = r"""
\begin{tikzpicture}[every node/.style={inner sep=1pt,anchor=base east}]
  % colonnes : bord droit des termes en X^4, X^3, X^2, X, 1
  \def\cq{.75}\def\ct{1.85}\def\cd{2.95}\def\cu{3.95}\def\cz{4.75}
  % dividende
  \node[text=otNavy] at (\cq,0) {$2X^4$};
  \node[text=otNavy] at (\ct,0) {$+3X^3$};
  \node[text=otNavy] at (\cd,0) {$-X^2$};
  \node[text=otNavy] at (\cu,0) {$+4X$};
  \node[text=otNavy] at (\cz,0) {$-5$};
  % étape 1 : 2X^2 (X^2 + X - 2) = 2X^4 + 2X^3 - 4X^2
  \node[text=otMuted] at (\cq,-.62) {$-2X^4$};
  \node[text=otMuted] at (\ct,-.62) {$-2X^3$};
  \node[text=otMuted] at (\cd,-.62) {$+4X^2$};
  \draw[otInk,line width=.5pt] (-.05,-.86) -- (3.0,-.86);
  \node at (\ct,-1.36) {$X^3$};
  \node at (\cd,-1.36) {$+3X^2$};
  \node at (\cu,-1.36) {$+4X$};
  \node at (\cz,-1.36) {$-5$};
  % étape 2 : X (X^2 + X - 2) = X^3 + X^2 - 2X
  \node[text=otMuted] at (\ct,-1.98) {$-X^3$};
  \node[text=otMuted] at (\cd,-1.98) {$-X^2$};
  \node[text=otMuted] at (\cu,-1.98) {$+2X$};
  \draw[otInk,line width=.5pt] (1.0,-2.22) -- (4.0,-2.22);
  \node at (\cd,-2.72) {$2X^2$};
  \node at (\cu,-2.72) {$+6X$};
  \node at (\cz,-2.72) {$-5$};
  % étape 3 : 2 (X^2 + X - 2) = 2X^2 + 2X - 4
  \node[text=otMuted] at (\cd,-3.34) {$-2X^2$};
  \node[text=otMuted] at (\cu,-3.34) {$-2X$};
  \node[text=otMuted] at (\cz,-3.34) {$+4$};
  \draw[otInk,line width=.5pt] (2.1,-3.58) -- (4.8,-3.58);
  \node[text=otOrange!70!black] at (\cu,-4.08) {$4X$};
  \node[text=otOrange!70!black] at (\cz,-4.08) {$-1$};
  % potence : diviseur en haut, quotient dessous
  \draw[otNavy,line width=.8pt] (5.05,.5) -- (5.05,-4.3);
  \draw[otNavy,line width=.8pt] (5.05,-.24) -- (7.55,-.24);
  \node[text=otNavy,anchor=base west] at (5.25,0) {$X^2+X-2$};
  \node[text=otGreenDark,anchor=base west] at (5.25,-.8) {$2X^2+X+2$};
  \node[text=otMuted,anchor=base west,font=\small] at (5.25,-4.08) {reste};
\end{tikzpicture}"""

# 3. Division posée à coefficients complexes : (X^3 + 2iX^2 - X + 3) par (X^2 + iX + 1).
POSEE_COMPLEXE = r"""
\begin{tikzpicture}[every node/.style={inner sep=1pt,anchor=base east}]
  \def\ct{.6}\def\cd{1.75}\def\cu{2.75}\def\cz{3.95}
  \node[text=otNavy] at (\ct,0) {$X^3$};
  \node[text=otNavy] at (\cd,0) {$+2\mathrm{i}X^2$};
  \node[text=otNavy] at (\cu,0) {$-X$};
  \node[text=otNavy] at (\cz,0) {$+3$};
  % étape 1 : X (X^2 + iX + 1) = X^3 + iX^2 + X
  \node[text=otMuted] at (\ct,-.62) {$-X^3$};
  \node[text=otMuted] at (\cd,-.62) {$-\mathrm{i}X^2$};
  \node[text=otMuted] at (\cu,-.62) {$-X$};
  \draw[otInk,line width=.5pt] (-.15,-.86) -- (2.8,-.86);
  \node at (\cd,-1.36) {$\mathrm{i}X^2$};
  \node at (\cu,-1.36) {$-2X$};
  \node at (\cz,-1.36) {$+3$};
  % étape 2 : i (X^2 + iX + 1) = iX^2 - X + i
  \node[text=otMuted] at (\cd,-1.98) {$-\mathrm{i}X^2$};
  \node[text=otMuted] at (\cu,-1.98) {$+X$};
  \node[text=otMuted] at (\cz,-1.98) {$-\mathrm{i}$};
  \draw[otInk,line width=.5pt] (.95,-2.22) -- (4.0,-2.22);
  \node[text=otOrange!70!black] at (\cu,-2.72) {$-X$};
  \node[text=otOrange!70!black] at (\cz,-2.72) {$+3-\mathrm{i}$};
  % potence
  \draw[otNavy,line width=.8pt] (4.25,.5) -- (4.25,-2.95);
  \draw[otNavy,line width=.8pt] (4.25,-.24) -- (6.6,-.24);
  \node[text=otNavy,anchor=base west] at (4.45,0) {$X^2+\mathrm{i}X+1$};
  \node[text=otGreenDark,anchor=base west] at (4.45,-.8) {$X+\mathrm{i}$};
  \node[text=otMuted,anchor=base west,font=\small] at (4.45,-2.72) {reste};
\end{tikzpicture}"""

# 4. Schéma de Horner : P(z) = z^3 - 3z^2 + 4z - 2 divisé par z - 1.
HORNER = r"""
\begin{tikzpicture}[every node/.style={inner sep=1pt}]
  \foreach \x/\t in {1.2/z^3,2.4/z^2,3.6/z,4.8/1} {\node[text=otMuted,font=\small] at (\x,.72) {$\t$};}
  \foreach \x/\t in {1.2/1,2.4/-3,3.6/4,4.8/-2} {\node[text=otNavy] at (\x,0) {$\t$};}
  \node[text=otOrange!70!black] at (.25,-.72) {$1$};
  \foreach \x/\t in {2.4/1,3.6/-2,4.8/2} {\node[text=otMuted] at (\x,-.72) {$\t$};}
  \draw[otInk,line width=.6pt] (.6,.38) -- (.6,-1.9);
  \draw[otInk,line width=.6pt] (.6,-1.1) -- (5.35,-1.1);
  \foreach \x/\t in {1.2/1,2.4/-2,3.6/2} {\node[text=otGreenDark] at (\x,-1.5) {$\t$};}
  \node[text=otOrange!70!black] at (4.8,-1.5) {$0$};
  \draw[otOrange!70!black,line width=.6pt] (4.8,-1.5) circle (.27);
  \foreach \x in {1.2,2.4,3.6} {\draw[otGreenDark,line width=.6pt,-{Stealth[length=1.5mm]}] (\x+.25,-1.3) -- (\x+.92,-.9);}
  \node[text=otGreenDark] at (2.4,-2.35) {$Q(z) = z^2 - 2z + 2$};
  \node[text=otOrange!70!black] at (2.4,-2.95) {reste : $P(1) = 0$};
\end{tikzpicture}"""

# 5. Les trois racines de z^3 - 3z^2 + 4z - 2 dans le plan complexe.
RACINES = r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=5.6cm, height=6.4cm, axis equal image,
  xmin=-.7, xmax=2.3, ymin=-1.6, ymax=1.6,
  xtick={2}, ytick={-1,1}, grid=none, xlabel={$\mathrm{Re}$}, ylabel={$\mathrm{Im}$}]
  \draw[guide] (axis cs:1,1) -- (axis cs:1,-1);
  \fill[otNavy] (axis cs:1,0) circle (2.4pt);
  \fill[otGreenDark] (axis cs:1,1) circle (2.4pt);
  \fill[otGreenDark] (axis cs:1,-1) circle (2.4pt);
  \node[text=otNavy,anchor=south west,inner sep=1pt] at (axis cs:1.12,.1) {$z_1 = 1$};
  \node[text=otGreenDark,anchor=west,inner sep=1pt] at (axis cs:1.14,1) {$z_2 = 1+\mathrm{i}$};
  \node[text=otGreenDark,anchor=west,inner sep=1pt] at (axis cs:1.14,-1) {$z_3 = 1-\mathrm{i}$};
\end{axis}
\end{tikzpicture}"""

# 6. Reste de X^4 par (X - 1)(X - 2) : la droite y = 15x - 14 coupe y = x^4 en x = 1 et x = 2.
RESTE_GRAPHIQUE = r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=6.6cm, height=6.4cm,
  xmin=-1.3, xmax=2.6, ymin=-7, ymax=31, name=repere,
  xtick={-1,1,2}, ytick={10,20}]
  \addplot[courbe, domain=-1.3:2.34] {x^4};
  \addplot[courbe2, domain=.5:2.45] {15*x-14};
  \guidev{1}{1}
  \guidev{2}{16}
  \fill[otOrange!80!black] (axis cs:1,1) circle (2.3pt);
  \fill[otOrange!80!black] (axis cs:2,16) circle (2.3pt);
  \node[anchor=south east,inner sep=1pt] at (axis cs:.9,1.6) {$(1\,;1)$};
  \node[anchor=south east,inner sep=1pt] at (axis cs:1.9,17) {$(2\,;16)$};
\end{axis}
  \draw[courbe] ($(repere.south west)+(.1,-.75)$) -- ++(.6,0) node[right=2pt,text=otNavy,inner sep=1pt] {$y = x^4$};
  \draw[courbe2] ($(repere.south west)+(2.55,-.75)$) -- ++(.6,0) node[right=2pt,text=otGreenDark,inner sep=1pt] {$y = 15x - 14$};
\end{tikzpicture}"""

FIGURES = {
    'vocabulaire': VOCABULAIRE,
    'division_posee': POSEE_REELLE,
    'division_posee_complexe': POSEE_COMPLEXE,
    'horner': HORNER,
    'racines_plan_complexe': RACINES,
    'reste_graphique': RESTE_GRAPHIQUE,
}
