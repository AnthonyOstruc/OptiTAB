# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), rect(),
num(), dot(), jetons_partage(), jetons_paquets(), multiples_ligne(), B, G du chapitre). Quotients et restes
recalculés ici (TRX), recontrôlés dans verif_transition_315.py. Le dictionnaire C du chapitre n'est pas modifié."""

TRX = {}
_G = G
_O = "otOrange!85!black"


def _n(x, y, t, c=B, style=""):
    return rf'\node[text={c}{"," + style if style else ""}] at ({x:.6f},{y:.6f}) {{{t}}};'


def _boite(x, y, t, c=B, w=1.2):
    return [rect(x - w / 2, y - .3, w, .6, c), _n(x, y, t, c)]


def _fleche(x1, x2, y, t, c=B):
    return [line((x1, y), (x2, y), c, "->"), _n((x1 + x2) / 2, y + .38, t, c, r"font=\small")]


def _droite(y, a, b, pas, points, L_=5.6, lab=None):
    u = L_ / (b - a)
    L = [line((-.1, y), (L_ + .3, y), B, "->")]
    for v in range(a, b + 1, pas):
        x = (v - a) * u
        L.append(line((x, y - .1), (x, y + .1), B))
        if lab is None or v in lab:
            L.append(_n(x, y - .42, num(v), "otMuted", r"font=\small"))
    for v, t, c, dy in points:
        x = (v - a) * u
        L.append(rf"\fill[{c}] ({x:.4f},{y:.4f}) circle (2.4pt);")
        L.append(_n(x, y + dy, t, c, r"font=\small"))
    return L


# ====================================================================== COURS
def cours_reste_petit():
    TRX["cours_reste_petit"] = divmod(23, 4)
    return jetons_paquets(23, 4).replace("\n\\end{tikzpicture}", "\n" + _n(3.2, -1.6, "le reste $3$ est plus petit que $4$ : sinon on ferait un paquet de plus", "otInk", r"font=\small") + "\n\\end{tikzpicture}")


def cours_verifier():
    L = []
    for k in range(8):
        L.append(rect(k * .62, 0, .58, .55, B))
        L.append(_n(k * .62 + .29, .275, "$6$", B, r"font=\small"))
    for k in range(2):
        L.append(dot(8 * .62 + .25 + k * .35, .275, "otOrange"))
    L.append(rf"\draw[otInk,line width=.8pt,<->] (0,.85)--({8 * .62 + .7:.2f},.85);")
    L.append(_n((8 * .62 + .7) / 2, 1.2, "$50$", "otInk"))
    L.append(_n(2.8, -.5, r"$50=6\times8+2$ et $2<6$ : quotient $8$, reste $2$", _G, r"font=\small"))
    TRX["cours_verifier"] = (6 * 8 + 2, divmod(50, 6))
    return pic(L)


# ================================================================== CORRIGÉS
def tr4337_q3_corrige():
    TRX["4337_q3"] = (divmod(32, 5), divmod(3, 5))
    return jetons_partage(32, 5)


def tr4332_q2_corrige():
    TRX["4332_q2"] = divmod(65, 9)
    return multiples_ligne(9, 65, 8)


def tr4332_q3_corrige():
    s = .22
    L = []
    for k, (r, c) in enumerate([(4, 9), (6, 6), (9, 4)]):
        x0 = k * 2.4
        for i in range(r):
            for j in range(c):
                L.append(rf"\filldraw[draw=otNavy,fill=otNavy!10,line width=.4pt] ({x0 + j * s:.2f},{i * s:.2f}) rectangle ({x0 + (j + 1) * s - .03:.2f},{(i + 1) * s - .03:.2f});")
        L.append(_n(x0 + c * s / 2, -.35, f"${r}\\times{c}=36$", _G, r"font=\small"))
    L.append(_n(2.9, -.95, "$36$ est multiple de $4$, de $6$ et de $9$", _G))
    TRX["4332_q3"] = (4 * 9, 6 * 6, 9 * 4)
    return pic(L)


def tr4336_q1_corrige():
    L = _boite(0, 0, r"$96\div6$", B, 1.4) + _fleche(.75, 1.75, 0, "") + _boite(3.3, 0, r"$16$ reste $0$", _G, 2.2)
    L += _boite(0, -1.1, r"$96\div7$", B, 1.4) + _fleche(.75, 1.75, -1.1, "") + _boite(3.3, -1.1, r"$13$ reste $5$", _O, 2.2)
    L += [_n(5.3, 0, "diviseur", _G, r"font=\small"), _n(5.4, -1.1, "pas diviseur", _O, r"font=\small")]
    L.append(_n(2.4, -1.9, r"$96=6\times16$ ; $96=7\times13+5$", _G, r"font=\small"))
    TRX["4336_q1"] = (divmod(96, 6), divmod(96, 7))
    return pic(L)


def tr4336_q3_corrige():
    nums = [348, 725, 910]
    heads = ["Nombre", "Unités", "pair ?", "de 5 ?", "de 10 ?"]
    xs = [0, 1.5, 2.9, 4.2, 5.5]
    L = [_n(x, .35, h, B, r"font=\small") for x, h in zip(xs, heads)]
    L.append(line((-.7, .0), (6.1, .0)))
    res = []
    for i, n in enumerate(nums):
        y = -.5 - i * .6
        u = n % 10
        oks = [u % 2 == 0, u in (0, 5), u == 0]
        res.append(oks)
        L += [_n(xs[0], y, str(n)), _n(xs[1], y, str(u))]
        for x, ok in zip(xs[2:], oks):
            L.append(_n(x, y, "oui" if ok else "non", _G if ok else "otMuted", r"font=\small"))
    TRX["4336_q3"] = res
    return pic(L)


def tr4335_q1_corrige():
    L = _droite(0, 70, 130, 10, [(80, r"$4\times20$", B, .45), (95, "$95$", _O, .9), (120, r"$4\times30$", B, .45)])
    L.append(_n(2.8, -1.05, "$80<95<120$ : le quotient est entre $20$ et $30$", _G, r"font=\small"))
    TRX["4335_q1"] = (4 * 20, 4 * 30, 4 * 20 < 95 < 4 * 30)
    return pic(L)


def tr4335_q3_corrige():
    L = [rect(0, 0, 2.2, .6, B), _n(1.1, .3, r"$4\times22=88$", B, r"font=\small")]
    for k in range(7):
        c = _G if k < 4 else "otOrange"
        L.append(dot(2.55 + k * .38, .3, c))
    L.append(rf"\draw[{_G},line width=1pt,rounded corners=3pt] (2.35,.05) rectangle ({2.55 + 3 * .38 + .2:.2f},.55);")
    L.append(_n(3.1, .95, "un paquet de $4$ de plus", _G, r"font=\small"))
    L.append(_n(2.2, -.5, r"$7>4$ : on corrige en $95=4\times23+3$", _G, r"font=\small"))
    TRX["4335_q3"] = (4 * 22 + 7, divmod(95, 4))
    return pic(L)


def tr4341_q3_corrige():
    L = []
    for k, (a, c, t) in enumerate([(1600, _O, "estimation"), (1596, _G, "exact")]):
        y = -k * 1.3
        L += _boite(0, y, f"${num(a)}$", c, 1.3) + _fleche(.7, 1.9, y, r"$\div2$", c) + _boite(2.6, y, f"${num(a // 2)}$", c)
        L += _fleche(3.25, 4.45, y, r"$\div2$", c) + _boite(5.1, y, f"${a // 4}$", c)
        L.append(_n(6.8, y, t, c, r"font=\small"))
    L.append(_n(2.8, -2.15, "$400$ estimé, $399$ exact : très proche", _G, r"font=\small"))
    TRX["4341_q3"] = (1600 // 4, 1596 // 4)
    return pic(L)


def tr4342_q3_corrige():
    L = [rect(-.2, -.75, 2.6, 1.5, B), _n(1.1, 1.05, "la $43^e$ boîte", B, r"font=\small")]
    for k in range(6):
        x, y = (k % 3) * .8 + .3, .3 - (k // 3) * .6
        if k < 2:
            L.append(rf"\filldraw[draw={_G},fill={_G}!30,line width=.8pt] ({x:.2f},{y:.2f}) ellipse (.2 and .25);")
        else:
            L.append(rf"\draw[{_O},dashed,line width=.8pt] ({x:.2f},{y:.2f}) ellipse (.2 and .25);")
    L.append(_n(4.6, .3, "$2$ œufs, $4$ places vides", "otInk", r"font=\small"))
    L.append(_n(4.6, -.3, r"$254+4=258=43\times6$", _G, r"font=\small"))
    TRX["4342_q3"] = (6 - 254 % 6, 254 + 4, 43 * 6)
    return pic(L)


def tr4343_q3_corrige():
    w = .95
    L = []
    for k in range(6):
        L.append(rect(k * w, 0, w, .6, _G))
        L.append(_n(k * w + w / 2, .3, "$80$", _G, r"font=\small"))
    L.append(rf"\draw[otInk,line width=.8pt,<->] (0,.9)--({6 * w:.2f},.9);")
    L.append(_n(3 * w, 1.25, "$480$ images", "otInk", r"font=\small"))
    L.append(_n(3 * w, -.5, r"$480\div6=80$ ; $6\times80=480$ : pas de reste", _G, r"font=\small"))
    TRX["4343_q3"] = divmod(480, 6)
    return pic(L)


def tr4345_q1_corrige():
    pts = [(v, str(v), _G if v % 2 == 0 else _O, .45) for v in range(165, 190, 5)]
    L = _droite(0, 160, 190, 5, pts, lab=[160, 190])
    L.append(_n(2.8, -1.05, "multiples de $5$ ; pairs en vert : $170$ et $180$", _G, r"font=\small"))
    TRX["4345_q1"] = [v for v in range(161, 190) if v % 5 == 0 and v % 2 == 0]
    return pic(L)


def tr4344_q3_corrige():
    data = [("fils", 11, 9 * 1), ("rouges", 58, 9 * 6), ("bleues", 47, 9 * 4), ("vertes", 35, 9 * 3)]
    u = 4.2 / 58
    L = []
    for k, (nom, stock, utilise) in enumerate(data):
        y = -k * .7
        L.append(_n(-.85, y + .2, nom, B, r"font=\small"))
        L.append(rect(0, y, utilise * u, .4, B))
        L.append(rf"\draw[{_G},fill={_G}!25,line width=.8pt] ({utilise * u:.3f},{y:.3f}) rectangle ({stock * u:.3f},{y + .4:.3f});")
        L.append(_n(stock * u + .55, y + .2, f"${stock - utilise}$", _G, r"font=\small"))
    L.append(_n(2.2, .7, "bleu : utilisé pour $9$ bracelets ; vert : restes", "otInk", r"font=\small"))
    L.append(_n(2.2, -3.05, "restes : $2$ fils, $4$ rouges, $11$ bleues, $8$ vertes", _G, r"font=\small"))
    TRX["4344_q3"] = tuple(s - u_ for _, s, u_ in data)
    return pic(L)


for _nom in ("cours_reste_petit", "cours_verifier", "tr4337_q3_corrige", "tr4332_q2_corrige", "tr4332_q3_corrige",
             "tr4336_q1_corrige", "tr4336_q3_corrige", "tr4335_q1_corrige", "tr4335_q3_corrige", "tr4341_q3_corrige",
             "tr4342_q3_corrige", "tr4343_q3_corrige", "tr4345_q1_corrige", "tr4344_q3_corrige"):
    FIGURES[_nom] = globals()[_nom]()
