# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), xy(), line(),
dot(), tick(), right(), poly(), labels(), scaled(), circle(), equerre(), TILTED, TRI_X, TRI_Y, GREEN, BLUE, OR du
chapitre). Longueurs et positions dessinées recalculées ici (TRX), recontrôlées dans verif_transition_305.py.
Le dictionnaire C du chapitre n'est pas modifié."""

TRX = {}
_G = GREEN
_O = "otOrange!85!black"


def _n(x, y, t, c=BLUE, style=""):
    return rf'\node[text={c}{"," + style if style else ""}] at ({x:.6f},{y:.6f}) {{{t}}};'


def _d(p, q):
    return round(math.hypot(q[0] - p[0], q[1] - p[1]), 6)


def _pol(c, r, a):
    t = math.radians(a)
    return (c[0] + r * math.cos(t), c[1] + r * math.sin(t))


def _arc(c, r, a, b, col, style=""):
    return rf"\draw[{col},line width=.9pt{',' + style if style else ''}] {xy(_pol(c, r, a))} arc[start angle={a},end angle={b},radius={r:.6f}];"


def _compas(pointe, crayon, h=1.9):
    apex = ((pointe[0] + crayon[0]) / 2, max(pointe[1], crayon[1]) + h)
    return [rf"\draw[otNavy,line width=2pt] {xy(apex)}--{xy(pointe)};",
            rf"\draw[otNavy,line width=2pt] {xy(apex)}--{xy(crayon)};",
            rf"\fill[{_O}] {xy(crayon)} circle (2.2pt);",
            rf"\draw[otNavy,fill=white,line width=1pt] {xy(apex)} circle (.12);"], apex


def _regle(x0, x1, y, s, n):
    L = [rf"\draw[otMuted,fill=otSky,line width=.8pt] ({x0 - .2:.6f},{y - .5:.6f}) rectangle ({x1 + .2:.6f},{y:.6f});"]
    for k in range(n + 1):
        L.append(line((x0 + k * s, y), (x0 + k * s, y - .18), BLUE))
        L.append(_n(x0 + k * s, y - .34, f"${k}$", "otMuted", r"font=\scriptsize"))
    return L


# ====================================================================== COURS
def cours_vocabulaire():
    L = []
    for k, (nom, style) in enumerate([("segment $[AB]$", ""), ("droite $(AB)$", "<->"), ("demi-droite $[AB)$", "->")]):
        y = -1.1 * k
        A, B = (3.0, y), (4.8, y)
        a = A if k != 1 else (2.4, y)
        b = B if k == 0 else (5.6, y)
        L.append(line(a, b, _G, style))
        L += dot(A, "A", BLUE, dy=-.3) + dot(B, "B", BLUE, dy=-.3)
        L.append(_n(1.0, y, nom, _G))
    TRX["cours_vocabulaire"] = 3
    return pic(L)


def cours_instruments():
    L = [rf"\draw[otMuted,fill=otSky,line width=.8pt] (0,0) rectangle (2.4,.45);"]
    for k in range(7):
        L.append(line((.2 + k * .33, .45), (.2 + k * .33, .3 if k % 2 else .22), BLUE))
    L.append(equerre([(3.1, 0), (4.7, 0), (3.1, 1.5)]))
    L.append(right((3.1, 0), (4, 0), (3.1, 1), BLUE))
    C, _ = _compas((5.5, 0), (6.7, 0), 1.6)
    L += C
    for x, t1, t2 in [(1.2, "règle graduée", "mesurer, tracer"), (3.9, "équerre", "angle droit"), (6.1, "compas", "cercle, report")]:
        L += [_n(x, -.45, t1, BLUE), _n(x, -.95, t2, _G)]
    TRX["cours_instruments"] = 3
    return pic(L)


def cours_meme_cote():
    L = []
    for k, x in enumerate((0, 3.9)):
        A, B = (x + .4, 0), (x + 2.6, 0)
        L.append(line((x - .1, 0), (x + 3.1, 0), BLUE, "<->"))
        L += dot(A, "A", BLUE, dy=-.32) + dot(B, "B", BLUE, dy=-.32)
        C, D = (x + .9, 1.0), ((x + 2.1, .8) if k == 0 else (x + 2.1, -.9))
        L += dot(C, "C", _G, dy=.32) + dot(D, "D", _G, dy=.32 if k == 0 else -.32)
        L.append(_n(x + 1.5, -1.55, ["du même côté de $(AB)$", "de part et d'autre de $(AB)$"][k], _G))
    TRX["cours_meme_cote"] = ((1.0 > 0) == (.8 > 0), (1.0 > 0) == (-.9 > 0))
    return pic(L)


def cours_equilateral():
    s = .7
    A, B = (0, 0), (3 * s, 0)
    Cc = (1.5 * s, 3 * s * math.sqrt(3) / 2)
    L = [_arc(A, 3 * s, 40, 80, "otMuted", "dashed"), _arc(B, 3 * s, 100, 140, "otMuted", "dashed")]
    L += [line(A, B, BLUE), line(A, Cc, _G), line(B, Cc, _G)]
    L += [tick(A, B, _G), tick(A, Cc, _G), tick(B, Cc, _G)]
    L += dot(A, "A", BLUE, dx=-.2) + dot(B, "B", BLUE, dx=.2) + dot(Cc, "C", _G, dy=.38)
    L.append(_n(1.05, -.9, "deux arcs de rayon $AB$, centrés en $A$ et en $B$", _G))
    L.append(_n(1.05, -1.45, "$AB=AC=BC$ : triangle équilatéral", _G))
    TRX["cours_equilateral"] = (_d(A, B), _d(A, Cc), _d(B, Cc))
    return pic(L)


# ================================================================== CORRIGÉS
def tr4137_q1_corrige():
    s = .55
    A, B, M = (0, 0), (6 * s, 0), (3 * s, 0)
    L = _regle(0, 6 * s, -.12, s, 6)
    L += [line(A, B, BLUE)] + dot(A, "A", BLUE, dy=.32) + dot(B, "B", BLUE, dy=.32) + dot(M, "M", _G, dy=.32)
    L += [tick(A, M, _G), tick(M, B, _G)]
    L.append(_n(1.65, -1.2, r"$6\div2=3$ : $M$ à $3$ cm de $A$ et de $B$", _G))
    TRX["4137_q1"] = (round(_d(A, M) / s, 6), round(_d(M, B) / s, 6))
    return pic(L)


def tr4142_q1_corrige():
    s = .5
    L = []
    for k, (titre, carte) in enumerate([("1.", "b"), ("2.", "d"), ("3.", "c"), ("4.", "a")]):
        ox, oy = (k % 2) * 3.4, -(k // 2) * 3.3
        A, B, Cc = (ox, oy), (ox + 4 * s, oy), (ox, oy + 3 * s)
        L.append(_n(ox + 1.0, oy + 2.35, f"{titre} carte {carte}", BLUE))
        L.append(line(A, B, _G if k == 0 else BLUE))
        L += dot(A, "A", BLUE, dx=-.3 if k else 0, dy=-.3) + dot(B, "B", BLUE)
        if k >= 1:
            L.append(line((ox, oy - .25), (ox, oy + 1.95), _G if k == 1 else BLUE))
            L.append(right(A, B, Cc, _G if k == 1 else BLUE))
        if k >= 2:
            L += dot(Cc, "C", _G if k == 2 else BLUE, dx=-.3, dy=0)
        if k == 3:
            L.append(line(B, Cc, _G))
    L.append(_n(1.7, -4.25, "on ne place C qu'après la perpendiculaire", _G))
    TRX["4142_q1"] = "bdca"
    return pic(L)


def tr4140_q2_corrige():
    s = .6
    A, B = (0, 0), (4 * s, 0)
    D, Cc = (0, 2 * s), (4 * s, 2 * s)
    L = [equerre([B, (B[0] - .9, 0), (B[0], 1.75)])]
    L += [line(A, B, BLUE), line((0, -.25), (0, 1.9), _G), line((B[0], -.25), (B[0], 1.9), _G)]
    L += [_arc(A, 2 * s, 70, 110, _O), _arc(B, 2 * s, 70, 110, _O)]
    L += [line(D, Cc, _G, "dashed"), right(A, B, D), right(B, A, Cc)]
    L += dot(A, "A", BLUE, dx=-.25) + dot(B, "B", BLUE, dx=.25) + dot(D, "D", _G, dx=-.45, dy=.4) + dot(Cc, "C", _G, dx=.45, dy=.4)
    L.append(_n(1.2, -.95, "équerre en $A$ et en $B$ : deux perpendiculaires", _G))
    L.append(_n(1.2, -1.5, "compas ouvert à $2$ cm : $D$ et $C$", _O))
    TRX["4140_q2"] = (round(_d(A, D) / s, 6), round(_d(B, Cc) / s, 6), round(_d(A, B) / s, 6))
    return pic(L)


def _grille_points():
    return [rf"\fill[otRule] ({x * .8},{y * .8}) circle (.8pt);" for x in range(5) for y in range(6)]


def tr4154_q2_corrige():
    p = scaled(TILTED, .8)
    A, B, Cc, D = p
    L = _grille_points() + poly(p, BLUE)
    a1 = math.degrees(math.atan2(B[1] - A[1], B[0] - A[0]))
    a2 = math.degrees(math.atan2(D[1] - A[1], D[0] - A[0]))
    L.append(_arc(A, _d(A, B), round(a1 - 12, 4), round(a2 + 12, 4), _G, "dashed"))
    L.append(right(A, B, D, _O))
    L += dot(A, "A", BLUE, -.2, -.3) + dot(B, "B", _G, .3, -.1) + dot(D, "D", _G, -.3, .1) + dot(Cc, "C", BLUE, .25, .3)
    L.append(_n(1.6, -.75, "compas : $AB=AD$ ; équerre : angle droit en $A$", _G))
    L.append(_n(1.6, -1.3, "même contrôle à chaque sommet", _G))
    TRX["4154_q2"] = (_d(A, B), _d(A, D), round((B[0] - A[0]) * (D[0] - A[0]) + (B[1] - A[1]) * (D[1] - A[1]), 9))
    return pic(L)


def tr4154_q3_corrige():
    s = .8
    A = (1 * s, 1 * s)
    L = _grille_points()
    fl = r"line width=1.3pt,->"
    L += [rf"\draw[{_O},{fl}] {xy(A)}--({3 * s},{1 * s});", rf"\draw[{_O},{fl}] ({3 * s},{1 * s})--({3 * s},{2 * s});"]
    L += [rf"\draw[{_G},{fl}] {xy(A)}--({0},{1 * s});", rf"\draw[{_G},{fl}] (0,{1 * s})--(0,{3 * s});"]
    L += dot(A, "A", BLUE, 0, -.32) + dot((3 * s, 2 * s), "B", _O, .3, 0) + dot((0, 3 * s), "D", _G, -.3, 0)
    L.append(_n(1.6, -.6, "$A$ vers $B$ : $2$ à droite, $1$ vers le haut", _O))
    L.append(_n(1.6, -1.15, "$A$ vers $D$ : $1$ à gauche, $2$ vers le haut", _G))
    L.append(_n(1.6, -1.7, "puis $C$, relier $A$, $B$, $C$, $D$ et contrôler", BLUE))
    TRX["4154_q3"] = ((3 - 1, 2 - 1), (0 - 1, 3 - 1))
    return pic(L)


def tr4139_q1_corrige():
    s = .65
    O, A = (0, 0), (2.5 * s, 0)
    L = [circle(O, 2.5 * s, _G)]
    C, apex = _compas(O, A, 2.0)
    L += C
    L += dot(O, "O", BLUE, -.25, -.32) + dot(A, "A", BLUE, .3, -.3)
    L.append(_n(.1, -.8, "pointe en $O$", BLUE, r"font=\small"))
    L.append(_n(2.55, .45, "crayon en $A$", _O, r"font=\small"))
    L.append(_n(.2, -2.15, "écartement $OA$ : le cercle passe par $A$", _G))
    TRX["4139_q1"] = (round(_d(O, A) / s, 6), _d(apex, O) == _d(apex, A))
    return pic(L)


def tr4139_q3_corrige():
    s = .65
    O, A, A2 = (0, 0), (2.5 * s, 0), (-2.5 * s, 0)
    L = [circle(O, 2.5 * s, _G), line(A2, A, _G)]
    L += [tick(A2, O, _G), tick(O, A, _G)]
    L += dot(O, "O", BLUE, 0, -.32) + dot(A, "A", BLUE, .3, 0) + [rf"\fill[{BLUE}] {xy(A2)} circle (1.5pt);"]
    L += [_n(-.81, .3, "$2{,}5$ cm", BLUE, r"font=\small"), _n(.81, .3, "$2{,}5$ cm", BLUE, r"font=\small")]
    L.append(_n(0, -2.15, "rayon $2{,}5$ cm ; diamètre $5$ cm", _G))
    L.append(_n(0, -2.7, "pareil pour le cercle de centre $A$", _G))
    TRX["4139_q3"] = (round(_d(O, A) / s, 6), round(_d(A2, A) / s, 6))
    return pic(L)


def tr4156_q2_corrige():
    A = (0, 0)
    L = [circle(A, 2.0, _G), circle(A, 1.0, _O, "dashed")]
    L.append(line(A, _pol(A, 2.0, 160), _G))
    L.append(line((0, -1.0), (0, 1.0), _O))
    L += dot(A, "A", BLUE, -.3, -.25)
    L.append(_n(-1.31, .79, "$4$ cm", _G, r"font=\small"))
    L.append(_n(.38, -.35, "$4$ cm", _O, r"font=\small"))
    L.append(_n(0, -2.45, "rayon $4$ cm : le cercle voulu", _G))
    L.append(_n(0, -3.0, "diamètre $4$ cm : rayon $2$ cm seulement", _O))
    TRX["4156_q2"] = (2.0 / .5, 2 * 1.0 / .5)
    return pic(L)


def tr4153_q3_corrige():
    s = .55
    A, B = (0, 0), (6 * s, 0)
    Cc, C2 = (TRI_X * s, TRI_Y * s), (TRI_X * s, -TRI_Y * s)
    L = [_arc(A, 4 * s, -75, 115, _O, "dashed"), _arc(B, 5 * s, 120, 240, _G, "dashed")]
    L += [line(A, B, BLUE)] + dot(A, "A", BLUE, -.3, 0) + dot(B, "B", BLUE, .3, 0)
    for a in (10, 95):
        L.append(rf"\fill[{_O}] {xy(_pol(A, 4 * s, a))} circle (1.6pt);")
    L += dot(Cc, "C", _G, 0, .4) + [rf"\fill[otMuted] {xy(C2)} circle (1.5pt);"]
    L.append(_n(C2[0], C2[1] - .75, "au-dessous", "otMuted", r"font=\small"))
    L.append(_n(1.65, -3.15, "à $4$ cm de $A$ : tout un arc de points", _O))
    L.append(_n(1.65, -3.7, "à $5$ cm de $B$ aussi : « au-dessus » choisit $C$", _G))
    TRX["4153_q3"] = (round(_d(A, Cc) / s, 6), round(_d(B, Cc) / s, 6), round(_d(B, C2) / s, 6))
    return pic(L)


def tr4151_q1_corrige():
    c = 1.2
    L = []
    for k, titre in enumerate(["1. carré", "2. diagonales", "3. point $O$", "4. cercle"]):
        ox = 2.05 * k
        p = [(ox, 0), (ox + c, 0), (ox + c, c), (ox, c)]
        O = (ox + c / 2, c / 2)
        L += poly(p, _G if k == 0 else BLUE)
        if k == 0:
            for i in range(4):
                L.append(right(p[i], p[i - 1], p[(i + 1) % 4]))
        if k >= 1:
            col = _G if k == 1 else "otMuted"
            L += [line(p[0], p[2], col, "dashed"), line(p[1], p[3], col, "dashed")]
        if k >= 2:
            L.append(rf"\fill[{_G if k == 2 else BLUE}] {xy(O)} circle (1.6pt);")
        if k == 3:
            L.append(circle(O, .3, _G))
        L.append(_n(ox + c / 2, -.45, titre, _G if k else BLUE, r"font=\small"))
    L.append(_n(3.7, -1.05, "carré de $4$ cm, diagonales, centre $O$, cercle de rayon $1$ cm", "otInk", r"font=\small"))
    TRX["4151_q1"] = (c / 4 * 1, .3 / (c / 4))
    return pic(L)


for _nom in ("cours_vocabulaire", "cours_instruments", "cours_meme_cote", "cours_equilateral", "tr4137_q1_corrige",
             "tr4142_q1_corrige", "tr4140_q2_corrige", "tr4154_q2_corrige", "tr4154_q3_corrige", "tr4139_q1_corrige",
             "tr4139_q3_corrige", "tr4156_q2_corrige", "tr4153_q3_corrige", "tr4151_q1_corrige"):
    FIGURES[_nom] = globals()[_nom]()
