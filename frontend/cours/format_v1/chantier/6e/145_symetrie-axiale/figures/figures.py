# -*- coding: utf-8 -*-
r"""Figures de la notion 145 (6e : Symétrie axiale), style des livres.

Compilées par outils/figures_livre.py. Bleu marine = données, vert foncé = construction
et éléments de réponse (corrigés), orange = segments [MM'] et angles. Les axes de symétrie
sont tracés en trait mixte (marine pour une donnée, vert pour une réponse). Sur quadrillage,
l'unité des coordonnées est le carreau. DONNEES garde les coordonnées réelles, contrôlées
par verif_145.py. Outils géométriques et classe Fig repris des notions 143 et 144.
"""
import math

PREAMBULE_EXTRA = r"""
\usetikzlibrary{decorations.pathmorphing}
\tikzset{
  lab/.style={text=otInk,inner sep=0pt},
  txt/.style={font=\otMedium\fontsize{9}{11}\selectfont,inner sep=0pt},
  compas/.style={otGreenDark,line width=.7pt},
  constr/.style={otGreenDark,line width=.75pt},
  pointille/.style={otMuted,line width=.6pt,dash pattern=on 3pt off 2pt},
  rep/.style={otGreenDark,line width=1.1pt,line join=round},
  repTir/.style={otGreenDark,line width=.9pt,dash pattern=on 4pt off 2.5pt},
  main/.style={otNavy,line width=.9pt,line join=round,decorate,
    decoration={random steps,segment length=5pt,amplitude=.45pt}},
  mainV/.style={otGreenDark,line width=.95pt,line join=round,decorate,
    decoration={random steps,segment length=5pt,amplitude=.45pt}},
  rayon/.style={otOrange!90!black,line width=.75pt,dash pattern=on 3.5pt off 2pt},
  grille/.style={otRule,line width=.4pt},
  axe/.style={otNavy,line width=1.15pt,dash pattern=on 8pt off 2.5pt on 1.5pt off 2.5pt},
  axeV/.style={otGreenDark,line width=1.05pt,dash pattern=on 7pt off 2.5pt on 1.5pt off 2.5pt},
}
"""

OR = "otOrange!90!black"
VE = "otGreenDark"
NA = "otNavy"
RG = "otRed!85!black"

DONNEES = {}
FIGURES = {}
TOLERE = {}   # aucune tolérance : aucun texte n'est posé sur un trait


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


def tri_ccc(AB, AC, BC, A=(0.0, 0.0), rot=0.0, haut=True):
    """A, B, C avec B à AB de A dans la direction rot, C du côté gauche (haut) de A→B."""
    x = (AB ** 2 + AC ** 2 - BC ** 2) / (2 * AB)
    y = math.sqrt(AC ** 2 - x ** 2) * (1 if haut else -1)
    r = math.radians(rot)
    B = (A[0] + AB * math.cos(r), A[1] + AB * math.sin(r))
    C = (A[0] + x * math.cos(r) - y * math.sin(r), A[1] + x * math.sin(r) + y * math.cos(r))
    return A, B, C


def tri_aca(B, L, angB, angC):
    """Côté [BC] horizontal de longueur L ; angles angB en B et angC en C ; renvoie (A, B, C)."""
    C = (B[0] + L, B[1])
    a = 180 - angB - angC
    BA = L * math.sin(math.radians(angC)) / math.sin(math.radians(a))
    return pol(B, BA, angB), B, C


def centre_circ(A, B, C):
    ax, ay = A
    bx, by = B
    cx, cy = C
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax ** 2 + ay ** 2) * (by - cy) + (bx ** 2 + by ** 2) * (cy - ay) + (cx ** 2 + cy ** 2) * (ay - by)) / d
    uy = ((ax ** 2 + ay ** 2) * (cx - bx) + (bx ** 2 + by ** 2) * (ax - cx) + (cx ** 2 + cy ** 2) * (bx - ax)) / d
    return (ux, uy)


def angle_libre(dirs):
    """Milieu du plus grand secteur libre entre les directions données (degrés)."""
    d = sorted(x % 360 for x in dirs)
    best, mil = -1, 0
    for i, a in enumerate(d):
        b = d[(i + 1) % len(d)] + (360 if i == len(d) - 1 else 0)
        if b - a > best:
            best, mil = b - a, (a + b) / 2
    return mil % 360


def centre(*pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def mesure_angle(o, p, q):
    """Mesure en degrés de l'angle saillant (o ; p, q)."""
    a = abs(direc(o, p) - direc(o, q)) % 360
    return 360 - a if a > 180 else a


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

    def cercle(self, c, r, style="compas"):
        self.add(r"\draw[%s] %s circle (%s);" % (style, self.P(c), f(r * self.k)))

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
        self.add(r"\node[lab,text=%s,anchor=%s] at %s {%s};" % (coul, f((ang + 180) % 360), self.Q(q), t))

    def pt(self, p, txt=None, ang=90, coul=NA, tc=None, d=0.14):
        self.add(r"\fill[%s] %s circle (1.9pt);" % (coul, self.P(p)))
        if txt:
            self.nom(p, txt, ang, d, tc or ("otInk" if coul == NA else coul))

    def pts(self, dico, angs, g=None, **kw):
        """Points nommés ; angs : {nom: angle} ou None pour l'orientation automatique (depuis g)."""
        for n, p in dico.items():
            a = angs.get(n) if angs else None
            if a is None:
                a = direc(g, p)
            self.pt(p, n, a, **kw)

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
    def angle(self, o, p, q, r=0.42, txt=None, n=1, coul=OR, lr=None, plein=False, am=None):
        """Arc de l'angle saillant (o ; p, q), rayon r en cm ; texte sur la bissectrice (ou direction am)."""
        a1, a2 = direc(o, p), direc(o, q)
        sw = (a2 - a1) % 360
        if sw > 180:
            a1, a2 = a2, a1
            sw = 360 - sw
        a2 = a1 + sw
        O_ = self.T(o)
        if plein:
            self.add(r"\fill[%s,opacity=.18] %s -- %s arc (%s:%s:%s) -- cycle;"
                     % (coul, self.Q(O_), self.Q(pol(O_, r, a1)), f(a1), f(a2), f(r)))
        for i in range(n):
            rr = r + 0.07 * i
            self.add(r"\draw[%s,line width=.75pt] %s arc (%s:%s:%s);" % (coul, self.Q(pol(O_, rr, a1)), f(a1), f(a2), f(rr)))
        if txt:
            if am is None:
                am = a1 + sw / 2
            if lr is None:
                lr = max(r + 0.07 * (n - 1) + 0.26, 0.34 / math.sin(math.radians(max(sw, 8) / 2)))
                lr = min(lr, r + 1.1)
            q2 = pol(O_, lr, am)
            self.add(r"\node[lab,text=%s,anchor=center] at %s {%s};" % (coul, self.Q(q2), txt))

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


def deg(v):
    return r"$%s^{\circ}$" % v


def cm(v):
    return "%s cm" % str(v).replace(".", ",")


def vert(t):
    return r"\textcolor{otGreenDark}{%s}" % t


def legende(F, p, txt, coul="otMuted"):
    F.texte(p, txt, "north", "txt", coul, reel=False)


def mediatrice_arcs(F, p, q, r, demi=7, points=True):
    """Arcs de compas (rayon r) de la médiatrice de [pq], de part et d'autre ; renvoie les deux points."""
    m = lerp(p, q, 0.5)
    h = math.sqrt(r * r - (dist(p, q) / 2) ** 2)
    d = direc(p, q) + 90
    P1, P2 = pol(m, h, d), pol(m, -h, d)
    for P_ in (P1, P2):
        F.compas_vers(p, P_, demi)
        F.compas_vers(q, P_, demi)
        if points:
            F.pt(P_, None, coul=VE)
    return P1, P2


def codes_milieux(F, cotes, coul=NA):
    """Codage des milieux : [(p, q, n)] → n traits sur chaque moitié de [pq]."""
    for (p, q, n) in cotes:
        m = lerp(p, q, 0.5)
        F.tick(p, m, n, coul)
        F.tick(m, q, n, coul)






# ====================================================================== OUTILS 145
def pointilles(F, p, q, coul="otOrange!90!black"):
    F.seg(p, q, "%s,line width=.75pt,dash pattern=on 3.5pt off 2pt" % coul)


def sym(p, a, b):
    """Symétrique du point p par rapport à la droite (ab)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    n2 = dx * dx + dy * dy
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / n2
    h = (a[0] + t * dx, a[1] + t * dy)
    return (2 * h[0] - p[0], 2 * h[1] - p[1])


def proj(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)
    return (a[0] + t * dx, a[1] + t * dy)


def grille(F, x0, y0, x1, y1):
    F.add(r"\draw[grille,step=%s] %s grid %s;" % (f(F.k), F.P((x0, y0)), F.P((x1, y1))))


def axe(F, p, q, nom="(d)", ang=0, d=0.16, coul=NA, style="axe"):
    """Axe de symétrie tracé de p à q ; nom posé près de q, dans la direction ang."""
    F.seg(p, q, style)
    if nom:
        F.nom(q, nom, ang, d, coul)


def pointsym(F, p, q, coul=VE, ticks=True, n=1):
    """Segment [pp'] en pointillés, codé (milieu sur l'axe)."""
    pointilles(F, p, q, coul)
    if ticks:
        m = lerp(p, q, 0.5)
        F.tick(p, m, n, coul)
        F.tick(m, q, n, coul)


AXE_V = "axeV"


# ====================================================================== COURS
def cours_figures():
    k = 0.42
    F = Fig(k)
    grille(F, 0, 0, 16, 9)
    P = [(2, 1), (5, 1), (5, 5), (7, 7), (3, 6), (2, 3)]
    Pp = [(16 - x, y) for (x, y) in P]
    F.fill(P, "otSky")
    F.poly(P, "geoTrait,line width=1.1pt")
    F.fill(Pp, "otGreen!12")
    F.poly(Pp, "rep")
    axe(F, (8, -0.5), (8, 9.5), "(d)", 0, 0.12)
    A, A2 = (5, 5), (11, 5)
    pointsym(F, A, A2, OR)
    F.droit((8, 5), A2, (8, 9), 0.17, OR)
    F.pt(A, "A", 315, d=0.16)
    F.pt(A2, "A'", 225, coul=VE, d=0.16)
    legende(F, (3.8 * k, -0.75), "figure")
    legende(F, (12.2 * k, -0.75), vert("figure symétrique"))
    DONNEES["cours_figures"] = {"P": P, "Pp": Pp, "axe": ((8, 0), (8, 9))}
    return F.code()


FIGURES["cours_figures"] = cours_figures()


def cours_point():
    k = 0.9
    F = Fig(k)
    O = (0.0, 0.0)
    a = 75
    H = pol(O, 2.0, a)
    M = pol(H, 1.8, a + 90)
    M2 = pol(H, 1.8, a - 90)
    N = pol(O, 3.7, a)
    axe(F, pol(O, -0.6, a), pol(O, 4.6, a), "(d)", a - 90, 0.18)
    F.seg(M, M2, "geoTrait,line width=.9pt,dash pattern=on 3.5pt off 2pt")
    F.tick(M, H, 1, NA)
    F.tick(H, M2, 1, NA)
    F.droit(H, M2, pol(H, 1, a), 0.2, NA)
    F.pt(M, "M", a + 90)
    F.pt(M2, "M'", a - 90, coul=VE)
    F.pt(N, "N = N'", a + 90, d=0.2)
    legende(F, (pol(O, 2.0, a)[0] * k, pol(O, -0.6, a)[1] * k - 0.35),
            r"$(d)$ est la médiatrice de $[MM']$")
    DONNEES["cours_point"] = {"O": O, "dir": a, "H": H, "M": M, "M2": M2, "N": N}
    return F.code()


FIGURES["cours_point"] = cours_point()


def cours_quadrillage():
    k = 0.345
    F = Fig(k)
    res = {}
    # axe vertical
    grille(F, 0, 0, 6, 6)
    axe(F, (3, -0.4), (3, 6.4), None)
    A, A2 = (1, 4), (5, 4)
    pointsym(F, A, A2, OR)
    F.pt(A, "A", 90, d=0.14)
    F.pt(A2, "A'", 90, coul=VE, d=0.14)
    legende(F, (3 * k, -0.6), "axe vertical")
    res["v"] = (A, A2)
    # axe horizontal
    grille(F, 9, 0, 15, 6)
    axe(F, (8.6, 3), (15.4, 3), None)
    B, B2 = (11, 5), (11, 1)
    pointsym(F, B, B2, OR)
    F.pt(B, "B", 0, d=0.14)
    F.pt(B2, "B'", 0, coul=VE, d=0.14)
    legende(F, (12 * k, -0.6), "axe horizontal")
    res["h"] = (B, B2)
    # axe sur une diagonale du quadrillage
    grille(F, 18, 0, 24, 6)
    axe(F, (17.7, -0.3), (24.3, 6.3), None)
    C, C2 = (19, 4), (22, 1)
    pointsym(F, C, C2, OR)
    F.droit((20.5, 2.5), C2, (24, 6), 0.17, OR)
    F.pt(C, "C", 90, d=0.14)
    F.pt(C2, "C'", 0, coul=VE, d=0.14)
    legende(F, (21 * k, -0.6), "axe sur une diagonale")
    res["d"] = (C, C2)
    DONNEES["cours_quadrillage"] = res
    return F.code()


FIGURES["cours_quadrillage"] = cours_quadrillage()


def cours_construction():
    k = 0.85
    F = Fig(k)
    O = (0.0, 0.0)
    a = 22
    H = pol(O, 2.6, a)
    M = pol(H, 2.2, a + 90)
    M2 = pol(H, 2.2, a - 90)
    axe(F, pol(O, -0.6, a), pol(O, 6.0, a), "(d)", a + 90, 0.18)
    F.seg(pol(H, 2.8, a + 90), pol(H, 2.8, a - 90), "repTir")
    F.droit(H, pol(O, 6, a), M, 0.2, VE)
    F.compas_vers(H, M2, 14)
    F.tick(H, M, 1, VE)
    F.tick(H, M2, 1, VE)
    F.pt(M, "M", a + 180)
    F.pt(M2, "M'", a - 45, coul=VE, d=0.25)
    F.pt(H, "H", a + 225, d=0.24, coul=VE)
    legende(F, (pol(O, 2.7, a)[0] * k, M2[1] * k - 0.55), vert("équerre : la perpendiculaire ; compas : $HM' = HM$"))
    DONNEES["cours_construction"] = {"O": O, "dir": a, "H": H, "M": M, "M2": M2}
    return F.code()


FIGURES["cours_construction"] = cours_construction()


def cours_compas():
    k = 0.85
    F = Fig(k)
    O = (0.0, 0.0)
    a = 95
    E = pol(O, 0.7, a)
    Fp = pol(O, 4.3, a)
    H = pol(O, 2.2, a)
    M = pol(H, 2.1, a + 90)
    M2 = sym(M, O, pol(O, 1, a))
    axe(F, pol(O, -0.6, a), pol(O, 5.2, a), "(d)", a - 90, 0.18)
    for c in (E, Fp):
        F.seg(c, M, "pointille")
        F.seg(c, M2, "pointille")
        F.compas_vers(c, M2, 9)
    F.pt(M, "M", a + 90)
    F.pt(M2, "M'", a - 90, coul=VE)
    F.pt(E, "E", a + 90, d=0.2)
    F.pt(Fp, "F", a + 90, d=0.2)
    legende(F, (O[0] * k, pol(O, -0.6, a)[1] * k - 0.3), vert("arcs de centre $E$ (rayon $EM$) et de centre $F$ (rayon $FM$)"))
    DONNEES["cours_compas"] = {"O": O, "dir": a, "E": E, "F": Fp, "M": M, "M2": M2}
    return F.code()


FIGURES["cours_compas"] = cours_compas()


def cours_proprietes():
    k = 0.6
    F = Fig(k)
    A, B, C = (-5.2, 1.0), (-1.4, 0.6), (-3.6, 4.4)
    O, r = (-3.0, -2.4), 1.2
    s = lambda p: (-p[0], p[1])
    A2, B2, C2, O2 = s(A), s(B), s(C), s(O)
    F.fill([A, B, C], "otSky")
    F.poly([A, B, C], "geoTrait,line width=1.1pt")
    F.fill([A2, B2, C2], "otGreen!12")
    F.poly([A2, B2, C2], "rep")
    F.cercle(O, r, "geoTrait,line width=1.1pt")
    F.cercle(O2, r, "rep")
    R1, R2 = pol(O, r, 200), s(pol(O, r, 200))
    F.seg(O, R1, "geoTrait,line width=.8pt")
    F.seg(O2, R2, "otGreenDark,line width=.8pt")
    F.tick(O, R1, 2, NA)
    F.tick(O2, R2, 2, VE)
    F.tick(A, B, 1, NA)
    F.tick(A2, B2, 1, VE)
    F.angle(C, A, B, 0.4, coul=OR)
    F.angle(C2, B2, A2, 0.4, coul=OR)
    axe(F, (0, -4.2), (0, 5.4), "(d)", 0, 0.14)
    F.pt(A, "A", 210)
    F.pt(B, "B", 300)
    F.pt(C, "C", 90)
    F.pt(A2, "A'", 330, coul=VE)
    F.pt(B2, "B'", 240, coul=VE)
    F.pt(C2, "C'", 90, coul=VE)
    F.pt(O, "O", 30)
    F.pt(O2, "O'", 150, coul=VE)
    legende(F, (0, -4.2 * k - 0.3), "mêmes longueurs, mêmes angles, même rayon")
    DONNEES["cours_proprietes"] = {"A": A, "B": B, "C": C, "O": O, "r": r, "A2": A2, "B2": B2, "C2": C2, "O2": O2}
    return F.code()


FIGURES["cours_proprietes"] = cours_proprietes()


def cours_axes():
    k = 0.45
    F = Fig(k)
    e = 0.5
    # rectangle
    ox, oy = 0.0, 6.0
    R = [(ox - 2, oy - 1.3), (ox + 2, oy - 1.3), (ox + 2, oy + 1.3), (ox - 2, oy + 1.3)]
    F.fill(R, "otSky")
    F.poly(R, "geoTrait,line width=1.1pt")
    F.seg((ox, oy - 1.3 - e), (ox, oy + 1.3 + e), AXE_V)
    F.seg((ox - 2 - e, oy), (ox + 2 + e, oy), AXE_V)
    # losange
    ox = 7.0
    L = [(ox - 2, oy), (ox, oy - 1.4), (ox + 2, oy), (ox, oy + 1.4)]
    F.fill(L, "otSky")
    F.poly(L, "geoTrait,line width=1.1pt")
    F.seg((ox, oy - 1.4 - e), (ox, oy + 1.4 + e), AXE_V)
    F.seg((ox - 2 - e, oy), (ox + 2 + e, oy), AXE_V)
    # carré
    ox = 14.0
    c = 1.5
    Cq = [(ox - c, oy - c), (ox + c, oy - c), (ox + c, oy + c), (ox - c, oy + c)]
    F.fill(Cq, "otSky")
    F.poly(Cq, "geoTrait,line width=1.1pt")
    F.seg((ox, oy - c - e), (ox, oy + c + e), AXE_V)
    F.seg((ox - c - e, oy), (ox + c + e, oy), AXE_V)
    F.seg((ox - c - e * .7, oy - c - e * .7), (ox + c + e * .7, oy + c + e * .7), AXE_V)
    F.seg((ox - c - e * .7, oy + c + e * .7), (ox + c + e * .7, oy - c - e * .7), AXE_V)
    # triangle isocèle
    ox, oy = 0.0, 0.0
    T = [(ox - 1.8, oy - 1.5), (ox + 1.8, oy - 1.5), (ox, oy + 1.7)]
    F.fill(T, "otSky")
    F.poly(T, "geoTrait,line width=1.1pt")
    F.tick(T[0], T[2], 1)
    F.tick(T[1], T[2], 1)
    F.seg((ox, oy - 1.5 - e), (ox, oy + 1.7 + e), AXE_V)
    # triangle équilatéral
    ox = 7.0
    s3 = 3.6
    h = s3 * math.sqrt(3) / 2
    G = (ox, oy - 1.5 + h / 3)
    Te = [(ox - s3 / 2, oy - 1.5), (ox + s3 / 2, oy - 1.5), (ox, oy - 1.5 + h)]
    F.fill(Te, "otSky")
    F.poly(Te, "geoTrait,line width=1.1pt")
    for i in range(3):
        sm = Te[i]
        m = lerp(Te[(i + 1) % 3], Te[(i + 2) % 3], 0.5)
        F.seg(lerp(m, sm, -0.22), lerp(m, sm, 1.16), AXE_V)
    # cercle
    ox = 14.0
    F.cercle((ox, oy), 1.6, "geoTrait,line width=1.1pt")
    for ang in (0, 45, 90, 135):
        F.seg(pol((ox, oy), 2.0, ang), pol((ox, oy), 2.0, ang + 180), AXE_V)
    F.pt((ox, oy), None)
    for (x, y, t1, t2) in ((0, 6 - 1.3 - e, "rectangle", "2 axes"), (7, 6 - 1.4 - e, "losange", "2 axes"),
                           (14, 6 - 2.2, "carré", "4 axes"), (0, -2.1, "triangle isocèle", "1 axe"),
                           (7, -2.1, "triangle équilatéral", "3 axes"), (14, -2.1, "cercle", "une infinité d'axes")):
        legende(F, (x * k, y * k - 0.12), t1, "otInk")
        legende(F, (x * k, y * k - 0.52), vert(t2))
    DONNEES["cours_axes"] = {"R": R, "L": L, "C": Cq, "T": T, "Te": Te, "G": G}
    return F.code()


FIGURES["cours_axes"] = cours_axes()


# ====================================================================== EXERCICES
# --- 3524 : symétriques de points sur quadrillage, axe vertical
P24 = {"A": (4, 6), "B": (2, 2), "C": (6, 1), "D": (8, 4)}


def ex3524(corrige):
    k = 0.45
    F = Fig(k)
    grille(F, 0, 0, 12, 8)
    axe(F, (6, -0.4), (6, 8.4), "(d)", 0, 0.14)
    angs = {"A": 135, "B": 225, "C": 180, "D": 45}
    res = {}
    for n, p in P24.items():
        q = (12 - p[0], p[1])
        res[n] = q
        if corrige and q != p:
            pointsym(F, p, q, VE)
    for n, p in P24.items():
        if n == "C":
            F.pt(p, "C" if not corrige else "C = C'", 180, d=0.16)
        else:
            F.pt(p, n, angs[n], d=0.14)
    if corrige:
        for n, q in res.items():
            if n != "C":
                F.pt(q, n + "'", 180 - angs[n], coul=VE, d=0.14)
    DONNEES["ex3524"] = {"P": dict(P24), "images": res}
    return F.code()


FIGURES["ex3524_enonce"] = ex3524(False)
FIGURES["ex3524_corrige"] = ex3524(True)


# --- 3530 : points symétriques ou non ?
A30, A30b = (-2.0, 5.4), (2.0, 5.4)
B30, B30b = (-1.5, 3.4), (2.5, 3.4)
C30, C30b = (-2.0, 0.8), (2.0, 2.0)
E30 = (0.0, 4.4)


def ex3530(corrige):
    k = 0.8
    F = Fig(k)
    axe(F, (0, -0.4), (0, 6.6), "(d)", 0, 0.14)
    pointilles(F, A30, A30b, NA)
    F.tick(A30, (0, 5.4), 1)
    F.tick((0, 5.4), A30b, 1)
    F.droit((0, 5.4), A30b, (0, 7), 0.18)
    pointilles(F, B30, B30b, NA)
    F.droit((0, 3.4), B30b, (0, 7), 0.18)
    F.texte(((-0.75) * k, 3.4 * k - 0.1), r"\small 1,5 cm", "north", reel=False)
    F.texte((1.25 * k, 3.4 * k - 0.1), r"\small 2,5 cm", "north", reel=False)
    pointilles(F, C30, C30b, NA)
    F.tick(C30, (0, 1.4), 2)
    F.tick((0, 1.4), C30b, 2)
    F.pt(A30, "A", 180)
    F.pt(A30b, "A'", 0)
    F.pt(B30, "B", 180)
    F.pt(B30b, "B'", 0)
    F.pt(C30, "C", 180)
    F.pt(C30b, "C'", 0)
    F.pt(E30, "E", 180, d=0.16)
    if corrige:
        x = 3.3 * k
        F.texte((x, 5.4 * k), vert("oui"), "west", "txt", reel=False)
        F.texte((x, 4.4 * k), vert("$E' = E$"), "west", "txt", reel=False)
        F.texte((x, 3.4 * k), r"\textcolor{otRed!85!black}{non : distances différentes}", "west", "txt", reel=False)
        F.texte((x, 1.4 * k), r"\textcolor{otRed!85!black}{non : pas perpendiculaire}", "west", "txt", reel=False)
        F.pt((1.5, 3.4), None, coul=VE)
    DONNEES["ex3530"] = {"A": A30, "A2": A30b, "B": B30, "B2": B30b, "C": C30, "C2": C30b, "E": E30}
    return F.code()


FIGURES["ex3530_enonce"] = ex3530(False)
FIGURES["ex3530_corrige"] = ex3530(True)


# --- 3543 : axes de symétrie de six figures sur quadrillage
FIG43 = [
    ([(0, 0), (4, 0), (4, 3), (2, 5), (0, 3)], [((2, -1), (2, 6))]),
    ([(0, 0), (3, 0), (4, 3), (1, 3)], []),
    ([(0, 0), (4, 0), (3, 3), (1, 3)], [((2, -1), (2, 4))]),
    ([(2, 0), (3, 0), (3, 2), (5, 2), (5, 3), (3, 3), (3, 5), (2, 5), (2, 3), (0, 3), (0, 2), (2, 2)],
     [((2.5, -1), (2.5, 6)), ((-1, 2.5), (6, 2.5)), ((-0.7, -0.7), (5.7, 5.7)), ((-0.7, 5.7), (5.7, -0.7))]),
    ([(0, 0), (4, 0), (4, 1), (1, 1), (1, 4), (0, 4)], [((-0.7, -0.7), (4.7, 4.7))]),
    ([(0, 0), (1, 0), (1, 2), (3, 2), (3, 0), (4, 0), (4, 5), (3, 5), (3, 3), (1, 3), (1, 5), (0, 5)],
     [((2, -1), (2, 6)), ((-1, 2.5), (5, 2.5))]),
]
REP43 = ["1 axe", "aucun axe", "1 axe", "4 axes", "1 axe", "2 axes"]


def ex3543(corrige):
    k = 0.4
    F = Fig(k)
    pos = [(1, 11), (9, 11), (17, 11), (1, 1), (9, 1), (17, 1)]
    res = []
    for i, ((pts, axes), (ox, oy)) in enumerate(zip(FIG43, pos)):
        P = [(x + ox, y + oy) for (x, y) in pts]
        xs = [p[0] for p in P]
        ys = [p[1] for p in P]
        grille(F, min(xs) - 1, min(ys) - 1, max(xs) + 1, max(ys) + 1)
        F.fill(P, "otSky")
        F.poly(P, "geoTrait,line width=1.1pt")
        if corrige:
            for (p, q) in axes:
                F.seg((p[0] + ox, p[1] + oy), (q[0] + ox, q[1] + oy), AXE_V)
        cx = (min(xs) + max(xs)) / 2
        y0 = (oy - 1) * k - 0.2
        legende(F, (cx * k, y0), "figure %d" % (i + 1), "otInk")
        if corrige:
            legende(F, (cx * k, y0 - 0.42), vert(REP43[i]))
        res.append(P)
    DONNEES["ex3543"] = {"figures": res, "axes": [a for (_, a) in FIG43], "pos": pos}
    return F.code()


FIGURES["ex3543_enonce"] = ex3543(False)
FIGURES["ex3543_corrige"] = ex3543(True)


# --- 3527 : compléter le sapin (axe vertical)
P27 = [("S", (7, 9)), ("A", (4, 6)), ("B", (6, 6)), ("C", (3, 3)), ("D", (6, 3)), ("E", (6, 1)), ("F", (7, 1))]
ANG27 = {"S": 135, "A": 200, "B": 70, "C": 200, "D": 70, "E": 225, "F": 300}


def ex3527(corrige):
    k = 0.42
    F = Fig(k)
    grille(F, 0, 0, 14, 10)
    pts = [p for (_, p) in P27]
    img = [(14 - x, y) for (x, y) in pts]
    if corrige:
        F.fill(pts + img[::-1], "otGreen!10")
        F.poly(img, "rep", ferme=False)
    F.poly(pts, "geoTrait,line width=1.2pt", ferme=False)
    axe(F, (7, -0.4), (7, 10.4), "(d)", 0, 0.14)
    for (n, p) in P27:
        if n in ("S", "F"):
            F.pt(p, n, ANG27[n], d=0.14)
        else:
            F.pt(p, n, ANG27[n], d=0.14)
            if corrige:
                F.pt((14 - p[0], p[1]), n + "'", 180 - ANG27[n], coul=VE, d=0.14)
    DONNEES["ex3527"] = {"pts": dict(P27), "img": {n: (14 - p[0], p[1]) for (n, p) in P27}}
    return F.code()


FIGURES["ex3527_enonce"] = ex3527(False)
FIGURES["ex3527_corrige"] = ex3527(True)


# --- 3533 : axe sur une diagonale du quadrillage
P33 = {"A": (1, 6), "B": (1, 3), "C": (4, 7)}
D33 = (7, 7)


def ex3533(corrige):
    k = 0.5
    F = Fig(k)
    grille(F, 0, 0, 8, 8)
    axe(F, (-0.3, -0.3), (8.3, 8.3), "(d)", 315, 0.16)
    tri = [P33[n] for n in "ABC"]
    img = [(p[1], p[0]) for p in tri]
    F.fill(tri, "otSky")
    F.poly(tri, "geoTrait,line width=1.1pt")
    if corrige:
        F.fill(img, "otGreen!10")
        F.poly(img, "rep")
        for p, q in zip(tri, img):
            pointsym(F, p, q, OR)
    angs = {"A": 135, "B": 225, "C": 90}
    for n in "ABC":
        F.pt(P33[n], n, angs[n])
        if corrige:
            p = P33[n]
            F.pt((p[1], p[0]), n + "'", (90 - angs[n]) % 360, coul=VE)
    F.pt(D33, "D" if not corrige else "D = D'", 315, d=0.42 if corrige else 0.16)
    DONNEES["ex3533"] = {"P": dict(P33), "img": {n: (p[1], p[0]) for n, p in P33.items()}, "D": D33}
    return F.code()


FIGURES["ex3533_enonce"] = ex3533(False)
FIGURES["ex3533_corrige"] = ex3533(True)


# --- 3525 : symétrique d'un point sur papier uni (équerre et compas, puis compas seul)
O25 = (0.0, 0.0)
A25 = 30
H25 = pol(O25, 2.8, A25)
M25 = pol(H25, 2.5, A25 + 90)
M25b = pol(H25, 2.5, A25 - 90)
E25 = pol(O25, 1.0, A25)
F25 = pol(O25, 5.8, A25)


def ex3525_corrige1():
    k = 0.8
    F = Fig(k)
    axe(F, pol(O25, -0.6, A25), pol(O25, 6.2, A25), "(d)", A25 + 90, 0.18)
    F.seg(pol(H25, 3.1, A25 + 90), pol(H25, 3.1, A25 - 90), "repTir")
    F.droit(H25, pol(O25, 6, A25), M25, 0.2, VE)
    F.compas_vers(H25, M25b, 14)
    F.tick(H25, M25, 1, VE)
    F.tick(H25, M25b, 1, VE)
    F.pt(M25, "M", A25 + 180)
    F.pt(M25b, "M'", A25 - 45, coul=VE, d=0.25)
    F.pt(H25, "H", A25 + 225, d=0.24, coul=VE)
    DONNEES["ex3525"] = {"O": O25, "dir": A25, "H": H25, "M": M25, "M2": M25b, "E": E25, "F": F25}
    return F.code()


FIGURES["ex3525_corrige1"] = ex3525_corrige1()


def ex3525_corrige2():
    k = 0.8
    F = Fig(k)
    axe(F, pol(O25, -0.2, A25), pol(O25, 6.6, A25), "(d)", A25 + 90, 0.18)
    for c in (E25, F25):
        F.seg(c, M25, "pointille")
        F.seg(c, M25b, "pointille")
        F.compas_vers(c, M25b, 9)
    F.pt(M25, "M", A25 + 90)
    F.pt(M25b, "M'", A25 + 5, coul=VE, d=0.26)
    F.pt(E25, "E", A25 + 90, d=0.2)
    F.pt(F25, "F", A25 + 90, d=0.2)
    return F.code()


FIGURES["ex3525_corrige2"] = ex3525_corrige2()


# --- 3536 : propriétés de la symétrie, triangle 3-4-5
A36 = (-1.2, 0.6)
B36 = pol(A36, 3.0, 195)
C36 = pol(A36, 4.0, 105)


def ex3536(corrige):
    k = 0.7
    F = Fig(k)
    s = lambda p: (-p[0], p[1])
    tri = [A36, B36, C36]
    F.fill(tri, "otSky")
    F.poly(tri, "geoTrait,line width=1.1pt")
    F.droit(A36, B36, C36, 0.22)
    F.lcote(A36, B36, "3 cm", C36)
    F.lcote(A36, C36, "4 cm", B36)
    F.lcote(B36, C36, "5 cm", A36)
    axe(F, (0, -1.0), (0, 5.4), "(d)", 0, 0.14)
    F.pt(A36, "A", 315)
    F.pt(B36, "B", 225)
    F.pt(C36, "C", 90)
    if corrige:
        im = [s(p) for p in tri]
        F.fill(im, "otGreen!10")
        F.poly(im, "rep")
        F.droit(im[0], im[1], im[2], 0.22, VE)
        F.lcote(im[0], im[1], vert("3 cm"), im[2])
        F.lcote(im[0], im[2], vert("4 cm"), im[1])
        F.lcote(im[1], im[2], vert("5 cm"), im[0])
        F.pt(im[0], "A'", 225, coul=VE)
        F.pt(im[1], "B'", 315, coul=VE)
        F.pt(im[2], "C'", 90, coul=VE)
    DONNEES["ex3536"] = {"A": A36, "B": B36, "C": C36}
    return F.code()


FIGURES["ex3536_enonce"] = ex3536(False)
FIGURES["ex3536_corrige"] = ex3536(True)


# --- 3539 : images d'un cercle et d'un segment
O39, R39 = (-2.5, 2.4), 1.5
A39, B39 = (-3.0, -1.2), (2.0, -2.6)
I39 = (0.0, A39[1] + (B39[1] - A39[1]) * (3.0 / 5.0))


def ex3539(corrige):
    k = 0.6
    F = Fig(k)
    s = lambda p: (-p[0], p[1])
    axe(F, (0, -3.6), (0, 4.6), "(d)", 0, 0.14)
    F.cercle(O39, R39, "geoTrait,line width=1.1pt")
    F.seg(A39, B39, "geoTrait,line width=1.1pt")
    F.texte(((O39[0] - 1.1) * k, (O39[1] + 1.55) * k), r"$\mathcal{C}$", "center", reel=False)
    F.pt(O39, "O", 90)
    F.pt(A39, "A", 180)
    F.pt(B39, "B", 0)
    if corrige:
        F.cercle(s(O39), R39, "rep")
        F.seg(s(A39), s(B39), "rep")
        pointsym(F, O39, s(O39), OR)
        F.texte(((-O39[0] + 1.1) * k, (O39[1] + 1.55) * k), vert(r"$\mathcal{C}'$"), "center", reel=False)
        F.pt(s(O39), "O'", 90, coul=VE)
        F.pt(s(A39), "A'", 0, coul=VE)
        F.pt(s(B39), "B'", 180, coul=VE)
        F.pt(I39, "I", 52, coul=VE, d=0.3)
    DONNEES["ex3539"] = {"O": O39, "r": R39, "A": A39, "B": B39, "I": I39}
    return F.code()


FIGURES["ex3539_enonce"] = ex3539(False)
FIGURES["ex3539_corrige"] = ex3539(True)


# --- 3540 : retrouver l'axe d'une symétrie
U40 = (0.0, 0.0)
V40 = pol(U40, 1.0, 75)
T40 = {"A": (-3.2, 1.2), "B": (-1.3, 0.3), "C": (-2.0, 3.4)}
T40b = {n: sym(p, U40, V40) for n, p in T40.items()}


def ex3540(corrige):
    k = 0.7
    F = Fig(k)
    tri = [T40[n] for n in "ABC"]
    img = [T40b[n] for n in "ABC"]
    F.fill(tri, "otSky")
    F.poly(tri, "geoTrait,line width=1.1pt")
    F.fill(img, "otSky")
    F.poly(img, "geoTrait,line width=1.1pt")
    if corrige:
        A, A2 = T40["A"], T40b["A"]
        P, Q = mediatrice_arcs(F, A, A2, 5.3, demi=7, points=False)
        F.seg(lerp(Q, P, -0.12), lerp(Q, P, 1.12), AXE_V)
        pointilles(F, A, A2, OR)
        pointilles(F, T40["C"], T40b["C"], OR)
        m = lerp(T40["C"], T40b["C"], 0.5)
        F.droit(m, T40b["C"], P, 0.18, OR)
        F.tick(T40["C"], m, 2, OR)
        F.tick(m, T40b["C"], 2, OR)
        F.nom(lerp(Q, P, 1.12), "(d)", direc(Q, P) - 90, 0.2, VE)
    angs = {"A": 180, "B": 270, "C": 90}
    for n in "ABC":
        F.pt(T40[n], n, angs[n])
        a2 = (2 * 75 - angs[n]) % 360
        F.pt(T40b[n], n + "'", a2)
    DONNEES["ex3540"] = {"U": U40, "V": V40, "T": T40, "Tb": T40b}
    return F.code()


FIGURES["ex3540_enonce"] = ex3540(False)
FIGURES["ex3540_corrige"] = ex3540(True)


# --- 3538 : le billard (1 carreau = 10 cm)
B38, T38 = (3, 2), (13, 4)
T38b = (13, 12)
R38 = (9, 8)


def ex3538(corrige):
    k = 0.35
    F = Fig(k)
    grille(F, 0, 0, 16, 12 if corrige else 8)
    F.fill([(0, 0), (16, 0), (16, 8), (0, 8)], "otGreen!8,opacity=.6")
    F.poly([(0, 0), (16, 0), (16, 8), (0, 8)], "geoTrait,line width=1.1pt")
    F.seg((0, 8), (16, 8), "otNavy,line width=2.4pt")
    F.texte((0.2 * k, 8 * k + 0.12), r"bande", "south west", "txt", "otNavy", reel=False)
    if corrige:
        pointsym(F, T38, T38b, OR)
        F.seg(R38, T38b, "otGreenDark,line width=.9pt,dash pattern=on 4pt off 2.5pt")
        F.seg(B38, R38, "rep")
        F.seg(R38, T38, "rep")
        F.angle(R38, (0, 8), B38, 0.5, coul=OR)
        F.angle(R38, T38, (16, 8), 0.5, coul=OR)
        F.pt(R38, "R", 120, coul=VE, d=0.22)
        F.pt(T38b, "T'", 0, coul=VE, d=0.16)
    F.add(r"\draw[otInk,fill=white,line width=.8pt] %s circle (2.6pt);" % F.P(B38))
    F.add(r"\fill[otRed!85!black] %s circle (2.6pt);" % F.P(T38))
    F.nom(B38, "B", 225, 0.2)
    F.nom(T38, "T", 315, 0.2)
    DONNEES["ex3538"] = {"B": B38, "T": T38, "T2": T38b, "R": R38}
    return F.code()


FIGURES["ex3538_enonce"] = ex3538(False)
FIGURES["ex3538_corrige"] = ex3538(True)


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
