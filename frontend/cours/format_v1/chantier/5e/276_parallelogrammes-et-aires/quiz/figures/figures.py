# -*- coding: utf-8 -*-
r"""Figures du quiz « Parallélogrammes et aires » (5e, notion 276).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend l'outil du cours (figures/figures.py : classe Fig en vraie grandeur réduite d'un facteur k, codages,
angles, hauteurs, cotes). Toutes les figures sont calculées en vraie grandeur (cm, dm) ; DONNEES garde les
coordonnées réelles que verif_quiz.py recalcule (longueurs, angles, milieux, aires).
Énoncés et contexte sans vert et sans réponse ; données en bleu marine, angles en orange ; réponses en vert
foncé ; erreurs en orange ; aucun texte posé sur un trait ; largeur ≤ 730 px.
Épreuve : le cerf-volant d'Inès, losange PQRS de diagonales PR = 96 cm et QS = 40 cm, de centre O ;
côtés de 52 cm ; aire 1 920 cm² ; disque peint de rayon 6 cm.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig276_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
Fig, f, pol, direc, dist = _c.Fig, _c.f, _c.pol, _c.direc, _c.dist
lerp, add, quatrieme, angle_libre, deg, vert = _c.lerp, _c.add, _c.quatrieme, _c.angle_libre, _c.deg, _c.vert
OR, VE, NA, MU = _c.OR, _c.VE, _c.NA, _c.MU
FIGURES = {}
DONNEES = {}


def suf(corr):
    return "corrige" if corr else "enonce"


def fin(nom, F, **donnees):
    FIGURES[nom] = F.code()
    DONNEES[nom] = donnees
    return FIGURES[nom]


def notes(F, x, y, *lignes, pas=0.44):
    """Lignes de texte (coordonnées en cm, déjà réduites), ancrées en haut à gauche."""
    for i, (txt, coul) in enumerate(lignes):
        F.texte((x, y - pas * i), txt, "north west", "txt", coul, reel=False)


def ordre4(F, pts, noms, angs, coul=NA):
    for p, n, a in zip(pts, noms, angs):
        F.pt(p, n, a, coul=coul)


def para(A, B, ang, cote):
    """Parallélogramme ABCD : A, B, puis D = A + cote·(cos ang, sin ang), C = B + D − A."""
    D = pol(A, cote, ang)
    return A, B, add(B, (D[0] - A[0], D[1] - A[1])), D


# ================================================================ quiz 1
# a1 : JKLM, JK = 7,5 cm, KL = 4,2 cm (angle en J de 62°, non donné)
A1 = dict(zip("JKLM", para((0.0, 0.0), (7.5, 0.0), 62, 4.2)))


def a1(corr):
    J, K, L, M = (A1[k] for k in "JKLM")
    F = Fig(0.62)
    F.fill([J, K, L, M])
    F.poly([J, K, L, M])
    F.lcote(J, K, "7,5 cm", M, d=0.13)
    F.lcote(K, L, "4,2 cm", J, d=0.13)
    if corr:
        F.seg(M, L, "rep")
        F.seg(J, M, "rep")
        F.tick(J, K, 2)
        F.tick(M, L, 2, VE)
        F.tick(K, L, 1)
        F.tick(J, M, 1, VE)
        F.lcote(M, L, vert("7,5 cm"), J, d=0.13)
        F.lcote(J, M, vert("4,2 cm"), K, d=0.13)
        notes(F, 0, -0.68, (r"côtés opposés de même longueur", VE), (r"$LM = JK = 7{,}5$ cm", VE))
    else:
        F.lcote(M, L, "?", J, d=0.13)
    ordre4(F, [J, K, L, M], "JKLM", [225, 315, 45, 135])
    return fin("a1_" + suf(corr), F, points=dict(A1))


# a2 : QRST, angle Q = 72° ; R et T consécutifs (108°), S opposé (72°)
A2 = dict(zip("QRST", para((0.0, 0.0), (6.0, 0.0), 72, 3.6)))


def a2(corr):
    Q_, R, S, T = (A2[k] for k in "QRST")
    F = Fig(0.8)
    F.fill([Q_, R, S, T])
    F.poly([Q_, R, S, T])
    F.angle(Q_, R, T, 0.42, deg(72))
    if corr:
        F.angle(S, T, R, 0.42, vert(deg(72)), coul=VE)
        F.angle(R, S, Q_, 0.36, vert(deg(108)), coul=VE)
        F.angle(T, Q_, S, 0.36, vert(deg(108)), coul=VE)
        notes(F, 0, -0.45, (r"angles opposés égaux : $\widehat{S} = 72^\circ$", VE),
              (r"consécutifs : $72^\circ + 108^\circ = 180^\circ$", VE))
    else:
        F.angle(R, S, Q_, 0.36, "?")
    ordre4(F, [Q_, R, S, T], "QRST", [225, 315, 45, 135])
    return fin("a2_" + suf(corr), F, points=dict(A2))


# a3 : PQRS, PQ = 8 cm, diagonales PR = 11,4 cm et QS = 7,6 cm (angle P calculé : loi des diagonales)
_a, _PR, _QS = 8.0, 11.4, 7.6
_b = math.sqrt((_PR ** 2 + _QS ** 2) / 2 - _a ** 2)
_th = math.degrees(math.acos((_PR ** 2 - _a ** 2 - _b ** 2) / (2 * _a * _b)))
A3 = dict(zip("PQRS", para((0.0, 0.0), (_a, 0.0), _th, _b)))
A3["O"] = lerp(A3["P"], A3["R"], 0.5)


def a3(corr):
    P_, Q_, R, S, O = (A3[k] for k in "PQRSO")
    F = Fig(0.58)
    F.fill([P_, Q_, R, S])
    F.seg(P_, R, "diag")
    F.seg(Q_, S, "rep" if corr else "diag")
    F.poly([P_, Q_, R, S])
    y0 = -0.5
    if corr:
        F.tick(P_, O, 1)
        F.tick(O, R, 1)
        F.tick(Q_, O, 2, VE)
        F.tick(O, S, 2, VE)
        notes(F, 0, y0, (r"$O$ est le milieu de $[QS]$ : $OS = OQ = 3{,}8$ cm", VE),
              (r"$QS = 2 \times 3{,}8 = 7{,}6$ cm", VE))
    else:
        notes(F, 0, y0, (r"$PR = 11{,}4$ cm ; $OQ = 3{,}8$ cm ; $QS$ : ?", NA))
    ordre4(F, [P_, Q_, R, S], "PQRS", [225, 315, 45, 135])
    F.pt(O, "O", angle_libre([direc(O, p) for p in (P_, Q_, R, S)]), d=0.17)
    return fin("a3_" + suf(corr), F, points=dict(A3))


# a4 : quadrilatère GHIJ (croquis) ; corrigé : trapèze isocèle (deux côtés égaux, diagonales égales)
A4 = {"G": (0.0, 0.0), "H": (5.0, 0.0), "I": (6.3, 2.6), "J": (1.3, 2.6)}
A4T = {"g": (0.0, 0.0), "h": (6.0, 0.0), "i": (4.4, 2.5), "j": (1.6, 2.5)}


def a4(corr):
    F = Fig(0.85, seed=7)
    if not corr:
        G, H, I_, J = (A4[k] for k in "GHIJ")
        F.poly([G, H, I_, J], "main")
        F.seg(G, I_, "prolong")
        F.seg(H, J, "prolong")
        ordre4(F, [G, H, I_, J], "GHIJ", [225, 315, 45, 135])
        notes(F, 0, -0.45, (r"croquis : quelles informations suffisent ?", NA))
        return fin("a4_enonce", F, points=dict(A4))
    g, h, i_, j = (A4T[k] for k in "ghij")
    F.fill([g, h, i_, j], "otOrange!12")
    F.seg(g, i_, "diag")
    F.seg(h, j, "diag")
    F.poly([g, h, i_, j])
    F.tick(g, j, 1, OR)
    F.tick(h, i_, 1, OR)
    F.tick(g, i_, 2, OR, t=0.3)
    F.tick(h, j, 2, OR, t=0.3)
    notes(F, 0, -0.45, (r"deux côtés égaux, diagonales égales,", OR),
          (r"mais pas un parallélogramme (trapèze)", OR),
          (r"suffisent : parallèles deux à deux, même", VE),
          (r"milieu, ou parallèles et de même longueur", VE))
    return fin("a4_corrige", F, points=dict(A4T))


# a5 : TUVW, angle T = 64°, TU = 9 cm, UV = 5 cm
A5 = dict(zip("TUVW", para((0.0, 0.0), (9.0, 0.0), 64, 5.0)))


def a5(corr):
    T, U, V_, W = (A5[k] for k in "TUVW")
    F = Fig(0.55)
    F.fill([T, U, V_, W])
    F.poly([T, U, V_, W])
    F.angle(T, U, W, 0.42, deg(64))
    F.lcote(T, U, "9 cm", W, d=0.13)
    F.lcote(U, V_, "5 cm", T, d=0.13)
    if corr:
        F.angle(V_, W, U, 0.42, vert(deg(64)), coul=VE)
        F.angle(W, T, V_, 0.34, vert(deg(116)), coul=VE)
        F.angle(U, V_, T, 0.34, vert(deg(116)), coul=VE)
        F.lcote(W, V_, vert("9 cm"), T, d=0.13)
        F.lcote(T, W, vert("5 cm"), U, d=0.13)
        notes(F, 0, -0.68, (r"périmètre : $2 \times (9 + 5) = 28$ cm", VE))
    ordre4(F, [T, U, V_, W], "TUVW", [225, 315, 45, 135])
    return fin("a5_" + suf(corr), F, points=dict(A5))


# ================================================================ quiz 2
# b1 : plaque, base 8,5 cm, côté oblique 5 cm, hauteur 4 cm (décalage 3 cm : 3-4-5)
B1 = {"p": (0.0, 0.0), "q": (8.5, 0.0), "r": (11.5, 4.0), "s": (3.0, 4.0), "h": (3.0, 0.0)}


def b1(corr):
    p, q, r, s, h = (B1[k] for k in "pqrsh")
    F = Fig(0.52)
    F.fill([p, q, r, s])
    if corr:
        F.fill([p, h, s], "otOrange!22")
        F.fill([q, add(q, (3.0, 0.0)), r], "otGreen!22")
        F.poly([q, add(q, (3.0, 0.0)), r], "repTir", ferme=False)
    F.poly([p, q, r, s])
    F.seg(s, h, "hautV" if corr else "haut")
    F.droit(h, q, s, 0.17, VE if corr else NA)
    F.lcote(p, q, vert("8,5 cm") if corr else "8,5 cm", s, d=0.13, t=0.62)
    F.lcote(p, s, "5 cm", q, d=0.13)
    F.lcote(s, h, vert("4 cm") if corr else "4 cm", p, d=0.11)
    if corr:
        notes(F, 0, -0.68, (r"$\mathcal{A} = b \times h = 8{,}5 \times 4 = 34$ cm$^2$", VE),
              (r"le côté de $5$ cm n'est pas une hauteur", OR))
    return fin("b1_" + suf(corr), F, points=dict(B1))


# b2 : parallélogramme LMNP à diagonales perpendiculaires de 6,4 cm et 3,6 cm (losange penché de 12°)
_rot = 12
B2 = {"O": (0.0, 0.0)}
B2["L"] = pol(B2["O"], 3.2, 180 + _rot)
B2["N"] = pol(B2["O"], 3.2, _rot)
B2["M"] = pol(B2["O"], 1.8, 270 + _rot)
B2["P"] = pol(B2["O"], 1.8, 90 + _rot)


def b2(corr):
    L, M, N, P_, O = (B2[k] for k in "LMNPO")
    F = Fig(0.85)
    F.fill([L, M, N, P_])
    F.seg(L, N, "diag")
    F.seg(M, P_, "diag")
    F.poly([L, M, N, P_])
    F.droit(O, N, P_, 0.16, NA)
    yb = -1.85 * 0.85 - 0.4
    if corr:
        for i in range(4):
            a_, b_ = [L, M, N, P_][i], [L, M, N, P_][(i + 1) % 4]
            F.tick(a_, b_, 1, VE)
        notes(F, -2.75, yb, (r"diagonales perpendiculaires : losange", VE),
              (r"$6{,}4 \neq 3{,}6$ : pas un rectangle", OR))
    else:
        notes(F, -2.75, yb, (r"$LN = 6{,}4$ cm ; $MP = 3{,}6$ cm", NA))
    for n, p in (("L", L), ("M", M), ("N", N), ("P", P_)):
        F.pt(p, n, direc(O, p))
    F.pt(O, "O", angle_libre([direc(O, p) for p in (L, M, N, P_)] + [direc(O, N) + 45]), d=0.2)
    return fin("b2_" + suf(corr), F, points=dict(B2))


# b3 : pizza de 32 cm de diamètre
B3 = {"O": (0.0, 0.0), "r": 16.0}


def b3(corr):
    O, r = B3["O"], B3["r"]
    k = 0.12
    F = Fig(k)
    F.add(r"\fill[otOrange!18] %s circle (%s);" % (F.P(O), f(r * k)))
    F.cercle(O, r, "geoTrait")
    for a_, d_ in ((40, 8.0), (95, 9.5), (215, 9.0), (300, 10.0), (15, 5.5), (245, 6.0)):
        F.add(r"\fill[otOrange!55] %s circle (%s);" % (F.P(pol(O, d_, a_)), f(1.3 * k)))
    W_, E_ = pol(O, r, 180), pol(O, r, 0)
    F.cote(W_, E_, "32 cm", -(r * k) - 0.35)
    if corr:
        R_ = pol(O, r, 160)
        F.seg(O, R_, "rep")
        F.lcote(O, R_, vert("16 cm"), pol(O, r, 270), d=0.12, t=0.5)
        F.pt(O, "O", 300, d=0.16)
        notes(F, r * k + 0.35, 0.75, (r"rayon : $32 \div 2 = 16$ cm", VE),
              (r"$\mathcal{A} = \pi \times 16^2$", VE), (r"$\mathcal{A} \approx 804$ cm$^2$", VE),
              (r"et non $\pi \times 32^2$", OR))
    else:
        F.pt(O, "O", 300, d=0.16)
    return fin("b3_" + suf(corr), F, points=dict(B3))


# b4 : E, F, G donnés ; H par les diagonales (symétrique de F par rapport au milieu O de [EG])
B4 = {"E": (0.0, 0.0), "F": (5.5, 0.0), "G": (7.0, 3.0)}
B4["H"] = quatrieme(B4["E"], B4["F"], B4["G"])  # H = E + G − F
B4["O"] = lerp(B4["E"], B4["G"], 0.5)


def b4(corr):
    E_, F_, G, H, O = (B4[k] for k in "EFGHO")
    F = Fig(0.8)
    F.seg(E_, F_)
    F.seg(F_, G)
    if corr:
        F.seg(E_, G, "constr")
        F.seg(F_, H, "repTir")
        F.tick(E_, O, 1, VE)
        F.tick(O, G, 1, VE)
        F.tick(F_, O, 2, VE, t=0.4)
        F.tick(O, H, 2, VE, t=0.6)
        F.seg(G, H, "rep")
        F.seg(H, E_, "rep")
        F.pt(O, "O", angle_libre([direc(O, p) for p in (E_, F_, G, H)]), coul=VE, d=0.17)
        F.pt(H, "H", 135, coul=VE, d=0.16)
        notes(F, 0, -0.45, (r"$O$ milieu de $[EG]$, puis $OH = OF$", VE))
    for n, p, a_ in (("E", E_, 225), ("F", F_, 315), ("G", G, 45)):
        F.pt(p, n, a_)
    return fin("b4_" + suf(corr), F, points=dict(B4))


# b5 : vitrail, carré de 6 dm surmonté d'un demi-disque de diamètre 6 dm
B5 = {"c": 6.0, "r": 3.0}


def b5(corr):
    c, r = B5["c"], B5["r"]
    k = 0.36
    F = Fig(k)
    sq = [(0.0, 0.0), (c, 0.0), (c, c), (0.0, c)]
    Oc = (c / 2, c)
    F.fill(sq)
    F.add(r"\fill[otOrange!22] %s arc (0:180:%s) -- cycle;" % (F.P((c, c)), f(r * k)))
    F.poly(sq)
    F.add(r"\draw[geoTrait] %s arc (0:180:%s);" % (F.P((c, c)), f(r * k)))
    F.cote((0.0, 0.0), (c, 0.0), "6 dm", -0.35)
    if corr:
        R_ = pol(Oc, r, 60)
        F.seg(Oc, R_, "rep")
        F.pt(Oc, None, coul=VE)
        F.lcote(Oc, R_, vert("3 dm"), (c, c), d=0.1, t=0.5)
        notes(F, c * k + 0.4, c * k + 0.9, (r"carré : $6 \times 6 = 36$ dm$^2$", VE),
              (r"demi-disque :", VE), (r"$\pi \times 3^2 \div 2 \approx 14{,}1$ dm$^2$", VE),
              (r"total : $\approx 50{,}1$ dm$^2$", VE), (r"soit $\approx 0{,}50$ m$^2$", VE),
              (r"pas le disque entier", OR))
    else:
        notes(F, c * k + 0.4, c * k * 0.8, (r"carré : côté $6$ dm", NA), (r"demi-disque :", NA), (r"diamètre $6$ dm", NA))
    return fin("b5_" + suf(corr), F, sq=sq, O=Oc, r=r)


# ================================================================ épreuve : le cerf-volant d'Inès
X = {"P": (0.0, 0.0), "Q": (48.0, -20.0), "R": (96.0, 0.0), "S": (48.0, 20.0), "O": (48.0, 0.0), "r": 6.0}
KX = 0.06


def base(F, ticks=True, disque=False):
    P_, Q_, R, S, O = (X[k] for k in "PQRSO")
    F.fill([P_, Q_, R, S])
    if disque:
        F.add(r"\fill[otOrange!45] %s circle (%s);" % (F.P(O), f(X["r"] * KX)))
    F.seg(P_, R, "diag")
    F.seg(Q_, S, "diag")
    F.poly([P_, Q_, R, S])
    if ticks:
        F.tick(P_, O, 1, t=0.5)
        F.tick(O, R, 1, t=0.5)
        F.tick(Q_, O, 2, t=0.4)
        F.tick(O, S, 2, t=0.6)


def noms(F, O_ang=None, O_d=0.17):
    for n, p, a_ in (("P", X["P"], 180), ("Q", X["Q"], 270), ("R", X["R"], 0), ("S", X["S"], 90)):
        F.pt(p, n, a_)
    F.pt(X["O"], "O", O_ang if O_ang is not None else 225, d=O_d)


def x_contexte():
    F = Fig(KX)
    base(F)
    F.droit(X["O"], X["R"], X["S"], 0.16)
    noms(F)
    notes(F, 0, -1.84, (r"$PR = 96$ cm ; $QS = 40$ cm ; côtés : $52$ cm", NA))
    return fin("x_contexte", F, points=dict(X))


def x1():
    F = Fig(KX)
    base(F)
    F.seg(X["P"], X["O"], "rep")
    F.lcote(X["P"], X["O"], vert("48 cm"), X["Q"], d=0.12)
    noms(F)
    notes(F, 0, -1.84, (r"$O$ milieu de $[PR]$ : $OP = 96 \div 2 = 48$ cm", VE))
    return fin("x1_corrige", F, points=dict(X))


def x2():
    F = Fig(KX)
    base(F, ticks=False)
    F.tick(X["P"], X["O"], 1, VE)
    F.tick(X["O"], X["R"], 1, VE)
    F.tick(X["Q"], X["O"], 2, VE, t=0.4)
    F.tick(X["O"], X["S"], 2, VE, t=0.6)
    noms(F)
    notes(F, 0, -1.84, (r"$[PR]$ et $[QS]$ ont le même milieu $O$", VE), (r"donc $PQRS$ est un parallélogramme", VE))
    return fin("x2_corrige", F, points=dict(X))


def x3():
    F = Fig(KX)
    P_, Q_, R, S, O = (X[k] for k in "PQRSO")
    F.seg(P_, Q_)
    F.seg(Q_, R)
    F.seg(P_, R, "constr")
    F.seg(Q_, S, "repTir")
    F.seg(R, S, "rep")
    F.seg(S, P_, "rep")
    F.tick(P_, O, 1, VE)
    F.tick(O, R, 1, VE)
    F.tick(Q_, O, 2, VE, t=0.4)
    F.tick(O, S, 2, VE, t=0.6)
    for n, p, a_ in (("P", P_, 180), ("Q", Q_, 270), ("R", R, 0)):
        F.pt(p, n, a_)
    F.pt(S, "S", 90, coul=VE)
    F.pt(O, "O", 225, coul=VE, d=0.17)
    notes(F, 0, -1.84, (r"$O$ milieu de $[PR]$, puis $OS = OQ$", VE))
    return fin("x3_corrige", F, points=dict(X))


def x4():
    F = Fig(KX)
    base(F)
    F.droit(X["O"], X["R"], X["S"], 0.16, VE)
    noms(F)
    notes(F, 0, -1.84, (r"diagonales perpendiculaires : losange", VE),
          (r"$96 \neq 40$ : pas un rectangle, pas un carré", OR))
    return fin("x4_corrige", F, points=dict(X))


def x5():
    F = Fig(KX)
    P_, Q_, R, S, O = (X[k] for k in "PQRSO")
    F.fill([P_, R, S], "otSky")
    F.fill([P_, Q_, R], "otGreen!18")
    F.seg(P_, R, "rep")
    F.seg(O, S, "hautV")
    F.seg(O, Q_, "hautV")
    F.poly([P_, Q_, R, S])
    F.droit(O, R, S, 0.16, VE)
    F.droit(O, R, Q_, 0.16, VE)
    F.lcote(O, S, vert("20"), R, d=0.1, t=0.55)
    F.lcote(O, Q_, vert("20"), P_, d=0.1, t=0.55)
    noms(F, O_ang=225, O_d=0.26)
    notes(F, 0, -1.84, (r"deux triangles de base $96$ et de hauteur $20$", VE),
          (r"$2 \times \dfrac{96 \times 20}{2} = 1\,920$ cm$^2$", VE))
    return fin("x5_corrige", F, points=dict(X))


def x6():
    F = Fig(KX)
    base(F)
    noms(F)
    notes(F, 0, -1.84, (r"$1$ m$^2 = 100$ dm$^2 = 10\,000$ cm$^2$", VE),
          (r"$1\,920 \div 10\,000 = 0{,}192$ m$^2$", VE))
    return fin("x6_corrige", F, points=dict(X))


def x7():
    F = Fig(KX)
    base(F, disque=True)
    O = X["O"]
    R_ = pol(O, X["r"], 135)
    F.seg(O, R_, VE + ",line width=1.1pt")
    noms(F, O_ang=300, O_d=0.5)
    notes(F, 0, -1.84, (r"disque de rayon $6$ cm : $\pi \times 6^2 \approx 113{,}1$ cm$^2$", VE),
          (r"reste : $1\,920 - 113{,}1 \approx 1\,806{,}9$ cm$^2$", VE))
    return fin("x7_corrige", F, points=dict(X))


def x8():
    F = Fig(KX)
    P_, Q_, R, S, O = (X[k] for k in "PQRSO")
    F.fill([P_, Q_, R, S])
    F.add(r"\fill[otOrange!45] %s circle (%s);" % (F.P(O), f(X["r"] * KX)))
    F.add(r"\draw[%s,line width=1pt] %s circle (%s);" % (VE, F.P(O), f(X["r"] * KX)))
    F.seg(P_, R, "constr")
    F.seg(Q_, S, "constr")
    F.poly([P_, Q_, R, S], "rep")
    noms(F, O_ang=235, O_d=0.5)
    notes(F, 0, -1.84, (r"galon : $4 \times 52 = 208$ cm", VE), (r"baguettes : $96 + 40 = 136$ cm", VE),
          (r"bord du disque : $2 \times \pi \times 6 \approx 37{,}7$ cm", VE),
          (r"rectangle $96 \times 40$ : $3\,840$ cm$^2$, le double", OR))
    return fin("x8_corrige", F, points=dict(X))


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
