# -*- coding: utf-8 -*-
"""Figures de la notion 477 « Fonctions de deux variables » (MPSI / MP2I).

Style des livres OptiTAB (livre MPSI, chapitre 20) : objets en bleu marine,
éléments de réponse en vert (otGreenDark), mises en garde en orange.
Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Deux outils maison :
- Vue : surfaces de l’espace en projection orthographique (z vertical), dessinées
  par l’algorithme du peintre (facettes triées de la plus lointaine à la plus
  proche, éclairage doux, maillage) ; courbes tracées sur la surface, plans,
  points et axes passent par le même tri, donc les parties cachées le restent.
- Carte : repère du plan avec lignes de niveau calculées par contourpy.
Toutes les valeurs dessinées sont calculées ici : verif_477.py importe ce fichier
et recontrôle les valeurs (points critiques, gradients, plans tangents…).
Largeur visée ≤ 6,3 cm de dessin (≈ 650 px) : taille réelle sur téléphone.
"""
import math
import re

import contourpy
import numpy as np

_COORD = re.compile(r"\((-?\d+\.\d+),(-?\d+\.\d+)\)")

PREAMBULE_EXTRA = r"""
\colorlet{otGreenSoft}{otGreen!26}
\tikzset{
  axe/.style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
  axe3/.style={otMuted,line width=0.55pt},
  grille/.style={otRule!75,line width=0.35pt},
  lab/.style={font=\normalsize,inner sep=1.5pt},
  labs/.style={font=\small,inner sep=1.2pt},
  grad/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted,inner sep=1pt},
  vecN/.style={otNavy,line width=1pt,-{Stealth[length=2.3mm]}},
  vecV/.style={otGreenDark,line width=1.15pt,-{Stealth[length=2.4mm]}},
  vecO/.style={otOrange!85!black,line width=1.1pt,-{Stealth[length=2.4mm]}},
  vecI/.style={otInk,line width=1.05pt,-{Stealth[length=2.3mm]}},
  vecM/.style={otMuted,line width=0.9pt,-{Stealth[length=2.2mm]}},
  pointille/.style={otMuted,line width=0.6pt,dash pattern=on 2.2pt off 1.6pt},
  pointV/.style={otGreenDark,line width=0.9pt,dash pattern=on 3pt off 2pt},
  pointO/.style={otOrange!85!black,line width=0.9pt,dash pattern=on 3pt off 2pt},
  noteF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otMuted,align=center},
  noteV/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otGreenDark,align=center},
  noteO/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otOrange!80!black,align=center},
  noteN/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otNavy,align=center},
  boite/.style={draw=otNavy,line width=0.7pt,rounded corners=2pt,fill=white,inner sep=3pt,minimum height=6mm,text=otNavy,font=\otMedium\fontsize{8.5}{10.5}\selectfont,align=center},
  boiteV/.style={draw=otGreenDark,line width=0.9pt,rounded corners=2pt,fill=otGreenSoft,inner sep=3pt,minimum height=6mm,text=otGreenDark,font=\otMedium\fontsize{8.5}{10.5}\selectfont,align=center},
  niv/.style={otNavy!70,line width=0.75pt},
  nivP/.style={otNavy!38,line width=0.6pt},
  nivV/.style={otGreenDark,line width=1.1pt},
  nivO/.style={otOrange!85!black,line width=1pt},
  remplN/.style={fill=otNavy!10},
  remplV/.style={fill=otGreen!22},
  remplO/.style={fill=otOrange!22},
  bordO/.style={otNavy,line width=0.9pt,dash pattern=on 3.5pt off 2.2pt},
}
"""

V = "otGreenDark"
N = "otNavy"
O_ = "otOrange!85!black"
M_ = "otMuted"


def _n(v):
    return f"{v:.3f}"


def _p(x, y):
    return "(" + _n(x) + "," + _n(y) + ")"


def tikz(corps, opts="line cap=round,line join=round"):
    return "\\begin{tikzpicture}[" + opts + "]\n" + corps + "\n\\end{tikzpicture}"


# =====================================================================
# Vecteurs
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


def angle_droit_2d(c, u, w, e=0.16, style="otMuted,line width=0.55pt"):
    u, w = unit(u), unit(w)
    a = add(c, mul(e, u))
    b = add(c, mul(e, u), mul(e, w))
    d = add(c, mul(e, w))
    return "\\draw[" + style + "] " + _p(*a) + " -- " + _p(*b) + " -- " + _p(*d) + ";"


# =====================================================================
# Surfaces de l’espace : projection orthographique et algorithme du peintre
# =====================================================================
class Vue:
    """Accumule des éléments 3D (facettes, segments) triés par profondeur."""

    def __init__(self, az=32.0, el=26.0, s=1.0, zs=1.0):
        a, e = math.radians(az), math.radians(el)
        self.R = (-math.sin(a), math.cos(a), 0.0)
        self.U = (-math.sin(e) * math.cos(a), -math.sin(e) * math.sin(a), math.cos(e))
        self.V = (math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e))
        self.s, self.zs = s, zs
        self.L = unit(add(mul(0.55, self.V), mul(0.8, self.U), mul(-0.45, self.R)))
        self.items = []      # (profondeur, code)
        self.dessous = []    # toujours derrière
        self.dessus = []     # toujours devant
        self.grilles = []

    def q(self, p):
        return (p[0], p[1], p[2] * self.zs)

    def P(self, p):
        q = self.q(p)
        return (self.s * dot(q, self.R), self.s * dot(q, self.U))

    def pt(self, p):
        return _p(*self.P(p))

    def prof(self, p):
        return dot(self.q(p), self.V)

    # --- surfaces paramétrées (u, v) ↦ (x, y, z)
    def surface(self, X, u0, u1, v0, v1, nu, nv, maille=(3, 3), couleur="otNavy", tmin=7, tmax=34,
                trait="otNavy!48", bord="otNavy!85", opacite=None, ep=0.3, cote_bas=None,
                bords=(True, True, True, True)):
        """Surface paramétrée ; bords = (u = u0, u = u1, v = v0, v = v1) tracés ou non."""
        pts = [[X(u0 + (u1 - u0) * i / nu, v0 + (v1 - v0) * j / nv) for j in range(nv + 1)] for i in range(nu + 1)]
        mi, mj = maille
        prof = [[0.0] * nv for _ in range(nu)]
        op = "" if opacite is None else ",fill opacity=" + _n(opacite)
        for i in range(nu):
            for j in range(nv):
                a, b, c, d = pts[i][j], pts[i + 1][j], pts[i + 1][j + 1], pts[i][j + 1]
                qa, qb, qc, qd = self.q(a), self.q(b), self.q(c), self.q(d)
                nrm = cross(sub(qc, qa), sub(qd, qb))
                if norme(nrm) < 1e-12:
                    continue
                nrm = unit(nrm)
                envers = dot(nrm, self.V) < 0
                if envers:
                    nrm = mul(-1.0, nrm)
                lum = max(0.0, dot(nrm, self.L))
                t = round(tmin + (tmax - tmin) * (1.0 - lum))
                col = (cote_bas if (envers and cote_bas) else couleur) + "!" + str(t)
                dp = (self.prof(a) + self.prof(b) + self.prof(c) + self.prof(d)) / 4
                prof[i][j] = dp
                poly = " -- ".join(self.pt(z) for z in (a, b, c, d)) + " -- cycle;"
                code = ["\\fill[" + col + op + "] " + poly]
                if opacite is None:
                    code.append("\\draw[" + col + ",line width=0.18pt] " + poly)
                aretes = []
                if i % mi == 0:
                    aretes.append((a, d, trait, ep))
                if (i + 1) % mi == 0 or i + 1 == nu:
                    aretes.append((b, c, trait, ep))
                if j % mj == 0:
                    aretes.append((a, b, trait, ep))
                if (j + 1) % mj == 0 or j + 1 == nv:
                    aretes.append((d, c, trait, ep))
                if bord:
                    if i == 0 and bords[0]:
                        aretes.append((a, d, bord, 0.65))
                    if i + 1 == nu and bords[1]:
                        aretes.append((b, c, bord, 0.65))
                    if j == 0 and bords[2]:
                        aretes.append((a, b, bord, 0.65))
                    if j + 1 == nv and bords[3]:
                        aretes.append((d, c, bord, 0.65))
                for e0, e1, st, w in aretes:
                    code.append("\\draw[" + st + ",line width=" + _n(w) + "pt] " + self.pt(e0) + " -- " + self.pt(e1) + ";")
                self.items.append((dp, "\n".join(code)))
        g = dict(X=X, u0=u0, u1=u1, v0=v0, v1=v1, nu=nu, nv=nv, prof=prof)
        self.grilles.append(g)
        return g

    def graphe(self, f, x0, x1, y0, y1, n=(24, 24), **kw):
        return self.surface(lambda u, v: (u, v, f(u, v)), x0, x1, y0, y1, n[0], n[1], **kw)

    def _prof_grille(self, g, u, v):
        """Profondeur maximale des facettes voisines du point de paramètres (u, v)."""
        i = min(g["nu"] - 1, max(0, int((u - g["u0"]) / (g["u1"] - g["u0"]) * g["nu"])))
        j = min(g["nv"] - 1, max(0, int((v - g["v0"]) / (g["v1"] - g["v0"]) * g["nv"])))
        m = -1e9
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                ii, jj = i + di, j + dj
                if 0 <= ii < g["nu"] and 0 <= jj < g["nv"]:
                    m = max(m, g["prof"][ii][jj])
        return m

    def axe(self, a, b, txt=None, ancre="west", dx=0.0, dy=0.0, n=30):
        """Axe de l’espace (parties cachées masquées), flèche au bout, étiquette."""
        self.segment(a, b, "axe3", n=n, fleche="-{Stealth[length=2mm]}")
        if txt:
            self.texte(b, txt, "labs,text=otMuted", ancre, dx, dy)

    def ligne_sur(self, g, uvs, style, eps=1e-3):
        """Courbe tracée SUR la surface g, donnée par ses paramètres (u, v)."""
        X = g["X"]
        pts = [X(u, v) for u, v in uvs]
        for k in range(len(pts) - 1):
            um = (uvs[k][0] + uvs[k + 1][0]) / 2
            vm = (uvs[k][1] + uvs[k + 1][1]) / 2
            dp = max(self._prof_grille(g, um, vm), (self.prof(pts[k]) + self.prof(pts[k + 1])) / 2) + eps
            self.items.append((dp, "\\draw[" + style + "] " + self.pt(pts[k]) + " -- " + self.pt(pts[k + 1]) + ";"))

    def segment(self, a, b, style, n=24, fleche=None, eps=0.0):
        """Segment de l’espace découpé en morceaux triés (parties cachées masquées)."""
        for k in range(n):
            p0 = add(a, mul(k / n, sub(b, a)))
            p1 = add(a, mul((k + 1) / n, sub(b, a)))
            st = style + ("," + fleche if (fleche and k == n - 1) else "")
            self.items.append(((self.prof(p0) + self.prof(p1)) / 2 + eps,
                               "\\draw[" + st + "] " + self.pt(p0) + " -- " + self.pt(p1) + ";"))

    def polyligne(self, pts, style, eps=0.0):
        for k in range(len(pts) - 1):
            self.items.append(((self.prof(pts[k]) + self.prof(pts[k + 1])) / 2 + eps,
                               "\\draw[" + style + "] " + self.pt(pts[k]) + " -- " + self.pt(pts[k + 1]) + ";"))

    def point(self, p, couleur="otInk", r=1.7, devant=True, eps=0.0):
        code = "\\fill[" + couleur + "] " + self.pt(p) + " circle (" + _n(r) + "pt);"
        if devant:
            self.dessus.append(code)
        else:
            self.items.append((self.prof(p) + eps, code))

    def point_sur(self, g, u, v, couleur="otInk", r=1.9):
        """Point de la surface g (paramètres u, v), masqué si une partie plus proche le cache."""
        p = g["X"](u, v)
        code = "\\fill[" + couleur + "] " + self.pt(p) + " circle (" + _n(r) + "pt);"
        self.items.append((max(self._prof_grille(g, u, v), self.prof(p)) + 2e-3, code))

    def boite(self):
        """Rectangle englobant (en cm) des points projetés de toutes les facettes."""
        xs, ys = [], []
        for _, c in self.items:
            for m in _COORD.finditer(c):
                xs.append(float(m.group(1)))
                ys.append(float(m.group(2)))
        return min(xs), max(xs), min(ys), max(ys)

    def texte(self, p, txt, style="lab", ancre="center", dx=0.0, dy=0.0):
        x, y = self.P(p)
        self.dessus.append("\\node[" + style + ",anchor=" + ancre + "] at " + _p(x + dx, y + dy) + " {" + txt + "};")

    def brut(self, s, devant=True):
        (self.dessus if devant else self.dessous).append(s)

    def code(self, opts="line cap=round,line join=round"):
        corps = self.dessous + [c for _, c in sorted(self.items, key=lambda t: t[0])] + self.dessus
        return tikz("\n".join(corps), opts)


def niveaux_xy(F, valeurs, xr, yr, n=300):
    """Lignes de niveau de F (vectorisée) sur [x0, x1] × [y0, y1] : {c: [polylignes]}."""
    xs = np.linspace(xr[0], xr[1], n)
    ys = np.linspace(yr[0], yr[1], n)
    Xg, Yg = np.meshgrid(xs, ys)
    with np.errstate(all="ignore"):
        Z = F(Xg, Yg)
    Z = np.ma.masked_invalid(Z)
    gen = contourpy.contour_generator(xs, ys, Z)
    out = {}
    for c in valeurs:
        out[c] = [ln for ln in gen.lines(c) if len(ln) >= 3]
    return out


def _decime(ln, pas=0.02):
    """Garde les points d’une polyligne espacés d’au moins « pas »."""
    res = [ln[0]]
    for p in ln[1:-1]:
        if math.hypot(p[0] - res[-1][0], p[1] - res[-1][1]) >= pas:
            res.append(p)
    res.append(ln[-1])
    return res


# =====================================================================
# Cartes : repère du plan et lignes de niveau
# =====================================================================
class Carte:
    """Abscisse x ↦ x·sx cm, ordonnée y ↦ y·sy cm."""

    def __init__(self, sx, xmin, xmax, ymin, ymax, sy=None):
        self.sx, self.sy = sx, (sy if sy is not None else sx)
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

    def axes(self, xlab="$x$", ylab="$y$", x0=None, x1=None, y0=None, y1=None):
        x0 = self.xmin if x0 is None else x0
        x1 = self.xmax if x1 is None else x1
        y0 = self.ymin if y0 is None else y0
        y1 = self.ymax if y1 is None else y1
        self.l.append("\\draw[axe] " + self.P(x0, 0) + " -- " + self.P(x1, 0) + ";")
        self.l.append("\\draw[axe] " + self.P(0, y0) + " -- " + self.P(0, y1) + ";")
        if xlab:
            self.l.append("\\node[labs,text=otMuted,anchor=west] at " + self.P(x1, 0) + " {" + xlab + "};")
        if ylab:
            self.l.append("\\node[labs,text=otMuted,anchor=south] at " + self.P(0, y1) + " {" + ylab + "};")

    def gradx(self, valeurs, ancre="north", dy=-0.08):
        for x, t in valeurs:
            self.l.append("\\draw[otMuted,line width=0.5pt] " + self.P(x, 0) + " ++(0,-0.05) -- ++(0,0.1);")
            self.l.append("\\node[grad,anchor=" + ancre + "] at " + _p(self.X(x), dy) + " {" + t + "};")

    def grady(self, valeurs, ancre="east", dx=-0.08):
        for y, t in valeurs:
            self.l.append("\\draw[otMuted,line width=0.5pt] " + self.P(0, y) + " ++(-0.05,0) -- ++(0.1,0);")
            self.l.append("\\node[grad,anchor=" + ancre + "] at " + _p(dx, self.Y(y)) + " {" + t + "};")

    def niveaux(self, F, valeurs, styles, n=300, xr=None, yr=None, pas=0.03):
        xr = xr or (self.xmin, self.xmax)
        yr = yr or (self.ymin, self.ymax)
        lignes = niveaux_xy(F, valeurs, xr, yr, n)
        if isinstance(styles, str):
            styles = [styles] * len(valeurs)
        for c, st in zip(valeurs, styles):
            for ln in lignes[c]:
                pts = _decime([(float(p[0]), float(p[1])) for p in ln], pas)
                ferme = math.hypot(pts[0][0] - pts[-1][0], pts[0][1] - pts[-1][1]) < 1e-6
                self.l.append("\\draw[" + st + "] " + " -- ".join(self.P(x, y) for x, y in pts)
                              + (" -- cycle;" if ferme else ";"))
        return lignes

    def courbe(self, f, a, b, style, n=160):
        pts = [(a + (b - a) * k / n) for k in range(n + 1)]
        self.l.append("\\draw[" + style + "] " + " -- ".join(self.P(x, f(x)) for x in pts) + ";")

    def param(self, fx, fy, a, b, style, n=200):
        ts = [(a + (b - a) * k / n) for k in range(n + 1)]
        self.l.append("\\draw[" + style + "] " + " -- ".join(self.P(fx(t), fy(t)) for t in ts) + ";")

    def poly(self, pts, style, ferme=True):
        self.l.append("\\draw[" + style + "] " + " -- ".join(self.P(*q) for q in pts) + (" -- cycle;" if ferme else ";"))

    def remplir(self, pts, style):
        self.l.append("\\fill[" + style + "] " + " -- ".join(self.P(*q) for q in pts) + " -- cycle;")

    def seg(self, a, b, style):
        self.l.append("\\draw[" + style + "] " + self.P(*a) + " -- " + self.P(*b) + ";")

    def fleche(self, a, v, style, k=1.0):
        """Vecteur v (coordonnées du repère) issu du point a, multiplié par k."""
        b = (a[0] + k * v[0], a[1] + k * v[1])
        self.l.append("\\draw[" + style + "] " + self.P(*a) + " -- " + self.P(*b) + ";")

    def point(self, x, y, c="otInk", r=1.8):
        self.l.append("\\fill[" + c + "] " + self.P(x, y) + " circle (" + _n(r) + "pt);")

    def angle_droit(self, c, u, w, e=0.16, style="otMuted,line width=0.55pt"):
        cc = (self.X(c[0]), self.Y(c[1]))
        self.l.append(angle_droit_2d(cc, (self.X(u[0]), self.Y(u[1])), (self.X(w[0]), self.Y(w[1])), e, style))

    def arc(self, c, a0, a1, rayon, style):
        """Arc de cercle de centre c (repère), de rayon en cm, entre les angles a0 et a1 (degrés)."""
        x = self.X(c[0]) + rayon * math.cos(math.radians(a0))
        y = self.Y(c[1]) + rayon * math.sin(math.radians(a0))
        self.l.append("\\draw[" + style + "] " + _p(x, y) + " arc[start angle=" + _n(a0) + ",end angle="
                      + _n(a1) + ",radius=" + _n(rayon) + "cm];")

    def clip(self, x0, x1, y0, y1):
        self.l.append("\\begin{scope}\\clip " + self.P(x0, y0) + " rectangle " + self.P(x1, y1) + ";")

    def fin_clip(self):
        self.l.append("\\end{scope}")

    def pointv(self, x, y, c="otNavy", r=2.0):
        self.l.append("\\draw[" + c + ",fill=white,line width=0.8pt] " + self.P(x, y) + " circle (" + _n(r) + "pt);")

    def texte(self, x, y, t, style="labs", ancre="center"):
        self.l.append("\\node[" + style + ",anchor=" + ancre + "] at " + self.P(x, y) + " {" + t + "};")

    def brut(self, s):
        self.l.append(s)

    def code(self, opts="line cap=round,line join=round"):
        return tikz("\n".join(self.l), opts)


FIGURES = {}


# =====================================================================
# COURS
# =====================================================================

# --- fonctions du cours (les valeurs dessinées sont relues par verif_477.py)
def W(x, y):
    """Le relief de l’introduction : deux cuvettes et un col."""
    return (x * x - 1) ** 2 + y * y


def gradW(x, y):
    return (4 * x * (x * x - 1), 2 * y)


def P2(x, y):
    return x * x + y * y


def S2(x, y):
    return x * x - y * y


def F4(x, y):
    return x ** 4 + y ** 4 - 4 * x * y


def H3(x, y):
    return x * y * (1 - x - y)


def XY(x, y):
    return np.power(x, y)


def CE(x, y):
    """Contre-exemple xy / (x² + y²)."""
    return x * y / (x * x + y * y)


ARC = "-{Stealth[length=2mm]}"
ORANGE = "otOrange!85!black"
GV = "otGreenDark"


def empiler(v, carte, ecart=0.55, dx=0.0):
    """Place la carte (2D) sous la vue 3D v, centrée."""
    x0, x1, y0, y1 = v.boite()
    cx3 = (x0 + x1) / 2
    cxc = (carte.X(carte.xmin) + carte.X(carte.xmax)) / 2
    sx = cx3 - cxc + dx
    sy = y0 - ecart - carte.Y(carte.ymax)
    v.dessus.append("\\begin{scope}[shift={" + _p(sx, sy) + "}]")
    v.dessus += carte.l
    v.dessus.append("\\end{scope}")
    return sx, sy


# --- 1. carte du chapitre
def _carte():
    s = []
    etapes = [
        ("boite", "Ouverts, surface, lignes de niveau"),
        ("boite", "Dérivées partielles, classe $\\mathcal{C}^1$"),
        ("boiteV", "Développement limité d’ordre 1 :\\\\plan tangent, gradient"),
        ("boite", "Dérivée selon un vecteur,\\\\règle de la chaîne"),
        ("boite", "Gradient orthogonal\\\\aux lignes de niveau"),
        ("boiteV", "Points critiques, extremums"),
    ]
    y = 0.0
    for k, (st, txt) in enumerate(etapes):
        s.append("\\node[" + st + ",minimum width=5.4cm] (b" + str(k) + ") at " + _p(0, y) + " {" + txt + "};")
        y -= 1.05 if "\\\\" in txt else 0.9
    for k in range(len(etapes) - 1):
        s.append("\\draw[otMuted,line width=0.8pt,-{Stealth[length=2.2mm]}] (b" + str(k) + ".south) -- (b"
                 + str(k + 1) + ".north);")
    s.append("\\node[noteV,anchor=north] at " + _p(0, y + 0.35) + " {en vert : les deux idées clés du chapitre};")
    return tikz("\n".join(s))


FIGURES["c_carte"] = _carte()


# --- 2. le relief de l’introduction : surface puis carte
RE_A, RE_B = 1.65, 1.15      # demi-axes du domaine elliptique dessiné


def _relief():
    v = Vue(az=-90, el=44, s=1.45, zs=0.45)
    g = v.surface(lambda r, t: (RE_A * r * math.cos(t), RE_B * r * math.sin(t),
                                W(RE_A * r * math.cos(t), RE_B * r * math.sin(t))),
                  0.0, 1.0, 0.0, 2 * math.pi, 16, 64, maille=(2, 4), bords=(False, True, False, False))
    for (x, y, col) in ((-1.0, 0.0, N), (1.0, 0.0, N), (0.0, 0.0, ORANGE)):
        r = math.hypot(x / RE_A, y / RE_B)
        t = math.atan2(y / RE_B, x / RE_A) % (2 * math.pi)
        v.point_sur(g, r, t, col, 2.4)
    c = Carte(1.45, -RE_A, RE_A, -RE_B, RE_B)
    c.brut("\\begin{scope}\\clip (0,0) ellipse (" + _n(1.45 * RE_A) + " and " + _n(1.45 * RE_B) + ");")
    c.niveaux(W, [0.08, 0.3, 0.6, 1.6, 2.4, 3.3], "nivP", n=400)
    c.niveaux(W, [1.0], "otOrange!85!black,line width=0.95pt", n=400)
    c.brut("\\end{scope}")
    c.brut("\\draw[otNavy!70,line width=0.6pt] (0,0) ellipse (" + _n(1.45 * RE_A) + " and " + _n(1.45 * RE_B) + ");")
    c.point(-1, 0, N, 2.1)
    c.point(1, 0, N, 2.1)
    c.point(0, 0, ORANGE, 2.1)
    c.texte(0, -RE_B - 0.12, "en haut, le relief $z = W(x, y)$ ;\\\\en bas, sa carte. Points bleus : fonds\\\\des cuvettes ; point orange : col ;\\\\en orange, la ligne de niveau du col", "noteF", "north")
    empiler(v, c, 0.4)
    return v.code()


FIGURES["c_relief"] = _relief()


# --- 3. une boule ouverte est un ouvert
BO_R = 1.6
BO_M = (0.55, 0.35)
BO_RHO = BO_R - math.hypot(*BO_M)


def _boule():
    s = []
    m = BO_M
    um = unit(m)
    s.append("\\fill[otNavy!8] (0,0) circle (" + _n(BO_R) + ");")
    s.append("\\draw[bordO] (0,0) circle (" + _n(BO_R) + ");")
    s.append("\\fill[otOrange!20] " + _p(*m) + " circle (" + _n(BO_RHO) + ");")
    s.append("\\draw[otOrange!85!black,line width=0.8pt,dash pattern=on 3pt off 2pt] " + _p(*m) + " circle (" + _n(BO_RHO) + ");")
    # rayon r vers le bas à gauche
    ang = math.radians(215)
    pr = (BO_R * math.cos(ang), BO_R * math.sin(ang))
    s.append("\\draw[otNavy,line width=0.8pt] (0,0) -- " + _p(*pr) + ";")
    s.append("\\node[labs,text=otNavy,anchor=north west] at " + _p(pr[0] * 0.5 + 0.05, pr[1] * 0.5 - 0.02) + " {$r$};")
    # marge ρ de m vers le bord, dans la direction de m
    pb = mul(BO_R, um)
    s.append("\\draw[otOrange!85!black,line width=0.9pt] " + _p(*m) + " -- " + _p(*pb) + ";")
    mid = add(m, mul(0.5, sub(pb, m)))
    s.append("\\node[labs,text=otOrange!80!black,anchor=south east] at " + _p(mid[0] - 0.02, mid[1] + 0.06) + " {$\\rho$};")
    s.append("\\fill[otInk] (0,0) circle (1.6pt);")
    s.append("\\fill[otInk] " + _p(*m) + " circle (1.6pt);")
    s.append("\\node[labs,anchor=north west] at (0.04,-0.04) {$a$};")
    s.append("\\node[labs,anchor=north] at " + _p(m[0] + 0.02, m[1] - 0.06) + " {$m$};")
    s.append("\\node[labs,text=otNavy,anchor=south east] at " + _p(-BO_R * 0.74, BO_R * 0.72) + " {$B(a, r)$};")
    s.append("\\node[labs,text=otOrange!80!black,anchor=west] at " + _p(m[0] + BO_RHO + 0.05, m[1] - 0.25) + " {$B(m, \\rho)$};")
    s.append("\\node[noteF,anchor=north] at " + _p(0, -BO_R - 0.15) + " {$\\rho = r - \\|m - a\\|$ : la petite boule\\\\tient dans la grande};")
    return tikz("\n".join(s))


FIGURES["c_boule"] = _boule()


# --- 4. un demi-plan ouvert, un disque fermé
def _ouverts():
    s = []
    # demi-plan x > 0
    s.append("\\fill[otNavy!8] (0,-1.25) rectangle (2.3,1.25);")
    s.append("\\draw[bordO] (0,-1.25) -- (0,1.25);")
    a = (0.95, 0.15)
    s.append("\\draw[otOrange!85!black,line width=0.8pt,dash pattern=on 3pt off 2pt] " + _p(*a) + " circle (0.95);")
    s.append("\\draw[otOrange!85!black,line width=0.8pt] " + _p(*a) + " -- " + _p(0, a[1]) + ";")
    s.append("\\fill[otInk] " + _p(*a) + " circle (1.6pt);")
    s.append("\\node[labs,anchor=west] at " + _p(a[0] + 0.05, a[1] + 0.05) + " {$a$};")
    s.append("\\node[labs,text=otOrange!80!black,anchor=south] at " + _p(a[0] / 2, a[1] + 0.03) + " {$x_0$};")
    s.append("\\node[noteN,anchor=north] at (1.15,-1.35) {$\\Pi : x > 0$\\\\ouvert};")
    # disque fermé
    cx = 4.35
    s.append("\\fill[otNavy!8] " + _p(cx, 0) + " circle (1.0);")
    s.append("\\draw[otNavy,line width=1pt] " + _p(cx, 0) + " circle (1.0);")
    p = (cx + 1.0, 0.0)
    s.append("\\draw[otOrange!85!black,line width=0.8pt,dash pattern=on 3pt off 2pt] " + _p(*p) + " circle (0.38);")
    s.append("\\fill[otInk] " + _p(*p) + " circle (1.6pt);")
    s.append("\\node[labs,anchor=south west] at " + _p(p[0] + 0.16, p[1] + 0.3) + " {$p$};")
    s.append("\\node[noteN,anchor=north] at " + _p(cx, -1.35) + " {disque fermé\\\\pas ouvert};")
    return tikz("\n".join(s))


FIGURES["c_ouverts"] = _ouverts()


# --- 5. le paraboloïde et sa carte
def _paraboloide():
    v = Vue(az=32, el=24, s=1.65, zs=0.42)
    R0 = 1.5
    g = v.surface(lambda r, t: (r * math.cos(t), r * math.sin(t), r * r), 0.0, R0, 0.0, 2 * math.pi, 15, 48,
                  maille=(3, 4), bords=(False, True, False, False))
    ZP = -1.0
    ts = [2 * math.pi * k / 120 for k in range(121)]
    for c in (0.5, 1.5):
        r = math.sqrt(c)
        v.ligne_sur(g, [(r, t) for t in ts], "otOrange!85!black,line width=1pt")
        v.polyligne([(r * math.cos(t), r * math.sin(t), ZP) for t in ts], "otOrange!85!black,line width=0.85pt")
        t0 = math.radians(-20)
        v.segment((r * math.cos(t0), r * math.sin(t0), ZP), (r * math.cos(t0), r * math.sin(t0), c),
                  "pointille", n=20)
    v.polyligne([(R0 * math.cos(t), R0 * math.sin(t), ZP) for t in ts], "otNavy!45,line width=0.6pt")
    v.axe((0, 0, ZP), (0, 0, 3.1), "$z$", "south")
    v.texte((R0, 0, ZP), "carte : cercles\\\\$x^2 + y^2 = c$", "noteO", "north", 0.0, -0.12)
    v.texte((0, R0, R0 * R0), "$z = x^2 + y^2$", "noteN", "west", 0.12, 0.0)
    return v.code()


FIGURES["c_paraboloide"] = _paraboloide()


# --- 6. la dérivée partielle, pente d’une coupe
def _coupe():
    v = Vue(az=-58, el=24, s=1.55, zs=0.42)
    R0 = 1.6
    g = v.surface(lambda r, t: (r * math.cos(t), r * math.sin(t), r * r), 0.0, R0, 0.0, 2 * math.pi, 16, 64,
                  maille=(2, 4), bords=(False, True, False, False))
    xm = math.sqrt(R0 * R0 - 1)
    pts = []
    for k in range(121):
        x = -xm + 2 * xm * k / 120
        pts.append((math.hypot(x, 1.0), math.atan2(1.0, x) % (2 * math.pi)))
    v.ligne_sur(g, pts, "otOrange!85!black,line width=1.3pt")
    v.segment((0.3, 1.0, 2.0 - 1.4), (1.75, 1.0, 2.0 + 1.5), "otGreenDark,line width=1.2pt", n=30, eps=0.03)
    v.point((1.0, 1.0, 2.0), GV, 2.3)
    x0, x1, y0, y1 = v.boite()
    v.brut("\\node[noteF,anchor=north] at " + _p((x0 + x1) / 2, y0 - 0.12)
           + " {en orange : la coupe $y = 1$,\\\\courbe $z = x^2 + 1$ ; en vert : sa tangente\\\\au point $(1, 1, 2)$, de pente\\\\$\\frac{\\partial P}{\\partial x}(1, 1) = 2$};")
    return v.code()


FIGURES["c_coupe"] = _coupe()


# --- 7. le contre-exemple xy / (x² + y²) : f est constante sur chaque droite
CE_PENTES = [(0.0, "0"), (None, "0"), (1.0, "\\tfrac{1}{2}"), (-1.0, "-\\tfrac{1}{2}"), (3.0, "\\tfrac{3}{10}"),
             (1 / 3, "\\tfrac{3}{10}"), (-3.0, "-\\tfrac{3}{10}"), (-1 / 3, "-\\tfrac{3}{10}")]


def _contre_exemple():
    c = Carte(1.15, -2.1, 2.1, -1.9, 1.9)
    X0, X1, Y0, Y1 = -2.1, 2.1, -1.9, 1.9
    for m, lab in CE_PENTES:
        if m is None:
            a, b = (0, Y0), (0, Y1)
            val = 0.0
        else:
            # extrémités de la droite y = mx dans la fenêtre
            xa = X1 if abs(m * X1) <= Y1 else Y1 / abs(m)
            a, b = (-xa, -m * xa), (xa, m * xa)
            val = m / (1 + m * m)
        st = "otNavy,line width=0.9pt" if val > 0 else ("otOrange!85!black,line width=0.9pt" if val < 0 else "otMuted,line width=0.9pt")
        c.seg(a, b, st)
        # étiquette à l’extrémité de droite (ou du haut pour la verticale)
        e = b if (m is None or m > 0 or m == 0) else b
        if m is None:
            anc = "south"
        elif m == 0:
            anc = "west"
        elif abs(m * X1) <= Y1:
            anc = "west"
        else:
            anc = "south" if m > 0 else "north"
        col = "otNavy" if val > 0 else ("otOrange!80!black" if val < 0 else "otMuted")
        c.texte(e[0], e[1], "$" + lab + "$", "labs,text=" + col, anc)
    c.brut("\\draw[otInk,fill=white,line width=0.8pt] (0,0) circle (2.2pt);")
    c.texte(0, Y0 - 0.5, "valeur de $f$ sur chaque droite $y = mx$\\\\privée de $O$ : $\\dfrac{m}{1 + m^2}$ ;\\\\en $O$, $f(0, 0) = 0$", "noteF", "north")
    return c.code()


FIGURES["c_contre_exemple"] = _contre_exemple()


# --- 8. le plan tangent au paraboloïde en (1, 1, 2)
def _plan_tangent():
    v = Vue(az=38, el=22, s=1.45, zs=0.32)
    R0 = 1.6
    v.surface(lambda r, t: (r * math.cos(t), r * math.sin(t), r * r), 0.0, R0, 0.0, 2 * math.pi, 16, 56,
              maille=(2, 4), bords=(False, True, False, False))
    e = 0.85
    v.surface(lambda u, w: (1 + u, 1 + w, 2 + 2 * u + 2 * w), -e, e, -e, e, 14, 14, maille=(14, 14),
              couleur="otGreen", tmin=22, tmax=40, trait="otGreenDark!60", bord="otGreenDark", opacite=0.82, ep=0.4)
    v.point((1.0, 1.0, 2.0), "otInk", 2.2)
    v.axe((0, 0, 0), (0, 0, 4.4), "$z$", "south")
    x0, x1, y0, y1 = v.boite()
    v.brut("\\node[noteF,anchor=north] at " + _p((x0 + x1) / 2, y0 - 0.1)
           + " {le paraboloïde $z = x^2 + y^2$ et, en vert,\\\\son plan tangent $z = 2x + 2y - 2$\\\\au point $(1, 1, 2)$};")
    return v.code()


FIGURES["c_plan_tangent"] = _plan_tangent()


# --- 9. la pente dans la direction u : projection du gradient
DIR_PHI, DIR_NG, DIR_TH = 12.0, 2.4, 56.0


def _directions():
    s = []
    phi, th = math.radians(DIR_PHI), math.radians(DIR_PHI + DIR_TH)
    gvec = (DIR_NG * math.cos(phi), DIR_NG * math.sin(phi))
    u = (math.cos(th), math.sin(th))
    proj = DIR_NG * math.cos(math.radians(DIR_TH))
    hpt = mul(proj, u)
    n = unit(gvec)
    t = (-n[1], n[0])
    # ligne de niveau : arc de cercle tangent en a à la direction t, courbé vers l’arrière
    Rn = 2.3
    centre = mul(-Rn, n)
    a0 = math.degrees(math.atan2(n[1], n[0]))
    s.append("\\draw[otNavy!55,line width=1pt] " + _p(centre[0] + Rn * math.cos(math.radians(a0 - 33)),
                                                    centre[1] + Rn * math.sin(math.radians(a0 - 33)))
             + " arc[start angle=" + _n(a0 - 33) + ",end angle=" + _n(a0 + 33) + ",radius=" + _n(Rn) + "cm];")
    haut = add(centre, (Rn * math.cos(math.radians(a0 + 33)), Rn * math.sin(math.radians(a0 + 33))))
    s.append("\\draw[pointille] " + _p(*mul(-1.25, t)) + " -- " + _p(*mul(1.15, t)) + ";")
    s.append("\\draw[otGreenDark,line width=2.8pt,opacity=0.5] (0,0) -- " + _p(*hpt) + ";")
    s.append("\\draw[pointille] " + _p(*gvec) + " -- " + _p(*hpt) + ";")
    s.append(angle_droit_2d(hpt, sub((0, 0), hpt), sub(gvec, hpt), 0.14))
    s.append("\\draw[vecN] (0,0) -- " + _p(*gvec) + ";")
    s.append("\\draw[vecO] (0,0) -- " + _p(*u) + ";")
    s.append("\\draw[otMuted,line width=0.6pt] " + _p(0.48 * math.cos(phi), 0.48 * math.sin(phi))
             + " arc[start angle=" + _n(DIR_PHI) + ",end angle=" + _n(DIR_PHI + DIR_TH) + ",radius=0.48cm];")
    tm = math.radians(DIR_PHI + DIR_TH / 2)
    s.append("\\node[labs,text=otMuted] at " + _p(0.7 * math.cos(tm), 0.7 * math.sin(tm)) + " {$\\theta$};")
    s.append("\\fill[otInk] (0,0) circle (1.6pt);")
    s.append("\\node[labs,anchor=north west] at (0.06,-0.06) {$a$};")
    s.append("\\node[labs,text=otNavy,anchor=west] at " + _p(gvec[0] + 0.05, gvec[1]) + " {$\\nabla f(a)$};")
    s.append("\\node[labs,text=otOrange!80!black,anchor=east] at " + _p(u[0] - 0.07, u[1] - 0.12) + " {$u$};")
    s.append("\\node[labs,text=otGreenDark,anchor=south] at " + _p(hpt[0], hpt[1] + 0.08) + " {$D_u f(a)$};")
    bas = mul(-1.25, t)
    s.append("\\node[noteF,anchor=north] at " + _p(bas[0], bas[1] - 0.05) + " {pente nulle};")
    s.append("\\node[noteN,anchor=south east] at " + _p(haut[0] - 0.02, haut[1] + 0.02) + " {ligne\\\\de niveau};")
    s.append("\\node[noteF,anchor=north] at (0.9,-1.65) {$D_u f(a) = \\|\\nabla f(a)\\|\\cos\\theta$ :\\\\l’ombre du gradient sur la direction $u$};")
    return tikz("\n".join(s))


FIGURES["c_directions"] = _directions()


# --- 10. la règle de la chaîne sur une carte
def CH_gamma(t):
    return (t, 0.7 - 0.08 * t * t)


def CH_vit(t):
    return (1.0, -0.16 * t)


CH_T1 = 1.1


def _chaine():
    c = Carte(1.5, -1.8, 1.8, -0.35, 1.75)
    c.clip(-1.8, 1.8, -0.35, 1.75)
    for cc in (0.25, 0.49, 1.0, 1.7, 2.6):
        r = math.sqrt(cc)
        st = "otNavy!75,line width=0.85pt" if cc == 0.49 else "nivP"
        c.brut("\\draw[" + st + "] (0,0) circle (" + _n(1.5 * r) + ");")
    c.fin_clip()
    c.brut("\\draw[otRule,line width=0.5pt] " + c.P(-1.8, -0.35) + " rectangle " + c.P(1.8, 1.75) + ";")
    c.param(lambda t: CH_gamma(t)[0], lambda t: CH_gamma(t)[1], -1.75, 1.75, "otInk,line width=1.3pt")
    # au point le plus bas du chemin : vitesse tangente à la ligne de niveau
    p0 = CH_gamma(0.0)
    c.fleche(p0, CH_vit(0.0), "vecO", 0.5)
    c.fleche(p0, (2 * p0[0], 2 * p0[1]), "vecN", 0.38)
    c.angle_droit(p0, (1, 0), (0, 1), 0.13)
    c.point(*p0, "otInk", 1.9)
    # en t1 : le gradient et la vitesse font un angle aigu
    p1 = CH_gamma(CH_T1)
    c.fleche(p1, CH_vit(CH_T1), "vecO", 0.5)
    c.fleche(p1, (2 * p1[0], 2 * p1[1]), "vecN", 0.38)
    c.point(*p1, "otInk", 1.9)
    c.texte(0, -0.45, "chemin $\\gamma$ en noir ; en orange,\\\\la vitesse $\\gamma'(t)$ ; en bleu, le gradient\\\\$\\nabla f(\\gamma(t))$. La dérivée de l’altitude\\\\est leur produit scalaire ; il est nul\\\\au point le plus bas du chemin", "noteF", "north")
    return c.code()


FIGURES["c_chaine"] = _chaine()


# --- 11. le gradient de W, orthogonal aux lignes de niveau
NG_POINTS = [(1.2616, 0.0), (-0.6389, 0.0), (0.0, 0.7071), (1.0, 0.8367), (-1.0, -0.8367), (1.3171, 0.4),
             (-1.2, 0.898)]
NG_K = 0.1


def _niveau_gradient():
    c = Carte(1.6, -1.7, 1.7, -1.15, 1.15)
    c.brut("\\draw[otRule,line width=0.5pt] " + c.P(-1.7, -1.15) + " rectangle " + c.P(1.7, 1.15) + ";")
    c.niveaux(W, [0.1, 0.35, 0.7, 1.0, 1.5, 2.2, 3.0], "nivP", n=420)
    for (x, y) in NG_POINTS:
        g = gradW(x, y)
        c.fleche((x, y), g, "otGreenDark,line width=1.05pt,-{Stealth[length=1.8mm]}", NG_K)
        c.point(x, y, "otGreenDark", 1.4)
    for (x, y) in ((-1, 0), (1, 0), (0, 0)):
        c.point(x, y, "otInk", 1.9)
    c.texte(0, -1.25, "en vert : $\\nabla W$, orthogonal aux\\\\lignes de niveau, plus long là où elles\\\\sont serrées ; il s’annule aux trois\\\\points noirs", "noteF", "north")
    return c.code()


FIGURES["c_niveau_gradient"] = _niveau_gradient()


# --- 12. la tangente à la ligne de niveau x^y = 2 en (2, 1)
TN_GRAD = (1.0, 2 * math.log(2))
TN_PENTE = -1 / (2 * math.log(2))


def _tangente_niveau():
    c = Carte(1.4, 0.0, 3.6, 0.0, 2.7)
    c.axes("$x$", "$y$", -0.15, 3.85, -0.15, 2.95)
    c.gradx([(1, "1"), (2, "2"), (3, "3")])
    c.grady([(1, "1"), (2, "2")])
    c.clip(0.02, 3.6, 0.06, 2.7)
    c.niveaux(lambda x, y: np.where(x > 0, np.power(np.abs(x), y), np.nan), [0.5, 1.5, 3.0, 4.5], "nivP",
              n=420, xr=(0.02, 3.6), yr=(0.06, 2.7))
    c.niveaux(lambda x, y: np.where(x > 0, np.power(np.abs(x), y), np.nan), [2.0], "otNavy,line width=1.1pt",
              n=420, xr=(0.02, 3.6), yr=(0.06, 2.7))
    c.fin_clip()
    c.seg((1.0, 0.06), (1.0, 2.7), "nivP")
    x0, x1 = 1.15, 2.95
    c.seg((x0, 1 + TN_PENTE * (x0 - 2)), (x1, 1 + TN_PENTE * (x1 - 2)), "otGreenDark,line width=1pt,dash pattern=on 4pt off 2pt")
    c.fleche((2.0, 1.0), TN_GRAD, "vecV", 0.42)
    c.angle_droit((2.0, 1.0), TN_GRAD, (1.0, TN_PENTE), 0.14)
    c.point(2.0, 1.0, "otInk", 2.0)
    for cc, lab in ((1.5, "1{,}5"), (2.0, "2"), (3.0, "3"), (4.5, "4{,}5")):
        c.texte(3.6, math.log(cc) / math.log(3.6), "$" + lab + "$", "labs,text=otNavy", "west")
    c.texte(1.0, 2.7, "$1$", "labs,text=otNavy", "south")
    c.texte(0.5 ** (1 / 2.7), 2.7, "$0{,}5$", "labs,text=otNavy", "south east")
    c.texte(2.0 + 0.42 * TN_GRAD[0], 1.0 + 0.42 * TN_GRAD[1], "$\\nabla f(2, 1)$", "labs,text=otGreenDark", "south west")
    c.texte(1.8, -0.35, "lignes de niveau de $x^y$ (valeurs à droite) ;\\\\en vert : la tangente en $(2, 1)$ à la ligne\\\\de niveau $2$, orthogonale au gradient", "noteF", "north")
    return c.code()


FIGURES["c_tangente_niveau"] = _tangente_niveau()


# --- 13. coordonnées polaires
PO_R, PO_TH = 2.9, 35.0


def _polaires():
    s = []
    th = math.radians(PO_TH)
    M = (PO_R * math.cos(th), PO_R * math.sin(th))
    ur = (math.cos(th), math.sin(th))
    ut = (-math.sin(th), math.cos(th))
    s.append("\\draw[axe] (-0.3,0) -- (3.9,0);")
    s.append("\\draw[axe] (0,-0.3) -- (0,2.9);")
    s.append("\\node[labs,text=otMuted,anchor=west] at (3.9,0) {$x$};")
    s.append("\\node[labs,text=otMuted,anchor=south] at (0,2.9) {$y$};")
    s.append("\\draw[pointille] " + _p(PO_R, 0) + " arc[start angle=0,end angle=72,radius=" + _n(PO_R) + "cm];")
    s.append("\\draw[pointille] " + _p(*M) + " -- " + _p(M[0], 0) + ";")
    s.append("\\draw[pointille] " + _p(*M) + " -- " + _p(0, M[1]) + ";")
    s.append("\\draw[otNavy,line width=0.9pt] (0,0) -- " + _p(*M) + ";")
    s.append("\\draw[otMuted,line width=0.6pt] (0.7,0) arc[start angle=0,end angle=" + _n(PO_TH) + ",radius=0.7cm];")
    s.append("\\node[labs,text=otMuted] at " + _p(0.95 * math.cos(th / 2), 0.95 * math.sin(th / 2)) + " {$\\theta$};")
    s.append("\\draw[vecO] " + _p(*M) + " -- " + _p(*add(M, mul(0.95, ur))) + ";")
    s.append("\\draw[vecV] " + _p(*M) + " -- " + _p(*add(M, mul(0.95, ut))) + ";")
    s.append(angle_droit_2d(M, ur, ut, 0.14))
    s.append("\\fill[otInk] " + _p(*M) + " circle (1.7pt);")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\node[labs,anchor=north east] at (-0.03,-0.03) {$O$};")
    s.append("\\node[labs,anchor=north west] at " + _p(M[0] + 0.08, M[1] - 0.06) + " {$M$};")
    s.append("\\node[labs,text=otNavy,anchor=south east] at " + _p(M[0] * 0.5 - 0.02, M[1] * 0.5 + 0.06) + " {$r$};")
    pr = add(M, mul(0.95, ur))
    s.append("\\node[labs,text=otOrange!80!black,anchor=west] at " + _p(pr[0] + 0.03, pr[1]) + " {$u_r$};")
    pt_ = add(M, mul(0.95, ut))
    s.append("\\node[labs,text=otGreenDark,anchor=south] at " + _p(pt_[0], pt_[1] + 0.03) + " {$u_\\theta$};")
    s.append("\\node[grad,anchor=north] at " + _p(M[0], -0.08) + " {$r\\cos\\theta$};")
    s.append("\\node[grad,anchor=east] at " + _p(-0.08, M[1]) + " {$r\\sin\\theta$};")
    s.append("\\node[noteF,anchor=north] at (1.8,-0.55) {$\\frac{\\partial g}{\\partial r} = \\langle \\nabla f, u_r \\rangle$ : pente radiale ;\\\\$\\frac{\\partial g}{\\partial \\theta} = r\\,\\langle \\nabla f, u_\\theta \\rangle$ : le long du cercle};")
    return tikz("\n".join(s))


FIGURES["c_polaires"] = _polaires()


# --- 14. l’ouvert compte : ∂f/∂x = 0 sans que f ne dépende que de y
def _edp_ouvert():
    c = Carte(1.0, -2.2, 2.2, -1.5, 2.1)
    c.remplir([(0, 0), (2.2, 0), (2.2, 2.1), (0, 2.1)], "remplN")
    c.axes("$x$", "$y$", -2.2, 2.35, -1.5, 2.25)
    c.seg((0, 0), (0, 2.1), "otOrange!85!black,line width=2.2pt")
    c.pointv(0, 0, ORANGE, 2.3)
    c.seg((-2.0, 1.0), (2.0, 1.0), "pointille")
    c.point(-1.0, 1.0, "otInk", 1.9)
    c.point(1.0, 1.0, "otInk", 1.9)
    c.texte(-1.0, 1.08, "$f(-1, 1) = 0$", "labs", "south")
    c.texte(1.0, 1.08, "$f(1, 1) = 1$", "labs", "south")
    c.texte(1.15, 0.45, "$f = y^2$", "lab,text=otNavy", "center")
    c.texte(-1.25, -0.8, "$f = 0$", "lab,text=otMuted", "center")
    c.texte(1.15, -0.8, "$f = 0$", "lab,text=otMuted", "center")
    c.texte(0, -1.6, "en orange : la demi-droite retirée ;\\\\la droite $y = 1$ rencontre $U$\\\\en deux morceaux", "noteF", "north")
    return c.code()


FIGURES["c_edp_ouvert"] = _edp_ouvert()


# --- 15. sur un carré fermé, le maximum peut être au bord sans gradient nul
def _bord():
    c = Carte(2.4, -0.25, 1.6, -0.25, 1.45)
    c.remplir([(0, 0), (1, 0), (1, 1), (0, 1)], "remplN")
    for k in range(1, 8):
        cc = 0.25 * k
        pts = []
        for (x, y) in ((cc, 0), (0, cc), (cc - 1, 1), (1, cc - 1)):
            if -1e-9 <= x <= 1 + 1e-9 and -1e-9 <= y <= 1 + 1e-9:
                pts.append((x, y))
        pts = sorted(set((round(x, 6), round(y, 6)) for x, y in pts))
        if len(pts) >= 2:
            c.seg(pts[0], pts[-1], "nivP")
    c.poly([(0, 0), (1, 0), (1, 1), (0, 1)], "otNavy,line width=1pt")
    c.axes("$x$", "$y$", -0.2, 1.55, -0.2, 1.4)
    c.gradx([(1, "1")])
    c.grady([(1, "1")])
    c.fleche((1, 1), (1, 1), "vecO", 0.32)
    c.point(1, 1, "otInk", 2.0)
    c.texte(1.32, 1.32, "$\\nabla g(1, 1)$", "labs,text=otOrange!80!black", "west")
    c.texte(0.55, -0.35, "$g(x, y) = x + y$ sur le carré $K$ :\\\\maximum $2$ en $(1, 1)$, point du bord,\\\\où le gradient n’est pas nul", "noteF", "north")
    return c.code()


FIGURES["c_bord"] = _bord()


# --- 16. le col de x² − y² : surface et carte
def _col():
    v = Vue(az=30, el=27, s=1.5, zs=0.5)
    R0 = 1.3
    g = v.surface(lambda r, t: (r * math.cos(t), r * math.sin(t), S2(r * math.cos(t), r * math.sin(t))),
                  0.0, R0, 0.0, 2 * math.pi, 14, 64, maille=(2, 4), bords=(False, True, False, False))
    rs = [R0 * k / 60 for k in range(61)]
    for ang in (math.pi / 4, 3 * math.pi / 4, 5 * math.pi / 4, 7 * math.pi / 4):
        v.ligne_sur(g, [(r, ang) for r in rs], "otOrange!85!black,line width=1.05pt")
    v.point_sur(g, 0.0, 0.0, "otInk", 2.2)
    c = Carte(1.3, -1.3, 1.3, -1.3, 1.3)
    c.brut("\\draw[otRule,line width=0.5pt] " + c.P(-1.3, -1.3) + " rectangle " + c.P(1.3, 1.3) + ";")
    c.niveaux(S2, [-1.2, -0.7, -0.25, 0.25, 0.7, 1.2], "nivP", n=300)
    c.seg((-1.3, -1.3), (1.3, 1.3), "otOrange!85!black,line width=0.95pt")
    c.seg((-1.3, 1.3), (1.3, -1.3), "otOrange!85!black,line width=0.95pt")
    c.point(0, 0, "otInk", 2.0)
    c.texte(0, -1.4, "lignes de niveau : hyperboles $x^2 - y^2 = c$ ;\\\\en orange, le niveau $0$ : deux droites\\\\qui se croisent au col", "noteF", "north")
    empiler(v, c, 0.55)
    return v.code()


FIGURES["c_col"] = _col()


# --- 17. l’étude complète de F(x, y) = x⁴ + y⁴ − 4xy
def _etude_F():
    c = Carte(1.45, -1.9, 1.9, -1.9, 1.9)
    c.brut("\\draw[otRule,line width=0.5pt] " + c.P(-1.9, -1.9) + " rectangle " + c.P(1.9, 1.9) + ";")
    c.niveaux(F4, [-1.85, -1.5, -1.0, -0.4], "niv", n=420)
    c.niveaux(F4, [1.5, 4.0, 8.0], "nivP", n=420)
    c.niveaux(F4, [0.0], "otOrange!85!black,line width=0.95pt", n=420)
    c.seg((-1.9, 0), (1.9, 0), "otMuted!60,line width=0.4pt")
    c.seg((0, -1.9), (0, 1.9), "otMuted!60,line width=0.4pt")
    c.point(1, 1, "otNavy", 2.2)
    c.point(-1, -1, "otNavy", 2.2)
    c.point(0, 0, ORANGE, 2.2)
    c.texte(1.9, 0, "$x$", "labs,text=otMuted", "west")
    c.texte(0, 1.9, "$y$", "labs,text=otMuted", "south")
    c.texte(0, -2.0, "points bleus : minimums globaux $\\pm(1, 1)$,\\\\où $F = -2$ ; point orange : col ;\\\\en orange, la ligne de niveau $0$", "noteF", "north")
    return c.code()


FIGURES["c_etude_F"] = _etude_F()


# --- 18. l’aire maximale : h = xy(1 − x − y) sur le triangle fermé
def _triangle_heron():
    c = Carte(4.4, -0.08, 1.2, -0.08, 1.12)
    c.remplir([(0, 0), (1, 0), (0, 1)], "remplN")
    c.niveaux(lambda x, y: np.where((x >= 0) & (y >= 0) & (x + y <= 1), H3(x, y), np.nan),
              [0.004, 0.012, 0.022, 0.031], "niv", n=420, xr=(0, 1), yr=(0, 1))
    c.poly([(0, 0), (1, 0), (0, 1)], "otNavy,line width=1pt")
    c.axes("$x$", "$y$", -0.06, 1.2, -0.06, 1.12)
    c.gradx([(1 / 3, "$\\frac{1}{3}$"), (1, "1")])
    c.grady([(1 / 3, "$\\frac{1}{3}$"), (1, "1")])
    c.seg((1 / 3, 0), (1 / 3, 1 / 3), "pointille")
    c.seg((0, 1 / 3), (1 / 3, 1 / 3), "pointille")
    c.point(1 / 3, 1 / 3, "otGreenDark", 2.3)
    c.texte(0.6, 0.62, "$h = 0$ sur le bord", "noteF", "west")
    c.texte(0.5, -0.2, "lignes de niveau de $h$ dans le triangle $T$ ;\\\\maximum $\\frac{1}{27}$ au point vert $\\left(\\frac{1}{3}, \\frac{1}{3}\\right)$", "noteF", "north")
    return c.code()


FIGURES["c_triangle_heron"] = _triangle_heron()


# =====================================================================
# EXERCICES
# =====================================================================

# --- exercice 1 : f(x, y) = ln(y − x²)
E1_A = (0.0, 1.0)
E1_R = math.sqrt(3) / 2
E1_P = (1 / math.sqrt(2), 0.5)          # point de la parabole le plus proche de a


def _e1_base(remplir=True):
    c = Carte(1.25, -1.8, 1.8, -0.45, 2.95)
    xs = [-1.7 + 3.4 * k / 160 for k in range(161)]
    if remplir:
        c.remplir([(x, x * x) for x in xs] + [(1.7, 2.95), (-1.7, 2.95)], "remplN")
    c.axes("$x$", "$y$", -1.8, 1.95, -0.45, 3.1)
    c.gradx([(-1, "$-1$"), (1, "1")])
    c.grady([(1, "1"), (2, "2")])
    c.courbe(lambda x: x * x, -1.7, 1.7, "bordO")
    c.texte(-1.7, 2.89, "$\\mathcal{P}$", "labs,text=otNavy", "east")
    return c


def _e1_domaine():
    c = _e1_base()
    c.point(*E1_A, "otInk", 2.0)
    c.texte(0.06, 1.0, "$a$", "labs", "south west")
    c.texte(0.9, 2.35, "$U$", "lab,text=otNavy", "center")
    c.texte(0, -0.55, "en pointillés : la parabole $\\mathcal{P}$, exclue de $U$", "noteF", "north")
    return c.code()


FIGURES["e1_domaine"] = _e1_domaine()


def _e1_niveaux():
    c = _e1_base(remplir=False)
    for cc in (-1.0, 0.0, 1.0):
        k = math.exp(cc)
        xm = math.sqrt(2.95 - k)
        c.courbe(lambda x, k=k: x * x + k, -xm, xm, "otGreenDark,line width=1.1pt")
    c.point(1.0, 2.0, "otGreenDark", 2.1)
    c.texte(0.93, 2.06, "$(1, 2)$", "labs,text=otGreenDark", "south east")
    c.texte(0, -0.55, "de bas en haut : $\\mathcal{P}$, puis les\\\\lignes de niveau $L_{-1}$, $L_0$ (par le\\\\point $(1, 2)$) et $L_1$", "noteF", "north")
    return c.code()


FIGURES["e1_niveaux"] = _e1_niveaux()


def _e1_disque():
    c = _e1_base()
    c.brut("\\fill[otGreen!30] " + c.P(*E1_A) + " circle (" + _n(1.25 * E1_R) + ");")
    c.brut("\\draw[otGreenDark,line width=1pt] " + c.P(*E1_A) + " circle (" + _n(1.25 * E1_R) + ");")
    c.courbe(lambda x: x * x, -1.7, 1.7, "bordO")
    c.seg(E1_A, E1_P, "otGreenDark,line width=1pt")
    c.point(*E1_A, "otInk", 2.0)
    c.point(*E1_P, "otGreenDark", 2.2)
    c.point(-E1_P[0], E1_P[1], "otGreenDark", 2.2)
    c.texte(0.0, 1.06, "$a$", "labs", "south")
    c.texte(E1_P[0] + 0.08, E1_P[1] - 0.05, "$p$", "labs,text=otGreenDark", "north west")
    c.texte(0, -0.55, "en vert : la boule $B\\left(a, \\frac{\\sqrt{3}}{2}\\right)$, qui touche $\\mathcal{P}$\\\\aux points $\\left(\\pm\\frac{1}{\\sqrt{2}}, \\frac{1}{2}\\right)$", "noteF", "north")
    return c.code()


FIGURES["e1_disque"] = _e1_disque()


# --- exercice 2 : la demi-sphère z = √(9 − x² − y²)
E2_M = (1.0, 2.0, 2.0)


def _demi_sphere(v):
    return v.surface(lambda ph, t: (3 * math.sin(ph) * math.cos(t), 3 * math.sin(ph) * math.sin(t), 3 * math.cos(ph)),
                     0.0, math.pi / 2, 0.0, 2 * math.pi, 12, 48, maille=(2, 4), bords=(False, True, False, False))


def _e2_hemisphere():
    v = Vue(az=28, el=20, s=0.92, zs=1.0)
    _demi_sphere(v)
    v.axe((0, 0, 0), (0, 0, 4.0), "$z$", "south")
    v.axe((3.0, 0, 0), (4.3, 0, 0), "$x$", "north east")
    v.axe((0, 3.0, 0), (0, 4.2, 0), "$y$", "west")
    v.point(E2_M, "otInk", 2.3)
    v.texte(E2_M, "$M$", "labs,fill=white,inner sep=1pt", "south west", 0.08, 0.06)
    x0, x1, y0, y1 = v.boite()
    v.brut("\\node[noteF,anchor=north] at " + _p((x0 + x1) / 2, y0 - 0.5) + " {la demi-sphère $\\Sigma$ et le point $M = (1, 2, 2)$};")
    return v.code()


FIGURES["e2_hemisphere"] = _e2_hemisphere()


def _e2_plan():
    v = Vue(az=28, el=20, s=0.92, zs=1.0)
    _demi_sphere(v)
    n = unit(E2_M)
    e1 = unit((2.0, -1.0, 0.0))
    e2 = cross(n, e1)
    k = 1.2
    v.surface(lambda a, b: add(E2_M, mul(a, e1), mul(b, e2)), -k, k, -k, k, 12, 12, maille=(12, 12),
              couleur="otGreen", tmin=20, tmax=36, trait="otGreenDark!60", bord="otGreenDark", opacite=0.8, ep=0.4)
    v.axe((0, 0, 0), (0, 0, 4.0), "$z$", "south")
    v.brut("\\draw[otGreenDark,line width=0.9pt,dash pattern=on 3pt off 2pt] " + v.pt((0, 0, 0)) + " -- " + v.pt(E2_M) + ";")
    v.brut("\\draw[vecV] " + v.pt(E2_M) + " -- " + v.pt(add(E2_M, mul(1.1, n))) + ";")
    v.point(E2_M, "otInk", 2.3)
    v.point((0, 0, 0), "otInk", 1.8)
    v.texte((0, 0, 0), "$O$", "labs", "north", 0.0, -0.05)
    x0, x1, y0, y1 = v.boite()
    v.brut("\\node[noteF,anchor=north] at " + _p((x0 + x1) / 2, y0 - 0.1) + " {en vert : le plan tangent\\\\$\\Pi : x + 2y + 2z = 9$ ; la flèche\\\\prolonge le rayon $[OM]$ (en tirets),\\\\orthogonal au plan ; la demi-sphère\\\\est en dessous};")
    return v.code()


FIGURES["e2_plan"] = _e2_plan()


# --- exercice 3 : la colline h(x, y) = 6 − x²/2 − y²
def E3_h(x, y):
    return 6 - x * x / 2 - y * y


E3_A = (2.0, 1.0)
E3_GRAD = (-2.0, -2.0)


def _e3_base():
    c = Carte(0.88, -3.5, 3.5, -2.55, 2.55)
    c.brut("\\draw[otRule,line width=0.5pt] " + c.P(-3.5, -2.55) + " rectangle " + c.P(3.5, 2.55) + ";")
    for cc in (1, 2, 4, 5):
        c.niveaux(E3_h, [float(cc)], "nivP", n=300)
    c.niveaux(E3_h, [3.0], "niv", n=300)
    for cc in (1, 3, 5):
        c.texte(0.0, -math.sqrt(6 - cc), "$" + str(cc) + "$", "grad,fill=white,inner sep=0.6pt", "center")
    c.point(0, 0, "otInk", 1.9)
    c.texte(0.08, 0.06, "$S$", "labs,fill=white,inner sep=0.6pt", "south west")
    c.point(*E3_A, "otInk", 2.0)
    c.texte(E3_A[0] + 0.1, E3_A[1] + 0.08, "$A$", "labs,fill=white,inner sep=0.6pt", "south west")
    c.brut("\\draw[otMuted,line width=0.6pt,-{Stealth[length=1.8mm]}] " + c.P(-3.35, -2.4) + " -- " + c.P(-2.85, -2.4) + ";")
    c.brut("\\draw[otMuted,line width=0.6pt,-{Stealth[length=1.8mm]}] " + c.P(-3.35, -2.4) + " -- " + c.P(-3.35, -1.9) + ";")
    c.texte(-2.85, -2.4, "$x$", "grad", "west")
    c.texte(-3.35, -1.9, "$y$", "grad", "south")
    return c


def _e3_carte():
    c = _e3_base()
    c.texte(0, -2.7, "lignes de niveau de $h$, de $1$ à $5$ hm\\\\(valeurs $1$, $3$, $5$ inscrites)", "noteF", "north")
    return c.code()


FIGURES["e3_carte"] = _e3_carte()


def _e3_pentes():
    c = _e3_base()
    t = (1.0, -1.0)
    c.seg((E3_A[0] - 1.2, E3_A[1] + 1.2), (E3_A[0] + 1.2, E3_A[1] - 1.2), "otGreenDark,line width=0.9pt,dash pattern=on 4pt off 2pt")
    uS = unit((-2.0, -1.0))
    c.fleche(E3_A, uS, "vecO", 1.25)
    c.fleche(E3_A, E3_GRAD, "vecV", 0.62)
    c.angle_droit(E3_A, E3_GRAD, t, 0.15)
    c.point(*E3_A, "otInk", 2.0)
    c.texte(E3_A[0] + 0.62 * E3_GRAD[0], E3_A[1] + 0.62 * E3_GRAD[1] - 0.05, "$\\nabla h(A)$", "labs,text=otGreenDark,fill=white,inner sep=0.8pt", "north")
    c.texte(0, -2.7, "en vert : $\\nabla h(A)$ et la tangente\\\\à la ligne de niveau ; en orange :\\\\la direction du sommet", "noteF", "north")
    return c.code()


FIGURES["e3_pentes"] = _e3_pentes()


def _e3_chemin():
    c = _e3_base()
    c.courbe(lambda x: x * x / 4, 0.0, 2.0, "otGreenDark,line width=1.3pt")
    xm = 1.15
    c.fleche((xm, xm * xm / 4), (-1.0, -xm / 2), "otGreenDark,line width=1.2pt,-{Stealth[length=2.4mm]}", 0.08)
    c.texte(0, -2.7, "en vert : le chemin de plus forte montée,\\\\arc de la parabole $y = \\frac{x^2}{4}$ de $A$ vers $S$", "noteF", "north")
    return c.code()


FIGURES["e3_chemin"] = _e3_chemin()


# --- exercice 4 : f(x, y) = x³ − 3x + y² − 2y
def E4_f(x, y):
    return x ** 3 - 3 * x + y * y - 2 * y


def _e4_carte():
    c = Carte(1.2, -2.6, 2.2, -0.8, 2.8)
    c.brut("\\draw[otRule,line width=0.5pt] " + c.P(-2.6, -0.8) + " rectangle " + c.P(2.2, 2.8) + ";")
    c.niveaux(E4_f, [-2.7, -2.2, -1.4, -0.3], "niv", n=400)
    c.niveaux(E4_f, [2.5, 4.5], "nivP", n=400)
    c.niveaux(E4_f, [1.0], "otOrange!85!black,line width=0.95pt", n=400)
    c.seg((-2.0, -0.8), (-2.0, 2.8), "otNavy,line width=0.8pt,dash pattern=on 1.5pt off 2pt")
    c.point(1, 1, "otGreenDark", 2.3)
    c.point(-1, 1, ORANGE, 2.3)
    c.point(-2, 1, "otNavy", 1.7)
    c.texte(-2.0, 2.8, "$x = -2$", "labs,text=otNavy", "south")
    c.texte(0.2, -0.9, "en vert : $a$, minimum local ($-3$) ;\\\\en orange : le col $b$ et la ligne\\\\de niveau $1$, qui s’y croise ;\\\\pointillés : le bord du demi-plan $\\Pi$", "noteF", "north")
    return c.code()


FIGURES["e4_carte"] = _e4_carte()


# --- exercice 5 : f = xy(x² − y²)/(x² + y²) = (r²/4) sin 4θ
def _e5_secteurs():
    s = []
    R = 1.9
    for k in range(8):
        a0, a1 = 45 * k, 45 * (k + 1)
        st = "otGreen!32" if k % 2 == 0 else "otOrange!30"
        s.append("\\fill[" + st + "] (0,0) -- " + _p(R * math.cos(math.radians(a0)), R * math.sin(math.radians(a0)))
                 + " arc[start angle=" + str(a0) + ",end angle=" + str(a1) + ",radius=" + _n(R) + "cm] -- cycle;")
    for k in range(8):
        a = math.radians(45 * k)
        s.append("\\draw[otMuted,line width=0.5pt] (0,0) -- " + _p(R * math.cos(a), R * math.sin(a)) + ";")
    s.append("\\draw[otMuted,line width=0.6pt] (0,0) circle (" + _n(R) + ");")
    for k in range(8):
        a = math.radians(45 * k + 22.5)
        sg = "+" if k % 2 == 0 else "-"
        col = "otGreenDark" if k % 2 == 0 else "otOrange!80!black"
        s.append("\\node[lab,text=" + col + "] at " + _p(1.25 * math.cos(a), 1.25 * math.sin(a)) + " {$" + sg + "$};")
    s.append("\\draw[axe] (-2.25,0) -- (2.35,0);")
    s.append("\\draw[axe] (0,-2.25) -- (0,2.35);")
    s.append("\\node[labs,text=otMuted,anchor=west] at (2.35,0) {$x$};")
    s.append("\\node[labs,text=otMuted,anchor=south] at (0,2.35) {$y$};")
    s.append("\\fill[otInk] (0,0) circle (1.6pt);")
    s.append("\\node[noteF,anchor=north] at (0,-2.4) {signe de $f = \\frac{r^2}{4}\\sin 4\\theta$ : la surface\\\\est au-dessus du plan tangent $z = 0$\\\\dans les secteurs verts, en dessous\\\\dans les secteurs orange};")
    return tikz("\n".join(s))


FIGURES["e5_secteurs"] = _e5_secteurs()


# --- exercice 6 : le folium de Descartes
def E6_f(x, y):
    return x ** 3 + y ** 3 - 3 * x * y


E6_C2 = 2 ** (1 / 3)
E6_C4 = 4 ** (1 / 3)


def _e6_base():
    c = Carte(1.45, -1.55, 2.25, -1.55, 2.25)
    c.axes("$x$", "$y$", -1.55, 2.4, -1.55, 2.4)
    c.gradx([(1, "1"), (2, "2")])
    c.grady([(1, "1"), (2, "2")])
    c.clip(-1.55, 2.25, -1.55, 2.25)
    c.niveaux(E6_f, [0.0], "otNavy,line width=1.2pt", n=500, pas=0.015)
    c.fin_clip()
    return c


def _e6_folium():
    c = _e6_base()
    c.texte(1.85, 1.85, "$\\mathcal{C}$", "lab,text=otNavy", "center")
    c.texte(0.35, -1.65, "le folium de Descartes : $x^3 + y^3 = 3xy$", "noteF", "north")
    return c.code()


FIGURES["e6_folium"] = _e6_folium()


def _e6_tangentes():
    c = _e6_base()
    c.seg((1.0, 2.0), (2.0, 1.0), "otGreenDark,line width=1.1pt")
    c.seg((E6_C2 - 0.45, E6_C4), (E6_C2 + 0.45, E6_C4), "otGreenDark,line width=1.1pt")
    c.seg((E6_C4, E6_C2 - 0.45), (E6_C4, E6_C2 + 0.45), "otGreenDark,line width=1.1pt")
    c.fleche((1.5, 1.5), (2.25, 2.25), "vecN", 0.2)
    for p in ((1.5, 1.5), (E6_C2, E6_C4), (E6_C4, E6_C2)):
        c.point(*p, "otGreenDark", 2.1)
    c.seg((-0.55, 0), (0.55, 0), "otOrange!85!black,line width=1.6pt")
    c.seg((0, -0.55), (0, 0.55), "otOrange!85!black,line width=1.6pt")
    c.point(0, 0, "otInk", 1.9)
    c.texte(1.95, 1.95, "$\\nabla f$", "labs,text=otNavy", "south west")
    c.texte(0.35, -1.65, "en vert : tangentes en $\\left(\\frac{3}{2}, \\frac{3}{2}\\right)$, $\\big(\\sqrt[3]{2}, \\sqrt[3]{4}\\big)$\\\\et $\\big(\\sqrt[3]{4}, \\sqrt[3]{2}\\big)$ ; en orange : les deux\\\\tangentes au point double $O$", "noteF", "north")
    return c.code()


FIGURES["e6_tangentes"] = _e6_tangentes()


# --- exercice 7 : équations de transport
def _e7_droites():
    c = Carte(0.95, -2.6, 2.6, -2.0, 2.0)
    c.clip(-2.6, 2.6, -2.0, 2.0)
    for cc in range(-4, 5):
        c.seg((-3.0, -3.0 - cc), (3.0, 3.0 - cc), "otGreenDark,line width=0.9pt" if cc != 0 else "otGreenDark,line width=1.3pt")
    c.fin_clip()
    c.axes("$x$", "$y$", -2.6, 2.75, -2.0, 2.15)
    c.fleche((-1.0, 0.6), (1.0, 1.0), "vecN", 0.8)
    c.texte(-1.0 + 0.8, 0.6 + 0.8, "$(1, 1)$", "labs,text=otNavy,fill=white,inner sep=0.8pt", "south east")
    c.texte(0, -2.1, "$f(x, y) = \\varphi(x - y)$ est constante sur chaque\\\\droite $x - y = c$, de direction $(1, 1)$", "noteF", "north")
    return c.code()


FIGURES["e7_droites"] = _e7_droites()


def _e7_profils():
    c = Carte(0.72, -3.0, 5.4, 0.0, 1.25, sy=2.3)
    c.axes("$x$", "", -3.0, 5.6, 0.0, 1.3)
    c.gradx([(-2, "$-2$"), (2, "2"), (4, "4")])
    c.grady([(1, "1")])
    for y0, st in ((0, "otNavy,line width=1.2pt"), (1, "otGreenDark!65,line width=1.2pt"), (2, "otGreenDark,line width=1.2pt")):
        c.courbe(lambda x, y0=y0: 1 / (1 + (x - y0) ** 2), -3.0, 5.4, st)
    c.texte(1.2, -0.3, "le profil $x \\mapsto f(x, y)$ à l’instant $y = 0$ (bleu),\\\\$y = 1$ (vert clair), $y = 2$ (vert) :\\\\la bosse avance à la vitesse $1$", "noteF", "north")
    return c.code()


FIGURES["e7_profils"] = _e7_profils()


# --- exercice 8 : la plaque circulaire
def E8_T(x, y):
    return x * x + 2 * y * y - x


E8_MAX = (-0.5, math.sqrt(3) / 2)


def _e8_base():
    c = Carte(2.1, -1.35, 1.35, -1.25, 1.25)
    c.brut("\\fill[otSky] (0,0) circle (" + _n(2.1) + ");")
    return c


def _e8_plaque():
    c = _e8_base()
    c.brut("\\draw[otNavy,line width=1pt] (0,0) circle (" + _n(2.1) + ");")
    c.axes("$x$", "$y$", -1.35, 1.45, -1.25, 1.35)
    c.texte(1.03, -0.04, "$1$", "grad", "north west")
    c.texte(-1.03, -0.04, "$-1$", "grad", "north east")
    c.texte(-0.04, 1.03, "$1$", "grad", "south east")
    c.point(0, 0, "otInk", 1.7)
    c.texte(-0.03, -0.03, "$O$", "labs", "north east")
    c.texte(0.55, 0.55, "$D$", "lab,text=otNavy", "center")
    return c.code()


FIGURES["e8_plaque"] = _e8_plaque()


def _e8_isothermes():
    c = _e8_base()
    c.brut("\\begin{scope}\\clip (0,0) circle (" + _n(2.1) + ");")
    c.niveaux(E8_T, [-0.15, 0.1, 0.45, 0.9, 1.4, 1.9], "nivP", n=360, xr=(-1.05, 1.05), yr=(-1.05, 1.05))
    c.brut("\\end{scope}")
    c.brut("\\draw[otNavy,line width=1pt] (0,0) circle (" + _n(2.1) + ");")
    c.axes("$x$", "$y$", -1.35, 1.45, -1.25, 1.35)
    g = (2 * E8_MAX[0] - 1, 4 * E8_MAX[1])
    c.fleche(E8_MAX, g, "vecV", 0.1)
    c.fleche((E8_MAX[0], -E8_MAX[1]), (g[0], -g[1]), "vecV", 0.1)
    c.point(0.5, 0, "otGreenDark", 2.3)
    c.point(*E8_MAX, "otGreenDark", 2.3)
    c.point(E8_MAX[0], -E8_MAX[1], "otGreenDark", 2.3)
    c.point(1, 0, ORANGE, 2.1)
    c.texte(0, -1.35, "isothermes ; en vert : le point le plus froid\\\\$\\left(\\frac{1}{2}, 0\\right)$ ($T = -\\frac{1}{4}$) et les plus chauds\\\\$\\left(-\\frac{1}{2}, \\pm\\frac{\\sqrt{3}}{2}\\right)$ ($T = \\frac{9}{4}$), avec le gradient ;\\\\en orange : $(1, 0)$, minimum sur le bord", "noteF", "north")
    return c.code()


FIGURES["e8_isothermes"] = _e8_isothermes()


# --- exercice 9 : x²y / (x⁴ + y²), constante sur les paraboles y = mx²
E9_M = [(0.5, "0{,}4"), (1.0, "\\tfrac{1}{2}"), (2.0, "0{,}4"), (-0.5, "-0{,}4"), (-1.0, "-\\tfrac{1}{2}"),
        (-2.0, "-0{,}4")]


def _e9_paraboles():
    Y1 = 1.75
    c = Carte(1.25, -2.0, 2.0, -Y1, Y1)
    c.seg((-1.5, -1.5), (1.5, 1.5), "otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt")
    c.seg((-1.5, 1.5), (1.5, -1.5), "otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt")
    for m, lab in E9_M:
        xm = math.sqrt(Y1 / abs(m))
        xm = min(xm, 2.0)
        if m == 1.0:
            st, col = "otGreenDark,line width=1.25pt", "otGreenDark"
        elif m > 0:
            st, col = "otNavy,line width=0.9pt", "otNavy"
        else:
            st, col = "otOrange!85!black,line width=0.9pt", "otOrange!80!black"
        c.courbe(lambda x, m=m: m * x * x, -xm, xm, st, n=120)
        yb = m * xm * xm
        xe = xm if (m > 0 or m == -1.0) else -xm
        if abs(yb) >= Y1 - 1e-6:
            c.texte(xe, yb, "$" + lab + "$", "labs,text=" + col, "south" if m > 0 else "north")
        else:
            c.texte(xe, yb, "$" + lab + "$", "labs,text=" + col, "west" if m > 0 else "east")
    c.brut("\\draw[otInk,fill=white,line width=0.8pt] (0,0) circle (2.2pt);")
    c.texte(0, -Y1 - 0.42, "valeur de $f$ sur la parabole $y = mx^2$\\\\privée de $O$ : $\\frac{m}{1 + m^2}$ ; en vert,\\\\$y = x^2$, où $f = \\frac{1}{2}$ ; en pointillés,\\\\deux droites où $f$ tend vers $0$", "noteF", "north")
    return c.code()


FIGURES["e9_paraboles"] = _e9_paraboles()


# --- exercice 10 : fonctions homogènes
def E10_f1(x, y):
    return x ** 3 / (x * x + y * y)


E10_P1 = (1.2, -1.2 * math.sqrt(0.2))      # sur la ligne de niveau 1
E10_P2 = (2.4, -2.4 * math.sqrt(0.2))      # son image par l’homothétie de rapport 2 : niveau 2


def _e10_niveaux():
    c = Carte(1.15, -2.5, 2.5, -1.85, 1.85)
    c.brut("\\draw[otRule,line width=0.5pt] " + c.P(-2.5, -1.85) + " rectangle " + c.P(2.5, 1.85) + ";")
    c.niveaux(E10_f1, [0.5, 1.0, 1.5, 2.0], "niv", n=420)
    c.niveaux(E10_f1, [-0.5, -1.0, -1.5, -2.0], "otOrange!80!black,line width=0.75pt", n=420)
    c.seg((0, -1.85), (0, 1.85), "otMuted,line width=0.6pt")
    for cc, lab in ((0.5, "0{,}5"), (1.0, "1"), (1.5, "1{,}5"), (2.0, "2")):
        # extrémité haute de la ligne de niveau c : x²(x/c − 1) = 1,85²
        a_, b_ = cc, 6.0
        for _ in range(80):
            mid = (a_ + b_) / 2
            if mid * mid * (mid / cc - 1) < 1.85 ** 2:
                a_ = mid
            else:
                b_ = mid
        if a_ <= 2.5:
            pos, anc_p, anc_n = (a_, 1.85), "south", "south"
        else:
            pos, anc_p, anc_n = (2.5, 2.5 * math.sqrt(2.5 / cc - 1)), "west", "east"
        c.texte(pos[0], pos[1], "$" + lab + "$", "grad,text=otNavy", anc_p)
        c.texte(-pos[0], pos[1], "$-" + lab + "$", "grad,text=otOrange!80!black", anc_n)
    c.seg((0, 0), E10_P2, "otGreenDark,line width=0.9pt,dash pattern=on 3pt off 2pt")
    c.point(*E10_P1, "otGreenDark", 2.1)
    c.point(*E10_P2, "otGreenDark", 2.1)
    c.point(0, 0, "otInk", 1.8)
    c.texte(0, -1.95, "lignes de niveau de $f_1$ (valeurs inscrites) ;\\\\la ligne $2$ est l’image de la ligne $1$ par\\\\l’homothétie de centre $O$ et de rapport $2$\\\\(points verts) ; niveau $0$ : l’axe des $y$", "noteF", "north")
    return c.code()


FIGURES["e10_niveaux"] = _e10_niveaux()


def _e10_pentes():
    c = Carte(1.55, 0.0, math.pi, -1.15, 1.15, sy=1.35)
    c.axes("$\\theta$", "", -0.1, 3.45, -1.2, 1.3)
    c.brut("\\draw[otMuted,line width=0.5pt] " + c.P(math.pi / 2, 0) + " ++(0,-0.05) -- ++(0,0.1);")
    c.brut("\\draw[otMuted,line width=0.5pt] " + c.P(math.pi, 0) + " ++(0,-0.05) -- ++(0,0.1);")
    c.texte(math.pi / 2 - 0.03, -0.06, "$\\frac{\\pi}{2}$", "grad", "north east")
    c.texte(math.pi, 0.06, "$\\pi$", "grad", "south west")
    c.grady([(1, "1"), (-1, "$-1$")])
    c.courbe(math.cos, 0.0, math.pi, "otOrange!85!black,line width=1.1pt,dash pattern=on 4pt off 2pt")
    c.courbe(lambda t: math.cos(t) ** 3, 0.0, math.pi, "otNavy,line width=1.25pt")
    c.texte(math.pi / 2, -1.3, "en bleu : la pente de $g$ en $O$ dans\\\\la direction $(\\cos\\theta, \\sin\\theta)$ : $\\cos^3\\theta$ ; en orange :\\\\$\\cos\\theta$, valeur de $\\big\\langle \\nabla g(0, 0), (\\cos\\theta, \\sin\\theta) \\big\\rangle$\\\\qu’imposerait la classe $\\mathcal{C}^1$", "noteF", "north")
    return c.code()


FIGURES["e10_pentes"] = _e10_pentes()


# --- exercice 11 : coordonnées polaires
E11_TH, E11_R = 38.0, 2.2
E11_A, E11_B = 0.95, 0.75          # composantes de ∇f(M) sur u_r et u_θ (en cm)


def _e11_base():
    s = []
    th = math.radians(E11_TH)
    M = (E11_R * math.cos(th), E11_R * math.sin(th))
    ur = (math.cos(th), math.sin(th))
    ut = (-math.sin(th), math.cos(th))
    s.append("\\draw[axe] (-0.3,0) -- (3.6,0);")
    s.append("\\draw[axe] (0,-0.3) -- (0,3.1);")
    s.append("\\node[labs,text=otMuted,anchor=west] at (3.6,0) {$x$};")
    s.append("\\node[labs,text=otMuted,anchor=south] at (0,3.1) {$y$};")
    s.append("\\draw[pointille] " + _p(E11_R, 0) + " arc[start angle=0,end angle=26,radius=" + _n(E11_R) + "cm];")
    s.append("\\draw[otMuted!80,line width=0.6pt] (0,0) -- " + _p(*M) + ";")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    s.append("\\node[labs,anchor=north east] at (-0.03,-0.03) {$O$};")
    return s, M, ur, ut


def _e11_gradient():
    s, M, ur, ut = _e11_base()
    G = add(M, mul(E11_A, ur), mul(E11_B, ut))
    Pr = add(M, mul(E11_A, ur))
    Pt = add(M, mul(E11_B, ut))
    s.append("\\draw[pointille] " + _p(*G) + " -- " + _p(*Pr) + ";")
    s.append("\\draw[pointille] " + _p(*G) + " -- " + _p(*Pt) + ";")
    s.append("\\draw[otOrange!85!black,line width=1.05pt,-{Stealth[length=2.2mm]}] " + _p(*M) + " -- " + _p(*Pr) + ";")
    s.append("\\draw[otOrange!85!black,line width=1.05pt,-{Stealth[length=2.2mm]}] " + _p(*M) + " -- " + _p(*Pt) + ";")
    s.append("\\draw[vecV] " + _p(*M) + " -- " + _p(*G) + ";")
    s.append(angle_droit_2d(M, ur, ut, 0.14))
    s.append("\\fill[otInk] " + _p(*M) + " circle (1.7pt);")
    s.append("\\node[labs,anchor=north west] at " + _p(M[0] + 0.06, M[1] - 0.08) + " {$M$};")
    s.append("\\node[labs,text=otGreenDark,anchor=south west] at " + _p(G[0] + 0.02, G[1] + 0.02) + " {$\\nabla f(M)$};")
    s.append("\\node[labs,text=otOrange!80!black,anchor=west] at " + _p(Pr[0] + 0.1, Pr[1] - 0.05) + " {$\\frac{\\partial g}{\\partial r}\\,u_r$};")
    s.append("\\node[labs,text=otOrange!80!black,anchor=east] at " + _p(Pt[0] - 0.1, Pt[1] - 0.02) + " {$\\frac{1}{r}\\frac{\\partial g}{\\partial \\theta}\\,u_\\theta$};")
    s.append("\\node[noteF,anchor=north] at (1.65,-0.45) {le gradient se décompose sur la base\\\\orthonormée $(u_r, u_\\theta)$ attachée au point $M$};")
    return tikz("\n".join(s))


FIGURES["e11_gradient"] = _e11_gradient()


def _e11_tour():
    c = Carte(0.7, 0.0, 2 * math.pi, 0.0, 7.6, sy=0.4)
    c.axes("$\\theta$", "", -0.2, 7.0, -0.3, 8.0)
    for v_, t in ((math.pi, "$\\pi$"), (2 * math.pi, "$2\\pi$")):
        c.brut("\\draw[otMuted,line width=0.5pt] " + c.P(v_, 0) + " ++(0,-0.05) -- ++(0,0.1);")
        c.texte(v_, -0.2, t, "grad", "north")
    c.seg((0, 1), (2 * math.pi, 1), "otNavy,line width=0.8pt,dash pattern=on 3pt off 2pt")
    c.courbe(lambda t: 1 + t, 0.0, 2 * math.pi, "otGreenDark,line width=1.3pt")
    c.brut("\\draw[otOrange!85!black,line width=0.8pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] "
           + c.P(2 * math.pi + 0.25, 1) + " -- " + c.P(2 * math.pi + 0.25, 1 + 2 * math.pi) + ";")
    c.texte(2 * math.pi + 0.35, 1 + math.pi, "$2\\pi r^2$", "labs,text=otOrange!80!black", "west")
    c.point(0, 1, "otInk", 2.0)
    c.point(2 * math.pi, 1, "otNavy", 2.0)
    c.point(2 * math.pi, 1 + 2 * math.pi, "otGreenDark", 2.0)
    c.texte(-0.15, 1.0, "$g(r, 0)$", "labs", "east")
    c.texte(2.6, 3.2, "$\\theta \\mapsto r^2\\theta + g(r, 0)$", "labs,text=otGreenDark", "north west")
    c.texte(math.pi, -0.95, "en $\\theta = 2\\pi$, on revient au même\\\\point du plan, mais la valeur a augmenté\\\\de $2\\pi r^2$ : impossible\\\\(ici $r = 1$ et $g(1, 0) = 1$)", "noteF", "north")
    return c.code()


FIGURES["e11_tour"] = _e11_tour()


# --- exercice 12 : le point de Fermat
E12_A, E12_B, E12_C = (-1.0, 0.0), (1.0, 0.0), (0.0, 2.0)
E12_F = (0.0, 1 / math.sqrt(3))
E12_CP = (0.0, -math.sqrt(3))
E12_M = (0.22, 0.72)


def E12_f(x, y):
    return (np.hypot(x - E12_A[0], y - E12_A[1]) + np.hypot(x - E12_B[0], y - E12_B[1])
            + np.hypot(x - E12_C[0], y - E12_C[1]))


def _e12_triangle():
    c = Carte(1.6, -1.35, 1.35, -0.3, 2.3)
    c.poly([E12_A, E12_B, E12_C], "otNavy,line width=1pt")
    for P in (E12_A, E12_B, E12_C):
        c.seg(E12_M, P, "otOrange!85!black,line width=0.9pt")
    for P in (E12_A, E12_B, E12_C, E12_M):
        c.point(*P, "otInk", 1.9)
    c.texte(E12_A[0] - 0.05, E12_A[1], "$A$", "labs", "east")
    c.texte(E12_B[0] + 0.05, E12_B[1], "$B$", "labs", "west")
    c.texte(E12_C[0], E12_C[1] + 0.05, "$C$", "labs", "south")
    c.texte(E12_M[0] + 0.05, E12_M[1] + 0.05, "$M$", "labs", "south west")
    c.texte(0, -0.15, "$f(M) = MA + MB + MC$ : longueur\\\\totale des trois segments orange", "noteF", "north")
    return c.code()


FIGURES["e12_triangle"] = _e12_triangle()


def _e12_angles():
    s = []
    L = 1.2
    angs = (90, 210, 330)
    noms = ("u", "v", "w")
    for a, nm in zip(angs, noms):
        e = (L * math.cos(math.radians(a)), L * math.sin(math.radians(a)))
        s.append("\\draw[vecV] (0,0) -- " + _p(*e) + ";")
        anc = {90: "south", 210: "north east", 330: "north west"}[a]
        s.append("\\node[labs,text=otGreenDark,anchor=" + anc + "] at " + _p(*e) + " {$" + nm + "$};")
    for a in (90, 210):
        s.append("\\draw[otMuted,line width=0.6pt] " + _p(0.42 * math.cos(math.radians(a)), 0.42 * math.sin(math.radians(a)))
                 + " arc[start angle=" + str(a) + ",end angle=" + str(a + 120) + ",radius=0.42cm];")
    s.append("\\node[grad] at " + _p(0.72 * math.cos(math.radians(150)), 0.72 * math.sin(math.radians(150))) + " {$\\frac{2\\pi}{3}$};")
    s.append("\\node[grad] at " + _p(0.72 * math.cos(math.radians(270)), 0.72 * math.sin(math.radians(270))) + " {$\\frac{2\\pi}{3}$};")
    s.append("\\fill[otInk] (0,0) circle (1.5pt);")
    # triangle des vecteurs mis bout à bout
    o = (2.55, -0.55)
    pts = [o]
    cur = o
    for a in (90, 210, 330):
        cur = add(cur, (L * math.cos(math.radians(a)), L * math.sin(math.radians(a))))
        pts.append(cur)
    # on part de o vers le haut (u), puis v, puis w : retour en o
    starts = [pts[0], pts[1], pts[2]]
    ends = [pts[1], pts[2], pts[3]]
    for (a, b), nm, anc in zip(zip(starts, ends), noms, ("west", "north east", "north west")):
        s.append("\\draw[vecV] " + _p(*a) + " -- " + _p(*b) + ";")
        mid = mul(0.5, add(a, b))
        dx_, dy_, anc_ = {"u": (0.07, 0.0, "west"), "v": (-0.06, 0.05, "south east"), "w": (-0.06, -0.05, "north east")}[nm]
        s.append("\\node[labs,text=otGreenDark,anchor=" + anc_ + "] at " + _p(mid[0] + dx_, mid[1] + dy_) + " {$" + nm + "$};")
    s.append("\\node[noteF,anchor=north] at (1.3,-1.25) {trois vecteurs unitaires de somme nulle :\\\\mis bout à bout, ils forment un triangle\\\\équilatéral ; deux à deux, angle $\\frac{2\\pi}{3}$};")
    return tikz("\n".join(s))


FIGURES["e12_angles"] = _e12_angles()


def _e12_fermat():
    c = Carte(1.2, -1.55, 1.55, -1.95, 2.3)
    c.remplir([E12_A, E12_B, E12_CP], "remplO")
    c.poly([E12_A, E12_B, E12_CP], "otOrange!85!black,line width=0.7pt")
    c.seg(E12_F, E12_CP, "otMuted,line width=0.7pt,dash pattern=on 3pt off 2pt")
    c.poly([E12_A, E12_B, E12_C], "otNavy,line width=1pt")
    for P in (E12_A, E12_B, E12_C):
        c.seg(E12_F, P, "otGreenDark,line width=1.2pt")
    for k, (P, Q) in enumerate(((E12_A, E12_B), (E12_B, E12_C), (E12_C, E12_A))):
        a0 = math.degrees(math.atan2(P[1] - E12_F[1], P[0] - E12_F[0]))
        a1 = math.degrees(math.atan2(Q[1] - E12_F[1], Q[0] - E12_F[0]))
        if a1 < a0:
            a1 += 360
        if a1 - a0 > 180:
            a0, a1 = a1, a0 + 360
        c.arc(E12_F, a0, a1, 0.28, "otGreenDark,line width=0.6pt")
    for P in (E12_A, E12_B, E12_C, E12_CP):
        c.point(*P, "otInk", 1.9)
    c.point(*E12_F, "otGreenDark", 2.3)
    c.texte(E12_A[0] - 0.05, E12_A[1], "$A$", "labs", "east")
    c.texte(E12_B[0] + 0.05, E12_B[1], "$B$", "labs", "west")
    c.texte(E12_C[0], E12_C[1] + 0.05, "$C$", "labs", "south")
    c.texte(E12_CP[0], E12_CP[1] - 0.05, "$C'$", "labs,text=otOrange!80!black", "north")
    c.texte(E12_F[0] - 0.36, E12_F[1] + 0.22, "$F$", "labs,text=otGreenDark", "center")
    c.texte(0, -2.15, "en vert : le point $F$ et les trois\\\\segments, à $120^\\circ$ les uns des autres ;\\\\en orange : le triangle équilatéral $ABC'$ ;\\\\$F$ est sur le segment $[CC']$", "noteF", "north")
    return c.code()


FIGURES["e12_fermat"] = _e12_fermat()
