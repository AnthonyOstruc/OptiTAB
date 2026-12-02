# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (classe Fig, pol(), lerp(),
dist(), pied(), inter_cercles(), cm(), legende() et données E3440… du chapitre). Toutes les positions sont calculées
en vraie grandeur ; les valeurs écrites sont recontrôlées dans verif_transition_140.py (TRX)."""
TRX = {}


def _chiffre(v):
    return str(v).replace(".", "{,}")


def _fleche(F, x0, x1, y, txt, coul="otMuted", dessous=True, tcoul=None):
    """Flèche de cote horizontale sans traits de rappel ; le texte est à côté de la flèche, jamais dessus."""
    F.add(r"\draw[%s,line width=.6pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] %s -- %s;"
          % (coul, F.P((x0, y)), F.P((x1, y))))
    dy = 0.1 / F.k
    F.texte(((x0 + x1) / 2, y - dy if dessous else y + dy), txt, "north" if dessous else "south", "lab", tcoul or coul)


# ============================================================== ÉNONCÉ
def tr3452_enonce():
    F = Fig(0.95)
    A, B = E3452["A"], E3452["B"]
    F.seg(A, B)
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    F.cote(B, A, cm(7.4), 0.55)
    TRX["3452_enonce"] = dist(A, B)
    return F.code()


FIGURES["tr3452_enonce"] = tr3452_enonce()


# ============================================================== CORRIGÉS
def tr3440_q1_corrige():
    F = Fig(1.0)
    # à gauche : [BE), origine B ; à droite : [EB), origine E (même direction que sur la figure de l'énoncé)
    ang = direc(E3440["B"], E3440["E"])
    B1 = (0.0, 0.0)
    E1 = pol(B1, 2.0, ang)
    F.seg(B1, pol(B1, 3.3, ang), OR + ",line width=1.2pt")
    F.pt(B1, "B", ang + 180, coul=OR, d=0.2)
    F.pt(E1, "E", ang - 90, d=0.2)
    F.texte((-0.6, -0.55), r"$[BE)$ : origine $B$", "north", "lab", OR)
    E2 = (3.6, 2.6)
    B2 = pol(E2, 2.0, ang + 180)
    F.seg(E2, pol(E2, 3.3, ang + 180), RG + ",line width=1.2pt")
    F.pt(E2, "E", ang, coul=RG, d=0.2)
    F.pt(B2, "B", ang + 90, d=0.2)
    F.texte((4.6, -0.55), r"$[EB)$ : origine $E$", "north", "lab", RG)
    TRX["3440_q1"] = (round(ang), round(dist(B1, E1), 3))
    return F.code()


def tr3440_q5_corrige():
    F = Fig(1.0)
    E, C = (0.0, 1.3), (5.2, 1.3)
    F.seg(E, C, "rep")
    F.pt(E, "E", 180, coul=VE, d=0.17)
    F.pt(C, "C", 0, coul=VE, d=0.17)
    F.texte((2.6, 1.3 + 0.2), r"$EC = 5{,}2$ cm", "south", "lab", VE)
    F.seg((-0.4, 0.0), (5.6, 0.0))
    F.seg((-1.3, 0.0), (-0.4, 0.0), "pointille")
    F.seg((5.6, 0.0), (6.5, 0.0), "pointille")
    F.nom((6.5, 0.0), "(d)", 0, 0.14)
    F.texte((2.6, -0.3), r"une droite est illimitée : pas de longueur", "north", "txt", RG)
    TRX["3440_q5"] = dist(E, C)
    return F.code()


def tr3446_q3_corrige():
    k = 0.6
    F = Fig(k)
    F.add(r"\draw[otRule,line width=.4pt,step=%s] %s grid %s;" % (f(k), F.P((4, 0)), F.P((10, 4))))
    F.seg((4, 1), (10, 1), "geoTrait,line width=1.05pt")
    F.seg((6, 0), (10, 4), "geoTrait,line width=1.05pt")
    F.seg((7, 0), (7, 4), "orangeT")
    I = (7, 1)
    F.pt(I, None, coul=VE)
    F.nom((10, 1), "(d_1)", 0, 0.12)
    F.nom((10, 4), "(d_4)", 0, 0.12)
    F.texte((7, 4.25), r"perpendiculaire à $(d_1)$", "south", "txt", OR)
    F.texte((7, -0.25), r"un point commun, mais pas d'angle droit", "north", "txt", VE)
    # (d4) suit les diagonales : pente 1, elle coupe (d1) (y = 1) en x = 7 ; perpendiculaire en I : verticale x = 7
    TRX["3446_q3"] = (I, (4 - 0) / (10 - 6))
    return F.code()


def tr3446_q4_corrige():
    k = 0.26
    F = Fig(k)
    F.add(r"\fill[otSky!60] %s rectangle %s;" % (F.P((0, 3.4)), F.P((12, 8.6))))
    F.texte((6, 8.75), "le dessin", "south", "txt", "otMuted")
    F.seg((-14, 4), (13, 4))
    F.seg((-14, 6 + (-14) / 6), (13, 6 + 13 / 6))
    I = (-12, 4)
    for x, h in ((0, 2), (6, 3), (12, 4)):
        F.add(r"\draw[%s,line width=.85pt,{Stealth[length=1.4mm]}-{Stealth[length=1.4mm]}] %s -- %s;"
              % (OR, F.P((x, 4)), F.P((x, 4 + h))))
        F.texte((x + 0.35, 4 + h / 2), r"$%d$" % h, "west", "lab", OR)
    F.pt(I, None, coul=VE)
    F.texte((-12, 3.3), r"point d'intersection, hors du dessin", "north", "txt", VE)
    F.nom((13, 4), "(d_2)", 0, 0.12)
    F.nom((13, 6 + 13 / 6), "(d_5)", 0, 0.12)
    TRX["3446_q4"] = [6 + x / 6 - 4 for x in (0, 6, 12, -12)]
    return F.code()


def tr3455_q4_corrige():
    k = 1.6
    F = Fig(k)
    r = 2.5
    F.add(r"\fill[otGreen!20] %s rectangle %s;" % (F.P((0, -0.12)), F.P((r, 0.12))))
    F.seg((0, 0), (3.6, 0))
    for v in (0, 1, 2, 3):
        F.seg((v, -0.06), (v, 0.06))
        F.texte((v, -0.15), r"$%d$" % v, "north", "lab", "otMuted")
    F.texte((3.6, -0.15), "cm", "north west", "lab", "otMuted")
    F.seg((r, -0.22), (r, 0.22), "rep")
    F.texte((r, 0.3), r"cercle : $2{,}5$", "south", "txt", VE)
    F.texte((r / 2, 0.3), r"disque", "south", "txt", VE)
    for (v, n, c) in ((1.8, "F", VE), (2.5, "H", VE), (3.1, "G", RG)):
        F.pt((v, 0), None, coul=c)
    F.texte((1.8, -0.55), r"$OF = 1{,}8$", "north", "lab", VE)
    F.texte((2.5, -0.95), r"$OH = 2{,}5$", "north", "lab", VE)
    F.texte((3.1, -0.55), r"$OG = 3{,}1$", "north", "lab", RG)
    F.add(r"\draw[otMuted,line width=.4pt] %s -- %s %s -- %s %s -- %s;" % (
        F.P((1.8, -0.1)), F.P((1.8, -0.5)), F.P((2.5, -0.25)), F.P((2.5, -0.9)), F.P((3.1, -0.1)), F.P((3.1, -0.5))))
    TRX["3455_q4"] = (1.8 < r, 2.5 == r, 3.1 > r)
    return F.code()


def tr3455_q5_corrige():
    F = Fig(0.9)
    O = E3455["O"]
    F.cercle(O, 2.5, "otMuted,line width=.6pt")
    F.arc(O, 2.5, 215, 290, OR + ",line width=2pt")
    F.arc(O, 2.5, 290, 575, VE + ",line width=2pt")
    F.pt(E3455["C"], "C", 215, d=0.18)
    F.pt(E3455["D"], "D", 290, d=0.18)
    F.pt(O, "O", 90, coul="otMuted", d=0.17)
    F.texte(pol(O, 1.9, 252), r"arc 1", "center", "txt", OR)
    F.texte(pol(O, 1.9, 75), r"arc 2", "center", "txt", VE)
    TRX["3455_q5"] = 2
    return F.code()


def tr3447_q2_corrige():
    F = Fig(1.0)
    a = ANG47
    H, B = E3447["H"], E3447["B"]
    F.seg(pol(O47, 1.5, a), pol(O47, 7.4, a))
    F.equerre(H, a + 180, a + 90, la=2.0, lb=2.9)
    F.droite(pol(H, -0.9, a + 90), pol(H, 3.4, a + 90), 0, 1, "rep")
    F.droit(H, pol(H, 1, a), pol(H, 1, a + 90), 0.22, VE)
    F.add(r"\draw[%s,line width=.9pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] %s -- %s;"
          % (OR, F.P(pol(pol(O47, 2.2, a), 0.45, a - 90)), F.P(pol(pol(O47, 3.9, a), 0.45, a - 90))))
    F.texte(pol(pol(O47, 3.05, a), 0.75, a - 90), "glisser", "north", "txt", OR)
    F.pt(H, "H", a - 45, coul=VE, d=0.2)
    F.pt(B, "B", a, d=0.2)
    F.nom(pol(H, 3.4, a + 90), "(d_2)", a + 180, 0.14, VE)
    F.nom(pol(O47, 7.4, a), "(d)", a - 90, 0.16)
    TRX["3447_q2"] = round(abs((B[0] - H[0]) * math.cos(math.radians(a)) + (B[1] - H[1]) * math.sin(math.radians(a))), 9)
    return F.code()


def tr3447_q5_corrige():
    F = Fig(1.0)
    a = ANG47
    H, B = E3447["H"], E3447["B"]
    F.seg(pol(O47, 1.5, a), pol(O47, 7.4, a), "rep")
    F.droite(pol(B, -2.2, a), pol(B, 2.2, a), 0, 1, "rep")
    F.droite(pol(H, -0.9, a + 90), pol(H, 3.4, a + 90), 0, 1)
    F.droit(H, pol(H, 1, a), pol(H, 1, a + 90), 0.22, OR)
    F.droit(B, pol(B, 1, a), pol(B, 1, a - 90), 0.22, OR)
    F.pt(H, "H", a - 45, d=0.2)
    F.pt(B, "B", a + 135, d=0.2)
    F.nom(pol(O47, 7.4, a), "(d)", a - 90, 0.16, VE)
    F.nom(pol(B, 2.2, a), "(d_3)", a - 90, 0.16, VE)
    F.nom(pol(H, 3.4, a + 90), "(d_2)", a + 180, 0.14)
    TRX["3447_q5"] = True
    return F.code()


def tr3448_q1_corrige():
    F = Fig(0.9)
    # a) deux perpendiculaires à (d3)
    F.seg((-0.2, 0), (2.4, 0))
    F.seg((0.5, -0.3), (0.5, 1.9), "rep")
    F.seg((1.7, -0.3), (1.7, 1.9), "rep")
    F.droit((0.5, 0), (1.5, 0), (0.5, 1), 0.18, OR)
    F.droit((1.7, 0), (2.7, 0), (1.7, 1), 0.18, OR)
    F.nom((2.4, 0), "(d_3)", 0, 0.1)
    F.nom((0.5, 1.9), "(d_1)", 90, 0.1, VE)
    F.nom((1.7, 1.9), "(d_2)", 90, 0.1, VE)
    F.texte((1.1, -0.75), r"a) $(d_1) \mathbin{//} (d_2)$", "north", "lab", VE)
    # b) deux parallèles et une perpendiculaire
    x0 = 3.6
    F.seg((x0 - 0.2, 0.3), (x0 + 2.2, 0.3))
    F.seg((x0 - 0.2, 1.4), (x0 + 2.2, 1.4))
    F.seg((x0 + 1.0, -0.3), (x0 + 1.0, 1.9), "rep")
    F.droit((x0 + 1.0, 0.3), (x0 + 2, 0.3), (x0 + 1.0, 1.3), 0.18, OR)
    F.droit((x0 + 1.0, 1.4), (x0 + 2, 1.4), (x0 + 1.0, 0.4), 0.18, VE)
    F.nom((x0 + 2.2, 0.3), "(e_1)", 0, 0.1)
    F.nom((x0 + 2.2, 1.4), "(e_2)", 0, 0.1)
    F.nom((x0 + 1.0, 1.9), "(e_3)", 90, 0.1, VE)
    F.texte((x0 + 1.0, -0.75), r"b) $(e_3) \perp (e_2)$", "north", "lab", VE)
    # c) deux parallèles à une même droite
    x1 = 7.6
    for y, n, st, c in ((0.0, "f_1", "rep", VE), (0.8, "f_2", "geoTrait", "otInk"), (1.6, "f_3", "rep", VE)):
        F.seg((x1 - 0.2, y), (x1 + 2.0, y), st)
        F.nom((x1 + 2.0, y), "(%s)" % n, 0, 0.1, c)
    F.texte((x1 + 1.0, -0.75), r"c) $(f_1) \mathbin{//} (f_3)$", "north", "lab", VE)
    TRX["3448_q1"] = ("//", "⊥", "//")
    return F.code()


def tr3448_q3_corrige():
    F = Fig(1.0, seed=11)
    A, B, C, D, E = (E3448[n] for n in "ABCDE")
    F.seg(A, B, "mainV")
    F.seg(D, E, "mainV")
    F.seg(B, C, "main")
    F.seg(C, D, "main")
    F.seg(D, A, "main")
    F.droit(B, A, C, 0.22, OR)
    F.droit(E, D, B, 0.22, OR)
    F.pt(A, "A", 225, d=0.17)
    F.pt(B, "B", 315, d=0.17)
    F.pt(C, "C", 45, d=0.17)
    F.pt(D, "D", 135, d=0.17)
    F.pt(E, "E", 0, d=0.17)
    legende(F, (2.5, -0.35), r"$(AB) \perp (BC)$ et $(DE) \perp (BC)$", VE)
    TRX["3448_q3"] = (B[0] - A[0]) * (C[0] - B[0]) + (B[1] - A[1]) * (C[1] - B[1]) == 0 and \
        (E[0] - D[0]) * (C[0] - B[0]) + (E[1] - D[1]) * (C[1] - B[1]) == 0
    return F.code()


def tr3452_q1_corrige():
    F = Fig(0.95)
    A, B, M = E3452["A"], E3452["B"], E3452["M"]
    F.seg(A, B)
    F.tick(A, M, 1, VE)
    F.tick(M, B, 1, VE)
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    F.pt(M, "M", 90, coul=VE, d=0.2)
    F.texte((1.85, 0.12), cm(3.7), "south", "lab", VE)
    F.texte((5.55, 0.12), cm(3.7), "south", "lab", VE)
    _fleche(F, 0, 7.4, -0.55, cm(7.4), "otMuted", True, "otInk")
    TRX["3452_q1"] = (dist(A, M), dist(M, B))
    return F.code()


def tr3452_q4_corrige():
    F = Fig(0.75)
    A, B, D = E3452["A"], E3452["B"], E3452["D"]
    F.seg(A, B, "rep")
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    F.pt(D, "D", 270, coul=VE, d=0.2)
    F.texte((1.5, 0.15), cm(3), "south", "lab", VE)
    F.texte((5.2, 0.15), cm(4.4), "south", "lab", VE)
    F.texte((3.7, -0.85), r"$3 + 4{,}4 = 7{,}4$ : $D$ est sur $[AB]$", "north", "lab", VE)
    dy = -4.6
    A2, B2 = (0.0, dy), (7.4, dy)
    E2 = inter_cercles(A2, 3, B2, 5, True)
    F.seg(A2, B2)
    F.seg(A2, E2, "orangeT")
    F.seg(E2, B2, "orangeT")
    F.pt(A2, "A", 180, d=0.17)
    F.pt(B2, "B", 0, d=0.17)
    F.pt(E2, "E", 90, coul=OR, d=0.2)
    F.lcote(A2, E2, cm(3), B2, coul=OR)
    F.lcote(E2, B2, cm(5), A2, coul=OR)
    F.texte((3.7, dy - 0.3), r"$3 + 5 = 8 > 7{,}4$ : $E$ n'est pas sur $[AB]$", "north", "lab", OR)
    TRX["3452_q4"] = (dist(A, D) + dist(D, B), round(dist(A2, E2) + dist(E2, B2), 9))
    return F.code()


def tr3452_q5_corrige():
    F = Fig(0.95)
    R_, S_ = (0.0, 0.0), (5.6, 0.0)
    I = (2.8, 0.0)
    F.seg(R_, S_)
    F.tick(R_, I, 1, VE)
    F.tick(I, S_, 1, VE)
    F.pt(R_, "R", 180, d=0.17)
    F.pt(S_, "S", 0, d=0.17)
    F.pt(I, "I", 90, coul=VE, d=0.2)
    F.texte((1.4, 0.12), cm(2.8), "south", "lab")
    F.texte((4.2, 0.12), cm(2.8), "south", "lab", VE)
    _fleche(F, 0, 5.6, -0.55, r"$RS = 2 \times 2{,}8 = 5{,}6$ cm", VE)
    TRX["3452_q5"] = (dist(R_, I), dist(R_, S_))
    return F.code()


def tr3451_q1_corrige():
    k = 1.0
    F = Fig(k)
    for i, (n, v, c) in enumerate((("AH", 3, VE), ("AM", 3.4, NA), ("AN", 5, NA))):
        y = -i * 0.6
        F.add(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] %s rectangle %s;"
              % ("otGreen!35" if c == VE else "otSky", F.P((0, y)), F.P((v, y + 0.4))))
        F.texte((-0.12, y + 0.2), r"$%s$" % n, "east", "lab", c)
        F.texte((v + 0.12, y + 0.2), cm(v), "west", "lab", c)
    F.texte((0, -1.45), r"$3 < 3{,}4 < 5$ : $AH < AM < AN$", "north west", "lab", VE)
    TRX["3451_q1"] = sorted((3, 3.4, 5))
    return F.code()


def tr3451_q3_corrige():
    k = 0.8
    F = Fig(k)
    H, A = E3451["H"], E3451["A"]
    F.seg((-4.0, 0), (4.2, 0))
    F.cercle(A, 2.8, "orangeT")
    F.seg(A, H, "rep")
    F.droit(H, (1, 0), A, 0.22, VE)
    F.pt(A, "A", 90, d=0.17)
    F.pt(H, "H", 210, coul=VE, d=0.2)
    F.texte((0.12, 1.5), cm(3), "west", "lab", VE)
    F.texte(pol(A, 2.95, 20), r"cercle de rayon $2{,}8$ cm", "west", "txt", OR)
    F.nom((4.2, 0), "(d)", 90, 0.14)
    legende(F, (0, -0.75), r"$2{,}8 < 3$ : le cercle ne touche pas $(d)$", OR)
    TRX["3451_q3"] = round(A[1] - 2.8, 9)
    return F.code()


def tr3458_q2_corrige():
    k = 0.75
    F = Fig(k)
    for i, (m, c) in enumerate(((200, VE), (250, VE), (150, OR))):
        y = -i * 0.75
        L = m / 50
        F.seg((0, y), (L, y), c + ",line width=1.4pt")
        for t in range(int(L) + 1):
            F.seg((t, y - 0.1), (t, y + 0.1), c + ",line width=.6pt")
        F.texte((-0.15, y), r"$%d$ m" % m, "east", "lab", "otNavy")
        F.texte((L + 0.15, y), r"$%d \div 50 = %d$ cm" % (m, m // 50), "west", "lab", c)
    F.texte((0, 0.35), r"$1$ cm sur la carte $= 50$ m", "south west", "txt", "otMuted")
    TRX["3458_q2"] = [m // 50 for m in (200, 250, 150)]
    return F.code()


def tr3456_q2_corrige():
    k = 0.58
    F = Fig(k)
    A, B, P = E3456["A"], E3456["B"], E3456["P"]
    F.seg((-0.5, 0), (12.5, 0))
    F.arc(P, 5, 0, 180, "compas,line width=1pt")
    F.pt(A, "A", 270, d=0.2)
    F.pt(B, "B", 270, d=0.2)
    F.pt(P, "P", 270, d=0.2)
    F.pt((1, 0), None, coul=VE)
    F.texte(pol(P, 5.25, 115), r"corde : $5$ m", "south east", "txt", VE)
    _fleche(F, 0, 6, -1.35, r"$PA = 12 \div 2 = 6$ m", RG)
    legende(F, (6, -2.45), r"$6 > 5$ : le coin $A$ est trop loin", RG)
    TRX["3456_q2"] = (dist(P, A), 6 > 5)
    return F.code()


def tr3456_q4_corrige():
    k = 0.45
    F = Fig(k)
    A, B, C, D, P, Q = (E3456[n] for n in "ABCDPQ")
    F.poly([A, B, C, D])
    F.add(r"\fill[otGreen!22] %s -- %s arc (0:180:%s) -- cycle;" % (F.P((1, 0)), F.P((11, 0)), f(5 * k)))
    F.arc(P, 5, 0, 180, "compas,line width=1pt")
    F.seg(P, Q, "orangeT")
    F.droit(Q, D, P, 0.2, OR)
    F.pt(P, "P", 270, d=0.2)
    F.pt(Q, "Q", 90, coul=OR, d=0.2)
    for n, a in (("A", 225), ("B", 315), ("C", 45), ("D", 135)):
        F.pt(E3456[n], n, a, d=0.17)
    F.texte((6.3, 6.5), r"$PQ = 8$ m", "west", "lab", OR)
    F.seg(P, pol(P, 5, 150), VE + ",line width=.9pt")
    F.lcote(P, pol(P, 5, 150), r"$5$ m", Q, coul=VE)
    legende(F, (6, -1.25), r"$8 > 5$ : l'abreuvoir est hors d'atteinte", OR)
    TRX["3456_q4"] = (dist(P, Q), 8 > 5)
    return F.code()


def tr3456_q5_corrige():
    k = 0.45
    F = Fig(k)
    A, B, C, D, P, Q = (E3456[n] for n in "ABCDPQ")
    F.add(r"\fill[otGreen!22] %s -- %s arc (0:180:%s) -- cycle;" % (F.P(A), F.P(B), f(6 * k)))
    F.poly([A, B, C, D])
    F.arc(P, 6, 0, 180, "compas,line width=1pt")
    F.seg(P, Q, "orangeT")
    F.pt(P, "P", 270, d=0.2)
    F.pt(A, "A", 225, coul=VE, d=0.17)
    F.pt(B, "B", 315, coul=VE, d=0.17)
    F.pt(C, "C", 45, d=0.17)
    F.pt(D, "D", 135, d=0.17)
    F.pt(Q, "Q", 90, coul=OR, d=0.2)
    F.seg(P, pol(P, 6, 150), VE + ",line width=.9pt")
    F.lcote(P, pol(P, 6, 150), r"$6$ m", Q, coul=VE)
    F.texte((6.3, 7.1), r"$6 < 8$", "west", "lab", OR)
    legende(F, (6, -1.25), r"$PA = PB = 6$ m : coins atteints, corde tendue", VE)
    TRX["3456_q5"] = (dist(P, A), dist(P, B), 6 < 8)
    return F.code()


def tr3457_q3_corrige():
    F = Fig(0.7)
    A, B, O, C, D = (E3457[n] for n in "ABOCD")
    F.cercle(O, 3, "otMuted,line width=.6pt")
    F.seg(A, B, "rep")
    F.seg(C, D, OR + ",line width=1.1pt")
    F.droit(O, B, C, 0.2, NA)
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    F.pt(O, "O", 225, d=0.2)
    F.pt(C, "C", 90, coul=OR, d=0.17)
    F.pt(D, "D", 270, coul=OR, d=0.17)
    F.texte((-1.5, 0.15), r"$3$", "south", "lab", VE)
    F.texte((1.5, 0.15), r"$3$", "south", "lab", VE)
    F.texte((0.15, 1.5), r"$3$", "west", "lab", OR)
    F.texte((0.15, -1.5), r"$3$", "west", "lab", OR)
    legende(F, (0, -3.8), r"$AB = CD = 3 + 3 = 6$ cm : deux diamètres", VE)
    TRX["3457_q3"] = (dist(A, B), dist(C, D))
    return F.code()


def tr3457_q6_corrige():
    F = Fig(0.7)
    O, C = E3457["O"], E3457["C"]
    M = (2.4, 3.0)
    F.cercle(O, 3, "geoTrait")
    F.seg((-4.2, 3), (4.2, 3), "rep")
    F.seg(O, C, "rep")
    F.seg(O, M, "orangeT")
    F.droit(C, (1, 3), O, 0.2, VE)
    F.pt(O, "O", 225, d=0.2)
    F.pt(C, "C", 135, coul=VE, d=0.2)
    F.pt(M, "M", 60, coul=OR, d=0.2)
    F.nom((4.2, 3), r"(\Delta)", 0, 0.12, VE)
    F.texte((-0.12, 1.5), r"$3$", "east", "lab", VE)
    legende(F, (0, -3.35), r"$OM > OC = 3$ : $M$ est hors du cercle", OR)
    TRX["3457_q6"] = (dist(O, C), round(dist(O, M), 3))
    return F.code()


for _nom, _fn in (("tr3440_q1_corrige", tr3440_q1_corrige), ("tr3440_q5_corrige", tr3440_q5_corrige),
                  ("tr3446_q3_corrige", tr3446_q3_corrige), ("tr3446_q4_corrige", tr3446_q4_corrige),
                  ("tr3455_q4_corrige", tr3455_q4_corrige), ("tr3455_q5_corrige", tr3455_q5_corrige),
                  ("tr3447_q2_corrige", tr3447_q2_corrige), ("tr3447_q5_corrige", tr3447_q5_corrige),
                  ("tr3448_q1_corrige", tr3448_q1_corrige), ("tr3448_q3_corrige", tr3448_q3_corrige),
                  ("tr3452_q1_corrige", tr3452_q1_corrige), ("tr3452_q4_corrige", tr3452_q4_corrige),
                  ("tr3452_q5_corrige", tr3452_q5_corrige), ("tr3451_q1_corrige", tr3451_q1_corrige),
                  ("tr3451_q3_corrige", tr3451_q3_corrige), ("tr3458_q2_corrige", tr3458_q2_corrige),
                  ("tr3456_q2_corrige", tr3456_q2_corrige), ("tr3456_q4_corrige", tr3456_q4_corrige),
                  ("tr3456_q5_corrige", tr3456_q5_corrige), ("tr3457_q3_corrige", tr3457_q3_corrige),
                  ("tr3457_q6_corrige", tr3457_q6_corrige)):
    FIGURES[_nom] = _fn()
