# -*- coding: utf-8 -*-
"""Deux tableaux de cent cases, calculés à partir du premier nombre de chaque grille."""

def grille(debut):
    cote = .68
    lignes = [r"\begin{tikzpicture}"]
    for r in range(10):
        if r % 2 == 0:
            lignes.append(rf"\fill[otSky] (0,{-r*cote}) rectangle ({10*cote},{-(r+1)*cote});")
        for c in range(10):
            n = debut + 10*r + c
            lignes.append(rf"\node[text=otNavy,font=\otMedium\fontsize{{10}}{{12}}\selectfont] at ({(c+.5)*cote},{-(r+.5)*cote}) {{{n}}};")
    lignes.append(rf"\draw[otRule,line width=0.4pt] (0,0) grid[step={cote}] ({10*cote},{-10*cote});")
    lignes.append(rf"\draw[otNavy,line width=0.8pt] (0,0) rectangle ({10*cote},{-10*cote});")
    lignes.append(r"\end{tikzpicture}")
    return "\n".join(lignes)

FIGURES = {"nombres_1_100": grille(1), "nombres_0_99": grille(0)}
