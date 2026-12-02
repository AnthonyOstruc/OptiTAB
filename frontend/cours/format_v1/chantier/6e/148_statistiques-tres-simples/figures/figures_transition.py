# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (classe Fig, num(), pol(),
données OISEAUX, ARBRES, TEMP_PARIS, LIVRES, BANQUISE, ANIMAUX, VENTES, PLUIE, PAPILLONS, FRUITS du chapitre).
Toutes les valeurs dessinées sont recalculées depuis ces données et recontrôlées dans verif_transition_148.py (TRX).
Coordonnées en cm (k = 1)."""
from math import gcd as _pgcd

TRX = {}
_R = "otRed!85!black"
_BL = "otNavy!70"
_VB = "otGreen!60!otGreenDark"


def _t(F, x, y, txt, anc="center", coul="otInk", style="lab"):
    F.texte((x, y), txt, anc, style, coul, reel=False)


def _carte(F, x, y, w, h, txt, fond="otSky", bord="otNavy", coul="otInk"):
    F.add(r"\filldraw[fill=%s,draw=%s,line width=.8pt,rounded corners=3pt] (%s,%s) rectangle (%s,%s);"
          % (fond, bord, f(x), f(y), f(x + w), f(y + h)))
    F.texte((x + w / 2, y + h / 2), txt, "center", "txt,align=center", coul, reel=False)


def _hbar(F, x, y, L, h, fond, txt=None, coul="otInk", tirets=False):
    style = "draw=otNavy,line width=.6pt" + (",dash pattern=on 3pt off 2pt" if tirets else "")
    F.add(r"\filldraw[fill=%s,%s] (%s,%s) rectangle (%s,%s);" % (fond, style, f(x), f(y), f(x + L), f(y + h)))
    if txt:
        _t(F, x + L / 2, y + h / 2, txt, "center", coul)


def _fleche2(F, x0, y0, x1, y1, coul):
    F.add(r"\draw[%s,line width=.9pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] (%s,%s) -- (%s,%s);"
          % (coul, f(x0), f(y0), f(x1), f(y1)))


def _tiret(F, x0, y0, x1, y1, coul="otMuted"):
    F.add(r"\draw[%s,line width=.8pt,dash pattern=on 3pt off 2pt] (%s,%s) -- (%s,%s);" % (coul, f(x0), f(y0), f(x1), f(y1)))


def _barres(F, cats, vals, ymax, pas, hcm=3.2, w=1.1, cols=None, valeurs=True, ox=0.0, axe=None, larg=0.5):
    """Diagramme en barres (cm) : grille discrète, une couleur par barre, valeurs sur fond blanc."""
    sy = hcm / ymax
    y = 0
    while y <= ymax + 1e-9:
        F.add(r"\draw[otRule,line width=.45pt] (%s,%s) -- (%s,%s);" % (f(ox), f(y * sy), f(ox + len(cats) * w), f(y * sy)))
        _t(F, ox - 0.12, y * sy, r"\small " + num(y), "east")
        y += pas
    for i, (c, v) in enumerate(zip(cats, vals)):
        x0 = ox + i * w + (1 - larg) / 2 * w
        x1 = x0 + larg * w
        col = (cols or {}).get(i, _BL)
        if v > 0:
            F.add(r"\fill[%s] (%s,0) rectangle (%s,%s);" % (col, f(x0), f(x1), f(v * sy)))
        _t(F, (x0 + x1) / 2, -0.12, c, "north", "otInk", "txt,align=center")
        if valeurs:
            _t(F, (x0 + x1) / 2, v * sy + 0.08, r"\small " + num(v), "south", "otInk", "lab,fill=white,inner sep=1pt")
    F.add(r"\draw[otInk,line width=.8pt] (%s,0) -- (%s,0);" % (f(ox), f(ox + len(cats) * w)))
    F.add(r"\draw[otInk,line width=.8pt] (%s,0) -- (%s,%s);" % (f(ox), f(ox), f(ymax * sy + 0.2)))
    if axe:
        _t(F, ox, ymax * sy + 0.32, axe, "south west", "otMuted", "txt")
    return sy


def _secteur(F, c, r, a, b, fond, bord="white"):
    F.add(r"\fill[%s,draw=%s,line width=1pt] (%s,%s) -- ++(%s:%s) arc (%s:%s:%s) -- cycle;"
          % (fond, bord, f(c[0]), f(c[1]), f(a), f(r), f(a), f(b), f(r)))


# ====================================================================== COURS
def cours_pas():
    F = Fig(1.0)
    sy = 3.2 / 20
    for y in range(0, 21, 5):
        F.add(r"\draw[otRule,line width=.45pt] (0,%s) -- (2.2,%s);" % (f(y * sy), f(y * sy)))
        _t(F, -0.12, y * sy, r"\small $%d$" % y, "east")
    v = (10 + 15) / 2
    F.add(r"\fill[%s] (0.9,0) rectangle (1.6,%s);" % (_BL, f(v * sy)))
    _tiret(F, 0, v * sy, 0.9, v * sy, "otGreenDark")
    F.add(r"\draw[otInk,line width=.8pt] (0,0) -- (2.2,0);")
    F.add(r"\draw[otInk,line width=.8pt] (0,0) -- (0,%s);" % f(20 * sy + 0.2))
    _fleche2(F, -0.75, 10 * sy, -0.75, 15 * sy, OR)
    _t(F, -0.85, 12.5 * sy, r"pas : $5$", "east", OR, "txt")
    _t(F, 1.8, v * sy, r"environ $12{,}5$", "west", VE, "txt")
    _t(F, -0.2, -0.3, r"à mi-chemin entre $10$ et $15$", "north west", VE, "txt")
    TRX["cours_pas"] = (15 - 10, v)
    return F.code()


def _de_plus(F, ox, n1, v1, n2, v2, sy, legende, g=1.7):
    F.add(r"\fill[%s] (%s,0) rectangle (%s,%s);" % (_BL, f(ox), f(ox + 0.7), f(v1 * sy)))
    F.add(r"\fill[otOrange!45] (%s,0) rectangle (%s,%s);" % (f(ox + g), f(ox + g + 0.7), f(v2 * sy)))
    xa = ox + g + 1.05
    _tiret(F, ox + 0.7, v1 * sy, xa + 0.15, v1 * sy)
    _fleche2(F, xa, v2 * sy, xa, v1 * sy, VE)
    _tiret(F, ox + g + 0.7, v2 * sy, xa + 0.15, v2 * sy)
    F.add(r"\draw[otInk,line width=.8pt] (%s,0) -- (%s,0);" % (f(ox - 0.15), f(xa + 0.3)))
    _t(F, ox + 0.35, -0.12, n1, "north", "otInk", "txt,align=center")
    _t(F, ox + g + 0.35, -0.12, n2, "north", "otInk", "txt,align=center")
    _t(F, ox + 0.35, v1 * sy + 0.08, r"\small $%d$" % v1, "south")
    _t(F, ox + g + 0.35, v2 * sy + 0.08, r"\small $%d$" % v2, "south")
    _t(F, ox - 0.15, -0.95, legende, "north west", VE, "txt")


def _fois(F, ox, n1, v1, n2, v2, sy, legende, g=1.7):
    F.add(r"\fill[%s] (%s,0) rectangle (%s,%s);" % (_BL, f(ox), f(ox + 0.7), f(v1 * sy)))
    k = v1 // v2
    for j in range(k):
        F.add(r"\filldraw[fill=otOrange!30,draw=otOrange!90!black,line width=.6pt] (%s,%s) rectangle (%s,%s);"
              % (f(ox + g), f(j * v2 * sy), f(ox + g + 0.7), f((j + 1) * v2 * sy)))
        _t(F, ox + g + 0.35, (j + 0.5) * v2 * sy, r"\small $%d$" % v2, "center")
    F.add(r"\draw[otInk,line width=.8pt] (%s,0) -- (%s,0);" % (f(ox - 0.15), f(ox + g + 0.9)))
    _t(F, ox + 0.35, -0.12, n1, "north", "otInk", "txt,align=center")
    _t(F, ox + g + 0.35, -0.12, n2, "north", "otInk", "txt,align=center")
    _t(F, ox + 0.35, v1 * sy + 0.08, r"\small $%d$" % v1, "south")
    _t(F, ox - 0.15, -0.95, legende, "north west", VE, "txt")
    return k


def cours_plus_fois():
    F = Fig(1.0)
    sy = 0.07
    _de_plus(F, 0, "fraise", 40, "orange", 10, sy, r"de plus : $40 - 10 = 30$")
    k = _fois(F, 4.6, "fraise", 40, r"$4 \times$\\orange", 10, sy, r"fois plus : $10 \times 4 = 40$")
    TRX["cours_plus_fois"] = (40 - 10, k)
    return F.code()


def cours_reperes_disque():
    F = Fig(1.0)
    r = 0.85
    res = []
    for i, (part, txt) in enumerate(((2, "la moitié"), (4, "le quart"), (8, "un huitième"))):
        c = (i * 2.9, 0)
        ang = 360 // part
        F.add(r"\filldraw[fill=white,draw=otNavy,line width=.8pt] (%s,0) circle (%s);" % (f(c[0]), f(r)))
        _secteur(F, c, r, 90, 90 - ang, "otGreen!45", "otNavy")
        _t(F, c[0], -r - 0.15, r"%s : $%d^\circ$" % (txt, ang), "north", VE, "txt")
        res.append(ang)
    TRX["cours_reperes_disque"] = tuple(res)
    return F.code()


CHIOT = ([1, 2, 3, 4, 5, 6], [2, 4, 6, 8, 10, 11])


def cours_lire_courbe():
    F = Fig(1.0)
    xs, ys = CHIOT
    wcm, hcm = 5.4, 3.6
    sx, sy = wcm / 6, hcm / 12
    nuage(F, xs, ys, 6, 1, 12, 2, "âge (mois)", "masse (kg)", hcm=hcm, wcm=wcm)
    m3 = ys[xs.index(3)]
    a10 = xs[ys.index(10)]
    F.add(r"\draw[otGreenDark,line width=1pt,dash pattern=on 3pt off 2pt,-{Stealth[length=1.8mm]}] (%s,0) -- (%s,%s) -- (0,%s);"
          % (f(3 * sx), f(3 * sx), f(m3 * sy), f(m3 * sy)))
    F.add(r"\draw[%s,line width=1pt,dash pattern=on 3pt off 2pt,-{Stealth[length=1.8mm]}] (0,%s) -- (%s,%s) -- (%s,0);"
          % (OR, f(10 * sy), f(a10 * sx), f(10 * sy), f(a10 * sx)))
    _t(F, 0, -1.15, r"$3$ mois : on monte, puis on lit $%d$ kg" % m3, "north west", VE, "txt")
    _t(F, 0, -1.6, r"$10$ kg : on va à la courbe, puis on lit $%d$ mois" % a10, "north west", OR, "txt")
    TRX["cours_lire_courbe"] = (m3, a10)
    return F.code()


for _nom in ("cours_pas", "cours_plus_fois", "cours_reperes_disque", "cours_lire_courbe"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== ÉNONCÉS
CLASSES_AS = [("6e A", 24, 12), ("6e B", 20, 15), ("6e C", 27, 18)]


def tr3815_enonce():
    F = Fig(1.0)
    _barres(F, [r"%s\\(sur $%d$)" % (c, n) for c, n, _ in CLASSES_AS], [a for _, _, a in CLASSES_AS], 20, 5,
            hcm=3.0, w=1.6, axe="élèves inscrits à l'AS")
    TRX["3815_enonce"] = tuple(a for _, _, a in CLASSES_AS)
    return F.code()


def tr3819_enonce():
    F = Fig(1.0)
    r = 1.3
    F.add(r"\draw[otNavy,line width=.9pt] (0,0) circle (%s);" % f(r))
    F.add(r"\draw[otNavy,line width=.9pt] (0,0) -- (0,%s);" % f(r))
    F.add(r"\fill[otNavy] (0,0) circle (1.6pt);")
    for i, (v, nom) in enumerate(ANIMAUX):
        y = 0.9 - i * 0.6
        F.add(r"\fill[%s] (2.0,%s) rectangle (2.28,%s);" % (COUL_SECT[i], f(y - 0.14), f(y + 0.14)))
        _t(F, 2.42, y, r"%s : $%d$" % (nom, v), "west", "otInk", "txt")
    _t(F, 0, -r - 0.2, r"le disque entier : les $%d$ élèves" % sum(v for v, _ in ANIMAUX), "north", "otMuted", "txt")
    TRX["3819_enonce"] = sum(v for v, _ in ANIMAUX)
    return F.code()


def tr3821_enonce():
    F = Fig(1.0)
    # papillon : quatre ailes, un corps, deux antennes
    for sx_ in (-1, 1):
        F.add(r"\filldraw[fill=otOrange!45,draw=otOrange!90!black,line width=.8pt,rotate around={%s:(0,0)}] (%s,0.45) ellipse (0.55 and 0.4);"
              % (f(sx_ * -25), f(sx_ * 0.5)))
        F.add(r"\filldraw[fill=otOrange!25,draw=otOrange!90!black,line width=.8pt,rotate around={%s:(0,0)}] (%s,-0.35) ellipse (0.38 and 0.3);"
              % (f(sx_ * 25), f(sx_ * 0.38)))
        F.add(r"\draw[otInk,line width=.7pt] (0,0.55) .. controls (%s,0.9) .. (%s,1.1);" % (f(sx_ * 0.1), f(sx_ * 0.3)))
    F.add(r"\filldraw[fill=otInk,draw=otInk] (0,0.05) ellipse (0.08 and 0.55);")
    for i, t in enumerate(("même endroit", "même durée", r"en $2024$ et en $2025$")):
        _carte(F, 1.6, 0.75 - i * 0.62, 3.2, 0.5, t)
    TRX["3821_enonce"] = 2
    return F.code()


for _nom in ("tr3815_enonce", "tr3819_enonce", "tr3821_enonce"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== CORRIGÉS
def tr3804_q3_corrige():
    F = Fig(1.0)
    v = dict(zip(OISEAUX[0], OISEAUX[1]))
    sy = 0.075
    _de_plus(F, 0, "moineau", v["moineau"], "merle", v["merle"], sy, r"$35 - 15 = 20$ de plus")
    k = _fois(F, 4.8, "mésange", v["mésange"], r"$2 \times$\\rouge-gorge", v[r"rouge-\\gorge"], sy, r"$10 \times 2 = 20$ : $2$ fois plus")
    TRX["3804_q3"] = (v["moineau"] - v["merle"], k)
    return F.code()


def tr3804_q5_corrige():
    F = Fig(1.0)
    tot = sum(OISEAUX[1])
    tiers = tot // 3
    k = 0.06
    _hbar(F, 0, 0, tiers * k, 0.6, "otGreen!35", r"moineaux $%d$" % OISEAUX[1][0])
    _hbar(F, tiers * k, 0, tiers * k, 0.6, "white", r"$%d$" % tiers)
    _hbar(F, 2 * tiers * k, 0, tiers * k, 0.6, "white", r"$%d$" % tiers)
    _fleche2(F, 0, 0.85, tot * k, 0.85, "otInk")
    _t(F, tot * k / 2, 0.95, r"$%d$ oiseaux" % tot, "south", "otInk", "txt")
    _t(F, 0, -0.15, r"$%d \div 3 = %d$ : les moineaux sont le tiers" % (tot, tiers), "north west", VE, "txt")
    TRX["3804_q5"] = (tot, tiers, OISEAUX[1][0])
    return F.code()


def tr3807_q4_corrige():
    F = Fig(1.0)
    k = 0.1
    fonds = ["otNavy!25", "otOrange!35", "otGreen!40", "otRed!20"]
    x = 0
    for i, (v, nom) in enumerate(ARBRES):
        _hbar(F, x, 0, v * k, 0.6, fonds[i], r"$%d$" % v)
        if i < 2:
            _t(F, x + v * k / 2, 0.72, nom, "south", "otInk", "txt")
        elif i == 2:
            _t(F, x + v * k / 2, -0.12, nom, "north", "otInk", "txt")
        else:
            _t(F, x + v * k / 2, 0.72, nom, "south", "otInk", "txt")
        x += v * k
    reste = 80 - ARBRES[0][0] - ARBRES[1][0]
    _t(F, 0, -0.62, r"$80 - 40 - 20 = %d$, puis $%d \div 2 = %d$" % (reste, reste, reste // 2), "north west", VE, "txt")
    TRX["3807_q4"] = (reste, reste // 2)
    return F.code()


def tr3807_q5_corrige():
    F = Fig(1.0)
    r = 1.3
    F.add(r"\draw[otNavy,line width=.9pt] (0,0) circle (%s);" % f(r))
    _secteur(F, (0, 0), r, 180, 135, "otGreen!50", "otNavy")
    for j in range(8):
        if j * 45 not in (135, 180):
            _tiret(F, 0, 0, *pol((0, 0), r, j * 45))
    _t(F, *pol((0, 0), r + 0.2, 157.5), r"$45^\circ$", "east", VE, "lab")
    _t(F, r + 0.3, 0.2, "tilleuls :", "west", VE, "txt")
    _t(F, r + 0.3, -0.25, r"$10$ sur $80$, un huitième", "west", VE, "txt")
    _t(F, 0, -r - 0.15, r"$360 \div 8 = 45$", "north", VE, "txt")
    TRX["3807_q5"] = (80 // ARBRES[2][0], 360 // (80 // ARBRES[2][0]))
    return F.code()


def tr3806_q2_corrige():
    F = Fig(1.0)
    sy = 0.15
    for y in range(0, 26, 5):
        F.add(r"\draw[otInk,line width=.6pt] (-0.08,%s) -- (0.08,%s);" % (f(y * sy), f(y * sy)))
        _t(F, -0.15, y * sy, r"\small $%d$" % y, "east")
    F.add(r"\draw[otInk,line width=.8pt] (0,0) -- (0,%s);" % f(25 * sy + 0.2))
    tmax, tmin = max(TEMP_PARIS), min(TEMP_PARIS)
    for t, c, txt in ((tmax, _R, r"juillet, août : $%d$ °C" % tmax), (tmin, "otNavy", r"janvier, décembre : $%d$ °C" % tmin)):
        F.add(r"\fill[%s] (0,%s) circle (2.6pt);" % (c, f(t * sy)))
        _tiret(F, 0, t * sy, 0.75, t * sy, c)
        _t(F, 1.6, t * sy, txt, "west", c, "txt")
    _fleche2(F, 0.6, tmin * sy, 0.6, tmax * sy, VE)
    _t(F, 0.75, (tmin + tmax) / 2 * sy, r"$%d - %d = %d$ °C" % (tmax, tmin, tmax - tmin), "west", VE, "txt")
    _t(F, 0, 25 * sy + 0.3, "température (°C)", "south west", "otMuted", "txt")
    TRX["3806_q2"] = tmax - tmin
    return F.code()


_MOIS_C = ["jan.", "fév.", "mars", "avr.", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc."]


def tr3806_q4_corrige():
    F = Fig(1.0)
    d = [TEMP_PARIS[i + 1] - TEMP_PARIS[i] for i in range(6)]
    cats = [r"%s\\%s" % (_MOIS_C[i], _MOIS_C[i + 1]) for i in range(6)]
    im = d.index(max(d))
    _barres(F, cats, d, 5, 1, hcm=2.5, w=1.05, cols={im: _VB}, axe="hausse (°C)")
    TRX["3806_q4"] = (_MOIS_C[im] + "-" + _MOIS_C[im + 1], max(d))
    return F.code()


def tr3806_q5_corrige():
    F = Fig(1.0)
    d = [TEMP_PARIS[i] - TEMP_PARIS[i + 1] for i in range(7, 11)]
    cats = [r"%s\\%s" % (_MOIS_C[i], _MOIS_C[i + 1]) for i in range(7, 11)]
    im = d.index(max(d))
    _barres(F, cats, d, 6, 1, hcm=2.6, w=1.15, cols={im: OR + "!80"}, axe="baisse (°C)")
    TRX["3806_q5"] = (_MOIS_C[7 + im] + "-" + _MOIS_C[8 + im], max(d))
    return F.code()


def tr3811_q4_corrige():
    F = Fig(1.0)
    livres = [n * k for k, n in zip(*LIVRES)]
    cats = [r"$%d \times %d$" % (n, k) for k, n in zip(*LIVRES)]
    _barres(F, cats, livres, 20, 5, hcm=3.0, w=1.15, cols={i: _VB for i in range(6)}, axe="livres lus par chaque groupe")
    _t(F, 0, -0.62, r"$%s = %d$ livres" % (" + ".join(str(x) for x in livres), sum(livres)), "north west", VE, "txt")
    TRX["3811_q4"] = sum(livres)
    return F.code()


def tr3811_q5_corrige():
    F = Fig(1.0)
    tot = sum(LIVRES[1])
    au_moins_2 = sum(n for k, n in zip(*LIVRES) if k >= 2)
    k = 0.2
    _hbar(F, 0, 0, au_moins_2 * k, 0.6, "otGreen!35", r"au moins $2$ livres : $%d$" % au_moins_2)
    _hbar(F, au_moins_2 * k, 0, (tot - au_moins_2) * k, 0.6, "white", r"$%d$" % (tot - au_moins_2))
    for j in (1, 2):
        _tiret(F, j * tot / 3 * k, 0.6, j * tot / 3 * k, 0.95, _R)
    for j in range(3):
        _t(F, (j + 0.5) * tot / 3 * k, 0.75, r"\small un tiers", "center", _R, "txt")
    _t(F, 0, -0.15, r"$%d \div 3 = %d$ ; $%d \times 2 = %d$ : les deux tiers" % (tot, tot // 3, tot // 3, 2 * tot // 3),
       "north west", VE, "txt")
    TRX["3811_q5"] = (au_moins_2, 2 * tot // 3)
    return F.code()


def tr3818_q2_corrige():
    F = Fig(1.0)
    a, b = BANQUISE[1][0], BANQUISE[1][-1]
    sy = _barres(F, ["1980", "2020"], [a, b], 8, 1, hcm=3.2, w=1.4, valeurs=True)
    # barres : 1980 de 0,35 à 1,05 ; 2020 de 1,75 à 2,45
    _tiret(F, 1.05, a * sy, 2.6, a * sy, VE)
    _fleche2(F, 2.6, b * sy, 2.6, a * sy, VE)
    _t(F, 2.75, (a + b) / 2 * sy, r"$7{,}7 - 4{,}0 = 3{,}7$", "west", VE, "txt")
    _t(F, 0, 8 * sy + 0.32, "millions de km²", "south west", "otMuted", "txt")
    TRX["3818_q2"] = round(a - b, 1)
    return F.code()


def tr3818_q4_corrige():
    F = Fig(1.0)
    a, b = BANQUISE[1][0], BANQUISE[1][-1]
    sy = _barres(F, ["1980", "2020"], [a, b], 9, 1, hcm=4.5, w=1.4, valeurs=True)
    m = a / 2
    _tiret(F, 0, m * sy, 3.0, m * sy, _R)
    _t(F, 3.1, m * sy, r"moitié de $7{,}7$ : $3{,}85$", "west", _R, "txt")
    _t(F, 0, -0.62, r"$4{,}0 > 3{,}85$ : un peu plus que la moitié", "north west", VE, "txt")
    TRX["3818_q4"] = (round(m, 2), b > m)
    return F.code()


def _groupes(F, y, ng, cols, rows, nv, pas=0.17):
    x = 0
    for g in range(ng):
        w = (cols - 1) * pas + 0.24
        h = (rows - 1) * pas + 0.24
        vert = g < nv
        F.add(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);"
              % ("otGreen!30" if vert else "white", f(x), f(y), f(x + w), f(y - h)))
        for r_ in range(rows):
            for c_ in range(cols):
                F.add(r"\fill[%s] (%s,%s) circle (1.5pt);" % ("otGreenDark" if vert else "otNavy!45",
                                                              f(x + 0.12 + c_ * pas), f(y - 0.12 - r_ * pas)))
        x += w + 0.15
    return x


def tr3815_q2_corrige():
    F = Fig(1.0)
    res = []
    for i, (c, n, a) in enumerate(CLASSES_AS):
        g = _pgcd(n, a)
        ng, nv = n // g, a // g
        cols, rows = {12: (6, 2), 5: (5, 1), 9: (3, 3)}[g]
        y = -i * 1.0
        _t(F, -0.15, y - 0.2, c, "east", "otInk", "txt")
        xf = _groupes(F, y, ng, cols, rows, nv)
        _t(F, max(xf, 3.1) + 0.1, y - 0.2, r"$%d$ sur $%d$ : $%d$ sur $%d$" % (a, n, nv, ng), "west", VE, "txt")
        res.append((nv, ng))
    _t(F, 0, -2.75, r"en vert : les groupes d'inscrits", "north west", "otMuted", "txt")
    TRX["3815_q2"] = tuple(res)
    return F.code()


def tr3815_q5_corrige():
    F = Fig(1.0)
    W = 5.0
    lignes = [("6e A", 16, 28), ("6e C", 18, 27)]
    for i, (c, a, n) in enumerate(lignes):
        y = -i * 0.85
        _t(F, -0.15, y + 0.25, c, "east", "otInk", "txt")
        _hbar(F, 0, y, W * a / n, 0.5, "otGreen!35")
        _hbar(F, W * a / n, y, W - W * a / n, 0.5, "white")
        _t(F, W + 0.15, y + 0.25, r"$%d$ sur $%d$" % (a, n), "west", VE, "txt")
    _tiret(F, W * 2 / 3, -0.95, W * 2 / 3, 0.75, _R)
    _t(F, W * 2 / 3, 0.8, "deux tiers", "south", _R, "txt")
    _t(F, -0.9, -1.1, r"la 6e A reste avant la ligne des deux tiers", "north west", VE, "txt")
    TRX["3815_q5"] = (16 * 3 < 2 * 28, 18 * 3 == 2 * 27)
    return F.code()


def tr3819_q3_corrige():
    F = Fig(1.0)
    r = 1.4
    n = sum(v for v, _ in ANIMAUX)
    pas = 360 // n
    _secteur(F, (0, 0), r, 90, 90 - ANIMAUX[0][0] * pas, "otNavy!25", "otNavy!25")
    _secteur(F, (0, 0), r, 90, 90 - pas, OR + "!70", "otNavy")
    for j in range(n):
        F.add(r"\draw[otNavy!45,line width=.4pt] (0,0) -- (%s,%s);" % tuple(f(u) for u in pol((0, 0), r, 90 - j * pas)))
    F.add(r"\draw[otNavy,line width=.9pt] (0,0) circle (%s);" % f(r))
    _t(F, 0, -r - 0.15, r"$1$ élève : $360 \div %d = %d^\circ$" % (n, pas), "north", OR, "txt")
    _t(F, 0, -r - 0.6, r"chien : $%d \times %d = %d^\circ$ (en bleu)" % (ANIMAUX[0][0], pas, ANIMAUX[0][0] * pas), "north", "otNavy", "txt")
    TRX["3819_q3"] = (pas,) + tuple(v * pas for v, _ in ANIMAUX)
    return F.code()


def tr3816_q3_corrige():
    F = Fig(1.0)
    sy = 3.2 / 6
    for y in range(94, 101):
        F.add(r"\draw[otRule,line width=.45pt] (0,%s) -- (4.2,%s);" % (f((y - 94) * sy), f((y - 94) * sy)))
        _t(F, -0.1, (y - 94) * sy, r"\small $%d$" % y, "east")
    res = []
    for i, (c, v) in enumerate(zip(*VENTES)):
        x0 = 1.0 + i * 1.9
        F.add(r"\fill[otNavy!75] (%s,0) rectangle (%s,%s);" % (f(x0), f(x0 + 0.8), f((v - 94) * sy)))
        _t(F, x0 + 0.4, -0.12, c, "north", "otInk", "txt")
        _t(F, x0 + 0.4, (v - 94) * sy + 0.1, r"$%d$ graduations" % (v - 94), "south", OR, "txt,fill=white,inner sep=1pt")
        res.append(v - 94)
    F.add(r"\draw[otInk,line width=.8pt] (0,3.45) -- (0,0) -- (4.2,0);")
    _t(F, -0.6, -0.62, r"$6 = 3 \times 2$ : la barre paraît $3$ fois plus haute", "north west", _R, "txt")
    TRX["3816_q3"] = res[1] // res[0]
    return F.code()


def tr3816_q4_corrige():
    F = Fig(1.0)
    sy = 3.6 / 100
    for y in range(0, 101, 20):
        _t(F, -0.1, y * sy, r"\small $%d$" % y, "east")
        F.add(r"\draw[otInk,line width=.6pt] (-0.05,%s) -- (0,%s);" % (f(y * sy), f(y * sy)))
    for i, (c, v) in enumerate(zip(*VENTES)):
        x0 = 0.4 + i * 1.4
        F.add(r"\fill[otRule] (%s,0) rectangle (%s,%s);" % (f(x0), f(x0 + 0.8), f(94 * sy)))
        F.add(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (_R, f(x0), f(94 * sy), f(x0 + 0.8), f(v * sy)))
        _t(F, x0 + 0.4, -0.12, c, "north", "otInk", "txt")
    _tiret(F, 0, 94 * sy, 3.2, 94 * sy, _R)
    F.add(r"\draw[otInk,line width=.8pt] (0,%s) -- (0,0) -- (3.2,0);" % f(100 * sy + 0.2))
    _t(F, 3.3, 94 * sy, r"$94$ : là où commençait l'axe", "west", _R, "txt")
    _t(F, 3.3, 47 * sy, "en gris : la partie coupée", "west", "otMuted", "txt")
    _t(F, -0.6, -0.62, "seul le haut rouge était dessiné", "north west", _R, "txt")
    TRX["3816_q4"] = 94
    return F.code()


def tr3820_q2_corrige():
    F = Fig(1.0)
    jui, octo = PLUIE[6], PLUIE[9]
    k = _fois(F, 0, "octobre", octo, r"$4 \times$\\juillet", jui, 0.035, r"$%d \times 4 = %d$" % (jui, octo))
    TRX["3820_q2"] = k
    return F.code()


def tr3820_q3_corrige():
    F = Fig(1.0)
    p = PLUIE
    saisons = [("hiver", p[11] + p[0] + p[1]), ("printemps", p[2] + p[3] + p[4]), ("été", p[5] + p[6] + p[7]),
               ("automne", p[8] + p[9] + p[10])]
    vals = [v for _, v in saisons]
    im = vals.index(min(vals))
    _barres(F, [n for n, _ in saisons], vals, 250, 50, hcm=3.2, w=1.5, cols={im: OR + "!80"}, axe="pluie de la saison (mm)")
    TRX["3820_q3"] = tuple(vals)
    return F.code()


def tr3821_q2_corrige():
    F = Fig(1.0)
    a, b = sum(PAPILLONS[1]), sum(PAPILLONS[2])
    t = a // 3
    k = 0.12
    _t(F, -0.15, 0.25, r"$2024$ : $%d$" % a, "east", "otInk", "txt")
    _t(F, -0.15, -0.6, r"$2025$ : $%d$" % b, "east", "otInk", "txt")
    for j in range(3):
        _hbar(F, j * t * k, 0, t * k, 0.5, "otSky", r"$%d$" % t)
    for j in range(2):
        _hbar(F, j * t * k, -0.85, t * k, 0.5, "otGreen!35", r"$%d$" % t)
    _hbar(F, 2 * t * k, -0.85, t * k, 0.5, "white", r"$-%d$" % (a - b), _R, tirets=True)
    _t(F, -1.8, -1.05, r"$%d \div 3 = %d$ : la baisse est d'un tiers" % (a, t), "north west", VE, "txt")
    TRX["3821_q2"] = (a, b, t)
    return F.code()


def tr3821_q3_corrige():
    F = Fig(1.0)
    noms, v24, v25 = PAPILLONS
    w = 1.3
    sy = 3.0 / 20
    for y in range(0, 21, 5):
        F.add(r"\draw[otRule,line width=.45pt] (0,%s) -- (%s,%s);" % (f(y * sy), f(5 * w), f(y * sy)))
        _t(F, -0.12, y * sy, r"\small $%d$" % y, "east")
    moitie = []
    for i, (n, a, b) in enumerate(zip(noms, v24, v25)):
        x0 = i * w + 0.18
        F.add(r"\fill[otNavy!35] (%s,0) rectangle (%s,%s);" % (f(x0), f(x0 + 0.45), f(a * sy)))
        col = _VB if 2 * b == a else "otNavy!80"
        if 2 * b == a:
            moitie.append(n.replace(r"\\", " "))
        F.add(r"\fill[%s] (%s,0) rectangle (%s,%s);" % (col, f(x0 + 0.5), f(x0 + 0.95), f(b * sy)))
        _t(F, x0 + 0.225, a * sy + 0.06, r"\scriptsize $%d$" % a, "south", "otInk", "lab,fill=white,inner sep=1pt")
        _t(F, x0 + 0.725, b * sy + 0.06, r"\scriptsize $%d$" % b, "south", "otInk", "lab,fill=white,inner sep=1pt")
        _t(F, x0 + 0.475, -0.12, n, "north", "otInk", "txt,align=center")
    F.add(r"\draw[otInk,line width=.8pt] (0,0) -- (%s,0);" % f(5 * w))
    F.add(r"\draw[otInk,line width=.8pt] (0,0) -- (0,%s);" % f(20 * sy + 0.2))
    for j, (col, t) in enumerate((("otNavy!35", "2024"), ("otNavy!80", "2025"))):
        F.add(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (col, f(0.3 + j * 1.6), f(20 * sy + 0.35), f(0.58 + j * 1.6), f(20 * sy + 0.63)))
        _t(F, 0.7 + j * 1.6, 20 * sy + 0.49, t, "west", "otInk", "txt")
    _t(F, 0, -1.0, "en vert : divisé par deux", "north west", VE, "txt")
    baisses = [a - b for a, b in zip(v24, v25)]
    TRX["3821_q3"] = (noms[baisses.index(max(baisses))], tuple(moitie))
    return F.code()


def tr3821_q5_corrige():
    F = Fig(1.0)
    W = 5.6
    res = []
    for i, (an, tot, pie) in enumerate((("2024", sum(PAPILLONS[1]), PAPILLONS[1][0]), ("2025", sum(PAPILLONS[2]), PAPILLONS[2][0]))):
        y = -i * 1.25
        g = _pgcd(tot, pie)
        part = tot // 8
        _t(F, 0, y + 0.62, r"%s : $%d$ sur $%d$, c'est $%d$ sur $%d$" % (an, pie, tot, pie // g, tot // g), "south west", VE, "txt")
        for j in range(8):
            _hbar(F, j * W / 8, y, W / 8, 0.5, "otGreen!35" if j < 3 else "white", r"$%d$" % part)
        res.append((pie // g, tot // g))
    TRX["3821_q5"] = tuple(res)
    return F.code()


for _nom in ("tr3804_q3_corrige", "tr3804_q5_corrige", "tr3807_q4_corrige", "tr3807_q5_corrige", "tr3806_q2_corrige",
             "tr3806_q4_corrige", "tr3806_q5_corrige", "tr3811_q4_corrige", "tr3811_q5_corrige", "tr3818_q2_corrige",
             "tr3818_q4_corrige", "tr3815_q2_corrige", "tr3815_q5_corrige", "tr3819_q3_corrige", "tr3816_q3_corrige",
             "tr3816_q4_corrige", "tr3820_q2_corrige", "tr3820_q3_corrige", "tr3821_q2_corrige", "tr3821_q3_corrige",
             "tr3821_q5_corrige"):
    FIGURES[_nom] = globals()[_nom]()
