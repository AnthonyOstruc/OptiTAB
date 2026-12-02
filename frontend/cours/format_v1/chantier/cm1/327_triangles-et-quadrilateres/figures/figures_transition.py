# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(p, q),
dot(p), poly(), right(), hatch(), arc(), angle(), tri_fig(), quad_fig(), B, G du chapitre). Longueurs à l'échelle
indiquée ; valeurs recalculées ici (TRX), recontrôlées dans verif_transition_327.py."""
from math import sqrt, hypot

TRX = {}
_O = "otOrange!85!black"


def _s(t):
    return r"\small " + t


def _apex(b, c, r1, r2):
    """Sommet A au-dessus de [BC] tel que AB = r1 et AC = r2 (B en (0,0), C en (c,0))."""
    x = (r1 * r1 - r2 * r2 + c * c) / (2 * c)
    return (x, sqrt(r1 * r1 - x * x))


# ====================================================================== COURS
def cours_tr_isocele():
    s = .6
    A = _apex(0, 6 * s, 5 * s, 5 * s)
    P = [(0, 0), (6 * s, 0), A]
    TRX["cours_tr_isocele"] = (5, 5, 6)
    L = [node(1.8, A[1] + .85, "Le triangle isocèle"), poly(P, G)]
    L += dot(P[0], "B", G, dx=-.3, dy=-.2) + dot(P[1], "C", G, dx=.3, dy=-.2) + dot(A, "A", G, dx=0, dy=.3)
    L += hatch(A, P[0], 1, G) + hatch(A, P[1], 1, G)
    L += angle(P[0], (1, 0), (A[0], A[1]), .45) + angle(P[1], (-1, 0), (A[0] - P[1][0], A[1]), .45)
    L += [node(1.8, -.4, _s("base [BC]"), B), node(3.6, 2.2, _s("sommet principal A"), G)]
    L.append(node(1.8, -1.05, "Deux côtés égaux, deux angles à la base égaux", G))
    return pic(L)


def cours_tr_losange():
    P = [(0, 0), (2.5, 0), (3.75, 2.17), (1.25, 2.17)]
    TRX["cours_tr_losange"] = round(hypot(1.25, 2.17), 2)
    L = [node(1.9, 3.05, "Le losange"), poly(P, G)]
    for a, b in [(0, 1), (1, 2), (2, 3), (3, 0)]:
        L += hatch(P[a], P[b], 1, G)
    L += angle(P[0], (1, 0), (1.25, 2.17), .4) + angle(P[2], (-1, 0), (-1.25, -2.17), .4)
    L.append(node(1.9, -.6, "Quatre côtés égaux ; angles opposés égaux", G))
    return pic(L)


def cours_tr_famille():
    TRX["cours_tr_famille"] = ("rectangle", "losange")
    L = [node(2.6, 2.2, "Un carré est à la fois...")]
    for x, t in [(0, "rectangle"), (3.4, "losange")]:
        L += [rf"\draw[{B},line width=.8pt] ({x:.2f},.9) rectangle ({x + 1.8:.2f},1.5);", node(x + .9, 1.2, _s(t))]
    L += [rf"\draw[{G},line width=.9pt,fill={G}!12] (1.7,-.6) rectangle (3.5,0);", node(2.6, -.3, _s("carré"), G)]
    L += [line((2.2, .05), (1.1, .85), G, "->"), line((3.0, .05), (4.2, .85), G, "->")]
    L.append(node(2.6, -1.1, "Quatre angles droits et quatre côtés égaux", G))
    return pic(L)


# ================================================================== CORRIGÉS
def tr4512_q3_corrige():
    TRX["4512_q3"] = ("équerre", "compas")
    P = [(0, 0), (3.2, 0), (1.1, 2.0)]
    L = [node(1.6, 2.85, "Sans code : vérifier"), poly(P)]
    L += [line((0, 0), (0, 1.4), _O, "dashed"), line((0, .2), (.2, .2), _O), line((.2, .2), (.2, 0), _O)]
    L += [node(-.95, 1.0, _s("équerre"), _O), arc(P[2], 2.28, -62, -36, G), node(4.05, .7, _s("compas"), G)]
    L.append(node(1.6, -.6, "On mesure avant de nommer", G))
    return pic(L)


def tr4515_q2_corrige():
    TRX["4515_q2"] = ("parallèles", "égaux")
    s = .45
    R = [(0, 0), (6 * s, 0), (6 * s, 3 * s), (0, 3 * s)]
    Lz = [(4.0, 0), (5.6, 0), (6.4, 1.3), (4.8, 1.3)]
    L = [node(2.9, 2.2, "Côtés opposés et angles")]
    L += [poly(R, G), poly(Lz, G)] + hatch(R[0], R[1], 1, G) + hatch(R[3], R[2], 1, G) + hatch(R[1], R[2], 2, G) + hatch(R[0], R[3], 2, G)
    for p, v, w in [(R[0], (1, 0), (0, 1)), (R[1], (-1, 0), (0, 1)), (R[2], (-1, 0), (0, -1)), (R[3], (1, 0), (0, -1))]:
        L += right(p, v, w, G)
    L += angle(Lz[0], (1, 0), (.8, 1.3), .35) + angle(Lz[2], (-1, 0), (-.8, -1.3), .35)
    L += [node(1.35, -.45, _s("rectangle"), G), node(5.2, -.45, _s("losange"), G)]
    L.append(node(2.9, -1.05, "Côtés opposés parallèles et égaux", G))
    return pic(L)


def tr4515_q3_corrige():
    TRX["4515_q3"] = (6, 3)
    s = .55
    P = [(0, 0), (6 * s, 0), (6 * s, 3 * s), (0, 3 * s)]
    L = [node(1.65, 3 * s + .8, "Rectangle ABCD"), poly(P), line(P[0], P[2], G, "dashed"), line(P[1], P[3], G, "dashed")]
    for p, nm, dx, dy in zip(P, "ABCD", [-.3, .3, .3, -.3], [-.25, -.25, .25, .25]):
        L += dot(p, nm, dx=dx, dy=dy)
    L += [node(1.65, -.45, _s("longueur 6 cm")), node(4.4, .8, _s("largeur 3 cm"))]
    L.append(node(1.65, -1.1, "Diagonales [AC] et [BD] ; 6 et 3 diffèrent : pas un carré", G))
    return pic(L)


def tr4513_q1_corrige():
    s = .55
    A = _apex(0, 6 * s, 5 * s, 5 * s)
    TRX["4513_q1"] = ("M", "[NP]")
    return tri_fig([(0, 0), (6 * s, 0), A], ["N", "P", "M"], [(2, 0, 1), (2, 1, 1)], None,
                   "MN = MP = 5 cm ; NP = 6 cm", "Isocèle en M, base [NP]")


def tr4513_q3_corrige():
    s = .55
    A = _apex(0, 6 * s, 5 * s, 5 * s)
    P = [(0, 0), (6 * s, 0), A]
    TRX["4513_q3"] = 5 + 5 + 6
    L = [node(1.65, A[1] + .8, "Angles à la base égaux"), poly(P, G)]
    L += dot(P[0], "N", G, dx=-.3, dy=-.2) + dot(P[1], "P", G, dx=.3, dy=-.2) + dot(A, "M", G, dx=0, dy=.3)
    L += angle(P[0], (1, 0), A, .45) + angle(P[1], (-1, 0), (A[0] - P[1][0], A[1]), .45)
    L.append(node(1.65, -.6, r"$5+5+6=16$ cm", G))
    return pic(L)


def tr4514_q1_corrige():
    TRX["4514_q1"] = ("b", "d", "c", "a")
    L = [node(3.0, 1.3, "Dans l'ordre")]
    for j, (k, t) in enumerate([("b", "[BC] de 5 cm"), ("d", "compas à 5 cm"), ("c", "deux arcs"), ("a", "joindre A")]):
        x = j * 1.75
        L += [rf"\draw[{G},line width=.8pt] ({x + .25:.2f},-.3) rectangle ({x + 1.2:.2f},.3);", node(x + .725, 0, k, G),
              node(x + .725, -.62, r"\footnotesize " + t, G)]
        if j < 3:
            L.append(line((x + 1.28, 0), (x + 1.92, 0), B, "->"))
    L.append(node(3.0, -1.3, "La base d'abord : les arcs partent de B et de C", G))
    return pic(L)


def tr4514_q3_corrige():
    s = .55
    A = _apex(0, 5 * s, 4 * s, 4 * s)
    TRX["4514_q3"] = (5, 4, 4)
    L = [node(1.4, A[1] + .8, "Compas ouvert à 4 cm"), poly([(0, 0), (5 * s, 0), A], _O)]
    L += dot((0, 0), "B", dx=-.3, dy=-.2) + dot((5 * s, 0), "C", dx=.3, dy=-.2) + dot(A, "A", _O, dx=0, dy=.3)
    L += [node(1.4, -.4, _s("5 cm")), node(-.3, 1.0, _s("4 cm"), _O), node(3.1, 1.0, _s("4 cm"), _O)]
    L.append(node(1.4, -1.05, "Côtés 5, 4, 4 : isocèle, pas équilatéral", G))
    return pic(L)


def tr4517_q1_corrige():
    TRX["4517_q1"] = ("R", "angle droit")
    s = .4
    L = [node(1.6, 6 * s + .9, "L'angle droit en R"), line((0, 0), (8 * s + .4, 0), G, "->"), line((0, 0), (0, 6 * s + .4), G, "->")]
    L += right((0, 0), (1, 0), (0, 1), G) + dot((0, 0), "R", G, dx=-.25, dy=-.25)
    L += dot((8 * s, 0), "S", dx=0, dy=-.3) + dot((0, 6 * s), "T", dx=-.3, dy=0)
    L += [node(1.6, -.6, _s("RS = 8 cm"), B), node(-.95, 1.2, _s("RT = 6 cm"), B)]
    L.append(node(1.6, -1.2, "Un bord de l'équerre sur [RS), le coin en R", G))
    return pic(L)


def tr4519_q1_corrige():
    TRX["4519_q1"] = (7, 3)
    s = .5
    return quad_fig([(0, 0), (7 * s, 0), (7 * s, 3 * s), (0, 3 * s)], ["A", "B", "C", "D"],
                    [(0, 1, 1), (2, 3, 1), (1, 2, 2), (3, 0, 2)], [0, 1, 2, 3], "Croquis codé : 7 cm sur 3 cm",
                    "Quatre angles droits, côtés opposés égaux")


def tr4519_q2_corrige():
    TRX["4519_q2"] = ("(AB)//(DC)", "(AD)//(BC)")
    s = .5
    w, h = 7 * s, 3 * s
    P = [(0, 0), (w, 0), (w, h), (0, h)]
    L = [node(w / 2, h + .8, "Les côtés parallèles"), line(P[0], P[1], G), line(P[3], P[2], G), line(P[1], P[2], _O), line(P[0], P[3], _O)]
    for p, nm, dx, dy in zip(P, "ABCD", [-.3, .3, .3, -.3], [-.25, -.25, .25, .25]):
        L += dot(p, nm, dx=dx, dy=dy)
    L += [node(w / 2, -.45, _s("[AB] et [DC] parallèles"), G), node(w / 2, -1.0, _s("[AD] et [BC] parallèles"), _O)]
    L.append(node(w / 2, -1.6, "On contrôle aussi le quatrième angle à l'équerre", G))
    return pic(L)


def tr4520_q1_corrige():
    TRX["4520_q1"] = (6, "perpendiculaires")
    s = .45
    v = (.8, .6)
    w = (-.6, .8)
    K = (0, 0)
    Lp = (6 * s * v[0], 6 * s * v[1])
    N = (6 * s * w[0], 6 * s * w[1])
    M = (Lp[0] + N[0], Lp[1] + N[1])
    L = [node(1.0, M[1] + .8, "Perpendiculaires en K et en L"), line(K, Lp), line(K, N, G), line(Lp, M, G), line(N, M, G)]
    L += right(K, v, w, G) + right(Lp, (-v[0], -v[1]), w, G)
    L += dot(K, "K", dx=-.25, dy=-.25) + dot(Lp, "L", dx=.3, dy=-.2) + dot(M, "M", G, dx=.3, dy=.15) + dot(N, "N", G, dx=-.3, dy=.15)
    L.append(node(1.0, -.7, "N et M à 6 cm, sur les perpendiculaires", G))
    return pic(L)


def tr4521_q1_corrige():
    P = [(0, 0), (2.5, 0), (3.75, 2.17), (1.25, 2.17)]
    TRX["4521_q1"] = ("C", 5)
    L = [node(1.9, 3.3, "Deux arcs de rayon 5 cm"), line(P[0], P[1]), line(P[0], P[3])]
    L += [arc(P[1], 2.5, 45, 78, G), arc(P[3], 2.5, -35, 12, G)]
    L += [line(P[1], P[2], G), line(P[3], P[2], G)]
    L += dot(P[0], "A", dx=-.3, dy=-.2) + dot(P[1], "B", dx=.3, dy=-.25) + dot(P[3], "D", dx=-.3, dy=.15) + dot(P[2], "C", G, dx=.3, dy=.15)
    L.append(node(1.9, -.6, "C : l'intersection qui n'est pas A", G))
    return pic(L)


def tr4524_q3_corrige():
    TRX["4524_q3"] = (5, 3, 4, 3)
    s = .5
    R = [(0, 0), (5 * s, 0), (5 * s, 3 * s), (0, 3 * s)]
    T = [(3.4, 0), (3.4 + 4 * s, 0), (3.4, 3 * s)]
    L = [node(2.6, 3 * s + .8, "Sur papier uni : 1 intervalle = 1 cm"), poly(R, G), poly(T, G)]
    for p, v, w in [(R[0], (1, 0), (0, 1)), (R[1], (-1, 0), (0, 1)), (R[2], (-1, 0), (0, -1)), (R[3], (1, 0), (0, -1)), (T[0], (1, 0), (0, 1))]:
        L += right(p, v, w, G)
    L += [node(1.25, -.4, _s("5 cm")), node(-.55, .75, _s("3 cm")), node(4.4, -.4, _s("EF = 4 cm")), node(2.85, 1.2, _s("EG"))]
    L.append(node(2.6, -1.05, "Règle graduée et équerre", G))
    return pic(L)


NOUVELLES = ("cours_tr_isocele", "cours_tr_losange", "cours_tr_famille", "tr4512_q3_corrige", "tr4515_q2_corrige",
             "tr4515_q3_corrige", "tr4513_q1_corrige", "tr4513_q3_corrige", "tr4514_q1_corrige", "tr4514_q3_corrige",
             "tr4517_q1_corrige", "tr4519_q1_corrige", "tr4519_q2_corrige", "tr4520_q1_corrige", "tr4521_q1_corrige",
             "tr4524_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
