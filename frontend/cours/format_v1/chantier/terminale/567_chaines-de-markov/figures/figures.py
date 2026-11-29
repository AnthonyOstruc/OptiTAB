# -*- coding: utf-8 -*-
"""Figures de la notion 567 « Chaînes de Markov » (Terminale, option maths expertes).

Compilation : python ../../../outils/figures_livre.py <dossier_notion> [noms…] [--planche]

Les figures du cours et des exercices repris de la notion 104 (1140, 5547) sont celles de
chantier/terminale/104_graphes-et-matrices/figures/figures.py (même style : sommets ronds, poids à côté des arcs).
Les figures nouvelles (préfixe f567_) sont définies ici ; toutes les valeurs sont calculées.
"""
import importlib.util
from fractions import Fraction as F
from pathlib import Path

_SRC = Path(__file__).resolve().parents[2] / "104_graphes-et-matrices" / "figures" / "figures.py"
_spec = importlib.util.spec_from_file_location("figures_104", _SRC)
_m = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_m)

PREAMBULE_EXTRA = _m.PREAMBULE_EXTRA
REPRISES = ["cours_markov2", "cours_convergence", "cours_markov3", "ex1140_graphe", "ex1140_convergence", "n1_graphe"]
FIGURES = {nom: _m.FIGURES[nom] for nom in REPRISES}
nuage = _m.nuage


def virgule(x):
    """0.25 → 0,25 ; fractions écrites a/b."""
    if isinstance(x, F) and x.denominator not in (1, 2, 4, 5, 10, 20, 25, 50, 100):
        return rf"$\frac{{{x.numerator}}}{{{x.denominator}}}$"
    s = f"{float(x):.4f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


def deux_etats(e1, e2, p12, p21, legende=None):
    p11, p22 = 1 - p12, 1 - p21
    s = [r"\begin{tikzpicture}",
         rf"  \node[sommet] ({e1}) at (0,0) {{${e1}$}};",
         rf"  \node[sommet] ({e2}) at (3.8,0) {{${e2}$}};",
         rf"  \draw[arc] ({e1}) to[bend left=28] node[poids,midway,above] {{{virgule(p12)}}} ({e2});",
         rf"  \draw[arc] ({e2}) to[bend left=28] node[poids,midway,below] {{{virgule(p21)}}} ({e1});",
         rf"  \draw[arc] ({e1}.150) to[out=160,in=200,looseness=6] node[poids,midway,left] {{{virgule(p11)}}} ({e1}.210);",
         rf"  \draw[arc] ({e2}.30) to[out=20,in=-20,looseness=6] node[poids,midway,right] {{{virgule(p22)}}} ({e2}.-30);"]
    if legende:
        s.append(rf"  \node[legende,anchor=north,align=center] at (1.9,-1.15) {{{legende}}};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def triangle3(etats, p, legende=None, pos=None):
    """Trois états en triangle ; p[(i, j)] (boucles comprises).

    Entre deux états reliés dans les deux sens : deux flèches droites parallèles (⇄), l’une décalée vers
    l’extérieur du triangle, l’autre vers l’intérieur ; chaque poids est posé du côté de sa flèche, au milieu
    de l’arête, si bien que les poids ne se rencontrent jamais.
    """
    import math
    a, b, c = etats
    pos = pos or {a: (0.0, 0.0), b: (4.4, 0.0), c: (2.2, 3.4)}
    gx = sum(x for x, _ in pos.values()) / 3
    gy = sum(y for _, y in pos.values()) / 3
    r, delta, ecart = 0.42, 0.13, 0.1
    s = [r"\begin{tikzpicture}"]
    for e in etats:
        s.append(rf"  \node[sommet] ({e}) at {pos[e]} {{${e}$}};")
    for i, j in ((a, b), (b, c), (c, a)):
        (xi, yi), (xj, yj) = pos[i], pos[j]
        L = math.hypot(xj - xi, yj - yi)
        ux, uy = (xj - xi) / L, (yj - yi) / L
        nx, ny = -uy, ux
        mx, my = (xi + xj) / 2, (yi + yj) / 2
        if nx * (mx - gx) + ny * (my - gy) < 0:
            nx, ny = -nx, -ny
        sens = [(i, j, +1), (j, i, -1)]
        double = p.get((i, j), 0) and p.get((j, i), 0)
        for (d, f, signe) in sens:
            v = p.get((d, f), 0)
            if not v:
                continue
            k = signe * delta if double else 0
            (xd, yd), (xf, yf) = pos[d], pos[f]
            vx, vy = (xf - xd) / L, (yf - yd) / L
            x1, y1 = xd + r * vx + k * nx, yd + r * vy + k * ny
            x2, y2 = xf - r * vx + k * nx, yf - r * vy + k * ny
            s.append(rf"  \draw[arc] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});")
            cote = signe if double else 1
            lx, ly = mx + cote * (abs(k) + ecart) * nx, my + cote * (abs(k) + ecart) * ny
            ang = math.degrees(math.atan2(-cote * ny, -cote * nx)) % 360
            s.append(rf"  \node[poids,anchor={ang:.1f}] at ({lx:.3f},{ly:.3f}) {{{virgule(v)}}};")
    for e in etats:
        v = p.get((e, e), 0)
        if v:
            x, y = pos[e]
            ang = math.degrees(math.atan2(y - gy, x - gx))
            s.append(rf"  \draw[arc] ({e}.{ang - 25:.1f}) to[out={ang - 30:.1f},in={ang + 30:.1f},looseness=6] "
                     rf"node[poids,midway,anchor={(ang + 180) % 360:.1f}] {{{virgule(v)}}} ({e}.{ang + 25:.1f});")
    if legende:
        s.append(rf"  \node[legende,anchor=north,align=center] at ({gx:.2f},-1.35) {{{legende}}};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


def courbe(valeurs, limite, seuil=None, ymin=0, ymax=1, ytick=None, legende="", nom="p_n"):
    yt = ytick or [limite]
    labels = ",".join("{$" + virgule(v).strip("$").replace(",", "{,}") + "$}" for v in yt)
    s = rf"""\begin{{tikzpicture}}
\begin{{axis}}[otWeb, width=6.6cm, height=4.2cm, xmin=-0.4, xmax={len(valeurs) - 0.4}, ymin={ymin}, ymax={ymax},
  xtick={{0,2,...,{len(valeurs) - 1}}}, ytick={{{",".join(str(float(v)) for v in yt)}}}, yticklabels={{{labels}}}, xlabel={{$n$}}, ylabel={{}}]
  \draw[seuil] (axis cs:0,{float(limite)}) -- (axis cs:{len(valeurs) - 1},{float(limite)});
"""
    if seuil is not None:
        s += rf"  \draw[otGreenDark,line width=.7pt,dash pattern=on 1.5pt off 1.5pt] (axis cs:0,{float(seuil)}) -- (axis cs:{len(valeurs) - 1},{float(seuil)});" + "\n"
        s += rf"  \node[note,anchor=west,text=otGreenDark] at (axis cs:{len(valeurs) - 1},{float(seuil)}) {{${virgule(seuil).replace(',', '{,}')}$}};" + "\n"
    s += nuage([float(v) for v in valeurs], "otNavy")
    s += r"""\end{axis}
""" + rf"""\node[anchor=north,align=center] at ($(current axis.outer south)+(0,-0.05)$) {{{legende}}};
\end{{tikzpicture}}"""
    return s


# ------------------------------------------------ cours : marche aléatoire sur un graphe (triangle A B C et sommet D relié à C)
def marche_cours():
    s = [r"\begin{tikzpicture}",
         r"  \node[sommet] (A) at (0,0) {$A$};",
         r"  \node[sommet] (B) at (0,2.6) {$B$};",
         r"  \node[sommet] (C) at (2.4,1.3) {$C$};",
         r"  \node[sommet] (D) at (5.0,1.3) {$D$};",
         r"  \draw[arete] (A) -- (B) (B) -- (C) (C) -- (A) (C) -- (D);",
         r"  \node[poids,anchor=north] at (A.south) {degré $2$};",
         r"  \node[poids,anchor=south] at (B.north) {degré $2$};",
         r"  \node[poids,anchor=north] at (C.south) {degré $3$};",
         r"  \node[poids,anchor=north] at (D.south) {degré $1$};",
         r"  \node[legende,anchor=north,align=center] at (2.5,-0.75) {depuis un sommet de degré $d$, on va vers\\chaque voisin avec la probabilité $\frac{1}{d}$ ;\\loi invariante proportionnelle aux degrés};",
         r"\end{tikzpicture}"]
    return "\n".join(s)


FIGURES["f567_marche"] = marche_cours()

# ------------------------------------------------ nouveau-1 : le chat (D : dort, J : joue, M : mange)
P_CHAT = {("D", "D"): F(6, 10), ("D", "J"): F(3, 10), ("D", "M"): F(1, 10),
          ("J", "D"): F(5, 10), ("J", "J"): F(2, 10), ("J", "M"): F(3, 10),
          ("M", "D"): F(7, 10), ("M", "J"): F(3, 10), ("M", "M"): F(0)}
FIGURES["f567_chat"] = triangle3("DJM", P_CHAT, legende=r"$D$ : dort, $J$ : joue, $M$ : mange")

# ------------------------------------------------ nouveau-2 : deux états, p(n+1) = 0,7 p(n) + 0,2, p(0) = 0
_P2 = [F(2, 3) - F(2, 3) * F(7, 10) ** n for n in range(13)]
FIGURES["f567_deux_etats"] = courbe(_P2, F(2, 3), seuil=F(6, 10), ytick=[F(2, 3)],
                                    legende=r"$p_n$ se rapproche de $\frac{2}{3}$ ; elle dépasse $0{,}6$ à partir de $n = 7$")

# ------------------------------------------------ nouveau-3 : trois états en cycle
P_CYC = {("A", "A"): F(1, 2), ("A", "B"): F(1, 2), ("B", "B"): F(1, 2), ("B", "C"): F(1, 2),
         ("C", "C"): F(1, 2), ("C", "A"): F(1, 2)}
FIGURES["f567_cycle3"] = triangle3("ABC", P_CYC, legende=r"lignes et colonnes de $P$ de somme $1$ :\\loi invariante $\begin{pmatrix} \frac{1}{3} & \frac{1}{3} & \frac{1}{3} \end{pmatrix}$")


# ------------------------------------------------ nouveau-4 : marche aléatoire sur un carré avec une diagonale
def marche_carre():
    pos = {"A": (0, 0), "B": (3.2, 0), "C": (3.2, 3.2), "D": (0, 3.2)}
    aretes = [("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"), ("A", "C")]
    deg = {v: sum(v in e for e in aretes) for v in pos}
    assert deg == {"A": 3, "B": 2, "C": 3, "D": 2}
    s = [r"\begin{tikzpicture}"]
    for v, (x, y) in pos.items():
        s.append(rf"  \node[sommet] ({v}) at ({x},{y}) {{${v}$}};")
    for a, b in aretes:
        s.append(rf"  \draw[arete] ({a}) -- ({b});")
    s.append(r"  \node[poids,anchor=north east] at (A.south west) {degré $3$};")
    s.append(r"  \node[poids,anchor=north west] at (B.south east) {degré $2$};")
    s.append(r"  \node[poids,anchor=south west] at (C.north east) {degré $3$};")
    s.append(r"  \node[poids,anchor=south east] at (D.north west) {degré $2$};")
    s.append(r"  \node[legende,anchor=north,align=center] at (1.6,-0.9) {loi invariante proportionnelle aux degrés :\\$\begin{pmatrix} 0{,}3 & 0{,}2 & 0{,}3 & 0{,}2 \end{pmatrix}$, car $3 + 2 + 3 + 2 = 10$};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["f567_carre"] = marche_carre()

# ------------------------------------------------ nouveau-5 : deux opérateurs, p(n+1) = 0,75 p(n) + 0,1, p(0) = 0,7
_P5 = [F(4, 10) + F(3, 10) * F(3, 4) ** n for n in range(13)]
FIGURES["f567_operateurs"] = courbe(_P5, F(4, 10), seuil=F(45, 100), ytick=[F(4, 10), F(7, 10)], ymin=0.3, ymax=0.75,
                                    legende=r"part de l’opérateur $A$ : de $0{,}7$ vers $0{,}4$ ;\\elle passe sous $0{,}45$ à partir de $n = 7$ (pointillés verts)")


# ------------------------------------------------ nouveau-6 : urnes d’Ehrenfest à deux boules (états 0, 1, 2)
def ehrenfest():
    s = [r"\begin{tikzpicture}",
         r"  \node[sommet] (Z) at (0,0) {$0$};",
         r"  \node[sommet] (U) at (3.0,0) {$1$};",
         r"  \node[sommet] (W) at (6.0,0) {$2$};",
         r"  \draw[arc] (Z) to[bend left=28] node[poids,midway,above] {1} (U);",
         r"  \draw[arc] (U) to[bend left=28] node[poids,midway,below] {0,5} (Z);",
         r"  \draw[arc] (U) to[bend left=28] node[poids,midway,above] {0,5} (W);",
         r"  \draw[arc] (W) to[bend left=28] node[poids,midway,below] {1} (U);",
         r"  \node[legende,anchor=north,align=center] at (3.0,-1.0) {état $=$ nombre de boules dans l’urne $A$ ; aucune boucle :\\l’état change à chaque étape, et sa parité alterne};",
         r"\end{tikzpicture}"]
    return "\n".join(s)


FIGURES["f567_ehrenfest"] = ehrenfest()

# ------------------------------------------------ nouveau-7 : plante saine ou malade, p(n+1) = 0,35 p(n) + 0,6, p(0) = 0,5
FIGURES["f567_plante_graphe"] = _m.FIGURES["n1_graphe"].replace("{$B$}", "{$S$}").replace("{$M$}", "{$M$}") if False else deux_etats("S", "M", F(5, 100), F(6, 10), legende=r"$S$ : saine, $M$ : malade")
_P7 = [F(12, 13) - F(11, 26) * F(35, 100) ** n for n in range(9)]
FIGURES["f567_plante"] = courbe(_P7, F(12, 13), seuil=None, ytick=[F(1, 2), F(12, 13)], ymin=0.45, ymax=1.0,
                                legende=r"$p_n$ se rapproche de $\frac{12}{13} \approx 0{,}923$ ;\\elle dépasse $0{,}92$ à partir de $n = 5$")

# ------------------------------------------------ 5547 (repris) : beau temps, b(n+1) = 0,5 b(n) + 0,4, b(0) = 1
_P47 = [F(8, 10) + F(2, 10) * F(1, 2) ** n for n in range(11)]
FIGURES["f567_meteo2"] = courbe(_P47, F(8, 10), ytick=[F(8, 10), F(1)], ymin=0.6, ymax=1.05,
                                legende=r"probabilité $b_n$ de beau temps le jour $n$ :\\elle se rapproche de $0{,}8$")

# ------------------------------------------------ nouveau-8 : météo à trois états (S, N, P)
P_METEO = {("S", "S"): F(5, 10), ("S", "N"): F(4, 10), ("S", "P"): F(1, 10),
           ("N", "S"): F(3, 10), ("N", "N"): F(4, 10), ("N", "P"): F(3, 10),
           ("P", "S"): F(1, 10), ("P", "N"): F(4, 10), ("P", "P"): F(5, 10)}
FIGURES["f567_meteo3"] = triangle3("SPN", P_METEO, legende=r"$S$ : soleil, $N$ : nuages, $P$ : pluie")
