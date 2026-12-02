# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), n(), rect(),
calculation(), decomp_rangs(), encadre_m(), B, G du chapitre). Produits et retenues recalculés ici (TRX),
recontrôlés dans verif_transition_344.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}
O = "otOrange"
X = r"$\times$"


def _vis(t):
    return t.replace(X, "x").replace("$-$", "-").replace(r"$\rightarrow$", ">")


def _rangees(titre, rows, notes=()):
    """Rangées de cases ('b', texte, couleur) et de mots ('o', texte, couleur), lues de gauche à droite."""
    L, maxw = [], 0
    for i, row in enumerate(rows):
        y, x = -i * 1.15, 0
        for kind, t, c in row:
            w = len(_vis(t)) * .24 + (.6 if kind == "b" else .25)
            if kind == "b":
                L += [rect(x, y, w, .75, c), n(x + w / 2, y + .375, t, c, 16)]
            else:
                L.append(n(x + w / 2, y + .375, t, c, 16))
            x += w + .2
        maxw = max(maxw, x)
    L.insert(0, n(maxw / 2, 1.45, titre, B, 17))
    for k, t in enumerate(notes):
        L.append(n(maxw / 2, -len(rows) * 1.15 + .3 - k * .7, t, G, 15))
    return pic(L)


def _b(t, c=G):
    return ("b", t, c)


# ====================================================================== COURS
def cours_tr_214_4():
    TRX["cours_tr_214_4"] = 214 * 4
    return calculation(214, 4, "complet")


def cours_tr_rangs312():
    TRX["cours_tr_rangs312"] = (900, 30, 6, 312 * 3)
    return decomp_rangs(312, 3)


def cours_tr_encadre():
    TRX["cours_tr_encadre"] = (300 * 4, 325 * 4, 400 * 4)
    return encadre_m(325, 4)


def cours_tr_406_3():
    TRX["cours_tr_406_3"] = 406 * 3
    return calculation(406, 3, "complet")


# ================================================================== CORRIGÉS
def tr4707_q1_corrige():
    TRX["4707_q1"] = str(123)[-1]
    L = [n(2.25, 1.6, "Placer le facteur 3", B, 17)] + [n(j * 1.5, .8, c, B, 16) for j, c in enumerate("MCDU")]
    for j, d in [(1, "1"), (2, "2"), (3, "3")]:
        L.append(n(j * 1.5, 0, d, B, 22))
    L += [n(-.6, -1.1, X, B, 22), rect(4.05, -1.5, .9, .8, G), n(4.5, -1.1, "3", G, 22),
          n(2.25, -2.3, "Le 3 se place sous les unités", G, 16)]
    return pic(L)


def tr4708_q3_corrige():
    TRX["4708_q3"] = (7 * 4, 4 * 4 + 2, 2 * 4 + 1)
    return _rangees("Les deux retenues", [[_b(f"4 {X} 7 = 28", B), ("o", "retenue : 2 dizaines", G)],
                                          [_b(f"4 {X} 4 + 2 = 18", B), ("o", "retenue : 1 centaine", G)]])


def tr4709_q3_corrige():
    TRX["4709_q3"] = (3 * 4 + 3, 386 * 4)
    return _rangees("Les milliers apparaissent", [[_b(f"3 {X} 4 + 3 = 15 centaines", B)],
                                                  [_b("1 millier et 5 centaines")]], ["On écrit 1 en M et 5 en C"])


def tr4710_q1_corrige():
    TRX["4710_q1"] = (507, 57)
    return _rangees("Le zéro de 507", [[_b("507"), ("o", "5 C, 0 D, 7 U", G)], [_b("57", O), ("o", "5 D, 7 U : autre nombre", O)]])


def tr4710_q3_corrige():
    TRX["4710_q3"] = 507 * 6
    return _rangees("La lecture de Noé", [[_b("342", O), ("o", "il manque un rang", O)], [_b("3 042"), ("o", "0 centaine gardé", G)]])


def tr4711_q2_corrige():
    TRX["4711_q2"] = (875 * 4, 875 * 4 * 2)
    return _rangees("Vérifier en doublant", [[_b(f"875 {X} 4 = 3 500", B)], [_b("3 500 + 3 500 = 7 000")]],
                    ["Les rangs C, D et U sont à zéro"])


def tr4711_q3_corrige():
    TRX["4711_q3"] = (875 * 8, 876 * 8)
    return _rangees("Un de plus au départ", [[_b("7 000", B), ("o", "+ 8", G), ("o", r"$\rightarrow$", B), _b("7 008")]],
                    [f"876 {X} 8 : un groupe de 8 en plus"])


def tr4712_q3_corrige():
    TRX["4712_q3"] = 40 * 5
    return _rangees("Sans poser", [[_b(f"4 {X} 5 = 20 dizaines"), ("o", r"$\rightarrow$", B), _b("200")]])


def tr4713_q3_corrige():
    TRX["4713_q3"] = 248 * 6 + 12
    return _rangees("Ajouter les étiquettes isolées", [[_b("1 488", B), ("o", "+ 12", G), ("o", r"$\rightarrow$", B), _b("1 500")]])


NOUVELLES = ("cours_tr_214_4", "cours_tr_rangs312", "cours_tr_encadre", "cours_tr_406_3",
             "tr4707_q1_corrige", "tr4708_q3_corrige", "tr4709_q3_corrige", "tr4710_q1_corrige", "tr4710_q3_corrige",
             "tr4711_q2_corrige", "tr4711_q3_corrige", "tr4712_q3_corrige", "tr4713_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
