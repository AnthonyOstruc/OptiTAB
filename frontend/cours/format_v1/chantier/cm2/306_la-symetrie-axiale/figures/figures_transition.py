# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), xy(), sc(), line(),
point(), polygon(), grid(), reflect(), cell(), reflect_cell(), S, VERTICAL, FLAG, DOWN_POINTS, TRIANGLE, GLIDE_*,
INVERSE, LOGO, MOTIF, axes VAX/HAX/UPAX/DOWNAX du chapitre). Toutes les images sont calculées par reflect() et
recontrôlées dans verif_transition_306.py (TRX). Le dictionnaire C du chapitre n'est pas modifié."""

TRX = {}
_G = GREEN
_O = "otOrange!85!black"


def _n(x, y, t, c=BLUE, style=""):
    return rf'\node[text={c}{"," + style if style else ""}] at ({x:.6f},{y:.6f}) {{{t}}};'


def _fleche(p, q, c, style=""):
    return rf"\draw[{c},line width=.9pt,<->{',' + style if style else ''}] {xy(sc(p))}--{xy(sc(q))};"


def _courbe(p, q, c, texte, cote="above", bend="left=35"):
    return rf"\draw[{c},line width=.9pt,->] {xy(p)} to[bend {bend}] node[{cote},text={c},font=\small] {{{texte}}} {xy(q)};"


# ====================================================================== COURS
PLI_GAUCHE = [(.6, 1.0), (1.6, .6), (2.0, 1.4), (1.3, 2.3)]


def cours_pliage():
    L = [rf"\draw[otMuted,fill=otSky!40,line width=.8pt] (0,0) rectangle (5,3);"]
    L.append(rf"\draw[{_O},dashed,line width=1.3pt] (2.5,-.15)--(2.5,3.15);")
    droite = [(round(5 - x, 6), y) for x, y in PLI_GAUCHE]
    L.append(rf"\draw[{BLUE},fill={BLUE}!15,line width=1pt] " + "--".join(xy(p) for p in PLI_GAUCHE) + "--cycle;")
    L.append(rf"\draw[{_G},fill={_G}!15,line width=1pt] " + "--".join(xy(p) for p in droite) + "--cycle;")
    L.append(_courbe((1.2, 3.25), (3.8, 3.25), "otInk", "plier"))
    L.append(_n(2.5, -.5, "les deux moitiés se superposent", _G))
    L.append(_n(2.5, -1.05, "le pli est l'axe de symétrie", _O))
    TRX["cours_pliage"] = all(abs((x + u) / 2 - 2.5) < 1e-9 and y == v for (x, y), (u, v) in zip(PLI_GAUCHE, droite))
    return pic(L)


CONS = {"A": (1, 1), "B": (3, 1), "C": (1, 4)}
CONSAX = ("v", 4)


def cours_conserve():
    L = grid(8, 5, CONSAX)
    q = {n: reflect(p, CONSAX) for n, p in CONS.items()}
    L += [polygon(list(CONS.values())), polygon(list(q.values()), GREEN)]
    for n, p in CONS.items():
        L += point(p, n, dx=-.25 if n != "B" else .25, dy=-.22 if n != "C" else .22)
    for n, p in q.items():
        L += point(p, n + "'", GREEN, dx=.28 if n != "B" else -.28, dy=-.22 if n != "C" else .22)
    for a, b, c in [(CONS["A"], CONS["B"], CONS["C"]), (q["A"], q["B"], q["C"])]:
        u, v = (b[0] - a[0], b[1] - a[1]), (c[0] - a[0], c[1] - a[1])
        nu, nv = math.hypot(*u), math.hypot(*v)
        p1 = (a[0] + .35 * u[0] / nu, a[1] + .35 * u[1] / nu)
        p2 = (a[0] + .35 * v[0] / nv, a[1] + .35 * v[1] / nv)
        p3 = (p1[0] + p2[0] - a[0], p1[1] + p2[1] - a[1])
        L.append(rf"\draw[{_G},line width=.7pt] {xy(sc(p1))}--{xy(sc(p3))}--{xy(sc(p2))};")
    L.append(_n(2, -.6, "mêmes longueurs, mêmes angles", _G))
    L.append(_n(2, -1.15, "la figure est seulement retournée", _G))
    d = lambda p, r: math.hypot(r[0] - p[0], r[1] - p[1])
    TRX["cours_conserve"] = (d(CONS["A"], CONS["B"]), d(q["A"], q["B"]), d(CONS["B"], CONS["C"]), d(q["B"], q["C"]))
    return pic(L)


LETTRES = {
    "A": ([[(0, 0), (.5, 1.6), (1.0, 0)], [(.25, .8), (.75, .8)]], [("v", .5)]),
    "E": ([[(.9, 0), (0, 0), (0, 1.6), (.9, 1.6)], [(0, .8), (.7, .8)]], [("h", .8)]),
    "H": ([[(0, 0), (0, 1.6)], [(1.0, 0), (1.0, 1.6)], [(0, .8), (1.0, .8)]], [("v", .5), ("h", .8)]),
    "F": ([[(0, 0), (0, 1.6), (.9, 1.6)], [(0, .8), (.6, .8)]], []),
}


def _sym_lettre(traits, ax):
    k, c = ax
    f = (lambda p: (2 * c - p[0], p[1])) if k == "v" else (lambda p: (p[0], 2 * c - p[1]))
    segs = set()
    for t in traits:
        for a, b in zip(t, t[1:]):
            segs.add(tuple(sorted([(round(a[0], 6), round(a[1], 6)), (round(b[0], 6), round(b[1], 6))])))
    img = set()
    for a, b in segs:
        fa, fb = f(a), f(b)
        img.add(tuple(sorted([(round(fa[0], 6), round(fa[1], 6)), (round(fb[0], 6), round(fb[1], 6))])))
    return segs == img


def cours_lettres():
    L, ok = [], []
    for k, (lettre, (traits, axes)) in enumerate(LETTRES.items()):
        ox = 1.9 * k
        for t in traits:
            L.append(rf"\draw[{BLUE},line width=2.4pt,line cap=round,line join=round] " + "--".join(xy((ox + x, y)) for x, y in t) + ";")
        for kind, c in axes:
            if kind == "v":
                L.append(rf"\draw[{_G},dashed,line width=1pt] ({ox + c},-.3)--({ox + c},1.9);")
            else:
                L.append(rf"\draw[{_G},dashed,line width=1pt] ({ox - .3},{c})--({ox + 1.3},{c});")
        L.append(_n(ox + .5, -.65, ["$1$ axe", "$1$ axe", "$2$ axes", "aucun axe"][k], _G if axes else _O))
        ok.append(all(_sym_lettre(traits, ax) for ax in axes) and not (lettre == "F" and (_sym_lettre(traits, ("v", .45)) or _sym_lettre(traits, ("h", .8)))))
    TRX["cours_lettres"] = tuple(ok)
    return pic(L)


GL_FLAG = {"S": (1, 1), "T": (1, 3), "U": (2, 3), "V": (1, 2)}
GLAX = ("v", 3)


def _drapeau(q, c, style=""):
    return [polygon([q["T"], q["U"], q["V"]], c, style), line(sc(q["S"]), sc(q["T"]), c, style)]


def cours_glissement():
    L = []
    for k in range(2):
        L.append(rf"\begin{{scope}}[xshift={4.0 * k}cm]")
        L += grid(6, 4, GLAX)
        L += _drapeau(GL_FLAG, BLUE)
        if k == 0:
            L += _drapeau({n: reflect(p, GLAX) for n, p in GL_FLAG.items()}, GREEN)
            L.append(_n(1.5, -.55, "retourné : symétrique", _G))
        else:
            L += _drapeau({n: (p[0] + 4, p[1]) for n, p in GL_FLAG.items()}, _O, "dashed")
            L.append(_n(1.5, -.55, "glissé : pas symétrique", _O))
        L.append(r"\end{scope}")
    img = {n: reflect(p, GLAX) for n, p in GL_FLAG.items()}
    TRX["cours_glissement"] = (img["U"][0] < img["T"][0], GL_FLAG["U"][0] + 4 > GL_FLAG["T"][0] + 4)
    return pic(L)


# ================================================================== CORRIGÉS
def tr4158_q3_corrige():
    L = grid(8, 6, VAX)
    L[2] = "% titre remplacé par la flèche de pliage"
    for n in ("A", "B"):
        L += point(VERTICAL[n], n, "otMuted")
    M = VERTICAL["M"]
    L.append(rf"\draw[{_G},line width=1.2pt] {xy(sc(M))} circle (.17);")
    L += point(M, "M", _G, dx=.55, dy=.2)
    L.append(_courbe((1.0, 3.2), (3.0, 3.2), "otInk", "plier"))
    L.append(_n(2, -.6, "$M$ est sur l'axe : $M'$ est $M$", _G))
    TRX["4158_q3"] = reflect(M, VAX) == M
    return pic(L)


def tr4159_q3_corrige():
    L = grid(8, 8, HAX)
    q = {n: reflect(p, HAX) for n, p in FLAG.items()}
    L += [polygon([FLAG[n] for n in "TUV"], "otMuted"), line(sc(FLAG["S"]), sc(FLAG["T"]), "otMuted")]
    L += [polygon([q[n] for n in "TUV"], GREEN), line(sc(q["S"]), sc(q["T"]), GREEN)]
    L += point(q["S"], "S'", GREEN, dx=.32, dy=0) + point(q["T"], "T'", GREEN, dx=-.3, dy=-.2)
    L += [_fleche((1.2, 4), (1.2, q["S"][1]), _G), _fleche((.5, 4), (.5, q["T"][1]), _O)]
    L += [_n(sc((1.2, 0))[0] + .22, sc((0, 3.5))[1], "$1$", _G, r"font=\small"), _n(sc((.5, 0))[0] - .2, sc((0, 2.5))[1], "$3$", _O, r"font=\small")]
    L.append(_n(2, -.6, "$S'$ : $1$ intervalle, le plus proche", _G))
    L.append(_n(2, -1.15, "$T'$ en bas : le mât est retourné", _O))
    TRX["4159_q3"] = (abs(q["S"][1] - 4), abs(q["T"][1] - 4), q["T"][1] < q["S"][1])
    return pic(L)


def tr4161_q1_corrige():
    L = grid(6, 6, DOWNAX)
    O, A, B = DOWN_POINTS["O"], DOWN_POINTS["A"], DOWN_POINTS["B"]
    A2, B2 = reflect(A, DOWNAX), reflect(B, DOWNAX)
    L += [line(sc(O), sc((A[0], O[1])), "otMuted", "dotted,line width=1.4pt"), line(sc((A[0], O[1])), sc(A), "otMuted", "dotted,line width=1.4pt")]
    L += [line(sc(O), sc((A2[0], O[1])), GREEN, "dotted,line width=1.4pt"), line(sc((A2[0], O[1])), sc(A2), GREEN, "dotted,line width=1.4pt")]
    L += point(O, "O", dx=-.28, dy=.2) + point(A, "A", dx=-.28, dy=-.2) + point(B, "B", dx=.05, dy=-.3)
    L += point(A2, "A'", GREEN, dx=.32, dy=.1) + point(B2, "B'", GREEN, dx=.3, dy=-.22)
    L.append(_n(1.5, -.6, "$A$ : $2$ à gauche, $1$ en bas", BLUE))
    L.append(_n(1.5, -1.15, "$A'$ : $1$ à droite, $2$ en haut", _G))
    L.append(_n(1.5, -1.7, "$B$ : $1$ en bas ; $B'$ : $1$ à droite", _G))
    TRX["4161_q1"] = ((A[0] - O[0], A[1] - O[1]), (A2[0] - O[0], A2[1] - O[1]), (B2[0] - O[0], B2[1] - O[1]))
    return pic(L)


def tr4172_q3_corrige():
    L = grid(10, 6, TRIAX)
    L[2] = "% titre remplacé par la flèche du calque"
    q = {n: reflect(p, TRIAX) for n, p in TRIANGLE.items()}
    L += [polygon(list(TRIANGLE.values())), polygon(list(q.values()), GREEN)]
    L.append(rf"\draw[{_O},dashed,line width=1.4pt] " + "--".join(xy(sc(q[n])) for n in "ABC") + "--cycle;")
    L.append(_courbe((1.2, 3.25), (3.8, 3.25), _O, "retourner le calque", bend="left=30"))
    L.append(_n(2.5, -.6, "le calque retourné se pose exactement sur $A'B'C'$", _G))
    L.append(_n(2.5, -1.15, "même taille, mêmes angles", _G))
    d = lambda p, r: round(math.hypot(r[0] - p[0], r[1] - p[1]), 9)
    TRX["4172_q3"] = all(d(TRIANGLE[a], TRIANGLE[b]) == d(q[a], q[b]) for a, b in ("AB", "BC", "CA"))
    return pic(L)


RECT_D = [(0, 0), (3.2, 0), (3.2, 1.6), (0, 1.6)]


def tr4162_q3_corrige():
    u = (3.2 / math.hypot(3.2, 1.6), 1.6 / math.hypot(3.2, 1.6))
    refl = lambda p: (2 * (p[0] * u[0] + p[1] * u[1]) * u[0] - p[0], 2 * (p[0] * u[0] + p[1] * u[1]) * u[1] - p[1])
    img = [refl(p) for p in RECT_D]
    L = [rf"\draw[otMuted,dashed,line width=1pt] " + "--".join(xy(p) for p in img) + "--cycle;"]
    L.append(rf"\draw[{BLUE},fill={BLUE}!10,line width=1pt] " + "--".join(xy(p) for p in RECT_D) + "--cycle;")
    L.append(rf"\draw[{_O},line width=1.3pt] (-.3,-.15)--(3.5,1.75);")
    L.append(_n(1.6, -1.45, "plié sur la diagonale, le rectangle", _G))
    L.append(_n(1.6, -2.0, "ne se superpose pas : pas un axe", _G))
    TRX["4162_q3"] = sorted((round(x, 6), round(y, 6)) for x, y in img) != sorted((float(x), float(y)) for x, y in RECT_D)
    return pic(L)


def tr4177_q1_corrige():
    L = grid(8, 6, GLIDEAX) + [polygon(GLIDE_ORIGINAL), polygon(GLIDE_BAD, "otMuted", "dashed")]
    P, R = (3, 2), (7, 2)
    L += [_fleche((P[0], 2.6), (4, 2.6), _G), _fleche((4, 2.6), (R[0], 2.6), _O)]
    L += [_n(sc((3.5, 0))[0], sc((0, 2.6))[1] + .22, "$1$", _G, r"font=\small"), _n(sc((5.5, 0))[0], sc((0, 2.6))[1] + .22, "$3$", _O, r"font=\small")]
    L += point(P, "P", dx=-.3, dy=-.15) + point(R, "R", "otMuted", dx=.3, dy=-.15)
    L.append(_n(2, -.6, "$P$ : $1$ intervalle ; $R$ : $3$ intervalles", _G))
    L.append(_n(2, -1.15, "$R$ n'est pas l'image de $P$", _O))
    TRX["4177_q1"] = (abs(4 - P[0]), abs(R[0] - 4), reflect(P, GLIDEAX) != R)
    return pic(L)


def tr4175_q1_corrige():
    L = grid(8, 8, HAX) + [polygon(list(INVERSE.values()))]
    for n in "AB":
        p = INVERSE[n]
        q = reflect(p, HAX)
        x = p[0] - .45 if n == "A" else p[0] + .45
        L += [_fleche((x, 4), (x, p[1]), "otMuted"), _fleche((x, 4), (x, q[1]), _G)]
        L.append(_n(sc((x, 0))[0] + (-.22 if n == "A" else .22), sc((0, 2.5))[1], "$3$", "otMuted", r"font=\small"))
        L.append(_n(sc((x, 0))[0] + (-.22 if n == "A" else .22), sc((0, 5.5))[1], "$3$", _G, r"font=\small"))
        L += point(p, n + "'", dx=.05, dy=-.3) + point(q, n, GREEN, dx=.05, dy=.3)
    L.append(_n(2, -.6, "$3$ intervalles sous l'axe : $3$ au-dessus", _G))
    TRX["4175_q1"] = tuple((abs(INVERSE[n][1] - 4), abs(reflect(INVERSE[n], HAX)[1] - 4)) for n in "AB")
    return pic(L)


def tr4175_q3_corrige():
    ax = ("h", 3)
    L = grid(4, 6, ax)
    P = (2, 5)
    P2 = reflect(P, ax)
    L += point(P, "P", dx=-.3, dy=0) + point(P2, "P'", GREEN, dx=-.32, dy=0)
    L.append(_courbe((sc(P)[0] + .2, sc(P)[1]), (sc(P2)[0] + .2, sc(P2)[1]), _G, "aller", "right", "left=60"))
    L.append(_courbe((sc(P2)[0] - .55, sc(P2)[1] + .1), (sc(P)[0] - .55, sc(P)[1] - .1), _O, "retour", "left", "left=60"))
    L.append(_n(1, -.6, "même axe : on revient au départ", _G))
    TRX["4175_q3"] = reflect(reflect(P, ax), ax) == P
    return pic(L)


def tr4174_q2_corrige():
    L = grid(6, 6, UPAX)
    cases = sorted(LOGO) + [reflect_cell(p, UPAX) for p in sorted(LOGO)]
    for k, p in enumerate(cases, 1):
        L.append(cell(p, BLUE if k <= 4 else GREEN))
        L.append(_n(sc((p[0] + .5, 0))[0], sc((0, p[1] + .5))[1], f"${k}$", BLUE if k <= 4 else GREEN, r"font=\small"))
    L.append(_n(1.5, -.6, "aucune case ne touche l'axe :", _G))
    L.append(_n(1.5, -1.15, "$8$ cases, aucune comptée deux fois", _G))
    TRX["4174_q2"] = (len(set(cases)), all(p[0] != p[1] for p in cases))
    return pic(L)


def tr4178_q3_corrige():
    top = MOTIF | {reflect_cell(p, VAX) for p in MOTIF}
    toutes = top | {reflect_cell(p, HAX) for p in top}
    L = grid(8, 8, VAX) + [line(sc((0, 4)), sc((8, 4)), "otOrange", "line width=1.3pt")]
    L[2] = "% titre remplacé par les flèches de pliage"
    L += [cell(p, BLUE if p in MOTIF else GREEN) for p in sorted(toutes)]
    L.append(_courbe((.6, 4.25), (3.4, 4.25), "otInk", "pli 1", bend="left=25"))
    L.append(_courbe((4.3, 3.4), (4.3, .6), "otInk", "pli 2", "right", "left=25"))
    L.append(_n(2, -.6, "$12$ cases ; chaque pli superpose les deux moitiés", _G))
    TRX["4178_q3"] = len(toutes)
    return pic(L)


for _nom in ("cours_pliage", "cours_conserve", "cours_lettres", "cours_glissement", "tr4158_q3_corrige",
             "tr4159_q3_corrige", "tr4161_q1_corrige", "tr4172_q3_corrige", "tr4162_q3_corrige", "tr4177_q1_corrige",
             "tr4175_q1_corrige", "tr4175_q3_corrige", "tr4174_q2_corrige", "tr4178_q3_corrige"):
    FIGURES[_nom] = globals()[_nom]()
