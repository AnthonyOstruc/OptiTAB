# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), rect(),
stack(), flow(), cell(), OBSTACLES, GREEN, BLUE du chapitre). Programmes exécutés et suites recalculées ici (TRX),
recontrôlés dans verif_transition_311.py. Le dictionnaire C du chapitre n'est pas modifié."""
import math

TRX = {}
_G = GREEN
_O = "otOrange!85!black"


def _n(x, y, t, c=BLUE, style=""):
    return rf'\node[text={c}{"," + style if style else ""}] at ({x:.6f},{y:.6f}) {{{t}}};'


def _hflow(y, valeurs, ops, couleurs=None, x0=0.0, dx=1.6, w=.9, op_c=BLUE, dy=.4):
    """Chaîne horizontale : cases de valeurs reliées par des flèches portant l'opération au-dessus."""
    L = []
    for k, v in enumerate(valeurs):
        x = x0 + k * dx
        c = couleurs[k] if couleurs else BLUE
        L.append(rect(x - w / 2, y - .3, w, .6, c))
        L.append(_n(x, y, f"${v}$", c))
        if k < len(ops):
            L.append(line((x + w / 2 + .05, y), (x + dx - w / 2 - .05, y), op_c, "->"))
            L.append(_n(x + dx / 2, y + dy, ops[k], op_c, r"font=\small"))
    return L


def executer(x, prog):
    """prog : liste de (op, n) ; renvoie toutes les valeurs successives."""
    vals = [x]
    for op, n in prog:
        v = vals[-1]
        vals.append(v + n if op == "+" else v - n if op == "-" else v * n if op == "*" else v // n)
    return vals


# ====================================================================== COURS
def cours_ordre():
    a = executer(5, [("+", 1), ("*", 2)])
    b = executer(5, [("*", 2), ("+", 1)])
    L = _hflow(0, a, [r"$+1$", r"$\times2$"], [BLUE, BLUE, _G])
    L += _hflow(-1.3, b, [r"$\times2$", r"$+1$"], [BLUE, BLUE, _O])
    L += [_n(4.4, 0, f"sortie ${a[-1]}$", _G, "anchor=west"), _n(4.4, -1.3, f"sortie ${b[-1]}$", _O, "anchor=west")]
    L.append(_n(2.4, -2.1, "mêmes instructions, autre ordre : autre résultat", "otInk"))
    TRX["cours_ordre"] = (a, b)
    return pic(L)


def cours_inverse():
    av = executer(12, [("*", 2), ("+", 5)])
    ar = executer(av[-1], [("-", 5), ("/", 2)])
    L = [_n(-1.3, 0, "aller", BLUE, r"font=\small"), _n(-1.3, -1.3, "retour", _G, r"font=\small")]
    L += _hflow(0, av, [r"$\times2$", r"$+5$"])
    L += _hflow(-1.3, ar, [r"$-5$", r"$\div2$"], [_G] * 3, op_c=_G)
    L.append(_n(1.6, -2.1, "remonter : opérations contraires, en ordre inverse", _G))
    TRX["cours_inverse"] = (av, ar)
    return pic(L)


def cours_suite_produit():
    vals = [2]
    for _ in range(3):
        vals.append(vals[-1] * 3)
    L = _hflow(0, vals, [r"$\times3$"] * 3, [BLUE, BLUE, BLUE, _G], dx=1.5)
    L.append(_n(2.25, -.8, "chaque terme : le précédent multiplié par $3$", _G))
    TRX["cours_suite_produit"] = vals
    return pic(L)


def cours_orientations():
    L = []
    for k, (titre, ang, c) in enumerate([("départ", 0, BLUE), (stack("quart de tour", "à gauche"), 90, _G),
                                         (stack("quart de tour", "à droite"), -90, _G), ("demi-tour", 180, _O)]):
        x = 2.0 * k
        L.append(rect(x - .55, -.55, 1.1, 1.1, "otMuted", "white"))
        L.append(rf"\fill[otNavy] ({x},0) circle (2.4pt);")
        dx, dy = round(.42 * math.cos(math.radians(ang)), 4), round(.42 * math.sin(math.radians(ang)), 4)
        L.append(rf"\draw[{c},line width=1.4pt,->] ({x},0)--({x + dx},{dy});")
        L.append(_n(x, -1.05, titre, c, r"font=\small"))
    L.append(_n(3.0, .95, "le robot tourne sur place", "otInk", r"font=\small"))
    TRX["cours_orientations"] = (90, -90, 180)
    return pic(L)


# ================================================================== CORRIGÉS
def tr4263_q1_corrige():
    u = .012
    L = [rect(0, 0, 20 * u * 3, .6, BLUE), rect(20 * u * 3, 0, 4.2 - 20 * u * 3, .6, _G)]
    L += [_n(20 * u * 1.5, .3, "$20$", BLUE, r"font=\small"), _n((20 * u * 3 + 4.2) / 2, .3, "$327$", _G)]
    L.append(rf"\draw[otInk,line width=.8pt,<->] (0,.95)--(4.2,.95);")
    L.append(_n(2.1, 1.3, "$347$", "otInk"))
    L.append(_n(2.1, -.5, "$347-20=327$ : les deux côtés valent $347$", _G))
    L.append(_n(2.1, -1.05, "de même : $3\\,999+1=4\\,000$", _G))
    TRX["4263_q1"] = (347 - 20, 3999 + 1)
    return pic(L)


def tr4265_q1_corrige():
    vals = [5]
    for _ in range(6):
        vals.append(vals[-1] + 3)
    L = _hflow(0, vals, [r"$+3$"] * 6, [BLUE] * 4 + [_G] * 3, dx=1.05, w=.75, dy=.6)
    L.append(_n(3.15, -.8, "écarts de $3$ vérifiés, puis $17$ ; $20$ ; $23$", _G))
    TRX["4265_q1"] = vals
    return pic(L)


def tr4267_q2_corrige():
    p = executer(6, [("+", 2), ("*", 4), ("-", 3)])
    q = executer(6, [("*", 4), ("+", 2), ("-", 3)])
    L = [_n(-.6, 0, "P", _G, "anchor=east"), _n(-.6, -1.3, "autre ordre", _O, r"anchor=east,font=\small")]
    L += _hflow(0, p, [r"$+2$", r"$\times4$", r"$-3$"], [BLUE, BLUE, BLUE, _G], dx=1.45)
    L += _hflow(-1.3, q, [r"$\times4$", r"$+2$", r"$-3$"], [BLUE, BLUE, BLUE, _O], dx=1.45)
    L.append(_n(2.2, -2.1, f"${p[-1]}$ et ${q[-1]}$ : l'ordre change la sortie", "otInk"))
    TRX["4267_q2"] = (p, q)
    return pic(L)


def tr4273_q2_corrige():
    L = [rect(-.2, -.2, .4, .4, _O, _O + "!25")]
    for ang in (0, 90, 180, 270):
        c, s = round(math.cos(math.radians(ang))), round(math.sin(math.radians(ang)))
        x0, y0 = .2 * c, .2 * s
        x1, y1 = 2.2 * c, 2.2 * s
        if c:
            L.append(rect(min(x0, x1), -.2, abs(x1 - x0), .4, _G))
        else:
            L.append(rect(-.2, min(y0, y1), .4, abs(y1 - y0), _G))
    L += [_n(1.2, .55, "$10$", _G, r"font=\small"), _n(-1.2, .55, "$10$", _G, r"font=\small"),
          _n(.6, 1.2, "$10$", _G, r"font=\small"), _n(.6, -1.2, "$10$", _G, r"font=\small")]
    L.append(_n(3.6, .35, "étape $10$ :", "otInk", "anchor=west"))
    L.append(_n(3.6, -.25, "$4\\times10+1=41$", _G, "anchor=west"))
    L.append(_n(3.6, -.85, "étape $100$ : $401$", _G, "anchor=west"))
    TRX["4273_q2"] = (4 * 10 + 1, 4 * 100 + 1)
    return pic(L)


ESSAIS = [(3, 17), (5, 27), (8, 42)]


def tr4275_q1_corrige():
    L = [_n(0, .55, "entrée", BLUE, r"font=\small"), _n(2.2, .55, "sortie", BLUE, r"font=\small"), line((-.6, .25), (2.8, .25))]
    for k, (a, b) in enumerate(ESSAIS):
        y = -k * .8
        L += [_n(0, y, f"${a}$"), _n(2.2, y, f"${b}$")]
    for k in range(2):
        (a1, b1), (a2, b2) = ESSAIS[k], ESSAIS[k + 1]
        y1, y2 = -k * .8, -(k + 1) * .8
        L.append(rf"\draw[{_O},line width=.9pt,->] (-.35,{y1 - .1:.2f}) to[bend right=50] (-.35,{y2 + .1:.2f});")
        L.append(_n(-1.05, (y1 + y2) / 2, f"$+{a2 - a1}$", _O, r"font=\small"))
        L.append(rf"\draw[{_G},line width=.9pt,->] (2.6,{y1 - .1:.2f}) to[bend left=50] (2.6,{y2 + .1:.2f});")
        L.append(_n(3.35, (y1 + y2) / 2, f"$+{b2 - b1}$", _G, r"font=\small"))
    L.append(_n(1.1, -2.25, "$+2$ à l'entrée, $+10$ à la sortie : $\\times5$", _G))
    L.append(_n(1.1, -2.8, "$3\\times5=15$ et $17-15=2$ : ajouter $2$", _G))
    TRX["4275_q1"] = ((27 - 17) // (5 - 3), 17 - 3 * 5, all(5 * a + 2 == b for a, b in ESSAIS))
    return pic(L)


def tr4278_q1_corrige():
    u = .7
    noms = ["R", "R", "R", "R", "V", "B"]
    L = []
    for i, n in enumerate(noms):
        L.append(rect(i * u, 0, u, .6, BLUE if n != "V" else _G))
        L.append(_n((i + .5) * u, .3, n, BLUE if n != "V" else _G, r"font=\small"))
    L.append(rect(6 * u, 0, .9, .6, _O, _O + "!20"))
    L.append(_n(6 * u + .45, .3, "$11$", _O, r"font=\small"))
    L.append(rf"\draw[otInk,line width=.8pt,<->] (0,.95)--({6 * u + .9},.95);")
    L.append(_n((6 * u + .9) / 2, 1.3, "$161$ billes", "otInk"))
    L.append(_n((6 * u + .9) / 2, -.5, "$6$ parts égales (une part : les vertes) et $11$ de plus", _G, r"font=\small"))
    L.append(_n((6 * u + .9) / 2, -1.0, "R : rouges ($4$ parts) ; V : vertes ; B : bleues", BLUE, r"font=\small"))
    TRX["4278_q1"] = (len(noms), (161 - 11) // 6)
    return pic(L)


def tr4279_q1_corrige():
    vals = [50]
    for k in range(8):
        vals.append(vals[-1] + (9 if k % 2 == 0 else -3))
    ops = [r"$+9$" if k % 2 == 0 else r"$-3$" for k in range(8)]
    L = _hflow(0, vals[:5], ops[:4], [BLUE] * 5, dx=1.35, w=.75)
    L += _hflow(-1.3, vals[4:], ops[4:], [BLUE, BLUE, _G, _G, _G], dx=1.35, w=.75)
    L.append(_n(2.7, -2.1, "$+9$ et $-3$ en alternance : $68$ ; $77$ ; $74$", _G))
    TRX["4279_q1"] = vals
    return pic(L)


RETOUR = ["E4", "C4", "C2", "B2"]


def tr4283_q2_corrige():
    L = []
    for k in range(6):
        L += [line((k, 0), (k, 5), "otRule", "line width=.5pt"), line((0, k), (5, k), "otRule", "line width=.5pt")]
    for k in range(5):
        L += [_n(k + .5, 5.45, chr(65 + k)), _n(-.4, k + .5, str(k + 1))]
    for s in OBSTACLES:
        x, y = cell(s)
        L += [rect(x - .42, y - .42, .84, .84, "otMuted", "otMuted!10"), _n(x, y, "×", "otMuted")]
    x, y = cell("C4")
    L.append(rf"\draw[otNavy,line width=1pt] ({x},{y}) circle (.17);")
    for a, b in zip(RETOUR, RETOUR[1:]):
        L.append(line(cell(a), cell(b), _G, "->,line width=1.3pt"))
    e = cell("E4")
    L.append(rf"\fill[otNavy] ({e[0]},{e[1]}) circle (2.3pt);")
    bb = cell("B2")
    L.append(line((bb[0], bb[1] - .25), (bb[0] - .4, bb[1] - .25), BLUE, "->"))
    L.append(_n(2.5, -.65, "demi-tour ; avancer $2$ ; gauche ; avancer $2$ ; droite ; avancer $1$", _G, r"font=\small"))
    L.append(_n(2.5, -1.2, "E4, C4, C2 puis B2, regard vers la gauche", _G, r"font=\small"))
    cases = []
    for a, b in zip(RETOUR, RETOUR[1:]):
        (xa, ya), (xb, yb) = cell(a), cell(b)
        n = int(abs(xb - xa) + abs(yb - ya))
        for t in range(1, n + 1):
            cases.append((xa + (xb - xa) * t / n, ya + (yb - ya) * t / n))
    TRX["4283_q2"] = (len(cases), any(cell(o) in cases for o in OBSTACLES), cell("C4") in cases)
    return pic(L)


def tr4282_q2_corrige():
    vals = executer(45, [("-", 5), ("/", 2)])
    TRX["4282_q2"] = (vals, executer(vals[-1], [("*", 2), ("+", 5)]))
    return flow("Remonter le prix", vals, [r"$-5$", r"$\div2$"], True, ["vérification : $20\\times2+5=45$"])


def tr4282_q3_corrige():
    u = .09
    L = []
    for k, (lots, c) in enumerate([(22, _G), (23, _O)]):
        y = -k * .8
        prix = 2 * lots + 5
        L.append(rect(0, y, prix * u, .5, c, c + "!15"))
        L.append(_n(-.85, y + .25, f"${lots}$ lots", c, r"font=\small"))
        L.append(_n(prix * u + .65, y + .25, f"${prix}$ €", c, r"font=\small"))
    L.append(rf"\draw[otInk,dashed,line width=1.2pt] ({50 * u},-1.05)--({50 * u},.85);")
    L.append(_n(50 * u, 1.15, "budget $50$ €", "otInk", r"font=\small"))
    L.append(_n(2.2, -1.5, "$22$ lots : $49$ € ; $23$ lots : $51$ €, trop cher", _G))
    TRX["4282_q3"] = (max(n for n in range(1, 100) if 2 * n + 5 <= 50), 2 * 22 + 5, 2 * 23 + 5)
    return pic(L)


for _nom in ("cours_ordre", "cours_inverse", "cours_suite_produit", "cours_orientations", "tr4263_q1_corrige",
             "tr4265_q1_corrige", "tr4267_q2_corrige", "tr4273_q2_corrige", "tr4275_q1_corrige", "tr4278_q1_corrige",
             "tr4279_q1_corrige", "tr4283_q2_corrige", "tr4282_q2_corrige", "tr4282_q3_corrige"):
    FIGURES[_nom] = globals()[_nom]()
