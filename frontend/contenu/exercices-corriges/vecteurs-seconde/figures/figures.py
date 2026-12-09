# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les vecteurs : seconde ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/vecteurs-seconde --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Toutes
les figures sont tracées à partir des données ci-dessous (points et vecteurs,
en fractions exactes) : ../verifier.py relit ces données et les compare à la
page. Les repères sont orthonormés : une même unité U (en cm) sur les deux axes.

La page a 4 exercices : ex1_* (coordonnées, translation, Chasles, norme),
ex2_* (parallélogramme et milieu), ex3_* (colinéarité et alignement) et
ex4_* (type bac : la carte au trésor).
"""
from fractions import Fraction as F
from math import ceil, floor, hypot

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAD = r"\otRegular\fontsize{8.5}{10}\selectfont"
MATH = r"\fontsize{11}{13}\selectfont"
FLECHE = "-{Stealth[length=2.6mm, width=2mm]}"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1 = {"A": (-2, 1), "B": (3, 4), "C": (4, -1)}
EX1_M = (6, 0)                                   # point quelconque M de la question 3 (schéma)
EX2 = {"A": (1, 2), "B": (5, 3), "C": (6, 6)}
EX2_K = (2, -1)                                  # AM = 2 AB + (−1) AD
EX3 = {"A": (-1, -2), "B": (2, 0), "C": (8, 4), "D": (10, 5), "E": (0, 3), "F": (6, 7)}
EX3_U, EX3_V, EX3_W = (6, -4), (-9, 6), (4, -3)
EX3_V2 = (4, 6)                                  # b(4 ; 6), et a(m ; 3)
EX3_UY = 3
EX4 = {"P": (-2, -1), "C": (6, 1), "T": (0, 5)}  # puits, chêne, tour
EX4_RAPPORT = F(2, 3)                            # TG = 2/3 TK
EX4_ECHELLE = 10                                 # une unité = 10 m


def vec(P, Q):
    return (F(Q[0]) - F(P[0]), F(Q[1]) - F(P[1]))


def plusv(P, u, k=1):
    return (F(P[0]) + k * F(u[0]), F(P[1]) + k * F(u[1]))


def milieu(P, Q):
    return ((F(P[0]) + F(Q[0])) / 2, (F(P[1]) + F(Q[1])) / 2)


def det(u, v):
    return F(u[0]) * F(v[1]) - F(u[1]) * F(v[0])


def ex2_d():
    A, B, C = EX2["A"], EX2["B"], EX2["C"]
    return plusv(C, vec(A, B), -1)               # AB = DC  ⟺  D = C − AB


def ex2_m():
    A, B = EX2["A"], EX2["B"]
    D = ex2_d()
    return plusv(plusv(A, vec(A, B), EX2_K[0]), vec(A, D), EX2_K[1])


def ex4_k():
    return milieu(EX4["P"], EX4["C"])


def ex4_g():
    T = EX4["T"]
    return plusv(T, vec(T, ex4_k()), EX4_RAPPORT)


def ex4_i():
    return milieu(EX4["C"], EX4["T"])


# ---------------------------------------------------------------------------
# Outils de dessin
# ---------------------------------------------------------------------------
def f2(x):
    return f"{float(x):.3f}"


def c2(P):
    return f"({f2(P[0])},{f2(P[1])})"


def unite(d):
    n = hypot(float(d[0]), float(d[1]))
    return (float(d[0]) / n, float(d[1]) / n)


def plus(P, d, k=1.0):
    return (float(P[0]) + k * float(d[0]), float(P[1]) + k * float(d[1]))


def nombre(x):
    """Nombre exact en LaTeX : -2 → −2, 7/2 → 3{,}5, 4/3 → \\frac{4}{3}."""
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator)
    if (x * 10).denominator == 1:
        return f"{float(x):.1f}".replace(".", "{,}")
    s = "-" if x < 0 else ""
    return rf"{s}\frac{{{abs(x.numerator)}}}{{{x.denominator}}}"


def coord(P):
    return rf"({nombre(P[0])}\,;{nombre(P[1])})"


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def point(t, P, coul="otInk", r=2.3):
    t.append(rf"\fill[{coul}] {c2(P)} circle ({r}pt);")


def etiq(t, P, texte, ancre, coul="otInk", police=MATH, fond=True):
    f = ", fill=white" if fond else ""
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{f}] at {c2(P)} {{{texte}}};")


def fleche(t, P, Q, coul, ep=1.5):
    t.append(rf"\draw[{coul}, line width={ep}pt, {FLECHE}] {c2(P)} -- {c2(Q)};")


def trait(t, P, Q, style):
    t.append(rf"\draw[{style}] {c2(P)} -- {c2(Q)};")


def legende(t, x, y, lignes, police=MATH, ancre="north west", ecart=0.62, fond=False):
    f = "fill=white, inner sep=1.5pt" if fond else "inner sep=0pt"
    for k, (coul, texte) in enumerate(lignes):
        t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, {f}] at ({f2(x)},{f2(y - k * ecart)}) {{{texte}}};")


def codage(t, P, Q, n=1, coul="otNavy"):
    """n petits traits au milieu de [PQ] (longueurs égales)."""
    M = ((float(P[0]) + float(Q[0])) / 2, (float(P[1]) + float(Q[1])) / 2)
    d = unite((float(Q[0]) - float(P[0]), float(Q[1]) - float(P[1])))
    nrm = (-d[1], d[0])
    for k in range(n):
        o = (k - (n - 1) / 2) * 0.09
        C = plus(M, d, o)
        t.append(rf"\draw[{coul}, line width=0.8pt] {c2(plus(C, nrm, -0.12))} -- {c2(plus(C, nrm, 0.12))};")


def droit(t, V, d1, d2, c=0.22, coul="otInk"):
    u1, u2 = unite(d1), unite(d2)
    A = plus(V, u1, c)
    B = plus(A, u2, c)
    C = plus(V, u2, c)
    t.append(rf"\draw[{coul}, line width=0.75pt] {c2(A)} -- {c2(B)} -- {c2(C)};")


class Rep:
    """Repère orthonormé : unité U cm, fenêtre [x0 ; x1] × [y0 ; y1], coin bas-gauche dessiné en (ox ; oy) cm."""

    def __init__(self, U, x0, x1, y0, y1, ox=0.0, oy=0.0):
        self.U, self.x0, self.x1, self.y0, self.y1 = U, x0, x1, y0, y1
        self.ox, self.oy = ox - x0 * U, oy - y0 * U

    def c(self, P):
        return (self.ox + float(P[0]) * self.U, self.oy + float(P[1]) * self.U)

    def grille(self, t, tx=(1,), ty=(1,), origine=True):
        for k in range(ceil(self.x0), floor(self.x1) + 1):
            t.append(rf"\draw[otRule, line width=0.5pt] {c2(self.c((k, self.y0)))} -- {c2(self.c((k, self.y1)))};")
        for k in range(ceil(self.y0), floor(self.y1) + 1):
            t.append(rf"\draw[otRule, line width=0.5pt] {c2(self.c((self.x0, k)))} -- {c2(self.c((self.x1, k)))};")
        t.append(rf"\draw[otMuted, line width=0.8pt, -{{Stealth[length=2mm]}}] {c2(self.c((self.x0, 0)))} -- {c2(self.c((self.x1, 0)))};")
        t.append(rf"\draw[otMuted, line width=0.8pt, -{{Stealth[length=2mm]}}] {c2(self.c((0, self.y0)))} -- {c2(self.c((0, self.y1)))};")
        for k in tx:
            P = self.c((k, 0))
            t.append(rf"\draw[otMuted, line width=0.7pt] ({f2(P[0])},{f2(P[1] - 0.06)}) -- ({f2(P[0])},{f2(P[1] + 0.06)});")
            t.append(rf"\node[anchor=north west, text=otMuted, font={GRAD}, inner sep=1pt, fill=white] at ({f2(P[0] + 0.03)},{f2(P[1] - 0.05)}) {{{k}}};")
        for k in ty:
            P = self.c((0, k))
            t.append(rf"\draw[otMuted, line width=0.7pt] ({f2(P[0] - 0.06)},{f2(P[1])}) -- ({f2(P[0] + 0.06)},{f2(P[1])});")
            t.append(rf"\node[anchor=south east, text=otMuted, font={GRAD}, inner sep=1pt, fill=white] at ({f2(P[0] - 0.06)},{f2(P[1] + 0.035)}) {{{k}}};")
        if origine:
            O = self.c((0, 0))
            t.append(rf"\node[anchor=north east, text=otMuted, font={GRAD}, inner sep=1pt, fill=white] at ({f2(O[0] - 0.04)},{f2(O[1] - 0.04)}) {{O}};")

    def droite(self, t, P, u, style):
        """Droite passant par P, de vecteur directeur u, coupée au bord de la fenêtre."""
        ks = []
        for a, b0, b1 in ((0, self.x0, self.x1), (1, self.y0, self.y1)):
            if u[a] != 0:
                ks += [(F(b0) - F(P[a])) / F(u[a]), (F(b1) - F(P[a])) / F(u[a])]
        ok_ = [k for k in ks if all(lo - F(1, 10 ** 6) <= F(P[i]) + k * F(u[i]) <= hi + F(1, 10 ** 6)
                                    for i, lo, hi in ((0, F(self.x0), F(self.x1)), (1, F(self.y0), F(self.y1))))]
        Q1, Q2 = plusv(P, u, min(ok_)), plusv(P, u, max(ok_))
        t.append(rf"\draw[{style}] {c2(self.c(Q1))} -- {c2(self.c(Q2))};")


def nom_point(t, R, P, nom, ancre, coul="otInk", avec_coord=False, d=0.1):
    p = R.c(P)
    point(t, p, coul)
    dx = {"north": (0, -1), "south": (0, 1), "east": (-1, 0), "west": (1, 0), "north east": (-0.7, -0.7), "north west": (0.7, -0.7),
          "south east": (-0.7, 0.7), "south west": (0.7, 0.7)}[ancre]
    texte = rf"${nom}{coord(P)}$" if avec_coord else rf"${nom}$"
    etiq(t, plus(p, dx, d), texte, ancre, coul=coul)


def nom_vecteur(t, R, P, Q, texte, cote=1, d=0.2, coul="otNavy", ancre=None, k=0.5):
    """Nom d'un vecteur près de la flèche (à la fraction k de sa longueur), du côté gauche (cote=1) ou droit (cote=-1)."""
    a, b = R.c(P), R.c(Q)
    m = (a[0] + k * (b[0] - a[0]), a[1] + k * (b[1] - a[1]))
    u = unite((b[0] - a[0], b[1] - a[1]))
    n = (-u[1] * cote, u[0] * cote)
    if ancre is None:
        ancre = ("south" if n[1] > 0.5 else "north" if n[1] < -0.5 else "") + (" " if abs(n[1]) > 0.5 and abs(n[0]) > 0.35 else "")
        ancre += ("west" if n[0] > 0.35 else "east" if n[0] < -0.35 else "")
        ancre = ancre.strip() or "center"
    etiq(t, plus(m, n, d), texte, ancre, coul=coul)


def sous(R, k=0):
    """Coin haut-gauche de la k-ième ligne de légende sous le repère."""
    return R.c((R.x0, 0))[0], R.c((0, R.y0))[1] - 0.22 - 0.62 * k


def fl(t, R, P, Q, coul, ep=1.5):
    fleche(t, R.c(P), R.c(Q), coul, ep)


# ---------------------------------------------------------------------------
# Exercice 1 : coordonnées, translation, Chasles, norme
# ---------------------------------------------------------------------------
R1 = (0.6, -3, 10, -2, 5.6)
ANC1 = {"A": "south east", "B": "south", "C": "north"}


def ex1_enonce():
    R = Rep(*R1)
    t = debut()
    R.grille(t)
    for n, P in EX1.items():
        nom_point(t, R, P, n, ANC1[n])
    return fin(t)


def ex1_corrige(q):
    t = debut()
    A, B, C = EX1["A"], EX1["B"], EX1["C"]
    ab, ac = vec(A, B), vec(A, C)
    if q in (1, 2, 4):
        R = Rep(*R1)
        R.grille(t)
    if q == 1:
        # escaliers : AB = 5 vers la droite, 3 vers le haut ; AC = 2 vers le bas, 6 vers la droite
        H, V = (B[0], A[1]), (A[0], C[1])
        trait(t, R.c(A), R.c(H), "otNavy, line width=0.9pt, dash pattern=on 3pt off 2pt")
        trait(t, R.c(H), R.c(B), "otNavy, line width=0.9pt, dash pattern=on 3pt off 2pt")
        trait(t, R.c(A), R.c(V), "otOrange, line width=0.9pt, dash pattern=on 3pt off 2pt")
        trait(t, R.c(V), R.c(C), "otOrange, line width=0.9pt, dash pattern=on 3pt off 2pt")
        fl(t, R, A, B, "otNavy")
        fl(t, R, A, C, "otOrange")
        etiq(t, plus(R.c((1.5, A[1])), (0, -1), 0.06), rf"$+{nombre(ab[0])}$", "north", coul="otNavy")
        etiq(t, plus(R.c((H[0], (H[1] + B[1]) / 2)), (1, 0), 0.08), rf"$+{nombre(ab[1])}$", "west", coul="otNavy")
        etiq(t, plus(R.c((V[0], -0.5)), (-1, 0), 0.08), rf"${nombre(ac[1])}$", "east", coul="otOrange!85!black")
        etiq(t, plus(R.c(((V[0] + C[0]) / 2 + 1, V[1])), (0, -1), 0.08), rf"$+{nombre(ac[0])}$", "north", coul="otOrange!85!black")
        for n, P in EX1.items():
            nom_point(t, R, P, n, ANC1[n])
        legende(t, *sous(R), [("otNavy", rf"$\overrightarrow{{AB}}\,{coord(ab)}$"), ("otOrange!85!black", rf"$\overrightarrow{{AC}}\,{coord(ac)}$")])
    elif q == 2:
        D = plusv(C, ab)
        trait(t, R.c(A), R.c(C), "otMuted, line width=0.8pt, dash pattern=on 3pt off 2pt")
        trait(t, R.c(B), R.c(D), "otMuted, line width=0.8pt, dash pattern=on 3pt off 2pt")
        fl(t, R, A, B, "otNavy")
        fl(t, R, C, D, "otNavy")
        nom_vecteur(t, R, A, B, r"$\overrightarrow{AB}$", cote=1, coul="otNavy")
        nom_vecteur(t, R, C, D, r"$\overrightarrow{CD}$", cote=-1, coul="otNavy")
        for n, P in EX1.items():
            nom_point(t, R, P, n, ANC1[n])
        nom_point(t, R, D, "D", "west", coul="otRed")
        legende(t, *sous(R), [("otRed", rf"$\overrightarrow{{CD}} = \overrightarrow{{AB}}$, donc $D{coord(D)}$")])
    elif q == 3:
        # sans quadrillage : à gauche le circuit fermé A → B → C → A, à droite BM + MA = BA
        S = 0.42
        R = Rep(S, -2.4, 4.6, -1.6, 4.6)
        fl(t, R, A, B, "otNavy")
        fl(t, R, B, C, "otGreenDark")
        fl(t, R, C, A, "otOrange")
        for n, P in EX1.items():
            nom_point(t, R, P, n, "west" if n == "C" else ANC1[n])
        legende(t, R.c((1, -1.6))[0], R.c((0, -1.6))[1] - 0.05,
                [("otInk", r"$\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CA} = \vec{0}$")], ancre="north")
        R2 = Rep(S, -2.4, 6.6, -1.6, 4.6, ox=3.6)
        M = EX1_M
        fl(t, R2, B, M, "otOrange")
        fl(t, R2, M, A, "otGreenDark")
        fl(t, R2, B, A, "otRed", ep=1.8)
        nom_point(t, R2, A, "A", "south east")
        nom_point(t, R2, B, "B", "south")
        nom_point(t, R2, M, "M", "west")
        legende(t, R2.c((2.1, -1.6))[0], R2.c((0, -1.6))[1] - 0.05,
                [("otRed", r"$\overrightarrow{BM} + \overrightarrow{MA} = \overrightarrow{BA}$")], ancre="north")
    else:
        H, V = (B[0], A[1]), (A[0], C[1])
        trait(t, R.c(A), R.c(H), "otNavy, line width=0.9pt")
        trait(t, R.c(H), R.c(B), "otNavy, line width=0.9pt")
        trait(t, R.c(A), R.c(V), "otOrange, line width=0.9pt")
        trait(t, R.c(V), R.c(C), "otOrange, line width=0.9pt")
        droit(t, R.c(H), (-1, 0), (0, 1), coul="otNavy")
        droit(t, R.c(V), (0, 1), (1, 0), coul="otOrange!85!black")
        trait(t, R.c(A), R.c(B), "otNavy, line width=1.6pt")
        trait(t, R.c(A), R.c(C), "otOrange, line width=1.6pt")
        etiq(t, plus(R.c((1.5, A[1])), (0, -1), 0.06), f"${nombre(ab[0])}$", "north", coul="otNavy")
        etiq(t, plus(R.c((H[0], (H[1] + B[1]) / 2)), (1, 0), 0.08), f"${nombre(ab[1])}$", "west", coul="otNavy")
        etiq(t, plus(R.c((V[0], -0.5)), (-1, 0), 0.08), f"${nombre(-ac[1])}$", "east", coul="otOrange!85!black")
        etiq(t, plus(R.c(((V[0] + C[0]) / 2 + 1, V[1])), (0, -1), 0.08), f"${nombre(ac[0])}$", "north", coul="otOrange!85!black")
        for n, P in EX1.items():
            nom_point(t, R, P, n, ANC1[n])
        legende(t, *sous(R), [("otNavy", r"$AB = \sqrt{34} \approx 5{,}83$"), ("otOrange!85!black", r"$AC = \sqrt{40} \approx 6{,}32$")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : parallélogramme et milieu
# ---------------------------------------------------------------------------
R2_ = (0.6, -1, 10.6, -1, 7)
ANC2 = {"A": "north east", "B": "north west", "C": "south west", "D": "south east"}


def ex2_enonce():
    R = Rep(*R2_)
    t = debut()
    R.grille(t)
    A, B, C = EX2["A"], EX2["B"], EX2["C"]
    trait(t, R.c(A), R.c(B), "otMuted, line width=0.9pt")
    trait(t, R.c(B), R.c(C), "otMuted, line width=0.9pt")
    for n, P in EX2.items():
        nom_point(t, R, P, n, ANC2[n])
    return fin(t)


def ex2_corrige(q):
    R = Rep(*R2_)
    t = debut()
    R.grille(t)
    A, B, C = EX2["A"], EX2["B"], EX2["C"]
    D = ex2_d()
    I = milieu(A, C)
    pts = {"A": A, "B": B, "C": C, "D": D}
    if q == 1:
        trait(t, R.c(A), R.c(D), "otMuted, line width=0.9pt")
        trait(t, R.c(B), R.c(C), "otMuted, line width=0.9pt")
        fl(t, R, A, B, "otNavy")
        fl(t, R, D, C, "otNavy")
        nom_vecteur(t, R, A, B, r"$\overrightarrow{AB}$", cote=-1, coul="otNavy", k=0.62)
        nom_vecteur(t, R, D, C, r"$\overrightarrow{DC}$", cote=1, coul="otNavy", k=0.62)
        legende(t, *sous(R), [("otRed", rf"$\overrightarrow{{AB}} = \overrightarrow{{DC}}$, donc $D{coord(D)}$")])
    elif q in (2, 3):
        for P, Q in ((A, B), (B, C), (C, D), (D, A)):
            trait(t, R.c(P), R.c(Q), "otMuted, line width=0.9pt")
        trait(t, R.c(A), R.c(C), "otGreenDark, line width=1.3pt" + (", dash pattern=on 4pt off 2pt" if q == 2 else ""))
        trait(t, R.c(B), R.c(D), "otOrange, line width=1.3pt" + (", dash pattern=on 4pt off 2pt" if q == 2 else ""))
        if q == 2:
            codage(t, R.c(A), R.c(I), 1, "otGreenDark")
            codage(t, R.c(I), R.c(C), 1, "otGreenDark")
            codage(t, R.c(B), R.c(I), 2, "otOrange!85!black")
            codage(t, R.c(I), R.c(D), 2, "otOrange!85!black")
            point(t, R.c(I), "otRed")
            etiq(t, plus(R.c(I), (0, 1), 0.14), "$I$", "south", coul="otRed")
            legende(t, *sous(R), [("otRed", rf"$I{coord(I)}$, milieu de $[AC]$ et de $[BD]$")])
        else:
            legende(t, *sous(R), [("otGreenDark", r"$AC = \sqrt{41} \approx 6{,}40$"), ("otOrange!85!black", r"$BD = \sqrt{13} \approx 3{,}61$")])
    else:
        B2 = plusv(B, vec(A, B))
        M = ex2_m()
        trait(t, R.c(A), R.c(D), "otMuted, line width=0.9pt")
        trait(t, R.c(D), R.c(C), "otMuted, line width=0.9pt")
        trait(t, R.c(C), R.c(B), "otMuted, line width=0.9pt")
        fl(t, R, A, B, "otNavy")
        fl(t, R, B, B2, "otNavy")
        fl(t, R, B2, M, "otOrange")
        fl(t, R, A, M, "otRed", ep=1.8)
        nom_vecteur(t, R, B2, M, r"$-\overrightarrow{AD}$", cote=1, coul="otOrange!85!black")
        q34 = plusv(A, vec(A, B2), F(3, 4))
        n_ = unite((-(B2[1] - A[1]), B2[0] - A[0]))
        etiq(t, plus(R.c(q34), n_, 0.16), r"$2\overrightarrow{AB}$", "south", coul="otNavy")
        point(t, R.c(M), "otRed")
        etiq(t, plus(R.c(M), (0, -1), 0.12), "$M$", "north", coul="otRed")
        legende(t, *sous(R), [("otRed", rf"$\overrightarrow{{AM}} = 2\overrightarrow{{AB}} - \overrightarrow{{AD}}$, donc $M{coord(M)}$")])
    for n, P in pts.items():
        nom_point(t, R, P, n, ANC2[n], coul="otRed" if (n == "D" and q == 1) else "otInk")
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : colinéarité et alignement
# ---------------------------------------------------------------------------
R3 = (0.52, -2, 11.6, -3, 8)
ANC3 = {"A": "north west", "B": "north west", "C": "north west", "D": "north", "E": "east", "F": "east"}


LOUPE_CENTRE, LOUPE_ZOOM, LOUPE_R = (3.5, 5.85), 4, 0.28   # loupe de la question 2 (centre en unités, grossissement, rayon en cm)


def loupe(t, R, D, P, u, centre, s):
    """Petit cercle autour de D et de la droite (P, u), agrandi s fois dans un disque centré en `centre`."""
    k = (F(D[0]) - F(P[0])) / F(u[0])                     # point L de la droite à l'abscisse de D
    L = plusv(P, u, k)
    M = milieu(D, L)
    m, Z, r0 = R.c(M), R.c(centre), LOUPE_R
    t.append(rf"\draw[otMuted, line width=0.6pt] {c2(m)} circle ({r0});")
    w = unite((Z[0] - m[0], Z[1] - m[1]))
    t.append(rf"\draw[otMuted, line width=0.5pt, dash pattern=on 2pt off 2pt] {c2(plus(m, w, r0))} -- {c2(plus(Z, w, -r0 * s))};")

    def image(Q):
        q = R.c(Q)
        return (Z[0] + s * (q[0] - m[0]), Z[1] + s * (q[1] - m[1]))

    d = image(D)
    t.append(r"\begin{scope}")
    t.append(rf"\clip {c2(Z)} circle ({r0 * s});")
    t.append(rf"\fill[white] {c2(Z)} circle ({r0 * s});")
    t.append(rf"\draw[otMuted, line width=1.2pt] {c2(image(plusv(L, u, -1)))} -- {c2(image(plusv(L, u, 1)))};")
    t.append(rf"\fill[otRed] {c2(d)} circle (3pt);")
    t.append(r"\end{scope}")
    t.append(rf"\draw[otMuted, line width=0.8pt] {c2(Z)} circle ({r0 * s});")
    etiq(t, (d[0], d[1] - 0.14), "$D$", "north", coul="otRed")
    a = image(plusv(L, u, F(1, 48)))                      # un peu à droite de L, sous la droite
    etiq(t, (a[0], a[1] - 0.14), "$(AB)$", "north west", coul="otMuted")


def ex3_enonce():
    R = Rep(*R3)
    t = debut()
    R.grille(t)
    for n, P in EX3.items():
        nom_point(t, R, P, n, ANC3[n])
    return fin(t)


def ex3_corrige(q):
    t = debut()
    if q == 1:
        R = Rep(0.55, -0.6, 12.6, -0.6, 7.6)
        R.grille(t, origine=True)
        du, dv, dw = (0, 5), (11, 0), (8, 7)
        fu, fv, fw = plusv(du, EX3_U), plusv(dv, EX3_V), plusv(dw, EX3_W)
        fl(t, R, du, fu, "otNavy")
        fl(t, R, dv, fv, "otGreenDark")
        fl(t, R, dw, fw, "otOrange")
        nom_vecteur(t, R, du, fu, r"$\vec{u}$", cote=-1, coul="otNavy")
        nom_vecteur(t, R, dv, fv, r"$\vec{v}$", cote=-1, coul="otGreenDark")
        nom_vecteur(t, R, dw, fw, r"$\vec{w}$", cote=1, coul="otOrange!85!black")
        legende(t, R.c((-0.6, 0))[0], R.c((0, -0.6))[1] - 0.25,
                [("otGreenDark", r"$\det(\vec{u}, \vec{v}) = 6 \times 6 - (-9) \times (-4) = 0$"),
                 ("otOrange!85!black", r"$\det(\vec{u}, \vec{w}) = 6 \times (-3) - 4 \times (-4) = -2$")])
    elif q in (2, 4):
        R = Rep(*R3)
        R.grille(t)
        A, B = EX3["A"], EX3["B"]
        R.droite(t, A, vec(A, B), "otMuted, line width=0.9pt")
        if q == 2:
            fl(t, R, A, B, "otNavy")
            for n in "ABC":
                nom_point(t, R, EX3[n], n, ANC3[n], coul="otGreenDark")
            nom_point(t, R, EX3["D"], "D", "north", coul="otRed", d=0.34)
            loupe(t, R, EX3["D"], A, vec(A, B), LOUPE_CENTRE, LOUPE_ZOOM)
            legende(t, R.c((-2, 0))[0], R.c((0, -3))[1] - 0.25,
                    [("otGreenDark", r"$\overrightarrow{AC} = 3\overrightarrow{AB}$ : $A$, $B$, $C$ alignés"),
                     ("otRed", r"$\det(\overrightarrow{AB}, \overrightarrow{AD}) = -1$ : $D$ n’est pas sur $(AB)$")], police=MATH)
        else:
            E, F_ = EX3["E"], EX3["F"]
            R.droite(t, E, vec(E, F_), "otMuted, line width=0.9pt")
            fl(t, R, A, B, "otNavy")
            fl(t, R, E, F_, "otGreenDark")
            nom_vecteur(t, R, A, B, r"$\overrightarrow{AB}$", cote=-1, coul="otNavy")
            nom_vecteur(t, R, E, F_, r"$\overrightarrow{EF}$", cote=1, coul="otGreenDark")
            for n in "ABEF":
                nom_point(t, R, EX3[n], n, "south east" if n in "EF" else ANC3[n])
            legende(t, R.c((-2, 0))[0], R.c((0, -3))[1] - 0.25,
                    [("otInk", r"$\overrightarrow{EF} = 2\overrightarrow{AB}$, donc $(AB) \parallel (EF)$")])
    else:
        m = F(EX3_UY * EX3_V2[0], EX3_V2[1])
        R = Rep(0.55, -0.6, 8.6, -0.6, 6.6)
        R.grille(t)
        o1, o2 = (0, 0), (3, 0)
        u = (m, EX3_UY)
        fl(t, R, o1, plusv(o1, u), "otNavy")
        fl(t, R, o2, plusv(o2, EX3_V2), "otGreenDark")
        nom_vecteur(t, R, o1, plusv(o1, u), rf"$\vec{{a}}\,{coord(u)}$", cote=1, coul="otNavy")
        nom_vecteur(t, R, o2, plusv(o2, EX3_V2), rf"$\vec{{b}}\,{coord(EX3_V2)}$", cote=-1, coul="otGreenDark")
        legende(t, R.c((-0.6, 0))[0], R.c((0, -0.6))[1] - 0.25, [("otInk", rf"$m = {nombre(m)}$ : $\vec{{b}} = 2\vec{{a}}$")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : type bac, la carte au trésor
# ---------------------------------------------------------------------------
R4 = (0.7, -3, 7.6, -2, 6.6)
NOMS4 = {"P": "puits", "C": "chêne", "T": "tour"}
ANC4 = {"P": "north", "C": "north", "T": "south west"}


def decor(t, R, tx=(1,)):
    """Fond de carte, puits, chêne, tour, rose des vents."""
    a, b = R.c((R.x0, R.y0)), R.c((R.x1, R.y1))
    t.append(rf"\fill[otOrange!7] {c2(a)} rectangle {c2(b)};")
    R.grille(t, tx=tx)
    P, C, T = (R.c(EX4[k]) for k in "PCT")
    # puits : margelle vue de dessus
    t.append(rf"\draw[otMuted, line width=1.1pt] {c2(plus(P, (-0.42, 0.42)))} circle (0.17);")
    t.append(rf"\fill[otNavy!35] {c2(plus(P, (-0.42, 0.42)))} circle (0.1);")
    # chêne : tronc et feuillage
    t.append(rf"\fill[otOrange!70!black] {c2(plus(C, (0.36, 0.1)))} rectangle {c2(plus(C, (0.46, 0.42)))};")
    t.append(rf"\fill[otGreen!70!black] {c2(plus(C, (0.41, 0.6)))} circle (0.22);")
    # tour : créneaux
    x0, y0 = plus(T, (0.3, -0.62))
    t.append(rf"\filldraw[fill=otMuted!35, draw=otMuted, line width=0.8pt] ({f2(x0)},{f2(y0)}) -- ({f2(x0)},{f2(y0 + 0.5)}) -- "
             rf"({f2(x0 + 0.08)},{f2(y0 + 0.5)}) -- ({f2(x0 + 0.08)},{f2(y0 + 0.42)}) -- ({f2(x0 + 0.16)},{f2(y0 + 0.42)}) -- "
             rf"({f2(x0 + 0.16)},{f2(y0 + 0.5)}) -- ({f2(x0 + 0.24)},{f2(y0 + 0.5)}) -- ({f2(x0 + 0.24)},{f2(y0)}) -- cycle;")
    # rose des vents (nord)
    N = R.c((6.6, 5.1))
    t.append(rf"\draw[otInk, line width=1pt, -{{Stealth[length=2mm]}}] ({f2(N[0])},{f2(N[1] - 0.25)}) -- ({f2(N[0])},{f2(N[1] + 0.25)});")
    etiq(t, (N[0], N[1] + 0.27), "N", "south", police=PETIT, fond=False)


def points4(t, R, avec=("P", "C", "T")):
    for k in avec:
        nom_point(t, R, EX4[k], k, ANC4[k])


def ex4_enonce():
    R = Rep(*R4)
    t = debut()
    decor(t, R)
    points4(t, R)
    legende(t, R.c((-3, 0))[0], R.c((0, -2))[1] - 0.15,
            [("otMuted", r"\otRegular $P$ : puits, $C$ : chêne, $T$ : tour ; une unité représente 10 m")], police=PETIT)
    return fin(t)


def ex4_corrige(q):
    R = Rep(*R4)
    t = debut()
    decor(t, R, tx=() if q == 4 else (1,))
    P, C, T = EX4["P"], EX4["C"], EX4["T"]
    K, G, I = ex4_k(), ex4_g(), ex4_i()
    if q == 1:
        trait(t, R.c(P), R.c(C), "otNavy, line width=1.2pt")
        codage(t, R.c(P), R.c(K), 1, "otNavy")
        codage(t, R.c(K), R.c(C), 1, "otNavy")
        nom_point(t, R, K, "K", "north", coul="otRed")
        legende(t, R.c((-3, 0))[0], R.c((0, -2))[1] - 0.15, [("otRed", rf"$K{coord(K)}$")])
    elif q == 2:
        trait(t, R.c(P), R.c(C), "otMuted, line width=0.9pt")
        for k in (1, 2):
            X = R.c(plusv(T, vec(T, K), F(k, 3)))
            d = unite(vec(T, K))
            nrm = (-d[1], d[0])
            t.append(rf"\draw[otNavy, line width=0.9pt] {c2(plus(X, nrm, -0.13))} -- {c2(plus(X, nrm, 0.13))};")
        fl(t, R, T, K, "otNavy")
        fl(t, R, T, G, "otRed", ep=1.9)
        point(t, R.c(K), "otInk")
        etiq(t, plus(R.c(K), (0, -1), 0.1), "$K$", "north")
        g = R.c(G)
        t.append(rf"\draw[otRed, line width=1.8pt] {c2(plus(g, (-0.13, -0.13)))} -- {c2(plus(g, (0.13, 0.13)))} "
                 rf"{c2(plus(g, (-0.13, 0.13)))} -- {c2(plus(g, (0.13, -0.13)))};")
        etiq(t, plus(g, (1, 0), 0.22), "$G$", "west", coul="otRed")
        legende(t, R.c((-3, 0))[0], R.c((0, -2))[1] - 0.15,
                [("otRed", rf"$\overrightarrow{{TG}} = \frac{{2}}{{3}}\overrightarrow{{TK}}$, $G{coord(G)}$")])
    elif q == 3:
        trait(t, R.c(C), R.c(T), "otMuted, line width=0.9pt")
        codage(t, R.c(C), R.c(I), 2, "otMuted")
        codage(t, R.c(I), R.c(T), 2, "otMuted")
        fl(t, R, P, I, "otNavy")
        fl(t, R, P, G, "otRed", ep=1.9)
        nom_point(t, R, I, "I", "south west", coul="otNavy")
        point(t, R.c(G), "otRed")
        etiq(t, plus(R.c(G), (0.7, -0.7), 0.16), "$G$", "north west", coul="otRed")
        legende(t, R.c((-3, 0))[0], R.c((0, -2))[1] - 0.15,
                [("otNavy", rf"$\overrightarrow{{PI}}\,{coord(vec(P, I))}$"), ("otRed", rf"$\overrightarrow{{PG}}\,{coord(vec(P, G))}$")])
    else:
        H = (G[0], P[1])
        trait(t, R.c(P), R.c(H), "otNavy, line width=1pt")
        trait(t, R.c(H), R.c(G), "otNavy, line width=1pt")
        droit(t, R.c(H), (-1, 0), (0, 1), coul="otNavy")
        trait(t, R.c(P), R.c(G), "otRed, line width=1.9pt")
        point(t, R.c(G), "otRed")
        etiq(t, plus(R.c(G), (0, 1), 0.12), "$G$", "south", coul="otRed")
        pg = vec(P, G)
        etiq(t, plus(R.c(((P[0] + H[0]) / 2, P[1])), (0, -1), 0.08), rf"${nombre(pg[0])}$", "north", coul="otNavy")
        etiq(t, plus(R.c((H[0], (H[1] + G[1]) / 2)), (1, 0), 0.1), rf"${nombre(pg[1])}$", "west", coul="otNavy")
        legende(t, R.c((-3, 0))[0], R.c((0, -2))[1] - 0.15,
                [("otRed", r"$PG = \dfrac{\sqrt{164}}{3} \approx 4{,}27$ unités, soit environ $42{,}7$ m")])
    points4(t, R)
    return fin(t)


def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Vecteurs};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · seconde};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Coordonnées et Chasles", "Parallélogramme et milieu", "Colinéarité et alignement", "Type bac : la carte au trésor"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # parallélogramme et ses vecteurs
    a, b, c, d = (5.6, 1.3), (7.6, 1.8), (8.2, 3.6), (6.2, 3.1)
    t.append(rf"\draw[otMuted, line width=0.9pt, dash pattern=on 3pt off 2pt] {c2(b)} -- {c2(c)} -- {c2(d)};")
    t.append(rf"\draw[otNavy, line width=1.6pt, {FLECHE}] {c2(a)} -- {c2(b)};")
    t.append(rf"\draw[otGreenDark, line width=1.6pt, {FLECHE}] {c2(a)} -- {c2(d)};")
    t.append(rf"\draw[otRed, line width=1.8pt, {FLECHE}] {c2(a)} -- {c2(c)};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "repere-points-a-b-c-coordonnees-de-vecteurs": ex1_enonce(),
    "coordonnees-des-vecteurs-ab-5-3-et-ac-6-moins-2": ex1_corrige(1),
    "translation-de-vecteur-ab-point-d-9-2": ex1_corrige(2),
    "relation-de-chasles-ab-plus-bc-plus-ca-vecteur-nul": ex1_corrige(3),
    "norme-ab-racine-34-et-ac-racine-40": ex1_corrige(4),
    "points-a-b-c-pour-construire-un-parallelogramme": ex2_enonce(),
    "parallelogramme-abcd-d-2-5-ab-egal-dc": ex2_corrige(1),
    "diagonales-de-meme-milieu-i-3-5-4": ex2_corrige(2),
    "diagonales-ac-racine-41-et-bd-racine-13-pas-un-rectangle": ex2_corrige(3),
    "point-m-tel-que-am-egal-2ab-moins-ad": ex2_corrige(4),
    "points-a-b-c-d-e-f-alignement-et-parallelisme": ex3_enonce(),
    "vecteurs-colineaires-u-et-v-determinant-nul": ex3_corrige(1),
    "points-a-b-c-alignes-d-presque-aligne": ex3_corrige(2),
    "valeur-de-m-pour-que-deux-vecteurs-soient-colineaires-m-2": ex3_corrige(3),
    "droites-ab-et-ef-paralleles": ex3_corrige(4),
    "carte-au-tresor-puits-chene-et-tour": ex4_enonce(),
    "milieu-k-du-segment-puits-chene": ex4_corrige(1),
    "tresor-g-aux-deux-tiers-de-tk": ex4_corrige(2),
    "puits-tresor-et-milieu-i-alignes": ex4_corrige(3),
    "distance-du-puits-au-tresor-42-7-m": ex4_corrige(4),
    "carte-exercices-vecteurs-seconde": carte(),
}
