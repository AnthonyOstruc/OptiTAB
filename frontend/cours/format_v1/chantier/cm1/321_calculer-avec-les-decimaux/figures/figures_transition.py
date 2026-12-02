# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), rect(),
number(), X, slide2(), bead_fig(), B, G du chapitre). Calculs faits en centièmes entiers (TRX), recontrôlés dans
verif_transition_321.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}
_O = "otOrange!85!black"


def _s(t):
    return r"\small " + t


def _c(n):
    """Écriture à virgule d'un nombre de centièmes, sans zéro final inutile."""
    e, r = divmod(n, 100)
    if r == 0:
        return str(e)
    return f"{e}{{,}}{r // 10}" if r % 10 == 0 else f"{e}{{,}}{r:02d}"


def _pose(lignes, op, resultat, retenues=(), titre="Aligner les mêmes rangs", legende=None, facteur=None):
    """Opération posée : lignes = nombres '56.75' ; facteur = multiplicateur entier pour un produit."""
    n = len(lignes) + (1 if facteur else 0)
    y0 = .75 * (n - 1)
    L = [node(2., y0 + 1.85, titre)]
    if not facteur:
        for k, x in X.items():
            L.append(node(x, y0 + 1.15, k))
    for i, a in enumerate(lignes):
        L += number(a, y0 - i * .75)
    if facteur:
        L.append(node(X["c"], 0, "$" + facteur + "$"))
    L += [node(-.65, 0, "$" + op + "$"), line(-.15, -.42, 4.35, -.42)]
    L += number(resultat, -1., G)
    for col, d in retenues:
        L.append(node(X[col], y0 + .6, _s("$" + d + "$"), G))
    if legende:
        L.append(node(2., -1.85, legende, G))
    return pic(L)


def _flux(titre, valeurs, ops, legende, couleurs=None):
    L = [node(1.9 * (len(valeurs) - 1) / 2 + .65, 1.3, titre)]
    for j, v in enumerate(valeurs):
        x = j * 1.9
        c = couleurs[j] if couleurs else (B if j == 0 else G)
        L += [rect(x, -.35, 1.3, .7, c), node(x + .65, 0, f"${v}$", c)]
        if j < len(valeurs) - 1:
            L += [line(x + 1.4, 0, x + 1.8, 0, B, "->"), node(x + 1.6, .6, _s(ops[j]), G)]
    L.append(node(1.9 * (len(valeurs) - 1) / 2 + .65, -1.0, legende, G))
    return L


def _barre(titre, parts, total, legende, u):
    """Barre découpée : parts = (centièmes, texte, couleur, remplie)."""
    L = [node(u * total / 200, 1.55, titre), line(0, 1.05, u * total / 100, 1.05), line(0, .95, 0, 1.15),
         line(u * total / 100, .95, u * total / 100, 1.15)]
    x = 0
    for v, t, c, plein in parts:
        w = u * v / 100
        L += [rect(x, -.35, w, .7, c, plein), node(x + w / 2, 0 if w > .8 else .62, _s(t), c)]
        x += w
    L.append(node(u * total / 200, -.95, legende, G))
    return L


# ====================================================================== COURS
def cours_tr_estimer():
    TRX["cours_tr_estimer"] = (345 * 6, 350 * 6)
    L = [node(2.8, 1.4, "Estimer pour contrôler")]
    L += [line(0, 0, 5.85, 0, B, "->")]
    for k in range(7):
        x = k * 5.6 / 6
        L += [line(x, -.1, x, .1), node(x, -.45, f"${18 + k}$")]
    for v, t, c, dy in [(2070, "$20{,}7$", G, .5), (2100, "$21$", _O, .5)]:
        x = (v / 100 - 18) * 5.6 / 6
        L += [rf"\fill[{c}] ({x:.4f},0) circle (2.4pt);", node(x + (-.25 if c == G else .2), dy, t, c)]
    L.append(node(2.8, -1.1, r"$3{,}45\times6=20{,}7$, proche de $3{,}5\times6=21$", G))
    return pic(L)


def cours_tr_complement():
    TRX["cours_tr_complement"] = (800 - 720) + (1000 - 800)
    return pic(_flux("Compléter jusqu'à 10 par paliers", ["7{,}2", "8", "10"], ["+0,8", "+2"],
                     r"$0{,}8+2=2{,}8$, donc $7{,}2+2{,}8=10$"))


# ================================================================== CORRIGÉS
def tr4424_q2_corrige():
    TRX["4424_q2"] = (1425 + 3000, 34567 - 20000)
    L = _flux("Ajouter 3 dizaines", ["14{,}25", "44{,}25"], ["+30"], "")[:-1]
    L2 = [s.replace(f"({x:.6f}", f"({x:.6f}") for s in []]
    L += [node(.65 + 4.1, 1.3, "Retirer 2 centaines")]
    for j, (v, c) in enumerate([("345{,}67", B), ("145{,}67", G)]):
        x = 4.1 + j * 1.9
        L += [rect(x, -.35, 1.4, .7, c), node(x + .7, 0, f"${v}$", c)]
    L += [line(4.1 + 1.5, 0, 4.1 + 1.85, 0, B, "->"), node(4.1 + 1.68, .6, _s("−200"), G)]
    L.append(node(3.6, -1.0, r"$14{,}25+30=44{,}25$ ; $345{,}67-200=145{,}67$", G))
    return pic(L)


def tr4424_q3_corrige():
    TRX["4424_q3"] = (534 + 20, 45 - 3)
    return bead_fig([5, 3, 4], 1, 2, r"$5{,}34+0{,}2=5{,}54$")


def tr4422_q3_corrige():
    TRX["4422_q3"] = 5675 + 23400 + 80
    return _pose(["56.75", "234.00", "0.80"], "+", "291.55", [("U", "1"), ("D", "1")],
                 legende=r"Estimation : $57+234+1=292$")


def tr4423_q3_corrige():
    TRX["4423_q3"] = (800 - 235, 565 + 235)
    return _pose(["8.00", "2.35"], "-", "5.65", [("U", "7"), ("d", "9"), ("c", "10")], titre="Échanger, puis retirer",
                 legende=r"Contrôle : $5{,}65+2{,}35=8$")


def tr4425_q2_corrige():
    TRX["4425_q2"] = (4520 // 10, 60 // 10)
    return slide2({"D": "4", "U": "5", "d": "2"}, {"U": "4", "d": "5", "c": "2"}, 1, r"$45{,}2\div10=4{,}52$", "Diviser par 10")


def tr4425_q3_corrige():
    TRX["4425_q3"] = 370 * 10
    return slide2({"U": "3", "d": "7"}, {"D": "3", "U": "7", "d": "0"}, -1, r"$3{,}7\times10=37$, et non $3{,}70$",
                  "Multiplier par 10")


def tr4428_q3_corrige():
    TRX["4428_q3"] = (1730 * 8, 17 * 8)
    return _pose(["17.3"], r"\times", "138.4", [("U", "2"), ("D", "5")], titre="Huit fois 17,3 km", facteur="8",
                 legende=r"Estimation : $8\times17=136$")


def tr4427_q2_corrige():
    TRX["4427_q2"] = (260 + 40, 300 + 485)
    L = _barre("Regrouper 2,6 et 0,4", [(260, "2,6", B, False), (40, "0,4", G, True), (485, "4,85", B, False)], 785,
               r"$2{,}6+0{,}4=3$, puis $3+4{,}85=7{,}85$", .7)
    return pic(L)


def tr4427_q3_corrige():
    TRX["4427_q3"] = ((480 - 476) + (500 - 480), 175 + 25 + 360)
    return pic(_flux("Compléter 4,76 jusqu'à 5", ["4{,}76", "4{,}8", "5"], ["+0,04", "+0,2"],
                     r"$0{,}04+0{,}2=0{,}24$ ; et $1{,}75+0{,}25+3{,}6=5{,}6$"))


def tr4431_q3_corrige():
    TRX["4431_q3"] = (745 + 355, 1000 - 745)
    u = .5
    L = [node(2.75, 1.4, "Reconstituer la somme payée")]
    L += [rect(0, 0, 7.45 * u, .6), node(7.45 * u / 2, .3, _s("7,45")), rect(7.45 * u, 0, 3.55 * u, .6, _O, True),
          node(7.45 * u + 3.55 * u / 2, .3, _s("3,55"), _O), node(11 * u + .45, .3, _s("11"), _O)]
    L += [rect(0, -.9, 10 * u, .6, G, True), node(5 * u, -.6, _s("billet de 10"), G)]
    L.append(node(2.75, -1.55, r"$7{,}45+3{,}55=11$ : trop ; la monnaie est $2{,}55$ €", G))
    return pic(L)


def tr4435_q3_corrige():
    TRX["4435_q3"] = (275 - 3 * 90, 3 * 90 + 5)
    u = 5.6 / 2.75
    L = [node(2.8, 1.6, "Ruban entier : 2,75 m"), line(0, 1.05, 5.6, 1.05), line(0, .95, 0, 1.15), line(5.6, .95, 5.6, 1.15)]
    for j in range(3):
        L += [rect(j * .9 * u, -.35, .9 * u, .7), node(j * .9 * u + .45 * u, 0, _s("0,9 m"))]
    L += [rect(2.7 * u, -.35, .05 * u, .7, G, True), line(2.725 * u, -.45, 2.725 * u, -.8, G), node(2.725 * u - .2, -1.05, _s("0,05 m"), G)]
    L.append(node(2.8, -1.65, r"$3\times0{,}9=2{,}7$ ; $2{,}75-2{,}7=0{,}05$", G))
    return pic(L)


def tr4433_q3_corrige():
    TRX["4433_q3"] = (1000 - 450 - 270, 450 + 270 + 280)
    u = .55
    L = _barre("Objectif : 10 km", [(450, "4,5 km", B, False), (270, "2,7 km", B, False), (280, "2,8 km", G, True)],
               1000, "", u)[:-1]
    x = 0
    for v, t, c in [(450, "lundi", B), (270, "mardi", B), (280, "jour 3", G)]:
        L.append(node(x + u * v / 200, -.65, _s(t), c))
        x += u * v / 100
    L.append(node(2.75, -1.35, r"$10-7{,}2=2{,}8$ ; $4{,}5+2{,}7+2{,}8=10$", G))
    return pic(L)


def tr4436_q2_corrige():
    TRX["4436_q2"] = (245 * 3, 1000 - 735)
    return _pose(["2.45"], r"\times", "7.35", [("d", "1"), ("U", "1")], titre="Trois carnets", facteur="3",
                 legende=r"Monnaie : $10-7{,}35=2{,}65$ €")


NOUVELLES = ("cours_tr_estimer", "cours_tr_complement", "tr4424_q2_corrige", "tr4424_q3_corrige", "tr4422_q3_corrige",
             "tr4423_q3_corrige", "tr4425_q2_corrige", "tr4425_q3_corrige", "tr4428_q3_corrige", "tr4427_q2_corrige",
             "tr4427_q3_corrige", "tr4431_q3_corrige", "tr4435_q3_corrige", "tr4433_q3_corrige", "tr4436_q2_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
