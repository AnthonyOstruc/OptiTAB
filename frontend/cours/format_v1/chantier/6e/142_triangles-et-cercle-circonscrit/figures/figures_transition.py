# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (classe Fig, pol(), lerp(),
dist(), direc(), tri_ccc(), tri_aca(), mesure_angle(), deg(), cm(), vert(), legende() du chapitre). Constructions en
vraie grandeur ; longueurs et angles recontrôlés dans verif_transition_142.py (TRX)."""
TRX = {}


def _fleche(F, x0, x1, y, txt, coul="otMuted", dessous=True, tcoul=None):
    """Flèche de cote horizontale sans traits de rappel ; texte à côté de la flèche (coordonnées réelles)."""
    F.add(r"\draw[%s,line width=.6pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] %s -- %s;"
          % (coul, F.P((x0, y)), F.P((x1, y))))
    dy = 0.1 / F.k
    F.texte(((x0 + x1) / 2, y - dy if dessous else y + dy), txt, "north" if dessous else "south", "lab", tcoul or coul)


# ============================================================== COURS
def cours_isocele_angles():
    F = Fig(1.0)
    A, B, C = tri_aca((0.0, 0.0), 3.2, 72, 72)
    F.fill([A, B, C])
    F.poly([A, B, C])
    F.tick(A, B, 2)
    F.tick(A, C, 2)
    F.angle(A, B, C, 0.6, deg(36), coul=OR, plein=True)
    F.angle(B, C, A, 0.45, vert(deg(72)), coul=VE, plein=True, lr=0.95)
    F.angle(C, A, B, 0.45, vert(deg(72)), coul=VE, plein=True, lr=0.95)
    F.pts({"A": A, "B": B, "C": C}, {"A": 90, "B": 225, "C": 315})
    legende(F, (1.6, -0.45), r"$180 - 36 = 144$ ; $144 \div 2 = 72$")
    TRX["cours_isocele_angles"] = (round(mesure_angle(A, B, C), 6), round(mesure_angle(B, A, C), 6), round(mesure_angle(C, A, B), 6))
    return F.code()


FIGURES["cours_isocele_angles"] = cours_isocele_angles()


# ============================================================== CORRIGÉS
def tr3509_q3_corrige():
    F = Fig(1.2)
    G, I = (0.0, 0.0), (3.0, 0.0)
    H = pol(lerp(G, I, 0.5), 1.5, 65)
    F.fill([G, H, I])
    F.seg(G, H)
    F.seg(G, I, "rep")
    F.seg(H, I, OR + ",line width=1.1pt")
    F.droit(H, G, I, 0.2)
    F.pts({"G": G, "H": H, "I": I}, {"G": 200, "H": 90, "I": 340})
    F.texte((1.5, -0.12), "hypoténuse", "north", "txt", VE)
    F.lcote(H, I, r"côté opposé à $G$", G, coul=OR)
    TRX["3509_q3"] = round(mesure_angle(H, G, I), 6)
    return F.code()


def tr3509_q5_corrige():
    F = Fig(1.0)
    A, B, C = tri_ccc(2.6, 2.6, 2.6)
    F.fill([A, B, C])
    F.poly([A, B, C])
    for p, q in ((A, B), (B, C), (C, A)):
        F.tick(p, q, 1)
    F.texte((1.3, -0.25), vert("équilatéral : aussi isocèle"), "north", "txt")
    J = (4.3, 0.0)
    K, L = (6.7, 0.0), (4.3, 2.4)
    F.fill([J, K, L])
    F.poly([J, K, L])
    F.droit(J, K, L, 0.22)
    F.tick(J, K, 2)
    F.tick(J, L, 2)
    F.texte((5.5, -0.25), vert("rectangle et isocèle"), "north", "txt")
    TRX["3509_q5"] = (round(dist(A, B), 9) == round(dist(B, C), 9) == round(dist(C, A), 9), round(dist(J, K), 9) == round(dist(J, L), 9))
    return F.code()


def tr3503_q1_corrige():
    k = 0.45
    F = Fig(k)
    K, L = (0.0, 0.0), (7.0, 0.0)
    _, _, M = tri_ccc(7, 4.5, 5)
    F.cercle(K, 4.5, "rayon")
    F.cercle(L, 5, "repTir")
    F.seg(K, L)
    F.pt(K, "K", 200, d=0.2)
    F.pt(L, "L", 340, d=0.2)
    F.pt(M, "M", 90, coul=VE, d=0.32)
    legende(F, (3.5 * k, -5.2 * k), r"cercle de centre $K$, de rayon $4{,}5$ cm", OR)
    legende(F, (3.5 * k, -5.2 * k - 0.45), r"cercle de centre $L$, de rayon $5$ cm", VE)
    TRX["3503_q1"] = (round(dist(K, M), 9), round(dist(L, M), 9))
    return F.code()


def tr3503_q3_corrige():
    k = 0.55
    F = Fig(k)
    K, L, M = tri_ccc(7, 4.5, 5)
    _, _, M2 = tri_ccc(7, 4.5, 5, haut=False)
    F.fill([K, L, M], "otGreen!15")
    F.poly([K, L, M], "rep")
    F.poly([K, L, M2], "repTir")
    F.pt(K, "K", 180, d=0.2)
    F.pt(L, "L", 0, d=0.2)
    F.pt(M, "M", 90, coul=VE, d=0.2)
    F.pt(M2, "M'", 270, coul=VE, d=0.2)
    legende(F, (3.5 * k, -4.9 * k), "deux triangles superposables : on choisit l'un des deux")
    TRX["3503_q3"] = (round(dist(K, M2), 9), round(dist(L, M2), 9))
    return F.code()


def tr3503_q5_corrige():
    k = 0.6
    F = Fig(k)
    S, T = (0.0, 0.0), (4.0, 0.0)
    _, _, R = tri_ccc(4, 6, 6)
    F.compas_vers(S, R, 10)
    F.compas_vers(T, R, 10)
    F.fill([S, T, R])
    F.poly([S, T, R], "rep")
    F.tick(R, S, 2, VE)
    F.tick(R, T, 2, VE)
    F.pt(S, "S", 200, d=0.2)
    F.pt(T, "T", 340, d=0.2)
    F.pt(R, "R", 90, coul=VE, d=0.25)
    F.lcote(S, R, cm(6), T, coul=VE, t=0.3)
    F.texte((2.0, -0.2), cm(4), "north", "lab")
    TRX["3503_q5"] = (round(dist(R, S), 9), round(dist(R, T), 9))
    return F.code()


def tr3506_q1_corrige():
    F = Fig(0.75)
    A, B = (0.0, 0.0), (8.0, 0.0)
    F.seg(A, B)
    F.add(r"\fill[otOrange!35] %s rectangle %s;" % (F.P((0, 0.25)), F.P((3, 0.55))))
    F.add(r"\fill[otGreen!35] %s rectangle %s;" % (F.P((4, 0.25)), F.P((8, 0.55))))
    F.texte((1.5, 0.4), r"$3$", "center", "lab", OR)
    F.texte((6.0, 0.4), r"$4$", "center", "lab", VE)
    F.add(r"\fill[otRed!25] %s rectangle %s;" % (F.P((3, 0.25)), F.P((4, 0.55))))
    F.texte((3.5, 0.75), r"il manque $1$ cm", "south", "txt", RG)
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    _fleche(F, 0, 8, -0.45, r"$AB = 8$ cm", "otMuted", True, "otInk")
    legende(F, (3.0, -1.25), r"$3 + 4 = 7$ et $7 < 8$ : les arcs ne se rejoignent pas", RG)
    TRX["3506_q1"] = (3 + 4, 8 - (3 + 4))
    return F.code()


def tr3506_q3_corrige():
    k = 0.6
    F = Fig(k)
    F.add(r"\fill[otGreen!25] %s rectangle %s;" % (F.P((4, -0.12)), F.P((10, 0.12))))
    F.add(r"\draw[otNavy,line width=.7pt,-{Stealth[length=2mm]}] %s -- %s;" % (F.P((-0.3, 0)), F.P((12.6, 0))))
    for v in range(0, 13):
        F.seg((v, -0.08), (v, 0.08), "otNavy,line width=.5pt")
    for v in (0, 4, 10):
        F.texte((v, -0.2), r"$%d$" % v, "north", "lab", "otMuted")
    for v, c in ((3, RG), (5, VE), (9, VE), (10, RG), (11, RG)):
        F.pt((v, 0), None, coul=c)
        F.texte((v, 0.25), r"$%d$" % v, "south", "lab", c)
    F.texte((7, -0.75), r"entre $7 - 3 = 4$ et $7 + 3 = 10$ (exclus)", "north", "txt", VE)
    ok = [v for v in (3, 5, 9, 10, 11) if max(3, 7, v) < 3 + 7 + v - max(3, 7, v)]
    TRX["3506_q3"] = ok
    return F.code()


def tr3506_q4_corrige():
    F = Fig(0.8)
    A, B = (0.0, 0.0), (6.0, 0.0)
    F.seg(A, B, "rep")
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    F.texte((3.0, 0.15), r"côté de $6$ cm", "south", "txt", VE)
    y = -0.9
    C = (2.5, y)
    F.seg((0.0, y), C, OR + ",line width=1.1pt")
    F.seg(C, (6.0, y), RG + ",line width=1.1pt")
    F.pt((0.0, y), None, coul=OR)
    F.pt((6.0, y), None, coul=RG)
    F.pt(C, "C", 90, coul=OR, d=0.17)
    F.texte((1.25, y - 0.15), r"$2{,}5$ cm", "north", "lab", OR)
    F.texte((4.25, y - 0.15), r"$3{,}5$ cm", "north", "lab", RG)
    for x in (0.0, 6.0):
        F.seg((x, -0.15), (x, y + 0.15), "pointille")
    legende(F, (2.4, -1.75), r"par exemple $2{,}5 + 3{,}5 = 6$ : $C$ tombe sur $[AB]$, le triangle est aplati", RG)
    TRX["3506_q4"] = (12 - 6, 2.5 + 3.5 == 6)
    return F.code()


def tr3515_q1_corrige():
    F = Fig(1.0)
    O = (0.0, 0.0)
    F.seg((-1.8, 0.0), (1.8, 0.0))
    secteurs = [(0, 48, OR, deg(48)), (48, 125, NA, deg(77)), (125, 180, VE, vert(deg(55)))]
    for (a1, a2, c, t) in secteurs:
        F.add(r"\fill[%s,opacity=.18] %s -- %s arc (%s:%s:1.2) -- cycle;" % (c, F.Q(O), F.Q(pol(O, 1.2, a1)), a1, a2))
        F.add(r"\draw[%s,line width=.75pt] %s arc (%s:%s:1.2);" % (c, F.Q(pol(O, 1.2, a1)), a1, a2))
        F.seg(O, pol(O, 1.2, a2), "%s,line width=.6pt" % c)
        F.texte(pol(O, 1.55, (a1 + a2) / 2), r"\textcolor{%s}{%s}" % (c, t), reel=False)
    F.pt(O, None)
    legende(F, (0, -0.2), r"$\widehat{A} + \widehat{B} + \widehat{C} = 180^{\circ}$ : un angle plat", VE)
    TRX["3515_q1"] = 180 - (48 + 77)
    return F.code()


def tr3515_q6_corrige():
    F = Fig(0.8)
    A, B = (0.0, 0.0), (3.0, 0.0)
    F.seg(A, B)
    F.seg(A, pol(A, 2.6, 100), RG + ",line width=1pt")
    F.seg(B, pol(B, 2.6, 80), RG + ",line width=1pt")
    F.angle(A, B, pol(A, 1, 100), 0.45, deg(100), coul=OR)
    F.angle(B, A, pol(B, 1, 80), 0.45, deg(100), coul=OR)
    F.pt(A, "A", 225, d=0.17)
    F.pt(B, "B", 315, d=0.17)
    legende(F, (1.5 * 0.8, -0.7), r"$100 + 100 = 200$ et $200 > 180$ : les côtés s'écartent", RG)
    TRX["3515_q6"] = (100 + 100 > 180, 90 + 90 == 180)
    return F.code()


def tr3521_q4_corrige():
    k = 1.05
    F = Fig(k)
    for i in range(5):
        F.add(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] %s rectangle %s;"
              % ("otSky" if i % 2 == 0 else "otGreen!20", F.P((i, 0)), F.P((i + 1, 1))))
        F.texte((i + 0.5, 0.5), r"$2$ cm", "center", "lab")
    F.texte((-0.15, 0.5), r"$OB$", "east", "lab", NA)
    _fleche(F, 0, 5, -0.4, r"$5 \times 2 = 10$ cm : le rayon", VE)
    F.texte((2.5, -1.3), r"diamètre : $2 \times 10 = 20$ cm", "north", "lab", VE)
    TRX["3521_q4"] = (5 * 2, 2 * 5 * 2)
    return F.code()


def tr3517_q3_corrige():
    F = Fig(1.0)
    E, Fp, I = (-2.4, 0.0), (0.0, 0.0), (2.4, 0.0)
    G = pol(Fp, 2.2, 120)
    F.seg(E, I, "rep")
    F.seg(Fp, G)
    F.angle(Fp, E, G, 0.55, deg(60), coul=OR, plein=True)
    F.angle(Fp, G, I, 0.55, vert(deg(120)), coul=VE, plein=True)
    F.pt(E, "E", 180, d=0.17)
    F.pt(Fp, "F", 270, d=0.2)
    F.pt(I, "I", 0, d=0.17)
    F.pt(G, "G", 120, d=0.17)
    legende(F, (0, -0.55), r"$60 + 120 = 180$ : $E$, $F$, $I$ alignés", VE)
    TRX["3517_q3"] = (round(mesure_angle(Fp, E, G), 6), round(mesure_angle(Fp, G, I), 6))
    return F.code()


def tr3520_q2_corrige():
    F = Fig(0.9)
    R, S, T = tri_aca((0.0, 0.0), 5.0, 65, 65)
    F.fill([R, S, T])
    F.poly([R, S, T])
    F.tick(R, S, 2)
    F.tick(R, T, 2)
    F.angle(S, T, R, 0.5, deg(65), coul=OR, plein=True)
    F.angle(T, R, S, 0.5, vert(deg(65)), coul=VE, plein=True)
    F.angle(R, S, T, 0.55, vert(deg(50)), coul=VE, plein=True)
    F.pts({"R": R, "S": S, "T": T}, {"R": 90, "S": 225, "T": 315})
    legende(F, (2.5 * 0.9, -0.45), r"$180 - 2 \times 65 = 50$", VE)
    TRX["3520_q2"] = (round(mesure_angle(T, R, S), 6), round(mesure_angle(R, S, T), 6))
    return F.code()


for _nom, _fn in (("tr3509_q3_corrige", tr3509_q3_corrige), ("tr3509_q5_corrige", tr3509_q5_corrige),
                  ("tr3503_q1_corrige", tr3503_q1_corrige), ("tr3503_q3_corrige", tr3503_q3_corrige),
                  ("tr3503_q5_corrige", tr3503_q5_corrige), ("tr3506_q1_corrige", tr3506_q1_corrige),
                  ("tr3506_q3_corrige", tr3506_q3_corrige), ("tr3506_q4_corrige", tr3506_q4_corrige),
                  ("tr3515_q1_corrige", tr3515_q1_corrige), ("tr3515_q6_corrige", tr3515_q6_corrige),
                  ("tr3521_q4_corrige", tr3521_q4_corrige), ("tr3517_q3_corrige", tr3517_q3_corrige),
                  ("tr3520_q2_corrige", tr3520_q2_corrige)):
    FIGURES[_nom] = _fn()
