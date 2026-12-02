# -*- coding: utf-8 -*-
r"""Figures de la notion 146 (6e : Solides et patrons), style des livres.

Compilées par outils/figures_livre.py. Solides en perspective cavalière (fuyantes à 45°,
coefficient 0,5), arêtes cachées en pointillés : la visibilité des faces est calculée
(normales extérieures). Les patrons de cube sont PLIÉS par calcul (plier) : validité des
patrons, faces opposées et sommets qui se rejoignent viennent de ce calcul, contrôlé par
verif_146.py. Outils et classe Fig repris des notions 143 à 145.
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
  cache/.style={otNavy,line width=.8pt,dash pattern=on 3pt off 2pt},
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






# ====================================================================== OUTILS 146
C45 = 0.5 * math.sqrt(2) / 2          # perspective cavalière : fuyantes à 45°, coefficient 0,5
VUE = (C45, C45, -1.0)                 # une face est vue si sa normale extérieure a un produit scalaire > 0 avec VUE


def pr(P, o=(0.0, 0.0)):
    """Projection cavalière d'un point (x, y, z) : x vers la droite, y vers le haut, z en profondeur."""
    return (o[0] + P[0] + C45 * P[2], o[1] + P[1] + C45 * P[2])


def _sub(a, b):
    return [a[i] - b[i] for i in range(3)]


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def _dot(a, b):
    return sum(a[i] * b[i] for i in range(3))


def polyedre(F, V, faces, o=(0.0, 0.0), remplir="otSky", coul_face=None):
    """Dessine un polyèdre convexe en perspective cavalière : arêtes cachées en pointillés."""
    g = [sum(v[i] for v in V) / len(V) for i in range(3)]
    vues = []
    for fc in faces:
        n = _cross(_sub(V[fc[1]], V[fc[0]]), _sub(V[fc[2]], V[fc[0]]))
        cf = [sum(V[j][i] for j in fc) / len(fc) for i in range(3)]
        if _dot(n, _sub(cf, g)) < 0:
            n = [-x for x in n]
        vues.append(_dot(n, VUE) > 1e-9)
    if remplir:
        for fc, vu in zip(faces, vues):
            if vu:
                c = (coul_face or {}).get(tuple(fc), remplir)
                F.fill([pr(V[j], o) for j in fc], c)
    aretes = {}
    for k_, fc in enumerate(faces):
        for i in range(len(fc)):
            e = tuple(sorted((fc[i], fc[(i + 1) % len(fc)])))
            aretes.setdefault(e, []).append(k_)
    for e, fs in aretes.items():
        if not any(vues[f_] for f_ in fs):
            F.seg(pr(V[e[0]], o), pr(V[e[1]], o), "cache")
    for e, fs in aretes.items():
        if any(vues[f_] for f_ in fs):
            F.seg(pr(V[e[0]], o), pr(V[e[1]], o), "geoTrait,line width=1.05pt")
    return vues, aretes


def pave(a, b, c):
    V = [(0, 0, 0), (a, 0, 0), (a, b, 0), (0, b, 0), (0, 0, c), (a, 0, c), (a, b, c), (0, b, c)]
    faces = [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [3, 2, 6, 7], [1, 2, 6, 5], [0, 3, 7, 4]]
    return V, faces


def prisme_tri(a, h, c):
    V = [(0, 0, 0), (a, 0, 0), (a / 2, h, 0), (0, 0, c), (a, 0, c), (a / 2, h, c)]
    faces = [[0, 1, 2], [3, 4, 5], [0, 1, 4, 3], [1, 2, 5, 4], [2, 0, 3, 5]]
    return V, faces


def pyramide_carree(a, h):
    V = [(0, 0, 0), (a, 0, 0), (a, 0, a), (0, 0, a), (a / 2, h, a / 2)]
    faces = [[0, 1, 2, 3], [0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]]
    return V, faces


def cylindre(F, c, r, h, ry=0.32):
    x, y = c
    F.add(r"\fill[otSky] %s -- %s arc (180:360:%s and %s) -- %s -- cycle;" % (
        F.P((x - r, y + h)), F.P((x - r, y)), f(r * F.k), f(ry * F.k), F.P((x + r, y + h))))
    F.add(r"\draw[geoTrait,line width=1.05pt] %s arc (0:-180:%s and %s);" % (F.P((x + r, y)), f(r * F.k), f(ry * F.k)))
    F.add(r"\draw[cache] %s arc (0:180:%s and %s);" % (F.P((x + r, y)), f(r * F.k), f(ry * F.k)))
    F.add(r"\draw[geoTrait,line width=1.05pt,fill=otSky!60] %s ellipse (%s and %s);" % (F.P((x, y + h)), f(r * F.k), f(ry * F.k)))
    F.seg((x - r, y), (x - r, y + h), "geoTrait,line width=1.05pt")
    F.seg((x + r, y), (x + r, y + h), "geoTrait,line width=1.05pt")


def cone(F, c, r, h, ry=0.32):
    x, y = c
    F.add(r"\fill[otSky] %s -- %s arc (180:360:%s and %s) -- cycle;" % (
        F.P((x, y + h)), F.P((x - r, y)), f(r * F.k), f(ry * F.k)))
    F.add(r"\draw[geoTrait,line width=1.05pt] %s arc (180:360:%s and %s);" % (F.P((x - r, y)), f(r * F.k), f(ry * F.k)))
    F.add(r"\draw[cache] %s arc (0:180:%s and %s);" % (F.P((x + r, y)), f(r * F.k), f(ry * F.k)))
    F.seg((x - r, y), (x, y + h), "geoTrait,line width=1.05pt")
    F.seg((x + r, y), (x, y + h), "geoTrait,line width=1.05pt")


def boule(F, c, r, ry=0.36):
    x, y = c
    F.add(r"\draw[geoTrait,line width=1.05pt,fill=otSky] %s circle (%s);" % (F.P(c), f(r * F.k)))
    F.add(r"\draw[otNavy,line width=.8pt] %s arc (180:360:%s and %s);" % (F.P((x - r, y)), f(r * F.k), f(ry * F.k)))
    F.add(r"\draw[cache] %s arc (0:180:%s and %s);" % (F.P((x + r, y)), f(r * F.k), f(ry * F.k)))


def rect(F, x, y, w, h, remplir="otSky", style="geoTrait,line width=1pt"):
    P = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    if remplir:
        F.fill(P, remplir)
    F.poly(P, style)


def patron_cases(F, cases, o=(0.0, 0.0), u=1.0, remplir="otSky", couleurs=None, textes=None):
    for i, (a, b) in enumerate(cases):
        c = (couleurs or {}).get((a, b), remplir)
        rect(F, o[0] + a * u, o[1] + b * u, u, u, c)
        if textes and (a, b) in textes:
            F.texte((o[0] + (a + .5) * u, o[1] + (b + .5) * u), textes[(a, b)], "center")


# ---------------------------------------------------------------- pliage d'un patron de cube (contrôle)
def _rot(u, ang):
    n = math.sqrt(_dot(u, u))
    x, y, z = (u[0] / n, u[1] / n, u[2] / n)
    c, s = math.cos(ang), math.sin(ang)
    C = 1 - c
    return [[c + x * x * C, x * y * C - z * s, x * z * C + y * s],
            [y * x * C + z * s, c + y * y * C, y * z * C - x * s],
            [z * x * C - y * s, z * y * C + x * s, c + z * z * C]]


def _mv(M, v):
    return [sum(M[i][j] * v[j] for j in range(3)) for i in range(3)]


def _mm(A, B):
    return [[sum(A[i][k_] * B[k_][j] for k_ in range(3)) for j in range(3)] for i in range(3)]


def plier(cases):
    """Plie un patron de cases unité ; renvoie, pour chaque case, une fonction plan -> espace."""
    cases = [tuple(c) for c in cases]
    I = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    cartes = {cases[0]: (I, [0.0, 0.0, 0.0])}
    file = [cases[0]]

    def app(M, p):
        R, t = M
        v = _mv(R, [p[0], p[1], 0.0])
        return [v[i] + t[i] for i in range(3)]

    while file:
        c = file.pop(0)
        R, t = cartes[c]
        n = _mv(R, [0, 0, 1])
        for d, (e1, e2) in {(1, 0): ((1, 0), (1, 1)), (-1, 0): ((0, 0), (0, 1)),
                            (0, 1): ((0, 1), (1, 1)), (0, -1): ((0, 0), (1, 0))}.items():
            nb = (c[0] + d[0], c[1] + d[1])
            if nb not in cases or nb in cartes:
                continue
            A = app((R, t), (c[0] + e1[0], c[1] + e1[1]))
            B = app((R, t), (c[0] + e2[0], c[1] + e2[1]))
            centre = app((R, t), (nb[0] + .5, nb[1] + .5))
            for ang in (math.pi / 2, -math.pi / 2):
                Rot = _rot(_sub(B, A), ang)
                cc = [x + y for x, y in zip(_mv(Rot, _sub(centre, A)), A)]
                if _dot(n, _sub(cc, A)) > 1e-9:
                    break
            R2 = _mm(Rot, R)
            t2 = [x + y for x, y in zip(_mv(Rot, _sub(t, A)), A)]
            cartes[nb] = (R2, t2)
            file.append(nb)
    return {c: (lambda p, M=M: [round(x, 6) + 0.0 for x in app(M, p)]) for c, M in cartes.items()}


def centres_plies(cases):
    m = plier(cases)
    return {c: tuple(round(v, 6) for v in m[c]((c[0] + .5, c[1] + .5))) for c in m}


def est_patron_cube(cases):
    cen = centres_plies(cases)
    return len(cases) == 6 and len(cen) == 6 and len(set(cen.values())) == 6


def opposees(cases):
    """Faces opposées du cube obtenu : centres symétriques par rapport au centre du cube."""
    cen = centres_plies(cases)
    g = [sum(v[i] for v in cen.values()) / 6 for i in range(3)]
    res = {}
    for a in cases:
        for b in cases:
            if a != b and all(abs(cen[a][i] + cen[b][i] - 2 * g[i]) < 1e-6 for i in range(3)):
                res[a] = b
    return res


# ====================================================================== COURS
def cours_solides():
    k = 0.42
    F = Fig(k)
    noms = []
    V, fa = pave(2.4, 2.4, 2.4)
    polyedre(F, V, fa, (0, 0))
    noms.append((1.2 + 0.4, "cube"))
    V, fa = pave(3.6, 2.0, 2.0)
    polyedre(F, V, fa, (5.0, 0))
    noms.append((5.0 + 1.8 + 0.35, "pavé droit"))
    V, fa = prisme_tri(2.8, 2.4, 2.4)
    polyedre(F, V, fa, (10.6, 0))
    noms.append((10.6 + 1.4 + 0.4, "prisme droit"))
    V, fa = pyramide_carree(2.8, 3.0)
    polyedre(F, V, fa, (15.6, 0))
    noms.append((15.6 + 1.4 + 0.5, "pyramide"))
    for x, t in noms:
        legende(F, (x * k, -0.25), t, "otInk")
    cylindre(F, (2.6, -6.6), 1.3, 2.8)
    cone(F, (9.0, -6.6), 1.4, 3.0)
    boule(F, (15.4, -5.3), 1.5)
    for x, t in ((2.6, "cylindre"), (9.0, "cône"), (15.4, "boule")):
        legende(F, (x * k, -7.15 * k - 0.15), t, "otInk")
    return F.code()


FIGURES["cours_solides"] = cours_solides()


def cours_vocabulaire():
    k = 0.62
    F = Fig(k)
    V, fa = pave(4.0, 2.4, 2.4)
    polyedre(F, V, fa, (0, 0), coul_face={(0, 1, 2, 3): "otOrange!25"})
    S = pr(V[6])
    A1, A2 = pr(V[3]), pr(V[2])
    F.seg(A1, A2, "otGreenDark,line width=2.2pt")
    F.add(r"\fill[otRed!85!black] %s circle (2.6pt);" % F.P(S))
    # étiquettes reliées par un trait fin
    F.seg((2.0, 1.2), (-1.2, 0.6), "otMuted,line width=.5pt")
    F.texte((-1.25 * k, 0.6 * k), r"\textcolor{otOrange!90!black}{une face}", "east", "txt", reel=False)
    F.seg(lerp(A1, A2, 0.3), (0.6, 3.6), "otMuted,line width=.5pt")
    F.texte((0.6 * k, 3.65 * k), vert("une arête"), "south", "txt", reel=False)
    F.seg(S, (S[0] + 0.9, S[1] + 0.5), "otMuted,line width=.5pt")
    F.texte(((S[0] + 0.95) * k, (S[1] + 0.5) * k), r"\textcolor{otRed!85!black}{un sommet}", "west", "txt", reel=False)
    Hc = lerp(pr(V[4]), pr(V[5]), 0.6)
    F.seg(Hc, (Hc[0] + 1.6, Hc[1] - 1.2), "otMuted,line width=.5pt")
    F.texte(((Hc[0] + 1.65) * k, (Hc[1] - 1.2) * k), "arête cachée (en pointillés)", "west", "txt", "otMuted", reel=False)
    return F.code()


FIGURES["cours_vocabulaire"] = cours_vocabulaire()


CROIX = [(1, 0), (1, 1), (1, 2), (1, 3), (0, 2), (2, 2)]


def cours_patron_cube():
    k = 0.62
    F = Fig(k)
    patron_cases(F, CROIX, textes={c: str(i + 1) for i, c in enumerate([(1, 3), (0, 2), (1, 2), (2, 2), (1, 1), (1, 0)])})
    V, fa = pave(2.0, 2.0, 2.0)
    polyedre(F, V, fa, (6.0, 1.0))
    F.add(r"\draw[otOrange!90!black,line width=1pt,->,>=stealth] %s .. controls %s .. %s;" % (
        F.P((3.4, 2.2)), F.P((4.3, 3.0)), F.P((5.6, 2.4))))
    legende(F, (1.5 * k, -0.25), "patron : 6 carrés")
    legende(F, (7.7 * k, -0.25), "cube obtenu par pliage")
    return F.code()


FIGURES["cours_patron_cube"] = cours_patron_cube()


NETS_COURS = [
    ([(0, 1), (1, 1), (2, 1), (3, 1), (0, 2), (3, 0)], True),
    ([(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)], True),
    ([(0, 0), (1, 0), (0, 1), (1, 1), (2, 1), (3, 1)], False),
    ([(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (2, 0)], False),
]


def cours_patrons_test():
    k = 0.4
    F = Fig(k)
    for i, (cases, ok_) in enumerate(NETS_COURS):
        ox = i * 5.6
        patron_cases(F, cases, (ox, 0), remplir="otSky" if ok_ else "otRed!10")
        w = max(a for a, b in cases) + 1
        cx = (ox + w / 2) * k
        legende(F, (cx, -0.25), vert("oui") if ok_ else r"\textcolor{otRed!85!black}{non}")
    legende(F, (12.3 * k, -0.75), "non : deux faces se superposent au pliage")
    DONNEES["cours_patrons_test"] = NETS_COURS
    return F.code()


FIGURES["cours_patrons_test"] = cours_patrons_test()


def net_pave(F, L, h, p, o=(0.0, 0.0), remplir="otSky", cotes=True, coul=None):
    """Patron « en croix » d'un pavé : bande latérale (L, p, L, p) de hauteur h, dessus et dessous (L × p) sur la face avant."""
    x0, y0 = o
    xs = [x0, x0 + p, x0 + p + L, x0 + 2 * p + L]
    larg = [p, L, p, L]
    for x, w in zip(xs, larg):
        rect(F, x, y0, w, h, remplir)
    rect(F, x0 + p, y0 + h, L, p, remplir)
    rect(F, x0 + p, y0 - p, L, p, remplir)
    return xs


def cours_patron_pave():
    k = 0.42
    F = Fig(k)
    L, h, p = 5.0, 2.0, 3.0
    net_pave(F, L, h, p, (0, 0))
    F.lcote((p, -p), (p + L, -p), "5 cm", (p, 0))
    F.lcote((0, 0), (0, h), "2 cm", (1, 1))
    F.lcote((p + L, h), (p + L, h + p), "3 cm", (p, h + 1))
    F.lcote((0, h), (p, h), "3 cm", (0, 0))
    V, fa = pave(L, h, p)
    polyedre(F, V, fa, (11.0, 3.0))
    F.texte(((11.0 + 3.0) * k, (3.0 + h + C45 * p) * k + 0.15), "pavé de 5 cm × 3 cm × 2 cm", "south", "txt", "otMuted", reel=False)
    return F.code()


FIGURES["cours_patron_pave"] = cours_patron_pave()


def cours_faces_opposees():
    k = 0.6
    F = Fig(k)
    op = opposees(CROIX)
    coul = {}
    teintes = ["otGreen!35", "otOrange!35", "otNavy!22"]
    vus = []
    for a in CROIX:
        if a in vus:
            continue
        b = op[a]
        t = teintes[len(vus) // 2]
        coul[a] = coul[b] = t
        vus += [a, b]
    patron_cases(F, CROIX, couleurs=coul)
    legende(F, (1.5 * k, -0.25), "même couleur : faces opposées")
    DONNEES["cours_faces_opposees"] = op
    return F.code()


FIGURES["cours_faces_opposees"] = cours_faces_opposees()


# ====================================================================== EXERCICES
# --- 3780 : reconnaître des solides
def ex3780(corrige):
    k = 0.42
    F = Fig(k)
    noms = ["cube", "cylindre", "pyramide", "cône", "prisme droit", "boule"]
    V, fa = pave(2.4, 2.4, 2.4)
    polyedre(F, V, fa, (0, 0))
    cylindre(F, (7.6, 0), 1.2, 2.8)
    V, fa = pyramide_carree(2.6, 3.0)
    polyedre(F, V, fa, (12.4, 0))
    cone(F, (1.6, -6.4), 1.4, 3.0)
    V, fa = prisme_tri(2.6, 2.2, 2.6)
    polyedre(F, V, fa, (6.2, -6.4))
    boule(F, (14.4, -5.0), 1.5)
    xs = [(1.6, 0), (7.6, 0), (14.1, 0), (1.6, -6.4), (7.9, -6.4), (14.4, -6.4)]
    for i, (x, y) in enumerate(xs):
        legende(F, (x * k, y * k - 0.25), "solide %d" % (i + 1), "otInk")
        if corrige:
            legende(F, (x * k, y * k - 0.67), vert(noms[i]))
    return F.code()


FIGURES["ex3780_enonce"] = ex3780(False)
FIGURES["ex3780_corrige"] = ex3780(True)


# --- 3781 : faces, arêtes, sommets
def ex3781_enonce():
    k = 0.5
    F = Fig(k)
    V, fa = pave(3.6, 2.2, 2.2)
    v1, a1 = polyedre(F, V, fa, (0, 0))
    V2, fa2 = prisme_tri(2.8, 2.4, 2.6)
    v2, a2 = polyedre(F, V2, fa2, (6.6, 0))
    V3, fa3 = pyramide_carree(2.8, 3.2)
    v3, a3 = polyedre(F, V3, fa3, (12.0, 0))
    for x, t in ((2.3, "pavé droit"), (8.4, "prisme droit"), (13.9, "pyramide")):
        legende(F, (x * k, -0.25), t, "otInk")
    DONNEES["ex3781"] = {"pave": (len(fa), len(a1), len(V)), "prisme": (len(fa2), len(a2), len(V2)),
                         "pyramide": (len(fa3), len(a3), len(V3))}
    return F.code()


FIGURES["ex3781_enonce"] = ex3781_enonce()


# --- 3786 : patrons du cube ?
NETS86 = [
    [(1, 0), (1, 1), (1, 2), (1, 3), (0, 2), (2, 2)],
    [(0, 1), (1, 1), (2, 1), (3, 1), (0, 2), (3, 0)],
    [(0, 0), (1, 0), (0, 1), (1, 1), (2, 1), (2, 2)],
    [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2)],
    [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (2, 1)],
    [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (3, 1)],
]


def ex3786(corrige):
    k = 0.4
    F = Fig(k)
    pos = [(0, 5.6), (6.6, 5.6), (13.2, 5.6), (0, 0), (6.6, 0), (13.2, 0)]
    res = []
    for i, (cases, o) in enumerate(zip(NETS86, pos)):
        ok_ = est_patron_cube(cases)
        res.append(ok_)
        rem = "otSky" if not corrige else ("otGreen!15" if ok_ else "otRed!10")
        patron_cases(F, cases, o, remplir=rem)
        w = max(a for a, b in cases) + 1
        cx = (o[0] + w / 2) * k
        y0 = o[1] * k - 0.22
        legende(F, (cx, y0), "figure %d" % (i + 1), "otInk")
        if corrige:
            legende(F, (cx, y0 - 0.42), vert("oui") if ok_ else r"\textcolor{otRed!85!black}{non}")
    DONNEES["ex3786"] = res
    return F.code()


FIGURES["ex3786_enonce"] = ex3786(False)
FIGURES["ex3786_corrige"] = ex3786(True)


# --- 3797 : le dé (faces opposées : somme 7)
DE_DONNES = {(1, 2): "1", (0, 2): "2", (1, 3): "3"}


def ex3797(corrige):
    k = 0.75
    F = Fig(k)
    op = opposees(CROIX)
    textes = {c: r"\Large %s" % v for c, v in DE_DONNES.items()}
    coul = {}
    if corrige:
        for c, v in DE_DONNES.items():
            textes[op[c]] = r"\Large\textcolor{otGreenDark}{%d}" % (7 - int(v))
            coul[op[c]] = "otGreen!12"
    patron_cases(F, CROIX, textes=textes, couleurs=coul)
    DONNEES["ex3797"] = {"op": op}
    return F.code()


FIGURES["ex3797_enonce"] = ex3797(False)
FIGURES["ex3797_corrige"] = ex3797(True)


# --- 3788 : construire un patron de pavé 4 cm × 3 cm × 2 cm
def ex3788_corrige():
    k = 0.5
    F = Fig(k)
    L, h, p = 4.0, 3.0, 2.0
    net_pave(F, L, h, p, (0, 0))
    F.lcote((p, -p), (p + L, -p), "4 cm", (p, 0))
    F.lcote((0, 0), (0, h), "3 cm", (1, 1))
    F.lcote((p + L, h), (p + L, h + p), "2 cm", (p, h + 1))
    F.lcote((0, h), (p, h), "2 cm", (0, 0))
    F.lcote((2 * p + L, h), (2 * p + 2 * L, h), "4 cm", (2 * p + L, 0))
    DONNEES["ex3788"] = (L, h, p)
    return F.code()


FIGURES["ex3788_corrige"] = ex3788_corrige()


# --- 3790 : des arêtes incompatibles (pavé 5 × 3 × 2 voulu)
def ex3790(corrige):
    k = 0.36
    F = Fig(k)
    L, h, p = 6.0, 2.0, 4.0
    faux = 3.5
    xs = [0, p, p + L, 2 * p + L]
    for x, w in zip(xs, [p, L, p, L]):
        rect(F, x, 0, w, h)
    rect(F, p, -p, L, p)
    if corrige:
        rect(F, p, h, L, faux, "otRed!10", "otRed!85!black,line width=1pt,dash pattern=on 3pt off 2pt")
        rect(F, p, h, L, p, "otGreen!12", "rep")
        F.lcote((p + L, h), (p + L, h + p), vert("4 cm"), (p, h))
    else:
        rect(F, p, h, L, faux)
        F.lcote((p + L, h), (p + L, h + faux), "3,5 cm", (p, h))
    F.lcote((p, -p), (p + L, -p), "6 cm", (p, 0))
    F.lcote((0, 0), (0, h), "2 cm", (1, 1))
    F.lcote((0, h), (p, h), "4 cm", (0, 0))
    F.lcote((p, -p), (p, 0), "4 cm", (p + 1, 0))
    DONNEES["ex3790"] = {"L": L, "h": h, "p": p, "faux": faux}
    return F.code()


FIGURES["ex3790_enonce"] = ex3790(False)
FIGURES["ex3790_corrige"] = ex3790(True)


# --- 3787 : quels sommets se rejoignent ?
NET87 = [(1, 0), (1, 1), (1, 2), (1, 3), (0, 2), (2, 2)]
LETTRES87 = {"A": (0, 3), "B": (1, 4), "C": (2, 4), "D": (3, 3), "E": (3, 2), "F": (2, 1), "G": (2, 0),
             "H": (1, 0), "K": (1, 1), "L": (0, 2)}


def coins_plies(cases):
    m = plier(cases)
    res = {}
    for c in cases:
        for d in ((0, 0), (1, 0), (0, 1), (1, 1)):
            p = (c[0] + d[0], c[1] + d[1])
            res.setdefault(p, tuple(round(v, 6) for v in m[c](p)))
    return res


def ex3787(corrige):
    k = 0.75
    F = Fig(k)
    coins = coins_plies(NET87)
    groupes = {}
    for n, p in LETTRES87.items():
        groupes.setdefault(coins[p], []).append(n)
    couleurs = ["otRed!85!black", "otGreenDark", "otOrange!90!black", "violet!75!black"]
    patron_cases(F, NET87)
    angs = {"A": 135, "B": 135, "C": 45, "D": 45, "E": 315, "F": 315, "G": 315, "H": 225, "K": 225, "L": 225}
    coul_n = {}
    if corrige:
        i = 0
        for g in groupes.values():
            if len(g) > 1:
                for n in g:
                    coul_n[n] = couleurs[i % len(couleurs)]
                i += 1
    for n, p in LETTRES87.items():
        c = coul_n.get(n, NA)
        F.pt(p, n, angs[n], coul=c, d=0.16)
    DONNEES["ex3787"] = {"coins": {n: coins[p] for n, p in LETTRES87.items()},
                         "groupes": [sorted(g) for g in groupes.values()]}
    return F.code()


FIGURES["ex3787_enonce"] = ex3787(False)
FIGURES["ex3787_corrige"] = ex3787(True)


# --- 3794 : la boîte sans couvercle (carton 18 cm × 14 cm, coins de 4 cm)
def ex3794_enonce():
    k = 0.3
    F = Fig(k)
    W, H, c = 18.0, 14.0, 4.0
    rect(F, 0, 0, W, H, "otSky")
    for (x, y) in ((0, 0), (W - c, 0), (W - c, H - c), (0, H - c)):
        rect(F, x, y, c, c, "otRed!12", "otRed!85!black,line width=.9pt")
    F.seg((c, c), (W - c, c), "cache")
    F.seg((W - c, c), (W - c, H - c), "cache")
    F.seg((W - c, H - c), (c, H - c), "cache")
    F.seg((c, H - c), (c, c), "cache")
    F.lcote((0, 0), (W, 0), "18 cm", (0, 1))
    F.lcote((W, 0), (W, H), "14 cm", (0, 0))
    F.lcote((0, H - c), (0, H), "4 cm", (1, H - 1))
    F.lcote((0, H), (c, H), "4 cm", (0, 0))
    return F.code()


FIGURES["ex3794_enonce"] = ex3794_enonce()


def ex3794_corrige():
    k = 0.32
    F = Fig(k)
    a, b, c = 10.0, 4.0, 6.0
    V, fa = pave(a, b, c)
    fa_sans = [x for x in fa if x != [3, 2, 6, 7]]
    F.fill([pr(V[j]) for j in (3, 2, 6, 7)], "otRule!45")
    vues, aretes = polyedre(F, V, fa_sans, (0, 0))
    for i_, j_ in ((3, 2), (2, 6), (6, 7), (7, 3)):
        F.seg(pr(V[i_]), pr(V[j_]), "geoTrait,line width=1.05pt")
    F.lcote(pr(V[0]), pr(V[1]), "10 cm", pr(V[3]))
    F.lcote(pr(V[0]), pr(V[3]), "4 cm", pr(V[1]))
    F.lcote(pr(V[1]), pr(V[5]), "6 cm", pr(V[0]))
    legende(F, (pr((a / 2, 0, 0))[0] * k, -0.65), vert("boîte ouverte : 10 cm × 6 cm × 4 cm"))
    return F.code()


FIGURES["ex3794_corrige"] = ex3794_corrige()


# --- 3799 : le grand cube peint (3 × 3 × 3)
def ex3799(corrige):
    k = 0.75
    F = Fig(k)
    n = 3
    cat = {3: "otRed!45", 2: "otOrange!45", 1: "otGreen!35"}

    def nb_faces(i, j, l):
        return sum(1 for v in (i, j, l) if v in (0, n - 1))

    # face avant (z = 0), face du dessus (y = n), face de droite (x = n)
    for i in range(n):
        for j in range(n):
            c = cat[nb_faces(i, j, 0)] if corrige else "otSky"
            F.fill([pr(p) for p in ((i, j, 0), (i + 1, j, 0), (i + 1, j + 1, 0), (i, j + 1, 0))], c)
            c = cat[nb_faces(i, n - 1, j)] if corrige else "otSky!100!white"
            F.fill([pr(p) for p in ((i, n, j), (i + 1, n, j), (i + 1, n, j + 1), (i, n, j + 1))], c)
            c = cat[nb_faces(n - 1, i, j)] if corrige else "otSky"
            F.fill([pr(p) for p in ((n, i, j), (n, i + 1, j), (n, i + 1, j + 1), (n, i, j + 1))], c)
    for t in range(n + 1):
        F.seg(pr((t, 0, 0)), pr((t, n, 0)), "otNavy,line width=.7pt")
        F.seg(pr((0, t, 0)), pr((n, t, 0)), "otNavy,line width=.7pt")
        F.seg(pr((t, n, 0)), pr((t, n, n)), "otNavy,line width=.7pt")
        F.seg(pr((0, n, t)), pr((n, n, t)), "otNavy,line width=.7pt")
        F.seg(pr((n, t, 0)), pr((n, t, n)), "otNavy,line width=.7pt")
        F.seg(pr((n, 0, t)), pr((n, n, t)), "otNavy,line width=.7pt")
    for P, Q in (((0, 0, 0), (n, 0, 0)), ((n, 0, 0), (n, n, 0)), ((n, n, 0), (0, n, 0)), ((0, n, 0), (0, 0, 0)),
                 ((0, n, 0), (0, n, n)), ((0, n, n), (n, n, n)), ((n, n, n), (n, n, 0)), ((n, 0, 0), (n, 0, n)),
                 ((n, 0, n), (n, n, n))):
        F.seg(pr(P), pr(Q), "geoTrait,line width=1.2pt")
    if corrige:
        x0 = (n + C45 * n + 0.6) * k
        for i, (t, c) in enumerate(((r"3 faces peintes", cat[3]), ("2 faces peintes", cat[2]), ("1 face peinte", cat[1]))):
            y = (n + C45 * n - 0.4 - i * 0.75) * k
            F.add(r"\fill[%s] %s rectangle %s;" % (c, F.Q((x0, y - 0.15)), F.Q((x0 + 0.3, y + 0.15))))
            F.texte((x0 + 0.42, y), t, "west", "txt", reel=False)
    cubes = [(i, j, l) for i in range(n) for j in range(n) for l in range(n)]
    DONNEES["ex3799"] = {m: sum(1 for c in cubes if nb_faces(*c) == m) for m in range(4)}
    return F.code()


FIGURES["ex3799_enonce"] = ex3799(False)
FIGURES["ex3799_corrige"] = ex3799(True)


# --- 3800 : l'emballage d'une boîte (20 cm × 15 cm × 10 cm)
def ex3800_enonce():
    k = 0.16
    F = Fig(k)
    V, fa = pave(20.0, 10.0, 15.0)
    polyedre(F, V, fa, (0, 0))
    F.lcote(pr(V[0]), pr(V[1]), "20 cm", pr(V[3]))
    F.lcote(pr(V[0]), pr(V[3]), "10 cm", pr(V[1]))
    F.lcote(pr(V[1]), pr(V[5]), "15 cm", pr(V[0]))
    return F.code()


FIGURES["ex3800_enonce"] = ex3800_enonce()


def ex3800_corrige():
    k = 0.11
    F = Fig(k)
    L, h, p = 20.0, 10.0, 15.0
    F.add(r"\draw[otMuted,line width=.8pt,dash pattern=on 4pt off 2pt] %s rectangle %s;" % (F.P((0, -p)), F.P((70, -p + 50))))
    net_pave(F, L, h, p, (0, 0))
    F.lcote((p, -p), (p + L, -p), "20 cm", (p, 0))
    F.lcote((0, 0), (0, h), "10 cm", (1, 1))
    F.lcote((0, h), (p, h), "15 cm", (0, 0))
    F.lcote((p + L, h), (p + L, h + p), "15 cm", (p, h + 1))
    F.texte((35 * k, (-p + 50) * k - 0.12), "feuille de 70 cm sur 50 cm", "north", "txt", "otMuted", reel=False)
    DONNEES["ex3800"] = (L, h, p)
    return F.code()


FIGURES["ex3800_corrige"] = ex3800_corrige()


# ------------------------------------------------------------------ reprise des schémas (17/11)
def cours_autres_patrons():
    F = Fig(0.55)
    # prisme droit à base triangulaire : bande de 3 rectangles + 2 triangles
    a, h = 1.6, 2.4
    for i in range(3):
        rect(F, i * a, 0, a, h)
    hb = a * math.sqrt(3) / 2
    for y0, sg in ((h, 1), (0, -1)):
        tri = [(a, y0), (2 * a, y0), (1.5 * a, y0 + sg * hb)]
        F.fill(tri, "otGreen!15")
        F.poly(tri, "geoTrait,line width=1pt")
    F.texte((1.5 * a * .55, (-hb - .7) * .55), "prisme droit", "north", "lab", "otNavy", reel=False)
    # pyramide à base carrée : carré + 4 triangles
    ox, c = 7.6, 1.8
    sq = [(ox, .3), (ox + c, .3), (ox + c, .3 + c), (ox, .3 + c)]
    F.fill(sq, "otSky")
    F.poly(sq, "geoTrait,line width=1pt")
    hp = 1.5
    for p, q in zip(sq, sq[1:] + sq[:1]):
        m = lerp(p, q, .5)
        g = centre(*sq)
        dd = direc(g, m)
        t = pol(m, hp, dd)
        F.fill([p, q, t], "otGreen!15")
        F.poly([p, q, t], "geoTrait,line width=1pt")
    F.texte(((ox + c / 2) * .55, (-hp - .1) * .55), "pyramide", "north", "lab", "otNavy", reel=False)
    # cylindre : rectangle + deux disques
    ox2, r = 12.6, .6
    L = 2 * math.pi * r
    rect(F, ox2, 0, L, h)
    for yc in (h + r, -r):
        F.add(r"\filldraw[fill=otGreen!15,draw=otNavy,line width=1pt] %s circle (%s);" % (F.P((ox2 + L / 2, yc)), f(r * .55)))
    F.texte(((ox2 + L / 2) * .55, (-2 * r - .5) * .55), "cylindre", "north", "lab", "otNavy", reel=False)
    return F.code()


FIGURES["cours_autres_patrons"] = cours_autres_patrons()


# ------------------------------------------------------------------ reprise des schémas (17/11)
def ex3781_q1():
    k = 0.5
    F = Fig(k)
    solides = [(pave(3.6, 2.2, 2.2), (0, 0), 2.3, "pavé droit"),
               (prisme_tri(2.8, 2.4, 2.6), (6.6, 0), 8.4, "prisme droit"),
               (pyramide_carree(2.8, 3.2), (12.0, 0), 13.9, "pyramide")]
    for (V, fa), o, x, nom in solides:
        vues, ar = polyedre(F, V, fa, o)
        for v in V:
            F.add(r"\fill[otGreenDark] %s circle (2.3pt);" % F.P(pr(v, o)))
        F.texte((x * k, -0.25), r"%s\\$%d$ faces\\$%d$ arêtes\\$%d$ sommets" % (nom, len(fa), len(ar), len(V)),
                "north", "txt,align=center", "otGreenDark", reel=False)
    F.texte((0, -2.35), r"points verts : les sommets ; pointillés : les arêtes cachées", "north west", "txt", "otMuted", reel=False)
    return F.code()


FIGURES["ex3781_q1_corrige"] = ex3781_q1()


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
