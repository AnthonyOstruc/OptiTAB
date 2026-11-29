# -*- coding: utf-8 -*-
"""Table de vérité de l’implication, pour illustrer la seule ligne fausse."""

def implication():
    lignes = [("P", "Q", r"$P\Rightarrow Q$"), ("V", "V", "V"),
              ("V", "F", "F"), ("F", "V", "V"), ("F", "F", "V")]
    largeur, hauteur = 2.1, 0.8
    out = [r"\begin{tikzpicture}"]
    for j, ligne in enumerate(lignes):
        if j == 2:
            out.append(rf"\fill[otSky] (0,{-j * hauteur}) rectangle ({3 * largeur},{-(j + 1) * hauteur});")
        for i, texte in enumerate(ligne):
            out.append(rf"\node[text=otNavy,font=\large] at ({(i + .5) * largeur},{-(j + .5) * hauteur}) {{{texte}}};")
    out.append(rf"\draw[otRule,line width=0.4pt] (0,0) grid[xstep={largeur},ystep={hauteur}] ({3 * largeur},{-5 * hauteur});")
    out.append(rf"\draw[otNavy,line width=0.8pt] (0,0) rectangle ({3 * largeur},{-5 * hauteur});")
    out.append(r"\end{tikzpicture}")
    return "\n".join(out)

FIGURES = {"implication": implication()}
