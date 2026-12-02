# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (n(), line(), rect(), pic(),
right_mark(), grid(), B, G du chapitre). Aucune n'appelle poly(), record() ni les constructions du chapitre : elles
n'entrent ni dans POLYS ni dans SPECS, que verif_365_origine contrôle. Les nombres sont recalculés ici (TRX) à partir
des données des énoncés (POLYS et SPECS des figures d'origine) et recontrôlés dans verif_transition_365.py."""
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


def _pt(x, y, c=B):
    return rf"\fill[{c}] ({x:.6f},{y:.6f}) circle (.07);"


# ====================================================================== COURS
def cours_tr_outils():
    TRX["cours_tr_outils"] = ("règle", "équerre", "compas")
    return _rangees("Trois instruments", [[_b("règle"), _o(FL), _b("tracer droit et mesurer", G)], [_b("équerre"), _o(FL), _b("angle droit", G)],
                                         [_b("compas"), _o(FL), _b("cercle et report de longueur", G)]])


def cours_tr_regle():
    L = [n(3.0, 2.0, "Mesurer avec la règle", B, 16), rect(-0.4, -1.4, 6.8, 1.0, B)]
    for k in range(7):
        L += [line(k, -0.4, k, -0.75, B), n(k, -1.05, str(k), B, 12)]
    L += [line(0, 0, 5, 0, B), _pt(0, 0), _pt(5, 0), n(0, 0.45, "E", B, 15), n(5, 0.45, "F", B, 15),
          n(3.0, -2.0, "Zéro sur E : EF mesure 5 cm", G, 15)]
    TRX["cours_tr_regle"] = 5 - 0
    return pic(L)


def cours_tr_droite():
    L = [n(2.0, 2.6, "Segment ou droite ?", B, 16), line(0, 1.6, 4, 1.6, B), _pt(0, 1.6), _pt(4, 1.6),
         n(-0.4, 2.0, "E", B, 15), n(4.4, 2.0, "F", B, 15), n(2.0, 0.95, "segment [EF] : deux extrémités", B, 15),
         line(-1.5, -0.2, 5.5, -0.2, G), _pt(0, -0.2), _pt(4, -0.2), n(-0.2, 0.2, "E", B, 15), n(4.2, 0.2, "F", B, 15),
         n(2.0, -0.85, "droite : elle continue des deux côtés", G, 15)]
    TRX["cours_tr_droite"] = ("segment", "droite")
    return pic(L)


def cours_tr_milieu():
    TRX["cours_tr_milieu"] = 4
    return _rangees("Placer un milieu", [[_b("1. mesurer"), _o(FL), _b("2. prendre la moitié")], [_b("3. placer le point")], [_o(FL), _b("4. vérifier l'autre moitié", G)]])


def cours_tr_compas():
    TRX["cours_tr_compas"] = 3
    return _rangees("Tracer un cercle", [[_b("1. ouverture : le rayon")], [_b("2. pointe sèche sur le centre")], [_b("3. un tour sans serrer ni écarter", G)]])


def cours_tr_diametre():
    r = 1.8
    L = [n(0, 2.7, "Rayon et diamètre", B, 16), rf"\draw[{B},line width=1.1pt] (0,0) circle ({r});", line(-r, 0, r, 0, G),
         _pt(0, 0), _pt(-r, 0, G), _pt(r, 0, G), n(0, -0.45, "K", B, 15), n(-r - 0.4, 0, "R", G, 15), n(r + 0.4, 0, "S", G, 15),
         n(-r / 2, 0.4, "5 cm", B, 14), n(r / 2, 0.4, "5 cm", B, 14), n(0, -2.6, "[RS] passe par K : 10 cm", G, 15)]
    TRX["cours_tr_diametre"] = (5, 5 + 5)
    return pic(L)


def cours_tr_equerre():
    E, F, H = (0, 0), (4, 0), (0, 2.6)
    L = [n(2.0, 3.4, "Construire un angle droit", B, 16),
         r"\draw[otRule,line width=2.2pt] (0,0)--(1.6,0)--(0,2.2)--cycle;",
         line(*E, *F, B), line(*E, *H, G)] + right_mark(E, F, H)
    L += [_pt(*E), _pt(*F), n(-0.4, -0.35, "E", B, 15), n(4.3, -0.35, "F", B, 15),
          n(2.0, -1.0, "Coin de l'équerre en E, un bord sur [EF]", G, 14)]
    TRX["cours_tr_equerre"] = (F[0] - E[0]) * (H[0] - E[0]) + (F[1] - E[1]) * (H[1] - E[1])
    return pic(L)


def cours_tr_quadrillage():
    L = [n(3.0, 3.8, "Compter les carreaux", B, 16)] + grid(0, 0, False, 3)
    P, Q = (1, 1), (4, 2)
    L += [line(*P, *Q, B, "line width=1.6pt"), _pt(*P), _pt(*Q), n(0.6, 1.4, "U", B, 15), n(4.4, 2.4, "V", B, 15),
          n(3.0, -0.6, "De U à V : 3 à droite, 1 en haut", G, 15)]
    TRX["cours_tr_quadrillage"] = (Q[0] - P[0], Q[1] - P[1])
    return pic(L)


# ================================================================== CORRIGÉS
def tr4896_q1_corrige():
    TRX["4896_q1"] = 8
    return _rangees("Tracer [AB]", [[_b("zéro de la règle sur A")], [_o(FL), _b("B devant la graduation 8 cm", G)]])


def tr4896_q2_corrige():
    TRX["4896_q2"] = (4, 4)
    return _rangees("Le milieu M", [[_b("8 cm"), _o("partagé en deux"), _o(FL), _b("4 cm et 4 cm", G)]], ["AM : 4 cm ; MB : 4 cm"])


def tr4897_q1_corrige():
    TRX["4897_q1"] = 3
    return _rangees("Régler le compas", [[_b("pointe sèche sur O"), _b("mine sur A")], [_o(FL), _b("ouverture : 3 cm", G)]])


def tr4897_q2_corrige():
    TRX["4897_q2"] = "un tour"
    return _rangees("Tracer le cercle", [[_b("tourner d'un tour")], [_o(FL), _b("sans changer l'ouverture", G)]])


def tr4898_q1_corrige():
    TRX["4898_q1"] = "B"
    return _rangees("Placer B", [[_b("droite passant par A et O")], [_o(FL), _b("B sur le cercle, après O", G)]])


def tr4898_q2_corrige():
    TRX["4898_q2"] = (3, 3, 3 + 3)
    return _rangees("Le diamètre", [[_b("AO : 3 cm"), _b("OB : 3 cm")], [_o(FL), _b("AB : 6 cm", G)]])


def tr4899_q1_corrige():
    TRX["4899_q1"] = 3
    return _rangees("Construire [AD]", [[_b("équerre en A, un bord sur [AB]")], [_o(FL), _b("AD : 3 cm", G)]])


def tr4899_q2_corrige():
    TRX["4899_q2"] = 3
    return _rangees("Fermer le rectangle", [[_b("équerre en B"), _o(FL), _b("BC : 3 cm", G)], [_b("relier C à D", G)]])


def tr4900_q1_corrige():
    TRX["4900_q1"] = 6
    return _rangees("Construire [AD]", [[_b("angle droit en A")], [_o(FL), _b("AD : 6 cm", G)]])


def tr4901_q1_corrige():
    TRX["4901_q1"] = 10
    return _rangees("La direction de [AC]", [[_b("AB : 10 cm")], [_o(FL), _b("équerre en A", G)]])


def tr4901_q2_corrige():
    TRX["4901_q2"] = 4
    return _rangees("Placer C", [[_b("AC : 4 cm", G)], [_b("relier C à B", G)]])


def tr4902_q2_corrige():
    TRX["4902_q2"] = ("A", 4)
    return _rangees("Le cercle", [[_b("pointe sèche en A", G)], [_b("ouverture : 4 cm", G)]])


def tr4903_q1_corrige():
    A, Bp, Cp, _ = POLYS["ex4903_enonce"][0]["points"]
    d1, d2 = (round(Bp[0] - A[0]), round(Bp[1] - A[1])), (round(Cp[0] - Bp[0]), round(Cp[1] - Bp[1]))
    assert d1 == (2, 1) and d2 == (-1, 2)
    TRX["4903_q1"] = (d1, d2)
    return _rangees("Compter les carreaux", [[_b("A"), _o(FL), _b("B"), _o(": 2 à droite, 1 en haut", G)],
                                             [_b("B"), _o(FL), _b("C"), _o(": 1 à gauche, 2 en haut", G)]])


def tr4904_q1_corrige():
    p = SPECS["ex4904_enonce"]["points"]
    assert p[3][1] - p[0][1] == 2 and p[2][1] - p[1][1] == 2
    TRX["4904_q1"] = (p[3][1] - p[0][1], p[2][1] - p[1][1])
    return _rangees("Le rectangle", [[_b("D : 2 espaces au-dessus de A", G)], [_b("C : 2 espaces au-dessus de B", G)]], ["Fermer ABCD"])


def tr4904_q2_corrige():
    TRX["4904_q2"] = ("[DP]", "[PC]", "[DC]")
    return _rangees("Le toit", [[_b("ajouter [DP] et [PC]", G)], [_b("côté commun : [DC]", G)]])


NOUVELLES = ("cours_tr_outils", "cours_tr_regle", "cours_tr_droite", "cours_tr_milieu", "cours_tr_compas", "cours_tr_diametre",
             "cours_tr_equerre", "cours_tr_quadrillage",
             "tr4896_q1_corrige", "tr4896_q2_corrige", "tr4897_q1_corrige", "tr4897_q2_corrige", "tr4898_q1_corrige",
             "tr4898_q2_corrige", "tr4899_q1_corrige", "tr4899_q2_corrige", "tr4900_q1_corrige", "tr4901_q1_corrige",
             "tr4901_q2_corrige", "tr4902_q2_corrige", "tr4903_q1_corrige", "tr4904_q1_corrige", "tr4904_q2_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
