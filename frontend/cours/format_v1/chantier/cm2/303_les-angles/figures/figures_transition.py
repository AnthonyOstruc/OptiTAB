# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (tikz(), node(), polar(), xy(),
ray(), arc(), sector(), angle(), rightmark(), fan(), VE, OR du chapitre). Les ouvertures dessinées sont recalculées ici
(TRX) et recontrôlées dans verif_transition_303.py. Le dictionnaire C du chapitre n'est pas modifié."""

TRX = {}
_G = "otGreenDark"
_O = "otOrange!85!black"


def _ouverture(u, v):
    """Angle en degrés entre deux vecteurs, recalculé à partir des points dessinés."""
    c = (u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))
    return round(math.degrees(math.acos(max(-1, min(1, c)))), 4)


def _seg(p, q, c, style="line width=1pt"):
    return rf"\draw[{c},{style}] {xy(p)}--{xy(q)};"


# ====================================================================== COURS
def cours_sommet():
    L = angle(0, 0, 55, r=2.6, c="otNavy")
    L.append(node(0, -.45, "sommet $O$", _G))
    L.append(node(2.2, -.4, "côté", "otNavy"))
    p = polar(0, 0, 2.0, 55)
    L.append(node(p[0] - .37, p[1] + .26, "côté", "otNavy"))
    L.append(node(*polar(0, 0, 1.75, 27.5), "ouverture", _G, r"font=\small"))
    TRX["cours_sommet"] = _ouverture(polar(0, 0, 1, 0), polar(0, 0, 1, 55))
    return tikz(L)


PORTES = [(40, "aigu"), (90, "droit"), (130, "obtus")]


def cours_porte():
    L, ouv = [], []
    for k, (a, nom) in enumerate(PORTES):
        x = [0, 3.3, 6.9][k]
        L.append(rf"\draw[otMuted,line width=3pt] ({x},0)--({x + 1.9},0);")
        L.append(sector(x, 0, .5, 0, a, fill="otGreenDark!15"))
        L.append(arc(x, 0, .5, 0, a, _G))
        p = polar(x, 0, 1.6, a)
        L.append(rf"\draw[otNavy,line width=3pt] ({x},0)--{xy(p)};")
        L.append(rf"\fill[otInk] ({x},0) circle (2pt);")
        if a == 90:
            L.append(rightmark(x, 0, c=_G))
        L.append(node(x + (.9 if a < 120 else .3), -.45, nom, _G))
        ouv.append(_ouverture((1, 0), (p[0] - x, p[1])))
    L.append(node(3.6, -1.05, "porte (bleu) et mur (gris), vus de dessus", "otInk"))
    TRX["cours_porte"] = tuple(ouv)
    return tikz(L)


EQUERRE = [(55, "aigu : à l'intérieur"), (90, "droit : sur le bord"), (120, "obtus : à l'extérieur")]


def cours_equerre():
    L, ouv = [], []
    for k, (a, nom) in enumerate(EQUERRE):
        x = [0, 3.2, 6.6][k]
        L.append(rf"\draw[{_O},fill=otOrange!18,line width=.8pt] ({x},0)--({x + 1.3},0)--({x},1.05)--cycle;")
        L.append(rightmark(x, 0, c=_O))
        L.append(ray(x, 0, 1.9, 0, "otNavy"))
        L.append(ray(x, 0, 1.9, a, _G))
        L.append(rf"\fill[otNavy] ({x},0) circle (1.4pt);")
        L.append(node(x + .75, -.45, nom.split(" :")[0], _G))
        ouv.append(a)
    L.append(node(3.6, -1.0, "coin de l'équerre sur le sommet, un bord sur un côté", "otInk"))
    TRX["cours_equerre"] = tuple(ouv)
    return tikz(L)


HEURES = [(3, "droit"), (1, "aigu"), (5, "obtus")]


def cours_horloge():
    L, ouv = [], []
    for k, (h, nom) in enumerate(HEURES):
        x = 2.8 * k
        L.append(rf"\draw[otNavy,line width=1pt,fill=white] ({x},0) circle (1);")
        for t in range(12):
            p, q = polar(x, 0, .86, 90 - 30 * t), polar(x, 0, 1, 90 - 30 * t)
            L.append(rf"\draw[otMuted,line width=.6pt] {xy(p)}--{xy(q)};")
        a_h = 90 - 30 * h
        L.append(sector(x, 0, .42, a_h, 30 * h, fill="otGreenDark!20"))
        L.append(arc(x, 0, .42, a_h, 30 * h, _G))
        L.append(rf"\draw[otNavy,line width=1.2pt] ({x},0)--{xy(polar(x, 0, .8, 90))};")
        L.append(rf"\draw[otInk,line width=2.4pt] ({x},0)--{xy(polar(x, 0, .55, a_h))};")
        L.append(rf"\fill[otInk] ({x},0) circle (1.6pt);")
        L.append(node(x, -1.35, f"${h}$ h : {nom}", _G))
        ouv.append(_ouverture(polar(0, 0, 1, 90), polar(0, 0, 1, a_h)))
    TRX["cours_horloge"] = tuple(ouv)
    return tikz(L)


def cours_calque():
    L = angle(0, 0, 50, r=2.0, c="otNavy")
    L.append(node(-.35, .25, "$A$"))
    L += angle(3.4, 0, 75, r=2.2, c="otNavy")
    L.append(node(3.05, .25, "$B$"))
    L += [ray(3.4, 0, 1.75, 0, _O, "dashed"), ray(3.4, 0, 1.75, 50, _O, "dashed"), arc(3.4, 0, 1.0, 0, 50, _O)]
    L.append(node(5.45, 1.45, "calque de $A$", _O, r"font=\small"))
    L.append(node(2.6, -.55, "sommet sur sommet, un côté sur un côté", "otInk"))
    L.append(node(2.6, -1.1, "le côté de $B$ passe à l'extérieur : $B$ est plus grand que $A$", _G))
    TRX["cours_calque"] = (50, 75)
    return tikz(L)


def cours_eventail():
    L = angle(0, 0, 30, r=1.45, c="otNavy", label="$G$")
    L.append(node(.7, -.45, "gabarit $G$"))
    L += fan(3.6, 0, 4, 30, r=2.0, corr=True, old=0)
    L.append(rf"\fill[{_G}] (3.6,0) circle (1.4pt);")
    for k in range(4):
        L.append(node(*polar(3.6, 0, 1.25, 30 * k + 15), "$G$", _G, r"font=\small"))
    L.append(node(3.6, -.45, "un seul sommet", _G))
    L.append(node(2.6, -1.0, r"$4$ reports collés : le quadruple de $G$", _G))
    TRX["cours_eventail"] = 4 * 30
    return tikz(L)


TRI_R = [(0, 0), (2.4, 0), (0, 1.8)]
TRI_O = [(3.4, 0), (6.4, 0), (4.2, .8)]


def cours_triangles():
    L = [rf"\draw[otNavy,line width=1pt,fill=otSky] {xy(TRI_R[0])}--{xy(TRI_R[1])}--{xy(TRI_R[2])}--cycle;"]
    L.append(rightmark(0, 0, c=_G))
    L.append(rf"\draw[otNavy,line width=1pt,fill=otSky] {xy(TRI_O[0])}--{xy(TRI_O[1])}--{xy(TRI_O[2])}--cycle;")
    A, B, C = TRI_O
    d1 = math.degrees(math.atan2(A[1] - C[1], A[0] - C[0]))
    d2 = math.degrees(math.atan2(B[1] - C[1], B[0] - C[0]))
    L.append(sector(C[0], C[1], .35, round(d1, 3), round(d2 - d1, 3), fill="otGreenDark!25"))
    L.append(arc(C[0], C[1], .35, round(d1, 3), round(d2 - d1, 3), _G))
    L.append(node(1.1, -.45, "un angle droit", _G))
    L.append(node(4.9, -.45, "un angle obtus", _G))
    L.append(node(3.2, -1.0, "les deux autres angles de chaque triangle sont aigus", "otInk"))
    u = (TRI_R[1][0] - TRI_R[0][0], TRI_R[1][1] - TRI_R[0][1])
    v = (TRI_R[2][0] - TRI_R[0][0], TRI_R[2][1] - TRI_R[0][1])
    TRX["cours_triangles"] = (_ouverture(u, v), _ouverture((A[0] - C[0], A[1] - C[1]), (B[0] - C[0], B[1] - C[1])))
    return tikz(L)


# ================================================================== CORRIGÉS
def tr4095_q3_corrige():
    B = (0, 0)
    A, C = polar(0, 0, 1.9, 0), polar(0, 0, 1.9, 65)
    L = [sector(0, 0, .55, 0, 65, fill="otGreenDark!15")]
    L += [ray(0, 0, 2.6, 0, "otNavy"), ray(0, 0, 2.6, 65, "otNavy"), arc(0, 0, .55, 0, 65, _G)]
    L.append(_seg(A, C, _O, "line width=1pt,dashed"))
    dAC = math.degrees(math.atan2(C[1] - A[1], C[0] - A[0]))
    L.append(sector(A[0], A[1], .45, round(dAC, 3), round(180 - dAC, 3), fill="otOrange!25"))
    L.append(arc(A[0], A[1], .45, round(dAC, 3), round(180 - dAC, 3), _O))
    for P in (A, B, C):
        L.append(rf"\fill[otNavy] {xy(P)} circle (1.4pt);")
    L += [node(-.25, -.3, "$B$"), node(1.9, -.32, "$A$"), node(C[0] - .38, C[1] + .15, "$C$")]
    L.append(node(.9, -.85, r"$\widehat{CBA}$ : sommet $B$, l'angle marqué", _G))
    L.append(node(.9, -1.4, r"$\widehat{BAC}$ : sommet $A$, un autre angle", _O))
    TRX["4095_q3"] = (_ouverture(A, C), _ouverture((-A[0], -A[1]), (C[0] - A[0], C[1] - A[1])))
    return tikz(L)


def tr4096_q3_corrige():
    L = []
    for a, r, c in [(125, 1.25, _G), (90, .95, _O), (50, .62, "otNavy")]:
        L.append(sector(0, 0, r, 0, a, fill={_G: "otGreenDark!12", _O: "otOrange!18", "otNavy": "otSky"}[c]))
    for (lab, a, _), r, c in zip(TYPES, [.62, .95, 1.25], ["otNavy", _O, _G]):
        L.append(arc(0, 0, r, 0, a, c))
        L.append(ray(0, 0, 2.3, a, c))
        L.append(node(*polar(0, 0, 2.6, a), f"${lab}$", c))
    L.append(ray(0, 0, 2.3, 0, "otNavy"))
    L.append(rightmark(0, 0, 0, _O))
    L.append(rf"\fill[otNavy] (0,0) circle (1.4pt);")
    L.append(node(.6, -.45, "même sommet, même premier côté", "otInk"))
    L.append(node(.6, -1.0, "du plus petit au plus grand : $A$, $B$, $C$", _G))
    TRX["4096_q3"] = tuple(a for _, a, _ in TYPES)
    return tikz(L)


def tr4098_q1_corrige():
    L = angle(0, 0, 70, r=2.0, c="otNavy")
    L += [ray(0, 0, 1.6, 0, _O, "dashed"), ray(0, 0, 1.6, 70, _O, "dashed")]
    L.append(node(-.35, .2, "$A$"))
    L.append(node(.75, -.4, "calque de $A$", _O, r"font=\small"))
    x, y = 5.4, .6
    L += angle(x, y, 70, 125, 2.3, "otNavy")
    L += [ray(x, y, 1.7, 125, _O, "dashed"), ray(x, y, 1.7, 195, _O, "dashed")]
    L.append(node(x + .35, y, "$B$"))
    L.append(rf"\draw[{_O},->,line width=.9pt] (1.9,1.7) to[bend left=25] node[above,text={_O},font=\small] {{tourner}} (3.6,2.3);")
    L.append(node(2.7, -.9, "sommet sur sommet, les deux côtés superposés", _G))
    L.append(node(2.7, -1.45, "$A$ et $B$ ont la même ouverture", _G))
    TRX["4098_q1"] = (_ouverture(polar(0, 0, 1, 0), polar(0, 0, 1, 70)), _ouverture(polar(0, 0, 1, 125), polar(0, 0, 1, 195)))
    return tikz(L)


def tr4104_q3_corrige():
    L = fan(0, 0, 3, 20, r=1.7)
    L += fan(3.8, 0, 2, 40, r=1.7)
    L += [rf"\fill[otNavy] (0,0) circle (1.4pt);", rf"\fill[otNavy] (3.8,0) circle (1.4pt);"]
    L.append(node(.8, -.45, r"$A$ : $3$ reports de $G$", "otNavy"))
    L.append(node(4.4, -.45, r"$B$ : $2$ reports de $H$", "otNavy"))
    L.append(node(2.6, -1.0, r"$3>2$, pourtant $B$ est le plus ouvert", _O))
    L.append(node(2.6, -1.55, "comparer avec un même gabarit", _G))
    TRX["4104_q3"] = (3 * 20, 2 * 40)
    return tikz(L)


def tr4105_q3_corrige():
    L = angle(0, 0, 115, r=2.4, c="otNavy")
    L.append(node(.5, -1.3, "modèle", "otNavy"))
    x = 4.4
    L += angle(x, 0, 115, -25, 1.3, _G)
    L += [ray(x, 0, 2.3, -25, _O, "dashed"), ray(x, 0, 2.3, 90, _O, "dashed")]
    L.append(node(x + 1.35, 1.45, "calque du modèle", _O, r"font=\small"))
    L.append(node(x, -1.3, "reproduction", _G))
    L.append(node(2.3, -1.85, "côtés plus courts, même ouverture : c'est juste", _G))
    TRX["4105_q3"] = (115, _ouverture(polar(0, 0, 1, -25), polar(0, 0, 1, 90)))
    return tikz(L)


def tr4106_q2_corrige():
    a, b = 35, 70
    L = [sector(0, 0, 1.8, 0, a, fill="otOrange!20"), sector(0, 0, 1.8, a, b, fill="otGreenDark!15")]
    L += [ray(0, 0, 2.3, 0, _G), ray(0, 0, 2.3, a, "otMuted", "dashed"), ray(0, 0, 2.3, a + b, _G)]
    L.append(rf"\draw[{_O},dashed,line width=1pt] (0,0)--(0,1.95);")
    L.append(rightmark(0, 0, c=_O))
    L += [node(*polar(0, 0, 1.15, a / 2), "$a$", "otNavy"), node(*polar(0, 0, 1.2, a + b / 2), "$b$", "otNavy")]
    L.append(node(.75, 2.1, "équerre", _O, r"font=\small"))
    L.append(rf"\fill[{_G}] (0,0) circle (1.4pt);")
    L.append(node(.9, -.45, "côtés extérieurs en vert", _G))
    L.append(node(.9, -1.0, "le côté de $b$ dépasse l'équerre : somme obtuse", _G))
    TRX["4106_q2"] = a + b
    return tikz(L)


def tr4107_q3_corrige():
    a = 120
    L = [sector(0, 0, 1.6, 0, a / 2, fill="otGreenDark!15"), sector(0, 0, 1.6, a / 2, a / 2, fill="otSky")]
    L += [ray(0, 0, 2.3, 0, "otNavy"), ray(0, 0, 2.3, a, "otNavy")]
    L.append(rf"\draw[{_G},dashed,line width=1.1pt] (0,0)--{xy(polar(0, 0, 2.2, a / 2))};")
    L.append(rf"\draw[{_O},dashed,line width=1pt] (0,0)--(0,2.0);")
    L.append(rightmark(0, 0, c=_O))
    L += [arc(0, 0, .55, 0, a / 2, _G), arc(0, 0, .55, a / 2, a / 2, _G)]
    L.append(node(*polar(0, 0, 2.5, a / 2), "pli", _G))
    L.append(node(.25, 2.25, "équerre", _O, r"font=\small"))
    L.append(node(.2, -.45, "chaque moitié tient dans le coin droit", _G))
    L.append(node(.2, -1.0, "les deux moitiés sont aiguës", _G))
    TRX["4107_q3"] = a / 2
    return tikz(L)


def tr4108_q3_corrige():
    L = []
    for x in (0, 1.25, 2.5):
        L += angle(x, 0, 35, r=1.0, c=_O, fill=False)
    L.append(node(1.5, -.45, "trois sommets différents", _O))
    L.append(node(1.5, -1.0, "ce n'est pas un angle", _O))
    L += fan(5.0, 0, 3, 35, r=1.7, corr=True, old=0)
    L.append(rf"\fill[{_G}] (5.0,0) circle (1.4pt);")
    L.append(node(5.4, -.45, "un sommet commun", _G))
    L.append(node(5.4, -1.0, "le triple de $G$", _G))
    TRX["4108_q3"] = 3 * 35
    return tikz(L)


def tr4112_q3_corrige():
    L = [sector(0, 0, .62, 0, 60, fill="otOrange!20")]
    L += [ray(0, 0, 1.5, 0, _O), ray(0, 0, 1.5, 60, _O), arc(0, 0, .62, 0, 60, _O)]
    L.append(rf"\draw[otMuted,dashed,line width=.8pt] (2,-.3)--(2,1.9);")
    m = lambda p: (round(4 - p[0], 5), p[1])
    P0, P1 = m(polar(0, 0, 1.5, 0)), m(polar(0, 0, 1.5, 60))
    L.append(sector(4, 0, .62, 120, 60, fill="otGreenDark!15"))
    L += [rf"\draw[->,{_G},line width=1pt] (4,0)--{xy(P0)};", rf"\draw[->,{_G},line width=1pt] (4,0)--{xy(P1)};"]
    L.append(arc(4, 0, .62, 120, 60, _G))
    L.append(node(.6, -.45, "gabarit", _O))
    L.append(node(3.5, -.45, "retourné", _G))
    L.append(node(2, -1.0, "retourner ne change pas l'ouverture", _G))
    TRX["4112_q3"] = (_ouverture(polar(0, 0, 1, 0), polar(0, 0, 1, 60)), _ouverture((P0[0] - 4, P0[1]), (P1[0] - 4, P1[1])))
    return tikz(L)


def tr4114_q3_corrige():
    L = [sector(0, 0, 1.5, 0, 90, fill="otOrange!20"), sector(0, 0, 1.5, 90, 45, fill="otGreenDark!20")]
    L += [ray(0, 0, 2.3, 0, "otNavy"), ray(0, 0, 2.3, 135, "otNavy")]
    L.append(rf"\draw[{_O},line width=1pt] (0,0)--(0,1.5);")
    L.append(rightmark(0, 0, c=_O))
    L.append(node(.75, .8, "droit", _O, r"font=\small"))
    L.append(node(*polar(0, 0, 1.05, 112.5), r"$45^\circ$", _G, r"font=\small"))
    L.append(rf"\fill[otNavy] (0,0) circle (1.4pt);")
    L.append(node(.3, -.45, "le côté dépasse le gabarit droit", _G))
    L.append(node(.3, -1.0, r"$135-90=45$ : l'angle est obtus", _G))
    TRX["4114_q3"] = 90 + 45
    return tikz(L)


for _nom in ("cours_sommet", "cours_porte", "cours_equerre", "cours_horloge", "cours_calque", "cours_eventail",
             "cours_triangles", "tr4095_q3_corrige", "tr4096_q3_corrige", "tr4098_q1_corrige", "tr4104_q3_corrige",
             "tr4105_q3_corrige", "tr4106_q2_corrige", "tr4107_q3_corrige", "tr4108_q3_corrige", "tr4112_q3_corrige",
             "tr4114_q3_corrige"):
    FIGURES[_nom] = globals()[_nom]()
