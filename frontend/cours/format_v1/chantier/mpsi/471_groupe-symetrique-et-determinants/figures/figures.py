# -*- coding: utf-8 -*-
"""Figures de la notion 471 « Groupe symétrique et déterminants » (MPSI / MP2I).

Style des livres OptiTAB (livre MPSI, chapitre 14) : objets en bleu marine,
éléments de réponse en vert (otGreenDark), mises en garde en orange.
Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Toutes les données dessinées (permutations, vecteurs, points, matrices) sont
rangées ou calculées en Python ci-dessous : verif_471.py importe ce fichier et
recontrôle chacune d’elles (sympy, énumération de S_n).
Figures de l’espace : projection oblique calculée en Python, arêtes cachées en
pointillés (sommet caché = celui qui est le plus loin de l’observateur).
Largeur visée ≤ 6,6 cm de dessin (≈ 650 à 700 px avec la marge) : taille réelle sur téléphone.
"""
import math

FIGURES = {}

PREAMBULE_EXTRA = r"""
\colorlet{otNavySoft}{otNavy!13}
\colorlet{otGreenSoft}{otGreen!26}
\colorlet{otOrangeSoft}{otOrange!26}
\tikzset{
  axe/.style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
  lab/.style={font=\normalsize,inner sep=1.5pt},
  labs/.style={font=\small,inner sep=1.2pt},
  vecN/.style={otNavy,line width=1.1pt,-{Stealth[length=2.5mm]}},
  vecV/.style={otGreenDark,line width=1.2pt,-{Stealth[length=2.6mm]}},
  vecO/.style={otOrange!85!black,line width=1.1pt,-{Stealth[length=2.5mm]}},
  fl/.style={otMuted,line width=0.7pt,-{Stealth[length=2.2mm]}},
  flN/.style={otNavy,line width=0.85pt,-{Stealth[length=2.3mm]}},
  flV/.style={otGreenDark,line width=1pt,-{Stealth[length=2.4mm]}},
  flO/.style={otOrange!85!black,line width=0.9pt,-{Stealth[length=2.3mm]}},
  pointille/.style={otMuted,line width=0.6pt,dash pattern=on 2.2pt off 1.6pt},
  pointilleV/.style={otGreenDark,line width=0.8pt,dash pattern=on 2.6pt off 1.6pt},
  pointilleO/.style={otOrange!85!black,line width=0.8pt,dash pattern=on 2.6pt off 1.6pt},
  noteF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otMuted,align=center},
  noteV/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otGreenDark,align=center},
  noteO/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otOrange!80!black,align=center},
  noteN/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otNavy,align=center},
  titreF/.style={font=\otMedium\fontsize{9}{11}\selectfont,text=otNavy,align=center},
  boite/.style={draw=otNavy,line width=0.7pt,rounded corners=2pt,fill=white,inner sep=3pt,minimum height=6mm,text=otNavy,font=\otMedium\fontsize{8.5}{10.5}\selectfont,align=center},
  boiteV/.style={draw=otGreenDark,line width=0.9pt,rounded corners=2pt,fill=otGreenSoft,inner sep=3pt,minimum height=6mm,text=otGreenDark,font=\otMedium\fontsize{8.5}{10.5}\selectfont,align=center},
  sommet/.style={circle,draw=otNavy,line width=0.7pt,fill=white,inner sep=0pt,minimum size=5.4mm,font=\small,text=otNavy},
  sommetV/.style={circle,draw=otGreenDark,line width=0.8pt,fill=otGreenSoft,inner sep=0pt,minimum size=5.4mm,font=\small,text=otGreenDark},
  sommetM/.style={circle,draw=otMuted,line width=0.6pt,fill=white,inner sep=0pt,minimum size=5.4mm,font=\small,text=otMuted},
  point/.style={circle,fill=otNavy,inner sep=0pt,minimum size=3.4pt},
}
"""


def _n(v):
    return f"{float(v):.4f}"


def _p(x, y):
    return "(" + _n(x) + "," + _n(y) + ")"


def tikz(corps, opts="line cap=round,line join=round"):
    return "\\begin{tikzpicture}[" + opts + "]\n" + corps + "\n\\end{tikzpicture}"


# =====================================================================
# Permutations (listes 1-indexées : p[i - 1] = p(i))
# =====================================================================
def compose(s, t):
    """s ∘ t (on applique t d’abord)."""
    return [s[t[i] - 1] for i in range(len(t))]


def inverse(s):
    r = [0] * len(s)
    for i, v in enumerate(s, 1):
        r[v - 1] = i
    return r


def de_cycles(cycles, n):
    p = list(range(1, n + 1))
    for c in cycles:
        for k in range(len(c)):
            p[c[k] - 1] = c[(k + 1) % len(c)]
    return p


def cycles_de(p):
    vu, res = set(), []
    for i in range(1, len(p) + 1):
        if i in vu:
            continue
        c, j = [i], p[i - 1]
        vu.add(i)
        while j != i:
            c.append(j)
            vu.add(j)
            j = p[j - 1]
        if len(c) > 1:
            res.append(tuple(c))
    return res


# =====================================================================
# Outils de dessin
# =====================================================================
def boucle(cycle, cx, cy, R, style="sommet", fleche="flN", depart=90.0, nom=""):
    """Un cycle dessiné comme une boucle : sommets sur un cercle, parcourus dans le sens horaire."""
    s = []
    p = len(cycle)
    ids = []
    for k, a in enumerate(cycle):
        ang = math.radians(depart - 360.0 * k / p)
        x, y = cx + R * math.cos(ang), cy + R * math.sin(ang)
        ident = f"{nom}c{a}"
        ids.append(ident)
        s.append("\\node[" + style + "] (" + ident + ") at " + _p(x, y) + " {$" + str(a) + "$};")
    courbe = 22 if p >= 3 else 38
    for k in range(p):
        s.append("\\draw[" + fleche + "] (" + ids[k] + ") to[bend left=" + str(courbe) + "] (" + ids[(k + 1) % p] + ");")
    return s


def fleches_perm(perm, x0, dx, yh, yb, style_fl="fl", couleurs=None, nom="f"):
    """Diagramme sagittal : i (rangée du haut) → perm(i) (rangée du bas)."""
    s = []
    n = len(perm)
    for i in range(1, n + 1):
        x = x0 + (i - 1) * dx
        s.append("\\node[sommet] (" + nom + "h" + str(i) + ") at " + _p(x, yh) + " {$" + str(i) + "$};")
        s.append("\\node[sommet] (" + nom + "b" + str(i) + ") at " + _p(x, yb) + " {$" + str(i) + "$};")
    for i in range(1, n + 1):
        st = style_fl if not couleurs else couleurs.get(i, style_fl)
        s.append("\\draw[" + st + ",shorten <=1pt,shorten >=1pt] (" + nom + "h" + str(i) + ".south) -- ("
                 + nom + "b" + str(perm[i - 1]) + ".north);")
    return s


def grille_cases(x0, y0, valeurs, w=0.5, h=0.5, couleurs=None, police=r"\small", texte=None, bord=True):
    """Tableau de cases (coin supérieur gauche en (x0, y0)) ; valeurs[i][j] : LaTeX sans $ ou None."""
    s = []
    nl, nc = len(valeurs), len(valeurs[0])
    g = 0.025
    for i in range(nl):
        for j in range(nc):
            xa, ya = x0 + j * w + g, y0 - i * h - g
            xb, yb = x0 + (j + 1) * w - g, y0 - (i + 1) * h + g
            c = couleurs[i][j] if couleurs else None
            if c:
                s.append("\\fill[" + c + ",rounded corners=1.2pt] " + _p(xa, ya) + " rectangle " + _p(xb, yb) + ";")
            if bord:
                s.append("\\draw[otRule,line width=0.45pt,rounded corners=1.2pt] " + _p(xa, ya) + " rectangle " + _p(xb, yb) + ";")
            v = valeurs[i][j]
            if v is not None and v != "":
                tc = texte[i][j] if texte else "otInk"
                s.append("\\node[inner sep=0pt,text=" + tc + "] at " + _p((xa + xb) / 2, (ya + yb) / 2)
                         + " {" + police + " $" + v + "$};")
    return s


def barres(x0, x1, y0, y1, couleur="otInk"):
    """Barres verticales d’un déterminant autour du rectangle [x0, x1] × [y0, y1]."""
    return ["\\draw[" + couleur + ",line width=0.75pt] " + _p(x0, y0) + " -- " + _p(x0, y1) + ";",
            "\\draw[" + couleur + ",line width=0.75pt] " + _p(x1, y0) + " -- " + _p(x1, y1) + ";"]


class Repere:
    """Abscisse x ↦ x·sx cm, ordonnée y ↦ y·sy cm (repris du chapitre 470)."""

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

    def grille(self, x0, x1, y0, y1):
        for x in range(x0, x1 + 1):
            self.l.append("\\draw[otRule!80,line width=0.35pt] " + self.P(x, y0) + " -- " + self.P(x, y1) + ";")
        for y in range(y0, y1 + 1):
            self.l.append("\\draw[otRule!80,line width=0.35pt] " + self.P(x0, y) + " -- " + self.P(x1, y) + ";")

    def gradx(self, valeurs, ancre="north", dy=-0.09):
        for x, t in valeurs:
            self.l.append("\\draw[otMuted,line width=0.5pt] " + self.P(x, 0) + " ++(0,-0.05) -- ++(0,0.1);")
            self.l.append("\\node[font=\\otRegular\\fontsize{8.5}{10}\\selectfont,text=otMuted,anchor=" + ancre + "] at "
                          + _p(x * self.sx, dy) + " {" + t + "};")

    def grady(self, valeurs, ancre="east", dx=-0.1):
        for y, t in valeurs:
            self.l.append("\\draw[otMuted,line width=0.5pt] " + self.P(0, y) + " ++(-0.05,0) -- ++(0.1,0);")
            self.l.append("\\node[font=\\otRegular\\fontsize{8.5}{10}\\selectfont,text=otMuted,anchor=" + ancre + "] at "
                          + _p(dx, y * self.sy) + " {" + t + "};")

    def courbe(self, f, a, b, style, n=160):
        pts = [(a + (b - a) * k / n) for k in range(n + 1)]
        self.l.append("\\draw[" + style + "] " + " -- ".join(self.P(x, f(x)) for x in pts) + ";")

    def poly(self, pts, style, ferme=True):
        ch = " -- ".join(self.P(*q) for q in pts) + (" -- cycle;" if ferme else ";")
        self.l.append("\\draw[" + style + "] " + ch)

    def remplir(self, pts, style):
        self.l.append("\\fill[" + style + "] " + " -- ".join(self.P(*q) for q in pts) + " -- cycle;")

    def seg(self, a, b, style):
        self.l.append("\\draw[" + style + "] " + self.P(*a) + " -- " + self.P(*b) + ";")

    def point(self, x, y, c="otNavy", r=1.8):
        self.l.append("\\fill[" + c + "] " + self.P(x, y) + " circle (" + _n(r) + "pt);")

    def texte(self, x, y, t, style="labs", ancre="center"):
        self.l.append("\\node[" + style + ",anchor=" + ancre + "] at " + self.P(x, y) + " {" + t + "};")

    def brut(self, s):
        self.l.append(s)

    def code(self):
        return tikz("\n".join(self.l))


# --- espace : projection oblique (x vers la droite, y en profondeur vers le haut à gauche, z vers le haut)
# P(x, y, z) = (x + a y, b y + z) ; l’observateur regarde dans la direction (a, -1, b),
# produit vectoriel des deux lignes (1, a, 0) et (0, b, 1) de la projection.
PROJ_VOLUME = (-0.55, 0.45)
PROJ_TETRA = (-0.7, 0.7)        # choisie pour que les faces du tétraèdre PQRS ne soient pas vues par la tranche


def vue(pr):
    return (pr[0], -1.0, pr[1])


def proj(q, s=1.0, ox=0.0, oy=0.0, pr=PROJ_VOLUME):
    x, y, z = q
    return (ox + s * (x + pr[0] * y), oy + s * (pr[1] * y + z))


def add3(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub3(a, b):
    return tuple(x - y for x, y in zip(a, b))


def dot3(a, b):
    return sum(x * y for x, y in zip(a, b))


def paral_aretes(o, u, v, w, pr=PROJ_VOLUME):
    """Les 12 arêtes du parallélépipède construit en o sur u, v, w, et le sommet caché."""
    sommets = {}
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                q = o
                if a:
                    q = add3(q, u)
                if b:
                    q = add3(q, v)
                if c:
                    q = add3(q, w)
                sommets[(a, b, c)] = q
    cache = min(sommets, key=lambda k: dot3(sommets[k], vue(pr)))
    aretes = []
    for k, q in sommets.items():
        for d in range(3):
            if k[d] == 0:
                k2 = list(k)
                k2[d] = 1
                k2 = tuple(k2)
                aretes.append((q, sommets[k2], cache in (k, k2)))
    return sommets, cache, aretes


def croisement_devant(a, b, c, d, pr=PROJ_VOLUME):
    """Segments [ab] et [cd] (3D) qui se croisent en projection : True si [ab] est devant [cd]."""
    pa, pb, pc, pd = proj(a, pr=pr), proj(b, pr=pr), proj(c, pr=pr), proj(d, pr=pr)
    den = (pb[0] - pa[0]) * (pd[1] - pc[1]) - (pb[1] - pa[1]) * (pd[0] - pc[0])
    t = ((pc[0] - pa[0]) * (pd[1] - pc[1]) - (pc[1] - pa[1]) * (pd[0] - pc[0])) / den
    u = ((pc[0] - pa[0]) * (pb[1] - pa[1]) - (pc[1] - pa[1]) * (pb[0] - pa[0])) / den
    q1 = add3(a, tuple(t * x for x in sub3(b, a)))
    q2 = add3(c, tuple(u * x for x in sub3(d, c)))
    return dot3(q1, vue(pr)) > dot3(q2, vue(pr))


# =====================================================================
# Données du cours (relues par verif_471.py)
# =====================================================================
COURS_SIGMA4 = [2, 4, 3, 1]          # σ = (1 2 4)
COURS_TAU4 = [3, 2, 1, 4]            # τ = (1 3)
COURS_SIGMA9 = [4, 8, 7, 6, 9, 1, 3, 5, 2]
COURS_CYCLES9 = [(1, 4, 6), (2, 8, 5, 9), (3, 7)]
AIRE_U, AIRE_V = (3, 1), (1, 2)      # det = 5
HAUT_V, HAUT_U, HAUT_U2 = (3.0, 0.0), (0.6, 1.0), (0.9, 0.8)
CIS_V, CIS_U, CIS_L = (3.0, 0.0), (0.6, 1.2), 0.6
VOL_U, VOL_V, VOL_W = (2.0, 0.2, 0.0), (0.3, 1.5, 0.1), (0.3, 0.2, 1.2)
ENDO_M = [[2, 1], [1, 2]]            # det = 3
LAG_NOEUDS = (-1, 0, 1)
LAG = [lambda x: (x * x - x) / 2, lambda x: 1 - x * x, lambda x: (x * x + x) / 2]


# =====================================================================
# COURS
# =====================================================================
def _carte():
    s = []
    w = 6.0
    s.append("\\node[boite,minimum width=" + _n(w) + "cm] (b0) at (0,0) {I. Permutations : cycles, transpositions};")
    s.append("\\node[boite,minimum width=" + _n(w) + "cm] (b1) at (0,-0.95) {II. Signature $\\varepsilon : S_n \\to \\{-1, 1\\}$};")
    s.append("\\node[boiteV,minimum width=" + _n(w) + "cm,minimum height=11mm] (b2) at (0,-2.1) {III. Formes alternées : aire, volume,\\\\déterminant dans une base};")
    s.append("\\node[boite,minimum width=" + _n(w) + "cm] (b3) at (0,-3.3) {IV. $\\det u$, $\\det A$ : $\\det(AB) = \\det A \\det B$};")
    s.append("\\node[boite,minimum width=2.85cm,minimum height=15mm] (b4) at (-1.575,-4.75) {V. Calcul :\\\\opérations,\\\\développement};")
    s.append("\\node[boite,minimum width=2.85cm,minimum height=15mm] (b5) at (1.575,-4.75) {VI. Comatrice :\\\\formule\\\\de l’inverse};")
    s.append("\\draw[fl] (b0.south) -- (b1.north);")
    s.append("\\draw[fl] (b1.south) -- (b2.north);")
    s.append("\\draw[fl] (b2.south) -- (b3.north);")
    s.append("\\draw[fl] (b3.south -| b4.north) -- (b4.north);")
    s.append("\\draw[fl] (b3.south -| b5.north) -- (b5.north);")
    s.append("\\node[noteV,anchor=north] at (0,-5.7) {en vert : la définition centrale du chapitre};")
    return tikz("\n".join(s))


FIGURES["c_carte"] = _carte()


def _composition():
    """σ τ dans S_4 : on applique τ (en haut), puis σ (en bas) ; chemin de 3 en vert."""
    s = []
    dx, y0, y1, y2 = 1.05, 0.0, -1.25, -2.5
    sig, tau = COURS_SIGMA4, COURS_TAU4
    for i in range(1, 5):
        x = (i - 1) * dx
        for nom, y in (("h", y0), ("m", y1), ("b", y2)):
            st = "sommetV" if (nom, i) in (("h", 3), ("m", 1), ("b", 2)) else "sommet"
            s.append("\\node[" + st + "] (" + nom + str(i) + ") at " + _p(x, y) + " {$" + str(i) + "$};")
    for i in range(1, 5):
        st = "flV" if i == 3 else "fl"
        s.append("\\draw[" + st + ",shorten <=1pt,shorten >=1pt] (h" + str(i) + ".south) -- (m" + str(tau[i - 1]) + ".north);")
    for i in range(1, 5):
        st = "flV" if i == 1 else "fl"
        s.append("\\draw[" + st + ",shorten <=1pt,shorten >=1pt] (m" + str(i) + ".south) -- (b" + str(sig[i - 1]) + ".north);")
    s.append("\\node[lab,text=otNavy,anchor=east] at " + _p(-0.55, (y0 + y1) / 2) + " {$\\tau$};")
    s.append("\\node[lab,text=otNavy,anchor=east] at " + _p(-0.55, (y1 + y2) / 2) + " {$\\sigma$};")
    s.append("\\node[labs,text=otMuted,anchor=west] at " + _p(3 * dx + 0.4, y0) + " {$x$};")
    s.append("\\node[labs,text=otMuted,anchor=west] at " + _p(3 * dx + 0.4, y1) + " {$\\tau(x)$};")
    s.append("\\node[labs,text=otMuted,anchor=west] at " + _p(3 * dx + 0.4, y2) + " {$\\sigma\\tau(x)$};")
    s.append("\\node[noteV,anchor=north] at " + _p(1.5 * dx + 0.3, y2 - 0.42) + " {en vert : $3 \\mapsto 1 \\mapsto 2$,\\\\donc $\\sigma\\tau(3) = 2$};")
    return tikz("\n".join(s))


FIGURES["c_composition"] = _composition()


def _cycles9():
    s = []
    s += boucle(COURS_CYCLES9[0], 0.0, 0.0, 0.72, depart=90, nom="a")
    s += boucle(COURS_CYCLES9[1], 2.45, 0.0, 0.78, depart=90, nom="b")
    s += boucle(COURS_CYCLES9[2], 4.6, 0.0, 0.62, depart=90, nom="c")
    y = -1.32
    s.append("\\node[lab,text=otNavy] at " + _p(0.0, y) + " {$(1\\ 4\\ 6)$};")
    s.append("\\node[lab,text=otNavy] at " + _p(2.45, y) + " {$(2\\ 8\\ 5\\ 9)$};")
    s.append("\\node[lab,text=otNavy] at " + _p(4.6, y) + " {$(3\\ 7)$};")
    s.append("\\node[noteF,anchor=north] at " + _p(2.3, y - 0.32) + " {trois boucles disjointes : chaque entier\\\\est dans un seul cycle};")
    return tikz("\n".join(s))


FIGURES["c_cycles"] = _cycles9()


def _aire():
    s = []
    k = 0.62
    u, v = AIRE_U, AIRE_V
    for panneau in (0, 1):
        ox = panneau * 3.3
        P = lambda x, y: _p(ox + k * x, k * y)
        pts = [(0, 0), u, (u[0] + v[0], u[1] + v[1]), v]
        coul = "otGreen!24" if panneau == 0 else "otOrange!22"
        bord = "otGreenDark" if panneau == 0 else "otOrange!85!black"
        s.append("\\fill[" + coul + "] " + " -- ".join(P(*q) for q in pts) + " -- cycle;")
        s.append("\\draw[" + bord + ",line width=0.6pt] " + P(*u) + " -- " + P(u[0] + v[0], u[1] + v[1]) + " -- " + P(*v) + ";")
        s.append("\\draw[vecN] " + P(0, 0) + " -- " + P(*u) + ";")
        s.append("\\draw[vecN] " + P(0, 0) + " -- " + P(*v) + ";")
        s.append("\\node[lab,text=otNavy,anchor=north west] at " + P(*u) + " {$u$};")
        s.append("\\node[lab,text=otNavy,anchor=east] at " + P(v[0] - 0.05, v[1]) + " {$v$};")
        a1, a2 = math.degrees(math.atan2(u[1], u[0])), math.degrees(math.atan2(v[1], v[0]))
        r = 0.62
        if panneau == 0:
            s.append("\\draw[otGreenDark,line width=0.8pt,-{Stealth[length=1.8mm]}] " + _p(ox + r * math.cos(math.radians(a1)), r * math.sin(math.radians(a1)))
                     + " arc (" + _n(a1) + ":" + _n(a2) + ":" + _n(r) + ");")
            s.append("\\node[lab,text=otGreenDark] at " + P(2.15, 1.55) + " {$+5$};")
            s.append("\\node[titreF,anchor=south] at " + P(2.0, 3.25) + " {$\\det(u, v) = 5$};")
        else:
            s.append("\\draw[otOrange!85!black,line width=0.8pt,-{Stealth[length=1.8mm]}] " + _p(ox + r * math.cos(math.radians(a2)), r * math.sin(math.radians(a2)))
                     + " arc (" + _n(a2) + ":" + _n(a1) + ":" + _n(r) + ");")
            s.append("\\node[lab,text=otOrange!80!black] at " + P(2.15, 1.55) + " {$-5$};")
            s.append("\\node[titreF,anchor=south] at " + P(2.0, 3.25) + " {$\\det(v, u) = -5$};")
    s.append("\\node[noteF,anchor=north] at " + _p(2.9, -0.4) + " {de $u$ vers $v$, sens direct : aire positive ;\\\\dans l’autre ordre : aire négative};")
    return tikz("\n".join(s))


FIGURES["c_aire"] = _aire()


def _hauteurs():
    s = []
    k = 1.1
    v, u, u2 = HAUT_V, HAUT_U, HAUT_U2
    P = lambda x, y: _p(k * x, k * y)
    uu = (u[0] + u2[0], u[1] + u2[1])
    p1 = [(0, 0), v, (v[0] + u[0], u[1]), u]
    p2 = [u, (v[0] + u[0], u[1]), (v[0] + uu[0], uu[1]), uu]
    s.append("\\fill[otNavy!14] " + " -- ".join(P(*q) for q in p1) + " -- cycle;")
    s.append("\\fill[otOrange!22] " + " -- ".join(P(*q) for q in p2) + " -- cycle;")
    s.append("\\draw[otNavy,line width=0.6pt] " + " -- ".join(P(*q) for q in p1) + " -- cycle;")
    s.append("\\draw[otOrange!85!black,line width=0.6pt] " + " -- ".join(P(*q) for q in p2[1:]) + " -- " + P(*p2[0]) + ";")
    s.append("\\draw[pointilleV] " + P(0, 0) + " -- " + P(*uu) + " -- " + P(v[0] + uu[0], uu[1]) + " -- " + P(*v) + ";")
    s.append("\\draw[vecN] " + P(0, 0) + " -- " + P(*v) + ";")
    s.append("\\draw[vecN] " + P(0, 0) + " -- " + P(*u) + ";")
    s.append("\\draw[vecO] " + P(*u) + " -- " + P(*uu) + ";")
    s.append("\\node[lab,text=otNavy,anchor=north] at " + P(v[0] / 2, -0.05) + " {$v$};")
    s.append("\\node[lab,text=otNavy,anchor=east] at " + P(u[0] / 2 - 0.05, u[1] / 2 + 0.05) + " {$u$};")
    s.append("\\node[lab,text=otOrange!80!black,anchor=east] at " + P(u[0] + u2[0] / 2 - 0.08, u[1] + u2[1] / 2 + 0.05) + " {$u'$};")
    xc = v[0] + uu[0] + 0.35
    s.append("\\draw[otMuted,line width=0.4pt] " + P(v[0] + uu[0] + 0.05, uu[1]) + " -- " + P(xc + 0.08, uu[1]) + ";")
    s.append("\\draw[otMuted,line width=0.4pt] " + P(v[0] + u[0] + 0.05, u[1]) + " -- " + P(xc + 0.08, u[1]) + ";")
    s.append("\\draw[otMuted,line width=0.4pt] " + P(v[0] + 0.05, 0) + " -- " + P(xc + 0.08, 0) + ";")
    s.append("\\draw[otNavy,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] " + P(xc, 0) + " -- " + P(xc, u[1]) + ";")
    s.append("\\draw[otOrange!85!black,line width=0.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] " + P(xc, u[1]) + " -- " + P(xc, uu[1]) + ";")
    s.append("\\node[lab,text=otNavy,anchor=west] at " + P(xc + 0.08, u[1] / 2) + " {$h$};")
    s.append("\\node[lab,text=otOrange!80!black,anchor=west] at " + P(xc + 0.08, (u[1] + uu[1]) / 2) + " {$h'$};")
    s.append("\\node[noteF,anchor=north] at " + P(2.3, -0.45) + " {même base $v$ : les hauteurs $h$ et $h'$\\\\s’ajoutent ; en pointillés verts, le\\\\parallélogramme construit sur $u + u'$\\\\et $v$, de hauteur $h + h'$};")
    return tikz("\n".join(s))


FIGURES["c_hauteurs"] = _hauteurs()


def _cisaillement():
    s = []
    k = 0.92
    v, u, lam = CIS_V, CIS_U, CIS_L
    P = lambda x, y: _p(k * x, k * y)
    u2 = (u[0] + lam * v[0], u[1])
    p1 = [(0, 0), v, (v[0] + u[0], u[1]), u]
    p2 = [(0, 0), v, (v[0] + u2[0], u2[1]), u2]
    s.append("\\fill[otNavy!14] " + " -- ".join(P(*q) for q in p1) + " -- cycle;")
    s.append("\\fill[otGreen!22] " + " -- ".join(P(*q) for q in p2) + " -- cycle;")
    s.append("\\draw[otNavy,line width=0.6pt] " + " -- ".join(P(*q) for q in p1) + " -- cycle;")
    s.append("\\draw[otGreenDark,line width=0.8pt] " + P(*v) + " -- " + P(v[0] + u2[0], u2[1]) + " -- " + P(*u2) + ";")
    s.append("\\draw[vecN] " + P(0, 0) + " -- " + P(*v) + ";")
    s.append("\\draw[vecN] " + P(0, 0) + " -- " + P(*u) + ";")
    s.append("\\draw[vecV] " + P(0, 0) + " -- " + P(*u2) + ";")
    s.append("\\draw[flO] " + P(u[0], u[1] + 0.3) + " -- " + P(u2[0], u2[1] + 0.3) + ";")
    s.append("\\node[labs,text=otOrange!80!black,anchor=south] at " + P((u[0] + u2[0]) / 2, u[1] + 0.33) + " {$\\lambda v$};")
    s.append("\\node[lab,text=otNavy,anchor=north] at " + P(v[0] / 2, -0.05) + " {$v$};")
    s.append("\\node[lab,text=otNavy,anchor=east] at " + P(u[0] / 2 - 0.05, u[1] / 2 + 0.05) + " {$u$};")
    s.append("\\node[lab,text=otGreenDark,anchor=south west] at " + P(u2[0] - 0.02, u2[1] - 0.02) + " {$u + \\lambda v$};")
    s.append("\\node[noteF,anchor=north] at " + P(2.7, -0.45) + " {même base $v$, même hauteur,\\\\donc même aire :\\\\$\\det(u + \\lambda v, v) = \\det(u, v)$};")
    return tikz("\n".join(s))


FIGURES["c_cisaillement"] = _cisaillement()


def _volume():
    s = []
    k = 1.25
    o = (0.0, 0.0, 0.0)
    som, cache, aretes = paral_aretes(o, VOL_U, VOL_V, VOL_W)
    P = lambda q: _p(*proj(q, k))
    faces = [((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)), ((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)),
             ((0, 0, 0), (0, 1, 0), (0, 1, 1), (0, 0, 1))]
    for f in faces:
        s.append("\\fill[otNavy!10] " + " -- ".join(P(som[c]) for c in f) + " -- cycle;")
    for a, b, h in aretes:
        st = "otNavy,line width=0.6pt" + (",dash pattern=on 2pt off 1.8pt" if h else "")
        s.append("\\draw[" + st + "] " + P(a) + " -- " + P(b) + ";")
    for q, nom, anc in ((VOL_U, "u", "north"), (VOL_V, "v", "east"), (VOL_W, "w", "east")):
        s.append("\\draw[vecN,line width=1.2pt] " + P(o) + " -- " + P(q) + ";")
        x, y = proj(q, k)
        dx = {"north": (0, -0.05), "east": (-0.06, 0)}[anc]
        s.append("\\node[lab,text=otNavy,anchor=" + anc + "] at " + _p(x + dx[0], y + dx[1]) + " {$" + nom + "$};")
    s.append("\\node[noteF,anchor=north] at " + _p(*proj((1.15, 0.0, -0.25), k)) + " {volume orienté : $\\det(u, v, w)$\\\\(arêtes cachées en pointillés)};")
    return tikz("\n".join(s))


FIGURES["c_volume"] = _volume()


def _sarrus():
    s = []
    w = 0.5
    lettres = [["a", "b", "c", "a", "b"], ["d", "e", "f", "d", "e"], ["g", "h", "i", "g", "h"]]
    for panneau in (0, 1):
        ox = panneau * 3.12
        cx = lambda j: ox + j * w + w / 2
        cy = lambda i: -i * w - w / 2
        for d in range(3):
            if panneau == 0:
                a, b = (cx(d), cy(0)), (cx(d + 2), cy(2))
                coul = "otGreen!32"
            else:
                a, b = (cx(d), cy(2)), (cx(d + 2), cy(0))
                coul = "otOrange!32"
            s.append("\\draw[" + coul + ",line width=3.6mm,line cap=round,opacity=0.75] " + _p(*a) + " -- " + _p(*b) + ";")
        for i in range(3):
            for j in range(5):
                c = "otInk" if j < 3 else "otMuted"
                s.append("\\node[inner sep=0pt,text=" + c + "] at " + _p(cx(j), cy(i)) + " {$" + lettres[i][j] + "$};")
        s += barres(ox - 0.06, ox + 3 * w + 0.06, -3 * w + 0.02, -0.02)
        if panneau == 0:
            s.append("\\node[titreF,anchor=south] at " + _p(ox + 2.5 * w, 0.12) + " {signe $+$};")
            s.append("\\node[lab,text=otGreenDark,anchor=north] at " + _p(ox + 2.5 * w, -3 * w - 0.12) + " {$aei + bfg + cdh$};")
        else:
            s.append("\\node[titreF,anchor=south] at " + _p(ox + 2.5 * w, 0.12) + " {signe $-$};")
            s.append("\\node[lab,text=otOrange!80!black,anchor=north] at " + _p(ox + 2.5 * w, -3 * w - 0.12) + " {$ceg + afh + bdi$};")
    s.append("\\node[noteF,anchor=north] at " + _p(2.81, -3 * w - 0.75) + " {on recopie à droite les deux premières\\\\colonnes (en gris) ; valable\\\\seulement en dimension $3$};")
    return tikz("\n".join(s))


FIGURES["c_sarrus"] = _sarrus()


def _endo():
    s = []
    k = 0.85
    a, b = ENDO_M[0][0], ENDO_M[1][0]          # u(e1) = (2, 1)
    c, d = ENDO_M[0][1], ENDO_M[1][1]          # u(e2) = (1, 2)
    img = lambda x, y: (a * x + c * y, b * x + d * y)
    ox2 = 2.15
    Pg = lambda x, y: _p(k * x, k * y)
    Pd = lambda x, y: _p(ox2 + k * x, k * y)
    s.append("\\fill[otGreen!30] " + Pg(0, 0) + " rectangle " + Pg(0.5, 0.5) + ";")
    for t in (0, 0.5, 1):
        s.append("\\draw[otNavy,line width=0.5pt] " + Pg(t, 0) + " -- " + Pg(t, 1) + ";")
        s.append("\\draw[otNavy,line width=0.5pt] " + Pg(0, t) + " -- " + Pg(1, t) + ";")
    q = [img(0, 0), img(0.5, 0), img(0.5, 0.5), img(0, 0.5)]
    s.append("\\fill[otGreen!30] " + " -- ".join(Pd(*p) for p in q) + " -- cycle;")
    for t in (0, 0.5, 1):
        s.append("\\draw[otNavy,line width=0.5pt] " + Pd(*img(t, 0)) + " -- " + Pd(*img(t, 1)) + ";")
        s.append("\\draw[otNavy,line width=0.5pt] " + Pd(*img(0, t)) + " -- " + Pd(*img(1, t)) + ";")
    s.append("\\draw[vecV] " + Pg(0, 0) + " -- " + Pg(1, 0) + ";")
    s.append("\\draw[vecV] " + Pg(0, 0) + " -- " + Pg(0, 1) + ";")
    s.append("\\draw[vecV] " + Pd(0, 0) + " -- " + Pd(*img(1, 0)) + ";")
    s.append("\\draw[vecV] " + Pd(0, 0) + " -- " + Pd(*img(0, 1)) + ";")
    s.append("\\node[labs,text=otGreenDark,anchor=north] at " + Pg(0.5, -0.04) + " {$e_1$};")
    s.append("\\node[labs,text=otGreenDark,anchor=east] at " + Pg(-0.04, 0.5) + " {$e_2$};")
    s.append("\\node[labs,text=otGreenDark,anchor=north west] at " + Pd(2.04, 0.96) + " {$u(e_1)$};")
    s.append("\\node[labs,text=otGreenDark,anchor=south east] at " + Pd(0.96, 2.04) + " {$u(e_2)$};")
    s.append("\\draw[flN] " + _p(1.1, 0.45) + " -- " + _p(1.85, 0.45) + ";")
    s.append("\\node[lab,text=otNavy,anchor=south] at " + _p(1.475, 0.5) + " {$u$};")
    s.append("\\node[noteF,anchor=north] at " + _p(2.3, -0.4) + " {chaque carreau devient\\\\un parallélogramme d’aire triple :\\\\les aires sont multipliées par $\\det u = 3$};")
    return tikz("\n".join(s))


FIGURES["c_endo"] = _endo()


def _mineur():
    s = []
    w = 0.62
    n = 4
    ii, jj = 1, 2           # ligne 2, colonne 3 (indices 0)
    vals, cols, tx = [], [], []
    for i in range(n):
        lv, lc, lt = [], [], []
        for j in range(n):
            if i == ii and j == jj:
                lv.append("a_{2,3}")
                lc.append("otGreen!32")
                lt.append("otGreenDark")
            elif i == ii or j == jj:
                lv.append(None)
                lc.append("otOrange!24")
                lt.append("otInk")
            else:
                lv.append("\\ast")
                lc.append("otNavy!12")
                lt.append("otNavy")
        vals.append(lv)
        cols.append(lc)
        tx.append(lt)
    s += grille_cases(0, 0, vals, w, w, cols, police="\\small", texte=tx)
    s += barres(-0.07, n * w + 0.07, -n * w, 0)
    s.append("\\node[titreF,anchor=south] at " + _p(n * w / 2, 0.1) + " {le mineur $\\Delta_{2,3}$};")
    ox = n * w + 0.75
    sv, sc, st = [], [], []
    for i in range(n):
        lv, lc, lt = [], [], []
        for j in range(n):
            plus = (i + j) % 2 == 0
            lv.append("+" if plus else "-")
            lc.append("otGreen!32" if (i, j) == (ii, jj) else ("otNavy!12" if plus else "otOrange!20"))
            lt.append("otGreenDark" if (i, j) == (ii, jj) else ("otNavy" if plus else "otOrange!80!black"))
        sv.append(lv)
        sc.append(lc)
        st.append(lt)
    s += grille_cases(ox, 0, sv, w, w, sc, police="\\small", texte=st)
    s.append("\\node[titreF,anchor=south] at " + _p(ox + n * w / 2, 0.1) + " {les signes $(-1)^{i+j}$};")
    s.append("\\node[noteF,anchor=north] at " + _p((ox + n * w) / 2, -n * w - 0.2) + " {en orange : la ligne $2$ et la colonne $3$,\\\\que l’on supprime ; le cofacteur vaut\\\\$(-1)^{2+3}\\Delta_{2,3} = -\\Delta_{2,3}$};")
    return tikz("\n".join(s))


FIGURES["c_mineur"] = _mineur()


def _lagrange():
    r = Repere(1.55, 1.45, -1.75, 1.85, -0.55, 1.6)
    r.axes()
    r.gradx([(-1, "$-1$")], ancre="north west", dy=-0.2)
    r.gradx([(1, "$1$")], ancre="north east", dy=-0.2)
    r.seg((-1.62, 1), (1.7, 1), "otRule,line width=0.5pt,dash pattern=on 2pt off 1.6pt")
    r.texte(-1.66, 1, "$1$", "font=\\otRegular\\fontsize{8.5}{10}\\selectfont,text=otMuted", "east")
    styles = ["otNavy,line width=1.25pt", "otGreenDark,line width=1.25pt", "otOrange!85!black,line width=1.25pt"]
    bornes = [(-1.28, 1.7), (-1.22, 1.22), (-1.7, 1.28)]
    for f, st, (a, b) in zip(LAG, styles, bornes):
        r.courbe(f, a, b, st)
    for k, x0 in enumerate(LAG_NOEUDS):
        r.point(x0, 1, ["otNavy", "otGreenDark", "otOrange!85!black"][k], 2.2)
    r.texte(-1.38, 1.45, "$L_1$", "lab,text=otNavy", "east")
    r.texte(0.32, 0.98, "$L_2$", "lab,text=otGreenDark", "south west")
    r.texte(1.38, 1.45, "$L_3$", "lab,text=otOrange!80!black", "west")
    r.brut("\\node[noteF,anchor=north] at " + r.P(0.05, -0.62) + " {chaque $L_k$ vaut $1$ en son nœud ($-1$, $0$ ou $1$)\\\\et $0$ aux deux autres};")
    return r.code()


FIGURES["c_lagrange"] = _lagrange()


# =====================================================================
# Données des exercices (relues par verif_471.py)
# =====================================================================
N1_SIGMA = [5, 3, 8, 1, 7, 6, 4, 2]
N1_TAU_FACTEURS = [(1, 4, 2), (2, 6), (3, 8, 5)]
N2_A, N2_B, N2_D = (1, 0), (5, 1), (2, 3)
N2_C = (6, 4)
N2_DROITES = [(1, -4, -1), (1, -4, 10), (1, -4, -12)]   # a x + b y + c = 0 : (AB), puis les deux parallèles
N2_P, N2_Q, N2_R, N2_S = (1, 0, 1), (3, 1, 1), (1, 2, 0), (2, 1, 3)
N5_M = 5
N8_U, N8_V, N8_W = (2, 1), (1, 3), (5, 5)
N8_A, N8_B, N8_C, N8_M, N8_N = (0, 0), (6, 0), (1, 4), (2, 2), (5, 2)
N9_SIGMA = [4, 5, 1, 6, 2, 3]     # choisie pour que les 8 croisements soient distincts et lisibles
N9_K = 4
N11_LOYD = list(range(1, 14)) + [15, 14, 16]
N11_DECALE = [16] + list(range(1, 16))


def faro(m):
    return [2 * k - 1 if k <= m else 2 * (k - m) for k in range(1, 2 * m + 1)]


# =====================================================================
# EXERCICES
# =====================================================================
# --- nouveau-1 : σ en flèches (énoncé), cycles de σ et τ (corrigé)
def _n1_enonce():
    s = fleches_perm(N1_SIGMA, 0.0, 0.74, 1.55, 0.0, "fl")
    s.append("\\node[labs,text=otMuted,anchor=east] at " + _p(-0.35, 1.55) + " {$i$};")
    s.append("\\node[labs,text=otMuted,anchor=east] at " + _p(-0.35, 0.0) + " {$\\sigma(i)$};")
    return tikz("\n".join(s))


FIGURES["n1_enonce"] = _n1_enonce()


def _n1_corrige():
    s = []
    tau = compose(compose(de_cycles([N1_TAU_FACTEURS[0]], 8), de_cycles([N1_TAU_FACTEURS[1]], 8)), de_cycles([N1_TAU_FACTEURS[2]], 8))
    for ligne, (perm, nom) in enumerate(((N1_SIGMA, "\\sigma"), (tau, "\\tau"))):
        y = -ligne * 2.75
        cyc = cycles_de(perm)
        fixes = [i for i in range(1, 9) if perm[i - 1] == i]
        s.append("\\node[lab,text=otNavy,anchor=east] at " + _p(-0.25, y) + " {$" + nom + "$ :};")
        x = 0.85
        for c in cyc:
            R = 0.72 if len(c) == 4 else 0.62
            s += boucle(c, x, y, R, style="sommetV", fleche="flV", depart=90 if len(c) == 4 else 90, nom=("s" if ligne == 0 else "t") + str(x).replace(".", ""))
            x += 2 * R + 0.95
        for f in fixes:
            s.append("\\node[sommetM] at " + _p(x - 0.25, y) + " {$" + str(f) + "$};")
            s.append("\\node[noteF,anchor=north] at " + _p(x - 0.25, y - 0.32) + " {fixe};")
        txt = " ".join("(" + "\\ ".join(str(a) for a in c) + ")" for c in cyc)
        s.append("\\node[lab,text=otGreenDark,anchor=north] at " + _p(2.3, y - 1.1) + " {$" + nom + " = " + txt.replace(") (", ")(") + "$};")
    return tikz("\n".join(s))


FIGURES["n1_corrige"] = _n1_corrige()


# --- nouveau-2 : le plan (énoncé, corrigé), l’espace (énoncé, corrigé)
def _n2_plan(corrige=False):
    r = Repere(0.6, 0.6, -0.6, 7.6, -3.4 if corrige else -0.6, 5.0)
    r.grille(0, 7, -3 if corrige else 0, 4)
    r.axes()
    r.gradx([(2, "$2$")], dy=-0.09)
    r.grady([(1, "$1$")])
    A, B, D, C = N2_A, N2_B, N2_D, N2_C
    if corrige:
        r.remplir([A, B, C, D], "otGreen!22")
        r.poly([A, B, C, D], "otGreenDark,line width=0.7pt")
        noms = ["$(AB)$", "$+11$", "$-11$"]
        cols = ["otNavy", "otGreenDark", "otGreenDark"]
        for (a, b, c), st, nom, col in zip(N2_DROITES, ["otNavy,line width=0.9pt", "pointilleV,line width=1pt", "pointilleV,line width=1pt"], noms, cols):
            r.seg((-0.5, (-c - a * (-0.5)) / b), (7.5, (-c - a * 7.5) / b), st)
            r.texte(7.6, (-c - a * 7.5) / b, nom, "labs,text=" + col, "west")
        r.point(*C, "otGreenDark", 2.1)
        r.texte(C[0] + 0.12, C[1] - 0.05, "$C$", "lab,text=otGreenDark", "north west")
        r.brut("\\node[noteV,anchor=north] at " + r.P(3.6, -3.55) + " {en vert : $\\det(\\overrightarrow{AB}, \\overrightarrow{AM}) = \\pm 11$,\\\\les triangles $ABM$ de même aire que $ABD$};")
    r.seg(A, B, "vecN")
    r.seg(A, D, "vecN")
    for q, nom, anc in ((A, "A", "north west"), (B, "B", "north west"), (D, "D", "south east")):
        r.point(*q, "otNavy", 2.1)
        dx = {"north west": (0.08, -0.08), "south east": (-0.1, 0.12)}[anc]
        r.texte(q[0] + dx[0], q[1] + dx[1], "$" + nom + "$", "lab,text=otNavy", anc)
    return r.code()


FIGURES["n2_plan_enonce"] = _n2_plan(False)
FIGURES["n2_plan_corrige"] = _n2_plan(True)


def _n2_espace(corrige=False):
    s = []
    k = 1.15 if corrige else 1.3
    pr = PROJ_TETRA
    P_, Q_, R_, S_ = N2_P, N2_Q, N2_R, N2_S
    P = lambda q: _p(*proj(q, k, pr=pr))
    ymin = min(proj(q, k, pr=pr)[1] for q in (P_, Q_, R_, S_))
    if corrige:
        som, cache, aretes = paral_aretes(P_, sub3(Q_, P_), sub3(R_, P_), sub3(S_, P_), pr)
        for a, b, h in aretes:
            st = "otGreenDark,line width=0.7pt" + (",dash pattern=on 2.2pt off 1.8pt" if h else "")
            s.append("\\draw[" + st + "] " + P(a) + " -- " + P(b) + ";")
        ymin = min(proj(q, k, pr=pr)[1] for q in som.values())
    s.append("\\fill[otNavy!12] " + P(P_) + " -- " + P(Q_) + " -- " + P(S_) + " -- " + P(R_) + " -- cycle;")
    devant = croisement_devant(P_, S_, R_, Q_, pr)
    for a, b in ((P_, Q_), (P_, R_), (Q_, S_), (R_, S_)):
        s.append("\\draw[otNavy,line width=0.9pt] " + P(a) + " -- " + P(b) + ";")
    s.append("\\draw[otNavy,line width=0.9pt" + ("" if devant else ",dash pattern=on 2.2pt off 1.8pt") + "] " + P(P_) + " -- " + P(S_) + ";")
    s.append("\\draw[otNavy,line width=0.9pt" + (",dash pattern=on 2.2pt off 1.8pt" if devant else "") + "] " + P(R_) + " -- " + P(Q_) + ";")
    for q, nom, anc in ((P_, "P", "north"), (Q_, "Q", "west"), (R_, "R", "east"), (S_, "S", "south")):
        x, y = proj(q, k, pr=pr)
        s.append("\\fill[otNavy] " + _p(x, y) + " circle (1.9pt);")
        dx = {"north": (0, -0.08), "west": (0.1, 0), "east": (-0.1, 0), "south": (0, 0.08)}[anc]
        s.append("\\node[lab,text=otNavy,anchor=" + anc + "] at " + _p(x + dx[0], y + dx[1]) + " {$" + nom + "$};")
    xc = proj((2.0, 1.0, 1.0), k, pr=pr)[0]
    if corrige:
        s.append("\\node[noteV,anchor=north] at " + _p(xc, ymin - 0.45) + " {parallélépipède construit sur $\\overrightarrow{PQ}$,\\\\$\\overrightarrow{PR}$ et $\\overrightarrow{PS}$ : volume $9$ ;\\\\tétraèdre $PQRS$ : volume $\\frac{9}{6} = \\frac{3}{2}$};")
    else:
        s.append("\\node[noteF,anchor=north] at " + _p(xc, ymin - 0.45) + " {le tétraèdre $PQRS$\\\\(arête cachée en pointillés)};")
    return tikz("\n".join(s))


FIGURES["n2_espace_enonce"] = _n2_espace(False)
FIGURES["n2_espace_corrige"] = _n2_espace(True)


# --- nouveau-5 : le mélange de 10 cartes (énoncé), ses cycles (corrigé)
def _n5_enonce():
    s = []
    m = N5_M
    sfaro = faro(m)
    w, dx, yh, yb, hc = 0.44, 0.53, 1.75, 0.0, 0.6
    apres = inverse(sfaro)         # apres[p - 1] = carte en position p
    for k in range(1, 2 * m + 1):
        coul = "otNavy!14" if k <= m else "otOrange!26"
        bord = "otNavy" if k <= m else "otOrange!85!black"
        x = (k - 1) * dx
        s.append("\\draw[" + bord + ",line width=0.6pt,fill=" + coul + ",rounded corners=1.5pt] " + _p(x - w / 2, yh) + " rectangle " + _p(x + w / 2, yh + hc) + ";")
        s.append("\\node[inner sep=0pt,text=otInk] at " + _p(x, yh + hc / 2) + " {\\small $" + str(k) + "$};")
        c = apres[k - 1]
        coul = "otNavy!14" if c <= m else "otOrange!26"
        bord = "otNavy" if c <= m else "otOrange!85!black"
        s.append("\\draw[" + bord + ",line width=0.6pt,fill=" + coul + ",rounded corners=1.5pt] " + _p(x - w / 2, yb - hc) + " rectangle " + _p(x + w / 2, yb) + ";")
        s.append("\\node[inner sep=0pt,text=otInk] at " + _p(x, yb - hc / 2) + " {\\small $" + str(c) + "$};")
    for k in range(1, 2 * m + 1):
        x1, x2 = (k - 1) * dx, (sfaro[k - 1] - 1) * dx
        st = "otNavy!70" if k <= m else "otOrange!85!black"
        s.append("\\draw[" + st + ",line width=0.6pt,-{Stealth[length=1.8mm]}] " + _p(x1, yh - 0.06) + " -- " + _p(x2, yb + 0.06) + ";")
    s.append("\\node[noteF,anchor=south] at " + _p(4.5 * dx, yh + hc + 0.08) + " {avant le mélange (le dessus à gauche)};")
    s.append("\\node[noteF,anchor=north] at " + _p(4.5 * dx, yb - hc - 0.08) + " {après le mélange parfait};")
    return tikz("\n".join(s))


FIGURES["n5_enonce"] = _n5_enonce()


def _n5_corrige():
    s = []
    cyc = cycles_de(faro(N5_M))
    s += boucle(cyc[0], 0.0, 0.0, 0.95, style="sommetV", fleche="flV", depart=90, nom="h")
    s += boucle(cyc[1], 2.35, 0.0, 0.6, style="sommetV", fleche="flV", depart=90, nom="d")
    for k, f in enumerate((1, 10)):
        s.append("\\node[sommetM] at " + _p(3.9 + 0.75 * k, 0.0) + " {$" + str(f) + "$};")
    s.append("\\node[noteF,anchor=north] at " + _p(4.275, -0.35) + " {fixes};")
    s.append("\\node[lab,text=otGreenDark,anchor=north] at " + _p(2.0, -1.3) + " {$s = (2\\ 3\\ 5\\ 9\\ 8\\ 6)(4\\ 7)$};")
    s.append("\\node[noteV,anchor=north] at " + _p(2.0, -1.85) + " {ordre : PPCM de $6$ et $2$, soit $6$};")
    return tikz("\n".join(s))


FIGURES["n5_corrige"] = _n5_corrige()


# --- nouveau-6 : les deux mineurs de T_5
def _n6():
    s = []
    n, w = 5, 0.44

    def ent(i, j):
        if i == j:
            return "x"
        if j == i + 1:
            return "1"
        if i == j + 1:
            return "y"
        return "0"

    for panneau, (lig, col) in enumerate(((0, 0), (0, 1))):
        ox = panneau * (n * w + 1.15)
        vals, cols, tx = [], [], []
        for i in range(n):
            lv, lc, lt = [], [], []
            for j in range(n):
                e = ent(i, j)
                if i == lig or j == col:
                    lv.append(e)
                    lc.append("otOrange!20")
                    lt.append("otMuted")
                elif panneau == 1 and j == 0:
                    lv.append(e)
                    lc.append("otGreen!32")
                    lt.append("otGreenDark")
                else:
                    lv.append(e)
                    lc.append("otNavy!10" if (panneau == 0 or (i >= 2 and j >= 2)) else None)
                    lt.append("otMuted" if e == "0" else "otInk")
            vals.append(lv)
            cols.append(lc)
            tx.append(lt)
        s += grille_cases(ox, 0, vals, w, w, cols, police="\\small", texte=tx)
        s += barres(ox - 0.07, ox + n * w + 0.07, -n * w, 0)
        if panneau == 0:
            s.append("\\draw[otNavy,line width=0.9pt,rounded corners=2pt] " + _p(ox + w, -w) + " rectangle " + _p(ox + n * w, -n * w) + ";")
            s.append("\\node[titreF,anchor=south] at " + _p(ox + n * w / 2, 0.1) + " {$\\Delta_{1,1} = D_{n-1}$};")
        else:
            s.append("\\draw[otNavy,line width=0.9pt,rounded corners=2pt] " + _p(ox + 2 * w, -2 * w) + " rectangle " + _p(ox + n * w, -n * w) + ";")
            s.append("\\node[titreF,anchor=south] at " + _p(ox + n * w / 2, 0.1) + " {$\\Delta_{1,2} = y\\,D_{n-2}$};")
    s.append("\\node[noteF,anchor=north] at " + _p(n * w + 0.575, -n * w - 0.18) + " {orange : ligne et colonne supprimées ;\\\\vert : la colonne $(y, 0, \\dots, 0)$ ;\\\\encadré : $T_{n-1}$, puis $T_{n-2}$ (ici $n = 5$)};")
    return tikz("\n".join(s))


FIGURES["n6_mineurs"] = _n6()


# --- nouveau-7 : la matrice circulante (énoncé), la somme des colonnes (corrigé)
def _n7(corrige=False):
    s = []
    w = 0.62
    M = [["a", "b", "c"], ["c", "a", "b"], ["b", "c", "a"]]
    teinte = {"a": "otNavy!14", "b": "otOrange!26", "c": "otMuted!18"}
    txt = {"a": "otNavy", "b": "otOrange!80!black", "c": "otInk"}
    if not corrige:
        s += grille_cases(0, 0, M, w, w, [[teinte[e] for e in l] for l in M], police="\\normalsize", texte=[[txt[e] for e in l] for l in M])
        s += barres(-0.08, 3 * w + 0.08, -3 * w, 0)
        for i in range(2):
            s.append("\\draw[flO] " + _p(3 * w + 0.25, -i * w - w / 2) + " to[bend left=40] " + _p(3 * w + 0.25, -(i + 1) * w - w / 2) + ";")
        s.append("\\node[noteO,anchor=west] at " + _p(3 * w + 0.62, -1.5 * w) + " {décalage\\\\d’un cran\\\\vers la droite};")
        s.append("\\node[noteF,anchor=north] at " + _p(1.6, -3 * w - 0.2) + " {chaque ligne contient une fois $a$, $b$ et $c$};")
    else:
        w1 = 1.25
        vals = [["a + b + c", "b", "c"], ["a + b + c", "a", "b"], ["a + b + c", "c", "a"]]
        x = 0.0
        for i in range(3):
            y = -i * w
            s.append("\\fill[otGreen!30,rounded corners=1.2pt] " + _p(x + 0.025, y - 0.025) + " rectangle " + _p(x + w1 - 0.025, y - w + 0.025) + ";")
            s.append("\\draw[otRule,line width=0.45pt,rounded corners=1.2pt] " + _p(x + 0.025, y - 0.025) + " rectangle " + _p(x + w1 - 0.025, y - w + 0.025) + ";")
            s.append("\\node[inner sep=0pt,text=otGreenDark] at " + _p(x + w1 / 2, y - w / 2) + " {\\small $a + b + c$};")
        s += grille_cases(w1, 0, [l[1:] for l in vals], w, w, [[teinte[e] for e in l[1:]] for l in vals], police="\\normalsize",
                          texte=[[txt[e] for e in l[1:]] for l in vals])
        s += barres(-0.08, w1 + 2 * w + 0.08, -3 * w, 0)
        s.append("\\node[titreF,anchor=south] at " + _p((w1 + 2 * w) / 2, 0.1) + " {après $C_1 \\leftarrow C_1 + C_2 + C_3$};")
        s.append("\\node[noteV,anchor=north] at " + _p((w1 + 2 * w) / 2, -3 * w - 0.2) + " {la première colonne vaut $(a + b + c)$\\\\fois la colonne $(1, 1, 1)$ : on factorise};")
    return tikz("\n".join(s))


FIGURES["n7_enonce"] = _n7(False)
FIGURES["n7_corrige"] = _n7(True)


# --- nouveau-8 : u, v, w (énoncé) ; rapport d’aires (corrigé) ; triangle et barycentres
def _n8_vecteurs(corrige=False):
    u, v, w = N8_U, N8_V, N8_W
    if not corrige:
        r = Repere(0.5, 0.5, -0.4, 6.0, -0.4, 5.8)
        r.grille(0, 5, 0, 5)
        r.axes()
        for q, nom, st, anc in ((u, "u", "vecN", "west"), (v, "v", "vecN", "east"), (w, "w", "vecO", "south west")):
            r.seg((0, 0), q, st)
            col = "otNavy" if nom != "w" else "otOrange!80!black"
            r.texte(q[0] + (0.1 if anc != "east" else -0.1), q[1], "$" + nom + "$", "lab,text=" + col, anc)
        return r.code()
    s = []
    k = 0.5
    for panneau in (0, 1):
        ox = panneau * 2.6
        P = lambda x, y, ox=ox: _p(ox + k * x, k * y)
        a = u if panneau == 0 else w
        pts = [(0, 0), a, (a[0] + v[0], a[1] + v[1]), v]
        coul, bord = ("otNavy!14", "otNavy") if panneau == 0 else ("otGreen!26", "otGreenDark")
        s.append("\\fill[" + coul + "] " + " -- ".join(P(*q) for q in pts) + " -- cycle;")
        s.append("\\draw[" + bord + ",line width=0.6pt] " + " -- ".join(P(*q) for q in pts) + " -- cycle;")
        s.append("\\draw[vecN] " + P(0, 0) + " -- " + P(*v) + ";")
        s.append("\\draw[" + ("vecN" if panneau == 0 else "vecV") + "] " + P(0, 0) + " -- " + P(*a) + ";")
        s.append("\\node[lab,text=otNavy,anchor=east] at " + P(v[0] - 0.12, v[1]) + " {$v$};")
        nom = "u" if panneau == 0 else "w"
        s.append("\\node[lab,text=" + ("otNavy" if panneau == 0 else "otGreenDark") + ",anchor=west] at " + P(a[0] + 0.12, a[1] - 0.1) + " {$" + nom + "$};")
        c = ((a[0] + v[0]) / 2, (a[1] + v[1]) / 2)
        if panneau == 0:
            s.append("\\node[labs,text=otNavy] at " + P(*c) + " {$5$};")
            s.append("\\node[titreF,anchor=south] at " + P(1.5, 4.25) + " {sur $u$ et $v$};")
        else:
            s.append("\\node[labs,text=otGreenDark] at " + P(*c) + " {$10$};")
            s.append("\\node[titreF,anchor=south] at " + P(3.0, 8.25) + " {sur $w$ et $v$};")
    s.append("\\node[noteF,anchor=north] at " + _p(2.3, -0.3) + " {même base $v$ ; la hauteur, donc l’aire,\\\\est multipliée par $x = 2$ : $10 = 2 \\times 5$};")
    return tikz("\n".join(s))


FIGURES["n8_cramer_enonce"] = _n8_vecteurs(False)
FIGURES["n8_cramer_corrige"] = _n8_vecteurs(True)


def _n8_bary(corrige=False):
    r = Repere(0.68, 0.68, -0.3, 6.9, -0.3, 4.9)
    A, B, C, M, N = N8_A, N8_B, N8_C, N8_M, N8_N
    if corrige:
        r.remplir([M, B, C], "otNavy!14")
        r.remplir([A, M, C], "otOrange!24")
        r.remplir([A, B, M], "otGreen!26")
        for q in (A, B, C):
            r.seg(M, q, "otMuted,line width=0.5pt")
        r.seg(N, B, "pointilleO")
        r.seg(N, C, "pointilleO")
        r.texte(3.0, 2.0, "$3$", "labs,text=otNavy")
        r.texte(1.05, 2.05, "$3$", "labs,text=otOrange!80!black")
        r.texte(2.7, 0.62, "$6$", "labs,text=otGreenDark")
    r.poly([A, B, C], "otNavy,line width=0.9pt")
    for q, nom, anc in ((A, "A", "north east"), (B, "B", "north west"), (C, "C", "south")):
        r.point(*q, "otNavy", 2.1)
        dx = {"north east": (-0.08, -0.08), "north west": (0.08, -0.08), "south": (0, 0.1)}[anc]
        r.texte(q[0] + dx[0], q[1] + dx[1], "$" + nom + "$", "lab,text=otNavy", anc)
    for q, nom, col in ((M, "M", "otGreenDark" if corrige else "otInk"), (N, "N", "otOrange!80!black" if corrige else "otInk")):
        r.point(*q, col, 2.1)
        r.texte(q[0] + 0.12, q[1] + 0.08, "$" + nom + "$", "lab,text=" + col, "south west")
    if corrige:
        r.brut("\\node[noteF,anchor=north] at " + r.P(3.3, -0.75) + " {aires orientées : $[MBC] = 3$, $[AMC] = 3$,\\\\$[ABM] = 6$ ; en orange : $[NBC] = -3$,\\\\$N$ est au-delà de $(BC)$};")
    return r.code()


FIGURES["n8_bary_enonce"] = _n8_bary(False)
FIGURES["n8_bary_corrige"] = _n8_bary(True)


# --- nouveau-9 : diagramme de croisements de σ (énoncé), croisements marqués (corrigé), effet de s_k
def croisements(perm, dx, yh, yb, x0=0.0):
    pts = []
    n = len(perm)
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            if perm[i - 1] > perm[j - 1]:
                a1, b1 = x0 + (i - 1) * dx, x0 + (perm[i - 1] - 1) * dx
                a2, b2 = x0 + (j - 1) * dx, x0 + (perm[j - 1] - 1) * dx
                t = (a2 - a1) / ((b1 - a1) - (b2 - a2))
                pts.append(((i, j), (a1 + t * (b1 - a1), yh + t * (yb - yh))))
    return pts


def _diagramme(perm, x0, dx, yh, yb, marque=False, surligne=(), ret=None):
    s = []
    n = len(perm)
    for i in range(1, n + 1):
        x = x0 + (i - 1) * dx
        s.append("\\fill[otNavy] " + _p(x, yh) + " circle (1.8pt);")
        s.append("\\fill[otNavy] " + _p(x, yb) + " circle (1.8pt);")
        s.append("\\node[labs,text=otNavy,anchor=south] at " + _p(x, yh + 0.06) + " {$" + str(i) + "$};")
        s.append("\\node[labs,text=otNavy,anchor=north] at " + _p(x, yb - 0.06) + " {$" + str(i) + "$};")
    for i in range(1, n + 1):
        st = "otOrange!85!black,line width=1.1pt" if i in surligne else "otNavy,line width=0.75pt"
        s.append("\\draw[" + st + "] " + _p(x0 + (i - 1) * dx, yh) + " -- " + _p(x0 + (perm[i - 1] - 1) * dx, yb) + ";")
    if marque:
        for _, (x, y) in croisements(perm, dx, yh, yb, x0):
            s.append("\\fill[otGreenDark] " + _p(x, y) + " circle (2.3pt);")
    return s


def _n9(corrige=False):
    dx, yh, yb = 0.82, 1.7, 0.0
    s = _diagramme(N9_SIGMA, 0.0, dx, yh, yb, marque=corrige)
    s.append("\\node[labs,text=otMuted,anchor=east] at " + _p(-0.35, yh) + " {$i$};")
    s.append("\\node[labs,text=otMuted,anchor=east] at " + _p(-0.35, yb) + " {$\\sigma(i)$};")
    if corrige:
        s.append("\\node[noteV,anchor=north] at " + _p(2.5 * dx, yb - 0.5) + " {$8$ croisements (points verts) :\\\\$N(\\sigma) = 8$};")
    return tikz("\n".join(s))


FIGURES["n9_enonce"] = _n9(False)
FIGURES["n9_corrige"] = _n9(True)


def _n9_voisins():
    s = []
    dx, yh, yb = 0.5, 1.6, 0.0
    k = N9_K
    sk = de_cycles([(k, k + 1)], 6)
    perm2 = compose(N9_SIGMA, sk)
    s += _diagramme(N9_SIGMA, 0.0, dx, yh, yb, surligne=(k, k + 1))
    ox = 6 * dx + 0.72
    s += _diagramme(perm2, ox, dx, yh, yb, surligne=(k, k + 1))
    (x, y), = [q for (ij, q) in croisements(N9_SIGMA, dx, yh, yb) if ij == (k, k + 1)]
    s.append("\\fill[otOrange!85!black] " + _p(x, y) + " circle (2.3pt);")
    s.append("\\node[titreF,anchor=south] at " + _p(2.5 * dx, yh + 0.42) + " {$\\sigma$ :\\\\$8$ croisements};")
    s.append("\\node[titreF,anchor=south] at " + _p(ox + 2.5 * dx, yh + 0.42) + " {$\\sigma s_4$ :\\\\$7$ croisements};")
    s.append("\\node[noteF,anchor=north] at " + _p(ox / 2 + 2.5 * dx, yb - 0.45) + " {composer par $s_4$ échange les\\\\extrémités basses des segments issus\\\\de $4$ et $5$ (en orange) : seul leur\\\\croisement disparaît};")
    return tikz("\n".join(s))


FIGURES["n9_voisins"] = _n9_voisins()


# --- nouveau-11 : taquin (énoncé), damier (corrigé), tour du carré 2 × 2 (corrigé)
def _taquin(x0, y0, contenu, c=0.42, n=4, vide_coul="otMuted!22", couleurs=None, police="\\small"):
    s = []
    for p in range(1, n * n + 1):
        i, j = (p - 1) // n, (p - 1) % n
        xa, ya = x0 + j * c, y0 - i * c
        jeton = contenu[p - 1]
        if jeton == n * n:
            fill = vide_coul
        else:
            fill = couleurs.get(p, "otNavy!10") if couleurs else "otNavy!10"
        s.append("\\fill[" + fill + "] " + _p(xa + 0.02, ya - 0.02) + " rectangle " + _p(xa + c - 0.02, ya - c + 0.02) + ";")
        if jeton != n * n:
            col = "otOrange!80!black" if couleurs and p in couleurs and "Orange" in couleurs[p] else ("otGreenDark" if couleurs and p in couleurs and "Green" in couleurs[p] else "otNavy")
            s.append("\\node[inner sep=0pt,text=" + col + "] at " + _p(xa + c / 2, ya - c / 2) + " {" + police + " $" + str(jeton) + "$};")
    s.append("\\draw[otNavy,line width=0.8pt,rounded corners=1.5pt] " + _p(x0 - 0.03, y0 + 0.03) + " rectangle " + _p(x0 + n * c + 0.03, y0 - n * c - 0.03) + ";")
    return s


def _n11_enonce():
    s = []
    c = 0.48
    s += _taquin(0.0, 0.0, list(range(1, 17)), c)
    ox = 4 * c + 1.15
    s += _taquin(ox, 0.0, N11_LOYD, c, couleurs={14: "otOrange!26", 15: "otOrange!26"})
    s.append("\\node[titreF,anchor=south] at " + _p(2 * c, 0.1) + " {départ};")
    s.append("\\node[titreF,anchor=south] at " + _p(ox + 2 * c, 0.1) + " {le défi : $14$ et $15$ échangés};")
    s.append("\\node[noteF,anchor=north] at " + _p((ox + 4 * c) / 2, -4 * c - 0.18) + " {en gris : la case vide};")
    return tikz("\n".join(s))


FIGURES["n11_enonce"] = _n11_enonce()


def _n11_damier():
    s = []
    c = 0.5
    for l in range(1, 5):
        for col in range(1, 5):
            xa, ya = (col - 1) * c, -(l - 1) * c
            plus = (l + col) % 2 == 0
            fill = "otGreen!34" if (l, col) == (4, 4) else ("otNavy!14" if plus else "white")
            s.append("\\fill[" + fill + "] " + _p(xa, ya) + " rectangle " + _p(xa + c, ya - c) + ";")
            txt = "otGreenDark" if (l, col) == (4, 4) else ("otNavy" if plus else "otOrange!80!black")
            s.append("\\node[inner sep=0pt,text=" + txt + "] at " + _p(xa + c / 2, ya - c / 2) + " {\\small $" + ("+" if plus else "-") + "$};")
    for t in range(5):
        s.append("\\draw[otRule,line width=0.45pt] " + _p(t * c, 0) + " -- " + _p(t * c, -4 * c) + ";")
        s.append("\\draw[otRule,line width=0.45pt] " + _p(0, -t * c) + " -- " + _p(4 * c, -t * c) + ";")
    s.append("\\draw[otNavy,line width=0.8pt] " + _p(0, 0) + " rectangle " + _p(4 * c, -4 * c) + ";")
    s.append("\\node[noteF,anchor=north west] at " + _p(4 * c + 0.3, 0.05) + " {case $(\\ell, c)$ : signe $(-1)^{\\ell + c}$};")
    s.append("\\node[noteF,anchor=north west] at " + _p(4 * c + 0.3, -0.6) + " {deux cases voisines\\\\ont des signes opposés};")
    s.append("\\node[noteV,anchor=north west] at " + _p(4 * c + 0.3, -1.5) + " {en vert : la case vide\\\\au départ, de signe $+$};")
    return tikz("\n".join(s))


FIGURES["n11_damier"] = _n11_damier()


def _n11_boucle():
    s = []
    c = 0.38
    etats = [[1, 2, 3, 4], [1, 4, 3, 2], [4, 1, 3, 2], [3, 1, 4, 2], [3, 1, 2, 4]]
    gap = 0.55
    for k, e in enumerate(etats):
        x0 = k * (2 * c + gap)
        coul = None
        if k == len(etats) - 1:
            coul = {1: "otGreen!30", 2: "otGreen!30", 3: "otGreen!30"}
        s += _taquin(x0, 0.0, e, c, n=2, couleurs=coul)
        if k < len(etats) - 1:
            xa, xb = x0 + 2 * c + 0.1, x0 + 2 * c + gap - 0.1
            s.append("\\draw[fl] " + _p(xa, -c) + " -- " + _p(xb, -c) + ";")
    s.append("\\node[noteF,anchor=north] at " + _p(2 * (2 * c + gap) + c, -2 * c - 0.15) + " {la case vide monte, va à gauche,\\\\descend, puis va à droite};")
    s.append("\\node[noteV,anchor=north] at " + _p(2 * (2 * c + gap) + c, -2 * c - 0.95) + " {les jetons $1$, $2$, $3$ ont tourné :\\\\$\\pi = (1\\ 3\\ 2)$, permutation paire};")
    return tikz("\n".join(s))


FIGURES["n11_boucle"] = _n11_boucle()


# ------------------------------------------------------------------ reprise des schémas (17/11)
def tri_par_echanges():
    rangs = [[3, 1, 4, 2], [1, 3, 4, 2], [1, 2, 4, 3], [1, 2, 3, 4]]
    echanges = [(0, 1), (1, 3), (2, 3)]
    s = [r"\begin{tikzpicture}[line cap=round]"]
    for r, ligne in enumerate(rangs):
        oy = -1.05 * r
        sw = echanges[r] if r < 3 else ()
        for i, v in enumerate(ligne):
            if r == 3:
                bord, fond = "otGreenDark", "otGreen!18"
            elif i in sw:
                bord, fond = "otOrange!85!black", "otOrange!18"
            else:
                bord, fond = "otNavy", "otNavy!6"
            s.append(r"\node[draw=%s,fill=%s,line width=.8pt,rounded corners=2pt,minimum width=.62cm,minimum height=.75cm,text=otInk] at (%.2f,%.2f) {$%d$};" % (bord, fond, i * .85, oy, v))
        if r < 3:
            a, b = sw
            s.append(r"\node[anchor=west,text=otOrange!85!black] at (3.25,%.2f) {échange %d : $%d \leftrightarrow %d$};" % (oy, r + 1, ligne[a], ligne[b]))
        else:
            s.append(r"\node[anchor=west,text=otGreenDark] at (3.25,%.2f) {rangé};" % oy)
    s.append(r"\node[anchor=north,text=otInk,align=center] at (2.6,-3.75) {$3$ échanges (nombre impair) : permutation impaire, $\varepsilon = -1$\\un autre tri changerait les échanges,\\mais leur nombre resterait impair};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["cours_tri_echanges"] = tri_par_echanges()
