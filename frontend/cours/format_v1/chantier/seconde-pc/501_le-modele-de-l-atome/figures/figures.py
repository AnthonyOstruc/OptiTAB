# -*- coding: utf-8 -*-
"""Figures de la notion « Le modèle de l'atome » (Seconde, physique-chimie).

Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]
Les données (compositions des noyaux, configurations, positions dans le tableau) sont calculées ici
et relues par verif_501.py. Code couleur constant : proton rouge, neutron gris, électron bleu.
Les atomes sont dessinés sans respecter l'échelle (le noyau serait 100 000 fois plus petit) : c'est écrit.
"""
import math

PREAMBULE_EXTRA = r"""
\usepackage[version=4]{mhchem}
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legV/.style={leg,text=otGreenDark},
  legR/.style={leg,text=red!65!black},
  gros/.style={leg,font=\otRegular\fontsize{14}{16}\selectfont},
  rappel/.style={otMuted,line width=0.45pt},
  fl/.style={otGreenDark,line width=1.0pt,-{Stealth[length=2.3mm]}},
  palpha/.style={red!70!black,line width=0.9pt,-{Stealth[length=2.0mm]}},
}
"""

FIGURES = {}

PROTON, NEUTRON, ELECTRON = "red!60", "otInk!28", "otNavy"


def tikz(*blocs):
    return "\\begin{tikzpicture}\n" + "".join(blocs) + "\\end{tikzpicture}"


def fr(x, nd=2):
    return f"{x:.{nd}f}".replace(".", "{,}")


# ====================================================================== données
SYMBOLES = {1: "H", 2: "He", 3: "Li", 4: "Be", 5: "B", 6: "C", 7: "N", 8: "O", 9: "F", 10: "Ne",
            11: "Na", 12: "Mg", 13: "Al", 14: "Si", 15: "P", 16: "S", 17: "Cl", 18: "Ar"}
SOUS = [("1s", 2), ("2s", 2), ("2p", 6), ("3s", 2), ("3p", 6)]
COLONNES = ["1", "2", "13", "14", "15", "16", "17", "18"]


def configuration(Z):
    """Liste [(sous-couche, nombre d'électrons)] à l'état fondamental, Z ≤ 18."""
    res, reste = [], Z
    for nom, cap in SOUS:
        n = min(reste, cap)
        if n > 0:
            res.append((nom, n))
        reste -= n
    return res


def config_tex(Z):
    return "$" + "\\,".join(f"{nom}^{{{n}}}" for nom, n in configuration(Z)) + "$"


def position(Z):
    """(période, indice de colonne 0 à 7 dans COLONNES)."""
    if Z <= 2:
        return 1, (0 if Z == 1 else 7)
    if Z <= 10:
        return 2, Z - 3
    return 3, Z - 11


def valence(Z):
    """Électrons de la couche externe (n le plus grand)."""
    conf = configuration(Z)
    nmax = max(int(nom[0]) for nom, _ in conf)
    return sum(n for nom, n in conf if int(nom[0]) == nmax)


# ====================================================================== noyau, nuage, légende
def noyau(x, y, Z, N, r=0.13, c=None):
    """Nucléons disposés en tournesol (sans recouvrement) ; protons répartis régulièrement parmi les A nucléons."""
    A = Z + N
    c = c or r * 1.22
    s = ""
    for k in range(A):
        rho = c * math.sqrt(k + 0.5)
        th = math.radians(137.508 * k)
        est_p = (k + 1) * Z // A > k * Z // A
        s += f"\\shade[ball color={PROTON if est_p else NEUTRON}] ({x + rho * math.cos(th):.3f},{y + rho * math.sin(th):.3f}) circle ({r});\n"
    return s


def compte_noyau(Z, N):
    """Nombre de protons et de neutrons réellement dessinés par noyau() (relu par la vérification)."""
    A = Z + N
    p = sum(1 for k in range(A) if (k + 1) * Z // A > k * Z // A)
    return p, A - p


def nuage(x, y, R, ne):
    s = f"\\shade[inner color=otNavy!16,outer color=otNavy!3] ({x},{y}) circle ({R});\n"
    s += f"\\draw[otNavy!35,line width=0.4pt,dash pattern=on 2pt off 2pt] ({x},{y}) circle ({R});\n"
    for k in range(ne):
        a = math.radians(30 + 300 * (k + 0.5) / ne)     # électrons hors du secteur droit (pointillés du zoom)
        rr = R * (0.5 + 0.3 * (k % 2))
        s += f"\\fill[{ELECTRON}] ({x + rr * math.cos(a):.3f},{y + rr * math.sin(a):.3f}) circle (0.06);\n"
    return s


def legende(x, y, noms, pas=None):
    """Échantillons proton / neutron / électron suivis de leur nom, sur une ligne."""
    s = ""
    pas = pas or [2.6, 2.6]
    xs = [x, x + pas[0], x + pas[0] + pas[1]]
    for (xx, nom, coul) in zip(xs, noms, [PROTON, NEUTRON, None]):
        if coul:
            s += f"\\shade[ball color={coul}] ({xx:.2f},{y:.2f}) circle (0.12);\n"
        else:
            s += f"\\fill[{ELECTRON}] ({xx:.2f},{y:.2f}) circle (0.06);\n"
        s += f"\\node[leg,anchor=west] at ({xx + 0.18:.2f},{y:.2f}) {{{nom}}};\n"
    return s


def atome_zoom(Z, N, noms, titre_atome, titre_noyau, xz=3.9):
    """Atome (nuage + noyau minuscule) et, à droite, le noyau agrandi."""
    s = "\\begin{tikzpicture}\n"
    s += nuage(0, 0, 1.4, Z)
    s += f"\\shade[ball color={PROTON}] (0,0) circle (0.07);\n"
    s += "\\draw[otMuted,line width=0.5pt] (0,0) circle (0.16);\n"
    Rz = 0.95
    for sg in (1, -1):
        s += f"\\draw[otMuted,line width=0.45pt,dash pattern=on 2pt off 2pt] (0.05,{0.15 * sg:.2f}) -- ({xz - Rz * math.cos(math.radians(30)):.3f},{Rz * 0.5 * sg:.3f});\n"
    s += f"\\filldraw[fill=white,draw=otMuted,line width=0.6pt] ({xz},0) circle ({Rz});\n"
    s += noyau(xz, 0, Z, N, r=0.15, c=0.19)
    s += f"\\node[legG,anchor=south] at ({xz},{Rz + 0.08:.2f}) {{noyau agrandi}};\n"
    s += f"\\node[leg,anchor=north] at (0,-1.5) {{{titre_atome}}};\n"
    s += f"\\node[leg,anchor=north] at ({xz},-1.05) {{{titre_noyau}}};\n"
    s += legende(-1.2, -2.6, noms)
    s += "\\node[legG,anchor=north west] at (-1.4,-2.9) {échelle non respectée : le noyau est environ\\\\$100\\,000$ fois plus petit que l’atome};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_atome"] = atome_zoom(6, 6, ["proton", "neutron", "électron"],
                                "atome de carbone :\\\\environ $10^{-10}$ m", "noyau : 6 protons,\\\\6 neutrons ; $10^{-15}$ m")


# ====================================================================== échelle des tailles
def tailles():
    s = "\\begin{tikzpicture}\n"
    s += "\\draw[otInk!70,line width=0.8pt,-{Stealth[length=2.2mm]}] (-0.2,0) -- (7.5,0);\n"
    for k in range(8):
        s += f"\\draw[otInk!70,line width=0.6pt] ({k},0.08) -- ({k},-0.08);\n"
        s += f"\\node[leg,anchor=north] at ({k},-0.12) {{$10^{{{-16 + k}}}$}};\n"
    s += "\\node[leg,anchor=west] at (7.55,0) {m};\n"
    for x, nom in ((1, "noyau"), (6, "atome")):
        s += f"\\draw[otNavy,line width=0.7pt] ({x},0.1) -- ({x},1.0);\n"
        s += f"\\fill[otNavy] ({x},0) circle (0.07);\n"
        s += f"\\node[legN,anchor=south] at ({x},1.02) {{{nom}}};\n"
    s += "\\draw[otGreenDark,line width=0.9pt,{Stealth[length=2.2mm]}-{Stealth[length=2.2mm]}] (1.05,0.5) -- (5.95,0.5);\n"
    s += "\\node[legV,anchor=south] at (3.5,0.56) {$\\times\\,100\\,000 = \\times\\,10^5$};\n"
    s += "\\node[legG,anchor=north west,align=left] at (-0.3,-0.75) {échelle logarithmique : chaque graduation\\\\correspond à une taille $10$ fois plus grande};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_tailles"] = tailles()


# ====================================================================== sous-couches (échelle de remplissage)
def couches(Z, remplir=True, valence_txt=None, config=True, titre=None):
    w, h, dy = 0.34, 0.34, 0.72
    s = "\\begin{tikzpicture}\n"
    reste = Z
    for i, (nom, cap) in enumerate(SOUS):
        y = dy * i
        n = min(reste, cap) if remplir else 0
        reste -= min(reste, cap)
        s += f"\\node[leg,anchor=east] at (-0.1,{y + h / 2:.2f}) {{${nom}$}};\n"
        for k in range(cap):
            s += f"\\draw[otInk!60,line width=0.5pt] ({k * w:.2f},{y:.2f}) rectangle ({(k + 1) * w:.2f},{y + h:.2f});\n"
            if k < n:
                s += f"\\fill[{ELECTRON}] ({(k + 0.5) * w:.3f},{y + h / 2:.3f}) circle (0.075);\n"
        txt = f"{n} électron{'s' if n > 1 else ''}" if remplir else f"{cap} places"
        s += f"\\node[legG,anchor=west] at ({6 * w + 0.15:.2f},{y + h / 2:.2f}) {{{txt}}};\n"
    # couches n = 1, 2, 3 (repères à droite)
    xb = 6 * w + 2.4
    for n, (i0, i1) in ((1, (0, 0)), (2, (1, 2)), (3, (3, 4))):
        y0, y1 = dy * i0, dy * i1 + h
        s += f"\\draw[otNavy,line width=0.7pt] ({xb - 0.08:.2f},{y0:.2f}) -- ({xb:.2f},{y0:.2f}) -- ({xb:.2f},{y1:.2f}) -- ({xb - 0.08:.2f},{y1:.2f});\n"
        s += f"\\node[legN,anchor=west] at ({xb + 0.05:.2f},{(y0 + y1) / 2:.2f}) {{couche $n = {n}$}};\n"
    # ordre de remplissage
    s += f"\\draw[otOrange!85!black,line width=0.9pt,-{{Stealth[length=2.2mm]}}] (-0.85,0) -- (-0.85,{dy * 4 + h:.2f});\n"
    s += f"\\node[legO,rotate=90,anchor=south] at (-0.9,{(dy * 4 + h) / 2:.2f}) {{ordre de remplissage}};\n"
    if titre:
        s += f"\\node[leg,anchor=south west] at (-1.4,{dy * 4 + h + 0.15:.2f}) {{{titre}}};\n"
    if config and remplir:
        s += f"\\node[legN,anchor=north west] at (-1.4,-0.2) {{configuration : {config_tex(Z)}}};\n"
    if valence_txt:
        s += f"\\node[legV,anchor=north west] at (-1.4,{-0.75 if config else -0.2}) {{{valence_txt}}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_couches"] = couches(11, titre="sodium, $Z = 11$ : $11$ électrons",
                               valence_txt="couche externe $n = 3$ : $1$ électron de valence")


# ====================================================================== tableau périodique (Z de 1 à 18)
FAMILLES = {"alcalins": ([3, 11], "otOrange!32"), "halogènes": ([9, 17], "green!22"), "gaz nobles": ([2, 10, 18], "otNavy!16")}


def couleur(Z):
    for _, (zs, c) in FAMILLES.items():
        if Z in zs:
            return c
    return "white"


def tableau(contenu, colonnes=range(8), pas=0.9, couleurs=False, entetes=True, legende_fam=False, sous=None, vert=()):
    """contenu : {Z: (haut, centre)} ; cases vides dessinées pour les autres éléments des colonnes choisies.
    sous : {indice de colonne: texte écrit sous la colonne} ; vert : Z dont le contenu est écrit en vert."""
    c = pas if pas < 1.2 else 0.9
    cols = list(colonnes)
    xs = {j: k * pas for k, j in enumerate(cols)}
    s = "\\begin{tikzpicture}\n"
    for Z in range(1, 19):
        p, j = position(Z)
        if j not in xs:
            continue
        X, Y = xs[j], -(p - 1) * 0.9
        fill = couleur(Z) if couleurs else "white"
        s += f"\\filldraw[fill={fill},draw=otInk!55,line width=0.5pt] ({X:.2f},{Y:.2f}) rectangle ({X + c:.2f},{Y - 0.9:.2f});\n"
        if Z in contenu:
            haut, centre = contenu[Z]
            style = "legV" if Z in vert else "leg"
            if haut:
                s += f"\\node[{'legV' if Z in vert else 'legG'},font=\\otRegular\\fontsize{{8}}{{9}}\\selectfont,anchor=north west] at ({X + 0.03:.2f},{Y - 0.02:.2f}) {{{haut}}};\n"
            s += f"\\node[{style}] at ({X + c / 2:.2f},{Y - 0.52:.2f}) {{{centre}}};\n"
    if entetes:
        for j in cols:
            s += f"\\node[legG,anchor=south] at ({xs[j] + c / 2:.2f},0.02) {{{COLONNES[j]}}};\n"
        for p in (1, 2, 3):
            s += f"\\node[legG,anchor=east] at (-0.08,{-(p - 1) * 0.9 - 0.45:.2f}) {{{p}}};\n"
        s += "\\node[legG,anchor=east] at (-0.08,0.2) {colonne};\n"
        s += "\\node[legG,rotate=90,anchor=south] at (-0.45,-1.35) {période};\n"
    if sous:
        for j, txt in sous.items():
            s += f"\\node[legV,anchor=north] at ({xs[j] + c / 2:.2f},-2.85) {{{txt}}};\n"
    if legende_fam:
        y = -3.45
        for k, (nom, (_, col)) in enumerate(FAMILLES.items()):
            x = 0.0 + 2.55 * k
            s += f"\\filldraw[fill={col},draw=otInk!55,line width=0.5pt] ({x:.2f},{y:.2f}) rectangle ({x + 0.35:.2f},{y - 0.35:.2f});\n"
            s += f"\\node[leg,anchor=west] at ({x + 0.42:.2f},{y - 0.175:.2f}) {{{nom}}};\n"
        s += f"\\node[legG,anchor=north west] at (-0.5,{y - 0.5:.2f}) {{l’hydrogène, en colonne 1, n’est pas un alcalin}};\n"
    return s + "\\end{tikzpicture}"


TOUS = {Z: (str(Z), SYMBOLES[Z]) for Z in range(1, 19)}
FIGURES["c_tableau"] = tableau(TOUS, couleurs=True, legende_fam=True)


# ====================================================================== exercice 1 : constituants (lithium 7)
Z1, N1 = 3, 4
FIGURES["en1_lithium"] = atome_zoom(Z1, N1, ["particule a", "particule b", "particule c"],
                                    "atome de lithium", "son noyau")
FIGURES["ex1_cor"] = atome_zoom(Z1, N1, ["a : proton", "b : neutron", "c : électron"],
                                "$3$ électrons", "$3$ protons et\\\\$4$ neutrons")


# ====================================================================== exercice 2 : écriture conventionnelle
NOYAUX2 = [("O", 8, 16), ("Ca", 20, 40), ("Cl", 17, 35), ("Fe", 26, 56)]


def cartes(cor=False):
    s = "\\begin{tikzpicture}\n"
    for i, (sym, Z, A) in enumerate(NOYAUX2):
        x = 2.0 * i
        s += f"\\filldraw[fill=otNavy!5,draw=otNavy,line width=0.7pt,rounded corners=4pt] ({x - 0.75:.2f},-0.6) rectangle ({x + 0.75:.2f},0.6);\n"
        s += f"\\node[gros] at ({x:.2f},0) {{\\ce{{^{{{A}}}_{{{Z}}}{sym}}}}};\n"
        if cor:
            s += f"\\node[legV,anchor=north] at ({x:.2f},-0.68) {{${Z}$ p\\\\${A - Z}$ n\\\\${Z}$ e$^-$}};\n"
    if cor:
        s += "\\node[legG,anchor=north west] at (-0.75,-2.05) {p : protons ; n : neutrons ; e$^-$ : électrons};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en2_cartes"] = cartes()
FIGURES["ex2_cor"] = cartes(cor=True)


# ====================================================================== exercice 3 : isotopes
NOYAUX3 = [("A", 6, 6), ("B", 7, 7), ("C", 6, 8), ("D", 6, 7)]     # 12C, 14N, 14C, 13C


def noyaux3(cor=False):
    s = "\\begin{tikzpicture}\n"
    for i, (lettre, Z, N) in enumerate(NOYAUX3):
        x = 2.1 * i
        s += noyau(x, 0, Z, N, r=0.13, c=0.175)
        s += f"\\node[leg,anchor=north] at ({x:.2f},-0.9) {{noyau {lettre}}};\n"
        if cor:
            sym = SYMBOLES[Z]
            s += f"\\node[legV,anchor=north] at ({x:.2f},-1.35) {{\\ce{{^{{{Z + N}}}_{{{Z}}}{sym}}}}};\n"
    y = -1.75 if not cor else -2.3
    s += f"\\shade[ball color={PROTON}] (-0.6,{y:.2f}) circle (0.12);\n\\node[leg,anchor=west] at (-0.42,{y:.2f}) {{proton}};\n"
    s += f"\\shade[ball color={NEUTRON}] (1.6,{y:.2f}) circle (0.12);\n\\node[leg,anchor=west] at (1.78,{y:.2f}) {{neutron}};\n"
    if cor:
        s += f"\\node[legV,anchor=west] at (3.6,{y:.2f}) {{A, C, D : isotopes ($Z = 6$)}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en3_noyaux"] = noyaux3()
FIGURES["ex3_cor"] = noyaux3(cor=True)


# ====================================================================== balance (exercices 4)
def balance(x, y, affiche, nom=None):
    s = f"\\filldraw[fill=otInk!15,draw=otInk!70,line width=0.6pt,rounded corners=2pt] ({x - 0.9:.2f},{y:.2f}) rectangle ({x + 0.9:.2f},{y + 0.5:.2f});\n"
    s += f"\\filldraw[fill=otInk!30,draw=otInk!70,line width=0.6pt] ({x - 0.7:.2f},{y + 0.5:.2f}) rectangle ({x + 0.7:.2f},{y + 0.58:.2f});\n"
    s += f"\\filldraw[fill=white,draw=otInk!70,line width=0.5pt] ({x - 0.6:.2f},{y + 0.09:.2f}) rectangle ({x + 0.6:.2f},{y + 0.41:.2f});\n"
    s += f"\\node[font=\\otRegular\\fontsize{{9.5}}{{11}}\\selectfont] at ({x:.2f},{y + 0.25:.2f}) {{{affiche}}};\n"
    if nom:
        s += f"\\node[leg,anchor=north] at ({x:.2f},{y - 0.05:.2f}) {{{nom}}};\n"
    return s


# ====================================================================== exercice 4 : masse d'un atome d'aluminium
M_NUCLEON, M_ELECTRON, E_CHARGE = 1.67e-27, 9.11e-31, 1.60e-19
Z4, A4, M4_FEUILLE = 13, 27, 1.0e-3      # kg


def alu(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += balance(0, 0, "$1{,}0$ g", nom="feuille d’aluminium")
    s += "\\filldraw[fill=otInk!12,draw=otInk!55,line width=0.5pt] (-0.55,0.58) -- (-0.35,0.78) -- (0.1,0.7) -- (0.5,0.8) -- (0.6,0.58) -- cycle;\n"
    s += "\\filldraw[fill=white,draw=otMuted,line width=0.6pt] (3.3,0.9) circle (0.85);\n"
    s += "\\node[gros] at (3.3,0.9) {\\ce{^{27}_{13}Al}};\n"
    s += "\\draw[otMuted,line width=0.45pt,dash pattern=on 2pt off 2pt] (0.3,0.75) -- (2.5,1.15);\n"
    s += "\\node[legG,anchor=north] at (3.3,0.0) {un atome};\n"
    if cor:
        s += ("\\node[legV,anchor=north west,align=left] at (-0.9,-0.75) "
              "{$m_{\\text{atome}} \\approx 27 \\times 1{,}67 \\times 10^{-27} = 4{,}51 \\times 10^{-26}$ kg\\\\"
              "$N = \\dfrac{1{,}0 \\times 10^{-3}}{4{,}51 \\times 10^{-26}} \\approx 2{,}2 \\times 10^{22}$ atomes};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en4_alu"] = alu()
FIGURES["ex4_cor"] = alu(cor=True)


# ====================================================================== exercice 5 : expérience de Rutherford
R5_ATOME, R5_NOYAU = 1.4e-10, 7.0e-15     # m (or)


def rutherford():
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!35,draw=otInk!70,line width=0.6pt] (-0.4,-0.35) rectangle (0.6,0.35);\n"
    s += "\\node[leg,anchor=south,align=center] at (0.1,0.4) {source de\\\\particules $\\alpha$};\n"
    s += "\\draw[palpha] (0.6,0) -- (2.35,0);\n"
    s += "\\fill[otOrange!70] (2.45,-0.9) rectangle (2.55,0.9);\n"
    s += "\\node[leg,anchor=south] at (2.5,0.95) {feuille d’or\\\\très fine};\n"
    s += "\\draw[otInk!45,line width=2.2pt] (2.5,0) ++(-140:2.2) arc[start angle=-140,end angle=140,radius=2.2];\n"
    s += "\\node[legG,anchor=west] at (4.5,-1.55) {écran};\n"
    for dy in (-0.12, 0, 0.12):
        s += f"\\draw[palpha] (2.55,{dy}) -- (4.62,{dy * 1.4:.2f});\n"
    s += "\\draw[palpha] (2.55,0.05) -- ++(35:2.1);\n"
    s += "\\draw[palpha] (2.45,-0.05) -- ++(205:1.95);\n"
    s += "\\node[leg,anchor=west,align=left] at (4.85,0) {la plupart :\\\\pas déviées};\n"
    s += "\\node[leg,anchor=south west,align=left] at (4.45,1.25) {quelques-unes :\\\\déviées};\n"
    s += "\\node[leg,anchor=north east,align=right] at (0.45,-1.0) {très rares :\\\\renvoyées};\n"
    return s + "\\end{tikzpicture}"


def rutherford_cor():
    s = "\\begin{tikzpicture}\n"
    for k, yc in enumerate((1.6, 0.0, -1.6)):
        s += f"\\draw[otNavy!40,line width=0.5pt,dash pattern=on 2pt off 2pt] (2.0,{yc}) circle (0.8);\n"
        s += f"\\fill[otOrange!85!black] (2.0,{yc}) circle (0.05);\n"
    s += "\\node[legG,anchor=west] at (2.85,2.35) {atome d’or};\n"
    s += "\\draw[rappel] (2.05,-0.05) -- (3.0,-0.45);\n\\node[legO,anchor=west] at (3.02,-0.5) {noyau (charge $+$)};\n"
    # trajectoires
    s += "\\draw[palpha] (0,0.55) -- (4.6,0.55);\n"
    s += "\\draw[palpha] (0,-0.95) -- (4.6,-0.95);\n"
    s += "\\draw[palpha] (0,1.9) .. controls (1.5,1.9) and (1.9,2.0) .. (2.4,2.45) -- (3.0,3.05);\n"
    s += "\\draw[palpha] (0,-1.62) -- (1.75,-1.62);\n\\draw[palpha] (1.72,-1.72) -- (0,-1.72);\n"
    s += "\\node[legR,anchor=west,align=left] at (4.7,0.55) {loin des noyaux :\\\\pas de déviation};\n"
    s += "\\node[legR,anchor=west,align=left] at (3.1,3.1) {près d’un noyau :\\\\repoussée};\n"
    s += "\\node[legR,anchor=north west,align=left] at (0,-2.5) {droit sur un noyau : renvoyée};\n"
    s += "\\node[legG,anchor=north west,align=left] at (0,-3.0) {particule $\\alpha$ et noyau sont chargés $+$ : ils se repoussent ;\\\\l’atome est presque vide (échelle non respectée)};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en5_rutherford"] = rutherford()
FIGURES["ex5_cor"] = rutherford_cor()


# ====================================================================== exercice 6 : configurations
Z6 = [6, 12, 16, 18]      # C, Mg, S, Ar
FIGURES["en6_remplissage"] = couches(0, remplir=False, config=False, titre="capacité des sous-couches")
FIGURES["ex6_cor"] = couches(16, titre="soufre, $Z = 16$", valence_txt="couche externe $n = 3$ : $6$ électrons de valence")


# ====================================================================== exercice 7 : position dans le tableau
CASES7 = {"A": 7, "B": 13, "C": 9, "D": 4}       # N, Al, F, Be
FIGURES["en7_grille"] = tableau({Z: ("", l_) for l_, Z in CASES7.items()})
FIGURES["ex7_cor"] = tableau({Z: (f"{l_} : {Z}", SYMBOLES[Z]) for l_, Z in CASES7.items()}, vert=set(CASES7.values()))


# ====================================================================== exercice 8 : familles
COLS8 = [0, 6, 7]
FIGURES["en8_familles"] = tableau(TOUS, colonnes=COLS8, pas=2.5)
FIGURES["ex8_cor"] = tableau(TOUS, colonnes=COLS8, pas=2.5, couleurs=True,
                             sous={0: "alcalins\\\\(sauf H) :\\\\$1$ électron\\\\de valence",
                                   6: "halogènes :\\\\$7$ électrons\\\\de valence",
                                   7: "gaz nobles :\\\\couche\\\\externe\\\\pleine"})


# ====================================================================== exercice 9 : Python (cuivre)
Z9, A9 = 29, 63


def cuivre(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otNavy!5,draw=otNavy,line width=0.7pt,rounded corners=4pt] (-1.25,-0.85) rectangle (1.25,0.85);\n"
    s += "\\node[gros] at (0,0) {\\ce{^{63}_{29}Cu}};\n\\node[legG,anchor=north] at (0,-0.92) {atome de cuivre};\n"
    if not cor:
        s += ("\\node[leg,anchor=west,align=left] at (1.5,0) {masse d’un nucléon : $1{,}67 \\times 10^{-27}$ kg\\\\"
              "masse d’un électron : $9{,}11 \\times 10^{-31}$ kg};\n")
    else:
        s += ("\\node[legV,anchor=west,align=left] at (1.5,0) {$34$ neutrons\\\\"
              "noyau : $1{,}05 \\times 10^{-25}$ kg\\\\électrons : $2{,}64 \\times 10^{-29}$ kg\\\\"
              "le noyau est environ $4\\,000$ fois\\\\plus lourd que les électrons};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en9_cuivre"] = cuivre()
FIGURES["ex9_cor"] = cuivre(cor=True)


# ====================================================================== exercice 10 : atome inconnu
Q10, M10 = 1.92e-18, 4.01e-26      # C, kg


def enquete(cor=False):
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otOrange!6,draw=otOrange!80!black,line width=0.7pt,rounded corners=4pt] (-0.2,-0.2) rectangle (5.6,2.1);\n"
    s += ("\\node[leg,anchor=west,align=left] at (0,0.95) {charge électrique du noyau :\\\\$q = 1{,}92 \\times 10^{-18}$ C\\\\"
          "masse de l’atome :\\\\$m = 4{,}01 \\times 10^{-26}$ kg};\n")
    for k, Z in enumerate(range(10, 15)):
        x = 1.3 * k
        vert = cor and Z == 12
        s += f"\\filldraw[fill={'green!20' if vert else 'white'},draw=otInk!55,line width=0.5pt] ({x:.2f},-0.5) rectangle ({x + 0.9:.2f},-1.4);\n"
        s += f"\\node[legG,font=\\otRegular\\fontsize{{8}}{{9}}\\selectfont,anchor=north west] at ({x + 0.03:.2f},-0.52) {{{Z}}};\n"
        s += f"\\node[leg] at ({x + 0.45:.2f},-1.02) {{{SYMBOLES[Z]}}};\n"
    s += "\\node[legG,anchor=north west] at (-0.2,-1.5) {extrait du tableau périodique\\\\(numéro atomique en haut à gauche)};\n"
    if cor:
        s += ("\\node[legV,anchor=north west,align=left] at (-0.2,-2.5) {$Z = \\dfrac{1{,}92 \\times 10^{-18}}{1{,}60 \\times 10^{-19}} = 12$ : magnésium ;\\\\"
              "$A = \\dfrac{4{,}01 \\times 10^{-26}}{1{,}67 \\times 10^{-27}} \\approx 24$ : \\ce{^{24}_{12}Mg}};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en10_inconnu"] = enquete()
FIGURES["ex10_cor"] = enquete(cor=True)


# ====================================================================== exercice 11 : silicium
Z11, A11, M11_PLAQUE = 14, 28, 2.3e-3    # kg


def panneau():
    s = "\\begin{tikzpicture}\n"
    s += "\\filldraw[fill=otInk!20,draw=otInk!70,line width=0.7pt] (0,0) rectangle (3.0,2.0);\n"
    for i in range(4):
        for j in range(3):
            x, y = 0.12 + 0.72 * i, 0.12 + 0.62 * j
            s += f"\\filldraw[fill=otNavy!75,draw=otInk!40,line width=0.3pt] ({x:.2f},{y:.2f}) rectangle ({x + 0.62:.2f},{y + 0.52:.2f});\n"
    s += "\\node[leg,anchor=north] at (1.5,-0.05) {panneau solaire : cellules\\\\en silicium \\ce{^{28}_{14}Si}};\n"
    # extrait colonne 14
    for k, Z in enumerate((6, 14)):
        y = 1.7 - 0.9 * k
        s += f"\\filldraw[fill=white,draw=otInk!55,line width=0.5pt] (4.2,{y:.2f}) rectangle (5.1,{y - 0.9:.2f});\n"
        s += f"\\node[legG,font=\\otRegular\\fontsize{{8}}{{9}}\\selectfont,anchor=north west] at (4.23,{y - 0.02:.2f}) {{{Z}}};\n"
        s += f"\\node[leg] at (4.65,{y - 0.52:.2f}) {{{SYMBOLES[Z]}}};\n"
    s += "\\node[legG,anchor=south] at (4.65,1.72) {colonne 14};\n"
    return s + "\\end{tikzpicture}"


FIGURES["en11_silicium"] = panneau()
FIGURES["ex11_cor"] = couches(14, titre="silicium, $Z = 14$", valence_txt="couche externe $n = 3$ : $4$ électrons de valence")


# ====================================================================== exercice 12 : néon
ISOTOPES12 = [(20, 90.5), (21, 0.3), (22, 9.2)]    # A, abondance en %
Z12, M12_TUBE = 10, 2.0e-7                          # kg de néon dans le tube


def enseigne():
    s = "\\begin{tikzpicture}\n"
    trace = "(0,0) -- (0,1.4) -- (0.9,0.2) -- (0.9,1.4) .. controls (0.9,1.85) and (1.8,1.85) .. (1.8,1.4) -- (1.8,0.2)"
    s += f"\\draw[otOrange!35,line width=7pt,line cap=round,line join=round] {trace};\n"
    s += f"\\draw[red!75!otOrange,line width=2.6pt,line cap=round,line join=round] {trace};\n"
    s += "\\fill[otInk!70] (-0.08,-0.25) rectangle (0.08,-0.02);\n\\fill[otInk!70] (1.72,-0.02) rectangle (1.88,0.2);\n"
    s += "\\node[leg,anchor=north] at (0.9,-0.35) {tube contenant\\\\$2{,}0 \\times 10^{-4}$ g de néon};\n"
    s += ("\\node[leg,anchor=west,align=left] at (2.6,0.85) {isotopes du néon :\\\\[5pt]"
          "\\ce{^{20}_{10}Ne} : $90{,}5\\ \\%$\\\\[6pt]\\ce{^{21}_{10}Ne} : $0{,}3\\ \\%$\\\\[6pt]\\ce{^{22}_{10}Ne} : $9{,}2\\ \\%$};\n")
    return s + "\\end{tikzpicture}"


FIGURES["en12_neon"] = enseigne()
FIGURES["ex12_cor"] = couches(10, titre="néon, $Z = 10$", valence_txt="couche externe $n = 2$ pleine : $8$ électrons")


# ====================================================================== reprise du 27/11 (audit) : blocs s et p, isotopes, schémas de corrigé
def bloc(Z):
    """'s' ou 'p' : sous-couche de la dernière ligne de la configuration (He : s)."""
    return configuration(Z)[-1][0][1]


def blocs():
    s = "\\begin{tikzpicture}\n"
    c = 0.9
    for Z in range(1, 19):
        p, j = position(Z)
        X, Y = j * c, -(p - 1) * 0.9
        fill = "otOrange!30" if bloc(Z) == "s" else "otNavy!16"
        s += f"\\filldraw[fill={fill},draw=otInk!55,line width=0.5pt] ({X:.2f},{Y:.2f}) rectangle ({X + c:.2f},{Y - 0.9:.2f});\n"
        s += f"\\node[legG,font=\\otRegular\\fontsize{{8}}{{9}}\\selectfont,anchor=north west] at ({X + 0.03:.2f},{Y - 0.02:.2f}) {{{Z}}};\n"
        s += f"\\node[leg] at ({X + c / 2:.2f},{Y - 0.52:.2f}) {{{SYMBOLES[Z]}}};\n"
    for j in range(8):
        s += f"\\node[legG,anchor=south] at ({j * c + c / 2:.2f},0.02) {{{COLONNES[j]}}};\n"
    for p in (1, 2, 3):
        s += f"\\node[legG,anchor=east] at (-0.08,{-(p - 1) * 0.9 - 0.45:.2f}) {{{p}}};\n"
    y = -3.0
    for k, (txt, col) in enumerate((("bloc s : dernière sous-couche $ns$", "otOrange!30"), ("bloc p : dernière sous-couche $np$", "otNavy!16"))):
        s += f"\\filldraw[fill={col},draw=otInk!55,line width=0.5pt] (0,{y - 0.45 * k:.2f}) rectangle (0.35,{y - 0.45 * k - 0.3:.2f});\n"
        s += f"\\node[leg,anchor=west] at (0.42,{y - 0.45 * k - 0.15:.2f}) {{{txt}}};\n"
    s += "\\node[legG,anchor=north west,align=left] at (-0.1,-3.95) {l’hélium ($1s^2$) est du bloc s,\\\\mais il est rangé en colonne $18$ avec les gaz nobles};\n"
    return s + "\\end{tikzpicture}"


def isotopes_h():
    s = "\\begin{tikzpicture}\n"
    for k, (N, nom, ecr) in enumerate(((0, "hydrogène", "$^{1}_{1}\\text{H}$"), (1, "deutérium", "$^{2}_{1}\\text{H}$"), (2, "tritium", "$^{3}_{1}\\text{H}$"))):
        x = 2.3 * k
        s += f"\\draw[otMuted,line width=0.5pt] ({x},0) circle (0.62);\n"
        s += noyau(x, 0, 1, N, r=0.17, c=0.21)
        s += f"\\node[leg,anchor=north] at ({x},-0.7) {{{nom}\\\\{ecr}\\\\$1$ proton\\\\${N}$ neutron{'s' if N > 1 else ''}}};\n"
    for xx, coul, nom in ((-0.3, PROTON, "proton"), (1.9, NEUTRON, "neutron")):
        s += f"\\shade[ball color={coul}] ({xx:.2f},-2.9) circle (0.12);\n\\node[leg,anchor=west] at ({xx + 0.18:.2f},-2.9) {{{nom}}};\n"
    s += "\\node[legG,anchor=north west] at (-0.6,-3.15) {trois isotopes : même $Z = 1$,\\\\nombres de masse différents};\n"
    return s + "\\end{tikzpicture}"


def ecriture_annotee():
    """Ex. 2 Q1 : A en haut (nucléons), Z en bas (protons)."""
    s = "\\begin{tikzpicture}\n"
    s += "\\node[font=\\fontsize{30}{32}\\selectfont,text=otInk] at (0,0) {O};\n"
    s += "\\node[font=\\fontsize{16}{18}\\selectfont,text=otNavy] (A) at (-0.62,0.42) {$16$};\n"
    s += "\\node[font=\\fontsize{16}{18}\\selectfont,text=red!70!black] (Z) at (-0.5,-0.4) {$8$};\n"
    s += "\\draw[otNavy,line width=0.6pt,-{Stealth[length=1.8mm]}] (-2.0,1.1) -- (-0.85,0.6);\n"
    s += "\\node[legN,anchor=east,align=right] at (-2.05,1.1) {nombre de masse $A$ :\\\\nombre de nucléons};\n"
    s += "\\draw[red!70!black,line width=0.6pt,-{Stealth[length=1.8mm]}] (-2.0,-1.1) -- (-0.68,-0.58);\n"
    s += "\\node[legR,anchor=east,align=right] at (-2.05,-1.1) {numéro atomique $Z$ :\\\\nombre de protons};\n"
    s += "\\node[leg,anchor=west,align=left] at (0.6,0) {symbole\\\\de l’élément};\n"
    s += "\\node[legG,anchor=north] at (-1.6,-1.75) {neutrons : $A - Z = 16 - 8 = 8$};\n"
    return s + "\\end{tikzpicture}"


def echelle_or():
    """Ex. 5 Q3 : noyau = bille de 5 mm de rayon, atome = sphère de 100 m de rayon (un stade tient dans son diamètre)."""
    k = 1.0 / 50.0     # cm par m
    R = 100 * k
    s = "\\begin{tikzpicture}\n"
    s += f"\\draw[otNavy!45,line width=0.7pt,dash pattern=on 3pt off 2pt] (0,0) circle ({R:.2f});\n"
    s += f"\\draw[otGreenDark!70,line width=0.6pt] ({-105 / 2 * k:.3f},{-68 / 2 * k:.3f}) rectangle ({105 / 2 * k:.3f},{68 / 2 * k:.3f});\n"
    s += f"\\draw[otGreenDark!70,line width=0.5pt] (0,{-68 / 2 * k:.3f}) -- (0,{-0.12:.3f}) (0,0.12) -- (0,{68 / 2 * k:.3f});\n"
    s += "\\fill[otOrange!85!black] (0,0) circle (0.05);\n"
    s += f"\\draw[otInk!70,line width=0.6pt,{{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] (0,{-R - 0.35:.2f}) -- ({R:.2f},{-R - 0.35:.2f});\n"
    s += f"\\node[leg,anchor=north] at ({R / 2:.2f},{-R - 0.4:.2f}) {{rayon de l’« atome » : $100$ m}};\n"
    s += f"\\draw[rappel] (0.04,0.04) -- ({R + 0.3:.2f},{R * 0.75:.2f});\n"
    s += f"\\node[legO,anchor=west,align=left] at ({R + 0.32:.2f},{R * 0.75:.2f}) {{bille de $5$ mm\\\\de rayon : le noyau}};\n"
    s += f"\\node[legV,anchor=west,align=left] at ({R + 0.32:.2f},{-0.35:.2f}) {{un terrain de football\\\\($105$ m sur $68$ m)\\\\tient dans l’atome}};\n"
    s += f"\\node[legG,anchor=north west] at ({-R:.2f},{-R - 0.95:.2f}) {{échelle : $1$ cm pour $50$ m ; la bille est agrandie}};\n"
    return s + "\\end{tikzpicture}"


FIGURES["c_blocs"] = blocs()
FIGURES["c_isotopes"] = isotopes_h()
FIGURES["ex2_cor0"] = ecriture_annotee()
FIGURES["ex5_cor0"] = echelle_or()
FIGURES["ex11_cor2"] = tableau(TOUS, vert={6, 14}, sous={3: "C et Si :\\\\$4$ électrons\\\\de valence"})
FIGURES["ex12_cor2"] = tableau(TOUS, vert={2, 10, 18}, sous={7: "gaz nobles :\\\\couche externe\\\\pleine"})
