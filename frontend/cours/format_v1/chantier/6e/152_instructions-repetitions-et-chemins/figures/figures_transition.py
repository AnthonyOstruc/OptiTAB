# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (blocs Scratch de scratch.py,
executer(), figure_trace(), figure_scripts() via scripts_fig(), quadrillage(), marcher(), chaine(), suite_boites()).
Tous les tracés et toutes les valeurs viennent de l'exécution des scripts (executer) ou des codes de flèches
(marcher) ; ils sont recontrôlés dans verif_transition_152.py (TRX)."""
TRX = {}
_R = "otRed!85!black"
_OR = "otOrange!85!black"
_EXTRA = "otOrange!85!black,line width=1.9pt"


def _tikz(lignes):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]"] + lignes + [r"\end{tikzpicture}"])


def _noeud(x, y, txt, anc="center", coul="otInk", extra=""):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt%s] at (%s,%s) {%s};" % (anc, coul, extra, _n(x), _n(y), txt)


def _boite(x, y, w, h, txt, coul="otNavy", fond="otSky"):
    return [r"\filldraw[fill=%s,draw=%s,line width=.8pt,rounded corners=3pt] (%s,%s) rectangle (%s,%s);" % (fond, coul, _n(x), _n(y), _n(x + w), _n(y + h)),
            _noeud(x + w / 2, y + h / 2, txt, "center", coul)]


def _lutin(script):
    return executer({"Lutin": [script]}).lutins["lutin"]


# ====================================================================== COURS
def cours_orientation():
    s = [r"\fill[otNavy] (0,0) circle (2.4pt);"]
    for (dx, dy), lab, anc in (((1, 0), r"$90$ : vers la droite", "west"), ((0, 1), r"$0$ : vers le haut", "south"),
                               ((-1, 0), r"$-90$ : vers la gauche", "east"), ((0, -1), r"$180$ : vers le bas", "north")):
        s.append(r"\draw[otOrange!90!black,line width=1.2pt,-{Stealth[length=2.4mm]}] (0,0) -- (%s,%s);" % (_n(1.1 * dx), _n(1.1 * dy)))
        s.append(_noeud(1.2 * dx, 1.2 * dy, lab, anc, "otInk"))
    TRX["cours_orientation"] = (90, 0, -90, 180)
    return _tikz(s)


def cours_repere():
    pointilles = [(((60, 0), (60, 40)), ), (((0, 40), (60, 40)), )]
    code = figure_trace([], (-10, 80, -10, 60), 10, .065, depart=(60, 40), pas_lab=20,
                        autres=[([p[0] for p in pointilles], "otOrange!85!black,line width=.9pt,dash pattern=on 3pt off 2pt")],
                        points=[(60, 40, r"$(60 ; 40)$", "south west")])
    TRX["cours_repere"] = (60, 40)
    return code


def cours_variable():
    s = chaine([r"$0$", r"$5$", r"$10$", r"$15$"], [r"$+ 5$", r"$+ 5$", r"$+ 5$"], 0, "otNavy", "otSky", pas=2.2, nom="v")
    s.append(_noeud(-0.85, 0, "x vaut", "east", "otMuted"))
    s.append(_noeud(-0.6, -0.7, r"la variable x garde une valeur ; « ajouter $5$ à x » la change", "north west", "otGreenDark"))
    TRX["cours_variable"] = [0, 5, 10, 15]
    return _tikz(s)


def cours_compter():
    s = []
    for i in range(4):
        y = -i * 0.62
        s += _boite(0, y, 2.2, 0.48, "avancer", "otNavy", "otSky")
        s += _boite(2.35, y, 2.2, 0.48, "tourner", "otNavy", "otSky")
        s.append(_noeud(-0.15, y + 0.24, "tour %d" % (i + 1), "east", "otMuted"))
    s.append(_noeud(0, -2.15, r"$4$ tours $\times$ $2$ instructions $= 8$ instructions exécutées", "north west", "otGreenDark"))
    TRX["cours_compter"] = 4 * 2
    return _tikz(s)


for _nom in ("cours_orientation", "cours_repere", "cours_variable", "cours_compter"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== ÉNONCÉ
TARTINE = [("a", "étaler la confiture sur le pain"), ("b", "prendre une tranche de pain"), ("c", "fais quelque chose de bon"),
           ("d", "ouvrir le pot de confiture"), ("e", "refermer le pot de confiture")]


def tr3608_enonce():
    s = []
    places = [(0, 0), (0.6, -0.72), (0.15, -1.44), (0.75, -2.16), (0.3, -2.88)]
    for (k, t), (x, y) in zip(TARTINE, places):
        s += _boite(x, y, 5.0, 0.55, "%s. %s" % (k, t), "otNavy", "white")
    TRX["3608_enonce"] = len(TARTINE)
    return _tikz(s)


FIGURES["tr3608_enonce"] = tr3608_enonce()


# ====================================================================== CORRIGÉS
def tr3608_q3_corrige():
    s = [r"\begin{tikzpicture}"]
    s += suite_boites(["d. ouvrir le pot", "b. prendre le pain", "a. étaler la confiture", "e. refermer le pot"],
                      "b et d échangés : possible", x0=0.0)
    s += suite_boites(["b. prendre le pain", "a. étaler la confiture", "d. ouvrir le pot", "e. refermer le pot"],
                      "a et d échangés : impossible", "otOrange!85!black", "otOrange!12", x0=5.4)
    s.append(r"\end{tikzpicture}")
    TRX["3608_q3"] = ("bd", "ad")
    return "\n".join(s)


def tr3608_q5_corrige():
    etapes = ["b. prendre une tranche de pain", "étaler le beurre sur le pain", "d. ouvrir le pot",
              "a. étaler la confiture", "e. refermer le pot"]
    s = []
    for i, t in enumerate(etapes):
        y = -i * 0.8
        neuf = i == 1
        s += _boite(0, y, 5.2, 0.55, t, "otOrange!90!black" if neuf else "otGreenDark", "otOrange!20" if neuf else "otGreen!12")
        if i:
            s.append(r"\draw[otGreenDark,line width=.9pt,-{Stealth[length=2mm]}] (2.6,%s) -- (2.6,%s);" % (_n(y + 0.78), _n(y + 0.58)))
    s.append(_noeud(5.4, -0.525, r"\shortstack[l]{nouvelle instruction,\\avant la confiture}", "west", "otOrange!90!black"))
    TRX["3608_q5"] = (etapes.index("étaler le beurre sur le pain"), etapes.index("a. étaler la confiture"))
    return _tikz(s)


def tr3611_q3_corrige():
    code = DONNEES["CODE11"]
    groupes = [("↑", r"\uparrow"), ("→", r"\rightarrow"), ("↓", r"\downarrow")]
    s = []
    x = 0.0
    tot = 0
    for c, m in groupes:
        n = code.count(c)
        tot += n
        w = n * 0.42 + 0.3
        s.append(r"\draw[otGreenDark,line width=.8pt,rounded corners=3pt,fill=otGreen!12] (%s,0) rectangle (%s,0.62);" % (_n(x), _n(x + w)))
        s.append(_noeud(x + w / 2, 0.31, "$" + r"\,".join([m] * n) + "$", "center", "otGreenDark"))
        s.append(_noeud(x + w / 2, -0.12, r"$%d$" % n, "north", "otInk"))
        x += w + 0.25
    s.append(_noeud(0, -0.7, r"$3 + 6 + 2 = %d$ instructions ; version courte : $3\uparrow\ 6\rightarrow\ 2\downarrow$" % tot, "north west", "otGreenDark"))
    TRX["3611_q3"] = tot
    return _tikz(s)


def tr3609_q2_corrige():
    dits = DONNEES["3609"][5]
    s = chaine([r"$5$", r"$15$", r"$%s$" % nombre_fr(dits[-1])], [r"$\times 3$", r"$+ 4$"], 0, "otNavy", "otSky", nom="a")
    s.append(_noeud(0, -0.45, "réponse", "north", "otMuted"))
    s.append(_noeud(2.6, -0.45, "r", "north", "otMuted"))
    s.append(_noeud(5.2, -0.45, "le lutin dit", "north", "otMuted"))
    TRX["3609_q2"] = dits[-1]
    return _tikz(s)


def tr3609_q3_corrige():
    d0, d25 = DONNEES["3609"][0], DONNEES["3609"][2.5]
    s = chaine([r"$0$", r"$0$", r"$%s$" % nombre_fr(d0[-1])], [r"$\times 3$", r"$+ 4$"], 0, "otNavy", "otSky", nom="a")
    s += chaine([r"$2{,}5$", r"$7{,}5$", r"$%s$" % nombre_fr(d25[-1]).replace(",", "{,}")], [r"$\times 3$", r"$+ 4$"], -1.3, "otNavy", "otSky", nom="b")
    TRX["3609_q3"] = (d0[-1], d25[-1])
    return _tikz(s)


def tr3613_q1_corrige():
    code = figure_trace([], (-10, 100, -10, 60), 10, .06, depart=(20, 40), pas_lab=20, fleche=(20, 40, 90),
                        points=[(20, 40, r"$(20 ; 40)$", "south east")])
    TRX["3613_q1"] = (20, 40, 90)
    return code


def tr3613_q5_corrige():
    base = SCRIPTS["3613"]["Lutin"][0]
    lu = _lutin(base + [TournerD(90), Avancer(30)])
    seg = list(lu.segments)
    code = figure_trace(seg[:-1], (-10, 100, -10, 60), 10, .06, depart=(20, 40), pas_lab=20, fleche=(lu.x, lu.y, lu.direction),
                        autres=[([seg[-1]], _EXTRA)])
    TRX["3613_q5"] = (lu.x, lu.y, len(seg))
    return code


def tr3615_q3_corrige():
    pile = depart() + [Avancer(50), TournerG(90)] * 4
    scripts_fig("tr3615_q3_corrige", [(None, pile)])
    lu = _lutin(pile)
    TRX["3615_q3"] = (len(pile) - len(depart()), len(lu.segments), (round(lu.x), round(lu.y)))
    return FIGURES["tr3615_q3_corrige"]


def tr3616_q2_corrige():
    x, y, o, seg = DONNEES["3616"]
    pts = [b for a, b in seg]
    labs = [(px, py, r"$(%s ; %s)$" % (nombre_fr(px), nombre_fr(py)), anc) for (px, py), anc in zip(pts, ("north west", "south west", "south east"))]
    code = figure_trace(seg, (-10, 80, -10, 80), 10, .06, depart=(20, 20), pas_lab=20, fleche=(x, y, o), points=labs)
    TRX["3616_q2"] = [(round(a), round(b)) for a, b in pts]
    return code


def tr3616_q4_corrige():
    base = SCRIPTS["3616"]["Lutin"][0]
    lu = _lutin(base + [Avancer(40)])
    seg = list(lu.segments)
    code = figure_trace(seg[:-1], (-10, 70, -10, 70), 10, .065, depart=(20, 20), pas_lab=20, fleche=(lu.x, lu.y, lu.direction),
                        autres=[([seg[-1]], _EXTRA)])
    TRX["3616_q4"] = (round(lu.x), round(lu.y), round(lu.direction))
    return code


def tr3612_q4_corrige():
    pile = [Drapeau(), Mettre("x", 0), Repeter(7, [Ajouter("x", 4, hl=True)], hl=True), Dire(V("x"))]
    scripts_fig("tr3612_q4_corrige", [(None, pile)], corrige=True)
    TRX["3612_q4"] = executer({"Lutin": [pile]}).dits[-1]
    return FIGURES["tr3612_q4_corrige"]


def tr3612_q5_corrige():
    s = chaine([r"$5$", r"$10$", r"$15$", r"$100$"], [r"$+ 5$", r"$+ 5$", r"$\ldots$"], 0, "otNavy", "otSky", pas=2.3, nom="t")
    for i, t in enumerate(("tour 1", "tour 2", "tour 3", "tour 20")):
        s.append(_noeud(i * 2.3, 0.45, t, "south", "otMuted"))
    s.append(_noeud(-0.6, -0.55, r"au tour $n$ : $5 \times n$ ; au tour $20$ : $5 \times 20 = 100$", "north west", "otGreenDark"))
    TRX["3612_q5"] = 5 * 20
    return _tikz(s)


def tr3617_q1_corrige():
    lu = _lutin(depart() + [Avancer(20), TournerG(90), Avancer(20), TournerD(90)])
    code = figure_trace(lu.segments, (-10, 50, -10, 40), 10, .08, depart=(0, 0), pas_lab=20, fleche=(lu.x, lu.y, lu.direction),
                        points=[(20, 20, r"$(20 ; 20)$", "south east")])
    TRX["3617_q1"] = (round(lu.x), round(lu.y), round(lu.direction))
    return code


def tr3617_q4_corrige():
    lu = _lutin(depart() + [Repeter(6, [Avancer(20), TournerG(90), Avancer(20), TournerD(90)])])
    code = figure_trace(lu.segments, (-10, 130, -10, 130), 10, .04, depart=(0, 0), pas_lab=40, fleche=(lu.x, lu.y, lu.direction),
                        points=[(120, 120, r"$(120 ; 120)$", "north west")])
    TRX["3617_q4"] = (round(lu.x), round(lu.y), len(lu.segments))
    return code


def tr3617_q5_corrige():
    lu = _lutin(depart() + [Repeter(4, [Avancer(20), TournerG(90), Avancer(30), TournerD(90)])])
    code = figure_trace(lu.segments, (-10, 90, -10, 130), 10, .04, depart=(0, 0), pas_lab=40, fleche=(lu.x, lu.y, lu.direction),
                        points=[(80, 120, r"$(80 ; 120)$", "north west")])
    TRX["3617_q5"] = (round(lu.x), round(lu.y))
    return code


def tr3623_q1_corrige():
    code = DONNEES["CODE23"]
    pts = marcher(code)
    TRX["3623_q1"] = (len(code), pts[-1])
    return quadrillage(10, 6, (0, 0), (8, 4), [], chemin=pts)


def tr3623_q5_corrige():
    code = DONNEES["CODE23B"]
    s = []
    for i in range(4):
        x = i * 1.75
        bloc = code[3 * i:3 * i + 3]
        m = r"\,".join({"→": r"\rightarrow", "↑": r"\uparrow"}[c] for c in bloc)
        s += _boite(x, 0, 1.55, 0.6, "$%s$" % m, "otGreenDark", "otGreen!12")
        s.append(_noeud(x + 0.775, -0.12, "tour %d" % (i + 1), "north", "otMuted"))
    s.append(_noeud(0, -0.7, r"$4 \times 3 = %d$ instructions sans répétition" % len(code), "north west", "otGreenDark"))
    TRX["3623_q5"] = len(code)
    return _tikz(s)


def tr3628_q1_corrige():
    lu = _lutin(depart() + [Repeter(4, [Avancer(30), TournerG(90)])])
    code = figure_trace(lu.segments, (-10, 50, -10, 40), 10, .075, depart=(0, 0), pas_lab=10, fleche=(lu.x, lu.y, lu.direction))
    TRX["3628_q1"] = (round(lu.x), round(lu.y), round(lu.direction))
    return code


def tr3628_q5_corrige():
    lu = _lutin(depart() + [Repeter(5, [Repeter(4, [Avancer(20), TournerG(90)]), Avancer(30)])])
    code = figure_trace(lu.segments, (-10, 160, -10, 30), 10, .042, depart=(0, 0), pas_lab=30, fleche=(lu.x, lu.y, lu.direction))
    TRX["3628_q5"] = (round(lu.x), round(lu.y))
    return code


for _nom in ("tr3608_q3_corrige", "tr3608_q5_corrige", "tr3611_q3_corrige", "tr3609_q2_corrige", "tr3609_q3_corrige",
             "tr3613_q1_corrige", "tr3613_q5_corrige", "tr3615_q3_corrige", "tr3616_q2_corrige", "tr3616_q4_corrige",
             "tr3612_q4_corrige", "tr3612_q5_corrige", "tr3617_q1_corrige", "tr3617_q4_corrige", "tr3617_q5_corrige",
             "tr3623_q1_corrige", "tr3623_q5_corrige", "tr3628_q1_corrige", "tr3628_q5_corrige"):
    FIGURES[_nom] = globals()[_nom]()
