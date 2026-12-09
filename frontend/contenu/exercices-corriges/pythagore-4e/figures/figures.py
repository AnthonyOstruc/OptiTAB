# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur le théorème de Pythagore (4e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/pythagore-4e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Toutes
les figures sont tracées À L'ÉCHELLE à partir des données ci-dessous : les
triangles ont vraiment les longueurs de l'énoncé, les angles droits sont
droits et le triangle GHI, qui n'est pas rectangle, ne l'est pas.
../verifier.py relit ces données et les compare à la page.

La page a 4 exercices : ex1_* (calculer une longueur), ex2_* (réciproque),
ex3_* (problèmes concrets) et ex4_* (synthèse : le massif de fleurs).
"""
from fractions import Fraction as F
from math import atan2, cos, degrees, hypot, radians, sin, sqrt

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
MATH = r"\fontsize{11}{13}\selectfont"
GRAND = r"\fontsize{12}{14}\selectfont"
CIEL = "otSky"
HERBE = "otGreen!22"
ORANGE = "otOrange!85!black"
EP = 0.9     # épaisseur des traits ordinaires
EPC = 1.6    # épaisseur des côtés mis en valeur

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_ABC = {"AB": F(6), "AC": F(8)}                        # rectangle en A, BC cherché (cm)
EX1_EFG = {"EF": F(5), "EG": F(13)}                       # rectangle en F, FG cherché
EX1_RST = {"RS": F(4), "ST": F(7)}                        # rectangle en S, RT cherché (≈ 8,1)
EX1_KLM = {"KL": F(6), "KM": F(9)}                        # rectangle en L, LM cherché (√45 ≈ 6,7)
EX2_DEF = {"DE": F(8), "EF": F(15), "DF": F(17)}          # rectangle en E
EX2_GHI = {"GH": F(7), "HI": F(8), "GI": F(11)}           # pas rectangle
EX2_JKL = {"JK": F(2), "KL": F("2.1"), "JL": F("2.9")}    # rectangle en K
EX2_ETAGERE = {"AM": F(60), "AN": F(80), "MN": F(100)}    # cm : M sur le mur, N sur l'étagère
EX3_ECHELLE = {"PS": F(5), "OP": F("1.4")}                # m : échelle [PS], O pied du mur
EX3_ECRAN = {"AB": F(80), "BC": F(45)}                    # cm : largeur, hauteur de l'écran
EX3_TERRAIN = {"EF": F(120), "FG": F(50)}                 # m : terrain rectangulaire EFGH
EX3_POUCE = F("2.54")                                     # 1 pouce = 2,54 cm
EX4 = {"AB": F(9), "AD": F(12), "BC": F(20), "CD": F(25)}  # m ; ABD rectangle en A
EX4_ROULEAU, EX4_SACHET = 10, 20                          # m de bordure par rouleau, m² par sachet


def f2(x):
    return f"{float(x):.3f}"


def c2(P):
    return f"({f2(P[0])},{f2(P[1])})"


def vec(P, Q):
    return (Q[0] - P[0], Q[1] - P[1])


def unite(d):
    n = hypot(d[0], d[1])
    return (d[0] / n, d[1] / n)


def plus(P, d, k=1.0):
    return (P[0] + k * d[0], P[1] + k * d[1])


def bary(P, Q, k):
    """Point P + k·PQ."""
    return (P[0] + k * (Q[0] - P[0]), P[1] + k * (Q[1] - P[1]))


def milieu(P, Q):
    return bary(P, Q, 0.5)


def centre(*pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def tourner(pts, ang):
    c, s = cos(radians(ang)), sin(radians(ang))
    return [(c * p[0] - s * p[1], s * p[0] + c * p[1]) for p in pts]


def placer(pts, cx, cy):
    """Translate les points pour que le centre de leur boîte soit en (cx ; cy)."""
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    dx, dy = cx - (min(xs) + max(xs)) / 2, cy - (min(ys) + max(ys)) / 2
    return [(p[0] + dx, p[1] + dy) for p in pts]


def triangle_cotes(a, b, c):
    """Triangle PQR avec PQ = a, PR = b, QR = c : P = (0 ; 0), Q sur l'axe, R au-dessus."""
    a, b, c = float(a), float(b), float(c)
    x = (a * a + b * b - c * c) / (2 * a)
    return (0.0, 0.0), (a, 0.0), (x, (b * b - x * x) ** 0.5)


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Petits outils de dessin (coordonnées en cm)
# ---------------------------------------------------------------------------
def point(t, P, coul="otInk", r=1.9):
    t.append(rf"\fill[{coul}] {c2(P)} circle ({r}pt);")


def etiq(t, P, texte, ancre, coul="otInk", police=MATH, fond=True):
    f = ", fill=white" if fond else ""
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{f}] at {c2(P)} {{{texte}}};")


def ancre_vers(d):
    """Ancre d'une étiquette posée dans la direction d (l'étiquette s'éloigne du point)."""
    a = degrees(atan2(d[1], d[0])) % 360
    noms = ["west", "south west", "south", "south east", "east", "north east", "north", "north west"]
    return noms[int(((a + 22.5) % 360) // 45)]


def nom(t, P, G, texte, r=0.1, coul="otInk"):
    """Nom du point P, posé à l'opposé du point G (centre de la figure)."""
    d = unite(vec(G, P))
    etiq(t, plus(P, d, r), f"${texte}$", ancre_vers(d), coul=coul, fond=False)


def longueur(t, P, Q, G, texte, coul="otInk", r=0.1, police=MATH, glisse=0.0):
    """Longueur écrite au milieu de [PQ], du côté opposé au point G."""
    M = bary(P, Q, 0.5 + glisse)
    d = unite(vec(P, Q))
    n = (-d[1], d[0])
    if (G[0] - M[0]) * n[0] + (G[1] - M[1]) * n[1] > 0:
        n = (-n[0], -n[1])
    etiq(t, plus(M, n, r), texte, ancre_vers(n), coul=coul, police=police, fond=False)


def trait(t, P, Q, style):
    t.append(rf"\draw[{style}] {c2(P)} -- {c2(Q)};")


def poly(t, pts, style, remplir=None):
    chemin = " -- ".join(c2(p) for p in pts) + " -- cycle"
    if remplir:
        t.append(rf"\fill[{remplir}] {chemin};")
    if style:
        t.append(rf"\draw[{style}, line join=round] {chemin};")


def droit(t, V, P, Q, c=0.2, coul="otInk"):
    """Marque d'angle droit au sommet V du triangle VPQ."""
    u1, u2 = unite(vec(V, P)), unite(vec(V, Q))
    A = plus(V, u1, c)
    B = plus(A, u2, c)
    C = plus(V, u2, c)
    t.append(rf"\draw[{coul}, line width=0.75pt] {c2(A)} -- {c2(B)} -- {c2(C)};")


def legende(t, x, y, lignes, police=MATH, ancre="north west", ecart=0.55):
    """Lignes de texte (couleur, texte) sous ou à côté d'une figure."""
    for k, (coul, texte) in enumerate(lignes):
        t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=0pt] at ({f2(x)},{f2(y - k * ecart)}) {{{texte}}};")


def hachures_mur(t, P, Q, cote=-1, pas=0.22, long=0.18):
    """Mur [PQ] (vertical) : trait épais et hachures du côté cote (−1 : à gauche, +1 : à droite)."""
    trait(t, P, Q, f"otInk, line width={EPC}pt")
    y = min(P[1], Q[1]) + 0.05
    while y < max(P[1], Q[1]) - 0.05:
        t.append(rf"\draw[otMuted, line width=0.5pt] ({f2(P[0])},{f2(y)}) -- ({f2(P[0] + cote * long)},{f2(y - long)});")
        y += pas


def hachures_sol(t, x0, x1, y, pas=0.22, long=0.18):
    trait(t, (x0, y), (x1, y), f"otInk, line width={EPC}pt")
    x = x0 + 0.05
    while x < x1 - 0.05:
        t.append(rf"\draw[otMuted, line width=0.5pt] ({f2(x)},{f2(y)}) -- ({f2(x - long)},{f2(y - long)});")
        x += pas


def cote_fleche(t, P, Q, texte, decal, coul="otInk", police=TXT):
    """Cotation : flèche double parallèle à [PQ], décalée de decal (vecteur), avec son texte au milieu."""
    P2, Q2 = plus(P, decal), plus(Q, decal)
    t.append(rf"\draw[{coul}, line width=0.6pt, {{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] {c2(P2)} -- {c2(Q2)};")
    t.append(rf"\draw[otMuted, line width=0.4pt] {c2(P)} -- {c2(plus(P, decal, 1.15))};")
    t.append(rf"\draw[otMuted, line width=0.4pt] {c2(Q)} -- {c2(plus(Q, decal, 1.15))};")
    etiq(t, milieu(P2, Q2), texte, ancre_vers(decal), coul=coul, police=police, fond=True)


# ---------------------------------------------------------------------------
# Exercice 1 : calculer une longueur
# ---------------------------------------------------------------------------
def ex1_abc(s, cx=0.0, cy=0.0):
    """ABC rectangle en A : B à droite de A, C au-dessus."""
    A, B, C = (0.0, 0.0), (float(EX1_ABC["AB"]) * s, 0.0), (0.0, float(EX1_ABC["AC"]) * s)
    return placer([A, B, C], cx, cy)


def ex1_efg(s, cx=0.0, cy=0.0):
    """EFG rectangle en F : G à droite de F, E au-dessus."""
    fg = sqrt(float(EX1_EFG["EG"] ** 2 - EX1_EFG["EF"] ** 2))
    Fp, G, E = (0.0, 0.0), (fg * s, 0.0), (0.0, float(EX1_EFG["EF"]) * s)
    E, Fp, G = placer([E, Fp, G], cx, cy)
    return E, Fp, G


def ex1_rst(s, cx=0.0, cy=0.0):
    """RST rectangle en S : S en bas à droite, R au-dessus, T à gauche."""
    S, R, T = (0.0, 0.0), (0.0, float(EX1_RST["RS"]) * s), (-float(EX1_RST["ST"]) * s, 0.0)
    R, S, T = placer([R, S, T], cx, cy)
    return R, S, T


def ex1_klm(s, cx=0.0, cy=0.0):
    """KLM rectangle en L, tourné de 25° (l'angle droit se reconnaît dans toutes les positions)."""
    lm = sqrt(float(EX1_KLM["KM"] ** 2 - EX1_KLM["KL"] ** 2))
    L, K, M = (0.0, 0.0), (float(EX1_KLM["KL"]) * s, 0.0), (0.0, lm * s)
    K, L, M = placer(tourner([K, L, M], 25), cx, cy)
    return K, L, M


def tri_dessin(t, V, P, Q, noms, cotes, remplir=CIEL, hyp_coul=None):
    """Triangle rectangle en V ; noms = (nom de V, de P, de Q) ; cotes = {(i, j): (texte, couleur)} avec 0 = V, 1 = P, 2 = Q."""
    pts = (V, P, Q)
    G = centre(V, P, Q)
    poly(t, pts, f"otNavy, line width={EP + 0.2}pt", remplir=remplir)
    if hyp_coul:
        trait(t, P, Q, f"{hyp_coul}, line width={EPC}pt")
    droit(t, V, P, Q)
    for X, n in zip(pts, noms):
        point(t, X)
        nom(t, X, G, n)
    for (i, j), (texte, coul) in cotes.items():
        longueur(t, pts[i], pts[j], G, texte, coul=coul)
    return G


def ex1_enonce():
    t = debut()
    A, B, C = ex1_abc(0.3, 1.9, 4.75)
    tri_dessin(t, A, B, C, "ABC", {(0, 1): ("$6$", "otInk"), (0, 2): ("$8$", "otInk"), (1, 2): ("$?$", "otRed")})
    E, Fp, G = ex1_efg(0.27, 6.65, 4.6)
    tri_dessin(t, Fp, G, E, "FGE", {(0, 2): ("$5$", "otInk"), (1, 2): ("$13$", "otInk"), (0, 1): ("$?$", "otRed")})
    R, S, T = ex1_rst(0.38, 1.9, 1.45)
    tri_dessin(t, S, R, T, "SRT", {(0, 1): ("$4$", "otInk"), (0, 2): ("$7$", "otInk"), (1, 2): ("$?$", "otRed")})
    K, L, M = ex1_klm(0.3, 6.65, 1.45)
    tri_dessin(t, L, K, M, "LKM", {(0, 1): ("$6$", "otInk"), (1, 2): ("$9$", "otInk"), (0, 2): ("$?$", "otRed")})
    for (x, y, texte) in ((1.9, 3.05, "rectangle en $A$"), (6.65, 3.05, "rectangle en $F$"),
                          (1.9, -0.25, "rectangle en $S$"), (6.65, -0.25, "rectangle en $L$")):
        etiq(t, (x, y), texte, "north", coul="otMuted", police=TXT, fond=False)
    etiq(t, (4.3, -0.85), "longueurs en cm ; échelles différentes", "north", coul="otMuted", police=PETIT, fond=False)
    return fin(t)


def ex1_carres():
    """Q1 : les carrés construits sur les trois côtés du triangle 6 - 8 - 10 (aires 36, 64, 100)."""
    s = 0.18
    A, B, C = (0.0, 0.0), (6 * s, 0.0), (0.0, 8 * s)
    t = debut()
    n = (8 * s, 6 * s)                                    # vecteur normal à [BC], vers l'extérieur, de longueur BC
    carres = [([A, B, plus(B, (0, -6 * s)), plus(A, (0, -6 * s))], "otNavy", "otNavy!12", "36"),
              ([A, C, plus(C, (-8 * s, 0)), plus(A, (-8 * s, 0))], "otGreenDark", "otGreen!20", "64"),
              ([B, C, plus(C, n), plus(B, n)], ORANGE, "otOrange!18", "100")]
    for pts, coul, fond, aire in carres:
        poly(t, pts, f"{coul}, line width=1pt", remplir=fond)
        etiq(t, centre(*pts), f"${aire}$", "center", coul=coul, police=GRAND, fond=False)
    poly(t, [A, B, C], f"otInk, line width={EPC}pt", remplir="white")
    droit(t, A, B, C, c=0.16)
    G = centre(A, B, C)
    for X, nm in ((A, "A"), (B, "B"), (C, "C")):
        point(t, X)
    etiq(t, plus(A, (-0.08, -0.08)), "$A$", "north east", fond=True)
    etiq(t, plus(B, (0.1, -0.05)), "$B$", "north west", fond=False)
    etiq(t, plus(C, (-0.08, 0.08)), "$C$", "south east", fond=False)
    legende(t, 2.95, 2.6, [("otNavy", r"$AB^2 = 6^2 = 36$"), ("otGreenDark", r"$AC^2 = 8^2 = 64$"),
                           (ORANGE, r"$BC^2 = 36 + 64 = 100$"), ("otRed", r"$BC = \sqrt{100} = 10$ cm")], ecart=0.62)
    legende(t, 2.95, -0.05, [("otMuted", "aires en cm²")], police=PETIT)
    return fin(t)


def ex1_q2():
    E, Fp, G = ex1_efg(0.3, 1.9, 1.1)
    t = debut()
    tri_dessin(t, Fp, G, E, "FGE", {(0, 2): ("$5$", "otInk"), (1, 2): ("$13$", ORANGE), (0, 1): ("$12$", "otRed")}, hyp_coul=ORANGE)
    legende(t, 4.35, 2.35, [(ORANGE, r"hypoténuse : $EG$"), ("otInk", r"$FG^2 = EG^2 - EF^2$"),
                            ("otInk", r"$FG^2 = 169 - 25 = 144$"), ("otRed", r"$FG = \sqrt{144} = 12$ cm")], ecart=0.62)
    return fin(t)


def ex1_q3():
    R, S, T = ex1_rst(0.42, 1.65, 1.1)
    t = debut()
    tri_dessin(t, S, R, T, "SRT", {(0, 1): ("$4$", "otInk"), (0, 2): ("$7$", "otInk"), (1, 2): (r"$\approx 8{,}1$", "otRed")}, hyp_coul=ORANGE)
    legende(t, 3.75, 2.25, [("otInk", r"$RT^2 = RS^2 + ST^2$"), ("otInk", r"$RT^2 = 4^2 + 7^2 = 16 + 49 = 65$"),
                            ("otRed", r"$RT = \sqrt{65} \approx 8{,}1$ cm")], ecart=0.66)
    return fin(t)


def ex1_q4():
    K, L, M = ex1_klm(0.32, 1.6, 1.35)
    t = debut()
    tri_dessin(t, L, K, M, "LKM", {(0, 1): ("$6$", "otInk"), (1, 2): ("$9$", ORANGE), (0, 2): (r"$\approx 6{,}7$", "otRed")}, hyp_coul=ORANGE)
    legende(t, 3.75, 2.5, [("otInk", r"$LM^2 = KM^2 - KL^2$"), ("otInk", r"$LM^2 = 9^2 - 6^2 = 81 - 36 = 45$"),
                           ("otRed", r"$LM = \sqrt{45} \approx 6{,}7$ cm")], ecart=0.66)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : la réciproque (le triangle est-il rectangle ?)
# ---------------------------------------------------------------------------
def ex2_def(s, cx=0.0, cy=0.0):
    """D, E, F avec [DF] (le plus long côté) horizontal."""
    D, Fp, E = triangle_cotes(EX2_DEF["DF"], EX2_DEF["DE"], EX2_DEF["EF"])
    D, E, Fp = placer([(s * p[0], s * p[1]) for p in (D, E, Fp)], cx, cy)
    return D, E, Fp


def ex2_ghi(s, cx=0.0, cy=0.0):
    G, I, H = triangle_cotes(EX2_GHI["GI"], EX2_GHI["GH"], EX2_GHI["HI"])
    G, H, I = placer([(s * p[0], s * p[1]) for p in (G, H, I)], cx, cy)
    return G, H, I


def ex2_jkl(s, cx=0.0, cy=0.0):
    J, L, K = triangle_cotes(EX2_JKL["JL"], EX2_JKL["JK"], EX2_JKL["KL"])
    J, K, L = placer([(s * p[0], s * p[1]) for p in (J, K, L)], cx, cy)
    return J, K, L


def tri_quelconque(t, pts, noms, cotes, remplir=CIEL, style=None):
    G = centre(*pts)
    poly(t, pts, style or f"otNavy, line width={EP + 0.2}pt", remplir=remplir)
    for X, n in zip(pts, noms):
        point(t, X)
        nom(t, X, G, n)
    for (i, j), (texte, coul) in cotes.items():
        longueur(t, pts[i], pts[j], G, texte, coul=coul)
    return G


def num(x):
    """Nombre écrit à la française pour un schéma : 2,1 ; 17."""
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator)
    return f"{float(x):.2f}".rstrip("0").rstrip(".").replace(".", "{,}")


def ex2_enonce_triangles():
    t = debut()
    D, E, Fp = ex2_def(0.12, 1.1, 0.85)
    tri_quelconque(t, (D, E, Fp), "DEF", {(0, 1): (f"${num(EX2_DEF['DE'])}$", "otInk"), (1, 2): (f"${num(EX2_DEF['EF'])}$", "otInk"),
                                          (0, 2): (f"${num(EX2_DEF['DF'])}$", "otInk")})
    G, H, I = ex2_ghi(0.185, 4.1, 0.85)
    tri_quelconque(t, (G, H, I), "GHI", {(0, 1): (f"${num(EX2_GHI['GH'])}$", "otInk"), (1, 2): (f"${num(EX2_GHI['HI'])}$", "otInk"),
                                         (0, 2): (f"${num(EX2_GHI['GI'])}$", "otInk")})
    J, K, L = ex2_jkl(0.7, 7.1, 0.85)
    tri_quelconque(t, (J, K, L), "JKL", {(0, 1): (f"${num(EX2_JKL['JK'])}$", "otInk"), (1, 2): (f"${num(EX2_JKL['KL'])}$", "otInk"),
                                         (0, 2): (f"${num(EX2_JKL['JL'])}$", "otInk")})
    legende(t, 4.1, -0.35, [("otMuted", "longueurs en cm ; échelles différentes"), ("otMuted", "à l’œil, on ne peut pas conclure")],
            police=PETIT, ancre="north", ecart=0.4)
    return fin(t)


def ex2_etagere_points(s=0.03):
    """A : point d'attache de l'étagère sur le mur ; M sur le mur, sous A ; N sur l'étagère."""
    A = (0.0, float(EX2_ETAGERE["AM"]) * s + 0.4)
    M = (0.0, 0.4)
    N = (float(EX2_ETAGERE["AN"]) * s, A[1])
    return A, M, N


def ex2_etagere(corrige=False):
    A, M, N = ex2_etagere_points()
    t = debut()
    hachures_mur(t, (0.0, -0.1), (0.0, A[1] + 0.9), cote=-1)
    t.append(rf"\fill[otOrange!35] ({f2(0)},{f2(A[1])}) rectangle ({f2(3.3)},{f2(A[1] + 0.16)});")
    t.append(rf"\draw[{ORANGE}, line width=0.8pt] ({f2(0)},{f2(A[1])}) rectangle ({f2(3.3)},{f2(A[1] + 0.16)});")
    etiq(t, (1.65, A[1] + 0.22), "étagère", "south", coul=ORANGE, police=PETIT, fond=False)
    etiq(t, (-0.3, -0.32), "mur", "north", coul="otMuted", police=PETIT, fond=False)
    trait(t, M, N, "otNavy, line width=1pt, dash pattern=on 4pt off 2.5pt")
    if corrige:
        droit(t, A, M, N, c=0.22, coul="otRed")
    for X in (A, M, N):
        point(t, X)
    etiq(t, plus(A, (-0.32, 0.02)), "$A$", "east", fond=True)
    etiq(t, plus(M, (-0.32, 0.0)), "$M$", "east", fond=True)
    etiq(t, plus(N, (0.0, -0.12)), "$N$", "north", fond=False)
    etiq(t, (0.1, A[1] - 0.75), r"$60$ cm", "west", police=TXT, fond=False)
    etiq(t, ((A[0] + N[0]) / 2 - 0.25, A[1] - 0.1), r"$80$ cm", "north", police=TXT, fond=False)
    longueur(t, M, N, A, r"$1$ m", coul="otNavy", police=TXT)
    if corrige:
        legende(t, 3.65, A[1] + 0.35, [("otInk", r"$MN = 100$ cm $= 1$ m"), ("otInk", r"$MN^2 = 100^2 = 10\,000$"),
                                       ("otInk", r"$AM^2 + AN^2 = 60^2 + 80^2$"), ("otInk", r"$= 3\,600 + 6\,400 = 10\,000$"),
                                       ("otRed", "angle droit en $A$")], ecart=0.58)
    return fin(t)


def ex2_q1():
    D, E, Fp = ex2_def(0.2, 1.75, 1.0)
    t = debut()
    tri_quelconque(t, (D, E, Fp), "DEF", {(0, 1): ("$8$", "otInk"), (1, 2): ("$15$", "otInk"), (0, 2): ("$17$", ORANGE)})
    trait(t, D, Fp, f"{ORANGE}, line width={EPC}pt")
    droit(t, E, D, Fp, c=0.2, coul="otRed")
    legende(t, 3.95, 2.1, [(ORANGE, r"plus long côté : $DF$"), ("otInk", r"$DF^2 = 17^2 = 289$"),
                           ("otInk", r"$DE^2 + EF^2 = 64 + 225 = 289$"), ("otRed", r"rectangle en $E$")], ecart=0.6)
    return fin(t)


def ex2_ghi_angle_droit(G, H, I):
    """I′ : point tel que HI′ = HI et (HI′) ⊥ (HG), du côté de I."""
    u = unite(vec(H, G))
    p = (-u[1], u[0])
    if p[0] * (I[0] - H[0]) + p[1] * (I[1] - H[1]) < 0:
        p = (-p[0], -p[1])
    return plus(H, p, hypot(*vec(H, I)))


def ex2_q2():
    G, H, I = ex2_ghi(0.27, 1.7, 1.0)
    Ip = ex2_ghi_angle_droit(G, H, I)
    t = debut()
    tri_quelconque(t, (G, H, I), "GHI", {(0, 1): ("$7$", "otInk"), (1, 2): ("$8$", "otInk"), (0, 2): ("$11$", ORANGE)})
    trait(t, G, I, f"{ORANGE}, line width={EPC}pt")
    trait(t, H, Ip, "otMuted, line width=0.8pt, dash pattern=on 3pt off 2pt")
    trait(t, G, Ip, "otMuted, line width=0.8pt, dash pattern=on 3pt off 2pt")
    droit(t, H, G, Ip, c=0.18, coul="otMuted")
    point(t, Ip, coul="otMuted")
    etiq(t, plus(Ip, (0.08, -0.1)), "$I'$", "north west", coul="otMuted", fond=False)
    legende(t, 3.75, 2.25, [("otInk", r"$GI^2 = 11^2 = 121$"), ("otInk", r"$GH^2 + HI^2 = 49 + 64 = 113$"),
                            ("otRed", r"$121 \neq 113$ : pas rectangle"), ("otMuted", r"pointillés : angle droit en $H$"),
                            ("otMuted", r"$GI' = \sqrt{113} \approx 10{,}6$")], ecart=0.58)
    return fin(t)


def ex2_q3():
    J, K, L = ex2_jkl(1.25, 1.85, 1.0)
    t = debut()
    tri_quelconque(t, (J, K, L), "JKL", {(0, 1): ("$2$", "otInk"), (1, 2): (r"$2{,}1$", "otInk"), (0, 2): (r"$2{,}9$", ORANGE)})
    trait(t, J, L, f"{ORANGE}, line width={EPC}pt")
    droit(t, K, J, L, c=0.2, coul="otRed")
    legende(t, 4.15, 2.1, [(ORANGE, r"plus long côté : $JL$"), ("otInk", r"$JL^2 = 2{,}9^2 = 8{,}41$"),
                           ("otInk", r"$JK^2 + KL^2 = 4 + 4{,}41 = 8{,}41$"), ("otRed", r"rectangle en $K$")], ecart=0.6)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : problèmes concrets (échelle, écran, terrain)
# ---------------------------------------------------------------------------
def ex3_echelle_points(s=0.7):
    """O : pied du mur ; P : pied de l'échelle ; S : haut de l'échelle, contre le mur."""
    O = (3.0, 0.0)
    P = (O[0] - float(EX3_ECHELLE["OP"]) * s, 0.0)
    h = sqrt(float(EX3_ECHELLE["PS"] ** 2 - EX3_ECHELLE["OP"] ** 2))
    S = (O[0], h * s)
    return O, P, S


def echelle_dessin(t, P, S):
    """Échelle : deux montants et des barreaux."""
    d = unite(vec(P, S))
    n = (-d[1], d[0])
    L = hypot(*vec(P, S))
    for e in (-0.07, 0.07):
        trait(t, plus(P, n, e), plus(S, n, e), f"{ORANGE}, line width=1.1pt")
    k = 0.3
    while k < L - 0.1:
        X = plus(P, d, k)
        trait(t, plus(X, n, -0.07), plus(X, n, 0.07), f"{ORANGE}, line width=0.8pt")
        k += 0.3


def ex3_echelle(corrige=False):
    O, P, S = ex3_echelle_points()
    t = debut()
    hachures_sol(t, P[0] - 0.7, O[0] + 0.05, 0.0)
    hachures_mur(t, (O[0], 0.0), (O[0], S[1] + 0.5), cote=1)
    echelle_dessin(t, P, S)
    droit(t, O, P, S, c=0.2)
    for X in (O, P, S):
        point(t, X)
    etiq(t, plus(O, (0.3, -0.05)), "$O$", "north west", fond=True)
    etiq(t, plus(P, (-0.12, 0.06)), "$P$", "south east", fond=True)
    etiq(t, plus(S, (0.3, 0.0)), "$S$", "west", fond=True)
    G = centre(O, P, S)
    longueur(t, P, S, G, r"$5$ m", coul=ORANGE, r=0.16, police=TXT)
    cote_fleche(t, P, O, r"$1{,}4$ m", (0.0, -0.5))
    x_d = O[0] + 0.32                     # à droite des hachures du mur
    if corrige:
        trait(t, O, S, "otRed, line width=1.6pt")
        etiq(t, (x_d, S[1] / 2), r"$4{,}8$ m", "west", coul="otRed", police=TXT, fond=True)
        legende(t, x_d + 1.2, S[1] + 0.2, [("otInk", r"$OS^2 = PS^2 - OP^2$"), ("otInk", r"$OS^2 = 5^2 - 1{,}4^2$"),
                                           ("otInk", r"$OS^2 = 25 - 1{,}96 = 23{,}04$"), ("otRed", r"$OS = \sqrt{23{,}04} = 4{,}8$ m")], ecart=0.62)
    else:
        etiq(t, (x_d, S[1] / 2), r"$OS = \,?$", "west", coul="otRed", police=MATH, fond=True)
        legende(t, x_d + 1.45, S[1] - 0.6, [("otMuted", "le mur est"), ("otMuted", "perpendiculaire"), ("otMuted", "au sol")], police=TXT, ecart=0.45)
    return fin(t)


def ex3_ecran_points(s=0.04):
    A = (0.0, 0.0)
    B = (float(EX3_ECRAN["AB"]) * s, 0.0)
    C = (B[0], float(EX3_ECRAN["BC"]) * s)
    D = (0.0, C[1])
    return A, B, C, D


def ex3_ecran(corrige=False):
    A, B, C, D = ex3_ecran_points()
    t = debut()
    # écran : surface claire, cadre sombre (sans remplissage noir, pour que les noms restent lisibles), pied
    t.append(rf"\fill[otSky] {c2(A)} rectangle {c2(C)};")
    t.append(rf"\draw[otInk, line width=2.6pt, rounded corners=1.5pt] {c2(A)} rectangle {c2(C)};")
    t.append(rf"\fill[otInk] ({f2(B[0] / 2 - 0.1)},{f2(-0.05)}) rectangle ({f2(B[0] / 2 + 0.1)},{f2(-0.32)});")
    t.append(rf"\fill[otInk, rounded corners=1pt] ({f2(B[0] / 2 - 0.7)},{f2(-0.4)}) rectangle ({f2(B[0] / 2 + 0.7)},{f2(-0.32)});")
    for X in (A, B, C, D):
        point(t, X, coul="otNavy", r=2.2)
    etiq(t, plus(A, (-0.08, -0.06)), "$A$", "north east", coul="otNavy", fond=False)
    etiq(t, plus(B, (0.08, -0.06)), "$B$", "north west", coul="otNavy", fond=False)
    etiq(t, plus(C, (0.08, 0.06)), "$C$", "south west", coul="otNavy", fond=False)
    etiq(t, plus(D, (-0.08, 0.06)), "$D$", "south east", coul="otNavy", fond=False)
    cote_fleche(t, A, B, r"$80$ cm", (0.0, -0.8))
    cote_fleche(t, A, D, r"$45$ cm", (-0.55, 0.0))
    x_l = C[0] + 0.5
    if corrige:
        trait(t, A, C, "otRed, line width=1.6pt")
        droit(t, B, A, C, c=0.18, coul="otNavy")
        etiq(t, plus(D, (0.18, -0.18)), r"$\approx 91{,}8$ cm", "north west", coul="otRed", police=TXT, fond=True)
        legende(t, x_l, C[1] - 0.12, [("otInk", r"$AC^2 = AB^2 + BC^2$"), ("otInk", r"$AC^2 = 6\,400 + 2\,025$"),
                                      ("otInk", r"$AC^2 = 8\,425$"), ("otRed", r"$AC = \sqrt{8\,425} \approx 91{,}8$ cm"),
                                      ("otRed", r"$91{,}8 \div 2{,}54 \approx 36$ pouces")], ecart=0.58)
    else:
        trait(t, A, C, "otRed, line width=1.1pt, dash pattern=on 4pt off 2.5pt")
        etiq(t, plus(D, (0.18, -0.18)), r"$AC = \,?$", "north west", coul="otRed", fond=True)
        legende(t, x_l, C[1] - 0.22, [("otMuted", "diagonale de l’écran :"), ("otMuted", r"de $A$ à $C$"),
                                     ("otMuted", r"$1$ pouce $= 2{,}54$ cm")], police=TXT, ecart=0.48)
    return fin(t)


def ex3_terrain_points(s=0.05):
    E = (0.0, 0.0)
    Fp = (float(EX3_TERRAIN["EF"]) * s, 0.0)
    G = (Fp[0], float(EX3_TERRAIN["FG"]) * s)
    H = (0.0, G[1])
    return E, Fp, G, H


def ex3_terrain(corrige=False):
    E, Fp, G, H = ex3_terrain_points()
    t = debut()
    poly(t, [E, Fp, G, H], "otGreenDark, line width=1pt", remplir=HERBE)
    droit(t, Fp, E, G, c=0.2)
    # chemin par les bords E → F → G (un peu à l'intérieur), raccourci E → G
    t.append(rf"\draw[{ORANGE}, line width=1.4pt, -{{Stealth[length=2.6mm]}}] ({f2(E[0] + 0.15)},{f2(0.15)}) -- ({f2(Fp[0] - 0.15)},{f2(0.15)}) -- ({f2(Fp[0] - 0.15)},{f2(G[1] - 0.15)});")
    coul_d = "otRed" if corrige else "otNavy"
    t.append(rf"\draw[{coul_d}, line width=1.4pt, dash pattern=on 5pt off 3pt, -{{Stealth[length=2.6mm]}}] {c2(plus(E, unite(vec(E, G)), 0.12))} -- {c2(plus(G, unite(vec(G, E)), 0.12))};")
    for X in (E, Fp, G, H):
        point(t, X)
    etiq(t, plus(E, (-0.06, -0.06)), "$E$", "north east", fond=False)
    etiq(t, plus(Fp, (0.06, -0.06)), "$F$", "north west", fond=False)
    etiq(t, plus(G, (0.06, 0.06)), "$G$", "south west", fond=False)
    etiq(t, plus(H, (-0.06, 0.06)), "$H$", "south east", fond=False)
    etiq(t, (Fp[0] / 2, -0.12), r"$120$ m", "north", police=TXT, fond=False)
    etiq(t, (Fp[0] + 0.12, G[1] / 2), r"$50$ m", "west", police=TXT, fond=False)
    M = milieu(E, G)
    if corrige:
        etiq(t, plus(M, (-0.1, 0.2)), r"$130$ m", "south east", coul="otRed", police=TXT, fond=True)
        legende(t, 0.0, -0.75, [("otInk", r"$EG^2 = 120^2 + 50^2 = 14\,400 + 2\,500 = 16\,900$"),
                                ("otRed", r"$EG = \sqrt{16\,900} = 130$ m"),
                                (ORANGE, r"par les bords : $EF + FG = 120 + 50 = 170$ m"),
                                ("otRed", r"gain : $170 - 130 = 40$ m")], ecart=0.58)
    else:
        etiq(t, plus(M, (-0.1, 0.2)), r"$?$", "south east", coul="otNavy", fond=True)
        legende(t, 0.0, -0.75, [(ORANGE, r"par les bords : de $E$ à $F$, puis de $F$ à $G$"),
                                ("otNavy", r"raccourci : tout droit de $E$ à $G$")], police=TXT, ecart=0.5)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : synthèse, le massif de fleurs ABCD
# ---------------------------------------------------------------------------
def ex4_points(s=0.27):
    """A en bas à gauche, B sur [AB] horizontal, D au-dessus de A (ABD rectangle en A) ;
    C du côté opposé à A par rapport à (BD), avec (BC) ⊥ (BD) et BC = 20."""
    ab, ad, bc = (float(EX4[k]) for k in ("AB", "AD", "BC"))
    A, B, D = (0.0, 0.0), (ab, 0.0), (0.0, ad)
    u = unite(vec(B, D))
    n = (u[1], -u[0])                     # perpendiculaire à (BD), du côté opposé à A
    if n[0] * (A[0] - B[0]) + n[1] * (A[1] - B[1]) > 0:
        n = (-n[0], -n[1])
    C = plus(B, n, bc)
    return [(s * p[0], s * p[1]) for p in (A, B, C, D)]


def ex4_base(t, fond=HERBE, diag="otMuted, line width=0.9pt, dash pattern=on 4pt off 2.5pt", cotes=True, angle_b=False):
    A, B, C, D = ex4_points()
    G = centre(A, B, C, D)
    poly(t, [A, B, C, D], "otGreenDark, line width=1.1pt", remplir=fond)
    if diag:
        trait(t, B, D, diag)
    droit(t, A, B, D, c=0.2)
    if angle_b:
        droit(t, B, D, C, c=0.2, coul="otRed")
    for X, n in ((A, "A"), (B, "B"), (C, "C"), (D, "D")):
        point(t, X)
        nom(t, X, G, n)
    if cotes:
        longueur(t, A, B, G, r"$9$ m", police=TXT)
        longueur(t, A, D, G, r"$12$ m", police=TXT)
        longueur(t, B, C, G, r"$20$ m", police=TXT)
        longueur(t, C, D, G, r"$25$ m", police=TXT)
    return A, B, C, D, G


def ex4_enonce():
    t = debut()
    ex4_base(t)
    etiq(t, (3.4, -0.72), r"massif de fleurs $ABCD$ ; $[BD]$ le partage en deux", "north", coul="otMuted", police=PETIT, fond=False)
    return fin(t)


def ex4_q1():
    t = debut()
    A, B, C, D, G = ex4_base(t, diag=None)
    poly(t, [A, B, D], f"otNavy, line width={EP + 0.2}pt", remplir="otNavy!14")
    trait(t, B, D, "otRed, line width=1.6pt")
    longueur(t, B, D, A, r"$15$ m", coul="otRed", police=TXT)
    legende(t, 0.0, -0.7, [("otInk", r"$BD^2 = AB^2 + AD^2$"), ("otInk", r"$BD^2 = 9^2 + 12^2 = 81 + 144 = 225$"),
                           ("otRed", r"$BD = \sqrt{225} = 15$ m")], ecart=0.6)
    return fin(t)


def ex4_q2():
    t = debut()
    A, B, C, D, G = ex4_base(t, diag=None, angle_b=True)
    poly(t, [B, C, D], f"otNavy, line width={EP + 0.2}pt", remplir="otOrange!18")
    trait(t, C, D, f"{ORANGE}, line width={EPC}pt")
    trait(t, B, D, "otNavy, line width=1.2pt")
    longueur(t, B, D, C, r"$15$ m", coul="otNavy", police=TXT)
    legende(t, 0.0, -0.7, [(ORANGE, r"plus long côté de $BCD$ : $CD$"), ("otInk", r"$CD^2 = 25^2 = 625$"),
                           ("otInk", r"$BD^2 + BC^2 = 225 + 400 = 625$"), ("otRed", r"$BCD$ est rectangle en $B$")], ecart=0.6)
    return fin(t)


def ex4_q3():
    t = debut()
    A, B, C, D, G = ex4_base(t, fond=HERBE)
    poly(t, [A, B, C, D], f"{ORANGE}, line width=2.2pt")
    legende(t, 0.0, -0.7, [(ORANGE, r"bordure : $AB + BC + CD + DA$"), (ORANGE, r"$= 9 + 20 + 25 + 12 = 66$ m"),
                           ("otMuted", r"la diagonale $[BD]$ n’est pas sur le bord"),
                           ("otRed", r"$66 \div 10 = 6{,}6$ : il faut $7$ rouleaux")], ecart=0.6)
    return fin(t)


def ex4_q4():
    t = debut()
    A, B, C, D, G = ex4_base(t, fond=None, diag="otInk, line width=1.1pt")
    poly(t, [A, B, D], None, remplir="otNavy!16")
    poly(t, [B, C, D], None, remplir="otOrange!20")
    poly(t, [A, B, C, D], "otGreenDark, line width=1.1pt")
    trait(t, B, D, "otInk, line width=1.1pt")
    etiq(t, centre(A, B, D), r"$54$", "center", coul="otNavy", police=GRAND, fond=False)
    etiq(t, centre(B, C, D), r"$150$", "center", coul=ORANGE, police=GRAND, fond=False)
    legende(t, 0.0, -0.7, [("otNavy", r"$ABD$ : $\dfrac{9 \times 12}{2} = 54$ m²"), (ORANGE, r"$BCD$ : $\dfrac{15 \times 20}{2} = 150$ m²"),
                           ("otRed", r"aire du massif : $54 + 150 = 204$ m²")], ecart=1.0)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Théorème de Pythagore};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 4e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Calculer une longueur", "Réciproque : rectangle ?", "Échelle, écran, terrain", "Problème de synthèse"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # triangle 3 - 4 - 5 et ses trois carrés
    s = 0.26
    A = (6.8, 1.75)
    B, C = plus(A, (4 * s, 0)), plus(A, (0, 3 * s))
    n = (3 * s, 4 * s)
    for pts, coul, fond in (([A, B, plus(B, (0, -4 * s)), plus(A, (0, -4 * s))], "otNavy", "otNavy!12"),
                            ([A, C, plus(C, (-3 * s, 0)), plus(A, (-3 * s, 0))], "otGreenDark", "otGreen!20"),
                            ([B, C, plus(C, n), plus(B, n)], ORANGE, "otOrange!18")):
        poly(t, pts, f"{coul}, line width=1pt", remplir=fond)
    poly(t, [A, B, C], "otInk, line width=1.4pt", remplir="white")
    droit(t, A, B, C, c=0.14)
    t.append(r"\node[anchor=south, text=otNavy, inner sep=0pt, font=\fontsize{12.5}{15}\selectfont] at (6.75,4.15) {$a^2 + b^2 = c^2$};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "quatre-triangles-rectangles-abc-efg-rst-klm-longueur-a-calculer": ex1_enonce(),
    "carres-construits-sur-les-cotes-36-plus-64-egale-100": ex1_carres(),
    "cote-de-l-angle-droit-fg-egal-12-cm-hypotenuse-13-cm": ex1_q2(),
    "hypotenuse-rt-racine-de-65-environ-8-1-cm": ex1_q3(),
    "cote-lm-racine-de-45-environ-6-7-cm-triangle-tourne": ex1_q4(),
    "trois-triangles-def-ghi-jkl-sont-ils-rectangles": ex2_enonce_triangles(),
    "etagere-fixee-au-mur-60-cm-80-cm-et-1-m": ex2_etagere(),
    "reciproque-de-pythagore-triangle-def-rectangle-en-e": ex2_q1(),
    "triangle-ghi-pas-rectangle-121-different-de-113": ex2_q2(),
    "triangle-jkl-rectangle-en-k-8-41-egal-4-plus-4-41": ex2_q3(),
    "etagere-perpendiculaire-au-mur-60-80-100-cm": ex2_etagere(corrige=True),
    "echelle-de-5-m-contre-un-mur-pied-a-1-4-m": ex3_echelle(),
    "ecran-de-television-80-cm-sur-45-cm-diagonale": ex3_ecran(),
    "terrain-rectangulaire-120-m-sur-50-m-raccourci-en-diagonale": ex3_terrain(),
    "hauteur-atteinte-par-l-echelle-4-8-m": ex3_echelle(corrige=True),
    "diagonale-de-l-ecran-91-8-cm-soit-36-pouces": ex3_ecran(corrige=True),
    "diagonale-du-terrain-130-m-gain-de-40-m": ex3_terrain(corrige=True),
    "massif-de-fleurs-abcd-triangle-abd-rectangle-en-a": ex4_enonce(),
    "diagonale-bd-egale-15-m-dans-le-triangle-abd": ex4_q1(),
    "triangle-bcd-rectangle-en-b-625-egal-225-plus-400": ex4_q2(),
    "perimetre-du-massif-66-m-7-rouleaux-de-bordure": ex4_q3(),
    "aire-du-massif-54-plus-150-egale-204-m2": ex4_q4(),
    "carte-exercices-pythagore-4e": carte(),
}
