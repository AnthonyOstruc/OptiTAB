# -*- coding: utf-8 -*-
r"""Figures de la notion 135 (6e : longueurs et périmètres), style des livres.

Compilées par outils/figures_livre.py. Convention : énoncé = données seules (bleu
marine) ; cours = bleu marine ; corrigé = éléments de réponse en vert (otGreenDark),
ce qui ne compte pas (diagonale, portail, raccourci) en orange ou en gris.

- Règles graduées en cm et mm : chaque graduation est placée par calcul ; les
  segments posés sur la règle commencent et finissent exactement aux valeurs
  de l'énoncé (DONNEES, contrôlé par verif_135.py).
- Polygones et plans : construits EN VRAIE GRANDEUR (cm, m ou km) avec les
  longueurs de l'énoncé (intersections de cercles), puis réduits d'un facteur k.
  DONNEES garde les coordonnées réelles : verif_135.py recalcule chaque côté.
- Report au compas sur une demi-droite graduée : même échelle que le polygone.
Outils géométriques (classe Fig) repris de la notion 276 (5e).
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  lab/.style={text=otInk,inner sep=0pt},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,inner sep=1pt},
  grad/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otInk!85,inner sep=0pt},
  unite/.style={font=\otMedium\fontsize{10}{12}\selectfont,inner sep=0pt},
  compas/.style={line width=.7pt},
  rep/.style={otGreenDark,line width=1.6pt,line join=round,line cap=round},
  diag/.style={otMuted,line width=.8pt,dash pattern=on 3.5pt off 2.2pt},
  racc/.style={line width=1pt,dash pattern=on 4pt off 2.5pt},
  accol/.style={line width=.7pt,decorate,decoration={brace,amplitude=4.5pt}},
  fleche/.style={line width=.7pt,-{Stealth[length=1.7mm]}},
}
"""

VERT = "otGreenDark"
NAVY = "otNavy"
INK = "otInk"
ORANGE = "otOrange!85!black"
MUET = "otMuted"

DONNEES = {}
FIGURES = {}
TOLERE = {}   # aucune tolérance : aucun texte n'est posé sur un trait


# ====================================================================== outils
def f(v):
    s = ("%.3f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def nb(v):
    """Nombre décimal en LaTeX : virgule décimale, espace des milliers."""
    s = ("%.3f" % v).rstrip("0").rstrip(".")
    ent, _, dec = s.partition(".")
    if len(ent) > 3:
        ent = ent[:-3] + r"\," + ent[-3:]
    return ent + ("{,}" + dec if dec else "")


def pol(p, L, deg):
    a = math.radians(deg)
    return (p[0] + L * math.cos(a), p[1] + L * math.sin(a))


def direc(p, q):
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))


def dist(p, q):
    return math.hypot(q[0] - p[0], q[1] - p[1])


def lerp(a, b, t):
    return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))


def inter(c1, r1, c2, r2, gauche=True):
    """Intersection des cercles (c1, r1) et (c2, r2) : point à gauche (ou à droite) de c1 → c2."""
    dx, dy = c2[0] - c1[0], c2[1] - c1[1]
    d = math.hypot(dx, dy)
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h = math.sqrt(r1 * r1 - a * a)
    xm, ym = c1[0] + a * dx / d, c1[1] + a * dy / d
    s = 1 if gauche else -1
    return (xm - s * h * dy / d, ym + s * h * dx / d)


def centre(*pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


class Fig:
    """Figure TikZ : coordonnées réelles multipliées par k ; décalages des textes en cm."""

    def __init__(self, k=1.0):
        self.k = k
        self.s = []

    def T(self, p):
        return (p[0] * self.k, p[1] * self.k)

    def P(self, p):
        q = self.T(p)
        return "(%s,%s)" % (f(q[0]), f(q[1]))

    def Q(self, q):
        return "(%s,%s)" % (f(q[0]), f(q[1]))

    def add(self, *l):
        self.s += list(l)

    def code(self):
        return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]"] + self.s + [r"\end{tikzpicture}"])

    def fill(self, pts, coul="otSky"):
        self.add(r"\fill[%s] %s -- cycle;" % (coul, " -- ".join(self.P(p) for p in pts)))

    def poly(self, pts, style="geoTrait", ferme=True):
        self.add(r"\draw[%s] %s%s;" % (style, " -- ".join(self.P(p) for p in pts), " -- cycle" if ferme else ""))

    def seg(self, p, q, style="geoTrait"):
        self.add(r"\draw[%s] %s -- %s;" % (style, self.P(p), self.P(q)))

    def texte(self, p, txt, anchor="center", coul=INK, reel=True, style="lab"):
        q = self.P(p) if reel else self.Q(p)
        self.add(r"\node[%s,text=%s,anchor=%s] at %s {%s};" % (style, coul, anchor, q, txt))

    def nom(self, p, txt, ang, d=0.14, coul=INK):
        q = pol(self.T(p), d, ang)
        self.add(r"\node[lab,text=%s,anchor=%s] at %s {$%s$};" % (coul, f((ang + 180) % 360), self.Q(q), txt))

    def pt(self, p, txt=None, ang=90, coul=NAVY, tc=None, d=0.14, r=1.9):
        self.add(r"\fill[%s] %s circle (%spt);" % (coul, self.P(p), f(r)))
        if txt:
            self.nom(p, txt, ang, d, tc or (INK if coul == NAVY else coul))

    def lcote(self, p, q, txt, loin, d=0.13, coul=INK, t=0.5):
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

    def droit(self, o, p, q, s=0.2, coul=NAVY):
        O_ = self.T(o)
        u = pol(O_, s, direc(o, p))
        v = pol(O_, s, direc(o, q))
        w = (u[0] + v[0] - O_[0], u[1] + v[1] - O_[1])
        self.add(r"\draw[%s,line width=.6pt] %s -- %s -- %s;" % (coul, self.Q(u), self.Q(w), self.Q(v)))

    def tick(self, p, q, n=1, coul=NAVY, t=0.5):
        P_, Q_ = self.T(p), self.T(q)
        dx, dy = Q_[0] - P_[0], Q_[1] - P_[1]
        L = math.hypot(dx, dy)
        ux, uy = dx / L, dy / L
        vx, vy = -uy, ux
        m = (P_[0] + t * dx, P_[1] + t * dy)
        for i in range(n):
            o = (i - (n - 1) / 2) * 0.075
            c = (m[0] + o * ux, m[1] + o * uy)
            self.add(r"\draw[%s,line width=.75pt] %s -- %s;" % (coul, self.Q((c[0] - .11 * vx, c[1] - .11 * vy)),
                                                               self.Q((c[0] + .11 * vx, c[1] + .11 * vy))))


def cm(v):
    return r"$%s$~cm" % nb(v)


def m_(v):
    return r"$%s$~m" % nb(v)


def vert(t):
    return r"\textcolor{otGreenDark}{%s}" % t


# ====================================================================== règle graduée
def regle(L, x0, y0, n, k, numeros=True):
    """Règle graduée de 0 à n cm (k cm de dessin par cm), bord supérieur en y0.

    Graduations : mm (courtes), demi-cm (moyennes), cm (longues, numérotées).
    Renvoie X(valeur en cm) -> abscisse du dessin.
    """
    def X(v):
        return x0 + v * k

    L.append(r"\draw[otNavy!45,fill=otSky!80,line width=.6pt,rounded corners=1.5pt] (%s,%s) rectangle (%s,%s);" % (
        f(x0 - .3), f(y0 - .88), f(X(n) + .78), f(y0)))
    for j in range(0, 10 * n + 1):
        lg = .34 if j % 10 == 0 else (.23 if j % 5 == 0 else .14)
        L.append(r"\draw[otInk!70,line width=.42pt] (%s,%s) -- (%s,%s);" % (f(X(j / 10)), f(y0), f(X(j / 10)), f(y0 - lg)))
    if numeros:
        for i in range(n + 1):
            L.append(r"\node[grad,anchor=north] at (%s,%s) {%d};" % (f(X(i)), f(y0 - .42), i))
    L.append(r"\node[grad,anchor=north] at (%s,%s) {cm};" % (f(X(n) + .44), f(y0 - .42)))
    return X


def segment_sur_regle(L, X, y0, a, b, na, nb_, coul=NAVY):
    """Segment [na nb] posé sur le bord de la règle, de la graduation a à la graduation b."""
    y = y0 + .1
    L.append(r"\draw[%s,line width=1.4pt] (%s,%s) -- (%s,%s);" % (coul, f(X(a)), f(y), f(X(b)), f(y)))
    for v in (a, b):
        L.append(r"\draw[%s,line width=.9pt] (%s,%s) -- (%s,%s);" % (coul, f(X(v)), f(y0 + .01), f(X(v)), f(y + .11)))
    L.append(r"\node[lab,anchor=south] at (%s,%s) {$%s$};" % (f(X(a)), f(y + .17), na))
    L.append(r"\node[lab,anchor=south] at (%s,%s) {$%s$};" % (f(X(b)), f(y + .17), nb_))


REGLE_3377 = [("A", "B", 0, 5), ("C", "D", 1, 7.5), ("E", "F", 2, 4.7)]
REGLE_COURS = ("M", "N", 1, 5.8)
DONNEES["regles"] = {"3377": REGLE_3377, "cours": [REGLE_COURS]}


def fig_3377(corrige):
    L = [r"\begin{tikzpicture}"]
    k = .98
    textes = {
        "A": r"$AB = 5$~cm",
        "C": r"$CD = 7{,}5 - 1 = 6{,}5$~cm",
        "E": r"$EF = 47 - 20 = 27$~mm $= 2{,}7$~cm",
    }
    for i, (na, nb_, a, b) in enumerate(REGLE_3377):
        y0 = -i * (2.25 if corrige else 1.85)
        X = regle(L, 0, y0, 8, k)
        segment_sur_regle(L, X, y0, a, b, na, nb_)
        if corrige:
            L.append(r"\node[lab,anchor=south,text=%s] at (%s,%s) {%s};" % (
                VERT, f((X(a) + X(b)) / 2), f(y0 + .74), textes[na]))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["ex3377_enonce"] = fig_3377(False)
FIGURES["ex3377_corrige"] = fig_3377(True)


def fig_cours_regle():
    L = [r"\begin{tikzpicture}"]
    na, nb_, a, b = REGLE_COURS
    X = regle(L, 0, 0, 7, 1.05)
    segment_sur_regle(L, X, 0, a, b, na, nb_)
    L.append(r"\node[lab,anchor=south,text=%s] at (%s,%s) {$MN = 5{,}8 - 1 = 4{,}8$~cm};" % (
        NAVY, f((X(a) + X(b)) / 2), f(.74)))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["cours_regle"] = fig_cours_regle()


# ====================================================================== unités
UNITES = [("km", r"1\,000"), ("hm", "100"), ("dam", "10"), ("m", "1"),
          ("dm", "0{,}1"), ("cm", "0{,}01"), ("mm", "0{,}001")]


def fig_unites(corrige):
    """Les sept unités en colonne : flèches « × 10 » à gauche, valeur en mètres à droite."""
    pas, w, h = .8, 1.15, .56
    cv = VERT if corrige else NAVY
    L = [r"\begin{tikzpicture}"]
    for i, (u, v) in enumerate(UNITES):
        y = -i * pas
        if u == "m":
            L.append(r"\draw[otNavy,fill=otNavy!14,line width=.8pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (
                f(-w / 2), f(y - h / 2), f(w / 2), f(y + h / 2)))
        else:
            L.append(r"\draw[otNavy!55,fill=otSky,line width=.6pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (
                f(-w / 2), f(y - h / 2), f(w / 2), f(y + h / 2)))
        L.append(r"\node[unite,text=otNavy] at (0,%s) {%s};" % (f(y), u))
        txt = r"unité de référence" if u == "m" else r"$1$~%s $= %s$~m" % (u, v)
        L.append(r"\node[lab,anchor=west,text=%s] at (%s,%s) {%s};" % (cv if u != "m" else NAVY, f(w / 2 + .3), f(y), txt))
        if i < len(UNITES) - 1:
            L.append(r"\draw[fleche,otNavy!70] (%s,%s) to[bend right=60] (%s,%s);" % (
                f(-w / 2 - .06), f(y - .1), f(-w / 2 - .06), f(y - pas + .1)))
            L.append(r"\node[petit,anchor=east,text=otNavy] at (%s,%s) {$\times 10$};" % (f(-w / 2 - .42), f(y - pas / 2)))
    L.append(r"\node[petit,anchor=north,text=otMuted,align=center] at (%s,%s) {Vers l'unité voisine plus petite,\\le nombre est multiplié par $10$.};" % (
        f(.75), f(-(len(UNITES) - 1) * pas - h / 2 - .2)))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["cours_unites"] = fig_unites(False)
FIGURES["ex3378_corrige"] = fig_unites(True)


# ====================================================================== cours : quadrilatère KLMN
def fig_cours_klmn():
    K, Lp = (0.0, 0.0), (3.0, 0.0)
    M = pol(Lp, 2.5, 75)
    N = inter(K, 3.5, M, 4, True)
    DONNEES["cours_klmn"] = {"K": K, "L": Lp, "M": M, "N": N}
    F = Fig(1.15)
    g = centre(K, Lp, M, N)
    F.fill([K, Lp, M, N])
    F.seg(K, M, "diag")
    F.poly([K, Lp, M, N], "geoTrait,line width=1.3pt")
    F.lcote(K, Lp, cm(3), g)
    F.lcote(Lp, M, cm(2.5), g)
    F.lcote(M, N, cm(4), g)
    F.lcote(N, K, r"$35$~mm", g)
    for nm, p in (("K", K), ("L", Lp), ("M", M), ("N", N)):
        F.pt(p, nm, direc(g, p), d=.16)
    bas = min(F.T(p)[1] for p in (K, Lp, M, N))
    F.texte(((F.T(K)[0] + F.T(M)[0]) / 2 + .3, bas - .62), r"$P = 3 + 2{,}5 + 4 + 3{,}5 = 13$~cm", "north", NAVY, reel=False)
    return F.code()


FIGURES["cours_klmn"] = fig_cours_klmn()


# ====================================================================== report au compas
def demi_droite(L, x0, y0, n, k, coul_num=INK):
    """Demi-droite graduée d'origine (x0, y0) : graduations tous les 0,5 cm, numéros tous les cm."""
    def X(v):
        return x0 + v * k
    L.append(r"\draw[otNavy,line width=.9pt,-{Stealth[length=2.2mm]}] (%s,%s) -- (%s,%s);" % (f(x0), f(y0), f(X(n) + .7), f(y0)))
    for j in range(0, 2 * n + 1):
        lg = .13 if j % 2 == 0 else .08
        L.append(r"\draw[otInk!70,line width=.45pt] (%s,%s) -- (%s,%s);" % (f(X(j / 2)), f(y0 - lg), f(X(j / 2)), f(y0 + lg)))
    for i in range(n + 1):
        L.append(r"\node[grad,anchor=north,text=%s] at (%s,%s) {%d};" % (coul_num, f(X(i)), f(y0 - .2), i))
    L.append(r"\node[grad,anchor=north] at (%s,%s) {cm};" % (f(X(n) + .62), f(y0 - .2)))
    return X


def arc_compas(L, X, y0, centre_v, r, coul):
    """Petit arc de compas de centre (centre_v ; 0) et de rayon r (cm réels), coupant la demi-droite."""
    k = X(1) - X(0)
    R = r * k
    # arc de 0,1 cm sous la demi-droite (il ne touche pas les numéros, à 0,2 cm dessous)
    # à 0,45 cm au-dessus
    a1 = -math.degrees(math.asin(.1 / R))
    a2 = math.degrees(math.asin(.45 / R))
    L.append(r"\draw[compas,%s] (%s,%s) arc (%s:%s:%s);" % (
        coul, f(X(centre_v) + R * math.cos(math.radians(a1))), f(y0 + R * math.sin(math.radians(a1))), f(a1), f(a2), f(R)))


def accolade(L, x1, x2, y, txt, coul, dessous=False):
    if dessous:
        L.append(r"\draw[accol,%s] (%s,%s) -- (%s,%s);" % (coul, f(x2), f(y), f(x1), f(y)))
        L.append(r"\node[lab,anchor=north,text=%s] at (%s,%s) {%s};" % (coul, f((x1 + x2) / 2), f(y - .2), txt))
    else:
        L.append(r"\draw[accol,%s] (%s,%s) -- (%s,%s);" % (coul, f(x1), f(y), f(x2), f(y)))
        L.append(r"\node[lab,anchor=south,text=%s] at (%s,%s) {%s};" % (coul, f((x1 + x2) / 2), f(y + .2), txt))


def fig_cours_compas():
    k = .75
    R, S = (0.0, 0.0), (2.0, 0.0)
    T = inter(R, 3.5, S, 3, True)
    DONNEES["cours_rst"] = {"R": R, "S": S, "T": T}
    F = Fig(k)
    dec = (.5, 2.15)   # position du triangle (cm de dessin)
    Rt, St, Tt = [(p[0] + dec[0] / k, p[1] + dec[1] / k) for p in (R, S, T)]
    g = centre(Rt, St, Tt)
    F.fill([Rt, St, Tt])
    F.poly([Rt, St, Tt])
    F.lcote(Rt, St, cm(2), g)
    F.lcote(St, Tt, cm(3), g)
    F.lcote(Tt, Rt, r"$3{,}5$~cm", g)
    for nm, p in (("R", Rt), ("S", St), ("T", Tt)):
        F.pt(p, nm, direc(g, p), d=.15)
    L = F.s
    X = demi_droite(L, 0, 0, 9, k)
    pts = [("O", 0), ("U", 2), ("V", 5), ("W", 8.5)]
    DONNEES["cours_compas_points"] = pts
    for (n1, a), (n2, b) in zip(pts, pts[1:]):
        arc_compas(L, X, 0, a, b - a, NAVY)
    for nm, v in pts:
        L.append(r"\fill[otNavy] (%s,0) circle (1.9pt);" % f(X(v)))
        L.append(r"\node[lab,anchor=south] at (%s,.36) {$%s$};" % (f(X(v) + (.16 if nm != "O" else -.05)), nm))
    for (n1, a), (n2, b), t in zip(pts, pts[1:], ("$RS$", "$ST$", "$TR$")):
        accolade(L, X(a) + .05, X(b) - .05, .9, t, NAVY)
    accolade(L, X(0), X(8.5), -.62, r"$OW = 8{,}5$~cm : le périmètre de $RST$", NAVY, dessous=True)
    return F.code()


FIGURES["cours_compas"] = fig_cours_compas()


# ====================================================================== 3380 : pentagone et fourmi
def fig_3380(corrige):
    A, B = (0.0, 0.0), (5.0, 0.0)
    C = inter(A, 6, B, 3.5, True)
    E = pol(A, 4.5, 100)
    D = inter(C, 4, E, 3, False)
    DONNEES["ex3380"] = {"A": A, "B": B, "C": C, "D": D, "E": E}
    F = Fig(.82)
    g = centre(A, B, C, D, E)
    F.fill([A, B, C, D, E], "otGreen!10" if corrige else "otSky")
    F.seg(A, C, "diag,otOrange!90!black" if corrige else "diag")
    F.poly([A, B, C, D, E], "rep" if corrige else "geoTrait")
    for p, q, v in ((A, B, 5), (B, C, 3.5), (C, D, 4), (D, E, 3), (E, A, 4.5)):
        F.lcote(p, q, cm(v), g)
    # longueur de la diagonale : au-dessus de [AC], du côté de B
    F.lcote(A, C, (r"\textcolor{otOrange!85!black}{$6$~cm}" if corrige else cm(6)), D, d=.12, t=.6)
    for nm, p in (("A", A), ("B", B), ("C", C), ("D", D), ("E", E)):
        F.pt(p, nm, direc(g, p), coul=(VERT if corrige else NAVY), tc=INK, d=.16)
    if corrige:
        bas = -.62
        F.texte((F.T(B)[0] / 2 + .2, bas), vert(r"$P = 5 + 3{,}5 + 4 + 3 + 4{,}5 = 20$~cm"), "north", VERT, reel=False)
        F.texte((F.T(B)[0] / 2 + .2, bas - .5), r"\textcolor{otOrange!85!black}{la diagonale $[AC]$ ne compte pas}", "north", INK, reel=False)
    return F.code()


FIGURES["ex3380_enonce"] = fig_3380(False)
FIGURES["ex3380_corrige"] = fig_3380(True)


# ====================================================================== 3384 : sauts sur une droite graduée
SAUTS = [("Sami", 308), ("Malo", 335), ("Noé", 339), ("Inès", 342), ("Jade", 345)]
DONNEES["ex3384"] = SAUTS


def fig_3384():
    """Sauts rangés du plus court au plus long : barres proportionnelles (0 à 345 cm)."""
    k = .018      # cm de dessin pour 1 cm de saut (345 cm -> 6,2 cm)
    x0, pas, ep = 1.15, .62, .36
    L = [r"\begin{tikzpicture}"]
    places = {"Jade": r"$1^{\text{re}}$", "Inès": r"$2^{\text{e}}$", "Noé": r"$3^{\text{e}}$"}
    n = len(SAUTS)
    for i, (nm, v) in enumerate(SAUTS):
        y = (n - 1 - i) * pas
        L.append(r"\node[lab,anchor=east] at (%s,%s) {%s};" % (f(x0 - .15), f(y), nm))
        coul = "otGreen!55" if nm in places else "otGreen!25"
        L.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (coul, f(x0), f(y - ep / 2), f(x0 + v * k), f(y + ep / 2)))
        L.append(r"\node[lab,anchor=west,text=otGreenDark] at (%s,%s) {$%d$~cm};" % (f(x0 + v * k + .12), f(y), v))
        if nm in places:
            L.append(r"\node[lab,anchor=west,text=otGreenDark] at (%s,%s) {%s};" % (f(x0 + 345 * k + 1.25), f(y), places[nm]))
    L.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(x0), f(-pas / 2 - .05), f(x0), f((n - 1) * pas + pas / 2 + .05)))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["ex3384_corrige"] = fig_3384()


# ====================================================================== 3385 : polygones
def fig_3385_ab(corrige):
    """Triangle isocèle ABC (AB = AC = 5,5 ; BC = 4) et hexagone régulier de côté 2,5."""
    k = .5
    B, C = (0.0, 0.0), (4.0, 0.0)
    A = (2.0, math.sqrt(5.5 ** 2 - 4))
    dx = 7.6
    H = [pol((dx + 2.5, 2.4), 2.5, 30 + 60 * i) for i in range(6)]
    DONNEES["ex3385_triangle"] = {"A": A, "B": B, "C": C}
    DONNEES["ex3385_hexagone"] = H
    F = Fig(k)
    st = "rep" if corrige else "geoTrait"
    fond = "otGreen!10" if corrige else "otSky"
    g = centre(A, B, C)
    F.fill([A, B, C], fond)
    F.poly([A, B, C], st)
    F.tick(A, B, 1)
    F.tick(A, C, 1)
    F.lcote(A, B, cm(5.5), g, t=.3)
    F.lcote(B, C, cm(4), g)
    if corrige:
        F.lcote(A, C, vert(r"$5{,}5$~cm"), g, t=.3)
    for nm, p in (("A", A), ("B", B), ("C", C)):
        F.pt(p, nm, direc(g, p), coul=(VERT if corrige else NAVY), tc=INK, d=.15)
    gh = centre(*H)
    F.fill(H, fond)
    F.poly(H, st)
    for i in range(6):
        F.tick(H[i], H[(i + 1) % 6], 2)
    F.lcote(H[4], H[5], cm(2.5), gh, t=.25)
    if corrige:
        F.texte((F.T(g)[0], -.55), vert(r"$P = 15$~cm"), "north", VERT, reel=False)
        F.texte((F.T(gh)[0], -.55), vert(r"$P = 6 \times 2{,}5 = 15$~cm"), "north", VERT, reel=False)
    return F.code()


def fig_3385_efgh(corrige):
    E, Fp = (0.0, 0.0), (4.0, 0.0)
    G = pol(Fp, 3.2, 80)
    H = inter(E, 3.8, G, 5, True)
    DONNEES["ex3385_efgh"] = {"E": E, "F": Fp, "G": G, "H": H}
    F = Fig(.75)
    g = centre(E, Fp, G, H)
    F.fill([E, Fp, G, H], "otGreen!10" if corrige else "otSky")
    F.poly([E, Fp, G, H], "rep" if corrige else "geoTrait")
    if corrige:
        F.lcote(E, Fp, cm(4), g)
        F.lcote(Fp, G, r"$32$~mm $=$ " + vert(r"$3{,}2$~cm"), g)
        F.lcote(G, H, r"$0{,}05$~m $=$ " + vert(r"$5$~cm"), g)
        F.lcote(H, E, r"$3{,}8$~cm", g)
    else:
        F.lcote(E, Fp, cm(4), g)
        F.lcote(Fp, G, r"$32$~mm", g)
        F.lcote(G, H, r"$0{,}05$~m", g)
        F.lcote(H, E, r"$3{,}8$~cm", g)
    for nm, p in (("E", E), ("F", Fp), ("G", G), ("H", H)):
        F.pt(p, nm, direc(g, p), coul=(VERT if corrige else NAVY), tc=INK, d=.15)
    if corrige:
        F.texte((F.T((2, 0))[0] + .3, -.62), vert(r"$P = 4 + 3{,}2 + 5 + 3{,}8 = 16$~cm"), "north", VERT, reel=False)
    return F.code()


FIGURES["ex3385_enonce_triangle_hexagone"] = fig_3385_ab(False)
FIGURES["ex3385_enonce_efgh"] = fig_3385_efgh(False)
FIGURES["ex3385_corrige_triangle_hexagone"] = fig_3385_ab(True)
FIGURES["ex3385_corrige_efgh"] = fig_3385_efgh(True)


# ====================================================================== 3387 : report au compas
COTES_3387 = [("AB", 2.5), ("BC", 2), ("CD", 3), ("DA", 1.5)]


def fig_3387(corrige):
    k = .68
    A, B = (0.0, 0.0), (2.5, 0.0)
    C = pol(B, 2, 90)
    D = inter(A, 1.5, C, 3, True)
    DONNEES["ex3387"] = {"A": A, "B": B, "C": C, "D": D}
    F = Fig(k)
    dec = (1.2 / k, (2.35 if corrige else 1.15) / k)
    At, Bt, Ct, Dt = [(p[0] + dec[0], p[1] + dec[1]) for p in (A, B, C, D)]
    g = centre(At, Bt, Ct, Dt)
    F.fill([At, Bt, Ct, Dt])
    F.poly([At, Bt, Ct, Dt])
    for nm, p in (("A", At), ("B", Bt), ("C", Ct), ("D", Dt)):
        F.pt(p, nm, direc(g, p), d=.15)
    L = F.s
    X = demi_droite(L, 0, 0, 10, k)
    pts = [("O", 0), ("P", 2.5), ("Q", 4.5), ("R", 7.5), ("M", 9)]
    DONNEES["ex3387_points"] = pts
    for (n1, a), (n2, b) in zip(pts, pts[1:]):
        arc_compas(L, X, 0, a, b - a, VERT if corrige else NAVY)
    for nm, v in pts:
        L.append(r"\fill[otNavy] (%s,0) circle (1.9pt);" % f(X(v)))
        L.append(r"\node[lab,anchor=south] at (%s,.36) {$%s$};" % (f(X(v) + (.15 if nm != "O" else -.05)), nm))
    if corrige:
        for ((n1, a), (n2, b)), (nom, v) in zip(zip(pts, pts[1:]), COTES_3387):
            accolade(L, X(a) + .05, X(b) - .05, .9, r"\begin{tabular}{@{}c@{}}$%s$\\[-1pt]$%s$~cm\end{tabular}" % (nom, nb(v)), VERT)
        accolade(L, X(0), X(9), -.62, r"$OM = 9$~cm : le périmètre de $ABCD$", VERT, dessous=True)
    return F.code()


FIGURES["ex3387_enonce"] = fig_3387(False)
FIGURES["ex3387_corrige"] = fig_3387(True)


# ====================================================================== 3390 : plan du terrain
PORTAIL = (12.0, 15.5)


def fig_3390(corrige):
    A, B, C, E = (0.0, 0.0), (32.0, 0.0), (32.0, 18.5), (0.0, 14.5)
    D = inter(C, 12, E, 25, False)
    DONNEES["ex3390"] = {"A": A, "B": B, "C": C, "D": D, "E": E, "portail": PORTAIL}
    F = Fig(.21)
    g = centre(A, B, C, D, E)
    P1, P2 = (PORTAIL[0], 0.0), (PORTAIL[1], 0.0)
    F.fill([A, B, C, D, E], "otGreen!10" if corrige else "otSky")
    st = "rep" if corrige else "geoTrait"
    F.add(r"\draw[%s] %s -- %s -- %s -- %s -- %s -- %s;" % (st, F.P(P2), F.P(B), F.P(C), F.P(D), F.P(E), F.P(A)))
    F.add(r"\draw[%s] %s -- %s;" % (st, F.P(A), F.P(P1)))
    # portail : deux battants ouverts vers l'intérieur
    for (p, ang) in ((P1, 60), (P2, 120)):
        q = pol(F.T(p), .38, ang)
        F.add(r"\draw[otOrange!85!black,line width=1pt] %s -- %s;" % (F.Q(F.T(p)), F.Q(q)))
    F.droit(A, B, E, .3)
    F.droit(B, C, A, .3)
    F.lcote(B, C, r"$18{,}5$~m", g)
    if corrige:
        F.lcote(C, D, r"$120$~dm $=$ " + vert(r"$12$~m"), g)
        F.lcote(D, E, r"$2{,}5$~dam $=$ " + vert(r"$25$~m"), g)
    else:
        F.lcote(C, D, r"$120$~dm", g)
        F.lcote(D, E, r"$2{,}5$~dam", g)
    F.lcote(E, A, r"$14{,}5$~m", g)
    F.lcote(P2, B, r"$AB = 32$~m", g, d=.16, t=.5)
    F.texte(((F.T(P1)[0] + F.T(P2)[0]) / 2, .62), r"\textcolor{otOrange!85!black}{portail}", "south", INK, reel=False)
    F.texte(((F.T(P1)[0] + F.T(P2)[0]) / 2, -.16), r"\textcolor{otOrange!85!black}{$3{,}5$~m}", "north", INK, reel=False)
    for nm, p in (("A", A), ("B", B), ("C", C), ("D", D), ("E", E)):
        F.pt(p, nm, direc(g, p), coul=(VERT if corrige else NAVY), tc=INK, d=.16)
    if corrige:
        F.texte((F.T(g)[0], F.T(g)[1] + .25), vert(r"$P = 102$~m"), "south", VERT, reel=False)
        F.texte((F.T(g)[0], F.T(g)[1] - .05), vert(r"grillage : $98{,}5$~m"), "north", VERT, reel=False)
    return F.code()


FIGURES["ex3390_enonce"] = fig_3390(False)
FIGURES["ex3390_corrige"] = fig_3390(True)


# ====================================================================== 3391 : circuit de randonnée
ETAPES_3391 = [("V", "M", 2.4), ("M", "L", 1.8), ("L", "C", 3.15), ("C", "F", .95), ("F", "V", 1.7)]


def fig_3391(corrige):
    V, M = (0.0, 0.0), (2.4, 0.0)
    Fm = pol(V, 1.7, 100)
    L_ = inter(M, 1.8, Fm, 2.6, False)
    C = inter(L_, 3.15, Fm, .95, False)
    P = {"V": V, "M": M, "L": L_, "C": C, "F": Fm}
    DONNEES["ex3391"] = P
    F = Fig(2.15)
    g = centre(V, M, L_, Fm)
    F.fill([V, M, L_, C, Fm], "otGreen!8" if corrige else "otSky!70")
    F.seg(L_, Fm, "racc,%s" % ("otOrange!85!black" if corrige else "otNavy!70"))
    F.poly([V, M, L_, C, Fm], "rep" if corrige else "geoTrait")
    if corrige:
        txt = {"VM": r"$2\,400$~m", "ML": r"$1\,800$~m", "LC": r"$3\,150$~m", "CF": r"$950$~m", "FV": r"$1\,700$~m"}
        coul = VERT
    else:
        txt = {"VM": r"$2{,}4$~km", "ML": r"$1\,800$~m", "LC": r"$3{,}15$~km", "CF": r"$950$~m", "FV": r"$1{,}7$~km"}
        coul = INK
    gc = centre(V, M, L_, C, Fm)
    F.lcote(V, M, txt["VM"], gc, coul=coul)
    F.lcote(M, L_, txt["ML"], gc, coul=coul)
    F.lcote(L_, C, txt["LC"], Fm, coul=coul)
    F.lcote(C, Fm, txt["CF"], L_, coul=coul, d=.12)
    F.lcote(Fm, V, txt["FV"], M, coul=coul)
    r = r"\textcolor{otOrange!85!black}{raccourci : $2\,600$~m}" if corrige else r"raccourci : $2{,}6$~km"
    F.lcote(L_, Fm, r, V, coul=INK, d=.24, t=.55)  # écartée du pointillé (ne touche plus le trait)
    noms = {"V": ("V", "village", 225), "M": ("M", "moulin", 315), "L": ("L", "lac", 0),
            "C": ("C", "col", 135), "F": ("F", "ferme", 200)}
    for cle, (n, mot, ang) in noms.items():
        p = P[cle]
        F.add(r"\fill[%s] %s circle (2.3pt);" % (VERT if corrige else NAVY, F.P(p)))
        q = pol(F.T(p), .27 if cle == "F" else .17, ang)  # « F (ferme) » décollé du point F
        F.add(r"\node[lab,anchor=%s,align=center] at %s {$%s$ (%s)};" % (f((ang + 180) % 360), F.Q(q), n, mot))
    if corrige:
        F.texte((F.T(M)[0] / 2, -.62), vert(r"circuit : $10\,000$~m $= 10$~km"), "north", VERT, reel=False)
    return F.code()


FIGURES["ex3391_enonce"] = fig_3391(False)
FIGURES["ex3391_corrige"] = fig_3391(True)


# ====================================================================== 3396 : parcours de cross
def fig_3396(corrige):
    A, B = (0.0, 0.0), (120.0, 0.0)
    C = pol(B, 95, 65)
    D = pol(C, 80, 130)
    E = pol(D, 110, 190)
    Fh = inter(E, 75, A, 70, False)
    P = {"A": A, "B": B, "C": C, "D": D, "E": E, "F": Fh}
    DONNEES["ex3396"] = P
    F = Fig(.039)
    g = centre(A, B, C, D, E, Fh)
    F.fill([A, B, C, D, E, Fh], "otGreen!10" if corrige else "otSky")
    F.poly([A, B, C, D, E, Fh], "rep" if corrige else "geoTrait")
    if corrige:
        lab = {"AB": vert(r"$120$~m"), "BC": r"$95$~m", "CD": vert(r"$80$~m"),
               "DE": vert(r"$110$~m"), "EF": vert(r"$75$~m"), "FA": vert(r"$FA = 70$~m")}
    else:
        lab = {"AB": r"$1{,}2$~hm", "BC": r"$95$~m", "CD": r"$8$~dam", "DE": r"$0{,}11$~km", "EF": r"$750$~dm", "FA": "?"}
    for (a, b) in (("A", "B"), ("B", "C"), ("C", "D"), ("D", "E"), ("E", "F"), ("F", "A")):
        F.lcote(P[a], P[b], lab[a + b], g)
    for nm, p in P.items():
        F.pt(p, nm, direc(g, p), coul=(VERT if corrige else NAVY), tc=INK, d=.16)
    F.texte((F.T(A)[0] + .1, F.T(A)[1] + .22), r"\textcolor{otMuted}{départ}", "south west", INK, reel=False)
    if corrige:
        R = lerp(D, E, .5)
        DONNEES["ex3396"]["ravito"] = R
        F.add(r"\fill[otOrange!85!black] %s circle (2.6pt);" % F.P(R))
        F.texte((F.T(R)[0], F.T(R)[1] - .16), r"\textcolor{otOrange!85!black}{ravitaillement}", "north", INK, reel=False)
        F.texte((F.T(g)[0], F.T(g)[1] - .7), vert(r"un tour : $550$~m"), "north", VERT, reel=False)
    return F.code()


FIGURES["ex3396_enonce"] = fig_3396(False)
FIGURES["ex3396_corrige"] = fig_3396(True)


# ------------------------------------------------------------------ reprise des schémas (17/11)
def chaine_unites(marque=None, note=None, coul_note=NAVY):
    L = [r"\begin{tikzpicture}"]
    unites = ["km", "hm", "dam", "m", "dm", "cm", "mm"]
    w = 1.15
    for k, u in enumerate(unites):
        x = k * w
        c = VERT if u == marque else NAVY
        fond = "otGreen!15" if u == marque else "otSky"
        L.append(r"\node[draw=%s,fill=%s,rounded corners=2pt,minimum width=.8cm,minimum height=.55cm,text=%s,unite] (u%d) at (%s,0) {%s};" % (c, fond, c, k, f(x), u))
        if k:
            L.append(r"\draw[fleche,otNavy] ([yshift=3pt]u%d.north east) to[out=40,in=140] ([yshift=3pt]u%d.north west);" % (k - 1, k))
            L.append(r"\node[petit,text=otNavy,anchor=south] at (%s,.62) {$\times 10$};" % f((k - .5) * w))
            L.append(r"\draw[fleche,otOrange!85!black] ([yshift=-3pt]u%d.south west) to[out=-140,in=-40] ([yshift=-3pt]u%d.south east);" % (k, k - 1))
            L.append(r"\node[petit,text=otOrange!85!black,anchor=north] at (%s,-.62) {$\div 10$};" % f((k - .5) * w))
    L.append(r"\node[petit,text=otNavy,anchor=west] at (%s,1.15) {vers une unité plus petite : on multiplie};" % f(-.4))
    L.append(r"\node[petit,text=otOrange!85!black,anchor=west] at (%s,-1.15) {vers une unité plus grande : on divise};" % f(-.4))
    if note:
        L.append(r"\node[anchor=north,text=%s] at (%s,-1.55) {%s};" % (coul_note, f(3 * w), note))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


def enclos():
    P = [(0, 0), (4.0, 0), (4.6, 2.6), (.6, 3.0)]
    L = [r"\begin{tikzpicture}", r"\draw[otNavy,line width=1.1pt,fill=otSky] (0,0) -- (4,0) -- (4.6,2.6) -- (.6,3) -- cycle;"]
    L.append(r"\node[anchor=north,text=otNavy] at (2,-.12) {$12$~m};")
    L.append(r"\node[anchor=west,text=otNavy] at (4.42,1.25) {$15$~m};")
    L.append(r"\node[anchor=south,text=otNavy] at (2.6,2.88) {$9{,}5$~m};")
    L.append(r"\draw[rep] (.6,3) -- (0,0);")
    L.append(r"\node[anchor=east,text=otGreenDark] at (.18,1.5) {$?$};")
    L.append(r"\node[anchor=north,text=otGreenDark,align=center] at (2.3,-.75) {périmètre $50$~m : $12 + 15 + 9{,}5 = 36{,}5$\\côté manquant : $50 - 36{,}5 = 13{,}5$~m};")
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["cours_conversions"] = chaine_unites(note=r"$1$~m $= 10$~dm $= 100$~cm $= 1\,000$~mm")
FIGURES["cours_enclos"] = enclos()
FIGURES["ex3381_q3_corrige"] = chaine_unites("cm", r"$6$~cm $= 60$~mm ; $47$~mm $= 4{,}7$~cm ; $3{,}2$~dm $= 32$~cm", VERT)


# ================================================================== transition texte → images (30/11)
# Les figures ajoutées le 30/11 sont dans figures_transition.py (même dossier), exécuté ici avec les mêmes
# fonctions et les mêmes données : rien n'est placé à vue.
from pathlib import Path as _Chemin
exec(compile(_Chemin(__file__).with_name("figures_transition.py").read_text(encoding="utf-8"),
             "figures_transition.py", "exec"))
