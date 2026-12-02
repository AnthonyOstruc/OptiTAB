# -*- coding: utf-8 -*-
r"""Figures de la notion 151 (6e : Chercher des inconnues et des régularités), style des livres.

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


# ====================================================================== OUTILS 151
def barres_groupe(F, y, parts, h=0.6, x0=0.0):
    """Une ligne de barres : parts = [(largeur, texte, couleur)] ; renvoie l'abscisse de fin."""
    x = x0
    for w, t, c in parts:
        barre(F, x, y, w, h, t, c)
        x += w
    return x


INC = "otSky"
CON = "otOrange!30"


def balance(F, gauche, droite, c=(0.0, 0.0)):
    """Balance en équilibre ; gauche / droite = listes de ('sac'|'kg', nombre)."""
    x, y = c
    F.add(r"\fill[otMuted!60] %s -- %s -- %s -- cycle;" % (F.Q((x - 0.45, y)), F.Q((x + 0.45, y)), F.Q((x, y + 1.0))))
    F.add(r"\draw[otInk,line width=1.4pt] %s -- %s;" % (F.Q((x - 3.0, y + 1.0)), F.Q((x + 3.0, y + 1.0))))
    for sgn, objets in ((-1, gauche), (1, droite)):
        cx = x + sgn * 2.5
        F.add(r"\draw[otInk,line width=.9pt] %s -- %s -- %s;" % (F.Q((cx - 1.35, y + 1.55)), F.Q((cx, y + 1.0)),
                                                                F.Q((cx + 1.35, y + 1.55))))
        F.add(r"\draw[otInk,line width=1.2pt] %s -- %s;" % (F.Q((cx - 1.8, y + 1.55)), F.Q((cx + 1.8, y + 1.55))))
        items = [k for k, n in objets for _ in range(n)]
        larg = [0.55 if k == "sac" else 0.27 for k in items]
        tot = sum(larg) + 0.05 * (len(items) - 1)
        xx = cx - tot / 2
        for k, w in zip(items, larg):
            if k == "sac":
                F.add(r"\draw[otNavy,line width=.9pt,fill=otSky,rounded corners=2pt] %s rectangle %s;" % (
                    F.Q((xx, y + 1.58)), F.Q((xx + w, y + 2.3))))
            else:
                F.add(r"\draw[otOrange!90!black,line width=.9pt,fill=otOrange!25] %s rectangle %s;" % (
                    F.Q((xx, y + 1.58)), F.Q((xx + w, y + 1.85))))
            xx += w + 0.05
    ly = y - 0.35
    F.add(r"\draw[otNavy,line width=.9pt,fill=otSky,rounded corners=2pt] %s rectangle %s;" % (F.Q((x - 2.9, ly - 0.2)), F.Q((x - 2.62, ly + 0.2))))
    F.texte((x - 2.5, ly), "un sac (masse inconnue)", "west", "txt", reel=False)
    F.add(r"\draw[otOrange!90!black,line width=.9pt,fill=otOrange!25] %s rectangle %s;" % (F.Q((x - 2.86, ly - 0.6)), F.Q((x - 2.66, ly - 0.4))))
    F.texte((x - 2.5, ly - 0.5), "une masse de 1 kg", "west", "txt", reel=False)


# ====================================================================== DONNÉES
DONNEES.update(
    COURS_SACHETS=(4, 6, 38), COURS_SE=(30, 8), COURS_BAL=((3, 1), (1, 9)),
    E35=(3, 5, 29), E36=(3, 48), E37=(50, 14), E38=((2, 3), (1, 7)), E41=(46, 5), E49=((5, 4), (2, 25)),
)


# ====================================================================== COURS
def cours_sachets():
    F = Fig(1.0)
    n, iso, tot = DONNEES["COURS_SACHETS"]
    fin = barres_groupe(F, 0, [(1.3, "sachet", INC)] * n + [(1.0, "$%d$" % iso, CON)])
    accolade(F, 0, fin, 0.7, "$%d$ bonbons en tout" % tot)
    accolade(F, 0, 1.3 * n, -0.1, "$%d - %d = %d$" % (tot, iso, tot - iso), dessous=True)
    return F.code()


FIGURES["cours_sachets"] = cours_sachets()


def cours_somme_ecart():
    F = Fig(1.0)
    s, e = DONNEES["COURS_SE"]
    p = (s - e) / 2
    k = 0.22
    barres_groupe(F, 0.85, [(p * k, "petit", INC), (e * k, "écart $%d$" % e, CON)])
    barres_groupe(F, 0, [(p * k, "petit", INC)])
    accolade(F, (p + e) * k + 0.05, (p + e) * k + 0.05, 0.4, "")
    F.add(r"\draw[otInk,line width=.8pt,decorate,decoration={brace,amplitude=5pt}] %s -- %s;" % (
        F.Q(((p + e) * k + 0.15, 1.45)), F.Q(((p + e) * k + 0.15, 0.0))))
    F.texte(((p + e) * k + 0.45, 0.72), "somme $%d$" % s, "west", "txt", reel=False)
    F.texte((-0.12, 1.15), "grand", "east", "txt", "otMuted", reel=False)
    F.texte((-0.12, 0.3), "petit", "east", "txt", "otMuted", reel=False)
    return F.code()


FIGURES["cours_somme_ecart"] = cours_somme_ecart()


def cours_balance():
    F = Fig(1.0)
    (a, b), (c2, d) = DONNEES["COURS_BAL"]
    balance(F, [("sac", a), ("kg", b)], [("sac", c2), ("kg", d)])
    return F.code()


FIGURES["cours_balance"] = cours_balance()


def croix(F, n, ox, oy, u=0.28):
    cases = [(0, 0)] + [(dx * i, dy * i) for i in range(1, n + 1) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    for a, b in cases:
        c = "otOrange!45" if (a, b) == (0, 0) else "otSky"
        F.add(r"\draw[otNavy,line width=.7pt,fill=%s] %s rectangle %s;" % (
            c, F.Q((ox + (a - 0.5) * u, oy + (b - 0.5) * u)), F.Q((ox + (a + 0.5) * u, oy + (b + 0.5) * u))))
    return len(cases)


def cours_motif():
    F = Fig(1.0)
    res = []
    for i, n in enumerate((1, 2, 3)):
        ox = i * 2.4 + (0.6 if i else 0.4)
        res.append(croix(F, n, ox + i * 0.2, 1.2))
        F.texte((ox + i * 0.2, 1.2 - (n + 0.5) * 0.28 - 0.25), "étape %d" % n, "north", "txt", "otMuted", reel=False)
    DONNEES["cours_motif"] = res
    return F.code()


FIGURES["cours_motif"] = cours_motif()


# ====================================================================== EXERCICES
def ex3335_corrige():
    F = Fig(1.0)
    n, iso, tot = DONNEES["E35"]
    fin = barres_groupe(F, 0, [(1.4, "boîte", INC)] * n + [(1.0, "$%d$" % iso, CON)])
    accolade(F, 0, fin, 0.7, "$%d$ billes" % tot)
    accolade(F, 0, 1.4 * n, -0.1, "$%d - %d = %d$, donc une boîte : $%d \\div %d = %d$" % (
        tot, iso, tot - iso, tot - iso, n, (tot - iso) // n), dessous=True)
    return F.code()


FIGURES["ex3335_corrige"] = ex3335_corrige()


def ex3336_corrige():
    F = Fig(1.0)
    k, tot = DONNEES["E36"]
    w = 1.2
    barres_groupe(F, 0.85, [(w, "", INC)] * k)
    barres_groupe(F, 0, [(w, "", INC)])
    F.texte((-0.12, 1.15), "Léo", "east", "txt", reel=False)
    F.texte((-0.12, 0.3), "Nina", "east", "txt", reel=False)
    F.add(r"\draw[otInk,line width=.8pt,decorate,decoration={brace,amplitude=5pt}] %s -- %s;" % (
        F.Q((k * w + 0.12, 1.45)), F.Q((k * w + 0.12, 0.0))))
    F.texte((k * w + 0.42, 0.72), "$%d$ cartes" % tot, "west", "txt", reel=False)
    F.texte((w / 2, -0.12), vert("$%d \\div %d = %d$" % (tot, k + 1, tot // (k + 1))), "north", "txt", reel=False)
    return F.code()


FIGURES["ex3336_corrige"] = ex3336_corrige()


def ex3337_corrige():
    F = Fig(1.0)
    s, e = DONNEES["E37"]
    p = (s - e) // 2
    k = 0.11
    barres_groupe(F, 0.85, [(p * k, "petit", INC), (e * k, "$%d$" % e, CON)])
    barres_groupe(F, 0, [(p * k, "petit", INC)])
    F.add(r"\draw[otInk,line width=.8pt,decorate,decoration={brace,amplitude=5pt}] %s -- %s;" % (
        F.Q(((p + e) * k + 0.12, 1.45)), F.Q(((p + e) * k + 0.12, 0.0))))
    F.texte(((p + e) * k + 0.42, 0.72), "$%d$" % s, "west", "txt", reel=False)
    F.texte((p * k / 2, -0.12), vert("petit $= (%d - %d) \\div 2 = %d$" % (s, e, p)), "north", "txt", reel=False)
    return F.code()


FIGURES["ex3337_corrige"] = ex3337_corrige()


def ex3338(corrige):
    F = Fig(1.0)
    (a, b), (c2, d) = DONNEES["E38"]
    if not corrige:
        balance(F, [("sac", a), ("kg", b)], [("sac", c2), ("kg", d)])
    else:
        balance(F, [("sac", a - c2), ("kg", b)], [("kg", d)])
        F.texte((0, -1.1), vert("on a retiré un sac de chaque côté"), "north", "txt", reel=False)
    return F.code()


FIGURES["ex3338_enonce"] = ex3338(False)
FIGURES["ex3338_corrige"] = ex3338(True)


def allumettes(F, n, ox, oy, u=0.5):
    for i in range(n + 1):
        F.add(r"\draw[otOrange!90!black,line width=1.6pt] %s -- %s;" % (F.Q((ox + i * u, oy)), F.Q((ox + i * u, oy + u))))
    for i in range(n):
        for yy in (oy, oy + u):
            F.add(r"\draw[otOrange!90!black,line width=1.6pt] %s -- %s;" % (F.Q((ox + i * u + 0.05, yy)), F.Q((ox + (i + 1) * u - 0.05, yy))))
    return 3 * n + 1


def ex3339_enonce():
    F = Fig(1.0)
    x = 0.0
    res = []
    for n in (1, 2, 3):
        res.append(allumettes(F, n, x, 0))
        F.texte((x + n * 0.25, -0.15), "étape %d" % n, "north", "txt", "otMuted", reel=False)
        x += n * 0.5 + 1.0
    DONNEES["ex3339"] = res
    return F.code()


FIGURES["ex3339_enonce"] = ex3339_enonce()


def tables(F, n, ox, oy, u=0.6):
    F.add(r"\draw[otNavy,line width=1pt,fill=otSky] %s rectangle %s;" % (F.Q((ox, oy)), F.Q((ox + n * u, oy + u))))
    for i in range(1, n):
        F.add(r"\draw[otNavy,line width=.6pt] %s -- %s;" % (F.Q((ox + i * u, oy)), F.Q((ox + i * u, oy + u))))
    pts = [(ox + (i + 0.5) * u, oy - 0.2) for i in range(n)] + [(ox + (i + 0.5) * u, oy + u + 0.2) for i in range(n)]
    pts += [(ox - 0.2, oy + u / 2), (ox + n * u + 0.2, oy + u / 2)]
    for p in pts:
        F.add(r"\fill[otOrange!85] %s circle (0.12);" % F.Q(p))
    return len(pts)


def ex3340_enonce():
    F = Fig(1.0)
    x = 0.3
    res = []
    for n in (1, 2, 3):
        res.append(tables(F, n, x, 0))
        F.texte((x + n * 0.3, -0.45), "%d table%s" % (n, "s" if n > 1 else ""), "north", "txt", "otMuted", reel=False)
        x += n * 0.6 + 1.1
    DONNEES["ex3340"] = res
    return F.code()


FIGURES["ex3340_enonce"] = ex3340_enonce()


def ex3341_corrige():
    F = Fig(1.0)
    tot, plus = DONNEES["E41"]
    w = 1.3
    barres_groupe(F, 1.7, [(w, "1er", INC)])
    barres_groupe(F, 0.85, [(w, "1er", INC), (0.7, "$%d$" % plus, CON)])
    barres_groupe(F, 0, [(w, "1er", INC), (w, "1er", INC)])
    F.texte((-0.12, 2.0), "premier", "east", "txt", reel=False)
    F.texte((-0.12, 1.15), "deuxième", "east", "txt", reel=False)
    F.texte((-0.12, 0.3), "troisième", "east", "txt", reel=False)
    F.add(r"\draw[otInk,line width=.8pt,decorate,decoration={brace,amplitude=5pt}] %s -- %s;" % (
        F.Q((2 * w + 0.15, 2.3)), F.Q((2 * w + 0.15, 0.0))))
    F.texte((2 * w + 0.45, 1.15), "$%d$ €" % tot, "west", "txt", reel=False)
    F.texte((w, -0.12), vert("4 barres « 1er » $= %d - %d = %d$" % (tot, plus, tot - plus)), "north", "txt", reel=False)
    return F.code()


FIGURES["ex3341_corrige"] = ex3341_corrige()


def ex3349_corrige():
    F = Fig(1.0)
    (a, b), (c2, d) = DONNEES["E49"]
    w = 1.3
    barres_groupe(F, 0.85, [(w, "paquet", INC)] * a + [(0.8, "$%d$" % b, CON)])
    barres_groupe(F, 0, [(w, "paquet", INC)] * c2 + [(3.8, "$%d$" % d, CON)])
    F.add(r"\draw[otGreenDark,line width=1pt,dash pattern=on 3pt off 2pt] %s -- %s;" % (F.Q((c2 * w, -0.15)), F.Q((c2 * w, 1.5))))
    F.texte((c2 * w + 0.1, 1.62), vert("$%d$ paquets $= %d - %d = %d$" % (a - c2, d, b, d - b)), "south west", "txt", reel=False)
    return F.code()


FIGURES["ex3349_corrige"] = ex3349_corrige()


def carrelage(F, n, ox, oy, u=0.32):
    for i in range(-1, n + 1):
        for j in (-1, 0, 1):
            gris = (j == 0 and 0 <= i < n)
            F.add(r"\draw[otNavy,line width=.6pt,fill=%s] %s rectangle %s;" % (
                "otMuted!55" if gris else "white", F.Q((ox + i * u, oy + j * u)), F.Q((ox + (i + 1) * u, oy + (j + 1) * u))))
    return 3 * (n + 2) - n


def ex3354_enonce():
    F = Fig(1.0)
    x = 0.32
    res = []
    for n in (1, 2, 3):
        res.append(carrelage(F, n, x, 0))
        F.texte((x + n * 0.16, -0.5), "étape %d" % n, "north", "txt", "otMuted", reel=False)
        x += (n + 2) * 0.32 + 0.8
    DONNEES["ex3354"] = res
    return F.code()


FIGURES["ex3354_enonce"] = ex3354_enonce()


COLLIER = ["rouge", "rouge", "bleu", "bleu", "bleu"]


def ex3351_enonce():
    F = Fig(1.0)
    coul = {"rouge": "otRed!75", "bleu": "otNavy!70"}
    F.add(r"\draw[otMuted,line width=.8pt] %s -- %s;" % (F.Q((-0.2, 0)), F.Q((15 * 0.45 + 0.2, 0))))
    for i in range(15):
        c = COLLIER[i % 5]
        F.add(r"\fill[%s] %s circle (0.18);" % (coul[c], F.Q((i * 0.45 + 0.2, 0))))
    F.texte((15 * 0.45 + 0.35, 0), "…", "west", reel=False)
    for i in (0, 4):
        F.texte((i * 0.45 + 0.2, -0.3), "$%d$" % (i + 1), "north", "txt", reel=False)
    F.texte((0, 0.3), "perle n° 1", "south west", "txt", "otMuted", reel=False)
    return F.code()


FIGURES["ex3351_enonce"] = ex3351_enonce()


# ------------------------------------------------------------------ reprise des schémas (17/11)
def cours_collier():
    F = Fig(1.0)
    cols = ["otRed!75", "otRed!75", "otNavy!70"]
    for i in range(9):
        x = i * .62
        F.add(r"\fill[%s] %s circle (.22);" % (cols[i % 3], F.Q((x, 0))))
        F.texte((x, -.42), r"\small $%d$" % (i + 1), "north", reel=False)
    F.add(r"\draw[otGreenDark,line width=.8pt,rounded corners=3pt] %s rectangle %s;" % (F.Q((-.32, -.32)), F.Q((1.56, .32))))
    F.texte((.62, .42), "période : 3 perles", "south", "txt", "otGreenDark", reel=False)
    F.texte((6.0, 0), r"$\ldots$", "center", reel=False)
    F.texte((2.6, -1.0), r"$20 = 3 \times 6 + 2$ : reste $2$, la 2e de la période, rouge", "north", "txt", "otGreenDark", reel=False)
    F.texte((2.6, -1.55), r"$21 = 3 \times 7 + 0$ : reste $0$, la dernière, bleue", "north", "txt", "otGreenDark", reel=False)
    return F.code()


def cours_cahier_sac():
    F = Fig(1.0)
    u, q = 1.3, 1.0
    lignes = [("cahier", [(u, "", INC)]), ("livre", [(u, "", INC), (q, r"$4$ €", CON)]), ("sac", [(u, "", INC), (u, "", INC), (u, "", INC)])]
    for i, (nom, parts) in enumerate(lignes):
        y = -i * .85
        F.texte((-.15, y + .3), nom, "east", "txt", "otNavy", reel=False)
        barres_groupe(F, y, parts)
    F.texte((0, -2.0), r"$5$ barres $+ 4$ € $= 29$ € ; $5$ barres $= 25$ € ; une barre $= 5$ €", "north west", "txt", "otGreenDark", reel=False)
    return F.code()


FIGURES["cours_collier"] = cours_collier()
FIGURES["cours_cahier_sac"] = cours_cahier_sac()


# ------------------------------------------------------------------ reprise des schémas (17/11)
def ex3339_q2():
    F = Fig(1.0)
    u = 0.9
    OR, VE_ = "otOrange!90!black", "otGreenDark"
    for i in range(3):
        c = OR if i == 0 else VE_
        if i == 0:
            F.add(r"\draw[%s,line width=1.8pt] %s -- %s;" % (OR, F.Q((0, 0.05)), F.Q((0, u - 0.05))))
        F.add(r"\draw[%s,line width=1.8pt] %s -- %s;" % (c, F.Q(((i + 1) * u, 0.05)), F.Q(((i + 1) * u, u - 0.05))))
        for yy in (0, u):
            F.add(r"\draw[%s,line width=1.8pt] %s -- %s;" % (c, F.Q((i * u + 0.07, yy)), F.Q(((i + 1) * u - 0.07, yy))))
        F.texte(((i + 0.5) * u, -0.15), r"$4$" if i == 0 else r"$+3$", "north", "txt", OR if i == 0 else VE_, reel=False)
    F.texte((3 * u + 0.35, u / 2), r"étape $3$ : $4 + 3 + 3 = 10$ allumettes", "west", "txt", reel=False)
    F.texte((0, -0.75), r"chaque nouveau carré réutilise le côté de son voisin :\\il ne demande que $3$ allumettes (en vert)", "north west", "txt,align=left", "otGreenDark", reel=False)
    return F.code()


def ex3340_q2():
    F = Fig(1.0)
    u, n, ox, oy = 0.9, 3, 0.4, 0.0
    F.add(r"\draw[otNavy,line width=1pt,fill=otSky] %s rectangle %s;" % (F.Q((ox, oy)), F.Q((ox + n * u, oy + u))))
    for i in range(1, n):
        F.add(r"\draw[otNavy,line width=.6pt] %s -- %s;" % (F.Q((ox + i * u, oy)), F.Q((ox + i * u, oy + u))))
    for i in range(n):
        for yy in (oy - 0.25, oy + u + 0.25):
            F.add(r"\fill[otGreen!60!otGreenDark] %s circle (0.14);" % F.Q((ox + (i + 0.5) * u, yy)))
    for xx in (ox - 0.25, ox + n * u + 0.25):
        F.add(r"\fill[otOrange!85] %s circle (0.14);" % F.Q((xx, oy + u / 2)))
    F.texte((ox + n * u + 0.6, oy + u / 2), r"$3$ tables : $2 \times 3 + 2 = 8$ chaises", "west", "txt", reel=False)
    F.texte((0, -0.6), r"en vert : $2$ chaises par table, une de chaque grand côté\\en orange : les $2$ chaises des bouts, toujours les mêmes", "north west", "txt,align=left", "otGreenDark", reel=False)
    return F.code()


def ex3354_q2():
    F = Fig(1.0)
    u, n, ox = 0.5, 3, 0.5
    for i in range(-1, n + 1):
        for j in (-1, 0, 1):
            gris = (j == 0 and 0 <= i < n)
            if gris:
                fond = "otMuted!55"
            elif 0 <= i < n:
                fond = "otGreen!45"
            else:
                fond = "otOrange!40"
            F.add(r"\draw[otNavy,line width=.6pt,fill=%s] %s rectangle %s;" % (fond, F.Q((ox + i * u, j * u)), F.Q((ox + (i + 1) * u, (j + 1) * u))))
    F.texte((ox + (n + 1) * u + 0.3, u / 2), r"$3$ gris : $2 \times 3 + 6 = 12$ blancs", "west", "txt", reel=False)
    F.texte((0, -0.75), r"en vert : $2$ blancs par carreau gris\\en orange : $6$ blancs aux bouts, toujours là", "north west", "txt,align=left", "otGreenDark", reel=False)
    return F.code()


def ex3351_q2():
    F = Fig(1.0)
    coul = {"rouge": "otRed!75", "bleu": "otNavy!70"}
    d = 0.58
    blocs = [(0, list(range(1, 6))), (1, list(range(46, 51)))]
    for b, nums in blocs:
        x0 = b * (5 * d + 1.3)
        F.add(r"\draw[otMuted,line width=.6pt,rounded corners=3pt] %s rectangle %s;" % (F.Q((x0 - 0.32, -0.32)), F.Q((x0 + 4 * d + 0.32, 0.32))))
        for k, nb in enumerate(nums):
            x = x0 + k * d
            F.add(r"\fill[%s] %s circle (0.2);" % (coul[COLLIER[k]], F.Q((x, 0))))
            vis = nb in (47, 50)
            F.texte((x, -0.42), (r"\small \textcolor{otGreenDark}{$%d$}" if vis else r"\small $%d$") % nb, "north", reel=False)
        F.texte((x0 + 2 * d, 0.42), "groupe 1" if b == 0 else "groupe 10", "south", "txt", "otMuted", reel=False)
    F.texte((5 * d + 0.65 - 0.32, 0), r"$\ldots$", "center", reel=False)
    F.texte((0, -1.05), r"$47 = 5 \times 9 + 2$ : $2$e perle d'un groupe, rouge\\$50 = 5 \times 10$ : dernière perle d'un groupe, bleue", "north west", "txt,align=left", "otGreenDark", reel=False)
    return F.code()


FIGURES["ex3339_q2_corrige"] = ex3339_q2()
FIGURES["ex3340_q2_corrige"] = ex3340_q2()
FIGURES["ex3354_q2_corrige"] = ex3354_q2()
FIGURES["ex3351_q2_corrige"] = ex3351_q2()


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
