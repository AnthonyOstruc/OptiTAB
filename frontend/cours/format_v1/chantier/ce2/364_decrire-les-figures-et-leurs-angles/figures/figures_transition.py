# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (n(), line(), rect(), pic(),
right_mark(), B, G du chapitre). Les formes ajoutées sont tracées directement (pas par poly(), angles() ou
round_figures()) : elles n'entrent pas dans POLYS, ANGLES ni CIRCLES, que verif_364_origine contrôle. Leurs propriétés
(angles, longueurs) sont recalculées ici (TRX) et recontrôlées dans verif_transition_364.py."""
import math as _m

TRX = {}
FL = r"$\rightarrow$"


def _vis(t):
    return t.replace(FL, ">").replace("$", "")


def _rangees(titre, rows, notes=(), h=.8):
    L, maxw, pas = [], 0, h + .45
    for i, row in enumerate(rows):
        y, x = -i * pas, 0
        for kind, t, c in row:
            w = len(_vis(t)) * .25 + .6 if kind == "b" else len(_vis(t)) * .25 + .55
            if kind == "b":
                L += [rect(x, y, w, h, c), n(x + w / 2, y + h / 2, t, c, 15)]
            else:
                L.append(n(x + w / 2, y + h / 2, t, c, 15))
            x += w + .2
        maxw = max(maxw, x)
    L.insert(0, n(maxw / 2, h + .75, titre, B, 16))
    cur = -(len(rows) - 1) * pas - .3
    for t in notes:
        L.append(n(maxw / 2, cur - .3, t, G, 15))
        cur -= .8
    return pic(L)


def _b(t, c=B):
    return ("b", t, c)


def _o(t, c=B):
    return ("o", t, c)


def _pt(o, deg, r):
    return (o[0] + r * _m.cos(_m.radians(deg)), o[1] + r * _m.sin(_m.radians(deg)))


def _contour(pts, c=B):
    return rf"\draw[{c},line width=1.1pt] " + "--".join(f"({x:.6f},{y:.6f})" for x, y in pts) + "--cycle;"


# ====================================================================== COURS
def cours_tr_polygones():
    TRX["cours_tr_polygones"] = {3: "triangle", 4: "quadrilatère", 5: "pentagone", 6: "hexagone"}
    return _rangees("Nommer un polygone", [[_b("3 côtés"), _o(FL), _b("triangle", G)], [_b("4 côtés"), _o(FL), _b("quadrilatère", G)],
                                           [_b("5 côtés"), _o(FL), _b("pentagone", G)], [_b("6 côtés"), _o(FL), _b("hexagone", G)]],
                    ["Autant de sommets que de côtés"])


def cours_tr_angles():
    ouvertures = [(35, "aigu"), (90, "droit"), (140, "obtus")]
    sommets = [(0, 0), (3.4, 0), (7.8, 0)]
    TRX["cours_tr_angles"] = [o for o, _ in ouvertures]
    L = [n(4.6, 3.0, "Trois angles", B, 16)]
    for (o, mot), s in zip(ouvertures, sommets):
        a, b = _pt(s, 0, 2.0), _pt(s, o, 2.0)
        L += [line(*s, *a, B), line(*s, *b, B)]
        if o == 90:
            L += right_mark(s, a, b)
        L.append(n(s[0] + (0.9 if o < 120 else -0.4), -0.75, "angle " + mot, G, 15))
    return pic(L)


def cours_tr_equerre():
    TRX["cours_tr_equerre"] = ("aigu", "droit", "obtus")
    return _rangees("Comparer au coin de l'équerre", [[_b("plus fermé"), _o(FL), _b("angle aigu", G)], [_b("juste le coin"), _o(FL), _b("angle droit", G)],
                                                     [_b("plus ouvert"), _o(FL), _b("angle obtus", G)]])


def cours_tr_triangle():
    s = .6
    R, S, T = (0, 0), (6 * s, 0), (0, 4 * s)
    assert abs((S[0] - R[0]) * (T[0] - R[0]) + (S[1] - R[1]) * (T[1] - R[1])) < 1e-12
    TRX["cours_tr_triangle"] = (6, 4)
    L = [n(1.8, 3.3, "Triangle RST rectangle en R", B, 16), _contour([R, S, T])] + right_mark(R, S, T)
    L += [n(-0.35, -0.35, "R", B, 16), n(S[0] + 0.35, -0.35, "S", B, 16), n(-0.35, T[1] + 0.3, "T", B, 16),
          n(S[0] / 2, -0.5, "6 cm", B, 15), n(-0.9, T[1] / 2, "4 cm", B, 15)]
    return pic(L)


def cours_tr_diagonales():
    K, Lp, M, N = (-2.5, 0), (0, -1.5), (2.5, 0), (0, 1.5)
    TRX["cours_tr_diagonales"] = ("[KM]", "[LN]")
    L = [n(0, 2.5, "Les diagonales du losange KLMN", B, 16), _contour([K, Lp, M, N]), line(*K, *M, G), line(*Lp, *N, G)]
    L += [n(-2.9, 0, "K", B, 16), n(0, -1.9, "L", B, 16), n(2.9, 0, "M", B, 16), n(0, 1.9, "N", B, 16),
          n(0, -2.7, "[KM] et [LN] relient les sommets opposés", G, 15)]
    return pic(L)


def cours_tr_cercle():
    r = 2.2
    TRX["cours_tr_cercle"] = (2, 2 * 2)
    L = [n(0, 3.0, "Centre, rayon et diamètre", B, 16), rf"\draw[{B},line width=1.1pt] (0,0) circle ({r});",
         line(-r, 0, r, 0, G), rf"\fill[{B}] (0,0) circle (.06);",
         n(0, -0.45, "P", B, 16), n(r + 0.4, 0, "M", B, 16), n(-r - 0.4, 0, "N", B, 16), n(r / 2, 0.5, "rayon", B, 14),
         n(0, -3.0, "Diamètre [MN] : deux rayons", G, 15)]
    return pic(L)


def cours_tr_disque():
    r = 1.6
    TRX["cours_tr_disque"] = ("cercle", "disque")
    L = [n(2.6, 2.4, "Cercle ou disque ?", B, 16), rf"\draw[{B},line width=1.1pt] (0,0) circle ({r});",
         rf"\draw[{G},fill={G}!20,line width=1.1pt] (5.2,0) circle ({r});",
         n(0, -2.1, "cercle", B, 15), n(5.2, -2.1, "disque", G, 15), n(2.6, -2.9, "Disque : contour et intérieur", G, 15)]
    return pic(L)


def cours_tr_ouvert():
    ferme = [(0, 0), (2.6, -0.2), (3.0, 1.8), (0.6, 2.2)]
    ouvert = [(5.0, 0), (7.6, -0.2), (8.0, 1.8), (5.6, 2.2)]
    TRX["cours_tr_ouvert"] = (len(ferme), len(ouvert) - 1)
    L = [n(4.0, 3.1, "Fermé ou ouvert ?", B, 16), _contour(ferme)]
    L.append(rf"\draw[{B},line width=1.1pt] " + "--".join(f"({x:.6f},{y:.6f})" for x, y in ouvert) + ";")
    L += [n(1.5, -0.8, "polygone", G, 15), n(6.5, -0.8, "ligne ouverte", B, 15)]
    return pic(L)


# ================================================================== CORRIGÉS
def tr4887_q1_corrige():
    TRX["4887_q1"] = "carré"
    return _rangees("Reconnaître A", [[_b("4 côtés égaux", G), _b("4 angles droits", G)]], ["A est un carré"])


def tr4887_q2_corrige():
    TRX["4887_q2"] = "rectangle"
    return _rangees("Reconnaître B", [[_b("4 angles droits", G)], [_b("côtés opposés égaux", G)]], ["B est un rectangle"])


def tr4888_q1_corrige():
    TRX["4888_q1"] = (5, "pentagone")
    return _rangees("Faire le tour de P", [[_b("5 côtés"), _b("5 sommets")], [_o(FL), _b("pentagone", G)]])


def tr4889_q1_corrige():
    TRX["4889_q1"] = "aigu"
    return _rangees("L'angle A", [[_b("A"), _o("plus fermé que l'équerre")], [_o(FL), _b("angle aigu", G)]])


def tr4889_q2_corrige():
    TRX["4889_q2"] = "droit"
    return _rangees("L'angle B", [[_b("B"), _o("comme le coin de l'équerre")], [_o(FL), _b("angle droit", G)]], ["On code un petit carré"])


def tr4890_q1_corrige():
    TRX["4890_q1"] = "équerre"
    return _rangees("Placer l'équerre", [[_b("coin droit sur A")], [_b("un bord le long de [AB]")], [_o(FL), _b("direction de [AC]", G)]])


def tr4890_q3_corrige():
    TRX["4890_q3"] = (("[AB]", "[BC]", "[CA]"), ("A", "B", "C"))
    return _rangees("Nommer les éléments", [[_b("côtés : [AB], [BC], [CA]", G)], [_b("sommets : A, B, C", G)]], ["Angle droit codé en A"])


def tr4891_q2_corrige():
    TRX["4891_q2"] = "rectangle"
    return _rangees("Aussi un rectangle", [[_b("4 angles droits"), _o(FL), _b("rectangle", G)]])


def tr4892_q1_corrige():
    TRX["4892_q1"] = (("A", "C"), ("B", "D"))
    return _rangees("Les sommets opposés", [[_b("A et C", G), _b("B et D", G)]], ["Opposés, pas voisins"])


def tr4892_q3_corrige():
    TRX["4892_q3"] = "côté"
    return _rangees("[AB] : côté ou diagonale ?", [[_b("[AB]"), _o("A et B sont voisins")], [_o(FL), _b("un côté, pas une diagonale", G)]])


def tr4893_q1_corrige():
    TRX["4893_q1"] = (6, 4)
    return _rangees("Les côtés opposés", [[_b("AB et CD : 6 cm", G)], [_b("BC et DA : 4 cm", G)]], ["Côtés opposés de même longueur"])


def tr4893_q2_corrige():
    TRX["4893_q2"] = "angles"
    return _rangees("Ce qui manque", [[_b("les longueurs"), _o("ne disent rien des angles")], [_o(FL), _b("vérifier les 4 angles", G)]])


def tr4894_q1_corrige():
    TRX["4894_q1"] = ("cercle", "disque")
    return _rangees("Cercle ou disque ?", [[_b("figure 1 : le contour"), _o(FL), _b("cercle", G)], [_b("figure 2 : intérieur colorié"), _o(FL), _b("disque", G)]])


def tr4894_q2_corrige():
    TRX["4894_q2"] = ("O", "[OA]")
    return _rangees("Le centre et le rayon", [[_b("O : le centre", G)], [_b("[OA] : un rayon", G)]], ["[OA] relie le centre au cercle"])


def tr4895_q2_corrige():
    TRX["4895_q2"] = 4
    return _rangees("Vérifier les angles", [[_b("équerre aux 4 sommets")], [_o(FL), _b("4 angles droits", G)]], ["Tourner ne change pas les angles"])


NOUVELLES = ("cours_tr_polygones", "cours_tr_angles", "cours_tr_equerre", "cours_tr_triangle", "cours_tr_diagonales", "cours_tr_cercle",
             "cours_tr_disque", "cours_tr_ouvert",
             "tr4887_q1_corrige", "tr4887_q2_corrige", "tr4888_q1_corrige", "tr4889_q1_corrige", "tr4889_q2_corrige",
             "tr4890_q1_corrige", "tr4890_q3_corrige", "tr4891_q2_corrige", "tr4892_q1_corrige", "tr4892_q3_corrige",
             "tr4893_q1_corrige", "tr4893_q2_corrige", "tr4894_q1_corrige", "tr4894_q2_corrige", "tr4895_q2_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
