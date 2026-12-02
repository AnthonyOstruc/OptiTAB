# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (classe Fig, pol(), lerp(),
dist(), direc(), droite_mediatrice(), coder_mediatrice(), pointilles(), mediatrice_arcs(), cm(), vert(), legende() et
données A64, M64, PTS70, A68, DONNEES… du chapitre). Constructions en vraie grandeur ; distances et positions
recontrôlées dans verif_transition_144.py (TRX)."""
import math as _m

TRX = {}
_R = "otRed!85!black"


def _fleche(F, x0, x1, y, txt, coul="otMuted", dessous=True, tcoul=None):
    """Flèche de cote horizontale sans traits de rappel ; texte à côté de la flèche (coordonnées réelles)."""
    F.add(r"\draw[%s,line width=.6pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] %s -- %s;"
          % (coul, F.P((x0, y)), F.P((x1, y))))
    dy = 0.1 / F.k
    F.texte(((x0 + x1) / 2, y - dy if dessous else y + dy), txt, "north" if dessous else "south", "lab", tcoul or coul)


def _seg(F, A, B):
    F.seg(A, B, "geoTrait,line width=1.1pt")


def _inter(A, ra, B, rb, haut=True):
    d = dist(A, B)
    x = (ra * ra - rb * rb + d * d) / (2 * d)
    h = _m.sqrt(max(ra * ra - x * x, 0.0))
    u = ((B[0] - A[0]) / d, (B[1] - A[1]) / d)
    s = 1 if haut else -1
    return (A[0] + x * u[0] - s * h * u[1], A[1] + x * u[1] + s * h * u[0])


# ============================================================== COURS
def cours_reconnaitre():
    k = 0.55
    F = Fig(k)
    cas = []
    for i, (titre, ok, txt) in enumerate((("$(d_1)$", True, "milieu et angle droit : médiatrice"),
                                          ("$(d_2)$", False, r"milieu, mais $80^{\circ}$ : non"),
                                          ("$(d_3)$", False, r"angle droit, pas au milieu : non"))):
        y0 = -i * 3.6
        E, Fp = (0.0, y0), (5.0, y0)
        _seg(F, E, Fp)
        if i == 0:
            H = lerp(E, Fp, 0.5)
            F.seg((H[0], y0 - 1.3), (H[0], y0 + 1.5), "rep")
            F.tick(E, H, 1)
            F.tick(H, Fp, 1)
            F.droit(H, Fp, (H[0], y0 + 1), 0.2, VE)
            xh = H[0]
        elif i == 1:
            H = lerp(E, Fp, 0.5)
            F.seg(pol(H, -1.4, 80), pol(H, 1.6, 80), _R + ",line width=1pt")
            F.tick(E, H, 1)
            F.tick(H, Fp, 1)
            F.angle(H, Fp, pol(H, 1, 80), 0.45, None, coul=OR)
            xh = pol(H, 1.6, 80)[0]
        else:
            K = (2.0, y0)
            F.seg((K[0], y0 - 1.3), (K[0], y0 + 1.5), _R + ",line width=1pt")
            F.droit(K, Fp, (K[0], y0 + 1), 0.2)
            F.texte((1.0, y0 - 0.15), r"$2$", "north", "lab", _R)
            F.texte((3.5, y0 - 0.15), r"$3$", "north", "lab", _R)
            xh = K[0]
        F.pt(E, "E", 180, d=0.17)
        F.pt(Fp, "F", 0, d=0.17)
        F.texte((xh + 0.15, y0 + 1.5), titre, "west", "lab", VE if ok else _R)
        F.texte((6.0, y0), (vert(txt) if ok else r"\textcolor{otRed!85!black}{%s}" % txt), "west", "txt")
        cas.append(ok)
    TRX["cours_reconnaitre"] = cas
    return F.code()


def cours_equerre():
    k = 0.85
    F = Fig(k)
    R, S = (0.0, 0.0), (5.0, 0.0)
    I = (2.5, 0.0)
    F.add(r"\path[fill=otSky,draw=otMuted,line width=.6pt,fill opacity=.85] %s -- %s -- %s -- cycle;"
          % (F.P(I), F.P((I[0] + 1.6, 0)), F.P((I[0], 2.3))))
    _seg(F, R, S)
    F.seg((I[0], -1.2), (I[0], 2.6), "rep")
    F.tick(R, I, 1)
    F.tick(I, S, 1)
    F.droit(I, S, (I[0], 1), 0.2, VE)
    F.pt(R, "R", 180, d=0.17)
    F.pt(S, "S", 0, d=0.17)
    F.pt(I, "I", 225, coul=VE, d=0.22)
    _fleche(F, 0, 2.5, -0.55, r"$2{,}5$ cm", "otMuted", True, "otInk")
    _fleche(F, 2.5, 5, -0.55, r"$2{,}5$ cm", "otMuted", True, "otInk")
    TRX["cours_equerre"] = (5 / 2, 5 - 2.5)
    return F.code()


def cours_regions():
    k = 0.75
    F = Fig(k)
    A, B = (0.0, 0.0), (4.0, 0.0)
    F.add(r"\fill[otOrange!14] %s rectangle %s;" % (F.P((-1.6, -2.0)), F.P((2.0, 2.2))))
    F.add(r"\fill[otGreen!14] %s rectangle %s;" % (F.P((2.0, -2.0)), F.P((5.6, 2.2))))
    F.seg((2.0, -2.0), (2.0, 2.2), "rep")
    _seg(F, A, B)
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    F.texte((0.2, 1.6), r"plus près de $A$", "center", "txt", OR)
    F.texte((3.8, 1.6), r"plus près de $B$", "center", "txt", VE)
    legende(F, (2.0 * k, -2.05 * k), vert("sur la médiatrice : à égale distance"))
    TRX["cours_regions"] = (dist((0.5, 1), A) < dist((0.5, 1), B), dist((3.5, 1), B) < dist((3.5, 1), A))
    return F.code()


def cours_test_points():
    k = 0.8
    F = Fig(k)
    U, V = (0.0, 0.0), (5.0, 0.0)
    R = _inter(U, 4, V, 4, True)
    S = _inter(U, 3, V, 3.5, False)
    _seg(F, U, V)
    droite_mediatrice(F, U, V, 3.6, 2.6, "repTir")
    for P, c in ((R, VE), (S, _R)):
        pointilles(F, P, U, c)
        pointilles(F, P, V, c)
    F.pt(U, "U", 180, d=0.17)
    F.pt(V, "V", 0, d=0.17)
    F.pt(R, "R", 90, coul=VE, d=0.2)
    F.pt(S, "S", 270, coul=_R, d=0.2)
    F.lcote(R, U, vert(r"$4$"), V, t=0.5)
    F.lcote(R, V, vert(r"$4$"), U, t=0.5)
    F.lcote(S, U, r"\textcolor{otRed!85!black}{$3$}", V, t=0.5)
    F.lcote(S, V, r"\textcolor{otRed!85!black}{$3{,}5$}", U, t=0.5)
    TRX["cours_test_points"] = (round(dist(R, U), 9), round(dist(R, V), 9), round(dist(S, U), 9), round(dist(S, V), 9))
    return F.code()


def cours_isocele_base():
    k = 0.75
    F = Fig(k)
    E, Fp = (0.0, 0.0), (5.0, 0.0)
    M = (2.5, 0.0)
    G = (2.5, 4.0)
    droite_mediatrice(F, E, Fp, 5.0, 0.8, "repTir")
    for h in (2.2, 6.2):
        Gx = (2.5, h)
        F.poly([E, Fp, Gx], "otMuted,line width=.6pt,dash pattern=on 2.5pt off 1.5pt")
    F.fill([E, Fp, G])
    F.poly([E, Fp, G])
    F.tick(E, G, 2)
    F.tick(Fp, G, 2)
    _seg(F, E, Fp)
    F.pt(E, "E", 200, d=0.17)
    F.pt(Fp, "F", 340, d=0.17)
    F.pt(G, "G", 165, coul=VE, d=0.22)
    F.pt(M, None)
    legende(F, (2.5 * k, -0.8 * k - 0.15), vert(r"$G$ à $4$ cm au-dessus du milieu : $GE = GF$"))
    TRX["cours_isocele_base"] = round(dist(G, E) - dist(G, Fp), 12)
    return F.code()


FIGURES["cours_reconnaitre"] = cours_reconnaitre()
FIGURES["cours_equerre"] = cours_equerre()
FIGURES["cours_regions"] = cours_regions()
FIGURES["cours_test_points"] = cours_test_points()
FIGURES["cours_isocele_base"] = cours_isocele_base()


# ============================================================== ÉNONCÉS (données seules)
def _enonce_segment(L, ang=0.0, k=0.75, noms=("A", "B"), extra=None):
    F = Fig(k)
    A = (0.0, 0.0)
    B = pol(A, L, ang)
    _seg(F, A, B)
    F.pt(A, noms[0], ang + 180, d=0.17)
    F.pt(B, noms[1], ang, d=0.17)
    F.lcote(A, B, cm(L).replace(".", ","), (B[0] / 2, B[1] / 2 + 5), t=0.5)
    if extra:
        legende(F, (B[0] * k / 2, min(A[1], B[1]) * k - 0.55), extra, "otInk")
    return F, A, B


def tr3462_enonce():
    F, A, B = _enonce_segment(7)
    TRX["3462_enonce"] = dist(A, B)
    return F.code()


def tr3467_enonce():
    F, A, B = _enonce_segment(9, 25, 0.6)
    TRX["3467_enonce"] = round(dist(A, B), 9)
    return F.code()


def tr3470_enonce():
    F, A, B = _enonce_segment(8, 0, 0.7)
    TRX["3470_enonce"] = dist(A, B)
    return F.code()


def tr3468_enonce():
    F, B, C = _enonce_segment(7, 0, 0.75, ("B", "C"), r"base $[BC]$ ; on veut $AB = AC = 6$ cm")
    TRX["3468_enonce"] = dist(B, C)
    return F.code()


def tr3476_enonce():
    F, A, B = _enonce_segment(8, 0, 0.7)
    TRX["3476_enonce"] = dist(A, B)
    return F.code()


for _nom, _fn in (("tr3462_enonce", tr3462_enonce), ("tr3467_enonce", tr3467_enonce), ("tr3470_enonce", tr3470_enonce),
                  ("tr3468_enonce", tr3468_enonce), ("tr3476_enonce", tr3476_enonce)):
    FIGURES[_nom] = _fn()


# ============================================================== CORRIGÉS
def tr3461_q1_corrige():
    k = 0.85
    F = Fig(k)
    A, B = (0.0, 0.0), (3.0, 0.0)
    H = (1.0, 0.0)
    M = (1.5, 0.0)
    _seg(F, A, B)
    F.seg((1.0, -1.0), (1.0, 1.4), _R + ",line width=1pt")
    F.droit(H, B, (1.0, 1.0), 0.18)
    F.pt(M, None, coul=VE)
    F.texte((1.5, -0.2), "milieu", "north west", "txt", VE)
    F.texte((0.5, 0.15), r"$1$ cm", "south", "lab", _R)
    F.texte((2.2, 0.15), r"$2$ cm", "south", "lab", _R)
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    legende(F, (1.5 * k, -1.1 * k), r"\textcolor{otRed!85!black}{perpendiculaire, mais pas au milieu}")
    TRX["3461_q1"] = (1, 2)
    return F.code()


def tr3461_q2_corrige():
    k = 0.85
    F = Fig(k)
    C, D = (0.0, 0.0), (3.0, 0.0)
    M = (1.5, 0.0)
    _seg(F, C, D)
    F.seg(pol(M, -1.2, 62), pol(M, 1.4, 62), _R + ",line width=1pt")
    F.seg((1.5, -0.9), (1.5, 1.3), "repTir")
    F.tick(C, M, 1)
    F.tick(M, D, 1)
    F.droit(M, D, (1.5, 1), 0.18, VE)
    F.pt(C, "C", 180, d=0.17)
    F.pt(D, "D", 0, d=0.17)
    legende(F, (1.5 * k, -1.2 * k), r"\textcolor{otRed!85!black}{par le milieu, mais pas perpendiculaire}")
    TRX["3461_q2"] = 62 != 90
    return F.code()


def tr3461_q5_corrige():
    k = 0.85
    F = Fig(k)
    G, H = (0.0, 0.0), (3.0, 0.0)
    M = (1.5, 0.0)
    _seg(F, G, H)
    F.seg((1.5, -1.1), (1.5, 1.4), "geoTrait")
    F.tick(G, M, 1, VE)
    F.tick(M, H, 1, VE)
    F.droit(M, H, (1.5, 1), 0.2, VE)
    F.pt(G, "G", 180, d=0.17)
    F.pt(H, "H", 0, d=0.17)
    legende(F, (1.5 * k, -1.2 * k), vert("codages ajoutés : milieu et angle droit"))
    TRX["3461_q5"] = 2
    return F.code()


def tr3462_q1_corrige():
    F = Fig(0.75)
    A, B = (0.0, 0.0), (7.0, 0.0)
    M = (3.5, 0.0)
    _seg(F, A, B)
    F.tick(A, M, 1, VE)
    F.tick(M, B, 1, VE)
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    F.pt(M, "M", 90, coul=VE, d=0.22)
    _fleche(F, 0, 3.5, -0.55, r"$3{,}5$ cm", VE)
    _fleche(F, 3.5, 7, -0.55, r"$3{,}5$ cm", VE)
    legende(F, (3.5 * 0.75, -1.45), r"$7 \div 2 = 3{,}5$", VE)
    TRX["3462_q1"] = 7 / 2
    return F.code()


def tr3462_q4_corrige():
    k = 0.75
    F = Fig(k)
    A, B = (0.0, 0.0), (7.0, 0.0)
    M = (3.5, 0.0)
    N = (3.5, 3.0)
    _seg(F, A, B)
    droite_mediatrice(F, A, B, 3.8, 1.0)
    coder_mediatrice(F, A, B)
    pointilles(F, N, A, VE)
    pointilles(F, N, B, VE)
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    F.pt(N, "N", 30, coul=VE, d=0.2)
    F.texte((3.6, 1.5), r"$3$ cm", "west", "lab", "otInk")
    F.lcote(N, A, vert(r"$\approx 4{,}6$ cm"), B, t=0.45)
    F.lcote(N, B, vert(r"$\approx 4{,}6$ cm"), A, t=0.45)
    TRX["3462_q4"] = (round(dist(N, A), 1), round(dist(N, B), 1))
    return F.code()


def tr3462_q5_corrige():
    k = 0.75
    F = Fig(k)
    A, B = (0.0, 0.0), (7.0, 0.0)
    T = (3.0, 0.0)
    _seg(F, A, B)
    F.seg((3.0, -1.2), (3.0, 2.0), _R + ",line width=1pt")
    F.droit(T, B, (3.0, 1), 0.2)
    F.seg((3.5, -1.0), (3.5, 1.8), "repTir")
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    _fleche(F, 0, 3, -0.6, r"$3$ cm", _R)
    _fleche(F, 3, 7, -0.6, r"$4$ cm", _R)
    F.texte((3.6, 1.7), "médiatrice", "west", "txt", VE)
    legende(F, (3.5 * k, -1.5), r"\textcolor{otRed!85!black}{$3 \neq 4$ : la droite de Tom ne passe pas par le milieu}")
    TRX["3462_q5"] = (3, 7 - 3)
    return F.code()


def tr3464_q3_corrige():
    k = 0.7
    F = Fig(k)
    A, B, M = A64, B64, M64
    F.fill([A, B, M])
    F.poly([A, B, M], "rep")
    F.tick(M, A, 2, VE)
    F.tick(M, B, 2, VE)
    F.lcote(M, A, cm(5), B, coul=VE, t=0.3)
    F.lcote(M, B, cm(5), A, coul=VE, t=0.3)
    F.texte((3.0, -0.15), cm(6), "north", "lab", "otInk")
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    F.pt(M, "M", 90, d=0.17)
    legende(F, (3.0 * k, -0.75), vert(r"isocèle en $M$ : $5 + 5 + 6 = 16$ cm"))
    TRX["3464_q3"] = (round(dist(M, A), 9), round(dist(M, B), 9), dist(A, B))
    return F.code()


def tr3464_q4_corrige():
    k = 0.7
    F = Fig(k)
    A, B, P = A64, B64, P64
    F.add(r"\fill[otOrange!12] %s rectangle %s;" % (F.P((-1.2, -1.5)), F.P((3.0, 4.2))))
    _seg(F, A, B)
    F.seg((3.0, -1.5), (3.0, 4.2), "rep")
    pointilles(F, P, A, OR)
    pointilles(F, P, B, _R)
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    F.pt(P, "P", 135, coul=OR, d=0.2)
    F.texte((3.1, 3.9), "$(d)$", "west", "lab", VE)
    F.texte((0.9, -0.6), r"côté de $A$", "center", "txt", OR)
    legende(F, (2.2 * k, -1.6 * k), r"$P$ est du côté de $A$ : $PA < PB$", OR)
    TRX["3464_q4"] = dist(P, A) < dist(P, B)
    return F.code()


def tr3467_q3_corrige():
    k = 0.55
    F = Fig(k)
    d = DONNEES["ex3467"]
    A, B, P, Q = d["A"], d["B"], d["P"], d["Q"]
    _seg(F, A, B)
    F.seg(lerp(Q, P, -0.1), lerp(Q, P, 1.1), "rep")
    for X in (P, Q):
        pointilles(F, X, A, OR)
        pointilles(F, X, B, OR)
    F.pt(A, "A", 205, d=0.2)
    F.pt(B, "B", 25, d=0.2)
    F.pt(P, "P", 115, coul=VE, d=0.25)
    F.pt(Q, "Q", 295, coul=VE, d=0.25)
    legende(F, (B[0] * k / 2, Q[1] * k - 0.95), r"$PA = PB = 6$ cm et $QA = QB = 6$ cm", VE)
    TRX["3467_q3"] = tuple(round(dist(X, Y), 9) for X in (P, Q) for Y in (A, B))
    return F.code()


def tr3467_q5_corrige():
    k = 0.55
    F = Fig(k)
    d = DONNEES["ex3467"]
    A, B = d["A"], d["B"]
    P, Q = _inter(A, 6, B, 6, True), _inter(A, 6, B, 6, False)
    P2, Q2 = _inter(A, 5, B, 5, True), _inter(A, 5, B, 5, False)
    _seg(F, A, B)
    F.seg(lerp(Q, P, -0.1), lerp(Q, P, 1.1), "rep")
    for X, c in ((P, VE), (Q, VE), (P2, OR), (Q2, OR)):
        F.compas_vers(A, X, 7, "%s,line width=.7pt" % c)
        F.compas_vers(B, X, 7, "%s,line width=.7pt" % c)
        F.pt(X, None, coul=c)
    F.pt(A, "A", 205, d=0.2)
    F.pt(B, "B", 25, d=0.2)
    legende(F, (B[0] * k / 2, Q[1] * k - 0.6), r"rayon $6$ cm (vert) ou $5$ cm (orange) : la même droite", VE)
    m = lerp(A, B, 0.5)
    TRX["3467_q5"] = all(abs(dist(X, A) - dist(X, B)) < 1e-9 for X in (P, Q, P2, Q2)) and \
        all(abs((X[0] - m[0]) * (B[0] - A[0]) + (X[1] - m[1]) * (B[1] - A[1])) < 1e-9 for X in (P, Q, P2, Q2))
    return F.code()


def tr3470_q3_corrige():
    k = 0.6
    F = Fig(k)
    A, B = A70, B70
    Fp, G = PTS70["F"], PTS70["G"]
    _seg(F, A, B)
    droite_mediatrice(F, A, B, 1.2, 5.3, "repTir")
    pointilles(F, Fp, A, VE)
    pointilles(F, Fp, B, VE)
    pointilles(F, G, A, _R)
    pointilles(F, G, B, _R)
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    F.pt(Fp, "F", 300, coul=VE, d=0.2)
    F.pt(G, "G", 120, coul=_R, d=0.2)
    legende(F, (4.0 * k, -5.3 * k - 0.3), vert(r"$FA = FB = 6$") + r" \textcolor{otRed!85!black}{; $GA = 6 \neq 6{,}5 = GB$}")
    TRX["3470_q3"] = (round(dist(Fp, A), 9), round(dist(Fp, B), 9), round(dist(G, A), 9), round(dist(G, B), 9))
    return F.code()


def tr3470_q4_corrige():
    k = 0.75
    F = Fig(k)
    A, B = A70, B70
    C, D = PTS70["C"], PTS70["D"]
    _seg(F, A, B)
    droite_mediatrice(F, A, B, 4.0, 1.0)
    coder_mediatrice(F, A, B)
    pointilles(F, C, A, VE)
    pointilles(F, C, B, VE)
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    F.pt(C, "C", 40, coul=VE, d=0.2)
    F.pt(D, "D", 225, d=0.25)
    F.texte((4.1, 1.5), r"$3$", "west", "lab", "otInk")
    F.lcote(C, A, vert(r"$CA = 5$ cm"), B, t=0.5)
    F.lcote(C, B, vert(r"$CB = 5$ cm"), A, t=0.5)
    TRX["3470_q4"] = (round(dist(C, A), 9), round(dist(C, B), 9))
    return F.code()


def tr3468_q3_corrige():
    k = 0.6
    F = Fig(k)
    B, C, A = DONNEES["ex3468"]["B"], DONNEES["ex3468"]["C"], DONNEES["ex3468"]["A"]
    A2 = (A[0], -A[1])
    _seg(F, B, C)
    droite_mediatrice(F, B, C, 5.3, 5.3, "repTir")
    F.poly([B, C, A], "rep")
    F.poly([B, C, A2], OR + ",line width=1pt,dash pattern=on 4pt off 2pt")
    F.pt(B, "B", 180, d=0.17)
    F.pt(C, "C", 0, d=0.17)
    F.pt(A, "A", 30, coul=VE, d=0.2)
    F.pt(A2, "A'", 330, coul=OR, d=0.2)
    legende(F, (3.5 * k, -5.3 * k - 0.35), r"deux positions, de part et d'autre de $[BC]$", VE)
    TRX["3468_q3"] = (round(dist(A, B), 9), round(dist(A2, B), 9), round(dist(A2, C), 9))
    return F.code()


def tr3468_q4_corrige():
    k = 0.7
    F = Fig(k)
    B, C, A = DONNEES["ex3468"]["B"], DONNEES["ex3468"]["C"], DONNEES["ex3468"]["A"]
    H = lerp(B, C, 0.5)
    F.fill([B, C, A])
    F.poly([B, C, A])
    F.seg(A, H, "rep")
    F.droit(H, C, A, 0.2, VE)
    F.tick(B, H, 1)
    F.tick(H, C, 1)
    F.pt(B, "B", 200, d=0.17)
    F.pt(C, "C", 340, d=0.17)
    F.pt(A, "A", 90, d=0.17)
    F.pt(H, "H", 270, coul=VE, d=0.2)
    legende(F, (3.5 * k, -0.75), r"$AH \approx 4{,}9$ cm", VE)
    TRX["3468_q4"] = round(dist(A, H), 1)
    return F.code()


def tr3473_q5_corrige():
    k = 0.6
    F = Fig(k)
    d = DONNEES["ex3473"]
    A, B, K, M = d["A"], d["B"], d["K"], d["M"]
    F.seg((-2.5, 4.0), (7.5, 4.0), "otMuted,line width=2.2pt")
    F.texte((7.5, 4.15), "route", "south east", "txt", "otMuted")
    u = (-(B[1] - A[1]), B[0] - A[0])
    n = _m.hypot(*u)
    u = (u[0] / n, u[1] / n)
    F.seg((M[0] - 2.2 * u[0], M[1] - 2.2 * u[1]), (M[0] + 4.6 * u[0], M[1] + 4.6 * u[1]), "rep")
    _seg(F, A, B)
    F.pt(A, "A", 225, d=0.2)
    F.pt(B, "B", 0, d=0.2)
    F.pt(K, "K", 40, coul=VE, d=0.25)
    legende(F, (2.5 * k, -1.3 * k - 0.2), vert("médiatrice et route se coupent en un seul point"))
    TRX["3473_q5"] = abs(u[1]) > 1e-9
    return F.code()


def tr3473_q6_corrige():
    k = 0.6
    F = Fig(k)
    d = DONNEES["ex3473"]
    A, B, K, M = d["A"], d["B"], d["K"], d["M"]
    F.seg((-2.5, 4.0), (7.5, 4.0), "otMuted,line width=2.2pt")
    F.texte((7.5, 4.15), "route", "south east", "txt", "otMuted")
    _seg(F, A, B)
    F.seg(M, (M[0], 4.0), _R + ",line width=.9pt,dash pattern=on 3pt off 2pt")
    F.tick(A, M, 1)
    F.tick(M, B, 1)
    F.pt(A, "A", 225, d=0.2)
    F.pt(B, "B", 0, d=0.2)
    F.pt(M, "M", 300, coul=_R, d=0.22)
    F.texte((M[0] + 0.12, 2.5), r"$3$ cm", "west", "lab", _R)
    legende(F, (2.5 * k, -1.3 * k - 0.2), r"\textcolor{otRed!85!black}{le milieu $M$ est à $3$ cm de la route : pas au bord}")
    TRX["3473_q6"] = 4.0 - M[1]
    return F.code()


def _cas3476(r, k=0.55):
    F = Fig(k)
    A, B = (0.0, 0.0), (8.0, 0.0)
    _seg(F, A, B)
    F.seg((4.0, -3.6), (4.0, 3.6), "repTir")
    F.cercle(A, r, "rayon")
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    h2 = r * r - 16
    pts = []
    if h2 > 1e-12:
        pts = [(4.0, _m.sqrt(h2)), (4.0, -_m.sqrt(h2))]
    elif abs(h2) < 1e-12:
        pts = [(4.0, 0.0)]
    for p in pts:
        F.pt(p, None, coul=VE)
    return F, pts


def tr3476_q4_corrige():
    F, pts = _cas3476(4)
    F.texte((4.15, 0.15), r"$M$", "south west", "lab", VE)
    legende(F, (4 * 0.55, -4.25 * 0.55), vert(r"rayon $4$ cm : un seul point, le milieu"))
    TRX["3476_q4"] = len(pts)
    return F.code()


def tr3476_q5_corrige():
    F, pts = _cas3476(3)
    legende(F, (4 * 0.55, -3.7 * 0.55), r"\textcolor{otRed!85!black}{rayon $3$ cm : le cercle n'atteint pas la médiatrice}")
    TRX["3476_q5"] = len(pts)
    return F.code()


def tr3479_q3_corrige():
    k = 0.5
    d = DONNEES["ex3479"]
    A, B, C, D, I = d["A"], d["B"], d["C"], d["D"], d["I"]
    F = Fig(k)
    F.poly([A, C, B, D])
    _seg(F, A, B)
    F.seg(lerp(C, D, -0.06), lerp(C, D, 1.06), "rep")
    F.tick(A, I, 1, VE)
    F.tick(I, B, 1, VE)
    F.droit(I, B, D, 0.2, VE)
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    F.pt(C, "C", 330, d=0.2)
    F.pt(D, "D", 30, d=0.2)
    F.pt(I, "I", 225, coul=VE, d=0.25)
    legende(F, (3 * k, C[1] * k - 0.55), vert(r"$(CD) \perp (AB)$, par le milieu $I$"))
    TRX["3479_q3"] = (abs(C[0] - I[0]) < 1e-12 and abs(D[0] - I[0]) < 1e-12, I == lerp(A, B, 0.5))
    return F.code()


def tr3479_q5_corrige():
    k = 0.5
    d = DONNEES["ex3479"]
    A, B, C, D = d["A"], d["B"], d["C"], d["D"]
    F = Fig(k)
    F.fill([A, C, B, D], "otSky")
    F.poly([A, C, B, D], "rep")
    F.seg(C, D, "repTir")
    F.lcote(A, C, cm(4), B, coul=OR, t=0.5)
    F.lcote(C, B, cm(4), A, coul=OR, t=0.5)
    F.lcote(A, D, cm(7), B, coul=VE, t=0.45)
    F.lcote(D, B, cm(7), A, coul=VE, t=0.45)
    F.pt(A, "A", 180, d=0.17)
    F.pt(B, "B", 0, d=0.17)
    F.pt(C, "C", 270, d=0.2)
    F.pt(D, "D", 90, d=0.2)
    F.texte((3.1, 1.5), r"$\approx 9$ cm", "west", "lab", VE)
    legende(F, (3 * k, C[1] * k - 0.55), r"$4 + 4 + 7 + 7 = 22$ cm", VE)
    TRX["3479_q5"] = (round(dist(C, D), 1), round(2 * dist(A, C) + 2 * dist(A, D), 9))
    return F.code()


def tr3475_q4_corrige():
    k = 0.55
    d = DONNEES["ex3475"]
    A, B, C, D, O = d["A"], d["B"], d["C"], d["D"], d["O"]
    F = Fig(k)
    F.fill([A, B, C, D], "otGreen!10")
    F.poly([A, B, C, D])
    for X in (A, B, C, D):
        pointilles(F, O, X, VE)
    for P_, n, a in ((A, "A", 225), (B, "B", 315), (C, "C", 45), (D, "D", 135)):
        F.pt(P_, n, a, d=0.17)
    F.pt(O, "O", 90, coul=VE, d=0.25)
    legende(F, (3 * k, -0.45), r"$OA = OB = OC = OD \approx 4{,}2$ cm : $42$ m", VE)
    TRX["3475_q4"] = tuple(round(dist(O, X), 9) for X in (A, B, C, D))
    return F.code()


def tr3475_q5_corrige():
    k = 0.55
    d = DONNEES["ex3475"]
    A, B, C, D, S = d["A"], d["B"], d["C"], d["D"], d["S"]
    F = Fig(k)
    F.fill([A, B, C, D], "otGreen!10")
    F.poly([A, B, C, D])
    F.seg((3.0, -0.6), (3.0, 6.6), "repTir")
    F.arc(A, 5, 0, 90, "rayon")
    pointilles(F, S, A, OR)
    pointilles(F, S, B, OR)
    F.seg(S, (3.0, 0.0), VE + ",line width=1pt")
    for P_, n, a in ((A, "A", 225), (B, "B", 315), (C, "C", 45), (D, "D", 135)):
        F.pt(P_, n, a, d=0.17)
    F.pt(S, "S", 45, coul=VE, d=0.22)
    F.texte((3.1, 2.0), r"$4$ cm", "west", "lab", VE)
    legende(F, (3 * k, -0.45), r"$SA = SB = 5$ cm ($50$ m) ; $40$ m du côté $[AB]$", VE)
    TRX["3475_q5"] = (round(dist(S, A), 9), round(dist(S, B), 9), S[1])
    return F.code()


for _nom, _fn in (("tr3461_q1_corrige", tr3461_q1_corrige), ("tr3461_q2_corrige", tr3461_q2_corrige),
                  ("tr3461_q5_corrige", tr3461_q5_corrige), ("tr3462_q1_corrige", tr3462_q1_corrige),
                  ("tr3462_q4_corrige", tr3462_q4_corrige), ("tr3462_q5_corrige", tr3462_q5_corrige),
                  ("tr3464_q3_corrige", tr3464_q3_corrige), ("tr3464_q4_corrige", tr3464_q4_corrige),
                  ("tr3467_q3_corrige", tr3467_q3_corrige), ("tr3467_q5_corrige", tr3467_q5_corrige),
                  ("tr3470_q3_corrige", tr3470_q3_corrige), ("tr3470_q4_corrige", tr3470_q4_corrige),
                  ("tr3468_q3_corrige", tr3468_q3_corrige), ("tr3468_q4_corrige", tr3468_q4_corrige),
                  ("tr3473_q5_corrige", tr3473_q5_corrige), ("tr3473_q6_corrige", tr3473_q6_corrige),
                  ("tr3476_q4_corrige", tr3476_q4_corrige), ("tr3476_q5_corrige", tr3476_q5_corrige),
                  ("tr3479_q3_corrige", tr3479_q3_corrige), ("tr3479_q5_corrige", tr3479_q5_corrige),
                  ("tr3475_q4_corrige", tr3475_q4_corrige), ("tr3475_q5_corrige", tr3475_q5_corrige)):
    FIGURES[_nom] = _fn()
