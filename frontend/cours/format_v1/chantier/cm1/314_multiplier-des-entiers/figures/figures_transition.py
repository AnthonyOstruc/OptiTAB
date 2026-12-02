# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), rect(),
num(), place(), array_fig(), area(), B, G du chapitre). Produits et décompositions recalculés ici (TRX),
recontrôlés dans verif_transition_314.py. Le dictionnaire C du chapitre n'est pas modifié."""

TRX = {}
_G = G
_O = "otOrange!85!black"


def _n(x, y, t, c=B, style=""):
    return rf'\node[text={c}{"," + style if style else ""}] at ({x:.6f},{y:.6f}) {{{t}}};'


def _boite(x, y, t, c=B, w=1.2):
    return [rect(x - w / 2, y - .3, w, .6, c), _n(x, y, t, c)]


def _fleche(x1, x2, y, t, c=B):
    return [line((x1, y), (x2, y), c, "->"), _n((x1 + x2) / 2, y + .38, t, c, r"font=\small")]


# ====================================================================== COURS
def cours_ordre_facteurs():
    s = .45
    L = []
    for k, (r, c, x0) in enumerate([(3, 5, 0), (5, 3, 3.4)]):
        for i in range(r):
            for j in range(c):
                L.append(rf"\filldraw[draw=otNavy,fill=otNavy!10,line width=.6pt] ({x0 + j * s + .06:.2f},{i * s + .06:.2f}) rectangle ({x0 + (j + 1) * s - .06:.2f},{(i + 1) * s - .06:.2f});")
        L.append(_n(x0 + c * s / 2, -.4, f"${r}\\times{c}={r * c}$", _G))
    L.append(_n(2.5, -1.0, "on tourne le rectangle : même nombre de cases", "otInk", r"font=\small"))
    TRX["cours_ordre_facteurs"] = (3 * 5, 5 * 3)
    return pic(L)


def cours_estimer():
    a, b = 3200, 3400
    u = 5.6 / (b - a)
    L = [line((-.1, 0), (5.9, 0), B, "->")]
    for v in range(a, b + 1, 50):
        L += [line(((v - a) * u, -.1), ((v - a) * u, .1), B), _n((v - a) * u, -.42, num(v), "otMuted", r"font=\scriptsize")]
    for v, t, c, dy in [(3300, "estimation", _O, .45), (3288, "exact", _G, .95)]:
        L += [rf"\fill[{c}] ({(v - a) * u:.4f},0) circle (2.4pt);", _n((v - a) * u, dy, t, c, r"font=\small")]
    L.append(_n(2.8, -1.05, r"$550\times6=3\,300$ : le produit exact $548\times6=3\,288$ est tout près", _G, r"font=\small"))
    TRX["cours_estimer"] = (550 * 6, 548 * 6)
    return pic(L)


# ================================================================== CORRIGÉS
def tr4318_q2_corrige():
    TRX["4318_q2"] = (8 * 7, 9 * 4, 56 // 8)
    return array_fig(7, 8, r"$8\times7=56$", r"$7$ rangées de $8$ : $56$ ; et $7\times8=56$")


def tr4318_q3_corrige():
    L = [_n(-1.0, 0, r"$6\times24$", B, r"font=\small")]
    for k in range(6):
        L += _boite(k * .85, 0, "$24$", B, .75)
    L.append(_n(-1.0, -1.1, r"$24\times6$", _G, r"font=\small"))
    for k in range(24):
        L.append(rect(-.375 + k * .22, -1.35, .2, .5, _G))
    L.append(_n(2.1, -1.85, "$6$ groupes de $24$ ou $24$ groupes de $6$ : $144$ perles", _G, r"font=\small"))
    TRX["4318_q3"] = (6 * 24, 24 * 6)
    return pic(L)


def tr4319_q2_corrige():
    TRX["4319_q2"] = (58 * 10, 5 * 100)
    return place(58, 1, True).replace("\n\\end{tikzpicture}", "\n" + _n(.9, -1.7, "le $5$ passe des dizaines aux centaines : $500$", _G, r"font=\small") + "\n\\end{tikzpicture}")


def tr4319_q3_corrige():
    L = []
    for k, (a, b, unite, res, tot) in enumerate([(8, 4, "dizaines", 32, 320), (6, 7, "centaines", 42, 4200), (3, 6, "centaines", 18, 1800)]):
        y = -k * .75
        L.append(_n(-.2, y, f"${a}\\times{b}$ {unite}", B, r"anchor=west,font=\small"))
        L.append(_n(3.0, y, f"$={res}$ {unite}", _G, r"anchor=west,font=\small"))
        L.append(_n(5.6, y, f"$={num(tot)}$", _G, r"anchor=west,font=\small"))
    L.append(_n(2.8, .7, "$8\\times40$ ; $6\\times700$ ; $30\\times60$", "otInk", r"font=\small"))
    TRX["4319_q3"] = (8 * 40, 6 * 700, 30 * 60)
    return pic(L)


def tr4321_q2_corrige():
    L = []
    for k, (a, y) in enumerate([(136, 0), (78, -1.3)]):
        L += _boite(0, y, f"${a}$", B) + _fleche(.65, 2.05, y, r"$\times10$") + _boite(2.8, y, f"${num(a * 10)}$", B, 1.3)
        L += _fleche(3.5, 4.9, y, r"$\div2$", _G) + _boite(5.6, y, f"${num(a * 5)}$", _G)
    L.append(_n(2.8, -2.15, "multiplier par $5$ : dix fois, puis la moitié", _G, r"font=\small"))
    TRX["4321_q2"] = (136 * 10 // 2, 78 * 10 // 2)
    return pic(L)


def tr4320_q3_corrige():
    parts = [(500, 3.0, B), (40, 1.4, B), (8, .9, B)]
    L, x = [], 0.0
    for v, w, c in parts:
        L.append(rect(x, 0, w, 1.0, c))
        L.append(_n(x + w / 2, 1.3, f"${v}$", c))
        L.append(_n(x + w / 2, .5, f"${num(6 * v)}$", _G))
        x += w
    L.append(_n(-.35, .5, "$6$", B))
    L.append(_n(x / 2, -.5, r"$3\,000+240+48=3\,288$", _G))
    TRX["4320_q3"] = (6 * 500 + 6 * 40 + 6 * 8, 548 * 6)
    return pic(L)


def tr4322_q3_corrige():
    a, b = 0, 160000
    u = 5.6 / (b - a)
    L = [line((-.1, 0), (5.9, 0), B, "->")]
    for v in range(a, b + 1, 20000):
        L += [line((v * u, -.1), (v * u, .1), B)]
        if v % 40000 == 0:
            L.append(_n(v * u, -.42, num(v), "otMuted", r"font=\scriptsize"))
    for v, t, c, dy in [(684 * 9, "Lina", _O, .45), (140000, "estimation", "otInk", .95), (684 * 207, "exact", _G, .45)]:
        L += [rf"\fill[{c}] ({v * u:.4f},0) circle (2.4pt);", _n(v * u, dy, t, c, r"font=\small")]
    L.append(_n(2.8, -1.05, r"$700\times200=140\,000$ ; $684\times207=141\,588$", _G, r"font=\small"))
    L.append(_n(2.8, -1.55, r"le $2$ vaut $200$ : Lina trouve $6\,156$, bien trop petit", _O, r"font=\small"))
    TRX["4322_q3"] = (700 * 200, 684 * 207, 684 * 7 + 684 * 2)
    return pic(L)


def tr4323_q2_corrige():
    TRX["4323_q2"] = (20 * 46 + 1 * 46, 21 * 46)
    return area(20, 1, 46, r"$21\times46$ : $20$ fois $46$ et $1$ fois $46$")


def tr4323_q3_corrige():
    L = _boite(0, 0, "$20-4$", B, 1.1) + _fleche(.6, 1.6, 0, "") + _boite(2.2, 0, "$16$") + _fleche(2.85, 3.85, 0, r"$\times7$") + _boite(4.5, 0, "$112$", _G)
    L += _boite(0, -1.3, r"$7\times20$", B, 1.1) + _fleche(.6, 1.6, -1.3, "") + _boite(2.2, -1.3, "$140$") + _fleche(2.85, 3.85, -1.3, r"$-4$") + _boite(4.5, -1.3, "$136$", _O)
    L += [_n(6.0, 0, r"$7\times(20-4)$", _G, r"font=\small"), _n(6.0, -1.3, r"$7\times20-4$", _O, r"font=\small")]
    L.append(_n(2.6, -2.15, "parenthèses d'abord : deux résultats différents", _G, r"font=\small"))
    TRX["4323_q3"] = (7 * (20 - 4), 7 * 20 - 4)
    return pic(L)


def tr4326_q3_corrige():
    u = 5.6 / 438
    L = [rect(0, 0, 146 * u, .55, B), _n(146 * u / 2, .275, "Noé $146$", B, r"font=\small")]
    for k in range(3):
        L.append(rect(k * 146 * u, -1.0, 146 * u, .55, _G))
    L.append(_n(438 * u / 2, -1.35, "Lina : $3\\times146=438$", _G, r"font=\small"))
    L.append(rf"\draw[{_O},line width=1pt,<->] ({146 * u:.3f},.8)--({438 * u:.3f},.8);")
    L.append(_n(292 * u, 1.1, "$438-146=292$ de plus", _O, r"font=\small"))
    L.append(_n(2.8, -1.95, "« trois de plus » ferait seulement $146+3=149$", "otInk", r"font=\small"))
    TRX["4326_q3"] = (438 - 146, 146 + 3)
    return pic(L)


def tr4329_q2_corrige():
    rows, cols = ["Eau", "Jus", "Lait", "Thé"], ["Fromage", "Œuf", "Poulet"]
    L = []
    for j, c in enumerate(cols):
        L.append(_n(j * 1.8, .75, c, B, r"font=\small"))
    for i, r in enumerate(rows):
        y = -i * .75
        L.append(_n(-1.6, y, r, B, r"font=\small"))
        for j in range(3):
            x = j * 1.8
            L.append(rf"\draw[{_G},fill={_G}!30,line width=.8pt] ({x - .8:.2f},{y - .3:.2f}) rectangle ({x:.2f},{y + .3:.2f});")
            L.append(rf"\draw[{_O},fill={_O}!30,line width=.8pt] ({x:.2f},{y - .3:.2f}) rectangle ({x + .8:.2f},{y + .3:.2f});")
    L += [rf"\fill[{_G}!30] (0.1,-2.95) rectangle (0.4,-2.75);", _n(1.0, -2.85, "pomme", _G, r"font=\small"),
          rf"\fill[{_O}!30] (2.1,-2.95) rectangle (2.4,-2.75);", _n(2.95, -2.85, "poire", _O, r"font=\small")]
    L.append(_n(1.8, -3.45, r"$12$ couples, chacun avec $2$ fruits : $12\times2=24$", _G, r"font=\small"))
    TRX["4329_q2"] = (len(rows) * len(cols), len(rows) * len(cols) * 2)
    return pic(L)


def tr4331_q3_corrige():
    nums = [840, 675, 1008]
    heads = ["Nombre", "Unités", "de 2 ?", "de 5 ?", "de 10 ?"]
    xs = [0, 1.5, 2.9, 4.2, 5.5]
    L = [_n(x, .35, h, B, r"font=\small") for x, h in zip(xs, heads)]
    L.append(line((-.7, .0), (6.1, .0)))
    res = []
    for i, n in enumerate(nums):
        y = -.5 - i * .6
        u = n % 10
        oks = [u % 2 == 0, u in (0, 5), u == 0]
        res.append(oks)
        L += [_n(xs[0], y, num(n)), _n(xs[1], y, str(u))]
        for x, ok in zip(xs[2:], oks):
            L.append(_n(x, y, "oui" if ok else "non", _G if ok else "otMuted", r"font=\small"))
    TRX["4331_q3"] = res
    return pic(L)


for _nom in ("cours_ordre_facteurs", "cours_estimer", "tr4318_q2_corrige", "tr4318_q3_corrige", "tr4319_q2_corrige",
             "tr4319_q3_corrige", "tr4321_q2_corrige", "tr4320_q3_corrige", "tr4322_q3_corrige", "tr4323_q2_corrige",
             "tr4323_q3_corrige", "tr4326_q3_corrige", "tr4329_q2_corrige", "tr4331_q3_corrige"):
    FIGURES[_nom] = globals()[_nom]()
