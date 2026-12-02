# -*- coding: utf-8 -*-
r"""Figures de la notion 147 (6e : Données et enquêtes), style des livres.

Diagrammes sobres : une seule série par diagramme (pas de légende), barres fines à bout
arrondi posées sur l'axe, grille horizontale discrète, textes en encre (jamais de la
couleur des barres). Énoncés en bleu marine, corrigés en vert. Les données viennent des
listes DONNEES, recomptées par verif_147.py.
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






# ====================================================================== OUTILS 147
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


# ====================================================================== DONNÉES (cours et exercices)
TRANSPORT = (["à pied", "vélo", "bus", "voiture", "autre"], [9, 4, 8, 6, 1])
TEMPERATURES = ([8, 9, 10, 11, 12, 13], [9, 11, 13, 15, 16, 16])
REPONSES68 = "F N B F D F N T F B N D F B N F D N F B T D F N B"
SPORTS68 = ["F", "B", "N", "D", "T"]
HARICOT = ([2, 4, 6, 8, 10, 12], [1.2, 3.5, 6.8, 10.6, 12.6, 14.0])
TRAJETS = [5, 12, 8, 25, 15, 10, 7, 30, 18, 12, 9, 22, 14, 6, 11, 35, 16, 20, 13, 8, 27, 10, 19, 15]
DECHETS = {"S1": [6.2, 4.8, 5.5, 3.9], "S2": [5.8, 5.1, 6.4, 4.2]}
JOURS = ["lundi", "mardi", "jeudi", "vendredi"]
DONNEES.update(TRANSPORT=TRANSPORT, TEMPERATURES=TEMPERATURES, REPONSES68=REPONSES68, HARICOT=HARICOT,
               TRAJETS=TRAJETS, DECHETS=DECHETS)


# ====================================================================== COURS
def cours_etapes():
    k = 1.0
    F = Fig(k)
    etapes = ["poser une question précise", "choisir qui interroger (la population)", "recueillir les données",
              "organiser les données dans un tableau", "présenter les résultats et conclure"]
    w, h, g = 7.6, 0.72, 0.42
    for i, t in enumerate(etapes):
        y = -i * (h + g)
        F.add(r"\draw[otNavy,line width=.9pt,fill=otSky,rounded corners=3pt] %s rectangle %s;" % (
            F.Q((0, y)), F.Q((w, y + h))))
        F.add(r"\node[txt,text=otOrange!90!black,anchor=west] at %s {\textbf{%d}};" % (F.Q((0.22, y + h / 2)), i + 1))
        F.add(r"\node[txt,text=otInk,anchor=west] at %s {%s};" % (F.Q((0.62, y + h / 2)), t))
        if i < len(etapes) - 1:
            F.add(r"\draw[otOrange!90!black,line width=1.1pt,->,>=stealth] %s -- %s;" % (
                F.Q((w / 2, y - 0.04)), F.Q((w / 2, y - g + 0.04))))
    return F.code()


FIGURES["cours_etapes"] = cours_etapes()


def cours_barres():
    k = 1.25
    F = Fig(k)
    barres(F, TRANSPORT[0], TRANSPORT[1], 10, 2, "effectif (nombre d'élèves)", "moyen de transport", valeurs=True)
    return F.code()


FIGURES["cours_barres"] = cours_barres()


def cours_points():
    k = 1.0
    F = Fig(k)
    xs = [x - 8 for x in TEMPERATURES[0]]
    nuage(F, xs, TEMPERATURES[1], 5, 1, 20, 4, "heure du relevé", "température (°C)", etiq_x=["8 h", "9 h", "10 h", "11 h", "12 h", "13 h"])
    return F.code()


FIGURES["cours_points"] = cours_points()


# ====================================================================== EXERCICES
def ex3568_corrige():
    k = 1.5
    F = Fig(k)
    rep = REPONSES68.split()
    eff = [rep.count(s) for s in SPORTS68]
    barres(F, ["football", "basket", "natation", "danse", "tennis"], eff, 10, 2, "effectif", "sport préféré",
           valeurs=True, coul="otGreen!60!otGreenDark")
    DONNEES["ex3568"] = dict(zip(SPORTS68, eff))
    return F.code()


FIGURES["ex3568_corrige"] = ex3568_corrige()


def ex3575_corrige():
    k = 1.0
    F = Fig(k)
    nuage(F, HARICOT[0], HARICOT[1], 12, 2, 16, 2, "jour de la mesure", "hauteur (cm)", wcm=7.2, hcm=4.4)
    return F.code()


FIGURES["ex3575_corrige"] = ex3575_corrige()


def ex3577_corrige():
    k = 1.6
    F = Fig(k)
    cl = [sum(1 for t in TRAJETS if t < 10), sum(1 for t in TRAJETS if 10 <= t < 20), sum(1 for t in TRAJETS if t >= 20)]
    barres(F, [r"moins de\\10 min", r"de 10\\à 19 min", r"20 min\\ou plus"], cl, 14, 2, "effectif", "durée du trajet",
           valeurs=True, coul="otGreen!60!otGreenDark", w=1.0, larg=0.5, dy_titre=1.05)
    DONNEES["ex3577"] = cl
    return F.code()


FIGURES["ex3577_corrige"] = ex3577_corrige()


def ex3579_corrige():
    k = 1.3
    F = Fig(k)
    tot = [round(a + b, 1) for a, b in zip(DECHETS["S1"], DECHETS["S2"])]
    barres(F, JOURS, tot, 14, 2, "masse de déchets sur deux semaines (kg)", "jour de la semaine", valeurs=True,
           coul="otGreen!60!otGreenDark")
    DONNEES["ex3579"] = tot
    return F.code()


FIGURES["ex3579_corrige"] = ex3579_corrige()


# ------------------------------------------------------------------ reprise des schémas (17/11)
def tz(lignes):
    return "\n".join([r"\begin{tikzpicture}"] + lignes + [r"\end{tikzpicture}"])


def population(grand, petit, note, coul_note="otOrange!85!black"):
    L = [r"\draw[otNavy,line width=1pt,fill=otSky,rounded corners=4pt] (0,0) rectangle (7.2,3.4);",
         r"\node[txt,text=otNavy,anchor=north west] at (.2,3.25) {%s};" % grand]
    for i in range(40):
        x, y = .5 + (i % 10) * .62, .45 + (i // 10) * .55
        if not (i % 10 >= 5 and i // 10 <= 2):
            L.append(r"\fill[otNavy!45] (%s,%s) circle (.09);" % (f(x), f(y)))
    L.append(r"\draw[otOrange!85!black,line width=1pt,fill=otOrange!15] (5.75,.68) ellipse (1.0 and .55);")
    for i in range(6):
        L.append(r"\fill[otOrange!85!black] (%s,%s) circle (.08);" % (f(5.3 + (i % 3) * .45), f(.5 + (i // 3) * .38)))
    L.append(r"\node[txt,text=otOrange!85!black,anchor=south] at (5.45,1.28) {%s};" % petit)
    L.append(r"\node[txt,text=%s,anchor=north,align=center] at (3.6,-.15) {%s};" % (coul_note, note))
    return tz(L)


def feuille_releve():
    w = [1.4, 3.1, 2.3]
    tetes = ["Heure", "Température (°C)", "Remarques"]
    lignes = [("8 h", "9", ""), ("9 h", "11", ""), ("10 h", "13", "nuageux"), ("…", "…", "…")]
    L = []
    xs = [0, w[0], w[0] + w[1], sum(w)]
    L.append(r"\fill[otSky] (0,0) rectangle (%s,.6);" % f(sum(w)))
    for j, t in enumerate(tetes):
        L.append(r"\node[txt,text=otNavy] at (%s,.3) {%s};" % (f((xs[j] + xs[j + 1]) / 2), t))
    for i, row in enumerate(lignes):
        y = -(i + 1) * .55
        for j, t in enumerate(row):
            L.append(r"\node[text=otInk] at (%s,%s) {%s};" % (f((xs[j] + xs[j + 1]) / 2), f(y + .275), t))
    n = len(lignes)
    for x in xs:
        L.append(r"\draw[otNavy!60,line width=.6pt] (%s,.6) -- (%s,%s);" % (f(x), f(x), f(-n * .55)))
    for i in range(n + 2):
        y = .6 - i * .55 if i else .6
        y = .6 if i == 0 else -(i - 1) * .55
        L.append(r"\draw[otNavy!60,line width=.6pt] (0,%s) -- (%s,%s);" % (f(y), f(sum(w)), f(y)))
    L.append(r"\node[txt,text=otMuted,anchor=north] at (%s,%s) {même thermomètre, à l'ombre, chaque heure};" % (f(sum(w) / 2), f(-n * .55 - .15)))
    return tz(L)


def batons(cats, vals, titre):
    L = [r"\node[txt,text=otNavy,anchor=south west] at (0,.35) {%s};" % titre]
    for i, (c, v) in enumerate(zip(cats, vals)):
        y = -i * .62
        L.append(r"\node[txt,text=otInk,anchor=east] at (1.9,%s) {%s};" % (f(y), c))
        x = 2.2
        for g in range(v // 5 + (1 if v % 5 else 0)):
            n = min(5, v - 5 * g)
            for b in range(min(n, 4)):
                L.append(r"\draw[otNavy,line width=1pt] (%s,%s) -- (%s,%s);" % (f(x + b * .16), f(y - .22), f(x + b * .16), f(y + .22)))
            if n == 5:
                L.append(r"\draw[otOrange!85!black,line width=1pt] (%s,%s) -- (%s,%s);" % (f(x - .08), f(y - .2), f(x + .56), f(y + .2)))
            x += .9
        L.append(r"\node[text=otGreenDark,anchor=west] at (4.9,%s) {$%d$};" % (f(y), v))
    L.append(r"\node[txt,text=otGreenDark,anchor=north west] at (0,%s) {total : $%s = %d$};" % (f(-len(cats) * .62 + .1), " + ".join(str(v) for v in vals), sum(vals)))
    return tz(L)


def entonnoir(etapes):
    """etapes : (titre, liste restante) ; boîtes empilées reliées par des flèches."""
    L = []
    for i, (t, reste) in enumerate(etapes):
        y = -i * 1.15
        c, fond = ("otGreenDark", "otGreen!15") if i == len(etapes) - 1 else ("otNavy", "otSky")
        L.append(r"\node[draw=%s,fill=%s,rounded corners=3pt,minimum width=7.4cm,minimum height=.62cm,text=%s] (e%d) at (0,%s) {%s};" % (c, fond, c, i, f(y), reste))
        if i:
            L.append(r"\draw[otOrange!85!black,line width=.9pt,-{Stealth[length=2mm]}] (e%d.south) -- (e%d.north);" % (i - 1, i))
            L.append(r"\node[txt,text=otOrange!85!black,anchor=west] at (.15,%s) {%s};" % (f(y + .58), t))
    return tz(L)


def double_entree(tetes, lignes, verts=(), ligne_surl=None, col_surl=None, cercle=None, notes=()):
    w0, w = 1.6, 1.9
    n = len(tetes)
    L = []
    if ligne_surl is not None:
        L.append(r"\fill[otOrange!14] (0,%s) rectangle (%s,%s);" % (f(-(ligne_surl + 1) * .6), f(w0 + n * w), f(-ligne_surl * .6)))
    if col_surl is not None:
        L.append(r"\fill[otNavy!9] (%s,.6) rectangle (%s,%s);" % (f(w0 + col_surl * w), f(w0 + (col_surl + 1) * w), f(-len(lignes) * .6)))
    for j, t in enumerate(tetes):
        L.append(r"\node[txt,text=otNavy] at (%s,.3) {%s};" % (f(w0 + (j + .5) * w), t))
    for i, (et, vals) in enumerate(lignes):
        y = -i * .6 - .3
        L.append(r"\node[txt,text=otNavy] at (%s,%s) {%s};" % (f(w0 / 2), f(y), et))
        for j, v in enumerate(vals):
            c = "otGreenDark" if (i, j) in verts else "otInk"
            L.append(r"\node[text=%s] at (%s,%s) {$%s$};" % (c, f(w0 + (j + .5) * w), f(y), v))
    for k in range(n + 2):
        x = 0 if k == 0 else w0 + (k - 1) * w
        L.append(r"\draw[otNavy!55,line width=.6pt] (%s,.6) -- (%s,%s);" % (f(x), f(x), f(-len(lignes) * .6)))
    for i in range(len(lignes) + 2):
        y = .6 if i == 0 else -(i - 1) * .6
        L.append(r"\draw[otNavy!55,line width=.6pt] (0,%s) -- (%s,%s);" % (f(y), f(w0 + n * w), f(y)))
    if cercle:
        i, j = cercle
        L.append(r"\draw[otGreenDark,line width=1.1pt] (%s,%s) circle (.27);" % (f(w0 + (j + .5) * w), f(-i * .6 - .3)))
    for k, (t, c) in enumerate(notes):
        L.append(r"\node[txt,text=%s,anchor=north west] at (0,%s) {%s};" % (c, f(-len(lignes) * .6 - .2 - .5 * k), t))
    return tz(L)


def vocabulaire_enquete():
    L = [r"\node[draw=otNavy,fill=otSky,rounded corners=3pt,text=otNavy,align=center] (p) at (0,0) {population : les $26$ élèves\\de la classe d'Inès};",
         r"\node[draw=otNavy,fill=white,rounded corners=3pt,text=otNavy] (i) at (0,-1.35) {un individu : un élève};"]
    for k, (t, q) in enumerate([("moyen de transport", "qualitatif"), ("durée du trajet", "quantitatif"), ("numéro de casier", "qualitatif")]):
        x = (k - 1) * 3.0
        L.append(r"\node[draw=otGreenDark,fill=otGreen!12,rounded corners=3pt,text=otGreenDark,align=center,font=\small] (c%d) at (%s,-2.9) {%s\\(%s)};" % (k, f(x), t, q))
        L.append(r"\draw[otMuted,line width=.7pt,-{Stealth[length=1.8mm]}] (i.south) -- (c%d.north);" % k)
    L.append(r"\draw[otMuted,line width=.7pt,-{Stealth[length=1.8mm]}] (p.south) -- (i.north);")
    L.append(r"\node[txt,text=otGreenDark,anchor=north] at (0,-3.6) {trois caractères étudiés pour chaque individu};")
    return tz(L)


def cours_pointures():
    F = Fig(1.0)
    barres(F, ["36", "37", "38", "39", "40", "41"], [2, 1, 3, 2, 1, 1], 4, 1, "effectif", "pointure", w=.9, valeurs=True,
           coul="otGreen!60!otGreenDark", hcm=3.2)
    return F.code()


FIGURES["cours_population"] = population("tout le collège : $480$ élèves", "club de football : $30$",
                                          r"interroger seulement le club de football :\\groupe non représentatif")
FIGURES["cours_releve"] = feuille_releve()
FIGURES["cours_batons"] = batons(TRANSPORT[0], TRANSPORT[1], "Compter avec des bâtons (paquets de 5)")
FIGURES["cours_filtre"] = entonnoir([("", "musée, parc animalier, forêt, planétarium, lac"), ("prix au plus 10 €", "musée, forêt, lac"),
                                     ("trajet de moins de 60 min", "musée, forêt, lac"), ("en plein air", "forêt, lac")])
FIGURES["ex3566_q1_corrige"] = vocabulaire_enquete()
FIGURES["ex3570_q1_corrige"] = double_entree(["Sport", "Musique", "Aucune", "Total"],
                                             [("6e", ["34", "12", "14", "60"]), ("5e", ["28", "15", "17", "60"]), ("Total", ["62", "27", "31", "120"])],
                                             verts=[(1, 1)], ligne_surl=1, col_surl=1, cercle=(1, 1),
                                             notes=[(r"ligne 5e et colonne Musique : $15$ élèves", "otGreenDark")])
FIGURES["ex3573_q3_corrige"] = entonnoir([("", "A, B, C, D, E, F, G, H"), ("prix au plus 400 €", "A, C, D, E, F, G"),
                                          ("masse de moins de 14 kg", "A, D, F, G"), ("roues de 26 pouces", "A, G")])
FIGURES["ex3582_q4_corrige"] = double_entree(["Demi-pens.", "Externe", "Total"],
                                             [("Garçons", ["14", "8", "22"]), ("Filles", ["17", "5", "22"]), ("Total", ["31", "13", "44"])],
                                             verts=[(0, 1), (1, 0), (1, 2), (2, 1)],
                                             notes=[(r"lignes : $14 + 8 = 22$ ; $17 + 5 = 22$ ; colonnes : $31 + 13 = 44$", "otGreenDark")])
FIGURES["ex3583_q3_corrige"] = cours_pointures()
FIGURES["ex3581_q3_corrige"] = population("population visée : les $480$ élèves", "les $30$ interrogés",
                                          r"le groupe interrogé ne ressemble pas\\à la population visée : conclusion abusive")


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
