# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur le théorème de Thalès (3e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/thales-3e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Toutes
les figures sont tracées À L'ÉCHELLE à partir des données ci-dessous : les
triangles ont vraiment les longueurs de l'énoncé, les droites dites parallèles
le sont, et celles qui ne le sont pas ne le sont pas. ../verifier.py relit ces
données et les compare à la page.

La page a 4 exercices : les figures ex1_* et ex2_* servent à l'exercice 1
(triangles emboîtés, puis papillon), ex3_* à l'exercice 2, ex4_* au 3 et ex5_*
à l'exercice 4 (type brevet).
"""
from fractions import Fraction as F
from math import acos, atan2, cos, degrees, hypot, radians, sin

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
MATH = r"\fontsize{11}{13}\selectfont"
GRAND = r"\fontsize{12}{14}\selectfont"
CIEL = "otSky"
HERBE = "otGreen!22"
C1, C2, C3 = "otNavy", "otGreenDark", "otOrange!85!black"     # côtés correspondants (1er, 2e, 3e rapport)

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py) — longueurs en cm (en m pour l'exercice 5)
# ---------------------------------------------------------------------------
EX1 = {"AM": F(4), "AB": F(6), "AC": F("7.5"), "BC": F("10.5")}                 # (MN) // (BC), M ∈ [AB], N ∈ [AC]
EX2 = {"OR": F("2.5"), "OT": F(4), "OS": F(3), "TU": F("5.6")}                  # (RS) // (TU), papillon de centre O
EX3_Q1 = {"AM": F("3.6"), "AB": F(6), "AN": F("4.5"), "AC": F("7.5")}           # parallèles
EX3_Q2 = {"ER": F("2.8"), "EF": F(4), "ES": F("3.6"), "EG": F(5)}               # pas parallèles
EX3_Q3 = {"OK": F("2.4"), "OP": F(3), "OL": F("3.2"), "OQ": F(4)}               # papillon, parallèles
EX4_ABC = (F(5), F(12), F(13))                                                   # AB, BC, AC ; rectangle en B
EX4_DEF = (F("7.5"), F(18), F("19.5"))                                           # DE, EF, DF ; rectangle en E
EX4_PYR = (F(9), F(12), F(4))                                                    # côté de la base, hauteur SO, SO'
EX5 = {"AB": 300, "BC": 400, "AE": 450}                                          # mètres ; rectangles en B et en E
EX5_TEMPS = (12, 30)                                                             # 12 min 30 s


def triangle_cotes(a, b, c):
    """Triangle PQR avec PQ = a, PR = b, QR = c : P = (0 ; 0), Q sur l'axe, R au-dessus (coordonnées en « unités »)."""
    a, b, c = float(a), float(b), float(c)
    x = (a * a + b * b - c * c) / (2 * a)
    return (0.0, 0.0), (a, 0.0), (x, (b * b - x * x) ** 0.5)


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


def echelle(pts, s, dx=0.0, dy=0.0):
    return [(dx + s * p[0], dy + s * p[1]) for p in pts]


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


def longueur(t, P, Q, G, texte, coul="otInk", r=0.1, police=TXT, glisse=0.0):
    """Longueur écrite au milieu de [PQ], du côté opposé au point G."""
    M = bary(P, Q, 0.5 + glisse)
    d = unite(vec(P, Q))
    n = (-d[1], d[0])
    if (G[0] - M[0]) * n[0] + (G[1] - M[1]) * n[1] > 0:
        n = (-n[0], -n[1])
    etiq(t, plus(M, n, r), texte, ancre_vers(n), coul=coul, police=police, fond=False)


def trait(t, P, Q, style):
    t.append(rf"\draw[{style}] {c2(P)} -- {c2(Q)};")


def droite(t, P, Q, style, avant=0.35, apres=0.35):
    """Droite (PQ) prolongée au-delà de P et de Q."""
    d = unite(vec(P, Q))
    trait(t, plus(P, d, -avant), plus(Q, d, apres), style)


def poly(t, pts, style, remplir=None):
    chemin = " -- ".join(c2(p) for p in pts) + " -- cycle"
    if remplir:
        t.append(rf"\fill[{remplir}] {chemin};")
    if style:
        t.append(rf"\draw[{style}, line join=round] {chemin};")


def droit(t, V, d1, d2, c=0.22, coul="otInk"):
    """Marque d'angle droit en V entre les directions d1 et d2."""
    u1, u2 = unite(d1), unite(d2)
    A = plus(V, u1, c)
    B = plus(A, u2, c)
    C = plus(V, u2, c)
    t.append(rf"\draw[{coul}, line width=0.75pt] {c2(A)} -- {c2(B)} -- {c2(C)};")


def legende(t, x, y, lignes, police=TXT, ancre="north west", ecart=0.55):
    """Lignes de texte (couleur, texte) sous ou à côté d'une figure."""
    for k, (coul, texte) in enumerate(lignes):
        t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=0pt] at ({f2(x)},{f2(y - k * ecart)}) {{{texte}}};")


def num(x):
    """Nombre écrit à la française pour un schéma : 7,5 ; 10,5 ; 4."""
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator)
    s = f"{float(x):.2f}".rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


EP = 0.9     # épaisseur des traits ordinaires
EPC = 1.6    # épaisseur des côtés mis en couleur


# ---------------------------------------------------------------------------
# Exercice 1, figure 1 : triangles emboîtés
# ---------------------------------------------------------------------------
def ex1_points(s=0.62):
    """A en haut, B en bas à gauche, C en bas à droite ; M ∈ [AB] et N ∈ [AC] avec AM/AB = 2/3."""
    B, C, A = triangle_cotes(EX1["BC"], EX1["AB"], EX1["AC"])      # BC sur l'axe, BA = AB, CA = AC
    A, B, C = echelle([A, B, C], s, 0.2, 0.2)
    k = float(EX1["AM"] / EX1["AB"])
    return A, B, C, bary(A, B, k), bary(A, C, k)


def ex1_base(t, A, B, C, M, N, couleurs=False, fond=True):
    G = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    if fond:
        poly(t, [A, B, C], None, remplir=CIEL)
    if couleurs:
        poly(t, [A, M, N], None, remplir="otOrange!14")
        trait(t, A, B, f"{C1}, line width={EPC}pt")
        trait(t, A, C, f"{C2}, line width={EPC}pt")
        trait(t, B, C, f"{C3}, line width={EPC}pt")
        trait(t, M, N, f"{C3}, line width={EPC}pt, dash pattern=on 5pt off 2.5pt")
    else:
        poly(t, [A, B, C], f"otNavy, line width={EP + 0.2}pt")
        trait(t, M, N, f"otGreenDark, line width={EP + 0.4}pt")
        trait(t, B, C, f"otGreenDark, line width={EP + 0.4}pt")
    for P in (A, B, C, M, N):
        point(t, P)
    nom(t, A, G, "A")
    nom(t, B, G, "B")
    nom(t, C, G, "C")
    etiq(t, plus(M, (-1, 0), 0.1), "$M$", "east", fond=False)
    etiq(t, plus(N, (1, 0), 0.1), "$N$", "west", fond=False)
    return G


def ex1_enonce():
    A, B, C, M, N = ex1_points(0.46)
    t = debut()
    ex1_base(t, A, B, C, M, N)
    x = C[0] + 0.55
    legende(t, x, A[1] + 0.1, [("otInk", r"$AM = 4$ cm"), ("otInk", r"$AB = 6$ cm"), ("otInk", r"$AC = 7{,}5$ cm"),
                               ("otInk", r"$BC = 10{,}5$ cm"), ("otGreenDark", r"$(MN) \parallel (BC)$"),
                               ("otRed", r"$AN = \,?$ \quad $MN = \,?$")], police=MATH, ecart=0.5)
    return fin(t)


def ex1_rapports():
    """Les deux triangles séparés, côtés correspondants de la même couleur."""
    A, B, C, M, N = ex1_points(0.42)
    t = debut()
    # petit triangle AMN : on le décale vers la gauche
    d1 = (-A[0] + 1.5, -A[1] + 2.35)
    a, m, n = plus(A, d1), plus(M, d1), plus(N, d1)
    g = ((a[0] + m[0] + n[0]) / 3, (a[1] + m[1] + n[1]) / 3)
    poly(t, [a, m, n], None, remplir="otOrange!14")
    trait(t, a, m, f"{C1}, line width={EPC}pt")
    trait(t, a, n, f"{C2}, line width={EPC}pt")
    trait(t, m, n, f"{C3}, line width={EPC}pt")
    for P in (a, m, n):
        point(t, P)
    nom(t, a, g, "A")
    nom(t, m, g, "M")
    nom(t, n, g, "N")
    longueur(t, a, m, g, "$4$", coul=C1, police=MATH)
    # grand triangle ABC, à droite, avec 0,9 cm d'écart
    d2 = (n[0] + 0.75 - B[0], 2.35 - A[1])
    A2, B2, C2_ = plus(A, d2), plus(B, d2), plus(C, d2)
    G = ((A2[0] + B2[0] + C2_[0]) / 3, (A2[1] + B2[1] + C2_[1]) / 3)
    poly(t, [A2, B2, C2_], None, remplir=CIEL)
    trait(t, A2, B2, f"{C1}, line width={EPC}pt")
    trait(t, A2, C2_, f"{C2}, line width={EPC}pt")
    trait(t, B2, C2_, f"{C3}, line width={EPC}pt")
    for P in (A2, B2, C2_):
        point(t, P)
    nom(t, A2, G, "A")
    nom(t, B2, G, "B")
    nom(t, C2_, G, "C")
    longueur(t, A2, B2, G, "$6$", coul=C1, police=MATH)
    longueur(t, A2, C2_, G, r"$7{,}5$", coul=C2, police=MATH)
    longueur(t, B2, C2_, G, r"$10{,}5$", coul=C3, police=MATH)
    bas = B2[1] - 0.62
    etiq(t, (g[0], bas), "triangle $AMN$", "north", police=TXT, fond=False)
    etiq(t, (G[0], bas), "triangle $ABC$", "north", police=TXT, fond=False)
    t.append(rf"\node[anchor=north, text=otInk, font={GRAND}, inner sep=0pt] at ({f2((a[0] + C2_[0]) / 2)},{f2(bas - 0.75)}) "
             r"{$\dfrac{\color{otNavy}AM}{\color{otNavy}AB} = \dfrac{\color{otGreenDark}AN}{\color{otGreenDark}AC} = \dfrac{\color{otOrange!85!black}MN}{\color{otOrange!85!black}BC}$};")
    return fin(t)


def tableau(t, x, y, lignes, larg, haut=0.62, couleurs=None, entete=1.9):
    """Tableau : lignes = [[en-tête, case, case…], …] ; couleurs[i][j] = couleur du texte."""
    n = len(lignes[0])
    total = entete + larg * (n - 1)
    for i, ligne in enumerate(lignes):
        y0 = y - i * haut
        t.append(rf"\fill[{'otSky' if i == 0 else 'white'}] ({f2(x)},{f2(y0 - haut)}) rectangle ({f2(x + total)},{f2(y0)});")
        for j, txt in enumerate(ligne):
            cx = x + entete / 2 if j == 0 else x + entete + larg * (j - 1) + larg / 2
            coul = (couleurs[i][j] if couleurs else None) or "otInk"
            t.append(rf"\node[text={coul}, font={MATH if j else TXT}, inner sep=0pt] at ({f2(cx)},{f2(y0 - haut / 2)}) {{{txt}}};")
    for i in range(len(lignes) + 1):
        t.append(rf"\draw[otMuted, line width=0.6pt] ({f2(x)},{f2(y - i * haut)}) -- ({f2(x + total)},{f2(y - i * haut)});")
    for j in range(n + 1):
        xx = x if j == 0 else x + entete + larg * (j - 1)
        t.append(rf"\draw[otMuted, line width=0.6pt] ({f2(xx)},{f2(y)}) -- ({f2(xx)},{f2(y - haut * len(lignes))});")
    return total


def ex1_tableau():
    """Tableau de proportionnalité : longueurs de AMN sur la 1re ligne, de ABC sur la 2e ; coefficient 2/3."""
    t = debut()
    lignes = [["triangle $AMN$", "$AM = 4$", r"$AN = \,?$", r"$MN = \,?$"],
              ["triangle $ABC$", "$AB = 6$", r"$AC = 7{,}5$", r"$BC = 10{,}5$"]]
    coul = [[None, C1, C2, C3], [None, C1, C2, C3]]
    total = tableau(t, 0, 2.2, lignes, 1.72, haut=0.72, couleurs=coul, entete=2.45)
    x = total + 0.22
    t.append(rf"\draw[otRed, line width=1.1pt, -{{Stealth[length=2.6mm]}}] ({f2(x)},{f2(2.2 - 0.72 * 1.5)}) to[bend right=55] ({f2(x)},{f2(2.2 - 0.36)});")
    etiq(t, (x + 0.42, 2.2 - 0.72), r"$\times \dfrac{2}{3}$", "west", coul="otRed", police=GRAND, fond=False)
    legende(t, 0, 0.5, [("otInk", r"$AN = \dfrac{AM \times AC}{AB} = \dfrac{4 \times 7{,}5}{6} = \dfrac{30}{6} = 5$ cm")], police=MATH)
    return fin(t)


def ex1_resultats():
    A, B, C, M, N = ex1_points(0.5)
    t = debut()
    G = ex1_base(t, A, B, C, M, N)
    longueur(t, A, N, G, "$5$", coul="otRed", police=MATH)
    t.append(rf"\node[anchor=south, text=otRed, font={MATH}, inner sep=1.3pt] at {c2(plus(milieu(M, N), (0, 1), 0.05))} {{$7$}};")
    longueur(t, A, M, G, "$4$", police=MATH)
    longueur(t, B, C, G, r"$10{,}5$", police=MATH)
    legende(t, C[0] + 0.5, A[1] + 0.1, [("otRed", r"$AN = 5$ cm"), ("otRed", r"$MN = 7$ cm"), ("otMuted", "longueurs en cm")], police=MATH, ecart=0.58)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 1, figure 2 : configuration papillon
# ---------------------------------------------------------------------------
def papillon(OR, OS, RS, k, s, O=(0.0, 0.0), a_r=145.0):
    """O centre ; R, S d'un côté (triangle ORS de côtés OR, OS, RS) ; T, U de l'autre côté avec OT = k·OR, OU = k·OS."""
    a = degrees(acos(float((OR * OR + OS * OS - RS * RS) / (2 * OR * OS))))   # angle ROS
    R = plus(O, (cos(radians(a_r)), sin(radians(a_r))), float(OR) * s)
    S = plus(O, (cos(radians(a_r + a)), sin(radians(a_r + a))), float(OS) * s)
    T = bary(O, R, -float(k))
    U = bary(O, S, -float(k))
    return R, S, T, U


def ex2_figure(s=0.62):
    k = EX2["OT"] / EX2["OR"]
    RS = EX2["TU"] / k
    O = (2.6, 2.1)
    return (O,) + papillon(EX2["OR"], EX2["OS"], RS, k, s, O)


def ex2_base(t, couleurs=False):
    O, R, S, T, U = ex2_figure()
    G = O
    poly(t, [O, R, S], None, remplir="otOrange!14" if couleurs else CIEL)
    poly(t, [O, T, U], None, remplir=CIEL)
    if couleurs:
        for P, Q, c in ((O, R, C1), (O, T, C1), (O, S, C2), (O, U, C2), (R, S, C3), (T, U, C3)):
            trait(t, P, Q, f"{c}, line width={EPC}pt")
    else:
        trait(t, R, T, f"otNavy, line width={EP + 0.2}pt")
        trait(t, S, U, f"otNavy, line width={EP + 0.2}pt")
        trait(t, R, S, f"otGreenDark, line width={EP + 0.4}pt")
        trait(t, T, U, f"otGreenDark, line width={EP + 0.4}pt")
    for P in (O, R, S, T, U):
        point(t, P)
    etiq(t, plus(O, (1, 0), 0.16), "$O$", "west", fond=False)
    for P, n in ((R, "R"), (S, "S"), (T, "T"), (U, "U")):
        nom(t, P, G, n)
    return O, R, S, T, U


def ex2_enonce():
    t = debut()
    O, R, S, T, U = ex2_base(t)
    legende(t, max(T[0], U[0]) + 0.6, max(R[1], T[1]) + 0.05,
            [("otInk", r"$OR = 2{,}5$ cm"), ("otInk", r"$OT = 4$ cm"), ("otInk", r"$OS = 3$ cm"), ("otInk", r"$TU = 5{,}6$ cm"),
             ("otGreenDark", r"$(RS) \parallel (TU)$"), ("otMuted", r"$R$, $O$, $T$ alignés"), ("otMuted", r"$S$, $O$, $U$ alignés")],
            police=MATH, ecart=0.56)
    return fin(t)


def ex2_rapports():
    t = debut()
    O, R, S, T, U = ex2_base(t, couleurs=True)
    legende(t, max(T[0], U[0]) + 0.6, max(R[1], T[1]) - 0.1,
            [("otInk", r"triangle $ORS$ (petit)"), ("otInk", r"triangle $OTU$ (grand)")], ecart=0.55)
    t.append(rf"\node[anchor=north west, text=otInk, font={GRAND}, inner sep=0pt] at ({f2(max(T[0], U[0]) + 0.6)},{f2(max(R[1], T[1]) - 1.35)}) "
             r"{$\dfrac{\color{otNavy}OR}{\color{otNavy}OT} = \dfrac{\color{otGreenDark}OS}{\color{otGreenDark}OU} = \dfrac{\color{otOrange!85!black}RS}{\color{otOrange!85!black}TU}$};")
    return fin(t)


def ex2_resultat(quoi):
    t = debut()
    O, R, S, T, U = ex2_base(t)
    if quoi == "OU":
        trait(t, O, U, f"otRed, line width={EPC + 0.3}pt")
        longueur(t, O, U, T, r"$4{,}8$", coul="otRed", police=MATH)
        longueur(t, O, S, T, "$3$", police=MATH)
        longueur(t, O, R, U, r"$2{,}5$", police=MATH)
        longueur(t, O, T, S, "$4$", police=MATH)
        lignes = [("otInk", r"$\dfrac{OR}{OT} = \dfrac{OS}{OU}$"), ("otInk", r"$\dfrac{2{,}5}{4} = \dfrac{3}{OU}$"),
                  ("otRed", r"$OU = \dfrac{4 \times 3}{2{,}5} = 4{,}8$ cm")]
    else:
        trait(t, R, S, f"otRed, line width={EPC + 0.3}pt")
        longueur(t, R, S, O, r"$3{,}5$", coul="otRed", police=MATH)
        longueur(t, T, U, O, r"$5{,}6$", police=MATH)
        longueur(t, O, R, U, r"$2{,}5$", police=MATH)
        longueur(t, O, T, S, "$4$", police=MATH)
        lignes = [("otInk", r"$\dfrac{OR}{OT} = \dfrac{RS}{TU}$"), ("otInk", r"$\dfrac{2{,}5}{4} = \dfrac{RS}{5{,}6}$"),
                  ("otRed", r"$RS = \dfrac{2{,}5 \times 5{,}6}{4} = 3{,}5$ cm")]
    legende(t, max(T[0], U[0]) + 0.75, max(R[1], U[1]) - 0.1, lignes, police=MATH, ecart=1.12)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : réciproque (et contraposée) du théorème de Thalès
# ---------------------------------------------------------------------------
def ex3_q1_points(s=0.42, x0=0.0, y0=0.0):
    """Triangle ABC (B, C en bas) ; M ∈ [AB], N ∈ [AC] avec AM/AB = AN/AC = 0,6."""
    d = EX3_Q1
    A = (x0 + 1.25, y0 + 6 * s * 0.82)
    B = plus(A, unite((-0.42, -1)), float(d["AB"]) * s)
    C = plus(A, unite((0.78, -1)), float(d["AC"]) * s)
    return A, B, C, bary(A, B, float(d["AM"] / d["AB"])), bary(A, C, float(d["AN"] / d["AC"]))


def ex3_q2_points(s=0.6, x0=0.0, y0=0.0):
    """E à gauche ; R ∈ [EF], S ∈ [EG] : ER/EF = 0,7 mais ES/EG = 0,72."""
    d = EX3_Q2
    E = (x0, y0 + 1.1)
    Fp = plus(E, unite((1, 0.62)), float(d["EF"]) * s)
    G = plus(E, unite((1, -0.32)), float(d["EG"]) * s)
    return E, Fp, G, bary(E, Fp, float(d["ER"] / d["EF"])), bary(E, G, float(d["ES"] / d["EG"]))


def ex3_q3_points(s=0.55, x0=0.0, y0=0.0):
    """Papillon de centre O : K, O, P alignés et L, O, Q alignés ; OK/OP = OL/OQ = 0,8."""
    d = EX3_Q3
    O = (x0 + 1.45, y0 + 1.25)
    K = plus(O, unite((-1, 0.62)), float(d["OK"]) * s)
    L = plus(O, unite((-0.55, -1)), float(d["OL"]) * s)
    P = plus(O, unite((1, -0.62)), float(d["OP"]) * s)
    Q = plus(O, unite((0.55, 1)), float(d["OQ"]) * s)
    return O, K, L, P, Q


def ex3_panneau1(t, x0, y0, corrige=False):
    A, B, C, M, N = ex3_q1_points(x0=x0, y0=y0)
    G = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    poly(t, [A, B, C], f"otNavy, line width={EP + 0.1}pt", remplir=CIEL)
    trait(t, M, N, f"{'otGreenDark' if corrige else 'otNavy'}, line width={EP + (0.6 if corrige else 0.1)}pt")
    if corrige:
        trait(t, B, C, f"otGreenDark, line width={EP + 0.6}pt")
    for P in (A, B, C, M, N):
        point(t, P)
    nom(t, A, G, "A")
    nom(t, B, G, "B")
    nom(t, C, G, "C")
    etiq(t, plus(M, (-1, 0), 0.1), "$M$", "east", fond=False)
    etiq(t, plus(N, (1, 0), 0.1), "$N$", "west", fond=False)
    return A, B, C, M, N


def ex3_panneau2(t, x0, y0, corrige=False, parallele=False):
    E, Fp, G, R, S = ex3_q2_points(x0=x0, y0=y0)
    Gc = ((E[0] + Fp[0] + G[0]) / 3, (E[1] + Fp[1] + G[1]) / 3)
    poly(t, [E, Fp, G], f"otNavy, line width={EP + 0.1}pt", remplir=CIEL)
    trait(t, R, S, f"{'otRed' if corrige else 'otNavy'}, line width={EP + (0.6 if corrige else 0.1)}pt")
    if corrige:
        trait(t, Fp, G, f"otGreenDark, line width={EP + 0.6}pt")
    Sp = bary(E, G, float(EX3_Q2["ER"] / EX3_Q2["EF"]))
    if parallele:
        trait(t, R, Sp, "otGreenDark, line width=1.1pt, dash pattern=on 4pt off 2.5pt")
        point(t, Sp, coul="otGreenDark")
    for P in (E, Fp, G, R, S):
        point(t, P)
    nom(t, E, Gc, "E")
    nom(t, Fp, Gc, "F")
    nom(t, G, Gc, "G")
    etiq(t, plus(R, (-0.5, 1), 0.12), "$R$", "south east", fond=False)
    etiq(t, plus(S, (0.3, -1), 0.14), "$S$", "north west" if not parallele else "north", fond=False)
    return E, Fp, G, R, S, Sp


def ex3_panneau3(t, x0, y0, corrige=False):
    O, K, L, P, Q = ex3_q3_points(x0=x0, y0=y0)
    poly(t, [O, K, L], None, remplir=CIEL)
    poly(t, [O, P, Q], None, remplir=CIEL)
    trait(t, K, P, f"otNavy, line width={EP + 0.1}pt")
    trait(t, L, Q, f"otNavy, line width={EP + 0.1}pt")
    c = "otGreenDark" if corrige else "otNavy"
    trait(t, K, L, f"{c}, line width={EP + (0.6 if corrige else 0.1)}pt")
    trait(t, P, Q, f"{c}, line width={EP + (0.6 if corrige else 0.1)}pt")
    for X in (O, K, L, P, Q):
        point(t, X)
    etiq(t, plus(O, (1, 0), 0.16), "$O$", "west", fond=False)
    for X, n in ((K, "K"), (L, "L"), (P, "P"), (Q, "Q")):
        nom(t, X, O, n)
    return O, K, L, P, Q


def ex3_enonce():
    t = debut()
    ex3_panneau1(t, 0.0, 7.6)
    legende(t, 3.4, 9.45, [("otMuted", "Figure 1"), ("otInk", r"$AM = 3{,}6$ ; $AB = 6$"), ("otInk", r"$AN = 4{,}5$ ; $AC = 7{,}5$")],
            police=MATH, ecart=0.52)
    ex3_panneau2(t, 0.3, 3.9)
    legende(t, 3.4, 5.95, [("otMuted", "Figure 2"), ("otInk", r"$ER = 2{,}8$ ; $EF = 4$"), ("otInk", r"$ES = 3{,}6$ ; $EG = 5$")],
            police=MATH, ecart=0.52)
    ex3_panneau3(t, 0.1, -0.25)
    legende(t, 3.4, 2.75, [("otMuted", "Figure 3"), ("otInk", r"$OK = 2{,}4$ ; $OP = 3$"), ("otInk", r"$OL = 3{,}2$ ; $OQ = 4$"),
                          ("otMuted", r"$K$, $O$, $P$ alignés"), ("otMuted", r"$L$, $O$, $Q$ alignés")], police=MATH, ecart=0.52)
    legende(t, 0.0, -1.05, [("otMuted", "Longueurs en cm. Sur chaque figure,"), ("otMuted", "les points sont alignés dans le même ordre.")],
            police=PETIT, ecart=0.42)
    return fin(t)


def ex3_q1():
    t = debut()
    ex3_panneau1(t, 0.0, 0.0, corrige=True)
    legende(t, 3.6, 2.4, [("otInk", r"$\dfrac{AM}{AB} = \dfrac{3{,}6}{6} = 0{,}6$"), ("otInk", r"$\dfrac{AN}{AC} = \dfrac{4{,}5}{7{,}5} = 0{,}6$"),
                          ("otGreenDark", r"rapports égaux :"), ("otGreenDark", r"$(MN) \parallel (BC)$")], police=MATH, ecart=1.1)
    return fin(t)


def ex3_q2():
    t = debut()
    ex3_panneau2(t, 0.0, 0.0, corrige=True, parallele=True)
    legende(t, 3.45, 3.25, [("otInk", r"$\dfrac{ER}{EF} = \dfrac{2{,}8}{4} = 0{,}7$"), ("otInk", r"$\dfrac{ES}{EG} = \dfrac{3{,}6}{5} = 0{,}72$")],
            police=MATH, ecart=1.1)
    legende(t, 3.45, 1.0, [("otRed", r"$0{,}7 \neq 0{,}72$ : $(RS)$ et $(FG)$"), ("otRed", r"ne sont pas parallèles"),
                           ("otGreenDark", r"pointillés : parallèle à $(FG)$ par $R$")], police=MATH, ecart=0.55)
    return fin(t)


def ex3_q3():
    t = debut()
    ex3_panneau3(t, 0.0, 0.0, corrige=True)
    legende(t, 3.55, 3.3, [("otInk", r"$\dfrac{OK}{OP} = \dfrac{2{,}4}{3} = 0{,}8$"), ("otInk", r"$\dfrac{OL}{OQ} = \dfrac{3{,}2}{4} = 0{,}8$")],
            police=MATH, ecart=1.1)
    legende(t, 3.55, 1.05, [("otMuted", r"même ordre : $K$, $O$, $P$"), ("otMuted", r"et $L$, $O$, $Q$"), ("otGreenDark", r"donc $(KL) \parallel (PQ)$")],
            police=MATH, ecart=0.55)
    return fin(t)


def ex3_q4():
    t = debut()
    E, Fp, G, R, S, Sp = ex3_panneau2(t, 0.0, 0.0, parallele=True)
    t.append(rf"\node[anchor=south west, text=otGreenDark, font={MATH}, inner sep=1.3pt] at {c2(plus(Sp, (0.05, 0.12)))} {{$S'$}};")
    legende(t, 3.55, 2.85, [("otGreenDark", r"$ES' = 0{,}7 \times EG$"), ("otGreenDark", r"$ES' = 0{,}7 \times 5 = 3{,}5$ cm"),
                            ("otInk", r"il faudrait $ES = 3{,}5$ cm"), ("otRed", r"au lieu de $3{,}6$ cm")], police=MATH, ecart=0.62)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : triangles semblables, agrandissement, réduction ; section de pyramide
# ---------------------------------------------------------------------------
def rectangle_en_b(cotes, s, x0, y0):
    """Triangle rectangle : B en bas à gauche, C à droite (BC horizontal), A au-dessus de B."""
    ab, bc, _ = cotes
    B = (x0, y0)
    C = (x0 + float(bc) * s, y0)
    A = (x0, y0 + float(ab) * s)
    return A, B, C


def ex4_triangles(t, s=0.205, couleurs=False, aires=False, valeurs=True):
    A, B, C = rectangle_en_b(EX4_ABC, s, 0.0, 0.3)
    D, E, Fp = rectangle_en_b(EX4_DEF, s, C[0] + 1.05, 0.3)
    for (P, Q, R, noms, cotes, rempl) in ((A, B, C, "ABC", EX4_ABC, "otOrange!14"), (D, E, Fp, "DEF", EX4_DEF, CIEL)):
        G = ((P[0] + Q[0] + R[0]) / 3, (P[1] + Q[1] + R[1]) / 3)
        if couleurs:
            poly(t, [P, Q, R], None, remplir=rempl)
            trait(t, P, Q, f"{C1}, line width={EPC}pt")
            trait(t, Q, R, f"{C2}, line width={EPC}pt")
            trait(t, P, R, f"{C3}, line width={EPC}pt")
        else:
            poly(t, [P, Q, R], f"otNavy, line width={EP + 0.2}pt", remplir=rempl)
        droit(t, Q, (0, 1), (1, 0), c=0.18)
        for X, n in zip((P, Q, R), noms):
            point(t, X)
        etiq(t, plus(P, (-1, 0.4), 0.1), f"${noms[0]}$", "east", fond=False)
        etiq(t, plus(Q, (-1, -1), 0.07), f"${noms[1]}$", "north east", fond=False)
        etiq(t, plus(R, (1, 0), 0.1), f"${noms[2]}$", "west", fond=False)
        if valeurs:
            etiq(t, (Q[0] - 0.1, (P[1] + Q[1]) / 2), f"${num(cotes[0])}$", "east", coul=C1 if couleurs else "otInk", fond=False)
            etiq(t, ((Q[0] + R[0]) / 2, Q[1] - 0.08), f"${num(cotes[1])}$", "north", coul=C2 if couleurs else "otInk", fond=False)
            longueur(t, P, R, G, f"${num(cotes[2])}$", coul=C3 if couleurs else "otInk", police=MATH)
        if aires:
            etiq(t, ((Q[0] + R[0]) / 2, Q[1] - 0.62), "aire : $30$ cm$^2$" if noms == "ABC" else r"aire : $67{,}5$ cm$^2$",
                 "north", coul="otRed", police=TXT, fond=False)
    return A, B, C, D, E, Fp


def ex4_enonce_triangles():
    t = debut()
    ex4_triangles(t)
    legende(t, 0.0, -0.5, [("otMuted", r"Longueurs en cm. Les triangles sont"), ("otMuted", r"rectangles en $B$ et en $E$.")], police=PETIT, ecart=0.42)
    return fin(t)


def pyramide(s=0.36, x0=0.0, y0=0.0):
    """Pyramide régulière à base carrée IJKL, de sommet S, en perspective cavalière (fuyantes à 45°, coefficient 0,5)."""
    a, h, h2 = (float(x) for x in EX4_PYR)
    fx, fy = 0.5 * cos(radians(45)), 0.5 * sin(radians(45))
    def p3(x, y, z):      # x vers la droite, y en profondeur, z vers le haut
        return (x0 + s * (x + fx * y), y0 + s * (z + fy * y))
    I, J, K, L = p3(0, 0, 0), p3(a, 0, 0), p3(a, a, 0), p3(0, a, 0)
    O = p3(a / 2, a / 2, 0)
    S = p3(a / 2, a / 2, h)
    k = h2 / h
    sec = [bary(S, X, k) for X in (I, J, K, L)]
    Op = bary(S, O, k)
    return I, J, K, L, O, S, sec, Op


def ex4_pyramide(t, s=0.36, x0=0.0, y0=0.0, section=True, coul_section="otRed", plein=False):
    I, J, K, L, O, S, sec, Op = pyramide(s, x0, y0)
    cache = "otNavy, line width=0.8pt, dash pattern=on 3.5pt off 2.5pt"
    vu = f"otNavy, line width={EP + 0.2}pt"
    poly(t, [S, I, J], None, remplir=CIEL)
    poly(t, [S, J, K], None, remplir="otSky!70!otRule")
    # arêtes cachées : celles qui partent de L (sommet arrière gauche) et la hauteur
    trait(t, I, L, cache)
    trait(t, L, K, cache)
    trait(t, S, L, cache)
    trait(t, S, O, "otMuted, line width=0.8pt, dash pattern=on 2pt off 2pt")
    trait(t, I, K, "otMuted, line width=0.5pt, dash pattern=on 1.5pt off 2pt")
    trait(t, J, L, "otMuted, line width=0.5pt, dash pattern=on 1.5pt off 2pt")
    for P, Q in ((I, J), (J, K), (S, I), (S, J), (S, K)):
        trait(t, P, Q, vu)
    if section:
        i2, j2, k2, l2 = sec
        if plein:
            poly(t, sec, None, remplir="otOrange!35")
        trait(t, i2, j2, f"{coul_section}, line width=1.5pt")
        trait(t, j2, k2, f"{coul_section}, line width=1.5pt")
        trait(t, k2, l2, f"{coul_section}, line width=1pt, dash pattern=on 3.5pt off 2.5pt")
        trait(t, l2, i2, f"{coul_section}, line width=1pt, dash pattern=on 3.5pt off 2.5pt")
        point(t, Op, coul="otMuted", r=1.5)
    point(t, O, coul="otMuted", r=1.5)
    droit(t, O, vec(O, S), vec(O, J), c=0.16, coul="otMuted")
    etiq(t, plus(S, (0, 1), 0.08), "$S$", "south", fond=False)
    etiq(t, plus(I, (-1, -1), 0.06), "$I$", "north east", fond=False)
    etiq(t, plus(J, (1, -1), 0.06), "$J$", "north west", fond=False)
    etiq(t, plus(K, (1, 0), 0.1), "$K$", "west", fond=False)
    etiq(t, plus(L, (-1, 0), 0.1), "$L$", "east", fond=False)
    etiq(t, plus(O, (0.3, -1), 0.08), "$O$", "north west", coul="otMuted", fond=True)
    if section:
        # O' est à l'intérieur du solide : son nom est écrit à droite de la pyramide, relié au point par un trait fin
        xd = max(K[0], J[0]) + 0.35
        trait(t, Op, (xd - 0.08, Op[1]), "otMuted, line width=0.5pt, dash pattern=on 1pt off 1.5pt")
        etiq(t, (xd, Op[1]), "$O'$", "west", coul="otMuted", fond=False)
    return I, J, K, L, O, S, sec, Op


def ex4_enonce_pyramide():
    t = debut()
    I, J, K, L, O, S, sec, Op = ex4_pyramide(t, coul_section="otNavy")
    legende(t, I[0], I[1] - 0.55, [("otInk", r"base $IJKL$ : carré de côté $9$ cm"), ("otInk", r"hauteur : $SO = 12$ cm"),
                                   ("otInk", r"section parallèle à la base,"), ("otInk", r"à $SO' = 4$ cm du sommet")], police=TXT, ecart=0.5)
    return fin(t)


def ex4_rapports():
    t = debut()
    ex4_triangles(t, couleurs=True)
    legende(t, 0.0, -0.45, [("otInk", r"$\dfrac{DE}{AB} = \dfrac{7{,}5}{5} = 1{,}5$ \quad $\dfrac{EF}{BC} = \dfrac{18}{12} = 1{,}5$"),
                            ("otInk", r"$\dfrac{DF}{AC} = \dfrac{19{,}5}{13} = 1{,}5$")], police=MATH, ecart=1.05)
    return fin(t)


def ex4_aires():
    t = debut()
    ex4_triangles(t, aires=True)
    legende(t, 0.0, -1.25, [("otRed", r"$30 \times 1{,}5^2 = 30 \times 2{,}25 = 67{,}5$ cm$^2$"),
                            ("otInk", r"longueurs $\times\, 1{,}5$ ; aires $\times\, 1{,}5^2$")], police=MATH, ecart=0.62)
    return fin(t)


def ex4_section():
    t = debut()
    I, J, K, L, O, S, sec, Op = ex4_pyramide(t, plein=True)
    legende(t, I[0], I[1] - 0.6, [("otInk", r"$k = \dfrac{SO'}{SO} = \dfrac{4}{12} = \dfrac{1}{3}$"),
                                        ("otRed", r"côté de la section : $9 \times \dfrac{1}{3} = 3$ cm"),
                                        ("otRed", r"aire : $3^2 = 9$ cm$^2$")], police=MATH, ecart=0.95)
    return fin(t)


def ex4_volumes():
    t = debut()
    I, J, K, L, O, S, sec, Op = ex4_pyramide(t, plein=True)
    legende(t, I[0], I[1] - 0.6, [("otInk", r"$V = \dfrac{9^2 \times 12}{3} = 324$ cm$^3$"),
                                        ("otRed", r"$V' = 324 \times \left(\dfrac{1}{3}\right)^3 = \dfrac{324}{27} = 12$ cm$^3$")], police=MATH, ecart=1.1)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : type brevet, un parcours en forme de papillon
# ---------------------------------------------------------------------------
def ex5_points(s=0.0046, x0=1.7, y0=3.1):
    """A au centre, B à gauche et E à droite sur une même droite horizontale ; C au-dessus de B, D au-dessous de E."""
    ab, bc, ae = EX5["AB"], EX5["BC"], EX5["AE"]
    k = ae / ab
    A = (x0, y0)
    B = (x0 - ab * s, y0)
    C = (B[0], y0 + bc * s)
    E = (x0 + ae * s, y0)
    D = (E[0], y0 - bc * k * s)
    return A, B, C, D, E


def ex5_base(t, fond=True, rouge=(), noms=True):
    A, B, C, D, E = ex5_points()
    if fond:
        poly(t, [A, B, C], None, remplir=HERBE)
        poly(t, [A, E, D], None, remplir=HERBE)
    for P, Q in ((A, B), (B, C), (C, A), (A, D), (D, E), (E, A)):
        cle = "".join(sorted(n for n, X in zip("ABCDE", (A, B, C, D, E)) if X in (P, Q)))
        trait(t, P, Q, f"{'otRed' if cle in rouge else 'otGreenDark'}, line width={EPC if cle in rouge else EP + 0.5}pt")
    droit(t, B, (1, 0), (0, 1))
    droit(t, E, (-1, 0), (0, -1))
    for P in (A, B, C, D, E):
        point(t, P)
    if not noms:
        return A, B, C, D, E
    etiq(t, plus(A, (0, 1), 0.12), "$A$", "south", fond=False)
    etiq(t, plus(B, (-1, 0), 0.1), "$B$", "east", fond=False)
    etiq(t, plus(C, (-1, 0), 0.1), "$C$", "east", fond=False)
    etiq(t, plus(D, (1, 0), 0.1), "$D$", "west", fond=False)
    etiq(t, plus(E, (1, 0), 0.1), "$E$", "west", fond=False)
    return A, B, C, D, E


def ex5_enonce():
    t = debut()
    A, B, C, D, E = ex5_base(t)
    etiq(t, (milieu(A, B)[0], A[1] - 0.08), "300 m", "north", police=TXT, fond=False)
    etiq(t, (B[0] - 0.08, milieu(B, C)[1]), "400 m", "east", police=TXT, fond=False)
    etiq(t, (milieu(A, E)[0], A[1] + 0.08), "450 m", "south", police=TXT, fond=False)
    legende(t, E[0] + 0.65, C[1], [("otInk", "Départ et arrivée : $A$"), ("otInk", r"$A \to B \to C \to A$"),
                                   ("otInk", r"puis $A \to D \to E \to A$"), ("otMuted", r"$B$, $A$, $E$ alignés"), ("otMuted", r"$C$, $A$, $D$ alignés")],
            police=TXT, ecart=0.55)
    return fin(t)


def ex5_pythagore():
    t = debut()
    A, B, C, D, E = ex5_base(t, rouge=("AC",))
    etiq(t, (milieu(A, B)[0], A[1] - 0.08), "300 m", "north", police=TXT, fond=False)
    etiq(t, (B[0] - 0.08, milieu(B, C)[1]), "400 m", "east", police=TXT, fond=False)
    longueur(t, A, C, B, "500 m", coul="otRed", police=TXT)
    legende(t, E[0] + 0.65, C[1], [("otInk", r"$ABC$ rectangle en $B$ :"), ("otInk", r"$AC^2 = 300^2 + 400^2$"),
                                   ("otInk", r"$AC^2 = 250\,000$"), ("otRed", r"$AC = 500$ m")], police=MATH, ecart=0.62)
    return fin(t)


def ex5_paralleles():
    t = debut()
    A, B, C, D, E = ex5_base(t, fond=True, noms=False)
    droite(t, B, E, "otNavy, line width=1.3pt", avant=0.5, apres=0.5)
    droite(t, B, C, "otRed, line width=1.5pt", avant=0.45, apres=0.4)
    droite(t, E, D, "otRed, line width=1.5pt", avant=0.45, apres=0.4)
    droit(t, B, (1, 0), (0, 1), coul="otRed")
    droit(t, E, (-1, 0), (0, -1), coul="otRed")
    etiq(t, plus(A, (0, 1), 0.12), "$A$", "south", fond=False)
    etiq(t, plus(B, (-1, -1), 0.09), "$B$", "north east", fond=False)
    etiq(t, plus(C, (-1, 0), 0.12), "$C$", "east", fond=False)
    etiq(t, plus(D, (1, 0), 0.12), "$D$", "west", fond=False)
    etiq(t, plus(E, (1, 1), 0.09), "$E$", "south west", fond=False)
    legende(t, E[0] + 0.7, C[1], [("otRed", r"$(BC) \perp (BE)$"), ("otRed", r"$(DE) \perp (BE)$"),
                                   ("otInk", "deux droites"), ("otInk", "perpendiculaires"), ("otInk", "à une même droite"), ("otInk", "sont parallèles :"),
                                   ("otRed", r"$(BC) \parallel (DE)$")], police=MATH, ecart=0.58)
    return fin(t)


def ex5_thales():
    t = debut()
    A, B, C, D, E = ex5_base(t, rouge=("DE", "AD"))
    etiq(t, (milieu(A, B)[0], A[1] - 0.08), "300", "north", police=TXT, fond=False)
    etiq(t, (B[0] - 0.08, milieu(B, C)[1]), "400", "east", police=TXT, fond=False)
    etiq(t, (milieu(A, E)[0], A[1] + 0.08), "450", "south", police=TXT, fond=False)
    longueur(t, A, C, B, "500", police=TXT)
    etiq(t, (E[0] + 0.1, milieu(E, D)[1]), "600", "west", coul="otRed", police=TXT, fond=False)
    longueur(t, A, D, E, "750", coul="otRed", police=TXT)
    legende(t, E[0] + 1.15, C[1], [("otInk", r"$\dfrac{AE}{AB} = \dfrac{AD}{AC} = \dfrac{DE}{BC}$"), ("otInk", r"$k = \dfrac{450}{300} = 1{,}5$"),
                                   ("otRed", r"$DE = 1{,}5 \times 400 = 600$"), ("otRed", r"$AD = 1{,}5 \times 500 = 750$"), ("otMuted", "longueurs en m")],
            police=MATH, ecart=0.9)
    return fin(t)


def ex5_total():
    t = debut()
    A, B, C, D, E = ex5_base(t)
    etiq(t, (milieu(A, B)[0], A[1] - 0.08), "300", "north", police=TXT, fond=False)
    etiq(t, (B[0] - 0.08, milieu(B, C)[1]), "400", "east", police=TXT, fond=False)
    longueur(t, A, C, B, "500", police=TXT)
    etiq(t, (milieu(A, E)[0], A[1] + 0.08), "450", "south", police=TXT, fond=False)
    etiq(t, (E[0] + 0.1, milieu(E, D)[1]), "600", "west", police=TXT, fond=False)
    longueur(t, A, D, E, "750", police=TXT)
    legende(t, E[0] + 0.85, C[1], [("otInk", r"$300 + 400 + 500$"), ("otInk", r"$+\ 750 + 600 + 450$"),
                                   ("otRed", r"$= 3\,000$ m $= 3$ km")], police=MATH, ecart=0.62)
    return fin(t)


def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Théorème de Thalès};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 3e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Calculer une longueur", "Configuration papillon", "Réciproque : parallèles ?", "Agrandir, réduire"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    A = (7.15, 4.9)
    B = (5.95, 2.0)
    C = (8.35, 2.0)
    M, N = bary(A, B, 0.55), bary(A, C, 0.55)
    poly(t, [A, B, C], None, remplir=CIEL)
    poly(t, [A, M, N], None, remplir="otOrange!18")
    trait(t, A, B, "otNavy, line width=1.4pt")
    trait(t, A, C, "otNavy, line width=1.4pt")
    trait(t, B, C, "otGreenDark, line width=1.8pt")
    trait(t, M, N, "otGreenDark, line width=1.8pt")
    for P in (A, B, C, M, N):
        point(t, P, r=2.2)
    etiq(t, plus(A, (0, 1), 0.1), "$A$", "south", fond=False)
    etiq(t, plus(B, (-1, -0.3), 0.08), "$B$", "north east", fond=False)
    etiq(t, plus(C, (1, -0.3), 0.08), "$C$", "north west", fond=False)
    etiq(t, plus(M, (-1, 0), 0.1), "$M$", "east", fond=False)
    etiq(t, plus(N, (1, 0), 0.1), "$N$", "west", fond=False)
    t.append(r"\node[anchor=south east, text=otNavy, inner sep=0pt, font=\fontsize{12.5}{15}\selectfont] at (8.55,0.3) {$\dfrac{AM}{AB} = \dfrac{AN}{AC} = \dfrac{MN}{BC}$};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "triangle-abc-droite-mn-parallele-a-bc-triangles-emboites": ex1_enonce(),
    "configuration-papillon-droites-rt-et-su-secantes-en-o": ex2_enonce(),
    "thales-triangles-amn-et-abc-cotes-correspondants-en-couleur": ex1_rapports(),
    "tableau-de-proportionnalite-thales-an-egal-5-cm": ex1_tableau(),
    "longueurs-calculees-an-5-cm-et-mn-7-cm": ex1_resultats(),
    "papillon-triangles-ors-et-otu-cotes-correspondants": ex2_rapports(),
    "papillon-calcul-de-ou-egal-4-8-cm": ex2_resultat("OU"),
    "papillon-calcul-de-rs-egal-3-5-cm": ex2_resultat("RS"),
    "trois-figures-reciproque-de-thales-droites-paralleles-ou-non": ex3_enonce(),
    "reciproque-de-thales-rapports-0-6-droites-mn-et-bc-paralleles": ex3_q1(),
    "rapports-0-7-et-0-72-droites-rs-et-fg-non-paralleles": ex3_q2(),
    "reciproque-papillon-rapports-0-8-droites-kl-et-pq-paralleles": ex3_q3(),
    "point-s-prime-a-3-5-cm-de-e-pour-que-rs-soit-parallele-a-fg": ex3_q4(),
    "triangles-rectangles-abc-5-12-13-et-def-7-5-18-19-5": ex4_enonce_triangles(),
    "pyramide-a-base-carree-coupee-parallelement-a-sa-base": ex4_enonce_pyramide(),
    "triangles-semblables-rapports-des-cotes-egaux-a-1-5": ex4_rapports(),
    "aire-multipliee-par-k-au-carre-30-cm2-et-67-5-cm2": ex4_aires(),
    "section-de-pyramide-carre-de-3-cm-de-cote-reduction-1-sur-3": ex4_section(),
    "volume-pyramide-324-cm3-et-petite-pyramide-12-cm3": ex4_volumes(),
    "parcours-en-papillon-triangles-rectangles-abc-et-aed": ex5_enonce(),
    "pythagore-dans-abc-ac-egal-500-m": ex5_pythagore(),
    "droites-bc-et-de-perpendiculaires-a-be-donc-paralleles": ex5_paralleles(),
    "thales-papillon-de-600-m-et-ad-750-m": ex5_thales(),
    "longueur-totale-du-parcours-3-km": ex5_total(),
    "carte-exercices-thales-3e": carte(),
}
