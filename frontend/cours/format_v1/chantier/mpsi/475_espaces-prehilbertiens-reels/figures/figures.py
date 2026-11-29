# -*- coding: utf-8 -*-
"""Figures de la notion 475 « Espaces préhilbertiens réels » (MPSI / MP2I).

Style des livres OptiTAB (livre MPSI, chapitre 18) : objets en bleu marine,
éléments de réponse en vert (otGreenDark), mises en garde en orange.
Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Figures de l’espace : projection cavalière calculée en Python (classe Vue3D,
reprise du chapitre 469). Pour les projections orthogonales, la figure est
dessinée dans un repère orthonormé adapté (le plan sur lequel on projette est
« horizontal », le vecteur normal « vertical ») : c’est une rotation de
l’espace, qui conserve longueurs et angles.
Toutes les coordonnées sont calculées ici : verif_475.py importe ce fichier et
recontrôle les valeurs dessinées.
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
  vecN/.style={otNavy,line width=1pt,-{Stealth[length=2.3mm]}},
  vecV/.style={otGreenDark,line width=1.1pt,-{Stealth[length=2.4mm]}},
  vecO/.style={otOrange!85!black,line width=1.1pt,-{Stealth[length=2.4mm]}},
  vecI/.style={otInk,line width=1.1pt,-{Stealth[length=2.4mm]}},
  vecM/.style={otMuted,line width=0.9pt,-{Stealth[length=2.2mm]}},
  pointille/.style={otMuted,line width=0.6pt,dash pattern=on 2.2pt off 1.6pt},
  pointV/.style={otGreenDark,line width=0.9pt,dash pattern=on 3pt off 2pt},
  pointO/.style={otOrange!85!black,line width=0.9pt,dash pattern=on 3pt off 2pt},
  cache/.style={dash pattern=on 2pt off 1.8pt},
  noteF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otMuted,align=center},
  noteV/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otGreenDark,align=center},
  noteO/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otOrange!80!black,align=center},
  noteN/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otNavy,align=center},
  boite/.style={draw=otNavy,line width=0.7pt,rounded corners=2pt,fill=white,inner sep=3pt,minimum height=6mm,text=otNavy,font=\otMedium\fontsize{8.5}{10.5}\selectfont,align=center},
  boiteV/.style={draw=otGreenDark,line width=0.9pt,rounded corners=2pt,fill=otGreenSoft,inner sep=3pt,minimum height=6mm,text=otGreenDark,font=\otMedium\fontsize{8.5}{10.5}\selectfont,align=center},
  planN/.style={fill=otNavy!14,fill opacity=0.85},
  planNb/.style={draw=otNavy!80,line width=0.6pt},
  planV/.style={fill=otGreen!22,fill opacity=0.8},
  planVb/.style={draw=otGreenDark!85,line width=0.6pt},
  planG/.style={fill=otMuted!10,fill opacity=0.8},
  planGb/.style={draw=otMuted!80,line width=0.5pt,dash pattern=on 3pt off 2pt},
  remplV/.style={fill=otGreen!22},
  remplO/.style={fill=otOrange!22},
  remplN/.style={fill=otNavy!12},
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
# Vecteurs (calculs en flottants pour le dessin)
# =====================================================================
def add(*vs):
    return tuple(sum(c) for c in zip(*vs))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def mul(k, a):
    return tuple(k * x for x in a)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def norme(a):
    return math.sqrt(dot(a, a))


def unit(a):
    return mul(1.0 / norme(a), a)


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def proj(x, u):
    """Projeté orthogonal de x sur la droite Vect(u)."""
    return mul(dot(x, u) / dot(u, u), u)


# =====================================================================
# Géométrie de l’espace : projection cavalière et parties cachées (chapitre 469)
# =====================================================================
KX, KY = -0.5, -0.42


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
    """Accumule les commandes TikZ d’une figure de l’espace (z vertical)."""

    def __init__(self, s=1.0, kx=KX, ky=KY):
        self.s = s
        self.r1 = (kx, 1.0, 0.0)
        self.r2 = (ky, 0.0, 1.0)
        n = cross(self.r1, self.r2)
        self.vue = n if n[0] >= 0 else mul(-1.0, n)
        self.plans = []
        self.l = []

    def P(self, q):
        return (self.s * dot(self.r1, q), self.s * dot(self.r2, q))

    def pt(self, q):
        return _p(*self.P(q))

    def plan(self, c, a, b, ea, eb, remp="planN", bord="planNb", cache=True):
        coins = [add(c, mul(sa * ea, a), mul(sb * eb, b)) for sa, sb in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        poly = [self.P(q) for q in coins]
        if cache:
            self.plans.append((c, cross(a, b), poly))
        chemin = " -- ".join(_p(*p) for p in poly) + " -- cycle;"
        self.l.append("\\fill[" + remp + "] " + chemin)
        self.l.append("\\draw[" + bord + "] " + chemin)
        return coins

    def cache(self, q):
        for c, n, poly in self.plans:
            den = dot(n, self.vue)
            if abs(den) < 1e-12:
                continue
            t = -dot(n, sub(q, c)) / den
            if t > 1e-6 and _dans_polygone(self.P(q), poly):
                return True
        return False

    def morceaux(self, a, b, N=400):
        res = []
        prec = None
        debut = a
        for k in range(N + 1):
            t = k / N
            q = add(a, mul(t, sub(b, a)))
            h = self.cache(q)
            if prec is None:
                prec = h
            elif h != prec:
                res.append((debut, q, prec))
                debut, prec = q, h
        res.append((debut, b, prec))
        return [m for m in res if math.dist(self.P(m[0]), self.P(m[1])) > 1e-4]

    def segment(self, a, b, style, fleche=False):
        ms = self.morceaux(a, b)
        for i, (q0, q1, h) in enumerate(ms):
            st = style + (",cache" if h else "")
            if fleche and i == len(ms) - 1 and not h:
                st += ",-{Stealth[length=2.3mm]}"
            self.l.append("\\draw[" + st + "] " + self.pt(q0) + " -- " + self.pt(q1) + ";")

    def fleche(self, a, b, style):
        self.l.append("\\draw[" + style + "] " + self.pt(a) + " -- " + self.pt(b) + ";")

    def trait(self, pts, style):
        self.l.append("\\draw[" + style + "] " + " -- ".join(self.pt(q) for q in pts) + ";")

    def angle_droit(self, c, u, w, e=0.16, style="otMuted,line width=0.55pt"):
        """Petit carré d’angle droit en c, dans le plan des directions unitaires u et w."""
        u, w = unit(u), unit(w)
        self.trait([add(c, mul(e, u)), add(c, mul(e, u), mul(e, w)), add(c, mul(e, w))], style)

    def point(self, q, couleur="otInk", r=1.6):
        self.l.append("\\fill[" + couleur + "] " + self.pt(q) + " circle (" + _n(r) + "pt);")

    def texte(self, q, txt, style="lab", ancre="center", dx=0.0, dy=0.0):
        x, y = self.P(q)
        self.l.append("\\node[" + style + ",anchor=" + ancre + "] at " + _p(x + dx, y + dy) + " {" + txt + "};")

    def brut(self, s):
        self.l.append(s)

    def code(self):
        return tikz("\n".join(self.l))


class Repere:
    """Abscisse x ↦ (x − x0)·sx cm, ordonnée y ↦ y·sy cm."""

    def __init__(self, sx, sy, xmin, xmax, ymin, ymax):
        self.sx, self.sy = sx, sy
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax
        self.l = []

    def X(self, x):
        return x * self.sx

    def Y(self, y):
        return y * self.sy

    def P(self, x, y):
        return _p(self.X(x), self.Y(y))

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

    def gradx(self, valeurs, ancre="north", dy=-0.09):
        for x, t in valeurs:
            self.l.append("\\draw[otMuted,line width=0.5pt] " + self.P(x, 0) + " ++(0,-0.05) -- ++(0,0.1);")
            self.l.append("\\node[font=\\otRegular\\fontsize{8.5}{10}\\selectfont,text=otMuted,anchor=" + ancre + "] at "
                          + _p(self.X(x), dy) + " {" + t + "};")

    def grady(self, valeurs, ancre="east", dx=-0.1):
        for y, t in valeurs:
            self.l.append("\\draw[otMuted,line width=0.5pt] " + self.P(0, y) + " ++(-0.05,0) -- ++(0.1,0);")
            self.l.append("\\node[font=\\otRegular\\fontsize{8.5}{10}\\selectfont,text=otMuted,anchor=" + ancre + "] at "
                          + _p(dx, self.Y(y)) + " {" + t + "};")

    def courbe(self, f, a, b, style, n=160):
        pts = [(a + (b - a) * k / n) for k in range(n + 1)]
        self.l.append("\\draw[" + style + "] " + " -- ".join(self.P(x, f(x)) for x in pts) + ";")

    def param(self, fx, fy, a, b, style, n=200):
        ts = [(a + (b - a) * k / n) for k in range(n + 1)]
        self.l.append("\\draw[" + style + "] " + " -- ".join(self.P(fx(t), fy(t)) for t in ts) + ";")

    def aire_entre(self, f, g, a, b, style, n=120):
        xs = [(a + (b - a) * k / n) for k in range(n + 1)]
        haut = [self.P(x, f(x)) for x in xs]
        bas = [self.P(x, g(x)) for x in reversed(xs)]
        self.l.append("\\fill[" + style + "] " + " -- ".join(haut + bas) + " -- cycle;")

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


def angle_droit_2d(c, u, w, e=0.16, style="otMuted,line width=0.55pt"):
    u, w = unit(u), unit(w)
    a = add(c, mul(e, u))
    b = add(c, mul(e, u), mul(e, w))
    d = add(c, mul(e, w))
    return "\\draw[" + style + "] " + _p(*a) + " -- " + _p(*b) + " -- " + _p(*d) + ";"


FIGURES = {}

# =====================================================================
# COURS
# =====================================================================


# --- 1. carte du chapitre
def _carte():
    s = []
    etapes = [
        ("boite", "Produit scalaire : trois règles"),
        ("boite", "Norme, Cauchy-Schwarz, triangulaire"),
        ("boite", "Orthogonalité, Pythagore"),
        ("boiteV", "Gram-Schmidt : bases orthonormées"),
        ("boite", "Supplémentaire orthogonal, projection"),
        ("boiteV", "Distance : meilleure approximation"),
    ]
    y = 0.0
    for k, (st, txt) in enumerate(etapes):
        s.append("\\node[" + st + ",minimum width=5.4cm] (b" + str(k) + ") at " + _p(0, y) + " {" + txt + "};")
        y -= 0.95
    for k in range(len(etapes) - 1):
        s.append("\\draw[otMuted,line width=0.8pt,-{Stealth[length=2.2mm]}] (b" + str(k) + ".south) -- (b" + str(k + 1) + ".north);")
    s.append("\\node[noteV,anchor=north] at " + _p(0, y + 0.45) + " {en vert : les deux outils qui\\\\servent dans presque tous les exercices};")
    return tikz("\n".join(s))


FIGURES["c_carte"] = _carte()

# --- 2. le produit scalaire du plan : angle et ombre
ANG_U, ANG_V = (3.0, 1.0), (1.0, 2.0)
ANG_H = proj(ANG_V, ANG_U)          # (1,5 ; 0,5) : projeté de v sur la droite de u


def _angle():
    s = []
    sc = 1.0
    u, v, h = ANG_U, ANG_V, ANG_H
    s.append("\\begin{scope}[x=" + _n(sc) + "cm,y=" + _n(sc) + "cm]")
    s.append("\\draw[otMuted!55,line width=0.5pt] " + _p(-0.45, -0.15) + " -- " + _p(3.6, 1.2) + ";")
    s.append("\\draw[pointille] " + _p(*v) + " -- " + _p(*h) + ";")
    s.append(angle_droit_2d(h, sub((0, 0), h), sub(v, h), 0.15))
    s.append("\\draw[otGreenDark,line width=2.2pt,opacity=0.75] (0,0) -- " + _p(*h) + ";")
    s.append("\\draw[vecN] (0,0) -- " + _p(*u) + ";")
    s.append("\\draw[vecN] (0,0) -- " + _p(*v) + ";")
    th0, th1 = math.atan2(u[1], u[0]), math.atan2(v[1], v[0])
    s.append("\\draw[otOrange!85!black,line width=0.7pt] " + _p(0.55 * math.cos(th0), 0.55 * math.sin(th0))
             + " arc[start angle=" + _n(math.degrees(th0)) + ",end angle=" + _n(math.degrees(th1)) + ",radius=0.55cm];")
    tm = (th0 + th1) / 2
    s.append("\\node[labs,text=otOrange!80!black] at " + _p(0.78 * math.cos(tm), 0.78 * math.sin(tm)) + " {$\\theta$};")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\node[labs,text=otInk,anchor=north east] at (-0.05,-0.03) {$O$};")
    s.append("\\node[lab,text=otNavy,anchor=north west] at " + _p(u[0] - 0.1, u[1] - 0.08) + " {$\\vec{u}$};")
    s.append("\\node[lab,text=otNavy,anchor=south] at " + _p(v[0], v[1] + 0.04) + " {$\\vec{v}$};")
    s.append("\\node[labs,text=otGreenDark,anchor=north west] at " + _p(h[0] - 0.05, h[1] - 0.08) + " {$H$};")
    s.append("\\node[noteF,anchor=north] at (1.55,-0.45) {$\\vec{u} \\cdot \\vec{v} = \\|\\vec{u}\\| \\times OH = 5$ :\\\\$OH$ est l’ombre de $\\vec{v}$ sur la droite de $\\vec{u}$};")
    s.append("\\end{scope}")
    return tikz("\n".join(s))


FIGURES["c_angle"] = _angle()

# --- 3. parallélogramme : côtés et diagonales
PAR_X, PAR_Y = (2.3, 0.35), (0.75, 1.35)


def _parallelogramme():
    s = []
    x, y = PAR_X, PAR_Y
    xy = add(x, y)
    s.append("\\fill[otNavy!6] (0,0) -- " + _p(*x) + " -- " + _p(*xy) + " -- " + _p(*y) + " -- cycle;")
    s.append("\\draw[pointille] " + _p(*x) + " -- " + _p(*xy) + " -- " + _p(*y) + ";")
    s.append("\\draw[vecV] (0,0) -- " + _p(*xy) + ";")
    s.append("\\draw[vecO] " + _p(*y) + " -- " + _p(*x) + ";")
    s.append("\\draw[vecN] (0,0) -- " + _p(*x) + ";")
    s.append("\\draw[vecN] (0,0) -- " + _p(*y) + ";")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\node[labs,text=otInk,anchor=north east] at (-0.03,-0.03) {$O$};")
    s.append("\\node[lab,text=otNavy,anchor=north] at " + _p(x[0] * 0.55, x[1] * 0.55 - 0.08) + " {$x$};")
    s.append("\\node[lab,text=otNavy,anchor=east] at " + _p(y[0] * 0.5 - 0.08, y[1] * 0.5 + 0.05) + " {$y$};")
    s.append("\\node[lab,text=otGreenDark,anchor=south] at " + _p(xy[0] - 0.35, xy[1] + 0.06) + " {$x + y$};")
    s.append("\\node[lab,text=otOrange!80!black,anchor=west] at " + _p(x[0] + 0.18, x[1] - 0.02) + " {$x - y$};")
    s.append("\\node[noteF,anchor=north] at (1.5,-0.35) {somme des carrés des diagonales\\\\$=$ somme des carrés des quatre côtés};")
    return tikz("\n".join(s))


FIGURES["c_parallelogramme"] = _parallelogramme()

# --- 4. Cauchy-Schwarz : le vecteur le plus court de la droite x + ty
CS_X, CS_Y = (0.3, 1.6), (1.5, 0.5)
CS_T0 = -dot(CS_X, CS_Y) / dot(CS_Y, CS_Y)          # −0,5
CS_Z = add(CS_X, mul(CS_T0, CS_Y))                  # (−0,45 ; 1,35)


def _cs():
    s = []
    x, y, z = CS_X, CS_Y, CS_Z
    a, b = add(x, mul(-1.25, y)), add(x, mul(1.0, y))
    s.append("\\draw[otMuted!70,line width=0.7pt,dash pattern=on 3pt off 2pt] " + _p(*a) + " -- " + _p(*b) + ";")
    s.append(angle_droit_2d(z, sub((0, 0), z), y, 0.15))
    s.append("\\draw[vecV] (0,0) -- " + _p(*z) + ";")
    s.append("\\draw[vecN] (0,0) -- " + _p(*x) + ";")
    s.append("\\draw[vecN] (0,0) -- " + _p(*y) + ";")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\fill[otGreenDark] " + _p(*z) + " circle (1.6pt);")
    s.append("\\node[labs,text=otInk,anchor=north] at (0,-0.06) {$O$};")
    s.append("\\node[lab,text=otNavy,anchor=north west] at " + _p(y[0] - 0.05, y[1] - 0.05) + " {$y$};")
    s.append("\\node[lab,text=otNavy,anchor=south east] at " + _p(x[0] - 0.02, x[1] + 0.04) + " {$x$};")
    s.append("\\node[labs,text=otGreenDark,anchor=south east] at " + _p(z[0] - 0.08, z[1] + 0.02) + " {$x + t_0 y$};")
    s.append("\\node[labs,text=otMuted,anchor=west] at " + _p(b[0] + 0.05, b[1]) + " {$x + ty$};")
    s.append("\\node[noteF,anchor=north] at (0.55,-0.35) {$\\|x + ty\\|$ est minimale quand\\\\$x + ty$ est orthogonal à $y$};")
    return tikz("\n".join(s))


FIGURES["c_cs"] = _cs()


# --- 5. inégalité triangulaire : cas strict, cas d’égalité
def _triangulaire():
    s = []
    x, y = (1.6, 0.25), (0.55, 1.05)
    xy = add(x, y)
    s.append("\\draw[vecN] (0,0) -- " + _p(*x) + ";")
    s.append("\\draw[vecN] " + _p(*x) + " -- " + _p(*xy) + ";")
    s.append("\\draw[vecV] (0,0) -- " + _p(*xy) + ";")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\node[lab,text=otNavy,anchor=north] at " + _p(0.8, 0.08) + " {$x$};")
    s.append("\\node[lab,text=otNavy,anchor=west] at " + _p(x[0] + 0.3, x[1] + 0.5) + " {$y$};")
    s.append("\\node[lab,text=otGreenDark,anchor=south east] at " + _p(0.95, 0.75) + " {$x + y$};")
    s.append("\\node[noteF,anchor=north] at (1.05,-0.3) {cas général :\\\\$\\|x + y\\| < \\|x\\| + \\|y\\|$};")
    # cas d’égalité
    s.append("\\begin{scope}[shift={(3.35,0.25)}]")
    x2, y2 = (1.0, 0.35), (0.85, 0.2975)
    s.append("\\draw[otGreenDark,line width=2.4pt,opacity=0.35] (0,0) -- " + _p(*add(x2, y2)) + ";")
    s.append("\\draw[vecN] (0,0) -- " + _p(*x2) + ";")
    s.append("\\draw[vecN] " + _p(*x2) + " -- " + _p(*add(x2, y2)) + ";")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\node[lab,text=otNavy,anchor=south east] at " + _p(0.5, 0.2) + " {$x$};")
    s.append("\\node[lab,text=otNavy,anchor=south east] at " + _p(1.42, 0.52) + " {$y$};")
    s.append("\\node[noteV,anchor=north] at (0.9,-0.55) {égalité : $y = \\lambda x$\\\\avec $\\lambda \\ge 0$};")
    s.append("\\end{scope}")
    return tikz("\n".join(s))


FIGURES["c_triangulaire"] = _triangulaire()


# --- 6. cos et sin sont orthogonales sur [0, 2π]
def _cos_sin():
    r = Repere(0.86, 1.5, 0, 2 * math.pi, -0.75, 0.85)
    f = lambda t: math.cos(t) * math.sin(t)
    r.grille([], [-0.5, 0.5])
    for k in range(4):
        a, b = k * math.pi / 2, (k + 1) * math.pi / 2
        st = "remplV" if k % 2 == 0 else "remplO"
        r.aire_entre(f, lambda t: 0.0, a, b, st)
    r.axes("$t$", "")
    r.courbe(f, 0, 2 * math.pi, "otNavy,line width=1.2pt")
    r.gradx([(math.pi / 2, "$\\frac{\\pi}{2}$"), (math.pi, "$\\pi$"), (3 * math.pi / 2, "$\\frac{3\\pi}{2}$"), (2 * math.pi, "$2\\pi$")],
            ancre="north", dy=-0.62)
    r.grady([(0.5, "$\\frac{1}{2}$"), (-0.5, "$-\\frac{1}{2}$")])
    r.texte(math.pi / 4, 0.22, "$+$", "labs,text=otGreenDark")
    r.texte(3 * math.pi / 4, -0.22, "$-$", "labs,text=otOrange!80!black")
    r.texte(5 * math.pi / 4, 0.22, "$+$", "labs,text=otGreenDark")
    r.texte(7 * math.pi / 4, -0.22, "$-$", "labs,text=otOrange!80!black")
    r.texte(1.25, 0.66, "$\\cos(t)\\sin(t)$", "labs,text=otNavy", "south")
    r.brut("\\node[noteF,anchor=north] at " + _p(r.X(math.pi), -1.55) + " {les aires au-dessus et au-dessous\\\\de l’axe se compensent :\\\\$\\int_0^{2\\pi} \\cos(t)\\sin(t)\\,\\mathrm{d}t = 0$};")
    return r.code()


FIGURES["c_cos_sin"] = _cos_sin()


# --- 7. une droite D et le plan P = D⊥ (dessinés dans un repère adapté)
def _droite_plan():
    v = Vue3D(1.0)
    e1, e2, ez = (1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)
    v.plan((0, 0, 0), e1, e2, 1.7, 1.4)
    v.segment(mul(-0.8, ez), mul(1.5, ez), "otGreenDark,line width=1.1pt")
    v.fleche((0, 0, 0), mul(0.9, ez), "otGreenDark,line width=1.5pt,-{Stealth[length=2.6mm]}")
    w = (-0.5, 1.0, 0.0)
    v.fleche((0, 0, 0), w, "vecN")
    v.angle_droit((0, 0, 0), ez, w, 0.17)
    v.point((0, 0, 0))
    v.texte((0, 0, 0), "$O$", "labs,text=otInk", "north east", -0.05, -0.03)
    v.texte(mul(0.9, ez), "$u$", "lab,text=otGreenDark", "east", -0.08, 0.0)
    v.texte(mul(1.5, ez), "$D = \\operatorname{Vect}(u)$", "labs,text=otGreenDark", "west", 0.06, -0.05)
    v.texte(w, "$w$", "lab,text=otNavy", "south", 0.0, 0.05)
    v.texte((1.0, -0.65, 0.0), "$P = D^\\perp$", "labs,text=otNavy", "center")
    v.brut("\\node[noteF,anchor=north] at " + _p(0.0, -0.95) + " {$u = (1, 2, 3)$ est orthogonal à tout vecteur $w$\\\\du plan $P : x + 2y + 3z = 0$};")
    return v.code()


FIGURES["c_droite_plan"] = _droite_plan()


# --- 8. Pythagore pour trois vecteurs : la diagonale d’un pavé
PY_A, PY_B, PY_C = 1.5, 1.1, 0.9


def _pythagore():
    # x1 vers la droite, x2 en profondeur (vers le haut à droite), x3 vers le haut :
    # la diagonale du pavé aboutit au coin le plus éloigné, en haut à droite.
    v = Vue3D(1.15, kx=0.5, ky=0.36)
    x1, x2, x3 = (0, PY_A, 0), (PY_B, 0, 0), (0, 0, PY_C)
    s12 = add(x1, x2)
    som = add(x1, x2, x3)
    for a, b in ((x1, s12), (x3, add(x1, x3)), (add(x1, x3), som), (add(x2, x3), som),
                 (x1, add(x1, x3)), (s12, som), (x3, add(x2, x3))):
        v.trait([a, b], "otMuted!70,line width=0.5pt")
    for a, b in ((x2, s12), (x2, add(x2, x3))):            # arêtes cachées
        v.trait([a, b], "otMuted!70,line width=0.5pt,cache")
    v.trait([(0, 0, 0), s12], "pointille")
    v.angle_droit(s12, sub((0, 0, 0), s12), x3, 0.14)
    v.fleche((0, 0, 0), x1, "vecN")
    v.fleche((0, 0, 0), x2, "vecN")
    v.fleche((0, 0, 0), x3, "vecN")
    v.fleche((0, 0, 0), som, "vecV")
    v.point((0, 0, 0))
    v.texte(x1, "$x_1$", "lab,text=otNavy", "north", 0.0, -0.05)
    v.texte(x2, "$x_2$", "lab,text=otNavy", "east", -0.06, 0.02)
    v.texte(x3, "$x_3$", "lab,text=otNavy", "east", -0.06, 0.0)
    v.texte(som, "$x_1 + x_2 + x_3$", "labs,text=otGreenDark", "south west", 0.02, 0.04)
    v.brut("\\node[noteF,anchor=north] at " + _p(1.15, -0.4) + " {vecteurs deux à deux orthogonaux :\\\\$\\|x_1 + x_2 + x_3\\|^2 = \\|x_1\\|^2 + \\|x_2\\|^2 + \\|x_3\\|^2$};")
    return v.code()


FIGURES["c_pythagore"] = _pythagore()

# --- 9. Gram-Schmidt dans le plan
GS_V1, GS_V2 = (2.4, 0.0), (1.3, 1.5)


def _gs_plan():
    s = []
    v1, v2 = GS_V1, GS_V2
    e1 = unit(v1)
    h = proj(v2, v1)                  # ombre de v2 sur la droite de v1
    e2 = unit(sub(v2, h))
    s.append("\\draw[otMuted!55,line width=0.5pt] (-0.4,0) -- (3.0,0);")
    s.append(angle_droit_2d(h, (1, 0), sub(v2, h), 0.15))
    s.append("\\draw[vecM] (0,0) -- " + _p(*v1) + ";")
    s.append("\\draw[otNavy,line width=1.6pt,-{Stealth[length=2.6mm]}] (0,0) -- " + _p(*e1) + ";")
    s.append("\\draw[vecV] " + _p(*h) + " -- " + _p(*v2) + ";")
    s.append("\\draw[vecN] (0,0) -- " + _p(*v2) + ";")
    s.append("\\draw[otGreenDark,line width=1.6pt,-{Stealth[length=2.6mm]}] (0,0) -- " + _p(*e2) + ";")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\fill[otNavy] " + _p(*h) + " circle (1.5pt);")
    s.append("\\node[labs,text=otInk,anchor=north east] at (-0.03,-0.04) {$O$};")
    s.append("\\node[lab,text=otMuted,anchor=south] at " + _p(v1[0] - 0.1, 0.06) + " {$v_1$};")
    s.append("\\node[lab,text=otNavy,anchor=south] at " + _p(0.62, 0.04) + " {$e_1$};")
    s.append("\\node[lab,text=otNavy,anchor=south] at " + _p(v2[0], v2[1] + 0.04) + " {$v_2$};")
    s.append("\\node[lab,text=otGreenDark,anchor=west] at " + _p(h[0] + 0.06, h[1] + 0.75) + " {$w_2$};")
    s.append("\\node[lab,text=otGreenDark,anchor=east] at " + _p(-0.06, 0.55) + " {$e_2$};")
    s.append("\\node[labs,text=otNavy,anchor=north] at " + _p(h[0] + 0.15, -0.08) + " {$\\langle v_2, e_1 \\rangle e_1$};")
    s.append("\\node[noteF,anchor=north] at (1.2,-0.6) {$w_2 = v_2 - \\langle v_2, e_1 \\rangle e_1$ est orthogonal à $e_1$ ;\\\\on le normalise : $e_2 = w_2 / \\|w_2\\|$};")
    return tikz("\n".join(s))


FIGURES["c_gs_plan"] = _gs_plan()

# --- 10. Gram-Schmidt dans l’espace : troisième étape
GS3_V3 = (0.3, 0.6, 1.3)


def _gs_espace():
    v = Vue3D(1.25)
    e1, e2, e3 = (1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)
    v3 = GS3_V3
    p = (v3[0], v3[1], 0.0)
    v.plan((0, 0, 0), e1, e2, 1.5, 1.5)
    v.trait([p, v3], "otGreenDark,line width=1.1pt,-{Stealth[length=2.4mm]}")
    v.angle_droit(p, sub((0, 0, 0), p), e3, 0.15)
    v.fleche((0, 0, 0), e1, "otNavy,line width=1.4pt,-{Stealth[length=2.5mm]}")
    v.fleche((0, 0, 0), e2, "otNavy,line width=1.4pt,-{Stealth[length=2.5mm]}")
    v.fleche((0, 0, 0), p, "vecM")
    v.fleche((0, 0, 0), v3, "vecN")
    v.fleche((0, 0, 0), e3, "otGreenDark,line width=1.4pt,-{Stealth[length=2.5mm]}")
    v.point((0, 0, 0))
    v.point(p, "otMuted", 1.5)
    v.texte(e1, "$e_1$", "lab,text=otNavy", "east", -0.06, 0.0)
    v.texte(e2, "$e_2$", "lab,text=otNavy", "south", 0.0, 0.05)
    v.texte(e3, "$e_3$", "lab,text=otGreenDark", "east", -0.07, -0.08)
    v.texte(v3, "$v_3$", "lab,text=otNavy", "south", 0.0, 0.05)
    v.texte(add(p, mul(0.85, e3)), "$w_3$", "lab,text=otGreenDark", "west", 0.08, 0.0)
    v.brut("\\node[noteF,anchor=north] at " + _p(0.1, -1.05) + " {on retire de $v_3$ son ombre (en gris)\\\\sur le plan $\\operatorname{Vect}(e_1, e_2)$ :\\\\il reste $w_3$, que l’on normalise};")
    return v.code()


FIGURES["c_gs_espace"] = _gs_espace()

# --- 11. coordonnées dans une base orthonormée du plan
BON_T = math.radians(28)
BON_E1 = (math.cos(BON_T), math.sin(BON_T))
BON_E2 = (-math.sin(BON_T), math.cos(BON_T))
BON_C = (2.0, 1.1)                     # x = 2 e1 + 1,1 e2
BON_X = add(mul(BON_C[0], BON_E1), mul(BON_C[1], BON_E2))


def _bon():
    s = []
    e1, e2, x = BON_E1, BON_E2, BON_X
    a1, a2 = mul(BON_C[0], e1), mul(BON_C[1], e2)
    s.append("\\draw[otMuted!55,line width=0.5pt] " + _p(*mul(-0.35, e1)) + " -- " + _p(*mul(2.75, e1)) + ";")
    s.append("\\draw[otMuted!55,line width=0.5pt] " + _p(*mul(-0.35, e2)) + " -- " + _p(*mul(1.35, e2)) + ";")
    s.append("\\draw[pointille] " + _p(*x) + " -- " + _p(*a1) + ";")
    s.append("\\draw[pointille] " + _p(*x) + " -- " + _p(*a2) + ";")
    s.append(angle_droit_2d(a1, mul(-1, e1), e2, 0.13))
    s.append(angle_droit_2d(a2, mul(-1, e2), e1, 0.13))
    s.append("\\draw[otGreenDark,line width=2.4pt,opacity=0.55] (0,0) -- " + _p(*a1) + ";")
    s.append("\\draw[otGreenDark,line width=2.4pt,opacity=0.55] (0,0) -- " + _p(*a2) + ";")
    s.append("\\draw[otNavy,line width=1.4pt,-{Stealth[length=2.5mm]}] (0,0) -- " + _p(*e1) + ";")
    s.append("\\draw[otNavy,line width=1.4pt,-{Stealth[length=2.5mm]}] (0,0) -- " + _p(*e2) + ";")
    s.append("\\draw[vecI] (0,0) -- " + _p(*x) + ";")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\node[labs,text=otInk,anchor=north] at (0.05,-0.08) {$O$};")
    s.append("\\node[lab,text=otNavy,anchor=north west] at " + _p(e1[0] * 0.6 + 0.02, e1[1] * 0.6 - 0.04) + " {$e_1$};")
    s.append("\\node[lab,text=otNavy,anchor=east] at " + _p(e2[0] * 0.6 - 0.04, e2[1] * 0.6) + " {$e_2$};")
    s.append("\\node[lab,text=otInk,anchor=south west] at " + _p(x[0] + 0.02, x[1] + 0.02) + " {$x$};")
    s.append("\\node[labs,text=otGreenDark,anchor=north west] at " + _p(a1[0] + 0.05, a1[1] - 0.05) + " {$\\langle x, e_1 \\rangle e_1$};")
    s.append("\\node[labs,text=otGreenDark,anchor=east] at " + _p(a2[0] - 0.13, a2[1]) + " {$\\langle x, e_2 \\rangle e_2$};")
    s.append("\\node[noteF,anchor=north] at (0.8,-0.4) {en base orthonormée, les coordonnées\\\\sont des projections orthogonales};")
    return tikz("\n".join(s))


FIGURES["c_bon"] = _bon()


# --- 12. un plan, plusieurs supplémentaires, un seul orthogonal
def _supplementaires():
    v = Vue3D(1.15)
    e1, e2, ez = (1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)
    g = (-0.25, 0.8, 1.0)
    g2 = (0.65, -0.55, 1.0)
    v.plan((0, 0, 0), e1, e2, 1.5, 1.5)
    v.segment(mul(-0.7, ez), mul(1.45, ez), "otGreenDark,line width=1.4pt")
    v.segment(mul(-0.55, g), mul(1.15, g), "otOrange!85!black,line width=0.9pt,dash pattern=on 3pt off 2pt")
    v.segment(mul(-0.55, g2), mul(1.1, g2), "otOrange!85!black,line width=0.9pt,dash pattern=on 3pt off 2pt")
    v.angle_droit((0, 0, 0), ez, (0.0, 1.0, 0.0), 0.16)
    v.point((0, 0, 0))
    v.texte(mul(1.45, ez), "$F^\\perp$", "lab,text=otGreenDark", "south", 0.0, 0.03)
    v.texte(mul(1.15, g), "$G$", "lab,text=otOrange!80!black", "west", 0.05, 0.0)
    v.texte(mul(1.1, g2), "$G'$", "lab,text=otOrange!80!black", "east", -0.05, 0.0)
    v.texte((0.9, -0.95, 0.0), "$F$", "lab,text=otNavy", "center")
    v.brut("\\node[noteF,anchor=north] at " + _p(0.0, -1.05) + " {$G$ et $G'$ sont des supplémentaires de $F$ ;\\\\un seul est orthogonal à $F$ : $F^\\perp$};")
    return v.code()


FIGURES["c_supplementaires"] = _supplementaires()

# --- 13. projection orthogonale sur une droite du plan
PD_U = (math.cos(math.radians(20)), math.sin(math.radians(20)))
PD_X = (1.5, 1.75)


def _proj_droite():
    s = []
    u, x = PD_U, PD_X
    p = proj(x, u)
    s.append("\\draw[otNavy,line width=1.2pt] " + _p(*mul(-0.6, u)) + " -- " + _p(*mul(3.2, u)) + ";")
    s.append("\\draw[pointV] " + _p(*x) + " -- " + _p(*p) + ";")
    s.append(angle_droit_2d(p, mul(-1, u), sub(x, p), 0.15))
    s.append("\\draw[otNavy,line width=1.5pt,-{Stealth[length=2.5mm]}] (0,0) -- " + _p(*u) + ";")
    s.append("\\draw[vecI] (0,0) -- " + _p(*x) + ";")
    s.append("\\draw[vecV] (0,0) -- " + _p(*p) + ";")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\node[labs,text=otInk,anchor=north] at (0.0,-0.07) {$O$};")
    s.append("\\node[lab,text=otNavy,anchor=north] at " + _p(u[0] * 0.55 + 0.05, u[1] * 0.55 - 0.06) + " {$u$};")
    s.append("\\node[lab,text=otInk,anchor=south] at " + _p(x[0], x[1] + 0.04) + " {$x$};")
    s.append("\\node[labs,text=otGreenDark,anchor=north west] at " + _p(p[0] + 0.02, p[1] - 0.06) + " {$p_D(x)$};")
    s.append("\\node[lab,text=otNavy,anchor=south] at " + _p(*add(mul(3.05, u), (0, 0.06))) + " {$D$};")
    s.append("\\node[noteF,anchor=north] at (1.3,-0.55) {$p_D(x) = \\dfrac{\\langle x, u \\rangle}{\\|u\\|^2}\\,u$ et $x - p_D(x) \\perp u$};")
    return tikz("\n".join(s))


FIGURES["c_proj_droite"] = _proj_droite()

# --- 14. projeté orthogonal et projeté oblique de (6, 0, 0) sur le plan x + 2y + 3z = 0
PE_X = (6.0, 0.0, 0.0)
PE_U = (1.0, 2.0, 3.0)
PE_P = sub(PE_X, proj(PE_X, PE_U))           # (39/7, −6/7, −9/7)
PE_Q = (5.0, -1.0, -1.0)                     # projeté oblique (parallèlement à (1, 1, 1))


def _repere_adapte(normale, direction):
    """Base orthonormée (h1, h2, n) : n unitaire normal, h1 selon la composante de direction orthogonale à n."""
    nn = unit(normale)
    h1 = unit(sub(direction, mul(dot(direction, nn), nn)))
    h2 = cross(nn, h1)
    return h1, h2, nn


def _coords(q, base, origine):
    d = sub(q, origine)
    return tuple(dot(d, b) for b in base)


def _proj_exemple():
    h1, h2, nn_ = _repere_adapte(PE_U, sub(PE_Q, PE_P))
    base = (h2, h1, nn_)                   # h1 dessiné vers la droite, h2 en profondeur, n vertical
    x = _coords(PE_X, base, PE_P)          # (0, 0, 6/√14)
    p = (0.0, 0.0, 0.0)
    q = _coords(PE_Q, base, PE_P)          # (0, √21/7, 0)
    v = Vue3D(1.5, kx=-0.45, ky=-0.38)
    e1, e2 = (1.0, 0.0, 0.0), (0.0, 1.0, 0.0)
    v.plan((0.0, 0.5, 0.0), e2, e1, 1.4, 0.8)
    v.trait([x, p], "otGreenDark,line width=1.1pt")
    v.trait([x, q], "otOrange!85!black,line width=1.0pt,dash pattern=on 3pt off 2pt")
    v.trait([p, q], "otMuted,line width=0.6pt")
    v.angle_droit(p, (0, 0, 1), (0, -1, 0), 0.12)
    v.point(x, "otInk", 1.8)
    v.point(p, "otGreenDark", 1.8)
    v.point(q, "otOrange!85!black", 1.8)
    v.texte(x, "$x = (6, 0, 0)$", "labs,text=otInk", "south", 0.0, 0.06)
    v.texte(p, "$p_P(x)$", "labs,text=otGreenDark", "north east", -0.05, -0.05)
    v.texte(q, "$(5, -1, -1)$", "labs,text=otOrange!80!black", "north west", 0.05, -0.05)
    v.texte(mul(0.5, x), "$\\approx 1{,}60$", "labs,text=otGreenDark", "east", -0.08, 0.0)
    v.texte(add(mul(0.5, x), mul(0.5, q)), "$\\approx 1{,}73$", "labs,text=otOrange!80!black", "west", 0.1, 0.0)
    v.texte((-0.5, 1.4, 0.0), "$P$", "lab,text=otNavy", "center")
    v.brut("\\node[noteF,anchor=north] at " + _p(0.45, -0.8) + " {le projeté orthogonal (en vert) est plus\\\\proche de $x$ que le projeté oblique\\\\du chapitre 12 (en orange)};")
    return v.code()


FIGURES["c_proj_exemple"] = _proj_exemple()

# --- 15. la distance à un sous-espace : le triangle rectangle
DI_X = (0.0, 0.0, 1.45)
DI_Y = (0.5, 1.2, 0.0)


def _distance():
    v = Vue3D(1.2)
    e1, e2 = (1.0, 0.0, 0.0), (0.0, 1.0, 0.0)
    x = DI_X
    p = (x[0], x[1], 0.0)
    y = DI_Y
    v.plan((0.0, 0.2, 0.0), e1, e2, 1.1, 1.55)
    v.trait([x, y], "otMuted,line width=0.8pt")
    v.trait([p, y], "otNavy,line width=0.9pt")
    v.trait([x, p], "otGreenDark,line width=1.3pt")
    v.angle_droit(p, (0, 0, 1), sub(y, p), 0.14)
    v.point(x, "otInk", 1.8)
    v.point(p, "otGreenDark", 1.8)
    v.point(y, "otNavy", 1.8)
    v.texte(x, "$x$", "lab,text=otInk", "south", 0.0, 0.05)
    v.texte(p, "$p_F(x)$", "labs,text=otGreenDark", "north east", -0.05, -0.04)
    v.texte(y, "$y$", "lab,text=otNavy", "west", 0.08, 0.0)
    v.texte((0.0, 0.0, 0.95), "$d(x, F)$", "labs,text=otGreenDark", "east", -0.08, 0.0)
    v.texte((0.7, -0.7, 0.0), "$F$", "lab,text=otNavy", "center")
    v.brut("\\node[noteF,anchor=north] at " + _p(0.3, -0.85) + " {pour tout $y \\in F$, le triangle est rectangle\\\\en $p_F(x)$ : $\\|x - y\\| \\ge \\|x - p_F(x)\\|$};")
    return v.code()


FIGURES["c_distance"] = _distance()

# --- 16. distance à un hyperplan H = u⊥ (dans le plan, H est une droite)
HY_U = (math.cos(math.radians(100)), math.sin(math.radians(100)))     # vecteur normal unitaire
HY_X = (1.8, 1.4)


def _hyperplan():
    s = []
    u, x = HY_U, HY_X
    hdir = (u[1], -u[0])
    c = proj(x, u)                       # composante de x le long de u
    p = sub(x, c)                        # p_H(x)
    s.append("\\draw[otNavy,line width=1.2pt] " + _p(*mul(-1.2, hdir)) + " -- " + _p(*mul(2.6, hdir)) + ";")
    s.append("\\draw[pointille] " + _p(*x) + " -- " + _p(*c) + ";")
    s.append("\\draw[otGreenDark,line width=1.3pt] " + _p(*x) + " -- " + _p(*p) + ";")
    s.append(angle_droit_2d(p, mul(-1, hdir), u, 0.15))
    s.append(angle_droit_2d((0, 0), hdir, u, 0.15))
    s.append("\\draw[otMuted!60,line width=0.5pt] (0,0) -- " + _p(*mul(1.75, u)) + ";")
    s.append("\\draw[otNavy,line width=1.5pt,-{Stealth[length=2.5mm]}] (0,0) -- " + _p(*u) + ";")
    s.append("\\draw[vecI] (0,0) -- " + _p(*x) + ";")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\fill[otGreenDark] " + _p(*p) + " circle (1.6pt);")
    s.append("\\node[labs,text=otInk,anchor=north] at (0.0,-0.1) {$O$};")
    s.append("\\node[lab,text=otNavy,anchor=east] at " + _p(u[0] * 0.65 - 0.06, u[1] * 0.65) + " {$u$};")
    s.append("\\node[lab,text=otInk,anchor=south west] at " + _p(x[0] + 0.02, x[1] + 0.02) + " {$x$};")
    s.append("\\node[labs,text=otGreenDark,anchor=north] at " + _p(p[0] + 0.05, p[1] - 0.14) + " {$p_H(x)$};")
    s.append("\\node[lab,text=otNavy,anchor=north] at " + _p(*add(mul(-1.1, hdir), (0.0, -0.1))) + " {$H = u^\\perp$};")
    s.append("\\node[labs,text=otGreenDark,anchor=west] at " + _p(*add(mul(0.5, add(x, p)), (0.1, 0.0))) + " {$d(x, H)$};")
    s.append("\\node[noteF,anchor=north] at (0.75,-0.7) {$d(x, H) = \\dfrac{|\\langle x, u \\rangle|}{\\|u\\|}$ : la longueur de\\\\la composante de $x$ le long de $u$};")
    return tikz("\n".join(s))


FIGURES["c_hyperplan"] = _hyperplan()


# --- 17. la constante la plus proche de t² sur [0, 1] : la valeur moyenne 1/3
def _moyenne():
    r = Repere(3.95, 2.6, 0, 1.08, -0.08, 1.12)
    f = lambda t: t * t
    c = 1.0 / 3.0
    r.grille([0.25, 0.5, 0.75, 1.0], [0.25, 0.5, 0.75, 1.0])
    r.aire_entre(f, lambda t: c, 0, 1, "remplV")
    r.axes("$t$", "")
    r.seg((0, c), (1.0, c), "otGreenDark,line width=1.2pt")
    r.courbe(f, 0, 1.0, "otNavy,line width=1.3pt")
    r.gradx([(1.0, "$1$")])
    r.grady([(c, "$\\frac{1}{3}$"), (1.0, "$1$")])
    r.texte(0.92, 0.85, "$t^2$", "labs,text=otNavy", "east")
    r.texte(0.18, c + 0.03, "$c = \\frac{1}{3}$", "labs,text=otGreenDark", "south")
    r.brut("\\node[noteF,anchor=north] at " + _p(r.X(0.5), -0.5) + " {$c = \\frac{1}{3}$, valeur moyenne de $t^2$,\\\\rend minimale l’intégrale du carré\\\\de l’écart (zone verte)};")
    return r.code()


FIGURES["c_moyenne"] = _moyenne()

# --- 18. la droite des moindres carrés (données d’illustration)
MC_X = [0.5, 1.0, 1.6, 2.2, 2.8, 3.4, 4.0]
MC_Y = [1.15, 1.05, 1.85, 1.75, 2.55, 2.35, 3.1]


def regression(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    a = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return a, my - a * mx


MC_A, MC_B = regression(MC_X, MC_Y)


def _moindres_carres():
    r = Repere(1.22, 1.0, 0, 4.5, 0, 3.6)
    r.grille([1, 2, 3, 4], [1, 2, 3])
    r.axes("$x$", "$y$")
    a, b = MC_A, MC_B
    for x, y in zip(MC_X, MC_Y):
        r.seg((x, y), (x, a * x + b), "pointV")
    r.seg((0.15, a * 0.15 + b), (4.35, a * 4.35 + b), "otGreenDark,line width=1.3pt")
    for x, y in zip(MC_X, MC_Y):
        r.brut("\\node[geoPoint] at " + r.P(x, y) + " {};")
    r.gradx([(1, "$1$"), (2, "$2$"), (3, "$3$"), (4, "$4$")])
    r.grady([(1, "$1$"), (2, "$2$"), (3, "$3$")])
    r.texte(4.35, a * 4.35 + b + 0.12, "$y = ax + b$", "labs,text=otGreenDark", "south east")
    r.brut("\\node[noteF,anchor=north] at " + _p(r.X(2.25), -0.4) + " {la droite des moindres carrés rend\\\\minimale la somme des carrés\\\\des écarts verticaux};")
    return r.code()


FIGURES["c_moindres_carres"] = _moindres_carres()

# =====================================================================
# EXERCICES
# =====================================================================


# --- nouveau-1 : ellipse φ(x, x) = 1 et hyperboles ψ(x, x) = ±1
def ell1(t):
    """Paramétrage de φ(x, x) = 1 : x1 = cos t, x1 + x2 = sin t."""
    return (math.cos(t), math.sin(t) - math.cos(t))


def _n1_niveaux():
    s = []
    sc = 0.7
    # panneau 1 : ellipse
    r = Repere(sc, sc, -1.75, 1.75, -1.75, 1.75)
    r.axes("$x_1$", "$x_2$")
    r.param(lambda t: ell1(t)[0], lambda t: ell1(t)[1], 0, 2 * math.pi, "otNavy,line width=1.3pt")
    r.brut("\\node[noteN,anchor=north] at " + _p(0, -1.4) + " {$\\varphi(x, x) = 1$ :\\\\une ellipse};")
    s.append("\\begin{scope}")
    s += r.l
    s.append("\\end{scope}")
    # panneau 2 : hyperbole ψ(x, x) = 3u² − v² = 1, avec u = (x1 + x2)/√2, v = (x1 − x2)/√2
    r2 = Repere(sc, sc, -1.75, 1.75, -1.75, 1.75)
    r2.axes("$x_1$", "$x_2$")
    k = 1 / math.sqrt(2)
    smax = 1.32
    for sg in (1, -1):
        # u = ±cosh(s)/√3, v = sinh(s)
        r2.param(lambda t, sg=sg: k * (sg * math.cosh(t) / math.sqrt(3) + math.sinh(t)),
                 lambda t, sg=sg: k * (sg * math.cosh(t) / math.sqrt(3) - math.sinh(t)), -smax, smax,
                 "otOrange!85!black,line width=1.2pt")
    r2.brut("\\node[geoPoint,fill=otOrange!85!black] at " + r2.P(1, -1) + " {};")
    r2.texte(1.0, -1.0, "$\\psi = -2$", "labs,text=otOrange!80!black", "north west")
    r2.brut("\\node[noteO,anchor=north] at " + _p(0, -1.4) + " {$\\psi(x, x) = 1$ :\\\\une hyperbole ;\\\\$\\psi$ vaut $-2$ en $(1, -1)$};")
    s.append("\\begin{scope}[shift={(3.05,0)}]")
    s += r2.l
    s.append("\\end{scope}")
    return tikz("\n".join(s))


FIGURES["n1_niveaux"] = _n1_niveaux()


def _n1_base():
    r = Repere(1.05, 1.05, -1.6, 1.7, -1.6, 1.6)
    r.axes("$x_1$", "$x_2$")
    r.param(lambda t: ell1(t)[0], lambda t: ell1(t)[1], 0, 2 * math.pi, "otNavy,line width=1.2pt")
    r.brut("\\draw[vecM] " + r.P(0, 0) + " -- " + r.P(1, 0) + ";")
    r.brut("\\draw[vecV] " + r.P(0, 0) + " -- " + r.P(0, 1) + ";")
    r.brut("\\draw[vecV] " + r.P(0, 0) + " -- " + r.P(1, -1) + ";")
    r.texte(1.0, 0.0, "$e_1$", "lab,text=otMuted", "south west")
    r.texte(0.08, 1.08, "$f_2 = e_2$", "labs,text=otGreenDark", "south west")
    r.texte(1.0, -1.0, "$f_1$", "lab,text=otGreenDark", "north west")
    r.brut("\\node[noteF,anchor=north] at " + _p(0, -1.75) + " {$f_1$ et $f_2$ sont sur l’ellipse $N(x) = 1$ ;\\\\$e_1$ est à l’extérieur : $N(e_1) = \\sqrt{2}$};")
    return r.code()


FIGURES["n1_base"] = _n1_base()


def L0(t):
    return (t - 1) * (t - 2) / 2


def L1(t):
    return -t * (t - 2)


def L2(t):
    return t * (t - 1) / 2


def _n1_lagrange():
    r = Repere(1.95, 1.25, -0.35, 2.55, -0.55, 1.45)
    r.grille([1, 2], [1])
    r.axes("$t$", "")
    r.courbe(L0, -0.25, 2.25, "otNavy,line width=1.2pt")
    r.courbe(L1, -0.25, 2.25, "otGreenDark,line width=1.2pt")
    r.courbe(L2, -0.25, 2.25, "otOrange!85!black,line width=1.2pt")
    for i, c in enumerate(("otNavy", "otGreenDark", "otOrange!85!black")):
        r.brut("\\node[geoPoint,fill=" + c + "] at " + r.P(i, 1) + " {};")
    r.gradx([(1, "$1$"), (2, "$2$")], dy=-0.6)
    r.grady([(1, "$1$")])
    r.texte(2.28, L0(2.25) + 0.02, "$L_0$", "labs,text=otNavy", "south west")
    r.texte(1.0, 1.08, "$L_1$", "labs,text=otGreenDark", "south")
    r.texte(2.28, L2(2.25), "$L_2$", "labs,text=otOrange!80!black", "west")
    r.brut("\\node[noteF,anchor=north] at " + _p(r.X(1.0), -1.15) + " {$L_i$ vaut $1$ en $i$ et $0$ aux deux\\\\autres points : $\\langle L_i, L_j \\rangle = \\delta_{i,j}$};")
    return r.code()


FIGURES["n1_lagrange"] = _n1_lagrange()

# --- nouveau-2 : P : 2x + 3y + 6z = 0, D = Vect(n), a = (8, 5, 3), dessinés dans la base (b/7, c/7, n/7)
N2_N, N2_B, N2_C = (2.0, 3.0, 6.0), (6.0, 2.0, -3.0), (3.0, -6.0, 2.0)
N2_A = (8.0, 5.0, 3.0)
N2_BASE = (unit(N2_C), unit(N2_B), unit(N2_N))      # c/7 en profondeur, b/7 vers la droite, n/7 vertical
N2_ACO = _coords(N2_A, N2_BASE, (0.0, 0.0, 0.0))      # (0, 7, 7)
N2_SC = 1.0 / 7.0                                     # 7 unités → 1


def _n2(corrige):
    v = Vue3D(1.5)
    e1, e2, ez = (1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)
    a = mul(N2_SC, N2_ACO)                   # (0, 1, 1)
    pD = (0.0, 0.0, a[2])
    pP = (a[0], a[1], 0.0)
    v.plan((0.0, 0.4, 0.0), e2, e1, 1.25, 1.0)
    v.segment(mul(-0.6, ez), mul(1.6, ez), "otNavy,line width=1.1pt")
    if corrige:
        v.trait([a, pD], "pointV")
        v.trait([a, pP], "pointV")
        v.angle_droit(pP, ez, sub((0, 0, 0), pP), 0.11)
        v.angle_droit(pD, sub((0, 0, 0), pD), sub(a, pD), 0.11)
        v.fleche((0, 0, 0), pP, "vecV")
        v.fleche((0, 0, 0), pD, "otGreenDark,line width=1.5pt,-{Stealth[length=2.6mm]}")
    else:
        v.fleche((0, 0, 0), pD, "otNavy,line width=1.5pt,-{Stealth[length=2.6mm]}")
    v.fleche((0, 0, 0), a, "vecI")
    v.point((0, 0, 0))
    v.texte((0, 0, 0), "$O$", "labs,text=otInk", "north east", -0.04, -0.03)
    v.texte(a, "$a$", "lab,text=otInk", "south west", 0.03, 0.03)
    v.texte(mul(1.6, ez), "$D$", "lab,text=otNavy", "south", 0.0, 0.03)
    v.texte((-0.6, 1.4, 0.0), "$P$", "lab,text=otNavy", "center")
    if corrige:
        v.texte(pD, "$p_D(a) = n$", "labs,text=otGreenDark", "east", -0.08, 0.0)
        v.texte(pP, "$p_P(a) = b$", "labs,text=otGreenDark", "north", -0.2, -0.08)
        v.texte(mul(0.5, add(a, pD)), "$7$", "labs,text=otGreenDark", "south", 0.0, 0.05)
        v.texte(mul(0.5, add(a, pP)), "$7$", "labs,text=otGreenDark", "west", 0.08, 0.0)
        v.brut("\\node[noteV,anchor=north] at " + _p(0.6, -0.9) + " {$a = n + b$ : $d(a, P) = \\|n\\| = 7$\\\\et $d(a, D) = \\|b\\| = 7$};")
    else:
        v.texte(mul(0.5, ez), "$n$", "lab,text=otNavy", "east", -0.08, 0.0)
        v.brut("\\node[noteF,anchor=north] at " + _p(0.6, -0.9) + " {la droite $D = \\operatorname{Vect}(n)$, le plan $P$\\\\et le vecteur $a$ (vue en perspective)};")
    return v.code()


FIGURES["n2_enonce"] = _n2(False)
FIGURES["n2_corrige"] = _n2(True)


def _n2_cone():
    s = []
    L = 1.55
    s.append("\\draw[otNavy,line width=1.1pt] (-1.9,0) -- (1.9,0);")
    s.append("\\draw[otNavy,line width=1.1pt] (0,-1.55) -- (0,1.7);")
    s.append("\\draw[otGreenDark,line width=1.3pt] " + _p(-L, -L) + " -- " + _p(L, L) + ";")
    s.append("\\draw[otGreenDark,line width=1.3pt] " + _p(-L, L) + " -- " + _p(L, -L) + ";")
    a = (1.0, 1.0)
    s.append("\\draw[pointille] " + _p(*a) + " -- (1.0,0);")
    s.append("\\draw[pointille] " + _p(*a) + " -- (0,1.0);")
    s.append("\\draw[otOrange!85!black,line width=0.7pt] (0,0.5) arc[start angle=90,end angle=45,radius=0.5cm];")
    s.append("\\node[labs,text=otOrange!80!black] at (0.27,0.75) {$\\frac{\\pi}{4}$};")
    s.append("\\fill[otInk] " + _p(*a) + " circle (1.7pt);")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\node[lab,text=otInk,anchor=south east] at (0.97,1.03) {$a$};")
    s.append("\\node[lab,text=otNavy,anchor=south west] at (0.05,1.55) {$D$};")
    s.append("\\node[lab,text=otNavy,anchor=north east] at (1.9,-0.05) {$P$};")
    s.append("\\node[lab,text=otGreenDark,anchor=north west] at " + _p(L, L - 0.05) + " {$\\mathcal{C}$};")
    s.append("\\node[noteF,anchor=north] at (0,-1.7) {coupe par un plan contenant $D$ :\\\\les vecteurs de $\\mathcal{C}$ font un angle $\\frac{\\pi}{4}$ avec $D$};")
    return tikz("\n".join(s))


FIGURES["n2_cone"] = _n2_cone()

# --- nouveau-3 : parallélogramme de côtés 3 et 2, diagonale 4
N3_COS = 0.25
N3_X = (3.0, 0.0)
N3_Y = (2 * N3_COS, 2 * math.sqrt(1 - N3_COS ** 2))


def _n3_para(corrige):
    s = []
    sc = 0.9
    x, y = N3_X, N3_Y
    xy = add(x, y)
    s.append("\\begin{scope}[x=" + _n(sc) + "cm,y=" + _n(sc) + "cm]")
    s.append("\\fill[otNavy!6] (0,0) -- " + _p(*x) + " -- " + _p(*xy) + " -- " + _p(*y) + " -- cycle;")
    s.append("\\draw[pointille] " + _p(*x) + " -- " + _p(*xy) + " -- " + _p(*y) + ";")
    s.append("\\draw[otNavy,line width=1pt] (0,0) -- " + _p(*xy) + ";")
    s.append("\\draw[" + ("otGreenDark,line width=1.3pt" if corrige else "otOrange!85!black,line width=1pt") + "] " + _p(*y) + " -- " + _p(*x) + ";")
    s.append("\\draw[vecN] (0,0) -- " + _p(*x) + ";")
    s.append("\\draw[vecN] (0,0) -- " + _p(*y) + ";")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\node[lab,text=otNavy,anchor=north] at (1.5,-0.06) {$3$};")
    s.append("\\node[lab,text=otNavy,anchor=east] at " + _p(y[0] * 0.5 - 0.1, y[1] * 0.5) + " {$2$};")
    s.append("\\node[lab,text=otNavy] at (1.2,0.98) {$4$};")
    q = add(y, mul(0.75, sub(x, y)))
    if corrige:
        s.append("\\node[labs,text=otGreenDark,anchor=south west] at " + _p(q[0] + 0.1, q[1] + 0.06) + " {$\\sqrt{10}$};")
        s.append("\\draw[otGreenDark,line width=0.7pt] (0.42,0) arc[start angle=0,end angle=" + _n(math.degrees(math.acos(N3_COS))) + ",radius=0.42cm];")
        s.append("\\node[labs,text=otGreenDark] at (0.55,0.4) {$\\theta$};")
        s.append("\\node[noteV,anchor=north] at (1.75,-0.55) {$\\|x - y\\| = \\sqrt{10}$, $\\cos\\theta = \\frac{1}{4}$};")
    else:
        s.append("\\node[lab,text=otOrange!80!black,anchor=south west] at " + _p(q[0] + 0.1, q[1] + 0.06) + " {$?$};")
        s.append("\\node[noteF,anchor=north] at (1.75,-0.55) {côtés $\\|x\\| = 3$ et $\\|y\\| = 2$ ;\\\\diagonales $\\|x + y\\| = 4$ et $\\|x - y\\|$ ?};")
    s.append("\\end{scope}")
    return tikz("\n".join(s))


FIGURES["n3_para_enonce"] = _n3_para(False)
FIGURES["n3_para_corrige"] = _n3_para(True)


def _n3_boules():
    r = Repere(1.05, 1.05, -1.55, 1.75, -1.5, 1.55)
    r.axes("$x_1$", "$x_2$")
    r.param(lambda t: math.cos(t), lambda t: math.sin(t), 0, 2 * math.pi, "otNavy!55,line width=1pt")
    r.brut("\\draw[otOrange!85!black,line width=1.2pt] " + " -- ".join(r.P(*q) for q in ((1, 0), (0, 1), (-1, 0), (0, -1))) + " -- cycle;")
    r.brut("\\draw[otGreenDark,line width=1.2pt] " + " -- ".join(r.P(*q) for q in ((1, 1), (-1, 1), (-1, -1), (1, -1))) + " -- cycle;")
    for q in ((1, 1), (1, -1)):
        r.brut("\\node[geoPoint,fill=otInk] at " + r.P(*q) + " {};")
    r.texte(1.0, 1.0, "$e_1 + e_2$", "labs,text=otInk", "south west")
    r.texte(1.0, -1.0, "$e_1 - e_2$", "labs,text=otInk", "north west")
    r.texte(-0.55, -1.1, "$N_1 = 1$", "labs,text=otOrange!80!black", "north")
    r.texte(-1.02, 1.12, "$N_\\infty = 1$", "labs,text=otGreenDark", "south west")
    r.brut("\\node[noteF,anchor=north] at " + _p(r.X(0.1), -1.72) + " {« cercles unité » : losange pour $N_1$,\\\\carré pour $N_\\infty$, cercle (en gris)\\\\pour la norme euclidienne};")
    return r.code()


FIGURES["n3_boules"] = _n3_boules()

N3_PTS = [(0.2, 0.3), (2.6, 0.1), (2.1, 1.7), (0.5, 1.45)]
N3_G = (sum(p[0] for p in N3_PTS) / 4, sum(p[1] for p in N3_PTS) / 4)


def _n3_barycentre():
    s = []
    g = N3_G
    xq = (3.15, 1.25)
    for k, p in enumerate(N3_PTS):
        s.append("\\draw[pointV] " + _p(*g) + " -- " + _p(*p) + ";")
        s.append("\\draw[otMuted!60,line width=0.5pt] " + _p(*xq) + " -- " + _p(*p) + ";")
    for k, p in enumerate(N3_PTS):
        s.append("\\node[geoPoint] at " + _p(*p) + " {};")
    s.append("\\node[geoPoint,fill=otGreenDark,minimum size=4.4pt] at " + _p(*g) + " {};")
    s.append("\\node[geoPoint,fill=otMuted] at " + _p(*xq) + " {};")
    anc = ["north east", "north west", "south west", "south east"]
    for k, p in enumerate(N3_PTS):
        s.append("\\node[labs,text=otNavy,anchor=" + anc[k] + "] at " + _p(*p) + " {$a_" + str(k + 1) + "$};")
    s.append("\\node[labs,text=otGreenDark,anchor=north] at " + _p(g[0] + 0.05, g[1] - 0.1) + " {$g$};")
    s.append("\\node[labs,text=otMuted,anchor=west] at " + _p(xq[0] + 0.05, xq[1]) + " {$x$};")
    s.append("\\node[noteF,anchor=north] at (1.6,-0.3) {$\\sum \\|x - a_k\\|^2 = m\\|x - g\\|^2 + \\sum \\|g - a_k\\|^2$ :\\\\le minimum est atteint en $g$ seulement};")
    return tikz("\n".join(s))


FIGURES["n3_barycentre"] = _n3_barycentre()


def _n3_segment():
    s = []
    a, b = (0.0, 0.0), (3.4, 0.9)
    x = add(mul(0.6, a), mul(0.4, b))
    xp = (2.0, 1.75)
    s.append("\\draw[otGreenDark,line width=1.6pt] " + _p(*a) + " -- " + _p(*b) + ";")
    s.append("\\draw[otOrange!85!black,line width=1pt,dash pattern=on 3pt off 2pt] " + _p(*a) + " -- " + _p(*xp) + " -- " + _p(*b) + ";")
    s.append("\\node[geoPoint] at " + _p(*a) + " {};")
    s.append("\\node[geoPoint] at " + _p(*b) + " {};")
    s.append("\\node[geoPoint,fill=otGreenDark] at " + _p(*x) + " {};")
    s.append("\\node[geoPoint,fill=otOrange!85!black] at " + _p(*xp) + " {};")
    s.append("\\node[lab,text=otNavy,anchor=north east] at " + _p(-0.03, -0.03) + " {$a$};")
    s.append("\\node[lab,text=otNavy,anchor=north west] at " + _p(b[0] + 0.03, b[1] - 0.03) + " {$b$};")
    s.append("\\node[lab,text=otGreenDark,anchor=north] at " + _p(x[0] + 0.05, x[1] - 0.1) + " {$x$};")
    s.append("\\node[lab,text=otOrange!80!black,anchor=south] at " + _p(xp[0], xp[1] + 0.05) + " {$x'$};")
    s.append("\\node[noteF,anchor=north] at (1.7,-0.45) {$x \\in [a, b]$ : $\\|x - a\\| + \\|x - b\\| = \\|a - b\\|$ ;\\\\$x' \\notin [a, b]$ : le détour par $x'$ est plus long};")
    return tikz("\n".join(s))


FIGURES["n3_segment"] = _n3_segment()


# --- nouveau-4 : base orthonormée de R2[X] pour ∫_0^1 et meilleure approximation affine de t²
def e0(t):
    return 1.0


def e1(t):
    return math.sqrt(3) * (2 * t - 1)


def e2(t):
    return math.sqrt(5) * (6 * t * t - 6 * t + 1)


def _n4_bon():
    r = Repere(4.3, 0.75, 0, 1.1, -2.0, 2.65)
    r.grille([0.25, 0.5, 0.75, 1.0], [-1, 1, 2])
    r.axes("$t$", "")
    r.courbe(e0, 0, 1, "otNavy,line width=1.2pt")
    r.courbe(e1, 0, 1, "otGreenDark,line width=1.2pt")
    r.courbe(e2, 0, 1, "otOrange!85!black,line width=1.2pt")
    r.gradx([(0.5, "$\\frac{1}{2}$"), (1.0, "$1$")], ancre="north", dy=-0.08)
    r.grady([(-1, "$-1$"), (1, "$1$"), (2, "$2$")])
    r.texte(0.35, 1.05, "$e_0 = 1$", "labs,text=otNavy", "south")
    r.texte(1.02, e1(1.0), "$e_1$", "labs,text=otGreenDark", "west")
    r.texte(0.06, 2.3, "$e_2$", "labs,text=otOrange!80!black", "west")
    r.brut("\\node[noteF,anchor=north] at " + _p(r.X(0.5), -1.75) + " {$e_1$ et $e_2$ changent de signe sur $[0\\,;1]$ :\\\\c’est ce qui les rend orthogonaux\\\\aux polynômes précédents};")
    return r.code()


FIGURES["n4_bon"] = _n4_bon()


def _n4_approx(corrige):
    r = Repere(3.9, 2.8, 0, 1.1, -0.28, 1.12)
    f = lambda t: t * t
    g = lambda t: t - 1.0 / 6.0
    r.grille([0.25, 0.5, 0.75, 1.0], [0.5, 1.0])
    if corrige:
        r.aire_entre(f, g, 0, 1, "remplV")
    r.axes("$t$", "")
    r.courbe(f, 0, 1.0, "otNavy,line width=1.3pt")
    if corrige:
        r.courbe(g, 0, 1.0, "otGreenDark,line width=1.3pt")
        r.texte(1.0, g(1.0), "$t - \\frac{1}{6}$", "labs,text=otGreenDark", "north west")
        r.brut("\\node[noteV,anchor=north] at " + _p(r.X(0.5), -1.0) + " {la meilleure approximation affine :\\\\l’intégrale du carré de l’écart\\\\vaut $\\frac{1}{180}$};")
    else:
        r.brut("\\node[noteF,anchor=north] at " + _p(r.X(0.5), -1.0) + " {quelle fonction affine $a + bt$ est\\\\la plus proche de $t^2$ au sens de\\\\$\\int_0^1 (t^2 - a - bt)^2\\,\\mathrm{d}t$ ?};")
    r.texte(0.88, f(0.88), "$t^2$", "labs,text=otNavy", "south east")
    r.gradx([(1.0, "$1$")])
    r.grady([(0.5, "$\\frac{1}{2}$"), (1.0, "$1$")])
    return r.code()


FIGURES["n4_enonce"] = _n4_approx(False)
FIGURES["n4_approx"] = _n4_approx(True)

# --- nouveau-5 : le point du plan 2x − y + 2z = 6 le plus proche de O (repère adapté)
N5_U = (2.0, -1.0, 2.0)
N5_H = mul(6.0 / 9.0, N5_U)                 # (4/3, −2/3, 4/3)


def _n5_plan():
    v = Vue3D(1.6, kx=-0.48, ky=-0.4)
    e1, e2 = (1.0, 0.0, 0.0), (0.0, 1.0, 0.0)
    h = (0.0, 0.0, 1.25)                    # OH = 2, dessiné à l’échelle 0,625
    m = (0.4, 1.0, 1.25)
    v.plan(h, e2, e1, 1.3, 0.9)
    v.segment((0, 0, 0), m, "otMuted,line width=0.8pt")
    v.segment((0, 0, 0), h, "otGreenDark,line width=1.3pt")
    v.point((0, 0, 0), "otInk", 1.8)
    v.point(h, "otGreenDark", 1.8)
    v.point(m, "otMuted", 1.7)
    v.texte((0, 0, 0), "$O$", "lab,text=otInk", "north", 0.0, -0.05)
    v.texte(h, "$H$", "lab,text=otGreenDark", "south west", 0.04, 0.04)
    v.texte(m, "$M$", "lab,text=otMuted", "south west", 0.04, 0.03)
    v.texte((0.0, 0.0, 0.45), "$OH = 2$", "labs,text=otGreenDark", "east", -0.08, 0.0)
    v.texte((-0.4, -1.0, 1.25), "$\\Pi$", "lab,text=otNavy", "center")
    v.brut("\\node[noteF,anchor=north] at " + _p(0.3, -0.4) + " {$H = \\left(\\frac{4}{3}, -\\frac{2}{3}, \\frac{4}{3}\\right)$ est le point de $\\Pi$ le plus\\\\proche de $O$ : $OH$ est perpendiculaire à $\\Pi$,\\\\et $OM \\ge OH$ pour tout point $M$ de $\\Pi$};")
    return v.code()


FIGURES["n5_plan"] = _n5_plan()


# --- nouveau-6 : schémas dans M_n(R)
def _n6_schema(trace):
    v = Vue3D(1.2)
    e1, e2, ez = (1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)
    a = (0.0, 0.9, 1.3)
    p = (a[0], a[1], 0.0)
    v.plan((0.0, 0.35, 0.0), e1, e2, 1.0, 1.35)
    v.segment(mul(-0.5, ez), mul(1.55, ez), "otOrange!85!black,line width=1.1pt")
    v.trait([a, p], "otGreenDark,line width=1.3pt")
    v.angle_droit(p, ez, sub((0, 0, 0), p), 0.12)
    v.fleche((0, 0, 0), p, "vecV")
    v.fleche((0, 0, 0), a, "vecI")
    v.point((0, 0, 0))
    v.texte(a, "$A$", "lab,text=otInk", "south west", 0.03, 0.03)
    v.texte((0, 0, 0), "$0$", "labs,text=otInk", "north east", -0.04, -0.03)
    if trace:
        v.texte(p, "$p_H(A)$", "labs,text=otGreenDark", "north", 0.0, -0.06)
        v.texte((0.0, 0.9, 0.85), "$\\frac{|\\operatorname{tr}(A)|}{\\sqrt{n}}$", "labs,text=otGreenDark", "west", 0.08, 0.0)
        v.texte(mul(1.55, ez), "$\\operatorname{Vect}(I_n)$", "labs,text=otOrange!80!black", "south", 0.0, 0.03)
        v.fleche((0, 0, 0), mul(0.7, ez), "otOrange!85!black,line width=1.5pt,-{Stealth[length=2.6mm]}")
        v.texte(mul(0.66, ez), "$I_n$", "labs,text=otOrange!80!black", "east", -0.07, 0.0)
        v.texte((0.5, -0.5, 0.0), "$H$", "lab,text=otNavy", "center")
        v.brut("\\node[noteF,anchor=north] at " + _p(0.4, -0.75) + " {schéma : $p_H(A) = A - \\frac{\\operatorname{tr}(A)}{n}I_n$ ; comme\\\\$0 \\in H$, $d(A, H) \\le \\|A\\|$, d’où $|\\operatorname{tr}(A)| \\le \\sqrt{n}\\,\\|A\\|$};")
    else:
        v.texte(p, "$S$", "lab,text=otGreenDark", "north west", 0.04, -0.04)
        v.texte((0.0, 0.9, 0.85), "$A - S$", "labs,text=otGreenDark", "west", 0.08, 0.0)
        v.texte(mul(1.55, ez), "$\\mathcal{A}_n(\\mathbb{R})$", "labs,text=otOrange!80!black", "south", 0.0, 0.03)
        v.texte((0.5, -0.5, 0.0), "$\\mathcal{S}_n(\\mathbb{R})$", "labs,text=otNavy", "center")
        v.brut("\\node[noteF,anchor=north] at " + _p(0.4, -0.75) + " {schéma : $S = \\frac{1}{2}(A + A^\\top)$ est le projeté de $A$ ;\\\\$A - S = \\frac{1}{2}(A - A^\\top)$ est orthogonal à $\\mathcal{S}_n(\\mathbb{R})$\\\\et sa norme est la distance};")
    return v.code()


FIGURES["n6_symetriques"] = _n6_schema(False)
FIGURES["n6_trace"] = _n6_schema(True)


# --- nouveau-7 : schéma de la décomposition x = p_F(x) + p_F⊥(x) dans R⁴
def _n7_schema():
    s = []
    pf = (3.4, 0.0)
    pp = (0.0, 1.0)
    x = add(pf, pp)
    s.append("\\draw[otNavy,line width=1.2pt] (-0.4,0) -- (4.1,0);")
    s.append("\\draw[otOrange!85!black,line width=1.1pt] (0,-0.35) -- (0,1.55);")
    s.append("\\draw[pointille] " + _p(*x) + " -- " + _p(*pp) + ";")
    s.append("\\draw[otGreenDark,line width=1.3pt] " + _p(*x) + " -- " + _p(*pf) + ";")
    s.append(angle_droit_2d(pf, (-1, 0), (0, 1), 0.14))
    s.append(angle_droit_2d((0, 0), (1, 0), (0, 1), 0.14))
    s.append("\\draw[vecV] (0,0) -- " + _p(*pf) + ";")
    s.append("\\draw[vecO] (0,0) -- " + _p(*pp) + ";")
    s.append("\\draw[vecI] (0,0) -- " + _p(*x) + ";")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\node[lab,text=otNavy,anchor=north] at (4.0,-0.06) {$F$};")
    s.append("\\node[lab,text=otOrange!80!black,anchor=east] at (-0.06,1.45) {$F^\\perp$};")
    s.append("\\node[lab,text=otInk,anchor=south west] at " + _p(x[0] + 0.02, x[1] + 0.02) + " {$x$};")
    s.append("\\node[labs,text=otGreenDark,anchor=north] at (1.7,-0.08) {$p_F(x) = 5e_1 - \\frac{3}{\\sqrt{2}}e_2$};")
    s.append("\\node[labs,text=otOrange!80!black,anchor=east] at (-0.06,0.62) {$\\frac{1}{\\sqrt{2}}e_3$};")
    s.append("\\node[labs,text=otGreenDark,anchor=west] at (3.47,0.5) {$\\frac{\\sqrt{2}}{2}$};")
    s.append("\\node[noteF,anchor=north] at (1.85,-0.55) {schéma (dans $\\mathbb{R}^4$, $F$ et $F^\\perp$ sont des plans) :\\\\$d(x, F) = \\|p_{F^\\perp}(x)\\| = \\frac{\\sqrt{2}}{2}$};")
    return tikz("\n".join(s))


FIGURES["n7_schema"] = _n7_schema()

# --- nouveau-8 : √t, sa meilleure approximation affine, la corde
N8_A, N8_B = 4.0 / 15.0, 4.0 / 5.0


def g8(t):
    return N8_A + N8_B * t


def _n8_courbes(mode):
    r = Repere(4.0, 3.0, 0, 1.1, -0.05, 1.15)
    r.grille([0.25, 0.5, 0.75, 1.0], [0.25, 0.5, 0.75, 1.0])
    r.axes("$t$", "")
    r.courbe(math.sqrt, 0, 1.0, "otNavy,line width=1.3pt", n=300)
    if mode == "corrige":
        r.courbe(lambda t: t, 0, 1.0, "otOrange!85!black,line width=1.1pt,dash pattern=on 3pt off 2pt")
        r.courbe(g8, 0, 1.0, "otGreenDark,line width=1.3pt")
        r.texte(1.0, g8(1.0) - 0.04, "$\\frac{4}{15} + \\frac{4}{5}t$", "labs,text=otGreenDark", "north west")
        r.texte(0.72, 0.6, "corde", "labs,text=otOrange!80!black", "north west")
        r.brut("\\node[noteF,anchor=north] at " + _p(r.X(0.5), -0.6) + " {en vert, le projeté de $\\sqrt{t}$ sur les\\\\fonctions affines ; en orange, la corde};")
    else:
        r.brut("\\node[noteF,anchor=north] at " + _p(r.X(0.5), -0.6) + " {on cherche la fonction affine\\\\la plus proche de $\\sqrt{t}$ en moyenne\\\\quadratique sur $[0\\,;1]$};")
    r.texte(0.3, math.sqrt(0.3) + 0.03, "$\\sqrt{t}$", "labs,text=otNavy", "south east")
    r.gradx([(0.5, "$\\frac{1}{2}$"), (1.0, "$1$")])
    r.grady([(0.5, "$\\frac{1}{2}$"), (1.0, "$1$")])
    return r.code()


FIGURES["n8_enonce"] = _n8_courbes("enonce")
FIGURES["n8_droite"] = _n8_courbes("corrige")


def _n8_ecarts():
    r = Repere(4.0, 6.0, 0, 1.1, -0.32, 0.33)
    k = lambda t: math.sqrt(t) - g8(t)
    h = lambda t: math.sqrt(t) - t
    r.grille([0.25, 0.5, 0.75, 1.0], [-0.25, 0.25])
    r.axes("$t$", "")
    r.courbe(h, 0, 1.0, "otOrange!85!black,line width=1.2pt", n=300)
    r.courbe(k, 0, 1.0, "otGreenDark,line width=1.3pt", n=300)
    r.brut("\\node[geoPoint,fill=otOrange!85!black] at " + r.P(0.25, 0.25) + " {};")
    r.brut("\\node[geoPoint,fill=otGreenDark] at " + r.P(0, -4.0 / 15.0) + " {};")
    r.texte(0.27, 0.25, "$\\frac{1}{4}$", "labs,text=otOrange!80!black", "south west")
    r.texte(0.03, -4.0 / 15.0, "$-\\frac{4}{15}$", "labs,text=otGreenDark", "west")
    r.texte(0.62, 0.23, "$h$", "lab,text=otOrange!80!black", "south west")
    r.texte(0.3, 0.07, "$k$", "lab,text=otGreenDark", "south")
    r.brut("\\draw[otMuted,line width=0.5pt] " + r.P(0.5, 0) + " ++(0,-0.05) -- ++(0,0.1);")
    r.texte(0.5, -0.01, "$\\frac{1}{2}$", "font=\\otRegular\\fontsize{8.5}{10}\\selectfont,text=otMuted", "north")
    r.texte(1.02, 0.0, "$1$", "font=\\otRegular\\fontsize{8.5}{10}\\selectfont,text=otMuted", "north west")
    r.grady([(0.25, "$0{,}25$"), (-0.25, "$-0{,}25$")])
    r.brut("\\node[noteF,anchor=north] at " + _p(r.X(0.5), -2.15) + " {écarts $h$ (corde) et $k$ (projection) :\\\\$|k|$ est plus petit presque partout,\\\\mais $|k(0)| = \\frac{4}{15}$ dépasse $\\max h = \\frac{1}{4}$};")
    return r.code()


FIGURES["n8_ecarts"] = _n8_ecarts()

# --- nouveau-9 : moindres carrés
N9_X = [1, 2, 3, 4, 5]
N9_Y = [2, 3, 5, 6, 9]
N9_A, N9_B = regression(N9_X, N9_Y)        # 1,7 et −0,1


def _n9_nuage(corrige):
    r = Repere(1.0, 0.55, 0, 5.7, 0, 9.9)
    r.grille([1, 2, 3, 4, 5], [2, 4, 6, 8])
    r.axes("$x$", "$y$")
    a, b = N9_A, N9_B
    if corrige:
        for x, y in zip(N9_X, N9_Y):
            if abs(y - (a * x + b)) > 1e-9:
                r.seg((x, y), (x, a * x + b), "otOrange!85!black,line width=1pt")
        r.seg((0.3, a * 0.3 + b), (5.5, a * 5.5 + b), "otGreenDark,line width=1.3pt")
        r.brut("\\node[geoPoint,fill=otGreenDark,minimum size=4.4pt] at " + r.P(3, 5) + " {};")
        r.texte(3.08, 4.85, "$G(3, 5)$", "labs,text=otGreenDark", "north west")
        r.texte(0.35, 8.6, "$y = 1{,}7x - 0{,}1$", "labs,text=otGreenDark", "west")
    for x, y in zip(N9_X, N9_Y):
        r.brut("\\node[geoPoint] at " + r.P(x, y) + " {};")
    r.gradx([(1, "$1$"), (2, "$2$"), (3, "$3$"), (4, "$4$"), (5, "$5$")])
    r.grady([(2, "$2$"), (4, "$4$"), (6, "$6$"), (8, "$8$")])
    if corrige:
        r.brut("\\node[noteF,anchor=north] at " + _p(r.X(2.9), -0.45) + " {en orange, les résidus $r_i$ ; la droite\\\\passe par le point moyen $G$};")
    else:
        r.brut("\\node[noteF,anchor=north] at " + _p(r.X(2.9), -0.45) + " {les cinq points de mesure $(x_i, y_i)$};")
    return r.code()


FIGURES["n9_nuage"] = _n9_nuage(False)
FIGURES["n9_droite"] = _n9_nuage(True)


def _n9_projection():
    v = Vue3D(1.2)
    e1, e2, ez = (1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0)
    U = (0.7, -0.6, 0.0)
    Xv = (-0.3, 1.0, 0.0)
    y = (0.1, 0.7, 1.3)
    p = (y[0], y[1], 0.0)
    v.plan((0.0, 0.3, 0.0), e1, e2, 1.1, 1.5)
    v.trait([y, p], "otOrange!85!black,line width=1.2pt")
    v.angle_droit(p, ez, sub((0, 0, 0), p), 0.12)
    v.fleche((0, 0, 0), U, "vecN")
    v.fleche((0, 0, 0), Xv, "vecN")
    v.fleche((0, 0, 0), p, "vecV")
    v.fleche((0, 0, 0), y, "vecI")
    v.point((0, 0, 0))
    v.texte(U, "$U$", "lab,text=otNavy", "south east", -0.03, 0.03)
    v.texte(Xv, "$X$", "lab,text=otNavy", "south", 0.0, 0.05)
    v.texte(y, "$Y$", "lab,text=otInk", "south", 0.0, 0.05)
    v.texte(p, "$\\hat{Y}$", "lab,text=otGreenDark", "north west", 0.05, -0.04)
    v.texte((0.1, 0.7, 0.8), "$R$", "lab,text=otOrange!80!black", "west", 0.08, 0.0)
    v.texte((-0.6, 1.4, 0.0), "$F$", "lab,text=otNavy", "center")
    v.brut("\\node[noteF,anchor=north] at " + _p(0.3, -0.8) + " {schéma dans $\\mathbb{R}^n$ : $\\hat{Y} = p_F(Y)$ est\\\\le point du plan $F = \\operatorname{Vect}(U, X)$\\\\le plus proche de $Y$ ; le résidu\\\\$R = Y - \\hat{Y}$ est orthogonal à $F$};")
    return v.code()


FIGURES["n9_projection"] = _n9_projection()


# --- nouveau-10 : les fonctions f_n(t) = min(nt, 1)
def fn(n):
    return lambda t: min(n * t, 1.0)


def _n10(mode):
    r = Repere(4.6, 2.3, 0, 1.08, -0.05, 1.22)
    r.grille([0.25, 0.5, 0.75, 1.0], [0.5, 1.0])
    if mode == "distance":
        r.aire_entre(lambda t: 1.0, fn(4), 0, 0.25, "remplV", n=60)
    r.axes("$t$", "")
    if mode == "enonce":
        for n, c in ((1, "otNavy!45"), (2, "otNavy!65"), (4, "otNavy!85"), (8, "otNavy")):
            r.courbe(fn(n), 0, 1.0, c + ",line width=1.1pt", n=400)
        r.texte(1.0, 1.02, "$f_1$", "labs,text=otNavy!60", "south")
        r.texte(0.5, 1.02, "$f_2$", "labs,text=otNavy!75", "south")
        r.texte(0.25, 1.02, "$f_4$", "labs,text=otNavy!90", "south")
        r.texte(0.125, 1.02, "$f_8$", "labs,text=otNavy", "south")
        r.brut("\\node[noteF,anchor=north] at " + _p(r.X(0.5), -0.75) + " {$f_n(t) = \\min(nt, 1)$ : nulle en $0$, égale à $1$\\\\à partir de $t = \\frac{1}{n}$};")
    else:
        r.seg((0, 1.0), (1.0, 1.0), "otInk,line width=1.1pt")
        r.courbe(fn(4), 0, 1.0, "otNavy,line width=1.2pt", n=400)
        r.texte(0.98, 1.02, "$\\mathbf{1}$", "labs,text=otInk", "south east")
        r.texte(0.27, 0.6, "$f_4$", "labs,text=otNavy", "west")
        r.brut("\\node[noteV,anchor=north] at " + _p(r.X(0.5), -0.75) + " {$\\|\\mathbf{1} - f_n\\|^2 = \\frac{1}{3n}$ (zone verte pour $n = 4$) :\\\\elle tend vers $0$, mais $\\mathbf{1} \\notin K$};")
    r.gradx([(0.25, "$\\frac{1}{4}$"), (0.5, "$\\frac{1}{2}$"), (1.0, "$1$")])
    r.grady([(1.0, "$1$")])
    return r.code()


FIGURES["n10_fn"] = _n10("enonce")
FIGURES["n10_distance"] = _n10("distance")


# --- nouveau-11 : les polynômes de Legendre unitaires L_n / c_n
def leg_unitaire(n):
    coefs = {1: [0, 1], 2: [-1 / 3, 0, 1], 3: [0, -3 / 5, 0, 1], 4: [3 / 35, 0, -6 / 7, 0, 1]}[n]
    return lambda t: sum(c * t ** k for k, c in enumerate(coefs))


def _n11_unitaires():
    r = Repere(2.05, 1.55, -1.05, 1.15, -1.05, 1.12)
    r.grille([-1, -0.5, 0.5, 1], [-1, -0.5, 0.5, 1])
    r.axes("$t$", "")
    styles = {1: "otNavy!45", 2: "otNavy!75", 3: "otGreenDark", 4: "otOrange!85!black"}
    for n in (1, 2, 3, 4):
        r.courbe(leg_unitaire(n), -1, 1, styles[n] + ",line width=1.2pt", n=300)
    r.texte(1.03, 1.0, "$n = 1$", "labs,text=otNavy!60", "west")
    r.texte(-1.03, 2 / 3, "$n = 2$", "labs,text=otNavy!80", "east")
    r.texte(1.03, 0.4, "$n = 3$", "labs,text=otGreenDark", "west")
    r.texte(-1.03, 8 / 35, "$n = 4$", "labs,text=otOrange!80!black", "east")
    r.brut("\\node[font=\\otRegular\\fontsize{8.5}{10}\\selectfont,text=otMuted,anchor=north east] at " + r.P(-1.0, -0.02) + " {$-1$};")
    r.brut("\\node[font=\\otRegular\\fontsize{8.5}{10}\\selectfont,text=otMuted,anchor=north west] at " + r.P(1.0, -0.02) + " {$1$};")
    r.grady([(1, "$1$"), (-1, "$-1$")])
    r.brut("\\node[noteF,anchor=north] at " + _p(0, -1.9) + " {polynômes unitaires $\\frac{L_n}{c_n}$ de plus petite\\\\norme : $X$, $X^2 - \\frac{1}{3}$, $X^3 - \\frac{3}{5}X$\\\\et $X^4 - \\frac{6}{7}X^2 + \\frac{3}{35}$ : ils s’aplatissent};")
    return r.code()


FIGURES["n11_unitaires"] = _n11_unitaires()


# --- nouveau-12 : projecteurs
def _n12_enonce():
    s = []
    s.append("\\draw[axe] (-1.3,0) -- (2.7,0);")
    s.append("\\draw[axe] (0,-1.3) -- (0,1.7);")
    s.append("\\draw[otNavy,line width=1.3pt] (-1.15,0) -- (2.5,0);")
    s.append("\\draw[otOrange!85!black,line width=1.1pt] (-1.15,-1.15) -- (1.55,1.55);")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\node[labs,text=otNavy,anchor=north] at (1.95,-0.06) {$\\operatorname{Im} q$};")
    s.append("\\node[labs,text=otOrange!80!black,anchor=east] at (1.42,1.55) {$\\operatorname{Ker} q$};")
    s.append("\\node[labs,text=otMuted,anchor=west] at (2.7,0) {$x_1$};")
    s.append("\\node[labs,text=otMuted,anchor=south] at (0,1.7) {$x_2$};")
    s.append("\\node[noteF,anchor=north] at (0.7,-1.45) {$q$ projette sur l’axe $\\operatorname{Vect}\\big((1, 0)\\big)$\\\\parallèlement à $\\operatorname{Vect}\\big((1, 1)\\big)$};")
    return tikz("\n".join(s))


FIGURES["n12_enonce"] = _n12_enonce()

N12_G = unit((1.0, 0.75))            # direction de Ker p, non orthogonale à Im p (axe horizontal)
N12_X = (1.6, 0.0)


def _n12_preuve():
    s = []
    g, x = N12_G, N12_X
    t0 = -dot(x, g)                   # z = x + t0 g est orthogonal à g
    z = add(x, mul(t0, g))
    s.append("\\draw[otNavy,line width=1.2pt] (-1.2,0) -- (2.5,0);")
    s.append("\\draw[otOrange!85!black,line width=1.0pt] " + _p(*mul(-1.0, g)) + " -- " + _p(*mul(1.9, g)) + ";")
    s.append("\\draw[otMuted!80,line width=0.8pt,dash pattern=on 3pt off 2pt] " + _p(*add(x, mul(-2.3, g))) + " -- " + _p(*add(x, mul(0.9, g))) + ";")
    s.append(angle_droit_2d(z, sub((0, 0), z), g, 0.14))
    s.append("\\draw[vecN] (0,0) -- " + _p(*x) + ";")
    s.append("\\draw[vecV] (0,0) -- " + _p(*z) + ";")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\fill[otGreenDark] " + _p(*z) + " circle (1.6pt);")
    s.append("\\node[labs,text=otInk,anchor=south east] at (-0.05,0.05) {$O$};")
    s.append("\\node[lab,text=otNavy,anchor=north] at " + _p(x[0], -0.07) + " {$x$};")
    s.append("\\node[lab,text=otGreenDark,anchor=east] at " + _p(z[0] - 0.1, z[1]) + " {$z$};")
    s.append("\\node[labs,text=otNavy,anchor=north] at (2.3,-0.07) {$\\operatorname{Im} p$};")
    s.append("\\node[labs,text=otOrange!80!black,anchor=south west] at " + _p(*mul(1.9, g)) + " {$\\operatorname{Ker} p$};")
    s.append("\\node[labs,text=otMuted,anchor=west] at " + _p(*add(x, mul(0.9, g), (0.05, 0.0))) + " {$x + \\operatorname{Vect}(y)$};")
    s.append("\\node[noteF,anchor=north] at (0.75,-1.55) {$y \\in \\operatorname{Ker} p$ ; $z = x + ty$ est le point de la droite\\\\$x + \\operatorname{Vect}(y)$ le plus proche de $O$. Si $\\operatorname{Ker} p$\\\\n’est pas orthogonal à $\\operatorname{Im} p$, alors $\\|z\\| < \\|x\\|$\\\\alors que $p(z) = x$ : $p$ allonge $z$};")
    return tikz("\n".join(s))


FIGURES["n12_preuve"] = _n12_preuve()


def _n12_oblique():
    s = ["\\begin{scope}[x=1.15cm,y=1.15cm]"]
    x = (1.0, -1.0)
    qx = (2.0, 0.0)
    px = (1.0, 0.0)
    s.append("\\draw[axe] (-0.9,0) -- (2.8,0);")
    s.append("\\draw[axe] (0,-1.3) -- (0,1.2);")
    s.append("\\draw[otOrange!60,line width=0.7pt] (-0.9,-0.9) -- (1.15,1.15);")
    s.append("\\draw[pointO] " + _p(*x) + " -- " + _p(*qx) + ";")
    s.append("\\draw[pointV] " + _p(*x) + " -- " + _p(*px) + ";")
    s.append(angle_droit_2d(px, (-1, 0), (0, -1), 0.13))
    s.append("\\draw[vecO] (0,0) -- " + _p(*qx) + ";")
    s.append("\\draw[otGreenDark,line width=1.6pt,-{Stealth[length=2.6mm]}] (0,0) -- " + _p(*px) + ";")
    s.append("\\draw[vecI] (0,0) -- " + _p(*x) + ";")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\node[lab,text=otInk,anchor=north west] at " + _p(x[0] + 0.02, x[1] - 0.02) + " {$x = (1, -1)$};")
    s.append("\\node[labs,text=otOrange!80!black,anchor=south] at " + _p(qx[0], 0.07) + " {$q(x) = (2, 0)$};")
    s.append("\\node[labs,text=otGreenDark,anchor=south] at " + _p(0.62, 0.07) + " {$(1, 0)$};")
    s.append("\\node[labs,text=otOrange!70,anchor=south west] at (1.1,1.1) {$\\operatorname{Ker} q$};")
    s.append("\\node[noteF,anchor=north] at (0.95,-1.45) {en orange, la projection oblique $q$\\\\allonge $x$ ; en vert, la projection\\\\orthogonale le raccourcit};")
    s.append("\\end{scope}")
    return tikz("\n".join(s))


FIGURES["n12_oblique"] = _n12_oblique()
