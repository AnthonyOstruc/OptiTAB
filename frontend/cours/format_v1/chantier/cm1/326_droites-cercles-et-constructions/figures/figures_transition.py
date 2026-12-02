# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), dot(),
poly(), circle(), right(), hatch(), through(), unit(), shift(), B, G du chapitre). Longueurs à l'échelle indiquée
dans chaque fonction ; valeurs recalculées ici (TRX), recontrôlées dans verif_transition_326.py."""
from math import hypot, sqrt, cos, sin, radians

TRX = {}
_O = "otOrange!85!black"


def _s(t):
    return r"\small " + t


# ====================================================================== COURS
def cours_tr_trois():
    TRX["cours_tr_trois"] = ("sécantes", "perpendiculaires", "parallèles")
    L = [node(3.6, 2.2, "Deux droites : trois cas")]
    L += [line(0, 0, 1.9, 1.5), line(0, 1.3, 1.9, .1), node(.95, -.45, _s("sécantes"), G)]
    L += [line(2.6, .75, 4.4, .75), line(3.5, -.1, 3.5, 1.6)] + right((3.5, .75), (1, 0), (0, 1), G)
    L += [node(3.5, -.45, _s("perpendiculaires"), G)]
    L += [line(5.1, .2, 7.0, .6), line(5.1, 1.0, 7.0, 1.4), node(6.05, -.45, _s("parallèles"), G)]
    return pic(L)


def cours_tr_distance():
    TRX["cours_tr_distance"] = ("dedans", "sur", "dehors")
    r = 1.5
    L = [node(0, r + .75, "Distance au centre"), circle(0, 0, r, G)] + dot(0, 0, "O", dx=0, dy=-.32)
    L += dot(-.7, .5, "P", dx=-.25, dy=.1) + dot(*(r * cos(radians(30)), r * sin(radians(30))), "Q", G, dx=.28, dy=.1)
    L += dot(2.3, -1.0, "R", dx=.25, dy=-.15)
    L += [node(3.9, .9, _s("OP plus petit que le rayon"), B), node(3.9, .35, _s("OQ égal au rayon"), G),
          node(3.9, -.2, _s("OR plus grand que le rayon"), B)]
    L.append(node(1.4, -r - .6, "Sur le cercle : exactement le rayon", G))
    return pic(L)


# ================================================================== CORRIGÉS
def tr4497_q2_corrige():
    TRX["4497_q2"] = ("règle graduée", "équerre", "compas")
    L = [node(3.6, 2.0, "Un instrument pour chaque tâche"), rf"\draw[{B},line width=.8pt] (0,0) rectangle (2.4,.5);"]
    for k in range(13):
        L.append(line(k * .2, .5, k * .2, .5 - (.2 if k % 5 == 0 else .1)))
    L += [node(1.2, -.4, _s("règle graduée"), G), node(1.2, -.85, _s("mesurer AB"), G)]
    L += [poly([(3.3, 0), (4.7, 0), (3.3, 1.2)], fill=False)] + right((3.3, 0), (1, 0), (0, 1), G)
    L += [node(4.0, -.4, _s("équerre"), G), node(4.0, -.85, _s("angle droit"), G)]
    L += [line(6.6, 1.3, 6.15, 0), line(6.6, 1.3, 7.05, 0), circle(6.6, 1.3, .08), node(6.6, -.4, _s("compas"), G),
          node(6.6, -.85, _s("reporter"), G)]
    return pic(L)


def tr4498_q2_corrige():
    TRX["4498_q2"] = (3.2, hypot(3.2, sqrt(4 ** 2 - 3.2 ** 2)))
    s = .7
    A, Bp, M = (0, 0), (6.4 * s, 0), (3.2 * s, 0)
    P = (3.2 * s, sqrt(4 ** 2 - 3.2 ** 2) * s)
    L = [node(2.24, P[1] + .75, "P n'est pas sur [AB]"), line(*A, *Bp)]
    L += [line(*A, *P, _O, "dashed"), line(*Bp, *P, _O, "dashed")] + hatch(((A[0] + P[0]) / 2, (A[1] + P[1]) / 2), (P[0] - A[0], P[1] - A[1]), 2, _O)
    L += hatch(((Bp[0] + P[0]) / 2, (Bp[1] + P[1]) / 2), (P[0] - Bp[0], P[1] - Bp[1]), 2, _O)
    L += dot(*A, "A", dx=-.25, dy=-.25) + dot(*Bp, "B", dx=.25, dy=-.25) + dot(*M, "M", G, dx=0, dy=-.32) + dot(*P, "P", _O, dx=0, dy=.3)
    L.append(node(2.24, -.95, "AP = BP, mais seul M est sur [AB] et au milieu", G))
    return pic(L)


def tr4498_q3_corrige():
    TRX["4498_q3"] = ("M milieu",)
    L = [node(2.6, 1.6, "Déplacer B : M suit")]
    for y, b in [(.6, 3.6), (-.6, 5.2)]:
        L += [line(0, y, b, y)] + dot(0, y, "A", dx=-.25, dy=0) + dot(b, y, "B", dx=.25, dy=0) + dot(b / 2, y, "M", G, dx=0, dy=.3)
        L += hatch((b / 4, y), (1, 0), 1, G) + hatch((3 * b / 4, y), (1, 0), 1, G)
    L.append(node(2.6, -1.35, "L'outil Milieu garde M au milieu", G))
    return pic(L)


def tr4501_q2_corrige():
    TRX["4501_q2"] = (2 * 2.5, 7.6 / 2)
    r = 1.9
    L = [node(0, r + .7, "Un diamètre de 7,6 cm"), circle(0, 0, r), line(-r, 0, r, 0)] + dot(0, 0, "O", dx=0, dy=.3)
    L += [line(0, 0, r, 0, G), node(r / 2, -.35, _s("3,8 cm"), G), node(-r / 2, -.35, _s("3,8 cm"))]
    L.append(node(0, -r - .6, "Rayon : 7,6 ÷ 2 = 3,8 cm", G))
    return pic(L)


def tr4501_q3_corrige():
    TRX["4501_q3"] = (2.5, 5)
    s = .55
    L = [node(0, 5 * s + .7, "Ouvrir le compas du rayon"), circle(0, 0, 2.5 * s, G),
         rf"\draw[{_O},dashed,line width=.8pt] (0,0) circle ({5 * s:.4f});"] + dot(0, 0, "O", dx=0, dy=-.3)
    L += [line(0, 0, 2.5 * s, 0, G), node(1.25 * s, .3, _s("2,5 cm"), G), node(2.95, 2.55, _s("5 cm : trop grand"), _O)]
    L.append(node(0, -5 * s - .55, "Rayon 2,5 cm, pas le diamètre 5 cm", G))
    return pic(L)


def tr4499_q1_corrige():
    TRX["4499_q1"] = (1, 1)
    L = [node(3.2, 2.2, "Deux paires sécantes")]
    L += [line(0, .75, 2.4, .75), line(1.2, -.4, 1.2, 1.9)] + dot(1.2, .75, "", G, dx=0, dy=0) + [node(1.2, -.75, _s("paire 1"))]
    L += [line(3.6, 0, 6.0, 1.5), line(3.6, 1.5, 6.0, .2)] + dot(4.9, .81, "", G, dx=0, dy=0) + [node(4.8, -.75, _s("paire 2"))]
    L.append(node(3.2, -1.35, "Sécantes : un point commun", G))
    return pic(L)


def tr4499_q2_corrige():
    TRX["4499_q2"] = ("perpendiculaire", "non")
    L = [node(3.2, 2.2, "Contrôler à l'équerre")]
    L += [line(0, .75, 2.4, .75), line(1.2, -.4, 1.2, 1.9)] + right((1.2, .75), (1, 0), (0, 1), G) + [node(1.2, -.75, _s("angle droit"), G)]
    L += [line(3.6, 0, 6.0, 1.5), line(3.6, 1.5, 6.0, .2)]
    L += [rf"\draw[{_O},dashed,line width=.8pt] (4.9,.81)--(5.5,.81)--(5.5,1.41);", node(4.8, -.75, _s("pas d'angle droit"), _O)]
    L.append(node(3.2, -1.35, "Seule la paire 1 est perpendiculaire", G))
    return pic(L)


def tr4502_q1_corrige():
    TRX["4502_q1"] = ("équerre", "A")
    L = [node(2.3, 3.2, "Placer l'équerre"), line(-.3, 0, 4.8, 0, B, "<->"), node(5.1, 0, "(d)")]
    L += [poly([(2.0, 0), (3.6, 0), (2.0, 1.4)], fill=False)] + right((2.0, 0), (1, 0), (0, 1), G)
    L += [line(2.0, -.5, 2.0, 2.7, G, "<->")] + dot(2.0, 2.1, "A", dx=.28, dy=0)
    L += [node(4.0, 1.1, _s("un bord sur (d)"), B)]
    L.append(node(2.3, -.85, "L'autre bord passe par A", G))
    return pic(L)


def tr4506_q1_corrige():
    TRX["4506_q1"] = ("Q",)
    s = .6
    r = 3 * s
    L = [node(0, r + .8, "Le cercle de rayon 3 cm"), circle(0, 0, r, G)] + dot(0, 0, "O", dx=0, dy=-.32)
    L += dot(2.5 * s * cos(radians(150)), 2.5 * s * sin(radians(150)), "P", dx=.25, dy=-.2)
    L += dot(r * cos(radians(40)), r * sin(radians(40)), "Q", G, dx=.28, dy=.1)
    L += dot(4 * s * cos(radians(-25)), 4 * s * sin(radians(-25)), "R", dx=.28, dy=-.1)
    L += [node(0, -r - .55, "OQ = 3 cm : Q est sur le cercle", G), node(0, -r - 1.2, _s("OP = 2,5 cm dedans ; OR = 4 cm dehors"))]
    return pic(L)


def tr4508_q3_corrige():
    s = .6
    A, Bc = (0, 0), (4 * s, 0)
    r, d = 3 * s, 2.5 * s
    x = (r * r - d * d + Bc[0] ** 2) / (2 * Bc[0])
    y = sqrt(r * r - x * x)
    TRX["4508_q3"] = (round(hypot(x, y) / s, 6), round(hypot(x - Bc[0], y) / s, 6))
    L = [node(1.2, r + .8, "E sur un seul cercle"), circle(*A, r), circle(*Bc, r)]
    L += dot(*A, "A", dx=-.25, dy=-.25) + dot(*Bc, "B", dx=.25, dy=-.25) + dot(x, y, "E", G, dx=-.05, dy=-.35)
    L += [line(*Bc, x, y, _O, "dashed"), node((Bc[0] + x) / 2 + .55, y / 2 + .1, _s("2,5 cm"), _O)]
    L.append(node(1.2, -r - .55, "BE = 2,5 cm, pas 3 cm : E n'est pas sur le cercle de B", G))
    return pic(L)


def tr4500_q3_corrige():
    TRX["4500_q3"] = ("parallèles",)
    L = [node(3.5, 3.0, "Tourner ne change pas les codes")]
    for x0, a in [(0, 0), (4.2, 35)]:
        v = (cos(radians(a)), sin(radians(a)))
        w = (-v[1], v[0])
        p0 = (x0, 0)
        L.append(through(p0, v, -.2, 2.6))
        for t in (.6, 1.8):
            q = shift(p0, v, t)
            L += [through(q, w, -.5, 1.6, G)] + right(q, v, w, G)
    L.append(node(3.5, -1.0, "Deux perpendiculaires à la même droite : parallèles", G))
    return pic(L)


def tr4507_q1_corrige():
    TRX["4507_q1"] = (6, 4)
    s = .55
    w, h = 6 * s, 4 * s
    P = [(0, 0), (w, 0), (w, h), (0, h)]
    L = [node(w / 2, h + .75, "Rectangle ABCD codé"), poly(P, fill=False)]
    for (x, y), lab, dx, dy in zip(P, "ABCD", [-.25, .25, .25, -.25], [-.25, -.25, .25, .25]):
        L += dot(x, y, lab, dx=dx, dy=dy)
    for p, v, ww in [((0, 0), (1, 0), (0, 1)), ((w, 0), (-1, 0), (0, 1)), ((w, h), (-1, 0), (0, -1)), ((0, h), (1, 0), (0, -1))]:
        L += right(p, v, ww, G)
    L += hatch((w / 2, 0), (1, 0), 1, G) + hatch((w / 2, h), (1, 0), 1, G) + hatch((0, h / 2), (0, 1), 2, G) + hatch((w, h / 2), (0, 1), 2, G)
    L += [node(w / 2, -.5, _s("6 cm")), node(w + .55, h / 2, _s("4 cm"))]
    L.append(node(w / 2, -1.15, "Quatre angles droits, côtés opposés égaux", G))
    return pic(L)


def tr4507_q3_corrige():
    TRX["4507_q3"] = (6 / 2, 6)
    s = .45
    w, h = 6 * s, 4 * s
    L = [node(w / 2, 6 * s + .7, "Le bon rayon : AM = 3 cm"), poly([(0, 0), (w, 0), (w, h), (0, h)], fill=False)]
    L += [circle(0, 0, 3 * s, G), rf"\draw[{_O},dashed,line width=.8pt] (0,0) circle ({6 * s:.4f});"]
    L += dot(0, 0, "A", dx=-.25, dy=-.25) + dot(w, 0, "B", dx=.28, dy=-.25) + dot(w / 2, 0, "M", G, dx=.22, dy=.27)
    L += [node(-2.0, 3.05, _s("6 cm : passe par B"), _O)]
    L.append(node(w / 2, -6 * s - .45, "Ouverture 3 cm : le cercle passe par M", G))
    return pic(L)


NOUVELLES = ("cours_tr_trois", "cours_tr_distance", "tr4497_q2_corrige", "tr4498_q2_corrige", "tr4498_q3_corrige",
             "tr4501_q2_corrige", "tr4501_q3_corrige", "tr4499_q1_corrige", "tr4499_q2_corrige", "tr4502_q1_corrige",
             "tr4506_q1_corrige", "tr4508_q3_corrige", "tr4500_q3_corrige", "tr4507_q1_corrige", "tr4507_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
