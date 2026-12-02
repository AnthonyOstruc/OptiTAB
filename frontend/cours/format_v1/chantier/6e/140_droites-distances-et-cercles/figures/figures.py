# -*- coding: utf-8 -*-
r"""Figures de la notion « Droites, distances et cercles » (6e), style des livres.

Compilées par outils/figures_livre.py. Bleu marine = données, vert foncé = construction
et éléments de réponse (corrigés), orange = éléments mis en évidence (rayon, chemin,
disque d'une condition). Les figures « à main levée » des énoncés sont tracées d'un trait
légèrement irrégulier et portent seulement les données.

Toutes les constructions sont calculées en vraie grandeur (cm réels, ou m pour les
situations concrètes), puis réduites d'un facteur k : DONNEES garde les coordonnées
réelles, contrôlées par verif_140.py (sympy). Outils géométriques et classe Fig repris
de la notion 274 (5e).
"""
import math

PREAMBULE_EXTRA = r"""
\usetikzlibrary{decorations.pathmorphing}
\tikzset{
  lab/.style={text=otInk,inner sep=0pt},
  txt/.style={font=\otMedium\fontsize{9}{11}\selectfont,inner sep=0pt},
  compas/.style={otGreenDark,line width=.7pt},
  constr/.style={otGreenDark,line width=.75pt},
  aide/.style={otGreenDark,line width=.7pt,dash pattern=on 3.5pt off 2.2pt},
  pointille/.style={otMuted,line width=.6pt,dash pattern=on 3pt off 2pt},
  rep/.style={otGreenDark,line width=1.1pt,line join=round},
  repTir/.style={otGreenDark,line width=.9pt,dash pattern=on 4pt off 2.5pt},
  main/.style={otNavy,line width=.9pt,line join=round,decorate,
    decoration={random steps,segment length=5pt,amplitude=.45pt}},
  mainC/.style={otNavy,line width=.9pt,rounded corners=2.5pt,decorate,
    decoration={random steps,segment length=6pt,amplitude=.35pt}},
  mainV/.style={otGreenDark,line width=1pt,line join=round,decorate,
    decoration={random steps,segment length=5pt,amplitude=.45pt}},
  orangeT/.style={otOrange!90!black,line width=1pt,dash pattern=on 3.5pt off 2pt},
  equerre/.style={fill=otSky,draw=otMuted,line width=.6pt,fill opacity=.85},
}
"""

OR = "otOrange!90!black"
VE = "otGreenDark"
NA = "otNavy"
RG = "otRed!85!black"

DONNEES = {}
FIGURES = {}


# ====================================================================== outils
def f(v):
    s = ("%.3f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def pol(p, L, deg):
    a = math.radians(deg)
    return (p[0] + L * math.cos(a), p[1] + L * math.sin(a))


def direc(p, q):
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))


def dist(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def lerp(a, b, t):
    return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))


def pied(p, a, b):
    ux, uy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * ux + (p[1] - a[1]) * uy) / (ux * ux + uy * uy)
    return (a[0] + t * ux, a[1] + t * uy)


def inter_cercles(A, ra, B, rb, haut=True):
    """Points communs aux cercles (A, ra) et (B, rb) ; celui de gauche de A→B si haut."""
    d = dist(A, B)
    x = (ra * ra - rb * rb + d * d) / (2 * d)
    h = math.sqrt(max(ra * ra - x * x, 0.0))
    u = ((B[0] - A[0]) / d, (B[1] - A[1]) / d)
    m = (A[0] + x * u[0], A[1] + x * u[1])
    s = 1 if haut else -1
    return (m[0] - s * h * u[1], m[1] + s * h * u[0])


class Fig:
    """Figure TikZ : coordonnées réelles multipliées par k ; décalages des textes en cm."""

    def __init__(self, k=1.0, seed=None):
        self.k = k
        self.s = []
        if seed is not None:
            self.s.append(r"\pgfmathsetseed{%d}" % seed)

    def T(self, p):
        return (p[0] * self.k, p[1] * self.k)

    def P(self, p):
        q = self.T(p)
        return "(%s,%s)" % (f(q[0]), f(q[1]))

    def Q(self, q):  # coordonnées déjà en cm
        return "(%s,%s)" % (f(q[0]), f(q[1]))

    def add(self, *l):
        self.s += list(l)

    def code(self):
        return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]"] + self.s + [r"\end{tikzpicture}"])

    # ---------------------------------------------------------------- tracés
    def fill(self, pts, coul="otSky"):
        self.add(r"\fill[%s] %s -- cycle;" % (coul, " -- ".join(self.P(p) for p in pts)))

    def poly(self, pts, style="geoTrait", ferme=True):
        self.add(r"\draw[%s] %s%s;" % (style, " -- ".join(self.P(p) for p in pts), " -- cycle" if ferme else ""))

    def seg(self, p, q, style="geoTrait"):
        self.add(r"\draw[%s] %s -- %s;" % (style, self.P(p), self.P(q)))

    def droite(self, p, q, t0=-0.2, t1=1.2, style="geoTrait"):
        self.seg(lerp(p, q, t0), lerp(p, q, t1), style)

    def cercle(self, c, r, style="compas"):
        self.add(r"\draw[%s] %s circle (%s);" % (style, self.P(c), f(r * self.k)))

    def disque(self, c, r, coul="otSky"):
        self.add(r"\fill[%s] %s circle (%s);" % (coul, self.P(c), f(r * self.k)))

    def arc(self, c, r, a1, a2, style="compas"):
        dep = pol(self.T(c), r * self.k, a1)
        self.add(r"\draw[%s] %s arc (%s:%s:%s);" % (style, self.Q(dep), f(a1), f(a2), f(r * self.k)))

    def compas(self, c, r, a_mil, demi=12, style="compas"):
        """Arc de compas de centre c, rayon r (réel), centré sur la direction a_mil (degrés)."""
        self.arc(c, r, a_mil - demi, a_mil + demi, style)

    def compas_vers(self, c, p, demi=12, style="compas"):
        """Arc de compas de centre c passant par p."""
        self.compas(c, dist(c, p), direc(c, p), demi, style)

    # ---------------------------------------------------------------- textes
    def texte(self, p, txt, anchor="center", style="lab", coul=None, reel=True):
        q = self.P(p) if reel else self.Q(p)
        c = (",text=%s" % coul) if coul else ""
        self.add(r"\node[%s%s,anchor=%s] at %s {%s};" % (style, c, anchor, q, txt))

    def nom(self, p, txt, ang, d=0.14, coul="otInk", maths=True):
        q = pol(self.T(p), d, ang)
        t = ("$%s$" % txt) if maths else txt
        noms = ["east", "north east", "north", "north west", "west", "south west", "south", "south east"]
        anc = noms[int(round(((ang + 180) % 360) / 45)) % 8]
        self.add(r"\node[lab,text=%s,anchor=%s] at %s {%s};" % (coul, anc, self.Q(q), t))

    def pt(self, p, txt=None, ang=90, coul=NA, tc=None, d=0.14):
        self.add(r"\fill[%s] %s circle (1.9pt);" % (coul, self.P(p)))
        if txt:
            self.nom(p, txt, ang, d, tc or ("otInk" if coul == NA else coul))

    def croix(self, p, txt=None, ang=90, coul=NA, tc=None, d=0.16):
        """Point marqué d'une croix (point « libre »)."""
        q = self.T(p)
        e = 0.085
        self.add(r"\draw[%s,line width=.8pt] %s -- %s %s -- %s;" % (
            coul, self.Q((q[0] - e, q[1] - e)), self.Q((q[0] + e, q[1] + e)),
            self.Q((q[0] - e, q[1] + e)), self.Q((q[0] + e, q[1] - e))))
        if txt:
            self.nom(p, txt, ang, d, tc or ("otInk" if coul == NA else coul))

    def lcote(self, p, q, txt, loin, d=0.13, coul="otInk", t=0.5):
        """Texte le long de [pq], du côté opposé au point « loin » (réel)."""
        P_, Q_, L_ = self.T(p), self.T(q), self.T(loin)
        dx, dy = Q_[0] - P_[0], Q_[1] - P_[1]
        n = math.hypot(dx, dy)
        nx, ny = -dy / n, dx / n
        m = (P_[0] + t * dx, P_[1] + t * dy)
        if (L_[0] - m[0]) * nx + (L_[1] - m[1]) * ny > 0:
            nx, ny = -nx, -ny
        ang = math.degrees(math.atan2(ny, nx))
        q2 = (m[0] + d * nx, m[1] + d * ny)
        noms = ["east", "north east", "north", "north west", "west", "south west", "south", "south east"]
        anc = noms[int(round(((ang + 180) % 360) / 45)) % 8]
        self.add(r"\node[lab,text=%s,anchor=%s] at %s {%s};" % (coul, anc, self.Q(q2), txt))

    # ---------------------------------------------------------------- codages
    def droit(self, o, p, q, s=0.2, coul=NA):
        O_ = self.T(o)
        u = pol(O_, s, direc(o, p))
        v = pol(O_, s, direc(o, q))
        w = (u[0] + v[0] - O_[0], u[1] + v[1] - O_[1])
        self.add(r"\draw[%s,line width=.6pt] %s -- %s -- %s;" % (coul, self.Q(u), self.Q(w), self.Q(v)))

    def tick(self, p, q, n=1, coul=NA, t=0.5):
        P_, Q_ = self.T(p), self.T(q)
        dx, dy = Q_[0] - P_[0], Q_[1] - P_[1]
        L = math.hypot(dx, dy)
        ux, uy = dx / L, dy / L
        vx, vy = -uy, ux
        m = (P_[0] + t * dx, P_[1] + t * dy)
        for i in range(n):
            o = (i - (n - 1) / 2) * 0.075
            c = (m[0] + o * ux, m[1] + o * uy)
            self.add(r"\draw[%s,line width=.7pt] %s -- %s;" % (coul, self.Q((c[0] - .11 * vx, c[1] - .11 * vy)),
                                                              self.Q((c[0] + .11 * vx, c[1] + .11 * vy))))

    def cote(self, p, q, txt, off=0.4, coul="otInk"):
        r"""Cote grise parallèle à [pq], décalée vers la gauche de p→q (macro \cote du préambule)."""
        self.add(r"\coordinate (cA) at %s; \coordinate (cB) at %s;" % (self.P(p), self.P(q)))
        self.add(r"\cote[%s]{cA}{cB}{\textcolor{%s}{%s}}" % (f(off), coul, txt))

    def equerre(self, h, a_dir, b_dir, la=2.3, lb=3.3):
        """Équerre (triangle rectangle) dont l'angle droit est en h, côtés dans les directions a_dir et b_dir."""
        H = self.T(h)
        A_ = pol(H, la, a_dir)
        B_ = pol(H, lb, b_dir)
        self.add(r"\path[equerre] %s -- %s -- %s -- cycle;" % (self.Q(H), self.Q(A_), self.Q(B_)))
        # évidement intérieur
        g = ((H[0] + A_[0] + B_[0]) / 3, (H[1] + A_[1] + B_[1]) / 3)
        pts = [lerp(g, X, 0.42) for X in (H, A_, B_)]
        self.add(r"\path[fill=white,draw=otMuted,line width=.5pt] %s -- %s -- %s -- cycle;" % tuple(self.Q(p) for p in pts))


def cm(v):
    return "%s cm" % str(v).replace(".", "{,}")


def legende(F, p, txt, coul="otMuted"):
    """Légende sous la figure ; p en coordonnées réelles."""
    F.texte(p, txt, "north", "txt", coul, reel=True)


TOLERE = {}   # aucune tolérance : aucun texte n'est posé sur un trait


# ====================================================================== COURS
# --- I. droite, segment, demi-droite
def cours_objets():
    F = Fig(1.0)
    rangs = [(0.0, "droite", r"la droite $(AB)$", "AB"), (-1.35, "segment", r"le segment $[CD]$", "CD"),
             (-2.7, "demi", r"la demi-droite $[EF)$, d'origine $E$", "EF")]
    for (y, typ, txt, noms) in rangs:
        p, q = (0.9, y), (4.3, y)
        if typ == "droite":
            F.seg((-0.4, y), (5.6, y))
        elif typ == "segment":
            F.seg(p, q)
        else:
            F.seg(p, (5.6, y))
        F.pt(p, noms[0], 90)
        F.pt(q, noms[1], 90)
        F.texte((2.6, y - 0.22), txt, "north", "lab", "otMuted")
    return F.code()


FIGURES["cours_objets"] = cours_objets()


# --- II. positions de deux droites
def cours_positions():
    F = Fig(0.93)
    # sécantes
    I = (1.25, 1.2)
    F.droite(pol(I, -1.3, 22), pol(I, 1.3, 22), 0, 1)
    F.droite(pol(I, -1.3, 128), pol(I, 1.3, 128), 0, 1)
    F.pt(I, "I", 270, d=0.17)
    legende(F, (1.25, -0.35), "sécantes en $I$")
    # perpendiculaires
    J = (4.6, 1.2)
    F.droite(pol(J, -1.35, 18), pol(J, 1.35, 18), 0, 1)
    F.droite(pol(J, -1.25, 108), pol(J, 1.25, 108), 0, 1)
    F.droit(J, pol(J, 1, 18), pol(J, 1, 108), 0.22)
    legende(F, (4.6, -0.35), "perpendiculaires")
    # parallèles
    a = (6.95, 0.35)
    b = (7.25, 1.55)
    for p in (a, b):
        F.seg(p, pol(p, 2.3, 18))
    legende(F, (8.0, -0.35), "parallèles")
    return F.code()


FIGURES["cours_positions"] = cours_positions()


# --- II. tracer une perpendiculaire à l'équerre
def cours_equerre():
    F = Fig(1.0)
    ang = 10
    O = (0.0, 0.0)
    H = pol(O, 2.6, ang)
    A = pol(H, 2.0, ang + 90)
    F.equerre(H, ang, ang + 90, 2.4, 3.1)
    F.droite(O, pol(O, 6.0, ang), -0.05, 1.0)
    F.droite(pol(H, -0.9, ang + 90), pol(H, 3.5, ang + 90), 0, 1, "rep")
    F.droit(H, pol(H, 1, ang + 180), pol(H, 1, ang + 90), 0.22, VE)
    F.pt(A, "A", ang + 180, d=0.17)
    F.nom(pol(O, 6.0, ang), "(d)", ang - 90, 0.18)
    F.nom(pol(H, 3.5, ang + 90), "(d')", ang + 180, 0.16, VE)
    DONNEES["cours_equerre"] = {"H": H, "A": A}
    return F.code()


FIGURES["cours_equerre"] = cours_equerre()


# --- II. tracer une parallèle (deux perpendiculaires)
def cours_parallele():
    F = Fig(1.0)
    ang = -8
    O = (0.0, 0.0)
    H = pol(O, 3.0, ang)
    B = pol(H, 2.0, ang + 90)
    F.droite(O, pol(O, 6.2, ang), -0.05, 1.0)
    F.droite(pol(H, -0.7, ang + 90), pol(H, 2.9, ang + 90), 0, 1, "aide")
    F.droite(pol(B, -3.0, ang), pol(B, 3.2, ang), 0, 1, "rep")
    F.droit(H, pol(H, 1, ang), pol(H, 1, ang + 90), 0.22, VE)
    F.droit(B, pol(B, 1, ang), pol(B, 1, ang - 90), 0.22, VE)
    F.pt(B, "B", ang + 135, d=0.17)
    F.nom(pol(O, 6.2, ang), "(d)", ang - 90, 0.18)
    F.nom(pol(H, 2.9, ang + 90), r"(\Delta)", ang + 180, 0.16, VE)
    F.nom(pol(B, 3.2, ang), "(d')", ang + 90, 0.18, VE)
    DONNEES["cours_parallele"] = {"H": H, "B": B}
    return F.code()


FIGURES["cours_parallele"] = cours_parallele()


# --- II. trois propriétés
def cours_proprietes():
    F = Fig(0.9)
    # P1 : deux perpendiculaires à une même droite
    F.seg((0, 0.5), (2.5, 0.5))
    for x in (0.7, 1.8):
        F.seg((x, -0.25), (x, 2.0))
        F.droit((x, 0.5), (x + 1, 0.5), (x, 1.5), 0.18)
    F.nom((2.5, 0.5), r"(d_3)", 0, 0.12)
    F.nom((0.7, 2.0), r"(d_1)", 90, 0.12)
    F.nom((1.8, 2.0), r"(d_2)", 90, 0.12)
    legende(F, (1.25, -0.5), "propriété 1")
    # P2 : parallèles et perpendiculaire
    dx = 3.35
    F.seg((dx, 0.3), (dx + 2.5, 0.3))
    F.seg((dx, 1.4), (dx + 2.5, 1.4))
    F.seg((dx + 1.0, -0.25), (dx + 1.0, 2.0))
    F.droit((dx + 1.0, 0.3), (dx + 2, 0.3), (dx + 1.0, 1), 0.18)
    F.droit((dx + 1.0, 1.4), (dx + 2, 1.4), (dx + 1.0, 2), 0.18, VE)
    F.nom((dx + 2.5, 0.3), r"(d_1)", 0, 0.12)
    F.nom((dx + 2.5, 1.4), r"(d_2)", 0, 0.12)
    F.nom((dx + 1.0, 2.0), r"(d_3)", 90, 0.12)
    legende(F, (dx + 1.25, -0.5), "propriété 2")
    # P3 : deux parallèles à une même droite
    dx = 7.0
    for (y, n, c) in ((0.1, "(d_1)", NA), (0.9, "(d_2)", NA), (1.7, "(d_3)", NA)):
        F.seg((dx, y), (dx + 2.0, y + 0.35))
        F.nom((dx + 2.0, y + 0.35), n, 0, 0.12)
    legende(F, (dx + 1.1, -0.5), "propriété 3")
    return F.code()


FIGURES["cours_proprietes"] = cours_proprietes()


# --- III. milieu
def cours_milieu():
    F = Fig(0.85)
    A, B = (0.0, 0.0), (6.8, 0.0)
    M = (3.4, 0.0)
    F.seg(A, B)
    F.tick(A, M, 1, VE)
    F.tick(M, B, 1, VE)
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    F.pt(M, "M", 90, coul=VE, d=0.2)
    F.cote(B, A, cm(6.8), 0.5)
    F.add(r"\node[lab,anchor=south] at %s {%s};" % (F.Q((1.7 * 0.85, 0.32)), cm(3.4)))
    F.add(r"\node[lab,anchor=south] at %s {%s};" % (F.Q((5.1 * 0.85, 0.32)), cm(3.4)))
    DONNEES["cours_milieu"] = {"A": A, "B": B, "M": M}
    return F.code()


FIGURES["cours_milieu"] = cours_milieu()


# --- III. plus court chemin
def cours_chemin():
    F = Fig(1.0)
    A, B = (0.0, 0.0), (5.0, 0.0)
    C = (2.0, 0.0)
    D = (1.8, 2.4)          # AD = 3, DB = 4
    F.seg(A, D, "orangeT")
    F.seg(D, B, "orangeT")
    F.seg(A, B, "geoTrait,line width=1.1pt")
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    F.pt(C, "C", 270, coul=VE, d=0.2)
    F.pt(D, "D", 90, coul=OR, d=0.17)
    F.lcote(A, D, cm(3), B, coul=OR)
    F.lcote(D, B, cm(4), A, coul=OR)
    F.texte((A[0] + 1.0, -0.2), cm(2), "north", "lab", VE)
    F.texte((C[0] + 1.5, -0.2), cm(3), "north", "lab", VE)
    DONNEES["cours_chemin"] = {"A": A, "B": B, "C": C, "D": D}
    return F.code()


FIGURES["cours_chemin"] = cours_chemin()


# --- III. distance d'un point à une droite
def cours_distance_droite():
    F = Fig(1.0)
    H = (2.0, 0.0)
    A = (2.0, 2.5)
    M = (4.6, 0.0)
    F.seg((-0.3, 0), (6.0, 0))
    F.seg(A, M, "pointille")
    F.seg(A, H, "rep")
    F.droit(H, M, A, 0.22, VE)
    F.pt(A, "A", 90, d=0.17)
    F.pt(H, "H", 250, coul=VE, d=0.2)
    F.pt(M, "M", 270, d=0.2)
    F.nom((6.0, 0), "(d)", 90, 0.14)
    F.texte((1.86, 1.25), "distance de $A$ à $(d)$", "east", "txt", VE)
    DONNEES["cours_distance_droite"] = {"A": A, "H": H, "M": M}
    return F.code()


FIGURES["cours_distance_droite"] = cours_distance_droite()


# --- IV. cercle : vocabulaire
def cours_cercle():
    F = Fig(1.0)
    O = (0.0, 0.0)
    r = 2.0
    A = pol(O, r, 100)
    B, C = pol(O, r, 200), pol(O, r, 20)
    D, E = pol(O, r, 238), pol(O, r, 322)
    F.cercle(O, r, "geoTrait")
    F.arc(O, r, 238, 322, "otNavy!45,line width=3.2pt")
    F.seg(B, C, "rep")
    F.seg(O, A, OR + ",line width=1.1pt")
    F.seg(D, E, RG + ",line width=1.1pt")
    F.pt(O, "O", 250, d=0.2)
    for (p, n, a) in ((A, "A", 100), (B, "B", 200), (C, "C", 20), (D, "D", 238), (E, "E", 322)):
        F.pt(p, n, a, d=0.17)
    # étiquettes dans l'espace libre
    F.texte((-0.3, 0.8), "rayon", "east", "txt", OR)
    F.texte((1.0, -0.05), "diamètre", "north", "txt", VE)
    F.texte((0.0, -1.18), "corde", "south", "txt", RG)
    F.texte(pol(O, r + 0.42, 280), "arc", "north", "txt", "otNavy!80")
    F.texte(pol(O, r + 0.3, 140), r"$\mathcal{C}$", "south east", "lab", NA)
    DONNEES["cours_cercle"] = {"O": O, "A": A, "B": B, "C": C, "D": D, "E": E, "r": r}
    return F.code()


FIGURES["cours_cercle"] = cours_cercle()


# --- IV. cercle et disque
def cours_disque():
    F = Fig(1.0)
    O = (0.0, 0.0)
    r = 1.8
    P = pol(O, 1.0, 140)
    Q = pol(O, r, 20)
    R = pol(O, 2.6, 300)
    F.disque(O, r, "otSky")
    F.cercle(O, r, "geoTrait")
    for X in (P, Q, R):
        F.seg(O, X, "pointille")
    F.pt(O, "O", 230, d=0.2)
    F.pt(P, "P", 140, coul=VE, d=0.17)
    F.pt(Q, "Q", 20, coul=OR, d=0.17)
    F.pt(R, "R", 300, coul=RG, d=0.17)
    F.lcote(O, Q, "$r$", P, coul=OR)
    DONNEES["cours_disque"] = {"O": O, "P": P, "Q": Q, "R": R, "r": r}
    return F.code()


FIGURES["cours_disque"] = cours_disque()


# --- IV. deux conditions de distance
def cours_deux_cercles():
    k = 0.6
    F = Fig(k)
    A, B = (0.0, 0.0), (5.0, 0.0)
    M = inter_cercles(A, 3, B, 4, True)
    N = inter_cercles(A, 3, B, 4, False)
    F.cercle(A, 3, "otGreen!55,line width=.5pt")
    F.cercle(B, 4, "otGreen!55,line width=.5pt")
    for X in (M, N):
        F.compas_vers(A, X, 12, "compas,line width=1pt")
        F.compas_vers(B, X, 9, "compas,line width=1pt")
    F.seg(A, B)
    F.seg(A, M, "pointille")
    F.seg(B, M, "pointille")
    F.pt(A, "A", 200, d=0.17)
    F.pt(B, "B", 340, d=0.17)
    F.pt(M, "M", 90, coul=VE, d=0.2)
    F.pt(N, "N", 270, coul=VE, d=0.2)
    F.lcote(A, M, cm(3), B, coul=OR)
    F.lcote(B, M, cm(4), A, coul=OR)
    F.texte((2.5, -0.12), cm(5), "north", "lab")
    DONNEES["cours_deux_cercles"] = {"A": A, "B": B, "M": M, "N": N}
    return F.code()


FIGURES["cours_deux_cercles"] = cours_deux_cercles()


# --- V. programme de construction
def cours_programme():
    F = Fig(1.0)
    O = (0.0, 0.0)
    R, S = (-2.0, 0.0), (2.0, 0.0)
    T = (2.0, 3.0)
    F.cercle(O, 2.0, "geoTrait")
    F.seg(R, S)
    F.seg((2.0, -1.0), (2.0, 3.6))
    F.droit(S, R, T, 0.22)
    F.pt(O, "O", 270, d=0.2)
    F.pt(R, "R", 180, d=0.17)
    F.pt(S, "S", 315, d=0.2)
    F.pt(T, "T", 0, d=0.17)
    F.texte((2.1, 1.5), cm(3), "west", "lab")
    F.texte(pol(O, 2.3, 135), r"$\mathcal{C}$", "south east", "lab")
    F.nom((2.0, 3.6), "(d)", 90, 0.12)
    DONNEES["cours_programme"] = {"O": O, "R": R, "S": S, "T": T}
    return F.code()


FIGURES["cours_programme"] = cours_programme()


# ====================================================================== EXERCICES
# --- 3440 : points, droites, demi-droites, segments
E3440 = {"A": (0.0, 0.0), "B": (3.0, 0.0), "C": (6.0, 0.0), "E": (1.5, 2.6)}
E3440["F"] = lerp(E3440["E"], E3440["C"], 0.45)
E3440["G"] = (5.4, 2.6)


def ex3440(corr):
    F = Fig(1.0)
    A, B, C, E, F_, G = (E3440[n] for n in "ABCEFG")
    fin_d = (-0.8, 0), (7.0, 0)
    fin_demi = lerp(B, E, 1.45)
    F.seg(fin_d[0], fin_d[1], "rep" if corr else "geoTrait")
    F.seg(E, C, "rep" if corr else "geoTrait")
    F.seg(B, fin_demi, OR + ",line width=1.1pt" if corr else "geoTrait")
    c1 = VE if corr else NA
    F.pt(A, "A", 270, coul=c1, d=0.2)
    F.pt(B, "B", 300, coul=c1, d=0.2)
    F.pt(C, "C", 270, coul=c1, d=0.2)
    F.pt(E, "E", 45, coul=c1, d=0.22)
    F.pt(F_, "F", 45, coul=c1, d=0.2)
    F.pt(G, "G", 90, d=0.17)
    F.nom(fin_d[1], "(d)", 90, 0.14, VE if corr else "otInk")
    if corr:
        legende(F, (3.1, -0.6), r"en vert : deux groupes de points alignés")
        legende(F, (3.1, -1.05), r"en orange : la demi-droite $[BE)$", OR)
    DONNEES["ex3440"] = dict(E3440)
    return F.code()


FIGURES["ex3440_enonce"] = ex3440(False)
FIGURES["ex3440_corrige"] = ex3440(True)


# --- 3446 : droites sur quadrillage
def ex3446(corr):
    k = 0.6
    F = Fig(k)
    F.add(r"\draw[otRule,line width=.4pt,step=%s] (0,0) grid %s;" % (f(k), F.P((12, 8))))
    lignes = {"d_1": ((0, 1), (12, 1)), "d_2": ((0, 4), (12, 4)), "d_3": ((3, 0), (3, 8)),
              "d_4": ((6, 0), (12, 6)), "d_5": ((0, 6), (12, 8))}
    for n, (p, q) in lignes.items():
        st = "geoTrait,line width=1.05pt"
        if corr and n in ("d_1", "d_2"):
            st = "rep"
        F.seg(p, q, st)
    pos = {"d_1": ((12, 1), 0), "d_2": ((12, 4), 0), "d_3": ((3, 8), 90), "d_4": ((12, 6), 0), "d_5": ((12, 8), 0)}
    for n, (p, a) in pos.items():
        F.nom(p, "(%s)" % n, a, 0.12, VE if corr and n in ("d_1", "d_2") else "otInk")
    if corr:
        F.droit((3, 1), (4, 1), (3, 2), 0.2, VE)
        F.droit((3, 4), (4, 4), (3, 5), 0.2, VE)
        # écarts entre (d2) et (d5)
        for (x, h) in ((0, 2), (6, 3)):
            F.add(r"\draw[%s,line width=.85pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] %s -- %s;"
                  % (OR, F.P((x, 4)), F.P((x, 4 + h))))
        F.texte((-0.2, 5.0), "2", "east", "lab", OR)
        F.texte((6.2, 5.5), "3", "west", "lab", OR)
    DONNEES["ex3446"] = lignes
    return F.code()


FIGURES["ex3446_enonce"] = ex3446(False)
FIGURES["ex3446_corrige"] = ex3446(True)


# --- 3455 : vocabulaire du cercle
E3455 = {"O": (0.0, 0.0), "r": 2.5}
E3455.update({"A": pol((0, 0), 2.5, 160), "B": pol((0, 0), 2.5, 340), "C": pol((0, 0), 2.5, 215),
              "D": pol((0, 0), 2.5, 290), "E": pol((0, 0), 2.5, 62), "F": pol((0, 0), 1.8, 105),
              "G": pol((0, 0), 3.1, 22)})


def ex3455(corr):
    F = Fig(0.9)
    O, A, B, C, D, E, F_, G = (E3455[n] for n in "OABCDEFG")
    if corr:
        F.disque(O, 2.5, "otGreen!13")
    F.cercle(O, 2.5, "geoTrait")
    F.seg(A, B, "rep" if corr else "geoTrait")
    F.seg(O, E, OR + ",line width=1.1pt" if corr else "geoTrait")
    F.seg(C, D, RG + ",line width=1.1pt" if corr else "geoTrait")
    F.pt(O, "O", 250, d=0.2)
    for (n, a) in (("A", 160), ("B", 340), ("C", 215), ("D", 290), ("E", 62)):
        F.pt(E3455[n], n, a, d=0.17)
    F.pt(F_, "F", 180, coul=VE if corr else NA, d=0.17)
    F.pt(G, "G", 22, coul=RG if corr else NA, d=0.17)
    F.texte(pol(O, 2.85, 130), r"$\mathcal{C}$", "south east", "lab")
    if corr:
        F.texte(pol(O, 1.0, 20), "rayon", "west", "txt", OR)
        F.texte(pol(O, 1.4, 195), "diamètre", "north", "txt", VE)
        F.texte(pol(O, 1.55, 252), "corde", "south", "txt", RG)
    DONNEES["ex3455"] = dict(E3455)
    return F.code()


FIGURES["ex3455_enonce"] = ex3455(False)
FIGURES["ex3455_corrige"] = ex3455(True)


# --- 3447 : tracer perpendiculaires et parallèle
ANG47 = 12
O47 = (0.0, 0.0)
E3447 = {"A": pol(O47, 1.6, ANG47)}
E3447["H"] = pol(O47, 5.0, ANG47)
E3447["B"] = pol(E3447["H"], 2.4, ANG47 + 90)


def ex3447(corr):
    F = Fig(1.0)
    A, H, B = E3447["A"], E3447["H"], E3447["B"]
    a = ANG47
    fin = pol(O47, 7.4, a)
    F.seg(pol(O47, -0.3, a), fin)
    if corr:
        F.droite(pol(A, -1.1, a + 90), pol(A, 3.4, a + 90), 0, 1, "rep")
        F.droite(pol(H, -1.1, a + 90), pol(H, 3.4, a + 90), 0, 1, "rep")
        F.droite(pol(B, -2.2, a), pol(B, 2.0, a), 0, 1, "rep")
        F.droit(A, pol(A, 1, a), pol(A, 1, a + 90), 0.22, VE)
        F.droit(H, pol(H, 1, a + 180), pol(H, 1, a + 90), 0.22, VE)
        F.droit(B, pol(B, 1, a), pol(B, 1, a - 90), 0.22, VE)
        F.nom(pol(A, 3.4, a + 90), "(d_1)", a + 180, 0.14, VE)
        F.nom(pol(H, 3.4, a + 90), "(d_2)", a + 180, 0.14, VE)
        F.nom(pol(B, 2.0, a), "(d_3)", a, 0.14, VE)
        F.pt(H, "H", a - 60, coul=VE, d=0.2)
    F.pt(A, "A", a - 70, d=0.2)
    F.pt(B, "B", a + 135 if corr else a + 90, d=0.18)
    F.nom(fin, "(d)", a - 90, 0.16)
    DONNEES["ex3447"] = dict(E3447)
    return F.code()


FIGURES["ex3447_enonce"] = ex3447(False)
FIGURES["ex3447_corrige"] = ex3447(True)


# --- 3448 : propriétés, quadrilatère ABCD (main levée)
E3448 = {"A": (0.0, 0.0), "B": (5.0, 0.0), "C": (5.0, 3.2), "D": (0.0, 2.0), "E": (5.0, 2.0)}


def ex3448(corr):
    F = Fig(1.0, seed=11)
    A, B, C, D, E = (E3448[n] for n in "ABCDE")
    if corr:
        F.seg(A, B, "main")
        F.seg(C, D, "main")
        F.seg(D, A, "mainV")
        F.seg(B, C, "mainV")
        F.seg(D, E, "main")
    else:
        F.poly([A, B, C, D], "main")
        F.seg(D, E, "main")
    F.droit(A, B, D, 0.22)
    F.droit(B, A, C, 0.22)
    F.droit(E, D, B, 0.22)
    if corr:
        F.droit(D, A, E, 0.22, VE)
    F.pt(A, "A", 225, d=0.17)
    F.pt(B, "B", 315, d=0.17)
    F.pt(C, "C", 45, d=0.17)
    F.pt(D, "D", 135, d=0.17)
    F.pt(E, "E", 0, d=0.17)
    legende(F, (2.5, -0.35), "figure à main levée")
    DONNEES["ex3448"] = dict(E3448)
    return F.code()


FIGURES["ex3448_enonce"] = ex3448(False)
FIGURES["ex3448_corrige"] = ex3448(True)


# --- 3452 : distance entre deux points, milieu
E3452 = {"A": (0.0, 0.0), "B": (7.4, 0.0), "M": (3.7, 0.0), "C": (2.5, 0.0)}
E3452["P"] = inter_cercles(E3452["A"], 4, E3452["B"], 4, True)
E3452["D"] = (3.0, 0.0)
E3452["E"] = inter_cercles(E3452["A"], 3, E3452["B"], 5, False)


def ex3452_c1():
    F = Fig(0.95)
    A, B, M, C = (E3452[n] for n in "ABMC")
    F.seg(A, B)
    F.tick(A, M, 1, VE)
    F.tick(M, B, 1, VE)
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    F.pt(M, "M", 270, coul=VE, d=0.2)
    F.pt(C, "C", 260, coul=OR, d=0.2)
    F.cote(B, A, cm(7.4), 1.0)
    F.cote(C, A, cm(2.5), -0.8)
    F.cote(B, C, cm(4.9), -0.8)
    return F.code()


def ex3452_c2():
    F = Fig(0.95)
    A, B, P, D, E = (E3452[n] for n in "ABPDE")
    F.compas_vers(A, P, 12)
    F.compas_vers(B, P, 12)
    F.compas_vers(A, E, 12)
    F.compas_vers(B, E, 9)
    F.seg(A, P, "repTir")
    F.seg(P, B, "repTir")
    F.seg(A, E, "orangeT")
    F.seg(E, B, "orangeT")
    F.seg(A, B)
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    F.pt(P, "P", 157, coul=VE, d=0.26)
    F.pt(D, "D", 90, coul=VE, d=0.2)
    F.pt(E, "E", 196, coul=OR, d=0.26)
    F.lcote(A, P, cm(4), B, coul=VE)
    F.lcote(P, B, cm(4), A, coul=VE)
    F.lcote(A, E, cm(3), B, coul=OR)
    F.lcote(E, B, cm(5), A, coul=OR)
    return F.code()


FIGURES["ex3452_corrige1"] = ex3452_c1()
FIGURES["ex3452_corrige2"] = ex3452_c2()
DONNEES["ex3452"] = dict(E3452)


# --- 3451 : distance d'un point à une droite
E3451 = {"H": (0.0, 0.0), "A": (0.0, 3.0), "M": (1.6, 0.0), "N": (4.0, 0.0), "N2": (-4.0, 0.0)}


def ex3451(corr):
    k = 0.8
    F = Fig(k)
    H, A, M, N, N2 = (E3451[n] for n in ("H", "A", "M", "N", "N2"))
    F.seg((-5.0, 0), (5.2, 0))
    F.seg(A, M, "pointille")
    F.seg(A, N, "pointille")
    F.seg(A, H, "rep" if corr else "geoTrait")
    F.droit(H, M, A, 0.22, VE if corr else NA)
    if corr:
        F.compas_vers(A, N, 10, "compas,line width=1pt")
        F.compas_vers(A, N2, 10, "compas,line width=1pt")
        F.seg(A, N2, "pointille")
        F.pt(N2, "N'", 225, coul=VE, d=0.2)
        F.texte((-0.12, 1.5), cm(3), "east", "lab", VE)
    F.pt(A, "A", 90, d=0.17)
    F.pt(H, "H", 250, coul=VE if corr else NA, d=0.2)
    F.pt(M, "M", 270, d=0.2)
    F.pt(N, "N", 315 if corr else 270, coul=VE if corr else NA, d=0.2)
    F.nom((5.2, 0), "(d)", 90, 0.14)
    DONNEES["ex3451"] = dict(E3451)
    return F.code()


FIGURES["ex3451_enonce"] = ex3451(False)
FIGURES["ex3451_corrige"] = ex3451(True)


# --- 3458 : le trésor
E3458 = {"P": (0.0, 0.0), "R": (6.0, 0.0), "C": (0.0, 3.0)}
E3458["T1"] = inter_cercles(E3458["P"], 4, E3458["R"], 5, True)
E3458["T2"] = inter_cercles(E3458["P"], 4, E3458["R"], 5, False)


def ex3458_enonce():
    F = Fig(0.8, seed=5)
    P, R, C = E3458["P"], E3458["R"], E3458["C"]
    F.seg(P, R, "main")
    F.seg(P, C, "main")
    F.droit(P, R, C, 0.22)
    for (X, t, a) in ((P, r"$P$ (palmier)", 225), (R, r"$R$ (rocher)", 315), (C, r"$C$ (cabane)", 30)):
        F.pt(X)
        F.nom(X, t, a, 0.17, maths=False)
    F.lcote(P, R, cm(6), C)
    F.lcote(P, C, cm(3), R)
    legende(F, (3.0, -1.45), "plan à main levée")
    return F.code()


def ex3458_corrige1():
    k = 0.6
    F = Fig(k)
    P, R, C, T1, T2 = (E3458[n] for n in ("P", "R", "C", "T1", "T2"))
    F.disque(C, 3, "otOrange!14")
    F.cercle(C, 3, "orangeT")
    for T in (T1, T2):
        F.compas_vers(P, T, 16, "compas,line width=1pt")
        F.compas_vers(R, T, 13, "compas,line width=1pt")
    F.seg(P, R)
    F.seg(P, C, "pointille")
    F.droit(P, R, C, 0.2)
    F.pt(P, "P", 225, d=0.17)
    F.pt(R, "R", 300, d=0.2)
    F.pt(C, "C", 200, coul=OR, d=0.18)
    F.pt(T1, "T_1", 187, coul=VE, d=0.2)
    F.pt(T2, "T_2", 270, coul=VE, d=0.22)
    return F.code()


def ex3458_corrige2():
    k = 0.45
    F = Fig(k)
    for (y, rb, txt, coul) in ((0.0, 1, r"$4 + 1 < 6$ : aucun point commun", RG),
                               (-9.6, 2, r"$4 + 2 = 6$ : un seul point, sur $[PR]$", VE)):
        P, R = (0.0, y), (6.0, y)
        F.cercle(P, 4, "otGreen!70,line width=.6pt")
        F.cercle(R, rb, "otGreen!70,line width=.6pt")
        F.seg(P, R)
        F.pt(P, "P", 180, d=0.17)
        F.pt(R, "R", 90 if rb == 1 else 90, d=0.17)
        if rb == 2:
            F.pt((4.0, y), "K", 300, coul=VE, d=0.2)
        F.texte((3.0, y - 4.35), txt, "north", "lab", coul)
    DONNEES["ex3458_cas"] = {"PR": 6, "cas1": (4, 1), "cas2": (4, 2)}
    return F.code()


FIGURES["ex3458_enonce"] = ex3458_enonce()
FIGURES["ex3458_corrige1"] = ex3458_corrige1()
FIGURES["ex3458_corrige2"] = ex3458_corrige2()
DONNEES["ex3458"] = dict(E3458)


# --- 3456 : la chèvre dans l'enclos (1 cm pour 1 m)
E3456 = {"A": (0.0, 0.0), "B": (12.0, 0.0), "C": (12.0, 8.0), "D": (0.0, 8.0), "P": (6.0, 0.0), "Q": (6.0, 8.0),
         "S": pol((6.0, 0.0), 4.5, 125)}


def ex3456(corr):
    k = 0.58
    F = Fig(k)
    A, B, C, D, P, Q, S = (E3456[n] for n in "ABCDPQS")
    if corr:
        F.add(r"\fill[otGreen!22] %s -- %s arc (0:180:%s) -- cycle;" % (F.P((1, 0)), F.P((11, 0)), f(5 * k)))
        F.add(r"\fill[pattern=north east lines,pattern color=otGreen!80] %s -- %s arc (0:180:%s) -- cycle;"
              % (F.P((1, 0)), F.P((11, 0)), f(5 * k)))
        F.arc(P, 5, 0, 180, "compas,line width=1pt")
        F.seg(P, Q, "aide")
        F.droit(Q, D, P, 0.2, VE)
    F.poly([A, B, C, D])
    F.pt(A, "A", 225, d=0.17)
    F.pt(B, "B", 315, d=0.17)
    F.pt(C, "C", 45, d=0.17)
    F.pt(D, "D", 135, d=0.17)
    F.pt(P, "P", 270, d=0.2)
    F.cote(B, A, "12 m", 0.8)
    F.cote(C, B, "8 m", 0.45)
    if corr:
        F.pt(Q, "Q", 90, coul=VE, d=0.2)
        F.texte((6.2, 6.5), "8 m", "west", "lab", VE)
        F.texte(pol(P, 5.2, 58), "rayon 5 m", "south west", "txt", VE)
    DONNEES["ex3456"] = dict(E3456)
    return F.code()


FIGURES["ex3456_enonce"] = ex3456(False)
FIGURES["ex3456_corrige"] = ex3456(True)


# --- 3457 : programme de construction
E3457 = {"A": (-3.0, 0.0), "B": (3.0, 0.0), "O": (0.0, 0.0), "C": (0.0, 3.0), "D": (0.0, -3.0)}
E3457B = {"E": (-2.5, 0.0), "F": (2.5, 0.0), "I": (0.0, 0.0)}


def ex3457_corrigeA():
    F = Fig(0.75)
    A, B, O, C, D = (E3457[n] for n in "ABOCD")
    F.cercle(O, 3, "rep")
    F.seg(A, B)
    F.tick(A, O, 1)
    F.tick(O, B, 1)
    F.seg((0, -3.8), (0, 3.9), "rep")
    F.seg((-4.2, 3), (4.2, 3), "rep")
    F.droit(O, B, C, 0.2, VE)
    F.droit(C, (1, 3), O, 0.2, VE)
    F.pt(A, "A", 200, d=0.17)
    F.pt(B, "B", 340, d=0.17)
    F.pt(O, "O", 225, d=0.2)
    F.pt(C, "C", 135, coul=VE, d=0.2)
    F.pt(D, "D", 315, coul=VE, d=0.2)
    F.nom((0, 3.9), "(d)", 0, 0.12, VE)
    F.nom((4.2, 3), r"(\Delta)", 0, 0.12, VE)
    F.texte(pol(O, 3.25, 225), r"$\mathcal{C}$", "north east", "lab", VE)
    return F.code()


def ex3457_B(corr):
    F = Fig(0.75, seed=3)
    E, F_, I = E3457B["E"], E3457B["F"], E3457B["I"]
    st = "rep" if corr else "mainC"
    for c in (E, I, F_):
        F.cercle(c, 2.5, st)
    F.seg(E, F_, "geoTrait" if corr else "main")
    F.tick(E, I, 1)
    F.tick(I, F_, 1)
    F.pt(E, "E", 135, d=0.2)
    F.pt(F_, "F", 45, d=0.2)
    F.pt(I, "I", 48, d=0.22)
    if corr:
        F.texte((0, -2.75), r"$EF = 5$ cm, $IE = IF = 2{,}5$ cm", "north", "lab", VE)
    else:
        F.texte((0, -2.75), r"$EF = 5$ cm", "north", "lab")
        legende(F, (0, -3.4), "figure à main levée")
    return F.code()


FIGURES["ex3457_corrigeA"] = ex3457_corrigeA()
FIGURES["ex3457_enonceB"] = ex3457_B(False)
FIGURES["ex3457_corrigeB"] = ex3457_B(True)
DONNEES["ex3457"] = dict(E3457)
DONNEES["ex3457B"] = dict(E3457B)


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
