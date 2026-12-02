# -*- coding: utf-8 -*-
r"""Figures de la notion 144 (6e : Médiatrice et équidistance), style des livres.

Compilées par outils/figures_livre.py. Bleu marine = données, vert foncé = construction
et éléments de réponse (corrigés), orange = angles donnés. Les figures « à main levée »
des énoncés sont tracées d'un trait légèrement irrégulier et ne portent que les données.

Toutes les constructions sont calculées en vraie grandeur (en cm), puis réduites d'un
facteur k pour tenir dans l'écran : DONNEES garde les coordonnées réelles, relues et
contrôlées par verif_144.py (sympy). Outils géométriques et classe Fig repris des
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




# ====================================================================== OUTILS 144
def droite_mediatrice(F, p, q, avant=1.6, apres=1.6, style="rep"):
    """Trace la médiatrice de [pq] (de part et d'autre du milieu) ; renvoie (milieu, direction)."""
    m = lerp(p, q, 0.5)
    d = direc(p, q) + 90
    F.seg(pol(m, -apres, d), pol(m, avant, d), style)
    return m, d


def coder_mediatrice(F, p, q, coul=VE, n=1):
    m = lerp(p, q, 0.5)
    F.tick(p, m, n, NA)
    F.tick(m, q, n, NA)
    d = direc(p, q) + 90
    F.droit(m, q, pol(m, 1.0, d), 0.2, coul)
    return m


def pointilles(F, p, q, coul="otOrange!90!black"):
    F.seg(p, q, "%s,line width=.75pt,dash pattern=on 3.5pt off 2pt" % coul)


# ====================================================================== COURS
def cours_definition():
    F = Fig(0.9)
    A, B = (0.0, 0.0), (5.0, 0.0)
    F.seg(A, B, "geoTrait,line width=1.1pt")
    M, d = droite_mediatrice(F, A, B, 2.0, 1.6)
    coder_mediatrice(F, A, B)
    F.pt(A, "A", 180)
    F.pt(B, "B", 0)
    F.pt(M, "M", 225, coul=VE, d=0.2)
    F.texte((2.65 * 0.9, 1.75 * 0.9), vert("$(d)$"), "west", reel=False)
    DONNEES["cours_definition"] = {"A": A, "B": B, "M": M}
    return F.code()


FIGURES["cours_definition"] = cours_definition()


def cours_compas():
    k = 0.8
    F = Fig(k)
    A, B = (0.0, 0.0), pol((0.0, 0.0), 5.0, 15)
    r = 3.6
    P, Q = mediatrice_arcs(F, A, B, r, demi=10)
    F.seg(lerp(Q, P, -0.15), lerp(Q, P, 1.15), "rep")
    F.seg(A, B, "geoTrait,line width=1.1pt")
    F.pt(A, "A", 195)
    F.pt(B, "B", 15)
    F.nom(P, "P", 15, 0.38, VE)
    F.nom(Q, "Q", 15, 0.38, VE)
    legende(F, (2.4 * k, Q[1] * k - 1.2), vert("même écartement de compas pour les quatre arcs"))
    DONNEES["cours_compas"] = {"A": A, "B": B, "P": P, "Q": Q, "r": r}
    return F.code()


FIGURES["cours_compas"] = cours_compas()


def cours_propriete():
    k = 0.85
    F = Fig(k)
    A, B = (0.0, 0.0), (6.0, 0.0)
    P = (3.0, 3.2)
    Q = (1.3, 2.6)
    F.seg(A, B, "geoTrait,line width=1.1pt")
    droite_mediatrice(F, A, B, 3.9, 1.0)
    coder_mediatrice(F, A, B)
    pointilles(F, P, A)
    pointilles(F, P, B)
    F.tick(P, A, 2, "otOrange!90!black", t=0.55)
    F.tick(P, B, 2, "otOrange!90!black", t=0.55)
    pointilles(F, Q, A, "otRed!85!black")
    pointilles(F, Q, B, "otRed!85!black")
    F.pt(A, "A", 200)
    F.pt(B, "B", 340)
    F.pt(P, "P", 40, coul=VE)
    F.pt(Q, "Q", 120, coul="otRed!85!black", tc="otRed!85!black")
    legende(F, (3.0 * k, -1.2 * k), r"\textcolor{otOrange!90!black}{$P$ sur la médiatrice : $PA = PB$}")
    legende(F, (3.0 * k, -1.2 * k - 0.45), r"\textcolor{otRed!85!black}{$Q$ hors de la médiatrice : $QA \neq QB$}")
    DONNEES["cours_propriete"] = {"A": A, "B": B, "P": P, "Q": Q}
    return F.code()


FIGURES["cours_propriete"] = cours_propriete()


def cours_isocele():
    k = 0.85
    F = Fig(k)
    B, C = (0.0, 0.0), (5.0, 0.0)
    A = (2.5, 3.4)
    F.fill([A, B, C])
    F.poly([A, B, C])
    droite_mediatrice(F, B, C, 4.2, 0.9)
    coder_mediatrice(F, B, C)
    F.tick(A, B, 2, t=0.45)
    F.tick(A, C, 2, t=0.45)
    F.pt(A, "A", 30, d=0.2)
    F.pt(B, "B", 200)
    F.pt(C, "C", 340)
    legende(F, (2.5 * k, -1.0 * k), vert(r"$A$ est sur la médiatrice de la base $[BC]$"))
    DONNEES["cours_isocele"] = {"A": A, "B": B, "C": C}
    return F.code()


FIGURES["cours_isocele"] = cours_isocele()


# ====================================================================== EXERCICES
# --- 3461 : reconnaître une médiatrice (quatre cas)
def ex3461(corrige):
    k = 0.75
    F = Fig(k)
    # a) perpendiculaire, pas au milieu
    A, B = (-0.4, 0.0), (3.8, 0.0)
    H = (1.0, 0.0)
    F.seg(A, B, "geoTrait,line width=1.1pt")
    F.seg((1.0, -1.1), (1.0, 1.3), "otNavy,line width=.9pt")
    F.droit(H, B, (1.0, 1.0), 0.18)
    F.texte((0.3 * k, -0.3), "1 cm", "north", reel=False)
    F.texte((2.4 * k, -0.3), "2 cm", "north", reel=False)
    # b) par le milieu, pas perpendiculaire
    C, D = (6.8, 0.0), (9.8, 0.0)
    M2 = (8.3, 0.0)
    F.seg(C, D, "geoTrait,line width=1.1pt")
    F.seg(pol(M2, -1.2, 62), pol(M2, 1.4, 62), "otNavy,line width=.9pt")
    F.tick(C, M2, 1)
    F.tick(M2, D, 1)
    # c) par le milieu et perpendiculaire
    E, G = (0.0, -4.2), (3.0, -4.2)
    M3 = (1.5, -4.2)
    F.seg(E, G, "geoTrait,line width=1.1pt")
    F.seg((1.5, -5.3), (1.5, -2.9), "otNavy,line width=.9pt")
    F.tick(E, M3, 1)
    F.tick(M3, G, 1)
    F.droit(M3, G, (1.5, -3.4), 0.18)
    # d) aucun codage
    I, J = (6.8, -4.2), (9.8, -4.2)
    F.seg(I, J, "geoTrait,line width=1.1pt")
    F.seg((8.3, -5.3), (8.3, -2.9), "otNavy,line width=.9pt")
    for (x, y, t, rep) in ((1.5, -1.55, "figure 1", "non : pas au milieu"),
                           (8.3, -1.55, "figure 2", "non : pas perpendiculaire"),
                           (1.5, -5.75, "figure 3", "oui : c'est la médiatrice"),
                           (8.3, -5.75, "figure 4", "on ne peut pas savoir")):
        legende(F, (x * k, y * k), t, "otInk")
        if corrige:
            legende(F, (x * k, y * k - 0.42), vert(rep))
    for p, n, a in ((A, "A", 180), (B, "B", 0), (C, "C", 180), (D, "D", 0), (E, "E", 180), (G, "F", 0),
                    (I, "G", 180), (J, "H", 0)):
        F.pt(p, n, a)
    return F.code()


FIGURES["ex3461_enonce"] = ex3461(False)
FIGURES["ex3461_corrige"] = ex3461(True)


# --- 3462 : médiatrice à la règle graduée et à l'équerre (AB = 7 cm)
def ex3462_corrige():
    k = 0.75
    F = Fig(k)
    A, B = (0.0, 0.0), (7.0, 0.0)
    F.seg(A, B, "geoTrait,line width=1.1pt")
    M, d = droite_mediatrice(F, A, B, 2.2, 1.6)
    coder_mediatrice(F, A, B)
    F.lcote(A, M, "3,5 cm", (3.5, 2.0), t=0.5)
    F.lcote(M, B, "3,5 cm", (3.5, 2.0), t=0.5)
    F.pt(A, "A", 180)
    F.pt(B, "B", 0)
    F.pt(M, "M", 225, coul=VE, d=0.22)
    F.texte((3.65 * k, 2.0 * k), vert("$(d)$"), "west", reel=False)
    DONNEES["ex3462"] = {"A": A, "B": B, "M": M}
    return F.code()


FIGURES["ex3462_corrige"] = ex3462_corrige()


# --- 3464 : déduire des distances (AB = 6 cm, M et N sur la médiatrice, P hors)
A64, B64 = (0.0, 0.0), (6.0, 0.0)
M64 = (3.0, 4.0)
N64 = (3.0, -math.sqrt(4.2 ** 2 - 9.0))
P64 = (1.2, 2.5)


def ex3464(corrige):
    k = 0.7
    F = Fig(k)
    F.seg(A64, B64, "geoTrait,line width=1.1pt")
    droite_mediatrice(F, A64, B64, 4.8, 3.6, "geoTrait")
    coder_mediatrice(F, A64, B64, NA)
    pointilles(F, M64, A64)
    pointilles(F, N64, B64)
    if corrige:
        pointilles(F, M64, B64, VE)
        pointilles(F, N64, A64, VE)
    F.pt(A64, "A", 180)
    F.pt(B64, "B", 0)
    F.pt(M64, "M", 40)
    F.pt(N64, "N", 320)
    F.pt(P64, "P", 135)
    F.texte((2.85 * k, 4.75 * k), "$(d)$", "east", reel=False)
    F.lcote(M64, A64, r"\textcolor{otOrange!90!black}{5 cm}", B64, t=0.55)
    F.lcote(N64, B64, r"\textcolor{otOrange!90!black}{4,2 cm}", A64, t=0.5)
    if corrige:
        F.lcote(M64, B64, vert("5 cm"), A64, t=0.55)
        F.lcote(N64, A64, vert("4,2 cm"), B64, t=0.5)
    DONNEES["ex3464"] = {"A": A64, "B": B64, "M": M64, "N": N64, "P": P64}
    return F.code()


FIGURES["ex3464_enonce"] = ex3464(False)
FIGURES["ex3464_corrige"] = ex3464(True)


# --- 3467 : médiatrice au compas d'un segment oblique de 9 cm
def ex3467_corrige():
    k = 0.6
    F = Fig(k)
    A = (0.0, 0.0)
    B = pol(A, 9.0, 25)
    r = 6.0
    P, Q = mediatrice_arcs(F, A, B, r, demi=8)
    F.seg(lerp(Q, P, -0.12), lerp(Q, P, 1.12), "rep")
    F.seg(A, B, "geoTrait,line width=1.1pt")
    M = lerp(A, B, 0.5)
    F.tick(A, M, 1, NA)
    F.tick(M, B, 1, NA)
    F.droit(M, B, P, 0.2, VE)
    F.pt(A, "A", 205)
    F.pt(B, "B", 25)
    F.nom(P, "P", 25, 0.35, VE)
    F.nom(Q, "Q", 25, 0.35, VE)
    legende(F, (B[0] * k / 2, Q[1] * k - 1.1), vert("rayon 6 cm pour les quatre arcs"))
    DONNEES["ex3467"] = {"A": A, "B": B, "P": P, "Q": Q, "r": r}
    return F.code()


FIGURES["ex3467_corrige"] = ex3467_corrige()


# --- 3470 : trier des points (AB = 8 cm)
A70, B70 = (0.0, 0.0), (8.0, 0.0)
PTS70 = {"C": (4.0, 3.0), "D": (4.0, 0.0), "E": (3.0, 0.0),
         "F": (4.0, -math.sqrt(36.0 - 16.0)),
         "G": ((36.0 - 42.25 + 64.0) / 16.0, math.sqrt(36.0 - ((36.0 - 42.25 + 64.0) / 16.0) ** 2))}


def ex3470_corrige():
    k = 0.6
    F = Fig(k)
    F.seg(A70, B70, "geoTrait,line width=1.1pt")
    droite_mediatrice(F, A70, B70, 4.4, 5.3)
    coder_mediatrice(F, A70, B70)
    F.pt(A70, "A", 180)
    F.pt(B70, "B", 0)
    for n, p in PTS70.items():
        sur = abs(p[0] - 4.0) < 1e-9
        coul = VE if sur else "otRed!85!black"
        a = {"C": 30, "D": 315, "E": 250, "F": 30, "G": 135}[n]
        F.pt(p, n, a, coul=coul, tc=coul, d=0.2)
    legende(F, (4.0 * k, -5.3 * k - 0.4), vert(r"sur la médiatrice : $C$, $D$, $F$")
            + r" \textcolor{otRed!85!black}{; pas dessus : $E$, $G$}")
    DONNEES["ex3470"] = {"A": A70, "B": B70, **PTS70}
    return F.code()


FIGURES["ex3470_corrige"] = ex3470_corrige()


# --- 3468 : triangle isocèle de base 7 cm et de côtés 6 cm
B68, C68 = (0.0, 0.0), (7.0, 0.0)
A68 = (3.5, math.sqrt(36.0 - 3.5 ** 2))


def ex3468_corrige():
    k = 0.6
    F = Fig(k)
    F.fill([A68, B68, C68], "otGreen!10")
    droite_mediatrice(F, B68, C68, A68[1] + 0.9, 1.0, "constr")
    coder_mediatrice(F, B68, C68)
    F.compas_vers(B68, A68, 8)
    F.seg(B68, C68, "geoTrait,line width=1.1pt")
    F.seg(A68, B68, "rep")
    F.seg(A68, C68, "rep")
    F.tick(A68, B68, 2, VE, t=0.45)
    F.tick(A68, C68, 2, VE, t=0.45)
    F.add(r"\draw[<->,>=stealth,otMuted,line width=.5pt] %s -- %s node[midway,lab,fill=white,inner sep=1.5pt,text=otInk] {7 cm};"
          % (F.P((0.0, -1.4)), F.P((7.0, -1.4))))
    F.add(r"\draw[otMuted,line width=.35pt] %s -- %s %s -- %s;"
          % (F.P((0.0, -0.3)), F.P((0.0, -1.65)), F.P((7.0, -0.3)), F.P((7.0, -1.65))))
    F.lcote(B68, A68, vert("6 cm"), C68)
    F.pt(B68, "B", 200)
    F.pt(C68, "C", 340)
    F.pt(A68, "A", 20, coul=VE, d=0.3)
    DONNEES["ex3468"] = {"A": A68, "B": B68, "C": C68}
    return F.code()


FIGURES["ex3468_corrige"] = ex3468_corrige()


# --- 3473 : la borne équidistante de deux maisons, sur la route (1 cm pour 100 m)
A73, B73 = (0.0, 0.0), (5.0, 2.0)
M73 = (2.5, 1.0)
K73 = (1.3, 4.0)


def ex3473(corrige):
    k = 0.75
    F = Fig(k)
    F.seg((-1.0, 4.0), (7.0, 4.0), "otMuted,line width=2.2pt")
    F.texte((6.9 * k, 4.32 * k), "route", "east", "txt", "otMuted", reel=False)
    for p, n, a in ((A73, "A", 225), (B73, "B", 0)):
        F.add(r"\fill[otOrange!80!black] %s rectangle %s;" % (F.Q((p[0] * k - 0.13, p[1] * k - 0.11)),
                                                            F.Q((p[0] * k + 0.13, p[1] * k + 0.11))))
        F.nom(p, n, a, 0.28)
    if corrige:
        F.seg(A73, B73, "pointille")
        d = direc(A73, B73) + 90
        F.seg(pol(M73, -1.3, d), pol(M73, 4.0, d), "rep")
        F.droit(M73, B73, pol(M73, 1.0, d), 0.2, VE)
        F.tick(A73, M73, 1, NA)
        F.tick(M73, B73, 1, NA)
        pointilles(F, K73, A73)
        pointilles(F, K73, B73)
        F.pt(K73, "K", 55, coul=VE, d=0.32)
    legende(F, (3.0 * k, -0.85), "1 cm sur le plan représente 100 m")
    DONNEES["ex3473"] = {"A": A73, "B": B73, "K": K73, "M": M73}
    return F.code()


FIGURES["ex3473_enonce"] = ex3473(False)
FIGURES["ex3473_corrige"] = ex3473(True)


# --- 3476 : équidistant de A et B (AB = 8 cm) et à une distance donnée de A
def ex3476_corrige():
    k = 0.3
    F = Fig(k)
    for i, (r, titre, coul) in enumerate(((5.0, "rayon 5 cm|2 points", VE),
                                          (4.0, "rayon 4 cm|1 point", "otOrange!90!black"),
                                          (3.0, "rayon 3 cm|aucun point", "otRed!85!black"))):
        ox, oy = 0.0, -i * 12.2
        A, B = (ox, oy), (ox + 8.0, oy)
        F.seg(A, B, "geoTrait,line width=1.1pt")
        droite_mediatrice(F, A, B, 5.6, 5.6, "geoTrait")
        F.cercle(A, r, "%s,line width=.8pt" % coul)
        F.pt(A, "A", 225)
        F.pt(B, "B", 315)
        if r > 4:
            h = math.sqrt(r * r - 16.0)
            F.pt((ox + 4.0, oy + h), None, coul=coul)
            F.pt((ox + 4.0, oy - h), None, coul=coul)
        elif r == 4:
            F.pt((ox + 4.0, oy), None, coul=coul)
        l1, l2 = titre.split("|")
        F.texte((10.0 * k, oy * k + 0.24), r"\textcolor{%s}{%s}" % (coul, l1), "west", "txt", reel=False)
        F.texte((10.0 * k, oy * k - 0.24), r"\textcolor{%s}{%s}" % (coul, l2), "west", "txt", reel=False)
    return F.code()


FIGURES["ex3476_corrige"] = ex3476_corrige()


# --- 3479 : le cerf-volant ACBD (AC = BC = 4 cm, AD = BD = 7 cm, AB = 6 cm)
A79, B79 = (0.0, 0.0), (6.0, 0.0)
C79 = (3.0, -math.sqrt(16.0 - 9.0))
D79 = (3.0, math.sqrt(49.0 - 9.0))


def ex3479_enonce():
    F = Fig(0.45, seed=6)
    F.poly([A79, C79, B79, D79], "main")
    F.seg(A79, B79, "main")
    F.tick(A79, C79, 1)
    F.tick(B79, C79, 1)
    F.tick(A79, D79, 2)
    F.tick(B79, D79, 2)
    F.pt(A79, "A", 180)
    F.pt(B79, "B", 0)
    F.pt(C79, "C", 270)
    F.pt(D79, "D", 90)
    legende(F, (3.0 * 0.45, C79[1] * 0.45 - 0.95), "figure à main levée")
    return F.code()


FIGURES["ex3479_enonce"] = ex3479_enonce()


def ex3479_corrige():
    k = 0.45
    F = Fig(k)
    F.fill([A79, C79, B79, D79], "otGreen!10")
    for p in (C79, D79):
        F.compas_vers(A79, p, 7)
        F.compas_vers(B79, p, 7)
    F.seg(A79, B79, "geoTrait,line width=1.1pt")
    for p, q in ((A79, C79), (C79, B79), (B79, D79), (D79, A79)):
        F.seg(p, q, "rep")
    F.seg(lerp(C79, D79, -0.1), lerp(C79, D79, 1.1), "repTir")
    I = (3.0, 0.0)
    F.droit(I, B79, D79, 0.22, VE)
    F.tick(A79, I, 1, VE)
    F.tick(I, B79, 1, VE)
    F.pt(A79, "A", 180)
    F.pt(B79, "B", 0)
    F.pt(C79, "C", 315, coul=VE, d=0.3)
    F.pt(D79, "D", 45, coul=VE, d=0.3)
    F.pt(I, "I", 225, coul=VE, d=0.22)
    legende(F, (3.0 * k, C79[1] * k - 0.95), vert(r"$(CD)$ est la médiatrice de $[AB]$"))
    DONNEES["ex3479"] = {"A": A79, "B": B79, "C": C79, "D": D79, "I": I}
    return F.code()


FIGURES["ex3479_corrige"] = ex3479_corrige()


# --- 3475 : la fontaine du square carré ABCD (60 m, 1 cm pour 10 m)
A75, B75, C75, D75 = (0.0, 0.0), (6.0, 0.0), (6.0, 6.0), (0.0, 6.0)
O75 = (3.0, 3.0)
S75 = (3.0, 4.0)


def ex3475(corrige):
    k = 0.6
    F = Fig(k)
    F.fill([A75, B75, C75, D75], "otGreen!12")
    F.poly([A75, B75, C75, D75])
    angles_droits = [(A75, B75, D75), (B75, C75, A75), (C75, D75, B75), (D75, A75, C75)]
    for o, p, q in angles_droits:
        F.droit(o, p, q, 0.22)
    if corrige:
        F.seg((3.0, -0.8), (3.0, 6.8), "rep")
        F.seg((-0.8, 3.0), (6.8, 3.0), "rep")
        F.tick(A75, (3.0, 0.0), 1)
        F.tick((3.0, 0.0), B75, 1)
        F.tick(B75, (6.0, 3.0), 2)
        F.tick((6.0, 3.0), C75, 2)
        for p in (A75, B75, C75, D75):
            pointilles(F, O75, p, "otOrange!90!black")
        F.pt(O75, "O", 300, coul=VE, d=0.25)
        pointilles(F, S75, A75, "otRed!85!black")
        pointilles(F, S75, B75, "otRed!85!black")
        F.pt(S75, "S", 30, coul="otRed!85!black", tc="otRed!85!black", d=0.22)
    F.pt(A75, "A", 225)
    F.pt(B75, "B", 315)
    F.pt(C75, "C", 45)
    F.pt(D75, "D", 135)
    if not corrige:
        F.lcote(A75, B75, "60 m", D75)
    DONNEES["ex3475"] = {"A": A75, "B": B75, "C": C75, "D": D75, "O": O75, "S": S75}
    return F.code()


FIGURES["ex3475_enonce"] = ex3475(False)
FIGURES["ex3475_corrige"] = ex3475(True)


# ------------------------------------------------------------------ reprise des schémas (17/11)
def cours_abri():
    k = 0.75
    F = Fig(k)
    E, Fp = (0.0, 0.0), (5.0, 1.5)
    M = lerp(E, Fp, 0.5)
    d = direc(E, Fp) + 90
    u = (math.cos(math.radians(d)), math.sin(math.radians(d)))
    y_r = -2.6
    t = (y_r - M[1]) / u[1]
    abri = (M[0] + t * u[0], M[1] + t * u[1])
    F.seg((-1.0, y_r), (6.2, y_r), "geoTrait,otNavy!70,line width=1.6pt")
    F.texte((6.2, y_r), r"ruisseau $(r)$", "west", "lab", "otNavy")
    F.seg((M[0] + (t - .9) * u[0], M[1] + (t - .9) * u[1]), (M[0] + 2.2 * u[0], M[1] + 2.2 * u[1]), "rep")
    F.seg(E, Fp, "geoTrait,line width=1.1pt")
    F.tick(E, M, 1, NA)
    F.tick(M, Fp, 1, NA)
    F.droit(M, Fp, (M[0] + u[0], M[1] + u[1]), 0.2, VE)
    F.seg(E, abri, "geoTrait,otMuted,dashed")
    F.seg(Fp, abri, "geoTrait,otMuted,dashed")
    F.pt(E, "E", 200)
    F.pt(Fp, "F", 20)
    F.pt(abri, None, coul=VE)
    F.nom(abri, r"\text{abri}", 320, 0.3, VE)
    legende(F, (2.5 * k, (y_r - 1.0) * k), vert("médiatrice de $[EF]$ et ruisseau : l’abri est à leur intersection"))
    return F.code()


def cours_trois_points():
    k = 0.75
    F = Fig(k)
    A, B, C = (0.0, 0.0), (5.0, 0.4), (1.6, 3.6)
    ax, ay, bx, by, cx, cy = A[0], A[1], B[0], B[1], C[0], C[1]
    dd = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ox = ((ax ** 2 + ay ** 2) * (by - cy) + (bx ** 2 + by ** 2) * (cy - ay) + (cx ** 2 + cy ** 2) * (ay - by)) / dd
    oy = ((ax ** 2 + ay ** 2) * (cx - bx) + (bx ** 2 + by ** 2) * (ax - cx) + (cx ** 2 + cy ** 2) * (bx - ax)) / dd
    O = (ox, oy)
    r = dist(O, A)
    F.cercle(O, r, "geoTrait,otGreenDark!70")
    for p, q in [(A, B), (B, C)]:
        m = lerp(p, q, 0.5)
        F.seg(pol(m, -0.8, direc(m, O)), pol(m, dist(m, O) + 1.0, direc(m, O)), "rep")
        F.droit(m, q, O, 0.18, VE)
        F.tick(p, m, 1, NA)
        F.tick(m, q, 1, NA)
    F.poly([A, B, C], "geoTrait,otMuted")
    for p, n, a in [(A, "A", 220), (B, "B", 330), (C, "C", 120)]:
        F.pt(p, n, a)
    F.pt(O, None, coul=VE)
    F.nom(O, "O", 165, 0.3, VE)
    legende(F, (O[0] * k, (O[1] - r - .5) * k), vert("$OA = OB = OC$ : cercle de centre $O$ passant par $A$, $B$, $C$"))
    return F.code()


FIGURES["cours_abri"] = cours_abri()
FIGURES["cours_trois_points"] = cours_trois_points()


# ------------------------------------------------------------------ reprise des schémas (17/11)
def ex3467_q1():
    k = 0.6
    F = Fig(k)
    A, B = (0.0, 0.0), (9.0, 0.0)
    F.seg(A, B, "geoTrait,line width=1.1pt")
    F.arc(A, 4.0, -38, 38, "otOrange!90!black,line width=.9pt")
    F.arc(B, 4.0, 142, 218, "otOrange!90!black,line width=.9pt")
    F.pt(A, "A", 180)
    F.pt(B, "B", 0)
    F.texte((4.5 * k, 2.75 * k), r"rayon $4$ cm : les arcs ne se rejoignent pas", "south", "txt", "otOrange!90!black", reel=False)
    F.texte((4.5 * k, -2.75 * k), r"il reste $1$ cm entre les arcs :\\$4 + 4 = 8$ cm, moins que $AB = 9$ cm ;\\il faut un rayon de plus de $4{,}5$ cm", "north", "txt,align=center", "otGreenDark", reel=False)
    return F.code()


FIGURES["ex3467_q1_corrige"] = ex3467_q1()


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
