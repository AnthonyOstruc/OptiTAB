# -*- coding: utf-8 -*-
"""Figures du quiz « Combinatoire et dénombrement » (Terminale, notion 95).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Règles : énoncé sans réponse ; correction complétée en vert (otGreenDark) ; aucun texte sur un trait.
POINTS : données recontrôlées dans verif_quiz.py (triangle de Pascal, chemin, cases).
"""
from math import comb

FIGURES = {}
POINTS = {}


def cases(valeurs, legendes, total=None, s=1.05):
    """Cases à remplir : une case par étape, le nombre de choix dedans, « × » entre les cases."""
    out = [r"\begin{tikzpicture}[line cap=round, line join=round]"]
    for i, (v, lg) in enumerate(zip(valeurs, legendes)):
        x = i * 1.75 * s
        out.append(rf"  \draw[otNavy, line width=0.9pt, fill=otSky, rounded corners=2pt] ({x:.2f},0) rectangle ({x + 1.2 * s:.2f},{0.95 * s:.2f});")
        out.append(rf"  \node[text=otGreenDark, font=\large] at ({x + 0.6 * s:.2f},{0.475 * s:.2f}) {{${v}$}};")
        out.append(rf"  \node[font=\otRegular\fontsize{{8.5}}{{10}}\selectfont, text=otMuted, anchor=north, align=center] at ({x + 0.6 * s:.2f},-0.12) {{{lg}}};")
        if i < len(valeurs) - 1:
            out.append(rf"  \node[text=otInk] at ({x + 1.475 * s:.2f},{0.475 * s:.2f}) {{$\times$}};")
    if total is not None:
        x = len(valeurs) * 1.75 * s - 0.4 * s
        out.append(rf"  \node[text=otGreenDark, anchor=west, font=\large] at ({x:.2f},{0.475 * s:.2f}) {{$= {total}$}};")
    out.append(r"\end{tikzpicture}")
    return "\n".join(out)


# --------------------------------------------------------------- a4 : président, secrétaire, trésorier parmi 12
POINTS["a4"] = [12, 11, 10]
FIGURES["a4_corrige"] = cases(["12", "11", "10"], ["président", "secrétaire", "trésorier"], r"1\,320")

# --------------------------------------------------------------- b3 : triangle de Pascal, lignes 0 à 6
VERTES = {(5, 2), (6, 3), (9, 1), (10, 0)}
lignes = []
NMAX = 6
for n in range(NMAX + 1):
    for k in range(n + 1):
        x, y = (k - n / 2) * 0.8, -n * 0.58
        coul = "otGreenDark" if (n, k) in VERTES else "otInk"
        fond = ", fill=otGreen!18, rounded corners=2pt" if (n, k) in VERTES else ""
        lignes.append(rf"  \node[text={coul}, inner sep=2.2pt, minimum width=0.62cm{fond}] at ({x:.3f},{y:.3f}) {{${comb(n, k)}$}};")
    lignes.append(rf"  \node[text=otMuted, anchor=east, font=\otRegular\fontsize{{8.5}}{{10}}\selectfont] at ({-NMAX / 2 * 0.8 - 0.45:.3f},{-n * 0.58:.3f}) {{$n = {n}$}};")
POINTS["b3"] = {(n, k): comb(n, k) for n in range(NMAX + 1) for k in range(n + 1)}
FIGURES["b3_corrige"] = ("\\begin{tikzpicture}\n" + "\n".join(lignes) + "\n"
                         + r"  \node[text=otGreenDark, anchor=north, font=\otRegular\fontsize{8.5}{10}\selectfont, align=center] at (0,-3.8) {$\binom{5}{2} = 10$ et $\binom{6}{3} = 20$\\chaque nombre est la somme des deux au-dessus};"
                         + "\n\\end{tikzpicture}")

# --------------------------------------------------------------- b4 : chemins de O(0;0) à A(4;2)
W, Hh = 4, 2
CHEMIN = "DDHDDH"           # un chemin possible : 4 D et 2 H


def grille(chemin=None, style="otGreenDark, line width=2.2pt"):
    out = [r"\begin{tikzpicture}[x=1.05cm, y=1.05cm, line cap=round, line join=round]"]
    out.append(rf"  \draw[otMuted!70, line width=0.6pt] (0,0) grid ({W},{Hh});")
    if chemin:
        x = y = 0
        pts = ["(0,0)"]
        for c in chemin:
            x, y = (x + 1, y) if c == "D" else (x, y + 1)
            pts.append(f"({x},{y})")
        out.append(rf"  \draw[{style}] " + " -- ".join(pts) + ";")
    out.append(r"  \fill[otNavy] (0,0) circle (2.6pt); \fill[otNavy] (4,2) circle (2.6pt);")
    out.append(r"  \node[anchor=north east, text=otInk] at (-0.05,-0.05) {$O$};")
    out.append(r"  \node[anchor=south west, text=otInk] at (4.05,2.05) {$A$};")
    out.append(r"  \draw[otNavy, line width=0.9pt, -{Stealth[length=2.2mm]}] (-1.1,0.6) -- (-0.5,0.6);")
    out.append(r"  \node[anchor=east, text=otNavy, font=\otRegular\fontsize{8.5}{10}\selectfont] at (-1.15,0.6) {D};")
    out.append(r"  \draw[otNavy, line width=0.9pt, -{Stealth[length=2.2mm]}] (-0.8,1.1) -- (-0.8,1.7);")
    out.append(r"  \node[anchor=south, text=otNavy, font=\otRegular\fontsize{8.5}{10}\selectfont] at (-0.8,1.72) {H};")
    return out


POINTS["b4"] = {"W": W, "H": Hh, "chemin": CHEMIN}
FIGURES["b4_enonce"] = "\n".join(grille() + [r"\end{tikzpicture}"])
FIGURES["b4_corrige"] = "\n".join(grille(CHEMIN) + [
    r"  \node[anchor=north, text=otGreenDark, font=\otRegular\fontsize{8.5}{10}\selectfont] at (2,-0.62) {ce chemin : DDHDDH (2 H placés parmi 6 lettres)};",
    r"\end{tikzpicture}"])

# --------------------------------------------------------------- épreuve : l'association (9 femmes, 6 hommes)
def membres():
    out = [r"\begin{tikzpicture}[line cap=round]"]
    for i in range(9):
        out.append(rf"  \fill[otNavy] ({i * 0.55:.2f},0) circle (0.2);")
        out.append(rf"  \node[text=white, font=\scriptsize\bfseries] at ({i * 0.55:.2f},0) {{F}};")
    for j in range(6):
        x = 9 * 0.55 + 0.5 + j * 0.55
        out.append(rf"  \fill[otOrange] ({x:.2f},0) circle (0.2);")
        out.append(rf"  \node[text=white, font=\scriptsize\bfseries] at ({x:.2f},0) {{H}};")
    out.append(r"  \node[anchor=north, text=otNavy, font=\otRegular\fontsize{8.5}{10}\selectfont] at (2.2,-0.32) {9 femmes};")
    out.append(rf"  \node[anchor=north, text=otOrange!85!black, font=\otRegular\fontsize{{8.5}}{{10}}\selectfont] at ({9 * 0.55 + 0.5 + 2.5 * 0.55:.2f},-0.32) {{6 hommes}};")
    out.append(r"\end{tikzpicture}")
    return "\n".join(out)


FIGURES["ex_contexte"] = membres()
POINTS["x1"] = [15, 14, 13]
FIGURES["x1_corrige"] = cases(["15", "14", "13"], ["président", "trésorier", "secrétaire"], r"2\,730")
POINTS["x3"] = (comb(9, 2), comb(6, 2))
FIGURES["x3_corrige"] = cases([r"\binom{9}{2} = 36", r"\binom{6}{2} = 15"], [r"2 femmes\\parmi 9", r"2 hommes\\parmi 6"], "540", s=1.55)
