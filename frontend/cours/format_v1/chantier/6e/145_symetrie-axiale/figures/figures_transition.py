# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (classe Fig, sym(), proj(),
grille(), axe(), pointsym(), pointilles(), pol(), lerp(), dist(), vert(), legende() et données P24, A30…, DONNEES du
chapitre). Chaque symétrique est calculé par sym() ; les valeurs écrites sont recontrôlées dans
verif_transition_145.py (TRX)."""
TRX = {}
_R = "otRed!85!black"


def _pas(F, p, q, coul, txt=None, cote="north"):
    """Flèche de p à q (déplacement en carreaux), avec un nombre à côté."""
    F.add(r"\draw[%s,line width=1pt,-{Stealth[length=1.8mm]}] %s -- %s;" % (coul, F.P(p), F.P(q)))
    if txt:
        m = lerp(p, q, 0.5)
        dy = 0.14 / F.k
        F.texte((m[0], m[1] + dy if cote == "south" else m[1] - dy), txt, cote, "lab", coul)


# ============================================================== COURS
def cours_equerre_compas():
    k = 0.8
    F = Fig(k)
    a, b = (0.0, -0.6), (0.0, 4.2)
    axe(F, a, b, "(d)", 90, 0.12)
    P = (-3.0, 1.8)
    Pp = sym(P, a, b)
    H = proj(P, a, b)
    pointsym(F, P, Pp, VE)
    F.droit(H, b, P, 0.2, VE)
    F.pt(P, "P", 180, d=0.17)
    F.pt(Pp, "P'", 0, coul=VE, d=0.17)
    F.pt(H, "H", 300, coul=VE, d=0.25)
    F.texte((-1.5, 1.95), r"$3$ cm", "south", "lab", "otInk")
    F.texte((1.5, 1.95), vert(r"$3$ cm"), "south", "lab")
    legende(F, (0, -0.85), r"$PP' = 3 + 3 = 6$ cm", VE)
    TRX["cours_equerre_compas"] = (round(dist(P, H), 9), round(dist(H, Pp), 9))
    return F.code()


def cours_diagonale():
    k = 0.45
    F = Fig(k)
    grille(F, 0, 0, 7, 7)
    axe(F, (0, 0), (7, 7), "(d)", 45, 0.12)
    K, Kp = (2, 5), (5, 2)
    pointsym(F, K, Kp, VE)
    F.pt((0, 0), "O", 225, d=0.17)
    F.pt(K, None)
    F.pt(Kp, None, coul=VE)
    F.texte(K, r"$(2 ; 5)$", "south east", "lab", "otInk")
    F.texte(Kp, vert(r"$(5 ; 2)$"), "north west", "lab")
    legende(F, (3.5 * k, -0.6), vert("on échange les deux nombres"))
    TRX["cours_diagonale"] = sym(K, (0, 0), (7, 7))
    return F.code()


def cours_triangle_conserve():
    k = 0.5
    F = Fig(k)
    S = (-7.5, 0.0)
    T = (-1.5, 0.0)
    R = pol(S, 4, 55.77113)
    axe(F, (0, -0.8), (0, 4.4), "(d)", 90, 0.12)
    tri = [R, S, T]
    im = [(-p[0], p[1]) for p in tri]
    F.fill(tri, "otSky")
    F.poly(tri, "geoTrait,line width=1.1pt")
    F.fill(im, "otGreen!10")
    F.poly(im, "rep")
    for (p, q, o, t) in ((R, S, T, "4"), (S, T, R, "6"), (R, T, S, "5")):
        F.lcote(p, q, r"$%s$" % t, o)
    for (p, q, o, t) in ((im[0], im[1], im[2], "4"), (im[1], im[2], im[0], "6"), (im[0], im[2], im[1], "5")):
        F.lcote(p, q, vert(r"$%s$" % t), o)
    for p, n, a in ((R, "R", 90), (S, "S", 225), (T, "T", 315)):
        F.pt(p, n, a, d=0.15)
    for p, n, a in ((im[0], "R'", 90), (im[1], "S'", 315), (im[2], "T'", 225)):
        F.pt(p, n, a, coul=VE, d=0.15)
    legende(F, (0, -0.65), vert(r"mêmes longueurs, mêmes angles : périmètre $4 + 6 + 5 = 15$"))
    TRX["cours_triangle_conserve"] = (round(dist(R, S), 6), round(dist(S, T), 6), round(dist(R, T), 3))
    return F.code()


def cours_coeur():
    k = 0.42
    F = Fig(k)
    grille(F, -5, -1, 5, 7)
    axe(F, (0, -1.4), (0, 7.4), "(d)", 90, 0.12)
    gauche = [(0, 0), (-3, 3), (-4, 5), (-2, 6), (0, 5)]
    droite = [(-p[0], p[1]) for p in gauche]
    F.poly(gauche, "geoTrait,line width=1.2pt", ferme=False)
    F.poly(droite, "rep", ferme=False)
    for p, n, a in zip(gauche[1:4], "QRS", (180, 180, 135)):
        F.pt(p, n, a, d=0.15)
    for p, n, a in zip(droite[1:4], ("Q'", "R'", "S'"), (0, 0, 45)):
        F.pt(p, n, a, coul=VE, d=0.15)
    F.pt((0, 0), "P", 210, d=0.2)
    F.pt((0, 5), "U", 225, d=0.22)
    TRX["cours_coeur"] = droite
    return F.code()


FIGURES["cours_equerre_compas"] = cours_equerre_compas()
FIGURES["cours_diagonale"] = cours_diagonale()
FIGURES["cours_triangle_conserve"] = cours_triangle_conserve()
FIGURES["cours_coeur"] = cours_coeur()


# ============================================================== CORRIGÉS
def tr3524_q1_corrige():
    k = 0.45
    F = Fig(k)
    grille(F, 2, 4, 10, 8)
    axe(F, (6, 3.6), (6, 8.4), "(d)", 90, 0.12)
    A = P24["A"]
    Ap = (12 - A[0], A[1])
    _pas(F, A, (6, A[1]), OR, r"$2$", "south")
    _pas(F, (6, A[1]), Ap, VE, r"$2$", "south")
    F.pt(A, "A", 180, d=0.17)
    F.pt(Ap, "A'", 0, coul=VE, d=0.17)
    legende(F, (6 * k, 3.4 * k), vert("même ligne : 2 carreaux jusqu'à l'axe, 2 de l'autre côté"))
    TRX["3524_q1"] = Ap
    return F.code()


def tr3524_q5_corrige():
    k = 0.45
    F = Fig(k)
    grille(F, 2, 4, 10, 8)
    axe(F, (6, 3.6), (6, 8.4), "(d)", 90, 0.12)
    A = P24["A"]
    Ap = (12 - A[0], A[1])
    pointsym(F, A, Ap, VE)
    F.droit((6, A[1]), Ap, (6, 7), 0.18, VE)
    F.pt(A, "A", 180, d=0.17)
    F.pt(Ap, "A'", 0, coul=VE, d=0.17)
    legende(F, (6 * k, 3.4 * k), vert(r"angle droit et milieu sur $(d)$ ; $AA' = 4$ carreaux"))
    TRX["3524_q5"] = Ap[0] - A[0]
    return F.code()


def _axe3530(F):
    axe(F, (0, -0.2), (0, 6.2), "(d)", 90, 0.12)


def tr3530_q2_corrige():
    k = 0.8
    F = Fig(k)
    _axe3530(F)
    B, Bp = DONNEES["ex3530"]["B"], DONNEES["ex3530"]["B2"]
    pointilles(F, B, Bp, _R)
    F.pt(B, "B", 180, d=0.17)
    F.pt(Bp, "B'", 0, coul=_R, d=0.17)
    F.texte((B[0] / 2, B[1] + 0.12), r"$1{,}5$ cm", "south", "lab", _R)
    F.texte((Bp[0] / 2, B[1] + 0.12), r"$2{,}5$ cm", "south", "lab", _R)
    legende(F, (0, -0.4), r"\textcolor{otRed!85!black}{$1{,}5 \neq 2{,}5$ : pas symétriques}")
    TRX["3530_q2"] = (abs(B[0]), Bp[0])
    return F.code()


def tr3530_q3_corrige():
    k = 0.8
    F = Fig(k)
    _axe3530(F)
    C, Cp = DONNEES["ex3530"]["C"], DONNEES["ex3530"]["C2"]
    pointilles(F, C, Cp, _R)
    F.seg((C[0], C[1]), (2.6, C[1]), "otMuted,line width=.6pt,dash pattern=on 2pt off 2pt")
    F.pt(C, "C", 180, d=0.17)
    F.pt(Cp, "C'", 0, coul=_R, d=0.17)
    legende(F, (0, -0.4), r"\textcolor{otRed!85!black}{$[CC']$ penché : pas perpendiculaire à $(d)$}")
    TRX["3530_q3"] = Cp[1] != C[1]
    return F.code()


def _figure3543(F, pts, axes):
    F.fill(pts, "otSky")
    F.poly(pts, "geoTrait,line width=1.1pt")
    for p, q in axes:
        F.seg(p, q, AXE_V)


def tr3543_q3_corrige():
    k = 0.6
    F = Fig(k)
    pts = DONNEES["ex3543"]["figures"][3]
    grille(F, 0, 0, 7, 7)
    c = (3.5, 3.5)
    _figure3543(F, pts, [((3.5, 0.2), (3.5, 6.8)), ((0.2, 3.5), (6.8, 3.5)), ((0.4, 0.4), (6.6, 6.6)), ((0.4, 6.6), (6.6, 0.4))])
    legende(F, (3.5 * k, -0.15), vert("figure 4 : 4 axes"))
    TRX["3543_q3"] = all(sorted(sym(p, c, (c[0] + dx, c[1] + dy)) for p in pts) == sorted(map(tuple, pts))
                         for dx, dy in ((0, 1), (1, 0), (1, 1), (1, -1)))
    return F.code()


def tr3543_q5_corrige():
    k = 0.6
    F = Fig(k)
    pts = [(x - 16, y) for x, y in DONNEES["ex3543"]["figures"][5]]
    grille(F, 0, 0, 6, 7)
    c = (3, 3.5)
    _figure3543(F, pts, [((3, 0.2), (3, 6.8)), ((0.2, 3.5), (5.8, 3.5))])
    legende(F, (3 * k, -0.15), vert("figure 6 : 2 axes"))
    TRX["3543_q5"] = [all(sorted(tuple(round(v, 9) for v in sym(p, c, (c[0] + dx, c[1] + dy))) for p in pts)
                          == sorted((float(x), float(y)) for x, y in pts) for dx, dy in d) for d in (((0, 1), (1, 0)), ((1, 1),))]
    return F.code()


def tr3527_q1_corrige():
    k = 0.45
    F = Fig(k)
    d = DONNEES["ex3527"]
    grille(F, 1, 0, 13, 10)
    axe(F, (7, -0.4), (7, 10.4), "(d)", 90, 0.12)
    chemin = [d["pts"][n] for n in "SABCDEF"]
    F.poly(chemin, "geoTrait,line width=1.1pt", ferme=False)
    for n in "ABCDE":
        F.pt(d["pts"][n], n, ANG27[n], d=0.15)
    for n in "SF":
        F.pt(d["pts"][n], n, ANG27[n], coul=VE, tc=VE, d=0.17)
    legende(F, (7 * k, -0.6 * k - 0.15), vert(r"$S$ et $F$ sont sur l'axe : ils ne bougent pas"))
    TRX["3527_q1"] = [n for n in "SABCDEF" if d["pts"][n] == d["img"][n]]
    return F.code()


def tr3527_q5_corrige():
    k = 0.45
    F = Fig(k)
    d = DONNEES["ex3527"]
    grille(F, 1, 1, 13, 5)
    axe(F, (7, 0.6), (7, 5.4), "(d)", 90, 0.12)
    C, Cp = d["pts"]["C"], d["img"]["C"]
    _pas(F, C, (7, 3), OR, r"$4$", "north")
    _pas(F, (7, 3), Cp, VE, r"$4$", "north")
    F.pt(C, "C", 180, d=0.17)
    F.pt(Cp, "C'", 0, coul=VE, d=0.17)
    legende(F, (7 * k, 0.5 * k), vert(r"$4 + 4 = 8$ carreaux"))
    TRX["3527_q5"] = Cp[0] - C[0]
    return F.code()


def tr3533_q1_corrige():
    k = 0.5
    F = Fig(k)
    grille(F, 0, 0, 8, 8)
    axe(F, (0, 0), (8, 8), "(d)", 45, 0.12)
    for P_ in (P33["B"], P33["A"]):
        H = proj(P_, (0, 0), (1, 1))
        _pas(F, P_, (P_[0] + 1, P_[1] - 1), OR)
        F.seg((P_[0] + 1, P_[1] - 1), H, OR + ",line width=.8pt,dash pattern=on 2pt off 2pt")
        F.pt(H, None, coul=VE)
    F.pt(P33["B"], "B", 180, d=0.17)
    F.pt(P33["A"], "A", 180, d=0.17)
    legende(F, (4 * k, -0.15), r"vers l'axe : $1$ carreau à droite et $1$ vers le bas à chaque pas", OR)
    TRX["3533_q1"] = (1, -1)
    return F.code()


def tr3533_q2_corrige():
    k = 0.5
    F = Fig(k)
    grille(F, 0, 0, 8, 8)
    axe(F, (0, 0), (8, 8), "(d)", 45, 0.12)
    B = P33["B"]
    Bp = sym(B, (0, 0), (1, 1))
    H = proj(B, (0, 0), (1, 1))
    _pas(F, B, H, OR)
    _pas(F, H, Bp, VE)
    F.pt(H, None, coul=VE)
    F.pt(B, "B", 180, d=0.17)
    F.pt(Bp, "B'", 270, coul=VE, d=0.17)
    legende(F, (4 * k, -0.15), vert(r"$1$ pas jusqu'à l'axe, $1$ pas après : $2$ à droite, $2$ plus bas"))
    TRX["3533_q2"] = (round(Bp[0], 9), round(Bp[1], 9))
    return F.code()


def tr3525_q3_corrige():
    k = 0.8
    F = Fig(k)
    d = DONNEES["ex3525"]
    O, H, M, M2 = d["O"], d["H"], d["M"], d["M2"]
    a, b = pol(O, -0.6, 30), pol(O, 5.6, 30)
    axe(F, a, b, "(d)", 30, 0.12)
    pointsym(F, M, M2, VE)
    F.droit(H, b, M, 0.2, VE)
    F.pt(M, "M", 120, d=0.17)
    F.pt(M2, "M'", 300, coul=VE, d=0.17)
    F.pt(H, "H", 345, coul=VE, d=0.25)
    F.lcote(M, H, r"$2{,}5$ cm", b, t=0.5)
    F.lcote(H, M2, vert(r"$2{,}5$ cm"), b, t=0.5)
    legende(F, (2.4 * k, -1.75 * k), vert(r"$[MM'] \perp (d)$ et $H$ milieu : $(d)$ est la médiatrice"))
    TRX["3525_q3"] = (round(dist(M, H), 9), round(dist(H, M2), 9))
    return F.code()


def tr3536_q4_corrige():
    k = 0.7
    F = Fig(k)
    A, B, C = (0.0, 0.0), (3.0, 0.0), (0.0, 4.0)
    F.add(r"\fill[otGreen!12] %s rectangle %s;" % (F.P(A), F.P((3, 4))))
    F.poly([A, B, (3, 4), C], "otMuted,line width=.6pt,dash pattern=on 3pt off 2pt")
    F.fill([A, B, C], "otGreen!30")
    F.poly([A, B, C], "rep")
    F.droit(A, B, C, 0.22, VE)
    F.texte((1.5, -0.12), r"$3$ cm", "north", "lab", "otInk")
    F.texte((-0.12, 2.0), r"$4$ cm", "east", "lab", "otInk")
    F.pt(A, "A'", 225, coul=VE, d=0.17)
    F.pt(B, "B'", 315, coul=VE, d=0.17)
    F.pt(C, "C'", 135, coul=VE, d=0.17)
    legende(F, (1.5 * k, -0.6), r"moitié du rectangle : $3 \times 4 \div 2 = 6$ cm²", VE)
    TRX["3536_q4"] = 3 * 4 / 2
    return F.code()


def tr3536_q5_corrige():
    k = 0.7
    F = Fig(k)
    s = lambda p: (-p[0], p[1])
    tri = [A36, B36, C36]
    im = [s(p) for p in tri]
    axe(F, (0, -1.0), (0, 5.4), "(d)", 90, 0.12)
    F.poly(tri, "geoTrait,line width=1.1pt")
    F.poly(im, "rep")
    M = lerp(B36, C36, 0.5)
    Mp = s(M)
    pointsym(F, M, Mp, OR, ticks=False)
    for (p, q, c) in ((B36, M, NA), (M, C36, NA), (im[1], Mp, VE), (Mp, im[2], VE)):
        F.tick(p, q, 1, c)
    F.pt(M, "M", 180, d=0.2)
    F.pt(Mp, "M'", 0, coul=VE, d=0.2)
    for p, n, a in ((B36, "B", 225), (C36, "C", 90), (im[1], "B'", 315), (im[2], "C'", 90)):
        F.pt(p, n, a, coul=VE if "'" in n else NA, d=0.15)
    legende(F, (0, -1.15 * k - 0.1), vert(r"$B'M' = M'C' = 2{,}5$ cm : $M'$ est le milieu de $[B'C']$"))
    TRX["3536_q5"] = (round(dist(im[1], Mp), 9), round(dist(Mp, im[2], ), 9))
    return F.code()


def tr3539_q1_corrige():
    k = 0.6
    F = Fig(k)
    O, r = DONNEES["ex3539"]["O"], DONNEES["ex3539"]["r"]
    Op = (-O[0], O[1])
    axe(F, (0, 0.2), (0, 4.6), "(d)", 90, 0.12)
    F.cercle(O, r, "geoTrait,line width=1.1pt")
    F.cercle(Op, r, "rep")
    pointsym(F, O, Op, OR)
    F.seg(Op, (Op[0] + r, Op[1]), VE + ",line width=.8pt")
    F.texte((Op[0] + r / 2, Op[1] + 0.1), vert(r"$1{,}5$"), "south", "lab")
    F.pt(O, "O", 90, d=0.17)
    F.pt(Op, "O'", 90, coul=VE, d=0.17)
    legende(F, (0, (O[1] - r) * k - 0.2), vert(r"centre $O'$, même rayon $1{,}5$ cm"))
    TRX["3539_q1"] = (Op, r)
    return F.code()


def tr3539_q2_corrige():
    k = 0.6
    F = Fig(k)
    O, r = DONNEES["ex3539"]["O"], DONNEES["ex3539"]["r"]
    Op = (-O[0], O[1])
    axe(F, (0, 1.2), (0, 4.6), "(d)", 90, 0.12)
    F.cercle(O, r, "geoTrait,line width=1.1pt")
    F.cercle(Op, r, "rep")
    F.add(r"\fill[otOrange!30] %s rectangle %s;" % (F.P((O[0] + r, O[1] - 0.12)), F.P((Op[0] - r, O[1] + 0.12))))
    F.pt(O, None)
    F.pt(Op, None, coul=VE)
    F.add(r"\draw[otMuted,line width=.6pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] %s -- %s;"
          % (F.P((O[0], O[1] - r - 0.4)), F.P((Op[0], O[1] - r - 0.4))))
    F.texte((0, O[1] - r - 0.55), r"$OO' = 2{,}5 + 2{,}5 = 5$ cm", "north", "lab", "otInk")
    legende(F, (0, (O[1] - r - 1.4) * k), r"$1{,}5 + 1{,}5 = 3$ et $3 < 5$ : aucun point commun", OR)
    TRX["3539_q2"] = (2 * abs(O[0]), 2 * r)
    return F.code()


def _figure3540(F, droite=True, angB=300):
    U, V = DONNEES["ex3540"]["U"], DONNEES["ex3540"]["V"]
    T, Tb = DONNEES["ex3540"]["T"], DONNEES["ex3540"]["Tb"]
    F.poly([T[n] for n in "ABC"], "geoTrait,line width=1.1pt")
    F.poly([Tb[n] for n in "ABC"], "geoTrait,line width=1.1pt")
    for n, a in (("A", 180), ("B", angB), ("C", 90)):
        F.pt(T[n], n, a, d=0.15)
    for n, a in (("A", 0), ("B", 240), ("C", 90)):
        F.pt(Tb[n], n + "'", a, d=0.15)
    if droite:
        F.seg(pol(U, -1.6, 75), pol(U, 4.6, 75), AXE_V)
        F.nom(pol(U, 4.6, 75), "(d)", 75, 0.12, VE)
    return U, V, T, Tb


def tr3540_q3_corrige():
    k = 0.7
    F = Fig(k)
    U, V, T, Tb = _figure3540(F)
    C, Cp = T["C"], Tb["C"]
    pointsym(F, C, Cp, OR)
    H = proj(C, U, V)
    F.droit(H, V, Cp, 0.18, OR)
    legende(F, (0, -1.7 * k), r"$[CC'] \perp (d)$ et son milieu est sur $(d)$", VE)
    TRX["3540_q3"] = round(dist(H, C) - dist(H, Cp), 9)
    return F.code()


def tr3540_q4_corrige():
    k = 0.7
    F = Fig(k)
    U, V, T, Tb = _figure3540(F, angB=200)
    A, Bp = T["A"], Tb["B"]
    m = lerp(A, Bp, 0.5)
    u = (-(Bp[1] - A[1]), Bp[0] - A[0])
    n = (u[0] ** 2 + u[1] ** 2) ** 0.5
    u = (u[0] / n, u[1] / n)
    F.seg((m[0] - 1.6 * u[0], m[1] - 1.6 * u[1]), (m[0] + 3.6 * u[0], m[1] + 3.6 * u[1]),
          _R + ",line width=1pt,dash pattern=on 4pt off 2pt")
    pointilles(F, A, Bp, _R)
    legende(F, (0, -1.7 * k), r"\textcolor{otRed!85!black}{la médiatrice de $[AB']$ n'est pas l'axe $(d)$}")
    TRX["3540_q4"] = abs(dist(U, A) - dist(U, Bp)) > 0.1
    return F.code()


def _billard(F, haut=12):
    k = F.k
    grille(F, 0, 0, 16, haut)
    F.fill([(0, 0), (16, 0), (16, 8), (0, 8)], "otGreen!8,opacity=.6")
    F.poly([(0, 0), (16, 0), (16, 8), (0, 8)], "geoTrait,line width=1.1pt")
    F.seg((0, 8), (16, 8), "otNavy,line width=2.4pt")


def tr3538_q4_corrige():
    k = 0.35
    F = Fig(k)
    _billard(F)
    B, T, T2, R = (DONNEES["ex3538"][n] for n in ("B", "T", "T2", "R"))
    F.seg(B, T2, "otGreenDark,line width=.9pt,dash pattern=on 4pt off 2.5pt")
    F.seg(B, R, "rep")
    F.seg(R, T, "rep")
    pointsym(F, T, T2, OR)
    F.pt(R, "R", 120, coul=VE, d=0.22)
    F.pt(T2, "T'", 0, coul=VE, d=0.16)
    F.pt(B, "B", 225, d=0.2)
    F.pt(T, "T", 315, coul=_R, d=0.2)
    legende(F, (8 * k, -0.25), vert(r"$RT = RT'$ : $BR + RT = BT'$, une ligne droite"))
    TRX["3538_q4"] = round(dist(B, R) + dist(R, T) - dist(B, T2), 9)
    return F.code()


def tr3538_q5_corrige():
    k = 0.35
    F = Fig(k)
    _billard(F, 8)
    B, T, R = (DONNEES["ex3538"][n] for n in ("B", "T", "R"))
    p = B
    for i in range(6):
        q = (p[0] + 1, p[1] + 1)
        F.seg(p, q, VE + ",line width=1.3pt")
        p = q
    for i in range(4):
        q = (p[0] + 1, p[1] - 1)
        F.seg(p, q, OR + ",line width=1.3pt")
        p = q
    F.angle(R, (0, 8), B, 0.55, r"$45^{\circ}$", coul=VE, lr=1.0)
    F.angle(R, T, (16, 8), 0.55, r"$45^{\circ}$", coul=OR, lr=1.0)
    F.pt(B, "B", 225, d=0.2)
    F.pt(T, "T", 315, coul=_R, d=0.2)
    F.pt(R, "R", 90, coul=VE, d=0.2)
    legende(F, (8 * k, -0.25), r"$6 + 4 = 10$ diagonales ; deux angles de $45^{\circ}$", VE)
    TRX["3538_q5"] = (R[0] - B[0], T[0] - R[0])
    return F.code()


for _nom, _fn in (("tr3524_q1_corrige", tr3524_q1_corrige), ("tr3524_q5_corrige", tr3524_q5_corrige),
                  ("tr3530_q2_corrige", tr3530_q2_corrige), ("tr3530_q3_corrige", tr3530_q3_corrige),
                  ("tr3543_q3_corrige", tr3543_q3_corrige), ("tr3543_q5_corrige", tr3543_q5_corrige),
                  ("tr3527_q1_corrige", tr3527_q1_corrige), ("tr3527_q5_corrige", tr3527_q5_corrige),
                  ("tr3533_q1_corrige", tr3533_q1_corrige), ("tr3533_q2_corrige", tr3533_q2_corrige),
                  ("tr3525_q3_corrige", tr3525_q3_corrige), ("tr3536_q4_corrige", tr3536_q4_corrige),
                  ("tr3536_q5_corrige", tr3536_q5_corrige), ("tr3539_q1_corrige", tr3539_q1_corrige),
                  ("tr3539_q2_corrige", tr3539_q2_corrige), ("tr3540_q3_corrige", tr3540_q3_corrige),
                  ("tr3540_q4_corrige", tr3540_q4_corrige), ("tr3538_q4_corrige", tr3538_q4_corrige),
                  ("tr3538_q5_corrige", tr3538_q5_corrige)):
    FIGURES[_nom] = _fn()


def tr3530_q1_corrige():
    k = 0.8
    F = Fig(k)
    _axe3530(F)
    A, Ap = DONNEES["ex3530"]["A"], DONNEES["ex3530"]["A2"]
    pointsym(F, A, Ap, VE)
    F.droit((0, A[1]), Ap, (0, A[1] + 1), 0.2, VE)
    F.pt(A, "A", 180, d=0.17)
    F.pt(Ap, "A'", 0, coul=VE, d=0.17)
    legende(F, (0, -0.4), vert(r"angle droit et milieu sur $(d)$ : symétriques"))
    TRX["3530_q1"] = (abs(A[0]), Ap[0], A[1] == Ap[1])
    return F.code()


FIGURES["tr3530_q1_corrige"] = tr3530_q1_corrige()
