# -*- coding: utf-8 -*-
r"""Figures de la notion 149 (6e : Comprendre le hasard), style des livres.

Sacs de billes, roues de loterie, échelle des probabilités et fréquences observées.
Couleurs des billes et secteurs : rouge, bleu, jaune, vert, toujours accompagnées de
leur nom (jamais la couleur seule). DONNEES relues par verif_149.py (fractions exactes).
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
TOLERE = {n: "numéros blancs posés sur l'aplat coloré d'un secteur, pas sur un trait (relu sur planche)"
          for n in ("cours_roue", "ex3591_enonce", "ex3599_corrige")}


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





# ====================================================================== OUTILS 149 (repris de 147-148)
def num(v):
    s = ("%g" % v).replace(".", "{,}")
    return "$%s$" % s


def barres(F, cats, vals, ymax, pas, titre_y, titre_x=None, w=1.0, larg=0.56, coul="otNavy!78",
           valeurs=False, hcm=4.2, dy_titre=0.62):
    """Diagramme en barres : une seule série ; grille horizontale discrète ; axes en encre."""
    n = len(cats)
    sy = hcm / ymax                      # cm par unité
    L = n * w
    k = F.k
    y = 0
    while y <= ymax + 1e-9:
        F.add(r"\draw[otRule,line width=.45pt] %s -- %s;" % (F.Q((0, y * sy)), F.Q((L * k, y * sy))))
        F.texte((-0.12, y * sy), r"\small " + num(y), "east", reel=False)
        y += pas
    for i, (c, v) in enumerate(zip(cats, vals)):
        x0 = (i * w + (w - larg) / 2) * k
        x1 = x0 + larg * k
        F.add(r"\fill[%s,rounded corners=1.2pt] %s rectangle %s;" % (coul, F.Q((x0, 0)), F.Q((x1, v * sy))))
        F.add(r"\fill[%s] %s rectangle %s;" % (coul, F.Q((x0, 0)), F.Q((x1, min(v * sy, 0.05)))))
        F.texte(((x0 + x1) / 2, -0.12), c, "north", "txt,align=center", "otInk", reel=False)
        if valeurs:
            F.texte(((x0 + x1) / 2, v * sy + 0.08), r"\small " + num(v), "south", reel=False)
    F.add(r"\draw[otInk,line width=.8pt] %s -- %s;" % (F.Q((0, 0)), F.Q((L * k, 0))))
    F.add(r"\draw[otInk,line width=.8pt] %s -- %s;" % (F.Q((0, 0)), F.Q((0, ymax * sy + 0.25))))
    F.texte((0, ymax * sy + 0.35), titre_y, "south", "txt", "otMuted", reel=False)
    if titre_x:
        F.texte((L * k / 2, -dy_titre), titre_x, "north", "txt", "otMuted", reel=False)


def nuage(F, xs, ys, xmax, xpas, ymax, ypas, titre_x, titre_y, hcm=4.2, wcm=7.0, relier=True, etiq_x=None):
    sx, sy = wcm / xmax, hcm / ymax
    y = 0
    while y <= ymax + 1e-9:
        F.add(r"\draw[otRule,line width=.45pt] %s -- %s;" % (F.Q((0, y * sy)), F.Q((xmax * sx, y * sy))))
        F.texte((-0.12, y * sy), r"\small " + num(y), "east", reel=False)
        y += ypas
    x = 0
    while x <= xmax + 1e-9:
        F.add(r"\draw[otRule,line width=.45pt] %s -- %s;" % (F.Q((x * sx, 0)), F.Q((x * sx, ymax * sy))))
        F.texte((x * sx, -0.12), r"\small " + (etiq_x[int(round(x / xpas))] if etiq_x else num(x)), "north", reel=False)
        x += xpas
    F.add(r"\draw[otInk,line width=.8pt] %s -- %s;" % (F.Q((0, 0)), F.Q((xmax * sx + 0.25, 0))))
    F.add(r"\draw[otInk,line width=.8pt] %s -- %s;" % (F.Q((0, 0)), F.Q((0, ymax * sy + 0.25))))
    if relier:
        F.add(r"\draw[otNavy!45,line width=.8pt] %s;" % " -- ".join(F.Q((a * sx, b * sy)) for a, b in zip(xs, ys)))
    for a, b in zip(xs, ys):
        F.add(r"\fill[otNavy] %s circle (2.4pt);" % F.Q((a * sx, b * sy)))
        F.add(r"\draw[white,line width=.8pt] %s circle (2.4pt);" % F.Q((a * sx, b * sy)))
    F.texte((xmax * sx / 2, -0.6), titre_x, "north", "txt", "otMuted", reel=False)
    F.texte((0, ymax * sy + 0.35), titre_y, "south", "txt", "otMuted", reel=False)



COUL_SECT = ["otNavy!75", "otOrange!80", "otGreen!65!otGreenDark", "otRed!45"]


def circulaire(F, parts, r=1.6, c=(0.0, 0.0), depart=90, leg_x=2.2, fractions=None, angles=False):
    """Diagramme circulaire : parts = [(valeur, nom)], secteurs dans le sens des aiguilles d'une montre depuis le haut."""
    tot = sum(v for v, _ in parts)
    a = depart
    for i, (v, nom) in enumerate(parts):
        b = a - 360.0 * v / tot
        F.add(r"\fill[%s,draw=white,line width=1.2pt] %s -- ++(%s:%s) arc (%s:%s:%s) -- cycle;" % (
            COUL_SECT[i], F.Q(c), f(a), f(r), f(a), f(b), f(r)))
        if angles:
            m = (a + b) / 2
            F.texte(pol(c, r + 0.32, m), r"\small $%s^{\circ}$" % f(round(360.0 * v / tot)), "center", reel=False)
        a = b
    y0 = c[1] + 0.3 * (len(parts) - 1)
    for i, (v, nom) in enumerate(parts):
        y = y0 - 0.6 * i
        x = c[0] + r + leg_x - 1.6
        F.add(r"\fill[%s] %s rectangle %s;" % (COUL_SECT[i], F.Q((x, y - 0.14)), F.Q((x + 0.28, y + 0.14))))
        t = nom + ((" : " + fractions[i]) if fractions else "")
        F.texte((x + 0.42, y), t, "west", "txt", reel=False)


MOIS = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]


BILLE = {"rouge": "otRed!75", "bleu": "otNavy!70", "jaune": "otOrange!65", "vert": "otGreen!60!otGreenDark",
         "gris": "otMuted!45", "or": "otOrange!85!otRed"}


def sac(F, billes, par_ligne=5, r=0.26, titre=None, c=(0.0, 0.0)):
    """Un sac (forme arrondie) contenant des billes ; billes = [(couleur, nombre)]."""
    liste = [col for col, n in billes for _ in range(n)]
    nl = (len(liste) + par_ligne - 1) // par_ligne
    pas = 2 * r + 0.16
    w = par_ligne * pas + 0.5
    h = nl * pas + 0.6
    x0, y0 = c[0] - w / 2, c[1]
    F.add(r"\draw[otNavy,line width=1.1pt,fill=otSky!60,rounded corners=10pt] %s -- %s -- %s -- %s -- cycle;" % (
        F.Q((x0, y0)), F.Q((x0 + w, y0)), F.Q((x0 + w + 0.15, y0 + h)), F.Q((x0 - 0.15, y0 + h))))
    F.add(r"\draw[otNavy,line width=1.1pt] %s -- %s;" % (F.Q((x0 - 0.15, y0 + h)), F.Q((x0 + w + 0.15, y0 + h))))
    for i, col in enumerate(liste):
        lg, cl = divmod(i, par_ligne)
        x = x0 + 0.25 + r + 0.08 + cl * pas
        y = y0 + 0.3 + r + lg * pas
        F.add(r"\fill[%s] %s circle (%s);" % (BILLE[col], F.Q((x, y)), f(r)))
        F.add(r"\draw[white,line width=.6pt] %s circle (%s);" % (F.Q((x, y)), f(r)))
    if titre:
        F.texte((c[0], y0 - 0.15), titre, "north", "txt", "otMuted", reel=False)
    return w, h


def legende_billes(F, billes, x, y):
    for i, (col, n) in enumerate(billes):
        yy = y - 0.5 * i
        F.add(r"\fill[%s] %s circle (0.15);" % (BILLE[col], F.Q((x + 0.15, yy))))
        F.texte((x + 0.42, yy), "%d %s" % (n, nom_couleur(col, n)), "west", "txt", reel=False)


def nom_couleur(col, n):
    base = {"rouge": "rouge", "bleu": "bleue", "jaune": "jaune", "vert": "verte", "gris": "grise", "or": "dorée"}[col]
    return ("bille " + base) if n == 1 else ("billes " + base + "s")


def roue(F, secteurs, r=1.7, c=(0.0, 0.0), numeros=True, depart=90):
    """Roue : secteurs = [(couleur, angle en degrés, texte)] dans le sens des aiguilles d'une montre."""
    a = depart
    for col, ang, t in secteurs:
        b = a - ang
        F.add(r"\fill[%s,draw=white,line width=1.2pt] %s -- ++(%s:%s) arc (%s:%s:%s) -- cycle;" % (
            BILLE[col], F.Q(c), f(a), f(r), f(a), f(b), f(r)))
        if numeros and t:
            F.add(r"\node[txt,text=white,font=\otMedium\bfseries\fontsize{10}{12}\selectfont] at %s {%s};" % (
                F.Q(pol(c, r * 0.66, (a + b) / 2)), t))
        a = b
    F.add(r"\draw[otNavy,line width=1.1pt] %s circle (%s);" % (F.Q(c), f(r)))
    F.add(r"\fill[otInk] %s -- %s -- %s -- cycle;" % (F.Q((c[0] - 0.18, c[1] + r + 0.45)), F.Q((c[0] + 0.18, c[1] + r + 0.45)),
                                                      F.Q((c[0], c[1] + r - 0.05))))
    F.add(r"\fill[otInk] %s circle (0.07);" % F.Q(c))


# ====================================================================== DONNÉES
SAC_COURS = [("rouge", 3), ("jaune", 1), ("bleu", 4)]
SAC89 = [("rouge", 3), ("bleu", 2), ("vert", 5)]
ROUE91 = ["rouge", "bleu", "rouge", "jaune", "bleu", "rouge", "bleu", "jaune"]
PIECE = ([10, 50, 100, 500, 1000], [7, 29, 46, 253, 497])
SIMU_COURS = ([10, 20, 50, 100, 200, 500, 1000], [6, 8, 22, 47, 104, 244, 503])
URNE00 = [("or", 4), ("gris", 16)]
URNE00B = [("or", 4), ("gris", 12)]
DONNEES.update(SAC_COURS=SAC_COURS, SAC89=SAC89, ROUE91=ROUE91, PIECE=PIECE, SIMU_COURS=SIMU_COURS,
               URNE00=URNE00, URNE00B=URNE00B)


# ====================================================================== COURS
def echelle(F, points=None, L=7.2):
    F.add(r"\draw[otInk,line width=1pt] %s -- %s;" % (F.Q((0, 0)), F.Q((L, 0))))
    F.add(r"\shade[left color=otRed!35,right color=otGreen!45] %s rectangle %s;" % (F.Q((0, -0.09)), F.Q((L, 0.09))))
    for v, t in ((0, "$0$"), (0.5, r"$\dfrac{1}{2}$"), (1, "$1$")):
        F.add(r"\draw[otInk,line width=1pt] %s -- %s;" % (F.Q((v * L, -0.18)), F.Q((v * L, 0.18))))
        F.texte((v * L, -0.3), t, "north", reel=False)
    for v, t in ((0, "impossible"), (0.25, "peu probable"), (0.5, "une chance sur deux"), (0.75, "probable"), (1, "certain")):
        F.texte((v * L, -1.15 if v in (0, 0.5, 1) else -0.35), t, "north", "txt", "otMuted", reel=False)
    if points:
        for nom, v in points:
            F.add(r"\fill[otGreenDark] %s circle (2.6pt);" % F.Q((v * L, 0)))
            F.texte((v * L, 0.3), vert("$%s$" % nom), "south", reel=False)


def cours_echelle():
    F = Fig(1.0)
    echelle(F)
    return F.code()


FIGURES["cours_echelle"] = cours_echelle()


def cours_sac():
    F = Fig(1.0)
    sac(F, SAC_COURS, par_ligne=4)
    legende_billes(F, SAC_COURS, 2.2, 1.6)
    return F.code()


FIGURES["cours_sac"] = cours_sac()


def cours_roue():
    F = Fig(1.0)
    cols = ["rouge", "bleu", "jaune", "rouge", "bleu", "vert"]
    roue(F, [(cols[i], 60, str(i + 1)) for i in range(6)])
    return F.code()


FIGURES["cours_roue"] = cours_roue()


def cours_frequence():
    F = Fig(1.0)
    n, p = SIMU_COURS
    idx = list(range(len(n)))
    fr = [b / a for a, b in zip(n, p)]
    sx, sy = 5.6 / 6, 4.0 / 1.0
    nuage(F, idx, fr, 6, 1, 1.0, 0.25, "nombre de lancers", "fréquence de « pile »",
          etiq_x=[str(x) for x in n], wcm=5.6, hcm=4.0)
    F.add(r"\draw[otOrange!90!black,line width=1pt,dash pattern=on 5pt off 3pt] %s -- %s;" % (F.Q((0, 0.5 * sy)), F.Q((6 * sx, 0.5 * sy))))
    F.texte((6 * sx + 0.1, 0.5 * sy), r"\textcolor{otOrange!90!black}{probabilité $0{,}5$}", "west", "txt", reel=False)
    return F.code()


FIGURES["cours_frequence"] = cours_frequence()


# ====================================================================== EXERCICES
EV88 = [("A", 0), ("B", 1 / 6), ("C", 1 / 2), ("D", 5 / 6), ("E", 1)]


def ex3588_corrige():
    F = Fig(1.0)
    echelle(F, EV88)
    return F.code()


FIGURES["ex3588_corrige"] = ex3588_corrige()


def ex3589_enonce():
    F = Fig(1.0)
    sac(F, SAC89, par_ligne=5)
    legende_billes(F, SAC89, 2.5, 1.6)
    return F.code()


FIGURES["ex3589_enonce"] = ex3589_enonce()


def ex3591_enonce():
    F = Fig(1.0)
    roue(F, [(ROUE91[i], 45, str(i + 1)) for i in range(8)])
    return F.code()


FIGURES["ex3591_enonce"] = ex3591_enonce()


def ex3599(corrige):
    F = Fig(1.0)
    roue(F, [("jaune", 180, ""), ("rouge", 90, ""), ("bleu", 90, "")], numeros=False)
    noms = [("jaune", "jaune"), ("rouge", "rouge"), ("bleu", "bleu")]
    for i, (col, t) in enumerate(noms):
        F.add(r"\fill[%s] %s rectangle %s;" % (BILLE[col], F.Q((2.3, 0.6 - 0.55 * i - 0.14)), F.Q((2.58, 0.6 - 0.55 * i + 0.14))))
        F.texte((2.72, 0.6 - 0.55 * i), t, "west", "txt", reel=False)
    if corrige:
        F.add(r"\draw[white,line width=1.4pt,dash pattern=on 4pt off 3pt] %s -- %s;" % (F.Q((0, 0)), F.Q((1.7, 0))))
        for q, ang in ((r"$\frac{1}{4}$", 225), (r"$\frac{1}{4}$", 135), (r"$\frac{1}{4}$", 45), (r"$\frac{1}{4}$", 315)):
            F.add(r"\node[text=otInk,font=\fontsize{12}{14}\selectfont] at %s {$\dfrac{1}{4}$};" % F.Q(pol((0, 0), 1.0, ang)))
    return F.code()


FIGURES["ex3599_enonce"] = ex3599(False)
FIGURES["ex3599_corrige"] = ex3599(True)


def ex3597_corrige():
    F = Fig(1.0)
    n, p = PIECE
    fr = [b / a for a, b in zip(n, p)]
    sy = 4.0
    nuage(F, list(range(5)), fr, 4, 1, 1.0, 0.25, "nombre de lancers", "fréquence de « pile »",
          etiq_x=[str(x) for x in n], wcm=6.0, hcm=4.0)
    F.add(r"\draw[otOrange!90!black,line width=1pt,dash pattern=on 5pt off 3pt] %s -- %s;" % (F.Q((0, 0.5 * sy)), F.Q((6.0, 0.5 * sy))))
    F.texte((6.1, 0.5 * sy), r"\textcolor{otOrange!90!black}{$0{,}5$}", "west", "txt", reel=False)
    DONNEES["ex3597"] = fr
    return F.code()


FIGURES["ex3597_corrige"] = ex3597_corrige()


def ex3600(corrige):
    F = Fig(1.0)
    b = URNE00B if corrige else URNE00
    sac(F, b, par_ligne=5)
    legende_billes(F, b, 2.5, 1.4)
    return F.code()


FIGURES["ex3600_enonce"] = ex3600(False)
FIGURES["ex3600_corrige"] = ex3600(True)


# ------------------------------------------------------------------ reprise des schémas (17/11)
def faces_de(groupes, notes):
    """groupes : {face: (couleur du cadre, remplissage)} ; notes : [(texte, couleur)]."""
    F = Fig(1.0)
    for i in range(6):
        x = i * 1.0
        c, fond = groupes.get(i + 1, ("otNavy", "otSky"))
        F.add(r"\draw[%s,line width=1pt,fill=%s,rounded corners=3pt] %s rectangle %s;" % (c, fond, F.Q((x, 0)), F.Q((x + .8, .8))))
        F.add(r"\node[text=%s,font=\large] at %s {$%d$};" % (c, F.Q((x + .4, .4)), i + 1))
    for k, (t, c) in enumerate(notes):
        F.texte((2.8, -.25 - .75 * k), t, "north", "txt", c, reel=False)
    return F.code()


V_ = ("otGreenDark", "otGreen!20")
O_ = ("otOrange!90!black", "otOrange!18")
G_ = ("otMuted", "white")


def deux_sacs(sacs, notes, pl=5, ecart=3.9):
    F = Fig(1.0)
    for j, (billes, titre) in enumerate(sacs):
        sac(F, billes, par_ligne=pl, r=0.2, titre=titre, c=(j * ecart, 0.0))
    for k, (t, c) in enumerate(notes):
        F.texte(((len(sacs) - 1) * ecart / 2, -.75 - .5 * k), t, "north", "txt", c, reel=False)
    return F.code()


def arbre_pieces():
    L = [r"\begin{tikzpicture}[line cap=round]", r"\fill[otNavy] (0,0) circle (2pt);"]
    for j, a in enumerate(["P", "F"]):
        y = .9 if j == 0 else -.9
        L += [r"\draw[otNavy,line width=.8pt] (0,0) -- (1.3,%s);" % f(y), r"\node[text=otNavy] at (1.55,%s) {%s};" % (f(y), a)]
        for k, b in enumerate(["P", "F"]):
            yy = y + (.45 if k == 0 else -.45)
            L += [r"\draw[otNavy,line width=.8pt] (1.8,%s) -- (3.1,%s);" % (f(y), f(yy)), r"\node[text=otNavy] at (3.35,%s) {%s};" % (f(yy), b)]
            c = "otGreenDark" if a != b else "otNavy"
            L.append(r"\node[text=%s,anchor=west] at (3.8,%s) {%s-%s};" % (c, f(yy), a, b))
    L.append(r"\node[txt,text=otMuted,anchor=south] at (1.55,1.85) {1er lancer \quad 2e lancer};")
    L.append(r"\node[txt,text=otGreenDark,anchor=north,align=center] at (2.4,-1.65) {$4$ issues de même chance ;\\une fois pile et une fois face : $\dfrac{2}{4} = \dfrac{1}{2}$};")
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


def cartes_20(marques, note):
    F = Fig(1.0)
    for i in range(20):
        x, y = (i % 10) * .62, -(i // 10) * .72
        n = i + 1
        c, fond = (("otGreenDark", "otGreen!22") if n in marques else ("otNavy", "white"))
        F.add(r"\draw[%s,line width=.8pt,fill=%s,rounded corners=2pt] %s rectangle %s;" % (c, fond, F.Q((x, y)), F.Q((x + .52, y + .62))))
        F.add(r"\node[text=%s] at %s {$%d$};" % (c, F.Q((x + .26, y + .31)), n))
    F.texte((3.0, -.95), note, "north", "txt", "otGreenDark", reel=False)
    return F.code()


def echelle_3590():
    F = Fig(1.0)
    echelle(F, [("A", 1 / 6), ("B = C", 1 / 3), ("D", 5 / 6)])
    F.texte((3.6, -1.75), r"A : obtenir $5$ ; B : multiple de $3$ ; C : supérieur à $4$ ; D : au moins $2$", "north", "txt", "otGreenDark", reel=False)
    return F.code()


FIGURES["cours_issues"] = faces_de({2: V_, 4: V_, 6: V_}, [(r"issues : $1$, $2$, $3$, $4$, $5$, $6$", "otNavy"),
                                                          (r"évènement « nombre pair » : réalisé par $2$, $4$ et $6$", "otGreenDark")])
FIGURES["cours_deux_sacs"] = deux_sacs([([("rouge", 2), ("bleu", 3)], "sac A"), ([("rouge", 3), ("bleu", 7)], "sac B")],
                                       [(r"A : $\dfrac{2}{5} = \dfrac{4}{10}$ ; B : $\dfrac{3}{10}$ ; le sac A est plus favorable", "otGreenDark")])
FIGURES["cours_arbre_pieces"] = arbre_pieces()
FIGURES["ex3590_q5_corrige"] = echelle_3590()
FIGURES["ex3596_q3_corrige"] = deux_sacs([([("rouge", 3), ("bleu", 2)], "sac A"), ([("rouge", 5), ("bleu", 3)], "sac B"), ([("rouge", 6), ("bleu", 4)], "sac C")],
                                         [(r"A : $0{,}6$ ; B : $0{,}625$ ; C : $0{,}6$ : on choisit B", "otGreenDark")], pl=4, ecart=3.2)
FIGURES["ex3594_q3_corrige"] = cartes_20({3, 6, 9, 12, 15, 18}, r"$6$ multiples de $3$ sur $20$ cartes : $\dfrac{6}{20} = \dfrac{3}{10}$")
FIGURES["ex3602_q1_corrige"] = faces_de({1: O_, 2: O_, 3: G_, 4: V_, 5: V_, 6: V_},
                                        [(r"Lina : $1$ et $2$, $\dfrac{2}{6} = \dfrac{1}{3}$ ; Tom : $4$, $5$, $6$, $\dfrac{3}{6} = \dfrac{1}{2}$", "otGreenDark"),
                                         (r"le $3$ fait relancer", "otMuted")])


# ------------------------------------------------------------------ reprise des schémas (17/11)
def ex3591_q4():
    F = Fig(1.0)
    r = 1.7
    roue(F, [(ROUE91[i], 45, str(i + 1)) for i in range(8)], r=r)
    a = 90 - 45 * 5
    b = a - 45
    F.add(r"\draw[otGreenDark,line width=2.4pt,line join=round] (0,0) -- ++(%s:%s) arc (%s:%s:%s) -- cycle;" % (f(a), f(r), f(a), f(b), f(r)))
    F.texte((2.3, 0.75), r"rouges : $1$, $3$, $6$", "west", "txt", reel=False)
    F.texte((2.3, 0.2), r"pairs : $2$, $4$, $6$, $8$", "west", "txt", reel=False)
    F.texte((2.3, -0.45), r"rouge \textbf{et} pair : le $6$ seulement\\(entouré en vert) : $1$ secteur sur $8$", "west", "txt,align=left", "otGreenDark", reel=False)
    return F.code()


FIGURES["ex3591_q4_corrige"] = ex3591_q4()
TOLERE["ex3591_q4_corrige"] = "numéros blancs posés sur l'aplat coloré d'un secteur, pas sur un trait (relu sur planche)"


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
