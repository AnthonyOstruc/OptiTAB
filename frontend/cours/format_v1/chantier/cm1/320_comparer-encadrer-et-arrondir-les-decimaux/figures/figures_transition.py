# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), grid(),
axis(), axis_fig(), round_fig(), grid_pair(), dec(), B, G du chapitre). Valeurs en centièmes, recalculées ici (TRX),
recontrôlées dans verif_transition_320.py. La correspondance du chapitre n'est pas modifiée."""

TRX = {}
_O = "otOrange!85!black"


def _s(t):
    return r"\small " + t


def _axe(a, b, n, pts, labs=None, y=0):
    """Demi-droite de a à b (centièmes), n intervalles ; labs = valeurs graduées écrites ; pts = (valeur, texte, couleur)."""
    L = [line(0, y, 5.85, y, B, "->")]
    for k in range(n + 1):
        x = k * 5.6 / n
        L.append(line(x, y - .1, x, y + .1))
    for v in (labs if labs is not None else [a, b]):
        L.append(node((v - a) / (b - a) * 5.6, y - .45, "$" + dec(v) + "$"))
    for v, t, c in pts:
        x = (v - a) / (b - a) * 5.6
        L += [rf"\fill[{c}] ({x:.4f},{y:.4f}) circle (2.4pt);", node(x, y + .5, t, c)]
    return L


def _arrondi(a, b, v, y):
    """Point v entre a et b (centièmes), flèche verte vers l'entier le plus proche (milieu : supérieur)."""
    x = (v - a) / (b - a) * 5.6
    cible = b if v - a >= (b - a) / 2 else a
    xc = (cible - a) / (b - a) * 5.6
    m = (a + b) // 2
    L = _axe(a, b, 10, [(v, "$" + dec(v) + "$", B)], labs=[a, b] + ([m] if abs(v - m) > 12 else []), y=y)
    L += [line(x, y - .2, x, y - .75, G, "dashed"), line(x, y - .9, xc, y - .9, G, "->")]
    return L, cible // 100


# ====================================================================== COURS
def cours_tr_milieu():
    L1, r = _arrondi(700, 800, 750, 0)
    TRX["cours_tr_milieu"] = r
    L = [node(2.8, 1.35, "Pile au milieu : l'entier supérieur")] + L1
    L.append(node(2.8, -1.4, r"$7{,}5$ s'arrondit à $8$", G))
    return pic(L)


def cours_tr_partie():
    TRX["cours_tr_partie"] = (462 // 100, 5)
    x = .62 * 5.6
    L = [node(2.8, 1.4, "Partie entière et arrondi")] + _axe(400, 500, 10, [(462, "$4{,}62$", B)], labs=[400, 500])
    L += [line(x, -.75, 0, -.75, _O, "->"), line(x, -1.25, 5.6, -1.25, G, "->")]
    L += [node(1.5, -.48 - .52, _s("partie entière : 4"), _O), node(4.4, -1.55, _s("arrondi : 5"), G)]
    return pic(L)


def cours_tr_ordre():
    vals = [80, 75, 9]
    TRX["cours_tr_ordre"] = sorted(vals)
    L = [node(2.8, 1.4, "Ranger en centièmes")]
    L += _axe(0, 100, 10, [(9, "$0{,}09$", G), (75, "$0{,}75$", G)], labs=[0, 100])
    L += [rf"\fill[{G}] ({.8 * 5.6:.4f},0) circle (2.4pt);", node(.8 * 5.6 + .25, -.5, "$0{,}8$", G)]
    L.append(node(2.8, -1.15, r"$0{,}09<0{,}75<0{,}8$", G))
    return pic(L)


def cours_tr_entiers():
    TRX["cours_tr_entiers"] = 1234 > 999
    L = [node(2.8, 1.4, "Les parties entières d'abord")]
    L += _axe(900, 1300, 4, [(999, "$9{,}99$", B), (1234, "$12{,}34$", G)], labs=[900, 1000, 1100, 1200, 1300])
    L.append(node(2.8, -1.15, r"$12>9$, donc $12{,}34>9{,}99$", G))
    return pic(L)


# ================================================================== CORRIGÉS
def tr4407_q3_corrige():
    TRX["4407_q3"] = (345, 350)
    L = [node(2.8, 1.4, "Les dixièmes décident")]
    L += _axe(340, 360, 20, [(345, "$3{,}45$", B), (350, "$3{,}5$", G)], labs=[340, 360])
    L.append(node(2.8, -1.15, r"$4$ dixièmes contre $5$ : $3{,}45<3{,}5$", G))
    return pic(L)


def tr4408_q1_corrige():
    TRX["4408_q1"] = (608 < 680, 1234 > 999)
    xs = [0, .8, 1.9, 2.7]
    L = [node(1.6, 3.1, "Comparer rang par rang")]
    for x, h in zip(xs, ["D", "U", "d", "c"]):
        L.append(node(x, 2.45, _s(h)))
    L += [line(-.5, 2.15, 3.2, 2.15), line(1.35, 2.6, 1.35, -1.25, "otMuted", "dashed")]
    rows = [(["", "6", "0", "8"], 2), (["", "6", "8", "0"], 2), (["1", "2", "3", "4"], 0), (["", "9", "9", "9"], 0)]
    for i, (ch, dec_col) in enumerate(rows):
        y = 1.75 - i * .7 - (.3 if i >= 2 else 0)
        for j, (x, c) in enumerate(zip(xs, ch)):
            if c:
                L.append(node(x, y, f"${c}$", G if j == dec_col else B))
    L.append(node(1.6, -1.65, r"$6{,}08<6{,}8$ ; $12{,}34>9{,}99$", G))
    return pic(L)


def tr4408_q3_corrige():
    TRX["4408_q3"] = (820 == 820, 60 > 59)
    L = [node(3.55, 4.1, "Les mêmes centièmes")] + grid(20, c=G) + grid(20, x=3.9, c=G)
    L += [node(1.6, -.65, r"$8{,}20$"), node(5.5, -.65, r"$8{,}2$")]
    L += [node(3.55, -1.4, r"$8{,}20=8{,}2$", G), node(3.55, -2.25, r"$\frac{6}{10}=\frac{60}{100}>\frac{59}{100}$", G)]
    return pic(L)


def tr4409_q1_corrige():
    TRX["4409_q1"] = (212, 209, 260)
    L = [node(1.9, 1.4, "Deux chiffres après la virgule")]
    for i, (a, b) in enumerate([(r"$2{,}12$", r"$2{,}12$"), (r"$\frac{209}{100}$", r"$2{,}09$"), (r"$2{,}6$", r"$2{,}60$")]):
        y = .5 - i * .95
        L += [node(0, y, a), line(.65, y, 2.15, y, B, "->"), node(3.0, y, b, G)]
    return pic(L)


def tr4409_q3_corrige():
    vals = [200, 140, 120, 90]
    TRX["4409_q3"] = sorted(vals)
    L = [node(2.8, 1.4, "Ranger sur la demi-droite")]
    L += _axe(0, 200, 20, [(90, "$0{,}9$", G), (120, "$1{,}2$", G), (140, "$1{,}4$", G), (200, "$2$", G)], labs=[0, 100])
    L.append(node(2.8, -1.15, r"$0{,}9<1{,}2<1{,}4<2$", G))
    return pic(L)


def tr4410_q1_corrige():
    data = [(462, "4{,}62"), (85, "0{,}85"), (13578, "135{,}78")]
    TRX["4410_q1"] = [v // 100 for v, _ in data]
    L = [node(2.3, 1.15, "Partie entière et encadrement")]
    L += [node(0, .5, _s("nombre")), node(1.75, .5, _s("partie entière")), node(4.1, .5, _s("encadrement"))]
    L.append(line(-.7, .2, 5.6, .2))
    for i, (v, t) in enumerate(data):
        y = -.3 - i * .65
        e = v // 100
        L += [node(0, y, f"${t}$"), node(1.75, y, f"${e}$", G), node(4.1, y, f"${e}<{t}<{e + 1}$", G)]
    return pic(L)


def tr4410_q2_corrige():
    TRX["4410_q2"] = (607 // 100, 670 // 100)
    L = [node(2.8, 1.5, "Entre 6 et 7")]
    L += _axe(600, 700, 10, [(607, r"$\frac{607}{100}$", G), (670, r"$\frac{67}{10}$", G)], labs=[600, 700])
    L[-1] = node(.67 * 5.6, .62, r"$\frac{67}{10}$", G)
    L[-3] = node(.07 * 5.6, .62, r"$\frac{607}{100}$", G)
    L.append(node(2.8, -1.2, r"$6<\frac{607}{100}<\frac{67}{10}<7$", G))
    return pic(L)


def tr4412_q3_corrige():
    TRX["4412_q3"] = (sorted([530, 545, 580]), 600 - 580)
    L = [node(2.8, 1.5, "Le plus proche de 6")]
    L += _axe(500, 600, 10, [(530, "$A$", B), (545, "$C$", B), (580, "$B$", G)], labs=[500, 600])
    L += [line(.8 * 5.6, -.7, 5.6, -.7, G, "<->"), node(.9 * 5.6, -1.0, _s("$0{,}2$"), G)]
    L.append(node(2.8, -1.55, r"$5{,}3<5{,}45<5{,}8$", G))
    return pic(L)


def tr4414_q2_corrige():
    L1, r1 = _arrondi(1200, 1300, 1250, 0)
    L2, r2 = _arrondi(900, 1000, 980, -2.75)
    TRX["4414_q2"] = (r1, r2)
    L = [node(2.8, 1.35, "Le milieu, puis un changement de dizaine")] + L1 + L2
    L += [node(2.8, -1.35, _s("$12{,}5$ : arrondi $13$"), G), node(2.8, -4.1, _s("$9{,}8$ : arrondi $10$"), G)]
    return pic(L)


def tr4413_q3_corrige():
    TRX["4413_q3"] = 832 - 831
    L = [node(2.8, 1.4, "Deux centièmes qui se suivent")]
    L += _axe(831, 832, 1, [], labs=[831, 832])
    L.append(node(2.8, .5, _s("aucun centième entre les deux"), _O))
    L.append(node(2.8, -1.15, r"$832-831=1$ : il faudrait des millièmes", G))
    return pic(L)


def tr4420_q2_corrige():
    L1, r1 = _arrondi(400, 500, 405, 0)
    L2, r2 = _arrondi(400, 500, 450, -2.75)
    TRX["4420_q2"] = (r1, r2)
    L = [node(2.8, 1.35, "Arrondir à l'euro")] + L1 + L2
    L += [node(2.8, -1.35, _s("$4{,}05$ € : arrondi $4$ €"), G), node(2.8, -4.1, _s("$4{,}5$ € : arrondi $5$ €"), G)]
    return pic(L)


def tr4417_q2_corrige():
    vals = [("I", 309), ("L", 345), ("M", 350)]
    TRX["4417_q2"] = [(v + 50) // 100 for _, v in vals]
    L = [node(2.8, 1.5, "Entre 3 m et 4 m")]
    L += _axe(300, 400, 10, [(v, f"${n}$", G) for n, v in vals[:2]], labs=[300, 400])
    L += [rf"\fill[{G}] ({.5 * 5.6:.4f},0) circle (2.4pt);", node(.5 * 5.6, -.48, "$M$", G)]
    L.append(node(2.8, -1.1, r"Arrondis : I $3$ m ; L $3$ m ; M $4$ m", G))
    L.append(node(2.8, -1.75, _s("I et L ont le même arrondi : il ne suffit pas pour classer"), G))
    return pic(L)


def tr4421_q1_corrige():
    TRX["4421_q1"] = 1234 < 1250
    return grid_pair(34, 50, "Après les douze unités", r"$12{,}34$", r"$12{,}50$", r"$12{,}34<12{,}5$")


NOUVELLES = ("cours_tr_milieu", "cours_tr_partie", "cours_tr_ordre", "cours_tr_entiers", "tr4407_q3_corrige",
             "tr4408_q1_corrige", "tr4408_q3_corrige", "tr4409_q1_corrige", "tr4409_q3_corrige", "tr4410_q1_corrige",
             "tr4410_q2_corrige", "tr4412_q3_corrige", "tr4414_q2_corrige", "tr4413_q3_corrige", "tr4420_q2_corrige",
             "tr4417_q2_corrige", "tr4421_q1_corrige")
for _nom in NOUVELLES:
    FIGURES[_nom] = globals()[_nom]()
