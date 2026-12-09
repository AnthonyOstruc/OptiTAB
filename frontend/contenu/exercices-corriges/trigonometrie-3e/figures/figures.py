# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de trigonométrie (3e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/trigonometrie-3e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Toutes
les figures sont tracées À L'ÉCHELLE à partir des données ci-dessous : les
angles droits sont droits, les angles annoncés ont la bonne mesure et les
longueurs sont proportionnelles à celles de l'énoncé (la tyrolienne aussi :
elle paraît plate parce qu'elle l'est, 12 m de dénivelé pour 75 m).
../verifier.py relit ces données et les compare à la page.

La page a 4 exercices : ex1_* (calculer une longueur), ex2_* (calculer un
angle), ex3_* (problèmes concrets) et ex4_* (type brevet : la tyrolienne).
"""
from fractions import Fraction as F
from math import atan, atan2, cos, degrees, hypot, radians, sin, sqrt, tan, acos, asin

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
MATH = r"\fontsize{11}{13}\selectfont"
CIEL = "otSky"
HYP = "otOrange!85!black"   # hypoténuse
ADJ = "otGreenDark"         # côté adjacent à l'angle
OPP = "otNavy"              # côté opposé à l'angle
EP = 0.9
EPC = 1.6

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py) ; longueurs en cm ou en m, angles en degrés
# ---------------------------------------------------------------------------
EX1_ABC = {"BC": F(12), "angle": 40}          # rectangle en A, angle en B ; AB cherché (cosinus)
EX1_DEF = {"DF": F("7.5"), "angle": 28}       # rectangle en E, angle en D ; EF cherché (sinus)
EX1_GHI = {"GH": F(6), "angle": 52}           # rectangle en H, angle en G ; HI cherché (tangente)
EX1_KLM = {"KL": F("4.8"), "angle": 33}       # rectangle en L, angle en K ; KM cherché (hypoténuse)
EX2_PQR = {"PQ": F(5), "PR": F(9)}            # rectangle en Q ; angle QPR cherché (cosinus)
EX2_STU = {"TU": F("3.5"), "SU": F(6)}        # rectangle en T ; angle TSU cherché (sinus)
EX2_VWX = {"VW": F(8), "WX": F(5)}            # rectangle en W ; angle WVX cherché (tangente)
EX2_EFG = {"EG": F("4.8"), "FG": F("5.5")}   # rectangle en G ; EF puis angle FEG
EX3_ECHELLE = {"PH": F("4.5"), "angle": 70}   # m : P pied de l'échelle, H haut, M pied du mur
EX3_ARBRE = {"OA": F(18), "angle": 37, "yeux": F("1.6")}   # m : O œil, A sur l'arbre, S sommet
EX3_RAMPE = {"RT": F("3.2"), "TU": F("1.1")}  # m : R bas de la rampe, T haut, U pied de la verticale
EX3_TOIT = {"KL": F(9), "angle": 30}          # m : K, L bas des pans, N faîtage, I milieu de [KL]
EX4 = {"depart": F(14), "arrivee": F(2), "HA": F(75), "nouvel_angle": 6}   # m ; la tyrolienne
EX4_PENTE = (5, 12)                           # pente permise par le règlement, en %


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
    return (P[0] + k * (Q[0] - P[0]), P[1] + k * (Q[1] - P[1]))


def milieu(P, Q):
    return bary(P, Q, 0.5)


def centre(*pts):
    return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))


def tourner(pts, ang):
    c, s = cos(radians(ang)), sin(radians(ang))
    return [(c * p[0] - s * p[1], s * p[0] + c * p[1]) for p in pts]


def boite(pts):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return min(xs), min(ys), max(xs), max(ys)


def placer(pts, cx, cy):
    """Translate les points pour que le centre de leur boîte soit en (cx ; cy)."""
    x0, y0, x1, y1 = boite(pts)
    dx, dy = cx - (x0 + x1) / 2, cy - (y0 + y1) / 2
    return [(p[0] + dx, p[1] + dy) for p in pts]


def coin(pts, x, y):
    """Translate les points pour que le coin bas-gauche de leur boîte soit en (x ; y)."""
    x0, y0, _, _ = boite(pts)
    return [(p[0] + x - x0, p[1] + y - y0) for p in pts]


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def point(t, P, coul="otInk", r=1.9):
    t.append(rf"\fill[{coul}] {c2(P)} circle ({r}pt);")


def etiq(t, P, texte, ancre, coul="otInk", police=MATH, fond=False):
    f = ", fill=white" if fond else ""
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{f}] at {c2(P)} {{{texte}}};")


def ancre_vers(d):
    a = degrees(atan2(d[1], d[0])) % 360
    noms = ["west", "south west", "south", "south east", "east", "north east", "north", "north west"]
    return noms[int(((a + 22.5) % 360) // 45)]


def nom(t, P, G, texte, r=0.1, coul="otInk"):
    """Nom du point P, posé à l'opposé du point G (centre de la figure)."""
    d = unite(vec(G, P))
    etiq(t, plus(P, d, r), f"${texte}$", ancre_vers(d), coul=coul)


def longueur(t, P, Q, G, texte, coul="otInk", r=0.1, police=MATH):
    """Longueur écrite au milieu de [PQ], du côté opposé au point G."""
    M = milieu(P, Q)
    d = unite(vec(P, Q))
    n = (-d[1], d[0])
    if (G[0] - M[0]) * n[0] + (G[1] - M[1]) * n[1] > 0:
        n = (-n[0], -n[1])
    etiq(t, plus(M, n, r), texte, ancre_vers(n), coul=coul, police=police)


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


def direction(P, Q):
    return degrees(atan2(Q[1] - P[1], Q[0] - P[0])) % 360


def bissectrice(V, P, Q):
    """Vecteur unitaire de la bissectrice de l'angle PVQ."""
    u, v = unite(vec(V, P)), unite(vec(V, Q))
    return unite((u[0] + v[0], u[1] + v[1]))


def arc(t, V, P, Q, r, coul, texte=None, rt=None, ancre=None, pos=None):
    """Arc de l'angle PVQ (le plus petit des deux), rempli, et sa mesure le long de la bissectrice
    (à la distance rt de V) ou au point pos."""
    a1, a2 = direction(V, P), direction(V, Q)
    if (a2 - a1) % 360 > 180:
        a1, a2 = a2, a1
    a2 = a1 + (a2 - a1) % 360
    debut_ = plus(V, (cos(radians(a1)), sin(radians(a1))), r)
    t.append(rf"\fill[{coul}!14] {c2(V)} -- {c2(debut_)} arc[start angle={a1:.3f}, end angle={a2:.3f}, radius={r:.3f}] -- cycle;")
    t.append(rf"\draw[{coul}, line width=0.9pt] {c2(debut_)} arc[start angle={a1:.3f}, end angle={a2:.3f}, radius={r:.3f}];")
    if texte:
        d = bissectrice(V, P, Q)
        X = pos or plus(V, d, rt or r + 0.12)
        etiq(t, X, texte, ancre or ancre_vers(d), coul=coul)


PAS, PAS_FRAC = 0.58, 1.02


def haut_legende(lignes):
    return sum(PAS_FRAC if r"\dfrac" in texte else PAS for _, texte in lignes)


def legende(t, x, y, lignes, police=MATH):
    """Lignes (couleur, texte) empilées à partir de (x ; y), coin haut-gauche ; renvoie le bas."""
    for coul, texte in lignes:
        t.append(rf"\node[anchor=north west, text={coul}, font={police}, inner sep=0pt] at ({f2(x)},{f2(y)}) {{{texte}}};")
        y -= PAS_FRAC if r"\dfrac" in texte else PAS
    return y


def note(t, x, y, texte="longueurs en cm"):
    etiq(t, (x, y), texte, "north west", coul="otMuted", police=PETIT)


def sol(t, x0, x1, y, pas=0.22, long=0.16):
    trait(t, (x0, y), (x1, y), f"otInk, line width={EPC}pt")
    x = x0 + 0.18
    while x < x1 - 0.02:
        t.append(rf"\draw[otMuted, line width=0.5pt] ({f2(x)},{f2(y)}) -- ({f2(x - long)},{f2(y - long)});")
        x += pas


def mur(t, x, y0, y1, pas=0.22, long=0.16):
    trait(t, (x, y0), (x, y1), f"otInk, line width={EPC}pt")
    y = y0 + 0.2
    while y < y1 - 0.02:
        t.append(rf"\draw[otMuted, line width=0.5pt] ({f2(x)},{f2(y)}) -- ({f2(x + long)},{f2(y - long)});")
        y += pas


def cote(t, P, Q, texte, decal, coul="otInk", police=TXT):
    """Cotation : flèche double parallèle à [PQ], décalée de decal (vecteur), texte au-delà de la flèche."""
    P2, Q2 = plus(P, decal), plus(Q, decal)
    t.append(rf"\draw[{coul}, line width=0.6pt, {{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] {c2(P2)} -- {c2(Q2)};")
    t.append(rf"\draw[otMuted, line width=0.4pt] {c2(P)} -- {c2(plus(P, decal, 1.15))};")
    t.append(rf"\draw[otMuted, line width=0.4pt] {c2(Q)} -- {c2(plus(Q, decal, 1.15))};")
    etiq(t, milieu(P2, Q2), texte, ancre_vers(decal), coul=coul, police=police, fond=True)


def deg(v):
    return rf"${v}^{{\circ}}$"


def entier_ou(x):
    """6 → 6 ; 7,5 → 7{,}5 (données de l'énoncé)."""
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator)
    return f"{float(x):g}".replace(".", "{,}")


def tri(t, V, P, Q, noms, G=None):
    """Triangle rectangle en V (noms = noms de V, P, Q) ; renvoie son centre."""
    G = G or centre(V, P, Q)
    poly(t, (V, P, Q), f"otNavy, line width={EP + 0.2}pt", remplir=CIEL)
    droit(t, V, P, Q)
    for X, n in zip((V, P, Q), noms):
        point(t, X)
        nom(t, X, G, n)
    return G


def cotes_couleurs(t, V, S, autre):
    """Côtés colorés pour l'angle au sommet S : hypoténuse [S autre], adjacent [SV], opposé [V autre]."""
    trait(t, S, autre, f"{HYP}, line width={EPC}pt")
    trait(t, S, V, f"{ADJ}, line width={EPC}pt")
    trait(t, V, autre, f"{OPP}, line width={EPC}pt")
    for X in (V, S, autre):
        point(t, X)


def legende_a_droite(t, pts, x, lignes, notice=True):
    """Légende centrée verticalement sur la figure pts, à partir de l'abscisse x."""
    _, y0, _, y1 = boite(pts)
    h = haut_legende(lignes)
    bas = legende(t, x, (y0 + y1) / 2 + h / 2, lignes)
    if notice:
        note(t, x, bas - 0.02)


# ---------------------------------------------------------------------------
# Exercice 1 : calculer une longueur (points bruts, à placer ensuite)
# ---------------------------------------------------------------------------
def ex1_abc(s):
    """ABC rectangle en A, angle de 40° en B : A en bas à gauche, B à droite, C au-dessus de A."""
    a, bc = radians(EX1_ABC["angle"]), float(EX1_ABC["BC"]) * s
    return [(0.0, 0.0), (bc * cos(a), 0.0), (0.0, bc * sin(a))]


def ex1_def(s):
    """DEF rectangle en E, angle de 28° en D : D à gauche, E en bas à droite, F au-dessus de E."""
    a, df = radians(EX1_DEF["angle"]), float(EX1_DEF["DF"]) * s
    return [(0.0, 0.0), (df * cos(a), 0.0), (df * cos(a), df * sin(a))]


def ex1_ghi(s):
    """GHI rectangle en H, angle de 52° en G : H en bas à gauche, G à droite, I au-dessus de H."""
    a, gh = radians(EX1_GHI["angle"]), float(EX1_GHI["GH"]) * s
    return [(gh, 0.0), (0.0, 0.0), (0.0, gh * tan(a))]


def ex1_klm(s, rot=12):
    """KLM rectangle en L, angle de 33° en K : K à gauche, L à droite, M au-dessus de L, le tout tourné."""
    a, kl = radians(EX1_KLM["angle"]), float(EX1_KLM["KL"]) * s
    return tourner([(0.0, 0.0), (kl, 0.0), (kl, kl * tan(a))], rot)


def legendes_rangee(t, groupes, dy=0.62):
    """Sous-titres « rectangle en … » d'une rangée, alignés sous le plus bas des triangles."""
    bas = min(boite(pts)[1] for pts, _, _ in groupes) - dy
    for pts, cx, texte in groupes:
        etiq(t, (cx, bas), texte, "north", coul="otMuted", police=TXT)
    return bas


def ex1_enonce():
    t = debut()
    A, B, C = placer(ex1_abc(0.27), 1.9, 4.8)
    G = tri(t, A, B, C, "ABC")
    arc(t, B, A, C, 0.55, "otGreenDark", deg(EX1_ABC["angle"]), rt=0.68, ancre="east")
    longueur(t, B, C, G, f"${entier_ou(EX1_ABC['BC'])}$")
    longueur(t, A, B, G, "$?$", coul="otRed")
    D, E, Fp = placer(ex1_def(0.42), 6.55, 4.65)
    G = tri(t, E, D, Fp, "EDF")
    arc(t, D, E, Fp, 0.7, "otGreenDark", deg(EX1_DEF["angle"]), rt=0.84, ancre="west")
    longueur(t, D, Fp, G, f"${entier_ou(EX1_DEF['DF'])}$")
    longueur(t, E, Fp, G, "$?$", coul="otRed")
    legendes_rangee(t, [((A, B, C), 1.9, "rectangle en $A$"), ((D, E, Fp), 6.55, "rectangle en $E$")])
    Gp, H, I = placer(ex1_ghi(0.3), 1.9, 0.9)
    G = tri(t, H, Gp, I, "HGI")
    arc(t, Gp, H, I, 0.45, "otGreenDark", deg(EX1_GHI["angle"]), rt=0.56, ancre="east")
    longueur(t, H, Gp, G, f"${entier_ou(EX1_GHI['GH'])}$")
    longueur(t, H, I, G, "$?$", coul="otRed")
    K, L, M = placer(ex1_klm(0.5), 6.55, 0.85)
    G = tri(t, L, K, M, "LKM")
    arc(t, K, L, M, 0.7, "otGreenDark", deg(EX1_KLM["angle"]), rt=0.85, ancre="west")
    longueur(t, K, L, G, f"${entier_ou(EX1_KLM['KL'])}$")
    longueur(t, K, M, G, "$?$", coul="otRed")
    bas = legendes_rangee(t, [((Gp, H, I), 1.9, "rectangle en $H$"), ((K, L, M), 6.55, "rectangle en $L$")])
    etiq(t, (4.2, bas - 0.5), "longueurs en cm ; échelles différentes", "north", coul="otMuted", police=PETIT)
    return fin(t)


def ex1_corrige(q):
    """Triangle de la question q, côtés colorés, et le calcul en légende à droite."""
    t = debut()
    if q == 1:
        A, B, C = pts = coin(ex1_abc(0.32), 0.5, 0.55)
        G = tri(t, A, B, C, "ABC")
        cotes_couleurs(t, A, B, C)
        arc(t, B, A, C, 0.6, "otInk", deg(EX1_ABC["angle"]), rt=0.72, ancre="east")
        longueur(t, B, C, G, "$12$", coul=HYP)
        longueur(t, A, B, G, r"$\approx 9{,}2$", coul="otRed")
        x = boite(pts)[2] + 0.95
        lignes = [(HYP, r"hypoténuse : $BC$"), (ADJ, r"côté adjacent à $\widehat{B}$ : $AB$"),
                  (OPP, r"côté opposé à $\widehat{B}$ : $AC$"),
                  ("otInk", r"$\cos(40^{\circ}) = \dfrac{AB}{12}$"),
                  ("otRed", r"$AB = 12 \times \cos(40^{\circ})$"), ("otRed", r"$AB \approx 9{,}2$")]
    elif q == 2:
        D, E, Fp = pts = coin(ex1_def(0.38), 0.5, 0.55)
        G = tri(t, E, D, Fp, "EDF")
        cotes_couleurs(t, E, D, Fp)
        arc(t, D, E, Fp, 0.75, "otInk", deg(EX1_DEF["angle"]), rt=0.9, ancre="west")
        longueur(t, D, Fp, G, r"$7{,}5$", coul=HYP)
        longueur(t, E, Fp, G, r"$\approx 3{,}5$", coul="otRed")
        x = boite(pts)[2] + 1.25
        lignes = [(HYP, r"hypoténuse : $DF$"), (OPP, r"côté opposé à $\widehat{D}$ : $EF$"),
                  ("otInk", r"$\sin(28^{\circ}) = \dfrac{EF}{7{,}5}$"),
                  ("otRed", r"$EF = 7{,}5 \times \sin(28^{\circ})$"), ("otRed", r"$EF \approx 3{,}5$")]
    elif q == 3:
        Gp, H, I = pts = coin(ex1_ghi(0.3), 1.25, 0.55)
        G = tri(t, H, Gp, I, "HGI")
        cotes_couleurs(t, H, Gp, I)
        arc(t, Gp, H, I, 0.45, "otInk", deg(EX1_GHI["angle"]), rt=0.56, ancre="east")
        longueur(t, H, Gp, G, "$6$", coul=ADJ)
        longueur(t, H, I, G, r"$\approx 7{,}7$", coul="otRed")
        x = boite(pts)[2] + 0.8
        lignes = [(ADJ, r"côté adjacent à $\widehat{G}$ : $GH$"), (OPP, r"côté opposé à $\widehat{G}$ : $HI$"),
                  ("otInk", r"$\tan(52^{\circ}) = \dfrac{HI}{6}$"),
                  ("otRed", r"$HI = 6 \times \tan(52^{\circ})$"), ("otRed", r"$HI \approx 7{,}7$")]
    else:
        K, L, M = pts = coin(ex1_klm(0.55), 0.95, 0.55)
        G = tri(t, L, K, M, "LKM")
        cotes_couleurs(t, L, K, M)
        arc(t, K, L, M, 0.75, "otInk", deg(EX1_KLM["angle"]), rt=0.9, ancre="west")
        longueur(t, K, L, G, r"$4{,}8$", coul=ADJ)
        longueur(t, K, M, G, r"$\approx 5{,}7$", coul="otRed")
        x = boite(pts)[2] + 0.8
        lignes = [(ADJ, r"côté adjacent à $\widehat{K}$ : $KL$"), (HYP, r"hypoténuse : $KM$"),
                  ("otInk", r"$\cos(33^{\circ}) = \dfrac{4{,}8}{KM}$"),
                  ("otRed", r"$KM = \dfrac{4{,}8}{\cos(33^{\circ})}$"), ("otRed", r"$KM \approx 5{,}7$")]
    legende_a_droite(t, pts, x, lignes)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : calculer un angle
# ---------------------------------------------------------------------------
def ex2_pqr(s):
    """PQR rectangle en Q : P à gauche, Q à droite, R au-dessus de Q."""
    pq, pr = float(EX2_PQR["PQ"]) * s, float(EX2_PQR["PR"]) * s
    return [(0.0, 0.0), (pq, 0.0), (pq, sqrt(pr * pr - pq * pq))]


def ex2_stu(s):
    """STU rectangle en T : S à droite, T à gauche, U au-dessus de T."""
    tu, su = float(EX2_STU["TU"]) * s, float(EX2_STU["SU"]) * s
    return [(sqrt(su * su - tu * tu), 0.0), (0.0, 0.0), (0.0, tu)]


def ex2_vwx(s):
    """VWX rectangle en W : W en haut à gauche, V à droite, X en dessous de W."""
    vw, wx = float(EX2_VWX["VW"]) * s, float(EX2_VWX["WX"]) * s
    return [(vw, 0.0), (0.0, 0.0), (0.0, -wx)]


def rot_efg():
    """Rotation qui rend verticale (vers le bas) la bissectrice de l'angle FEG : la mesure y tient."""
    eg, fg = float(EX2_EFG["EG"]), float(EX2_EFG["FG"])
    bis = (-90.0 + degrees(atan2(-eg, fg))) / 2
    return -90.0 - bis


def ex2_efg(s):
    """EFG rectangle en G (renvoyé dans l'ordre E, F, G), tourné pour que E soit en haut."""
    eg, fg = float(EX2_EFG["EG"]) * s, float(EX2_EFG["FG"]) * s
    return tourner([(0.0, eg), (fg, 0.0), (0.0, 0.0)], rot_efg())


def ex2_enonce():
    t = debut()
    P, Q, R = placer(ex2_pqr(0.3), 1.8, 4.75)
    G = tri(t, Q, P, R, "QPR")
    arc(t, P, Q, R, 0.5, "otRed", "$?$", rt=0.66, ancre="west")
    longueur(t, P, Q, G, "$5$")
    longueur(t, P, R, G, "$9$")
    S, T, U = placer(ex2_stu(0.45), 6.5, 4.65)
    G = tri(t, T, S, U, "TSU")
    arc(t, S, T, U, 0.7, "otRed", "$?$", rt=0.85, ancre="east")
    longueur(t, T, U, G, r"$3{,}5$")
    longueur(t, S, U, G, "$6$")
    legendes_rangee(t, [((P, Q, R), 1.8, "rectangle en $Q$"), ((S, T, U), 6.5, "rectangle en $T$")])
    V, W, X = placer(ex2_vwx(0.33), 1.8, 0.85)
    G = tri(t, W, V, X, "WVX")
    arc(t, V, W, X, 0.65, "otRed", "$?$", rt=0.8, ancre="east")
    longueur(t, W, V, G, "$8$")
    longueur(t, W, X, G, "$5$")
    E, Fp, Gq = placer(ex2_efg(0.36), 6.5, 0.8)
    G = tri(t, Gq, E, Fp, "GEF")
    arc(t, E, Gq, Fp, 0.5, "otRed", "$?$", pos=plus(E, (0, -0.66)), ancre="north")
    longueur(t, Gq, E, G, r"$4{,}8$")
    longueur(t, Gq, Fp, G, r"$5{,}5$")
    bas = legendes_rangee(t, [((V, W, X), 1.8, "rectangle en $W$"), ((E, Fp, Gq), 6.5, "rectangle en $G$")])
    etiq(t, (4.15, bas - 0.5), "longueurs en cm ; échelles différentes", "north", coul="otMuted", police=PETIT)
    return fin(t)


def angle_ex2(q):
    if q == 1:
        return degrees(acos(float(EX2_PQR["PQ"] / EX2_PQR["PR"])))
    if q == 2:
        return degrees(asin(float(EX2_STU["TU"] / EX2_STU["SU"])))
    if q == 3:
        return degrees(atan(float(EX2_VWX["WX"] / EX2_VWX["VW"])))
    return degrees(atan(float(EX2_EFG["FG"] / EX2_EFG["EG"])))


def ex2_corrige(q):
    t = debut()
    if q == 1:
        P, Q, R = pts = coin(ex2_pqr(0.45), 0.75, 0.55)
        G = tri(t, Q, P, R, "QPR")
        cotes_couleurs(t, Q, P, R)
        arc(t, P, Q, R, 0.55, "otRed", r"$\approx 56{,}3^{\circ}$", rt=0.72, ancre="west")
        longueur(t, P, Q, G, "$5$", coul=ADJ)
        longueur(t, P, R, G, "$9$", coul=HYP)
        lignes = [(ADJ, r"côté adjacent : $PQ = 5$"), (HYP, r"hypoténuse : $PR = 9$"),
                  ("otInk", r"$\cos(\widehat{QPR}) = \dfrac{5}{9}$"), ("otRed", r"$\widehat{QPR} \approx 56{,}3^{\circ}$")]
    elif q == 2:
        S, T, U = pts = coin(ex2_stu(0.5), 0.85, 0.55)
        G = tri(t, T, S, U, "TSU")
        cotes_couleurs(t, T, S, U)
        arc(t, S, T, U, 0.75, "otRed", r"$\approx 35{,}7^{\circ}$", rt=0.92, ancre="east")
        longueur(t, T, U, G, r"$3{,}5$", coul=OPP)
        longueur(t, S, U, G, "$6$", coul=HYP)
        lignes = [(OPP, r"côté opposé : $TU = 3{,}5$"), (HYP, r"hypoténuse : $SU = 6$"),
                  ("otInk", r"$\sin(\widehat{TSU}) = \dfrac{3{,}5}{6}$"), ("otRed", r"$\widehat{TSU} \approx 35{,}7^{\circ}$")]
    elif q == 3:
        V, W, X = pts = coin(ex2_vwx(0.36), 0.6, 0.55)
        G = tri(t, W, V, X, "WVX")
        cotes_couleurs(t, W, V, X)
        arc(t, V, W, X, 0.75, "otRed", r"$\approx 32{,}0^{\circ}$", rt=0.95, ancre="east")
        arc(t, X, W, V, 0.42, ADJ)
        longueur(t, W, V, G, "$8$", coul=ADJ)
        longueur(t, W, X, G, "$5$", coul=OPP)
        lignes = [(OPP, r"côté opposé : $WX = 5$"), (ADJ, r"côté adjacent : $VW = 8$"),
                  ("otInk", r"$\tan(\widehat{WVX}) = \dfrac{5}{8}$"), ("otRed", r"$\widehat{WVX} \approx 32{,}0^{\circ}$"),
                  (ADJ, r"$\widehat{VXW} \approx 58{,}0^{\circ}$")]
    else:
        E, Fp, Gq = pts = coin(ex2_efg(0.5), 0.6, 0.55)
        G = tri(t, Gq, E, Fp, "GEF")
        cotes_couleurs(t, Gq, E, Fp)
        arc(t, E, Gq, Fp, 0.75, "otRed", r"$\approx 48{,}9^{\circ}$", pos=plus(E, (0, -1.5)), ancre="north")
        longueur(t, Gq, E, G, r"$4{,}8$", coul=ADJ)
        longueur(t, Gq, Fp, G, r"$5{,}5$", coul=OPP)
        longueur(t, E, Fp, G, r"$7{,}3$", coul=HYP)
        lignes = [("otInk", r"$EF^2 = 4{,}8^2 + 5{,}5^2 = 53{,}29$"), (HYP, r"$EF = \sqrt{53{,}29} = 7{,}3$"),
                  ("otInk", r"$\tan(\widehat{FEG}) = \dfrac{5{,}5}{4{,}8}$"), ("otRed", r"$\widehat{FEG} \approx 48{,}9^{\circ}$")]
    legende_a_droite(t, pts, boite(pts)[2] + 0.8, lignes)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : problèmes concrets
# ---------------------------------------------------------------------------
def echelle_pts(s, x_mur):
    """P pied de l'échelle (au sol), M pied du mur, H haut de l'échelle (contre le mur)."""
    a, ph = radians(EX3_ECHELLE["angle"]), float(EX3_ECHELLE["PH"]) * s
    return (x_mur - ph * cos(a), 0.0), (x_mur, 0.0), (x_mur, ph * sin(a))


def arbre_pts(s, x0):
    """O œil de l'observateur, A point de l'arbre à hauteur des yeux, S sommet de l'arbre."""
    a = radians(EX3_ARBRE["angle"])
    oa, y = float(EX3_ARBRE["OA"]) * s, float(EX3_ARBRE["yeux"]) * s
    return (x0, y), (x0 + oa, y), (x0 + oa, y + oa * tan(a))


def rampe_pts(s, x0, y0):
    """R bas de la rampe, U pied de la verticale sous T, T haut de la rampe."""
    rt, tu = float(EX3_RAMPE["RT"]) * s, float(EX3_RAMPE["TU"]) * s
    return (x0, y0), (x0 + sqrt(rt * rt - tu * tu), y0), (x0 + sqrt(rt * rt - tu * tu), y0 + tu)


def toit_pts(s, x0, y0):
    """K, L bas des pans, N faîtage, I milieu de [KL]."""
    kl, a = float(EX3_TOIT["KL"]) * s, radians(EX3_TOIT["angle"])
    K, L = (x0, y0), (x0 + kl, y0)
    I = milieu(K, L)
    return K, L, (I[0], y0 + kl / 2 * tan(a)), I


def bonhomme(t, x, y_pieds, yeux, coul="otInk"):
    """Silhouette d'une personne dont les yeux sont à la hauteur yeux au-dessus des pieds."""
    tete = min(0.07, yeux * 0.22)
    yt = y_pieds + yeux
    t.append(rf"\draw[{coul}, line width=0.8pt] ({f2(x)},{f2(yt)}) circle ({f2(tete)});")
    t.append(rf"\draw[{coul}, line width=0.8pt] ({f2(x)},{f2(yt - tete)}) -- ({f2(x)},{f2(y_pieds + yeux * 0.42)});")
    t.append(rf"\draw[{coul}, line width=0.8pt] ({f2(x - 0.06)},{f2(y_pieds)}) -- ({f2(x)},{f2(y_pieds + yeux * 0.42)}) -- ({f2(x + 0.06)},{f2(y_pieds)});")


def arbre_dessin(t, x, y_sol, haut):
    """Arbre dont la cime est exactement à la hauteur haut (le sommet S)."""
    t.append(rf"\fill[brown!55!black] ({f2(x - 0.06)},{f2(y_sol)}) rectangle ({f2(x + 0.06)},{f2(y_sol + haut * 0.45)});")
    t.append(rf"\fill[otGreen!45] ({f2(x)},{f2(y_sol + haut * 0.7)}) ellipse ({f2(haut * 0.18)} and {f2(haut * 0.3)});")


def hauteur_yeux(t, O, cote_x, texte=r"$1{,}6$ m"):
    """Petite cote verticale de la hauteur des yeux, à gauche de l'observateur, texte au-dessus."""
    t.append(rf"\draw[otMuted, line width=0.5pt, {{Stealth[length=1.2mm]}}-{{Stealth[length=1.2mm]}}] ({f2(cote_x)},0) -- ({f2(cote_x)},{f2(O[1])});")
    etiq(t, (cote_x - 0.04, O[1] / 2), texte, "east", coul="otMuted", police=PETIT)


def ex3_enonce():
    t = debut()
    # (a) l'échelle
    P, M, H = echelle_pts(0.68, 3.0)
    sol(t, 1.0, 3.0, 0.0)
    mur(t, 3.0, 0.0, H[1] + 0.3)
    trait(t, P, H, f"otNavy, line width={EPC + 0.4}pt")
    arc(t, P, M, H, 0.3, "otGreenDark", deg(EX3_ECHELLE["angle"]), pos=plus(P, (0.34, 0.18)), ancre="west")
    longueur(t, P, H, (3.2, 0.0), r"$4{,}5$ m", coul="otNavy", police=TXT)
    for X in (P, M, H):
        point(t, X)
    etiq(t, (P[0], -0.24), "$P$", "north")
    etiq(t, (M[0] + 0.24, -0.06), "$M$", "north west")
    etiq(t, plus(H, (-0.08, 0.06)), "$H$", "south east")
    etiq(t, (3.32, H[1] / 2), "$?$", "west", coul="otRed")
    # (b) l'arbre
    O, A, S = arbre_pts(0.14, 5.05)
    sol(t, O[0] - 0.12, 7.95, 0.0)
    bonhomme(t, O[0], 0.0, O[1])
    hauteur_yeux(t, O, O[0] - 0.2)
    arbre_dessin(t, A[0], 0.0, S[1])
    trait(t, O, S, "otNavy, line width=0.9pt, dash pattern=on 3pt off 2pt")
    trait(t, O, A, "otMuted, line width=0.6pt, dash pattern=on 2pt off 1.5pt")
    arc(t, O, A, S, 0.55, "otGreenDark", deg(EX3_ARBRE["angle"]), pos=plus(O, (0.72, 0.24)), ancre="west")
    cote(t, (O[0], 0.0), (A[0], 0.0), "$18$ m", (0, -0.42))
    etiq(t, (A[0] + 0.62, S[1] * 0.6), "$?$", "west", coul="otRed")
    for X in (O, A, S):
        point(t, X)
    etiq(t, plus(O, (0.0, 0.1)), "$O$", "south east")
    etiq(t, plus(A, (0.1, 0.02)), "$A$", "south west")
    etiq(t, plus(S, (0.0, 0.08)), "$S$", "south")
    for x, texte in ((2.0, "L’échelle"), (6.35, "L’arbre")):
        etiq(t, (x, -0.98), texte, "north", coul="otMuted", police=TXT)
    # (c) la rampe
    R, U, T = rampe_pts(0.8, 0.55, -3.4)
    sol(t, 0.35, U[0] + 0.05, -3.4)
    poly(t, (R, U, T), f"otNavy, line width={EP + 0.2}pt", remplir="otNavy!12")
    trait(t, R, T, f"otNavy, line width={EPC + 0.4}pt")
    droit(t, U, R, T, c=0.16)
    arc(t, R, U, T, 1.3, "otRed", "$?$", pos=plus(R, (1.58, 0.29)), ancre="west")
    longueur(t, R, T, (2.0, -3.8), r"$3{,}2$ m", coul="otNavy", police=TXT)
    longueur(t, U, T, R, r"$1{,}1$ m", police=TXT)
    for X in (R, U, T):
        point(t, X)
    etiq(t, plus(R, (-0.06, 0.04)), "$R$", "south east")
    etiq(t, plus(U, (0.1, -0.04)), "$U$", "north west")
    etiq(t, plus(T, (0.08, 0.04)), "$T$", "south west")
    # (d) le toit
    K, L, N, I = toit_pts(0.4, 4.6, -2.95)
    poly(t, (K, L, N), f"otNavy, line width={EP + 0.2}pt", remplir="otOrange!14")
    trait(t, K, N, f"otNavy, line width={EPC + 0.2}pt")
    arc(t, K, L, N, 0.55, "otGreenDark", deg(EX3_TOIT["angle"]), pos=plus(K, (0.97, 0.26)), ancre="west")
    arc(t, L, N, K, 0.55, "otGreenDark", deg(EX3_TOIT["angle"]), pos=plus(L, (-0.97, 0.26)), ancre="east")
    cote(t, K, L, "$9$ m", (0, -0.4))
    longueur(t, K, N, I, "$?$", coul="otRed")
    for X in (K, L, N):
        point(t, X)
    etiq(t, plus(K, (-0.06, -0.04)), "$K$", "north east")
    etiq(t, plus(L, (0.06, -0.04)), "$L$", "north west")
    etiq(t, plus(N, (0, 0.08)), "$N$", "south")
    for x, texte in ((1.75, "La rampe"), (6.4, "Le toit")):
        etiq(t, (x, -3.95), texte, "north", coul="otMuted", police=TXT)
    return fin(t)


def ex3_corrige(q):
    t = debut()
    if q == 1:
        P, M, H = echelle_pts(0.7, 2.4)
        sol(t, 0.35, 2.4, 0.0)
        mur(t, 2.4, 0.0, H[1] + 0.3)
        poly(t, (P, M, H), None, remplir=CIEL)
        trait(t, P, H, f"{HYP}, line width={EPC + 0.3}pt")
        trait(t, M, H, f"{OPP}, line width={EPC + 0.3}pt")
        droit(t, M, P, H, c=0.18)
        for X in (P, M, H):
            point(t, X)
        etiq(t, (P[0], -0.24), "$P$", "north")
        etiq(t, (M[0] + 0.24, -0.06), "$M$", "north west")
        etiq(t, plus(H, (-0.08, 0.06)), "$H$", "south east")
        arc(t, P, M, H, 0.3, "otInk", deg(70), pos=plus(P, (0.36, 0.19)), ancre="west")
        longueur(t, P, H, M, r"$4{,}5$ m", coul=HYP, police=TXT)
        etiq(t, (M[0] + 0.3, H[1] / 2), r"$\approx 4{,}23$ m", "west", coul="otRed", police=TXT)
        lignes = [(HYP, r"hypoténuse : $PH = 4{,}5$ m"), (OPP, r"côté opposé à $\widehat{P}$ : $MH$"),
                  ("otInk", r"$\sin(70^{\circ}) = \dfrac{MH}{4{,}5}$"), ("otRed", r"$MH = 4{,}5 \times \sin(70^{\circ})$"),
                  ("otRed", r"$MH \approx 4{,}23$ m")]
        legende_a_droite(t, (P, M, H), 4.5, lignes, notice=False)
    elif q == 2:
        O, A, S = arbre_pts(0.2, 1.05)
        sol(t, O[0] - 0.12, A[0] + 1.1, 0.0)
        bonhomme(t, O[0], 0.0, O[1])
        hauteur_yeux(t, O, O[0] - 0.22)
        arbre_dessin(t, A[0], 0.0, S[1])
        poly(t, (O, A, S), None, remplir="otSky!70")
        trait(t, O, S, f"{HYP}, line width=1.2pt")
        trait(t, O, A, f"{ADJ}, line width={EPC}pt")
        trait(t, A, S, f"{OPP}, line width={EPC}pt")
        droit(t, A, O, S, c=0.16)
        for X in (O, A, S):
            point(t, X)
        etiq(t, plus(O, (0.0, 0.1)), "$O$", "south east")
        etiq(t, plus(A, (0.1, 0.02)), "$A$", "south west")
        etiq(t, plus(S, (0.0, 0.08)), "$S$", "south")
        arc(t, O, A, S, 0.6, "otInk", deg(37), pos=plus(O, (0.78, 0.26)), ancre="west")
        cote(t, (O[0], 0.0), (A[0], 0.0), "$18$ m", (0, -0.42), coul=ADJ)
        etiq(t, (A[0] + 0.72, (A[1] + S[1]) / 2), r"$\approx 13{,}56$ m", "west", coul=OPP, police=TXT)
        lignes = [("otInk", r"$AS = 18 \times \tan(37^{\circ}) \approx 13{,}56$ m"),
                  ("otRed", r"hauteur $\approx 13{,}56 + 1{,}6 \approx 15{,}2$ m")]
        legende(t, 0.3, -1.05, lignes)
    elif q == 3:
        R, U, T = rampe_pts(1.05, 0.3, 0.3)
        sol(t, 0.1, U[0] + 0.05, 0.3)
        G = centre(R, U, T)
        poly(t, (R, U, T), f"otNavy, line width={EP}pt", remplir=CIEL)
        trait(t, R, T, f"{HYP}, line width={EPC + 0.3}pt")
        trait(t, U, T, f"{OPP}, line width={EPC + 0.3}pt")
        droit(t, U, R, T, c=0.18)
        for X in (R, U, T):
            point(t, X)
        etiq(t, plus(R, (-0.06, 0.04)), "$R$", "south east")
        etiq(t, plus(U, (0.1, -0.06)), "$U$", "north west")
        etiq(t, plus(T, (0.08, 0.04)), "$T$", "south west")
        arc(t, R, U, T, 1.6, "otRed", r"$\approx 20{,}1^{\circ}$", pos=plus(R, (1.88, 0.33)), ancre="west")
        longueur(t, R, T, G, r"$3{,}2$ m", coul=HYP, police=TXT)
        longueur(t, U, T, G, r"$1{,}1$ m", coul=OPP, police=TXT)
        lignes = [(OPP, r"côté opposé à $\widehat{R}$ : $TU = 1{,}1$ m"), (HYP, r"hypoténuse : $RT = 3{,}2$ m"),
                  ("otInk", r"$\sin(\widehat{TRU}) = \dfrac{1{,}1}{3{,}2}$"), ("otRed", r"$\widehat{TRU} \approx 20{,}1^{\circ}$")]
        legende(t, 0.3, -0.25, lignes)
    else:
        K, L, N, I = toit_pts(0.45, 0.3, 0.3)
        poly(t, (K, L, N), f"otNavy, line width={EP}pt", remplir="otOrange!10")
        poly(t, (K, I, N), None, remplir=CIEL)
        trait(t, K, N, f"{HYP}, line width={EPC + 0.3}pt")
        trait(t, K, I, f"{ADJ}, line width={EPC + 0.3}pt")
        trait(t, I, N, "otNavy, line width=0.8pt, dash pattern=on 3pt off 2pt")
        droit(t, I, K, N, c=0.16)
        for X in (K, L, N, I):
            point(t, X)
        etiq(t, plus(K, (-0.06, -0.04)), "$K$", "north east")
        etiq(t, plus(L, (0.06, -0.04)), "$L$", "north west")
        etiq(t, plus(N, (0, 0.08)), "$N$", "south")
        etiq(t, plus(I, (0, -0.08)), "$I$", "north")
        arc(t, K, I, N, 0.6, "otInk", deg(30), pos=plus(K, (0.97, 0.26)), ancre="west")
        etiq(t, plus(milieu(K, I), (0, -0.1)), r"$4{,}5$ m", "north", coul=ADJ, police=TXT)
        longueur(t, K, N, I, r"$\approx 5{,}20$ m", coul="otRed", police=TXT)
        lignes = [(ADJ, r"$KI = 9 \div 2 = 4{,}5$ m"), ("otInk", r"$\cos(30^{\circ}) = \dfrac{4{,}5}{KN}$"),
                  ("otRed", r"$KN = \dfrac{4{,}5}{\cos(30^{\circ})} \approx 5{,}20$ m")]
        legende(t, 0.3, -0.55, lignes)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : type brevet, la tyrolienne (dessin à l'échelle : 1 m → 1 mm)
# ---------------------------------------------------------------------------
S4 = 0.1


def tyro_pts():
    """D départ (en haut du pylône de 14 m), H sur la verticale de D à 2 m, A arrivée (pylône de 2 m)."""
    d, a, ha = float(EX4["depart"]), float(EX4["arrivee"]), float(EX4["HA"])
    return (0.0, d * S4), (0.0, a * S4), (ha * S4, a * S4)


def tour(t, x, haut, larg=0.22):
    """Pylône (deux montants et une plateforme) de hauteur haut (dessin)."""
    t.append(rf"\draw[otMuted, line width=0.9pt] ({f2(x - larg / 2)},0) -- ({f2(x - 0.03)},{f2(haut)}) -- ({f2(x + 0.03)},{f2(haut)}) -- ({f2(x + larg / 2)},0);")
    t.append(rf"\draw[otInk, line width=1.4pt] ({f2(x - 0.16)},{f2(haut)}) -- ({f2(x + 0.16)},{f2(haut)});")


def tyro_decor(t):
    D, H, A = tyro_pts()
    sol(t, -0.4, A[0] + 0.12, 0.0)
    tour(t, D[0], D[1])
    tour(t, A[0], A[1])
    etiq(t, (A[0] + 0.2, A[1] / 2), "$2$ m", "west", police=TXT)
    cote(t, (D[0], 0.0), (A[0], 0.0), "$75$ m", (0, -0.45))
    return D, H, A


def ex4_enonce():
    t = debut()
    D, H, A = tyro_decor(t)
    trait(t, D, A, "otNavy, line width=1.3pt")
    point(t, D)
    point(t, A)
    etiq(t, plus(D, (0, 0.1)), "$D$", "south")
    etiq(t, plus(A, (0, 0.1)), "$A$", "south")
    etiq(t, (0.2, D[1] / 2), "$14$ m", "west", police=TXT)
    etiq(t, (3.75, 1.2), "câble de la tyrolienne", "south", coul="otNavy", police=PETIT)
    etiq(t, (3.75, -1.0), "dessin à l’échelle : 1 mm pour 1 m", "north", coul="otMuted", police=PETIT)
    return fin(t)


def ex4_corrige(q):
    t = debut()
    D, H, A = tyro_decor(t)
    if q == 4:
        h_new = float(EX4["arrivee"]) + float(EX4["HA"]) * tan(radians(EX4["nouvel_angle"]))
        Dn = (0.0, h_new * S4)
        trait(t, D, A, "otMuted, line width=0.9pt, dash pattern=on 3pt off 2pt")
        poly(t, (Dn, H, A), None, remplir=CIEL)
        trait(t, Dn, A, f"{HYP}, line width={EPC}pt")
        trait(t, H, Dn, f"{OPP}, line width={EPC}pt")
        trait(t, H, A, f"{ADJ}, line width=1.1pt, dash pattern=on 3pt off 2pt")
        droit(t, H, Dn, A, c=0.14)
        for X in (D, Dn, H, A):
            point(t, X)
        etiq(t, plus(D, (0, 0.1)), "$D$", "south", coul="otMuted")
        etiq(t, (-0.17, Dn[1]), "$D'$", "east")
        etiq(t, (-0.17, H[1] + 0.12), "$H$", "east")
        etiq(t, plus(A, (0, 0.1)), "$A$", "south")
        arc(t, A, H, Dn, 5.0, "otRed", deg(EX4["nouvel_angle"]), pos=(A[0] - 5.08, H[1] + 0.26), ancre="east")
        etiq(t, (0.17, (Dn[1] + H[1]) / 2), r"$\approx 7{,}88$ m", "west", coul=OPP, police=TXT)
        lignes = [("otInk", r"$D'H = 75 \times \tan(6^{\circ}) \approx 7{,}88$ m"),
                  ("otRed", r"départ à $2 + 7{,}88 = 9{,}88$ m du sol"), ("otMuted", r"pointillés : l’ancien câble")]
    else:
        poly(t, (D, H, A), None, remplir=CIEL)
        trait(t, D, A, f"{HYP}, line width={EPC}pt")
        trait(t, H, D, f"{OPP}, line width={EPC}pt")
        trait(t, H, A, f"{ADJ}, line width=1.1pt, dash pattern=on 3pt off 2pt")
        droit(t, H, D, A, c=0.14)
        for X in (D, H, A):
            point(t, X)
        etiq(t, plus(D, (0, 0.1)), "$D$", "south")
        etiq(t, (-0.17, H[1] + 0.12), "$H$", "east")
        etiq(t, plus(A, (0, 0.1)), "$A$", "south")
        etiq(t, (0.17, (D[1] + H[1]) / 2), "$12$ m", "west", coul=OPP, police=TXT)
        if q == 1:
            etiq(t, (4.2, 0.85), r"$DA \approx 76{,}0$ m", "south west", coul="otRed", police=TXT)
            lignes = [("otInk", r"$DH = 14 - 2 = 12$ m"), ("otInk", r"$DA^2 = 12^2 + 75^2 = 5\,769$"),
                      ("otRed", r"$DA = \sqrt{5\,769} \approx 76{,}0$ m")]
        elif q == 2:
            arc(t, A, H, D, 3.5, "otRed", r"$\approx 9{,}1^{\circ}$", pos=(A[0] - 3.58, H[1] + 0.26), ancre="east")
            lignes = [("otInk", r"$\tan(\widehat{DAH}) = \dfrac{DH}{HA} = \dfrac{12}{75}$"),
                      ("otRed", r"$\widehat{DAH} \approx 9{,}1^{\circ}$")]
        else:
            lignes = [("otInk", r"pente $= \dfrac{DH}{HA} = \dfrac{12}{75} = 0{,}16$, soit $16\,\%$"),
                      ("otRed", r"$16\,\% > 12\,\%$ : non conforme")]
    legende(t, 0.9, 1.85 + haut_legende(lignes), lignes)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Trigonométrie};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 3e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Calculer une longueur", "Calculer un angle", "Échelle, arbre, rampe, toit", "Type brevet : tyrolienne"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    A, B, C = (5.9, 1.0), (8.3, 1.0), (8.3, 2.9)
    t.append(rf"\fill[otSky] {c2(A)} -- {c2(B)} -- {c2(C)} -- cycle;")
    t.append(rf"\draw[{HYP}, line width=1.6pt] {c2(A)} -- {c2(C)};")
    t.append(rf"\draw[{ADJ}, line width=1.6pt] {c2(A)} -- {c2(B)};")
    t.append(rf"\draw[{OPP}, line width=1.6pt] {c2(B)} -- {c2(C)};")
    t.append(r"\draw[otInk, line width=0.7pt] (8.1,1.0) -- (8.1,1.2) -- (8.3,1.2);")
    a = degrees(atan2(C[1] - A[1], C[0] - A[0]))
    t.append(rf"\draw[otInk, line width=0.9pt] (6.6,1.0) arc[start angle=0, end angle={a:.2f}, radius=0.7];")
    t.append(r"\node[anchor=south, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{11}{13}\selectfont] at (7.15,4.55) {SOH CAH TOA};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "quatre-triangles-rectangles-angle-et-une-longueur-donnes": ex1_enonce(),
    "cosinus-ab-egal-12-fois-cos-40-degres": ex1_corrige(1),
    "sinus-ef-egal-7-5-fois-sin-28-degres": ex1_corrige(2),
    "tangente-hi-egal-6-fois-tan-52-degres": ex1_corrige(3),
    "hypotenuse-km-egal-4-8-divise-par-cos-33-degres": ex1_corrige(4),
    "quatre-triangles-rectangles-angle-a-calculer": ex2_enonce(),
    "angle-qpr-cosinus-5-sur-9-environ-56-3-degres": ex2_corrige(1),
    "angle-tsu-sinus-3-5-sur-6-environ-35-7-degres": ex2_corrige(2),
    "angle-wvx-tangente-5-sur-8-environ-32-degres": ex2_corrige(3),
    "triangle-4-8-5-5-7-3-angle-feg-environ-48-9-degres": ex2_corrige(4),
    "echelle-arbre-rampe-toit-situations-de-trigonometrie": ex3_enonce(),
    "echelle-4-5-m-angle-70-degres-hauteur-4-23-m": ex3_corrige(1),
    "hauteur-d-un-arbre-tangente-37-degres-15-2-m": ex3_corrige(2),
    "angle-d-une-rampe-sinus-1-1-sur-3-2-environ-20-1-degres": ex3_corrige(3),
    "toit-pente-30-degres-largeur-9-m-pan-5-20-m": ex3_corrige(4),
    "tyrolienne-depart-14-m-arrivee-2-m-distance-75-m": ex4_enonce(),
    "tyrolienne-longueur-du-cable-76-m-pythagore": ex4_corrige(1),
    "tyrolienne-angle-avec-l-horizontale-9-1-degres": ex4_corrige(2),
    "tyrolienne-pente-16-pour-cent-non-conforme": ex4_corrige(3),
    "tyrolienne-nouveau-depart-angle-6-degres-9-88-m": ex4_corrige(4),
    "carte-exercices-trigonometrie-3e": carte(),
}
