# -*- coding: utf-8 -*-
"""Figures de la notion 470 « Matrices » (MPSI / MP2I).

Style des livres OptiTAB (livre MPSI, chapitre 13) : objets en bleu marine,
éléments de réponse en vert (otGreenDark), mises en garde en orange.
Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Toutes les valeurs dessinées (vecteurs, matrices, bases, points) sont rangées
ou calculées en Python ci-dessous : verif_470.py importe ce fichier et
recontrôle chacune d’elles avec sympy.
Figures de l’espace : projection calculée en Python (classe Vue3D, reprise du
chapitre 469), parties cachées en pointillés.
Largeur visée ≤ 6,4 cm de dessin (≈ 650 px avec la marge) : taille réelle sur téléphone.
"""
import math
from fractions import Fraction as Fr

FIGURES = {}

PREAMBULE_EXTRA = r"""
\colorlet{otNavySoft}{otNavy!12}
\colorlet{otGreenSoft}{otGreen!26}
\colorlet{otOrangeSoft}{otOrange!26}
\tikzset{
  axe/.style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
  axe3/.style={otMuted!80,line width=0.55pt,-{Stealth[length=2mm]}},
  lab/.style={font=\normalsize,inner sep=1.5pt},
  labs/.style={font=\small,inner sep=1.2pt},
  vecN/.style={otNavy,line width=1.1pt,-{Stealth[length=2.5mm]}},
  vecV/.style={otGreenDark,line width=1.2pt,-{Stealth[length=2.6mm]}},
  vecO/.style={otOrange!85!black,line width=1.1pt,-{Stealth[length=2.5mm]}},
  vecI/.style={otInk,line width=1.1pt,-{Stealth[length=2.5mm]}},
  vecM/.style={otMuted,line width=0.9pt,-{Stealth[length=2.3mm]}},
  fl/.style={otMuted,line width=0.75pt,-{Stealth[length=2.3mm]}},
  flN/.style={otNavy,line width=0.85pt,-{Stealth[length=2.4mm]}},
  flV/.style={otGreenDark,line width=1pt,-{Stealth[length=2.5mm]}},
  flO/.style={otOrange!85!black,line width=0.9pt,-{Stealth[length=2.4mm]}},
  pointille/.style={otMuted,line width=0.6pt,dash pattern=on 2.2pt off 1.6pt},
  pointilleV/.style={otGreenDark,line width=0.7pt,dash pattern=on 2.4pt off 1.6pt},
  pointilleO/.style={otOrange!85!black,line width=0.7pt,dash pattern=on 2.4pt off 1.6pt},
  cache/.style={dash pattern=on 2pt off 1.8pt},
  noteF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otMuted,align=center},
  noteV/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otGreenDark,align=center},
  noteO/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otOrange!80!black,align=center},
  noteN/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otNavy,align=center},
  titreF/.style={font=\otMedium\fontsize{9}{11}\selectfont,text=otNavy,align=center},
  boite/.style={draw=otNavy,line width=0.7pt,rounded corners=2pt,fill=white,inner sep=3pt,minimum height=6mm,text=otNavy,font=\otMedium\fontsize{8.5}{10.5}\selectfont,align=center},
  boiteV/.style={draw=otGreenDark,line width=0.9pt,rounded corners=2pt,fill=otGreenSoft,inner sep=3pt,minimum height=6mm,text=otGreenDark,font=\otMedium\fontsize{8.5}{10.5}\selectfont,align=center},
  boiteO/.style={draw=otOrange!85!black,line width=0.8pt,rounded corners=2pt,fill=otOrangeSoft,inner sep=3pt,minimum height=6mm,text=otOrange!70!black,font=\otMedium\fontsize{8.5}{10.5}\selectfont,align=center},
  boiteM/.style={draw=otMuted,line width=0.6pt,rounded corners=2pt,fill=white,inner sep=3pt,minimum height=6mm,text=otInk,font=\normalsize,align=center},
  planN/.style={fill=otNavy!14,fill opacity=0.85},
  planNb/.style={draw=otNavy!80,line width=0.6pt},
  planV/.style={fill=otGreen!22,fill opacity=0.8},
  planVb/.style={draw=otGreenDark!85,line width=0.6pt},
  geoPoint/.style={circle,fill=otNavy,inner sep=0pt,minimum size=3.6pt},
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


def mat_vec(M, X):
    return [sum(M[i][k] * X[k] for k in range(len(X))) for i in range(len(M))]


def mat_mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


# =====================================================================
# Outils de dessin (repris des chapitres 466 et 469)
# =====================================================================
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


def accolade_h(x0, x1, y, texte, dessous=False, couleur="otMuted", style="labs"):
    """Accolade horizontale de x0 à x1 à la hauteur y (au-dessus par défaut)."""
    if dessous:
        cmd = (r"\draw[" + couleur + r",line width=0.6pt,decorate,decoration={brace,amplitude=4pt,mirror}] "
               + _p(x0, y) + " -- " + _p(x1, y) + ";")
        lab = r"\node[" + style + ",text=" + couleur + ",anchor=north] at " + _p((x0 + x1) / 2, y - 0.17) + " {" + texte + "};"
    else:
        cmd = (r"\draw[" + couleur + r",line width=0.6pt,decorate,decoration={brace,amplitude=4pt}] "
               + _p(x0, y) + " -- " + _p(x1, y) + ";")
        lab = r"\node[" + style + ",text=" + couleur + ",anchor=south] at " + _p((x0 + x1) / 2, y + 0.17) + " {" + texte + "};"
    return [cmd, lab]


def accolade_v(x, y0, y1, texte, couleur="otMuted", style="labs"):
    """Accolade verticale à gauche de x, de y1 (haut) à y0 (bas)."""
    cmd = (r"\draw[" + couleur + r",line width=0.6pt,decorate,decoration={brace,amplitude=4pt}] "
           + _p(x, y0) + " -- " + _p(x, y1) + ";")
    lab = r"\node[" + style + ",text=" + couleur + ",anchor=east] at " + _p(x - 0.17, (y0 + y1) / 2) + " {" + texte + "};"
    return [cmd, lab]


# --- géométrie de l’espace : projection et parties cachées (classe du chapitre 469)
KX, KY = -0.5, -0.45


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def mul(k, a):
    return tuple(k * x for x in a)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _dans_polygone(pt, poly):
    sgn = 0
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        c = (b[0] - a[0]) * (pt[1] - a[1]) - (b[1] - a[1]) * (pt[0] - a[0])
        if abs(c) < 1e-9:
            continue
        s = 1 if c > 0 else -1
        if sgn == 0:
            sgn = s
        elif s != sgn:
            return False
    return True


class Vue3D:
    """Accumule les commandes TikZ d’une figure de l’espace."""

    def __init__(self, s=1.0, kx=KX, ky=KY, lignes=None):
        self.s = s
        if lignes is None:
            lignes = ((kx, 1.0, 0.0), (ky, 0.0, 1.0))
        self.r1, self.r2 = lignes
        n = cross(self.r1, self.r2)
        self.vue = n if n[0] >= 0 else mul(-1.0, n)
        self.plans = []
        self.l = []

    def P(self, q):
        return (self.s * dot(self.r1, q), self.s * dot(self.r2, q))

    def pt(self, q):
        return _p(*self.P(q))

    def plan(self, c, a, b, ea, eb, remp="planN", bord="planNb", cache=True):
        coins = [add(c, add(mul(sa * ea, a), mul(sb * eb, b))) for sa, sb in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        poly = [self.P(q) for q in coins]
        if cache:
            self.plans.append((c, cross(a, b), poly))
        chemin = " -- ".join(_p(*p) for p in poly) + " -- cycle;"
        self.l.append("\\fill[" + remp + "] " + chemin)
        self.l.append("\\draw[" + bord + "] " + chemin)
        return coins

    def cache(self, q, sauf=()):
        for k, (c, n, poly) in enumerate(self.plans):
            if k in sauf:
                continue
            den = dot(n, self.vue)
            if abs(den) < 1e-12:
                continue
            t = -dot(n, sub(q, c)) / den
            if t > 1e-6 and _dans_polygone(self.P(q), poly):
                return True
        return False

    def morceaux(self, a, b, sauf=(), N=400):
        res = []
        prec = None
        debut = a
        for k in range(N + 1):
            t = k / N
            q = add(a, mul(t, sub(b, a)))
            h = self.cache(q, sauf)
            if prec is None:
                prec = h
            elif h != prec:
                res.append((debut, q, prec))
                debut, prec = q, h
        res.append((debut, b, prec))
        return [m for m in res if math.dist(self.P(m[0]), self.P(m[1])) > 1e-4]

    def segment(self, a, b, style, fleche=False, sauf=(), style_cache=None):
        ms = self.morceaux(a, b, sauf)
        for i, (q0, q1, h) in enumerate(ms):
            st = style
            if h:
                st = (style_cache or style) + ",cache"
            if fleche and i == len(ms) - 1 and not h:
                st += ",-{Stealth[length=2.4mm]}"
            self.l.append("\\draw[" + st + "] " + self.pt(q0) + " -- " + self.pt(q1) + ";")

    def fleche(self, a, b, style):
        self.l.append("\\draw[" + style + "] " + self.pt(a) + " -- " + self.pt(b) + ";")

    def point(self, q, couleur="otInk", r=1.6):
        self.l.append("\\fill[" + couleur + "] " + self.pt(q) + " circle (" + _n(r) + "pt);")

    def texte(self, q, txt, style="lab", ancre="center", dx=0.0, dy=0.0):
        x, y = self.P(q)
        self.l.append("\\node[" + style + ",anchor=" + ancre + "] at " + _p(x + dx, y + dy) + " {" + txt + "};")

    def brut(self, s):
        self.l.append(s)

    def code(self, opts="line cap=round,line join=round"):
        return tikz("\n".join(self.l), opts)


def _axes3(v, L=1.6, lab=True, noms=("x", "y", "z")):
    for d, nom, anc in (((1, 0, 0), noms[0], "north east"), ((0, 1, 0), noms[1], "west"), ((0, 0, 1), noms[2], "south")):
        b = mul(L, d)
        ms = v.morceaux((0, 0, 0), b)
        for i, (q0, q1, h) in enumerate(ms):
            st = "otMuted!80,line width=0.5pt" + (",cache" if h else "")
            if i == len(ms) - 1:
                st += ",-{Stealth[length=2mm]}"
            v.brut("\\draw[" + st + "] " + v.pt(q0) + " -- " + v.pt(q1) + ";")
        if lab:
            v.texte(b, "$" + nom + "$", "labs,text=otMuted", anc)


# =====================================================================
# Données du cours (relues par verif_470.py)
# =====================================================================
INTRO_A = [[-1, 1], [0, 1]]          # s(x, y) = (−x + y, y)
INTRO_U1, INTRO_U2 = (1, 2), (1, 0)   # s(u1) = u1, s(u2) = −u2
INTRO_X = (2, 2)                      # x = u1 + u2, s(x) = u1 − u2 = (0, 2)
COURS_A34 = [[1, 1, 0, 2], [0, 1, 1, -1], [2, 1, -1, 5]]   # rang 2, L3 = 2 L1 − L2
COURS_B_OK = (2, 1, 3)                # compatible : b3 = 2 b1 − b2
COURS_B_KO = (1, 0, 0)                # incompatible
PASSAGE_E1, PASSAGE_E2 = (2, 1), (1, 2)   # base B′ de l’exemple de changement de base
PASSAGE_X = (4, 5)                    # X′ = (1, 2)
PASSAGE_XP = (1, 2)
PROJ_E1, PROJ_E2, PROJ_E3 = (1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.32, 0.38, 1.0)   # base adaptée E1 ⊕ E2
PROJ_COORD = (0.85, 0.75, 1.0)        # x = 0,85 e1 + 0,75 e2 + 1 e3 ; π(x) = 0,85 e1 + 0,75 e2
EXTRAITE_LIGNES, EXTRAITE_COLS = (0, 1), (0, 1)


# =====================================================================
# COURS
# =====================================================================
# --- 1. carte du chapitre
def _carte():
    s = []
    w = 5.8
    s.append("\\node[boite,minimum width=" + _n(w) + "cm] (b0) at (0,0) {Application linéaire $\\longleftrightarrow$ matrice};")
    s.append("\\node[boite,minimum width=" + _n(w) + "cm] (b1) at (0,-0.95) {Noyau, image, rang ; systèmes};")
    s.append("\\node[boiteV,minimum width=" + _n(w) + "cm] (b2) at (0,-1.9) {Changements de bases : $A' = Q^{-1}AP$};")
    s.append("\\node[boite,minimum width=2.75cm,minimum height=11mm] (b3) at (-1.525,-3.15) {Deux bases libres :\\\\le rang, la forme $J_r$};")
    s.append("\\node[boite,minimum width=2.75cm,minimum height=11mm] (b4) at (1.525,-3.15) {Une seule base :\\\\similitude, trace};")
    s.append("\\draw[fl] (b0.south) -- (b1.north);")
    s.append("\\draw[fl] (b1.south) -- (b2.north);")
    s.append("\\draw[fl] (b2.south -| b3.north) -- (b3.north);")
    s.append("\\draw[fl] (b2.south -| b4.north) -- (b4.north);")
    s.append("\\node[noteV,anchor=north] at (0,-3.85) {en vert : la formule qui relie\\\\les deux points de vue};")
    return tikz("\n".join(s))


FIGURES["c_carte"] = _carte()


# --- 2. la symétrie de l’introduction : une application, deux bases
def _intro():
    s = []
    sc = 1.45
    P = lambda x, y: _p(sc * x, sc * y)
    s.append("\\draw[axe] " + P(-0.75, 0) + " -- " + P(2.95, 0) + ";")
    s.append("\\draw[axe] " + P(0, -0.55) + " -- " + P(0, 2.95) + ";")
    # droite D1 = Vect(u1) : y = 2x
    s.append("\\draw[otNavy!55,line width=0.8pt] " + P(-0.25, -0.5) + " -- " + P(1.42, 2.84) + ";")
    s.append("\\node[labs,text=otNavy,anchor=west] at " + P(1.45, 2.84) + " {$D_1$};")
    s.append("\\node[labs,text=otNavy,anchor=north] at " + P(2.62, -0.1) + " {$D_2$};")
    u1, u2, x = INTRO_U1, INTRO_U2, INTRO_X
    sx = (u1[0] - u2[0], u1[1] - u2[1])
    # x et s(x) : segment parallèle à D2, de milieu u1
    s.append("\\draw[pointilleO] " + P(*sx) + " -- " + P(*x) + ";")
    s.append("\\draw[vecI] (0,0) -- " + P(*x) + ";")
    s.append("\\draw[vecV] (0,0) -- " + P(*sx) + ";")
    s.append("\\draw[vecN] (0,0) -- " + P(*u1) + ";")
    s.append("\\draw[vecN] (0,0) -- " + P(*u2) + ";")
    s.append("\\fill[otOrange!85!black] " + P(*u1) + " circle (1.7pt);")
    s.append("\\node[lab,text=otNavy,anchor=north west] at " + P(1.06, 1.93) + " {$u_1$};")
    s.append("\\node[lab,text=otNavy,anchor=north] at " + P(0.55, -0.08) + " {$u_2$};")
    s.append("\\node[lab,text=otInk,anchor=south west] at " + P(2.02, 2.02) + " {$x$};")
    s.append("\\node[lab,text=otGreenDark,anchor=east] at " + P(-0.06, 2.0) + " {$s(x)$};")
    s.append("\\node[labs,text=otMuted,anchor=north west] at " + P(0.04, -0.04) + " {$O$};")
    s.append("\\node[noteF,anchor=north] at " + P(1.05, -0.62) + " {$x = u_1 + u_2$ et $s(x) = u_1 - u_2$ :\\\\$s$ garde la composante sur $D_1$\\\\et change le signe de celle sur $D_2$};")
    return tikz("\n".join(s))


FIGURES["c_intro"] = _intro()


# --- 3. lecture d’une matrice : colonnes = images des vecteurs de la base de départ
def _colonnes():
    s = []
    w, h = 1.0, 0.56
    ncol, nlig = 5, 4
    x0, y0 = 0.0, 0.0
    vals = [[None] * ncol for _ in range(nlig)]
    cols = [["otNavy!7"] * ncol for _ in range(nlig)]
    entrees = ["a_{1,j}", "a_{2,j}", "\\vdots", "a_{n,j}"]
    for i in range(nlig):
        vals[i][2] = entrees[i]
        cols[i][2] = "otGreen!28"
        for j in (1, 3):
            cols[i][j] = None
            vals[i][j] = "\\cdots" if i in (0, 3) else None
    s += grille_cases(x0, y0, vals, w, h, cols)
    s += parens(x0 - 0.08, x0 + ncol * w + 0.08, y0 - nlig * h - 0.05, y0 + 0.05)
    hauts = {0: "u(e_1)", 2: "u(e_j)", 4: "u(e_p)"}
    for j, t in hauts.items():
        c = "otGreenDark" if j == 2 else "otNavy"
        s.append("\\node[labs,text=" + c + ",anchor=south] at " + _p(x0 + (j + 0.5) * w, y0 + 0.12) + " {$" + t + "$};")
    for j in (1, 3):
        s.append("\\node[labs,text=otMuted,anchor=south] at " + _p(x0 + (j + 0.5) * w, y0 + 0.16) + " {$\\cdots$};")
    droite = ["f_1", "f_2", "\\vdots", "f_n"]
    for i, t in enumerate(droite):
        s.append("\\node[labs,text=otMuted,anchor=west] at " + _p(x0 + ncol * w + 0.24, y0 - (i + 0.5) * h) + " {$" + t + "$};")
    s.append("\\node[noteV,anchor=north] at " + _p(x0 + ncol * w / 2, y0 - nlig * h - 0.22)
             + " {colonne $j$ : les coordonnées de $u(e_j)$\\\\dans la base d’arrivée $(f_1, \\dots, f_n)$};")
    s.append("\\node[noteF,anchor=north] at " + _p(x0 + ncol * w / 2, y0 - nlig * h - 1.08)
             + " {$n = \\dim F$ lignes, $p = \\dim E$ colonnes};")
    return tikz("\n".join(s))


FIGURES["c_colonnes"] = _colonnes()


# --- 4. projecteur dans une base adaptée (espace)
def _projecteur():
    v = Vue3D(1.25, kx=-0.5, ky=-0.5)
    e1, e2, e3 = PROJ_E1, PROJ_E2, PROJ_E3
    a, b, c = PROJ_COORD
    f = add(mul(a, e1), mul(b, e2))
    x = add(f, mul(c, e3))
    v.plan((0.3, 0.5, 0.0), e1, e2, 1.25, 1.25)
    v.segment(mul(-0.5, e3), mul(1.4, e3), "otOrange!85!black,line width=0.9pt")
    v.segment(x, f, "otMuted,line width=0.6pt,dash pattern=on 2.2pt off 1.6pt")
    v.fleche((0, 0, 0), e1, "vecN")
    v.fleche((0, 0, 0), e2, "vecN")
    v.fleche((0, 0, 0), e3, "vecO")
    v.fleche((0, 0, 0), x, "vecI")
    v.fleche((0, 0, 0), f, "vecV")
    v.point((0, 0, 0))
    v.texte(e1, "$e_1$", "labs,text=otNavy", "east", -0.08, 0.04)
    v.texte(e2, "$e_2$", "labs,text=otNavy", "south", 0.0, 0.05)
    v.texte(e3, "$e_3$", "labs,text=otOrange!80!black", "east", -0.06, 0.0)
    v.texte(x, "$x$", "lab,text=otInk", "south west", 0.03, 0.0)
    v.texte(f, "$\\pi(x)$", "lab,text=otGreenDark", "west", 0.08, -0.02)
    v.texte(mul(1.4, e3), "$E_2$", "labs,text=otOrange!80!black", "south", 0.0, 0.02)
    v.texte((-0.53, 1.46, 0.0), "$E_1$", "labs,text=otNavy", "center")
    v.brut("\\node[noteF,anchor=north] at " + _p(0.45, -1.15) + " {base adaptée : $\\pi(e_1) = e_1$, $\\pi(e_2) = e_2$,\\\\$\\pi(e_3) = 0$ ; matrice $\\operatorname{diag}(1, 1, 0)$};")
    return v.code()


FIGURES["c_projecteur"] = _projecteur()


# --- 5. matrice d’une composée
def _composee():
    s = []
    xs = [0.0, 2.5, 5.0]
    noms = ["E", "F", "G"]
    bases = ["\\mathcal{B}", "\\mathcal{C}", "\\mathcal{D}"]
    for k in range(3):
        s.append("\\node[boiteM,minimum width=1.25cm] (n" + str(k) + ") at " + _p(xs[k], 0) + " {$" + noms[k] + "$};")
        s.append("\\node[labs,text=otMuted,anchor=north] at " + _p(xs[k], -0.38) + " {base $" + bases[k] + "$};")
    s.append("\\draw[flN] (n0.east) -- (n1.west);")
    s.append("\\draw[flN] (n1.east) -- (n2.west);")
    s.append("\\node[lab,text=otInk,anchor=south] at " + _p(1.25, 0.05) + " {$u$};")
    s.append("\\node[lab,text=otNavy,anchor=north] at " + _p(1.25, -0.05) + " {$A$};")
    s.append("\\node[lab,text=otInk,anchor=south] at " + _p(3.75, 0.05) + " {$v$};")
    s.append("\\node[lab,text=otNavy,anchor=north] at " + _p(3.75, -0.05) + " {$B$};")
    s.append("\\draw[flV] " + _p(0.0, -0.85) + " .. controls (0.45,-1.95) and (4.55,-1.95) .. " + _p(5.0, -0.85) + ";")
    s.append("\\node[lab,text=otGreenDark,anchor=north] at " + _p(2.5, -1.8) + " {$v \\circ u$ : matrice $BA$};")
    s.append("\\node[noteF,anchor=north] at " + _p(2.5, -2.4) + " {même base $\\mathcal{C}$ au milieu ;\\\\$BA$ se lit de droite à gauche :\\\\d’abord $A$, puis $B$};")
    return tikz("\n".join(s))


FIGURES["c_composee"] = _composee()


# --- 6. l’image d’une matrice 3 × 4 : un plan qui contient les colonnes
IMAGE_VUE = ((0.6, 1.0, 0.0), (-0.5, 0.0, 1.0))    # projection (y1, y2, y3) ↦ (0,6 y1 + y2 ; −0,5 y1 + y3)


def _image_plan():
    v = Vue3D(1.17, lignes=IMAGE_VUE)
    A = COURS_A34
    C = [tuple(A[i][j] for i in range(3)) for j in range(4)]
    B = COURS_B_OK
    Bk = COURS_B_KO
    centre = add(mul(0.475, C[0]), mul(0.475, C[1]))
    v.plan(centre, C[0], C[1], 0.825, 0.825, "planV", "planVb", cache=False)
    v.brut("\\draw[pointille] " + v.pt(C[0]) + " -- " + v.pt(B) + " -- " + v.pt(C[1]) + ";")
    v.brut("\\draw[pointilleO] " + v.pt(Bk) + " -- " + v.pt(C[0]) + ";")
    v.fleche((0, 0, 0), C[0], "vecN")
    v.fleche((0, 0, 0), C[1], "vecN")
    v.fleche((0, 0, 0), B, "vecV")
    v.fleche((0, 0, 0), Bk, "vecO")
    v.point((0, 0, 0))
    v.texte((0, 0, 0), "$O$", "labs,text=otMuted", "east", -0.06, 0.0)
    v.texte(C[0], "$C_1$", "labs,text=otNavy", "east", -0.06, 0.0)
    v.texte(C[1], "$C_2$", "labs,text=otNavy", "west", 0.07, 0.0)
    v.texte(B, "$B$", "lab,text=otGreenDark", "south west", 0.03, 0.0)
    v.texte(Bk, "$B'$", "lab,text=otOrange!80!black", "north", 0.0, -0.06)
    v.brut("\\node[noteV,anchor=north] at " + _p(1.3, -1.3) + " {en vert : le plan $\\operatorname{Im} A$,\\\\d’équation $y_3 = 2y_1 - y_2$};")
    v.brut("\\node[noteF,anchor=north] at " + _p(1.3, -2.1) + " {il contient\\\\les colonnes : $C_1$, $C_2$, $C_3 = C_2 - C_1$\\\\et $C_4 = 3C_1 - C_2$ ;\\\\$B = C_1 + C_2$ : compatible ;\\\\$B' \\notin \\operatorname{Im} A$ : aucune solution};")
    return v.code()


FIGURES["c_image_plan"] = _image_plan()


# --- 7. un même vecteur, deux bases
def _meme_vecteur():
    s = []
    sc = 0.86
    P = lambda x, y: _p(sc * x, sc * y)
    e1, e2, x = PASSAGE_E1, PASSAGE_E2, PASSAGE_X
    a, b = PASSAGE_XP
    s.append("\\draw[axe] " + P(-0.4, 0) + " -- " + P(5.3, 0) + ";")
    s.append("\\draw[axe] " + P(0, -0.4) + " -- " + P(0, 5.9) + ";")
    q = (b * e2[0], b * e2[1])            # 2 e′2
    s.append("\\draw[pointille] " + P(*e1) + " -- " + P(*x) + ";")
    s.append("\\draw[pointille] " + P(*q) + " -- " + P(*x) + ";")
    s.append("\\draw[pointille] " + P(x[0], 0) + " -- " + P(*x) + " -- " + P(0, x[1]) + ";")
    s.append("\\draw[vecV] (0,0) -- " + P(*q) + ";")
    s.append("\\draw[vecN] (0,0) -- " + P(*e1) + ";")
    s.append("\\draw[vecN] (0,0) -- " + P(*e2) + ";")
    s.append("\\draw[vecI] (0,0) -- " + P(*x) + ";")
    s.append("\\node[lab,text=otNavy,anchor=north west] at " + P(2.05, 0.95) + " {$e'_1$};")
    s.append("\\node[lab,text=otNavy,anchor=east] at " + P(0.92, 2.15) + " {$e'_2$};")
    s.append("\\node[lab,text=otGreenDark,anchor=east] at " + P(1.92, 4.15) + " {$2e'_2$};")
    s.append("\\node[lab,text=otInk,anchor=south west] at " + P(4.03, 5.0) + " {$x$};")
    s.append("\\node[labs,text=otMuted,anchor=north] at " + P(x[0], -0.08) + " {$4$};")
    s.append("\\node[labs,text=otMuted,anchor=east] at " + P(-0.08, x[1]) + " {$5$};")
    s.append("\\node[labs,text=otMuted,anchor=north east] at " + P(-0.03, -0.03) + " {$O$};")
    s.append("\\node[noteF,anchor=north] at " + P(2.45, -0.75) + " {anciennes coordonnées : $(4, 5)$ ;\\\\nouvelles : $(1, 2)$, car $x = e'_1 + 2e'_2$};")
    return tikz("\n".join(s))


FIGURES["c_meme_vecteur"] = _meme_vecteur()


# --- 8. diagramme du changement de bases pour u ∈ L(E, F)
def _diagramme():
    s = []
    xg, xd, yh, yb = 0.0, 3.6, 0.0, -2.3
    s.append("\\node[boiteM,minimum width=1.5cm] (hg) at " + _p(xg, yh) + " {$(E, \\mathcal{B})$};")
    s.append("\\node[boiteM,minimum width=1.5cm] (hd) at " + _p(xd, yh) + " {$(F, \\mathcal{C})$};")
    s.append("\\node[boiteM,minimum width=1.5cm] (bg) at " + _p(xg, yb) + " {$(E, \\mathcal{B}')$};")
    s.append("\\node[boiteM,minimum width=1.5cm] (bd) at " + _p(xd, yb) + " {$(F, \\mathcal{C}')$};")
    s.append("\\draw[flN] (hg.east) -- (hd.west);")
    s.append("\\draw[flV] (bg.east) -- (bd.west);")
    s.append("\\draw[flO] (bg.north) -- (hg.south);")
    s.append("\\draw[flO] (hd.south) -- (bd.north);")
    s.append("\\node[lab,text=otNavy,anchor=south] at " + _p(1.8, yh + 0.08) + " {$u$ : $A$};")
    s.append("\\node[lab,text=otGreenDark,anchor=north] at " + _p(1.8, yb - 0.42) + " {$u$ : $A' = Q^{-1}AP$};")
    s.append("\\node[lab,text=otOrange!80!black,anchor=east] at " + _p(xg - 0.12, (yh + yb) / 2) + " {$\\mathrm{id}_E$ : $P$};")
    s.append("\\node[lab,text=otOrange!80!black,anchor=west] at " + _p(xd + 0.12, (yh + yb) / 2) + " {$\\mathrm{id}_F$ : $Q^{-1}$};")
    s.append("\\node[noteF,anchor=north] at " + _p(1.8, yb - 1.05) + " {on monte ($P$), on applique $u$ ($A$),\\\\on redescend ($Q^{-1}$)};")
    return tikz("\n".join(s))


FIGURES["c_diagramme"] = _diagramme()


# --- 9. schéma mnémotechnique de A′ = P⁻¹AP
def _mnemo():
    s = []
    xg, xd, yh, yb = 0.0, 3.9, 0.0, -2.1
    s.append("\\node[boiteM,minimum width=1.35cm] (hg) at " + _p(xg, yh) + " {$X = PX'$};")
    s.append("\\node[boiteM,minimum width=1.35cm] (hd) at " + _p(xd, yh) + " {$AX$};")
    s.append("\\node[boiteM,minimum width=1.35cm] (bg) at " + _p(xg, yb) + " {$X'$};")
    s.append("\\node[boiteV,minimum width=1.35cm,font=\\normalsize] (bd) at " + _p(xd, yb) + " {$A'X'$};")
    s.append("\\draw[flO] (bg.north) -- (hg.south);")
    s.append("\\draw[flN] (hg.east) -- (hd.west);")
    s.append("\\draw[flO] (hd.south) -- (bd.north);")
    s.append("\\draw[flV,dash pattern=on 3pt off 2pt] (bg.east) -- (bd.west);")
    s.append("\\node[titreF,anchor=south] at " + _p((xg + xd) / 2, yh + 0.42) + " {anciennes coordonnées (base $\\mathcal{B}$)};")
    s.append("\\node[titreF,anchor=north] at " + _p((xg + xd) / 2, yb - 0.42) + " {nouvelles coordonnées (base $\\mathcal{B}'$)};")
    s.append("\\node[lab,text=otOrange!80!black,anchor=east] at " + _p(xg - 0.12, (yh + yb) / 2) + " {1. $P$};")
    s.append("\\node[lab,text=otNavy,anchor=south] at " + _p((xg + xd) / 2, yh + 0.04) + " {2. $A$};")
    s.append("\\node[lab,text=otOrange!80!black,anchor=west] at " + _p(xd + 0.12, (yh + yb) / 2) + " {3. $P^{-1}$};")
    s.append("\\node[lab,text=otGreenDark,anchor=south] at " + _p((xg + xd) / 2, yb + 0.04) + " {$A'$};")
    # la formule, lue de droite à gauche
    y = yb - 1.45
    s.append("\\node[lab,text=otInk] (f) at " + _p((xg + xd) / 2, y) + " {$A' = P^{-1}\\,A\\,P$};")
    s.append("\\node[noteF,anchor=north] at " + _p((xg + xd) / 2, y - 0.3) + " {se lit de droite à gauche :\\\\1. remonter, 2. appliquer $u$, 3. redescendre};")
    return tikz("\n".join(s))


FIGURES["c_mnemo"] = _mnemo()


# --- 10. la forme normale J_r
def _Jr():
    s = []
    L, H = 4.0, 2.9            # largeur (p colonnes), hauteur (n lignes)
    r = 1.7
    x0, y0 = 0.0, 0.0
    s.append("\\fill[otGreen!22,rounded corners=1.5pt] " + _p(x0 + 0.04, y0 - 0.04) + " rectangle " + _p(x0 + r - 0.04, y0 - r + 0.04) + ";")
    s.append("\\draw[otRule,line width=0.5pt] " + _p(x0 + r, y0) + " -- " + _p(x0 + r, y0 - H) + ";")
    s.append("\\draw[otRule,line width=0.5pt] " + _p(x0, y0 - r) + " -- " + _p(x0 + L, y0 - r) + ";")
    s += parens(x0 - 0.1, x0 + L + 0.1, y0 - H - 0.05, y0 + 0.05)
    for k, t in enumerate(["1", "1", "\\ddots", "1"]):
        c = 0.25 + k * 0.4
        s.append("\\node[inner sep=0pt,text=otGreenDark] at " + _p(x0 + c, y0 - c) + " {\\normalsize $" + t + "$};")
    s.append("\\node[inner sep=0pt,text=otMuted] at " + _p(x0 + (r + L) / 2, y0 - r / 2) + " {\\Large $0$};")
    s.append("\\node[inner sep=0pt,text=otMuted] at " + _p(x0 + r / 2, y0 - (r + H) / 2) + " {\\Large $0$};")
    s.append("\\node[inner sep=0pt,text=otMuted] at " + _p(x0 + (r + L) / 2, y0 - (r + H) / 2) + " {\\Large $0$};")
    s += accolade_h(x0 + 0.02, x0 + r - 0.02, y0 + 0.18, "$r$")
    s += accolade_h(x0 + r + 0.02, x0 + L - 0.02, y0 + 0.18, "$p - r$")
    s += accolade_v(x0 - 0.28, y0 - r + 0.02, y0 - 0.02, "$r$")
    s += accolade_v(x0 - 0.28, y0 - H + 0.02, y0 - r - 0.02, "$n - r$")
    s.append("\\node[noteF,anchor=north] at " + _p(x0 + L / 2, y0 - H - 0.25) + " {$J_r \\in \\mathcal{M}_{n,p}(\\mathbb{K})$ : $r$ coefficients diagonaux\\\\égaux à $1$, des zéros partout ailleurs ;\\\\son rang est $r$};")
    return tikz("\n".join(s))


FIGURES["c_Jr"] = _Jr()


# --- 11. matrice extraite et relation entre lignes
def _extraite():
    s = []
    A = COURS_A34
    vals = [[str(A[i][j]) for j in range(4)] for i in range(3)]
    cols = [[None] * 4 for _ in range(3)]
    texte = [["otInk"] * 4 for _ in range(3)]
    for i in EXTRAITE_LIGNES:
        for j in EXTRAITE_COLS:
            cols[i][j] = "otGreen!30"
            texte[i][j] = "otGreenDark"
    for j in range(4):
        cols[2][j] = "otOrange!18"
    w, h = 0.78, 0.6
    s += grille_cases(0, 0, vals, w, h, cols, texte=texte)
    s += parens(-0.08, 4 * w + 0.08, -3 * h - 0.05, 0.05)
    for i, t in enumerate(["L_1", "L_2", "L_3"]):
        c = "otOrange!80!black" if i == 2 else "otMuted"
        s.append("\\node[labs,text=" + c + ",anchor=west] at " + _p(4 * w + 0.22, -(i + 0.5) * h) + " {$" + t + "$};")
    s.append("\\node[noteV,anchor=north] at " + _p(2 * w, -3 * h - 0.2) + " {en vert : une matrice extraite $2 \\times 2$\\\\inversible, donc $\\operatorname{rg} A \\ge 2$};")
    s.append("\\node[noteO,anchor=north] at " + _p(2 * w, -3 * h - 1.05) + " {en orange : $L_3 = 2L_1 - L_2$,\\\\donc $\\operatorname{rg} A \\le 2$};")
    return tikz("\n".join(s))


FIGURES["c_extraite"] = _extraite()


# --- 12. classes d’équivalence et classes de similitude dans M2(K)
def _classes():
    s = []
    W, H = 1.95, 3.35
    for k in range(3):
        x = k * (W + 0.12)
        s.append("\\draw[otNavy,line width=0.8pt,rounded corners=4pt,fill=otNavy!4] " + _p(x, 0) + " rectangle " + _p(x + W, -H) + ";")
        s.append("\\node[titreF,anchor=south] at " + _p(x + W / 2, 0.06) + " {rang " + str(k) + "};")
    # rang 0 : la seule matrice nulle
    x = 0.0
    s.append("\\fill[otGreenDark] " + _p(x + W / 2, -H / 2 + 0.1) + " circle (1.8pt);")
    s.append("\\node[lab,text=otGreenDark,anchor=north] at " + _p(x + W / 2, -H / 2 + 0.02) + " {$\\{0\\}$};")
    # rang 1
    x = W + 0.12
    s.append("\\draw[otGreenDark,line width=0.7pt,fill=otGreen!16] " + _p(x + W / 2, -0.85) + " ellipse (0.88cm and 0.55cm);")
    s.append("\\node[labs,text=otGreenDark,align=center] at " + _p(x + W / 2, -0.85) + " {classe\\\\de $E_{1,1}$};")
    s.append("\\draw[otGreenDark,line width=0.7pt,fill=otGreen!16] " + _p(x + W / 2, -2.15) + " ellipse (0.88cm and 0.55cm);")
    s.append("\\node[labs,text=otGreenDark,align=center] at " + _p(x + W / 2, -2.15) + " {classe\\\\de $E_{1,2}$};")
    s.append("\\node[labs,text=otMuted] at " + _p(x + W / 2, -3.0) + " {$\\dots$};")
    # rang 2
    x = 2 * (W + 0.12)
    s.append("\\fill[otGreenDark] " + _p(x + 0.5, -0.7) + " circle (1.8pt);")
    s.append("\\node[labs,text=otGreenDark,anchor=west] at " + _p(x + 0.6, -0.7) + " {$\\{I_2\\}$};")
    s.append("\\fill[otGreenDark] " + _p(x + 0.5, -1.25) + " circle (1.8pt);")
    s.append("\\node[labs,text=otGreenDark,anchor=west] at " + _p(x + 0.6, -1.25) + " {$\\{2I_2\\}$};")
    s.append("\\draw[otGreenDark,line width=0.7pt,fill=otGreen!16] " + _p(x + W / 2, -2.25) + " ellipse (0.88cm and 0.55cm);")
    s.append("\\node[labs,text=otGreenDark,align=center] at " + _p(x + W / 2, -2.25) + " {classe\\\\de $I_2 + E_{1,2}$};")
    s.append("\\node[labs,text=otMuted] at " + _p(x + W / 2, -3.0) + " {$\\dots$};")
    s.append("\\node[noteF,anchor=north] at " + _p(1.5 * W + 0.12, -H - 0.2) + " {$\\mathcal{M}_2(\\mathbb{K})$ : trois classes d’équivalence,\\\\une par rang ; en vert, quelques\\\\classes de similitude, bien plus fines};")
    return tikz("\n".join(s))


FIGURES["c_classes"] = _classes()


# =====================================================================
# Repère du plan (repris du chapitre 469)
# =====================================================================
class Repere:
    """Abscisse x ↦ x·sx cm, ordonnée y ↦ y·sy cm."""

    def __init__(self, sx, sy, xmin, xmax, ymin, ymax):
        self.sx, self.sy = sx, sy
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax
        self.l = []

    def P(self, x, y):
        return _p(x * self.sx, y * self.sy)

    def axes(self, xlab="$x$", ylab="$y$"):
        self.l.append("\\draw[axe] " + self.P(self.xmin, 0) + " -- " + self.P(self.xmax, 0) + ";")
        self.l.append("\\draw[axe] " + self.P(0, self.ymin) + " -- " + self.P(0, self.ymax) + ";")
        if xlab:
            self.l.append("\\node[labs,text=otMuted,anchor=west] at " + self.P(self.xmax, 0) + " {" + xlab + "};")
        if ylab:
            self.l.append("\\node[labs,text=otMuted,anchor=south] at " + self.P(0, self.ymax) + " {" + ylab + "};")

    def gradx(self, valeurs, ancre="north"):
        for x, t in valeurs:
            self.l.append("\\draw[otMuted,line width=0.5pt] " + self.P(x, 0) + " ++(0,-0.05) -- ++(0,0.1);")
            self.l.append("\\node[font=\\otRegular\\fontsize{8.5}{10}\\selectfont,text=otMuted,anchor=" + ancre + "] at "
                          + _p(x * self.sx, -0.09) + " {" + t + "};")

    def grady(self, valeurs, ancre="east"):
        for y, t in valeurs:
            self.l.append("\\draw[otMuted,line width=0.5pt] " + self.P(0, y) + " ++(-0.05,0) -- ++(0.1,0);")
            self.l.append("\\node[font=\\otRegular\\fontsize{8.5}{10}\\selectfont,text=otMuted,anchor=" + ancre + "] at "
                          + _p(-0.1, y * self.sy) + " {" + t + "};")

    def courbe(self, f, a, b, style, n=160):
        pts = [(a + (b - a) * k / n) for k in range(n + 1)]
        self.l.append("\\draw[" + style + "] " + " -- ".join(self.P(x, f(x)) for x in pts) + ";")

    def seg(self, a, b, style):
        self.l.append("\\draw[" + style + "] " + self.P(*a) + " -- " + self.P(*b) + ";")

    def point(self, x, y, c="otInk", r=1.8):
        self.l.append("\\fill[" + c + "] " + self.P(x, y) + " circle (" + _n(r) + "pt);")

    def texte(self, x, y, t, style="labs", ancre="center"):
        self.l.append("\\node[" + style + ",anchor=" + ancre + "] at " + self.P(x, y) + " {" + t + "};")

    def brut(self, s):
        self.l.append(s)

    def code(self):
        return tikz("\n".join(self.l))


# =====================================================================
# Données des exercices (relues par verif_470.py)
# =====================================================================
N2_V1, N2_V2 = (1, 1), (1, 2)          # base B′ ; f(v1) = v1, f(v2) = 3 v2
N2_X, N2_XP = (3, 4), (2, 1)           # x = 2 v1 + v2
N2_FX = (5, 8)                         # f(x) = 2 v1 + 3 v2
N3_A = (1, 2, 2)                       # a ; u(w) = a ∧ w
N3_B = (2, 0, -1)                      # b ∈ Im A
N3_W0 = (0, -1, 0)                     # solution particulière ; solutions : W0 + Vect(a)
N5_P = lambda x: x * x                 # P = X², u(P) = (1 − X)²
N5_UP = lambda x: (1 - x) ** 2
N5_F = lambda x: x - x * x             # X − X² ∈ F
N5_G = lambda x: 1 - 2 * x             # 1 − 2X ∈ G
N6_N, N6_J = 5, (1, 2, 3)              # colonnes j = 1, 2, 3 de A_5
N7_F1, N7_F2 = (1, -1), (1, 0)         # plan z = 0 : M f1 = 2 f1, M f2 = f1 + 2 f2
N7_M2 = [[3, 1], [-1, 1]]              # bloc de M sur le plan z = 0
N8_N, N8_P = 4, 2
N11_DISQUES = [(4, 2), (-3, 2), (5, 1)]  # (centre, rayon) pour M
N12_POINTS = [(0, 1), (1, 2), (2, 4)]
N12_ALPHA, N12_BETA = Fr(5, 6), Fr(3, 2)


# =====================================================================
# EXERCICES
# =====================================================================
# --- nouveau-2 : la dilatation f, dans la base (v1, v2)
def _n2(corrige=False):
    r = Repere(0.66, 0.66, -0.9, 6.3, -0.9, 8.9)
    r.axes(None, None)
    v1, v2 = N2_V1, N2_V2
    # droites D1 et D2
    r.seg((-0.8, -0.8), (6.2, 6.2), "otNavy!45,line width=0.7pt")
    r.seg((-0.4, -0.8), (4.45, 8.9), "otNavy!45,line width=0.7pt")
    # réseau des points a v1 + b v2 (énoncé seulement ; hors des axes)
    if not corrige:
        for a in range(-3, 8):
            for b in range(-2, 6):
                x, y = a * v1[0] + b * v2[0], a * v1[1] + b * v2[1]
                if 0 < x <= 5.2 and 0 < y <= 8.2 and (x, y) not in ((1, 1), (1, 2)):
                    r.point(x, y, "otNavy!35", 1.15)
    if corrige:
        p2 = (2 * v1[0], 2 * v1[1])
        r.seg(p2, N2_FX, "vecO")
        r.seg((0, 0), p2, "vecV")
        r.seg(p2, N2_X, "vecV")
    r.seg((0, 0), v1, "vecN")
    r.seg((0, 0), v2, "vecN")
    r.point(0, 0, "otInk", 1.6)
    r.point(*N2_X, "otInk", 2.2)
    r.texte(1.15, 0.85, "$v_1$", "lab,text=otNavy", "north west")
    r.texte(0.72, 1.95, "$v_2$", "lab,text=otNavy", "east")
    r.texte(2.5, 4.0, "$x$", "lab,text=otInk", "center")
    r.texte(6.2, 6.2, "$D_1$", "labs,text=otNavy", "west")
    r.texte(4.5, 8.9, "$D_2$", "labs,text=otNavy", "west")
    r.texte(0.1, -0.1, "$O$", "labs,text=otMuted", "north west")
    if corrige:
        r.point(*N2_FX, "otOrange!85!black", 2.2)
        r.texte(5.15, 8.0, "$f(x)$", "lab,text=otOrange!80!black", "west")
        r.texte(2.1, 1.75, "$2v_1$", "labs,text=otGreenDark", "north west")
        r.brut("\\node[noteV,anchor=north] at " + r.P(2.7, -1.05) + " {$x = 2v_1 + v_2$ (en vert) ;\\\\$f(x) = 2v_1 + 3v_2$ (en orange)};")
    else:
        r.brut("\\node[noteF,anchor=north] at " + r.P(2.7, -1.05) + " {points marqués : les $a v_1 + b v_2$,\\\\avec $a$ et $b$ entiers};")
    return r.code()


FIGURES["n2_enonce"] = _n2(False)
FIGURES["n2_corrige"] = _n2(True)


# --- nouveau-3 : noyau, image et solutions de a ∧ w = b
N3_VUE = ((-0.6, 1.0, 0.0), (0.3, 0.0, 1.0))
N3_Q1 = tuple(c / math.sqrt(5) for c in (2.0, -1.0, 0.0))      # base orthonormée-ish de Im A
N3_Q2 = tuple(c / math.sqrt(45) for c in (2.0, 4.0, -5.0))     # a ∧ (2, −1, 0)


def _n3():
    v = Vue3D(1.0, lignes=N3_VUE)
    a = N3_A
    v.plan((0.0, 0.0, 0.0), N3_Q1, N3_Q2, 1.45, 1.3, "planV", "planVb")
    ka, kb = 0.36, 0.5
    v.segment(mul(-ka, a), mul(kb, a), "otOrange!85!black,line width=1.1pt")
    w1 = N3_W0
    v.segment(w1, add(w1, mul(0.58, a)), "otNavy,line width=1.1pt")
    b = N3_B
    v.fleche((0, 0, 0), mul(0.5, b), "vecV")
    v.point((0, 0, 0))
    v.point(w1, "otNavy", 1.9)
    v.texte(mul(kb, a), "$\\operatorname{Ker} A$", "labs,text=otOrange!80!black", "west", 0.1, 0.0)
    v.texte(add(w1, mul(0.58, a)), "solutions", "labs,text=otNavy,font=\\otRegular\\fontsize{8.5}{10}\\selectfont", "south", 0.0, 0.1)
    v.texte(mul(0.5, b), "$\\tfrac{1}{2}b$", "labs,text=otGreenDark", "south", 0.22, 0.22)
    v.texte((0, 0, 0), "$O$", "labs,text=otMuted", "north west", 0.06, -0.03)
    v.brut("\\node[noteV,anchor=north] at " + _p(0.2, -1.55) + " {en vert : le plan $\\operatorname{Im} A$,\\\\d’équation $y_1 + 2y_2 + 2y_3 = 0$};")
    v.brut("\\node[noteF,anchor=north] at " + _p(0.2, -2.35) + " {les solutions de $a \\wedge w = b$ forment la droite\\\\qui passe par le point bleu $w_1 = (0, -1, 0)$,\\\\parallèle à $\\operatorname{Ker} A = \\operatorname{Vect}(a)$};")
    return v.code()


FIGURES["n3_corrige"] = _n3()


# --- nouveau-5 : graphes de P et de u(P) ; éléments de F et de G
def _n5_enonce():
    r = Repere(1.45, 0.82, -0.85, 1.95, -0.35, 3.75)
    r.axes()
    r.gradx([(1, "$1$")])
    r.grady([(1, "$1$"), (2, "$2$"), (3, "$3$")])
    r.courbe(N5_P, -0.8, 1.88, "courbe")
    r.courbe(N5_UP, -0.88, 1.8, "otOrange!85!black,line width=1.35pt")
    r.texte(1.82, 3.3, "$P$", "lab,text=otNavy", "east")
    r.texte(-0.6, 1.85, "$u(P)$", "lab,text=otOrange!80!black", "east")
    r.texte(-0.05, -0.05, "$O$", "labs,text=otMuted", "north east")
    r.brut("\\node[noteF,anchor=north] at " + r.P(0.55, -0.5) + " {$P = X^2$ et $u(P) = (1 - X)^2$};")
    return r.code()


def _n5_corrige():
    r = Repere(1.3, 0.92, -0.75, 1.85, -2.45, 2.55)
    r.axes()
    # « 1 » au-dessus de l'axe, à droite : sous l'axe, la parabole passe juste à côté
    r.brut("\\draw[otMuted,line width=0.5pt] " + r.P(1, 0) + " ++(0,-0.05) -- ++(0,0.1);")
    r.brut("\\node[font=\\otRegular\\fontsize{8.5}{10}\\selectfont,text=otMuted,anchor=south west] at " + _p(r.sx + 0.04, 0.09) + " {$1$};")
    r.grady([(1, "$1$"), (-1, "$-1$")])
    r.seg((0.5, -2.35), (0.5, 2.4), "otMuted,line width=0.6pt,dash pattern=on 2.4pt off 1.6pt")
    r.courbe(N5_F, -0.62, 1.62, "otGreenDark,line width=1.35pt")
    r.courbe(N5_G, -0.7, 1.7, "courbe")
    r.point(0.5, 0, "otNavy", 2.0)
    r.texte(-0.12, 0.22, "$X - X^2$", "lab,text=otGreenDark", "south east")
    r.texte(1.5, -1.75, "$1 - 2X$", "lab,text=otNavy", "west")
    r.texte(0.62, 2.3, "$x = \\frac{1}{2}$", "labs,text=otMuted", "west")
    r.brut("\\node[noteF,anchor=north] at " + r.P(0.55, -2.6) + " {$X - X^2 \\in F$ : symétrique par rapport\\\\à la droite $x = \\frac{1}{2}$ ; $1 - 2X \\in G$ :\\\\symétrique par rapport au point $\\left(\\frac{1}{2}, 0\\right)$};")
    return r.code()


FIGURES["n5_enonce"] = _n5_enonce()
FIGURES["n5_corrige"] = _n5_corrige()


# --- nouveau-6 : les colonnes de A_5, vues comme des suites
def _n6():
    r = Repere(0.72, 0.5, -0.3, 5.7, -0.3, 9.2)
    r.axes("$i$", None)
    r.gradx([(k, "$" + str(k) + "$") for k in range(1, 6)])
    r.grady([(2, "$2$"), (4, "$4$"), (6, "$6$"), (8, "$8$")])
    couleurs = ["otNavy", "otGreenDark", "otOrange!85!black"]
    for c, j in zip(couleurs, N6_J):
        r.seg((0.6, 0.6 + j), (5.4, 5.4 + j), c + ",line width=0.5pt,dash pattern=on 2pt off 1.6pt")
        for i in range(1, N6_N + 1):
            r.point(i, i + j, c, 2.1)
        r.texte(5.5, 5.5 + j, "$C_" + str(j) + "$", "labs,text=" + c, "west")
    r.brut("\\node[noteF,anchor=north] at " + r.P(2.7, -1.0) + " {colonne $j$ : les points $(i, i + j)$\\\\sont alignés ; chaque colonne\\\\est une progression arithmétique};")
    return r.code()


FIGURES["n6_colonnes"] = _n6()


# --- nouveau-7 : l’action de M dans le plan z = 0
def _n7():
    r = Repere(1.05, 1.05, -0.55, 3.75, -2.55, 0.95)
    r.axes(None, None)
    f1, f2 = N7_F1, N7_F2
    mf1 = tuple(mat_vec(N7_M2, f1))
    mf2 = tuple(mat_vec(N7_M2, f2))
    r.seg(f1, mf2, "pointille")
    r.seg((2 * f2[0], 2 * f2[1]), mf2, "pointille")
    r.seg((0, 0), mf1, "vecV")
    r.seg((0, 0), mf2, "vecV")
    r.seg((0, 0), f1, "vecN")
    r.seg((0, 0), f2, "vecN")
    r.texte(1.0, 0.08, "$f_2$", "lab,text=otNavy", "south")
    r.texte(0.95, -1.08, "$f_1$", "lab,text=otNavy", "north east")
    r.texte(2.05, -2.05, "$Mf_1 = 2f_1$", "lab,text=otGreenDark", "west")
    r.texte(3.05, -0.95, "$Mf_2$", "lab,text=otGreenDark", "west")
    r.texte(-0.05, 0.05, "$O$", "labs,text=otMuted", "south east")
    r.brut("\\node[noteF,anchor=north] at " + r.P(1.6, -2.65) + " {dans le plan $z = 0$ : $Mf_2 = f_1 + 2f_2$ ;\\\\avec $Mf_3 = f_3$, la matrice est $B$};")
    return r.code()


FIGURES["n7_base"] = _n7()


# --- nouveau-8 : les trois formes de matrices (n = 4, p = 2)
def _n8():
    s = []
    n, p = N8_N, N8_P
    w = 0.4
    gap = 0.52
    titres = ["$\\mathcal{K}$", "$\\mathcal{I}$", "$\\mathcal{S}$"]

    def libre(k, i, j):
        if k == 0:
            return j >= p           # p premières colonnes nulles
        if k == 1:
            return i < p            # n − p dernières lignes nulles
        return not (i >= p and j < p)   # bloc bas-gauche nul

    for k in range(3):
        x0 = k * (n * w + gap)
        vals = [["\\ast" if libre(k, i, j) else "0" for j in range(n)] for i in range(n)]
        cols = [["otGreen!30" if libre(k, i, j) else None for j in range(n)] for i in range(n)]
        tx = [["otGreenDark" if libre(k, i, j) else "otMuted" for j in range(n)] for i in range(n)]
        s += grille_cases(x0, 0, vals, w, w, cols, police="\\small", texte=tx)
        s += parens(x0 - 0.06, x0 + n * w + 0.06, -n * w - 0.04, 0.04)
        s.append("\\node[lab,text=otNavy,anchor=south] at " + _p(x0 + n * w / 2, 0.12) + " {" + titres[k] + "};")
    s.append("\\node[noteF,anchor=north] at " + _p((3 * n * w + 2 * gap) / 2, -n * w - 0.2) + " {$n = 4$, $p = 2$ ; en vert : coefficients libres ($\\ast$)\\\\dimensions $8$, $8$ et $12$};")
    return tikz("\n".join(s))


FIGURES["n8_motifs"] = _n8()


# --- nouveau-10 : J_r J′_r, produit de deux matrices modèles (n = 3, p = 4, r = 2)
def _bloc(x0, y0, nl, nc, r, u, nom):
    s = []
    s.append("\\fill[otGreen!28,rounded corners=1pt] " + _p(x0 + 0.03, y0 - 0.03) + " rectangle " + _p(x0 + r * u - 0.03, y0 - r * u + 0.03) + ";")
    s.append("\\node[inner sep=0pt,text=otGreenDark] at " + _p(x0 + r * u / 2, y0 - r * u / 2) + " {\\small $I_2$};")
    s += parens(x0 - 0.06, x0 + nc * u + 0.06, y0 - nl * u - 0.04, y0 + 0.04, e=0.1)
    if nc > r:
        s.append("\\draw[otRule,line width=0.5pt] " + _p(x0 + r * u, y0 - 0.02) + " -- " + _p(x0 + r * u, y0 - nl * u + 0.02) + ";")
        s.append("\\node[inner sep=0pt,text=otMuted] at " + _p(x0 + (r + nc) * u / 2, y0 - r * u / 2) + " {\\small $0$};")
    if nl > r:
        s.append("\\draw[otRule,line width=0.5pt] " + _p(x0 + 0.02, y0 - r * u) + " -- " + _p(x0 + nc * u - 0.02, y0 - r * u) + ";")
        s.append("\\node[inner sep=0pt,text=otMuted] at " + _p(x0 + r * u / 2, y0 - (r + nl) * u / 2) + " {\\small $0$};")
    if nc > r and nl > r:
        s.append("\\node[inner sep=0pt,text=otMuted] at " + _p(x0 + (r + nc) * u / 2, y0 - (r + nl) * u / 2) + " {\\small $0$};")
    s.append("\\node[labs,text=otNavy,anchor=north] at " + _p(x0 + nc * u / 2, y0 - nl * u - 0.15) + " {" + nom + "};")
    return s


def _n10():
    s = []
    u = 0.38
    x = 0.0
    s += _bloc(x, 0, 3, 4, 2, u, "$J_2$")
    x += 4 * u + 0.45
    s.append("\\node[lab,text=otInk] at " + _p(x - 0.22, -1.5 * u) + " {$\\times$};")
    s += _bloc(x, 0, 4, 3, 2, u, "$J'_2$")
    x += 3 * u + 0.45
    s.append("\\node[lab,text=otInk] at " + _p(x - 0.22, -1.5 * u) + " {$=$};")
    s += _bloc(x, 0, 3, 3, 2, u, "$J_2J'_2$")
    s.append("\\node[noteF,anchor=north] at " + _p(x / 2 + 0.55, -4 * u - 0.75) + " {exemple $n = 3$, $p = 4$, $r = 2$ : le produit\\\\garde le bloc $I_r$ et des zéros ailleurs};")
    return tikz("\n".join(s))


FIGURES["n10_blocs"] = _n10()


# --- nouveau-11 : les disques de Gershgorin de M
def _n11():
    r = Repere(0.46, 0.46, -5.6, 7.3, -2.6, 2.8)
    r.axes("$\\operatorname{Re}$", "$\\operatorname{Im}$")
    for (c, rad), nom, coul in zip(N11_DISQUES, ["$\\mathcal{D}_1$", "$\\mathcal{D}_2$", "$\\mathcal{D}_3$"],
                                   ["otNavy", "otNavy", "otOrange!85!black"]):
        r.brut("\\draw[" + coul + ",line width=0.8pt,fill=" + coul + ",fill opacity=0.07] " + r.P(c, 0) + " circle (" + _n(rad * r.sx) + "cm);")
        r.point(c, 0, coul, 1.6)
    r.brut("\\fill[otGreen!45] " + r.P(0, 0) + " circle (" + _n(1 * r.sx) + "cm);")
    r.brut("\\draw[otGreenDark,line width=0.6pt,dash pattern=on 2pt off 1.4pt] " + r.P(0, 0) + " circle (" + _n(1 * r.sx) + "cm);")
    r.texte(4, 2.05, "$\\mathcal{D}_1$", "labs,text=otNavy", "south")
    r.texte(-3, 2.05, "$\\mathcal{D}_2$", "labs,text=otNavy", "south")
    r.texte(5.05, 0.25, "$\\mathcal{D}_3$", "labs,text=otOrange!80!black", "south")
    r.texte(-3, -0.2, "$-3$", "labs,text=otNavy", "north")
    r.texte(3.78, -0.2, "$4$", "labs,text=otNavy", "north")
    r.texte(5.05, -0.2, "$5$", "labs,text=otOrange!80!black", "north")
    r.brut("\\node[noteV,anchor=north] at " + r.P(0.8, -2.75) + " {en vert : le disque $|\\lambda| < 1$ ; il ne rencontre\\\\aucun des trois disques de Gershgorin};")
    return r.code()


FIGURES["n11_disques"] = _n11()


# --- nouveau-12 : trois points, puis la droite du système normal
def _n12(corrige=False):
    r = Repere(1.05, 0.78, -0.45, 2.75, -0.35, 4.75)
    r.axes()
    r.gradx([(1, "$1$"), (2, "$2$")])
    r.grady([(1, "$1$"), (2, "$2$"), (3, "$3$"), (4, "$4$")])
    al, be = float(N12_ALPHA), float(N12_BETA)
    if corrige:
        r.courbe(lambda t: al + be * t, -0.3, 2.55, "otGreenDark,line width=1.3pt", 2)
        for x, y in N12_POINTS:
            r.seg((x, y), (x, al + be * x), "otOrange!85!black,line width=0.9pt")
    for x, y in N12_POINTS:
        r.point(x, y, "otNavy", 2.3)
    r.texte(0.1, 0.88, "$(0, 1)$", "labs,text=otNavy", "north west")
    r.texte(1.1, 1.95, "$(1, 2)$", "labs,text=otNavy", "north west")
    r.texte(1.92, 4.05, "$(2, 4)$", "labs,text=otNavy", "south east")
    if corrige:
        r.texte(2.55, al + be * 2.55, "$y = \\frac{5}{6} + \\frac{3}{2}x$", "labs,text=otGreenDark", "north west")
        r.brut("\\node[noteO,anchor=north] at " + r.P(1.15, -0.5) + " {en orange : les écarts verticaux\\\\$\\frac{1}{6}$, $-\\frac{1}{3}$ et $\\frac{1}{6}$, de somme nulle};")
    else:
        r.brut("\\node[noteF,anchor=north] at " + r.P(1.15, -0.5) + " {les trois points du problème};")
    return r.code()


FIGURES["n12_enonce"] = _n12(False)
FIGURES["n12_corrige"] = _n12(True)
