# -*- coding: utf-8 -*-
r"""Figures du quiz « Angles et droites parallèles » (5e, notion 273).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend l'outil du cours (figures/figures.py : classe Fig, arcs d'angles, rapporteur gradué degré par degré,
configuration « deux droites et une sécante »). Toutes les figures sont construites en vraie grandeur à partir des
mesures : chaque arc qui porte une mesure est enregistré (DONNEES : sommet, un point de chaque côté, mesure) et
verif_quiz.py recalcule l'angle dessiné. Énoncés et contexte sans vert et sans réponse ; angles donnés en orange ;
angles trouvés en vert foncé ; erreurs en orange ; aucun texte posé sur un trait ; largeur ≤ 730 px.
Épreuve : le plan du quartier (rue des Tilleuls (d) parallèle à la rue des Écoles (e), avenue (s) à 66°).
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig273_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
Fig, pol, direc, deg, vert, secteur, rapporteur, config = (_c.Fig, _c.pol, _c.direc, _c.deg, _c.vert, _c.secteur,
                                                            _c.rapporteur, _c.config)
OR, VE, NA = _c.OR, _c.VE, _c.NA
FIGURES = {}
DONNEES = {}
VALEURS = {}


def fin(F):
    FIGURES[F.ident] = F.code()
    DONNEES[F.ident] = _c.DONNEES[F.ident]
    return FIGURES[F.ident]


def note(F, x, y, txt, coul=VE):
    F.texte((x, y), txt, "north west", "petit", coul)


def notes(F, x, y, *lignes, pas=0.48):
    for k, (txt, coul) in enumerate(lignes):
        note(F, x, y - pas * k, txt, coul)


# ================================================================ rapporteur
def rapp(nom, t_x, t_y, val, corr=False, S="O", X="x", Y="y", flip=False, R=3.0, lignes=()):
    """Angle de sommet S posé sur le rapporteur ; [SX) sur la ligne du zéro (t_x = 0 ou 180).
    flip : rapporteur retourné (demi-disque vers le bas), pour mesurer un angle situé sous la droite."""
    F = Fig(nom)
    O = (0.0, 0.0)
    if flip:
        F.add(r"\begin{scope}[yscale=-1]")
    rapporteur(F, R, 0.45, 0.85)
    if flip:
        F.add(r"\end{scope}")
    Xp, Yp = pol(O, R + 0.5, t_x), pol(O, R + 0.7, t_y)
    F.seg(O, Xp, "geoTrait,line width=1.1pt")
    F.seg(O, Yp, "geoTrait,line width=1.1pt")
    p, q = (Xp, Yp) if (t_y - t_x) % 360 <= 180 else (Yp, Xp)
    F.arc(O, p, q, 0.55, vert(deg(val)) if corr else None, 1, VE if corr else OR, True, lr=1.0, val=val)
    F.bout(Xp, t_x, "$%s$" % X)
    F.bout(Yp, t_y, "$%s$" % Y)
    F.pt(O)
    F.nom((0, 0.22 if flip else -0.22), "$%s$" % S, 90 if flip else 270, 0.1)
    notes(F, -R, (-R - 1.0) if flip else -0.65, *lignes)
    return fin(F)


# ================================================================ quiz 1
# a1 : nommer l'angle de sommet L
def a1(corr):
    F = Fig("a1_" + ("corrige" if corr else "enonce"))
    L = (0.0, 0.0)
    K, M = pol(L, 2.5, 12), pol(L, 2.1, 68)
    F.seg(L, pol(L, 3.3, 12))
    F.seg(L, pol(L, 2.8, 68))
    F.arc(L, K, M, 0.6, None, 1, VE if corr else OR, val=56)
    F.pt(L, "L", 220, 0.16, tc=VE if corr else "otInk")
    F.pt(K, "K", 282, 0.16)
    F.pt(M, "M", 158, 0.16)
    if corr:
        notes(F, -0.4, -0.55, (r"sommet $L$ : lettre du milieu", VE), (r"$\widehat{KLM}$ ou $\widehat{MLK}$", VE),
              (r"$\widehat{LKM}$ : son sommet serait $K$", OR))
    return fin(F)


a1(False)
a1(True)
# a2 : rapporteur, zéro à gauche, angle aigu de 57°
A2 = 49
VALEURS["a2"] = A2
rapp("a2_enonce", 180, 180 - A2, A2)
rapp("a2_corrige", 180, 180 - A2, A2, corr=True,
     lignes=((r"le $0$ intérieur est sur $[Ox)$ : on lit $49^{\circ}$", VE), (r"angle aigu : moins de $90^{\circ}$", VE),
             (r"$131^{\circ}$ : graduation extérieure, le piège", OR)))


# a3 : ROT droit, ROS = 37°
A3 = 37
VALEURS["a3"] = A3


def a3(corr):
    F = Fig("a3_" + ("corrige" if corr else "enonce"))
    O = (0.0, 0.0)
    R, S, T = pol(O, 2.9, 0), pol(O, 2.9, A3), pol(O, 2.6, 90)
    for P in (R, S, T):
        F.seg(O, P)
    F.droit(O, 0, 90, 0.24)
    F.arc(O, R, S, 0.8, deg(A3), 1, OR, lr=1.45, val=A3)
    if corr:
        F.arc(O, S, T, 0.6, vert(deg(90 - A3)), 1, VE, lr=1.2, val=90 - A3)
    else:
        F.arc(O, S, T, 0.6, "?", 1, OR, lr=1.05)
    F.pt(O, "O", 225, 0.16)
    F.nom(R, "$R$", 0, 0.1)
    F.nom(S, "$S$", A3, 0.1)
    F.nom(T, "$T$", 90, 0.1)
    if corr:
        notes(F, -0.4, -0.5, (r"$90^{\circ} - 37^{\circ} = 53^{\circ}$ : angles complémentaires", VE))
    return fin(F)


a3(False)
a3(True)


# a4 : complémentaires et supplémentaires
def a4():
    F = Fig("a4_corrige")
    O = (0.0, 0.0)
    P0, P1, P2 = pol(O, 2.3, 0), pol(O, 2.3, 46), pol(O, 2.3, 90)
    for P in (P0, P1, P2):
        F.seg(O, P)
    F.arc(O, P0, P1, 0.7, vert(deg(46)), 1, VE, lr=1.3, val=46)
    F.arc(O, P1, P2, 0.55, vert(deg(44)), 1, VE, lr=1.15, val=44)
    F.pt(O)
    note(F, 2.6, 1.55, r"$46^{\circ} + 44^{\circ} = 90^{\circ}$", VE)
    note(F, 2.6, 1.07, r"complémentaires", VE)
    O2 = (2.3, -2.6)
    G2, D2, H2 = pol(O2, 2.4, 180), pol(O2, 2.4, 0), pol(O2, 2.3, 63)
    F.seg(G2, D2)
    F.seg(O2, H2)
    F.arc(O2, D2, H2, 0.7, vert(deg(63)), 1, VE, lr=1.3, val=63)
    F.arc(O2, H2, G2, 0.5, vert(deg(117)), 2, VE, lr=1.05, val=117)
    F.pt(O2)
    note(F, -0.1, -2.95, r"$63^{\circ} + 117^{\circ} = 180^{\circ}$ : supplémentaires", VE)
    note(F, -0.1, -3.45, r"$90^{\circ} - 29^{\circ} = 61^{\circ}$ : complément de $29^{\circ}$", VE)
    note(F, -0.1, -3.95, r"$119^{\circ} + 51^{\circ} = 170^{\circ}$ : pas $180^{\circ}$", OR)
    return fin(F)


a4()

# a5 : E, O, H alignés ; EOF = 54°, FOG droit
A5 = 54
VALEURS["a5"] = A5


def a5(corr):
    F = Fig("a5_" + ("corrige" if corr else "enonce"))
    O = (0.0, 0.0)
    tF, tG = 180 - A5, 180 - A5 - 90
    E, H = pol(O, 2.9, 180), pol(O, 2.9, 0)
    Fp, G = pol(O, 2.5, tF), pol(O, 2.5, tG)
    F.seg(E, H)
    F.seg(O, Fp)
    F.seg(O, G)
    F.droit(O, tG, tF, 0.24)
    F.arc(O, Fp, E, 0.75, deg(A5), 1, OR, lr=1.35, val=A5)
    if corr:
        F.arc(O, H, G, 0.75, vert(deg(tG)), 1, VE, lr=1.35, val=tG)
    F.pt(O, "O", 270, 0.16)
    F.nom(E, "$E$", 180, 0.1)
    F.nom(H, "$H$", 0, 0.1)
    F.nom(Fp, "$F$", tF, 0.1)
    F.nom(G, "$G$", tG, 0.1)
    if corr:
        notes(F, -2.9, -0.5, (r"$\widehat{GOH}$ : $180^{\circ} - 54^{\circ} - 90^{\circ} = 36^{\circ}$", VE),
              (r"$\widehat{EOG}$ : $54^{\circ} + 90^{\circ} = 144^{\circ}$", VE),
              (r"$\widehat{FOH}$ : $90^{\circ} + 36^{\circ} = 126^{\circ}$", VE),
              (r"complément de $36^{\circ}$ : $90^{\circ} - 36^{\circ} = 54^{\circ}$", VE))
    return fin(F)


a5(False)
a5(True)

# ================================================================ quiz 2
# b1 : droites (IJ) et (KL) sécantes en O ; IOK = 47°
B1 = (20, 47)
VALEURS["b1"] = B1


def b1(corr):
    F = Fig("b1_" + ("corrige" if corr else "enonce"))
    O = (0.0, 0.0)
    tI, tK = 180 + B1[0], 180 + B1[0] + B1[1]
    I, J = pol(O, 2.5, tI), pol(O, 2.5, tI - 180)
    K, L = pol(O, 2.2, tK), pol(O, 2.2, tK - 180)
    F.seg(I, J)
    F.seg(K, L)
    F.arc(O, I, K, 0.55, deg(B1[1]), 1, OR, val=B1[1])
    if corr:
        F.arc(O, J, L, 0.55, vert(deg(B1[1])), 1, VE, val=B1[1])
        F.arc(O, L, I, 0.42, None, 2, NA, val=180 - B1[1])
    else:
        F.arc(O, J, L, 0.55, "?", 1, OR)
    F.pt(O)
    F.nom(O, "$O$", 133, 0.62)
    for P, n, t in ((I, "I", tI), (J, "J", tI - 180), (K, "K", tK), (L, "L", tK - 180)):
        F.nom(P, "$%s$" % n, t, 0.1)
    F.secantes(B1[0], B1[0] + B1[1], "(IJ)", "(KL)")
    if corr:
        notes(F, -2.4, -2.45, (r"opposés par le sommet : même mesure, $47^{\circ}$", VE),
              (r"$180^{\circ} - 47^{\circ} = 133^{\circ}$ : angle voisin (double arc bleu)", OR))
    return fin(F)


b1(False)
b1(True)

# b2 : deux droites non parallèles et une sécante ; angles numérotés 1 et 2
TD2, TE2, TS2 = 8, -4, 62
VALEURS["b2"] = (TD2, TE2, TS2)


def b2(corr):
    F = Fig("b2_" + ("corrige" if corr else "enonce"))
    B = (0.0, 0.0)
    A = pol(B, 2.6, TS2)
    if corr:
        xs = (-2.1, A[0] + 2.3)
        F.fill([(xs[0], B[1] + (xs[0] - B[0]) * math.tan(math.radians(TE2))),
                (xs[1], B[1] + (xs[1] - B[0]) * math.tan(math.radians(TE2))),
                (xs[1], A[1] + (xs[1] - A[0]) * math.tan(math.radians(TD2))),
                (xs[0], A[1] + (xs[0] - A[0]) * math.tan(math.radians(TD2)))], "otSky")
    config(F, A, B, TD2, TE2, ext_d=(A[0] + 2.1, 2.3), ext_e=(2.1, A[0] + 2.3), ext_s=(1.1, 1.1))
    p, q = secteur(A, TD2, TS2, "bg")
    if corr:
        F.arc(A, p, q, 0.45, None, 1, VE)
    F.num(A, p, q, "1", r=0.3 if not corr else 0.45, lr=0.75, coul=VE if corr else NA, arc=not corr)
    p, q = secteur(B, TE2, TS2, "hd")
    if corr:
        F.arc(B, p, q, 0.45, None, 1, VE)
    F.num(B, p, q, "2", r=0.3 if not corr else 0.45, lr=0.75, coul=VE if corr else NA, arc=not corr)
    F.pt(A, "A", TS2 - 180 + 70, 0.2)
    F.pt(B, "B", TS2 - 180 + 70, 0.2)
    F.secantes(TD2, TE2, "(d)", "(e)")
    if corr:
        notes(F, -2.1, -1.0, (r"$1$ et $2$ : entre $(d)$ et $(e)$ (zone bleue),", VE),
              (r"de part et d'autre de $(s)$ : alternes-internes", VE))
    return fin(F)


b2(False)
b2(True)

# b3 : (d) // (e) ; 59° en A (au-dessus de (d), à droite de (s)) ; ? en B (sous (e), à droite de (s))
B3 = 59
VALEURS["b3"] = B3


def b3(corr):
    F = Fig("b3_" + ("corrige" if corr else "enonce"))
    B = (0.0, 0.0)
    A = pol(B, 2.5, B3)
    config(F, A, B, 0, 0, ext_d=(A[0] + 2.0, 2.2), ext_e=(2.0, A[0] + 2.2), ext_s=(1.2, 1.2))
    p, q = secteur(A, 0, B3, "hd")
    F.arc(A, p, q, 0.45, deg(B3), 1, OR, val=B3)
    p, q = secteur(B, 0, B3, "bd")
    if corr:
        F.arc(B, p, q, 0.4, vert(deg(180 - B3)), 2, VE, lr=0.95, val=180 - B3)
        p2, q2 = secteur(B, 0, B3, "hd")
        F.arc(B, p2, q2, 0.45, vert(deg(B3)), 1, VE, val=B3)
    else:
        F.arc(B, p, q, 0.45, "?", 1, OR, lr=0.85)
    F.pt(A, "A", 120, 0.25)
    F.pt(B, "B", 120, 0.25)
    F.paralleles(0, 0, "(d)", "(e)")
    if corr:
        notes(F, -2.0, -1.55, (r"correspondant en $B$ : $59^{\circ}$", VE),
              (r"$180^{\circ} - 59^{\circ} = 121^{\circ}$ (angle plat sur $(e)$)", VE))
    return fin(F)


b3(False)
b3(True)

# b4 : deux angles alternes-internes de 74° en U et V
B4 = 74
VALEURS["b4"] = B4


def b4(corr):
    F = Fig("b4_" + ("corrige" if corr else "enonce"))
    V = (0.0, 0.0)
    U = pol(V, 2.4, B4)
    config(F, U, V, 0, 0, ext_d=(U[0] + 2.0, 2.2), ext_e=(2.0, U[0] + 2.2), ext_s=(1.2, 1.2))
    c = VE if corr else OR
    lab = vert(deg(B4)) if corr else deg(B4)
    p, q = secteur(U, 0, B4, "bg")
    F.arc(U, p, q, 0.45, lab, 1, c, val=B4)
    p, q = secteur(V, 0, B4, "hd")
    F.arc(V, p, q, 0.45, lab, 1, c, val=B4)
    F.pt(U, "U", 310, 0.22)
    F.pt(V, "V", 127, 0.22)
    if corr:
        F.paralleles(0, 0, "(d)", "(e)")
        notes(F, -2.0, -1.45, (r"alternes-internes de même mesure : $74^{\circ}$", VE),
              (r"donc $(d) \parallel (e)$", VE))
    return fin(F)


b4(False)
b4(True)

# b5 : (d) // (e) ; 69° en A ; angles numérotés 1 à 4 en B
B5 = 69
VALEURS["b5"] = B5
POS5 = ("hd", "hg", "bg", "bd")
MES5 = {"hd": B5, "hg": 180 - B5, "bg": B5, "bd": 180 - B5}


def b5(corr):
    F = Fig("b5_" + ("corrige" if corr else "enonce"))
    B = (0.0, 0.0)
    A = pol(B, 2.6, B5)
    config(F, A, B, 0, 0, ext_d=(A[0] + 2.0, 2.2), ext_e=(2.1, A[0] + 2.1), ext_s=(1.2, 1.2))
    p, q = secteur(A, 0, B5, "hd")
    F.arc(A, p, q, 0.45, deg(B5), 1, OR, val=B5)
    for k, pos in enumerate(POS5, 1):
        p, q = secteur(B, 0, B5, pos)
        if corr:
            m = MES5[pos]
            F.arc(B, p, q, 0.38 if m > 90 else 0.45, vert(deg(m)), 2 if m > 90 else 1, VE,
                  lr=0.95 if m > 90 else None, val=m)
        else:
            F.num(B, p, q, str(k), r=0.28, lr=0.6)
    F.pt(A, "A", 125, 0.25)
    F.pt(B, "B", 270, 0.55)
    F.paralleles(0, 0, "(d)", "(e)")
    if corr:
        notes(F, -2.1, -1.45, (r"$1$ : $69^{\circ}$ (correspondant) ; $3$ : $69^{\circ}$ (opposé à $1$)", VE),
              (r"$2$ et $4$ : $180^{\circ} - 69^{\circ} = 111^{\circ}$", VE))
    return fin(F)


b5(False)
b5(True)

# ================================================================ épreuve : le plan du quartier
TS = 66                                   # angle de l'avenue avec les rues
VALEURS["plan"] = TS
Q = (1.4, 0.0)
P = (Q[0] + 2.4 / math.tan(math.radians(TS)), 2.4)
u = (math.cos(math.radians(TS)), math.sin(math.radians(TS)))
Nn, Mm, Uu, Vv = (0.5, 2.4), (4.6, 2.4), (0.3, 0.0), (4.4, 0.0)
Rr = pol(P, 0.85, TS)
Tt = pol(P, 2.0, TS - 90)


def plan(nom, chemin=True, noms_points=True, labP=(123, 0.2), labQ=(303, 0.2)):
    F = Fig(nom)
    F.seg((-0.3, 2.4), (5.5, 2.4))
    F.seg((-0.3, 0.0), (5.5, 0.0))
    bas, haut = pol(Q, 0.9, TS + 180), pol(P, 1.2, TS)
    F.seg(bas, haut)
    F.bout((5.5, 2.4), 0, "$(d)$")
    F.bout((5.5, 0.0), 0, "$(e)$")
    F.bout(haut, TS, "$(s)$")
    if chemin:
        F.seg(P, Tt)
        F.droit(P, TS + 180, TS - 90, 0.22)
        F.pt(Tt, "T", TS - 90, 0.12)
    F.pt(P, "P", labP[0], labP[1])
    F.pt(Q, "Q", labQ[0], labQ[1])
    if noms_points:
        for p_, n_, a_ in ((Nn, "N", 90), (Mm, "M", 90), (Uu, "U", 270), (Vv, "V", 270)):
            F.pt(p_, n_, a_, 0.13)
        F.pt(Rr, "R", TS + 90, 0.14)
    return F


def angle(F, sommet, a1, a2, val, coul, txt=None, r=0.45, n=1, lr=None):
    F.arc(sommet, pol(sommet, 1, a1), pol(sommet, 1, a2), r, txt, n, coul, lr=lr, val=val)


F = plan("x_contexte")
notes(F, -0.3, -0.95, (r"$(d)$ : rue des Tilleuls ; $(e)$ : rue des Écoles", "otMuted"),
      (r"$(s)$ : avenue ; $[PT]$ : chemin piéton", "otMuted"))
fin(F)

# x1 : mesurer MPQ au rapporteur (retourné : l'angle est sous la rue)
rapp("x1_enonce", 0, TS + 180, 180 - TS, S="P", X="M", Y="Q", flip=True)
rapp("x1_corrige", 0, TS + 180, 180 - TS, corr=True, S="P", X="M", Y="Q", flip=True,
     lignes=((r"$[PM)$ passe par le $0$ de la graduation extérieure", VE), (r"on y lit $114^{\circ}$ : angle obtus", VE),
             (r"$66^{\circ}$ : graduation intérieure, le piège", OR)))

# x2 : MPQ et NPQ supplémentaires
F = plan("x2_corrige", chemin=False)
angle(F, P, TS + 180, 360, 180 - TS, VE, vert(deg(180 - TS)), r=0.4, n=2, lr=0.95)
angle(F, P, 180, TS + 180, TS, VE, vert(deg(TS)), r=0.5)
notes(F, -0.3, -0.95, (r"$114^{\circ} + 66^{\circ} = 180^{\circ}$ : angle plat sur $(d)$", VE))
fin(F)

# x3 : MPT = MPQ − QPT
F = plan("x3_corrige")
angle(F, P, TS + 180, 360, 180 - TS, OR, deg(180 - TS), r=1.05, lr=1.45, n=1)
angle(F, P, TS - 90, 360, (180 - TS) - 90, VE, None, r=0.6)
notes(F, -0.3, -0.95, (r"$\widehat{QPT} = 90^{\circ}$ (chemin perpendiculaire à l'avenue)", VE),
      (r"$\widehat{MPT}$ (arc vert) : $114^{\circ} - 90^{\circ} = 24^{\circ}$", VE))
fin(F)

# x4 : NPR opposé par le sommet à MPQ
F = plan("x4_corrige", chemin=False, labP=(213, 0.38))
angle(F, P, TS + 180, 360, 180 - TS, OR, deg(180 - TS), r=0.4, n=2, lr=0.95)
angle(F, P, TS, 180, 180 - TS, VE, vert(deg(180 - TS)), r=0.4, n=2, lr=0.95)
notes(F, -0.3, -0.95, (r"$\widehat{NPR}$ et $\widehat{MPQ}$ : opposés par le sommet", VE),
      (r"même mesure : $114^{\circ}$", VE))
fin(F)


# x5 : MPQ et PQV sont du même côté de (s)
def bande(F):
    F.fill([(-0.3, 0.0), (5.5, 0.0), (5.5, 2.4), (-0.3, 2.4)], "otSky")


F = plan("x5_corrige", chemin=False)
bande(F)
F.s = F.s[-1:] + F.s[:-1]                 # la zone intérieure sous les traits
angle(F, P, TS + 180, 360, 180 - TS, OR, None, r=0.45, n=1)
angle(F, Q, 0, TS, TS, OR, None, r=0.45, n=1)
angle(F, Q, TS, 180, 180 - TS, VE, None, r=0.45, n=1)
notes(F, -0.3, -0.95, (r"arcs orange : même côté de $(s)$", OR),
      (r"alterne-interne de $\widehat{MPQ}$ : $\widehat{PQU}$ (vert)", VE))
fin(F)

# x6 : PQU = MPQ (alternes-internes), PQV = 180° − 114°
F = plan("x6_corrige", chemin=False)
angle(F, P, TS + 180, 360, 180 - TS, OR, deg(180 - TS), r=0.4, n=2, lr=0.95)
angle(F, Q, TS, 180, 180 - TS, VE, vert(deg(180 - TS)), r=0.4, n=2, lr=0.95)
angle(F, Q, 0, TS, TS, VE, vert(deg(TS)), r=0.5)
notes(F, -0.3, -0.95, (r"$\widehat{PQU} = 114^{\circ}$ : alterne-interne, $(d) \parallel (e)$", VE),
      (r"$\widehat{PQV}$ : $180^{\circ} - 114^{\circ} = 66^{\circ}$", VE))
fin(F)

# x7 : les huit angles
F = plan("x7_corrige", chemin=False, noms_points=False, labP=(85, 0.7), labQ=(85, 0.7))
for S_ in (P, Q):
    angle(F, S_, 0, TS, TS, VE, vert(deg(TS)), r=0.45)
    angle(F, S_, 180, TS + 180, TS, VE, vert(deg(TS)), r=0.45)
    angle(F, S_, TS, 180, 180 - TS, NA, deg(180 - TS), r=0.38, n=2, lr=0.95)
    angle(F, S_, TS + 180, 360, 180 - TS, NA, deg(180 - TS), r=0.38, n=2, lr=0.95)
notes(F, -0.3, -1.1, (r"rues parallèles : deux mesures seulement,", VE),
      (r"$66^{\circ}$ et $114^{\circ}$, et $66^{\circ} + 114^{\circ} = 180^{\circ}$", VE))
fin(F)

# x8 : l'allée des Saules (g) coupe l'avenue en K ; 66° en Q, 63° en K
X8 = 63
VALEURS["x8"] = X8
lam = 1.8 / math.sin(math.radians(TS))
K = pol(Q, lam, TS + 180)
TG = TS - X8                             # direction de l'allée : 3°


def x8(corr):
    F = Fig("x8_" + ("corrige" if corr else "enonce"))
    F.seg((-0.6, 0.0), (5.2, 0.0))
    g1, g2 = pol(K, 1.2, TG + 180), pol(K, 4.6, TG)
    F.seg(g1, g2)
    bas, haut = pol(K, 0.8, TS + 180), pol(Q, 1.5, TS)
    F.seg(bas, haut)
    F.bout((5.2, 0.0), 0, "$(e)$")
    F.bout(g2, TG, "$(g)$")
    F.bout(haut, TS, "$(s)$")
    c = VE if corr else OR
    F.arc(Q, pol(Q, 1, 180), pol(Q, 1, TS + 180), 0.45, vert(deg(TS)) if corr else deg(TS), 1, c, val=TS)
    F.arc(K, pol(K, 1, TG + 180), pol(K, 1, TS + 180), 0.45, deg(X8), 1, OR, val=X8)
    F.pt(Q, "Q", 303, 0.2)
    F.pt(K, "K", 303, 0.2)
    F.secantes(0, TG, "(e)", "(g)")
    if corr:
        notes(F, -0.6, -2.85, (r"angles correspondants : $66^{\circ} \neq 63^{\circ}$", OR),
              (r"donc $(g)$ n'est pas parallèle à $(e)$", VE))
    return fin(F)


x8(False)
x8(True)
