# -*- coding: utf-8 -*-
"""Figures originales du formulaire de division euclidienne."""

VOCABULAIRE = r"""
\begin{tikzpicture}
  \node[text=otNavy,font=\Large] at (0,1.3) {$47$};
  \node[font=\Large] at (.8,1.3) {$=$};
  \node[text=otNavy,font=\Large] at (1.6,1.3) {$6$};
  \node[font=\Large] at (2.3,1.3) {$\times$};
  \node[text=otGreenDark,font=\Large] at (3,1.3) {$7$};
  \node[font=\Large] at (3.7,1.3) {$+$};
  \node[text=otOrange!70!black,font=\Large] at (4.4,1.3) {$5$};
  \foreach \x in {0,1.6,3,4.4} {\draw[otMuted,-{Stealth[length=1.5mm]}] (\x,.92) -- (\x,.55);}
  \node[font=\small] at (0,.25) {dividende};
  \node[font=\small] at (1.6,.25) {diviseur};
  \node[font=\small] at (3,.25) {quotient};
  \node[font=\small] at (4.4,.25) {reste};
  \node[text=otGreenDark] at (2.2,-.55) {$0 \leqslant 5 < 6$};
\end{tikzpicture}"""

PARTAGE = r"""
\begin{tikzpicture}
  \foreach \g in {0,...,6} {
    \draw[otNavy,line width=.7pt,rounded corners=2pt] (\g*.85,0) rectangle ++(.67,1.05);
    \foreach \x in {0,1} {\foreach \y in {0,1,2} {
      \fill[otNavy] (\g*.85+.22+\x*.23,.24+\y*.27) circle (.055);
    }}
  }
  \draw[otOrange!80!black,line width=.7pt,rounded corners=2pt] (6.2,0) rectangle (7.2,1.05);
  \foreach \i/\x/\y in {1/6.48/.25,2/6.92/.25,3/6.48/.75,4/6.92/.75,5/6.7/.5} {\fill[otOrange!80!black] (\x,\y) circle (.065);}
  \node[text=otNavy,font=\small] at (2.9,-.35) {7 boîtes de 6 biscuits};
  \node[text=otOrange!70!black,font=\small] at (6.7,-.35) {5 restants};
  \node at (3.6,1.55) {$47 = 6 \times 7 + 5$};
\end{tikzpicture}"""

TRANSPORT = r"""
\begin{tikzpicture}
  \foreach \x/\n/\c in {0/49/otNavy,2.4/49/otNavy,4.8/27/otGreenDark} {
    \draw[\c,line width=.9pt,rounded corners=3pt] (\x,0) rectangle ++(2,1.1);
    \node[text=\c] at (\x+1,.7) {\n\ personnes};
    \node[font=\small] at (\x+1,.3) {49 places};
    \draw[\c,fill=white] (\x+.4,-.07) circle (.11);
    \draw[\c,fill=white] (\x+1.6,-.07) circle (.11);
  }
  \node at (3.4,1.65) {$125 = 49 \times 2 + 27$};
  \node[text=otGreenDark] at (3.4,-.65) {3 bus pour transporter tout le monde};
\end{tikzpicture}"""

FIGURES = {'vocabulaire': VOCABULAIRE, 'boites_biscuits': PARTAGE, 'bus': TRANSPORT}
