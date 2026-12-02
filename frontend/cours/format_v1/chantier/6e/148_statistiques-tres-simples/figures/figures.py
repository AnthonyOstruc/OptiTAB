# -*- coding: utf-8 -*-
r"""Figures de la notion 148 (6e : Statistiques très simples), style des livres.

Diagrammes sobres : une seule série par diagramme en barres (pas de légende), grille
horizontale discrète, textes en encre ; diagrammes circulaires à secteurs séparés par un
filet blanc, avec légende (couleur + nom + fraction). Données réelles arrondies (banquise :
NSIDC ; températures et pluies : normales de Paris arrondies). DONNEES relues par verif_148.py.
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





# ====================================================================== OUTILS 148 (repris de 147)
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

# ====================================================================== DONNÉES
FRUITS = (["pomme", "banane", "fraise", "orange", "kiwi"], [15, 25, 40, 10, 5])
ENERGIE = None
OISEAUX = (["moineau", "mésange", "merle", "pigeon", r"rouge-\\gorge"], [35, 20, 15, 25, 10])
ARBRES = [(40, "platanes"), (20, "chênes"), (10, "tilleuls"), (10, "autres")]
TEMP_PARIS = [5, 6, 9, 12, 16, 19, 21, 21, 17, 13, 8, 5]
LIVRES = ([0, 1, 2, 3, 4, 5], [3, 7, 9, 5, 4, 2])
BANQUISE = (["1980", "1990", "2000", "2010", "2020"], [7.7, 6.1, 6.3, 4.9, 4.0])
ANIMAUX = [(12, "chien"), (6, "chat"), (3, "poisson"), (3, "autre")]
VENTES = (["2023", "2024"], [96, 100])
PLUIE = [60, 50, 45, 50, 60, 45, 20, 30, 50, 80, 75, 70]
PAPILLONS = (["piéride", "myrtil", r"paon\\du jour", "vulcain", "citron"], [18, 12, 8, 6, 4], [12, 9, 4, 5, 2])
DONNEES.update(FRUITS=FRUITS, OISEAUX=OISEAUX, ARBRES=ARBRES, TEMP_PARIS=TEMP_PARIS, LIVRES=LIVRES,
               BANQUISE=BANQUISE, ANIMAUX=ANIMAUX, VENTES=VENTES, PLUIE=PLUIE, PAPILLONS=PAPILLONS)


# ====================================================================== COURS
def cours_barres():
    F = Fig(1.42)
    barres(F, FRUITS[0], FRUITS[1], 45, 5, "nombre d'élèves", "fruit préféré")
    return F.code()


FIGURES["cours_barres"] = cours_barres()


def cours_circulaire():
    F = Fig(1.0)
    circulaire(F, [(30, "car scolaire"), (15, "à pied"), (10, "vélo"), (5, "voiture")], r=1.6,
               fractions=["la moitié", "un quart", "un sixième", "un douzième"])
    return F.code()


FIGURES["cours_circulaire"] = cours_circulaire()


def cours_courbe():
    F = Fig(1.0)
    hab = [1990, 2000, 2010, 2020]
    nuage(F, [1, 2, 3, 4], [12, 18, 22, 21], 5, 1, 25, 5, "année", "nombre de nids de cigognes",
          etiq_x=[""] + [str(h) for h in hab] + [""], wcm=6.0, hcm=3.8)
    return F.code()


FIGURES["cours_courbe"] = cours_courbe()


def cours_trompeur():
    F = Fig(1.0)
    # à gauche : axe tronqué (à partir de 94) ; à droite : axe depuis 0
    sy = 3.2 / 6
    for i, (c, v) in enumerate(zip(*VENTES)):
        x0 = 0.4 + i * 1.2
        F.add(r"\fill[otRed!55] %s rectangle %s;" % (F.Q((x0, 0)), F.Q((x0 + 0.7, (v - 94) * sy))))
        F.texte((x0 + 0.35, -0.12), c, "north", "txt", reel=False)
    for y in range(94, 101, 2):
        F.texte((-0.1, (y - 94) * sy), r"\small $%d$" % y, "east", reel=False)
    F.add(r"\draw[otInk,line width=.8pt] %s -- %s -- %s;" % (F.Q((0, 3.45)), F.Q((0, 0)), F.Q((2.8, 0))))
    F.texte((1.4, -0.65), r"\textcolor{otRed!85!black}{axe qui commence à 94}", "north", "txt", reel=False)
    ox = 4.4
    sy2 = 3.2 / 100
    for i, (c, v) in enumerate(zip(*VENTES)):
        x0 = ox + 0.4 + i * 1.2
        F.add(r"\fill[otGreen!60!otGreenDark] %s rectangle %s;" % (F.Q((x0, 0)), F.Q((x0 + 0.7, v * sy2))))
        F.texte((x0 + 0.35, -0.12), c, "north", "txt", reel=False)
    for y in range(0, 101, 25):
        F.texte((ox - 0.1, y * sy2), r"\small $%d$" % y, "east", reel=False)
    F.add(r"\draw[otInk,line width=.8pt] %s -- %s -- %s;" % (F.Q((ox, 3.45)), F.Q((ox, 0)), F.Q((ox + 2.8, 0))))
    F.texte((ox + 1.4, -0.65), vert("axe qui commence à 0"), "north", "txt", reel=False)
    F.texte((3.6, 3.8), "ventes de vélos (en milliers)", "south", "txt", "otMuted", reel=False)
    return F.code()


FIGURES["cours_trompeur"] = cours_trompeur()


# ====================================================================== EXERCICES
def ex3804_enonce():
    F = Fig(1.4)
    barres(F, OISEAUX[0], OISEAUX[1], 40, 5, "nombre d'oiseaux observés", "espèce", dy_titre=1.05, w=1.15)
    return F.code()


FIGURES["ex3804_enonce"] = ex3804_enonce()


def ex3807_enonce():
    F = Fig(1.0)
    circulaire(F, ARBRES, r=1.6)
    F.texte((0, -1.95), "les 80 arbres du parc", "north", "txt", "otMuted", reel=False)
    return F.code()


FIGURES["ex3807_enonce"] = ex3807_enonce()


def ex3806(corrige):
    F = Fig(1.0)
    nuage(F, list(range(12)), TEMP_PARIS, 11, 1, 25, 5, "mois", "température moyenne (°C)",
          etiq_x=MOIS, wcm=6.4, hcm=4.0)
    if corrige:
        sx, sy = 6.4 / 11, 4.0 / 25
        F.add(r"\draw[otGreenDark,line width=.9pt,dash pattern=on 3pt off 2pt] %s -- %s;" % (
            F.Q((0, 15 * sy)), F.Q((11 * sx, 15 * sy))))
        F.texte((11 * sx + 0.1, 15 * sy), vert(r"\small $15$ °C"), "west", reel=False)
        for m in range(12):
            if TEMP_PARIS[m] > 15:
                F.add(r"\fill[otGreenDark] %s circle (3pt);" % F.Q((m * sx, TEMP_PARIS[m] * sy)))
    return F.code()


FIGURES["ex3806_enonce"] = ex3806(False)
FIGURES["ex3806_corrige"] = ex3806(True)


def ex3811_enonce():
    F = Fig(1.15)
    barres(F, [str(x) for x in LIVRES[0]], LIVRES[1], 10, 2, "nombre d'élèves", "nombre de livres lus en un mois")
    return F.code()


FIGURES["ex3811_enonce"] = ex3811_enonce()


def ex3818_enonce():
    F = Fig(1.05)
    barres(F, BANQUISE[0], BANQUISE[1], 8, 1, "banquise arctique en septembre (millions de km²)", "année")
    return F.code()


FIGURES["ex3818_enonce"] = ex3818_enonce()


def ex3819_corrige():
    F = Fig(1.0)
    circulaire(F, ANIMAUX, r=1.6, angles=True, fractions=["12 élèves", "6 élèves", "3 élèves", "3 élèves"], leg_x=2.6)
    return F.code()


FIGURES["ex3819_corrige"] = ex3819_corrige()


def ex3816(corrige):
    F = Fig(1.0)
    if not corrige:
        sy = 3.2 / 6
        for y in range(94, 101, 1):
            F.add(r"\draw[otRule,line width=.45pt] %s -- %s;" % (F.Q((0, (y - 94) * sy)), F.Q((3.2, (y - 94) * sy))))
            F.texte((-0.1, (y - 94) * sy), r"\small $%d$" % y, "east", reel=False)
        for i, (c, v) in enumerate(zip(["2023", "2024"], [96, 100])):
            x0 = 0.4 + i * 1.4
            F.add(r"\fill[otNavy!75] %s rectangle %s;" % (F.Q((x0, 0)), F.Q((x0 + 0.8, (v - 94) * sy))))
            F.texte((x0 + 0.4, -0.12), c, "north", "txt", reel=False)
        F.add(r"\draw[otInk,line width=.8pt] %s -- %s -- %s;" % (F.Q((0, 3.45)), F.Q((0, 0)), F.Q((3.2, 0))))
        F.texte((0, 3.6), "ventes (en milliers)", "south", "txt", "otMuted", reel=False)
    else:
        barres(F, ["2023", "2024"], [96, 100], 100, 20, "ventes (en milliers)", None, coul="otGreen!60!otGreenDark",
               valeurs=True, hcm=3.4, w=1.4, larg=0.8)
    return F.code()


FIGURES["ex3816_enonce"] = ex3816(False)
FIGURES["ex3816_corrige"] = ex3816(True)


def ex3820_enonce():
    F = Fig(0.58)
    barres(F, MOIS, PLUIE, 90, 10, "hauteur de pluie (mm)", "mois", larg=0.62)
    return F.code()


FIGURES["ex3820_enonce"] = ex3820_enonce()


def ex3821_corrige():
    F = Fig(1.22)
    barres(F, PAPILLONS[0], PAPILLONS[2], 14, 2, "nombre de papillons comptés en 2025", "espèce",
           coul="otGreen!60!otGreenDark", valeurs=True, dy_titre=1.05)
    return F.code()


FIGURES["ex3821_corrige"] = ex3821_corrige()


# ------------------------------------------------------------------ reprise des schémas (17/11)
def parts_groupes(groupes, titre, note=None):
    """groupes : (nom, part, total, texte) ; barres de même longueur = 100 % du groupe."""
    W = 4.2
    L = [r"\begin{tikzpicture}", r"\node[txt,text=otNavy,anchor=south west] at (0,.35) {%s};" % titre]
    for i, (nom, a, b, t) in enumerate(groupes):
        y = -i * .8
        L.append(r"\node[txt,text=otInk,anchor=east] at (-.15,%s) {%s};" % (f(y - .2), nom))
        L.append(r"\fill[otGreen!45] (0,%s) rectangle (%s,%s);" % (f(y - .4), f(W * a / b), f(y)))
        L.append(r"\draw[otNavy,line width=.8pt] (0,%s) rectangle (%s,%s);" % (f(y - .4), f(W), f(y)))
        L.append(r"\node[text=otGreenDark,anchor=west] at (%s,%s) {$%d$ sur $%d$ : %s};" % (f(W + .15), f(y - .2), a, b, t))
    if note:
        L.append(r"\node[txt,text=otGreenDark,anchor=north west] at (0,%s) {%s};" % (f(-len(groupes) * .8 - .05), note))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


def cours_dechets():
    F = Fig(1.0)
    barres(F, ["papier", "plastique", "verre"], [12, 5, 8], 14, 2, "masse (kg)", "semaine 1", w=1.6, valeurs=True, hcm=3.2)
    return F.code()


def cours_diagramme_tableau():
    w = 1.35
    F = Fig(1.0)
    barres(F, FRUITS[0], FRUITS[1], 45, 5, "nombre d'élèves", None, w=w, valeurs=True, hcm=3.0)
    n = len(FRUITS[0])
    y0 = -.75
    for i, v in enumerate(FRUITS[1] + [sum(FRUITS[1])]):
        F.add(r"\draw[otNavy!60,line width=.6pt] (%s,%s) rectangle (%s,%s);" % (f(i * w), f(y0), f((i + 1) * w), f(y0 - .5)))
        F.add(r"\node[text=otGreenDark] at (%s,%s) {$%d$};" % (f((i + .5) * w), f(y0 - .25), v))
    F.add(r"\node[txt,text=otNavy,anchor=south] at (%s,%s) {total};" % (f((n + .5) * w), f(y0 + .02)))
    F.add(r"\node[txt,text=otGreenDark,anchor=north west] at (0,%s) {chaque hauteur lue s'écrit dans le tableau};" % f(y0 - .6))
    return F.code()


FIGURES["cours_dechets"] = cours_dechets()
FIGURES["cours_proportions"] = parts_groupes([("club A", 12, 24, "la moitié"), ("club B", 15, 20, "les trois quarts")],
                                             "Même longueur pour chaque groupe entier")
FIGURES["cours_diagramme_tableau"] = cours_diagramme_tableau()
FIGURES["ex3815_q3_corrige"] = parts_groupes([("6e A", 12, 24, "la moitié"), ("6e B", 15, 20, "les trois quarts"), ("6e C", 18, 27, "les deux tiers")],
                                             "Part d'inscrits dans chaque classe", r"classement : 6e B, puis 6e C, puis 6e A")


# ------------------------------------------------------------------ reprise des schémas (17/11)
BV = "otGreen!60!otGreenDark"
BO = "otOrange!80"


def surligne(F, vals, ymax, sel, coul=BV, w=1.0, larg=0.56, hcm=4.2, valeurs=True, tcoul="otGreenDark"):
    """Recolore les barres d'indices sel (même géométrie que barres) et écrit leur valeur au-dessus."""
    sy = hcm / ymax
    k = F.k
    for i in sel:
        v = vals[i]
        x0 = (i * w + (w - larg) / 2) * k
        x1 = x0 + larg * k
        F.add(r"\fill[%s,rounded corners=1.2pt] %s rectangle %s;" % (coul, F.Q((x0, 0)), F.Q((x1, v * sy))))
        F.add(r"\fill[%s] %s rectangle %s;" % (coul, F.Q((x0, 0)), F.Q((x1, min(v * sy, 0.05)))))
        if valeurs:
            F.texte(((x0 + x1) / 2, v * sy + 0.08), r"\small \textcolor{%s}{%s}" % (tcoul, num(v)), "south", reel=False)
    F.add(r"\draw[otInk,line width=.8pt] %s -- %s;" % (F.Q((0, 0)), F.Q((len(vals) * w * k, 0))))


def ex3804_q1():
    F = Fig(1.4)
    barres(F, OISEAUX[0], OISEAUX[1], 40, 5, "nombre d'oiseaux observés", "espèce", dy_titre=1.05, w=1.15)
    sy = 4.2 / 40
    x0 = (1.15 - 0.56) / 2 * 1.4
    F.add(r"\draw[otGreenDark,line width=.9pt,dash pattern=on 3pt off 2pt] %s -- %s;" % (F.Q((0, 35 * sy)), F.Q((x0, 35 * sy))))
    surligne(F, OISEAUX[1], 40, [0], w=1.15)
    F.add(r"\draw[otGreenDark,line width=.7pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] %s -- %s;" % (F.Q((-0.75, 30 * sy)), F.Q((-0.75, 35 * sy))))
    F.texte((-0.85, 32.5 * sy), vert(r"\small $5$"), "east", reel=False)
    return F.code()


def ex3807_q1():
    F = Fig(1.0)
    circulaire(F, ARBRES, r=1.6, angles=True,
               fractions=[r"$\dfrac{1}{2}$, $40$ arbres", r"$\dfrac{1}{4}$, $20$ arbres", r"$\dfrac{1}{8}$, $10$ arbres", r"$\dfrac{1}{8}$, $10$ arbres"],
               leg_x=2.6)
    F.add(r"\draw[otGreenDark,line width=1pt,dash pattern=on 3pt off 2pt] %s -- %s;" % (F.Q((0, 2.0)), F.Q((0, -2.0))))
    F.texte((0, -2.1), r"le diamètre partage le disque en deux :\\les platanes occupent la moitié", "north", "txt,align=center", "otGreenDark", reel=False)
    return F.code()


def ex3811_q2():
    F = Fig(1.15)
    barres(F, [str(x) for x in LIVRES[0]], LIVRES[1], 10, 2, "nombre d'élèves", "nombre de livres lus en un mois")
    surligne(F, LIVRES[1], 10, [2, 3, 4, 5])
    surligne(F, LIVRES[1], 10, [0, 1], coul="otNavy!78", tcoul="otInk")
    sy = 4.2 / 10
    k = 1.15
    xa, xb = (2 + 0.22) * k, (5 + 0.78) * k
    F.add(r"\draw[otGreenDark,line width=.7pt,decorate,decoration={brace,amplitude=4pt}] %s -- %s;" % (F.Q((xa, 10 * sy + 0.62)), F.Q((xb, 10 * sy + 0.62))))
    F.texte(((xa + xb) / 2, 10 * sy + 0.84), vert(r"au moins $2$ livres : $9 + 5 + 4 + 2 = 20$ élèves"), "south", "txt", reel=False)
    return F.code()


def ex3818_q3():
    F = Fig(1.05)
    barres(F, BANQUISE[0], BANQUISE[1], 8, 1, "banquise arctique en septembre (millions de km²)", "année")
    surligne(F, BANQUISE[1], 8, [0, 3, 4], coul="otNavy!78", tcoul="otInk")
    surligne(F, BANQUISE[1], 8, [1, 2], coul=BO, tcoul="otOrange!85!black")
    F.texte((2.0 * 1.05, -1.25), r"de $1990$ à $2000$ : $6{,}1 \to 6{,}3$\\la surface augmente de $0{,}2$", "north", "txt,align=center", "otOrange!85!black", reel=False)
    return F.code()


def ex3820_q5():
    F = Fig(0.58)
    barres(F, MOIS, PLUIE, 90, 10, "hauteur de pluie (mm)", "mois", larg=0.62)
    sel = [i for i, v in enumerate(PLUIE) if v >= 50]
    surligne(F, PLUIE, 90, sel, larg=0.62, valeurs=False)
    sy = 4.2 / 90
    F.add(r"\draw[otOrange!85!black,line width=.9pt,dash pattern=on 3pt off 2pt] %s -- %s;" % (F.Q((0, 50 * sy)), F.Q((12 * 0.58 + 0.2, 50 * sy))))
    F.texte((12 * 0.58 + 0.3, 50 * sy), r"\textcolor{otOrange!85!black}{\small $50$ mm}", "west", reel=False)
    F.texte((12 * 0.58 / 2, -1.25), r"en vert : $8$ mois sur $12$\\reçoivent au moins $50$ mm", "north", "txt,align=center", "otGreenDark", reel=False)
    return F.code()


FIGURES["ex3804_q1_corrige"] = ex3804_q1()
FIGURES["ex3807_q1_corrige"] = ex3807_q1()
FIGURES["ex3811_q2_corrige"] = ex3811_q2()
FIGURES["ex3818_q3_corrige"] = ex3818_q3()
FIGURES["ex3820_q5_corrige"] = ex3820_q5()


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
