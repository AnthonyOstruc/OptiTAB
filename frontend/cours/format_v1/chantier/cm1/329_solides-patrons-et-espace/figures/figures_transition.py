# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), poly(),
marker(), proj(), move(), box(), net_draw(), small_route(), B, G du chapitre). Comptages et trajets recalculés ici
(TRX), recontrôlés dans verif_transition_329.py."""
from collections import Counter

TRX = {}
_O = "otOrange!85!black"


def _s(t):
    return r"\small " + t


def _patron(cells, step=.85, c=G, labels=None):
    """Patron : contour plein (on découpe), côtés communs en pointillés (on plie)."""
    E = Counter()
    for x, y in cells:
        for e in [((x, y), (x + 1, y)), ((x + 1, y), (x + 1, y + 1)), ((x, y + 1), (x + 1, y + 1)), ((x, y), (x, y + 1))]:
            E[e] += 1
    L = []
    for x, y in cells:
        L.append(rf"\fill[{c}!6] ({x * step:.4f},{y * step:.4f}) rectangle ({(x + 1) * step:.4f},{(y + 1) * step:.4f});")
    for (a, b), n in E.items():
        L.append(line((a[0] * step, a[1] * step), (b[0] * step, b[1] * step), c, "" if n == 1 else "dashed"))
    if labels:
        for (x, y), t in zip(cells, labels):
            L.append(node((x + .5) * step, (y + .5) * step, t, c))
    return L, sum(1 for n in E.values() if n == 2)


def _grille():
    L = []
    for x in range(7):
        L += [line((x, -.2), (x, 5.2), "gray!35", "line width=.3pt"), node(x, -.7, "ABCDEFG"[x])]
    for y in range(6):
        L += [line((-.2, y), (6.2, y), "gray!35", "line width=.3pt"), node(-.7, y, str(y + 1))]
    return L


# ====================================================================== COURS
def cours_tr_familles():
    TRX["cours_tr_familles"] = (4, 3)
    L = [node(2.9, 1.9, "Deux grandes familles")]
    L += [rf"\draw[{B},line width=.8pt] (0,-.9) rectangle (2.8,1.2);", node(1.4, .85, _s("faces toutes planes"), B)]
    for j, t in enumerate(["cube, pavé", "pyramide", "prisme droit"]):
        L.append(node(1.4, .3 - j * .4, _s(t), G))
    L += [rf"\draw[{B},line width=.8pt] (3.1,-.9) rectangle (5.9,1.2);", node(4.5, .85, _s("une surface courbe"), B)]
    for j, t in enumerate(["boule", "cylindre", "cône"]):
        L.append(node(4.5, .3 - j * .4, _s(t), G))
    L.append(node(2.9, -1.4, "Les polyèdres n'ont que des faces planes", G))
    return pic(L)


def cours_tr_adresse():
    TRX["cours_tr_adresse"] = "C2"
    L = _grille() + [line((2, -.2), (2, 1), G, "dotted"), line((-.2, 1), (2, 1), G, "dotted"), marker((2, 1), G)]
    L += [node(2.6, 1.4, "C2", G), node(6.9, 5.55, "N"), line((6.9, 4.1), (6.9, 5.1), B, "->")]
    L.append(node(3, -1.5, "Une adresse : la colonne, puis la ligne", G))
    return pic(L)


def cours_tr_codes():
    TRX["cours_tr_codes"] = ("A2", "TG", "TD", "DT", "R1")
    L = [node(2.6, 2.3, "Les codes de déplacement")]
    for j, (k, t) in enumerate([("A2", "avancer de 2 cases"), ("TG", "quart de tour à gauche"), ("TD", "quart de tour à droite"),
                                ("DT", "demi-tour"), ("R1", "reculer d'une case")]):
        y = 1.5 - j * .55
        L += [node(0, y, k, G), node(2.9, y, _s(t))]
    L.append(node(2.6, -1.4, "Tourner change le regard, pas la case", G))
    return pic(L)


# ================================================================== CORRIGÉS
def tr4543_q2_corrige():
    TRX["4543_q2"] = (4 + 4 + 4, 2 + 4, 4 + 4)
    w = 2.0
    V = [(0, 0, 0), (w, 0, 0), (w, w, 0), (0, w, 0), (0, 0, w), (w, 0, w), (w, w, w), (0, w, w)]
    P = [proj(p) for p in V]
    cache = {(0, 3), (3, 2), (3, 7)}
    L = [node(1.5, 3.4, "Compter avec ordre")]
    for edges, c in [([(0, 1), (1, 2), (3, 2), (0, 3)], B), ([(4, 5), (5, 6), (6, 7), (7, 4)], G), ([(0, 4), (1, 5), (2, 6), (3, 7)], _O)]:
        for a, b in edges:
            L.append(line(P[a], P[b], c, "dashed" if (a, b) in cache else ""))
    L += [node(4.4, 2.6, _s("4 en haut"), G), node(4.4, 1.6, _s("4 verticales"), _O), node(4.4, .6, _s("4 en bas"), B)]
    L.append(node(1.8, -.7, "12 arêtes ; 6 faces ; 8 sommets", G))
    return pic(L)


def tr4544_q1_corrige():
    TRX["4544_q1"] = (6, 12, 8)
    s = .6
    L = [node(1.8, 2.6, "Pavé de 4 cm × 3 cm × 2 cm")] + box(4 * s, 3 * s, 2 * s, c=G)
    L += [node(1.2, -.35, _s("4 cm")), node(3.45, .1, _s("3 cm")), node(-.55, .6, _s("2 cm"))]
    L.append(node(1.8, -1.0, "6 faces rectangulaires, 12 arêtes, 8 sommets", G))
    return pic(L)


def tr4547_q3_corrige():
    L, n = _patron([(0, 0), (1, 0), (2, 0), (3, 0), (2, 1), (2, -1)])
    TRX["4547_q3"] = n
    L = [node(1.7, 2.3, "Découper le contour, plier le reste")] + L
    L += [node(1.7, -1.4, "5 côtés communs en pointillés : on les plie", G)]
    return pic(L)


def tr4549_q3_corrige():
    cells = [(0, 0), (1, 0), (2, 0), (3, 0), (1, 1), (1, -1)]
    L, n = _patron(cells, labels=list("ABCDEF"))
    TRX["4549_q3"] = (len(cells), n)
    L = [node(1.7, 2.3, "Patron d'un cube d'arête 3 cm")] + L + [node(.425, -.35, _s("3 cm"))]
    L.append(node(1.7, -1.4, "Six carrés de 3 cm ; règle et équerre", G))
    return pic(L)


def tr4548_q3_corrige():
    cells = [(0, 0), (1, 0), (2, 0), (3, 0), (1, 1), (1, -1)]
    cols = [G, _O, G, _O, B, B]
    TRX["4548_q3"] = (("A", "C"), ("B", "D"), ("E", "F"))
    s = .85
    L = [node(1.7, 2.3, "Voisines ou opposées ?")]
    for (x, y), t, c in zip(cells, "ABCDEF", cols):
        L += [poly([(x * s, y * s), ((x + 1) * s, y * s), ((x + 1) * s, (y + 1) * s), (x * s, (y + 1) * s)], c, c + "!12"), node((x + .5) * s, (y + .5) * s, t, c)]
    L += [node(1.7, -1.35, "Même couleur : faces opposées (A-C, B-D, E-F)", G),
          node(1.7, -1.95, _s("A et B se touchent : jamais opposées"))]
    return pic(L)


def tr4550_q3_corrige():
    TRX["4550_q3"] = (3 * 3, 3 * 9, 27 - 9)
    s = .35
    L = [node(2.5, 1.7, "Un grand cube de 3 sur 3 sur 3")]
    for k in range(3):
        x0 = k * 1.7
        for i in range(3):
            for j in range(3):
                L.append(poly([(x0 + i * s, j * s), (x0 + (i + 1) * s, j * s), (x0 + (i + 1) * s, (j + 1) * s), (x0 + i * s, (j + 1) * s)], G, G + "!10"))
        L.append(node(x0 + 1.5 * s, -.35, _s(f"étage {k + 1} : 9"), G))
    L.append(node(2.5, -1.0, "3 × 9 = 27 ; 27 − 9 = 18 cubes à ajouter", G))
    return pic(L)


def tr4554_q3_corrige():
    pts = [(4, 2), (4, 4), (1, 4), (1, 1)]
    TRX["4554_q3"] = ("B2", "sud")
    return small_route((3, 2), pts, (-1, 0), "R1, TD, A2, TG, A3, TG, A3 : B2, regard sud")


def tr4555_q1_corrige():
    TRX["4555_q1"] = ("C1", "C3")
    return small_route((0, 0), [(2, 0), (2, 2)], (1, 0), "Deux cases à droite : C1 ; deux vers le haut : C3")


def tr4555_q3_corrige():
    TRX["4555_q3"] = ("E2", "nord")
    return small_route((4, 2), [(4, 1)], (0, 1), "DT : regard nord ; R1 : on recule en E2")


NOUVELLES = ("cours_tr_familles", "cours_tr_adresse", "cours_tr_codes", "tr4543_q2_corrige", "tr4544_q1_corrige",
             "tr4547_q3_corrige", "tr4549_q3_corrige", "tr4548_q3_corrige", "tr4550_q3_corrige", "tr4554_q3_corrige",
             "tr4555_q1_corrige", "tr4555_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
