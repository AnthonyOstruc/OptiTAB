# -*- coding: utf-8 -*-
"""Arbres pondérés pour les figures des quiz (coordonnées calculées, aucun texte sur un trait).

arbre(racine, dx, dy, vert, feuille) -> (code TikZ, liste des chemins)
  racine  : liste d'enfants ; enfant = (nom, proba, enfants) ; noms et probas en LaTeX (mode math).
  vert    : fonction(chemin) -> bool ; les branches menant à un chemin « vert » sont tracées en vert.
  feuille : fonction(chemin) -> texte posé à droite de la feuille (ou "").
Les probabilités sont posées AU-DESSUS d'une branche montante et AU-DESSOUS d'une branche descendante.
Utilisation : sys.path.insert(0, <outils>) ; from quiz_arbres import arbre
"""


def arbre(racine, dx=1.9, dy=0.62, vert=lambda chemin: False, feuille=None):
    """racine = liste d'enfants ; enfant = (nom, proba, enfants). vert(chemin) : chemin (liste de noms) à colorer."""
    feuilles = []

    def compte(enfants, chemin):
        for nom, pr, sous in enfants:
            if sous:
                compte(sous, chemin + [nom])
            else:
                feuilles.append(chemin + [nom])

    compte(racine, [])
    nf = len(feuilles)
    pos = {}

    def place(enfants, chemin, niveau):
        ys = []
        for nom, pr, sous in enfants:
            c = tuple(chemin + [nom])
            if sous:
                y = place(sous, list(c), niveau + 1)
            else:
                y = ((nf - 1) / 2 - feuilles.index(list(c))) * dy
            pos[c] = (niveau * dx, y)
            ys.append(y)
        return sum(ys) / len(ys)

    y0 = place(racine, [], 1)
    pos[()] = (0, y0)
    out = [r"\begin{tikzpicture}[line cap=round]"]
    out.append(rf"  \fill[otNavy] (0,{y0:.3f}) circle (1.8pt);")

    def trace(enfants, chemin):
        px, py = pos[tuple(chemin)]
        for nom, pr, sous in enfants:
            c = chemin + [nom]
            x, y = pos[tuple(c)]
            sous_vert = any(vert(f) for f in feuilles if f[:len(c)] == c)
            style = "otGreenDark, line width=1.4pt" if sous_vert else "otNavy!70, line width=0.8pt"
            out.append(rf"  \draw[{style}] ({px + 0.22:.3f},{py:.3f}) -- ({x - 0.3:.3f},{y:.3f});")
            # branche montante : étiquette en haut à gauche du milieu ; descendante : en bas à gauche.
            # Ces deux coins restent libres quelle que soit la pente (la branche part vers la droite).
            monte = y >= py
            ancre = "south east" if monte else "north east"
            mx, my = (px + 0.22 + x - 0.3) / 2, (py + y) / 2
            out.append(rf"  \node[anchor={ancre}, text=otMuted, inner sep=1.5pt, font=\otRegular\fontsize{{8}}{{9}}\selectfont] at ({mx - 0.03:.3f},{my + (0.04 if monte else -0.04):.3f}) {{${pr}$}};")
            coul = "otGreenDark" if sous_vert else "otInk"
            out.append(rf"  \node[text={coul}, inner sep=1pt] at ({x:.3f},{y:.3f}) {{${nom}$}};")
            if sous:
                trace(sous, c)
            elif feuille:
                t = feuille(c)
                if t:
                    out.append(rf"  \node[anchor=west, text={coul}, inner sep=1pt, font=\otRegular\fontsize{{8}}{{9}}\selectfont] at ({x + 0.28:.3f},{y:.3f}) {{{t}}};")

    trace(racine, [])
    out.append(r"\end{tikzpicture}")
    return "\n".join(out), feuilles
