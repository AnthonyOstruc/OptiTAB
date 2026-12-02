# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (tikz(), node(), xy(), line(),
polygon(), transform(), tick(), right(), anglecode(), labels(), parallelmark(), point(), POLYS, TRAP_RIGHT, COUNTER,
VE, OR du chapitre). Longueurs et angles dessinés recalculés ici (TRX), recontrôlés dans verif_transition_304.py.
Le dictionnaire C du chapitre n'est pas modifié."""

TRX = {}
_G = "otGreenDark"
_O = "otOrange!85!black"


def _angle(p, a, b):
    """Angle en degrés au sommet p entre pa et pb, recalculé à partir des points dessinés."""
    u, v = (a[0] - p[0], a[1] - p[1]), (b[0] - p[0], b[1] - p[1])
    c = (u[0] * v[0] + u[1] * v[1]) / (math.hypot(*u) * math.hypot(*v))
    return round(math.degrees(math.acos(max(-1, min(1, c)))), 3)


def _d(p, q):
    return round(math.hypot(q[0] - p[0], q[1] - p[1]), 6)


def _aire_signee(p):
    return sum(x * v - u * y for (x, y), (u, v) in zip(p, p[1:] + p[:1])) / 2


def _numeros(p, col, dist=.32):
    """Numéro de chaque côté, placé à l'extérieur (polygone parcouru dans le sens direct)."""
    L = []
    for k, (a, b) in enumerate(zip(p, p[1:] + p[:1]), 1):
        dx, dy = b[0] - a[0], b[1] - a[1]
        z = math.hypot(dx, dy)
        L.append(node((a[0] + b[0]) / 2 + dist * dy / z, (a[1] + b[1]) / 2 - dist * dx / z, f"${k}$", col, r"font=\small"))
    return L


# ====================================================================== COURS
def cours_codes():
    L = [line((0, 0), (1.4, 0), _G), line((0, 0), (0, 1.2), _G), right((0, 0), (1, 0), (0, 1), _G)]
    L.append(node(.7, -.45, "angle droit", _G))
    a, b, c, e = (2.4, 0), (3.8, 0), (2.4, .5), (2.4 + 1.4 / math.sqrt(2), .5 + 1.4 / math.sqrt(2))
    L += [line(a, b, _G), line(c, e, _G)] + tick(a, b, 1, _G) + tick(c, e, 1, _G)
    L.append(node(3.1, -.45, "même longueur", _G))
    p1, p2, q1, q2 = (5.0, 0), (6.5, .5), (5.0, .9), (6.5, 1.4)
    L += [line(p1, p2, _G), line(q1, q2, _G)] + parallelmark(p1, p2, _G) + parallelmark(q1, q2, _G)
    L.append(node(5.75, -.45, "parallèles", _G))
    TRX["cours_codes"] = (_d(a, b), _d(c, e), round((p2[1] - p1[1]) / (p2[0] - p1[0]), 6), round((q2[1] - q1[1]) / (q2[0] - q1[0]), 6))
    return tikz(L)


def cours_familles():
    L = [rf"\draw[otMuted,line width=.8pt] (-1,-1.9) rectangle (6.4,2.6);", node(.35, 2.25, "quadrilatères", "otInk")]
    L.append(rf"\draw[otNavy,line width=1pt,fill=otSky,fill opacity=.5] (1.6,0) ellipse (2.2 and 1.4);")
    L.append(rf"\draw[{_G},line width=1pt,fill=otGreenDark!10,fill opacity=.6] (3.8,0) ellipse (2.2 and 1.4);")
    L.append(rf"\draw[otNavy,line width=1pt] (1.6,0) ellipse (2.2 and 1.4);")
    L += [node(.9, 1.75, "rectangles", "otNavy"), node(4.5, 1.75, "losanges", _G)]
    R = [(-.1, -.3), (1.1, -.3), (1.1, .35), (-.1, .35)]
    L.append(polygon(R, "otNavy", "white"))
    for i in range(4):
        L.append(right(R[i], R[i - 1], R[(i + 1) % 4], "otNavy", .12))
    Lo = [(4.05, 0), (4.6, -.4), (5.15, 0), (4.6, .4)]
    L.append(polygon(Lo, _G, "white"))
    for a, b in zip(Lo, Lo[1:] + Lo[:1]):
        L += tick(a, b, 1, _G)
    S = [(2.45, -.25), (2.95, -.25), (2.95, .25), (2.45, .25)]
    L.append(polygon(S, _O, "white"))
    L.append(right(S[0], S[3], S[1], _O, .1))
    L.append(node(2.7, -.6, "carrés", _O))
    L.append(node(2.7, -2.35, "un carré est à la fois un rectangle et un losange", "otInk"))
    dedans = lambda p, cx: ((p[0] - cx) / 2.2) ** 2 + (p[1] / 1.4) ** 2 < 1
    TRX["cours_familles"] = (all(dedans(p, 1.6) and not dedans(p, 3.8) for p in R),
                             all(dedans(p, 3.8) and not dedans(p, 1.6) for p in Lo),
                             all(dedans(p, 1.6) and dedans(p, 3.8) for p in S))
    return tikz(L)


def cours_compas():
    r = 1.6
    L = [rf"\draw[{_G},line width=1.1pt] (0,0) circle ({r});"]
    L.append(line((0, 0), (r, 0), _G))
    apex = (r / 2, 2.7)
    L.append(rf"\draw[otNavy,line width=2pt] {xy(apex)}--(0,0);")
    L.append(rf"\draw[otNavy,line width=2pt] {xy(apex)}--({r},0);")
    L.append(rf"\fill[{_O}] ({r},0) circle (2.2pt);")
    L.append(rf"\draw[otNavy,fill=white,line width=1pt] {xy(apex)} circle (.12);")
    L += point(0, 0, "O", "otNavy", dx=-.3, dy=-.3)
    L.append(node(.8, -.35, "rayon", _G, r"font=\small"))
    L.append(node(-.6, .4, "pointe", "otNavy", r"font=\small"))
    L.append(node(2.2, -.3, "crayon", _O, r"font=\small"))
    L.append(node(.6, -2.1, "écartement du compas = rayon du cercle", _G))
    TRX["cours_compas"] = (_d(apex, (0, 0)), _d(apex, (r, 0)), r)
    return tikz(L)


def cours_perpendiculaire():
    H, A = (2.5, 0), (2.5, 1.6)
    L = [rf"\draw[{_O},fill=otOrange!18,line width=.8pt] (2.5,0)--(3.9,0)--(2.5,1.1)--cycle;"]
    L.append(line((0, 0), (5, 0), "otNavy", "<->"))
    L.append(node(5.35, 0, "$(d)$", "otNavy"))
    L.append(rf"\draw[{_G},line width=1.1pt,<->] (2.5,-.7)--(2.5,2.3);")
    L.append(right(H, (3.5, 0), (2.5, 1), _G))
    L += point(*A, "A", _G, dx=.3, dy=.1)
    L.append(node(4.35, .75, "équerre", _O, r"font=\small"))
    L.append(node(2.5, -1.15, "un bord sur $(d)$, l'autre bord passe par $A$", _G))
    TRX["cours_perpendiculaire"] = _angle(H, (3.9, 0), A)
    return tikz(L)


# ================================================================== CORRIGÉS
def tr4116_q3_corrige():
    p = transform(POLYS[2], 0, 0, .8)
    q = transform(POLYS[2], 3.6, 0, .8, rot=35)
    L = [polygon(p, _G), polygon(q, _G)] + _numeros(p, _G) + _numeros(q, _G)
    L.append(node(.8, -.75, "avec un creux : $5$ côtés", _G))
    L.append(node(4.6, -.75, "tourné : $5$ côtés", _G))
    L.append(node(2.7, -1.3, "ni le creux ni la rotation ne changent le nombre de côtés", "otInk"))
    TRX["4116_q3"] = (len(p), len(q), _aire_signee(p) > 0, _aire_signee(q) > 0)
    return tikz(L)


def tr4123_q2_corrige():
    P = (1.5, .5)
    ud, uf = (3 / math.sqrt(10), 1 / math.sqrt(10)), (-1 / math.sqrt(10), 3 / math.sqrt(10))
    pt = lambda u, k: (P[0] + k * u[0], P[1] + k * u[1])
    L = [rf"\draw[{_O},fill=otOrange!18,line width=.8pt] {xy(P)}--{xy(pt(ud, 1.5))}--{xy(pt(uf, 1.1))}--cycle;"]
    L.append(line(pt(ud, -1.6), pt(ud, 2.6), "otNavy", "<->"))
    L.append(line(pt(uf, -1.5), pt(uf, 2.3), "otNavy", "<->"))
    L.append(right(P, pt(ud, 1), pt(uf, 1), _G))
    e1, e2 = pt(ud, 2.6), pt(uf, 2.3)
    L += [node(e1[0] + .4, e1[1], "$(d)$", "otNavy"), node(e2[0] + .4, e2[1] + .1, "$(f)$", "otNavy")]
    L.append(node(2.33, 1.67, "équerre", _O, r"font=\small"))
    L.append(node(1.3, -1.3, "coin sur le point commun, un bord sur $(f)$", _G))
    L.append(node(1.3, -1.85, "l'autre bord suit $(d)$ : $d\\perp f$ ; de même $e\\perp f$", _G))
    TRX["4123_q2"] = round(ud[0] * uf[0] + ud[1] * uf[1], 9)
    return tikz(L)


def tr4117_q3_corrige():
    p = [(0, 0), (2.6, 0), (1.3, 1.3 * math.sqrt(3))]
    L = [polygon(p, "otNavy")]
    L += [rf"\draw[{_G},line width=2.2pt] {xy(p[0])}--{xy(p[2])}--{xy(p[1])};"]
    for a, b in zip(p, p[1:] + p[:1]):
        L += tick(a, b, 1, "otNavy")
    L.append(node(1.3, -.45, "trois côtés égaux", "otNavy"))
    L.append(node(1.3, -1.0, "deux d'entre eux suffisent : il est aussi isocèle", _G))
    TRX["4117_q3"] = (_d(p[0], p[1]), _d(p[1], p[2]), _d(p[2], p[0]))
    return tikz(L)


def tr4118_q2_corrige():
    L = []
    for k, x in enumerate((0, 4.0)):
        S = [(x, 0), (x + 1.6, 0), (x + 1.6, 1.6), (x, 1.6)]
        L.append(polygon(S, "otNavy"))
        for i in range(4):
            L.append(right(S[i], S[i - 1], S[(i + 1) % 4], _G if k == 0 else "otMuted"))
            L += tick(S[i], S[(i + 1) % 4], 1, _G if k == 1 else "otMuted")
        L.append(node(x + .8, -.45, ["$4$ angles droits", "$4$ côtés égaux"][k], _G))
        L.append(node(x + .8, -1.0, ["donc un rectangle", "donc un losange"][k], _G))
    L.append(node(2.8, -1.6, "C réunit les deux définitions : c'est un carré", "otInk"))
    TRX["4118_q2"] = 1.6
    return tikz(L)


def tr4119_q3_corrige():
    p = transform(TRAP_RIGHT, 0, 0, .58)
    A, B, C, D = p
    L = [rf"\draw[otMuted,dashed,line width=.8pt] {xy(C)}--({B[0]:.5f},{C[1]:.5f})--{xy(B)};"]
    L.append(polygon(p, "otNavy"))
    L += labels(p, "ABCD", "otNavy")
    L += [right(A, D, B, "otNavy"), right(D, C, A, "otNavy")]
    L += anglecode(C, B, D, 1, _O)
    L.append(node((A[0] + B[0]) / 2, -.45, "$6$ cm", "otNavy"))
    L.append(node((D[0] + C[0]) / 2, D[1] + .4, "$4$ cm", "otNavy"))
    L.append(node(1.75, -1.05, "angle en C obtus : pas un rectangle", _G))
    L.append(node(1.75, -1.6, "bases de longueurs différentes : c'est permis", _G))
    TRX["4119_q3"] = (_angle(C, B, D), round(_d(A, B) / .58, 6), round(_d(D, C) / .58, 6))
    return tikz(L)


def tr4120_q1_corrige():
    s = .8
    L = [line((0, 0), (4.6, 0), "otNavy", "->")]
    for k in range(6):
        L.append(line((k * s, -.1), (k * s, .1), "otNavy"))
        L.append(node(k * s, -.35, f"${k}$", "otMuted", r"font=\small"))
    L.append(node(4.75, -.35, "cm", "otMuted", r"font=\small"))
    L.append(rf"\draw[{_G},line width=1.1pt] {xy((3 * s, 0))} arc[start angle=0,end angle=30,radius={3 * s}];")
    L.append(node(2.95, 1.1, "cercle", _G, r"font=\small"))
    for d, n, col, dx in [(0, "O", "otNavy", 0), (2, "M", _G, 0), (3, "N", _G, .3), (4, "P", _O, 0)]:
        L.append(rf"\fill[{col}] ({d * s},0) circle (1.8pt);")
        L.append(node(d * s + dx, .38, f"${n}$", col))
    L.append(node(2.2, -1.0, "$OM=2$ cm : moins que le rayon", _G))
    L.append(node(2.2, -1.5, "$ON=3$ cm : sur le cercle", _G))
    L.append(node(2.2, -2.0, "$OP=4$ cm : plus que le rayon", _O))
    TRX["4120_q1"] = [d for d in (2, 3, 4) if d == 3]
    return tikz(L)


def tr4129_q3_corrige():
    r = 2.0
    O, A, Cc = (0, 0), (-r, 0), (r * math.cos(math.radians(120)), r * math.sin(math.radians(120)))
    L = [rf"\draw[otNavy,line width=1pt] (0,0) circle ({r});"]
    L.append(rf"\draw[otOrange,line width=2pt] {xy(Cc)} arc[start angle=120,end angle=180,radius={r}];")
    L.append(line(A, Cc, "otNavy", "line width=1.8pt"))
    L.append(line(O, Cc, _G, "dashed"))
    L += point(*O, "O", "otNavy", dy=-.35) + point(*A, "A", "otNavy", dx=-.32, dy=0) + point(*Cc, "C", "otNavy", dx=-.2, dy=.32)
    m = ((O[0] + Cc[0]) / 2 + .476, (O[1] + Cc[1]) / 2 + .275)
    L.append(node(*m, "$4$ cm", _G, r"font=\small"))
    L.append(node(-1.95, 1.55, "arc", _O, r"font=\small"))
    L.append(node(-.5, -2.6, "corde $[AC]$ : un segment ; arc : une partie du cercle", "otInk"))
    L.append(node(-.5, -3.15, "$OC=4$ cm, le rayon : C est sur le cercle", _G))
    TRX["4129_q3"] = (round(_d(O, Cc) / .5, 6), _d(A, Cc) < math.pi * r * 60 / 180)
    return tikz(L)


def tr4132_q3_corrige():
    p = transform(COUNTER, 0, 0, .65)
    L = [polygon(p, "otNavy")]
    for i, (a, b) in enumerate(zip(p, p[1:] + p[:1])):
        L += tick(a, b, 1 + i % 2, "otNavy")
    natures = []
    for i in range(4):
        ang = _angle(p[i], p[i - 1], p[(i + 1) % 4])
        natures.append("aigu" if ang < 90 else "obtus" if ang > 90 else "droit")
        L += anglecode(p[i], p[i - 1], p[(i + 1) % 4], 1, _G if ang < 90 else _O)
    pos = [(-.6, -.35), (3.3, -.35), (3.95, 1.6), (-.05, 1.65)]
    for (x, y), n, nat in zip(pos, "ABCD", natures):
        L.append(node(x, y, f"${n}$ : {nat}", _G if nat == "aigu" else _O))
    L.append(node(1.6, -1.0, "aucun des quatre angles n'est droit", _G))
    TRX["4132_q3"] = tuple(natures)
    return tikz(L)


def tr4135_q1_corrige():
    s = .55
    L = [rf"\draw[otMuted,fill=otSky,line width=.8pt] (-.2,-.45) rectangle ({6 * s + .2},0);"]
    for k in range(7):
        L.append(line((k * s, 0), (k * s, -.2), "otNavy"))
        L.append(node(k * s, -.7, f"${k}$", "otMuted", r"font=\small"))
    apex = (2.5 * s, 2.0)
    L.append(rf"\draw[otNavy,line width=2pt] {xy(apex)}--(0,0);")
    L.append(rf"\draw[otNavy,line width=2pt] {xy(apex)}--({5 * s},0);")
    L.append(rf"\fill[{_O}] ({5 * s},0) circle (2.2pt);")
    L.append(rf"\draw[otNavy,fill=white,line width=1pt] {xy(apex)} circle (.12);")
    L.append(node(3.7, 1.6, "écartement : $5$ cm", _G))
    L.append(node(1.6, -1.25, "on garde cet écartement pour les deux arcs", _G))
    L.append(node(1.6, -1.8, "un arc centré en A, un arc centré en B", _G))
    TRX["4135_q1"] = round(5 * s / s, 6)
    return tikz(L)


for _nom in ("cours_codes", "cours_familles", "cours_compas", "cours_perpendiculaire", "tr4116_q3_corrige",
             "tr4123_q2_corrige", "tr4117_q3_corrige", "tr4118_q2_corrige", "tr4119_q3_corrige", "tr4120_q1_corrige",
             "tr4129_q3_corrige", "tr4132_q3_corrige", "tr4135_q1_corrige"):
    FIGURES[_nom] = globals()[_nom]()
