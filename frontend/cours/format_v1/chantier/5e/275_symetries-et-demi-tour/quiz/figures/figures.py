# -*- coding: utf-8 -*-
r"""Figures du quiz « Symétries et demi-tour » (5e, notion 275).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend l'outil du cours (figures/figures.py : classe Fig sur quadrillage ou papier blanc, symétries, codages,
angles droits, arcs). Toutes les images sont calculées par les transformations elles-mêmes (sym_h, sym_v,
sym_diag, sym_droite, demi_tour) ; DONNEES garde les coordonnées que verif_quiz.py recalcule.
Énoncés et contexte sans vert et sans réponse ; données en bleu marine ou en orange ; réponses en vert foncé ;
erreurs en orange ; aucun texte posé sur un trait ; largeur ≤ 730 px.
Épreuve : le logo de Malik sur un quadrillage (1 carreau = 1 cm) : triangle EFG rectangle en E (EF = 3, EG = 4,
FG = 5), axe vertical (d) d'équation x = 7, centre O(7 ; 6) sur (d).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig275_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
Fig, P, f = _c.Fig, _c.P, _c.f
sym_v, sym_h, sym_diag, sym_droite, pied, demi_tour = _c.sym_v, _c.sym_h, _c.sym_diag, _c.sym_droite, _c.pied, _c.demi_tour
milieu, dist, pol, direction = _c.milieu, _c.dist, _c.pol, _c.direction
angle_droit, codage, etiq_cote, arc_angle = _c.angle_droit, _c.codage, _c.etiq_cote, _c.arc_angle
V, N = _c.V, _c.N
OR = "otOrange!90!black"
TIRET_OR = OR + ",line width=.9pt,dash pattern=on 3pt off 2pt"
FIGURES = {}
DONNEES = {}


def suf(corr):
    return "corrige" if corr else "enonce"


def fin(nom, F, **donnees):
    FIGURES[nom] = F.code()
    DONNEES[nom] = donnees
    return FIGURES[nom]


def note(F, x, y, txt, coul=V):
    F.texte((x, y), txt, "north west", coul, "txt")


def notes(F, x, y, *lignes):
    pas = .46 / F.U
    for k, (txt, coul) in enumerate(lignes):
        note(F, x, y - pas * k, txt, coul)


def axe_v(F, x, y0, y1, nom="d", coul=N, style="axe"):
    F.seg((x, y0 - .35), (x, y1 + .35), style)
    F.texte((x, y1 + .55), r"$(%s)$" % nom, "south", coul)


def axe_h(F, y, x0, x1, nom="d", coul=N, style="axe"):
    F.seg((x0 - .35, y), (x1 + .35, y), style)
    F.texte((x1 + .55, y), r"$(%s)$" % nom, "west", coul)


def arc_c(F, c, r, a_mil, ouv=10, coul=N):
    F.brut(r"\draw[%s,line width=.7pt] %s ++(%s:%s) arc (%s:%s:%s);" % (
        coul, P(c), f(a_mil - ouv), f(r), f(a_mil - ouv), f(a_mil + ouv), f(r)))


def centre_marque(F, c, coul=V):
    F.brut(r"\draw[%s,fill=white,line width=1.2pt] %s circle (3.4pt);" % (coul, P(c)), haut=True)
    F.brut(r"\fill[%s] %s circle (1.6pt);" % (coul, P(c)), haut=True)


def poly_noms(F, pts, noms, style="depart", coul=N, angs=None):
    F.poly(pts, style)
    for i, p in enumerate(pts):
        F.point(p, noms[i], coul, ang=None if angs is None else angs[i])


# ================================================================ quiz 1
# a1 : le pliage de Zoé, axe horizontal (d) : y = 3 ; U à 3 carreaux au-dessus
A1 = {"y": 3, "U": (3, 6)}
A1["U'"] = sym_h(A1["U"], A1["y"])


def a1(corr):
    F = Fig(.55)
    F.grille(0, 0, 8, 7)
    axe_h(F, A1["y"], 0, 8)
    U, U2 = A1["U"], A1["U'"]
    H = (U[0], A1["y"])
    if corr:
        F.seg(U, U2, "constr")
        angle_droit(F, H, U, (H[0] + 1, H[1]))
        codage(F, U, H, 2)
        codage(F, H, U2, 2)
        F.texte((U[0] + .6, 4.5), "3", "west", V, "num")
        F.texte((U[0] + .6, 1.5), "3", "west", V, "num")
        F.point(U2, "U'", V, ang=270)
    F.point(U, "U", ang=90)
    return fin("a1_" + suf(corr), F, axe_y=A1["y"], points={"U": U, "U'": U2} if corr else {"U": U})


# a2 : le chemin d'Ilan (demi-tour sur quadrillage)
A2 = {"E": (1, 1), "O": (5, 3)}
A2["E'"] = demi_tour(A2["E"], A2["O"])
A2["retour"] = demi_tour(A2["O"], A2["O"])  # inutilisé : le chemin inversé ramène en E (voir verif)


def a2(corr):
    F = Fig(.55)
    F.grille(0, 0, 10, 6)
    E, O, E2 = A2["E"], A2["O"], A2["E'"]
    c1 = (O[0], E[1])
    F.fleche(E, c1, "pas")
    F.fleche(c1, O, "pas")
    F.texte(((E[0] + c1[0]) / 2, E[1] - .15), "4", "north", N, "num")
    F.texte((c1[0] + .15, (c1[1] + O[1]) / 2), "2", "west", N, "num")
    if corr:
        c2 = (E2[0], O[1])
        F.fleche(O, c2, "pasv")
        F.fleche(c2, E2, "pasv")
        F.texte(((O[0] + c2[0]) / 2, O[1] - .15), "4", "north", V, "num")
        F.texte((c2[0] + .15, (c2[1] + E2[1]) / 2), "2", "west", V, "num")
        r1 = (E[0], O[1])
        F.seg(O, r1, TIRET_OR + ",-{Stealth[length=2.2mm]}")
        F.seg(r1, (E[0], E[1] + .2), TIRET_OR + ",-{Stealth[length=2.2mm]}")
        F.point(E2, "E'", V, ang=90)
        notes(F, 0, -.4, (r"chemin d'Ilan, à l'envers : retour en $E$", OR),
              (r"même chemin, même sens : $E'$", V))
    F.point(E, "E", ang=225)
    F.point(O, "O", ang=45 if not corr else 60)
    return fin("a2_" + suf(corr), F, points={"E": E, "O": O, "E'": E2} if corr else {"E": E, "O": O})


# a3 : la grande roue (rayon 12,5 m ; 1 unité = 5 m)
A3 = {"r": 2.5, "echelle": 5, "aJ": 205}


def a3(corr):
    F = Fig(.55)
    O = (0.0, 0.0)
    r = A3["r"]
    J = pol(O, r, A3["aJ"])
    J2 = demi_tour(J, O)
    sol = -r - .8
    F.seg(O, (-1.5, sol), "departv")
    F.seg(O, (1.5, sol), "departv")
    F.seg((-2.4, sol), (2.4, sol), "otInk!60,line width=.8pt", memo=False)
    F.brut(r"\draw[departv] %s circle (%s);" % (P(O), f(r)))
    F.seg(O, J, OR + ",line width=1.3pt")
    etiq_cote(F, O, J, r"$12{,}5$ m", .3, OR, cote_gauche=False, t=.62)
    pts = {"O": O, "J": J}
    if corr:
        F.seg(O, J2, V + ",line width=1.3pt")
        etiq_cote(F, O, J2, r"$12{,}5$ m", .3, V, cote_gauche=True, t=.62)
        rr = r + .45
        F.brut(r"\draw[otGreenDark,line width=.8pt,dash pattern=on 3pt off 2pt,-{Stealth[length=2.4mm]}] %s ++(%s:%s) arc (%s:%s:%s);" % (
            P(O), f(A3["aJ"]), f(rr), f(A3["aJ"]), f(A3["aJ"] - 180 + 5), f(rr)))
        F.texte((0, rr + .15), "demi-tour", "south", V, "txt")
        F.point(J2, "J'", V, ang=25)
        notes(F, -2.6, sol - .35, (r"$JJ' = 2 \times 12{,}5 = 25$ m", V))
        pts["J'"] = J2
    F.point(J, "J", ang=205)
    F.point(O, "O", ang=90)
    return fin("a3_" + suf(corr), F, points=pts, r=r)


# a4 : le symétrique de G au compas (Lina)
A4 = {"d1": (0.0, 3.4), "d2": (7.0, .6), "G": (4.4, 3.6)}
A4["M"] = (1.2, 3.4 - .4 * 1.2)
A4["N"] = (6.2, 3.4 - .4 * 6.2)
A4["G'"] = sym_droite(A4["G"], A4["d1"], A4["d2"])
A4["H"] = pied(A4["G"], A4["d1"], A4["d2"])


def a4(corr):
    F = Fig(.7)
    d1, d2, G, M, N_, G2, H = (A4[k] for k in ("d1", "d2", "G", "M", "N", "G'", "H"))
    F.seg(d1, d2, "axe")
    F.texte((d2[0] + .15, d2[1]), r"$(d)$", "west", N)
    for c in (M, N_):
        arc_c(F, c, dist(c, G2), direction(c, G2), 8, N)
        arc_c(F, c, dist(c, G), direction(c, G), 6, N)
    if corr:
        F.seg(G, G2, "constr")
        angle_droit(F, H, G, d2)
        codage(F, G, H, 2)
        codage(F, H, G2, 2)
        for c, n in ((M, 1), (N_, 3)):
            F.seg(c, G, "constr,dash pattern=on 1.5pt off 2pt")
            F.seg(c, G2, "constr,dash pattern=on 1.5pt off 2pt")
            codage(F, c, G, n)
            codage(F, c, G2, n)
        notes(F, -.2, -.75, (r"$(d)$ est la médiatrice de $[GG']$", V),
              (r"$MG' = MG$ et $NG' = NG$ (rayons des arcs)", V))
    F.point(G, "G", ang=90)
    F.point(G2, "G'", N, ang=270)
    F.point(M, "M", ang=240)
    F.point(N_, "N", ang=250)
    return fin("a4_" + suf(corr), F, points={k: A4[k] for k in ("d1", "d2", "G", "M", "N", "G'", "H")})


# a5 : quatre transformations du point M (axes (d), (h), (Δ) et centre O)
A5 = {"M": (1, 6), "x_d": 4, "y_h": 4, "O": (4, 4)}
A5["M1"] = sym_v(A5["M"], A5["x_d"])
A5["M2"] = sym_h(A5["M"], A5["y_h"])
A5["M3"] = demi_tour(A5["M"], A5["O"])
A5["M4"] = sym_diag(A5["M"])


def a5(corr):
    F = Fig(.55)
    F.grille(0, 0, 8, 7)
    F.seg((-.3, -.3), (7.3, 7.3), "axe")
    F.texte((7.4, 7.4), r"$(\Delta)$", "south west", N)
    axe_v(F, A5["x_d"], 0, 7)
    axe_h(F, A5["y_h"], 0, 8, "h")
    M, O = A5["M"], A5["O"]
    pts = {"M": M, "O": O}
    if corr:
        for k, ang in (("M1", 0), ("M2", 225), ("M3", 0), ("M4", 270)):
            F.seg(M, A5[k], "constr")
            F.point(A5[k], k[0] + "_" + k[1], V, ang=ang)
            pts[k] = A5[k]
        angle_droit(F, milieu(M, A5["M4"]), A5["M4"], (7, 7), .25)
        codage(F, M, O, 1)
        codage(F, O, A5["M3"], 1)
        notes(F, 0, -.45, (r"$M_1$ : symétrique par rapport à $(d)$", V), (r"$M_2$ : symétrique par rapport à $(h)$", V),
              (r"$M_3$ : demi-tour de centre $O$", V), (r"$M_4$ : symétrique par rapport à $(\Delta)$", V))
    F.point(M, "M", ang=135)
    F.point(O, "O", ang=135 if not corr else 298)
    return fin("a5_" + suf(corr), F, points=pts)


# ================================================================ quiz 2
# b1 : l'angle conservé par le demi-tour (38°)
B1 = {"H": (0.0, 0.0), "I": (3.6, 0.0), "O": (4.4, 1.6), "angle": 38}
B1["G"] = pol(B1["H"], 2.6, B1["angle"])
for _k in "GHI":
    B1[_k + "'"] = demi_tour(B1[_k], B1["O"])


def b1(corr):
    F = Fig(.6)
    G, H, I_, O = B1["G"], B1["H"], B1["I"], B1["O"]
    G2, H2, I2 = B1["G'"], B1["H'"], B1["I'"]
    poly_noms(F, [G, H, I_], "GHI", angs=[110, 225, 300])
    arc_angle(F, H, I_, G, .6, OR, r"$38^{\circ}$", .95)
    if corr:
        F.seg(G, G2, "constr")
        codage(F, G, O, 1)
        codage(F, O, G2, 1)
        poly_noms(F, [G2, H2, I2], ["G'", "H'", "I'"], "image", V, angs=[290, 45, 120])
        arc_angle(F, H2, I2, G2, .6, V, r"$38^{\circ}$", .95)
    else:
        poly_noms(F, [G2, H2, I2], ["G'", "H'", "I'"], "departv", N, angs=[290, 45, 120])
        arc_angle(F, H2, I2, G2, .6, OR, r"?", .9)
    F.point(O, "O", ang=270 if corr else 90)
    return fin("b1_" + suf(corr), F, points={k: B1[k] for k in ("G", "H", "I", "O", "G'", "H'", "I'")})


# b2 : le losange KLMN (Sacha)
B2 = {"K": (-2.4, 0.0), "L": (0.0, -1.4), "M": (2.4, 0.0), "N": (0.0, 1.4)}


def b2(corr):
    F = Fig(.7)
    K, L, M, N_ = (B2[k] for k in "KLMN")
    pts = [K, L, M, N_]
    F.poly(pts, "depart")
    if corr:
        F.seg((K[0] - .6, 0), (M[0] + .6, 0), "axev")
        F.seg((0, L[1] - .55), (0, N_[1] + .55), "axev")
        angle_droit(F, (0, 0), M, N_, .25)
        centre_marque(F, (0, 0))
        F.texte((.25, .3), r"$O$", "south west", V)
        notes(F, -2.9, -2.2, (r"deux axes : les diagonales $(KM)$ et $(LN)$", V),
              (r"centre : $O$, point commun aux diagonales", V))
    for i in range(4):
        codage(F, pts[i], pts[(i + 1) % 4], 1, N)
    for k, ang in (("K", 180), ("L", 270), ("M", 0), ("N", 90)):
        F.point(B2[k], k, ang=ang)
    return fin("b2_" + suf(corr), F, points=dict(B2))


# b3 : le rectangle EFGH 5,4 cm × 2,6 cm et son image par le demi-tour de centre O
B3 = {"E": (0.0, 0.0), "F": (5.4, 0.0), "G": (5.4, 2.6), "H": (0.0, 2.6), "O": (2.7, -.8)}
for _k in "EFGH":
    B3[_k + "'"] = demi_tour(B3[_k], B3["O"])


def b3(corr):
    F = Fig(.5)
    E, F_, G, H, O = (B3[k] for k in "EFGHO")
    F.poly([E, F_, G, H], "depart")
    angle_droit(F, H, G, E, .45, N)
    etiq_cote(F, G, H, r"$5{,}4$ cm", .3, OR, cote_gauche=False)
    etiq_cote(F, H, E, r"$2{,}6$ cm", .3, OR, cote_gauche=False)
    pts = {k: B3[k] for k in "EFGHO"}
    if corr:
        E2, F2, G2, H2 = (B3[k + "'"] for k in "EFGH")
        F.poly([E2, F2, G2, H2], "image")
        angle_droit(F, H2, G2, E2, .45, V)
        F.seg(E, E2, "constr")
        codage(F, E, O, 1)
        codage(F, O, E2, 1)
        etiq_cote(F, H2, G2, r"$5{,}4$ cm", .3, V, cote_gauche=True)
        etiq_cote(F, E2, H2, r"$2{,}6$ cm", .3, V, cote_gauche=True)
        for k, ang in (("E'", 45), ("F'", 135), ("G'", 225), ("H'", 315)):
            F.point(B3[k], k, V, ang=ang)
            pts[k] = B3[k]
        notes(F, -.6, -5.1, (r"mêmes longueur et largeur que $EFGH$", V),
              (r"$2 \times (5{,}4 + 2{,}6) = 2 \times 8 = 16$ cm", V))
    for k, ang in (("E", 225), ("F", 315), ("G", 45), ("H", 135)):
        F.point(B3[k], k, ang=ang)
    F.point(O, "O", ang=90 if corr else 0)
    return fin("b3_" + suf(corr), F, points=pts)


# b4 : retrouver le centre d'un demi-tour (P'Q'R' orange)
B4 = {"P": (0.0, 0.0), "Q": (3.0, .4), "R": (.8, 2.2), "O": (3.6, 1.8)}
for _k in "PQR":
    B4[_k + "'"] = demi_tour(B4[_k], B4["O"])


def b4(corr):
    F = Fig(.7)
    P_, Q, R, O = (B4[k] for k in "PQRO")
    P2, Q2, R2 = (B4[k + "'"] for k in "PQR")
    pts = {k: B4[k] for k in ("P", "Q", "R", "P'", "Q'", "R'")}
    if corr:
        for (a, b), n in (((P_, P2), 1), ((Q, Q2), 2), ((R, R2), 3)):
            F.seg(a, b, "constr")
            codage(F, a, O, n)
            codage(F, O, b, n)
        F.point(O, r"I", V, ang=119)
        pts["O"] = O
        notes(F, -.2, -.8, (r"$[PP']$, $[QQ']$, $[RR']$ : même milieu, $I = J$", V),
              (r"demi-tour de centre $I$", V))
    poly_noms(F, [P_, Q, R], "PQR", angs=[225, 300, 110])
    poly_noms(F, [P2, Q2, R2], ["P'", "Q'", "R'"], "repere", OR, angs=[45, 110, 300])
    return fin("b4_" + suf(corr), F, points=pts)


# b5 : un motif avec un centre mais sans axe (rectangle + deux triangles)
B5 = {"O": (4, 3), "x_d": 4, "y_h": 3,
      "rectangle": [(1, 2), (7, 2), (7, 4), (1, 4)],
      "haut": [(1, 4), (3, 4), (1, 6)]}
B5["bas"] = [demi_tour(p, B5["O"]) for p in B5["haut"]]


def b5(corr):
    F = Fig(.55)
    F.grille(0, 0, 8, 6)
    F.poly(B5["rectangle"], "depart")
    F.poly(B5["haut"], "depart")
    F.poly(B5["bas"], "depart")
    axe_v(F, B5["x_d"], 0, 6)
    axe_h(F, B5["y_h"], 0, 8, "h")
    O = B5["O"]
    if corr:
        F.seg(B5["haut"][2], B5["bas"][2], "constr")
        codage(F, B5["haut"][2], O, 1)
        codage(F, O, B5["bas"][2], 1)
        F.poly([sym_v(p, B5["x_d"]) for p in B5["haut"]], TIRET_OR)
        centre_marque(F, O)
        notes(F, 0, -.45, (r"$O$ : centre de symétrie du motif", V),
              (r"pliage selon $(d)$ : triangle orange absent", OR))
    else:
        F.point(O, None)
    F.texte((O[0] + .2, O[1] + .2), r"$O$", "south west", V if corr else N)
    return fin("b5_" + suf(corr), F, **{k: B5[k] for k in ("O", "x_d", "y_h", "rectangle", "haut", "bas")})


# ================================================================ épreuve : le logo de Malik
X = {"E": (2, 8), "F": (5, 8), "G": (2, 12), "x_d": 7, "O": (7, 6)}
for _k in "EFG":
    X[_k + "1"] = sym_v(X[_k], X["x_d"])
    X[_k + "2"] = demi_tour(X[_k], X["O"])
    X[_k + "3"] = demi_tour(X[_k + "1"], X["O"])
NOMS = {"E": 225, "F": 315, "G": 135}


def base(F, legende=True, motif=True):
    F.grille(0, 0, 14, 12)
    axe_v(F, X["x_d"], 0, 12)
    if motif:
        poly_noms(F, [X["E"], X["F"], X["G"]], "EFG", angs=[225, 300, 135])
    if legende:
        F.texte((0, -.35), r"$1$ carreau $= 1$ cm", "north west", "otMuted", "txt")


def tri(F, k, style, coul, angs):
    poly_noms(F, [X["E" + k], X["F" + k], X["G" + k]], ["E_" + k, "F_" + k, "G_" + k], style, coul, angs)


def x_contexte():
    F = Fig(.42)
    base(F)
    F.point(X["O"], "O", ang=135)
    return fin("x_contexte", F, points={k: X[k] for k in ("E", "F", "G", "O")})


def x1():
    F = Fig(.42)
    base(F, legende=False)
    G, G1 = X["G"], X["G1"]
    F.seg(G, G1, "constr")
    angle_droit(F, (X["x_d"], G[1]), G1, (X["x_d"], 11), .4)
    F.texte(((G[0] + X["x_d"]) / 2, G[1] + .2), "5", "south", V, "num")
    F.texte(((G1[0] + X["x_d"]) / 2, G[1] + .2), "5", "south", V, "num")
    tri(F, "1", "image", V, [315, 225, 45])
    F.point(X["O"], "O", ang=135)
    notes(F, 0, -.35, (r"$5$ carreaux de chaque côté de $(d)$", V),
          (r"$GG_1 = 5 + 5 = 10$ carreaux", V))
    return fin("x1_corrige", F, points={k: X[k] for k in ("E", "F", "G", "O", "E1", "F1", "G1")})


def x2():
    F = Fig(.42)
    base(F, legende=False)
    E, O, E2 = X["E"], X["O"], X["E2"]
    c1 = (E[0], O[1])
    c2 = (E2[0], O[1])
    F.fleche(E, c1, "pas")
    F.fleche(c1, O, "pas")
    F.texte((E[0] + .2, (E[1] + c1[1]) / 2), "2", "west", N, "num")
    F.texte(((c1[0] + O[0]) / 2, O[1] - .2), "5", "north", N, "num")
    F.fleche(O, c2, "pasv")
    F.fleche(c2, E2, "pasv")
    F.texte(((O[0] + c2[0]) / 2, O[1] - .2), "5", "north", V, "num")
    F.texte((c2[0] + .2, (c2[1] + E2[1]) / 2), "2", "west", V, "num")
    tri(F, "2", "image", V, [0, 135, 45])
    F.point(O, "O", ang=60)
    notes(F, 0, -.35, (r"de $E$ à $O$ : $5$ à droite, $2$ vers le bas", V),
          (r"$E_2$ : $10$ à droite de $E$, $4$ plus bas", V))
    return fin("x2_corrige", F, points={k: X[k] for k in ("E", "F", "G", "O", "E2", "F2", "G2")})


def x3():
    F = Fig(.42)
    base(F, legende=False)
    G, O, G2 = X["G"], X["O"], X["G2"]
    xa = 13.3
    pointille = "otGreenDark,line width=.5pt,dash pattern=on 1pt off 1.5pt"
    F.seg((G[0] + .25, G[1]), (xa, G[1]), pointille, memo=False)
    F.seg((O[0] + .25, O[1]), (xa, O[1]), pointille, memo=False)
    F.seg((G2[0] + .25, G2[1]), (xa, G2[1]), pointille, memo=False)
    fl = "otGreenDark,line width=.8pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}"
    F.seg((xa, G[1]), (xa, O[1]), fl)
    F.seg((xa, O[1]), (xa, G2[1]), fl)
    F.texte((xa + .2, 9), "6", "west", V, "num")
    F.texte((xa + .2, 3), "6", "west", V, "num")
    tri(F, "2", "image", V, [60, 135, 45])
    F.point(O, "O", ang=20)
    notes(F, 0, -.35, (r"de $G$ à $O$ : $6$ vers le bas, puis encore $6$", V),
          (r"$6 + 6 = 12$ carreaux", V))
    return fin("x3_corrige", F, points={k: X[k] for k in ("E", "F", "G", "O", "E2", "F2", "G2")})


def x4():
    F = Fig(.42)
    base(F, legende=False)
    tri(F, "2", "image", V, [45, 135, 45])
    E2, F2, G2 = X["E2"], X["F2"], X["G2"]
    angle_droit(F, E2, F2, G2, .45)
    angle_droit(F, X["E"], X["F"], X["G"], .45, N)
    etiq_cote(F, F2, E2, r"$3$ cm", .3, V, cote_gauche=True)
    etiq_cote(F, E2, G2, r"$4$ cm", .3, V, cote_gauche=True)
    F.point(X["O"], "O", ang=135)
    notes(F, 0, -.35, (r"mêmes longueurs que $EFG$", V),
          (r"$\mathcal{A} = 3 \times 4 \div 2 = 6$ cm$^2$", V))
    return fin("x4_corrige", F, points={k: X[k] for k in ("E", "F", "G", "O", "E2", "F2", "G2")})


def x5():
    F = Fig(.42)
    base(F, legende=False)
    tri(F, "2", "image", V, [45, 135, 45])
    E2, F2, G2 = X["E2"], X["F2"], X["G2"]
    etiq_cote(F, F2, E2, r"$3$ cm", .3, V, cote_gauche=True)
    etiq_cote(F, E2, G2, r"$4$ cm", .3, V, cote_gauche=True)
    etiq_cote(F, F2, G2, r"$5$ cm", .6, V, cote_gauche=False)
    F.point(X["O"], "O", ang=135)
    notes(F, 0, -.35, (r"mêmes longueurs que $EFG$", V), (r"$3 + 4 + 5 = 12$ cm", V))
    return fin("x5_corrige", F, points={k: X[k] for k in ("E", "F", "G", "O", "E2", "F2", "G2")})


def x6():
    F = Fig(.42)
    base(F, legende=False)
    tri(F, "1", "depart", N, [315, 225, 45])
    tri(F, "2", "depart", N, [45, 135, 45])
    tri(F, "3", "image", V, [135, 45, 135])
    F.seg(X["E1"], X["E3"], "constr")
    codage(F, X["E1"], X["O"], 1)
    codage(F, X["O"], X["E3"], 1)
    centre_marque(F, X["O"])
    F.texte((X["O"][0] + .25, X["O"][1] - .3), r"$O$", "north west", V)
    notes(F, 0, -.35, (r"$EFG$ et $E_2F_2G_2$ : déjà échangés", N),
          (r"il manque $E_3F_3G_3$, image de $E_1F_1G_1$", V))
    return fin("x6_corrige", F, points={k: X[k] for k in ("E", "F", "G", "O", "E1", "F1", "G1", "E2", "F2", "G2", "E3", "F3", "G3")})


def x7():
    F = Fig(.42)
    base(F, legende=False, motif=False)
    tri(F, "1", "depart", N, [0, 180, 45])
    tri(F, "2", "depart", N, [0, 180, 45])
    axe_h(F, X["O"][1], 0, 14, "h", V, "axev")
    pts = {k: X[k] for k in ("O", "E1", "F1", "G1", "E2", "F2", "G2")}
    for k, n in (("E", 1), ("F", 2)):
        a, b = X[k + "1"], X[k + "2"]
        F.seg(a, b, "constr")
        m = milieu(a, b)
        codage(F, a, m, n)
        codage(F, m, b, n)
        F.brut(r"\fill[%s] %s circle (2.4pt);" % (OR, P(m)), haut=True)
        pts["m" + k] = m
    F.point(X["O"], "O", ang=120)
    notes(F, 0, -.35, (r"milieux de $[E_1E_2]$ et $[F_1F_2]$ différents", OR),
          (r"$(h)$ : médiatrice de ces segments", V))
    return fin("x7_corrige", F, points=pts)


def x8():
    F = Fig(.42)
    base(F, legende=False)
    tri(F, "1", "image", V, [315, 225, 45])
    tri(F, "2", "image", V, [45, 135, 45])
    F.seg(X["F1"], X["G1"], OR + ",line width=2pt", memo=False)
    F.seg(X["F2"], X["G2"], V + ",line width=2pt", memo=False)
    F.seg(X["F"], X["G"], N + ",line width=2pt", memo=False)
    centre_marque(F, X["O"])
    F.texte((X["O"][0] + .25, X["O"][1] - .3), r"$O$", "north west", V)
    notes(F, 0, -.35, (r"$(F_2G_2) \parallel (FG)$ : même direction", V),
          (r"$(F_1G_1)$ non parallèle : retourné", OR),
          (r"tous les points de $(d)$ sont fixes", V))
    return fin("x8_corrige", F, points={k: X[k] for k in ("E", "F", "G", "O", "E1", "F1", "G1", "E2", "F2", "G2")})


for _corr in (False, True):
    a1(_corr)
    a2(_corr)
    a3(_corr)
    a4(_corr)
    a5(_corr)
    b1(_corr)
    b2(_corr)
    b3(_corr)
    b4(_corr)
    b5(_corr)
x_contexte()
x1()
x2()
x3()
x4()
x5()
x6()
x7()
x8()
