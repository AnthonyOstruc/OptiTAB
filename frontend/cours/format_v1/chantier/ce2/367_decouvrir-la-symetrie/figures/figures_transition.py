# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (02/12), exécutées à la fin de figures.py (n(), seg(), dot(), grid(), pic(),
U, B, G, O et les données des énoncés E1, E4, E5, E7, TRI du chapitre). Aucune n'appelle sym_figure(), points_figure(),
wrong_figure(), shape_axes() ni rec() : elles n'entrent pas dans SPECS, que verif_367_origine contrôle. Les distances
des corrigés sont recalculées ici (TRX) à partir des données des énoncés et recontrôlées dans verif_transition_367.py."""
TRX = {}
FL = r"$\rightarrow$"


def _vis(t):
    return t.replace(FL, ">").replace("$", "")


def _rect(x, y, w, h, c):
    return rf"\draw[{c},line width=.8pt] ({x:.6f},{y:.6f}) rectangle ({x + w:.6f},{y + h:.6f});"


def _rangees(titre, rows, notes=(), h=.8):
    L, maxw, pas = [], 0, h + .45
    for i, row in enumerate(rows):
        y, x = -i * pas, 0
        for kind, t, c in row:
            w = len(_vis(t)) * .25 + .6 if kind == "b" else len(_vis(t)) * .25 + .55
            if kind == "b":
                L += [_rect(x, y, w, h, c), n(x + w / 2, y + h / 2, t, c, 15)]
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


def _dist(p, axe):
    return abs(p[0] - axe[1]) if axe[0] == "v" else abs(p[1] - axe[1])


# ====================================================================== COURS
def cours_tr_pli():
    TRX["cours_tr_pli"] = "pli"
    return _rangees("L'axe de symétrie", [[_b("plier le long de l'axe")], [_o(FL), _b("les deux moitiés se recouvrent", G)]], ["L'axe est la ligne du pli"])


def cours_tr_tester():
    TRX["cours_tr_tester"] = ("axe", "pas un axe")
    return _rangees("Tester un pli", [[_b("1. plier sur la ligne")], [_b("2. tout se recouvre ?")], [_b("oui : c'est un axe", G)], [_b("non : ce n'est pas un axe")]])


LETTRES = {"T": [(0, 2), (1, 2), (2, 2), (1, 1), (1, 0)],
           "E": [(0, 0), (0, 1), (0, 2), (0, 3), (0, 4), (1, 0), (1, 2), (1, 4)],
           "L": [(0, 0), (0, 1), (0, 2), (1, 0)]}


def cours_tr_lettres():
    s = .6
    L = [n(3.4, 3.9, "Des lettres et leurs axes", B, 16)]
    places = {"T": (0, "vertical", ("v", 1.5)), "E": (3.0, "horizontal", ("h", 2.5)), "L": (5.7, "aucun axe", None)}
    for lettre, (ox, legende, axe) in places.items():
        cells = LETTRES[lettre]
        for a, b in cells:
            L.append(rf"\fill[{B}!15] ({ox + a * s:.6f},{b * s:.6f}) rectangle ({ox + (a + 1) * s:.6f},{(b + 1) * s:.6f});")
            L.append(_rect(ox + a * s, b * s, s, s, B))
        larg = (max(a for a, _ in cells) + 1) * s
        if axe and axe[0] == "v":
            L.append(rf"\draw[{O},line width=1.6pt] ({ox + axe[1] * s:.6f},{-0.3:.6f})--({ox + axe[1] * s:.6f},{3 * s + .3:.6f});")
        elif axe:
            L.append(rf"\draw[{O},line width=1.6pt] ({ox - .3:.6f},{axe[1] * s:.6f})--({ox + larg + .3:.6f},{axe[1] * s:.6f});")
        L.append(n(ox + larg / 2, -0.75, legende, G, 15))
    TRX["cours_tr_lettres"] = {k: v[2] for k, v in places.items()}
    return pic(L)


def cours_tr_reporter():
    TRX["cours_tr_reporter"] = ("ligne", "colonne")
    return _rangees("Reporter un point", [[_b("axe vertical"), _o(FL), _b("même ligne", G)], [_b("axe horizontal"), _o(FL), _b("même colonne", G)]],
                    ["Même nombre de carreaux, de l'autre côté"])


def cours_tr_intervalles():
    axe, K = ("v", 5), (1, 1)
    Kp = (2 * axe[1] - K[0], K[1])
    L = [n(U * 5, U * 2 + 1.0, "Compter les carreaux jusqu'à l'axe", B, 16)] + grid(10, 2)
    L += [seg((5, -.5), (5, 2.5), O, w=2), dot(K), dot(Kp, G), n(U * .5, U * 1.5, "K", B, 15), n(U * 9.5, U * 1.5, "K'", G, 15)]
    for k in range(4):
        L += [n(U * (1.5 + k), U * .5, str(4 - k), B, 14), n(U * (5.5 + k), U * .5, str(k + 1), G, 14)]
    L.append(n(U * 5, -0.8, "4 carreaux de chaque côté", G, 15))
    TRX["cours_tr_intervalles"] = (_dist(K, axe), _dist(Kp, axe), Kp)
    return pic(L)


def cours_tr_calque():
    TRX["cours_tr_calque"] = 3
    return _rangees("Avec du papier calque", [[_b("1. décalquer la figure et l'axe")], [_b("2. retourner le calque sur l'axe")], [_b("3. repasser les traits")],
                                               [_o(FL), _b("la figure symétrique", G)]])


def cours_tr_verifier():
    TRX["cours_tr_verifier"] = 2
    return _rangees("Vérifier un symétrique", [[_b("un point et son symétrique")], [_o(FL), _b("même distance à l'axe", G)], [_o(FL), _b("de part et d'autre de l'axe", G)]])


def cours_tr_pieges():
    TRX["cours_tr_pieges"] = 3
    return _rangees("Trois pièges", [[_b("changer de ligne ou de colonne")], [_b("compter les traits au lieu des carreaux")], [_b("rester du même côté de l'axe")]])


def cours_tr_objets():
    TRX["cours_tr_objets"] = ("papillon", "visage", "feuille")
    return _rangees("Dans la vie", [[_b("papillon"), _b("visage"), _b("feuille")]], ["Un axe partage l'objet", "en deux moitiés qui se recouvrent"])


# ================================================================== CORRIGÉS
def tr4916_q1_corrige():
    A = E1["pts"][0]
    TRX["4916_q1"] = _dist(A, E1["axis"])
    return _rangees("Le point A", [[_b("A est sur l'axe")], [_o(FL), _b("il reste en A", G)]])


def tr4916_q2_corrige():
    Bp = E1["pts"][1]
    TRX["4916_q2"] = (_dist(Bp, E1["axis"]), Bp[0] < E1["axis"][1])
    return _rangees("Le point B", [[_b("B : 3 carreaux à gauche")], [_o(FL), _b("B' : 3 carreaux à droite", G)]], ["Même ligne que B"])


def tr4915_q1_corrige():
    TRX["4915_q1"] = (1, 2)
    return _rangees("Les plis du milieu", [[_b("pli 1"), _o(FL), _b("axe", G)], [_b("pli 2"), _o(FL), _b("axe", G)]], ["Les deux moitiés se recouvrent"])


def tr4915_q2_corrige():
    TRX["4915_q2"] = 3
    return _rangees("La diagonale", [[_b("pli 3"), _o(FL), _b("axe", G)]], ["Les coins se recouvrent"])


def tr4914_q1_corrige():
    TRX["4914_q1"] = 1
    return _rangees("Le pli vertical", [[_b("pli 1"), _o(FL), _b("axe", G)]], ["La gauche recouvre la droite"])


def tr4919_q2_corrige():
    Bp = E4["pts"][1]
    TRX["4919_q2"] = (_dist(Bp, E4["axis"]), Bp[1] > E4["axis"][1])
    return _rangees("Le point B", [[_b("B : 3 carreaux au-dessus")], [_o(FL), _b("B' : 3 carreaux au-dessous", G)]], ["Même colonne que B"])


def tr4917_q1_corrige():
    A, Bp = E5["pts"][0], E5["pts"][1]
    TRX["4917_q1"] = (_dist(A, E5["axis"]), _dist(Bp, E5["axis"]))
    return _rangees("Les points A et B", [[_b("A : 2 au-dessus"), _o(FL), _b("A' : 2 au-dessous", G)], [_b("B : 1 au-dessus"), _o(FL), _b("B' : 1 au-dessous", G)]])


def tr4917_q2_corrige():
    C = E5["pts"][2]
    TRX["4917_q2"] = (_dist(C, E5["axis"]), C[1] < E5["axis"][1])
    return _rangees("Le point C", [[_b("C : 3 au-dessous"), _o(FL), _b("C' : 3 au-dessus", G)]], ["Même colonne que C"])


def tr4920_q1_corrige():
    TRX["4920_q1"] = "plis"
    return _rangees("Des côtés égaux", [[_b("deux côtés de même longueur")], [_o(FL), _b("ne prouvent pas un axe", G)]], ["Il faut tester des plis"])


def tr4918_q1_corrige():
    pts = [(3, 5), (3, 2)]
    TRX["4918_q1"] = tuple(_dist(p, E7["axis"]) for p in pts)
    return _rangees("Les points A et B", [[_b("A et B sur l'axe")], [_o(FL), _b("ils restent à leur place", G)]])


def tr4922_q2_corrige():
    P, Q = (1, 3), (6, 3)
    TRX["4922_q2"] = P[1] == Q[1]
    return _rangees("La ligne de Q", [[_b("P et Q sur la même ligne")], [_o(FL), _b("bonne ligne", G)]])


def tr4921_q1_corrige():
    A, Bp, C = TRI
    TRX["4921_q1"] = ((C[0] - A[0]) ** 2 + (C[1] - A[1]) ** 2, (C[0] - Bp[0]) ** 2 + (C[1] - Bp[1]) ** 2)
    return _rangees("La figure", [[_b("A, B, C reliés"), _o(FL), _b("un triangle", G)], [_b("AC et BC"), _o(FL), _b("même longueur", G)]])


NOUVELLES = ("cours_tr_pli", "cours_tr_tester", "cours_tr_lettres", "cours_tr_reporter", "cours_tr_intervalles", "cours_tr_calque",
             "cours_tr_verifier", "cours_tr_pieges", "cours_tr_objets",
             "tr4916_q1_corrige", "tr4916_q2_corrige", "tr4915_q1_corrige", "tr4915_q2_corrige", "tr4914_q1_corrige",
             "tr4919_q2_corrige", "tr4917_q1_corrige", "tr4917_q2_corrige", "tr4920_q1_corrige", "tr4918_q1_corrige",
             "tr4922_q2_corrige", "tr4921_q1_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
