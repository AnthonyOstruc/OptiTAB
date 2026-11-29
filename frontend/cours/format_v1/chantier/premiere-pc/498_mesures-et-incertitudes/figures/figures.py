# -*- coding: utf-8 -*-
"""Figures de la notion « Mesures et incertitudes » (Première, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Toutes les séries de mesures sont définies ici une seule fois : histogrammes, nuages de points, moyennes, écarts-types et
intervalles sont calculés à partir de ces listes (la vérification du texte relit les mêmes listes).
"""
from math import sqrt, pi
import statistics as st

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legV/.style={leg,text=otGreenDark},
  legR/.style={leg,text=red!70!black},
  vec/.style={line width=1.1pt,-{Stealth[length=2.4mm,width=1.9mm]}},
  cote/.style={otInk!70,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  pt/.style={fill=otNavy,draw=white,line width=0.4pt},
}
"""

FIGURES = {}


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fr(x, nd=2):
    return f"{x:.{nd}f}".replace(".", "{,}")


def stats(v):
    m = st.mean(v)
    s = st.stdev(v)
    return m, s, s / sqrt(len(v))


# ====================================================================== séries de mesures (source unique)
T_COURS = [1.42, 1.45, 1.41, 1.44, 1.43, 1.46, 1.42, 1.44, 1.43, 1.45]          # périodes (s), cours
T_PEND = [2.01, 1.98, 2.03, 2.00, 1.99, 2.02]                                    # ex2 (s)
CHUTE = [449, 451, 452, 450, 453, 451, 448, 452, 451, 454, 450, 452, 451, 449, 453, 452, 450, 451, 455, 452]  # ex4 (ms)
MANUEL = [0.52, 0.41, 0.47, 0.55, 0.43, 0.49, 0.38, 0.50, 0.46, 0.44]           # ex6 (s)
CELLULE = [0.452, 0.451, 0.452, 0.452, 0.451, 0.452, 0.451, 0.452, 0.452, 0.451]  # ex6 (s)
G10 = [9.78, 9.83, 9.80, 9.86, 9.79, 9.81, 9.84, 9.77]                           # ex10 (m/s²)
VE = [12.4, 12.6, 12.5, 12.3, 12.7, 12.5, 12.4, 12.6, 12.5, 12.8, 12.5, 12.4]   # ex11 (mL)
GROUPES5 = [("1", 2.68, 0.02), ("2", 2.81, 0.03), ("3", 2.72, 0.05), ("4", 2.61, 0.04)]   # ex5 (g/cm³)
REF5 = 2.70


# ====================================================================== cibles : justesse et fidélité
CIBLES = {
    "A": (0.0, 0.0, 0.12),    # (centre x, centre y, dispersion) : juste et fidèle
    "B": (0.55, 0.45, 0.12),  # fidèle mais pas juste
    "C": (0.0, 0.0, 0.55),    # juste mais pas fidèle
    "D": (-0.5, 0.45, 0.5),   # ni juste ni fidèle
}
# écarts réduits fixes (mêmes formes de nuage pour toutes les cibles)
_DX = [0.3, -0.8, 0.9, -0.2, 0.5, -0.6, 0.1, -1.0, 0.7, -0.4]
_DY = [0.7, 0.2, -0.5, -0.9, 0.4, -0.3, 0.9, -0.6, 0.1, -0.1]


def cible(x0, nom, legende=None, lettre=True):
    cx, cy, d = CIBLES[nom]
    s = ""
    for r_, col in ((1.25, "otInk!8"), (0.9, "otInk!16"), (0.55, "otInk!8"), (0.2, "otInk!22")):
        s += f"\\filldraw[fill={col},draw=otInk!45,line width=0.4pt] ({x0},0) circle ({r_});\n"
    for dx, dy in zip(_DX, _DY):
        s += f"\\fill[otOrange!90!black] ({x0 + cx + d * dx:.3f},{cy + d * dy:.3f}) circle (0.06);\n"
    if lettre:
        s += f"\\node[leg,anchor=south] at ({x0},1.3) {{cible {nom}}};\n"
    if legende:
        s += f"\\node[legN,anchor=north] at ({x0},-1.32) {{{legende}}};\n"
    return s


def cibles(cor=False, cours=False):
    noms = "ABCD"
    leg = {"A": "juste\\\\et fidèle", "B": "fidèle,\\\\pas juste", "C": "juste,\\\\pas fidèle", "D": "ni juste\\\\ni fidèle"}
    s = "\\begin{tikzpicture}\n"
    for i, n in enumerate(noms):
        x0 = 2.85 * (i % 2)
        y = -(4.35 if cor else 3.6) * (i // 2)
        s += "\\begin{scope}[yshift=%.2fcm]\n" % y + cible(x0, n, leg[n] if (cor or cours) else None, lettre=not cours) + "\\end{scope}\n"
    s += f"\\node[legG,anchor=north west,align=left] at (-1.3,{-6.7 if cor else -5.95}) {{centre : valeur de référence ;\\\\points : résultats de mesures}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_cibles"] = cibles(cours=True)
FIGURES["en1_cibles"] = cibles()
FIGURES["ex1_cor"] = cibles(cor=True)


# ====================================================================== histogramme
def histogramme(valeurs, x0v, pas, largeur_cm, h_cm=0.45, unite="", titre_x="", moyenne=False, sigma=False,
                ref=None, ref_nom="", nd=2, graduer=None, decal=0.0):
    """Histogramme à classes de largeur pas, la classe k étant [x0v + k·pas − pas/2 ; x0v + k·pas + pas/2[."""
    vmin, vmax = min(valeurs), max(valeurs)
    kmin = round((vmin - x0v) / pas)
    kmax = round((vmax - x0v) / pas)
    nb = kmax - kmin + 1
    kx = largeur_cm / ((nb + 1) * pas)        # cm par unité de la grandeur
    org = x0v + (kmin - 1) * pas              # valeur au bord gauche
    X = lambda v: (v - org) * kx
    s = "\\begin{tikzpicture}\n"
    cpt = {}
    for v in valeurs:
        k = round((v - x0v) / pas)
        cpt[k] = cpt.get(k, 0) + 1
    hmax = max(cpt.values())
    m, sd, u = stats(valeurs)
    haut = (hmax + 0.45) * h_cm
    if sigma:   # bande dessinée sous les rectangles
        s += f"\\fill[otOrange!22] ({X(m - sd):.3f},0) rectangle ({X(m + sd):.3f},{haut:.3f});\n"
    for k, n in sorted(cpt.items()):
        c = x0v + k * pas
        s += f"\\filldraw[fill=otNavy!35,draw=white,line width=1pt] ({X(c - pas / 2):.3f},0) rectangle ({X(c + pas / 2):.3f},{n * h_cm:.3f});\n"
    # axes
    s += f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- ({largeur_cm + 0.4:.3f},0);\n"
    s += f"\\draw[otInk!70,line width=0.6pt,-{{Stealth[length=2mm]}}] (0,0) -- (0,{(hmax + 1) * h_cm:.3f});\n"
    for j in range(1, hmax + 1):
        s += f"\\draw[otInk!70,line width=0.5pt] (-0.07,{j * h_cm:.3f}) -- (0,{j * h_cm:.3f});\n\\node[leg,anchor=east] at (-0.08,{j * h_cm:.3f}) {{{j}}};\n"
    s += f"\\node[leg,anchor=south west] at (0.05,{(hmax + 1) * h_cm:.3f}) {{effectif}};\n"
    grads = graduer if graduer is not None else [x0v + k * pas for k in range(kmin, kmax + 1)]
    for g in grads:
        s += f"\\draw[otInk!70,line width=0.5pt] ({X(g):.3f},0) -- ({X(g):.3f},-0.07);\n\\node[leg,anchor=north] at ({X(g):.3f},-0.08) {{${fr(g, nd)}$}};\n"
    s += f"\\node[leg,anchor=north west] at ({largeur_cm + 0.1:.3f},-0.08) {{{titre_x}}};\n"
    if sigma:
        s += f"\\draw[cote,otOrange!80!black] ({X(m - sd):.3f},{haut + 0.12:.3f}) -- ({X(m + sd):.3f},{haut + 0.12:.3f});\n"
        s += f"\\node[legO,anchor=south] at ({X(m):.3f},{haut + 0.16:.3f}) {{$\\bar{{x}} - \\sigma$ à $\\bar{{x}} + \\sigma$}};\n"
    if moyenne:
        s += f"\\draw[otOrange!80!black,line width=1.2pt] ({X(m):.3f},0) -- ({X(m):.3f},{haut:.3f});\n"
    if ref is not None:
        s += f"\\draw[red!65!black,line width=1pt,dash pattern=on 3pt off 2pt] ({X(ref):.3f},0) -- ({X(ref):.3f},{haut + 0.6:.3f});\n"
        s += f"\\node[legR,anchor=south] at ({X(ref):.3f},{haut + 0.62:.3f}) {{{ref_nom}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_histogramme"] = histogramme(T_COURS, 1.43, 0.01, 6.0, h_cm=0.75, titre_x="$T$ (s)", moyenne=True, sigma=True)
FIGURES["en4_histogramme"] = histogramme(CHUTE, 451, 1, 6.6, h_cm=0.4, titre_x="$t$ (ms)", nd=0)
FIGURES["ex4_cor"] = histogramme(CHUTE, 451, 1, 6.6, h_cm=0.4, titre_x="$t$ (ms)", nd=0, moyenne=True,
                                 ref=1000 * sqrt(2 * 1.000 / 9.81), ref_nom="valeur théorique")
# ====================================================================== nuage de points sur un axe
def axe_points(series, vmin, vmax, larg=6.6, pas_grad=None, nd=2, titre="", moyennes=False, ref=None, ref_nom="",
               intervalle=False, note=None):
    """series : liste de (nom, valeurs) ; chaque série sur une ligne ; points superposés empilés.
    intervalle : bande de la moyenne − σ à la moyenne + σ, dessinée sous les points."""
    X = lambda v: (v - vmin) / (vmax - vmin) * larg
    s = "\\begin{tikzpicture}\n"
    nl = len(series)
    for i, (nom, val) in enumerate(series):
        y = -1.1 * i
        m, sd, u = stats(val)
        if intervalle:
            s += f"\\fill[otOrange!22] ({X(m - sd):.3f},{y}) rectangle ({X(m + sd):.3f},{y + 0.62});\n"
        s += f"\\draw[otInk!70,line width=0.6pt] (0,{y}) -- ({larg},{y});\n"
        if nom:
            s += f"\\node[leg,anchor=east] at (-0.45,{y}) {{{nom}}};\n"
        vus = {}
        for v in val:
            k = round(v, 6)
            vus[k] = vus.get(k, 0) + 1
            s += f"\\fill[otNavy] ({X(v):.3f},{y + 0.12 + 0.16 * (vus[k] - 1):.3f}) circle (0.065);\n"
        if moyennes:
            s += f"\\draw[otOrange!80!black,line width=1.2pt] ({X(m):.3f},{y - 0.1}) -- ({X(m):.3f},{y + 0.62});\n"
    yb = -1.1 * (nl - 1)
    v = vmin
    while v <= vmax + 1e-9:
        s += f"\\draw[otInk!70,line width=0.5pt] ({X(v):.3f},{yb}) -- ({X(v):.3f},{yb - 0.08});\n\\node[leg,anchor=north] at ({X(v):.3f},{yb - 0.1}) {{${fr(v, nd)}$}};\n"
        v += pas_grad
    s += f"\\node[leg,anchor=north west] at ({larg + 0.45},{yb - 0.1}) {{{titre}}};\n"
    if ref is not None:
        s += f"\\draw[red!65!black,line width=1pt,dash pattern=on 3pt off 2pt] ({X(ref):.3f},{yb - 0.05}) -- ({X(ref):.3f},0.95);\n"
        s += f"\\node[legR,anchor=south] at ({X(ref):.3f},0.97) {{{ref_nom}}};\n"
    if note:
        s += f"\\node[legG,anchor=north west,align=left] at (-1.9,{yb - 0.65}) {{{note}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en10_histo"] = axe_points([("", G10)], 9.76, 9.88, pas_grad=0.02, titre="$g$ (m/s²)")
FIGURES["ex10_cor"] = axe_points([("", G10)], 9.76, 9.88, pas_grad=0.02, titre="$g$ (m/s²)", moyennes=True, intervalle=True)
FIGURES["en2_pendule"] = axe_points([("", T_PEND)], 1.97, 2.04, pas_grad=0.01, titre="$T$ (s)")
FIGURES["ex2_cor"] = axe_points([("", T_PEND)], 1.97, 2.04, pas_grad=0.01, titre="$T$ (s)", moyennes=True, intervalle=True)
NOTE6 = "les dix résultats des cellules valent $0{,}451$ ou $0{,}452$ s :\\\\à cette échelle, leurs points se superposent"
FIGURES["en6_methodes"] = axe_points([("chronomètre", MANUEL), ("cellules", CELLULE)], 0.35, 0.57, larg=6.0,
                                     pas_grad=0.05, titre="$t$ (s)", note=NOTE6)
FIGURES["ex6_cor"] = axe_points([("chronomètre", MANUEL), ("cellules", CELLULE)], 0.35, 0.57, larg=6.0, pas_grad=0.05,
                                titre="$t$ (s)", moyennes=True, ref=sqrt(2 * 1.000 / 9.81), ref_nom="valeur attendue", note=NOTE6)
FIGURES["en11_titrage"] = axe_points([("", VE)], 12.2, 12.9, pas_grad=0.1, nd=1, titre="$V_E$ (mL)")
FIGURES["ex11_cor"] = axe_points([("", VE)], 12.2, 12.9, pas_grad=0.1, nd=1, titre="$V_E$ (mL)", moyennes=True, intervalle=True)


# ====================================================================== lecture d'une graduation
def thermometre(cor=False):
    """Cours : lecture d'un thermomètre gradué en degrés, colonne arrêtée entre 20 et 21 °C, plus près de 21."""
    s = "\\begin{tikzpicture}\n"
    k = 0.7                         # cm par degré
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.6pt,rounded corners=2pt] (-0.25,-0.3) rectangle (0.25,{6 * k + 0.3:.3f});\n"
    s += "\\filldraw[fill=red!70!black,draw=otInk!70,line width=0.6pt] (0,-0.62) circle (0.34);\n"
    s += f"\\fill[red!70!black] (-0.07,-0.4) rectangle (0.07,{(20.8 - 17) * k:.3f});\n"
    for t in range(17, 24):
        y = (t - 17) * k
        s += f"\\draw[otInk,line width=0.6pt] (0.25,{y:.3f}) -- (0.6,{y:.3f});\n\\node[leg,anchor=west] at (0.65,{y:.3f}) {{{t}}};\n"
        if t < 23:
            s += f"\\draw[otInk,line width=0.4pt] (0.25,{y + k / 2:.3f}) -- (0.45,{y + k / 2:.3f});\n" if False else ""
    s += f"\\node[leg,anchor=south] at (0,{6 * k + 0.35:.3f}) {{°C}};\n"
    s += f"\\draw[otOrange!80!black,line width=0.6pt] (-0.25,{(20.8 - 17) * k:.3f}) -- (-0.9,{(20.8 - 17) * k:.3f});\n"
    s += f"\\node[legO,anchor=east,align=right] at (-0.95,{(20.8 - 17) * k:.3f}) {{lecture :\\\\$21$ °C}};\n"
    s += f"\\draw[cote] (1.35,{(20 - 17) * k:.3f}) -- (1.35,{(21 - 17) * k:.3f});\n"
    s += f"\\node[leg,anchor=west,align=left] at (1.45,{(20.5 - 17) * k:.3f}) {{une graduation :\\\\$1$ °C}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_lecture"] = thermometre()


# ====================================================================== comparaison à une valeur de référence
def comparaison():
    s = "\\begin{tikzpicture}\n"
    larg = 6.4
    for i, (x, u, nom) in enumerate(((2.68, 0.02, "mesure 1"), (2.81, 0.03, "mesure 2"))):
        y = -1.2 * i
        X = lambda v: (v - 2.55) / 0.30 * larg
        s += f"\\draw[otInk!50,line width=0.5pt] (0,{y}) -- ({larg},{y});\n"
        s += f"\\fill[otOrange,opacity=0.2] ({X(x - 2 * u):.3f},{y - 0.2}) rectangle ({X(x + 2 * u):.3f},{y + 0.2});\n"
        s += f"\\draw[otNavy,line width=1.2pt] ({X(x - u):.3f},{y}) -- ({X(x + u):.3f},{y});\n"
        s += f"\\draw[otNavy,line width=1.2pt] ({X(x - u):.3f},{y - 0.1}) -- ({X(x - u):.3f},{y + 0.1}) ({X(x + u):.3f},{y - 0.1}) -- ({X(x + u):.3f},{y + 0.1});\n"
        s += f"\\fill[otNavy] ({X(x):.3f},{y}) circle (0.07);\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y}) {{{nom}}};\n"
        z = abs(x - 2.70) / u
        s += f"\\node[{'legV' if z <= 2 else 'legR'},anchor=west] at ({larg + 0.1},{y}) {{$z = {fr(z, 1)}$}};\n"
    X = lambda v: (v - 2.55) / 0.30 * larg
    s += f"\\draw[red!65!black,line width=1pt,dash pattern=on 3pt off 2pt] ({X(2.70):.3f},-1.55) -- ({X(2.70):.3f},0.45);\n"
    s += f"\\node[legR,anchor=south] at ({X(2.70):.3f},0.47) {{valeur de référence}};\n"
    for v in (2.55, 2.60, 2.65, 2.70, 2.75, 2.80, 2.85):
        s += f"\\draw[otInk!70,line width=0.5pt] ({X(v):.3f},-1.6) -- ({X(v):.3f},-1.68);\n\\node[leg,anchor=north] at ({X(v):.3f},-1.7) {{${fr(v)}$}};\n"
    s += "\\draw[otInk!70,line width=0.6pt] (0,-1.6) -- (6.4,-1.6);\n"
    s += "\\node[legG,anchor=north west,align=left] at (-1.4,-2.2) {trait bleu : $x \\pm u(x)$ ; bande orange : $x \\pm 2\\,u(x)$ ;\\\\compatible si la référence est dans la bande ($z \\leq 2$)};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_comparaison"] = comparaison()


# ====================================================================== ex3 : éprouvette graduée
def eprouvette(cor=False):
    """Zoom sur une éprouvette graduée tous les 1 mL ; bas du ménisque sur la graduation 72 mL."""
    s = "\\begin{tikzpicture}\n"
    k = 0.55   # cm par mL
    v0, v1 = 68, 76
    y = lambda v: (v - v0) * k
    s += f"\\fill[otNavy!12] (0,{y(v0) - 0.2:.3f}) rectangle (2.2,{y(72):.3f});\n"
    # ménisque : surface concave, bas sur 72 mL
    s += f"\\fill[otNavy!12] (0,{y(72):.3f}) .. controls (0.25,{y(72):.3f}) and (0.15,{y(72) + 0.0:.3f}) .. (0.02,{y(72) + 0.22:.3f}) -- (0,{y(72) + 0.22:.3f}) -- cycle;\n"
    s += f"\\fill[otNavy!12] (2.2,{y(72):.3f}) .. controls (1.95,{y(72):.3f}) and (2.05,{y(72):.3f}) .. (2.18,{y(72) + 0.22:.3f}) -- (2.2,{y(72) + 0.22:.3f}) -- cycle;\n"
    s += f"\\draw[otNavy,line width=0.8pt] (0,{y(72) + 0.22:.3f}) .. controls (0.15,{y(72):.3f}) and (0.4,{y(72):.3f}) .. (1.1,{y(72):.3f}) .. controls (1.8,{y(72):.3f}) and (2.05,{y(72):.3f}) .. (2.2,{y(72) + 0.22:.3f});\n"
    s += f"\\draw[otInk!70,line width=0.8pt] (0,{y(v0) - 0.2:.3f}) -- (0,{y(v1) + 0.2:.3f}) (2.2,{y(v0) - 0.2:.3f}) -- (2.2,{y(v1) + 0.2:.3f});\n"
    for v in range(v0, v1 + 1):
        lg = 0.9 if v % 2 == 0 else 0.55
        s += f"\\draw[otInk,line width=0.6pt] (0,{y(v):.3f}) -- ({lg},{y(v):.3f});\n"
        if v % 2 == 0:
            s += f"\\node[leg,anchor=west] at ({lg + 0.05},{y(v) + 0.0:.3f}) {{{v}}};\n" if False else ""
            s += f"\\node[leg,anchor=west] at (2.3,{y(v):.3f}) {{{v}}};\n"
    s += f"\\node[leg,anchor=south] at (1.1,{y(v1) + 0.25:.3f}) {{mL}};\n"
    # œil au niveau du bas du ménisque
    s += f"\\draw[otInk!70,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (-1.2,{y(72):.3f}) -- (-0.05,{y(72):.3f});\n"
    s += f"\\node[legG,anchor=east] at (-1.25,{y(72):.3f}) {{œil}};\n"
    if cor:
        s += f"\\draw[cote] (3.0,{y(72):.3f}) -- (3.0,{y(73):.3f});\n"
        s += f"\\node[legO,anchor=west,align=left] at (3.1,{y(72.5):.3f}) {{une graduation : $1$ mL}};\n"
        s += f"\\node[legO,anchor=west,align=left] at (3.1,{y(71.0):.3f}) {{$V = 72{{,}}0 \\pm 0{{,}}3$ mL}};\n"
    s += f"\\node[legG,anchor=north west,align=left] at (-1.6,{y(v0) - 0.35:.3f}) {{zoom sur l'éprouvette ; on lit\\\\le bas du ménisque, œil à sa hauteur}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_eprouvette"] = eprouvette()
FIGURES["ex3_cor"] = eprouvette(cor=True)


# ====================================================================== ex5 : quatre groupes et la référence
def groupes(cor=False):
    s = "\\begin{tikzpicture}\n"
    larg = 6.4
    vmin, vmax = 2.55, 2.90
    X = lambda v: (v - vmin) / (vmax - vmin) * larg
    for i, (nom, x, u) in enumerate(GROUPES5):
        y = -0.75 * i
        if cor:
            s += f"\\fill[otOrange,opacity=0.2] ({X(x - 2 * u):.3f},{y - 0.17:.3f}) rectangle ({X(x + 2 * u):.3f},{y + 0.17:.3f});\n"
        s += f"\\draw[otNavy,line width=1.2pt] ({X(x - u):.3f},{y}) -- ({X(x + u):.3f},{y});\n"
        s += f"\\draw[otNavy,line width=1.2pt] ({X(x - u):.3f},{y - 0.1}) -- ({X(x - u):.3f},{y + 0.1}) ({X(x + u):.3f},{y - 0.1}) -- ({X(x + u):.3f},{y + 0.1});\n"
        s += f"\\fill[otNavy] ({X(x):.3f},{y}) circle (0.07);\n"
        s += f"\\node[leg,anchor=east] at (-0.1,{y}) {{groupe {nom}}};\n"
        if cor:
            z = abs(x - REF5) / u
            s += f"\\node[{'legV' if z <= 2 else 'legR'},anchor=west] at ({larg + 0.1},{y}) {{$z = {fr(z + 1e-9, 2)}$}};\n"
    yb = -0.75 * (len(GROUPES5) - 1) - 0.45
    s += f"\\draw[red!65!black,line width=1pt,dash pattern=on 3pt off 2pt] ({X(REF5):.3f},{yb}) -- ({X(REF5):.3f},0.45);\n"
    s += f"\\node[legR,anchor=south] at ({X(REF5):.3f},0.47) {{référence : $2{{,}}70$}};\n"
    s += f"\\draw[otInk!70,line width=0.6pt] (0,{yb}) -- ({larg},{yb});\n"
    v = vmin
    while v <= vmax + 1e-9:
        s += f"\\draw[otInk!70,line width=0.5pt] ({X(v):.3f},{yb}) -- ({X(v):.3f},{yb - 0.08});\n\\node[leg,anchor=north] at ({X(v):.3f},{yb - 0.1}) {{${fr(v)}$}};\n"
        v += 0.05
    s += f"\\node[leg,anchor=north west] at ({larg + 0.45},{yb - 0.1}) {{$\\rho$ (g/cm³)}};\n"
    txt = "trait : $\\rho \\pm u$ ; bande orange : $\\rho \\pm 2u$" if cor else "chaque trait : résultat $\\rho \\pm u(\\rho)$ d'un groupe"
    s += f"\\node[legG,anchor=north west] at (-1.5,{yb - 0.6}) {{{txt}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en5_groupes"] = groupes()
FIGURES["ex5_cor"] = groupes(cor=True)


# ====================================================================== ex7 : règle
X1, X2 = 12, 95     # lectures en mm


def regle(cor=False):
    k = 0.075   # cm par mm
    s = "\\begin{tikzpicture}\n"
    s += f"\\filldraw[fill=otInk!5,draw=otInk!70,line width=0.6pt] (-0.2,0) rectangle ({100 * k + 0.2:.3f},-0.95);\n"
    for mm in range(0, 101):
        lg = 0.42 if mm % 10 == 0 else (0.3 if mm % 5 == 0 else 0.18)
        s += f"\\draw[otInk,line width=0.35pt] ({mm * k:.4f},0) -- ({mm * k:.4f},{-lg});\n"
        if mm % 10 == 0:
            s += f"\\node[leg,anchor=north] at ({mm * k:.4f},-0.42) {{{mm // 10}}};\n"
    s += f"\\node[leg,anchor=north] at ({100 * k + 0.8:.3f},-0.42) {{cm}};\n"
    # tige mesurée posée sur la règle
    s += f"\\filldraw[fill=otOrange!55,draw=otOrange!80!black,line width=0.6pt] ({X1 * k:.4f},0.05) rectangle ({X2 * k:.4f},0.35);\n"
    s += f"\\node[leg,anchor=south] at ({(X1 + X2) / 2 * k:.3f},0.4) {{tige}};\n"
    if cor:
        for x, nom in ((X1, "$x_1 = 12$ mm"), (X2, "$x_2 = 95$ mm")):
            s += f"\\draw[otNavy,line width=0.6pt,dash pattern=on 2pt off 1.5pt] ({x * k:.4f},-1.0) -- ({x * k:.4f},-1.35);\n"
            s += f"\\node[legN,anchor=north] at ({x * k:.4f},-1.35) {{{nom}}};\n"
        s += f"\\draw[cote] ({X1 * k:.4f},0.95) -- ({X2 * k:.4f},0.95);\n\\node[leg,anchor=south] at ({(X1 + X2) / 2 * k:.3f},0.97) {{$L = x_2 - x_1 = 83$ mm}};\n"
    s += f"\\node[legG,anchor=north west] at (-0.2,{-1.95 if cor else -1.15}) {{règle graduée en millimètres (agrandie)}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en7_regle"] = regle()
FIGURES["ex7_cor"] = regle(cor=True)


# ====================================================================== ex8 : préparation d'une solution
def solution(cor=False):
    s = "\\begin{tikzpicture}\n"
    # balance
    s += "\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt,rounded corners=2pt] (0,0) rectangle (2.4,0.7);\n"
    s += "\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] (0.4,0.7) rectangle (2.0,0.8);\n"
    s += "\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] (0.55,0.12) rectangle (1.85,0.5);\n"
    s += "\\node[font=\\otRegular\\fontsize{10}{12}\\selectfont] at (1.2,0.31) {$1{,}17$ g};\n"
    s += "\\filldraw[fill=white,draw=otInk!60,line width=0.5pt] (0.85,0.8) -- (0.72,1.05) -- (1.68,1.05) -- (1.55,0.8) -- cycle;\n"
    s += "\\node[leg,anchor=north] at (1.2,-0.05) {balance};\n"
    # fiole jaugée 100 mL
    x0 = 4.2
    # solution jusqu'au trait de jauge (bas du ménisque sur le trait), puis contour de la fiole
    s += (f"\\fill[otNavy!12] ({x0 - 0.12},2.0) -- ({x0 - 0.12},1.25) .. controls ({x0 - 0.9},1.05) and ({x0 - 0.95},0.0) .. ({x0 - 0.6},0.0) "
          f"-- ({x0 + 0.6},0.0) .. controls ({x0 + 0.95},0.0) and ({x0 + 0.9},1.05) .. ({x0 + 0.12},1.25) -- ({x0 + 0.12},2.0) -- cycle;\n")
    s += (f"\\draw[otInk!70,line width=0.7pt] ({x0 - 0.12},2.4) -- ({x0 - 0.12},1.25) .. controls ({x0 - 0.9},1.05) and ({x0 - 0.95},0.0) .. ({x0 - 0.6},0.0) "
          f"-- ({x0 + 0.6},0.0) .. controls ({x0 + 0.95},0.0) and ({x0 + 0.9},1.05) .. ({x0 + 0.12},1.25) -- ({x0 + 0.12},2.4);\n")
    s += f"\\draw[otInk,line width=0.7pt] ({x0 - 0.2},2.0) -- ({x0 + 0.2},2.0);\n"
    s += f"\\draw[otInk!60,line width=0.5pt] ({x0 + 0.25},2.0) -- ({x0 + 0.7},2.15);\n\\node[leg,anchor=west] at ({x0 + 0.72},2.15) {{trait de jauge}};\n"
    s += f"\\node[leg,anchor=north] at ({x0},-0.05) {{fiole jaugée de $100{{,}}0$ mL}};\n"
    if cor:
        s += "\\node[legO,anchor=south] at (1.2,1.15) {$u(m) = 0{,}01$ g};\n"
        s += f"\\node[legO,anchor=west] at ({x0 + 0.9},0.8) {{$u(V) = 0{{,}}08$ mL}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en8_solution"] = solution()
FIGURES["ex8_cor"] = solution(cor=True)


# ====================================================================== ex9 : pendule simple
L9, UL9, T10, UT10 = 0.995, 0.003, 20.05, 0.10


def pendule(cor=False):
    from math import sin, cos, radians
    s = "\\begin{tikzpicture}\n"
    s += "\\fill[pattern=north east lines,pattern color=otInk!60] (-1.2,0) rectangle (1.2,0.18);\n\\draw[otInk,line width=0.8pt] (-1.2,0) -- (1.2,0);\n"
    Lc = 3.2
    a = radians(14)
    xb, yb = Lc * sin(a), -Lc * cos(a)
    # position d'équilibre (fil vertical) : c'est sur elle que l'on cote L
    s += f"\\draw[otInk,line width=0.7pt] (0,0) -- (0,{-Lc:.3f});\n"
    s += f"\\shade[ball color=otNavy!70] (0,{-Lc:.3f}) circle (0.17);\n"
    # position écartée (une extrémité de l'oscillation), en pointillés
    s += f"\\draw[otInk!55,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (0,0) -- ({xb:.3f},{yb:.3f});\n"
    s += f"\\draw[otInk!55,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({xb:.3f},{yb:.3f}) circle (0.17);\n"
    s += f"\\draw[otInk!70,line width=0.5pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] (0,0) ++(-90:{Lc + 0.4:.3f}) arc[start angle=-90,end angle=-76,radius={Lc + 0.4:.3f}];\n"
    s += f"\\draw[cote] (-0.6,0) -- (-0.6,{-Lc:.3f});\n\\node[leg,anchor=east] at (-0.65,{-Lc / 2:.3f}) {{$L$}};\n"
    s += f"\\draw[otInk!50,line width=0.4pt] (-0.7,{-Lc:.3f}) -- (-0.2,{-Lc:.3f});\n"
    s += f"\\node[leg,anchor=west,align=left] at (1.4,-1.2) {{$L = 99{{,}}5$ cm\\\\$10$ oscillations :\\\\$20{{,}}05$ s}};\n"
    if cor:
        g = 4 * pi ** 2 * L9 / (T10 / 10) ** 2
        s += f"\\node[legO,anchor=west,align=left] at (1.4,-2.6) {{calcul : $g = {fr(g)}$ m/s²\\\\résultat : $g = {fr(g, 1)} \\pm 0{{,}}1$ m/s²}};\n"
    s += (f"\\node[legG,anchor=north west,align=left] at (-1.4,{-Lc - 0.75:.3f}) {{$L$ : du point d'attache au centre de la bille ;\\\\"
          "en pointillés : position écartée};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en9_pendule"] = pendule()
FIGURES["ex9_cor"] = pendule(cor=True)


# ====================================================================== ex12 : vitesse du son, deux micros
D12, UD12, DT12, UDT12 = 1.020, 0.005, 2.98, 0.02   # m, m, ms, ms


def son(cor=False):
    s = "\\begin{tikzpicture}\n"
    # montage
    s += "\\filldraw[fill=otInk!25,draw=otInk!70,line width=0.6pt] (0,1.55) rectangle (0.5,2.15);\n\\node[leg,anchor=north] at (0.25,1.5) {haut-parleur};\n"
    for x, nom in ((1.8, "micro 1"), (5.8, "micro 2")):
        s += f"\\filldraw[fill=otNavy!60,draw=otInk,line width=0.5pt] ({x - 0.1},1.75) rectangle ({x + 0.1},1.95);\n\\draw[otInk,line width=0.6pt] ({x},1.75) -- ({x},1.35);\n"
        s += f"\\node[leg,anchor=south] at ({x},1.97) {{{nom}}};\n"
    for r_ in (0.25, 0.4, 0.55):
        s += f"\\draw[otInk!40,line width=0.5pt] ({0.5 + r_ * 0.3:.2f},1.85) ++(-30:{r_:.2f}) arc[start angle=-30,end angle=30,radius={r_:.2f}];\n"
    s += "\\draw[cote] (1.8,1.2) -- (5.8,1.2);\n\\node[leg,anchor=north] at (3.8,1.15) {$d = 1{,}020$ m};\n"
    # oscillogramme
    y1, y2 = -0.6, -1.7
    k = 1.2   # cm par ms
    from math import sin, pi as PI, exp
    for y, t0, nom in ((y1, 0.4, "voie 1"), (y2, 0.4 + DT12, "voie 2")):
        s += f"\\draw[otInk!50,line width=0.4pt] (0,{y}) -- (6.4,{y});\n\\node[leg,anchor=east] at (-0.1,{y}) {{{nom}}};\n"
        pts = []
        for i in range(0, 321):
            t = i * 5.2 / 320
            a = 0.0 if t < t0 else 0.32 * exp(-(t - t0) / 0.9) * sin(2 * PI * (t - t0) / 0.25)
            pts.append(f"({t * k:.3f},{y + a:.3f})")
        s += f"\\draw[otNavy,line width=0.7pt] " + " -- ".join(pts) + ";\n"
        s += f"\\draw[otOrange!80!black,line width=0.5pt,dash pattern=on 2pt off 1.5pt] ({t0 * k:.3f},{y + 0.42}) -- ({t0 * k:.3f},{y - 0.42});\n"
    s += f"\\draw[cote] ({0.4 * k:.3f},{y2 - 0.55}) -- ({(0.4 + DT12) * k:.3f},{y2 - 0.55});\n\\node[leg,anchor=north] at ({(0.4 + DT12 / 2) * k:.3f},{y2 - 0.6}) {{$\\Delta t$}};\n"
    s += f"\\node[legG,anchor=north west] at (0,{y2 - 1.1}) {{oscillogramme : $1{{,}}0$ ms par division horizontale}};\n"
    for i in range(0, 6):
        s += f"\\draw[otInk!25,line width=0.3pt] ({i * k:.2f},{y1 + 0.45}) -- ({i * k:.2f},{y2 - 0.45});\n"
    if cor:
        s += f"\\node[legO,anchor=north west] at (0,{y2 - 1.55}) {{$\\Delta t = 2{{,}}98$ ms ; $c = \\dfrac{{d}}{{\\Delta t}} = 342$ m/s}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en12_son"] = son()
FIGURES["ex12_cor"] = son(cor=True)


# ====================================================================== reprise du 27/11 (audit)
# L'énoncé de l'exercice 3 donnait la réponse de la question 1 (œil à la hauteur du bas du ménisque) :
# énoncé sans l'œil ni la consigne ; la consigne passe dans un schéma du corrigé de la question 1.
_e = eprouvette()
_oeil = ("\\draw[otInk!70,line width=0.5pt,dash pattern=on 2pt off 1.5pt] (-1.2,2.200) -- (-0.05,2.200);\n"
         "\\node[legG,anchor=east] at (-1.25,2.200) {œil};\n")
_leg = "{zoom sur l'éprouvette ; on lit\\\\le bas du ménisque, œil à sa hauteur}"
assert _e.count(_oeil) == 1 and _e.count(_leg) == 1
FIGURES["en3_eprouvette"] = _e.replace(_oeil, "").replace(_leg, "{zoom sur la zone de lecture\\\\de l'éprouvette}")
FIGURES["ex3_oeil_cor"] = _e.replace(_leg, "{œil à la hauteur du bas du ménisque :\\\\on lit le bas de la surface courbe}")
