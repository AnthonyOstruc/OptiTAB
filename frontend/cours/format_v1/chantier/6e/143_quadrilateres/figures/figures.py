# -*- coding: utf-8 -*-
r"""Figures de la notion 143 (6e : Quadrilatères), style des livres.

Compilées par outils/figures_livre.py. Bleu marine = données, vert foncé = construction
et éléments de réponse (corrigés), orange = angles donnés. Les figures « à main levée »
des énoncés sont tracées d'un trait légèrement irrégulier et ne portent que les données.

Toutes les constructions sont calculées en vraie grandeur (en cm), puis réduites d'un
facteur k pour tenir dans l'écran : DONNEES garde les coordonnées réelles, relues et
contrôlées par verif_143.py (sympy). Outils géométriques et classe Fig repris des
notions 282 (4e) et 274 (5e).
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




# ====================================================================== OUTILS 143
def quad(F, pts, style="geoTrait", fill="otSky"):
    if fill:
        F.fill(pts, fill)
    F.poly(pts, style)


def angles_droits(F, pts, coul=NA, s=0.2):
    n = len(pts)
    for i in range(n):
        F.droit(pts[i], pts[i - 1], pts[(i + 1) % n], s, coul)


def ticks_cotes(F, pts, n=1, coul=NA):
    m = len(pts)
    for i in range(m):
        F.tick(pts[i], pts[(i + 1) % m], n, coul)


def rot(p, c, deg_):
    a = math.radians(deg_)
    x, y = p[0] - c[0], p[1] - c[1]
    return (c[0] + x * math.cos(a) - y * math.sin(a), c[1] + x * math.sin(a) + y * math.cos(a))


def rect_pts(x, y, L, l, ang=0.0):
    pts = [(x, y), (x + L, y), (x + L, y + l), (x, y + l)]
    if ang:
        c = (x + L / 2, y + l / 2)
        pts = [rot(p, c, ang) for p in pts]
    return pts


def noms_quad(F, pts, noms, coul="otInk"):
    """Nomme les sommets vers l'extérieur (depuis le centre)."""
    g = centre(*pts)
    for p, n in zip(pts, noms):
        F.pt(p, n, direc(g, p), tc=coul)


# ====================================================================== COURS
# --- I. vocabulaire : côtés, sommets, diagonales
def cours_vocabulaire():
    F = Fig(0.9)
    A, B, C, D = (0.0, 0.0), (4.4, -0.3), (5.2, 2.5), (1.0, 2.9)
    quad(F, [A, B, C, D])
    F.seg(A, C, "rayon")
    F.seg(B, D, "rayon")
    noms_quad(F, [A, B, C, D], "ABCD")
    legende(F, (2.6 * 0.9, -0.75), r"\textcolor{otOrange!90!black}{en pointillés : les diagonales $[AC]$ et $[BD]$}")
    DONNEES["cours_vocabulaire"] = {"A": A, "B": B, "C": C, "D": D}
    return F.code()


FIGURES["cours_vocabulaire"] = cours_vocabulaire()


# --- II. la famille des quadrilatères usuels (codés)
def cours_famille():
    k = 0.8
    F = Fig(k)
    R = rect_pts(0.0, 0.0, 3.0, 1.8)
    quad(F, R)
    angles_droits(F, R)
    L = [(4.3, 0.9), (5.5, 0.0), (6.7, 0.9), (5.5, 1.8)]
    quad(F, L)
    ticks_cotes(F, L)
    C = rect_pts(8.0, 0.0, 1.8, 1.8)
    quad(F, C)
    angles_droits(F, C)
    ticks_cotes(F, C)
    T = [(0.3, -3.4), (3.9, -3.4), (3.0, -2.0), (1.2, -2.0)]
    quad(F, T)
    F.seg(T[0], T[1], "rep")
    F.seg(T[3], T[2], "rep")
    TR = [(5.0, -3.4), (8.9, -3.4), (7.3, -2.0), (5.0, -2.0)]
    quad(F, TR)
    F.seg(TR[0], TR[1], "rep")
    F.seg(TR[3], TR[2], "rep")
    F.droit(TR[0], TR[1], TR[3])
    F.droit(TR[3], TR[0], TR[2])
    for x, y, t in ((1.5, -0.35, "rectangle"), (5.5, -0.35, "losange"), (8.9, -0.35, "carré"),
                    (2.1, -3.75, "trapèze"), (6.95, -3.75, "trapèze rectangle")):
        legende(F, (x * k, y * k), t, "otInk")
    legende(F, (4.6 * k, -4.4 * k), r"\textcolor{otGreenDark}{en vert : les deux côtés parallèles du trapèze}")
    DONNEES["cours_famille"] = {"R": R, "L": L, "C": C, "T": T, "TR": TR}
    return F.code()


FIGURES["cours_famille"] = cours_famille()


# --- III. les diagonales
def cours_diagonales():
    k = 0.62
    F = Fig(k)
    R = rect_pts(0.0, 0.0, 4.0, 2.4)
    O1 = (2.0, 1.2)
    quad(F, R)
    angles_droits(F, R, s=0.18)
    F.seg(R[0], R[2], "rep")
    F.seg(R[1], R[3], "rep")
    for p in R:
        F.tick(O1, p, 1, VE)
    F.pt(O1, None, coul=VE)
    L = [(5.4, 1.2), (7.0, 0.0), (8.6, 1.2), (7.0, 2.4)]
    O2 = (7.0, 1.2)
    quad(F, L)
    ticks_cotes(F, L)
    F.seg(L[0], L[2], "rep")
    F.seg(L[1], L[3], "rep")
    F.tick(O2, L[0], 1, VE)
    F.tick(O2, L[2], 1, VE)
    F.tick(O2, L[1], 2, VE)
    F.tick(O2, L[3], 2, VE)
    F.droit(O2, L[2], L[3], 0.18, VE)
    C = [(10.0, 1.2), (11.2, 0.0), (12.4, 1.2), (11.2, 2.4)]
    O3 = (11.2, 1.2)
    quad(F, C)
    angles_droits(F, C, s=0.16)
    F.seg(C[0], C[2], "rep")
    F.seg(C[1], C[3], "rep")
    for p in C:
        F.tick(O3, p, 1, VE)
    F.droit(O3, C[2], C[3], 0.16, VE)
    legende(F, (2.0 * k, -0.4 * k), "rectangle")
    legende(F, (7.0 * k, -0.4 * k), "losange")
    legende(F, (11.2 * k, -0.4 * k), "carré")
    legende(F, (2.0 * k, -0.95 * k), r"\textcolor{otGreenDark}{même longueur}")
    legende(F, (2.0 * k, -1.45 * k), r"\textcolor{otGreenDark}{même milieu}")
    legende(F, (7.0 * k, -0.95 * k), r"\textcolor{otGreenDark}{perpendiculaires}")
    legende(F, (7.0 * k, -1.45 * k), r"\textcolor{otGreenDark}{même milieu}")
    legende(F, (11.2 * k, -0.95 * k), r"\textcolor{otGreenDark}{les trois}")
    legende(F, (11.2 * k, -1.45 * k), r"\textcolor{otGreenDark}{propriétés}")
    DONNEES["cours_diagonales"] = {"R": R, "L": L, "C": C}
    return F.code()


FIGURES["cours_diagonales"] = cours_diagonales()


# --- IV. axes de symétrie
def cours_axes():
    k = 0.75
    F = Fig(k)
    R = rect_pts(0.0, 0.0, 3.2, 2.0)
    quad(F, R)
    F.seg((1.6, -0.45), (1.6, 2.45), "repTir")
    F.seg((-0.45, 1.0), (3.65, 1.0), "repTir")
    L = [(4.6, 1.0), (6.0, 0.0), (7.4, 1.0), (6.0, 2.0)]
    quad(F, L)
    F.seg((4.15, 1.0), (7.85, 1.0), "repTir")
    F.seg((6.0, -0.45), (6.0, 2.45), "repTir")
    C = rect_pts(8.8, 0.0, 2.0, 2.0)
    quad(F, C)
    F.seg((9.8, -0.45), (9.8, 2.45), "repTir")
    F.seg((8.35, 1.0), (11.25, 1.0), "repTir")
    F.seg((8.5, -0.3), (11.1, 2.3), "repTir")
    F.seg((8.5, 2.3), (11.1, -0.3), "repTir")
    legende(F, (1.6 * k, -0.7 * k), "rectangle : 2 axes")
    legende(F, (6.0 * k, -0.7 * k), "losange : 2 axes")
    legende(F, (9.8 * k, -0.7 * k), "carré : 4 axes")
    return F.code()


FIGURES["cours_axes"] = cours_axes()


# --- V. construire un rectangle de 5 cm sur 3 cm
def cours_constr_rect():
    k = 0.75
    F = Fig(k)
    A, B, C, D = (0.0, 0.0), (5.0, 0.0), (5.0, 3.0), (0.0, 3.0)
    F.fill([A, B, C, D], "otGreen!10")
    F.seg((0.0, -0.3), (0.0, 3.8), "constr")
    F.seg((5.0, -0.3), (5.0, 3.8), "constr")
    F.seg(A, B, "geoTrait,line width=1.1pt")
    F.seg(D, C, "rep")
    F.seg(A, D, "rep")
    F.seg(B, C, "rep")
    F.compas(A, 3.0, 90, 10)
    F.compas(B, 3.0, 90, 10)
    angles_droits(F, [A, B, C, D], VE, 0.22)
    F.lcote(A, B, "5 cm", D)
    F.lcote(A, D, "3 cm", B)
    F.lcote(B, C, "3 cm", A)
    F.pt(A, "A", 225)
    F.pt(B, "B", 315)
    F.pt(C, "C", 30, coul=VE)
    F.pt(D, "D", 150, coul=VE)
    DONNEES["cours_constr_rect"] = {"A": A, "B": B, "C": C, "D": D}
    return F.code()


FIGURES["cours_constr_rect"] = cours_constr_rect()


# --- V. construire un losange à partir d'une diagonale
def cours_constr_losange():
    k = 0.55
    F = Fig(k)
    A, C = (0.0, 0.0), (6.0, 0.0)
    B, D = (3.0, -4.0), (3.0, 4.0)
    F.fill([A, B, C, D], "otGreen!10")
    F.compas_vers(A, D, 9)
    F.compas_vers(C, D, 9)
    F.compas_vers(A, B, 9)
    F.compas_vers(C, B, 9)
    F.seg(A, C, "geoTrait,line width=1.1pt")
    for p, q in ((A, B), (B, C), (C, D), (D, A)):
        F.seg(p, q, "rep")
    F.lcote(A, C, "6 cm", D, t=0.28)
    F.lcote(A, D, "5 cm", C)
    F.lcote(D, C, "5 cm", A)
    F.pt(A, "A", 180)
    F.pt(C, "C", 0)
    F.pt(B, "B", 270, coul=VE, d=0.4)
    F.pt(D, "D", 90, coul=VE, d=0.4)
    DONNEES["cours_constr_losange"] = {"A": A, "B": B, "C": C, "D": D}
    return F.code()


FIGURES["cours_constr_losange"] = cours_constr_losange()


# ====================================================================== EXERCICES
# --- 3776 : nommer un quadrilatère
E6, F6, G6, H6 = (0.0, 2.6), (4.6, 3.0), (5.2, 0.2), (0.6, 0.0)


def ex3776_enonce():
    F = Fig(0.85)
    quad(F, [E6, F6, G6, H6])
    noms_quad(F, [E6, F6, G6, H6], "EFGH")
    DONNEES["ex3776"] = {"E": E6, "F": F6, "G": G6, "H": H6}
    return F.code()


FIGURES["ex3776_enonce"] = ex3776_enonce()


def ex3776_corrige1():
    F = Fig(0.85)
    quad(F, [E6, F6, G6, H6])
    F.seg(E6, G6, "rep")
    F.seg(F6, H6, "rep")
    noms_quad(F, [E6, F6, G6, H6], "EFGH")
    legende(F, (2.6 * 0.85, -0.45), vert(r"les diagonales $[EG]$ et $[FH]$"))
    return F.code()


FIGURES["ex3776_corrige1"] = ex3776_corrige1()


def ex3776_corrige2():
    F = Fig(0.85)
    F.poly([E6, G6, F6, H6], "otRed!85!black,line width=1pt")
    noms_quad(F, [E6, F6, G6, H6], "EFGH")
    legende(F, (2.6 * 0.85, -0.45), r"\textcolor{otRed!85!black}{le tracé E $\to$ G $\to$ F $\to$ H : deux segments se croisent}")
    return F.code()


FIGURES["ex3776_corrige2"] = ex3776_corrige2()


# --- 3768 : reconnaître avec les codages (six figures)
def figures_3768(corrige=False):
    k = 0.7
    F = Fig(k)
    noms = []
    # 1 rectangle codé
    f1 = rect_pts(0.0, 0.0, 2.8, 1.6)
    quad(F, f1)
    angles_droits(F, f1)
    # 2 losange codé
    f2 = [(3.9, 0.8), (5.1, -0.1), (6.3, 0.8), (5.1, 1.7)]
    quad(F, f2)
    ticks_cotes(F, f2)
    # 3 carré penché (angles droits + côtés)
    f3 = rect_pts(7.6, -0.1, 1.8, 1.8, 25)
    quad(F, f3)
    angles_droits(F, f3, s=0.17)
    ticks_cotes(F, f3)
    # 4 losange posé comme un carré penché, sans angle droit codé
    c4 = (1.4, -2.6)
    s4 = 1.35
    f4 = [rot(p, c4, 15) for p in [(c4[0] - s4, c4[1]), (c4[0], c4[1] - 0.95), (c4[0] + s4, c4[1]), (c4[0], c4[1] + 0.95)]]
    quad(F, f4)
    ticks_cotes(F, f4)
    # 5 « rectangle » sans aucun codage
    f5 = rect_pts(3.9, -3.5, 2.6, 1.6)
    quad(F, f5)
    # 6 rectangle penché : 4 angles droits + deux côtés consécutifs égaux
    f6 = rect_pts(7.7, -3.5, 1.7, 1.7, -20)
    quad(F, f6)
    angles_droits(F, f6, s=0.17)
    F.tick(f6[0], f6[1], 1)
    F.tick(f6[1], f6[2], 1)
    legs = ((1.4, -0.45, "figure 1"), (5.1, -0.45, "figure 2"), (8.5, -0.45, "figure 3"),
            (1.4, -4.05, "figure 4"), (5.2, -4.05, "figure 5"), (8.55, -4.05, "figure 6"))
    reps = ("rectangle", "losange", "carré", "losange", "on ne sait pas", "carré")
    for (x, y, t), rep in zip(legs, reps):
        legende(F, (x * k, y * k), t, "otInk")
        if corrige:
            legende(F, (x * k, y * k - 0.42), vert(rep))
    DONNEES["ex3768"] = {"f1": f1, "f2": f2, "f3": f3, "f4": f4, "f5": f5, "f6": f6}
    return F.code()


FIGURES["ex3768_enonce"] = figures_3768(False)
FIGURES["ex3768_corrige"] = figures_3768(True)


# --- 3778 : carrés, rectangles, losanges (diagramme)
def ex3778_corrige():
    F = Fig(1.0)
    F.add(r"\draw[otMuted,line width=.8pt,rounded corners=10pt] (-0.4,-2.15) rectangle (8.4,2.35);")
    F.add(r"\fill[otSky,opacity=.55] (2.6,0) ellipse (2.5 and 1.55);")
    F.add(r"\fill[otGreen!25,opacity=.7] (5.4,0) ellipse (2.5 and 1.55);")
    F.add(r"\draw[otNavy,line width=.9pt] (2.6,0) ellipse (2.5 and 1.55);")
    F.add(r"\draw[otGreenDark,line width=.9pt] (5.4,0) ellipse (2.5 and 1.55);")
    F.texte((0.2, 2.05), "quadrilatères", "west", "txt", "otMuted", reel=False)
    F.texte((1.55, 0.0), r"\textbf{rectangles}", "center", "txt", NA, reel=False)
    F.texte((6.45, 0.0), r"\textbf{losanges}", "center", "txt", VE, reel=False)
    F.texte((4.0, 0.0), r"\textbf{carrés}", "center", "txt", "otInk", reel=False)
    F.texte((4.0, -1.85), "un carré est à la fois un rectangle et un losange", "center", "txt", "otMuted", reel=False)
    return F.code()


FIGURES["ex3778_corrige"] = ex3778_corrige()


# --- 3769 : rectangle ABCD, AB = 6 cm, BC = 4 cm
def ex3769_mainlevee():
    F = Fig(0.6, seed=7)
    A, B, C, D = (0.0, 0.0), (6.0, 0.0), (6.0, 4.0), (0.0, 4.0)
    F.poly([A, B, C, D], "mainV")
    angles_droits(F, [A, B, C, D], VE, 0.22)
    F.lcote(A, B, "6 cm", D)
    F.lcote(B, C, "4 cm", A)
    F.pts({"A": A, "B": B, "C": C, "D": D}, {"A": 225, "B": 315, "C": 45, "D": 135}, tc=VE, coul=VE)
    return F.code()


FIGURES["ex3769_corrige1"] = ex3769_mainlevee()


def ex3769_construction():
    k = 0.62
    F = Fig(k)
    A, B, C, D = (0.0, 0.0), (6.0, 0.0), (6.0, 4.0), (0.0, 4.0)
    F.fill([A, B, C, D], "otGreen!10")
    F.seg((0.0, -0.3), (0.0, 4.8), "constr")
    F.seg((6.0, -0.3), (6.0, 4.8), "constr")
    F.seg(A, B, "geoTrait,line width=1.1pt")
    for p, q in ((B, C), (C, D), (D, A)):
        F.seg(p, q, "rep")
    F.compas(A, 4.0, 90, 9)
    F.compas(B, 4.0, 90, 9)
    angles_droits(F, [A, B, C, D], VE, 0.22)
    F.lcote(A, B, "6 cm", D)
    F.lcote(B, C, "4 cm", A)
    F.lcote(D, C, vert("6 cm"), A)
    F.lcote(A, D, vert("4 cm"), B)
    F.pt(A, "A", 225)
    F.pt(B, "B", 315)
    F.pt(C, "C", 45, coul=VE)
    F.pt(D, "D", 135, coul=VE)
    DONNEES["ex3769"] = {"A": A, "B": B, "C": C, "D": D}
    return F.code()


FIGURES["ex3769_corrige2"] = ex3769_construction()


# --- 3771 : losange RSTU, côté 4 cm, diagonale RT = 6 cm
R1, T1 = (0.0, 0.0), (6.0, 0.0)
H71 = math.sqrt(16 - 9)
S1, U1 = (3.0, -H71), (3.0, H71)


def ex3771_enonce():
    F = Fig(0.6, seed=5)
    F.poly([R1, S1, T1, U1], "main")
    F.seg(R1, T1, "main")
    ticks_cotes(F, [R1, S1, T1, U1])
    F.lcote(R1, U1, "4 cm", T1)
    F.lcote(R1, T1, "6 cm", U1, t=0.3)
    noms_quad(F, [R1, S1, T1, U1], "RSTU")
    return F.code()


FIGURES["ex3771_enonce"] = ex3771_enonce()


def ex3771_corrige():
    k = 0.62
    F = Fig(k)
    O = (3.0, 0.0)
    F.fill([R1, S1, T1, U1], "otGreen!10")
    for p in (S1, U1):
        F.compas_vers(R1, p, 10)
        F.compas_vers(T1, p, 10)
    F.seg(R1, T1, "geoTrait,line width=1.1pt")
    for p, q in ((R1, S1), (S1, T1), (T1, U1), (U1, R1)):
        F.seg(p, q, "rep")
    F.seg(S1, U1, "repTir")
    F.droit(O, T1, U1, 0.2, VE)
    F.tick(R1, O, 1, VE)
    F.tick(O, T1, 1, VE)
    F.tick(S1, O, 2, VE)
    F.tick(O, U1, 2, VE)
    F.lcote(R1, U1, "4 cm", T1)
    F.lcote(R1, T1, "6 cm", U1, t=0.25)
    F.pt(R1, "R", 180)
    F.pt(T1, "T", 0)
    F.pt(S1, "S", 270, coul=VE, d=0.4)
    F.pt(U1, "U", 90, coul=VE, d=0.4)
    legende(F, (3.0 * k, -H71 * k - 0.85), vert(r"$SU \approx 5{,}3$ cm"))
    DONNEES["ex3771"] = {"R": R1, "S": S1, "T": T1, "U": U1, "O": O}
    return F.code()


FIGURES["ex3771_corrige"] = ex3771_corrige()


# --- 3770 : carré ABCD de côté 4,5 cm, puis ses quatre axes de symétrie
A70, B70, C70, D70 = (0.0, 0.0), (4.5, 0.0), (4.5, 4.5), (0.0, 4.5)


def ex3770_construction():
    k = 0.62
    F = Fig(k)
    F.fill([A70, B70, C70, D70], "otGreen!10")
    F.seg((0.0, -0.3), (0.0, 5.2), "constr")
    F.seg((4.5, -0.3), (4.5, 5.2), "constr")
    F.seg(A70, B70, "geoTrait,line width=1.1pt")
    for p, q in ((B70, C70), (C70, D70), (D70, A70)):
        F.seg(p, q, "rep")
    F.compas(A70, 4.5, 90, 9)
    F.compas(B70, 4.5, 90, 9)
    angles_droits(F, [A70, B70, C70, D70], VE, 0.22)
    ticks_cotes(F, [A70, B70, C70, D70], 1, VE)
    F.lcote(A70, B70, "4,5 cm", D70, t=0.3)
    F.pt(A70, "A", 225)
    F.pt(B70, "B", 315)
    F.pt(C70, "C", 45, coul=VE)
    F.pt(D70, "D", 135, coul=VE)
    DONNEES["ex3770"] = {"A": A70, "B": B70, "C": C70, "D": D70}
    return F.code()


FIGURES["ex3770_corrige1"] = ex3770_construction()


def ex3770_axes():
    k = 0.62
    F = Fig(k)
    F.fill([A70, B70, C70, D70], "otSky")
    F.poly([A70, B70, C70, D70])
    F.seg((2.25, -0.6), (2.25, 5.1), "repTir")
    F.seg((-0.6, 2.25), (5.1, 2.25), "repTir")
    F.seg((-0.45, -0.45), (4.95, 4.95), "repTir")
    F.seg((-0.45, 4.95), (4.95, -0.45), "repTir")
    F.pt(A70, "A", 250, d=0.2)
    F.pt(B70, "B", 290, d=0.2)
    F.pt(C70, "C", 70, d=0.2)
    F.pt(D70, "D", 110, d=0.2)
    legende(F, (2.25 * k, -0.75), vert("quatre axes de symétrie"))
    return F.code()


FIGURES["ex3770_corrige2"] = ex3770_axes()


# --- 3773 : trapèze rectangle ABCD, (AB) // (DC), angle A droit
A73, B73, C73, D73 = (0.0, 0.0), (6.0, 0.0), (4.0, 3.0), (0.0, 3.0)


def ex3773_enonce():
    F = Fig(0.6, seed=9)
    F.poly([A73, B73, C73, D73], "main")
    F.droit(A73, B73, D73, 0.22)
    F.lcote(A73, B73, "6 cm", D73)
    F.lcote(A73, D73, "3 cm", B73)
    F.lcote(D73, C73, "4 cm", A73)
    F.pts({"A": A73, "B": B73, "C": C73, "D": D73}, {"A": 225, "B": 315, "C": 45, "D": 135})
    return F.code()


FIGURES["ex3773_enonce"] = ex3773_enonce()


def ex3773_corrige():
    k = 0.65
    F = Fig(k)
    F.fill([A73, B73, C73, D73], "otGreen!10")
    F.seg((0.0, -0.3), (0.0, 3.8), "constr")
    F.seg((-0.4, 3.0), (6.4, 3.0), "constr")
    F.seg(A73, B73, "geoTrait,line width=1.1pt")
    for p, q in ((A73, D73), (D73, C73), (C73, B73)):
        F.seg(p, q, "rep")
    F.compas(A73, 3.0, 90, 9)
    F.compas(D73, 4.0, 0, 7)
    F.droit(A73, B73, D73, 0.22, VE)
    F.droit(D73, A73, C73, 0.22, VE)
    F.lcote(A73, B73, "6 cm", D73)
    F.lcote(A73, D73, "3 cm", B73)
    F.lcote(D73, C73, "4 cm", A73, t=0.45)
    F.pt(A73, "A", 225)
    F.pt(B73, "B", 315)
    F.pt(C73, "C", 35, coul=VE, d=0.26)
    F.pt(D73, "D", 135, coul=VE)
    legende(F, (3.0 * k, -0.55), vert(r"$BC \approx 3{,}6$ cm"))
    DONNEES["ex3773"] = {"A": A73, "B": B73, "C": C73, "D": D73}
    return F.code()


FIGURES["ex3773_corrige"] = ex3773_corrige()


# --- 3779 : programme de construction (carré EFGH, diagonales, cercle)
E79, F79, G79, H79 = (0.0, 0.0), (4.0, 0.0), (4.0, 4.0), (0.0, 4.0)
K79 = (2.0, 2.0)


def ex3779_enonce():
    k = 0.6
    F = Fig(k)
    rr = dist(K79, E79)
    F.cercle(K79, rr, "geoTrait")
    F.fill([E79, F79, G79, H79], "otSky")
    F.poly([E79, F79, G79, H79])
    F.seg(E79, G79)
    F.seg(F79, H79)
    angles_droits(F, [E79, F79, G79, H79], NA, 0.22)
    ticks_cotes(F, [E79, F79, G79, H79])
    F.pt(K79, "K", 270, d=0.24)
    noms_quad(F, [E79, F79, G79, H79], "EFGH")
    DONNEES["ex3779"] = {"E": E79, "F": F79, "G": G79, "H": H79, "K": K79, "r": rr}
    return F.code()


FIGURES["ex3779_enonce"] = ex3779_enonce()


def ex3779_corrige():
    k = 0.6
    F = Fig(k)
    A, B, C, D = (0.0, 0.0), (5.0, 0.0), (5.0, 3.0), (0.0, 3.0)
    F.fill([A, B, C, D], "otGreen!10")
    F.seg((0.0, -0.3), (0.0, 3.8), "constr")
    F.seg((-0.5, 3.0), (5.6, 3.0), "constr")
    F.seg(A, B, "geoTrait,line width=1.1pt")
    F.seg(A, D, "rep")
    F.seg(D, C, "rep")
    F.seg(B, C, "rep")
    angles_droits(F, [A, B, C, D], VE, 0.22)
    F.lcote(A, B, "5 cm", D)
    F.lcote(A, D, "3 cm", B)
    F.pt(A, "A", 225)
    F.pt(B, "B", 315)
    F.pt(C, "C", 45, coul=VE)
    F.pt(D, "D", 135, coul=VE)
    legende(F, (2.5 * k, -0.55), vert(r"étape corrigée : la parallèle à $(AB)$ passant par $D$"))
    return F.code()


FIGURES["ex3779_corrige"] = ex3779_corrige()


# --- 3775 : terrain 40 m sur 20 m, plan à 1 cm pour 5 m ; P à 20 m de A et 30 m de B
A75, B75, C75, D75 = (0.0, 0.0), (8.0, 0.0), (8.0, 4.0), (0.0, 4.0)
_xP = (16.0 - 36.0 + 64.0) / 16.0   # PA = 4 cm et PB = 6 cm sur le plan
P75 = (_xP, math.sqrt(16.0 - _xP ** 2))
H75 = (_xP, 0.0)


def ex3775_enonce():
    F = Fig(0.5, seed=4)
    F.poly([A75, B75, C75, D75], "main")
    angles_droits(F, [A75, B75, C75, D75], NA, 0.25)
    F.lcote(A75, B75, "40 m", D75)
    F.lcote(B75, C75, "20 m", A75)
    F.pts({"A": A75, "B": B75, "C": C75, "D": D75}, {"A": 225, "B": 315, "C": 45, "D": 135})
    return F.code()


FIGURES["ex3775_enonce"] = ex3775_enonce()


def ex3775_corrige():
    k = 0.6
    F = Fig(k)
    F.fill([A75, B75, C75, D75], "otGreen!10")
    F.poly([A75, B75, C75, D75])
    angles_droits(F, [A75, B75, C75, D75], NA, 0.22)
    F.arc(A75, 4.0, 10, 80, "compas")
    F.arc(B75, 6.0, 120, 165, "compas")
    F.seg(A75, P75, "rayon")
    F.seg(B75, P75, "rayon")
    F.seg(P75, H75, "repTir")
    F.droit(H75, B75, P75, 0.2, VE)
    F.lcote(A75, B75, "8 cm", D75, t=0.75)
    F.lcote(B75, C75, "4 cm", A75)
    F.pt(A75, "A", 225)
    F.pt(B75, "B", 315)
    F.pt(C75, "C", 45)
    F.pt(D75, "D", 135)
    F.pt(P75, "P", 100, coul=VE, d=0.2)
    F.pt(H75, "H", 270, coul=VE, d=0.2)
    legende(F, (4.0 * k, -0.75), r"\textcolor{otOrange!90!black}{$AP = 4$ cm et $BP = 6$ cm}")
    DONNEES["ex3775"] = {"A": A75, "B": B75, "C": C75, "D": D75, "P": P75, "H": H75}
    return F.code()


FIGURES["ex3775_corrige"] = ex3775_corrige()


# --- 3774 : jardin rectangulaire 8 m sur 6 m (1 cm pour 1 m), allée IJKL
A74, B74, C74, D74 = (0.0, 0.0), (8.0, 0.0), (8.0, 6.0), (0.0, 6.0)
I74, J74, K74, L74 = (4.0, 0.0), (8.0, 3.0), (4.0, 6.0), (0.0, 3.0)


def jardin(corrige):
    k = 0.55
    F = Fig(k)
    F.fill([A74, B74, C74, D74], "otGreen!12")
    F.poly([A74, B74, C74, D74])
    F.fill([I74, J74, K74, L74], "otSand" if False else "otSky")
    F.poly([I74, J74, K74, L74], "rep" if corrige else "geoTrait")
    codes_milieux(F, ((A74, B74, 1), (B74, C74, 2), (C74, D74, 1), (D74, A74, 2)))
    angles_droits(F, [A74, B74, C74, D74], NA, 0.25)
    if corrige:
        F.seg((4.0, -0.7), (4.0, 6.7), "repTir")
        F.seg((-0.7, 3.0), (8.7, 3.0), "repTir")
        for p, q in ((I74, J74), (J74, K74), (K74, L74), (L74, I74)):
            F.tick(p, q, 3, VE, t=0.35)
    else:
        # cotes extérieures : « 8 m » pour tout [AB], « 6 m » pour tout [BC]
        cot = r"\draw[<->,>=stealth,otMuted,line width=.5pt] %s -- %s node[midway,lab,fill=white,inner sep=1.5pt,text=otInk] {%s};"
        rap = r"\draw[otMuted,line width=.35pt] %s -- %s %s -- %s;"
        F.add(cot % (F.P((0, -1.55)), F.P((8, -1.55)), "8 m"))
        F.add(rap % (F.P((0, -0.35)), F.P((0, -1.8)), F.P((8, -0.35)), F.P((8, -1.8))))
        F.add(cot % (F.P((9.7, 0)), F.P((9.7, 6)), "6 m"))
        F.add(rap % (F.P((8.35, 0)), F.P((9.95, 0)), F.P((8.35, 6)), F.P((9.95, 6))))
    F.pt(A74, "A", 225)
    F.pt(B74, "B", 315)
    F.pt(C74, "C", 45)
    F.pt(D74, "D", 135)
    F.pt(I74, "I", 315 if corrige else 270, d=0.22)
    F.pt(J74, "J", 45 if corrige else 0, d=0.22)
    F.pt(K74, "K", 45 if corrige else 90, d=0.22)
    F.pt(L74, "L", 135 if corrige else 180, d=0.22)
    DONNEES["ex3774"] = {"A": A74, "B": B74, "C": C74, "D": D74, "I": I74, "J": J74, "K": K74, "L": L74}
    return F.code()


FIGURES["ex3774_enonce"] = jardin(False)
FIGURES["ex3774_corrige"] = jardin(True)


# ------------------------------------------------------------------ reprise des schémas (17/11)
def cours_programme_carre():
    F = Fig(0.75)
    E, Fp, G, H = (0.0, 0.0), (4.0, 0.0), (4.0, 4.0), (0.0, 4.0)
    F.fill([E, Fp, G, H], "otGreen!10")
    F.seg((0.0, -0.3), (0.0, 4.8), "constr")
    F.seg((4.0, -0.3), (4.0, 4.8), "constr")
    F.seg(E, Fp, "geoTrait,line width=1.1pt")
    F.seg(H, G, "rep")
    F.seg(E, H, "rep")
    F.seg(Fp, G, "rep")
    F.compas(E, 4.0, 90, 10)
    F.compas(Fp, 4.0, 90, 10)
    angles_droits(F, [E, Fp, G, H], VE, 0.22)
    F.lcote(E, Fp, "1. 4 cm", H)
    F.lcote(E, H, "3. 4 cm", Fp)
    F.lcote(Fp, G, "3. 4 cm", E)
    F.pt(E, "E", 225)
    F.pt(Fp, "F", 315)
    F.pt(G, "G", 30, coul=VE)
    F.pt(H, "H", 150, coul=VE)
    legende(F, (2.0 * 0.75, -1.05), r"2. perpendiculaires en $E$ et $F$ (pointillés) ; 4. tracer $[HG]$")
    return F.code()


FIGURES["cours_programme_carre"] = cours_programme_carre()


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
