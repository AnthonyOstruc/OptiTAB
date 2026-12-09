# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur le produit scalaire (1re) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/produit-scalaire-premiere --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Toutes
les figures sont tracées à partir des données ci-dessous (points, vecteurs,
triangles, cercles) : ../verifier.py relit ces données et les compare à la page.
Les repères sont orthonormés : une même unité U (en cm) sur les deux axes.
"""
from fractions import Fraction as F
from math import acos, atan2, ceil, cos, degrees, floor, hypot, radians, sin, sqrt

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAD = r"\otRegular\fontsize{8.5}{10}\selectfont"
MATH = r"\fontsize{11}{13}\selectfont"
GRAND = r"\fontsize{12}{14}\selectfont"
FLECHE = "-{Stealth[length=2.8mm, width=2.2mm]}"
CIEL = "otSky"
HERBE = "otGreen!22"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_EFG = (5, 4, 60)                     # EF, EG, angle FEG (degrés)
EX1_RECT = (6, 4)                        # AB, AD
EX1_Q3 = ((3, -2), (4, 5))               # u, v
EX1_Q4 = ((1, 2), (-3, -1))              # u, v : angle de 135°
EX2_PTS = {"A": (1, 2), "B": (5, 4), "C": (0, 4)}
EX2_UV = ((F(3, 2), 3), (4, -2))         # u(m ; 3) avec m = 3/2, v(4 ; −2)
EX2_KLM = (5, 3, 120)                    # KL, KM, angle LKM
EX2_TERRAIN = (50, 60, 70)               # PQ, PR, QR en mètres
EX3_PTS = {"A": (-1, 0), "B": (3, 2), "C": (1, 5)}
EX3_N = (1, -2)
EX4_PTS = {"A": (-2, -3), "B": (4, 5), "C": (5, -2)}
EX4_M = (-3, 4)                          # un point quelconque du cercle de diamètre [AB]


def vec(P, Q):
    return (Q[0] - P[0], Q[1] - P[1])


def ps(u, v):
    return u[0] * v[0] + u[1] * v[1]


def projete(A, B, C):
    """Projeté orthogonal (exact) de C sur la droite (AB)."""
    ab, ac = vec(A, B), vec(A, C)
    k = F(ps(ab, ac), ps(ab, ab))
    return (A[0] + k * ab[0], A[1] + k * ab[1])


def cercle(a, b, c):
    """x² + y² + ax + by + c = 0 → (centre, r²)."""
    xc, yc = F(-a, 2), F(-b, 2)
    return (xc, yc), xc * xc + yc * yc - c


def f2(x):
    return f"{float(x):.3f}"


def c2(P):
    return f"({f2(P[0])},{f2(P[1])})"


def unite(d):
    n = hypot(d[0], d[1])
    return (d[0] / n, d[1] / n)


def plus(P, d, k=1.0):
    return (P[0] + k * d[0], P[1] + k * d[1])


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Petits outils de dessin (coordonnées en cm)
# ---------------------------------------------------------------------------
def point(t, P, coul="otNavy", r=2.4):
    t.append(rf"\fill[{coul}] {c2(P)} circle ({r}pt);")


def etiq(t, P, texte, ancre, coul="otInk", police=MATH, fond=True):
    f = ", fill=white" if fond else ""
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{f}] at {c2(P)} {{{texte}}};")


def fleche(t, P, Q, coul, ep=1.4):
    t.append(rf"\draw[{coul}, line width={ep}pt, {FLECHE}] {c2(P)} -- {c2(Q)};")


def trait(t, P, Q, style):
    t.append(rf"\draw[{style}] {c2(P)} -- {c2(Q)};")


def droit(t, V, d1, d2, c=0.24, coul="otInk"):
    """Marque d'angle droit en V entre les directions d1 et d2."""
    u1, u2 = unite(d1), unite(d2)
    A = plus(V, u1, c)
    B = plus(A, u2, c)
    C = plus(V, u2, c)
    t.append(rf"\draw[{coul}, line width=0.75pt] {c2(A)} -- {c2(B)} -- {c2(C)};")


def angle(t, V, d1, d2, r=0.55, coul="otOrange", fond=True):
    """Arc d'angle en V, de la direction d1 à la direction d2 (sens direct, le plus court)."""
    a1 = degrees(atan2(d1[1], d1[0]))
    a2 = degrees(atan2(d2[1], d2[0]))
    while a2 - a1 > 180:
        a2 -= 360
    while a2 - a1 < -180:
        a2 += 360
    S = (V[0] + r * cos(radians(a1)), V[1] + r * sin(radians(a1)))
    if fond:
        t.append(rf"\fill[{coul}!20] {c2(V)} -- {c2(S)} arc[start angle={a1:.2f}, end angle={a2:.2f}, radius={r}] -- cycle;")
    t.append(rf"\draw[{coul}!85!black, line width=0.9pt] {c2(S)} arc[start angle={a1:.2f}, end angle={a2:.2f}, radius={r}];")
    return radians((a1 + a2) / 2)


def au_bout(V, a, r):
    return (V[0] + r * cos(a), V[1] + r * sin(a))


def codage(t, P, Q, n=1, coul="otNavy"):
    """n petits traits au milieu de [PQ] (longueurs égales)."""
    M = ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)
    d = unite(vec(P, Q))
    nrm = (-d[1], d[0])
    for k in range(n):
        o = (k - (n - 1) / 2) * 0.09
        C = plus(M, d, o)
        t.append(rf"\draw[{coul}, line width=0.8pt] {c2(plus(C, nrm, -0.12))} -- {c2(plus(C, nrm, 0.12))};")


def legende(t, x, y, lignes, police=TXT, ancre="north west", ecart=0.55):
    """Lignes de texte (couleur, texte) sous une figure."""
    for k, (coul, texte) in enumerate(lignes):
        t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=0pt] at ({f2(x)},{f2(y - k * ecart)}) {{{texte}}};")


class Rep:
    """Repère orthonormé : unité U cm, fenêtre [x0 ; x1] × [y0 ; y1], origine dessinée en (ox ; oy) cm."""

    def __init__(self, U, x0, x1, y0, y1, ox=0.0, oy=0.0):
        self.U, self.x0, self.x1, self.y0, self.y1 = U, x0, x1, y0, y1
        self.ox, self.oy = ox - x0 * U, oy - y0 * U   # le coin bas-gauche de la fenêtre est en (ox ; oy)

    def c(self, P):
        return (self.ox + float(P[0]) * self.U, self.oy + float(P[1]) * self.U)

    def grille(self, t, tx=(1,), ty=(1,), origine=True):
        U = self.U
        for k in range(ceil(self.x0), floor(self.x1) + 1):
            t.append(rf"\draw[otRule, line width=0.5pt] {c2(self.c((k, self.y0)))} -- {c2(self.c((k, self.y1)))};")
        for k in range(ceil(self.y0), floor(self.y1) + 1):
            t.append(rf"\draw[otRule, line width=0.5pt] {c2(self.c((self.x0, k)))} -- {c2(self.c((self.x1, k)))};")
        t.append(rf"\draw[otMuted, line width=0.8pt, -{{Stealth[length=2mm]}}] {c2(self.c((self.x0, 0)))} -- {c2(self.c((self.x1, 0)))};")
        t.append(rf"\draw[otMuted, line width=0.8pt, -{{Stealth[length=2mm]}}] {c2(self.c((0, self.y0)))} -- {c2(self.c((0, self.y1)))};")
        for k in tx:
            P = self.c((k, 0))
            t.append(rf"\draw[otMuted, line width=0.7pt] ({f2(P[0])},{f2(P[1] - 0.06)}) -- ({f2(P[0])},{f2(P[1] + 0.06)});")
            s = str(k).replace("-", "−")
            t.append(rf"\node[anchor=north, text=otMuted, font={GRAD}, inner sep=1pt, fill=white] at ({f2(P[0])},{f2(P[1] - 0.09)}) {{{s}}};")
        for k in ty:
            P = self.c((0, k))
            t.append(rf"\draw[otMuted, line width=0.7pt] ({f2(P[0] - 0.06)},{f2(P[1])}) -- ({f2(P[0] + 0.06)},{f2(P[1])});")
            s = str(k).replace("-", "−")
            # au-dessus de la ligne du quadrillage : une ligne qui traverse « 2 » se lirait « −2 »
            t.append(rf"\node[anchor=south east, text=otMuted, font={GRAD}, inner sep=1pt, fill=white] at ({f2(P[0] - 0.06)},{f2(P[1] + 0.035)}) {{{s}}};")
        if origine:
            O = self.c((0, 0))
            t.append(rf"\node[anchor=north east, text=otMuted, font={GRAD}, inner sep=1pt, fill=white] at ({f2(O[0] - 0.04)},{f2(O[1] - 0.04)}) {{O}};")

    def droite(self, t, a, b, c, style):
        """Droite ax + by + c = 0, coupée au bord de la fenêtre."""
        pts = []
        if b != 0:
            for x in (self.x0, self.x1):
                y = (-c - a * x) / b
                if self.y0 - 1e-9 <= y <= self.y1 + 1e-9:
                    pts.append((x, y))
        if a != 0:
            for y in (self.y0, self.y1):
                x = (-c - b * y) / a
                if self.x0 - 1e-9 <= x <= self.x1 + 1e-9:
                    pts.append((x, y))
        pts = sorted(set((round(p[0], 6), round(p[1], 6)) for p in pts))
        P, Q = pts[0], pts[-1]
        t.append(rf"\draw[{style}] {c2(self.c(P))} -- {c2(self.c(Q))};")
        return P, Q

    def cercle(self, t, O, r, style):
        t.append(rf"\draw[{style}] {c2(self.c(O))} circle ({f2(float(r) * self.U)});")


# ---------------------------------------------------------------------------
# Exercice 1 : calculer un produit scalaire
# ---------------------------------------------------------------------------
def ex1_enonce():
    ef, eg, a = EX1_EFG
    s = 0.7
    E, Fp = (0.0, 0.0), (ef * s, 0.0)
    G = (eg * s * cos(radians(a)), eg * s * sin(radians(a)))
    t = debut()
    t.append(rf"\fill[{CIEL}] {c2(E)} -- {c2(Fp)} -- {c2(G)} -- cycle;")
    t.append(rf"\draw[otNavy, line width=1.1pt, line join=round] {c2(E)} -- {c2(Fp)} -- {c2(G)} -- cycle;")
    m = angle(t, E, (1, 0), G, r=0.5)
    etiq(t, au_bout(E, m, 0.86), f"${a}°$", "center", police=r"\fontsize{10}{12}\selectfont", fond=False)
    etiq(t, E, "$E$", "north east")
    etiq(t, Fp, "$F$", "north west")
    etiq(t, G, "$G$", "south")
    etiq(t, (Fp[0] / 2, -0.06), f"${ef}$", "north", fond=False)
    mg = (G[0] / 2, G[1] / 2)
    etiq(t, plus(mg, (-0.87, 0.5), 0.12), f"${eg}$", "south east", fond=False)
    # rectangle
    L, l = EX1_RECT
    s2, x0 = 0.48, 4.95
    A, B, C, D = (x0, 0.0), (x0 + L * s2, 0.0), (x0 + L * s2, l * s2), (x0, l * s2)
    t.append(rf"\fill[{CIEL}] {c2(A)} rectangle {c2(C)};")
    t.append(rf"\draw[otNavy, line width=1.1pt, line join=round] {c2(A)} -- {c2(B)} -- {c2(C)} -- {c2(D)} -- cycle;")
    t.append(rf"\draw[otNavy, line width=0.8pt] {c2(A)} -- {c2(C)};")
    droit(t, A, (1, 0), (0, 1), c=0.2)
    etiq(t, A, "$A$", "north east")
    etiq(t, B, "$B$", "north west")
    etiq(t, C, "$C$", "south west")
    etiq(t, D, "$D$", "south east")
    etiq(t, ((A[0] + B[0]) / 2, -0.06), f"${L}$", "north", fond=False)
    etiq(t, (x0 - 0.08, l * s2 / 2), f"${l}$", "east", fond=False)
    return fin(t)


def ex1_projete():
    ef, eg, a = EX1_EFG
    E, Fp = (0.0, 0.0), (float(ef), 0.0)
    G = (eg * cos(radians(a)), eg * sin(radians(a)))
    H = (G[0], 0.0)
    eh = eg * cos(radians(a))
    t = debut()
    t.append(rf"\fill[{CIEL}] {c2(E)} -- {c2(Fp)} -- {c2(G)} -- cycle;")
    trait(t, Fp, G, "otMuted, line width=0.8pt")
    trait(t, G, H, "otOrange!85!black, line width=1pt, dash pattern=on 4pt off 2.5pt")
    droit(t, H, (1, 0), (0, 1), c=0.22)
    t.append(rf"\draw[otOrange, line width=3.2pt, line cap=butt, opacity=0.55] {c2(E)} -- {c2(H)};")
    fleche(t, E, Fp, "otNavy")
    fleche(t, E, G, "otGreenDark")
    m = angle(t, E, (1, 0), G, r=0.55)
    etiq(t, au_bout(E, m, 0.92), f"${a}°$", "center", police=r"\fontsize{10}{12}\selectfont", fond=False)
    etiq(t, E, "$E$", "east")
    etiq(t, Fp, "$F$", "west")
    etiq(t, G, "$G$", "south")
    etiq(t, (H[0] + 0.03, -0.05), "$H$", "north west")
    etiq(t, (3.6, 0.08), r"$\overrightarrow{EF}$", "south", coul="otNavy", fond=False)
    mg = (G[0] / 2, G[1] / 2)
    etiq(t, plus(mg, (-0.87, 0.5), 0.14), r"$\overrightarrow{EG}$", "south east", coul="otGreenDark", fond=False)
    t.append(rf"\draw[otMuted, line width=0.6pt, decorate, decoration={{brace, amplitude=5pt, mirror}}] (0.03,-0.5) -- ({f2(H[0] - 0.03)},-0.5) "
             rf"node[midway, below=7pt, text=otOrange!80!black, font={MATH}] {{$EH = {eg} \times \cos {a}° = {eh:g}$}};")
    legende(t, 2.5, -1.45, [("otInk", rf"$\overrightarrow{{EF}} \cdot \overrightarrow{{EG}} = EF \times EH = {ef} \times {eh:g} = {ef * eh:g}$")],
            police=MATH, ancre="north")
    return fin(t)


def ex1_rectangle():
    L, l = EX1_RECT
    s = 0.55
    t = debut()
    for k, (x0, cote, coul_proj, txt) in enumerate([
            (0.0, "B", "otOrange", rf"$\overrightarrow{{AB}} \cdot \overrightarrow{{AC}} = AB^2 = {L * L}$"),
            (4.7, "D", "otOrange", rf"$\overrightarrow{{AD}} \cdot \overrightarrow{{AC}} = AD^2 = {l * l}$")]):
        A, B, C, D = (x0, 0.0), (x0 + L * s, 0.0), (x0 + L * s, l * s), (x0, l * s)
        t.append(rf"\fill[{CIEL}] {c2(A)} rectangle {c2(C)};")
        t.append(rf"\draw[otMuted, line width=0.8pt] {c2(A)} -- {c2(B)} -- {c2(C)} -- {c2(D)} -- cycle;")
        if cote == "B":
            trait(t, C, B, "otOrange!85!black, line width=1.2pt, dash pattern=on 4pt off 2.5pt")
            droit(t, B, (-1, 0), (0, 1), c=0.2)
            fleche(t, A, B, "otNavy", ep=1.6)
            etiq(t, ((A[0] + B[0]) / 2, -0.04), r"$\overrightarrow{AB}$", "north", coul="otNavy", fond=False)
        else:
            trait(t, C, D, "otOrange!85!black, line width=1.2pt, dash pattern=on 4pt off 2.5pt")
            droit(t, D, (1, 0), (0, -1), c=0.2)
            fleche(t, A, D, "otNavy", ep=1.6)
            etiq(t, (x0 - 0.06, l * s / 2), r"$\overrightarrow{AD}$", "east", coul="otNavy", fond=False)
        fleche(t, A, C, "otGreenDark", ep=1.3)
        etiq(t, A, "$A$", "north east")
        etiq(t, B, "$B$", "north west")
        etiq(t, C, "$C$", "south west")
        etiq(t, D, "$D$", "south east")
        etiq(t, ((A[0] + B[0]) / 2, -0.72), txt, "north", police=MATH, fond=False)
        etiq(t, ((A[0] + B[0]) / 2, -1.28), rf"\otRegular\fontsize{{9}}{{11}}\selectfont projeté de $C$ sur $({'AB' if cote == 'B' else 'AD'})$ : ${cote}$",
             "north", coul="otMuted", police=PETIT, fond=False)
    legende(t, 4.3, -2.05, [("otInk", r"$(AB) \perp (AD)$, donc $\overrightarrow{AB} \cdot \overrightarrow{AD} = 0$")], police=MATH, ancre="north")
    return fin(t)


def ex1_angle():
    u, v = EX1_Q4
    R = Rep(1.0, -3.7, 1.9, -1.7, 2.7)
    t = debut()
    R.grille(t, tx=(-3, -2, 1), ty=(-1, 1, 2))
    O = R.c((0, 0))
    m = angle(t, O, u, v, r=0.5)
    etiq(t, au_bout(O, m, 0.95), "$135°$", "center", police=r"\fontsize{10}{12}\selectfont", coul="otOrange!80!black")
    fleche(t, O, R.c(u), "otNavy", ep=1.6)
    fleche(t, O, R.c(v), "otGreenDark", ep=1.6)
    etiq(t, plus(R.c(u), (0.08, 0.0)), rf"$\vec{{u}}\,({u[0]}\,;{u[1]})$", "west", coul="otNavy")
    etiq(t, plus(R.c(v), (0.0, -0.1)), rf"$\vec{{v}}\,({v[0]}\,;{v[1]})$", "north", coul="otGreenDark")
    p = ps(u, v)
    legende(t, R.c((-0.9, 0))[0], R.c((0, -1.7))[1] - 0.25,
            [("otInk", rf"$\vec{{u}} \cdot \vec{{v}} = {p}$ et $\cos\theta = -\dfrac{{\sqrt{{2}}}}{{2}}$ : $\theta = 135°$")], police=MATH, ancre="north")
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : orthogonalité et Al-Kashi
# ---------------------------------------------------------------------------
def klm(s, x0=0.0):
    kl, km, a = EX2_KLM
    K = (x0, 0.0)
    L = (x0 + kl * s, 0.0)
    M = (x0 + km * s * cos(radians(a)), km * s * sin(radians(a)))
    return K, L, M


def terrain(s, x0=0.0):
    pq, pr, qr = EX2_TERRAIN
    cp = F(pq * pq + pr * pr - qr * qr, 2 * pq * pr)
    a = degrees(acos(float(cp)))
    P = (x0, 0.0)
    Q = (x0 + pq * s, 0.0)
    R = (x0 + pr * s * cos(radians(a)), pr * s * sin(radians(a)))
    return P, Q, R, a, cp


def ex2_enonce():
    kl, km, a = EX2_KLM
    K, L, M = klm(0.62, 0.8)
    t = debut()
    t.append(rf"\fill[{CIEL}] {c2(K)} -- {c2(L)} -- {c2(M)} -- cycle;")
    t.append(rf"\draw[otNavy, line width=1.1pt, line join=round] {c2(K)} -- {c2(L)} -- {c2(M)} -- cycle;")
    m = angle(t, K, (1, 0), vec(K, M), r=0.4)
    etiq(t, au_bout(K, m, 0.78), f"${a}°$", "center", police=r"\fontsize{10}{12}\selectfont", fond=False)
    etiq(t, K, "$K$", "north")
    etiq(t, L, "$L$", "north west")
    etiq(t, M, "$M$", "south east")
    etiq(t, ((K[0] + L[0]) / 2 + 0.3, -0.05), f"${kl}$", "north", fond=False)
    mk = ((K[0] + M[0]) / 2, (K[1] + M[1]) / 2)
    etiq(t, plus(mk, (-0.87, -0.5), 0.1), f"${km}$", "north east", fond=False)
    ml = ((L[0] + M[0]) / 2, (L[1] + M[1]) / 2)
    d = unite(vec(L, M))
    etiq(t, plus(ml, (-d[1], d[0]), -0.16), r"$?$", "south west", coul="otRed", fond=False)
    # terrain
    pq, pr, qr = EX2_TERRAIN
    P, Q, R, aP, _ = terrain(0.058, 5.1)
    t.append(rf"\fill[{HERBE}] {c2(P)} -- {c2(Q)} -- {c2(R)} -- cycle;")
    t.append(rf"\draw[otGreenDark, line width=1.1pt, line join=round] {c2(P)} -- {c2(Q)} -- {c2(R)} -- cycle;")
    m = angle(t, P, (1, 0), vec(P, R), r=0.45)
    etiq(t, au_bout(P, m, 0.8), r"$?$", "center", coul="otRed", fond=False)
    etiq(t, P, "$P$", "north east")
    etiq(t, Q, "$Q$", "north west")
    etiq(t, R, "$R$", "south")
    etiq(t, ((P[0] + Q[0]) / 2, -0.05), f"{pq} m", "north", police=TXT, fond=False)
    mr = ((P[0] + R[0]) / 2, (P[1] + R[1]) / 2)
    etiq(t, plus(mr, (-1, 0), 0.12), f"{pr} m", "east", police=TXT, fond=False)
    mq = ((Q[0] + R[0]) / 2, (Q[1] + R[1]) / 2)
    d = unite(vec(Q, R))
    etiq(t, plus(mq, (-d[1], d[0]), -0.1), f"{qr} m", "west", police=TXT, fond=False)
    return fin(t)


def ex2_repere():
    A, B, C = EX2_PTS["A"], EX2_PTS["B"], EX2_PTS["C"]
    R = Rep(0.78, -1.6, 6.6, -0.8, 5.4)
    t = debut()
    R.grille(t, tx=(1, 2, 3, 4, 5, 6), ty=(1, 2, 3, 5))
    a, b, c = R.c(A), R.c(B), R.c(C)
    t.append(rf"\fill[{CIEL}, opacity=0.85] {c2(a)} -- {c2(b)} -- {c2(c)} -- cycle;")
    trait(t, b, c, "otMuted, line width=0.9pt")
    droit(t, a, vec(A, B), vec(A, C), c=0.26)
    fleche(t, a, b, "otNavy", ep=1.6)
    fleche(t, a, c, "otGreenDark", ep=1.6)
    for P, nom, anc in ((a, "A", "north"), (b, "B", "west"), (c, "C", "south west")):
        point(t, P, "otInk")
    etiq(t, plus(a, (0, -0.08)), rf"$A({A[0]}\,;{A[1]})$", "north")
    etiq(t, plus(b, (0.1, 0)), rf"$B({B[0]}\,;{B[1]})$", "west")
    etiq(t, plus(c, (0.1, 0.1)), rf"$C({C[0]}\,;{C[1]})$", "south west")
    ab, ac = vec(A, B), vec(A, C)
    mab = R.c(((A[0] + B[0]) / 2, (A[1] + B[1]) / 2))
    etiq(t, plus(mab, (0.45, -0.89), 0.14), r"$\overrightarrow{AB}$", "north west", coul="otNavy")
    mac = R.c(((A[0] + C[0]) / 2, (A[1] + C[1]) / 2))
    etiq(t, plus(mac, (0.89, 0.45), 0.16), r"$\overrightarrow{AC}$", "west", coul="otGreenDark")
    legende(t, R.c((2.5, 0))[0], R.c((0, -0.8))[1] - 0.3,
            [("otInk", rf"$\overrightarrow{{AB}}\,({ab[0]}\,;{ab[1]})$ \otRegular\fontsize{{10}}{{12}}\selectfont et $\overrightarrow{{AC}}\,({ac[0]}\,;{ac[1]})$"),
             ("otInk", rf"$\overrightarrow{{AB}} \cdot \overrightarrow{{AC}} = {ab[0]} \times ({ac[0]}) + {ab[1]} \times {ac[1]} = {ps(ab, ac)}$")],
            police=MATH, ancre="north", ecart=0.62)
    return fin(t)


def ex2_orthogonaux():
    u, v = EX2_UV
    R = Rep(0.72, -0.9, 4.8, -2.7, 3.7)
    t = debut()
    R.grille(t, tx=(1, 2, 3, 4), ty=(-2, -1, 1, 2, 3))
    O = R.c((0, 0))
    droit(t, O, u, v, c=0.26, coul="otOrange!85!black")
    fleche(t, O, R.c(u), "otNavy", ep=1.6)
    fleche(t, O, R.c(v), "otGreenDark", ep=1.6)
    etiq(t, plus(R.c(u), (0.08, 0)), r"$\vec{u}\,\left(\dfrac{3}{2}\,;3\right)$", "west", coul="otNavy")
    etiq(t, plus(R.c(v), (0.05, -0.08)), rf"$\vec{{v}}\,({v[0]}\,;{v[1]})$", "north", coul="otGreenDark")
    legende(t, R.c((1.95, 0))[0], R.c((0, -2.7))[1] - 0.3,
            [("otInk", rf"$\dfrac{{3}}{{2}} \times {v[0]} + {u[1]} \times ({v[1]}) = {ps(u, v)}$ : $\vec{{u}} \perp \vec{{v}}$")], police=MATH, ancre="north")
    return fin(t)


def ex2_al_kashi_longueur():
    kl, km, a = EX2_KLM
    K, L, M = klm(0.85, 1.5)
    lm2 = kl * kl + km * km - 2 * kl * km * F(-1, 2)
    t = debut()
    t.append(rf"\fill[{CIEL}] {c2(K)} -- {c2(L)} -- {c2(M)} -- cycle;")
    trait(t, K, (K[0] - 1.5, 0), "otMuted, line width=0.7pt, dash pattern=on 3pt off 2pt")
    t.append(rf"\draw[otNavy, line width=1.1pt, line join=round] {c2(L)} -- {c2(K)} -- {c2(M)};")
    t.append(rf"\draw[otGreenDark, line width=2.2pt] {c2(L)} -- {c2(M)};")
    m = angle(t, K, (1, 0), vec(K, M), r=0.5)
    etiq(t, au_bout(K, m, 0.92), f"${a}°$", "center", police=r"\fontsize{10}{12}\selectfont", fond=False)
    etiq(t, plus(K, (0.1, -0.05)), "$K$", "north")
    etiq(t, L, "$L$", "north west")
    etiq(t, M, "$M$", "south east")
    etiq(t, ((K[0] + L[0]) / 2 + 0.3, -0.05), f"${kl}$", "north", fond=False)
    mk = ((K[0] + M[0]) / 2, (K[1] + M[1]) / 2)
    etiq(t, plus(mk, (-0.87, -0.5), 0.1), f"${km}$", "north east", fond=False)
    ml = ((L[0] + M[0]) / 2, (L[1] + M[1]) / 2)
    d = unite(vec(L, M))
    etiq(t, plus(ml, (-d[1], d[0]), -0.16), rf"$LM = {int(sqrt(lm2))}$", "south west", coul="otGreenDark", police=GRAND, fond=False)
    legende(t, 2.9, -0.85, [("otInk", rf"$LM^2 = {kl}^2 + {km}^2 - 2 \times {kl} \times {km} \times \cos {a}°$"),
                            ("otInk", rf"$\phantom{{LM^2}} = {kl * kl} + {km * km} + {-2 * kl * km * F(-1, 2)} = {lm2}$")],
            police=MATH, ancre="north", ecart=0.62)
    return fin(t)


def ex2_al_kashi_angle():
    pq, pr, qr = EX2_TERRAIN
    P, Q, R, aP, cp = terrain(0.066, 0.0)
    t = debut()
    t.append(rf"\fill[{HERBE}] {c2(P)} -- {c2(Q)} -- {c2(R)} -- cycle;")
    t.append(rf"\draw[otGreenDark, line width=1.1pt, line join=round] {c2(R)} -- {c2(P)} -- {c2(Q)};")
    t.append(rf"\draw[otOrange!85!black, line width=2.2pt] {c2(Q)} -- {c2(R)};")
    m = angle(t, P, (1, 0), vec(P, R), r=0.6, coul="otNavy")
    etiq(t, au_bout(P, m, 1.25), rf"$\approx {aP:.1f}°$".replace(".", "{,}"), "center", coul="otNavy", police=r"\fontsize{10}{12}\selectfont", fond=False)
    etiq(t, P, "$P$", "north east")
    etiq(t, Q, "$Q$", "north west")
    etiq(t, R, "$R$", "south")
    etiq(t, ((P[0] + Q[0]) / 2, -0.05), f"{pq} m", "north", police=TXT, fond=False)
    mr = ((P[0] + R[0]) / 2, (P[1] + R[1]) / 2)
    etiq(t, plus(mr, (-1, 0), 0.12), f"{pr} m", "east", police=TXT, fond=False)
    mq = ((Q[0] + R[0]) / 2, (Q[1] + R[1]) / 2)
    d = unite(vec(Q, R))
    etiq(t, plus(mq, (-d[1], d[0]), -0.12), rf"{qr} m\\[1pt]\otRegular\fontsize{{8.5}}{{10}}\selectfont côté opposé", "west",
         coul="otOrange!80!black", police=TXT, fond=False)
    t[-1] = t[-1].replace("inner sep=1.3pt", "inner sep=1.3pt, align=left")
    legende(t, 2.2, -0.85, [("otInk", rf"$\cos\widehat{{QPR}} = \dfrac{{{pq}^2 + {pr}^2 - {qr}^2}}{{2 \times {pq} \times {pr}}} = \dfrac{{{cp.numerator}}}{{{cp.denominator}}}$")],
            police=MATH, ancre="north")
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : vecteur normal, hauteur, projeté orthogonal
# ---------------------------------------------------------------------------
TX3, TY3 = (1, 2, 3, 4), (3, 4, 5, 6)


def rep3():
    return Rep(0.72, -2.2, 4.7, -1.3, 6.3)


def ex3_base(t, R, triangle=True, noms_complets=False, fond=CIEL):
    A, B, C = EX3_PTS["A"], EX3_PTS["B"], EX3_PTS["C"]
    R.grille(t, tx=TX3, ty=TY3)
    a, b, c = R.c(A), R.c(B), R.c(C)
    if triangle:
        t.append(rf"\fill[{fond}, opacity=0.85] {c2(a)} -- {c2(b)} -- {c2(c)} -- cycle;")
        t.append(rf"\draw[otNavy, line width=1pt, line join=round] {c2(a)} -- {c2(b)} -- {c2(c)} -- cycle;")
    return a, b, c


def ex3_points(t, a, b, c, complets, ancre_b="north west"):
    A, B, C = EX3_PTS["A"], EX3_PTS["B"], EX3_PTS["C"]
    for P in (a, b, c):
        point(t, P, "otInk")
    if complets:
        etiq(t, plus(a, (0, -0.08)), rf"$A({A[0]}\,;{A[1]})$", "north")
        etiq(t, plus(b, (0.1, 0)), rf"$B({B[0]}\,;{B[1]})$", "west")
        etiq(t, plus(c, (0, 0.1)), rf"$C({C[0]}\,;{C[1]})$", "south")
    else:
        etiq(t, plus(a, (0, -0.08)), "$A$", "north")
        etiq(t, plus(b, (0.1, -0.04) if ancre_b == "north west" else (0.1, 0)), "$B$", ancre_b)
        etiq(t, plus(c, (0, 0.1)), "$C$", "south")


def ex3_enonce():
    R = rep3()
    t = debut()
    a, b, c = ex3_base(t, R)
    ex3_points(t, a, b, c, True)
    return fin(t)


def ex3_normal():
    A, B = EX3_PTS["A"], EX3_PTS["B"]
    n = EX3_N
    R = rep3()
    t = debut()
    R.grille(t, tx=TX3, ty=TY3)
    R.droite(t, 1, -2, 1, "otNavy!70, line width=1pt")
    a, b = R.c(A), R.c(B)
    fleche(t, a, b, "otNavy", ep=1.8)
    M0 = (1, 1)
    m0 = R.c(M0)
    droit(t, m0, vec(A, B), n, c=0.24, coul="otOrange!85!black")
    fleche(t, m0, R.c((M0[0] + n[0], M0[1] + n[1])), "otOrange!90!black", ep=1.6)
    for P in (a, b):
        point(t, P, "otInk")
    etiq(t, plus(a, (-0.05, 0.1)), "$A$", "south east")
    etiq(t, plus(b, (0.08, -0.06)), "$B$", "north west")
    ab = vec(A, B)
    etiq(t, plus(R.c((0.1, 0.55)), (0, 0.12)), rf"$\overrightarrow{{AB}}$", "south east", coul="otNavy")
    etiq(t, plus(R.c((M0[0] + n[0], M0[1] + n[1])), (0.08, 0)), rf"$\vec{{n}}\,({n[0]}\,;{n[1]})$", "west", coul="otOrange!80!black")
    legende(t, R.c((1.25, 0))[0], R.c((0, -1.3))[1] - 0.3,
            [("otNavy", rf"$(AB) : x - 2y + 1 = 0$"),
             ("otInk", rf"$\vec{{n}} \cdot \overrightarrow{{AB}} = {n[0]} \times {ab[0]} + ({n[1]}) \times {ab[1]} = {ps(n, ab)}$")],
            police=MATH, ancre="north", ecart=0.62)
    return fin(t)


def ex3_hauteur():
    A, B, C = EX3_PTS["A"], EX3_PTS["B"], EX3_PTS["C"]
    H = projete(A, B, C)
    R = rep3()
    t = debut()
    a, b, c = ex3_base(t, R, fond="otSky!60")
    R.droite(t, 1, -2, 1, "otNavy!70, line width=0.9pt")
    R.droite(t, 2, 1, -7, "otGreenDark, line width=1.3pt")
    h = R.c(H)
    droit(t, h, vec(A, B), vec(H, C), c=0.24)
    fleche(t, a, b, "otNavy", ep=1.8)
    ex3_points(t, a, b, c, False)
    etiq(t, plus(R.c((3.85, -0.7)), (0.05, 0)), "$d$", "west", coul="otGreenDark", police=GRAND)
    etiq(t, R.c((3.95, 2.2)), "$(AB)$", "north west", coul="otNavy")
    legende(t, R.c((1.25, 0))[0], R.c((0, -1.3))[1] - 0.3,
            [("otGreenDark", rf"$d : 2x + y - 7 = 0$"),
             ("otInk", rf"\otRegular\fontsize{{10}}{{12}}\selectfont vecteur normal de $d$ : $\overrightarrow{{AB}}\,(4\,;2)$")],
            police=MATH, ancre="north", ecart=0.62)
    return fin(t)


def ex3_projete():
    A, B, C = EX3_PTS["A"], EX3_PTS["B"], EX3_PTS["C"]
    H = projete(A, B, C)
    R = rep3()
    t = debut()
    a, b, c = ex3_base(t, R, triangle=False)
    R.droite(t, 1, -2, 1, "otNavy, line width=1.1pt")
    R.droite(t, 2, 1, -7, "otGreenDark, line width=1.1pt")
    h = R.c(H)
    trait(t, a, c, "otMuted, line width=0.8pt")
    trait(t, b, c, "otMuted, line width=0.8pt")
    droit(t, h, vec(H, A), vec(H, C), c=0.24)
    ex3_points(t, a, b, c, False)
    point(t, h, "otOrange!90!black", r=2.8)
    etiq(t, plus(h, (-0.04, -0.2)), "$H$", "north", coul="otOrange!80!black")
    etiq(t, plus(R.c((3.85, -0.7)), (0.05, 0)), "$d$", "west", coul="otGreenDark", police=GRAND)
    etiq(t, R.c((3.95, 2.2)), "$(AB)$", "north west", coul="otNavy")
    legende(t, R.c((1.25, 0))[0], R.c((0, -1.3))[1] - 0.3,
            [("otOrange!80!black", r"$H\left(\dfrac{13}{5}\,;\dfrac{9}{5}\right)$ \otRegular\fontsize{10}{12}\selectfont : sur $(AB)$ et sur la hauteur $d$"),
             ("otInk", rf"$\overrightarrow{{AB}} \cdot \overrightarrow{{AH}} = \overrightarrow{{AB}} \cdot \overrightarrow{{AC}} = {ps(vec(A, B), vec(A, C))}$")],
            police=MATH, ancre="north", ecart=0.92)
    return fin(t)


def ex3_aire():
    A, B, C = EX3_PTS["A"], EX3_PTS["B"], EX3_PTS["C"]
    H = projete(A, B, C)
    R = rep3()
    t = debut()
    R.grille(t, tx=TX3, ty=TY3)
    a, b, c, h = R.c(A), R.c(B), R.c(C), R.c(H)
    t.append(rf"\fill[{CIEL}, opacity=0.9] {c2(a)} -- {c2(b)} -- {c2(c)} -- cycle;")
    t.append(rf"\draw[otMuted, line width=0.9pt] {c2(b)} -- {c2(c)} -- {c2(a)};")
    t.append(rf"\draw[otNavy, line width=2.2pt] {c2(a)} -- {c2(b)};")
    trait(t, c, h, "otOrange!85!black, line width=1.5pt, dash pattern=on 4pt off 2.5pt")
    droit(t, h, vec(H, A), vec(H, C), c=0.24)
    ex3_points(t, a, b, c, False, ancre_b="west")
    point(t, h, "otOrange!90!black", r=2.6)
    etiq(t, plus(h, (-0.04, -0.2)), "$H$", "north", coul="otOrange!80!black")
    legende(t, R.c((1.25, 0))[0], R.c((0, -1.3))[1] - 0.3,
            [("otNavy", r"\otRegular\fontsize{10}{12}\selectfont base $AB = 2\sqrt{5}$ ; \textcolor{otOrange!80!black}{hauteur $CH = \dfrac{8\sqrt{5}}{5}$}"),
             ("otInk", r"$\mathcal{A} = \dfrac{AB \times CH}{2} = 8$")],
            police=MATH, ancre="north", ecart=0.78)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : type bac
# ---------------------------------------------------------------------------
def rep5():
    return Rep(0.46, -4.8, 7.8, -5.0, 6.8)


def ex4_points(t, R, complets=False, triangle=True, fond=CIEL):
    A, B, C = EX4_PTS["A"], EX4_PTS["B"], EX4_PTS["C"]
    a, b, c = R.c(A), R.c(B), R.c(C)
    if triangle:
        t.append(rf"\fill[{fond}, opacity=0.85] {c2(a)} -- {c2(b)} -- {c2(c)} -- cycle;")
    return a, b, c


def ex4_noms(t, a, b, c, complets=False):
    A, B, C = EX4_PTS["A"], EX4_PTS["B"], EX4_PTS["C"]
    for P in (a, b, c):
        point(t, P, "otInk")
    if complets:
        etiq(t, plus(a, (0, -0.1)), rf"$A({A[0]}\,;{A[1]})$", "north")
        etiq(t, plus(b, (0.1, 0.06)), rf"$B({B[0]}\,;{B[1]})$", "south west")
        etiq(t, plus(c, (0, -0.1)), rf"$C({C[0]}\,;{C[1]})$", "north")
    else:
        etiq(t, plus(a, (-0.08, -0.06)), "$A$", "north east")
        etiq(t, plus(b, (0.08, 0.06)), "$B$", "south west")
        etiq(t, plus(c, (0.1, -0.06)), "$C$", "north west")


def ex4_enonce():
    R = rep5()
    t = debut()
    R.grille(t, tx=(1,), ty=(1,))
    a, b, c = ex4_points(t, R, triangle=False)
    ex4_noms(t, a, b, c, complets=True)
    return fin(t)


def ex4_rectangle():
    A, B, C = EX4_PTS["A"], EX4_PTS["B"], EX4_PTS["C"]
    R = rep5()
    t = debut()
    R.grille(t, tx=(1,), ty=(1,))
    a, b, c = ex4_points(t, R)
    trait(t, a, b, "otMuted, line width=0.9pt")
    droit(t, c, vec(C, A), vec(C, B), c=0.26)
    fleche(t, c, a, "otNavy", ep=1.6)
    fleche(t, c, b, "otGreenDark", ep=1.6)
    ex4_noms(t, a, b, c)
    ca, cb = vec(C, A), vec(C, B)
    mca = R.c(((A[0] + C[0]) / 2, (A[1] + C[1]) / 2))
    etiq(t, plus(mca, (0, -0.1)), r"$\overrightarrow{CA}$", "north", coul="otNavy")
    mcb = R.c(((B[0] + C[0]) / 2, (B[1] + C[1]) / 2))
    etiq(t, plus(mcb, (0.12, 0)), r"$\overrightarrow{CB}$", "west", coul="otGreenDark")
    legende(t, R.c((1.5, 0))[0], R.c((0, -5.0))[1] - 0.3,
            [("otInk", rf"$\overrightarrow{{CA}}\,({ca[0]}\,;{ca[1]})$ \otRegular\fontsize{{10}}{{12}}\selectfont et $\overrightarrow{{CB}}\,({cb[0]}\,;{cb[1]})$"),
             ("otInk", rf"$\overrightarrow{{CA}} \cdot \overrightarrow{{CB}} = {ca[0] * cb[0]} - {-ca[1] * cb[1]} = {ps(ca, cb)}$")],
            police=MATH, ancre="north", ecart=0.62)
    return fin(t)


def ex4_cercle():
    A, B, C = EX4_PTS["A"], EX4_PTS["B"], EX4_PTS["C"]
    W = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    r = hypot(B[0] - A[0], B[1] - A[1]) / 2
    R = rep5()
    t = debut()
    R.grille(t, tx=(1,), ty=(1,))
    a, b, c = ex4_points(t, R, triangle=False)
    R.cercle(t, W, r, "otNavy, line width=1.3pt")
    trait(t, a, b, "otMuted, line width=0.9pt, dash pattern=on 4pt off 2.5pt")
    m = R.c(EX4_M)
    trait(t, m, a, "otOrange!85!black, line width=1pt")
    trait(t, m, b, "otOrange!85!black, line width=1pt")
    droit(t, m, vec(EX4_M, A), vec(EX4_M, B), c=0.24, coul="otOrange!85!black")
    w = R.c(W)
    point(t, w, "otInk")
    point(t, m, "otOrange!90!black", r=2.8)
    ex4_noms(t, a, b, c)
    etiq(t, plus(w, (0.12, -0.04)), r"$\Omega$", "north west")
    etiq(t, plus(m, (-0.1, 0.08)), "$M$", "south east", coul="otOrange!80!black")
    g = R.c((W[0] + r * cos(radians(115)), W[1] + r * sin(radians(115))))
    etiq(t, plus(g, (-0.04, 0.06)), r"$\Gamma$", "south east", coul="otNavy", police=GRAND)
    legende(t, R.c((1.5, 0))[0], R.c((0, -5.0))[1] - 0.3,
            [("otNavy", r"$\Gamma$ \otRegular\fontsize{10}{12}\selectfont : centre $\Omega(1\,;1)$, rayon $5$, diamètre $[AB]$"),
             ("otInk", r"$\overrightarrow{MA} \cdot \overrightarrow{MB} = 0$ \otRegular\fontsize{10}{12}\selectfont pour tout point $M$ de $\Gamma$")],
            police=MATH, ancre="north", ecart=0.62)
    return fin(t)


def ex4_angle():
    A, B, C = EX4_PTS["A"], EX4_PTS["B"], EX4_PTS["C"]
    R = rep5()
    t = debut()
    R.grille(t, tx=(1,), ty=(1,))
    a, b, c = ex4_points(t, R)
    t.append(rf"\draw[otNavy, line width=1.1pt, line join=round] {c2(a)} -- {c2(b)} -- {c2(c)} -- cycle;")
    droit(t, c, vec(C, A), vec(C, B), c=0.26)
    codage(t, c, a, 2)
    codage(t, c, b, 2)
    m = angle(t, a, vec(A, C), vec(A, B), r=0.62)
    etiq(t, au_bout(a, m, 1.15), "$45°$", "center", coul="otOrange!80!black", police=r"\fontsize{10}{12}\selectfont", fond=False)
    m2 = angle(t, b, vec(B, A), vec(B, C), r=0.5)
    etiq(t, au_bout(b, m2, 0.95), "$45°$", "center", coul="otOrange!80!black", police=r"\fontsize{10}{12}\selectfont", fond=False)
    ex4_noms(t, a, b, c)
    legende(t, R.c((1.5, 0))[0], R.c((0, -5.0))[1] - 0.3,
            [("otInk", r"$AB = 10$, $AC = CB = 5\sqrt{2}$"),
             ("otInk", r"$\cos\widehat{BAC} = \dfrac{50}{10 \times 5\sqrt{2}} = \dfrac{\sqrt{2}}{2}$")],
            police=MATH, ancre="north", ecart=0.66)
    return fin(t)


def ex4_tangente():
    A, B, C = EX4_PTS["A"], EX4_PTS["B"], EX4_PTS["C"]
    W = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    r = hypot(B[0] - A[0], B[1] - A[1]) / 2
    R = rep5()
    t = debut()
    R.grille(t, tx=(1,), ty=(1,))
    R.cercle(t, W, r, "otNavy, line width=1.3pt")
    wc = vec(W, C)
    T1, T2 = R.droite(t, wc[0], wc[1], -(wc[0] * C[0] + wc[1] * C[1]), "otGreenDark, line width=1.5pt")
    w, c = R.c(W), R.c(C)
    fleche(t, w, c, "otOrange!90!black", ep=1.6)
    droit(t, c, (-wc[0], -wc[1]), (wc[1], -wc[0]), c=0.26)
    for P, nom, anc, d in ((R.c(A), "A", "north east", (-0.06, -0.04)), (R.c(B), "B", "south west", (0.06, 0.04))):
        point(t, P, "otMuted")
        etiq(t, plus(P, d), f"${nom}$", anc, coul="otMuted")
    point(t, w, "otInk")
    point(t, c, "otInk")
    etiq(t, plus(w, (0, 0.1)), r"$\Omega$", "south")
    etiq(t, plus(c, (-0.12, -0.08)), "$C$", "north east")
    mid = ((w[0] + c[0]) / 2, (w[1] + c[1]) / 2)
    etiq(t, plus(mid, (-0.6, -0.8), 0.12), r"$\overrightarrow{\Omega C}$", "north east", coul="otOrange!80!black")
    etiq(t, R.c((3.45, -4.45)), "$T$", "west", coul="otGreenDark", police=GRAND)
    legende(t, R.c((1.5, 0))[0], R.c((0, -5.0))[1] - 0.3,
            [("otGreenDark", r"$T : 4x - 3y - 26 = 0$"),
             ("otInk", r"$\overrightarrow{\Omega C}\,(4\,;-3)$ \otRegular\fontsize{10}{12}\selectfont est normal à $T$")],
            police=MATH, ancre="north", ecart=0.62)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte de la page
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Produit scalaire};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 1re};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Angle de deux vecteurs", "Orthogonalité, Al-Kashi", "Vecteur normal, droites", "Cercle et tangente"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    O = (5.25, 0.85)
    U = (8.35, 0.85)
    V = (7.3, 3.25)
    Hp = (V[0], O[1])
    t.append(rf"\fill[{CIEL}] {c2(O)} -- {c2(Hp)} -- {c2(V)} -- cycle;")
    trait(t, V, Hp, "otOrange!85!black, line width=1pt, dash pattern=on 3.5pt off 2pt")
    droit(t, Hp, (-1, 0), (0, 1), c=0.2)
    m = angle(t, O, (1, 0), vec(O, V), r=0.55)
    etiq(t, au_bout(O, m, 0.88), r"$\theta$", "center", coul="otOrange!80!black", fond=False)
    fleche(t, O, U, "otNavy", ep=1.7)
    fleche(t, O, V, "otGreenDark", ep=1.7)
    etiq(t, plus(U, (0, -0.08)), r"$\vec{u}$", "north", coul="otNavy", police=GRAND, fond=False)
    etiq(t, plus(V, (-0.08, 0.04)), r"$\vec{v}$", "south east", coul="otGreenDark", police=GRAND, fond=False)
    t.append(r"\node[anchor=north east, text=otNavy, inner sep=0pt, font=\fontsize{12.5}{15}\selectfont] at (8.5,5.15) {$\vec{u} \cdot \vec{v} = xx' + yy'$};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "triangle-efg-angle-60-degres-et-rectangle-abcd": ex1_enonce(),
    "produit-scalaire-avec-projete-orthogonal-eh-2-ef-eg-10": ex1_projete(),
    "rectangle-abcd-projetes-de-c-produits-scalaires-36-16-0": ex1_rectangle(),
    "angle-de-deux-vecteurs-par-coordonnees-135-degres": ex1_angle(),
    "triangle-klm-angle-120-degres-et-terrain-triangulaire-50-60-70-m": ex2_enonce(),
    "triangle-rectangle-en-a-produit-scalaire-nul-dans-un-repere": ex2_repere(),
    "vecteurs-orthogonaux-u-3-sur-2-3-et-v-4-moins-2": ex2_orthogonaux(),
    "al-kashi-triangle-klm-lm-egal-7": ex2_al_kashi_longueur(),
    "al-kashi-angle-du-terrain-environ-78-5-degres": ex2_al_kashi_angle(),
    "triangle-abc-dans-un-repere-orthonorme-quadrille": ex3_enonce(),
    "droite-ab-vecteur-directeur-et-vecteur-normal": ex3_normal(),
    "hauteur-issue-de-c-de-vecteur-normal-ab": ex3_hauteur(),
    "projete-orthogonal-h-de-c-sur-la-droite-ab": ex3_projete(),
    "aire-du-triangle-base-ab-hauteur-ch-aire-8": ex3_aire(),
    "trois-points-a-b-c-places-dans-un-repere-orthonorme": ex4_enonce(),
    "triangle-abc-rectangle-en-c-produit-scalaire-ca-cb-nul": ex4_rectangle(),
    "cercle-de-diametre-ab-ensemble-des-points-m-ma-mb-nul": ex4_cercle(),
    "angle-bac-45-degres-triangle-rectangle-isocele-en-c": ex4_angle(),
    "tangente-au-cercle-en-c-perpendiculaire-au-rayon": ex4_tangente(),
    "carte-exercices-produit-scalaire-premiere": carte(),
}
