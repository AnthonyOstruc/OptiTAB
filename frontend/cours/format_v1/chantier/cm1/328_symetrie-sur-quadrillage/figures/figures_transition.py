# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), path(),
dot(), network(), refl(), cell(), one_point(), S, B, G, POINTS_EX, HOUSE, CELLS, MOTIF, SYNTH du chapitre).
Coordonnées en carreaux ; images recalculées par refl() (TRX), recontrôlées dans verif_transition_328.py."""

TRX = {}
_O = "otOrange!85!black"


def _s(t):
    return r"\small " + t


def _lab(x, y, t, c=B):
    return node(x, y, _s(t), c, True)


# ====================================================================== COURS
def cours_tr_pliage():
    F = [(-3, -2), (3, -2), (3, 1), (0, 3), (-3, 1)]
    TRX["cours_tr_pliage"] = sorted(F) == sorted(refl(p) for p in F)
    L = network(-5, 5, -3, 4) + [path(F, closed=True, opt="fill=" + G + "!10")]
    L.append(node(0, -4.0, "Plié sur l'axe, les deux moitiés se superposent", G))
    return pic(L)


def cours_tr_distance():
    p = (-2, 1)
    TRX["cours_tr_distance"] = refl(p)
    L = network(-4, 4, -2, 3) + dot(p, "A", dx=0, dy=.5) + [line(p, refl(p), G, "dotted")] + dot(refl(p), "$A'$", G, dx=0, dy=.5)
    L += [_lab(-1, -1.0, "2", B), _lab(1, -1.0, "2", G)]
    L.append(node(0, -3.0, "Même ligne, même distance au pli", G))
    return pic(L)


def cours_tr_horizontal():
    p = (2, 2)
    TRX["cours_tr_horizontal"] = refl(p, "h")
    return one_point(p, "P", "h", -4, 4, -3, 3, caption="Axe horizontal : même colonne")


def cours_tr_sur_axe():
    TRX["cours_tr_sur_axe"] = refl((0, 2))
    L = network(-4, 4, -2, 3) + dot((0, 2), r"$C=C'$", G, dx=1.4, dy=.4)
    L.append(node(0, -3.0, "Un point du pli reste à sa place", G))
    return pic(L)


def cours_tr_cases():
    TRX["cours_tr_cases"] = -(-3) - 1
    L = network(-5, 5, -1, 2) + [cell(-3, 0), cell(2, 0, G)]
    L += [_lab(-1.5, 1.6, "2 cases jusqu'au pli"), _lab(2.5, -.6, "2 cases", G)]
    L.append(node(0, -2.2, "Chaque case retrouve sa jumelle", G))
    return pic(L)


# ================================================================== CORRIGÉS
def tr4527_q3_corrige():
    d = (3, 2)
    p = (3, -2)
    k = (p[0] * d[0] + p[1] * d[1]) / (d[0] ** 2 + d[1] ** 2)
    q = (2 * k * d[0] - p[0], 2 * k * d[1] - p[1])
    TRX["4527_q3"] = (round(q[0], 4), round(q[1], 4))
    L = [path([(-3, -2), (3, -2), (3, 2), (-3, 2)], closed=True), line((-3.6, -2.4), (3.6, 2.4), B, "dashed,line width=1.1pt")]
    L.append(path([(-3, -2), q, (3, 2)], _O, True, "dashed"))
    L += dot(q, "", _O) + [_lab(q[0] + 2.3, q[1], "le coin dépasse", _O)]
    L.append(node(0, -3.3, "Plié sur la diagonale : pas de superposition", G))
    return pic(L)


def tr4528_q1_corrige():
    TRX["4528_q1"] = 4
    L = [path([(-2, -2), (2, -2), (2, 2), (-2, 2)], closed=True)]
    for a, b in [((0, -2.7), (0, 2.7)), ((-2.7, 0), (2.7, 0)), ((-2.6, -2.6), (2.6, 2.6)), ((-2.6, 2.6), (2.6, -2.6))]:
        L.append(line(a, b, G, "dashed"))
    L.append(node(0, -3.6, "Le carré : 4 axes", G))
    return pic(L)


def tr4528_q2_corrige():
    TRX["4528_q2"] = 2
    L = [path([(-3, -1.5), (3, -1.5), (3, 1.5), (-3, 1.5)], closed=True), line((0, -2.2), (0, 2.2), G, "dashed"),
         line((-3.7, 0), (3.7, 0), G, "dashed"), line((-3, -1.5), (3, 1.5), _O, "dotted")]
    L += [_lab(5.6, 1.5, "diagonale : non", _O)]
    L.append(node(0, -2.8, "Le rectangle non carré : 2 axes", G))
    return pic(L)


def tr4530_q2_corrige():
    A, Bp = POINTS_EX["A"], POINTS_EX["B"]
    TRX["4530_q2"] = (2 * abs(A[0]), 2 * abs(Bp[0]))
    L = network(-5, 5, -3, 4)
    for n, p in [("A", A), ("B", Bp)]:
        L += dot(p, n, dx=-.45, dy=.4) + [line(p, refl(p), G, "dotted")] + dot(refl(p), f"${n}'$", G, dx=.45, dy=.4)
    L += [_lab(2.6, A[1] + 1.5, "6 carreaux", G), _lab(2.6, Bp[1] - 1.5, "2 carreaux", G)]
    L.append(node(0, -4.0, "AA' = 6 carreaux ; BB' = 2 carreaux", G))
    return pic(L)


def tr4530_q3_corrige():
    A = POINTS_EX["A"]
    TRX["4530_q3"] = (refl(A), (3, A[1] + 1))
    L = network(-5, 5, -1, 4) + dot(A, "A", dx=-.45, dy=.4) + dot(refl(A), "$A'$", G, dx=.45, dy=-.45)
    L += dot((3, A[1] + 1), "", _O) + [_lab(3.6 + 1.2, A[1] + 1.2, "une ligne trop haut", _O), line(A, refl(A), G, "dotted")]
    L.append(node(0, -2.0, "Même ligne et même distance au pli", G))
    return pic(L)


def tr4532_q1_corrige():
    A, Bp = (-2, 1), (1, 3)
    TRX["4532_q1"] = (refl(A, "h"), refl(Bp, "h"))
    L = network(-4, 4, -4, 4, "h")
    for n, p in [("A", A), ("B", Bp)]:
        q = refl(p, "h")
        L += dot(p, n, dx=-.55, dy=.35) + [line(p, q, G, "->")] + dot(q, f"${n}'$", G, dx=-.6, dy=-.35)
    L.append(node(0, -5.0, "On compte verticalement, dans la même colonne", G))
    return pic(L)


def tr4531_q1_corrige():
    TRX["4531_q1"] = [refl(p) for p in HOUSE if p[0]]
    L = network(-5, 5, -4, 5) + [path(HOUSE)]
    for p in HOUSE:
        L += dot(p)
        if p[0]:
            L += [line(p, refl(p), G, "dotted")] + dot(refl(p), c=G)
    L += [_lab(1.6, 4.3, "fixe", G), _lab(1.4, -3.6, "fixe", G)]
    L.append(node(0, -5.0, "Les sommets passent à droite ; les points du pli restent", G))
    return pic(L)


def tr4531_q3_corrige():
    TRX["4531_q3"] = (2 * 3, 2 * 4)
    full = HOUSE + [refl(p) for p in reversed(HOUSE[1:-1])]
    L = network(-5, 5, -5, 5) + [path(full, G, True)]
    L += [line((-3, -4), (3, -4), G, "<->"), _lab(0, -4.55, "mur : 6 carreaux", G), line((-4, 2.1), (4, 2.1), _O, "<->")]
    L += [_lab(-4.8, 3.0, "toit : 8", _O)]
    L.append(node(0, -6.0, "Contrôler les positions, puis plier", G))
    return pic(L)


def tr4533_q3_corrige():
    p = (1, 2)
    TRX["4533_q3"] = (2 * 2, 2 * 2 + 1)
    L = network(-2, 4, -3, 3, "h", True) + dot(p, "P", dx=-.5, dy=.3) + [line(p, refl(p, "h"), G)] + dot(refl(p, "h"), "$P'$", G, dx=-.5, dy=-.3)
    for y in range(-2, 3):
        L.append(rf"\fill[{G}] ({p[0] * S:.4f},{y * S:.4f}) circle (.05);")
    L += [node(3.6, -1.5, _s("4 intervalles"), G)]
    L.append(node(1, -4.0, "4 intervalles, 5 points alignés", G))
    return pic(L)


def tr4535_q1_corrige():
    TRX["4535_q1"] = ((4, 1), (1, 1), (2, 3))
    L = network(-5, 5, -1, 4) + [path([(-4, 1), (-1, 1), (-2, 3)], closed=True)]
    L += dot((4, 1), "$A'$", G, dx=.5, dy=-.4) + dot((1, 1), "$B'$", G, dx=-.5, dy=-.4) + dot((1, 3), "X", _O, dx=-.5, dy=.4)
    L += dot((2, 3), "", G) + [_lab(3.2, 3.6, "C' ici", G)]
    L.append(node(0, -2.0, "A' et B' justes ; X à 1 carreau du pli au lieu de 2", G))
    return pic(L)


def tr4537_q2_corrige():
    TRX["4537_q2"] = ((-1, 0), (-4, 3))
    L = network(-5, 5, -3, 4)
    for x, y in CELLS:
        L.append(cell(x, y))
    L += [cell(0, 2, G), cell(3, -2, G)]
    L += [line((-.5, 2.5), (.5, 2.5), G, "<->"), line((-3.5, -1.5), (3.5, -1.5), G, "<->")]
    L += [node(4.1, 3.4, _s("contre le pli"), G, True), node(0, -3.6, _s("la plus éloignée"), G)]
    L.append(node(0, -4.6, "Même ligne, même nombre de cases jusqu'au pli", G))
    return pic(L)


def tr4538_q1_corrige():
    TRX["4538_q1"] = [refl(p) for p in MOTIF]
    L = network(-4, 4, -4, 4, "vh") + [path(MOTIF, closed=True, opt="fill=" + B + "!8"),
                                      path([refl(p) for p in MOTIF], G, True, "fill=" + G + "!8")]
    L.append(node(0, -5.0, "D'abord l'axe vertical : un motif en haut à gauche", G))
    return pic(L)


def tr4541_q3_corrige():
    F = SYNTH["F"]
    TRX["4541_q3"] = (refl(F, "h"), (F[0], F[1] + 2))
    L = network(-4, 4, -4, 4, "h") + [path(list(SYNTH.values()), closed=True)]
    Q = [refl(p, "h") for p in SYNTH.values()]
    W = [(x, y + 2) for x, y in SYNTH.values()]
    L += [path(Q, G, True), path(W, _O, True, "dashed")]
    L += dot(F, "F", dx=0, dy=-.45) + dot(refl(F, "h"), "$F'$", G, dx=.55, dy=.4) + dot(W[2], "", _O)
    L += [_lab(3.0, -1.6, "copie : faux", _O)]
    L.append(node(0, -5.0, "F remonte de 6 carreaux, pas de 2", G))
    return pic(L)


NOUVELLES = ("cours_tr_pliage", "cours_tr_distance", "cours_tr_horizontal", "cours_tr_sur_axe", "cours_tr_cases",
             "tr4527_q3_corrige", "tr4528_q1_corrige", "tr4528_q2_corrige", "tr4530_q2_corrige", "tr4530_q3_corrige",
             "tr4532_q1_corrige", "tr4531_q1_corrige", "tr4531_q3_corrige", "tr4533_q3_corrige", "tr4535_q1_corrige",
             "tr4537_q2_corrige", "tr4538_q1_corrige", "tr4541_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
