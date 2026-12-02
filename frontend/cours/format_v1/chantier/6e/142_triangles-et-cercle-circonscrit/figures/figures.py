# -*- coding: utf-8 -*-
r"""Figures de la notion 142 (6e : Triangles et cercle circonscrit), style des livres.

Compilées par outils/figures_livre.py. Bleu marine = données, vert foncé = construction
et éléments de réponse (corrigés), orange = angles donnés. Les figures « à main levée »
des énoncés sont tracées d'un trait légèrement irrégulier et ne portent que les données.

Toutes les constructions sont calculées en vraie grandeur (en cm), puis réduites d'un
facteur k pour tenir dans l'écran : DONNEES garde les coordonnées réelles, relues et
contrôlées par verif_142.py (sympy). Outils géométriques et classe Fig repris des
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


# ====================================================================== COURS
# --- I. vocabulaire : sommet, côté opposé, angle ; figure à main levée codée
def cours_vocabulaire():
    F = Fig(1.0, seed=11)
    B, C, A = (0.0, 0.0), (4.0, 0.0), (1.3, 2.6)
    F.fill([A, B, C])
    F.poly([A, B, C])
    F.seg(B, C, "rep")
    F.angle(A, B, C, 0.45, None, coul=OR)
    F.pts({"A": A, "B": B, "C": C}, {"A": 90, "B": 200, "C": 340})
    F.texte((2.0, -0.38), vert(r"côté $[BC]$, opposé à $A$"), "north", "txt", reel=False)
    F.texte((A[0] - 0.35, A[1] - 0.2), r"\textcolor{otOrange!90!black}{angle $\widehat{BAC}$}", "east", "txt", reel=False)
    # figure à main levée codée : EFG isocèle en E, EF = 4 cm, FG = 3 cm
    dx = 5.05
    Fp, G, E = (dx, 0.0), (dx + 2.4, 0.0), (dx + 1.2, 2.7)
    F.poly([E, Fp, G], "main")
    F.tick(E, Fp, 2, t=0.62)
    F.tick(E, G, 2, t=0.62)
    F.lcote(E, Fp, "4 cm", G, t=0.35)
    F.lcote(Fp, G, "3 cm", E)
    F.pts({"E": E, "F": Fp, "G": G}, {"E": 90, "F": 200, "G": 340})
    legende(F, (dx + 1.25, -0.62), "figure à main levée codée")
    DONNEES["cours_vocabulaire"] = {"A": A, "B": B, "C": C}
    return F.code()


FIGURES["cours_vocabulaire"] = cours_vocabulaire()


# --- I. triangles particuliers
def cours_particuliers():
    F = Fig(1.0)
    # isocèle en A
    B, C = (0.0, 0.0), (2.4, 0.0)
    A = (1.2, 2.3)
    F.fill([A, B, C])
    F.poly([A, B, C])
    F.tick(A, B, 2)
    F.tick(A, C, 2)
    F.angle(B, C, A, 0.42)
    F.angle(C, A, B, 0.42)
    F.pts({"A": A, "B": B, "C": C}, {"A": 90, "B": 200, "C": 340})
    F.texte((1.2, -0.1), r"\textcolor{otMuted}{base}", "north", "txt", reel=False)
    legende(F, (1.2, -0.62), r"isocèle en $A$")
    # équilatéral
    dx = 4.4
    E, Fp = (dx, 0.0), (dx + 2.4, 0.0)
    D = (dx + 1.2, 2.4 * math.sqrt(3) / 2)
    F.fill([D, E, Fp])
    F.poly([D, E, Fp])
    for p, q in ((D, E), (E, Fp), (Fp, D)):
        F.tick(p, q, 1)
    for (o, p, q) in ((E, Fp, D), (Fp, D, E), (D, E, Fp)):
        F.angle(o, p, q, 0.38, deg(60), lr=0.72)
    F.pts({"D": D, "E": E, "F": Fp}, {"D": 90, "E": 200, "F": 340})
    legende(F, (dx + 1.2, -0.62), "équilatéral")
    # rectangle en R
    dy = -4.0
    R, S, T = (0.2, dy), (2.7, dy), (0.2, dy + 1.8)
    F.fill([R, S, T])
    F.poly([R, S, T])
    F.droit(R, S, T)
    F.lcote(S, T, r"\textcolor{otMuted}{hypoténuse}", R, d=0.1, t=0.55)
    F.pts({"R": R, "S": S, "T": T}, {"R": 225, "S": 340, "T": 90})
    legende(F, (1.45, dy - 0.38), r"rectangle en $R$")
    # rectangle isocèle en K
    K, L, M = (dx + 0.3, dy), (dx + 2.3, dy), (dx + 0.3, dy + 2.0)
    F.fill([K, L, M])
    F.poly([K, L, M])
    F.droit(K, L, M)
    F.tick(K, L, 1)
    F.tick(K, M, 1)
    F.pts({"K": K, "L": L, "M": M}, {"K": 225, "L": 340, "M": 90})
    legende(F, (dx + 1.3, dy - 0.38), r"rectangle isocèle en $K$")
    return F.code()


FIGURES["cours_particuliers"] = cours_particuliers()


# --- II. construction avec trois longueurs
def construction_ccc(AB, AC, BC, k, noms="ABC", txt=None, second=False, rot=0.0, angs=None):
    A, B, C = tri_ccc(AB, AC, BC, rot=rot)
    F = Fig(k)
    F.fill([A, B, C], "otGreen!12")
    F.compas_vers(A, C, 10)
    F.compas_vers(B, C, 10)
    if second:
        C2 = tri_ccc(AB, AC, BC, rot=rot, haut=False)[2]
        F.compas_vers(A, C2, 10)
        F.compas_vers(B, C2, 10)
        F.seg(A, C2, "repTir")
        F.seg(B, C2, "repTir")
        F.pt(C2, noms[2] + "'", direc(lerp(A, B, 0.5), C2), coul=VE, d=0.24)
    F.seg(A, B, "geoTrait,line width=1.1pt")
    F.seg(A, C, "rep")
    F.seg(B, C, "rep")
    a, b, c = noms
    t = txt or (cm(AB), cm(AC), cm(BC))
    F.lcote(A, B, t[0], C if not second else lerp(lerp(A, B, .5), C, 3), d=0.13)
    F.lcote(A, C, vert(t[1]), B, t=0.42)
    F.lcote(B, C, vert(t[2]), A, t=0.42)
    angs = angs or {}
    F.pt(A, a, angs.get(a, direc(C, A) - 25 if False else 200 + rot))
    F.pt(B, b, angs.get(b, 340 + rot))
    F.pt(C, c, angs.get(c, direc(lerp(A, B, 0.5), C)), coul=VE, d=0.26)
    return F, (A, B, C)


F, (P_, Q_, R_) = construction_ccc(6, 3.5, 4.5, 0.9, noms="PQR")
DONNEES["cours_ccc"] = {"P": P_, "Q": Q_, "R": R_}
FIGURES["cours_ccc"] = F.code()


# --- II. trois longueurs : construction possible ou non
def inegalite(cas, k, haut_ligne, noms=("A", "B")):
    """cas : (base, rayon depuis A, rayon depuis B, texte1, texte2, statut ok/plat/non)."""
    F = Fig(k)
    Lmax = max(c[0] for c in cas)
    y = 0.0
    for (L, a, b, t1, t2, st) in cas:
        A, B = (0.0, y), (L, y)
        if st == "ok":
            _, _, C = tri_ccc(L, a, b, A)
            F.fill([A, B, C], "otGreen!14")
            F.compas_vers(A, C, 14)
            F.compas_vers(B, C, 14)
            F.seg(A, C, "rep")
            F.seg(B, C, "rep")
            F.pt(C, None, coul=VE)
            coul = VE
        elif st == "plat":
            C = (a, y)
            F.compas(A, a, 0, 24)
            F.compas(B, b, 180, 24 if b > 3 else 30)
            F.pt(C, None, coul=OR)
            coul = OR
        else:
            F.compas(A, a, 40, 34, "otRed!80!black,line width=.7pt")
            F.compas(B, b, 140, 34, "otRed!80!black,line width=.7pt")
            coul = RG
        F.seg(A, B, "geoTrait,line width=1.1pt")
        F.pt(A, noms[0], 200)
        F.pt(B, noms[1], 340)
        xl = a / 2 if st == "plat" else L / 2
        F.add(r"\node[lab,anchor=north] at %s {%s};" % (F.Q((xl * k, y * k - 0.09)), cm(L)))
        F.add(r"\coordinate (t) at (%s,%s);" % (f(Lmax * k + 0.75), f(y * k + 0.42)))
        F.add(r"\node[lab,anchor=west] at (t) {%s};" % t1)
        F.add(r"\node[txt,text=%s,anchor=north west] at ($(t)+(0,-.3)$) {%s};" % (coul, t2))
        y -= haut_ligne
    return F


F = inegalite([(7, 4, 5, r"$4 + 5 = 9$ et $7 < 9$", "triangle possible", "ok"),
               (7, 3, 4, r"$3 + 4 = 7$", "triangle aplati", "plat"),
               (7, 2.5, 3, r"$2{,}5 + 3 = 5{,}5$ et $7 > 5{,}5$", "aucun triangle", "non")], 0.55, haut_ligne=5.3)
FIGURES["cours_impossible"] = F.code()
DONNEES["cours_impossible"] = {"ok": (7, 4, 5), "plat": (7, 3, 4), "non": (7, 2.5, 3)}


# --- II. deux côtés et l'angle compris
def construction_cac(AB, AC, ang, k, noms="ABC", txt=None, mesure=None, droit=False, rapporteur=True,
                     tick_egal=False, angles_base=None):
    a, b, c = noms
    A, B = (0.0, 0.0), (AB, 0.0)
    C = pol(A, AC, ang)
    F = Fig(k)
    F.fill([A, B, C], "otGreen!12")
    F.seg(A, pol(A, AC + 1.2, ang), "constr")
    F.compas_vers(A, C, 9)
    F.seg(A, B, "geoTrait,line width=1.1pt")
    F.seg(B, C, "rep")
    if droit:
        F.droit(A, B, C, 0.24, OR)
    else:
        F.angle(A, B, C, 0.55, deg(ang), coul=OR)
    if tick_egal:
        F.tick(A, B, 2)
        F.tick(A, C, 2, VE)
    if angles_base:
        F.angle(B, C, A, 0.45, vert(deg(angles_base)), coul=VE)
        F.angle(C, A, B, 0.45, vert(deg(angles_base)), coul=VE)
    t = txt or (cm(AB), cm(AC))
    F.lcote(A, B, t[0], C, t=0.5 if not tick_egal else 0.3)
    F.lcote(A, C, vert(t[1]), B, t=0.45 if not tick_egal else 0.3)
    if mesure:
        F.lcote(B, C, vert(mesure), A, t=0.5)
    F.pt(A, a, 200 if ang < 80 else 225)
    F.pt(B, b, 340 if not tick_egal else 300)
    F.pt(C, c, ang + 45 if ang < 80 else 45, coul=VE, d=0.26)
    return F, (A, B, C)


F, (U_, V_, W_) = construction_cac(5, 3.5, 45, 0.95, noms="UVW", txt=("5 cm", "3,5 cm"))
DONNEES["cours_cac"] = {"U": U_, "V": V_, "W": W_}
FIGURES["cours_cac"] = F.code()


# --- II. un côté et les deux angles adjacents
def construction_aca(BC, angB, angC, k, noms="ABC", txt=None, mesures=None, angle_sommet=None,
                     coul_angles=(OR, OR), prolong=1.28):
    """Côté [BC] horizontal ; noms = (sommet construit, extrémité gauche, extrémité droite)."""
    A, B, C = tri_aca((0.0, 0.0), BC, angB, angC)
    a, b, c = noms
    F = Fig(k)
    F.fill([A, B, C], "otGreen!12")
    F.seg(B, lerp(B, A, prolong), "constr")
    F.seg(C, lerp(C, A, prolong), "constr")
    F.seg(B, C, "geoTrait,line width=1.1pt")
    tB = deg(angB) if coul_angles[0] == OR else vert(deg(angB))
    tC = deg(angC) if coul_angles[1] == OR else vert(deg(angC))
    F.angle(B, C, A, 0.55, tB, coul=coul_angles[0])
    F.angle(C, A, B, 0.55, tC, coul=coul_angles[1])
    if angle_sommet:
        F.angle(A, B, C, 0.4, angle_sommet[0], coul=angle_sommet[1])
    F.lcote(B, C, txt or cm(BC), A)
    if mesures:
        F.lcote(B, A, vert(mesures[0]), C, t=0.42)
        F.lcote(C, A, vert(mesures[1]), B, t=0.42)
    F.pt(B, b, 200)
    F.pt(C, c, 340)
    F.pt(A, a, (angB + 180 - angC) / 2, coul=VE, d=0.22)
    return F, (A, B, C)


F, (J_, K_, L_) = construction_aca(5.5, 50, 35, 0.9, noms="JKL", txt="5,5 cm")
DONNEES["cours_aca"] = {"J": J_, "K": K_, "L": L_}
FIGURES["cours_aca"] = F.code()


# --- III. somme des angles : les trois angles mis bout à bout forment un angle plat
def cours_somme():
    F = Fig(1.0)
    A, B, C = tri_aca((0.0, 0.0), 4.0, 50, 60)   # B = 50°, C = 60°, A = 70°
    F.fill([A, B, C])
    F.angle(B, C, A, 0.55, r"$\widehat{B}$", coul=VE, plein=True)
    F.angle(C, A, B, 0.55, r"$\widehat{C}$", coul=NA, plein=True)
    F.angle(A, B, C, 0.55, r"$\widehat{A}$", coul=OR, plein=True)
    F.poly([A, B, C])
    F.pts({"A": A, "B": B, "C": C}, {"A": 90, "B": 200, "C": 340})
    # accolement
    O = (6.6, 0.0)
    F.seg((5.0, 0.0), (8.2, 0.0), "geoTrait")
    secteurs = [(0, 50, VE, r"$\widehat{B}$"), (50, 120, OR, r"$\widehat{A}$"), (120, 180, NA, r"$\widehat{C}$")]
    for (a1, a2, c, t) in secteurs:
        F.add(r"\fill[%s,opacity=.18] %s -- %s arc (%s:%s:1) -- cycle;" % (c, F.Q(O), F.Q(pol(O, 1.0, a1)), a1, a2))
        F.add(r"\draw[%s,line width=.75pt] %s arc (%s:%s:1);" % (c, F.Q(pol(O, 1.0, a1)), a1, a2))
        F.seg(O, pol(O, 1.0, a2), "%s,line width=.6pt" % c)
        F.texte(pol(O, 1.3, (a1 + a2) / 2), r"\textcolor{%s}{%s}" % (c, t), reel=False)
    F.pt(O, None)
    F.texte((6.6, -0.18), vert(r"un angle plat : $180^{\circ}$"), "north", "txt", reel=False)
    DONNEES["cours_somme"] = {"A": A, "B": B, "C": C}
    return F.code()


FIGURES["cours_somme"] = cours_somme()


# --- IV. rappel : médiatrice au compas
def cours_mediatrice():
    F = Fig(1.0)
    A, B = (0.0, 0.0), (4.4, 0.0)
    r = 3.0
    I = (2.2, 0.0)
    h = math.sqrt(r * r - 2.2 ** 2)
    P1, P2 = (2.2, h), (2.2, -h)
    M = (2.2, 1.35)
    for c in (A, B):
        F.compas_vers(c, P1, 9)
        F.compas_vers(c, P2, 9)
    F.seg((2.2, -h - 0.45), (2.2, h + 0.55), "rep")
    F.seg(M, A, "repTir")
    F.seg(M, B, "repTir")
    F.tick(M, A, 2, VE)
    F.tick(M, B, 2, VE)
    F.seg(A, B, "geoTrait,line width=1.1pt")
    F.tick(A, I, 1)
    F.tick(I, B, 1)
    F.droit(I, B, P1, 0.2, VE)
    F.pt(A, "A", 180)
    F.pt(B, "B", 0)
    F.pt(I, "I", 225, d=0.17)
    F.pt(M, "M", 15, coul=VE, d=0.16)
    F.pt(P1, None, coul=VE)
    F.pt(P2, None, coul=VE)
    F.nom((2.2, -h - 0.45), r"\text{médiatrice de } [AB]", 0, 0.12, VE)
    DONNEES["cours_mediatrice"] = {"A": A, "B": B, "P1": P1, "P2": P2, "M": M}
    return F.code()


FIGURES["cours_mediatrice"] = cours_mediatrice()


# --- IV. cercle circonscrit (trois médiatrices concourantes)
def cercle_circonscrit(A, B, C, k, noms="ABC", angs=None):
    F = Fig(k)
    O = centre_circ(A, B, C)
    R = dist(O, A)
    F.fill([A, B, C])
    F.cercle(O, R, "otGreenDark,line width=.95pt")
    for (p, q) in ((A, B), (B, C), (C, A)):
        d = direc(p, q) + 90
        L = R + 0.55 / k
        F.seg(pol(O, L, d), pol(O, -L, d), "rep,line width=.8pt")
    for (p, q, n) in ((A, B, 1), (B, C, 2), (C, A, 3)):
        m = lerp(p, q, 0.5)
        F.tick(p, m, n, NA)
        F.tick(m, q, n, NA)
        F.droit(m, q, O if dist(m, O) > 0.3 / k else pol(m, 1, direc(p, q) + 90), 0.17, VE)
    F.poly([A, B, C])
    g = centre(A, B, C)
    a, b, c = noms
    F.pts({a: A, b: B, c: C}, angs, g)
    dirs = []
    for (p, q) in ((A, B), (B, C), (C, A)):
        dirs += [direc(p, q) + 90, direc(p, q) - 90]
    F.pt(O, "O", angle_libre(dirs), coul=VE, d=0.2)
    return F, O, R


A0, B0, C0 = (0.0, 0.0), (5.2, 0.0), (3.4, 3.3)
F, O0, R0 = cercle_circonscrit(A0, B0, C0, 0.82, angs={"A": 200, "B": 340, "C": 95})
FIGURES["cours_cercle"] = F.code()
DONNEES["cours_cercle"] = {"A": A0, "B": B0, "C": C0, "O": O0, "R": R0}


# --- IV. position du centre : intérieur, milieu de l'hypoténuse, extérieur
def cours_position():
    k = 0.62
    F = Fig(k)
    cas = [
        ((0.0, 0.0), (3.6, 0.0), (1.4, 2.8), "trois angles aigus", r"$O$ à l'intérieur du triangle"),
        ((0.0, 0.0), (3.6, 0.0), None, "un angle droit", r"$O$ au milieu de l'hypoténuse"),
        ((0.0, 0.0), (4.0, 0.0), (2.9, 1.1), "un angle obtus", r"$O$ à l'extérieur du triangle"),
    ]
    ys = [0.0, -4.6, -8.9]
    data = {}
    for i, (A, B, C, t1, t2) in enumerate(cas):
        dy = ys[i]
        A = (A[0], A[1] + dy)
        B = (B[0], B[1] + dy)
        if C is None:
            C = pol(lerp(A, B, 0.5), 1.8, 62)
        else:
            C = (C[0], C[1] + dy)
        O = centre_circ(A, B, C)
        R = dist(O, A)
        F.fill([A, B, C])
        F.cercle(O, R, "otGreenDark,line width=.9pt")
        F.poly([A, B, C])
        if i == 1:
            F.droit(C, A, B, 0.2)
        F.pt(A)
        F.pt(B)
        F.pt(C)
        F.pt(O, "O", 270 if i == 0 else (300 if i == 1 else 0), coul=VE, d=0.17)
        xt = 4.75 * k
        yt = O[1] * k
        F.texte((xt, yt + 0.05), "triangle avec " + t1, "south west", "txt", "otMuted", reel=False)
        F.texte((xt, yt - 0.05), vert(t2), "north west", "txt", reel=False)
        data[i] = {"A": A, "B": B, "C": C, "O": O}
    DONNEES["cours_position"] = data
    return F.code()


FIGURES["cours_position"] = cours_position()


# ====================================================================== EXERCICES
def esquisse(pts, cotes, angles=(), noms_ang=None, k=1.0, seed=7, droits=(), ticks=(), legende_y=None,
             style="main", coul_cote="otInk", coul_code=NA, coul_ang=OR, leg="figure à main levée"):
    """Figure à main levée : seulement les données (côtés, angles, codages)."""
    F = Fig(k, seed)
    g = centre(*pts.values())
    F.poly(list(pts.values()), style)
    for (n1, n2, txt) in cotes:
        F.lcote(pts[n1], pts[n2], txt, g, coul=coul_cote)
    for (s, p, q, txt) in angles:
        F.angle(pts[s], pts[p], pts[q], 0.45, txt, coul=coul_ang)
    for (s, p, q) in droits:
        F.droit(pts[s], pts[p], pts[q], coul=coul_code)
    for (p, q, n) in ticks:
        F.tick(pts[p], pts[q], n, coul_code)
    for n, p in pts.items():
        a = (noms_ang or {}).get(n)
        F.pt(p, n, a if a is not None else direc(g, p))
    if leg:
        ymin = min(p[1] for p in pts.values()) * k
        xm = (min(p[0] for p in pts.values()) + max(p[0] for p in pts.values())) / 2 * k
        legende(F, (xm, ymin - 0.55 if legende_y is None else legende_y), leg)
    return F


# --- 3509 : vocabulaire et codage
def ex3509(corr):
    F = Fig(0.95)
    k = F.k
    # rangée 1
    A, B, C = (2.3, 1.15), (0.0, 2.3), (0.0, 0.0)            # isocèle en A, base verticale
    D = (3.8, 0.15)
    E, Fp = pol(D, 2.4, 15), pol(D, 2.4, 75)                     # équilatéral penché
    # rangée 2
    dy = -3.8
    G, I = (0.0, dy + 0.15), (2.7, dy + 0.15)
    H = pol(lerp(G, I, 0.5), 1.35, 65)                           # rectangle en H
    J, K, L = (4.0, dy), (6.2, dy), (4.0, dy + 2.2)              # rectangle isocèle en J
    # rangée 3
    dy2 = -7.5
    X, Y, Z = (1.8, dy2), (4.4, dy2), (3.0, dy2 + 2.1)           # aucun codage
    for tri in ((A, B, C), (D, E, Fp), (G, H, I), (J, K, L), (X, Y, Z)):
        F.fill(list(tri))
        F.poly(list(tri))
    F.tick(A, B, 2)
    F.tick(A, C, 2)
    for p, q in ((D, E), (E, Fp), (Fp, D)):
        F.tick(p, q, 1)
    F.droit(H, G, I)
    F.droit(J, K, L)
    F.tick(J, K, 1)
    F.tick(J, L, 1)
    F.pts({"A": A, "B": B, "C": C}, {"A": 0, "B": 135, "C": 225})
    F.pts({"D": D, "E": E, "F": Fp}, {"D": 225, "E": 345, "F": 105})
    F.pts({"G": G, "H": H, "I": I}, {"G": 200, "H": 90, "I": 340})
    F.pts({"J": J, "K": K, "L": L}, {"J": 225, "K": 340, "L": 90})
    F.pts({"X": X, "Y": Y, "Z": Z}, {"X": 200, "Y": 340, "Z": 90})
    if corr:
        for (x, y, t) in ((1.15, -0.45, r"isocèle en $A$"), (5.0, -0.45, "équilatéral"),
                          (1.35, dy - 0.45, r"rectangle en $H$"), (5.1, dy - 0.6, r"rectangle isocèle en $J$"),
                          (3.1, dy2 - 0.6, "aucun codage")):
            F.texte((x * k, y * k), vert(t), "north", "txt", reel=False)
    DONNEES["ex3509"] = {"ABC": (A, B, C), "DEF": (D, E, Fp), "GHI": (G, H, I), "JKL": (J, K, L), "XYZ": (X, Y, Z)}
    return F.code()


FIGURES["ex3509_enonce"] = ex3509(False)
FIGURES["ex3509_corrige1"] = ex3509(True)


def ex3509_corrige2():
    """Figures à main levée codées attendues (réponses en vert)."""
    F = Fig(1.0, seed=5)
    # MNP isocèle en M, MN = 5 cm, angle NMP = 40°
    M = (1.6, 2.9)
    N = pol(M, 3.1, 250)
    P = pol(M, 3.1, 290)
    F.poly([M, N, P], "mainV")
    F.tick(M, N, 2, VE)
    F.tick(M, P, 2, VE)
    F.angle(M, N, P, 0.55, vert(deg(40)), coul=VE)
    F.lcote(M, N, vert("5 cm"), P, t=0.42)
    F.pts({"M": M, "N": N, "P": P}, {"M": 90, "N": 200, "P": 340})
    legende(F, (1.6, N[1] - 0.45), r"$MNP$ isocèle en $M$")
    # UVW rectangle en V, UV = 3 cm, VW = 4 cm
    dx = 4.6
    V, W, U = (dx, 0.0), (dx + 3.4, 0.0), (dx, 2.5)
    F.poly([U, V, W], "mainV")
    F.droit(V, W, U, 0.24, VE)
    F.lcote(U, V, vert("3 cm"), W)
    F.lcote(V, W, vert("4 cm"), U)
    F.pts({"U": U, "V": V, "W": W}, {"U": 90, "V": 225, "W": 340})
    legende(F, (dx + 1.7, -0.62), r"$UVW$ rectangle en $V$")
    return F.code()


FIGURES["ex3509_corrige2"] = ex3509_corrige2()


# --- 3503 : trois longueurs (KL = 7, KM = 4,5, LM = 5)
F = esquisse({"K": (0.0, 0.0), "L": pol((0.0, 0.0), 4.6, 18), "M": (1.0, 2.9)},
             [("K", "L", "7 cm"), ("K", "M", "4,5 cm"), ("L", "M", "5 cm")],
             noms_ang={"K": 200, "L": 0, "M": 90}, seed=3)
FIGURES["ex3503_enonce"] = F.code()
F, (K_, L_, M_) = construction_ccc(7, 4.5, 5, 0.75, noms="KLM", txt=("7 cm", "4,5 cm", "5 cm"), second=True)
DONNEES["ex3503"] = {"K": K_, "L": L_, "M": M_, "M'": (M_[0], -M_[1])}
FIGURES["ex3503_corrige1"] = F.code()


def ex3503_corrige2():
    """Triangle équilatéral EFG (4,5 cm) et triangle isocèle RST de sommet principal R (ST = 4, RS = RT = 6)."""
    k = 0.72
    F = Fig(k)
    E, Fp, G = tri_ccc(4.5, 4.5, 4.5)
    F.fill([E, Fp, G], "otGreen!12")
    F.compas_vers(E, G, 10)
    F.compas_vers(Fp, G, 10)
    F.seg(E, Fp, "geoTrait,line width=1.1pt")
    F.seg(E, G, "rep")
    F.seg(Fp, G, "rep")
    for p, q, c in ((E, Fp, NA), (E, G, VE), (Fp, G, VE)):
        F.tick(p, q, 1, c, t=0.25)
    F.lcote(E, Fp, "4,5 cm", G)
    F.pt(E, "E", 200)
    F.pt(Fp, "F", 340)
    F.pt(G, "G", 90, coul=VE, d=0.24)
    dx = 6.6
    S, T, R = tri_ccc(4, 6, 6, A=(dx, 0.0))
    F.fill([S, T, R], "otGreen!12")
    F.compas_vers(S, R, 7)
    F.compas_vers(T, R, 7)
    F.seg(S, T, "geoTrait,line width=1.1pt")
    F.seg(S, R, "rep")
    F.seg(T, R, "rep")
    F.tick(S, R, 2, VE, t=0.4)
    F.tick(T, R, 2, VE, t=0.4)
    F.lcote(S, T, "4 cm", R)
    F.lcote(S, R, vert("6 cm"), T, t=0.62)
    F.lcote(T, R, vert("6 cm"), S, t=0.62)
    F.pt(S, "S", 200)
    F.pt(T, "T", 340)
    F.pt(R, "R", 90, coul=VE, d=0.26)
    DONNEES["ex3503_EFG"] = {"E": E, "F": Fp, "G": G}
    DONNEES["ex3503_RST"] = {"R": R, "S": S, "T": T}
    return F.code()


FIGURES["ex3503_corrige2"] = ex3503_corrige2()


# --- 3506 : trois longueurs, possible ou non
def ex3506_enonce():
    k = 0.62
    F = Fig(k)
    A, B = (0.0, 0.0), (8.0, 0.0)
    F.compas(A, 3, 45, 40, "geoTrait,line width=.75pt")
    F.compas(B, 4, 135, 40, "geoTrait,line width=.75pt")
    pA = pol(A, 3, 62)
    pB = pol(B, 4, 118)
    F.seg(A, pA, "rayon")
    F.seg(B, pB, "rayon")
    F.add(r"\node[lab,text=otOrange!90!black,anchor=east] at %s {3 cm};" % F.Q(pol(F.T(pol(A, 1.5, 62)), 0.12, 152)))
    F.add(r"\node[lab,text=otOrange!90!black,anchor=west] at %s {4 cm};" % F.Q(pol(F.T(pol(B, 2.0, 118)), 0.12, 28)))
    F.seg(A, B, "geoTrait,line width=1.1pt")
    F.pt(A, "A", 200)
    F.pt(B, "B", 340)
    F.add(r"\node[lab,anchor=north] at %s {8 cm};" % F.Q((4.0 * k, -0.09)))
    DONNEES["ex3506_enonce"] = {"AB": 8, "rA": 3, "rB": 4}
    return F.code()


FIGURES["ex3506_enonce"] = ex3506_enonce()
F = inegalite([(7, 5, 6, r"a) $5 + 6 = 11$ et $7 < 11$", "triangle possible", "ok"),
               (8, 3, 5, r"d) $3 + 5 = 8$", "triangle aplati", "plat"),
               (6, 2, 3, r"b) $2 + 3 = 5$ et $6 > 5$", "aucun triangle", "non")], 0.5, haut_ligne=6.2)
FIGURES["ex3506_corrige"] = F.code()
DONNEES["ex3506_corrige"] = {"a": (7, 5, 6), "d": (8, 3, 5), "b": (6, 2, 3)}


# --- 3505 : deux côtés et l'angle compris
F = esquisse({"D": (0.0, 0.0), "E": pol((0.0, 0.0), 4.4, -12), "F": pol((0.0, 0.0), 3.0, 38)},
             [("D", "E", "6 cm"), ("D", "F", "4 cm")],
             angles=[("D", "E", "F", deg(50))], noms_ang={"D": 180, "E": 340, "F": 90}, seed=9)
FIGURES["ex3505_enonce"] = F.code()
F, (D_, E_, F_) = construction_cac(6, 4, 50, 0.8, noms="DEF", txt=("6 cm", "4 cm"),
                                   mesure=r"$\approx 4{,}6$ cm")
DONNEES["ex3505_DEF"] = {"D": D_, "E": E_, "F": F_}
FIGURES["ex3505_corrige1"] = F.code()
F, (A_, B_, C_) = construction_cac(4, 4, 30, 1.15, noms="ABC", txt=("4 cm", "4 cm"), tick_egal=True,
                                   angles_base=75)
DONNEES["ex3505_ABC"] = {"A": A_, "B": B_, "C": C_}
FIGURES["ex3505_corrige2"] = F.code()


def ex3505_rst():
    k = 0.9
    F = Fig(k)
    R, S, T = (0.0, 0.0), (5.0, 0.0), (0.0, 3.0)
    F.fill([R, S, T], "otGreen!12")
    F.seg(R, (0.0, 4.0), "constr")
    F.compas_vers(R, T, 12)
    F.seg(R, S, "geoTrait,line width=1.1pt")
    F.seg(S, T, "rep")
    F.droit(R, S, T, 0.26, OR)
    F.lcote(R, S, "5 cm", T)
    F.lcote(R, T, vert("3 cm"), S, t=0.45)
    F.lcote(S, T, vert(r"$\approx 5{,}8$ cm"), R)
    F.pt(R, "R", 225)
    F.pt(S, "S", 340)
    F.pt(T, "T", 160, coul=VE, d=0.2)
    DONNEES["ex3505_RST"] = {"R": R, "S": S, "T": T}
    return F.code()


FIGURES["ex3505_corrige3"] = ex3505_rst()


# --- 3512 : un côté et deux angles
F = esquisse({"G": (0.0, 0.0), "H": pol((0.0, 0.0), 4.5, 8), "I": (2.4, 2.9)},
             [("G", "H", "6 cm")],
             angles=[("G", "H", "I", deg(40)), ("H", "I", "G", deg(65))],
             noms_ang={"G": 200, "H": 340, "I": 90}, seed=21)
FIGURES["ex3512_enonce"] = F.code()
F, (I_, G_, H_) = construction_aca(6, 40, 65, 0.8, noms="IGH", txt="6 cm",
                                   mesures=(r"$\approx 5{,}6$ cm", r"$\approx 4$ cm"),
                                   angle_sommet=(vert(deg(75)), VE))
DONNEES["ex3512_GHI"] = {"G": G_, "H": H_, "I": I_}
FIGURES["ex3512_corrige1"] = F.code()
F, (P_, M_, N_) = construction_aca(5, 60, 60, 0.85, noms="PMN", txt="5 cm",
                                   mesures=("5 cm", "5 cm"), angle_sommet=(vert(deg(60)), VE))
DONNEES["ex3512_MNP"] = {"M": M_, "N": N_, "P": P_}
FIGURES["ex3512_corrige2"] = F.code()


def ex3512_impossible():
    k = 0.8
    F = Fig(k)
    U, V = (0.0, 0.0), (5.0, 0.0)
    h = 4.2
    dU = pol(U, h / math.sin(math.radians(100)), 100)
    dV = pol(V, h / math.sin(math.radians(85)), 180 - 85)
    F.seg(U, dU, "constr")
    F.seg(V, dV, "constr")
    F.seg(U, V, "geoTrait,line width=1.1pt")
    F.angle(U, V, dU, 0.5, deg(100))
    F.angle(V, dV, U, 0.5, deg(85))
    F.lcote(U, V, "5 cm", dU)
    F.pt(U, "U", 200)
    F.pt(V, "V", 340)
    F.texte((2.4 * k, h * k + 0.2), r"\textcolor{otRed!85!black}{les demi-droites ne se coupent pas}", "south", "txt",
            reel=False)
    DONNEES["ex3512_imp"] = {"U": U, "V": V, "dU": dU, "dV": dV}
    return F.code()


FIGURES["ex3512_corrige3"] = ex3512_impossible()


# --- 3515 : calculer les angles
def ex3515(corr):
    F = Fig(0.8)
    k = F.k

    def val(v):
        return vert(deg(v)) if corr else r"$?$"

    cv = VE if corr else OR
    rep = {}
    # a) ABC : A = 48°, B = 77° → C = 55° ; [BC] horizontal
    A, B, C = tri_aca((0.0, 0.0), 3.4, 77, 55)
    F.fill([A, B, C])
    F.poly([A, B, C])
    F.angle(A, B, C, 0.42, deg(48))
    F.angle(B, C, A, 0.42, deg(77))
    F.angle(C, A, B, 0.42, val(55), coul=cv)
    F.pts({"A": A, "B": B, "C": C}, {"A": 90, "B": 200, "C": 340})
    legende(F, (1.7 * k, -0.45), "a)")
    rep["a"] = (A, B, C)
    # b) DEF rectangle en E : D = 34° → F = 56° ; hypoténuse [DF] horizontale
    dx = 5.0
    E, D, Fp = tri_aca((dx, 0.0), 4.2, 34, 56)
    F.fill([D, E, Fp])
    F.poly([D, E, Fp])
    F.droit(E, D, Fp, 0.2)
    F.angle(D, Fp, E, 0.6, deg(34))
    F.angle(Fp, E, D, 0.45, val(56), coul=cv)
    F.pts({"D": D, "E": E, "F": Fp}, {"D": 200, "E": 90, "F": 340})
    legende(F, ((dx + 2.1) * k, -0.45), "b)")
    rep["b"] = (D, E, Fp)
    # c) GHI isocèle en G : G = 50° → H = I = 65°
    dy = -5.0
    G, H, I = tri_aca((0.3, dy), 2.8, 65, 65)
    F.fill([G, H, I])
    F.poly([G, H, I])
    F.tick(G, H, 2)
    F.tick(G, I, 2)
    F.angle(G, H, I, 0.42, deg(50))
    F.angle(H, I, G, 0.42, val(65), coul=cv)
    F.angle(I, G, H, 0.42, val(65), coul=cv)
    F.pts({"G": G, "H": H, "I": I}, {"G": 90, "H": 200, "I": 340})
    legende(F, (1.7 * k, (dy - 0.5) * k), "c)")
    rep["c"] = (G, H, I)
    # d) JKL isocèle en J : K = 35° → L = 35°, J = 110°
    J, K, L = tri_aca((dx, dy), 4.2, 35, 35)
    F.fill([J, K, L])
    F.poly([J, K, L])
    F.tick(J, K, 2)
    F.tick(J, L, 2)
    F.angle(K, L, J, 0.6, deg(35))
    F.angle(L, J, K, 0.6, val(35), coul=cv)
    F.angle(J, K, L, 0.38, val(110), coul=cv, lr=0.62)
    F.pts({"J": J, "K": K, "L": L}, {"J": 90, "K": 200, "L": 340})
    legende(F, ((dx + 2.1) * k, (dy - 0.5) * k), "d)")
    rep["d"] = (J, K, L)
    DONNEES["ex3515"] = rep
    return F.code()


FIGURES["ex3515_enonce"] = ex3515(False)
FIGURES["ex3515_corrige"] = ex3515(True)


# --- 3518 : médiatrices et cercle circonscrit (AB = 6, AC = 5, BC = 4 ; DE = 7, DF = 5, EF = 3)
F = esquisse({"A": (0.0, 0.0), "B": (4.6, 0.0), "C": (2.6, 2.6)},
             [("A", "B", "6 cm"), ("A", "C", "5 cm"), ("B", "C", "4 cm")],
             noms_ang={"A": 200, "B": 340, "C": 90}, seed=13)
FIGURES["ex3518_enonce"] = F.code()
F, (A_, B_, C_) = construction_ccc(6, 5, 4, 0.85, noms="ABC")
FIGURES["ex3518_corrige1"] = F.code()


def ex3518_cercle():
    A, B, C = tri_ccc(6, 5, 4)
    O = centre_circ(A, B, C)
    R = dist(O, A)
    k = 0.72
    F = Fig(k)
    F.fill([A, B, C])
    F.cercle(O, R, "otGreenDark,line width=.95pt")
    for (p, q, r) in ((A, B, 3.5), (B, C, 2.3)):
        P1, P2 = mediatrice_arcs(F, p, q, r)
        u = direc(P2, P1)
        ts = [(X[0] - O[0]) * math.cos(math.radians(u)) + (X[1] - O[1]) * math.sin(math.radians(u)) for X in (P1, P2, O)]
        F.seg(pol(O, min(ts) - 0.5, u), pol(O, max(ts) + 0.5, u), "rep,line width=.8pt")
    d = direc(A, C) + 90
    F.seg(pol(O, R + 0.6, d), pol(O, -(R + 0.6), d), "repTir,line width=.8pt")
    codes_milieux(F, ((A, B, 1), (B, C, 2), (A, C, 3)))
    F.poly([A, B, C])
    F.pts({"A": A, "B": B, "C": C}, {"A": 200, "B": 340, "C": 100})
    F.pt(O, "O", 352, coul=VE, d=0.2)
    DONNEES["ex3518_ABC"] = {"A": A, "B": B, "C": C, "O": O, "R": R}
    return F.code()


FIGURES["ex3518_corrige2"] = ex3518_cercle()


def ex3518_obtus():
    D, E, Fp = tri_ccc(7, 5, 3)
    O = centre_circ(D, E, Fp)
    R = dist(O, D)
    k = 0.64
    F = Fig(k)
    F.fill([D, E, Fp])
    F.cercle(O, R, "otGreenDark,line width=.95pt")
    # médiatrices de [DE] et de [EF] construites au compas, celle de [DF] en tirets (contrôle)
    for (p, q, r) in ((D, E, 4.6), (E, Fp, 2.6)):
        P1, P2 = mediatrice_arcs(F, p, q, r)
        u = direc(P2, P1)
        ts = [(X[0] - O[0]) * math.cos(math.radians(u)) + (X[1] - O[1]) * math.sin(math.radians(u)) for X in (P1, P2, O)]
        F.seg(pol(O, min(ts) - 0.4, u), pol(O, max(ts) + 0.4, u), "rep,line width=.8pt")
    m = lerp(D, Fp, 0.5)
    d = direc(D, Fp) + 90
    t_O = (O[0] - m[0]) * math.cos(math.radians(d)) + (O[1] - m[1]) * math.sin(math.radians(d))
    a, b = sorted((0.0, t_O))
    F.seg(pol(m, a - 1.0, d), pol(m, b + 1.0, d), "repTir,line width=.8pt")
    codes_milieux(F, ((D, E, 1), (E, Fp, 3)))
    mDF = lerp(D, Fp, 0.5)
    F.tick(D, mDF, 2, t=0.5)
    F.tick(mDF, Fp, 2, t=0.3)
    F.poly([D, E, Fp])
    F.angle(Fp, D, E, 0.32, None, coul=OR)
    F.pts({"D": D, "E": E, "F": Fp}, {"D": 180, "E": 0, "F": 90})
    F.pt(O, "O", 0, coul=VE, d=0.2)
    DONNEES["ex3518_DEF"] = {"D": D, "E": E, "F": Fp, "O": O, "R": R}
    return F.code()


FIGURES["ex3518_corrige3"] = ex3518_obtus()


# --- 3521 : retrouver le centre d'une assiette cassée (quadrillage, 1 carreau = 2 cm)
O21 = (5.0, 6.0)
A21, B21, C21 = (1.0, 3.0), (5.0, 1.0), (9.0, 3.0)


def ex3521(corr):
    k = 0.62
    F = Fig(k)
    ymax = 11 if corr else 7
    F.add(r"\draw[grille,step=%s] (0,0) grid %s;" % (f(k), F.P((10, ymax))))
    # morceau d'assiette : arc du bord entre 200° et 340°, cassure irrégulière au-dessus
    a1, a2 = 200, 340
    bord = [pol(O21, 5, a1 + (a2 - a1) * i / 40) for i in range(41)]
    cass = [pol(O21, 5, a2), (8.9, 4.6), (8.0, 4.0), (7.1, 4.5), (6.0, 3.9), (4.9, 4.4), (3.8, 3.8),
            (2.8, 4.4), (1.7, 4.0), (0.95, 4.6), pol(O21, 5, a1)]
    F.fill(bord + cass[1:-1], "otSky")
    F.poly(bord, "geoTrait,line width=1.2pt", ferme=False)
    F.poly(cass, "otNavy,line width=.7pt", ferme=False)
    interieur = [pol(O21, 4.3, 207 + 126 * i / 40) for i in range(41)]
    F.poly(interieur, "otNavy!45,line width=.55pt", ferme=False)
    if corr:
        F.cercle(O21, 5, "repTir")
        for (p, q, r) in ((A21, B21, 3.6), (B21, C21, 3.6)):
            P1, P2 = mediatrice_arcs(F, p, q, r, demi=6)
            m = lerp(p, q, 0.5)
            u = direc(P2, P1)
            F.seg(pol(m, -2.2, u), pol(m, dist(m, O21) + 1.6, u), "rep,line width=.8pt")
        F.seg(O21, A21, "rayon")
        F.pt(O21, "O", 0, coul=VE, d=0.2)
    F.pt(A21, "A", 160)
    F.pt(B21, "B", 270)
    F.pt(C21, "C", 20)
    DONNEES["ex3521"] = {"A": A21, "B": B21, "C": C21, "O": O21}
    return F.code()


FIGURES["ex3521_enonce"] = ex3521(False)
FIGURES["ex3521_corrige"] = ex3521(True)


# --- 3517 : les points E, F, I sont-ils alignés ?
def ex3517_enonce():
    F = Fig(0.9, seed=17)
    Fp = (0.0, 0.0)
    E = (-3.3, -0.1)
    G = (-1.5, 2.8)
    I = (3.4, 0.25)
    F.poly([E, Fp, G], "main")
    F.poly([Fp, I, G], "main", ferme=False)
    for p, q in ((E, Fp), (Fp, G), (G, E), (Fp, I)):
        F.tick(p, q, 1)
    F.angle(G, Fp, I, 0.6, deg(30))
    F.pts({"E": E, "F": Fp, "G": G, "I": I}, {"E": 200, "F": 270, "G": 90, "I": 340})
    legende(F, (0.0, -0.65), "figure à main levée")
    return F.code()


FIGURES["ex3517_enonce"] = ex3517_enonce()


def ex3517_corrige(base, k=0.85):
    """EFG équilatéral (4 cm), FGI isocèle en F avec FG = FI = 4 cm et FGI = base."""
    F = Fig(k)
    Fp = (0.0, 0.0)
    E = (-4.0, 0.0)
    G = pol(Fp, 4.0, 120)
    sommet = 180 - 2 * base              # angle GFI
    I = pol(Fp, 4.0, 120 - sommet)
    F.fill([E, Fp, G])
    F.fill([Fp, I, G], "otGreen!12")
    if sommet != 120:
        F.seg(Fp, (4.6, 0.0), "pointille")
    F.poly([E, Fp, G])
    F.poly([Fp, I, G])
    for p, q in ((E, Fp), (Fp, G), (G, E), (Fp, I)):
        F.tick(p, q, 1)
    F.angle(G, Fp, I, 0.6, deg(base))
    F.angle(I, G, Fp, 0.6, vert(deg(base)), coul=VE)
    F.angle(Fp, E, G, 0.45, vert(deg(60)), coul=VE)
    F.angle(Fp, G, I, 0.5, vert(deg(sommet)), coul=VE)
    F.pts({"E": E, "F": Fp, "G": G, "I": I}, {"E": 200, "F": 270, "G": 90, "I": 340 if sommet == 120 else 20})
    tot = 60 + sommet
    F.texte((0.0, -0.45), vert(r"$\widehat{EFI} = 60^{\circ} + %d^{\circ} = %d^{\circ}$" % (sommet, tot)), "north", "txt",
            reel=False)
    DONNEES["ex3517_%d" % base] = {"E": E, "F": Fp, "G": G, "I": I}
    return F.code()


FIGURES["ex3517_corrige1"] = ex3517_corrige(30)
FIGURES["ex3517_corrige2"] = ex3517_corrige(35)


# --- 3520 : synthèse, triangle isocèle et cercle circonscrit (ST = 5, RST = RTS = 65°)
def ex3520_mainlevee():
    F = esquisse({"S": (0.0, 0.0), "T": (3.2, 0.0), "R": (1.6, 3.3)},
                 [("S", "T", vert("5 cm"))],
                 angles=[("S", "T", "R", vert(deg(65)))],
                 ticks=[("R", "S", 2), ("R", "T", 2)], noms_ang={"S": 200, "T": 340, "R": 90},
                 style="mainV", coul_code=VE, coul_ang=VE, seed=23)
    return F.code()


FIGURES["ex3520_corrige1"] = ex3520_mainlevee()


def ex3520_construction():
    R, S, T = tri_aca((0.0, 0.0), 5.0, 65, 65)
    O = centre_circ(R, S, T)
    Rc = dist(O, R)
    k = 0.68
    F = Fig(k)
    F.fill([R, S, T], "otGreen!12")
    F.cercle(O, Rc, "otGreenDark,line width=.95pt")
    F.seg(S, lerp(S, R, 1.12), "constr")
    F.seg(T, lerp(T, R, 1.12), "constr")
    # médiatrice de [ST] (passe par R) et médiatrice de [RS], au compas
    P1, P2 = mediatrice_arcs(F, S, T, 4.2)
    F.seg((2.5, P2[1] - 0.4), (2.5, R[1] + 0.7), "rep,line width=.8pt")
    Q1, Q2 = mediatrice_arcs(F, R, S, 4.0)
    F.seg(lerp(Q1, Q2, -0.08), lerp(Q1, Q2, 1.08), "rep,line width=.8pt")
    F.seg(S, R, "rep")
    F.seg(T, R, "rep")
    F.seg(S, T, "geoTrait,line width=1.1pt")
    codes_milieux(F, ((S, T, 1),))
    F.tick(R, S, 2, VE, t=0.3)
    F.tick(R, T, 2, VE, t=0.3)
    F.angle(S, T, R, 0.55, deg(65))
    F.angle(T, R, S, 0.55, deg(65))
    F.lcote(S, T, "5 cm", R, t=0.3)
    F.pt(S, "S", 200)
    F.pt(T, "T", 340)
    F.pt(R, "R", 30, coul=VE, d=0.22)
    F.pt(O, "O", 35, coul=VE, d=0.2)
    DONNEES["ex3520"] = {"R": R, "S": S, "T": T, "O": O, "Rc": Rc}
    return F.code()


FIGURES["ex3520_corrige2"] = ex3520_construction()


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
