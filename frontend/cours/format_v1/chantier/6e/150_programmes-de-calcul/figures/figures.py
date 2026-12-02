# -*- coding: utf-8 -*-
r"""Figures de la notion 150 (6e : Programmes de calcul), style des livres.

Schémas fléchés (cases de nombres reliées par des flèches portant l'opération, écrite
au-dessus de la flèche, jamais dessus) et schémas en barres de la pensée algébrique de 6e.
Les valeurs affichées sont calculées par les programmes eux-mêmes (fractions exactes) et
relues par verif_150.py.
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
\usetikzlibrary{decorations.pathreplacing}
\tikzset{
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





from fractions import Fraction as Fr

# ====================================================================== OUTILS 150
OPS = {"+": lambda a, b: a + b, "-": lambda a, b: a - b, "x": lambda a, b: a * b, ":": lambda a, b: a / b}
INV = {"+": "-", "-": "+", "x": ":", ":": "x"}
SYMB = {"+": "+", "-": "-", "x": r"\times", ":": r"\div"}


def appliquer(n, prog):
    v = Fr(n)
    etapes = [v]
    for op, b in prog:
        v = OPS[op](v, Fr(b))
        etapes.append(v)
    return etapes


def remonter(res, prog):
    v = Fr(res)
    etapes = [v]
    for op, b in reversed(prog):
        v = OPS[INV[op]](v, Fr(b))
        etapes.append(v)
    return etapes


def ecr(v):
    """Écriture française d'un nombre (Fraction décimale)."""
    if v.denominator == 1:
        s = str(v.numerator)
    else:
        s = ("%.4f" % float(v)).rstrip("0").rstrip(".")
    return "$%s$" % s.replace(".", "{,}")


def fleches(F, valeurs, ops, y=0.0, w=1.05, h=0.66, g=1.2, coul_cases=None, coul_ops=None, sens=1, x0=0.0):
    """Cases de nombres reliées par des flèches ; ops[i] écrit au-dessus de la flèche i."""
    n = len(valeurs)
    for i, v in enumerate(valeurs):
        x = x0 + i * (w + g)
        c = (coul_cases or {}).get(i, "otSky")
        F.add(r"\draw[otNavy,line width=1pt,fill=%s,rounded corners=3pt] %s rectangle %s;" % (
            c, F.Q((x, y)), F.Q((x + w, y + h))))
        if v is not None:
            F.texte((x + w / 2, y + h / 2), v, "center", reel=False)
        if i < n - 1:
            a, b = (x + w + 0.08, x + w + g - 0.08)
            if sens < 0:
                a, b = b, a
            col = (coul_ops or {}).get(i, "otOrange!90!black")
            F.add(r"\draw[%s,line width=1.1pt,->,>=stealth] %s -- %s;" % (col, F.Q((a, y + h / 2)), F.Q((b, y + h / 2))))
            if ops[i]:
                F.texte(((a + b) / 2, y + h / 2 + 0.12), r"\textcolor{%s}{%s}" % (col, ops[i]), "south", reel=False)


def lab(op, b):
    return "$%s %s$" % (SYMB[op], str(b).replace(".", "{,}"))


def barre(F, x, y, w, h, txt, coul="otSky", tcoul="otInk"):
    F.add(r"\draw[otNavy,line width=.9pt,fill=%s] %s rectangle %s;" % (coul, F.Q((x, y)), F.Q((x + w, y + h))))
    if txt:
        F.add(r"\node[txt,text=%s] at %s {%s};" % (tcoul, F.Q((x + w / 2, y + h / 2)), txt))


def accolade(F, x1, x2, y, txt, dessous=False):
    s = -1 if dessous else 1
    F.add(r"\draw[otInk,line width=.8pt,decorate,decoration={brace,amplitude=5pt%s}] %s -- %s;" % (
        ",mirror" if dessous else "", F.Q((x1, y)), F.Q((x2, y))))
    F.texte(((x1 + x2) / 2, y + s * 0.28), txt, "south" if not dessous else "north", "txt", reel=False)


# ====================================================================== DONNÉES
P_COURS = [("x", 3), ("+", 5), ("x", 2)]
P22 = [("x", 3), ("+", 5), ("x", 2)]
P24 = [("x", 4), ("-", 6), (":", 2)]
P26_A = [("x", 3), ("+", 8), (":", 2)]
P28 = [("+", 6), ("x", 2), ("-", 12), (":", 2)]
P31 = [("x", 5), ("-", 8), (":", 3)]
P_COURS_REM = [("x", 2), ("+", 7), ("x", 3)]
DONNEES.update(P22=P22, P24=P24, P26_A=P26_A, P28=P28, P31=P31, P_COURS_REM=P_COURS_REM)


# ====================================================================== COURS
def cours_fleches():
    F = Fig(1.0)
    v = appliquer(4, P_COURS)
    fleches(F, [ecr(x) for x in v], [lab(o, b) for o, b in P_COURS])
    F.texte((0.525, -0.15), "nombre choisi", "north", "txt", "otMuted", reel=False)
    F.texte((3 * 2.25 + 0.525, -0.15), "résultat", "north", "txt", "otMuted", reel=False)
    return F.code()


FIGURES["cours_fleches"] = cours_fleches()


def cours_remonter():
    F = Fig(1.0)
    prog = P_COURS_REM
    v = appliquer(5, prog)
    fleches(F, [ecr(x) for x in v], [lab(o, b) for o, b in prog], y=1.5)
    inv = [lab(INV[o], b) for o, b in prog]
    fleches(F, [ecr(x) for x in v], inv, y=0.0, sens=-1, coul_ops={0: "otGreenDark", 1: "otGreenDark", 2: "otGreenDark"},
            coul_cases={0: "otGreen!15"})
    F.texte((-0.15, 1.5 + 0.33), "aller", "east", "txt", "otMuted", reel=False)
    F.texte((-0.15, 0.33), vert("retour"), "east", "txt", reel=False)
    DONNEES["cours_remonter"] = [str(x) for x in v]
    return F.code()


FIGURES["cours_remonter"] = cours_remonter()


def cours_barres():
    F = Fig(1.0)
    # « Je pense à un nombre, j'ajoute 4, je double : j'obtiens 30. »
    W, w4 = 2.6, 1.0
    for i in range(2):
        barre(F, i * (W + w4), 0, W, 0.62, "nombre", "otSky")
        barre(F, i * (W + w4) + W, 0, w4, 0.62, "$4$", "otOrange!30")
    accolade(F, 0, 2 * (W + w4), 0.72, "$30$")
    accolade(F, 0, W + w4, -0.08, "$30 \\div 2 = 15$", dessous=True)
    accolade(F, W + w4, 2 * (W + w4), -0.08, "$15$", dessous=True)
    return F.code()


FIGURES["cours_barres"] = cours_barres()


# ====================================================================== EXERCICES
def ex3824(corrige):
    F = Fig(1.0)
    v = appliquer(9, P24)
    if not corrige:
        fleches(F, ["$?$", None, None, ecr(v[-1])], [lab(o, b) for o, b in P24])
    else:
        r = remonter(v[-1], P24)
        fleches(F, [ecr(x) for x in v], [lab(INV[o], b) for o, b in P24], sens=-1,
                coul_ops={i: "otGreenDark" for i in range(3)}, coul_cases={0: "otGreen!15"})
        DONNEES["ex3824"] = [str(x) for x in r]
    return F.code()


FIGURES["ex3824_enonce"] = ex3824(False)
FIGURES["ex3824_corrige"] = ex3824(True)


def ex3826(corrige):
    F = Fig(1.0)
    for k, n in enumerate((4, 6)):
        v = appliquer(n, P26_A)
        ops = [lab(*P26_A[0]), (lab(*P26_A[1]) if corrige else "$?$"), lab(*P26_A[2])]
        vals = [ecr(v[0]), ecr(v[1]), ecr(v[2]) if corrige else None, ecr(v[3])]
        fleches(F, vals, ops, y=-1.3 * k, coul_ops={1: "otGreenDark"} if corrige else None)
    return F.code()


FIGURES["ex3826_enonce"] = ex3826(False)
FIGURES["ex3826_corrige"] = ex3826(True)


def ex3828_corrige():
    F = Fig(1.0)
    W, w6 = 2.4, 1.1
    y1 = 1.9
    barre(F, 0, y1, W, 0.58, "nombre", "otSky")
    barre(F, W, y1, w6, 0.58, "$6$", "otOrange!30")
    F.texte((-0.15, y1 + 0.29), r"$+\,6$", "east", "txt", reel=False)
    y2 = 0.95
    for i in range(2):
        barre(F, i * (W + w6), y2, W, 0.58, "nombre", "otSky")
        barre(F, i * (W + w6) + W, y2, w6, 0.58, "$6$", "otOrange!30")
    F.texte((-0.15, y2 + 0.29), r"$\times\,2$", "east", "txt", reel=False)
    y3 = 0.0
    barre(F, 0, y3, W, 0.58, "nombre", "otSky")
    barre(F, W + w6, y3, W, 0.58, "nombre", "otSky")
    F.add(r"\draw[otRed!85!black,line width=.9pt,dash pattern=on 3pt off 2pt] %s rectangle %s;" % (F.Q((W, y3)), F.Q((W + w6, y3 + 0.58))))
    F.add(r"\draw[otRed!85!black,line width=.9pt,dash pattern=on 3pt off 2pt] %s rectangle %s;" % (F.Q((2 * W + w6, y3)), F.Q((2 * W + 2 * w6, y3 + 0.58))))
    F.texte((-0.15, y3 + 0.29), r"$-\,12$", "east", "txt", reel=False)
    F.texte((W + w6 / 2, y3 - 0.15), vert(r"puis $\div\,2$ : il reste exactement « nombre »"), "north", "txt", reel=False)
    return F.code()


FIGURES["ex3828_corrige"] = ex3828_corrige()


def ex3831_corrige():
    F = Fig(1.0)
    r = remonter(9, P31)
    vals = [ecr(x) for x in reversed(r)]
    fleches(F, vals, [lab(INV[o], b) for o, b in P31], sens=-1, coul_ops={i: "otGreenDark" for i in range(3)},
            coul_cases={0: "otGreen!15"})
    DONNEES["ex3831"] = [str(x) for x in r]
    return F.code()


FIGURES["ex3831_corrige"] = ex3831_corrige()


# ------------------------------------------------------------------ reprise des schémas (17/11)
def lignes_programmes(lignes, notes=(), w=1.05, g=1.15):
    """lignes : (étiquette, nombre de départ, programme) ; une ligne de flèches par programme."""
    F = Fig(1.0)
    for i, (et, n, prog) in enumerate(lignes):
        y = -i * 1.25
        v = appliquer(n, prog)
        coul = {len(v) - 1: "otGreen!20"}
        fleches(F, [ecr(x) for x in v], [lab(o, b) for o, b in prog], y=y, w=w, g=g, coul_cases=coul)
        if et:
            F.texte((-0.15, y + .33), et, "east", "txt", "otNavy", reel=False)
    for k, (t, c) in enumerate(notes):
        F.texte((0, -len(lignes) * 1.25 + .4 - .5 * k), t, "north west", "txt", c, reel=False)
    return F.code()


def remonter_fig(res, prog, note):
    F = Fig(1.0)
    v = remonter(res, prog)
    inv = [lab(INV[o], b) for o, b in reversed(prog)]
    fleches(F, [ecr(x) for x in reversed(v)], list(reversed(inv)), sens=-1,
            coul_ops={i: "otGreenDark" for i in range(len(prog))}, coul_cases={0: "otGreen!20"})
    F.texte((0, -.2), note, "north west", "txt", "otGreenDark", reel=False)
    return F.code()


def lettre_n():
    F = Fig(1.0)
    fleches(F, [r"$n$", r"$n + 4$", r"$(n + 4) \times 5$"], [lab("+", 4), lab("x", 5)], w=2.05, g=1.0)
    F.texte((0, -.2), r"avec $n = 3$ : $(3 + 4) \times 5 = 35$", "north west", "txt", "otGreenDark", reel=False)
    return F.code()


P_II = [("x", 2), ("-", 1)]
FIGURES["cours_tableau_fleches"] = lignes_programmes([("", 3, P_II), ("", "4.5", P_II)],
                                                     [(r"même programme pour chaque nombre : $3 \to 5$ ; $4{,}5 \to 8$", "otNavy")])
FIGURES["cours_ordre"] = lignes_programmes([("A", 6, [("+", 2), ("x", 5)]), ("B", 6, [("x", 5), ("+", 2)])],
                                           [(r"mêmes étapes, ordre différent : $40$ et $32$", "otNavy")])
FIGURES["cours_velos"] = lignes_programmes([("2 h", 2, [("x", 3), ("+", 5)]), ("4 h", 4, [("x", 3), ("+", 5)])],
                                           [(r"nombre d'heures $\times 3 + 5$ : prix en euros", "otNavy")])
FIGURES["cours_lettre"] = lettre_n()
FIGURES["ex3822_q1_corrige"] = lignes_programmes([("", 5, [("x", 4), ("-", 3), ("x", 2)])], [(r"avec $5$, le résultat est $34$", "otGreenDark")], w=.95, g=1.0)
FIGURES["ex3823_q1_corrige"] = lignes_programmes([("A", 3, [("+", 4), ("x", 5)]), ("B", 3, [("x", 5), ("+", 4)])],
                                                 [(r"A donne $35$, B donne $19$", "otGreenDark")])
FIGURES["ex3825_q4_corrige"] = remonter_fig(9, [("x", 2), ("-", 3)], r"on remonte : $9 + 3 = 12$ ; $12 \div 2 = 6$")
FIGURES["ex3829_q3_corrige"] = lignes_programmes([("1", 5, [("+", 3), ("x", 2)]), ("3", 5, [("-", 1), ("x", 4)])],
                                                 [(r"les programmes 1 et 3 donnent $16$ avec $5$", "otGreenDark")])
FIGURES["ex3827_q1_corrige"] = lignes_programmes([("4 km", 4, [("x", "1.5"), ("+", 3)]), ("10 km", 10, [("x", "1.5"), ("+", 3)])],
                                                 [(r"compagnie A : nombre de km $\times 1{,}5 + 3$", "otGreenDark")])
FIGURES["ex3842_q3_corrige"] = lignes_programmes([("A", 1, [("x", 2), ("+", 7)]), ("B", 1, [("+", 2), ("x", 3)])],
                                                 [(r"avec $1$, les deux programmes donnent $9$", "otGreenDark")])


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
