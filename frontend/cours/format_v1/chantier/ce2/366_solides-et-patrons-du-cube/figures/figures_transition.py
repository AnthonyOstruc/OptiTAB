# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (n(), line(), rect(), pic(),
point(), project(), B, G du chapitre). Aucune n'appelle solid(), net() ni les constructions du chapitre : elles
n'entrent pas dans SPECS, que verif_366_origine contrôle. Les nombres des corrigés sont recalculés ici (TRX) à partir
des solides réellement dessinés dans les énoncés (SPECS) et recontrôlés dans verif_transition_366.py."""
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


def _spec(nom, kind):
    return next(a for a in SPECS[nom] if a["kind"] == kind)


# ====================================================================== COURS
CUBE_V = [(0, 0, 0), (3, 0, 0), (3, 3, 0), (0, 3, 0), (0, 0, 3), (3, 0, 3), (3, 3, 3), (0, 3, 3)]
CUBE_E = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
CUBE_H = {(2, 3), (0, 3), (3, 7)}


def cours_tr_vocabulaire():
    s = .9
    pp = [project(p, 0, 0, s) for p in CUBE_V]
    L = [n(2.0, 5.0, "Face, arête, sommet", B, 16)]
    f = [pp[i] for i in (0, 1, 5, 4)]
    L.append(rf"\fill[{G}!15] " + "--".join(f"({x:.6f},{y:.6f})" for x, y in f) + "--cycle;")
    for a, b in CUBE_E:
        hid = tuple(sorted((a, b))) in CUBE_H
        c = G if (a, b) == (0, 1) else B
        L.append(line(*pp[a], *pp[b], c, ("dashed" if hid else "") + ("line width=2pt" if (a, b) == (0, 1) else "")))
    L += [point(pp[6], G), n(pp[6][0] + 1.0, pp[6][1] + .1, "sommet", G, 15),
          n(0.7, 1.9, "face", G, 15),
          n((pp[0][0] + pp[1][0]) / 2, pp[0][1] - .45, "arête", G, 15)]
    TRX["cours_tr_vocabulaire"] = (len(CUBE_E), len(CUBE_V), len(CUBE_H))
    return pic(L)


def cours_tr_cache():
    TRX["cours_tr_cache"] = ("vue", "cachée")
    return _rangees("Lire le dessin d'un solide", [[_b("trait plein"), _o(FL), _b("arête vue", G)], [_b("pointillés"), _o(FL), _b("arête cachée", G)]],
                    ["Le solide reste entier"])


def cours_tr_familles():
    TRX["cours_tr_familles"] = (("cube", "pavé", "pyramide"), ("boule", "cylindre", "cône"))
    return _rangees("Deux familles de solides", [[_b("faces toutes planes")], [_o(FL), _b("cube, pavé, pyramide", G)],
                                                 [_b("une partie arrondie")], [_o(FL), _b("boule, cylindre, cône", G)]])


def cours_tr_cube_pave():
    TRX["cours_tr_cube_pave"] = ("carrés", "rectangles")
    return _rangees("Cube ou pavé ?", [[_b("cube"), _o(FL), _b("6 carrés identiques", G)], [_b("pavé"), _o(FL), _b("6 rectangles", G)]],
                    ["Faces opposées identiques", "Un cube est un pavé particulier"])


def cours_tr_pyramide():
    TRX["cours_tr_pyramide"] = ("base", "triangles", "sommet")
    return _rangees("Reconnaître une pyramide", [[_b("une base")], [_o(FL), _b("des triangles qui montent", G)], [_o(FL), _b("tous au même sommet", G)]])


def cours_tr_compter():
    TRX["cours_tr_compter"] = 3
    return _rangees("Compter sans oublier", [[_b("1. les arêtes du bas")], [_b("2. celles du haut")], [_b("3. celles qui montent")]],
                    ["On additionne les trois groupes"])


def cours_tr_patron():
    TRX["cours_tr_patron"] = 6
    return _rangees("Un patron du cube", [[_b("6 carrés identiques")], [_b("attachés par un côté entier")], [_o(FL), _b("pliés : un cube fermé", G)]])


ESCALIER = [(0, 1), (1, 1), (2, 1), (2, 0), (3, 0), (4, 0)]


def cours_tr_escalier():
    s = 1.1
    L = [n(2.75, 3.3, "Un patron en escalier", B, 16)]
    for k, (a, b) in enumerate(ESCALIER):
        L += [rect(a * s, b * s, s, s, B), n(a * s + s / 2, b * s + s / 2, str(k + 1), B, 15)]
    L.append(n(2.75, -0.6, "Se ferme : 6 faces différentes", G, 15))
    TRX["cours_tr_escalier"] = tuple(ESCALIER)
    return pic(L)


def cours_tr_conditions():
    TRX["cours_tr_conditions"] = 3
    return _rangees("Avant de dire « patron »", [[_b("6 carrés ?")], [_b("bien disposés ?")], [_b("pliage fermé, sans recouvrement ?")], [_o(FL), _b("patron du cube", G)]])


# ================================================================== CORRIGÉS
def tr4905_q1_corrige():
    TRX["4905_q1"] = (("A", "cube", "carrés"), ("B", "pavé", "rectangles"))
    return _rangees("A et B", [[_b("A : cube"), _o(FL), _b("faces carrées", G)], [_b("B : pavé"), _o(FL), _b("faces rectangulaires", G)]])


def tr4905_q2_corrige():
    TRX["4905_q2"] = (("C", "boule", 0), ("D", "cylindre", 2), ("E", "cône", 1))
    return _rangees("C, D et E", [[_b("C : boule"), _o(FL), _b("aucune base", G)], [_b("D : cylindre"), _o(FL), _b("2 disques", G)],
                                  [_b("E : cône"), _o(FL), _b("1 disque", G)]])


def tr4906_q2_corrige():
    cube = _spec("ex4906_enonce", "cube")
    bas = [e for e in cube["edges"] if all(cube["vertices"][k][2] == 0 for k in e)]
    haut = [e for e in cube["edges"] if all(cube["vertices"][k][2] > 0 for k in e)]
    montent = [e for e in cube["edges"] if e not in bas and e not in haut]
    TRX["4906_q2"] = (len(bas), len(haut), len(montent), len(cube["edges"]))
    return _rangees("Les arêtes en trois groupes", [[_b("4 en bas"), _o("+"), _b("4 en haut")], [_o("+"), _b("4 qui montent"), _o(FL), _b("12 arêtes", G)]])


def tr4907_q1_corrige():
    c, p = _spec("ex4907_enonce", "cube"), _spec("ex4907_enonce", "pave")
    TRX["4907_q1"] = [(len(a["faces"]), len(a["edges"]), len(a["vertices"])) for a in (c, p)]
    return _rangees("Les mêmes nombres", [[_b("cube"), _o(FL), _b("6 faces, 12 arêtes, 8 sommets", G)],
                                          [_b("pavé"), _o(FL), _b("6 faces, 12 arêtes, 8 sommets", G)]])


def tr4907_q2_corrige():
    TRX["4907_q2"] = "pas six carrés"
    return _rangees("Pourquoi B n'est pas un cube", [[_b("faces de B : des rectangles")], [_o(FL), _b("pas six carrés identiques", G)]],
                    ["Un pavé peut avoir deux faces carrées"])


def tr4908_q1_corrige():
    t = _spec("ex4908_enonce", "tetra")
    TRX["4908_q1"] = len(t["faces"])
    return _rangees("Les faces", [[_b("1 triangle de base")], [_o("+"), _b("3 triangles montants")], [_o(FL), _b("4 faces", G)]])


def tr4908_q2_corrige():
    t = _spec("ex4908_enonce", "tetra")
    TRX["4908_q2"] = (len(t["edges"]), len(t["vertices"]))
    return _rangees("Arêtes et sommets", [[_b("arêtes : 3 de base + 3 montantes"), _o(FL), _b("6", G)], [_b("sommets : 3 de base + la pointe"), _o(FL), _b("4", G)]])


def tr4909_q2_corrige():
    cube = _spec("ex4909_enonce", "cube")
    TRX["4909_q2"] = (len(cube["edges"]) - len(cube["hidden"]), len(cube["hidden"]))
    return _rangees("Deux groupes d'arêtes", [[_b("9 en traits pleins"), _o("+"), _b("3 en pointillés")], [_o(FL), _b("12 arêtes", G)]])


def tr4910_q1_corrige():
    TRX["4910_q1"] = (len(VALID), len(BAND))
    return _rangees("Compter les carrés", [[_b("A : 6 carrés"), _b("B : 6 carrés")], [_o(FL), _b("il faut aussi regarder la disposition", G)]])


def tr4910_q2_corrige():
    TRX["4910_q2"] = ("A", "B")
    return _rangees("Plier pour vérifier", [[_b("A"), _o(FL), _b("se ferme : un cube", G)], [_b("B"), _o(FL), _b("ne se ferme pas", G)]])


def tr4911_q1_corrige():
    p = _spec("ex4911_enonce", "pyramide")
    base = [e for e in p["edges"] if 4 not in e]
    TRX["4911_q1"] = (len(base), 4)
    return _rangees("La base carrée", [[_b("4 côtés"), _o(FL), _b("4 tiges", G)], [_b("4 coins"), _o(FL), _b("4 boules", G)]])


def tr4911_q2_corrige():
    p = _spec("ex4911_enonce", "pyramide")
    TRX["4911_q2"] = (len(p["edges"]), len(p["vertices"]))
    return _rangees("Avec la pointe", [[_b("tiges : 4 + 4"), _o(FL), _b("8", G)], [_b("boules : 4 + 1"), _o(FL), _b("5", G)]])


def tr4912_q1_corrige():
    TRX["4912_q1"] = (len(FIVE), 6)
    return _rangees("Compter les faces", [[_b("5 carrés"), _o("mais"), _b("6 faces au cube")], [_o(FL), _b("il en manque une", G)]])


def tr4912_q2_corrige():
    TRX["4912_q2"] = tuple(sorted(set(VALID) - set(FIVE)))
    return _rangees("Ajouter un carré", [[_b("au bout droit de la rangée de trois", G)], [_b("attaché par un côté entier", G)]])


def tr4913_q2_corrige():
    TRX["4913_q2"] = tuple(BLOCK)
    return _rangees("Plier le rectangle", [[_b("2 rangées de 3 carrés")], [_o(FL), _b("le cube ne se ferme pas", G)]], ["4 carrés se touchent au même coin"])


NOUVELLES = ("cours_tr_vocabulaire", "cours_tr_cache", "cours_tr_familles", "cours_tr_cube_pave", "cours_tr_pyramide", "cours_tr_compter",
             "cours_tr_patron", "cours_tr_escalier", "cours_tr_conditions",
             "tr4905_q1_corrige", "tr4905_q2_corrige", "tr4906_q2_corrige", "tr4907_q1_corrige", "tr4907_q2_corrige",
             "tr4908_q1_corrige", "tr4908_q2_corrige", "tr4909_q2_corrige", "tr4910_q1_corrige", "tr4910_q2_corrige",
             "tr4911_q1_corrige", "tr4911_q2_corrige", "tr4912_q1_corrige", "tr4912_q2_corrige", "tr4913_q2_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
