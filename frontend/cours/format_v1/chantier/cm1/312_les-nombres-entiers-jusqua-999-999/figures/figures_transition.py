# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (pic(), node(), line(), rect(),
stack(), num(), groups(), GREEN, BLUE du chapitre). Valeurs des chiffres, regroupements et comparaisons recalculés
ici (TRX), recontrôlés dans verif_transition_312.py. Le dictionnaire C du chapitre n'est pas modifié."""

TRX = {}
_G = GREEN
_O = "otOrange!85!black"
_RANGS = ["CM", "DM", "UM", "c", "d", "u"]


def _n(x, y, t, c=BLUE, style=""):
    return rf'\node[text={c}{"," + style if style else ""}] at ({x:.6f},{y:.6f}) {{{t}}};'


def _tab(n, x0=0.0, y0=0.0, hi=None, w=.72, titres=True, gris=()):
    """Tableau de rangs (six chiffres) ; hi : {indice: couleur} ; gris : indices estompés."""
    hi = hi or {}
    L = []
    s = str(n).zfill(6)
    for k in range(6):
        x = x0 + k * w
        c = hi.get(k)
        fill = (c + "!18") if c else "white"
        L.append(rf"\draw[otRule,fill={fill},line width=.6pt] ({x:.3f},{y0 - .35:.3f}) rectangle ({x + w:.3f},{y0 + .35:.3f});")
        L.append(_n(x + w / 2, y0, s[k], "otMuted" if k in gris else (c or BLUE)))
        if titres:
            L.append(_n(x + w / 2, y0 + .6, _RANGS[k], BLUE, r"font=\small"))
    L.append(line((x0 + 3 * w, y0 - .45), (x0 + 3 * w, y0 + .45), BLUE))
    return L


def _droite(y, a, b, pas, points, x0=0.0, L_=5.0, lab_pas=1):
    """Droite graduée de a à b ; points : liste (valeur, étiquette, couleur)."""
    u = L_ / (b - a)
    L = [line((x0 - .1, y), (x0 + L_ + .3, y), BLUE, "->")]
    for k, v in enumerate(range(a, b + 1, pas)):
        x = x0 + (v - a) * u
        L.append(line((x, y - .1), (x, y + .1), BLUE))
        if k % lab_pas == 0:
            L.append(_n(x, y - .42, rf"\small {num(v)}", "otMuted"))
    for v, t, c in points:
        x = x0 + (v - a) * u
        L.append(rf"\fill[{c}] ({x:.4f},{y:.4f}) circle (2.4pt);")
        L.append(_n(x, y + .42, t, c, r"font=\small"))
    return L


def _cartes_valeur(n, hi_rang, y=0.0):
    """Décomposition en cartes : une carte par chiffre non nul ; hi_rang : indice du rang mis en valeur."""
    s = str(n).zfill(6)
    L, x = [], 0.0
    for k, ch in enumerate(s):
        if ch == "0":
            continue
        v = int(ch) * 10 ** (5 - k)
        w = .25 + .19 * len(num(v).replace("~", ""))
        c = _G if k == hi_rang else BLUE
        L.append(rect(x, y - .3, w, .6, c))
        L.append(_n(x + w / 2, y, num(v), c))
        x += w + .35
        if k < 5 and any(cc != "0" for cc in s[k + 1:]):
            L.append(_n(x - .175, y, "$+$", "otInk"))
    return L, x


# ====================================================================== COURS
def cours_zero():
    L = _tab(60300, hi={2: _O, 4: _O, 5: _O}, gris=(0,))
    L.append(_n(2.16, -.85, "les zéros gardent la place des rangs vides", _G))
    L.append(_n(2.16, -1.4, "sans eux, $63$ n'a plus rien à voir avec $60\\,300$", "otInk", r"font=\small"))
    TRX["cours_zero"] = (60300 // 10000 % 10, 60300 // 100 % 10)
    return pic(L)


def cours_valeur():
    n = 25734
    L = _tab(n, hi={3: _G})
    L.append(rf"\draw[{_O},line width=1.2pt] (0.72,-.52)--(0.72,-.62)--({4 * .72:.2f},-.62)--({4 * .72:.2f},-.52);")
    L.append(_n(2.16, -.95, "nombre de centaines : $257$", _O))
    L.append(_n(2.16, 1.3, "chiffre des centaines : $7$", _G))
    TRX["cours_valeur"] = (n // 100 % 10, n // 100)
    return pic(L)


def cours_lettres():
    L = _tab(240300, hi={0: _G, 1: _G, 2: _G, 3: BLUE, 4: BLUE, 5: BLUE})
    L += [_n(1.08, -.9, "deux-cent-quarante-mille", _G), _n(3.75, -.9, "trois-cents", BLUE)]
    L.append(_n(2.16, -1.5, "on lit classe par classe : la classe des mille, puis les unités", "otInk", r"font=\small"))
    TRX["cours_lettres"] = (240300 // 1000, 240300 % 1000)
    return pic(L)


def cours_suivant():
    L = _droite(0, 39997, 40001, 1, [(39999, "", BLUE), (40000, "$+1$", _G)], L_=5.0)
    L.append(_n(2.5, -1.05, "$39\\,999+1=40\\,000$ : chaque $9$ devient $0$, le $3$ devient $4$", _G, r"font=\small"))
    TRX["cours_suivant"] = 39999 + 1
    return pic(L)


RANGES = [82500, 86040, 99000, 104000]


def cours_ranger():
    pts = [(v, num(v), _G if k % 2 else BLUE) for k, v in enumerate(RANGES)]
    L = _droite(0, 80000, 110000, 5000, [], L_=6.0, lab_pas=2)
    u = 6.0 / 30000
    for k, (v, t, c) in enumerate(pts):
        x = (v - 80000) * u
        L.append(rf"\fill[{c}] ({x:.4f},0) circle (2.4pt);")
        L.append(_n(x, .45 if k % 2 == 0 else .9, t, c, r"font=\small"))
    L.append(_n(3.0, -1.05, "plus à droite, plus grand : ordre croissant de gauche à droite", "otInk", r"font=\small"))
    TRX["cours_ranger"] = sorted(RANGES) == RANGES
    return pic(L)


# ================================================================== CORRIGÉS
def tr4287_q2_corrige():
    L = _tab(70040, hi={3: _O, 5: _O})
    L.append(_n(2.16, -.85, "$70\\,040$ : $0$ centaine, $0$ unité", _G))
    TRX["4287_q2"] = (70040 // 100 % 10, 70040 % 10)
    return pic(L)


def tr4287_q3_corrige():
    L = _tab(402708, 0, 0, {})
    L += _tab(40278, 0, -1.25, {k: _O for k in range(6)}, titres=False, gris=(0,))
    L += [_n(-.75, 0, "juste", _G, r"font=\small"), _n(-.75, -1.25, "Camille", _O, r"font=\small")]
    L.append(_n(2.16, -2.05, "sans les zéros, les chiffres changent de rang", _G))
    TRX["4287_q3"] = (402708 != 40278, str(402708).replace("0", "") == str(40278).replace("0", ""))
    return pic(L)


def tr4288_q3_corrige():
    vals = [4, 15, 8, 7]
    t = groups(vals, True, [])
    total = vals[0] * 1000 + vals[1] * 100 + vals[2] * 10 + vals[3]
    TRX["4288_q3"] = total
    return t.replace("\n\\end{tikzpicture}", "\n" + _n(1.8, -3.8, r"$4\,000+1\,500+80+7=5\,587$", _G) + "\n\\end{tikzpicture}")


def tr4290_q1_corrige():
    L, w = _cartes_valeur(368514, 1)
    L.append(_n(w / 2, .8, r"$368\,514$", "otInk"))
    L.append(_n(w / 2, -.85, "chiffre des dizaines de mille : $6$, il vaut $60\\,000$", _G))
    TRX["4290_q1"] = (368514 // 10000 % 10, 368514 // 10000 % 10 * 10000)
    return pic(L)


def tr4290_q3_corrige():
    L = [rect(0, -.3, 3.3, .6, _G), _n(1.65, 0, r"$3\,685$ centaines", _G), _n(3.65, 0, "$+$", "otInk"),
         rect(4.0, -.3, 1.5, .6, BLUE), _n(4.75, 0, "$14$ unités", BLUE)]
    L.append(_n(2.75, -.85, r"$3\,685\times100=368\,500$ et $368\,500+14=368\,514$", _G))
    TRX["4290_q3"] = (368514 // 100, 368514 % 100)
    return pic(L)


def tr4296_q1_corrige():
    L = _tab(86400, hi={3: _G}) + _tab(86040, 0, -1.2, {3: _O}, titres=False)
    L.append(_n(2.16, -2.0, "premier rang différent : les centaines, $4>0$", _G))
    TRX["4296_q1"] = (86400 > 86040, str(86400).zfill(6)[3], str(86040).zfill(6)[3])
    return pic(L)


def tr4296_q3_corrige():
    L = _tab(100000, hi={0: _G}) + _tab(85999, 0, -1.2, {0: _O}, titres=False, gris=(0,))
    L.append(_n(2.16, -2.0, "aux centaines de mille : $1$ contre $0$", _G))
    L.append(_n(2.16, -2.55, "le rang le plus fort décide, pas le nombre de $9$", "otInk", r"font=\small"))
    TRX["4296_q3"] = 100000 > 85999
    return pic(L)


def tr4292_q3_corrige():
    avant, apres = [28, 14, 7, 5], [29, 4, 7, 5]
    L = []
    for j, (vals, titre, c) in enumerate([(avant, "donné", BLUE), (apres, "regroupé", _G)]):
        x = 1.9 + j * 2.6
        L.append(_n(x, .75, titre, c, r"font=\small"))
        for k, v in enumerate(vals):
            y = -k * .75
            L.append(rect(x - .45, y - .28, .9, .56, c))
            L.append(_n(x, y, f"${v}$", c))
    for k, nom in enumerate(["milliers", "centaines", "dizaines", "unités"]):
        L.append(_n(.5, -k * .75, nom, BLUE, r"font=\small"))
    L.append(line((2.45, -.75), (3.95, -.1), _O, "->"))
    L.append(_n(3.2, -3.25, "$14$ centaines $=1$ millier et $4$ centaines : $29\\,475$", _G, r"font=\small"))
    TRX["4292_q3"] = (avant[0] * 1000 + avant[1] * 100 + avant[2] * 10 + avant[3], apres[0] * 1000 + apres[1] * 100 + 75)
    return pic(L)


def tr4295_q3_corrige():
    L = _droite(0, 89997, 90001, 1, [(89998, "avant", _G), (89999, "", BLUE), (90000, "après", _G)], L_=5.0)
    L.append(_n(2.5, -1.05, "juste avant : $89\\,998$ ; juste après : $90\\,000$", _G))
    L.append(_n(2.5, -1.55, "les $9$ deviennent $0$ et le $8$ devient $9$", "otInk", r"font=\small"))
    TRX["4295_q3"] = (89999 - 1, 89999 + 1)
    return pic(L)


def tr4300_q3_corrige():
    L = _tab(24679, hi={0: _O}, gris=(0,))
    L.append(_n(2.16, -.85, "un $0$ en tête ne compte pas : $24\\,679$", _G))
    L.append(_n(2.16, -1.4, "seulement cinq chiffres significatifs", "otInk", r"font=\small"))
    TRX["4300_q3"] = (int("024679"), len(str(int("024679"))))
    return pic(L)


def tr4301_q1_corrige():
    L, w = _cartes_valeur(150048, 1)
    L.append(_n(w / 2, .8, "Dune : $150\\,048$", "otInk"))
    L.append(_n(w / 2, -.85, "dizaines de mille : $5$, soit $50\\,000$", _G))
    TRX["4301_q1"] = (150048 // 10000 % 10, 150048 // 10000 % 10 * 10000)
    return pic(L)


def tr4301_q3_corrige():
    L = _droite(0, 105000, 106000, 100, [(105480, "Bouleau", _G)], L_=5.0, lab_pas=5)
    L += _droite(-1.6, 105400, 105500, 10, [(105480, "Bouleau", _G)], L_=5.0, lab_pas=5)
    L.append(_n(2.5, -2.65, "entre $105\\,000$ et $106\\,000$ ; entre $105\\,400$ et $105\\,500$", _G, r"font=\small"))
    TRX["4301_q3"] = (105480 // 1000 * 1000, 105480 // 100 * 100)
    return pic(L)


for _nom in ("cours_zero", "cours_valeur", "cours_lettres", "cours_suivant", "cours_ranger", "tr4287_q2_corrige",
             "tr4287_q3_corrige", "tr4288_q3_corrige", "tr4290_q1_corrige", "tr4290_q3_corrige", "tr4296_q1_corrige",
             "tr4296_q3_corrige", "tr4292_q3_corrige", "tr4295_q3_corrige", "tr4300_q3_corrige", "tr4301_q1_corrige",
             "tr4301_q3_corrige"):
    FIGURES[_nom] = globals()[_nom]()
