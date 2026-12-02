# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), box(),
ruler2(), tags2(), rect_fig(), B, G du chapitre). Longueurs recalculées en millimètres ou centimètres entiers (TRX),
recontrôlées dans verif_transition_322.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}
_O = "otOrange!85!black"
_COLS = ["km", "hm", "dam", "m", "dm", "cm", "mm"]


def _s(t):
    return r"\small " + t


def _conv(titre, lignes, legende):
    """Tableau de conversion ; lignes = (dict colonne -> chiffre, colonne suivie de la virgule ou None)."""
    L = [node(2.4, 1.45, titre)]
    for j, c in enumerate(_COLS):
        L.append(node(j * .8, .8, _s(c)))
    L.append(line(-.4, .5, 5.2, .5))
    for i, (chiffres, virgule) in enumerate(lignes):
        y = -.05 - i * .7
        for c, d in chiffres.items():
            L.append(node(_COLS.index(c) * .8, y, f"${d}$", G))
        if virgule:
            L.append(node(_COLS.index(virgule) * .8 + .3, y - .12, "$,$", G))
    L.append(node(2.4, -.2 - len(lignes) * .7, legende, G))
    return pic(L)


def _tableau2(titre, entetes, lignes, legende=None):
    L = [node(2.3, 1.15, titre), node(0.9, .5, _s(entetes[0])), node(3.9, .5, _s(entetes[1])), line(-.6, .2, 5.0, .2)]
    for i, (a, b) in enumerate(lignes):
        y = -.3 - i * .62
        L += [node(.9, y, _s(a)), node(3.9, y, b, G)]
    if legende:
        L.append(node(2.3, -.45 - len(lignes) * .62, legende, G))
    return pic(L)


def _bande(titre, parts, legende, w=5.6):
    """Bande proportionnelle ; parts = (longueur, texte, couleur) ; texte au-dessus si la part est étroite."""
    tot = sum(p[0] for p in parts)
    k = w / tot
    L = [node(w / 2, 1.3, titre)]
    x = 0
    for v, t, c in parts:
        L.append(box(x, 0, v * k, .65, c))
        L.append(node(x + v * k / 2, .325 if v * k > 1.0 else .95, _s(t), c))
        x += v * k
    L.append(node(w / 2, -.65, legende, G))
    return pic(L)


def _deux_barres(titre, a, ta, b, tb, legende, u):
    L = [node(u * a / 2, 1.5, titre)]
    L += [box(0, .4, u * a, .5, B), node(-.75, .65, _s(ta)), box(0, -.5, u * b, .5, B), node(-.75, -.25, _s(tb))]
    L += [rf"\draw[{G},fill={G}!25,line width=.8pt] ({u * b:.4f},-.5) rectangle ({u * a:.4f},0);"]
    L.append(node(u * (a + b) / 2, -.85, _s(f"écart"), G))
    L.append(node(u * a / 2, -1.45, legende, G))
    return pic(L)


# ====================================================================== COURS
def cours_tr_choisir():
    TRX["cours_tr_choisir"] = ["mm", "cm", "m", "km"]
    return _tableau2("Choisir une unité adaptée", ["à mesurer", "unité"],
                     [("une fourmi", "mm"), ("un crayon", "cm"), ("une salle", "m"), ("d'une ville à l'autre", "km")])


def cours_tr_tableau():
    TRX["cours_tr_tableau"] = 2 * 100 + 35
    return _conv("Le tableau de conversion", [({"m": "2", "dm": "3", "cm": "5"}, "m")], r"$2{,}35$ m $=235$ cm")


def cours_tr_comparer():
    TRX["cours_tr_comparer"] = sorted([250, 240, 260])
    return tags2([("2,5 m = 250 cm", "250 cm"), ("240 cm", "240 cm"), ("0,26 dam = 260 cm", "260 cm")],
                 "Ordre : 240 cm, 250 cm, 260 cm")


def cours_tr_rectangle():
    TRX["cours_tr_rectangle"] = 5 + 3 + 5 + 3
    return rect_fig(5, 3, "5 cm", "3 cm", "Deux longueurs, deux largeurs", "5 + 3 + 5 + 3 = 16 cm")


# ================================================================== CORRIGÉS
def tr4437_q1_corrige():
    TRX["4437_q1"] = ["mm", "cm", "m", "km"]
    return _tableau2("Une unité pour chaque mesure", ["à mesurer", "unité"],
                     [("épaisseur du carton", "mm"), ("longueur du cahier", "cm"), ("hauteur de la porte", "m"),
                      ("trajet entre villages", "km")])


def tr4437_q2_corrige():
    TRX["4437_q2"] = (5, 2, 6)
    return tags2([("gomme : environ 5 cm", "5 cm"), ("porte : environ 2 m", "2 m"), ("trajet : environ 6 km", "6 km")],
                 "Des ordres de grandeur, pas des mesures").replace("Comparer après conversion", "Estimer une longueur")


def tr4438_q2_corrige():
    TRX["4438_q2"] = (68 - 13, 13 + 55)
    return ruler2(13, 68, "13 mm", "68 mm", "68 − 13 = 55 mm ; 13 + 55 = 68")


def tr4439_q2_corrige():
    TRX["4439_q2"] = (1230, 41)
    return _conv("Placer les chiffres, puis lire", [({"km": "1", "hm": "2", "dam": "3", "m": "0"}, None),
                                                   ({"m": "0", "dm": "4", "cm": "1"}, "m")],
                 r"$12{,}3$ hm $=1\,230$ m ; $41$ cm $=0{,}41$ m")


def tr4439_q3_corrige():
    TRX["4439_q3"] = (230 // 10, 26, 72)
    return tags2([("230 m = 23 dam", "23 dam"), ("2,6 m = 26 dm", "26 dm"), ("72 mm = 7,2 cm", "7,2 cm")],
                 "Dix fois plus d'unités petites").replace("Comparer après conversion", "Convertir entre unités voisines")


def tr4442_q2_corrige():
    TRX["4442_q2"] = (840 + 360, 36 * 10)
    return _bande("0,36 dam = 3,6 m", [(84, "8,4 m", B), (36, "3,6 m", G)], r"$8{,}4+3{,}6=12$ m")


def tr4442_q3_corrige():
    TRX["4442_q3"] = (840 - 360, 360 + 480)
    return _deux_barres("Comparer les deux rouleaux", 8.4, "8,4 m", 3.6, "3,6 m", r"$8{,}4-3{,}6=4{,}8$ m ; $3{,}6+4{,}8=8{,}4$", .62)


def tr4443_q3_corrige():
    TRX["4443_q3"] = 45 + 25 + 45 + 25
    return rect_fig(4.5, 2.5, "4,5 cm", "2,5 cm", "Deux paires de côtés égaux", "4,5 + 2,5 + 4,5 + 2,5 = 14 cm")


def tr4440_q3_corrige():
    TRX["4440_q3"] = (3 + 4 + 5, 35 + 20 + 35 + 20, 12 - 11)
    return _deux_barres("Deux contours", 12, "12 cm", 11, "11 cm", r"$12-11=1$ cm", .42)


def tr4451_q1_corrige():
    TRX["4451_q1"] = 125 + 80 + 125 + 80
    return rect_fig(12.5, 8, "12,5 m", "8 m", "Croquis sans échelle", "12,5 + 8 + 12,5 + 8 = 41 m")


def tr4451_q3_corrige():
    TRX["4451_q3"] = (4 * 100, 400 - 395)
    L = [node(2.8, 1.3, "Quatre rouleaux de 10 m")]
    for k in range(4):
        L += [box(k * 1.4, 0, 1.4, .65, B), node(k * 1.4 + .7, .325, _s("10 m"))]
    L += [rf"\draw[{G},fill={G}!25,line width=.8pt] ({5.6 * 39.5 / 40:.4f},0) rectangle (5.6,.65);",
          line(5.6 * 39.75 / 40, -.05, 5.6 * 39.75 / 40, -.4, G), node(5.25, -.65, _s("0,5 m"), G)]
    L.append(node(2.8, -1.25, r"$4\times10=40$ ; $40-39{,}5=0{,}5$ m", G))
    return pic(L)


def tr4444_q3_corrige():
    TRX["4444_q3"] = (75 - 60, 60 + 15)
    return _bande("Ruban B : 75 cm", [(60, "un tour : 60 cm", B), (15, "15 cm", G)], r"$75-60=15$ ; $60+15=75$ cm")


def tr4450_q3_corrige():
    TRX["4450_q3"] = 5 + 1 + 5 + 1
    return rect_fig(5, 1, "5 cm", "1 cm", "Même contour, autre forme", "5 + 1 + 5 + 1 = 12 cm")


def tr4449_q3_corrige():
    TRX["4449_q3"] = (10 * 23, 250 - 230)
    return _bande("Ruban : 2,5 m = 250 cm", [(230, "dix cadres : 230 cm", B), (20, "20 cm", G)],
                  r"$10\times23=230$ ; $250-230=20$ cm")


NOUVELLES = ("cours_tr_choisir", "cours_tr_tableau", "cours_tr_comparer", "cours_tr_rectangle", "tr4437_q1_corrige",
             "tr4437_q2_corrige", "tr4438_q2_corrige", "tr4439_q2_corrige", "tr4439_q3_corrige", "tr4442_q2_corrige",
             "tr4442_q3_corrige", "tr4443_q3_corrige", "tr4440_q3_corrige", "tr4451_q1_corrige", "tr4451_q3_corrige",
             "tr4444_q3_corrige", "tr4450_q3_corrige", "tr4449_q3_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
