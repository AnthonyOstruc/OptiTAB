# -*- coding: utf-8 -*-
r"""Figures du quiz « Construire et comprendre les triangles » (5e, notion 274).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend l'outil du cours (figures/figures.py : classe Fig, arcs d'angles, codages, arcs de compas, comparaison des
longueurs). Toutes les figures sont construites en vraie grandeur à partir des données (triangles calculés par leurs
angles ou leurs côtés) ; DONNEES garde les coordonnées réelles des points et les angles annoncés, que verif_quiz.py
recalcule (angles, longueurs, milieux, perpendiculaires, centre du cercle circonscrit, aires).
Énoncés et contexte sans vert et sans réponse ; données en orange ou en bleu marine ; réponses en vert foncé ;
erreurs en orange ; aucun texte posé sur un trait ; largeur ≤ 730 px.
Épreuve : le terrain de la kermesse, triangle PQR avec QR = 36 m, PQ = 25 m, PR = 29 m (hauteur PH = 20 m).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig274_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
Fig, pol, direc, dist, lerp = _c.Fig, _c.pol, _c.direc, _c.dist, _c.lerp
tri_ccc, tri_aca, pied, centre_circ, centre, inegalite = _c.tri_ccc, _c.tri_aca, _c.pied, _c.centre_circ, _c.centre, _c.inegalite
deg, vert = _c.deg, _c.vert
OR, VE, NA, RG = _c.OR, _c.VE, _c.NA, _c.RG
FIGURES = {}
DONNEES = {}
VALEURS = {}


def fin(nom, F, **donnees):
    FIGURES[nom] = F.code()
    DONNEES[nom] = donnees
    return FIGURES[nom]


def note(F, x, y, txt, coul=VE):
    F.texte((x, y), txt, "north west", "txt", coul, reel=False)


def notes(F, x, y, *lignes, pas=0.46):
    for k, (txt, coul) in enumerate(lignes):
        note(F, x, y - pas * k, txt, coul)


def sommets(F, pts, coul=NA, d=0.15):
    """Points nommés, chaque nom à l'extérieur du triangle (direction depuis le centre de gravité)."""
    g = centre(*pts.values())
    for n_, p_ in pts.items():
        F.pt(p_, n_, direc(g, p_), coul=coul, d=d)


def arc(F, angs, o, p, q, val, txt=None, coul=OR, r=0.42, n=1, plein=True, lr=None):
    """Arc de l'angle (o ; p, q) ; la mesure annoncée val est enregistrée et recalculée par verif_quiz.py."""
    F.angle(o, p, q, r, txt, n, coul, lr, plein)
    angs.append((o, p, q, val))


# ================================================================ quiz 1
# a1 : trois longueurs (corrigé : la plus grande comparée à la somme des deux autres)
A1 = [(8, 5, 6), (10, 3, 6), (9, 4, 5), (9, 3, 4)]
VALEURS["a1"] = A1
F = inegalite([(8, 5, 6, r"$5 + 6 = 11 > 8$", "triangle possible", "ok"),
               (10, 3, 6, r"$3 + 6 = 9 < 10$", "aucun triangle", "non"),
               (9, 4, 5, r"$4 + 5 = 9$", "triangle aplati", "plat"),
               (9, 3, 4, r"$3 + 4 = 7 < 9$", "aucun triangle", "non")], 0.3, haut_ligne=7.4, noms=(None, None))
fin("a1_corrige", F, triplets=A1)

# a2 : somme des angles, triangle RST
A2 = (64, 49)
VALEURS["a2"] = A2


def a2(corr):
    F = Fig(1.0)
    T, R, S = tri_aca((0.0, 0.0), 4.4, A2[0], A2[1])
    angs = []
    F.fill([R, S, T], "otSky!60")
    F.poly([R, S, T])
    arc(F, angs, R, S, T, A2[0], deg(A2[0]))
    arc(F, angs, S, R, T, A2[1], deg(A2[1]))
    if corr:
        arc(F, angs, T, R, S, 180 - sum(A2), vert(deg(180 - sum(A2))), VE)
        notes(F, -0.2, -0.55, (r"$180^{\circ} - (64^{\circ} + 49^{\circ}) = 180^{\circ} - 113^{\circ} = 67^{\circ}$", VE))
    else:
        F.angle(T, R, S, 0.42, "?", 1, OR, None, True)
    sommets(F, {"R": R, "S": S, "T": T})
    return fin("a2_" + ("corrige" if corr else "enonce"), F, points={"R": R, "S": S, "T": T}, angles=angs)


a2(False)
a2(True)

# a3 : triangle KLM isocèle en K, angle au sommet 48°
A3 = 48
VALEURS["a3"] = A3


def a3(corr):
    F = Fig(1.0)
    b_ = (180 - A3) / 2
    K, L, M = tri_aca((0.0, 0.0), 3.2, b_, b_)
    angs = []
    F.fill([K, L, M], "otSky!60")
    F.poly([K, L, M])
    F.tick(K, L)
    F.tick(K, M)
    arc(F, angs, K, L, M, A3, deg(A3), r=0.5)
    if corr:
        arc(F, angs, L, M, K, b_, vert(deg(round(b_))), VE)
        arc(F, angs, M, K, L, b_, vert(deg(round(b_))), VE)
        notes(F, -0.3, -0.55, (r"isocèle en $K$ : $\widehat{L} = \widehat{M}$", VE),
              (r"$(180^{\circ} - 48^{\circ}) \div 2 = 132^{\circ} \div 2 = 66^{\circ}$", VE))
    else:
        F.angle(L, M, K, 0.42, "?", 1, OR, None, True)
    sommets(F, {"K": K, "L": L, "M": M})
    return fin("a3_" + ("corrige" if corr else "enonce"), F, points={"K": K, "L": L, "M": M}, angles=angs)


a3(False)
a3(True)

# a4 : angle compris (UVW) et angle à calculer (XYZ)
A4 = {"UV": 6, "UW": 4, "U": 43, "XY": 5, "X": 61, "Z": 77}
VALEURS["a4"] = A4
F = Fig(0.46)
angs = []
U, V_ = (0.0, 0.0), (6.0, 0.0)
W = pol(U, 4.0, A4["U"])
F.fill([U, V_, W], "otSky!60")
F.poly([U, V_, W])
arc(F, angs, U, V_, W, A4["U"], vert(deg(A4["U"])), VE, r=0.5)
F.lcote(U, V_, "$6$ cm", W)
F.lcote(U, W, "$4$ cm", V_)
sommets(F, {"U": U, "V": V_, "W": W})
Z, X, Y = tri_aca((8.6, 0.0), 5.0, A4["X"], 180 - A4["X"] - A4["Z"])
F.fill([X, Y, Z], "otSky!60")
F.poly([X, Y, Z])
arc(F, angs, X, Y, Z, A4["X"], deg(A4["X"]))
arc(F, angs, Z, X, Y, A4["Z"], deg(A4["Z"]))
arc(F, angs, Y, Z, X, 180 - A4["X"] - A4["Z"], vert(deg(180 - A4["X"] - A4["Z"])), VE)
F.lcote(X, Y, "$5$ cm", Z)
sommets(F, {"X": X, "Y": Y, "Z": Z})
notes(F, -0.2, -0.75, (r"$\widehat{U}$ est entre $[UV]$ et $[UW]$ : il est compris", VE),
      (r"$180^{\circ} - (61^{\circ} + 77^{\circ}) = 42^{\circ}$", VE),
      (r"$95^{\circ} + 88^{\circ} = 183^{\circ} > 180^{\circ}$ : impossible", OR))
fin("a4_corrige", F, points={"U": U, "V": V_, "W": W, "X": X, "Y": Y, "Z": Z}, angles=angs)

# a5 : quatre triangles particuliers
A5 = {"P": 116, "G": 27, "H": 91}
VALEURS["a5"] = A5
F = Fig(1.0)
angs = []
pts5 = {}
Y0 = 2.5
# isocèle en P, 116° (en haut à gauche)
P, Q, S5 = tri_aca((0.0, Y0), 3.4, 32, 32)
F.fill([P, Q, S5], "otSky!60")
F.poly([P, Q, S5])
F.tick(P, Q)
F.tick(P, S5)
arc(F, angs, P, Q, S5, A5["P"], deg(A5["P"]), r=0.3)
arc(F, angs, Q, S5, P, 32, vert(deg(32)), VE, r=0.6, lr=1.05)
arc(F, angs, S5, P, Q, 32, None, VE, r=0.6)
# équilatéral (en haut à droite)
E1, E2 = (4.3, Y0), (6.1, Y0)
E3 = pol(E1, 1.8, 60)
F.fill([E1, E2, E3], "otSky!60")
F.poly([E1, E2, E3])
for p_, q_ in ((E1, E2), (E2, E3), (E3, E1)):
    F.tick(p_, q_)
arc(F, angs, E1, E2, E3, 60, vert(deg(60)), VE, r=0.38)
arc(F, angs, E2, E3, E1, 60, None, VE, r=0.38)
arc(F, angs, E3, E1, E2, 60, None, VE, r=0.38)
# triangle GHI (en bas à gauche)
H, G, I_ = tri_aca((0.0, 0.0), 3.4, A5["G"], 180 - A5["G"] - A5["H"])
F.fill([G, H, I_], "otSky!60")
F.poly([G, H, I_])
arc(F, angs, G, I_, H, A5["G"], deg(A5["G"]), r=0.62, lr=1.1)
arc(F, angs, H, G, I_, A5["H"], deg(A5["H"]), r=0.3)
arc(F, angs, I_, H, G, 62, vert(deg(62)), VE, r=0.42)
# rectangle isocèle (en bas à droite)
R1, R2, R3 = (4.3, 0.0), (6.1, 0.0), (4.3, 1.8)
F.fill([R1, R2, R3], "otSky!60")
F.poly([R1, R2, R3])
F.droit(R1, R2, R3)
F.tick(R1, R2)
F.tick(R1, R3)
arc(F, angs, R2, R3, R1, 45, vert(deg(45)), VE, r=0.5)
arc(F, angs, R3, R1, R2, 45, None, VE, r=0.5)
for n_, p_, a_ in (("P", P, 90), ("Q", Q, 200), ("S", S5, 340), ("G", G, 200), ("H", H, 90), ("I", I_, 340)):
    F.pt(p_, n_, a_)
    pts5[n_] = p_
notes(F, -0.2, -0.45, (r"équilatéral : $180^{\circ} \div 3 = 60^{\circ}$", VE),
      (r"rectangle isocèle : $90^{\circ} \div 2 = 45^{\circ}$", VE),
      (r"isocèle en $P$ : $(180^{\circ} - 116^{\circ}) \div 2 = 32^{\circ}$", VE),
      (r"$\widehat{I} = 180^{\circ} - (27^{\circ} + 91^{\circ}) = 62^{\circ}$", VE))
fin("a5_corrige", F, points=pts5, angles=angs)

# ================================================================ quiz 2
# b1 : point de la médiatrice de [GH]
B1 = (5.2, 4.6)                         # GH, OG (cm)
VALEURS["b1"] = B1


def b1(corr):
    F = Fig(0.6)
    G, H = (0.0, 0.0), (B1[0], 0.0)
    I_ = lerp(G, H, 0.5)
    O = (I_[0], (B1[1] ** 2 - (B1[0] / 2) ** 2) ** 0.5)
    F.seg((I_[0], -1.0), (I_[0], O[1] + 1.3))
    F.texte((I_[0], O[1] + 1.3), r"$(d)$", "south", coul="otInk")
    F.seg(G, H, "geoTrait,line width=1.1pt")
    F.droit(I_, H, O)
    F.tick(G, I_, 2)
    F.tick(I_, H, 2)
    F.seg(O, G, "geoTrait,otOrange!90!black,line width=1pt")
    F.lcote(O, G, r"\textcolor{otOrange!90!black}{$4{,}6$ cm}", H)
    if corr:
        F.seg(O, H, "rep")
        F.lcote(O, H, vert(r"$4{,}6$ cm"), G)
        notes(F, -0.4, -1.25, (r"$O$ est sur la médiatrice : $OG = OH$", VE))
    else:
        F.seg(O, H, "pointille")
        F.lcote(O, H, r"\textcolor{otOrange!90!black}{?}", G)
    F.pt(G, "G", 180)
    F.pt(H, "H", 0)
    F.pt(O, "O", 25)
    return fin("b1_" + ("corrige" if corr else "enonce"), F, points={"G": G, "H": H, "O": O, "I": I_})


b1(False)
b1(True)

# b2 : [KP] est une médiane, pas une hauteur
K2, L2, M2 = (0.7, 3.0), (0.0, 0.0), (5.2, 0.0)
VALEURS["b2"] = (K2, L2, M2)


def b2(corr):
    F = Fig(0.75)
    P_ = lerp(L2, M2, 0.5)
    F.fill([K2, L2, M2], "otSky!60")
    F.poly([K2, L2, M2])
    F.tick(L2, P_)
    F.tick(P_, M2)
    pts = {"K": K2, "L": L2, "M": M2, "P": P_}
    if corr:
        H_ = pied(K2, L2, M2)
        F.seg(K2, P_, "geoTrait,otOrange!90!black,line width=1.1pt")
        F.seg(K2, H_, "rep")
        F.droit(H_, M2, K2, coul=VE)
        F.pt(H_, "H", 270, coul=VE, tc=VE)
        pts["H"] = H_
        notes(F, -0.2, -0.75, (r"$[KP]$ : médiane, car $P$ est le milieu de $[LM]$", OR),
              (r"$[KH]$ : hauteur, perpendiculaire à $(LM)$", VE))
    else:
        F.seg(K2, P_)
    sommets(F, {"K": K2, "L": L2, "M": M2})
    F.pt(P_, "P", 270)
    return fin("b2_" + ("corrige" if corr else "enonce"), F, points=pts)


b2(False)
b2(True)

# b3 : aire du triangle EFG (base 8 cm, hauteur 4 cm, EG = 5 cm)
F3, G3, E3, H3 = (0.0, 0.0), (8.0, 0.0), (5.0, 4.0), (5.0, 0.0)
VALEURS["b3"] = (F3, G3, E3, H3)


def b3(corr):
    F = Fig(0.6)
    F.fill([E3, F3, G3], "otSky!60")
    F.poly([E3, F3, G3])
    F.seg(E3, H3, "rep" if corr else "pointille")
    F.droit(H3, G3, E3, coul=VE if corr else NA)
    F.lcote(F3, G3, vert("$8$ cm") if corr else "$8$ cm", E3, d=0.2, t=0.3)
    F.lcote(E3, G3, r"\textcolor{otOrange!90!black}{$5$ cm}" if corr else "$5$ cm", F3)
    F.texte((E3[0] - 0.12 / 0.6, 1.6), vert("$4$ cm") if corr else "$4$ cm", "east")
    if corr:
        F.seg(F3, G3, "rep")
        notes(F, -0.3, -0.85, (r"$\mathcal{A} = 8 \times 4 \div 2 = 16$ cm$^2$", VE),
              (r"$[EG]$ n'est pas une hauteur", OR))
    sommets(F, {"E": E3, "F": F3, "G": G3})
    F.pt(H3, "H", 270)
    return fin("b3_" + ("corrige" if corr else "enonce"), F, points={"E": E3, "F": F3, "G": G3, "H": H3})


b3(False)
b3(True)

# b4 : cercle circonscrit à RST
R4, S4, T4 = (0.0, 0.0), (5.0, 0.0), (1.8, 3.4)
VALEURS["b4"] = (R4, S4, T4)


def b4(corr):
    F = Fig(0.7)
    pts = {"R": R4, "S": S4, "T": T4}
    if corr:
        O = centre_circ(R4, S4, T4)
        I_, J_ = lerp(R4, S4, 0.5), lerp(S4, T4, 0.5)
        F.cercle(O, dist(O, R4), "rep")
        for M_, p_, q_ in ((I_, R4, S4), (J_, S4, T4)):
            u = (q_[0] - p_[0], q_[1] - p_[1])
            n_ = (-u[1] / dist(p_, q_), u[0] / dist(p_, q_))
            F.seg((M_[0] - 1.3 * n_[0], M_[1] - 1.3 * n_[1]), (O[0] + 1.6 * n_[0], O[1] + 1.6 * n_[1]), "constr")
            F.droit(M_, q_, O, coul=VE)
            F.tick(p_, M_, 2, VE)
            F.tick(M_, q_, 2, VE)
        F.pt(O, "O", 160, coul=VE, tc=VE, d=0.2)
        F.pt(I_, "I", 240, coul=VE, tc=VE)
        F.pt(J_, "J", 0, coul=VE, tc=VE, d=0.18)
        pts.update({"O": O, "I": I_, "J": J_})
    F.poly([R4, S4, T4])
    sommets(F, {"R": R4, "S": S4, "T": T4})
    if corr:
        notes(F, -0.2, -1.5, (r"$O$ : point commun aux médiatrices", VE),
              (r"$OR = OS = OT$", VE))
    return fin("b4_" + ("corrige" if corr else "enonce"), F, points=pts)


b4(False)
b4(True)

# b5 : médiane [GM] du triangle GHK d'aire 26 cm²
H5, K5, G5 = (0.0, 0.0), (10.4, 0.0), (3.0, 5.0)
VALEURS["b5"] = (H5, K5, G5)


def b5(corr):
    F = Fig(0.5)
    M_ = lerp(H5, K5, 0.5)
    pts = {"G": G5, "H": H5, "K": K5, "M": M_}
    if corr:
        N_ = pied(G5, H5, K5)
        F.fill([G5, H5, M_], "otSky!70")
        F.fill([G5, M_, K5], "otOrange!14")
        F.seg(G5, N_, "repTir")
        F.droit(N_, M_, G5, coul=VE)
        F.pt(N_, "N", 270, coul=VE, tc=VE)
        pts["N"] = N_
        F.texte((M_[0] / 2, -1.3), vert(r"$GHM$ : $13$ cm$^2$"), "north")
        F.texte(((M_[0] + K5[0]) / 2, -1.3), vert(r"$GMK$ : $13$ cm$^2$"), "north")
        notes(F, -0.3, -1.3, (r"même base et même hauteur $[GN]$", VE),
              (r"$26 \div 2 = 13$ cm$^2$ chacun", VE))
    else:
        F.fill([G5, H5, K5], "otSky!60")
    F.poly([G5, H5, K5])
    F.seg(G5, M_)
    F.tick(H5, M_, 2)
    F.tick(M_, K5, 2)
    sommets(F, {"G": G5, "H": H5, "K": K5})
    F.pt(M_, "M", 270)
    return fin("b5_" + ("corrige" if corr else "enonce"), F, points=pts)


b5(False)
b5(True)

# ================================================================ épreuve : le terrain de la kermesse
Q, R, P = (0.0, 0.0), (36.0, 0.0), (15.0, 20.0)
VALEURS["terrain"] = (P, Q, R)
KP = 0.15
H = pied(P, Q, R)
M = lerp(Q, R, 0.5)
O = centre_circ(P, Q, R)
K = pied(R, P, Q)


def terrain(cotes=True, fond=True):
    F = Fig(KP)
    if fond:
        F.fill([P, Q, R], "otSky!60")
    F.poly([P, Q, R])
    if cotes:
        F.lcote(Q, R, "$36$ m", P)
        F.lcote(P, Q, "$25$ m", R)
        F.lcote(P, R, "$29$ m", Q)
    sommets(F, {"P": P, "Q": Q, "R": R})
    return F


F = terrain()
notes(F, -0.2, -0.65, (r"le terrain de la kermesse (plan à l'échelle)", "otMuted"))
fin("x_contexte", F, points={"P": P, "Q": Q, "R": R})

# x1 : le plus grand côté et la somme des deux autres (barres à l'échelle)
F = Fig(0.1)
y1, y2 = 1.0, 0.0
F.add(r"\fill[otNavy!25] (0,%s) rectangle (3.6,%s);" % (_c.f(y1), _c.f(y1 + 0.32)))
F.add(r"\draw[otNavy,line width=.6pt] (0,%s) rectangle (3.6,%s);" % (_c.f(y1), _c.f(y1 + 0.32)))
F.add(r"\fill[otGreen!30] (0,0) rectangle (2.5,0.32);")
F.add(r"\fill[otGreen!15] (2.5,0) rectangle (5.4,0.32);")
F.add(r"\draw[otGreenDark,line width=.6pt] (0,0) rectangle (5.4,0.32) (2.5,0) -- (2.5,0.32);")
F.texte((0, y1 + 0.45), r"$QR = 36$ m (le plus grand côté)", "south west", reel=False)
F.texte((0, -0.12), vert(r"$PQ + PR = 25 + 29 = 54$ m"), "north west", reel=False)
notes(F, -0.0, -0.75, (r"$36 < 54$ : le triangle existe", VE))
fin("x1_corrige", F, barres={"QR": 36, "PQ": 25, "PR": 29})

# x2 : le fanion isocèle en S, angle au sommet 42°
X2 = 42
VALEURS["x2"] = X2


def x2(corr):
    F = Fig(1.0)
    b_ = (180 - X2) / 2
    T_, U_ = (0.0, 0.0), (2.6, 0.0)
    S_ = pol(T_, 1.3 / _c.math.cos(_c.math.radians(b_)), -b_)
    angs = []
    F.seg((-1.2, 0.0), (3.8, 0.0), "geoTrait,otMuted")
    F.fill([S_, T_, U_], "otOrange!14" if not corr else "otSky!60")
    F.poly([S_, T_, U_])
    F.tick(S_, T_)
    F.tick(S_, U_)
    arc(F, angs, S_, T_, U_, X2, deg(X2), r=0.6, lr=1.05)
    if corr:
        arc(F, angs, T_, U_, S_, b_, vert(deg(round(b_))), VE, r=0.42)
        arc(F, angs, U_, S_, T_, b_, vert(deg(round(b_))), VE, r=0.42)
        notes(F, -1.2, -3.9, (r"$(180^{\circ} - 42^{\circ}) \div 2 = 138^{\circ} \div 2 = 69^{\circ}$", VE))
    F.pt(T_, "T", 135)
    F.pt(U_, "U", 45)
    F.pt(S_, "S", 270)
    return fin("x2_" + ("corrige" if corr else "enonce"), F, points={"S": S_, "T": T_, "U": U_}, angles=angs)


x2(False)
x2(True)

# x3 : construire le plan au compas (1 cm pour 5 m)
ECH = 5
VALEURS["echelle"] = ECH
F = Fig(0.8)
q3, r3, p3 = tri_ccc(36 / ECH, 25 / ECH, 29 / ECH)
F.seg(q3, r3, "geoTrait,line width=1.1pt")
F.compas_vers(q3, p3, 9)
F.compas_vers(r3, p3, 9)
F.seg(q3, p3)
F.seg(r3, p3)
F.pt(q3, "Q", 200)
F.pt(r3, "R", 340)
F.pt(p3, "P", 90, coul=VE, tc=VE)
F.lcote(q3, r3, r"$7{,}2$ cm", p3)
notes(F, -0.2, -0.65, (r"$[QR]$ : $36 \div 5 = 7{,}2$ cm", "otInk"),
      (r"arc de centre $Q$, de rayon $25 \div 5 = 5$ cm", VE),
      (r"arc de centre $R$, de rayon $29 \div 5 = 5{,}8$ cm", VE))
fin("x3_corrige", F, points={"P": p3, "Q": q3, "R": r3})

# x4 : le point d'eau O, à égale distance des trois coins
F = Fig(KP)
F.cercle(O, dist(O, P), "rep")
for (a_, b_) in ((Q, R), (P, Q)):
    m_ = lerp(a_, b_, 0.5)
    L_ = dist(a_, b_)
    n_ = (-(b_[1] - a_[1]) / L_, (b_[0] - a_[0]) / L_)
    s_ = 1 if (O[0] - m_[0]) * n_[0] + (O[1] - m_[1]) * n_[1] >= 0 else -1
    n_ = (s_ * n_[0], s_ * n_[1])
    F.seg((m_[0] - 5 * n_[0], m_[1] - 5 * n_[1]), (O[0] + 9 * n_[0], O[1] + 9 * n_[1]), "constr")
    F.droit(m_, b_, O, coul=VE)
    F.tick(a_, m_, 2, VE)
    F.tick(m_, b_, 2, VE)
F.poly([P, Q, R])
sommets(F, {"P": P, "Q": Q, "R": R})
F.pt(O, "O", 23, coul=VE, tc=VE, d=0.2)
notes(F, -0.5, -2.75, (r"$O$ : point commun aux médiatrices", VE), (r"$OP = OQ = OR$", VE))
fin("x4_corrige", F, points={"P": P, "Q": Q, "R": R, "O": O})

# x5 : la médiane [PM] n'est pas la hauteur [PH]
F = terrain(cotes=False)
F.seg(P, M, "geoTrait,otOrange!90!black,line width=1.1pt")
F.seg(P, H, "rep")
F.droit(H, R, P, coul=VE)
F.tick(Q, M, 2)
F.tick(M, R, 2)
F.pt(H, "H", 270, coul=VE, tc=VE)
F.pt(M, "M", 270, coul=OR, tc=OR)
notes(F, -0.2, -0.65, (r"pied de la hauteur : $QH = 15$ m", VE),
      (r"milieu de $[QR]$ : $QM = 36 \div 2 = 18$ m", OR),
      (r"$[PM]$ n'est pas perpendiculaire à $(QR)$", OR))
fin("x5_corrige", F, points={"P": P, "Q": Q, "R": R, "H": H, "M": M})

# x6 : la hauteur issue de R
F = terrain(cotes=False)
F.seg(P, H, "pointille")
F.droit(H, R, P)
F.seg(R, K, "rep")
F.droit(K, P, R, coul=VE)
F.pt(H, "H", 270)
F.pt(K, "K", 130, coul=VE, tc=VE)
notes(F, -0.2, -0.65, (r"$\mathcal{A} = 36 \times 20 \div 2 = 360$ m$^2$", VE),
      (r"base $[PQ]$ : $25 \times RK \div 2 = 360$", VE),
      (r"$RK = 720 \div 25 = 28{,}8$ m", VE))
fin("x6_corrige", F, points={"P": P, "Q": Q, "R": R, "H": H, "K": K})

# x7 : la médiane partage le terrain en deux parcelles de même aire
F = Fig(KP)
F.fill([P, Q, M], "otSky!70")
F.fill([P, M, R], "otOrange!14")
F.poly([P, Q, R])
F.seg(P, M)
F.seg(P, H, "repTir")
F.droit(H, R, P, coul=VE)
F.tick(Q, M, 2)
F.tick(M, R, 2)
sommets(F, {"P": P, "Q": Q, "R": R})
F.pt(M, "M", 290)
F.pt(H, "H", 250, coul=VE, tc=VE)
notes(F, -0.2, -0.65, (r"même base ($QM = MR$), même hauteur $PH$", VE),
      (r"$18 \times 20 \div 2 = 180$ m$^2$ chacune", VE),
      (r"$PQH$ : $150$ m$^2$ ; $PHR$ : $210$ m$^2$", OR))
fin("x7_corrige", F, points={"P": P, "Q": Q, "R": R, "H": H, "M": M})

# x8 : quatre stands de même aire
F = Fig(KP)
pieds = [(9.0 * i, 0.0) for i in range(5)]
for i in range(4):
    F.fill([P, pieds[i], pieds[i + 1]], "otSky!70" if i % 2 == 0 else "otGreen!14")
F.poly([P, Q, R])
for p_ in pieds[1:4]:
    F.seg(P, p_)
    F.pt(p_)
for i in range(4):
    F.tick(pieds[i], pieds[i + 1], 1)
F.seg(P, H, "repTir")
F.droit(H, R, P, coul=VE)
sommets(F, {"P": P, "Q": Q, "R": R})
notes(F, -0.2, -0.65, (r"$36 \div 4 = 9$ m de base pour chaque stand", VE),
      (r"même hauteur $PH = 20$ m : $9 \times 20 \div 2 = 90$ m$^2$", VE))
fin("x8_corrige", F, points={"P": P, "Q": Q, "R": R, "H": H}, pieds=pieds)
