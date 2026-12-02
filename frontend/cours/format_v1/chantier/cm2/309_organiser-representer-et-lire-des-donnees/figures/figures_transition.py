# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), rect(),
stack(), table(), bars(), avec(), notes(), SURVEY, BAR_VALUES, ANIMALS, PLANT_A, PLANT_B, CLIMATE_RAIN, REMAIN,
PIE_PARTS du chapitre). Effectifs, totaux et écarts recalculés ici (TRX), recontrôlés dans verif_transition_309.py.
Le dictionnaire C du chapitre n'est pas modifié."""

TRX = {}
_G = GREEN
_O = "otOrange!85!black"


def _repere(maxv, step, h=3.0, W=4.4, unite="", lab_step=None):
    """Axes et graduations horizontales de 0 à maxv ; renvoie (lignes, y(v))."""
    yy = lambda v: v / maxv * h
    L = []
    for v in range(0, maxv + 1, step):
        y = yy(v)
        L.append(line((0, y), (W, y), "otRule", "line width=.35pt"))
        if lab_step is None or v % lab_step == 0:
            L.append(node(-.4, y, str(v), BLUE, r"font=\small"))
    L += [line((0, 0), (0, h + .15)), line((0, 0), (W + .1, 0))]
    if unite:
        L.append(node(W / 2, h + .5, unite, "otInk", r"font=\small"))
    return L, yy


def _barre(x, v, yy, c, w=.6):
    return rf"\draw[{c},fill={c}!12,line width=1pt] ({x - w / 2:.4f},0) rectangle ({x + w / 2:.4f},{yy(v):.4f});"


def _cases(n, colorees, u=.36, c=_G):
    L = []
    for k in range(n):
        col = c if k < colorees else BLUE
        L.append(rf"\draw[{col},fill={col}!{18 if k < colorees else 4},line width=.8pt] ({k * u:.4f},0) rectangle ({(k + 1) * u:.4f},{u:.4f});")
    return L


def _moitie(n, k, titre, nom, u=.36):
    L = [node(n * u / 2, 1.05, titre, "otInk")] + _cases(n, k, u)
    L.append(rf"\draw[{_O},line width=1.6pt] ({n / 2 * u:.4f},-.25)--({n / 2 * u:.4f},{u + .25:.4f});")
    L.append(node(n / 2 * u, -.5, f"moitié : ${n // 2}$", _O, r"font=\small"))
    L.append(node(k * u / 2, u + .3, f"{nom} : ${k}$", _G, r"font=\small"))
    return L


# ====================================================================== COURS
def cours_enquete():
    comptes = [(m, SURVEY.count(m)) for m in ("pied", "vélo", "bus")]
    L = [node(1.6, 1.0, "compter avec des bâtons", "otInk")]
    for i, (m, n) in enumerate(comptes):
        y = -i * .65
        L.append(node(0, y, m, BLUE))
        for k in range(n):
            g, r = divmod(k, 5)
            x = 1.0 + g * .9 + r * .14
            if r == 4:
                L.append(line((1.0 + g * .9 - .06, y - .22), (1.0 + g * .9 + .62, y + .22), _O))
            else:
                L.append(line((x, y - .22), (x, y + .22), BLUE))
        L.append(node(3.3, y, f"${n}$", _G))
    L.append(line((2.9, -1.6), (3.7, -1.6), _G))
    L.append(node(3.3, -1.95, f"${sum(n for _, n in comptes)}$", _G))
    L.append(node(1.4, -1.95, "total", _G))
    TRX["cours_enquete"] = (tuple(n for _, n in comptes), len(SURVEY))
    return pic(L)


def cours_graduation():
    L, yy = _repere(40, 5, W=2.4, lab_step=10)
    L.append(_barre(1.2, 25, yy, BLUE, .8))
    L.append(line((0, yy(25)), (1.2 - .4, yy(25)), _O, "dashed,line width=1.1pt"))
    L.append(node(3.9, yy(25), "entre $20$ et $30$ :", _G, r"font=\small"))
    L.append(node(3.9, yy(25) - .45, "la barre vaut $25$", _G, r"font=\small"))
    L.append(node(1.4, -.55, "une graduation $=5$", BLUE, r"font=\small"))
    TRX["cours_graduation"] = 25
    return pic(L)


def cours_moitie():
    TRX["cours_moitie"] = (6, 16, 6 < 16 / 2)
    return pic(_moitie(16, 6, "$16$ réponses, dont $6$ à pied", "à pied")
               + [node(16 * .36 / 2, -1.1, "$6<8$ : moins de la moitié", _G)])


def cours_axe_tronque():
    L = []
    for k, (orig, titre, col) in enumerate([(40, "axe qui part de $40$", _O), (0, "axe qui part de $0$", _G)]):
        ox = 3.4 * k
        h, top = 2.6, 50
        yy = lambda v, o=orig: (v - o) / (top - o) * h
        L.append(rf"\begin{{scope}}[xshift={ox}cm]")
        for v in range(orig, top + 1, 5 if orig else 10):
            L += [line((0, yy(v)), (2.2, yy(v)), "otRule", "line width=.35pt"), node(-.35, yy(v), str(v), BLUE, r"font=\scriptsize")]
        L += [line((0, 0), (0, h + .1)), line((0, 0), (2.3, 0))]
        for x, v, n in [(.65, 45, "A"), (1.55, 50, "B")]:
            L.append(_barre(x, v, yy, col, .55))
            L.append(node(x, -.3, n, BLUE, r"font=\small"))
        L.append(node(1.1, -.85, titre, col, r"font=\small"))
        L.append(r"\end{scope}")
    L.append(node(2.8, -1.45, "$45$ et $50$ : presque égaux ; seul l'axe depuis $0$ le montre", "otInk", r"font=\small"))
    TRX["cours_axe_tronque"] = ((45 - 40, 50 - 40), (45, 50))
    return pic(L)


def cours_quel_graphique():
    L = []
    for k, (h) in enumerate([1.2, .6, 1.6, .9]):
        L.append(rect(.15 + k * .45, 0, .3, h, BLUE))
    L += [line((0, 0), (2.0, 0)), line((0, 0), (0, 1.8))]
    pts = [(3.0, .4), (3.5, .7), (4.0, .6), (4.5, 1.3), (5.0, 1.6)]
    L += [line((2.8, 0), (5.2, 0)), line((2.8, 0), (2.8, 1.8))]
    L += [line(a, b, _G) for a, b in zip(pts, pts[1:])]
    L += [rf"\fill[{_G}] ({x},{y}) circle (1.8pt);" for x, y in pts]
    cx, r, start = 7.0, .85, 90
    for ang, fill in [(180, "otNavy!10"), (90, "otOrange!25"), (90, "otGreen!20")]:
        L.append(rf"\path[draw=otNavy,fill={fill},line width=.9pt] ({cx},.85)--++({start}:{r}) arc ({start}:{start + ang}:{r})--cycle;")
        start += ang
    for x, t1, t2 in [(1.0, "barres :", "comparer des catégories"), (4.0, "courbe :", "suivre une évolution"), (7.0, "disque :", "les parts d'un tout")]:
        L += [node(x, -.45, t1, BLUE, r"font=\small"), node(x, -.9, t2, _G, r"font=\small")]
    TRX["cours_quel_graphique"] = 180 + 90 + 90
    return pic(L)


def cours_ecart():
    L, yy = _repere(40, 5, W=2.8, lab_step=10)
    L += [_barre(.8, BAR_VALUES[0], yy, BLUE), _barre(2.0, BAR_VALUES[3], yy, BLUE)]
    L += [node(.8, -.35, "Lun.", BLUE, r"font=\small"), node(2.0, -.35, "Jeu.", BLUE, r"font=\small")]
    L.append(line((.8 + .3, yy(15)), (2.9, yy(15)), "otMuted", "dashed"))
    L.append(rf"\draw[{_O},line width=1.2pt,<->] (3.05,{yy(15):.4f})--(3.05,{yy(35):.4f});")
    L.append(node(4.4, (yy(15) + yy(35)) / 2, "$35-15=20$", _O))
    L.append(node(1.6, -.9, "l'écart : la différence des hauteurs", _G, r"font=\small"))
    TRX["cours_ecart"] = BAR_VALUES[3] - BAR_VALUES[0]
    return pic(L)


# ================================================================== CORRIGÉS
def tr4226_q3_corrige():
    n = SURVEY.count("pied")
    TRX["4226_q3"] = (n, len(SURVEY) // 2)
    return pic(_moitie(len(SURVEY), n, "$12$ réponses", "pied") + [node(len(SURVEY) * .36 / 2, -1.1, "$5<6$ : en tête, mais pas plus de la moitié", _G)])


def tr4222_q2_corrige():
    L = [r"\fill[otGreen!16] (2.0,-1.8) rectangle (3.5,.42);"]
    rows = [["Classe", "Musée", "Forêt"], ["CM2 A", 14, 10], ["CM2 B", 9, 15]]
    xs = [1.0, 2.75, 4.25]
    for k, row in enumerate(rows):
        y = -k * .85
        if k == 0:
            L.append(line((0, -.43), (5, -.43)))
        for j, t in enumerate(row):
            L.append(node(xs[j], y, str(t), _G if j == 1 and k else BLUE))
    L.append(node(2.5, -2.4, "colonne Musée : $14+9=23$ élèves", _G))
    TRX["4222_q2"] = 14 + 9
    return pic(L)


def tr4223_q1_corrige():
    t = bars("Prêts de livres", ["Lun.", "Mar.", "Mer.", "Jeu."], BAR_VALUES, 40, 5, "Nombre de prêts")
    W, h = 5.2, 3.2
    add = []
    for k in (1, 3):
        x = (k + .5) * W / 4
        y = BAR_VALUES[k] / 40 * h
        add.append(line((0, y), (x - .32, y), _O, "dashed,line width=1.1pt"))
        add.append(rf"\draw[{_G},line width=1.6pt] ({x - .32:.4f},{y:.4f})--({x + .32:.4f},{y:.4f});")
    add += notes(2.6, -1.95, ["mardi : $5$ graduations de $5$, soit $25$", "jeudi : $7$ graduations de $5$, soit $35$"])
    TRX["4223_q1"] = (BAR_VALUES[1] // 5, BAR_VALUES[3] // 5)
    return avec(t, add)


def tr4230_q3_corrige():
    tot = sum(ANIMALS)
    TRX["4230_q3"] = (tot, ANIMALS[0], tot // 2)
    return pic(_moitie(tot, ANIMALS[0], f"total : ${'+'.join(map(str, ANIMALS))}={tot}$ élèves", "chat", u=.27)
               + [node(tot * .27 / 2, -1.1, "$8<10$ : pas plus de la moitié", _G)])


def tr4231_q3_corrige():
    inc = [b - a for a, b in zip(PLANT_B, PLANT_B[1:])]
    L, yy = _repere(8, 2, h=2.4, W=3.6, unite="croissance de B en cm")
    for k, (v, lab) in enumerate(zip(inc, ["$1\\to2$", "$2\\to3$", "$3\\to4$"])):
        x = .6 + k * 1.2
        if v:
            L.append(_barre(x, v, yy, _G if v == max(inc) else BLUE))
        L.append(node(x, -.35, lab, BLUE, r"font=\small"))
        L.append(node(x, yy(v) + .25, f"${v}$", _G if v == max(inc) else BLUE, r"font=\small"))
    L.append(node(1.8, -.95, "le plus : entre les semaines $2$ et $3$ ($+6$ cm)", _G))
    TRX["4231_q3"] = tuple(inc)
    return pic(L)


def tr4232_q3_corrige():
    r, start, L = 1.5, 90, [node(0, 2.15, "$40$ élèves", "otInk")]
    fills = ["otNavy!8", "otNavy!18", "otOrange!35", "otOrange!35"]
    eff = []
    for k, (ang, lab) in enumerate(PIE_PARTS):
        L.append(rf"\path[draw=otNavy,fill={fills[k]},line width=1pt] (0,0)--({start}:{r}) arc ({start}:{start + ang}:{r})--cycle;")
        mid = math.radians(start + ang / 2)
        L.append(node(.95 * math.cos(mid), .95 * math.sin(mid), chr(65 + k), BLUE, r"font=\small"))
        eff.append(40 * ang // 360)
        start += ang
    L.append(node(0, -2.0, "bus et voiture : deux huitièmes, soit un quart", _O))
    L.append(node(0, -2.55, "$5+5=10$ élèves", _G))
    TRX["4232_q3"] = (eff, eff[2] + eff[3])
    return pic(L)


def tr4236_q3_corrige():
    u = .01
    L = [rf"\draw[{BLUE},fill={BLUE}!8,line width=1pt] (0,0) rectangle ({233 * u},.8);",
         rf"\draw[{_G},fill={_G}!14,line width=1pt] ({233 * u},0) rectangle ({497 * u},.8);"]
    L += [node(233 * u / 2, .4, "lundi $233$", BLUE), node((233 + 497) / 2 * u, .4, "mardi $264$", _G)]
    L.append(rf"\draw[otInk,line width=.8pt,<->] (0,1.15)--({497 * u},1.15);")
    L.append(node(497 * u / 2, 1.5, "deux jours : $497$ produits", "otInk"))
    L.append(node(497 * u / 2, -.5, "$497-233=264$ : le même total pour mardi", _G))
    TRX["4236_q3"] = (168 + 96, 145 + 88, 313 + 184 - (145 + 88))
    return pic(L)


def tr4241_q2_corrige():
    L, yy = _repere(80, 10, h=3.2, W=3.0)
    L.append(rf"\fill[black!12] (0,0) rectangle (3.0,{yy(50):.4f});")
    for x, v, n in [(.9, 60, "A"), (2.1, 70, "B")]:
        L.append(_barre(x, v, yy, BLUE, .7))
        L.append(rf"\draw[{_O},fill={_O}!30,line width=1pt] ({x - .35:.4f},{yy(50):.4f}) rectangle ({x + .35:.4f},{yy(v):.4f});")
        L.append(node(x, -.35, n, BLUE))
    L.append(line((0, yy(50)), (3.1, yy(50)), _O, "line width=1.4pt"))
    L.append(node(4.6, yy(25), "caché par le dessin : $50$", "otMuted", r"font=\small"))
    L.append(node(4.6, yy(60), "visible : $10$ et $20$", _O, r"font=\small"))
    L.append(node(1.6, -.95, "$20$ est le double de $10$, mais $70$ n'est pas le double de $60$", _G, r"font=\small"))
    TRX["4241_q2"] = ((60 - 50, 70 - 50), 70 == 2 * 60)
    return pic(L)


def tr4240_q3_corrige():
    demande = {"BD": 5, "Romans": 6}
    L, yy = _repere(10, 2, h=2.6, W=3.0, unite="livres disponibles")
    for k, (nom, dispo) in enumerate([("BD", REMAIN[0]), ("Romans", REMAIN[1])]):
        x = .8 + k * 1.5
        ok = dispo >= demande[nom]
        L.append(_barre(x, dispo, yy, _G if ok else BLUE, .7))
        L.append(rf"\draw[{_O},dashed,line width=1.4pt] ({x - .5:.4f},{yy(demande[nom]):.4f})--({x + .5:.4f},{yy(demande[nom]):.4f});")
        L.append(node(x, -.35, nom, BLUE, r"font=\small"))
    L.append(node(4.4, yy(5), "demande", _O, r"font=\small"))
    L.append(node(1.5, -.95, "BD : $4<5$, il en manque $1$ ; romans : $8>6$", _G))
    TRX["4240_q3"] = (REMAIN[0] - 5, REMAIN[1] - 6)
    return pic(L)


def tr4238_q3_corrige():
    u = .066
    j, a = CLIMATE_RAIN[2], CLIMATE_RAIN[3]
    L = [rf"\draw[{BLUE},fill={BLUE}!10,line width=1pt] (0,0) rectangle ({j * u},.8);",
         rf"\draw[{BLUE},fill={BLUE}!20,line width=1pt] ({j * u},0) rectangle ({(j + a) * u},.8);"]
    L.append(rf"\draw[{_O},dashed,line width=1pt] ({(j + a) * u},0) rectangle ({80 * u},.8);")
    L += [node(j * u / 2, .4, f"juil. ${j}$", BLUE, r"font=\small"), node((j + a / 2) * u, .4, f"août ${a}$", BLUE, r"font=\small"),
          node((j + a + 10) * u, .4, "$20$", _O, r"font=\small")]
    L.append(rf"\draw[{_O},line width=1.4pt] ({80 * u},-.2)--({80 * u},1.0);")
    L.append(node(80 * u, 1.3, "seuil $80$ mm", _O, r"font=\small"))
    L.append(node(2.6, -.5, f"${j}+{a}={j + a}$ mm ; $80-{j + a}=20$ mm manquent", _G))
    TRX["4238_q3"] = (j + a, 80 - (j + a))
    return pic(L)


for _nom in ("cours_enquete", "cours_graduation", "cours_moitie", "cours_axe_tronque", "cours_quel_graphique",
             "cours_ecart", "tr4226_q3_corrige", "tr4222_q2_corrige", "tr4223_q1_corrige", "tr4230_q3_corrige",
             "tr4231_q3_corrige", "tr4232_q3_corrige", "tr4236_q3_corrige", "tr4241_q2_corrige", "tr4240_q3_corrige",
             "tr4238_q3_corrige"):
    FIGURES[_nom] = globals()[_nom]()
