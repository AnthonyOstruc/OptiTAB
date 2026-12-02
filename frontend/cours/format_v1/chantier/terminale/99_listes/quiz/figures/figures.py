# -*- coding: utf-8 -*-
"""Figures du quiz « Notion de liste » (Terminale, notion 99).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Styles et outils communs : ceux des figures du cours (../../figures/figures.py : cases de liste,
points, histogramme). Les valeurs sont calculées ici en EXÉCUTANT les programmes des questions
(même graine) : figure et énoncé ne peuvent pas diverger (verif_quiz.py).
Énoncés sans réponse ; corrigés complétés en vert. Aucun texte sur un trait.
"""
import importlib.util
from math import comb
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig99_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
POINTS = {}


def nombre(v):
    """Écriture française arrondie au centième : 6953,96 ; 5\\,000 (espace fine des milliers)."""
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    ent, _, dec = s.partition(".")
    groupes = []
    while len(ent) > 3:
        groupes.insert(0, ent[-3:])
        ent = ent[:-3]
    ent = r"\,".join([ent] + groupes)
    return ent + ("{,}" + dec if dec else "")


def cases(nom, valeurs, y=0.0, vertes=(), indices=True, legende=None):
    """Une ligne de cases ; cases « vertes » mises en évidence ; indices au-dessus."""
    L = []
    for i, v in enumerate(valeurs):
        st, tx = ("caseV", "valV") if i in vertes else ("caseL", "val")
        L.append(rf"\draw[{st}] ({i},{y}) rectangle ++(1,0.8);")
        L.append(rf"\node[{tx}] at ({i}+0.5,{y + 0.4}) {{{v}}};")
        if indices:
            L.append(rf"\node[{'idxV' if i in vertes else 'idx'}] at ({i}+0.5,{y + 1.12}) {{{i}}};")
    L.append(rf"\node[nomvar,anchor=east] at (-0.12,{y + 0.4}) {{{nom}}};")
    if indices:
        L.append(rf"\node[lib,anchor=east] at (-0.12,{y + 1.12}) {{indice}};")
    if legende:
        L.append(rf"\node[legendeV,anchor=north west] at (0,{y - 0.15}) {{{legende}}};")
    return L


def figure(lignes, x="10mm"):
    return "\n".join([r"\begin{tikzpicture}[x=" + x + r",y=10mm]"] + lignes + [r"\end{tikzpicture}"])


# --------------------------------------------------------------- a1 : L[2] dans [4, 7, 1, 9]
POINTS["a1"] = [4, 7, 1, 9]
FIGURES["a1_corrige"] = figure(cases("L =", POINTS["a1"], vertes=(2,), legende="L[2] : indice 2, troisième élément"))

# --------------------------------------------------------------- b1 : remove(2) dans [5, 2, 8, 2]
L = [5, 2, 8, 2]
POINTS["b1"] = L[:]
apres = L[:]
apres.remove(2)
FIGURES["b1_corrige"] = figure(
    cases("avant", L, y=1.9, vertes=(1,), legende="première valeur 2 : celle d'indice 1")
    + cases("après", apres, y=0.15, indices=False)
    + [r"\node[legende,anchor=west] at (3.25,0.55) {L.remove(2)};"])

# --------------------------------------------------------------- b3 : indices i tels que L[i] > 3
L = [4, 1, 7, 3, 5]
POINTS["b3"] = L
gardes = tuple(i for i in range(len(L)) if L[i] > 3)
FIGURES["b3_corrige"] = figure(cases("L =", L, vertes=gardes,
                                     legende=r"L[i] \textgreater{} 3 pour i = 0, 2, 4 : s = 0 + 2 + 4 = 6"))

# --------------------------------------------------------------- b5 : seuil, u0 = 1, u(n+1) = 3 u(n) + 2, seuil 100
u = [1]
while u[-1] <= 100:
    u.append(3 * u[-1] + 2)
POINTS["b5"] = u
# grille horizontale seulement : les étiquettes se placent entre les lignes, sans en couper aucune
FIGURES["b5_corrige"] = r"""
\begin{tikzpicture}
\begin{axis}[otSuite, xmajorgrids=false, width=6.5cm, height=4.6cm, xmin=-0.5, xmax=4.8, ymin=0, ymax=185,
  xtick={0,1,...,4}, ytick={0,50,100,150}, xlabel={$n$}, ylabel={$u_n$}]
  \draw[seuil] (axis cs:-0.5,100) -- (axis cs:4.7,100);
  \node[legendeO,anchor=south west] at (axis cs:-0.4,104) {seuil $100$};
  \draw[guide] (axis cs:4,0) -- (axis cs:4,161);
  """ + _c.pts([(n, v) for n, v in enumerate(u[:-1])]) + r"""
  \fill[otGreenDark] (axis cs:4,161) circle (2.7pt);
  \node[legendeV,anchor=south east] at (axis cs:3.85,156) {$u_4 = 161$};
  \node[legende,anchor=south east] at (axis cs:2.9,56) {$u_3 = 53$};
\end{axis}
\end{tikzpicture}"""


# --------------------------------------------------------------- c3 : parties à 2 éléments de {1, …, 6}
def grille(E, corrige):
    """Tableau des couples [x, y] (x en ligne, y en colonne) ; corrigé : x < y en vert, x = y en gris."""
    w, h = 1.3, 0.62
    G = [r"\begin{tikzpicture}[x=" + f"{w}" + "cm,y=" + f"{h}" + "cm]"]
    for i, a in enumerate(E):
        G.append(rf"\node[idx] at (-0.35,{-i - 0.5}) {{{a}}};")
        G.append(rf"\node[idx] at ({i + 0.5},0.45) {{{a}}};")
    G.append(r"\node[lib,anchor=south east] at (-0.05,0.1) {x, y};")
    for i, a in enumerate(E):
        for j, b in enumerate(E):
            if not corrige:
                st, tx = "caseB", None
            elif i == j:
                st, tx = "caseO", "val"
            elif i < j:
                st, tx = "caseV", "valV"
            else:
                st, tx = "caseB", "val"
            G.append(rf"\draw[{st}] ({j},{-i - 1}) rectangle ++(1,1);")
            if tx:
                G.append(rf"\node[{tx},font=\otMono\fontsize{{8.5}}{{10}}\selectfont] at ({j + 0.5},{-i - 0.5}) {{[{a}, {b}]}};")
    if corrige:
        n = len(E)
        G.append(rf"\node[legendeV,anchor=north west] at (0,{-n - 0.25}) {{en vert : x \textless{{}} y, les 15 parties}};")
        G.append(rf"\node[legende,anchor=north west] at (0,{-n - 1.0}) {{en gris : x = y}};")
    G.append(r"\end{tikzpicture}")
    return "\n".join(G)


E6 = [1, 2, 3, 4, 5, 6]
POINTS["c3"] = E6
FIGURES["c3_enonce"] = grille(E6, False)
FIGURES["c3_corrige"] = grille(E6, True)

# --------------------------------------------------------------- c5 : simulation de B(4 ; 0,5)
PROG_C5 = """from random import random, seed

seed(2026)
R = []
for i in range(10000):
    x = 0
    for k in range(4):
        if random() < 0.5:
            x = x + 1
    R.append(x)"""
_ns = {}
exec(PROG_C5, _ns)
R = _ns["R"]
POINTS["c5_freq"] = [R.count(k) / 10000 for k in range(5)]
# ymax 0,52 : la légende (en haut à droite) reste au-dessus de la ligne 0,4 de la grille
FIGURES["c5_corrige"] = _c.barres([(k, POINTS["c5_freq"][k]) for k in range(5)],
                                  [(k, comb(4, k) / 16) for k in range(5)], "otGreenDark",
                                  -0.5, 4.5, 0.52, "0.1,0.2,0.3,0.4", 4.1)

# --------------------------------------------------------------- épreuve : u0 = 5000, u(n+1) = 0,9 u(n) + 800, seuil 7000
u = [5000]
while u[-1] <= 7000:
    u.append(0.9 * u[-1] + 800)
POINTS["ex"] = u
FIGURES["x1_corrige"] = _c.liste_termes("u", ["5000", "5300.0", "5570.0"], vert=True, largeur=1.6)


def tableau():
    """Tableau d'exécution (méthode du bac) : rang, terme, test de la boucle."""
    lignes = [(0, u[0]), (1, u[1]), None, (len(u) - 3, u[-3]), (len(u) - 2, u[-2]), (len(u) - 1, u[-1])]
    larg = [1.6, 2.6, 4.4]
    xs = [0, larg[0], larg[0] + larg[1], sum(larg)]
    T = []
    tetes = [r"rang $n$", r"$u_n$ (arrondi)", r"test u[-1] \textless= 7000"]
    for k, t in enumerate(tetes):
        T.append(rf"\draw[caseO] ({xs[k]},0) rectangle ({xs[k + 1]},0.75);")
        T.append(rf"\node[legendeN] at ({(xs[k] + xs[k + 1]) / 2},0.375) {{{t}}};")
    y = 0
    for r in lignes:
        y -= 0.7
        if r is None:
            for k in range(3):
                T.append(rf"\node[lib] at ({(xs[k] + xs[k + 1]) / 2},{y + 0.38}) {{$\vdots$}};")
            continue
        n, v = r
        fin = v > 7000
        st, tx = ("caseV", "nombreV") if fin else ("caseB", "nombre")
        txt = [f"${n}$", "$" + nombre(v) + "$", "faux : arrêt" if fin else "vrai : on continue"]
        for k in range(3):
            T.append(rf"\draw[{st}] ({xs[k]},{y}) rectangle ({xs[k + 1]},{y + 0.7});")
            T.append(rf"\node[{tx}] at ({(xs[k] + xs[k + 1]) / 2},{y + 0.35}) {{{txt[k]}}};")
    T.append(rf"\node[legendeV,anchor=north west] at (0,{y - 0.12}) {{le programme affiche len(u) $-$ 1 = {len(u) - 1}}};")
    return figure(T, x="10mm")


FIGURES["x5_corrige"] = tableau()
