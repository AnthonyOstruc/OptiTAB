# -*- coding: utf-8 -*-
"""Figures de la notion 469 « Espaces vectoriels et applications linéaires » (MPSI / MP2I).

Style des livres OptiTAB (livre MPSI, chapitre 12) : objets en bleu marine,
éléments de réponse en vert (otGreenDark), mises en garde en orange.
Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Figures de l’espace : projection cavalière calculée en Python (classe Vue3D) ;
les parties de droites cachées par un plan sont calculées (test de profondeur
le long de la direction de projection) et tracées en pointillés.
Toutes les coordonnées sont calculées ici : verif_469.py importe ce fichier et
recontrôle les valeurs dessinées (vecteurs, plans, décompositions, courbes).
Largeur visée ≤ 6,3 cm de dessin (≈ 650 px avec la marge) : taille réelle sur téléphone.
"""
import math

PREAMBULE_EXTRA = r"""
\colorlet{otNavySoft}{otNavy!12}
\colorlet{otGreenSoft}{otGreen!26}
\colorlet{otOrangeSoft}{otOrange!26}
\tikzset{
  axe/.style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
  axe3/.style={otMuted!80,line width=0.55pt,-{Stealth[length=2mm]}},
  grille/.style={otRule!75,line width=0.35pt},
  lab/.style={font=\normalsize,inner sep=1.5pt},
  labs/.style={font=\small,inner sep=1.2pt},
  vec/.style={line width=1pt,-{Stealth[length=2.3mm]}},
  vecN/.style={otNavy,line width=1pt,-{Stealth[length=2.3mm]}},
  vecV/.style={otGreenDark,line width=1.1pt,-{Stealth[length=2.4mm]}},
  vecO/.style={otOrange!85!black,line width=1.1pt,-{Stealth[length=2.4mm]}},
  vecI/.style={otInk,line width=1.1pt,-{Stealth[length=2.4mm]}},
  pointille/.style={otMuted,line width=0.6pt,dash pattern=on 2.2pt off 1.6pt},
  cache/.style={dash pattern=on 2pt off 1.8pt},
  noteF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otMuted,align=center},
  noteV/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otGreenDark,align=center},
  noteO/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otOrange!80!black,align=center},
  noteN/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otNavy,align=center},
  boite/.style={draw=otNavy,line width=0.7pt,rounded corners=2pt,fill=white,inner sep=3pt,minimum height=6mm,text=otNavy,font=\otMedium\fontsize{8.5}{10.5}\selectfont,align=center},
  boiteV/.style={draw=otGreenDark,line width=0.9pt,rounded corners=2pt,fill=otGreenSoft,inner sep=3pt,minimum height=6mm,text=otGreenDark,font=\otMedium\fontsize{8.5}{10.5}\selectfont,align=center},
  boiteO/.style={draw=otOrange!85!black,line width=0.8pt,rounded corners=2pt,fill=otOrangeSoft,inner sep=3pt,minimum height=6mm,text=otOrange!70!black,font=\otMedium\fontsize{8.5}{10.5}\selectfont,align=center},
  titreF/.style={font=\otMedium\fontsize{9}{11}\selectfont,text=otNavy},
  planN/.style={fill=otNavy!14,fill opacity=0.85},
  planNb/.style={draw=otNavy!80,line width=0.6pt},
  planV/.style={fill=otGreen!22,fill opacity=0.8},
  planVb/.style={draw=otGreenDark!85,line width=0.6pt},
  planO/.style={fill=otOrange!20,fill opacity=0.8},
  planOb/.style={draw=otOrange!80!black,line width=0.6pt},
  planG/.style={fill=otMuted!10,fill opacity=0.8},
  planGb/.style={draw=otMuted!80,line width=0.5pt,dash pattern=on 3pt off 2pt},
}
"""

V = "otGreenDark"
N = "otNavy"
O_ = "otOrange!85!black"
M_ = "otMuted"


def _n(v):
    return f"{v:.4f}"


def _p(x, y):
    return "(" + _n(x) + "," + _n(y) + ")"


def tikz(corps, opts="line cap=round,line join=round"):
    return "\\begin{tikzpicture}[" + opts + "]\n" + corps + "\n\\end{tikzpicture}"


# =====================================================================
# Géométrie de l’espace : projection cavalière et parties cachées
# =====================================================================
KX, KY = -0.5, -0.45           # image du vecteur (1, 0, 0) : vers le bas à gauche
VUE = (1.0, -KX, -KY)           # direction qui se projette sur un point (vers l’observateur)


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
    """pt intérieur au polygone convexe poly (liste de points 2D, ordre quelconque mais cyclique)."""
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
        """lignes = (r1, r2) : projection générale q ↦ (r1·q, r2·q) (sinon, cavalière)."""
        self.s = s
        if lignes is None:
            lignes = ((kx, 1.0, 0.0), (ky, 0.0, 1.0))
        self.r1, self.r2 = lignes
        n = cross(self.r1, self.r2)                    # direction qui se projette sur un point
        self.vue = n if n[0] >= 0 else mul(-1.0, n)
        self.plans = []
        self.l = []

    def P(self, q):
        return (self.s * dot(self.r1, q), self.s * dot(self.r2, q))

    def pt(self, q):
        return _p(*self.P(q))

    def plan(self, c, a, b, ea, eb, remp="planN", bord="planNb", cache=True):
        """Parallélogramme c ± ea·a ± eb·b ; retourne les quatre coins (3D)."""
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
        """Découpe [a, b] en morceaux visibles / cachés : liste de (q0, q1, cache)."""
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
                st += ",-{Stealth[length=2.3mm]}"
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

    def code(self):
        return tikz("\n".join(self.l))


def _axes3(v, L=1.6, lab=True, cache=True):
    """Axes de coordonnées discrets (otMuted)."""
    for d, nom, anc in (((1, 0, 0), "x", "north east"), ((0, 1, 0), "y", "west"), ((0, 0, 1), "z", "south")):
        b = mul(L, d)
        if cache:
            ms = v.morceaux((0, 0, 0), b)
            for i, (q0, q1, h) in enumerate(ms):
                st = "otMuted!80,line width=0.5pt" + (",cache" if h else "")
                if i == len(ms) - 1:
                    st += ",-{Stealth[length=2mm]}"
                v.brut("\\draw[" + st + "] " + v.pt(q0) + " -- " + v.pt(q1) + ";")
        else:
            v.fleche((0, 0, 0), b, "axe3")
        if lab:
            v.texte(b, "$" + nom + "$", "labs,text=otMuted", anc)


FIGURES = {}

# =====================================================================
# COURS
# =====================================================================


# --- 1. carte du chapitre
def _carte():
    s = []
    etapes = [
        ("boite", "Espaces et sous-espaces vectoriels"),
        ("boite", "Familles libres, génératrices, bases"),
        ("boite", "Sommes directes, supplémentaires"),
        ("boiteV", "Dimension, formule de Grassmann"),
        ("boite", "Applications linéaires : noyau, image"),
        ("boiteV", "Théorème du rang"),
        ("boite", "Hyperplans, sous-espaces affines"),
    ]
    y = 0.0
    for k, (st, txt) in enumerate(etapes):
        s.append("\\node[" + st + ",minimum width=5.3cm] (b" + str(k) + ") at " + _p(0, y) + " {" + txt + "};")
        y -= 0.95
    for k in range(len(etapes) - 1):
        s.append("\\draw[otMuted,line width=0.8pt,-{Stealth[length=2.2mm]}] (b" + str(k) + ".south) -- (b" + str(k + 1) + ".north);")
    s.append("\\node[noteV,anchor=north] at " + _p(0, y + 0.45) + " {en vert : les deux résultats\\\\qui servent partout};")
    return tikz("\n".join(s))


FIGURES["c_carte"] = _carte()


# --- 2. sous-espaces de R^3 : un plan et une droite passant par O
SEV_A, SEV_B = (1.0, 0.0, -0.12), (0.0, 1.0, 0.1)     # plan P = Vect(SEV_A, SEV_B)
SEV_D = (0.15, 0.3, 1.0)                               # droite D = Vect(SEV_D)


def _sev_r3():
    v = Vue3D(1.2)
    v.plan((0, 0, 0), SEV_A, SEV_B, 1.2, 1.5)
    v.segment(mul(-1.05, SEV_D), mul(1.25, SEV_D), "otGreenDark,line width=1.2pt")
    v.point((0, 0, 0))
    v.texte((0, 0, 0), "$O$", "labs,text=otInk", "north west", 0.07, -0.03)
    v.texte(add(mul(0.85, SEV_A), mul(-1.1, SEV_B)), "$P$", "lab,text=otNavy", "center")
    v.texte(mul(1.25, SEV_D), "$D$", "lab,text=otGreenDark", "west", 0.06, -0.06)
    v.brut("\\node[noteF,anchor=north] at " + _p(0, -1.45) + " {un plan vectoriel $P$ et une droite\\\\vectorielle $D$ : ils passent par $O$};")
    return v.code()


FIGURES["c_sev_r3"] = _sev_r3()


# --- 3. ce qui n’est pas un sous-espace (deux panneaux du plan)
def _non_sev():
    s = []
    # panneau 1 : droite x + y = 1
    s.append("\\begin{scope}[x=1.0cm,y=1.0cm]")
    s.append("\\draw[axe] (-0.6,0) -- (1.6,0);")
    s.append("\\draw[axe] (0,-0.6) -- (0,1.6);")
    s.append("\\draw[otOrange!85!black,line width=1.1pt] (-0.4,1.4) -- (1.4,-0.4);")
    s.append("\\fill[otInk] (0,0) circle (1.6pt);")
    s.append("\\node[labs,text=otInk,anchor=north east] at (-0.03,-0.03) {$O$};")
    s.append("\\node[labs,text=otOrange!80!black,anchor=south west] at (0.62,0.45) {$x + y = 1$};")
    s.append("\\node[noteO,anchor=north] at (0.5,-0.75) {ne passe pas par $O$};")
    s.append("\\end{scope}")
    # panneau 2 : réunion des deux axes
    s.append("\\begin{scope}[shift={(3.1,0)},x=1.0cm,y=1.0cm]")
    s.append("\\draw[otNavy,line width=1.1pt] (-0.6,0) -- (1.6,0);")
    s.append("\\draw[otNavy,line width=1.1pt] (0,-0.6) -- (0,1.6);")
    s.append("\\draw[vecN] (0,0) -- (1,0);")
    s.append("\\draw[vecN] (0,0) -- (0,1);")
    s.append("\\draw[pointille] (1,0) -- (1,1) -- (0,1);")
    s.append("\\draw[vecO] (0,0) -- (1,1);")
    s.append("\\fill[otOrange!85!black] (1,1) circle (1.8pt);")
    s.append("\\node[labs,text=otNavy,anchor=north] at (0.7,-0.08) {$u$};")
    s.append("\\node[labs,text=otNavy,anchor=east] at (-0.08,0.62) {$v$};")
    s.append("\\node[labs,text=otOrange!80!black,anchor=south west] at (1.02,1.02) {$u + v$};")
    s.append("\\node[noteO,anchor=north] at (0.5,-0.75) {$u + v$ sort de la réunion};")
    s.append("\\end{scope}")
    return tikz("\n".join(s))


FIGURES["c_non_sev"] = _non_sev()


# --- 4. Vect(u, v) : le plan 2x − y − z = 0
VECT_U, VECT_V = (1.0, 0.0, 2.0), (0.0, 1.0, -1.0)


def _vect():
    v = Vue3D(1.0)
    w = add(VECT_U, VECT_V)               # u + v = (1, 1, 1)
    # le plan est dessiné sur la base (v, u + v), qui se projette bien
    v.plan((0.0, 0.0, 0.0), VECT_V, w, 1.3, 1.35)
    v.brut("\\draw[pointille] " + v.pt(VECT_U) + " -- " + v.pt(w) + " -- " + v.pt(VECT_V) + ";")
    v.fleche((0, 0, 0), VECT_U, "vecN")
    v.fleche((0, 0, 0), VECT_V, "vecN")
    v.fleche((0, 0, 0), w, "vecV")
    v.point((0, 0, 0))
    v.texte((0, 0, 0), "$O$", "labs,text=otInk", "north east", -0.05, -0.04)
    v.texte(VECT_U, "$u$", "lab,text=otNavy", "east", -0.07, -0.02)
    v.texte(VECT_V, "$v$", "lab,text=otNavy", "west", 0.07, 0.0)
    v.texte(w, "$u + v$", "lab,text=otGreenDark", "west", 0.09, 0.0)
    v.brut("\\node[noteF,anchor=north] at " + _p(0.0, -2.15) + " {$\\operatorname{Vect}(u, v)$ : les combinaisons $au + bv$\\\\forment le plan d’équation $2x - y - z = 0$};")
    return v.code()


FIGURES["c_vect"] = _vect()


# --- 5. familles libres et liées dans le plan
def _libre_liee():
    s = []
    sc = 0.95
    # 1 : libre
    s.append("\\begin{scope}[x=" + _n(sc) + "cm,y=" + _n(sc) + "cm]")
    s.append("\\draw[vecN] (0,0) -- (1.4,0.3);")
    s.append("\\draw[vecN] (0,0) -- (0.4,1.3);")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\node[labs,text=otNavy,anchor=north west] at (1.0,0.18) {$u$};")
    s.append("\\node[labs,text=otNavy,anchor=east] at (0.25,1.05) {$v$};")
    s.append("\\node[noteV,anchor=north] at (0.7,-0.45) {libre :\\\\deux directions};")
    s.append("\\end{scope}")
    # 2 : colinéaires
    s.append("\\begin{scope}[shift={(2.15,0)},x=" + _n(sc) + "cm,y=" + _n(sc) + "cm]")
    s.append("\\draw[otMuted!50,line width=0.5pt] (-0.15,-0.05) -- (1.55,0.55);")
    s.append("\\draw[vecN] (0,0) -- (0.6,0.2);")
    s.append("\\draw[vecO] (0,0) -- (1.5,0.5);")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\node[labs,text=otNavy,anchor=south east] at (0.45,0.2) {$u$};")
    s.append("\\node[labs,text=otOrange!80!black,anchor=north west] at (1.2,0.33) {$v$};")
    s.append("\\node[noteO,anchor=north] at (0.7,-0.45) {liée :\\\\$v = 2{,}5\\,u$};")
    s.append("\\end{scope}")
    # 3 : trois vecteurs du plan
    s.append("\\begin{scope}[shift={(4.25,0)},x=" + _n(sc) + "cm,y=" + _n(sc) + "cm]")
    s.append("\\draw[vecN] (0,0) -- (0.6,0.15);")
    s.append("\\draw[vecN] (0,0) -- (0.15,0.6);")
    s.append("\\draw[pointille] (1.2,0.3) -- (1.35,0.9) -- (0.15,0.6);")
    s.append("\\draw[pointille] (0.6,0.15) -- (1.2,0.3);")
    s.append("\\draw[vecO] (0,0) -- (1.35,0.9);")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\node[labs,text=otNavy,anchor=north] at (0.4,0.05) {$u$};")
    s.append("\\node[labs,text=otNavy,anchor=east] at (0.05,0.42) {$v$};")
    s.append("\\node[labs,text=otOrange!80!black,anchor=south] at (1.35,0.95) {$w$};")
    s.append("\\node[noteO,anchor=north] at (0.7,-0.45) {liée :\\\\$w = 2u + v$};")
    s.append("\\end{scope}")
    return tikz("\n".join(s))


FIGURES["c_libre_liee"] = _libre_liee()


# --- 6. coordonnées dans une base non orthonormée
COORD_E1, COORD_E2 = (1.0, 0.0), (0.45, 0.75)
COORD_X = (2.0, 1.5)        # x = 2 e1 + 1,5 e2


def _coordonnees():
    s = []
    e1, e2 = COORD_E1, COORD_E2
    sc = 1.0

    def P(a, b):
        return _p(sc * (a * e1[0] + b * e2[0]), sc * (a * e1[1] + b * e2[1]))
    for i in range(-1, 4):
        s.append("\\draw[grille] " + P(i, -0.6) + " -- " + P(i, 2.6) + ";")
    for j in range(0, 3):
        s.append("\\draw[grille] " + P(-0.6, j) + " -- " + P(3.1, j) + ";")
    a, b = COORD_X
    s.append("\\draw[pointille] " + P(a, 0) + " -- " + P(a, b) + ";")
    s.append("\\draw[pointille] " + P(0, b) + " -- " + P(a, b) + ";")
    s.append("\\draw[otGreen,line width=2.6pt,opacity=0.55] " + P(0, 0) + " -- " + P(a, 0) + ";")
    s.append("\\draw[otGreen,line width=2.6pt,opacity=0.55] " + P(0, 0) + " -- " + P(0, b) + ";")
    s.append("\\draw[vecN] " + P(0, 0) + " -- " + P(1, 0) + ";")
    s.append("\\draw[vecN] " + P(0, 0) + " -- " + P(0, 1) + ";")
    s.append("\\draw[vecI] " + P(0, 0) + " -- " + P(a, b) + ";")
    s.append("\\fill[otInk] " + P(0, 0) + " circle (1.6pt);")
    s.append("\\node[labs,text=otNavy,anchor=north] at " + P(0.55, -0.08) + " {$e_1$};")
    s.append("\\node[labs,text=otNavy,anchor=east] at " + P(-0.05, 0.62) + " {$e_2$};")
    s.append("\\node[labs,text=otGreenDark,anchor=north] at " + P(1.55, -0.08) + " {$2e_1$};")
    s.append("\\node[labs,text=otGreenDark,anchor=east] at " + P(-0.06, 1.25) + " {$1{,}5\\,e_2$};")
    s.append("\\node[lab,text=otInk,anchor=south west] at " + P(a + 0.02, b + 0.03) + " {$x$};")
    s.append("\\node[noteF,anchor=north] at " + P(1.3, -0.75) + " {coordonnées de $x$ dans la base $(e_1, e_2)$ :\\\\$x = 2e_1 + 1{,}5\\,e_2$, soit $(2\\,;1{,}5)$};")
    return tikz("\n".join(s))


FIGURES["c_coordonnees"] = _coordonnees()


# --- 7. somme directe : un plan F et une droite G de R^3
SD_A, SD_B = (1.0, 0.0, -0.1), (0.0, 1.0, 0.08)   # F = Vect(SD_A, SD_B)
SD_G = (0.2, 0.25, 1.0)                            # G = Vect(SD_G)
SD_F = (0.3, 1.0, 0.0)                             # composantes : f = SD_F[0] A + SD_F[1] B
SD_LAMBDA = 0.75                                   # g = SD_LAMBDA · SD_G


def _somme_directe(nomF="F", nomG="G", note=True):
    v = Vue3D(1.2)
    f = add(mul(SD_F[0], SD_A), mul(SD_F[1], SD_B))
    g = mul(SD_LAMBDA, SD_G)
    x = add(f, g)
    v.plan(mul(-0.45, SD_A), SD_A, SD_B, 1.5, 1.55)
    v.segment(mul(-1.0, SD_G), mul(1.4, SD_G), "otGreenDark,line width=1.1pt")
    v.brut("\\draw[pointille] " + v.pt(f) + " -- " + v.pt(x) + " -- " + v.pt(g) + ";")
    v.fleche((0, 0, 0), f, "vecN")
    v.fleche((0, 0, 0), g, "vecV")
    v.fleche((0, 0, 0), x, "vecI")
    v.point((0, 0, 0))
    v.texte((0, 0, 0), "$O$", "labs,text=otInk", "north east", -0.05, -0.04)
    v.texte(f, "$f$", "lab,text=otNavy", "north", 0.02, -0.07)
    v.texte(g, "$g$", "lab,text=otGreenDark", "east", -0.07, 0.0)
    v.texte(x, "$x$", "lab,text=otInk", "west", 0.08, 0.02)
    v.texte(add(mul(0.6, SD_A), mul(-1.1, SD_B)), "$" + nomF + "$", "lab,text=otNavy", "center")
    v.texte(mul(1.4, SD_G), "$" + nomG + "$", "lab,text=otGreenDark", "west", 0.06, -0.04)
    if note:
        v.brut("\\node[noteF,anchor=north] at " + _p(0.2, -1.5) + " {$E = " + nomF + " \\oplus " + nomG + "$ : chaque vecteur $x$ s’écrit\\\\de façon unique $f + g$, $f \\in " + nomF + "$, $g \\in " + nomG + "$};")
    return v.code()


FIGURES["c_somme_directe"] = _somme_directe()


# --- 8. plusieurs supplémentaires d’une même droite du plan
def _supplementaires():
    s = []
    sc = 1.0
    s.append("\\begin{scope}[x=" + _n(sc) + "cm,y=" + _n(sc) + "cm]")
    s.append("\\draw[otNavy,line width=1.4pt] (-2.4,-0.6) -- (2.4,0.6);")
    pentes = [(0.55, 1.6, "D_1"), (-0.9, 1.45, "D_2"), (1.6, 0.85, "D_3")]
    for (dx, dy, nom) in pentes:
        t = 1.0
        s.append("\\draw[otGreenDark,line width=1pt] " + _p(-t * dx, -t * dy) + " -- " + _p(t * dx, t * dy) + ";")
        s.append("\\node[labs,text=otGreenDark,anchor=" + ("south" if dy > 1 else "west") + "] at " + _p(t * dx + (0.0 if dy > 1 else 0.05), t * dy + (0.04 if dy > 1 else 0.0)) + " {$" + nom + "$};")
    s.append("\\fill[otInk] (0,0) circle (1.6pt);")
    s.append("\\node[lab,text=otNavy,anchor=north] at (2.2,0.45) {$D$};")
    s.append("\\node[labs,text=otInk,anchor=north west] at (0.08,-0.06) {$O$};")
    s.append("\\node[noteV,anchor=north] at (0,-1.75) {$D_1$, $D_2$, $D_3$ (et toute autre droite que $D$)\\\\sont des supplémentaires de $D$};")
    s.append("\\end{scope}")
    return tikz("\n".join(s))


FIGURES["c_supplementaires"] = _supplementaires()


# --- 9. deux plans de R^3 qui se coupent selon une droite
GR_L = (0.0, 1.0, 0.0)            # direction de la droite commune
GR_A1 = (1.0, 0.0, 0.0)           # second vecteur du plan P (le « sol »)
GR_A2 = (0.35, 0.0, 1.0)          # second vecteur du plan P' (un « mur » incliné)


def _grassmann_plans():
    v = Vue3D(1.15)
    v.plan((0, 0, 0), GR_L, GR_A2, 1.45, 0.95, "planO", "planOb")
    v.plan((0, 0, 0), GR_L, GR_A1, 1.45, 1.15, "planN", "planNb")
    v.brut("\\draw[otGreenDark,line width=1.8pt] " + v.pt(mul(-1.45, GR_L)) + " -- " + v.pt(mul(1.45, GR_L)) + ";")
    v.texte(add(mul(-0.95, GR_L), mul(0.85, GR_A1)), "$P$", "lab,text=otNavy", "center")
    v.texte(add(mul(-0.95, GR_L), mul(0.7, GR_A2)), "$P'$", "lab,text=otOrange!80!black", "center")
    v.texte(mul(1.45, GR_L), "$P \\cap P'$", "lab,text=otGreenDark", "west", 0.06, 0.0)
    v.brut("\\node[noteF,anchor=north] at " + _p(0.2, -1.2) + " {deux plans vectoriels distincts de $\\mathbb{R}^3$ :\\\\$\\dim(P \\cap P') = 2 + 2 - 3 = 1$};")
    return v.code()


FIGURES["c_grassmann_plans"] = _grassmann_plans()


# --- 10. la preuve de Grassmann : bases emboîtées
def _grassmann_bases():
    s = []
    s.append("\\node[boite,minimum width=1.7cm] (f) at (0,0) {$f_1, \\dots, f_s$};")
    s.append("\\node[boiteV,minimum width=1.7cm] (e) at (2.05,0) {$e_1, \\dots, e_r$};")
    s.append("\\node[boiteO,minimum width=1.7cm] (g) at (4.1,0) {$g_1, \\dots, g_t$};")
    s.append("\\draw[otNavy,line width=0.7pt,decorate,decoration={brace,amplitude=4pt}] (-0.85,0.42) -- (2.9,0.42);")
    s.append("\\node[noteN,anchor=south] at (1.02,0.55) {base de $F$};")
    s.append("\\draw[otOrange!85!black,line width=0.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] (1.2,-0.42) -- (4.95,-0.42);")
    s.append("\\node[noteO,anchor=north] at (3.07,-0.55) {base de $G$};")
    s.append("\\node[noteV,anchor=north] at (2.05,-1.15) {au centre : une base de $F \\cap G$ ;\\\\les trois ensemble : une base de $F + G$};")
    return tikz("\n".join(s))


FIGURES["c_grassmann_bases"] = _grassmann_bases()


# --- 11. noyau et image
def _noyau_image():
    s = []
    s.append("\\draw[otNavy,line width=0.8pt,fill=otNavy!5] (0,0) ellipse (1.25cm and 1.5cm);")
    s.append("\\draw[otNavy,line width=0.8pt,fill=otNavy!5] (3.85,0) ellipse (1.25cm and 1.5cm);")
    s.append("\\draw[otOrange!85!black,line width=0.8pt,fill=otOrange!18] (0,0.55) ellipse (0.75cm and 0.5cm);")
    s.append("\\draw[otGreenDark,line width=0.8pt,fill=otGreen!20] (3.85,-0.35) ellipse (0.85cm and 0.7cm);")
    s.append("\\node[lab,text=otNavy] at (0,-1.85) {$E$};")
    s.append("\\node[lab,text=otNavy] at (3.85,-1.85) {$F$};")
    s.append("\\node[labs,text=otOrange!75!black] at (0,0.55) {$\\operatorname{Ker} u$};")
    s.append("\\node[labs,text=otGreenDark] at (3.85,-0.5) {$\\operatorname{Im} u$};")
    s.append("\\fill[otInk] (3.85,0.9) circle (1.6pt);")
    s.append("\\node[labs,text=otInk,anchor=south] at (3.85,0.95) {$0_F$};")
    s.append("\\draw[otOrange!85!black,line width=0.7pt,-{Stealth[length=2mm]},shorten >=2pt] (0.55,0.75) to[bend left=18] (3.8,0.92);")
    s.append("\\draw[otOrange!85!black,line width=0.7pt,-{Stealth[length=2mm]},shorten >=2pt] (0.6,0.35) to[bend left=8] (3.78,0.86);")
    s.append("\\fill[otInk] (-0.35,-0.75) circle (1.4pt);")
    s.append("\\fill[otInk] (0.3,-0.95) circle (1.4pt);")
    s.append("\\draw[otGreenDark,line width=0.7pt,-{Stealth[length=2mm]},shorten <=2pt,shorten >=2pt] (-0.35,-0.75) to[bend right=12] (3.45,-0.25);")
    s.append("\\draw[otGreenDark,line width=0.7pt,-{Stealth[length=2mm]},shorten <=2pt,shorten >=2pt] (0.3,-0.95) to[bend right=12] (3.9,-0.85);")
    s.append("\\node[labs,text=otInk] at (1.92,1.62) {$u$};")
    s.append("\\node[noteF,anchor=north] at (1.92,-2.15) {le noyau est envoyé sur $0_F$ ;\\\\l’image est formée de tous les $u(x)$};")
    return tikz("\n".join(s))


FIGURES["c_noyau_image"] = _noyau_image()


# --- 12. projection dans le plan
PR_F = (1.0, 0.0)              # F = Vect((1, 0)) : droite « horizontale »
PR_G = (1.0, 1.0)              # G = Vect((1, 1))
PR_X = (2.4, 0.9)              # x = (x − y)(1, 0) + y(1, 1) → p(x) = (1,5 ; 0), s(x) = (0,6 ; −0,9)


def _projection_plan(sym=False):
    s = []
    x = PR_X
    px = (x[0] - x[1], 0.0)
    gx = (x[1], x[1])
    sx = (px[0] - gx[0], -gx[1])
    sc = 1.15
    s.append("\\begin{scope}[x=" + _n(sc) + "cm,y=" + _n(sc) + "cm]")
    s.append("\\draw[otNavy,line width=1.3pt] (-1.5,0) -- (3.0,0);")
    s.append("\\draw[otGreenDark,line width=1pt] (-1.2,-1.2) -- (1.45,1.45);")
    s.append("\\draw[pointille] " + _p(*x) + " -- " + _p(*px) + ";")
    if sym:
        s.append("\\draw[pointille] " + _p(*px) + " -- " + _p(*sx) + ";")
        s.append("\\draw[vecO] (0,0) -- " + _p(*sx) + ";")
        s.append("\\node[lab,text=otOrange!80!black,anchor=north] at " + _p(sx[0], sx[1] - 0.06) + " {$s(x)$};")
    s.append("\\draw[vecI] (0,0) -- " + _p(*x) + ";")
    s.append("\\draw[vecN] (0,0) -- " + _p(*px) + ";")
    s.append("\\fill[otInk] (0,0) circle (1.6pt);")
    s.append("\\node[labs,text=otInk,anchor=south east] at (-0.06,0.06) {$O$};")
    s.append("\\node[lab,text=otInk,anchor=south west] at " + _p(x[0] + 0.02, x[1] + 0.02) + " {$x$};")
    s.append("\\node[lab,text=otNavy,anchor=north west] at " + _p(px[0] + 0.06, -0.05) + " {$p(x)$};")
    s.append("\\node[lab,text=otNavy,anchor=south] at (2.8,0.05) {$F$};")
    s.append("\\node[lab,text=otGreenDark,anchor=east] at (1.3,1.45) {$G$};")
    if sym:
        s.append("\\node[noteF,anchor=north] at (0.75,-1.45) {$p(x)$ est le milieu de $x$ et de $s(x)$ ;\\\\on se déplace parallèlement à $G$};")
    else:
        s.append("\\node[noteF,anchor=north] at (0.75,-1.45) {on décompose $x = f + g$, on garde $f$ :\\\\$x - p(x)$ est parallèle à $G$};")
    s.append("\\end{scope}")
    return tikz("\n".join(s))


FIGURES["c_projection"] = _projection_plan(False)
FIGURES["c_symetrie"] = _projection_plan(True)


# --- 13. projection sur un plan parallèlement à une droite (l’ombre)
PR3_A, PR3_B = (1.0, 0.0, 0.0), (0.0, 1.0, 0.0)    # plan F : z = 0 (le sol)
PR3_G = (-0.3, 0.5, 1.0)                            # direction des « rayons »
PR3_X = (-0.2, -0.35, 1.2)                          # vecteur projeté


def _projection_r3():
    v = Vue3D(1.2)
    g = PR3_G
    t = PR3_X[2] / g[2]
    px = sub(PR3_X, mul(t, g))                     # p(x) : sur le sol, x − p(x) ∈ Vect(g)
    v.plan((0, 0, 0), PR3_A, PR3_B, 1.2, 1.5)
    v.segment(mul(-0.6, g), mul(1.2, g), "otGreenDark,line width=1pt")
    v.brut("\\draw[pointille] " + v.pt(PR3_X) + " -- " + v.pt(px) + ";")
    v.fleche((0, 0, 0), PR3_X, "vecI")
    v.fleche((0, 0, 0), px, "vecN")
    v.point((0, 0, 0))
    v.texte((0, 0, 0), "$O$", "labs,text=otInk", "north west", 0.05, -0.04)
    v.texte(PR3_X, "$x$", "lab,text=otInk", "south", 0.0, 0.05)
    v.texte(px, "$p(x)$", "lab,text=otNavy", "north", 0.0, -0.07)
    v.texte(add(mul(0.85, PR3_A), mul(1.1, PR3_B)), "$F$", "lab,text=otNavy", "center")
    v.texte(mul(1.2, g), "$G$", "lab,text=otGreenDark", "west", 0.06, -0.03)
    v.brut("\\node[noteF,anchor=north] at " + _p(0.0, -1.35) + " {projection sur le plan $F$ parallèlement\\\\à la droite $G$ : une ombre portée};")
    return v.code()


FIGURES["c_projection_r3"] = _projection_r3()


# --- 15. théorème du rang
def _rang():
    s = []
    # E en haut : Ker u à gauche, S à droite ; F en bas : 0 à gauche, Im u à droite
    s.append("\\draw[otNavy,line width=0.8pt,rounded corners=4pt,fill=otNavy!4] (0,1.55) rectangle (5.0,3.05);")
    s.append("\\draw[otOrange!85!black,line width=0.8pt,rounded corners=3pt,fill=otOrange!16] (0.55,1.7) rectangle (2.3,2.9);")
    s.append("\\draw[otNavy,line width=0.8pt,rounded corners=3pt,fill=otNavy!12] (2.6,1.7) rectangle (4.85,2.9);")
    s.append("\\node[labs,text=otOrange!75!black] at (1.425,2.3) {$\\operatorname{Ker} u$};")
    s.append("\\node[labs,text=otNavy] at (3.725,2.3) {$S$};")
    s.append("\\node[lab,text=otNavy] at (0.28,2.3) {$E$};")
    s.append("\\draw[otNavy,line width=0.8pt,rounded corners=4pt,fill=otNavy!4] (0,-0.75) rectangle (5.0,0.75);")
    s.append("\\draw[otGreenDark,line width=0.8pt,rounded corners=3pt,fill=otGreen!20] (2.6,-0.6) rectangle (4.85,0.6);")
    s.append("\\node[labs,text=otGreenDark] at (3.725,0) {$\\operatorname{Im} u$};")
    s.append("\\node[lab,text=otNavy] at (0.28,0) {$F$};")
    s.append("\\fill[otInk] (1.425,0) circle (1.6pt);")
    s.append("\\node[labs,text=otInk,anchor=west] at (1.5,0) {$0$};")
    s.append("\\draw[otOrange!85!black,line width=0.8pt,-{Stealth[length=2.2mm]}] (1.425,1.65) -- (1.425,0.12);")
    s.append("\\node[noteO,anchor=east] at (1.33,1.12) {tout\\\\sur $0$};")
    s.append("\\draw[otGreenDark,line width=0.9pt,{Stealth[length=2.2mm]}-{Stealth[length=2.2mm]}] (3.725,1.65) -- (3.725,0.65);")
    s.append("\\node[noteV,anchor=west] at (3.82,1.12) {bijection\\\\linéaire};")
    s.append("\\node[noteF,anchor=north] at (2.5,-0.95) {$u$ envoie $\\operatorname{Ker} u$ sur $0$ et transporte\\\\un supplémentaire $S$ sur $\\operatorname{Im} u$ :\\\\$\\dim E = \\dim \\operatorname{Ker} u + \\operatorname{rg}(u)$};")
    return tikz("\n".join(s))


FIGURES["c_rang"] = _rang()


# --- 16. hyperplan H et droite D : la composante sur D se lit sur φ(x)
HY_A, HY_B = (1.0, 0.0, 0.0), (0.0, 1.0, 0.0)      # H = Vect(HY_A, HY_B) = Ker φ (le « sol »)
HY_D = (0.25, 0.3, 1.0)                             # a, vecteur directeur de D (a ∉ H)
HY_H = (0.15, 0.95, 0.0)                            # h = 0,15 A + 0,95 B
HY_L = 1.1                                          # x = h + 1,1 a


def _hyperplan():
    v = Vue3D(1.1)
    h = add(mul(HY_H[0], HY_A), mul(HY_H[1], HY_B))
    la = mul(HY_L, HY_D)
    x = add(h, la)
    v.plan((0, 0, 0), HY_A, HY_B, 1.1, 1.45)
    # le plan parallèle à H passant par x (où φ vaut φ(x)) : contour seulement
    v.plan(la, HY_A, HY_B, 1.1, 1.45, "planG", "planGb", cache=False)
    v.segment(mul(-0.6, HY_D), mul(1.6, HY_D), "otGreenDark,line width=1.1pt")
    v.fleche((0, 0, 0), mul(0.55, HY_D), "otGreenDark,line width=1.5pt,-{Stealth[length=2.6mm]}")
    v.brut("\\draw[otNavy,line width=1pt,-{Stealth[length=2.3mm]}] " + v.pt(la) + " -- " + v.pt(x) + ";")
    v.brut("\\draw[pointille] " + v.pt(h) + " -- " + v.pt(x) + ";")
    v.fleche((0, 0, 0), h, "vecN")
    v.point((0, 0, 0))
    v.point(la, "otGreenDark", 1.9)
    v.point(x, "otInk", 1.9)
    v.texte((0, 0, 0), "$O$", "labs,text=otInk", "north west", 0.05, -0.04)
    v.texte(mul(0.55, HY_D), "$a$", "lab,text=otGreenDark", "east", -0.06, 0.0)
    v.texte(la, "$\\lambda a$", "lab,text=otGreenDark", "east", -0.07, 0.03)
    v.texte(h, "$h$", "lab,text=otNavy", "north", 0.0, -0.06)
    v.texte(x, "$x$", "lab,text=otInk", "south west", 0.03, 0.04)
    v.texte(add(mul(0.8, HY_A), mul(-1.1, HY_B)), "$H$", "lab,text=otNavy", "center")
    v.texte(mul(1.6, HY_D), "$D$", "lab,text=otGreenDark", "west", 0.06, -0.03)
    v.brut("\\node[noteF,anchor=north] at " + _p(0.1, -1.25) + " {$H = \\operatorname{Ker}\\varphi$, $a \\notin H$, $x = h + \\lambda a$ :\\\\le plan parallèle à $H$ passant par $x$\\\\(en pointillés), où $\\varphi$ vaut $\\varphi(x)$,\\\\coupe $D$ en $\\lambda a$ : $\\lambda = \\varphi(x) / \\varphi(a)$};")
    return v.code()


FIGURES["c_hyperplan"] = _hyperplan()


# --- 17. la droite Vect((1, 1, 1)) comme intersection des plans x = y et y = z
DE_D = (1.0, 1.0, 2.0)                    # droite x − y = 0, 2x − z = 0
DE_P1 = (0.0, 0.0, 1.0)                   # second vecteur du plan x − y = 0 (avec DE_D)
DE_P2 = (0.0, 1.0, 0.0)                   # second vecteur du plan 2x − z = 0 (avec DE_D)


def _droite_equations():
    v = Vue3D(0.95)
    d = DE_D
    v.plan((0, 0, 0), (1.0, 1.0, 0.0), DE_P1, 1.35, 1.55, "planN", "planNb")
    v.plan((0, 0, 0), (0.5, 0.0, 1.0), DE_P2, 1.3, 1.25, "planO", "planOb")
    v.brut("\\draw[otGreenDark,line width=1.8pt] " + v.pt(mul(-0.75, d)) + " -- " + v.pt(mul(0.75, d)) + ";")
    v.texte(mul(0.75, d), "$\\operatorname{Vect}\\big((1, 1, 2)\\big)$", "labs,text=otGreenDark", "west", 0.08, 0.0)
    v.brut("\\node[noteF,anchor=north] at " + _p(0.2, -2.25) + " {en bleu, le plan $x - y = 0$ ; en orange,\\\\le plan $2x - z = 0$ ; en vert, leur\\\\intersection : une droite, décrite\\\\par deux équations};")
    return v.code()


FIGURES["c_droite_equations"] = _droite_equations()


# --- 18. sous-espace affine du plan : la droite x + 2y = 3
def _affine():
    s = []
    sc = 0.74
    s.append("\\begin{scope}[x=" + _n(sc) + "cm,y=" + _n(sc) + "cm]")
    s.append("\\draw[axe] (-3.2,0) -- (4.3,0);")
    s.append("\\draw[axe] (0,-1.4) -- (0,2.6);")
    # direction : x + 2y = 0
    s.append("\\draw[otNavy,line width=1pt,dash pattern=on 4pt off 2pt] (-3.0,1.5) -- (2.6,-1.3);")
    # droite affine x + 2y = 3
    s.append("\\draw[otGreenDark,line width=1.3pt] (-1.6,2.3) -- (4.2,-0.6);")
    s.append("\\fill[otGreenDark] (3,0) circle (1.8pt);")
    s.append("\\draw[vecV] (3,0) -- (1,1);")
    s.append("\\draw[vecN] (0,0) -- (-2,1);")
    s.append("\\fill[otInk] (0,0) circle (1.6pt);")
    s.append("\\node[labs,text=otInk,anchor=north east] at (-0.05,-0.05) {$O$};")
    s.append("\\node[labs,text=otGreenDark,anchor=north] at (3,-0.1) {$(3, 0)$};")
    s.append("\\node[labs,text=otNavy,anchor=south west] at (-1.9,1.1) {$(-2, 1)$};")
    s.append("\\node[labs,text=otGreenDark,anchor=south west] at (1.75,0.95) {$x + 2y = 3$};")
    s.append("\\node[labs,text=otNavy,anchor=north east] at (1.9,-1.0) {$x + 2y = 0$};")
    s.append("\\node[noteF,anchor=north] at (0.5,-1.75) {la droite affine $(3, 0) + \\operatorname{Vect}\\big((-2, 1)\\big)$\\\\est parallèle à sa direction,\\\\qui passe par $O$};")
    s.append("\\end{scope}")
    return tikz("\n".join(s))


FIGURES["c_affine"] = _affine()


# --- 19. solutions de u(x) = a : un plan affine parallèle à Ker u
SO_A, SO_B = (1.0, 0.0, 0.0), (0.0, 1.0, 0.0)       # Ker u : plan z = 0
SO_X0 = (0.0, 0.0, 1.05)                             # solution particulière
SO_K = (-0.4, 0.55, 0.0)                             # un vecteur du noyau


def _solutions():
    v = Vue3D(1.1)
    v.plan((0, 0, 0), SO_A, SO_B, 1.15, 1.7, "planN", "planNb")
    v.plan(SO_X0, SO_A, SO_B, 1.15, 1.7, "planV", "planVb", cache=False)
    x = add(SO_X0, SO_K)
    v.fleche((0, 0, 0), SO_X0, "vecI")
    v.fleche((0, 0, 0), SO_K, "vecN")
    v.brut("\\draw[otGreenDark,line width=0.9pt,-{Stealth[length=2.2mm]}] " + v.pt(SO_X0) + " -- " + v.pt(x) + ";")
    v.brut("\\draw[pointille] " + v.pt(SO_K) + " -- " + v.pt(x) + ";")
    v.point((0, 0, 0))
    v.point(SO_X0, "otInk")
    v.point(x, "otGreenDark", 1.9)
    v.texte((0, 0, 0), "$O$", "labs,text=otInk", "north", 0.0, -0.06)
    v.texte(SO_X0, "$x_0$", "lab,text=otInk", "east", -0.08, 0.06)
    v.texte(SO_K, "$k$", "lab,text=otNavy", "north west", 0.02, -0.03)
    v.texte(x, "$x_0 + k$", "lab,text=otGreenDark", "west", 0.08, 0.0)
    v.brut("\\node[noteF,anchor=north] at " + _p(0.1, -1.0) + " {en bleu, le plan vectoriel $\\operatorname{Ker} u$ ; en vert,\\\\les solutions de $u(x) = u(x_0)$ : le plan affine\\\\$x_0 + \\operatorname{Ker} u$, parallèle à $\\operatorname{Ker} u$};")
    return v.code()


FIGURES["c_solutions"] = _solutions()


# =====================================================================
# Repère du plan (courbes calculées en Python)
# =====================================================================
class Repere:
    """Abscisse x ↦ x·sx cm, ordonnée y ↦ y·sy cm."""

    def __init__(self, sx, sy, xmin, xmax, ymin, ymax):
        self.sx, self.sy = sx, sy
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax
        self.l = []

    def P(self, x, y):
        return _p(x * self.sx, y * self.sy)

    def grille(self, xs, ys):
        for x in xs:
            self.l.append("\\draw[grille] " + self.P(x, self.ymin) + " -- " + self.P(x, self.ymax) + ";")
        for y in ys:
            self.l.append("\\draw[grille] " + self.P(self.xmin, y) + " -- " + self.P(self.xmax, y) + ";")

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
            self.l.append("\\node[font=\\otRegular\\fontsize{8.5}{10}\\selectfont,text=otMuted,anchor=" + ancre + "] at " + _p(x * self.sx, -0.09) + " {" + t + "};")

    def grady(self, valeurs, ancre="east"):
        for y, t in valeurs:
            self.l.append("\\draw[otMuted,line width=0.5pt] " + self.P(0, y) + " ++(-0.05,0) -- ++(0.1,0);")
            self.l.append("\\node[font=\\otRegular\\fontsize{8.5}{10}\\selectfont,text=otMuted,anchor=" + ancre + "] at " + _p(-0.1, y * self.sy) + " {" + t + "};")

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
# EXERCICES
# =====================================================================

# --- nouveau-1 : la partie x² = y² est la réunion de deux plans
N1_U, N1_V = (1.0, 1.0, 0.0), (1.0, -1.0, 0.0)       # u ∈ {x = y}, v ∈ {x = −y} (vue de dessus)


def _n1_plans():
    """Vue de dessus (le long de l’axe des z) : les plans x = y et x = −y se voient comme deux droites."""
    s = []
    sc = 0.95
    s.append("\\begin{scope}[x=" + _n(sc) + "cm,y=" + _n(sc) + "cm]")
    s.append("\\draw[axe] (-1.5,0) -- (2.7,0);")
    s.append("\\draw[axe] (0,-1.5) -- (0,1.6);")
    s.append("\\node[labs,text=otMuted,anchor=west] at (2.7,0) {$x$};")
    s.append("\\node[labs,text=otMuted,anchor=south] at (0,1.6) {$y$};")
    s.append("\\draw[otNavy,line width=1.2pt] (-1.35,-1.35) -- (1.5,1.5);")
    s.append("\\draw[otNavy,line width=1.2pt] (-1.35,1.35) -- (1.5,-1.5);")
    s.append("\\draw[pointille] (1,1) -- (2,0) -- (1,-1);")
    s.append("\\draw[vecN] (0,0) -- (1,1);")
    s.append("\\draw[vecN] (0,0) -- (1,-1);")
    s.append("\\draw[vecO] (0,0) -- (2,0);")
    s.append("\\fill[otOrange!85!black] (2,0) circle (1.8pt);")
    s.append("\\fill[otInk] (0,0) circle (1.6pt);")
    s.append("\\node[labs,text=otNavy,anchor=south east] at (0.85,1.0) {$u$};")
    s.append("\\node[labs,text=otNavy,anchor=north east] at (0.85,-1.0) {$v$};")
    s.append("\\node[labs,text=otOrange!80!black,anchor=south west] at (2.06,0.17) {$u + v$};")
    s.append("\\node[labs,text=otNavy,anchor=east] at (-1.4,1.35) {$x = -y$};")
    s.append("\\node[labs,text=otNavy,anchor=east] at (-1.4,-1.35) {$x = y$};")
    s.append("\\node[noteO,anchor=north] at (0.6,-1.75) {vue de dessus : chaque plan se voit\\\\comme une droite ; $u + v = (2, 0, 0)$\\\\n’est sur aucun des deux plans};")
    s.append("\\end{scope}")
    return tikz("\n".join(s))


FIGURES["n1_plans"] = _n1_plans()

# --- nouveau-1 : D1 + D2 est le plan x + y − z = 0
N1_D1, N1_D2 = (1.0, 0.0, 1.0), (0.0, 1.0, 1.0)


def _n1_droites():
    v = Vue3D(1.0)
    s = add(N1_D1, N1_D2)
    v.plan((0, 0, 0), N1_D1, N1_D2, 1.35, 1.25, "planV", "planVb")
    v.brut("\\draw[otNavy,line width=1.1pt] " + v.pt(mul(-1.3, N1_D1)) + " -- " + v.pt(mul(1.3, N1_D1)) + ";")
    v.brut("\\draw[otNavy,line width=1.1pt] " + v.pt(mul(-1.2, N1_D2)) + " -- " + v.pt(mul(1.2, N1_D2)) + ";")
    v.brut("\\draw[pointille] " + v.pt(N1_D1) + " -- " + v.pt(s) + " -- " + v.pt(N1_D2) + ";")
    v.fleche((0, 0, 0), s, "vecV")
    v.point((0, 0, 0))
    v.texte(mul(1.3, N1_D1), "$D_1$", "lab,text=otNavy", "south east", -0.02, 0.02)
    v.texte(mul(1.2, N1_D2), "$D_2$", "lab,text=otNavy", "west", 0.06, 0.0)
    v.brut("\\node[noteV,anchor=north] at " + _p(0.1, -2.15) + " {en vert : le plan $D_1 + D_2$, d’équation\\\\$x + y - z = 0$, et le vecteur\\\\$(1, 1, 2) = (1, 0, 1) + (0, 1, 1)$};")
    return v.code()


FIGURES["n1_droites"] = _n1_droites()


# --- nouveau-2 : m = −2, u + v + w = 0 dans le plan x + y + z = 0
N2_U, N2_V, N2_W = (1.0, 1.0, -2.0), (1.0, -2.0, 1.0), (-2.0, 1.0, 1.0)


def _n2_triangle():
    v = Vue3D(0.62)
    a, b = (1.0, -1.0, 0.0), (1.0, 1.0, -2.0)            # base du plan x + y + z = 0 pour le dessin
    c = mul(1.0 / 3, add(N2_U, add(N2_U, N2_V)))          # centre du triangle
    v.plan(c, a, b, 1.35, 0.85, "planN", "planNb")
    uv = add(N2_U, N2_V)
    v.brut("\\fill[otGreen!22] " + v.pt((0, 0, 0)) + " -- " + v.pt(N2_U) + " -- " + v.pt(uv) + " -- cycle;")
    v.fleche((0, 0, 0), N2_U, "vecV")
    v.fleche(N2_U, uv, "vecV")
    v.fleche(uv, (0, 0, 0), "vecV")
    v.point((0, 0, 0))
    v.texte((0, 0, 0), "$O$", "labs,text=otInk", "south", 0.0, 0.07)
    v.texte(mul(0.5, N2_U), "$u$", "lab,text=otGreenDark", "west", 0.08, 0.0)
    v.texte(add(N2_U, mul(0.5, N2_V)), "$v$", "lab,text=otGreenDark", "north", 0.0, -0.07)
    v.texte(mul(0.5, uv), "$w$", "lab,text=otGreenDark", "south east", -0.04, 0.05)
    v.brut("\\node[noteV,anchor=north] at " + _p(-0.5, -2.75) + " {pour $m = -2$ : $u + v + w = 0$ ; les trois\\\\vecteurs sont dans le plan $x + y + z = 0$};")
    return v.code()


FIGURES["n2_triangle"] = _n2_triangle()


# --- nouveau-2 : les fonctions |x − k|
def _n2_valabs(corrige=False):
    r = Repere(0.95, 0.62, -1.4, 4.6, -0.5, 4.3)
    r.grille([-1, 1, 2, 3, 4], [1, 2, 3, 4])
    if corrige:
        r.brut("\\fill[otOrange!14] " + r.P(3, -0.45) + " rectangle " + r.P(4.5, 4.25) + ";")
    r.axes()
    r.gradx([(1, "$1$"), (2, "$2$"), (3, "$3$"), (4, "$4$")])
    r.grady([(1, "$1$"), (2, "$2$"), (3, "$3$")], "north east")
    cols = [("otNavy", 0), ("otGreenDark", 1), ("otOrange!85!black", 2)]
    for c, k in cols:
        r.courbe(lambda x, k=k: abs(x - k), max(-1.35, k - 4.25), min(4.5, k + 4.25), c + ",line width=1.15pt")
    r.texte(4.3, 4.25, "$f_0$", "lab,text=otNavy", "west")
    r.texte(4.55, 3.55, "$f_1$", "lab,text=otGreenDark", "west")
    r.texte(4.55, 2.55, "$f_2$", "lab,text=otOrange!80!black", "west")
    if corrige:
        for k in range(3):
            r.point(k, 0, "otGreenDark", 2.3)
        r.brut("\\node[noteF,anchor=north] at " + r.P(1.6, -0.55) + " {en vert : un « coin » en $0$, $1$ et $2$,\\\\donc une famille libre sur $\\mathbb{R}$ ; en orange :\\\\sur $[3, +\\infty[$, trois droites parallèles};")
    return r.code()


FIGURES["n2_valabs"] = _n2_valabs(False)
FIGURES["n2_valabs_corrige"] = _n2_valabs(True)


# --- nouveau-3 : le plan P : x − y + 2z = 0 et les droites D_a = Vect((1, a, 1))
N3_P1, N3_P2 = (1.0, 1.0, 0.0), (0.0, 2.0, 1.0)      # base du plan P pour le dessin
N3_W = (1.0, 2.0, 3.0)


def d_a(a):
    return (1.0, float(a), 1.0)


def n3_decomposition(a, w=N3_W):
    """w = p + λ d_a avec p ∈ P : λ = (x − y + 2z)/(3 − a)."""
    lam = (w[0] - w[1] + 2 * w[2]) / (3 - a)
    return sub(w, mul(lam, d_a(a))), lam


def _n3_plan(mode):
    if mode == "decomp":
        return _n3_decomp()
    v = Vue3D(0.82)
    v.plan((0, 0, 0), N3_P1, N3_P2, 1.25, 1.05, "planN", "planNb")
    if mode == "enonce":
        for a, c, ext in ((0, "otGreenDark", 2.1), (1, "otOrange!85!black", 1.55)):
            v.segment(mul(-0.9, d_a(a)), mul(ext, d_a(a)), c + ",line width=1.05pt")
        v.texte(mul(2.1, d_a(0)), "$D_0$", "lab,text=otGreenDark", "east", -0.05, 0.0)
        v.texte(mul(1.55, d_a(1)), "$D_1$", "lab,text=otOrange!80!black", "west", 0.05, 0.0)
    if mode == "d3":
        v.segment(mul(-1.0, d_a(0)), mul(1.9, d_a(0)), "otGreenDark,line width=1.05pt")
        v.brut("\\draw[otOrange!85!black,line width=1.4pt] " + v.pt(mul(-0.38, d_a(3))) + " -- " + v.pt(mul(0.38, d_a(3))) + ";")
        v.texte(mul(1.9, d_a(0)), "$D_0$", "lab,text=otGreenDark", "east", -0.05, 0.0)
        v.texte(mul(0.38, d_a(3)), "$D_3$", "lab,text=otOrange!80!black", "south west", 0.0, 0.03)
    v.point((0, 0, 0))
    v.texte(add(mul(-0.3, N3_P1), mul(-0.75, N3_P2)), "$P$", "lab,text=otNavy", "center")
    notes = {
        "enonce": "\\node[noteF,anchor=north] at " + _p(0.3, -1.7) + " {le plan $P$ et deux des droites $D_a$};",
        "d3": "\\node[noteO,anchor=north] at " + _p(0.3, -1.7) + " {$D_3$ est contenue dans $P$ :\\\\ce n’est pas un supplémentaire};",
    }
    v.brut(notes[mode])
    return v.code()


def _n3_decomp():
    """w = p0 + λ0 d0 = p1 + λ1 d1 : on « descend » de w sur P le long de D0, ou le long de D1."""
    v = Vue3D(0.8)
    p0, _ = n3_decomposition(0)
    p1, _ = n3_decomposition(1)
    # coordonnées de dessin dans la base (N3_P1, N3_P2) de P : O (0, 0), p0 (−2/3, 4/3), p1 (−3/2, 1/2)
    c = add(mul(-0.75, N3_P1), mul(0.62, N3_P2))
    v.plan(c, N3_P1, N3_P2, 1.7, 1.2, "planN", "planNb")
    v.segment(mul(-0.8, d_a(0)), mul(1.2, d_a(0)), "otGreenDark,line width=1pt")
    v.segment(mul(-0.8, d_a(1)), mul(1.0, d_a(1)), "otOrange!85!black,line width=1pt")
    for p, c_ in ((p0, "otGreenDark"), (p1, "otOrange!85!black")):
        v.brut("\\draw[" + c_ + ",line width=0.7pt,dash pattern=on 2.5pt off 1.6pt] " + v.pt(N3_W) + " -- " + v.pt(p) + ";")
        v.fleche((0, 0, 0), p, c_ + ",line width=1pt,-{Stealth[length=2.3mm]}")
    v.fleche((0, 0, 0), N3_W, "vecI")
    v.point((0, 0, 0))
    v.texte(N3_W, "$w$", "lab,text=otInk", "south", 0.0, 0.05)
    v.texte(p0, "$p_0$", "lab,text=otGreenDark", "west", 0.07, 0.0)
    v.texte(p1, "$p_1$", "lab,text=otOrange!80!black", "south east", -0.07, 0.0)
    v.texte(add(c, add(mul(-0.464, N3_P1), mul(-0.966, N3_P2))), "$P$", "lab,text=otNavy", "center")
    v.brut("\\node[noteF,anchor=north] at " + _p(0.6, -1.55) + " {on descend de $w$ sur $P$ parallèlement à $D_0$\\\\(en vert) ou à $D_1$ (en orange) : $p_0 \\ne p_1$};")
    return v.code()


FIGURES["n3_plan"] = _n3_plan("enonce")
FIGURES["n3_decompositions"] = _n3_plan("decomp")
FIGURES["n3_d3"] = _n3_plan("d3")

N3_L = (1.0, -5.0, -3.0)          # direction de P ∩ Q


N3_QV = (1.0, 0.0, 2.0)           # second vecteur de Q (2x + y − z = 0) pour le dessin
N3_PV = (-2.0, 0.0, 1.0)          # second vecteur de P (x − y + 2z = 0) pour le dessin


def _resoudre3(vecs, images):
    """Ligne r telle que r·vecs[k] = images[k] (k = 0, 1, 2) : petit système 3 × 3 (Cramer)."""
    a, b, c = vecs

    def det(u, v, w):
        return dot(u, cross(v, w))
    D = det(a, b, c)
    cols = []
    for j in range(3):
        m = [list(a), list(b), list(c)]
        for i in range(3):
            m[i][j] = images[i]
        cols.append(det(tuple(m[0]), tuple(m[1]), tuple(m[2])) / D)
    return tuple(cols)


def _n3_pq():
    # projection choisie pour que P soit vu comme un « sol » et Q comme un « mur »,
    # la droite P ∩ Q étant horizontale (images imposées de L/5, PV/2 et QV/2)
    L = mul(0.2, N3_L)
    pv, qv = mul(0.5, N3_PV), mul(0.5, N3_QV)
    r1 = _resoudre3((L, pv, qv), (1.0, -0.5, -0.12))
    r2 = _resoudre3((L, pv, qv), (0.0, -0.5, 1.0))
    v = Vue3D(1.1, lignes=(r1, r2))
    v.plan((0, 0, 0), L, qv, 1.5, 0.95, "planO", "planOb", cache=False)
    v.plan((0, 0, 0), L, pv, 1.5, 1.15, "planN", "planNb", cache=False)
    v.brut("\\draw[otGreenDark,line width=1.8pt] " + v.pt(mul(-1.5, L)) + " -- " + v.pt(mul(1.5, L)) + ";")
    v.texte(add(mul(-1.0, L), mul(0.8, pv)), "$P$", "lab,text=otNavy", "center")
    v.texte(add(mul(-1.0, L), mul(0.7, qv)), "$Q$", "lab,text=otOrange!80!black", "center")
    v.texte(mul(1.5, L), "$P \\cap Q$", "lab,text=otGreenDark", "west", 0.07, 0.0)
    v.brut("\\node[noteV,anchor=north] at " + _p(0.0, -1.45) + " {$P \\cap Q = \\operatorname{Vect}\\big((1, -5, -3)\\big)$ :\\\\la somme $P + Q$ n’est pas directe};")
    return v.code()


FIGURES["n3_pq"] = _n3_pq()


# --- nouveau-4 : les décalages σ et τ
def _n4_decalages():
    s = []
    w, h = 0.72, 0.5

    def ligne(y, vals, nom, x0=1.35):
        out = ["\\node[labs,text=otNavy,anchor=east] at " + _p(x0 - 0.1, y) + " {" + nom + "};"]
        for k, t in enumerate(vals):
            xa = x0 + k * w
            out.append("\\draw[otNavy!70,line width=0.6pt,fill=otNavy!5] " + _p(xa + 0.03, y - h / 2) + " rectangle " + _p(xa + w - 0.03, y + h / 2) + ";")
            out.append("\\node[labs,text=otInk] at " + _p(xa + w / 2, y) + " {" + t + "};")
        out.append("\\node[labs,text=otMuted,anchor=west] at " + _p(x0 + len(vals) * w + 0.02, y) + " {$\\dots$};")
        return out
    us = ["$u_0$", "$u_1$", "$u_2$", "$u_3$", "$u_4$"]
    s += ligne(0, us, "$u$")
    s += ligne(-1.15, ["$u_1$", "$u_2$", "$u_3$", "$u_4$"], "$\\sigma(u)$")
    for k in range(1, 5):
        s.append("\\draw[otGreenDark,line width=0.7pt,-{Stealth[length=1.8mm]}] " + _p(1.35 + k * w + w / 2 - 0.05, -h / 2 - 0.04) + " -- " + _p(1.35 + (k - 1) * w + w / 2 + 0.05, -1.15 + h / 2 + 0.04) + ";")
    s += ligne(-2.6, us, "$u$")
    s += ligne(-3.75, ["$0$", "$u_0$", "$u_1$", "$u_2$", "$u_3$"], "$\\tau(u)$")
    for k in range(0, 4):
        s.append("\\draw[otOrange!85!black,line width=0.7pt,-{Stealth[length=1.8mm]}] " + _p(1.35 + k * w + w / 2 + 0.05, -2.6 - h / 2 - 0.04) + " -- " + _p(1.35 + (k + 1) * w + w / 2 - 0.05, -3.75 + h / 2 + 0.04) + ";")
    s.append("\\node[noteN,anchor=west] at " + _p(1.3, 0.55) + " {$\\sigma$ : on décale vers la gauche};")
    s.append("\\node[noteN,anchor=west] at " + _p(1.3, -2.05) + " {$\\tau$ : on décale vers la droite};")
    return tikz("\n".join(s))


FIGURES["n4_decalages"] = _n4_decalages()

# --- nouveau-4 : noyau (droite) et image (plan x − y + z = 0)
N4_K = (1.0, -1.0, 1.0)
N4_C1, N4_C2 = (1.0, 2.0, 1.0), (2.0, 1.0, -1.0)


def _n4_noyau_image():
    v = Vue3D(1.0)
    v.plan((0, 0, 0), (1.0, 1.0, 0.0), (0.0, 1.0, 1.0), 1.35, 1.1, "planV", "planVb")
    v.segment(mul(-1.0, N4_K), mul(1.05, N4_K), "otOrange!85!black,line width=1.3pt")
    s1, s2 = mul(0.55, N4_C1), mul(0.55, N4_C2)
    v.fleche((0, 0, 0), s1, "vecN")
    v.fleche((0, 0, 0), s2, "vecN")
    v.point((0, 0, 0))
    v.texte(s1, "$u(e_1)$", "labs,text=otNavy", "south", 0.0, 0.05)
    v.texte(s2, "$u(e_2)$", "labs,text=otNavy", "east", -0.06, 0.0)
    v.texte(mul(1.05, N4_K), "$\\operatorname{Ker} u$", "labs,text=otOrange!80!black", "east", -0.13, 0.03)
    v.texte(add(mul(-0.4, (1.0, 1.0, 0.0)), mul(0.8, (0.0, 1.0, 1.0))), "$\\operatorname{Im} u$", "labs,text=otGreenDark", "center")
    v.brut("\\node[noteF,anchor=north] at " + _p(0.0, -1.55) + " {$\\operatorname{Ker} u = \\operatorname{Vect}\\big((1, -1, 1)\\big)$ traverse\\\\le plan $\\operatorname{Im} u$ : $x - y + z = 0$};")
    return v.code()


FIGURES["n4_noyau_image"] = _n4_noyau_image()


# --- nouveau-6 : X⁴ − X² engendre F ∩ G
def f6(x):
    return x ** 4 - x ** 2


def _n6_graphe():
    r = Repere(1.9, 2.2, -1.45, 1.55, -0.45, 1.05)
    r.grille([-1, 1], [0.5, 1.0])
    r.axes()
    # graduations ±1 placées du côté où la courbe est au-dessus de l’axe (|x| > 1)
    for xg, anc, t in ((-1, "north east", "$-1$"), (1, "north west", "$1$")):
        r.brut("\\node[font=\\otRegular\\fontsize{8.5}{10}\\selectfont,text=otMuted,anchor=" + anc + "] at "
               + _p(xg * r.sx + (0.08 if xg > 0 else -0.08), -0.06) + " {" + t + "};")
    r.grady([(0.5, "$0{,}5$"), (1, "$1$")])
    r.courbe(f6, -1.33, 1.33, "courbe")
    for x in (-1, 1):
        r.point(x, 0, "otGreenDark", 2.3)
    r.point(0, 0, "otOrange!85!black", 2.5)
    r.texte(1.0, 0.82, "$y = x^4 - x^2$", "labs,text=otNavy", "east")
    r.brut("\\node[noteV,anchor=north] at " + r.P(0, -0.5) + " {racines $-1$ et $1$ : le polynôme est dans $F$ ;\\\\racine double $0$ : il est dans $G$};")
    return r.code()


FIGURES["n6_graphe"] = _n6_graphe()


# --- nouveau-7 : symétrie par rapport à Δ parallèlement à Π
N7_V = (1.0, 0.0, 0.0)
N7_DELTA = (1.0, 1.0, 1.0)


def s7(v):
    """s(x, y, z) = (2y − z, x + y − z, x + 2y − 2z)."""
    x, y, z = v
    return (2 * y - z, x + y - z, x + 2 * y - 2 * z)


def _n7_symetrie():
    # vue propre à cette figure : v, s(v) et la droite Δ y sont bien séparés
    v = Vue3D(1.3, kx=-0.9, ky=-0.1)
    sv = s7(N7_V)
    delta = mul(0.5, N7_DELTA)
    v.plan((0, 0, 0), (1.0, 0.0, 1.0), (1.0, -1.0, -1.0), 1.0, 0.65, "planN", "planNb")
    v.segment(mul(-0.6, N7_DELTA), mul(1.15, N7_DELTA), "otNavy,line width=1.1pt")
    v.brut("\\draw[pointille] " + v.pt(N7_V) + " -- " + v.pt(sv) + ";")
    v.fleche((0, 0, 0), N7_V, "vecI")
    v.fleche((0, 0, 0), sv, "vecV")
    v.point((0, 0, 0))
    v.point(delta, "otNavy", 2.0)
    v.texte(N7_V, "$v$", "lab,text=otInk", "north", 0.0, -0.05)
    v.texte(sv, "$s(v)$", "lab,text=otGreenDark", "west", 0.07, 0.0)
    v.texte(delta, "$\\frac{1}{2}(1, 1, 1)$", "labs,text=otNavy", "south east", -0.05, 0.08)
    v.texte(mul(1.15, N7_DELTA), "$\\Delta$", "lab,text=otNavy", "west", 0.05, 0.0)
    v.texte(add(mul(-0.489, (1.0, 0.0, 1.0)), mul(-0.4, (1.0, -1.0, -1.0))), "$\\Pi$", "lab,text=otNavy", "center")
    v.brut("\\node[noteF,anchor=north] at " + _p(0.0, -2.0) + " {le milieu de $v$ et de $s(v)$ est sur $\\Delta$ ;\\\\$v - s(v)$ est dans $\\Pi$};")
    return v.code()


FIGURES["n7_symetrie"] = _n7_symetrie()


# --- nouveau-7 : la corde de l’exponentielle
E = math.e


def corde7(x):
    return 1 + (E - 1) * x


def _n7_corde():
    r = Repere(4.2, 1.15, -0.12, 1.25, -0.45, 3.0)
    r.grille([0.5, 1.0], [1, 2])
    r.axes()
    r.gradx([(1, "$1$")])
    r.grady([(1, "$1$")], "south east")
    r.grady([(2, "$2$")])
    r.courbe(math.exp, -0.08, 1.12, "courbe")
    r.courbe(corde7, 0, 1, "otGreenDark,line width=1.2pt")
    r.courbe(lambda x: math.exp(x) - corde7(x), 0, 1, "otOrange!85!black,line width=1.1pt")
    r.point(0, 1, "otGreenDark")
    r.point(1, E, "otGreenDark")
    r.point(0, 0, "otOrange!85!black")
    r.point(1, 0, "otOrange!85!black")
    r.texte(1.08, 2.62, "$\\exp$", "lab,text=otNavy", "west")
    r.texte(0.42, 2.05, "$p(\\exp)$", "lab,text=otGreenDark", "east")
    r.texte(0.5, -0.32, "$\\exp{} - p(\\exp)$", "labs,text=otOrange!80!black", "north")
    r.brut("\\node[noteF,anchor=north] at " + r.P(0.55, -0.75) + " {$p(\\exp)$ : la corde ; $\\exp{} - p(\\exp)$ est nulle\\\\en $0$ et en $1$ : elle appartient à $A$};")
    return r.code()


FIGURES["n7_corde"] = _n7_corde()


# --- nouveau-8 : polynômes d’Hermite
def H0(x):
    return 1 - 3 * x ** 2 + 2 * x ** 3


def K0(x):
    return x * (x - 1) ** 2


def H1(x):
    return 3 * x ** 2 - 2 * x ** 3


def K1(x):
    return x ** 2 * (x - 1)


def route(x):
    return -x ** 3 + x ** 2 + x


def _n8_route(corrige=False):
    r = Repere(1.55, 1.55, -1.25, 2.3, -0.75, 1.55)
    r.grille([-1, 1, 2], [-0.5, 0.5, 1.0])
    r.axes()
    r.gradx([(1, "$1$"), (2, "$2$")])
    r.grady([(1, "$1$")])
    r.courbe(lambda x: x, -0.7, 0, "otNavy,line width=2.4pt")
    r.courbe(lambda x: 1.0, 1, 2.2, "otNavy,line width=2.4pt")
    if corrige:
        r.courbe(route, 0, 1, "otGreenDark,line width=2.4pt")
    else:
        r.texte(0.55, 0.62, "?", "lab,text=otOrange!80!black,font=\\Large", "center")
    r.point(0, 0, "otInk", 2.2)
    r.point(1, 1, "otInk", 2.2)
    r.texte(1.0, 1.06, "$(1, 1)$", "labs,text=otInk", "south")
    if corrige:
        r.brut("\\node[noteV,anchor=north] at " + r.P(0.5, -0.82) + " {raccord : $P = -X^3 + X^2 + X$, de pente $1$\\\\en $0$ et de pente $0$ en $1$};")
    else:
        r.brut("\\node[noteF,anchor=north] at " + r.P(0.5, -0.82) + " {relier les deux tronçons sans cassure :\\\\même point et même pente\\\\aux deux raccords};")
    return r.code()


FIGURES["n8_route"] = _n8_route(False)
FIGURES["n8_route_corrige"] = _n8_route(True)


def _n8_base():
    r = Repere(4.3, 2.3, -0.08, 1.15, -0.3, 1.15)
    r.grille([0.5, 1.0], [0.5, 1.0])
    r.axes()
    r.gradx([(1, "$1$")])
    r.grady([(0.5, "$0{,}5$"), (1, "$1$")])
    r.courbe(H0, 0, 1, "otNavy,line width=1.2pt")
    r.courbe(H1, 0, 1, "otGreenDark,line width=1.2pt")
    r.courbe(K0, 0, 1, "otOrange!85!black,line width=1.2pt")
    r.courbe(K1, 0, 1, "otMuted,line width=1.2pt")
    r.texte(0.14, 0.86, "$H_0$", "lab,text=otNavy", "east")
    r.texte(0.86, 0.86, "$H_1$", "lab,text=otGreenDark", "west")
    r.texte(0.2, 0.25, "$K_0$", "lab,text=otOrange!80!black", "south")
    r.texte(0.67, -0.19, "$K_1$", "lab,text=otMuted", "north")
    r.brut("\\node[noteF,anchor=north] at " + r.P(0.55, -0.42) + " {$H_0$, $H_1$ : valeur $1$ à un bout, $0$ à l’autre,\\\\pentes nulles ; $K_0$, $K_1$ : pente $1$ à un bout};")
    return r.code()


FIGURES["n8_base"] = _n8_base()


def parabole8(lam):
    return lambda x: 1 + 2 * x + lam * x * (x - 1)


N8_LAMS = (-2.0, -1.0, 0.0, 1.0, 2.0)


def _n8_paraboles():
    r = Repere(3.4, 1.0, -0.15, 1.35, -0.4, 3.9)
    r.grille([0.5, 1.0], [1, 2, 3])
    r.axes()
    r.gradx([(0.5, "$\\frac{1}{2}$"), (1, "$1$")])
    r.grady([(2, "$2$"), (3, "$3$")])
    for lam in N8_LAMS:
        r.courbe(parabole8(lam), 0, 1.2, "otNavy!55,line width=0.9pt")
    for lam in N8_LAMS:
        y0 = parabole8(lam)(0.5)
        r.seg((0.32, y0 - 0.36), (0.68, y0 + 0.36), "otGreenDark,line width=1.3pt")
    r.point(0, 1, "otInk", 2.2)
    r.point(1, 3, "otInk", 2.2)
    r.texte(-0.04, 1.0, "$(0, 1)$", "labs,text=otInk", "east")
    r.texte(1.03, 2.9, "$(1, 3)$", "labs,text=otInk", "north west")
    r.brut("\\node[noteV,anchor=north] at " + r.P(0.55, -0.55) + " {les paraboles passant par $(0, 1)$ et $(1, 3)$\\\\ont toutes en $\\frac{1}{2}$ la pente $3 - 1 = 2$};")
    return r.code()


FIGURES["n8_paraboles"] = _n8_paraboles()


# --- nouveau-9 : rang 1, deux situations
N9_PHI = (2.0, -1.0, 1.0)            # φ(x, y, z) = 2x − y + z
N9_A_PROJ = (1.0, 0.0, 1.0)          # φ(a) = 3
N9_A_NIL = (1.0, 1.0, -1.0)          # φ(a) = 0


def _n9_rang1():
    s = []
    for k, (a, titre, st) in enumerate(((N9_A_PROJ, "$\\varphi(a) = 3$ : $\\operatorname{Vect}(a)$\\\\traverse $\\operatorname{Ker}\\varphi$ ;\\\\$\\frac{1}{3}u$ est un projecteur", "noteV"),
                                        (N9_A_NIL, "$\\varphi(a) = 0$ : $\\operatorname{Vect}(a)$\\\\est dans $\\operatorname{Ker}\\varphi$ ;\\\\$u^2 = 0$", "noteO"))):
        v = Vue3D(0.66)
        v.plan((0, 0, 0), (1.0, 2.0, 0.0), (0.0, 1.0, 1.0), 0.95, 1.0, "planN", "planNb")
        c = "otGreenDark" if k == 0 else "otOrange!85!black"
        if k == 0:
            v.segment(mul(-1.0, a), mul(1.25, a), c + ",line width=1.3pt")
        else:
            v.brut("\\draw[" + c + ",line width=1.5pt] " + v.pt(mul(-0.7, a)) + " -- " + v.pt(mul(0.7, a)) + ";")
        v.point((0, 0, 0))
        v.texte(add(mul(0.385, (1.0, 2.0, 0.0)), mul(0.423, (0.0, 1.0, 1.0))), "$\\operatorname{Ker}\\varphi$", "labs,text=otNavy", "center")
        v.brut("\\node[" + st + ",anchor=north] at " + _p(0.0, -1.3) + " {" + titre + "};")
        s.append("\\begin{scope}[shift={(" + _n(3.0 * k) + ",0)}]\n" + "\n".join(v.l) + "\n\\end{scope}")
    return tikz("\n".join(s))


FIGURES["n9_rang1"] = _n9_rang1()


# --- nouveau-10 : un cisaillement ne laisse pas stable la droite Vect(e2)
def _n10_cisaillement():
    s = []
    sc = 1.2
    s.append("\\begin{scope}[x=" + _n(sc) + "cm,y=" + _n(sc) + "cm]")
    for x in (-1, 1, 2):
        s.append("\\draw[grille] " + _p(x, -0.6) + " -- " + _p(x, 1.6) + ";")
    s.append("\\draw[grille] " + _p(-1.4, 1) + " -- " + _p(2.5, 1) + ";")
    s.append("\\draw[axe] (-1.4,0) -- (2.5,0);")
    s.append("\\draw[otNavy,line width=0.8pt,dash pattern=on 4pt off 2pt] (0,-0.6) -- (0,1.6);")
    s.append("\\draw[otOrange!85!black,line width=0.8pt,dash pattern=on 4pt off 2pt] (-0.6,-0.6) -- (1.6,1.6);")
    s.append("\\draw[vecN] (0,0) -- (0,1);")
    s.append("\\draw[vecO] (0,0) -- (1,1);")
    s.append("\\draw[vecN] (0,0) -- (1,0);")
    s.append("\\fill[otInk] (0,0) circle (1.6pt);")
    s.append("\\node[labs,text=otNavy,anchor=east] at (-0.06,0.62) {$e_2$};")
    s.append("\\node[labs,text=otOrange!80!black,anchor=west] at (1.05,0.95) {$h(e_2)$};")
    s.append("\\node[labs,text=otNavy,anchor=north] at (0.62,-0.06) {$e_1 = h(e_1)$};")
    s.append("\\node[noteO,anchor=north] at (0.55,-0.75) {$h(x, y) = (x + y, y)$ : $h(e_2)$ n’est pas\\\\colinéaire à $e_2$, la droite $\\operatorname{Vect}(e_2)$ bouge};")
    s.append("\\end{scope}")
    return tikz("\n".join(s))


FIGURES["n10_cisaillement"] = _n10_cisaillement()


def _n10_projecteur():
    s = []
    sc = 1.0
    s.append("\\begin{scope}[x=" + _n(sc) + "cm,y=" + _n(sc) + "cm]")
    s.append("\\draw[otNavy,line width=1.2pt] (-1.2,-0.45) -- (3.0,1.125);")
    s.append("\\draw[otGreenDark!80,line width=0.9pt] (-0.8,1.2) -- (0.8,-1.2);")
    s.append("\\draw[vecN] (0,0) -- (1.2,0.45);")
    s.append("\\draw[otGreenDark,line width=1.3pt,-{Stealth[length=2.5mm]}] (0,0) -- (2.4,0.9);")
    s.append("\\fill[otInk] (0,0) circle (1.6pt);")
    s.append("\\node[labs,text=otNavy,anchor=north] at (0.75,0.2) {$x$};")
    s.append("\\node[labs,text=otGreenDark,anchor=south east] at (2.3,0.93) {$u(x)$};")
    s.append("\\node[lab,text=otNavy,anchor=west] at (3.0,1.125) {$D$};")
    s.append("\\node[lab,text=otGreenDark,anchor=east] at (-0.82,1.15) {$H$};")
    s.append("\\node[noteV,anchor=north] at (0.9,-1.3) {$p$ : projecteur sur $D = \\operatorname{Vect}(x)$\\\\parallèlement à $H$ ;\\\\$u(x) = u\\big(p(x)\\big) = p\\big(u(x)\\big) \\in D$};")
    s.append("\\end{scope}")
    return tikz("\n".join(s))


FIGURES["n10_projecteur"] = _n10_projecteur()


# --- nouveau-11 : dimensions des noyaux et des images itérés
N11_DIM_N = (0, 2, 3, 3, 3)
N11_DIM_I = (4, 2, 1, 1, 1)


def _n11_dimensions():
    r = Repere(0.98, 0.7, -0.3, 4.6, -0.3, 4.7)
    r.grille([1, 2, 3, 4], [1, 2, 3, 4])
    r.axes("$k$", "")
    r.gradx([(k, "$" + str(k) + "$") for k in range(1, 5)])
    r.grady([(k, "$" + str(k) + "$") for k in range(1, 5)])
    r.seg((2, -0.25), (2, 4.6), "otOrange!85!black,line width=0.8pt,dash pattern=on 3pt off 2pt")
    r.brut("\\draw[otNavy,line width=1.1pt] " + " -- ".join(r.P(k, d) for k, d in enumerate(N11_DIM_N)) + ";")
    r.brut("\\draw[otGreenDark,line width=1.1pt] " + " -- ".join(r.P(k, d) for k, d in enumerate(N11_DIM_I)) + ";")
    for k in range(5):
        r.point(k, N11_DIM_N[k], "otNavy", 2.2)
        r.point(k, N11_DIM_I[k], "otGreenDark", 2.2)
    r.texte(4.1, 3.12, "$\\dim N_k$", "labs,text=otNavy", "south")
    r.texte(4.1, 0.88, "$\\dim I_k$", "labs,text=otGreenDark", "north")
    r.texte(2.05, 4.5, "$r = 2$", "labs,text=otOrange!80!black", "west")
    r.brut("\\node[noteF,anchor=north] at " + r.P(2.2, -0.75) + " {à partir de $r = 2$, les deux suites\\\\sont constantes ; à chaque rang,\\\\$\\dim N_k + \\dim I_k = 4$};")
    return r.code()


FIGURES["n11_dimensions"] = _n11_dimensions()


# --- nouveau-12 : composée v ∘ u
def _n12_schema(corrige=False):
    s = []
    s.append("\\draw[otNavy,line width=0.8pt,fill=otNavy!4] (0,0) ellipse (0.75cm and 1.15cm);")
    s.append("\\draw[otNavy,line width=0.8pt,fill=otNavy!4] (2.75,0) ellipse (1.25cm and 1.45cm);")
    s.append("\\draw[otNavy,line width=0.8pt,fill=otNavy!4] (5.45,0) ellipse (0.75cm and 1.15cm);")
    s.append("\\draw[otNavy,line width=0.8pt,fill=otNavy!14,fill opacity=0.9] (2.55,0.3) ellipse (0.85cm and 0.75cm);")
    s.append("\\draw[otOrange!85!black,line width=0.8pt,fill=otOrange!16,fill opacity=0.7] (2.95,-0.55) ellipse (0.8cm and 0.65cm);")
    if corrige:
        s.append("\\begin{scope}\\clip (2.55,0.3) ellipse (0.85cm and 0.75cm);\\fill[otGreen!45] (2.95,-0.55) ellipse (0.8cm and 0.65cm);\\end{scope}")
    s.append("\\node[lab,text=otNavy] at (0,-1.45) {$E$};")
    s.append("\\node[lab,text=otNavy] at (2.75,-1.75) {$F$};")
    s.append("\\node[lab,text=otNavy] at (5.45,-1.45) {$G$};")
    s.append("\\node[labs,text=otNavy] at (2.3,0.65) {$\\operatorname{Im} u$};")
    s.append("\\node[labs,text=otOrange!75!black] at (3.05,-0.85) {$\\operatorname{Ker} v$};")
    s.append("\\draw[otMuted,line width=0.8pt,-{Stealth[length=2.2mm]}] (0.55,0.95) to[bend left=20] (2.0,1.25);")
    s.append("\\draw[otMuted,line width=0.8pt,-{Stealth[length=2.2mm]}] (3.55,1.2) to[bend left=20] (5.0,0.95);")
    s.append("\\node[labs,text=otInk] at (1.2,1.55) {$u$};")
    s.append("\\node[labs,text=otInk] at (4.3,1.55) {$v$};")
    if corrige:
        s.append("\\node[noteV,anchor=north] at (2.75,-2.05) {en vert : $\\operatorname{Ker} v \\cap \\operatorname{Im} u$, la partie\\\\de $\\operatorname{Im} u$ que $v$ écrase ; elle mesure\\\\la perte de rang de $v \\circ u$};")
    else:
        s.append("\\node[noteF,anchor=north] at (2.75,-2.05) {$v \\circ u$ : $v$ n’agit que sur $\\operatorname{Im} u$};")
    return tikz("\n".join(s), "line cap=round,line join=round,scale=0.88")


FIGURES["n12_schema"] = _n12_schema(False)
FIGURES["n12_schema_corrige"] = _n12_schema(True)


def _n12_chaines():
    s = []
    hauts = ["$e_{m+1}$", "$e_{m+2}$", "$e_{2m}$"]
    bas = ["$e_1$", "$e_2$", "$e_m$"]
    dx = 1.55
    for k in range(3):
        x = k * dx if k < 2 else 2 * dx + 0.35
        s.append("\\node[boite,minimum width=1.0cm] (h" + str(k) + ") at " + _p(x, 1.35) + " {" + hauts[k] + "};")
        s.append("\\node[boiteV,minimum width=1.0cm] (b" + str(k) + ") at " + _p(x, 0) + " {" + bas[k] + "};")
        s.append("\\node[labs,text=otInk] (z" + str(k) + ") at " + _p(x, -1.15) + " {$0$};")
        s.append("\\draw[otNavy,line width=0.8pt,-{Stealth[length=2.2mm]}] (h" + str(k) + ".south) -- (b" + str(k) + ".north);")
        s.append("\\draw[otGreenDark,line width=0.8pt,-{Stealth[length=2.2mm]}] (b" + str(k) + ".south) -- (z" + str(k) + ".north);")
    s.append("\\node[labs,text=otMuted] at " + _p(2 * dx - 0.42, 1.35) + " {$\\dots$};")
    s.append("\\node[labs,text=otMuted] at " + _p(2 * dx - 0.42, 0) + " {$\\dots$};")
    s.append("\\node[noteV,anchor=north] at " + _p(dx + 0.15, -1.45) + " {$u(e_{m+k}) = e_k$ et $u(e_k) = 0$ :\\\\$\\operatorname{Im} u = \\operatorname{Ker} u = \\operatorname{Vect}(e_1, \\dots, e_m)$};")
    return tikz("\n".join(s))


FIGURES["n12_chaines"] = _n12_chaines()
