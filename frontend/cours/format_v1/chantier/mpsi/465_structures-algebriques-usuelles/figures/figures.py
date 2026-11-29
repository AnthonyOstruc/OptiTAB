# -*- coding: utf-8 -*-
"""Figures de la notion 465 « Structures algébriques usuelles » (MPSI / MP2I).

Style des livres OptiTAB (livre MPSI, chapitre 8) : objets en bleu marine,
éléments de réponse en vert (otGreenDark), mises en garde en orange.
Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Toutes les coordonnées sont calculées en Python (fonctions et tables ci-dessous) :
verif_465.py importe ce fichier et recontrôle les valeurs dessinées (tables de
Cayley, points de U_n, valeurs de th, solutions de Pell…).
Largeur visée ≤ 6,4 cm de dessin (≈ 650 px avec la marge) : taille réelle sur téléphone.
"""
import cmath
import math

PI = math.pi

PREAMBULE_EXTRA = r"""
\colorlet{cE}{otMuted!18}
\colorlet{cA}{otNavy!17}
\colorlet{cB}{otGreen!32}
\colorlet{cC}{otOrange!34}
\colorlet{otNavySoft}{otNavy!12}
\colorlet{otGreenSoft}{otGreen!26}
\colorlet{otOrangeSoft}{otOrange!26}
\tikzset{
  axe/.style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
  grille/.style={otRule!75,line width=0.35pt},
  grad/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,inner sep=1.2pt},
  lab/.style={font=\normalsize,inner sep=1.5pt},
  fl/.style={otMuted,line width=0.7pt,-{Stealth[length=2.2mm]},shorten <=2pt,shorten >=2pt},
  flv/.style={otGreenDark,line width=0.9pt,-{Stealth[length=2.3mm]},shorten <=2pt,shorten >=2pt},
  noteF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otMuted,align=center},
  noteV/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otGreenDark,align=center},
  noteO/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otOrange!80!black,align=center},
  noteN/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otNavy,align=center},
  boite/.style={draw=otNavy,line width=0.7pt,rounded corners=2pt,fill=white,inner sep=3pt,minimum height=6mm,text=otNavy},
  boiteV/.style={draw=otGreenDark,line width=0.9pt,rounded corners=2pt,fill=otGreenSoft,inner sep=3pt,minimum height=6mm,text=otGreenDark},
  titreF/.style={font=\otMedium\fontsize{9}{11}\selectfont,text=otNavy},
}
"""

V = "otGreenDark"
N = "otNavy"
O_ = "otOrange!80!black"
M_ = "otMuted"


def _n(v):
    return f"{v:.4f}"


def _p(x, y):
    return "(" + _n(x) + "," + _n(y) + ")"


def _pt(t, r=1.0, c=(0.0, 0.0)):
    return _p(c[0] + r * math.cos(t), c[1] + r * math.sin(t))


def tikz(corps, opts="line cap=round,line join=round"):
    return "\\begin{tikzpicture}[" + opts + "]\n" + corps + "\n\\end{tikzpicture}"


FIGURES = {}

# =====================================================================
# Tables de Cayley
# =====================================================================
COULEURS = ["cE", "cA", "cB", "cC"]


def cayley(noms, loi, op, cw=0.78, ch=0.58, x0=0.0, y0=0.0, couleurs=COULEURS, titre=None, police="", cw0=None):
    """Table de Cayley colorée.

    noms : étiquettes LaTeX des éléments (indice 0 = neutre) ; loi(i, j) -> indice
    du produit ; chaque élément a sa couleur (le neutre en gris). cw0 : largeur de
    la colonne des en-têtes de lignes (par défaut cw) ; police : options de police.
    """
    n = len(noms)
    c0 = cw0 or cw
    s = []
    if titre:
        s.append(r"\node[titreF,anchor=south] at " + _p(x0 + (c0 + n * cw) / 2, y0 + 0.08) + " {" + titre + "};")
    s.append(r"\node[lab,text=otMuted" + police + "] at " + _p(x0 + c0 / 2, y0 - ch / 2) + " {$" + op + "$};")
    for j in range(n):
        s.append(r"\node[lab,text=otNavy" + police + "] at " + _p(x0 + c0 + cw * (j + 0.5), y0 - ch / 2) + " {" + noms[j] + "};")
    for i in range(n):
        s.append(r"\node[lab,text=otNavy" + police + "] at " + _p(x0 + c0 / 2 - 0.04, y0 - ch * (i + 1.5)) + " {" + noms[i] + "};")
    # filets de l'en-tête (hors des textes)
    s.append(r"\draw[otMuted,line width=0.6pt] " + _p(x0 + 0.05, y0 - ch) + " -- " + _p(x0 + c0 + n * cw - 0.02, y0 - ch) + ";")
    s.append(r"\draw[otMuted,line width=0.6pt] " + _p(x0 + c0, y0 - 0.04) + " -- " + _p(x0 + c0, y0 - ch * (n + 1) + 0.02) + ";")
    g = 0.035
    for i in range(n):
        for j in range(n):
            k = loi(i, j)
            xa, ya = x0 + c0 + cw * j + g, y0 - ch * (i + 1) - g
            xb, yb = x0 + c0 + cw * (j + 1) - g, y0 - ch * (i + 2) + g
            s.append(r"\fill[" + couleurs[k % len(couleurs)] + ",rounded corners=1.2pt] " + _p(xa, ya) + " rectangle " + _p(xb, yb) + ";")
            s.append(r"\node[lab,text=otInk" + police + "] at " + _p((xa + xb) / 2, (ya + yb) / 2) + " {" + noms[k] + "};")
    return "\n".join(s)


# --- table de U_4 (cours) : éléments 1, i, -1, -i  <->  i^k, k = 0..3
U4 = [1, 1j, -1, -1j]
U4_NOMS = [r"$1$", r"$\mathrm{i}$", r"$-1$", r"$-\mathrm{i}$"]


def loi_u4(i, j):
    return (i + j) % 4  # i^a i^b = i^(a+b)


FIGURES["c_table_u4"] = tikz(
    cayley(U4_NOMS, loi_u4, r"\times", cw=0.82, ch=0.6)
    + "\n" + r"\node[noteF,anchor=north] at " + _p(0.82 * 2.5, -0.6 * 5 - 0.15)
    + r" {chaque élément apparaît une fois\\et une seule dans chaque ligne\\et dans chaque colonne};"
)

# =====================================================================
# COURS
# =====================================================================
# --- 1. hiérarchie des structures
def _hierarchie():
    s = []
    ys = [0.0, -1.55, -3.1, -4.65]
    noms = ["Loi interne", "Groupe", "Anneau", "Corps"]
    ex = [r"$+$, $\times$, $\circ$, $\cup$, $\max$",
          r"$(\mathbb{Z}, +)$, $(\mathbb{U}, \times)$, $(S_X, \circ)$",
          r"$\mathbb{Z}$, $\mathcal{F}(\mathbb{R}, \mathbb{R})$, $\mathcal{M}_2(\mathbb{R})$",
          r"$\mathbb{Q}$, $\mathbb{R}$, $\mathbb{C}$, $\mathbb{Q}[\sqrt{2}]$"]
    fl = ["associativité, neutre,\\\\inverses",
          "seconde loi $\\times$,\\\\distributivité",
          "commutatif, tout\\\\élément non nul inversible"]
    for k, (y, nom, e) in enumerate(zip(ys, noms, ex)):
        st = "boiteV" if k == 3 else "boite"
        s.append(r"\node[" + st + r",minimum width=2.2cm,font=\otMedium\fontsize{9}{11}\selectfont] (b" + str(k) + ") at " + _p(0, y) + " {" + nom + "};")
        s.append(r"\node[lab,anchor=west,text=otInk] at " + _p(1.3, y) + " {" + e + "};")
    for k in range(3):
        s.append(r"\draw[otMuted,line width=0.8pt,-{Stealth[length=2.3mm]}] (b" + str(k) + ".south) -- (b" + str(k + 1) + ".north);")
        s.append(r"\node[noteF,anchor=west,align=left] at " + _p(0.22, (ys[k] + ys[k + 1]) / 2) + " {" + fl[k] + "};")
    return tikz("\n".join(s))


FIGURES["c_hierarchie"] = _hierarchie()

# --- 3. symétries du triangle équilatéral : r o s et s o r
TRI_R = 1.35
TRI = {"A": PI / 2, "B": PI / 2 + 2 * PI / 3, "C": PI / 2 + 4 * PI / 3}


def _sommet(nom, R=TRI_R):
    t = TRI[nom]
    return (R * math.cos(t), R * math.sin(t))


def _axe(nom, R=TRI_R, depasse=0.32):
    """Axe de symétrie passant par un sommet : du sommet jusqu'au-delà du milieu du côté opposé."""
    x, y = _sommet(nom, R)
    u = (-x / R, -y / R)
    L = R / 2 + depasse
    return _p(x, y) + " -- " + _p(u[0] * L, u[1] * L)


# permutations des sommets (vérifiées dans verif_465.py)
PERM_R = {"A": "B", "B": "C", "C": "A"}
PERM_S = {"A": "A", "B": "C", "C": "B"}


def _triangle():
    s = []
    pts = " -- ".join(_p(*_sommet(k)) for k in "ABC")
    s.append(r"\fill[otNavySoft] " + pts + " -- cycle;")
    s.append(r"\draw[otNavy,line width=0.7pt,dash pattern=on 3pt off 2pt] " + _axe("A") + ";")
    s.append(r"\draw[otGreenDark,line width=1pt] " + _axe("C") + ";")
    s.append(r"\draw[otOrange!85!black,line width=1pt] " + _axe("B") + ";")
    s.append(r"\draw[otNavy,line width=1.1pt] " + pts + " -- cycle;")
    for k, anc in (("A", "south"), ("B", "north east"), ("C", "north west")):
        x, y = _sommet(k)
        s.append(r"\fill[otNavy] " + _p(x, y) + " circle (2pt);")
        s.append(r"\node[lab,text=otNavy,anchor=" + anc + "] at " + _p(x, y) + " {$" + k + "$};")
    # rotation r : arc à l'extérieur
    R2 = TRI_R + 0.36
    s.append(r"\draw[otInk,line width=0.75pt,-{Stealth[length=2mm]}] " + _pt(math.radians(112), R2)
             + " arc[start angle=112,end angle=190,radius=" + _n(R2) + "cm];")
    s.append(r"\node[lab,text=otInk] at " + _pt(math.radians(151), R2 + 0.28) + " {$r$};")
    s.append(r"\node[noteN,anchor=north] at " + _p(0, -1.3) + " {tirets : axe de $s$ (fixe $A$)};")
    s.append(r"\node[noteV,anchor=north] at " + _p(0, -1.74) + r" {vert : axe de $r \circ s$ (fixe $C$)};")
    s.append(r"\node[noteO,anchor=north] at " + _p(0, -2.18) + r" {orange : axe de $s \circ r$ (fixe $B$)};")
    return tikz("\n".join(s))


FIGURES["c_triangle"] = _triangle()


# --- 4. U_2 ⊂ U_4 ⊂ U_8
def _u8():
    R = 1.3
    s = [r"\begin{scope}[x=" + _n(R) + "cm,y=" + _n(R) + "cm]"]
    s.append(r"\draw[otRule,line width=0.8pt] (0,0) circle (1);")
    octo = " -- ".join(_pt(2 * PI * k / 8) for k in range(8))
    s.append(r"\draw[otNavy!55,line width=0.8pt] " + octo + " -- cycle;")
    carre = " -- ".join(_pt(2 * PI * k / 4) for k in range(4))
    s.append(r"\fill[otGreen!12] " + carre + " -- cycle;")
    s.append(r"\draw[otGreenDark,line width=1pt] " + carre + " -- cycle;")
    s.append(r"\draw[otOrange!85!black,line width=1.2pt] (-1,0) -- (1,0);")
    for k in range(8):
        col = "otOrange!85!black" if k % 4 == 0 else ("otGreenDark" if k % 2 == 0 else "otNavy")
        s.append(r"\fill[" + col + "] " + _pt(2 * PI * k / 8) + " circle (2.3pt);")
    labs = {0: ("$1$", "west", "otOrange!85!black"), 2: (r"$\mathrm{i}$", "south", "otGreenDark"),
            4: ("$-1$", "east", "otOrange!85!black"), 6: (r"$-\mathrm{i}$", "north", "otGreenDark"),
            1: (r"$\omega$", "south west", "otNavy")}
    for k, (t, anc, col) in labs.items():
        s.append(r"\node[lab,anchor=" + anc + ",text=" + col + "] at " + _pt(2 * PI * k / 8, 1.06) + " {" + t + "};")
    s.append(r"\end{scope}")
    s.append(r"\node[noteF,anchor=north] at (0,-1.85) {$\omega = \mathrm{e}^{\mathrm{i}\pi/4}$ ;\\"
             r"\textcolor{otOrange!80!black}{$\mathbb{U}_2$ : le diamètre} $\subset$ \textcolor{otGreenDark}{$\mathbb{U}_4$ : le carré}\\"
             r"$\subset$ \textcolor{otNavy}{$\mathbb{U}_8$ : l’octogone}};")
    return tikz("\n".join(s))


FIGURES["c_u8"] = _u8()


# --- 5. 2Z ∪ 3Z n'est pas stable
def _reunion():
    u = 0.66
    s = []
    s.append(r"\draw[axe] " + _p(-0.45, 0) + " -- " + _p(8.6 * u, 0) + ";")
    for k in range(0, 9):
        s.append(r"\draw[otMuted,line width=0.5pt] " + _p(k * u, -0.07) + " -- " + _p(k * u, 0.07) + ";")
        s.append(r"\node[grad,anchor=north] at " + _p(k * u, -0.1) + " {$" + str(k) + "$};")
    for k in range(0, 9, 2):
        s.append(r"\fill[otNavy] " + _p(k * u, 0.42) + " circle (2.4pt);")
    for k in range(0, 9, 3):
        s.append(r"\fill[otGreenDark] " + _p(k * u - 0.09, 0.82) + " rectangle " + _p(k * u + 0.09, 0.82 + 0.18) + ";")
    s.append(r"\node[lab,anchor=east,text=otNavy] at " + _p(-0.25, 0.42) + r" {$2\mathbb{Z}$};")
    s.append(r"\node[lab,anchor=east,text=otGreenDark] at " + _p(-0.25, 0.91) + r" {$3\mathbb{Z}$};")
    s.append(r"\draw[otOrange!85!black,line width=1pt] " + _p(5 * u, 0.42) + " circle (3pt);")
    s.append(r"\draw[otOrange!85!black,line width=1pt] " + _p(5 * u, 0.91) + " circle (3pt);")
    s.append(r"\node[noteO,anchor=north] at " + _p(4 * u, -0.5) + r" {$2 + 3 = 5$ n’est ni pair, ni multiple de $3$ :\\$2\mathbb{Z} \cup 3\mathbb{Z}$ n’est pas stable par addition};")
    return tikz("\n".join(s))


FIGURES["c_reunion"] = _reunion()


# --- 6. noyau et image d'un morphisme
def _morphisme():
    s = []
    s.append(r"\draw[otNavy,line width=0.8pt] (0,0) ellipse (0.98 and 1.55);")
    s.append(r"\draw[otGreenDark,line width=0.8pt] (3.75,0) ellipse (0.98 and 1.55);")
    s.append(r"\node[lab,text=otNavy,anchor=south] at (0,1.58) {$G$};")
    s.append(r"\node[lab,text=otGreenDark,anchor=south] at (3.75,1.58) {$G'$};")
    s.append(r"\fill[otNavySoft] (0.06,-0.62) ellipse (0.8 and 0.56);")
    s.append(r"\draw[otNavy,line width=0.7pt] (0.06,-0.62) ellipse (0.8 and 0.56);")
    s.append(r"\node[lab,text=otNavy] at (-0.22,-0.62) {$\operatorname{Ker} f$};")
    s.append(r"\fill[otGreen!16] (3.75,-0.1) ellipse (0.78 and 1.1);")
    s.append(r"\draw[otGreenDark,line width=0.7pt] (3.75,-0.1) ellipse (0.78 and 1.1);")
    s.append(r"\node[lab,text=otGreenDark] at (3.97,-0.22) {$\operatorname{Im} f$};")
    ker = [(0.42, -0.38), (0.5, -0.66), (0.4, -0.93)]
    ep = (3.37, -0.78)
    for (x, y) in ker:
        s.append(r"\fill[otNavy] " + _p(x, y) + " circle (1.5pt);")
        s.append(r"\draw[flv] " + _p(x, y) + " -- " + _p(*ep) + ";")
    s.append(r"\fill[otGreenDark] " + _p(*ep) + " circle (2.2pt);")
    s.append(r"\node[lab,text=otGreenDark,anchor=west] at " + _p(ep[0] + 0.07, ep[1]) + " {$e'$};")
    s.append(r"\fill[otNavy] (0.15,0.72) circle (2pt);")
    s.append(r"\node[lab,text=otNavy,anchor=east] at (0.1,0.72) {$x$};")
    s.append(r"\fill[otGreenDark] (3.37,0.42) circle (2pt);")
    s.append(r"\node[lab,text=otGreenDark,anchor=west] at (3.44,0.42) {$f(x)$};")
    s.append(r"\draw[fl] (0.15,0.72) -- (3.37,0.42);")
    s.append(r"\draw[otMuted,line width=0.7pt,-{Stealth[length=2.2mm]}] (1.0,1.32) .. controls (1.8,1.8) and (2.0,1.8) .. (2.75,1.32);")
    s.append(r"\node[lab,text=otInk,anchor=south] at (1.88,1.7) {$f$};")
    s.append(r"\node[noteF,anchor=north] at (1.88,-1.68) {tout le noyau est envoyé\\sur le neutre $e'$ ; l’image $\operatorname{Im} f$\\est un sous-groupe de $G'$};")
    return tikz("\n".join(s))


FIGURES["c_morphisme"] = _morphisme()

# --- 7. antécédents : t -> e^{it}, noyau 2πZ
EIT_T0 = 2.3
EIT_U = 0.31


def _eit():
    u = EIT_U
    s = []
    xs_v = [-2 * PI, 0, 2 * PI]
    xs_n = [EIT_T0 - 2 * PI, EIT_T0, EIT_T0 + 2 * PI]
    s.append(r"\draw[axe] " + _p(-7.4 * u, 0) + " -- " + _p(9.9 * u, 0) + ";")
    s.append(r"\node[lab,text=otMuted,anchor=west] at " + _p(9.9 * u, 0) + r" {$\mathbb{R}$};")
    for x, t in zip(xs_v, [r"-2\pi", r"0", r"2\pi"]):
        s.append(r"\fill[otGreenDark] " + _p(x * u, 0) + " circle (2.3pt);")
        s.append(r"\node[lab,text=otGreenDark,anchor=north] at " + _p(x * u, -0.08) + " {$" + t + "$};")
    for x, t in zip(xs_n, [r"t_0 - 2\pi", r"t_0", r"t_0 + 2\pi"]):
        s.append(r"\fill[otNavy] " + _p(x * u, 0) + " circle (2.3pt);")
        s.append(r"\node[lab,text=otNavy,anchor=south] at " + _p(x * u, 0.08) + " {$" + t + "$};")
    c = (1.75, -2.05)
    R = 0.72
    s.append(r"\draw[otMuted,line width=0.5pt] " + _p(c[0] - 1.05, c[1]) + " -- " + _p(c[0] + 1.0, c[1]) + ";")
    s.append(r"\draw[otMuted,line width=0.5pt] " + _p(c[0], c[1] - 0.95) + " -- " + _p(c[0], c[1] + 0.95) + ";")
    s.append(r"\draw[otNavy!60,line width=0.9pt] " + _p(*c) + " circle (" + _n(R) + ");")
    s.append(r"\fill[otGreenDark] " + _pt(0, R, c) + " circle (2.4pt);")
    s.append(r"\node[lab,text=otGreenDark,anchor=south west] at " + _pt(0, R, c) + " {$1$};")
    s.append(r"\fill[otNavy] " + _pt(EIT_T0, R, c) + " circle (2.4pt);")
    s.append(r"\node[lab,text=otNavy,anchor=south east] at " + _pt(EIT_T0, R + 0.02, c) + r" {$\mathrm{e}^{\mathrm{i}t_0}$};")
    s.append(r"\node[lab,text=otMuted,anchor=north west] at " + _p(c[0] + 0.62, c[1] - 0.55) + r" {$\mathbb{U}$};")
    s.append(r"\draw[otMuted,line width=1pt,-{Stealth[length=2.6mm]}] " + _p(-0.55, -0.62) + " .. controls " + _p(-0.4, -1.6) + " .. " + _p(0.75, -2.0) + ";")
    s.append(r"\node[lab,text=otInk,anchor=east] at " + _p(-0.5, -1.45) + r" {$t \mapsto \mathrm{e}^{\mathrm{i}t}$};")
    s.append(r"\node[noteF,anchor=north] at " + _p(1.0, -3.05) + r" {même couleur, même image ;\\\textcolor{otGreenDark}{les points verts forment le noyau $2\pi\mathbb{Z}$}};")
    return tikz("\n".join(s))


FIGURES["c_eit"] = _eit()

# --- 8. règle à calcul : ln transforme × en +
REGLE_U = 2.35


def _regle():
    u = REGLE_U
    s = []
    L = u * math.log(10)
    s.append(r"\fill[otSky] " + _p(-0.1, -0.02) + " rectangle " + _p(L + 0.1, 0.42) + ";")
    s.append(r"\draw[otNavy,line width=0.7pt] " + _p(-0.1, -0.02) + " rectangle " + _p(L + 0.1, 0.42) + ";")
    for k in range(1, 11):
        x = u * math.log(k)
        h = 0.3 if k in (1, 2, 3, 6, 10) else 0.18
        s.append(r"\draw[otNavy,line width=0.6pt] " + _p(x, -0.02) + " -- " + _p(x, -0.02 + h) + ";")
        col = "otInk" if k in (1, 2, 3, 6) else "otMuted"
        if k not in (7, 8, 9):
            s.append(r"\node[grad,text=" + col + ",anchor=north] at " + _p(x, -0.07) + " {$" + str(k) + "$};")
    x2, x6 = u * math.log(2), u * math.log(6)
    y1 = 0.78
    s.append(r"\draw[otNavy,line width=0.9pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] " + _p(0, y1) + " -- " + _p(x2, y1) + ";")
    s.append(r"\node[lab,text=otNavy,anchor=south] at " + _p(x2 / 2, y1 + 0.03) + r" {$\ln 2$};")
    s.append(r"\draw[otGreenDark,line width=0.9pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] " + _p(x2, y1) + " -- " + _p(x6, y1) + ";")
    s.append(r"\node[lab,text=otGreenDark,anchor=south] at " + _p((x2 + x6) / 2, y1 + 0.03) + r" {$\ln 3$};")
    y2 = 1.42
    s.append(r"\draw[otOrange!85!black,line width=0.9pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] " + _p(0, y2) + " -- " + _p(x6, y2) + ";")
    s.append(r"\node[lab,text=otOrange!80!black,anchor=south] at " + _p(x6 / 2, y2 + 0.03) + r" {$\ln 6 = \ln 2 + \ln 3$};")
    for x in (0, x2, x6):
        s.append(r"\draw[otMuted,line width=0.4pt,dash pattern=on 1.5pt off 1.5pt] " + _p(x, 0.46) + " -- " + _p(x, y2 if x in (0, x6) else y1) + ";")
    s.append(r"\node[noteF,anchor=north] at " + _p(L / 2, -0.5) + r" {échelle logarithmique : $x$ est placé\\à la distance $\ln x$ de $1$ ; mettre bout\\à bout $\ln 2$ et $\ln 3$ donne $\ln 6$};")
    return tikz("\n".join(s))


FIGURES["c_regle"] = _regle()


# --- 9. deux fonctions non nulles de produit nul
def fsup(x):
    return max(x, 0.0)


def gsup(x):
    return max(-x, 0.0)


def _supports():
    u = 1.05
    s = []
    s.append(r"\draw[axe] " + _p(-2.3 * u, 0) + " -- " + _p(2.4 * u, 0) + ";")
    s.append(r"\draw[axe] " + _p(0, -0.35) + " -- " + _p(0, 2.35 * u) + ";")
    for k in (-2, -1, 1, 2):
        s.append(r"\draw[otMuted,line width=0.5pt] " + _p(k * u, -0.06) + " -- " + _p(k * u, 0.06) + ";")
        s.append(r"\node[grad,anchor=north] at " + _p(k * u, -0.09) + " {$" + str(k).replace("-", "-") + "$};")
    s.append(r"\node[grad,anchor=north east] at (0,-0.04) {$0$};")
    s.append(r"\draw[otNavy,line width=1.5pt] " + _p(-2.1 * u, 0.02) + " -- " + _p(0, 0.02) + " -- " + _p(2.1 * u, 2.1 * u) + ";")
    s.append(r"\draw[otGreenDark,line width=1.5pt] " + _p(-2.1 * u, 2.1 * u) + " -- " + _p(0, -0.02) + " -- " + _p(2.1 * u, -0.02) + ";")
    s.append(r"\node[lab,text=otNavy,anchor=north west] at " + _p(1.55 * u + 0.1, 1.55 * u - 0.05) + r" {$f$};")
    s.append(r"\node[lab,text=otGreenDark,anchor=north east] at " + _p(-1.55 * u - 0.1, 1.55 * u - 0.05) + r" {$g$};")
    s.append(r"\node[noteF,anchor=north] at " + _p(0, -0.55) + r" {$f(x) = \max(x, 0)$, $g(x) = \max(-x, 0)$ :\\en chaque réel, l’une des deux est nulle,\\donc $fg = 0$};")
    return tikz("\n".join(s))


FIGURES["c_supports"] = _supports()

# --- 10. sous-anneaux de C
SOUS_ANNEAUX = {  # nom : (x, y, est un corps)
    r"\mathbb{C}": (1.25, 5.0, True),
    r"\mathbb{R}": (0.0, 3.9, True),
    r"\mathbb{Q}[\sqrt{2}]": (0.0, 2.8, True),
    r"\mathbb{Q}": (0.0, 1.7, True),
    r"\mathbb{D}": (0.0, 0.6, False),
    r"\mathbb{Z}": (1.25, -0.5, False),
    r"\mathbb{Z}[\mathrm{i}]": (2.5, 2.25, False),
}
ARETES = [(r"\mathbb{Z}", r"\mathbb{D}"), (r"\mathbb{D}", r"\mathbb{Q}"), (r"\mathbb{Q}", r"\mathbb{Q}[\sqrt{2}]"),
          (r"\mathbb{Q}[\sqrt{2}]", r"\mathbb{R}"), (r"\mathbb{R}", r"\mathbb{C}"),
          (r"\mathbb{Z}", r"\mathbb{Z}[\mathrm{i}]"), (r"\mathbb{Z}[\mathrm{i}]", r"\mathbb{C}")]


def _inclusions():
    s = []
    ids = {}
    for k, (nom, (x, y, corps)) in enumerate(SOUS_ANNEAUX.items()):
        ids[nom] = f"n{k}"
        st = "boiteV" if corps else "boite"
        s.append(r"\node[" + st + ",minimum width=1.1cm] (n" + str(k) + ") at " + _p(x, y) + " {$" + nom + "$};")
    for a, b in ARETES:
        s.append(r"\draw[otMuted,line width=0.8pt] (" + ids[a] + ") -- (" + ids[b] + ");")
    s.append(r"\node[noteF,anchor=north] at (1.25,-1.05) {un trait relie un anneau (en bas)\\à un anneau qui le contient\\comme sous-anneau ;\\\textcolor{otGreenDark}{en vert : les corps} ;\\\textcolor{otNavy}{en bleu : intègres, pas des corps}};")
    return tikz("\n".join(s))


FIGURES["c_inclusions"] = _inclusions()

# =====================================================================
# EXERCICES
# =====================================================================
# --- nouveau-1 : la moyenne n'est pas associative
def _e1_moyenne():
    u = 1.15
    s = []

    def ligne(y):
        out = [r"\draw[axe] " + _p(-0.35, y) + " -- " + _p(4.6 * u, y) + ";"]
        for k in range(5):
            out.append(r"\draw[otMuted,line width=0.5pt] " + _p(k * u, y - 0.06) + " -- " + _p(k * u, y + 0.06) + ";")
            out.append(r"\node[grad,anchor=north] at " + _p(k * u, y - 0.09) + " {$" + str(k) + "$};")
        return out

    def arc(x0, x1, y, col, h):
        return (r"\draw[" + col + ",line width=0.8pt] " + _p(x0 * u, y + 0.08) + " .. controls "
                + _p(x0 * u, y + h) + " and " + _p(x1 * u, y + h) + " .. " + _p(x1 * u, y + 0.08) + ";")

    y1, y2 = 0.0, -2.0
    s += ligne(y1)
    s.append(arc(0, 4, y1, "otNavy!70", 0.85))
    s.append(r"\fill[otNavy] " + _p(0, y1) + " circle (2pt);")
    s.append(r"\fill[otNavy] " + _p(4 * u, y1) + " circle (2pt);")
    s.append(r"\fill[otGreenDark] " + _p(2 * u, y1) + " circle (2.6pt);")
    s.append(r"\node[noteV,anchor=south] at " + _p(2 * u, y1 + 0.8) + r" {$(0 \star 0) \star 4 = 0 \star 4 = 2$};")
    s += ligne(y2)
    s.append(arc(0, 4, y2, "otMuted!80", 0.85))
    s.append(arc(0, 2, y2, "otOrange!85!black", 0.48))
    s.append(r"\fill[otNavy] " + _p(0, y2) + " circle (2pt);")
    s.append(r"\fill[otNavy] " + _p(4 * u, y2) + " circle (2pt);")
    s.append(r"\fill[otMuted] " + _p(2 * u, y2) + " circle (2pt);")
    s.append(r"\fill[otOrange!85!black] " + _p(1 * u, y2) + " circle (2.6pt);")
    s.append(r"\node[noteO,anchor=south] at " + _p(2 * u, y2 + 0.8) + r" {$0 \star (0 \star 4) = 0 \star 2 = 1$};")
    s.append(r"\node[noteF,anchor=north] at " + _p(2 * u, y2 - 0.45) + r" {$x \star y$ est le milieu de $x$ et $y$ ;\\les deux parenthésages ne donnent\\pas le même point};")
    return tikz("\n".join(s))


FIGURES["e1_moyenne"] = _e1_moyenne()


# --- nouveau-2 : deux parties de C* qui ne sont pas des sous-groupes
def _e2_complexes():
    u = 0.69
    s = []
    # panneau gauche : |z| >= 1
    s.append(r"\begin{scope}[x=" + _n(u) + "cm,y=" + _n(u) + "cm]")
    s.append(r"\fill[otNavy!13,even odd rule] (-1.55,-1.55) rectangle (2.45,1.55) (0,0) circle (1);")
    s.append(r"\draw[axe] (-1.6,0) -- (2.6,0);")
    s.append(r"\draw[axe] (0,-1.6) -- (0,1.7);")
    s.append(r"\draw[otNavy,line width=0.9pt] (0,0) circle (1);")
    s.append(r"\fill[otNavy] (2,0) circle (2.3pt);")
    s.append(r"\node[lab,text=otNavy,anchor=south] at (2,0.06) {$2$};")
    s.append(r"\draw[otOrange!85!black,line width=1pt,fill=white] (0.5,0) circle (2.5pt);")
    s.append(r"\node[lab,text=otOrange!80!black,anchor=north] at (0.5,-0.1) {$\frac{1}{2}$};")
    s.append(r"\end{scope}")
    s.append(r"\node[noteF,anchor=north] at " + _p(0.45 * u, -1.65 * u) + r" {$|z| \ge 1$ : $2$ y est,\\pas son inverse $\frac{1}{2}$};")
    # panneau droit : Re z > 0
    dx = 3.3
    s.append(r"\begin{scope}[xshift=" + _n(dx) + "cm,x=" + _n(u) + "cm,y=" + _n(u) + "cm]")
    s.append(r"\fill[otNavy!13] (0,-1.55) rectangle (1.75,2.45);")
    s.append(r"\draw[axe] (-0.7,0) -- (1.9,0);")
    s.append(r"\draw[otNavy,line width=0.8pt,dash pattern=on 3pt off 2pt] (0,-1.55) -- (0,2.45);")
    s.append(r"\draw[otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}] (0,2.45) -- (0,2.65);")
    s.append(r"\fill[otNavy] (1,1) circle (2.3pt);")
    s.append(r"\node[lab,text=otNavy,anchor=west] at (1.05,1) {$1 + \mathrm{i}$};")
    s.append(r"\draw[otOrange!85!black,line width=1pt,fill=white] (0,2) circle (2.5pt);")
    s.append(r"\node[lab,text=otOrange!80!black,anchor=east] at (-0.08,2) {$2\mathrm{i}$};")
    s.append(r"\end{scope}")
    s.append(r"\node[noteF,anchor=north] at " + _p(dx + 0.55 * u, -1.65 * u) + r" {$\operatorname{Re}(z) > 0$ : le carré\\de $1 + \mathrm{i}$ en sort};")
    return tikz("\n".join(s))


FIGURES["e2_complexes"] = _e2_complexes()


def _e2_fonctions():
    u = 1.45
    s = []
    s.append(r"\draw[axe] " + _p(-0.95 * u, 0) + " -- " + _p(2.05 * u, 0) + ";")
    s.append(r"\draw[axe] " + _p(0, -0.85 * u) + " -- " + _p(0, 1.95 * u) + ";")
    s.append(r"\node[grad,anchor=north west] at (0.03,-0.03) {$0$};")
    s.append(r"\draw[otMuted,line width=0.5pt] " + _p(u, -0.06) + " -- " + _p(u, 0.06) + ";")
    s.append(r"\node[grad,anchor=north east] at " + _p(u - 0.03, -0.03) + " {$1$};")
    s.append(r"\draw[otNavy,line width=1.3pt] " + _p(-0.8 * u, -0.8 * u) + " -- " + _p(1.8 * u, 1.8 * u) + ";")
    s.append(r"\draw[otGreenDark,line width=1.3pt] " + _p(-0.8 * u, 1.8 * u) + " -- " + _p(1.8 * u, -0.8 * u) + ";")
    s.append(r"\draw[otOrange!85!black,line width=1.3pt] " + _p(-0.85 * u, u) + " -- " + _p(1.9 * u, u) + ";")
    s.append(r"\fill[otNavy] (0,0) circle (2.3pt);")
    s.append(r"\fill[otGreenDark] " + _p(u, 0) + " circle (2.3pt);")
    s.append(r"\node[lab,text=otNavy,anchor=north west] at " + _p(1.62 * u + 0.08, 1.62 * u - 0.05) + r" {$f$};")
    s.append(r"\node[lab,text=otGreenDark,anchor=south west] at " + _p(1.62 * u + 0.08, -0.62 * u + 0.05) + r" {$g$};")
    s.append(r"\node[lab,text=otOrange!80!black,anchor=north east] at " + _p(1.9 * u, u - 0.06) + r" {$f + g = 1$};")
    s.append(r"\node[noteF,anchor=north] at " + _p(0.55 * u, -0.95 * u) + r" {$f$ s’annule en $0$, $g$ en $1$,\\mais $f + g$ ne s’annule jamais};")
    return tikz("\n".join(s))


FIGURES["e2_fonctions"] = _e2_fonctions()


# --- nouveau-3 : δ(z) = z / conj(z)
def delta(z):
    return z / z.conjugate()


def _e3_droites():
    u = 1.0
    L = 1.62
    s = []
    s.append(r"\draw[otRule,line width=0.8pt] (0,0) circle (" + _n(u) + ");")
    for k in range(4):
        t = k * PI / 4
        s.append(r"\draw[otGreenDark,line width=1.2pt] " + _pt(t, L * u) + " -- " + _pt(t + PI, L * u) + ";")
    s.append(r"\draw[otGreenDark,line width=1pt,fill=white] (0,0) circle (2.6pt);")
    tags = {0: (r"$1$", "south west", 0.0), 1: (r"$\mathrm{i}$", "north west", 0.0),
            2: (r"$-1$", "south west", 0.0), 3: (r"$-\mathrm{i}$", "north east", 0.0)}
    for k, (t, anc, _) in tags.items():
        ang = k * PI / 4
        x, y = (L * u) * math.cos(ang), (L * u) * math.sin(ang)
        s.append(r"\node[lab,text=otGreenDark,anchor=" + anc + "] at " + _p(x + 0.04, y + (0.04 if "south" in anc else -0.04)) + " {" + t + "};")
    s.append(r"\node[noteF,anchor=north] at " + _p(0, -L * u - 0.12) + r" {$\delta^{-1}(\mathbb{U}_4)$ : quatre droites privées de $O$ ;\\au bout de chacune, la valeur de $\delta(z)$};")
    return tikz("\n".join(s))


FIGURES["e3_droites"] = _e3_droites()

E3_C = [-2, 0, 2]


def _e3_paralleles():
    u = 0.66
    s = []
    xmin, xmax, ymin, ymax = -3.2, 3.3, -1.9, 1.9
    s.append(r"\begin{scope}[x=" + _n(u) + "cm,y=" + _n(u) + "cm]")
    s.append(r"\draw[grille] (-3,-1.8) grid (3,1.8);")
    s.append(r"\draw[axe] (" + _n(xmin) + ",0) -- (" + _n(xmax) + ",0);")
    s.append(r"\draw[axe] (0," + _n(ymin) + ") -- (0," + _n(ymax) + ");")
    s.append(r"\node[lab,text=otMuted,anchor=west] at (" + _n(xmax) + r",0) {$x$};")
    s.append(r"\node[lab,text=otMuted,anchor=south] at (0," + _n(ymax) + r") {$y$};")
    for c in E3_C:
        # droite x - 2y = c dans la fenêtre [-3, 3] x [-1.8, 1.8]
        x0 = max(-3.0, c - 3.6)
        x1 = min(3.0, c + 3.6)
        col = "otGreenDark" if c == 0 else "otNavy"
        lw = "1.3pt" if c == 0 else "1pt"
        s.append(r"\draw[" + col + ",line width=" + lw + "] " + _p(x0, (x0 - c) / 2) + " -- " + _p(x1, (x1 - c) / 2) + ";")
        s.append(r"\fill[" + col + "] " + _p(c, 0) + " circle (2.2pt);")
    s.append(r"\node[lab,text=otNavy,anchor=south west] at " + _p(-2 + 3.6 + 0.05, 1.8) + r" {$c = -2$};")
    s.append(r"\node[lab,text=otGreenDark,anchor=west] at " + _p(3.05, 1.5) + r" {$c = 0$};")
    s.append(r"\node[lab,text=otNavy,anchor=west] at " + _p(3.05, 0.5) + r" {$c = 2$};")
    s.append(r"\end{scope}")
    s.append(r"\node[noteF,anchor=north] at " + _p(0, -1.95 * u) + r" {les droites $x - 2y = c$ : la verte\\est le noyau, les autres lui sont\\parallèles et passent par $(c, 0)$};")
    return tikz("\n".join(s))


FIGURES["e3_paralleles"] = _e3_paralleles()

# --- nouveau-5 : th(a + b) = th a ⊕ th b
E5_A, E5_B = 0.5, 0.8


def oplus(u, v):
    return (u + v) / (1 + u * v)


def _e5_th():
    ux, uy = 1.05, 1.85
    s = []
    s.append(r"\draw[axe] " + _p(-2.65 * ux, 0) + " -- " + _p(2.75 * ux, 0) + ";")
    s.append(r"\draw[axe] " + _p(0, -1.2 * uy) + " -- " + _p(0, 1.25 * uy) + ";")
    s.append(r"\node[lab,text=otMuted,anchor=west] at " + _p(2.75 * ux, 0) + r" {$x$};")
    for yv, t in ((1, r"y = 1"), (-1, r"y = -1")):
        s.append(r"\draw[otRed!85,line width=0.75pt,dash pattern=on 4pt off 2.5pt] " + _p(-2.6 * ux, yv * uy) + " -- " + _p(2.6 * ux, yv * uy) + ";")
    s.append(r"\node[grad,anchor=south east] at " + _p(2.6 * ux, 1 * uy + 0.02) + r" {$y = 1$};")
    s.append(r"\node[grad,anchor=north west] at " + _p(-2.6 * ux, -1 * uy - 0.02) + r" {$y = -1$};")
    pts = " -- ".join(_p(x * ux, math.tanh(x) * uy) for x in [-2.6 + 5.2 * k / 160 for k in range(161)])
    s.append(r"\draw[otNavy,line width=1.35pt] " + pts + ";")
    a, b = E5_A, E5_B
    vals = [(a, math.tanh(a), r"a", r"u", "otNavy"), (b, math.tanh(b), r"b", r"v", "otNavy"),
            (a + b, math.tanh(a + b), r"a + b", r"u \oplus v", "otGreenDark")]
    for x, y, tx, ty, col in vals:
        s.append(r"\draw[guide] " + _p(x * ux, 0) + " -- " + _p(x * ux, y * uy) + " -- " + _p(0, y * uy) + ";")
        s.append(r"\fill[" + col + "] " + _p(x * ux, y * uy) + " circle (2.2pt);")
        s.append(r"\node[lab,text=" + col + ",anchor=north] at " + _p(x * ux, -0.06) + " {$" + tx + "$};")
        s.append(r"\node[lab,text=" + col + ",anchor=east] at " + _p(-0.06, y * uy) + " {$" + ty + "$};")
    s.append(r"\node[lab,text=otNavy,anchor=north west] at " + _p(-2.0 * ux, math.tanh(-2.0) * uy + 0.62) + r" {$\operatorname{th}$};")
    s.append(r"\node[noteF,anchor=north] at " + _p(0, -1.3 * uy) + r" {ici $a = 0{,}5$ et $b = 0{,}8$ : $\operatorname{th}$ envoie\\la somme $a + b$ sur $u \oplus v$};")
    return tikz("\n".join(s))


FIGURES["e5_th"] = _e5_th()


# --- nouveau-6 : u o v et v o u ; homothétie
def _e6_composees():
    u = 0.6
    s = []

    def ligne(y):
        out = [r"\draw[axe] " + _p(-0.3, y) + " -- " + _p(9.6 * u, y) + ";"]
        for k in range(10):
            out.append(r"\draw[otMuted,line width=0.5pt] " + _p(k * u, y - 0.06) + " -- " + _p(k * u, y + 0.06) + ";")
            out.append(r"\node[grad,anchor=north] at " + _p(k * u, y - 0.09) + " {$" + str(k) + "$};")
        return out

    def saut(x0, x1, y, col, h, lab):
        out = [r"\draw[" + col + ",line width=0.9pt,-{Stealth[length=2mm]}] " + _p(x0 * u, y + 0.1) + " .. controls "
               + _p(x0 * u, y + h) + " and " + _p(x1 * u, y + h) + " .. " + _p(x1 * u, y + 0.1) + ";"]
        out.append(r"\node[lab,text=" + col + ",anchor=south] at " + _p((x0 + x1) / 2 * u, y + 0.75 * h + 0.02) + " {" + lab + "};")
        return out

    y1, y2 = 0.0, -1.85
    s.append(r"\node[noteN,anchor=south west] at " + _p(-0.3, y1 + 0.95) + r" {$u \circ v$ : ajouter $1$, puis doubler};")
    s += ligne(y1)
    s += saut(3, 4, y1, "otNavy", 0.55, r"$+1$")
    s += saut(4, 8, y1, "otNavy", 0.7, r"$\times 2$")
    s.append(r"\fill[otNavy] " + _p(3 * u, y1) + " circle (2pt);")
    s.append(r"\fill[otGreenDark] " + _p(8 * u, y1) + " circle (2.6pt);")
    s.append(r"\node[noteN,anchor=south west] at " + _p(-0.3, y2 + 0.95) + r" {$v \circ u$ : doubler, puis ajouter $1$};")
    s += ligne(y2)
    s += saut(3, 6, y2, "otOrange!85!black", 0.6, r"$\times 2$")
    s += saut(6, 7, y2, "otOrange!85!black", 0.55, r"$+1$")
    s.append(r"\fill[otNavy] " + _p(3 * u, y2) + " circle (2pt);")
    s.append(r"\fill[otOrange!85!black] " + _p(7 * u, y2) + " circle (2.6pt);")
    s.append(r"\node[noteF,anchor=north] at " + _p(4.5 * u, y2 - 0.45) + r" {en partant de $3$ : $8 \ne 7$, donc $u \circ v \ne v \circ u$};")
    return tikz("\n".join(s))


FIGURES["e6_composees"] = _e6_composees()

E6_A, E6_B, E6_X = 0.5, 1.0, -2.0


def f_aff(a, b):
    return lambda x: a * x + b


def _e6_homothetie():
    u = 1.15
    a, b, x = E6_A, E6_B, E6_X
    w = b / (1 - a)
    f = f_aff(a, b)
    xs = [x, f(x), f(f(x))]
    s = []
    s.append(r"\draw[axe] " + _p(-2.5 * u, 0) + " -- " + _p(2.7 * u, 0) + ";")
    noms = [r"x", r"f(x)", r"f^2(x)"]
    for k, (v, nm) in enumerate(zip(xs, noms)):
        s.append(r"\fill[otNavy] " + _p(v * u, 0) + " circle (2.2pt);")
        s.append(r"\node[lab,text=otNavy,anchor=north] at " + _p(v * u, -0.08) + " {$" + nm + "$};")
        s.append(r"\node[grad,anchor=north] at " + _p(v * u, -0.52) + " {$" + (f"{v:g}".replace("-", "-")) + "$};")
    s.append(r"\fill[otGreenDark] " + _p(w * u, 0) + " circle (2.6pt);")
    s.append(r"\node[lab,text=otGreenDark,anchor=north] at " + _p(w * u, -0.08) + r" {$\omega$};")
    s.append(r"\node[grad,anchor=north] at " + _p(w * u, -0.52) + " {$" + f"{w:g}" + "$};")
    for k in range(2):
        x0, x1 = xs[k] * u, xs[k + 1] * u
        h = 0.75 - 0.25 * k
        s.append(r"\draw[otNavy,line width=0.9pt,-{Stealth[length=2mm]}] " + _p(x0, 0.1) + " .. controls " + _p(x0, h) + " and " + _p(x1, h) + " .. " + _p(x1, 0.1) + ";")
    s.append(r"\node[noteF,anchor=north] at " + _p(0, -1.0) + r" {$f(x) = \frac{1}{2}x + 1$, point fixe $\omega = 2$ :\\chaque application de $f$ divise\\par $2$ la distance à $\omega$};")
    return tikz("\n".join(s))


FIGURES["e6_homothetie"] = _e6_homothetie()

# --- nouveau-7 : rectangle, tables, hexagone
RECT_L, RECT_H = 1.75, 1.05


def _e7_rectangle():
    L, H = RECT_L, RECT_H
    s = []
    s.append(r"\fill[otNavySoft] " + _p(-L, -H) + " rectangle " + _p(L, H) + ";")
    s.append(r"\draw[otNavy,line width=0.7pt,dash pattern=on 3pt off 2pt] " + _p(-L - 0.5, 0) + " -- " + _p(L + 0.5, 0) + ";")
    s.append(r"\draw[otNavy,line width=0.7pt,dash pattern=on 3pt off 2pt] " + _p(0, -H - 0.45) + " -- " + _p(0, H + 0.45) + ";")
    s.append(r"\draw[otNavy,line width=1.1pt] " + _p(-L, -H) + " rectangle " + _p(L, H) + ";")
    for nom, (x, y), anc in (("A", (-L, -H), "north east"), ("B", (L, -H), "north west"),
                             ("C", (L, H), "south west"), ("D", (-L, H), "south east")):
        s.append(r"\fill[otNavy] " + _p(x, y) + " circle (2pt);")
        s.append(r"\node[lab,text=otNavy,anchor=" + anc + "] at " + _p(x, y) + " {$" + nom + "$};")
    s.append(r"\fill[otInk] (0,0) circle (1.6pt);")
    s.append(r"\node[lab,text=otInk,anchor=north east] at (-0.03,-0.03) {$O$};")
    s.append(r"\node[lab,text=otNavy,anchor=west] at " + _p(L + 0.5, 0) + r" {$\Delta_1$};")
    s.append(r"\node[lab,text=otNavy,anchor=south] at " + _p(0, H + 0.45) + r" {$\Delta_2$};")
    return tikz("\n".join(s))


FIGURES["e7_rectangle"] = _e7_rectangle()

# éléments de V dans l'ordre id, s1, s2, r ; action sur (x, y) par (ε, ε')
V_SIGNES = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
V_NOMS = [r"$\mathrm{id}$", r"$s_1$", r"$s_2$", r"$r$"]
K_NOMS = [r"$(1, 1)$", r"$(1, -1)$", r"$(-1, 1)$", r"$(-1, -1)$"]


def loi_signes(i, j):
    e = (V_SIGNES[i][0] * V_SIGNES[j][0], V_SIGNES[i][1] * V_SIGNES[j][1])
    return V_SIGNES.index(e)


def _e7_tables():
    t1 = cayley(V_NOMS, loi_signes, r"\circ", cw=0.78, ch=0.56, x0=0.97, y0=0.0, titre=r"la table de $(V, \circ)$")
    t2 = cayley(K_NOMS, loi_signes, r"\cdot", cw=1.15, ch=0.56, x0=0.0, y0=-3.55, police=",font=\\small", cw0=1.12,
                titre=r"la table de $\mathbb{U}_2 \times \mathbb{U}_2$")
    note = (r"\node[noteF,anchor=north] at " + _p(1.12 + 2.3, -3.55 - 0.56 * 5 - 0.12)
            + r" {$\Phi$ envoie $\mathrm{id}$, $s_1$, $s_2$, $r$ sur\\$(1, 1)$, $(1, -1)$, $(-1, 1)$, $(-1, -1)$ :\\les deux tables ont\\les mêmes couleurs};")
    return tikz(t1 + "\n" + t2 + "\n" + note)


FIGURES["e7_tables"] = _e7_tables()


def _e7_hexagone():
    R = 1.3
    s = [r"\begin{scope}[x=" + _n(R) + "cm,y=" + _n(R) + "cm]"]
    s.append(r"\draw[otRule,line width=0.8pt] (0,0) circle (1);")
    t1 = " -- ".join(_pt(2 * PI * k / 3) for k in range(3))
    t2 = " -- ".join(_pt(PI + 2 * PI * k / 3) for k in range(3))
    s.append(r"\draw[otNavy,line width=1pt] " + t1 + " -- cycle;")
    s.append(r"\draw[otGreenDark,line width=1pt] " + t2 + " -- cycle;")
    labs = [(0, "$1$", N, "west"), (2 * PI / 3, "$j$", N, None), (4 * PI / 3, "$j^2$", N, None),
            (PI, "$-1$", V, "east"), (PI + 2 * PI / 3, "$-j$", V, None), (PI + 4 * PI / 3, "$-j^2$", V, None)]
    for t, lab, col, anc in labs:
        s.append(r"\fill[" + col + "] " + _pt(t) + " circle (2.3pt);")
        a = anc or f"{(math.degrees(t) + 180) % 360:.0f}"
        s.append(r"\node[lab,text=" + col + ",anchor=" + a + "] at " + _pt(t, 1.07) + " {" + lab + "};")
    s.append(r"\end{scope}")
    s.append(r"\node[noteF,anchor=north] at (0,-1.62) {\textcolor{otNavy}{$\mathbb{U}_3$} et \textcolor{otGreenDark}{$-\mathbb{U}_3$} forment $\mathbb{U}_6$ ;\\chaque racine sixième s’écrit $uv$,\\avec $u = \pm 1$ et $v \in \mathbb{U}_3$};")
    return tikz("\n".join(s))


FIGURES["e7_hexagone"] = _e7_hexagone()

# --- nouveau-8 : une suite qui s'annule est un diviseur de zéro
E8_U = [1.2, 0.8, 0.0, 1.0, 0.6, 1.1, 0.9]
E8_N0 = 2


def _e8_suites():
    ux, uy = 0.72, 0.85
    s = []

    def tige(y0, vals, col, nom, special=None):
        out = [r"\draw[axe] " + _p(-0.3, y0) + " -- " + _p(6.7 * ux, y0) + ";"]
        out.append(r"\node[lab,text=" + col + ",anchor=east] at " + _p(-0.32, y0 + 0.55 * uy) + " {$" + nom + "$};")
        for n, v in enumerate(vals):
            x = n * ux
            if v != 0:
                out.append(r"\draw[" + col + ",line width=1.1pt] " + _p(x, y0) + " -- " + _p(x, y0 + v * uy) + ";")
                out.append(r"\fill[" + col + "] " + _p(x, y0 + v * uy) + " circle (2pt);")
            else:
                c2 = "otOrange!85!black" if special == n else col
                out.append(r"\draw[" + c2 + ",line width=1pt,fill=white] " + _p(x, y0) + " circle (2.4pt);")
        return out

    y1, y2 = 0.0, -1.75
    s += tige(y1, E8_U, "otNavy", "u", special=E8_N0)
    v = [1.0 if n == E8_N0 else 0.0 for n in range(7)]
    s += tige(y2, v, "otGreenDark", "v")
    for n in range(7):
        s.append(r"\node[grad,anchor=north] at " + _p(n * ux, y2 - 0.08) + " {$" + str(n) + "$};")
    s.append(r"\node[noteO,anchor=south] at " + _p(E8_N0 * ux + 0.05, y1 + 1.3 * uy) + r" {$u_2 = 0$};")
    s.append(r"\node[noteF,anchor=north] at " + _p(3 * ux, y2 - 0.55) + r" {$v$ vaut $1$ en $2$ et $0$ ailleurs :\\à chaque indice, $u_n$ ou $v_n$ est nul,\\donc $uv = 0$};")
    return tikz("\n".join(s))


FIGURES["e8_suites"] = _e8_suites()

# --- nouveau-9 : treillis des sous-groupes de U_12 ; U_4 ∩ U_6
TREILLIS = {12: (1.6, 3.3), 4: (0.4, 2.2), 6: (2.8, 2.2), 2: (0.4, 1.1), 3: (2.8, 1.1), 1: (1.6, 0.0)}


def couverture(n):
    """Couples (d, d') de diviseurs de n avec d | d', d ≠ d', sans diviseur strictement entre."""
    D = [d for d in range(1, n + 1) if n % d == 0]
    out = []
    for d in D:
        for e in D:
            if d != e and e % d == 0 and not any(m not in (d, e) and m % d == 0 and e % m == 0 for m in D):
                out.append((d, e))
    return out


def _e9_treillis():
    s = []
    for d, (x, y) in TREILLIS.items():
        nom = r"\{1\}" if d == 1 else r"\mathbb{U}_{" + str(d) + "}"
        st = "boiteV" if d == 12 else "boite"
        s.append(r"\node[" + st + ",minimum width=1.05cm] (u" + str(d) + ") at " + _p(x, y) + " {$" + nom + "$};")
    for d, e in couverture(12):
        s.append(r"\draw[otMuted,line width=0.8pt] (u" + str(d) + ") -- (u" + str(e) + ");")
    s.append(r"\node[noteF,anchor=north] at (1.6,-0.55) {un trait relie $\mathbb{U}_d$ (en bas)\\à $\mathbb{U}_{d'}$ (en haut) quand $\mathbb{U}_d \subset \mathbb{U}_{d'}$,\\c’est-à-dire quand $d$ divise $d'$};")
    return tikz("\n".join(s))


FIGURES["e9_treillis"] = _e9_treillis()


def _e9_intersection():
    R = 1.35
    s = [r"\begin{scope}[x=" + _n(R) + "cm,y=" + _n(R) + "cm]"]
    s.append(r"\draw[otRule,line width=0.8pt] (0,0) circle (1);")
    carre = " -- ".join(_pt(2 * PI * k / 4) for k in range(4))
    hexa = " -- ".join(_pt(2 * PI * k / 6) for k in range(6))
    s.append(r"\draw[otNavy,line width=1pt] " + carre + " -- cycle;")
    s.append(r"\draw[otGreenDark,line width=1pt] " + hexa + " -- cycle;")
    for k in range(4):
        s.append(r"\fill[otNavy] " + _pt(2 * PI * k / 4) + " circle (2.3pt);")
    for k in range(6):
        s.append(r"\fill[otGreenDark] " + _pt(2 * PI * k / 6) + " circle (2.3pt);")
    for t in (0, PI):
        s.append(r"\fill[otOrange!85!black] " + _pt(t) + " circle (2.8pt);")
    s.append(r"\node[lab,anchor=west,text=otOrange!80!black] at " + _pt(0, 1.06) + " {$1$};")
    s.append(r"\node[lab,anchor=east,text=otOrange!80!black] at " + _pt(PI, 1.06) + " {$-1$};")
    s.append(r"\node[lab,anchor=south,text=otNavy] at " + _pt(PI / 2, 1.06) + r" {$\mathrm{i}$};")
    s.append(r"\node[lab,anchor=south west,text=otGreenDark] at " + _pt(PI / 3, 1.06) + r" {$\mathrm{e}^{\mathrm{i}\pi/3}$};")
    t5 = 5 * PI / 6
    s.append(r"\draw[otOrange!85!black,line width=1pt,fill=white] " + _pt(t5) + " circle (2.6pt);")
    s.append(r"\node[lab,anchor=south east,text=otOrange!80!black] at " + _pt(t5, 1.07) + r" {$\mathrm{e}^{5\mathrm{i}\pi/6}$};")
    s.append(r"\end{scope}")
    s.append(r"\node[noteF,anchor=north] at (0,-1.6) {\textcolor{otNavy}{$\mathbb{U}_4$ : le carré}, \textcolor{otGreenDark}{$\mathbb{U}_6$ : l’hexagone} ;\\"
             r"\textcolor{otOrange!80!black}{$\mathbb{U}_4 \cap \mathbb{U}_6 = \{1, -1\} = \mathbb{U}_2$}, car $4 \wedge 6 = 2$ ;\\"
             r"le produit $\mathrm{i}\,\mathrm{e}^{\mathrm{i}\pi/3} = \mathrm{e}^{5\mathrm{i}\pi/6}$ sort de $\mathbb{U}_4 \cup \mathbb{U}_6$};")
    return tikz("\n".join(s))


FIGURES["e9_intersection"] = _e9_intersection()


# --- nouveau-10 : un morphisme d'anneaux de R dans R est croissant et fixe Q
def _e10_encadrement():
    s = []
    yh, yb = 0.0, -1.7
    s.append(r"\draw[axe] (0.6," + _n(yh) + ") -- (4.7," + _n(yh) + ");")
    s.append(r"\draw[axe] (0.6," + _n(yb) + ") -- (4.7," + _n(yb) + ");")
    s.append(r"\node[lab,text=otMuted,anchor=east] at (0.55," + _n(yh) + r") {départ};")
    xr, xx, xfx = 2.6, 3.9, 1.3
    s.append(r"\fill[otGreenDark] " + _p(xr, yh) + " circle (2.3pt);")
    s.append(r"\node[lab,text=otGreenDark,anchor=south] at " + _p(xr, yh + 0.08) + r" {$r$};")
    s.append(r"\fill[otNavy] " + _p(xx, yh) + " circle (2.3pt);")
    s.append(r"\node[lab,text=otNavy,anchor=south] at " + _p(xx, yh + 0.08) + r" {$x$};")
    s.append(r"\fill[otGreenDark] " + _p(xr, yb) + " circle (2.3pt);")
    s.append(r"\node[lab,text=otGreenDark,anchor=north] at " + _p(xr, yb - 0.08) + r" {$f(r) = r$};")
    s.append(r"\fill[otOrange!85!black] " + _p(xfx, yb) + " circle (2.3pt);")
    s.append(r"\node[lab,text=otOrange!80!black,anchor=north] at " + _p(xfx, yb - 0.08) + r" {$f(x)$};")
    s.append(r"\draw[flv] " + _p(xr, yh - 0.08) + " -- " + _p(xr, yb + 0.08) + ";")
    s.append(r"\draw[otOrange!85!black,line width=0.9pt,-{Stealth[length=2.3mm]},shorten <=2pt,shorten >=2pt] " + _p(xx, yh - 0.08) + " -- " + _p(xfx, yb + 0.08) + ";")
    s.append(r"\node[lab,text=otMuted,anchor=east] at (0.55," + _n(yb) + r") {arrivée};")
    s.append(r"\node[noteF,anchor=north] at (2.4,-2.45) {si $f(x) < r < x$, les flèches\\se croisent : $f$ inverserait l’ordre\\de $r$ et $x$, c’est impossible};")
    return tikz("\n".join(s))


FIGURES["e10_encadrement"] = _e10_encadrement()


# --- nouveau-11 : sous-groupes de R
def _e11_reseau():
    u = 1.25
    s = []
    s.append(r"\draw[axe] " + _p(-1.4 * u, 0) + " -- " + _p(3.6 * u, 0) + ";")
    for k, t in zip(range(-1, 4), [r"-\alpha", r"0", r"\alpha", r"2\alpha", r"3\alpha"]):
        s.append(r"\fill[otNavy] " + _p(k * u, 0) + " circle (2.2pt);")
        s.append(r"\node[lab,text=otNavy,anchor=north] at " + _p(k * u, -0.08) + " {$" + t + "$};")
    x = 2.62
    s.append(r"\fill[otOrange!85!black] " + _p(x * u, 0) + " circle (2.4pt);")
    s.append(r"\node[lab,text=otOrange!80!black,anchor=south] at " + _p(x * u + 0.05, 0.08) + r" {$x$};")
    s.append(r"\draw[otOrange!85!black,line width=0.8pt,decorate,decoration={brace,amplitude=4pt}] " + _p(2 * u, 0.62) + " -- " + _p(x * u, 0.62) + ";")
    s.append(r"\node[noteO,anchor=south] at " + _p((2 + x) / 2 * u, 0.78) + r" {$x - 2\alpha \in [0\,;\alpha[$};")
    s.append(r"\node[noteF,anchor=north] at " + _p(1.1 * u, -0.6) + r" {un élément $x$ de $H$ hors de $\alpha\mathbb{Z}$\\donnerait un élément de $H$\\dans $\left]0\,;\alpha\right[$ : impossible};")
    return tikz("\n".join(s))


FIGURES["e11_reseau"] = _e11_reseau()

E11_H, E11_A, E11_B = 0.7, 3.15, 4.05


def _e11_pas():
    h, a, b = E11_H, E11_A, E11_B
    k = math.floor(a / h) + 1
    s = []
    s.append(r"\draw[axe] " + _p(-0.3, 0) + " -- " + _p(5.0, 0) + ";")
    s.append(r"\draw[otOrange!85!black,line width=3pt,line cap=butt,opacity=0.85] " + _p(a, 0) + " -- " + _p(b, 0) + ";")
    for m in range(0, 7):
        col = "otGreenDark" if m == k else "otNavy"
        r_ = "2.7pt" if m == k else "2pt"
        s.append(r"\fill[" + col + "] " + _p(m * h, 0) + " circle (" + r_ + ");")
    s.append(r"\node[lab,text=otNavy,anchor=north] at " + _p(0, -0.08) + r" {$0$};")
    s.append(r"\node[lab,text=otNavy,anchor=north] at " + _p(h, -0.08) + r" {$h$};")
    s.append(r"\node[lab,text=otNavy,anchor=north] at " + _p(2 * h, -0.08) + r" {$2h$};")
    s.append(r"\node[lab,text=otGreenDark,anchor=north] at " + _p(k * h, -0.08) + r" {$kh$};")
    s.append(r"\node[lab,text=otOrange!80!black,anchor=south] at " + _p(a, 0.1) + r" {$a$};")
    s.append(r"\node[lab,text=otOrange!80!black,anchor=south] at " + _p(b, 0.1) + r" {$b$};")
    s.append(r"\node[noteF,anchor=north] at " + _p(2.35, -0.6) + r" {les multiples de $h$ avancent\\par pas de $h < b - a$ : l’un d’eux\\tombe dans $\left]a\,;b\right[$};")
    return tikz("\n".join(s))


FIGURES["e11_pas"] = _e11_pas()

E11_NMAX = (20, 200)


def _e11_cercle():
    R = 1.0
    s = []
    for panneau, (dx, nmax) in enumerate(zip((0.0, 3.4), E11_NMAX)):
        s.append(r"\begin{scope}[xshift=" + _n(dx) + "cm,x=" + _n(R) + "cm,y=" + _n(R) + "cm]")
        s.append(r"\draw[otRule,line width=0.8pt] (0,0) circle (1);")
        for n in range(nmax + 1):
            if panneau == 0 and n <= 3:
                continue
            s.append(r"\fill[otNavy!80] " + _pt(n) + " circle (" + ("1.7pt" if panneau == 0 else "1pt") + ");")
        if panneau == 0:
            for n, anc in ((0, "west"), (1, None), (2, None), (3, None)):
                s.append(r"\fill[otGreenDark] " + _pt(n) + " circle (2.3pt);")
                a = anc or f"{(math.degrees(n) + 180) % 360:.0f}"
                tx = "$1$" if n == 0 else (r"$\mathrm{e}^{\mathrm{i}}$" if n == 1 else r"$\mathrm{e}^{" + str(n) + r"\mathrm{i}}$")
                s.append(r"\node[lab,text=otGreenDark,anchor=" + a + "] at " + _pt(n, 1.08) + " {" + tx + "};")
        s.append(r"\end{scope}")
        s.append(r"\node[noteF,anchor=north] at " + _p(dx, -1.3) + r" {$0 \le n \le " + str(nmax) + r"$};")
    s.append(r"\node[noteF,anchor=north] at (1.7,-1.75) {les points $\mathrm{e}^{\mathrm{i}n}$ ne reviennent jamais\\en $1$ et remplissent peu à peu le cercle};")
    return tikz("\n".join(s))


FIGURES["e11_cercle"] = _e11_cercle()

# --- nouveau-12 : hyperboles x² − 2y² = ±1
E12_U = 0.7
E12_PTS = [(1, 0), (1, 1), (3, 2), (7, 5)]  # puissances 0..3 de 1 + √2


def _e12(corrige):
    u = E12_U
    xmax, ymax = 7.6, 5.6
    s = [r"\begin{scope}[x=" + _n(u) + "cm,y=" + _n(u) + "cm]"]
    s.append(r"\draw[grille] (0,0) grid (7,5);")
    s.append(r"\draw[axe] (0,0) -- (" + _n(xmax + 0.3) + ",0);")
    s.append(r"\draw[axe] (0,0) -- (0," + _n(ymax + 0.3) + ");")
    s.append(r"\node[lab,text=otMuted,anchor=west] at (" + _n(xmax + 0.3) + r",0) {$x$};")
    s.append(r"\node[lab,text=otMuted,anchor=south] at (0," + _n(ymax + 0.3) + r") {$y$};")
    for k in range(1, 8):
        s.append(r"\node[grad,anchor=north] at (" + str(k) + ",-0.05) {$" + str(k) + "$};")
    for k in range(1, 6):
        s.append(r"\node[grad,anchor=east] at (-0.05," + str(k) + ") {$" + str(k) + "$};")
    s.append(r"\node[grad,anchor=north east] at (0,0) {$0$};")
    # x² − 2y² = 1 : y = sqrt((x² − 1)/2), x ≥ 1
    p1 = " -- ".join(_p(x, math.sqrt((x * x - 1) / 2)) for x in [1 + (xmax - 1) * k / 120 for k in range(121)])
    # x² − 2y² = −1 : x = sqrt(2y² − 1), y ≥ 1/√2 (tracé en y pour la tangente verticale)
    ys = [1 / math.sqrt(2) + (5.42 - 1 / math.sqrt(2)) * k / 120 for k in range(121)]
    p2 = " -- ".join(_p(math.sqrt(max(2 * y * y - 1, 0)), y) for y in ys)
    s.append(r"\draw[otNavy,line width=1.2pt] " + p1 + ";")
    s.append(r"\draw[otOrange!85!black,line width=1.2pt] " + p2 + ";")
    s.append(r"\node[lab,text=otOrange!80!black,anchor=west] at (0.25,4.75) {$x^2 - 2y^2 = -1$};")
    s.append(r"\node[lab,text=otNavy,anchor=west] at (4.2,0.65) {$x^2 - 2y^2 = 1$};")
    if corrige:
        noms = ["$1$", r"$\omega$", r"$\omega^2$", r"$\omega^3$"]
        ancres = ["south east", "south east", "north west", "north west"]
        decal = [(-0.05, 0.05), (-0.07, 0.12), (0, 0), (0, 0)]
        for (x, y), nm, anc, (dx, dy) in zip(E12_PTS, noms, ancres, decal):
            s.append(r"\fill[otGreenDark] (" + str(x) + "," + str(y) + ") circle (2.8pt);")
            s.append(r"\node[lab,text=otGreenDark,anchor=" + anc + "] at (" + str(x + dx) + "," + str(y + dy) + ") {" + nm + "};")
    s.append(r"\end{scope}")
    if corrige:
        s.append(r"\node[noteF,anchor=north] at " + _p(3.8 * u, -0.55) + r" {les inversibles $a + b\sqrt{2}$, $a, b \ge 0$ :\\\textcolor{otGreenDark}{les $\omega^n$ (ici $n \le 3$)}, tour à tour\\sur les deux courbes};")
    else:
        s.append(r"\node[noteF,anchor=north] at " + _p(3.8 * u, -0.55) + r" {les courbes $x^2 - 2y^2 = \pm 1$ pour $x \ge 0$ et $y \ge 0$};")
    return "\n".join(["\\begin{tikzpicture}[line cap=round,line join=round]"] + s + ["\\end{tikzpicture}"])


FIGURES["e12_hyperboles"] = _e12(False)
FIGURES["e12_points"] = _e12(True)
