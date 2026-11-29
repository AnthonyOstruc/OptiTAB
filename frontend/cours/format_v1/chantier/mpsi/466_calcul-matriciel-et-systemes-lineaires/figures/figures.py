# -*- coding: utf-8 -*-
"""Figures de la notion 466 « Calcul matriciel et systèmes linéaires » (MPSI / MP2I).

Style des livres OptiTAB (livre MPSI, chapitre 9) : objets en bleu marine,
éléments de réponse en vert (otGreenDark), mises en garde en orange.
Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Toutes les valeurs dessinées (matrices, vecteurs, débits, probabilités…) sont
calculées ou rangées en Python ci-dessous : verif_466.py importe ce fichier et
recontrôle chacune d’elles avec sympy.
Largeur visée ≤ 6,6 cm de dessin (≈ 650 à 700 px avec la marge) : taille réelle
sur téléphone.
"""
from fractions import Fraction as Fr

FIGURES = {}

PREAMBULE_EXTRA = r"""
\colorlet{otNavySoft}{otNavy!12}
\colorlet{otGreenSoft}{otGreen!24}
\colorlet{otOrangeSoft}{otOrange!26}
\colorlet{cA}{otNavy!16}
\colorlet{cB}{otGreen!30}
\colorlet{cC}{otOrange!32}
\tikzset{
  axe/.style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
  grille/.style={otRule!75,line width=0.35pt},
  lab/.style={font=\normalsize,inner sep=1.5pt},
  vecN/.style={otNavy,line width=1.1pt,-{Stealth[length=2.6mm]}},
  vecV/.style={otGreenDark,line width=1.3pt,-{Stealth[length=2.8mm]}},
  vecO/.style={otOrange!85!black,line width=1.1pt,-{Stealth[length=2.6mm]}},
  vecM/.style={otMuted,line width=0.9pt,-{Stealth[length=2.4mm]}},
  fl/.style={otMuted,line width=0.75pt,-{Stealth[length=2.3mm]}},
  noteF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otMuted,align=center},
  noteV/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otGreenDark,align=center},
  noteO/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otOrange!80!black,align=center},
  noteN/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otNavy,align=center},
  titreF/.style={font=\otMedium\fontsize{9}{11}\selectfont,text=otNavy,align=center},
  sommet/.style={circle,draw=otNavy,line width=0.8pt,fill=white,minimum size=6.4mm,inner sep=0pt,font=\normalsize,text=otNavy},
  sommetV/.style={circle,draw=otGreenDark,line width=1pt,fill=otGreenSoft,minimum size=6.4mm,inner sep=0pt,font=\normalsize,text=otGreenDark},
  etat/.style={draw=otNavy,line width=0.8pt,rounded corners=3pt,fill=white,minimum width=10mm,minimum height=6.4mm,inner sep=2pt,font=\normalsize,text=otNavy},
  rue/.style={otNavy,line width=0.9pt,postaction={decorate},decoration={markings,mark=at position 0.56 with {\arrow{Stealth[length=2.6mm]}}}},
  rueV/.style={otGreenDark,line width=1.4pt,postaction={decorate},decoration={markings,mark=at position 0.56 with {\arrow{Stealth[length=2.8mm]}}}},
  rueO/.style={otOrange!85!black,line width=1.4pt,postaction={decorate},decoration={markings,mark=at position 0.56 with {\arrow{Stealth[length=2.8mm]}}}},
  rueM/.style={otMuted!60,line width=0.7pt,dash pattern=on 2.5pt off 2pt},
}
"""

V = "otGreenDark"
N = "otNavy"
O_ = "otOrange!85!black"
M_ = "otMuted"


def _n(v):
    return f"{float(v):.4f}"


def _p(x, y):
    return "(" + _n(x) + "," + _n(y) + ")"


def tikz(corps, opts="line cap=round,line join=round"):
    return "\\begin{tikzpicture}[" + opts + "]\n" + corps + "\n\\end{tikzpicture}"


def tex_frac(q):
    """Fraction exacte -> LaTeX (\\frac12, -\\frac32, 3…)."""
    q = Fr(q)
    if q.denominator == 1:
        return str(q.numerator)
    s = "-" if q < 0 else ""
    return s + r"\frac{" + str(abs(q.numerator)) + "}{" + str(q.denominator) + "}"


# =====================================================================
# Données (relues par verif_466.py)
# =====================================================================
COLONNES_A = [[3, -1], [1, 2]]          # c_colonnes : A, X = (1, 2), AX = (1, 5)
COLONNES_X = [1, 2]
PRODUIT_DIM = (3, 4, 3)                 # c_produit : n, p, q
R_QUART = [[0, -1], [1, 0]]             # c_composition
D_ETIRE = [[2, 0], [0, 1]]
TRANSPOSEE_A = [[1, 2, 0], [-1, 1, 3]]  # c_transposee
COMPAT_A = [[1, 2], [2, 4]]             # c_compatibilite, c_structure
COMPAT_B1 = [3, 6]
COMPAT_B2 = [3, 2]
STRUCT_X0 = [1, 1]
STRUCT_Y = [-2, 1]
ECHELON = [  # c_echelonnee : 'p' pivot, '*' quelconque, '0' nul
    "p*****",
    "00p***",
    "000p**",
    "000000",
]
EX1 = {"P": [[1, 0], [0, 0]], "S": [[0, 1], [1, 0]], "C": [[1, 1], [0, 1]], "N": [[0, 1], [0, 0]]}
EX4_A = [[0, -2], [2, 0]]
EX4_X = [2, 1]
EX5_ARETES = [(1, 2), (1, 3), (2, 3), (2, 4), (3, 4)]
EX5_POS = {1: (0.0, 0.0), 2: (1.7, 1.05), 3: (1.7, -1.05), 4: (3.4, 0.0)}
EX6_RUES = {1: ("A", "B"), 2: ("B", "C"), 3: ("C", "D"), 4: ("D", "A"), 5: ("A", "C")}
EX6_F = {"A": 600, "B": -200, "C": -100, "D": -300}
EX6_X0 = {1: 600, 2: 400, 3: 300, 4: 0, 5: 0}
EX6_Y1 = {1: 1, 2: 1, 3: 1, 4: 1, 5: 0}
EX6_Y2 = {1: -1, 2: -1, 3: 0, 4: 0, 5: 1}
PASCAL_3 = [[1, 1, 1, 1], [0, 1, 2, 3], [0, 0, 1, 3], [0, 0, 0, 1]]
PASCAL_3_INV = [[1, -1, 1, -1], [0, 1, -2, 3], [0, 0, 1, -3], [0, 0, 0, 1]]
MARKOV_S = [[Fr(1, 2), Fr(1, 2), Fr(0)], [Fr(1, 4), Fr(1, 2), Fr(1, 4)], [Fr(0), Fr(1, 2), Fr(1, 2)]]


def markov_L(k, L0=(1, 0, 0)):
    """Loi de la génération k (calcul exact par produits successifs L_{k+1} = L_k S)."""
    L = [Fr(x) for x in L0]
    for _ in range(k):
        L = [sum(L[i] * MARKOV_S[i][j] for i in range(3)) for j in range(3)]
    return L


EX12_A = [[1, -1], [1, 1]]
EX12_X1 = [[1, -2], [1, -1]]
OMEGA = [[0, -1], [1, 0]]


def mat_vec(M, X):
    return [sum(M[i][k] * X[k] for k in range(len(X))) for i in range(len(M))]


def orbite(M, X, n):
    pts = [list(X)]
    for _ in range(n):
        pts.append(mat_vec(M, pts[-1]))
    return pts


# =====================================================================
# Outils de dessin
# =====================================================================
def axes(xmin, xmax, ymin, ymax, grille=True, xl=None, yl=None):
    s = []
    if grille:
        s.append(r"\draw[grille] " + _p(xmin + 0.1, ymin + 0.1) + " grid " + _p(xmax - 0.1, ymax - 0.1) + ";")
    s.append(r"\draw[axe] " + _p(xmin, 0) + " -- " + _p(xmax, 0) + ";")
    s.append(r"\draw[axe] " + _p(0, ymin) + " -- " + _p(0, ymax) + ";")
    if xl:
        s.append(r"\node[lab,text=otMuted,anchor=north] at " + _p(xmax - 0.12, -0.06) + " {" + xl + "};")
    if yl:
        s.append(r"\node[lab,text=otMuted,anchor=east] at " + _p(-0.06, ymax - 0.12) + " {" + yl + "};")
    return s


def parens(x0, x1, y0, y1, couleur="otInk", e=0.13):
    """Parenthèses d’une matrice qui occupe le rectangle [x0, x1] × [y0, y1]."""
    h = y1 - y0
    g = (r"\draw[" + couleur + r",line width=0.7pt] " + _p(x0 + e, y1) + " .. controls " + _p(x0 - e * 0.55, y1 - 0.18 * h)
         + " and " + _p(x0 - e * 0.55, y0 + 0.18 * h) + " .. " + _p(x0 + e, y0) + ";")
    d = (r"\draw[" + couleur + r",line width=0.7pt] " + _p(x1 - e, y1) + " .. controls " + _p(x1 + e * 0.55, y1 - 0.18 * h)
         + " and " + _p(x1 + e * 0.55, y0 + 0.18 * h) + " .. " + _p(x1 - e, y0) + ";")
    return [g, d]


def grille_cases(x0, y0, valeurs, w=0.5, h=0.5, couleurs=None, police=r"\normalsize", texte=None, bord=False):
    """Matrice dessinée case par case (coin supérieur gauche en (x0, y0)).

    valeurs[i][j] : texte LaTeX (sans $) ou None ; couleurs[i][j] : remplissage ou None.
    texte[i][j] : couleur du texte (otInk par défaut).
    """
    s = []
    nl, nc = len(valeurs), len(valeurs[0])
    g = 0.03
    for i in range(nl):
        for j in range(nc):
            xa, ya = x0 + j * w + g, y0 - i * h - g
            xb, yb = x0 + (j + 1) * w - g, y0 - (i + 1) * h + g
            c = couleurs[i][j] if couleurs else None
            if c:
                s.append(r"\fill[" + c + ",rounded corners=1.2pt] " + _p(xa, ya) + " rectangle " + _p(xb, yb) + ";")
            if bord:
                s.append(r"\draw[otRule,line width=0.4pt,rounded corners=1.2pt] " + _p(xa, ya) + " rectangle " + _p(xb, yb) + ";")
            v = valeurs[i][j]
            if v is not None and v != "":
                tc = texte[i][j] if texte else "otInk"
                s.append(r"\node[inner sep=0pt,text=" + tc + "] at " + _p((xa + xb) / 2, (ya + yb) / 2)
                         + " {" + police + " $" + v + "$};")
    return s


# =====================================================================
# COURS
# =====================================================================
def _c_colonnes():
    A, X = COLONNES_A, COLONNES_X
    c1 = (A[0][0], A[1][0])
    c2 = (A[0][1], A[1][1])
    ax = mat_vec(A, X)
    s = [r"\begin{scope}[x=0.78cm,y=0.78cm]"]
    s += axes(-2.7, 3.9, -0.7, 5.9)
    s.append(r"\node[lab,text=otMuted,anchor=north east] at (-0.05,-0.05) {$O$};")
    # C1 depuis O, puis 2 C2 depuis l’extrémité de C1
    s.append(r"\draw[vecN] (0,0) -- " + _p(*c1) + ";")
    s.append(r"\node[lab,text=otNavy,anchor=north west] at " + _p(c1[0] - 0.55, c1[1] - 0.12) + " {$C_1$};")
    s.append(r"\draw[vecN] (0,0) -- " + _p(*c2) + ";")
    s.append(r"\node[lab,text=otNavy,anchor=east] at " + _p(c2[0] - 0.12, c2[1] + 0.05) + " {$C_2$};")
    s.append(r"\draw[vecN,dash pattern=on 4pt off 2pt] " + _p(*c1) + " -- " + _p(*ax) + ";")
    mx, my = (c1[0] + ax[0]) / 2, (c1[1] + ax[1]) / 2
    s.append(r"\node[lab,text=otNavy,anchor=west] at " + _p(mx + 0.32, my + 0.12) + r" {$2\,C_2$};")
    s.append(r"\draw[vecV] (0,0) -- " + _p(*ax) + ";")
    s.append(r"\node[lab,text=otGreenDark,anchor=south east] at " + _p(ax[0] - 0.1, ax[1] + 0.05) + " {$AX$};")
    s.append(r"\fill[otGreenDark] " + _p(*ax) + " circle (2.2pt);")
    s.append(r"\end{scope}")
    s.append(r"\node[noteV,anchor=north] at (0.55,-0.85) {$AX = 1\,C_1 + 2\,C_2 = (1, 5)$};")
    return tikz("\n".join(s))


FIGURES["c_colonnes"] = _c_colonnes()


def _c_produit():
    n, p, q = PRODUIT_DIM
    d = 0.42   # pas entre deux points
    m = 0.3    # marge intérieure
    ligne, col = 1, 1  # ligne i (au milieu) et colonne j surlignées
    s = []

    def ys(r, haut):  # ordonnée de la ligne r (0 en haut) d’un bloc dont le bord haut est en « haut »
        return haut - m - r * d

    # A : n x p, bord bas en y = 0
    hA = 2 * m + (n - 1) * d
    wA = 2 * m + (p - 1) * d
    xAB = wA + 0.45
    wAB = 2 * m + (q - 1) * d
    yB0 = hA + 0.45
    hB = 2 * m + (p - 1) * d
    # bandes
    s.append(r"\fill[otNavySoft,rounded corners=2pt] " + _p(0.08, ys(ligne, hA) - 0.17) + " rectangle " + _p(wA - 0.08, ys(ligne, hA) + 0.17) + ";")
    xcol = xAB + m + col * d
    s.append(r"\fill[otGreenSoft,rounded corners=2pt] " + _p(xcol - 0.17, yB0 + 0.08) + " rectangle " + _p(xcol + 0.17, yB0 + hB - 0.08) + ";")
    # cadres
    for (xa, ya, xb, yb) in ((0, 0, wA, hA), (xAB, 0, xAB + wAB, hA), (xAB, yB0, xAB + wAB, yB0 + hB)):
        s.append(r"\draw[otMuted,line width=0.5pt,rounded corners=1.2mm] " + _p(xa, ya) + " rectangle " + _p(xb, yb) + ";")
    # points de A
    for r in range(n):
        for c in range(p):
            st = "otNavy" if r == ligne else "otMuted!55"
            rad = "2.6pt" if r == ligne else "2.1pt"
            s.append(r"\fill[" + st + "] " + _p(m + c * d, ys(r, hA)) + " circle (" + rad + ");")
    # points de B
    for r in range(p):
        for c in range(q):
            st = "otGreenDark" if c == col else "otMuted!55"
            rad = "2.6pt" if c == col else "2.1pt"
            s.append(r"\fill[" + st + "] " + _p(xAB + m + c * d, ys(r, yB0 + hB)) + " circle (" + rad + ");")
    # guides et coefficient de AB
    yl = ys(ligne, hA)
    s.append(r"\draw[otMuted,densely dotted,line width=0.6pt] " + _p(wA - 0.02, yl) + " -- " + _p(xcol - 0.16, yl) + ";")
    s.append(r"\draw[otMuted,densely dotted,line width=0.6pt] " + _p(xcol, yB0 - 0.02) + " -- " + _p(xcol, yl + 0.16) + ";")
    for r in range(n):
        for c in range(q):
            if (r, c) != (ligne, col):
                s.append(r"\fill[otMuted!35] " + _p(xAB + m + c * d, ys(r, hA)) + " circle (1.6pt);")
    s.append(r"\fill[otGreen] " + _p(xcol, yl) + " circle (4.2pt);")
    # étiquettes
    s.append(r"\node[lab,text=otNavy,anchor=east] at " + _p(-0.08, yl) + " {ligne $i$};")
    s.append(r"\node[lab,text=otGreenDark,anchor=south] at " + _p(xcol, yB0 + hB + 0.04) + " {colonne $j$};")
    s.append(r"\node[lab,text=otGreenDark,anchor=west] at " + _p(xAB + wAB + 0.1, yl) + " {$[AB]_{i,j}$};")
    s.append(r"\node[lab,text=otInk,anchor=north] at " + _p(wA / 2, -0.06) + r" {$A$ : $n \times p$};")
    s.append(r"\node[lab,text=otInk,anchor=north] at " + _p(xAB + wAB / 2, -0.06) + r" {$AB$ : $n \times q$};")
    s.append(r"\node[lab,text=otInk,anchor=east] at " + _p(xAB - 0.1, yB0 + hB / 2) + r" {$B$ : $p \times q$};")
    s.append(r"\node[noteF,anchor=north] at " + _p((xAB + wAB) / 2 - 0.3, -0.62) + r" {ligne $i$ de $A$ et colonne $j$ de $B$ :\\[1pt]$[AB]_{i,j} = a_{i,1}b_{1,j} + \dots + a_{i,p}b_{p,j}$};")
    return tikz("\n".join(s))


FIGURES["c_produit"] = _c_produit()


def _panneau_carre(x0, M, xmin, xmax, ymin=-0.45, ymax=2.35, titre="", vert=False, ref=False):
    """Image du carré unité par M, dans un petit repère décalé de x0 (côté de ı en bleu, de ȷ en orange)."""
    a, b = (M[0][0], M[1][0]), (M[0][1], M[1][1])
    s = [r"\begin{scope}[shift={" + _p(x0, 0) + "}]"]
    s.append(r"\draw[grille] " + _p(xmin + 0.1, ymin + 0.1) + " grid " + _p(xmax - 0.1, ymax - 0.1) + ";")
    s.append(r"\draw[axe] " + _p(xmin, 0) + " -- " + _p(xmax, 0) + ";")
    s.append(r"\draw[axe] " + _p(0, ymin) + " -- " + _p(0, ymax) + ";")
    if ref:
        s.append(r"\draw[otMuted,line width=0.6pt,dash pattern=on 2pt off 1.6pt] (0,0) rectangle (1,1);")
    c = (a[0] + b[0], a[1] + b[1])
    pts = [(0, 0), a, c, b]
    poly = " -- ".join(_p(*u) for u in pts) + " -- cycle"
    if vert:
        s.append(r"\fill[otGreenSoft] " + poly + ";")
        s.append(r"\draw[otGreenDark,line width=0.7pt] " + poly + ";")
    else:
        s.append(r"\fill[otNavySoft] " + poly + ";")
        s.append(r"\draw[otNavy,line width=0.7pt] " + poly + ";")
    if a != (0, 0):
        s.append(r"\draw[otNavy,line width=2pt] (0,0) -- " + _p(*a) + ";")
    if b != (0, 0):
        s.append(r"\draw[otOrange!85!black,line width=2pt] (0,0) -- " + _p(*b) + ";")
    s.append(r"\end{scope}")
    if titre:
        s.append(r"\node[noteN,anchor=north] at " + _p(x0 + (xmin + xmax) / 2, ymin - 0.08) + " {" + titre + "};")
    return s


def _c_composition():
    def prod(A, B):
        return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    DR, RD = prod(D_ETIRE, R_QUART), prod(R_QUART, D_ETIRE)
    s = [r"\begin{scope}[x=0.72cm,y=0.72cm]"]
    s += _panneau_carre(0, [[1, 0], [0, 1]], -0.45, 1.55, titre=r"carré unité")
    s += _panneau_carre(4.35, DR, -2.45, 0.55, titre=r"$DR$ : tourner,\\puis étirer", vert=True)
    s += _panneau_carre(7.25, RD, -1.45, 0.55, titre=r"$RD$ : étirer,\\puis tourner", vert=True)
    s.append(r"\end{scope}")
    s.append(r"\node[noteF,anchor=north] at (3.55,-1.25) {bleu : image de $\vec{\imath}$\\orange : image de $\vec{\jmath}$};")
    return tikz("\n".join(s))


FIGURES["c_composition"] = _c_composition()


def _domino(x, y, g, d, cg=None, cd=None, w=0.56):
    s = []
    if cg:
        s.append(r"\fill[" + cg + "] " + _p(x, y) + " rectangle " + _p(x + w, y + w) + ";")
    if cd:
        s.append(r"\fill[" + cd + "] " + _p(x + w, y) + " rectangle " + _p(x + 2 * w, y + w) + ";")
    s.append(r"\draw[otNavy,line width=0.8pt,rounded corners=1.5pt] " + _p(x, y) + " rectangle " + _p(x + 2 * w, y + w) + ";")
    s.append(r"\draw[otNavy,line width=0.5pt] " + _p(x + w, y + 0.06) + " -- " + _p(x + w, y + w - 0.06) + ";")
    s.append(r"\node[lab,text=otInk] at " + _p(x + w / 2, y + w / 2) + " {$" + str(g) + "$};")
    s.append(r"\node[lab,text=otInk] at " + _p(x + 1.5 * w, y + w / 2) + " {$" + str(d) + "$};")
    return s


def _c_dominos():
    w = 0.5
    s = []
    for (y, (i, j), (k, l), res, coul) in ((0.0, (1, 2), (2, 3), (1, 3), "cB"), (-1.7, (1, 2), (3, 1), None, "cC")):
        s += _domino(0, y, i, j, cd=coul, w=w)
        s += _domino(2 * w + 0.12, y, k, l, cg=coul, w=w)
        s.append(r"\node[lab,text=otNavy,anchor=north] at " + _p(w, y - 0.04) + " {$E_{" + f"{i},{j}" + "}$};")
        s.append(r"\node[lab,text=otNavy,anchor=north] at " + _p(3 * w + 0.12, y - 0.04) + " {$E_{" + f"{k},{l}" + "}$};")
        xr = 4 * w + 0.12 + 0.8
        s.append(r"\draw[fl] " + _p(4 * w + 0.24, y + w / 2) + " -- " + _p(xr - 0.12, y + w / 2) + ";")
        if res:
            s += _domino(xr, y, res[0], res[1], w=w)
            s.append(r"\node[lab,text=otGreenDark,anchor=north] at " + _p(xr + w, y - 0.04) + " {$E_{" + f"{res[0]},{res[1]}" + "}$};")
            s.append(r"\node[noteV,anchor=west] at " + _p(xr + 2 * w + 0.2, y + w / 2) + r" {indices\\intérieurs\\égaux};")
        else:
            s.append(r"\node[lab,text=otOrange!85!black] at " + _p(xr + 0.25, y + w / 2) + " {$0$};")
            s.append(r"\node[noteO,anchor=west] at " + _p(xr + 2 * w + 0.2, y + w / 2) + r" {indices\\intérieurs\\différents};")
    return tikz("\n".join(s))


FIGURES["c_dominos"] = _c_dominos()


def _c_transposee():
    A = TRANSPOSEE_A
    w = 0.6
    s = []
    vals = [[str(v) for v in r] for r in A]
    coul = [["cA"] * 3, ["cB"] * 3]
    s += grille_cases(0, 0, vals, w=w, h=w, couleurs=coul)
    s += parens(-0.06, 3 * w + 0.06, -2 * w - 0.04, 0.04)
    s.append(r"\node[lab,text=otInk,anchor=north] at " + _p(1.5 * w, -2 * w - 0.12) + " {$A$};")
    x2 = 3 * w + 2.0
    valsT = [[str(A[j][i]) for j in range(2)] for i in range(3)]
    coulT = [["cA", "cB"] for _ in range(3)]
    s += grille_cases(x2, 0.3, valsT, w=w, h=w, couleurs=coulT)
    s += parens(x2 - 0.06, x2 + 2 * w + 0.06, 0.3 - 3 * w - 0.04, 0.34)
    s.append(r"\node[lab,text=otInk,anchor=north] at " + _p(x2 + w, 0.3 - 3 * w - 0.12) + r" {$A^\top$};")
    s.append(r"\draw[fl] " + _p(3 * w + 0.35, -w) + " -- " + _p(x2 - 0.35, -w) + ";")
    s.append(r"\node[noteF,anchor=north] at " + _p((3 * w + x2) / 2, -w - 0.1) + r" {transposer};")
    s.append(r"\node[noteF,anchor=north] at " + _p((x2 + 2 * w) / 2, -2.25) + r" {la ligne $1$ de $A$ devient la colonne $1$ de $A^\top$,\\la ligne $2$ devient la colonne $2$};")
    return tikz("\n".join(s))


FIGURES["c_transposee"] = _c_transposee()


def _forme(x0, y0, regle, titre, n=4, w=0.37):
    vals, coul, tx = [], [], []
    for i in range(n):
        rv, rc, rt = [], [], []
        for j in range(n):
            if regle(i, j):
                rv.append(r"\ast")
                rc.append("otNavy!22" if i != j else "otNavy!38")
                rt.append("otNavy")
            else:
                rv.append("0")
                rc.append(None)
                rt.append("otMuted")
        vals.append(rv)
        coul.append(rc)
        tx.append(rt)
    s = grille_cases(x0, y0, vals, w=w, h=w, couleurs=coul, police=r"\small", texte=tx)
    s += parens(x0 - 0.05, x0 + n * w + 0.05, y0 - n * w - 0.03, y0 + 0.03)
    s.append(r"\node[noteN,anchor=north] at " + _p(x0 + n * w / 2, y0 - n * w - 0.12) + " {" + titre + "};")
    return s


def _c_formes():
    s = []
    s += _forme(0, 0, lambda i, j: i == j, r"diagonale")
    s += _forme(2.75, 0, lambda i, j: i <= j, r"triangulaire\\supérieure")
    s += _forme(0, -2.65, lambda i, j: i >= j, r"triangulaire\\inférieure")
    s += _forme(2.75, -2.65, lambda i, j: i < j, r"triangulaire\\supérieure stricte")
    return tikz("\n".join(s))


FIGURES["c_formes"] = _c_formes()


def _c_operations():
    w = 0.42
    s = []
    nl, nc = 3, 4
    vals = [[None] * nc for _ in range(nl)]
    yt = 0.72      # ligne des titres
    yn = -nl * w - 0.62   # ligne des notes
    # à gauche : opération sur les lignes
    x0 = 0.75
    coul = [["cA"] * nc, ["cB"] * nc, [None] * nc]
    s += grille_cases(x0, 0, vals, w=w, h=w, couleurs=coul, bord=True)
    s += parens(x0 - 0.05, x0 + nc * w + 0.05, -nl * w - 0.03, 0.03)
    for i, nom in enumerate(["L_1", "L_2", "L_3"]):
        s.append(r"\node[lab,text=otInk,anchor=west] at " + _p(x0 + nc * w + 0.16, -(i + 0.5) * w) + " {$" + nom + "$};")
    s.append(r"\draw[otGreenDark,line width=1pt,-{Stealth[length=2.5mm]}] " + _p(x0 - 0.2, -0.5 * w)
             + " to[out=180,in=180,looseness=2.2] " + _p(x0 - 0.2, -1.5 * w) + ";")
    s.append(r"\node[titreF,anchor=south] at " + _p(x0 + nc * w / 2, yt) + r" {à gauche :\\les lignes};")
    s.append(r"\node[noteV,anchor=north] at " + _p(x0 + nc * w / 2, yn) + r" {$T_{2,1}(\lambda)\,A$ :\\$L_2 \leftarrow L_2 + \lambda L_1$};")
    # à droite : opération sur les colonnes
    x1 = 4.1
    coul2 = [["cA", "cB", None, None] for _ in range(nl)]
    s += grille_cases(x1, 0, vals, w=w, h=w, couleurs=coul2, bord=True)
    s += parens(x1 - 0.05, x1 + nc * w + 0.05, -nl * w - 0.03, 0.03)
    for j, nom in enumerate(["C_1", "C_2", "C_3", "C_4"]):
        s.append(r"\node[lab,text=otInk,anchor=north] at " + _p(x1 + (j + 0.5) * w, -nl * w - 0.1) + " {$" + nom + "$};")
    s.append(r"\draw[otGreenDark,line width=1pt,-{Stealth[length=2.5mm]}] " + _p(x1 + 0.5 * w, 0.14)
             + " to[out=90,in=90,looseness=2.2] " + _p(x1 + 1.5 * w, 0.14) + ";")
    s.append(r"\node[titreF,anchor=south] at " + _p(x1 + nc * w / 2, yt) + r" {à droite :\\les colonnes};")
    s.append(r"\node[noteV,anchor=north] at " + _p(x1 + nc * w / 2, yn) + r" {$A\,T_{1,2}(\lambda)$ :\\$C_2 \leftarrow C_2 + \lambda C_1$};")
    return tikz("\n".join(s))


FIGURES["c_operations"] = _c_operations()


def _c_compatibilite():
    A = COMPAT_A
    c1, c2 = (A[0][0], A[1][0]), (A[0][1], A[1][1])
    b1, b2 = COMPAT_B1, COMPAT_B2
    s = [r"\begin{scope}[x=0.62cm,y=0.62cm]"]
    s += axes(-1.3, 4.6, -0.9, 7.0)
    s.append(r"\node[lab,text=otMuted,anchor=north west] at (0.1,-0.05) {$O$};")
    s.append(r"\draw[otNavy!45,line width=1pt] (-0.3,-0.6) -- (3.42,6.84);")
    s.append(r"\node[lab,text=otNavy,anchor=north west] at (3.55,6.75) {$\mathcal{D}$};")
    s.append(r"\draw[vecN] (0,0) -- " + _p(*c1) + ";")
    s.append(r"\node[lab,text=otNavy,anchor=east] at " + _p(c1[0] - 0.25, c1[1] + 0.15) + " {$C_1$};")
    s.append(r"\draw[otNavy,line width=0.8pt,-{Stealth[length=2.4mm]}] " + _p(*c1) + " -- " + _p(*c2) + ";")
    s.append(r"\node[lab,text=otNavy,anchor=east] at " + _p(c2[0] - 0.25, c2[1] + 0.15) + " {$C_2$};")
    s.append(r"\fill[otGreenDark] " + _p(*b1) + " circle (3pt);")
    s.append(r"\node[lab,text=otGreenDark,anchor=east] at " + _p(b1[0] - 0.3, b1[1] + 0.15) + " {$B_1$};")
    s.append(r"\fill[otOrange!85!black] " + _p(*b2) + " circle (3pt);")
    s.append(r"\node[lab,text=otOrange!85!black,anchor=west] at " + _p(b2[0] + 0.2, b2[1]) + " {$B_2$};")
    s.append(r"\end{scope}")
    s.append(r"\node[noteV,anchor=north] at (1.2,-0.85) {$B_1 = (3, 6)$ est sur $\mathcal{D}$ : compatible};")
    s.append(r"\node[noteO,anchor=north] at (1.2,-1.3) {$B_2 = (3, 2)$ n’est pas sur $\mathcal{D}$ : incompatible};")
    return tikz("\n".join(s))


FIGURES["c_compatibilite"] = _c_compatibilite()


def _c_structure():
    x0, y = STRUCT_X0, STRUCT_Y
    X = (x0[0] + y[0], x0[1] + y[1])
    s = [r"\begin{scope}[x=0.68cm,y=0.68cm]"]
    s += axes(-3.5, 3.7, -1.5, 3.4)
    s.append(r"\node[lab,text=otMuted,anchor=north east] at (-0.1,-0.08) {$O$};")
    # droites x + 2y = 0 (bleue) et x + 2y = 3 (verte)
    s.append(r"\draw[otNavy!55,line width=1pt] (-3.3,1.65) -- (2.9,-1.45);")
    s.append(r"\draw[otGreenDark,line width=1.2pt] (-3.3,3.15) -- (3.5,-0.25);")
    s.append(r"\draw[vecM] (0,0) -- " + _p(*x0) + ";")
    s.append(r"\draw[vecN] (0,0) -- " + _p(*y) + ";")
    s.append(r"\node[lab,text=otNavy,anchor=north east] at " + _p(y[0] + 0.05, y[1] - 0.2) + " {$Y$};")
    s.append(r"\draw[vecN,dash pattern=on 4pt off 2pt] " + _p(*x0) + " -- " + _p(*X) + ";")
    s.append(r"\fill[otGreenDark] " + _p(*x0) + " circle (2.6pt);")
    s.append(r"\node[lab,text=otGreenDark,anchor=south west] at " + _p(x0[0] + 0.12, x0[1] + 0.1) + " {$X_0$};")
    s.append(r"\fill[otGreenDark] " + _p(*X) + " circle (2.6pt);")
    s.append(r"\node[lab,text=otGreenDark,anchor=north east] at " + _p(X[0] - 0.12, X[1] - 0.2) + " {$X_0 + Y$};")
    s.append(r"\end{scope}")
    s.append(r"\node[noteV,anchor=north] at (0.1,-1.12) {vert : solutions de $x + 2y = 3$};")
    s.append(r"\node[noteN,anchor=north] at (0.1,-1.57) {bleu : solutions de $x + 2y = 0$};")
    return tikz("\n".join(s))


FIGURES["c_structure"] = _c_structure()


def _c_echelonnee():
    w = 0.5
    s = []
    vals, coul, tx = [], [], []
    for ligne in ECHELON:
        rv, rc, rt = [], [], []
        for ch in ligne:
            if ch == "p":
                rv.append(None)
                rc.append(None)
                rt.append("otInk")
            elif ch == "*":
                rv.append(r"\ast")
                rc.append("otNavy!10")
                rt.append("otNavy")
            else:
                rv.append("0")
                rc.append(None)
                rt.append("otMuted")
        vals.append(rv)
        coul.append(rc)
        tx.append(rt)
    s += grille_cases(0, 0, vals, w=w, h=w, couleurs=coul, texte=tx)
    for i, ligne in enumerate(ECHELON):
        for j, ch in enumerate(ligne):
            if ch == "p":
                s.append(r"\filldraw[fill=otGreenSoft,draw=otGreenDark,line width=0.9pt] " + _p((j + 0.5) * w, -(i + 0.5) * w) + " circle (0.19);")
    # escalier
    piv = [ligne.find("p") for ligne in ECHELON]
    chemin = [(0, -w)]
    for i in range(1, len(ECHELON)):
        c = piv[i] if piv[i] >= 0 else len(ECHELON[0])
        chemin.append((c * w, -i * w))
        if piv[i] >= 0:
            chemin.append((c * w, -(i + 1) * w))
    s.append(r"\draw[otNavy,line width=1.3pt] " + " -- ".join(_p(*u) for u in chemin) + ";")
    s += parens(-0.06, len(ECHELON[0]) * w + 0.06, -len(ECHELON) * w - 0.04, 0.04)
    # inconnues
    for j in range(len(ECHELON[0])):
        principale = j in piv
        c = "otGreenDark" if principale else "otOrange!85!black"
        s.append(r"\node[lab,text=" + c + ",anchor=north] at " + _p((j + 0.5) * w, -len(ECHELON) * w - 0.12) + " {$x_" + str(j + 1) + "$};")
    s.append(r"\node[noteV,anchor=west] at " + _p(len(ECHELON[0]) * w + 0.35, -0.55) + r" {cercles :\\pivots non nuls};")
    s.append(r"\node[noteN,anchor=west] at " + _p(len(ECHELON[0]) * w + 0.35, -1.45) + r" {sous l’escalier :\\que des zéros};")
    s.append(r"\node[noteF,anchor=north] at " + _p(len(ECHELON[0]) * w / 2 + 0.7, -len(ECHELON) * w - 0.7) + r" {principales (vert) : $x_1$, $x_3$, $x_4$\\secondaires (orange) : $x_2$, $x_5$, $x_6$};")
    return tikz("\n".join(s))


FIGURES["c_echelonnee"] = _c_echelonnee()


def _tableau(x, y, g, d, cg, cd, bd="otMuted", c=0.8):
    s = []
    s.append(r"\fill[" + cg + ",rounded corners=2pt] " + _p(x, y) + " rectangle " + _p(x + c, y + c) + ";")
    s.append(r"\fill[" + cd + ",rounded corners=2pt] " + _p(x + c + 0.12, y) + " rectangle " + _p(x + 2 * c + 0.12, y + c) + ";")
    s.append(r"\draw[" + bd + ",line width=0.6pt] " + _p(x + c + 0.06, y + 0.04) + " -- " + _p(x + c + 0.06, y + c - 0.04) + ";")
    s.append(r"\node[lab,text=otInk] at " + _p(x + c / 2, y + c / 2) + " {" + g + "};")
    s.append(r"\node[lab,text=otInk] at " + _p(x + 1.5 * c + 0.12, y + c / 2) + " {" + d + "};")
    s += parens(x - 0.07, x + 2 * c + 0.19, y - 0.03, y + c + 0.03)
    return s


def _c_gauss_jordan():
    s = []
    s += _tableau(0, 0, "$A$", "$I_n$", "otNavy!16", "otMuted!14")
    s += _tableau(4.15, 0, "$I_n$", r"$A^{-1}$", "otMuted!14", "otGreenSoft")
    s.append(r"\draw[otGreenDark,line width=1pt,-{Stealth[length=2.6mm]}] (2.1,0.4) -- (3.9,0.4);")
    s.append(r"\node[noteV,anchor=south] at (3.0,0.5) {opérations\\sur les lignes};")
    s.append(r"\node[noteF,anchor=north] at (2.9,-0.25) {les mêmes opérations transforment\\$A$ en $I_n$ et $I_n$ en $A^{-1}$ :\\si $E'A = I_n$, alors $E'I_n = A^{-1}$};")
    return tikz("\n".join(s))


FIGURES["c_gauss_jordan"] = _c_gauss_jordan()

# =====================================================================
# EXERCICES
# =====================================================================
# --- exercice 1 : transformations du plan
def _e1_carre():
    s = [r"\begin{scope}[x=1.45cm,y=1.45cm]"]
    s += axes(-0.5, 1.75, -0.5, 1.75)
    s.append(r"\fill[otNavySoft] (0,0) rectangle (1,1);")
    s.append(r"\draw[otNavy,line width=0.7pt] (0,0) rectangle (1,1);")
    s.append(r"\draw[otNavy,line width=2pt] (0,0) -- (1,0);")
    s.append(r"\draw[otOrange!85!black,line width=2pt] (0,0) -- (0,1);")
    s.append(r"\node[lab,text=otInk,anchor=north east] at (-0.03,-0.03) {$O$};")
    s.append(r"\node[lab,text=otInk,anchor=north] at (1,-0.05) {$I$};")
    s.append(r"\node[lab,text=otInk,anchor=east] at (-0.05,1) {$J$};")
    s.append(r"\node[lab,text=otInk,anchor=south west] at (1.03,1.03) {$K$};")
    s.append(r"\end{scope}")
    s.append(r"\node[noteF,anchor=north] at (0.8,-0.85) {côté $[OI]$ en bleu, côté $[OJ]$ en orange};")
    return tikz("\n".join(s))


FIGURES["e1_carre"] = _e1_carre()


def _e1_panneaux(noms, titres, fenetres, axeSym=False):
    s = [r"\begin{scope}[x=0.95cm,y=0.95cm]"]
    x0 = 0
    for nom, titre, (xmin, xmax) in zip(noms, titres, fenetres):
        M = EX1[nom]
        a, b = (M[0][0], M[1][0]), (M[0][1], M[1][1])
        ymin, ymax = -0.45, 1.6
        s.append(r"\begin{scope}[shift={" + _p(x0 - xmin, 0) + "}]")
        s.append(r"\draw[grille] " + _p(xmin + 0.1, ymin + 0.1) + " grid " + _p(xmax - 0.1, ymax - 0.1) + ";")
        s.append(r"\draw[axe] " + _p(xmin, 0) + " -- " + _p(xmax, 0) + ";")
        s.append(r"\draw[axe] " + _p(0, ymin) + " -- " + _p(0, ymax) + ";")
        s.append(r"\draw[otMuted,line width=0.6pt,dash pattern=on 2pt off 1.6pt] (0,0) rectangle (1,1);")
        c = (a[0] + b[0], a[1] + b[1])
        poly = " -- ".join(_p(*u) for u in [(0, 0), a, c, b]) + " -- cycle"
        s.append(r"\fill[otGreenSoft] " + poly + ";")
        if nom == "S":
            s.append(r"\draw[otGreenDark,line width=0.7pt,dash pattern=on 3pt off 2pt] (-0.35,-0.35) -- (1.45,1.45);")
        if a != (0, 0):
            s.append(r"\draw[otNavy,line width=2.2pt] (0,0) -- " + _p(*a) + ";")
        else:
            s.append(r"\fill[otNavy] (0,0) circle (3.2pt);")
        if b != (0, 0):
            s.append(r"\draw[otOrange!85!black,line width=2.2pt] (0,0) -- " + _p(*b) + ";")
        else:
            s.append(r"\fill[otOrange!85!black] (0,0) circle (3.2pt);")
        s.append(r"\end{scope}")
        s.append(r"\node[noteN,anchor=north] at " + _p(x0 + (xmax - xmin) / 2, ymin - 0.08) + " {" + titre + "};")
        x0 += (xmax - xmin) + 0.75
    s.append(r"\end{scope}")
    return tikz("\n".join(s))


FIGURES["e1_images_ps"] = _e1_panneaux(["P", "S"], [r"$P$ : projection\\sur l’axe des abscisses", r"$S$ : symétrie\\d’axe $y = x$"],
                                       [(-0.5, 1.6), (-0.5, 1.6)])
FIGURES["e1_images_cn"] = _e1_panneaux(["C", "N"], [r"$C$ : cisaillement", r"$N$ : $[OI]$ écrasé sur $O$,\\$[OJ]$ envoyé sur $[OI]$"],
                                       [(-0.5, 2.4), (-0.5, 1.6)])


# --- exercice 2 : matrice de décalage
def _e2_decalage():
    n = 4
    w = 0.38
    s = []

    def puissance(k):
        return [[1 if j - i == k else 0 for j in range(n)] for i in range(n)]
    for idx, k in enumerate((1, 2, 3)):
        x0 = idx * (n * w + 0.62)
        M = puissance(k)
        vals = [[str(v) for v in r] for r in M]
        coul = [["cB" if v else None for v in r] for r in M]
        tx = [["otGreenDark" if v else "otMuted" for v in r] for r in M]
        s += grille_cases(x0, 0, vals, w=w, h=w, couleurs=coul, police=r"\small", texte=tx)
        s += parens(x0 - 0.05, x0 + n * w + 0.05, -n * w - 0.03, 0.03)
        nom = "N" if k == 1 else "N^" + str(k)
        s.append(r"\node[lab,text=otNavy,anchor=north] at " + _p(x0 + n * w / 2, -n * w - 0.1) + " {$" + nom + "$};")
    s.append(r"\node[noteV,anchor=north] at " + _p((3 * n * w + 2 * 0.62) / 2, -n * w - 0.62) + r" {à chaque puissance, la diagonale\\de $1$ monte d’un cran ; $N^4 = 0$ :\\elle est sortie de la matrice};")
    return tikz("\n".join(s))


FIGURES["e2_decalage"] = _e2_decalage()


# --- exercice 4 : X et AX orthogonaux
def _e4_antisym():
    X = EX4_X
    AX = mat_vec(EX4_A, X)
    s = [r"\begin{scope}[x=0.8cm,y=0.8cm]"]
    s += axes(-2.7, 2.9, -0.6, 4.7)
    s.append(r"\coordinate (O) at (0,0);")
    s.append(r"\coordinate (P) at " + _p(*X) + ";")
    s.append(r"\coordinate (Q) at " + _p(*AX) + ";")
    s.append(r"\draw[otGreenDark,line width=0.7pt] ($(O)!0.32cm!(P)$) -- ($($(O)!0.32cm!(P)$)+($(O)!0.32cm!(Q)$)$) -- ($(O)!0.32cm!(Q)$);")
    s.append(r"\draw[vecN] (O) -- (P);")
    s.append(r"\node[lab,text=otNavy,anchor=west] at " + _p(X[0] + 0.08, X[1]) + " {$X$};")
    s.append(r"\draw[vecV] (O) -- (Q);")
    s.append(r"\node[lab,text=otGreenDark,anchor=east] at " + _p(AX[0] - 0.1, AX[1]) + " {$AX$};")
    s.append(r"\node[lab,text=otMuted,anchor=north east] at (-0.05,-0.05) {$O$};")
    s.append(r"\end{scope}")
    s.append(r"\node[noteV,anchor=north] at (0.2,-0.75) {$X = (2, 1)$, $AX = (-2, 4)$ :\\$X^\top AX = 2 \times (-2) + 1 \times 4 = 0$};")
    return tikz("\n".join(s))


FIGURES["e4_antisym"] = _e4_antisym()


# --- exercice 5 : graphe
def _graphe(couleurs=None, fleches=None, remplis=None, note=None, noteStyle="noteV"):
    pos = EX5_POS
    s = []
    if remplis:
        for tri, c in remplis:
            s.append(r"\fill[" + c + "] " + " -- ".join(_p(*pos[k]) for k in tri) + " -- cycle;")
    for k, (x, y) in pos.items():
        s.append(r"\node[sommet] (s" + str(k) + ") at " + _p(x, y) + " {$" + str(k) + "$};")
    for (a, b) in EX5_ARETES:
        st = "otNavy,line width=1pt"
        if couleurs and (a, b) in couleurs:
            st = couleurs[(a, b)]
        s.append(r"\draw[" + st + "] (s" + str(a) + ") -- (s" + str(b) + ");")
    if fleches:
        for (a, b) in fleches:
            xa, ya = pos[a]
            xb, yb = pos[b]
            s.append(r"\draw[otGreenDark,line width=1.6pt,-{Stealth[length=3mm]}] " + _p(xa + 0.48 * (xb - xa), ya + 0.48 * (yb - ya))
                     + " -- " + _p(xa + 0.6 * (xb - xa), ya + 0.6 * (yb - ya)) + ";")
    if note:
        s.append(r"\node[" + noteStyle + ",anchor=north] at " + _p(1.7, -1.5) + " {" + note + "};")
    return tikz("\n".join(s))


FIGURES["e5_graphe"] = _graphe()
FIGURES["e5_chemins"] = _graphe(
    couleurs={(1, 2): "otGreenDark,line width=1.8pt", (2, 4): "otGreenDark,line width=1.8pt",
              (1, 3): "otGreenDark,line width=1.8pt", (3, 4): "otGreenDark,line width=1.8pt",
              (2, 3): "otMuted!55,line width=0.8pt"},
    fleches=[(1, 2), (2, 4), (1, 3), (3, 4)],
    note=r"deux chemins de longueur $2$ de $1$ à $4$ :\\$1 \to 2 \to 4$ et $1 \to 3 \to 4$")
FIGURES["e5_triangles"] = _graphe(
    remplis=[((1, 2, 3), "otGreen!30"), ((2, 3, 4), "otOrange!28")],
    note=r"deux triangles : $\{1, 2, 3\}$ (vert)\\et $\{2, 3, 4\}$ (orange)", noteStyle="noteF")


# --- exercice 6 : réseau de rues
RESEAU_POS = {"A": (0.0, 2.3), "B": (3.0, 2.3), "C": (3.0, 0.0), "D": (0.0, 0.0)}
RESEAU_EXT = {"A": (-0.85, 3.05), "B": (3.85, 3.05), "C": (3.85, -0.75), "D": (-0.85, -0.75)}


def _reseau(etiq_rues, ext, styles=None, note=None, noteStyle="noteF", pref="n"):
    pos = RESEAU_POS
    s = []
    for k, (x, y) in pos.items():
        s.append(r"\node[sommet] (" + pref + k + ") at " + _p(x, y) + " {$" + k + "$};")
    for r, (a, b) in EX6_RUES.items():
        st = (styles or {}).get(r, "rue")
        s.append(r"\draw[" + st + "] (" + pref + a + ") -- (" + pref + b + ");")
    # étiquettes des rues (position, ancre) choisies hors des traits
    mids = {1: ((1.5, 2.3), "south", (0, 0.1)), 2: ((3.0, 1.15), "west", (0.12, 0)), 3: ((1.5, 0.0), "north", (0, -0.1)),
            4: ((0.0, 1.15), "east", (-0.12, 0)), 5: ((1.5, 1.15), "south west", (0.1, 0.12))}
    for r, txt in etiq_rues.items():
        (mx, my), anc, (dx, dy) = mids[r]
        c = txt[1] if isinstance(txt, tuple) else "otNavy"
        t_ = txt[0] if isinstance(txt, tuple) else txt
        s.append(r"\node[lab,text=" + c + ",anchor=" + anc + "] at " + _p(mx + dx, my + dy) + " {" + t_ + "};")
    if ext:
        for k, (txt, entre) in ext.items():
            xe, ye = RESEAU_EXT[k]
            if entre:
                s.append(r"\draw[otMuted,line width=1pt,-{Stealth[length=2.6mm]}] " + _p(xe, ye) + " -- (" + pref + k + ");")
            else:
                s.append(r"\draw[otMuted,line width=1pt,-{Stealth[length=2.6mm]}] (" + pref + k + ") -- " + _p(xe, ye) + ";")
            anc = {"A": "south east", "B": "south west", "C": "north west", "D": "north east"}[k]
            s.append(r"\node[lab,text=otMuted,anchor=" + anc + "] at " + _p(xe, ye) + " {" + txt + "};")
    if note:
        s.append(r"\node[" + noteStyle + ",anchor=north] at " + _p(1.5, -1.35) + " {" + note + "};")
    return s


FIGURES["e6_reseau"] = tikz("\n".join(_reseau(
    {r: "$x_" + str(r) + "$" for r in EX6_RUES},
    {k: ("$f_" + k + "$", True) for k in "ABCD"},
    note=r"$f_A$, $f_B$, $f_C$, $f_D$ : débits extérieurs entrant\\dans le réseau (négatifs s’ils en sortent)")))


def _e6_solution():
    etiq = {r: ("$" + str(EX6_X0[r]) + "$", "otGreenDark" if EX6_X0[r] else "otMuted") for r in EX6_RUES}
    styles = {r: ("rueV" if EX6_X0[r] else "rueM") for r in EX6_RUES}
    ext = {k: ("$" + str(abs(v)) + "$", v > 0) for k, v in EX6_F.items()}
    return tikz("\n".join(_reseau(etiq, ext, styles=styles,
                                  note=r"solution particulière $X_0$ :\\en chaque carrefour, ce qui entre\\est égal à ce qui sort")))


FIGURES["e6_solution"] = _e6_solution()


def _e6_circulations():
    s = [r"\begin{scope}[scale=0.7]"]
    for x0, Y, titre in ((0, EX6_Y1, r"$Y_1 = (1, 1, 1, 1, 0)$ :\\un tour de boucle"),
                         (4.6, EX6_Y2, r"$Y_2 = (-1, -1, 0, 0, 1)$ :\\le raccourci $A \to C$")):
        s.append(r"\begin{scope}[shift={" + _p(x0, 0) + "}]")
        styles = {r: ("rueV" if Y[r] > 0 else ("rueO" if Y[r] < 0 else "rueM")) for r in EX6_RUES}
        etiq = {r: ("$" + ("+1" if Y[r] > 0 else "-1") + "$", "otGreenDark" if Y[r] > 0 else "otOrange!85!black")
                for r in EX6_RUES if Y[r] != 0}
        s += _reseau(etiq, None, styles=styles, pref="p" + str(int(x0 * 100)))
        s.append(r"\end{scope}")
        s.append(r"\node[noteF,anchor=north] at " + _p(x0 + 1.5, -0.55) + " {" + titre + "};")
    s.append(r"\end{scope}")
    return tikz("\n".join(s))


FIGURES["e6_circulations"] = _e6_circulations()


# --- exercice 9 : DM et MD
def _e9_dm_md():
    w = 0.6
    s = []
    cl = ["cA", "cB", "cC"]
    vals = [[None] * 3 for _ in range(3)]
    s += grille_cases(0.75, 0, vals, w=w, h=w, couleurs=[[cl[i]] * 3 for i in range(3)], bord=True)
    s += parens(0.7, 0.8 + 3 * w, -3 * w - 0.03, 0.03)
    for i in range(3):
        s.append(r"\node[lab,text=otInk,anchor=east] at " + _p(0.6, -(i + 0.5) * w) + r" {$\times\lambda_" + str(i + 1) + "$};")
    s.append(r"\node[noteN,anchor=north] at " + _p(0.75 + 1.5 * w, -3 * w - 0.12) + r" {$DM$ : la ligne $i$\\est multipliée par $\lambda_i$};")
    x1 = 3.8
    s += grille_cases(x1, 0, vals, w=w, h=w, couleurs=[[cl[j] for j in range(3)] for _ in range(3)], bord=True)
    s += parens(x1 - 0.05, x1 + 3 * w + 0.05, -3 * w - 0.03, 0.03)
    for j in range(3):
        s.append(r"\node[lab,text=otInk,anchor=south] at " + _p(x1 + (j + 0.5) * w, 0.1) + r" {$\times\lambda_" + str(j + 1) + "$};")
    s.append(r"\node[noteN,anchor=north] at " + _p(x1 + 1.5 * w, -3 * w - 0.12) + r" {$MD$ : la colonne $j$\\est multipliée par $\lambda_j$};")
    s.append(r"\node[noteV,anchor=north] at " + _p(2.9, -3 * w - 1.0) + r" {coefficient $(i, j)$ :\\$\lambda_i m_{i,j}$ dans $DM$, $m_{i,j}\lambda_j$ dans $MD$};")
    return tikz("\n".join(s))


FIGURES["e9_dm_md"] = _e9_dm_md()


# --- exercice 10 : matrice de Pascal
COUL_LIGNES = ["otNavy!14", "otGreen!28", "otOrange!28", "otMuted!20", "otSky"]


def _e10_triangle():
    s = []
    from math import comb
    dx, dy = 0.62, 0.56
    for j in range(5):
        for k in range(j + 1):
            x = (k - j / 2) * dx
            y = -j * dy
            s.append(r"\fill[" + COUL_LIGNES[j] + "] " + _p(x, y) + " circle (0.23);")
            s.append(r"\node[lab,text=otInk] at " + _p(x, y) + " {$" + str(comb(j, k)) + "$};")
        s.append(r"\node[noteF,anchor=east] at " + _p(-2 * dx - 0.55, -j * dy) + " {ligne $" + str(j) + "$};")
    s.append(r"\node[noteF,anchor=north] at " + _p(0, -4 * dy - 0.4) + r" {la ligne $j$ contient les $\binom{j}{i}$, pour $0 \le i \le j$};")
    return tikz("\n".join(s))


FIGURES["e10_triangle"] = _e10_triangle()


def _e10_matrice(M, coul, tx, note, noteStyle):
    w = 0.6
    s = []
    vals = [[str(v) for v in r] for r in M]
    s += grille_cases(0.55, 0, vals, w=w, h=w, couleurs=coul, texte=tx)
    s += parens(0.5, 0.6 + 4 * w, -4 * w - 0.03, 0.03)
    for j in range(4):
        s.append(r"\node[noteF,anchor=south] at " + _p(0.55 + (j + 0.5) * w, 0.1) + " {$" + str(j) + "$};")
    s.append(r"\node[noteF,anchor=south west] at " + _p(0.62 + 4 * w, 0.1) + r" {$j$};")
    for i in range(4):
        s.append(r"\node[noteF,anchor=east] at " + _p(0.38, -(i + 0.5) * w) + " {$" + str(i) + "$};")
    s.append(r"\node[noteF,anchor=south east] at " + _p(0.38, 0.1) + r" {$i$};")
    s.append(r"\node[" + noteStyle + ",anchor=north] at " + _p(0.55 + 2 * w, -4 * w - 0.15) + " {" + note + "};")
    return tikz("\n".join(s))


FIGURES["e10_pascal"] = _e10_matrice(
    PASCAL_3, [[COUL_LIGNES[j] if PASCAL_3[i][j] else None for j in range(4)] for i in range(4)],
    [["otInk" if PASCAL_3[i][j] else "otMuted" for j in range(4)] for i in range(4)],
    r"$P_3$ : la colonne $j$ est la ligne $j$\\du triangle de Pascal,\\complétée par des $0$", "noteF")
FIGURES["e10_inverse"] = _e10_matrice(
    PASCAL_3_INV, [[("cB" if v > 0 else "cC") if v else None for v in r] for r in PASCAL_3_INV],
    [[("otGreenDark" if v > 0 else "otOrange!85!black") if v else "otMuted" for v in r] for r in PASCAL_3_INV],
    r"$P_3^{-1}$ : les mêmes nombres, avec\\le signe $(-1)^{j-i}$ (vert $+$, orange $-$)", "noteV")


# --- exercice 11 : croisements
def _e11_graphe():
    s = []
    xs = {"AA": 0.0, "Aa": 2.3, "aa": 4.6}
    for k, x in xs.items():
        s.append(r"\node[etat] (" + k + ") at " + _p(x, 0) + r" {$\mathrm{" + k + "}$};")
    fr = lambda a, b: r"$\frac{" + str(a) + "}{" + str(b) + "}$"
    # vers la droite : flèches du haut ; vers la gauche : flèches du bas
    s.append(r"\draw[otNavy,line width=0.9pt,-{Stealth[length=2.5mm]}] ([yshift=4pt]AA.east) -- ([yshift=4pt]Aa.west) node[midway,above,lab,text=otNavy] {" + fr(1, 2) + "};")
    s.append(r"\draw[otNavy,line width=0.9pt,-{Stealth[length=2.5mm]}] ([yshift=-4pt]Aa.west) -- ([yshift=-4pt]AA.east) node[midway,below,lab,text=otNavy] {" + fr(1, 4) + "};")
    s.append(r"\draw[otNavy,line width=0.9pt,-{Stealth[length=2.5mm]}] ([yshift=4pt]Aa.east) -- ([yshift=4pt]aa.west) node[midway,above,lab,text=otNavy] {" + fr(1, 4) + "};")
    s.append(r"\draw[otNavy,line width=0.9pt,-{Stealth[length=2.5mm]}] ([yshift=-4pt]aa.west) -- ([yshift=-4pt]Aa.east) node[midway,below,lab,text=otNavy] {" + fr(1, 2) + "};")
    for k in xs:
        s.append(r"\draw[otNavy,line width=0.9pt,-{Stealth[length=2.5mm]}] ([xshift=-5pt]" + k + ".north) .. controls +(-0.35,0.75) and +(0.35,0.75) .. ([xshift=5pt]" + k + ".north);")
        s.append(r"\node[lab,text=otNavy,anchor=south] at ([yshift=19pt]" + k + ".north) {" + fr(1, 2) + "};")
    s.append(r"\node[noteF,anchor=north] at (2.3,-0.75) {flèche de $u$ vers $v$ : probabilité\\qu’un parent $u$, croisé avec $\mathrm{Aa}$,\\ait un descendant $v$};")
    return tikz("\n".join(s))


FIGURES["e11_graphe"] = _e11_graphe()


def _e11_courbes():
    K = 8
    L = [markov_L(k) for k in range(K + 1)]
    coord = lambda idx: " ".join("(" + str(k) + "," + _n(L[k][idx]) + ")" for k in range(K + 1))
    s = [r"\begin{axis}[otWeb, axis lines=left, width=5.2cm, height=3.7cm, xmin=-0.4, xmax=8.6, ymin=0, ymax=1.08,"
         r" xtick={0,1,2,3,4,5,6,7,8}, ytick={0,0.25,0.5,0.75,1}, yticklabels={$0$,$0{,}25$,$0{,}5$,$0{,}75$,$1$},"
         r" xlabel={$k$}, ylabel={}, grid=major,"
         r" every axis x label/.style={at={(current axis.right of origin)},anchor=north west,font=\normalsize,text=otMuted},"
         r" yticklabel style={anchor=east,xshift=-2pt,yshift=0pt}, xticklabel style={anchor=north,yshift=-2pt},"
         r" legend style={at={(0.5,-0.32)},anchor=north,legend columns=3,draw=none,font=\normalsize,/tikz/every even column/.append style={column sep=7pt}}]"]
    s.append(r"\addplot[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt,forget plot] coordinates {(-0.4,0.25) (8.6,0.25)};")
    s.append(r"\addplot[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt,forget plot] coordinates {(-0.4,0.5) (8.6,0.5)};")
    s.append(r"\addplot[otNavy,line width=1.2pt,mark=*,mark size=1.7pt] coordinates {" + coord(0) + "};")
    s.append(r"\addplot[otGreenDark,line width=1.2pt,mark=square*,mark size=1.6pt] coordinates {" + coord(1) + "};")
    s.append(r"\addplot[otOrange!85!black,line width=1.2pt,mark=triangle*,mark size=2pt] coordinates {" + coord(2) + "};")
    s.append(r"\legend{$p_k$,$q_k$,$r_k$}")
    s.append(r"\end{axis}")
    return tikz("\n".join(s))


FIGURES["e11_courbes"] = _e11_courbes()


# --- exercice 12 : nombres complexes et matrices
def _e12_similitude():
    A = EX12_A
    a, b = (A[0][0], A[1][0]), (A[0][1], A[1][1])
    c = (a[0] + b[0], a[1] + b[1])
    s = [r"\begin{scope}[x=1.2cm,y=1.2cm]"]
    s += axes(-1.6, 1.9, -0.45, 2.45)
    s.append(r"\draw[otMuted,line width=0.6pt,dash pattern=on 2pt off 1.6pt] (0,0) rectangle (1,1);")
    poly = " -- ".join(_p(*u) for u in [(0, 0), a, c, b]) + " -- cycle"
    s.append(r"\fill[otGreenSoft] " + poly + ";")
    s.append(r"\draw[otGreenDark,line width=0.7pt] " + poly + ";")
    s.append(r"\draw[otNavy,line width=2.2pt] (0,0) -- " + _p(*a) + ";")
    s.append(r"\draw[otOrange!85!black,line width=2.2pt] (0,0) -- " + _p(*b) + ";")
    s.append(r"\draw[otGreenDark,line width=0.8pt,-{Stealth[length=2mm]}] (0.62,0) arc[start angle=0,end angle=45,radius=0.62];")
    s.append(r"\node[lab,text=otGreenDark,anchor=west,fill=white,inner sep=1pt] at (0.68,0.3) {$\frac{\pi}{4}$};")
    s.append(r"\node[lab,text=otNavy,anchor=north west] at (1.02,0.98) {$Ae_1$};")
    s.append(r"\node[lab,text=otOrange!85!black,anchor=north east] at (-1.02,0.98) {$Ae_2$};")
    s.append(r"\end{scope}")
    s.append(r"\node[noteV,anchor=north] at (0.2,-0.65) {$A = \sqrt{2}\,R\!\left(\frac{\pi}{4}\right)$ : rotation d’angle $\frac{\pi}{4}$,\\puis homothétie de rapport $\sqrt{2}$};")
    return tikz("\n".join(s))


FIGURES["e12_similitude"] = _e12_similitude()


def _e12_orbites():
    e1 = [1, 0]
    orbO = orbite(OMEGA, e1, 4)
    orbX = orbite(EX12_X1, e1, 4)
    s = [r"\begin{scope}[x=1.25cm,y=1.25cm]"]
    s += axes(-1.75, 1.8, -1.55, 1.6)
    s.append(r"\draw[otNavy,line width=0.9pt,dash pattern=on 3pt off 2pt] " + " -- ".join(_p(*u) for u in orbO[:4]) + " -- cycle;")
    s.append(r"\fill[otGreenSoft,opacity=0.7] " + " -- ".join(_p(*u) for u in orbX[:4]) + " -- cycle;")
    for k in range(4):
        u, v = orbX[k], orbX[k + 1]
        s.append(r"\draw[otGreenDark,line width=1.2pt,-{Stealth[length=2.6mm]}] " + _p(u[0] + 0.1 * (v[0] - u[0]), u[1] + 0.1 * (v[1] - u[1]))
                 + " -- " + _p(u[0] + 0.9 * (v[0] - u[0]), u[1] + 0.9 * (v[1] - u[1])) + ";")
    for u in orbO[:4]:
        s.append(r"\fill[otNavy] " + _p(*u) + " circle (2.3pt);")
    for u in orbX[:4]:
        s.append(r"\fill[otGreenDark] " + _p(*u) + " circle (2.6pt);")
    s.append(r"\node[lab,text=otGreenDark,anchor=north west] at (1.04,-0.04) {$e_1$};")
    s.append(r"\node[lab,text=otGreenDark,anchor=south west] at (1.04,1.04) {$X_1e_1$};")
    s.append(r"\node[lab,text=otGreenDark,anchor=north east] at (-1.04,-1.04) {$X_1^3e_1$};")
    s.append(r"\node[lab,text=otGreenDark,anchor=south east] at (-1.06,0.06) {$-e_1$};")
    s.append(r"\node[lab,text=otNavy,anchor=south east] at (-0.04,1.04) {$\Omega e_1$};")
    s.append(r"\end{scope}")
    s.append(r"\node[noteF,anchor=north] at (0.05,-2.05) {pointillés bleus : $e_1 \to \Omega e_1 \to -e_1 \to \Omega^3e_1$\\vert : $e_1 \to X_1e_1 \to -e_1 \to X_1^3e_1 \to e_1$};")
    return tikz("\n".join(s))


FIGURES["e12_orbites"] = _e12_orbites()
