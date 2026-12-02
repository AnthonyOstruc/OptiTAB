# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (classe Fig, num(), pol(),
BILLE, sac(), roue(), cartes_20(), données SAC_COURS, SAC89, ROUE91, PIECE, URNE00 du chapitre). Les issues
comptées, fractions et fréquences dessinées sont recalculées et recontrôlées dans verif_transition_149.py (TRX).
Coordonnées en cm (k = 1)."""
TRX = {}
_R = "otRed!85!black"
_BL = "otNavy!70"
_VB = "otGreen!60!otGreenDark"
VERT_ = ("otGreenDark", "otGreen!22", "otGreenDark")
ORANGE_ = ("otOrange!90!black", "otOrange!20", "otOrange!90!black")
GRIS_ = ("otMuted!80", "white", "otMuted")
NEUTRE_ = ("otNavy", "otSky", "otNavy")
CLAIR = {"rouge": "otRed!30", "bleu": "otNavy!22", "jaune": "otOrange!35", "vert": "otGreen!35"}


def _t(F, x, y, txt, anc="center", coul="otInk", style="lab"):
    F.texte((x, y), txt, anc, style, coul, reel=False)


def _carte(F, x, y, w, h, txt, fond="otSky", bord="otNavy", coul="otInk"):
    F.add(r"\filldraw[fill=%s,draw=%s,line width=.8pt,rounded corners=3pt] (%s,%s) rectangle (%s,%s);"
          % (fond, bord, f(x), f(y), f(x + w), f(y + h)))
    F.texte((x + w / 2, y + h / 2), txt, "center", "txt,align=center", coul, reel=False)


def _hbar(F, x, y, L, h, fond, txt=None, coul="otInk", bord="otNavy", tirets=False):
    style = "draw=%s,line width=.6pt" % bord + (",dash pattern=on 3pt off 2pt" if tirets else "")
    F.add(r"\filldraw[fill=%s,%s] (%s,%s) rectangle (%s,%s);" % (fond, style, f(x), f(y), f(x + L), f(y + h)))
    if txt:
        _t(F, x + L / 2, y + h / 2, txt, "center", coul)


def _tiret(F, x0, y0, x1, y1, coul="otMuted"):
    F.add(r"\draw[%s,line width=.9pt,dash pattern=on 3pt off 2pt] (%s,%s) -- (%s,%s);" % (coul, f(x0), f(y0), f(x1), f(y1)))


def _fleche2(F, x0, y0, x1, y1, coul):
    F.add(r"\draw[%s,line width=.9pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] (%s,%s) -- (%s,%s);"
          % (coul, f(x0), f(y0), f(x1), f(y1)))


def _barres(F, cats, vals, ymax, pas, hcm=3.2, w=1.1, cols=None, valeurs=True, axe=None, larg=0.5):
    sy = hcm / ymax
    y = 0
    while y <= ymax + 1e-9:
        F.add(r"\draw[otRule,line width=.45pt] (0,%s) -- (%s,%s);" % (f(y * sy), f(len(cats) * w), f(y * sy)))
        _t(F, -0.12, y * sy, r"\small " + num(y), "east")
        y += pas
    for i, (c, v) in enumerate(zip(cats, vals)):
        x0 = i * w + (1 - larg) / 2 * w
        x1 = x0 + larg * w
        F.add(r"\fill[%s] (%s,0) rectangle (%s,%s);" % ((cols or {}).get(i, _BL), f(x0), f(x1), f(v * sy)))
        _t(F, (x0 + x1) / 2, -0.12, c, "north", "otInk", "txt,align=center")
        if valeurs:
            _t(F, (x0 + x1) / 2, v * sy + 0.08, r"\small " + num(v), "south", "otInk", "lab,fill=white,inner sep=1pt")
    F.add(r"\draw[otInk,line width=.8pt] (0,0) -- (%s,0);" % f(len(cats) * w))
    F.add(r"\draw[otInk,line width=.8pt] (0,0) -- (0,%s);" % f(ymax * sy + 0.2))
    if axe:
        _t(F, 0, ymax * sy + 0.32, axe, "south west", "otMuted", "txt")
    return sy


def _face(F, x, y, n, style=NEUTRE_, s=0.7, txt=None):
    bord, fond, coul = style
    F.add(r"\filldraw[fill=%s,draw=%s,line width=1pt,rounded corners=3pt] (%s,%s) rectangle (%s,%s);"
          % (fond, bord, f(x), f(y), f(x + s), f(y + s)))
    _t(F, x + s / 2, y + s / 2, txt if txt is not None else r"$%d$" % n, "center", coul)


def _faces(F, oy, styles, ox=0.0, pas=0.85, defaut=NEUTRE_):
    for n in range(1, 7):
        _face(F, ox + (n - 1) * pas, oy, n, styles.get(n, defaut))


def _bille(F, x, y, col, r=0.2, anneau=None):
    if anneau:
        F.add(r"\draw[%s,line width=1.4pt] (%s,%s) circle (%s);" % (anneau, f(x), f(y), f(r + 0.09)))
    F.add(r"\fill[%s] (%s,%s) circle (%s);" % (BILLE[col], f(x), f(y), f(r)))


def _piece(F, x, y, lettre, r=0.3, pile=True):
    fond, bord = ("otGreen!30", "otGreenDark") if pile else ("white", "otNavy")
    F.add(r"\filldraw[fill=%s,draw=%s,line width=.9pt] (%s,%s) circle (%s);" % (fond, bord, f(x), f(y), f(r)))
    _t(F, x, y, lettre, "center", "otInk", "txt")


def _droite(F, a, b, pas, L):
    k = L / (b - a)
    F.add(r"\draw[otInk,line width=.9pt,-{Stealth[length=1.8mm]}] (-0.2,0) -- (%s,0);" % f(L + 0.35))
    v = a
    while v <= b + 1e-9:
        x = (v - a) * k
        F.add(r"\draw[otInk,line width=.8pt] (%s,-0.09) -- (%s,0.09);" % (f(x), f(x)))
        _t(F, x, -0.17, r"\small " + num(round(v, 4)), "north")
        v += pas
    return lambda v: (v - a) * k


def _point(F, x, coul, txt, anc="south"):
    F.add(r"\fill[%s] (%s,0) circle (2.8pt);" % (coul, f(x)))
    _t(F, x, 0.22, txt, anc, coul, "txt")


# ====================================================================== COURS
def cours_favorables():
    F = Fig(1.0)
    liste = [c for c, n in SAC_COURS for _ in range(n)]
    for i, c in enumerate(liste):
        _bille(F, i * 0.62, 0, c, anneau="otGreenDark" if c == "rouge" else None)
    n = liste.count("rouge")
    _t(F, -0.3, -0.5, r"$%d$ billes rouges sur $%d$ billes : $\dfrac{%d}{%d}$" % (n, len(liste), n, len(liste)),
       "north west", VE, "txt")
    TRX["cours_favorables"] = (n, len(liste))
    return F.code()


def cours_ecritures():
    F = Fig(1.0)
    c = 0.3
    n = 0
    for i in range(10):
        for j in range(10):
            vert = i < 5 and j < 5
            n += vert
            F.add(r"\filldraw[fill=%s,draw=otNavy!40,line width=.4pt] (%s,%s) rectangle (%s,%s);"
                  % ("otGreen!45" if vert else "white", f(j * c), f(-i * c), f((j + 1) * c), f(-(i + 1) * c)))
    F.add(r"\draw[otNavy,line width=.9pt] (0,0) rectangle (3,-3);")
    _t(F, 3.3, -0.9, r"$\dfrac{1}{4} = \dfrac{%d}{100}$" % n, "west", VE)
    _t(F, 3.3, -2.0, r"$= 0{,}25 = 25\,\%$", "west", VE)
    TRX["cours_ecritures"] = (n, n / 100)
    return F.code()


def cours_contraire():
    F = Fig(1.0)
    liste = [c for c, n in SAC_COURS for _ in range(n)]
    w = 0.75
    for i, c in enumerate(liste):
        _hbar(F, i * w, 0, w, 0.6, "otOrange!30" if c == "rouge" else "otGreen!25")
        _bille(F, i * w + w / 2, 0.3, c, r=0.17)
    nr = liste.count("rouge")
    nt = len(liste)
    _t(F, nr * w / 2, 0.72, r"rouge : $\dfrac{%d}{%d}$" % (nr, nt), "south", OR, "txt")
    _t(F, (nr + nt) * w / 2, 0.72, r"pas rouge : $\dfrac{%d}{%d}$" % (nt - nr, nt), "south", VE, "txt")
    _t(F, 0, -0.15, r"$\dfrac{%d}{%d} + \dfrac{%d}{%d} = 1$" % (nr, nt, nt - nr, nt), "north west", VE)
    TRX["cours_contraire"] = (nr, nt - nr)
    return F.code()


def cours_memoire():
    F = Fig(1.0)
    for i in range(5):
        _piece(F, i * 0.75, 0, "P")
    F.add(r"\draw[%s,line width=.9pt,-{Stealth[length=1.6mm]}] (3.4,0) -- (4.0,0);" % OR)
    F.add(r"\draw[otNavy,line width=.9pt,dash pattern=on 3pt off 2pt] (4.4,0) circle (0.3);")
    _t(F, 4.4, 0, "?", "center", "otNavy", "txt")
    _t(F, -0.3, 0.45, "cinq « pile » de suite, puis :", "south west", "otMuted", "txt")
    _t(F, -0.3, -0.5, r"« face » : toujours $\dfrac{1}{2}$", "north west", VE, "txt")
    TRX["cours_memoire"] = 0.5
    return F.code()


for _nom in ("cours_favorables", "cours_ecritures", "cours_contraire", "cours_memoire"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== ÉNONCÉS
def tr3588_enonce():
    F = Fig(1.0)
    _faces(F, 0, {})
    _t(F, 0, -0.15, r"un dé équilibré : $6$ faces", "north west", "otMuted", "txt")
    TRX["3588_enonce"] = 6
    return F.code()


def tr3590_enonce():
    F = Fig(1.0)
    s, dx, dy = 1.4, 0.6, 0.45
    faces = (([(0, 0), (s, 0), (s, s), (0, s)], "white"),
             ([(0, s), (s, s), (s + dx, s + dy), (dx, s + dy)], "otSky"),
             ([(s, 0), (s + dx, dy), (s + dx, s + dy), (s, s)], "otSky!70!otNavy!25"))
    for pts, fond in faces:
        F.add(r"\filldraw[fill=%s,draw=otNavy,line width=1pt,line join=round] %s -- cycle;"
              % (fond, " -- ".join("(%s,%s)" % (f(x), f(y)) for x, y in pts)))

    def pip(o, u, v, a, b, rx, ry):
        x = o[0] + a * u[0] + b * v[0]
        y = o[1] + a * u[1] + b * v[1]
        F.add(r"\fill[otNavy] (%s,%s) ellipse (%s and %s);" % (f(x), f(y), f(rx), f(ry)))

    pip((0, 0), (s, 0), (0, s), 0.5, 0.5, 0.14, 0.14)                       # face 1, devant
    for a, b in ((0.25, 0.3), (0.75, 0.7)):
        pip((0, s), (s, 0), (dx, dy), a, b, 0.1, 0.05)                      # face 2, dessus
    for a, b in ((0.25, 0.22), (0.5, 0.5), (0.75, 0.78)):
        pip((s, 0), (dx, dy), (0, s), a, b, 0.045, 0.1)                     # face 3, côté
    _t(F, s + dx + 0.35, 1.1, "dé équilibré", "west", "otInk", "txt")
    _t(F, s + dx + 0.35, 0.55, r"faces de $1$ à $6$", "west", "otMuted", "txt")
    TRX["3590_enonce"] = 6
    return F.code()


SACS96 = [("A", 3, 2), ("B", 5, 3), ("C", 6, 4)]


def tr3596_enonce():
    F = Fig(1.0)
    for i, (nom, r_, b_) in enumerate(SACS96):
        y = -i * 0.7
        _t(F, -0.2, y, "sac " + nom, "east", "otInk", "txt")
        for j in range(r_ + b_):
            _bille(F, 0.3 + j * 0.5, y, "rouge" if j < r_ else "bleu", r=0.17)
    _t(F, -1.2, -1.95, "on gagne avec une bille rouge", "north west", "otMuted", "txt")
    TRX["3596_enonce"] = tuple((r_, r_ + b_) for _, r_, b_ in SACS96)
    return F.code()


def tr3594_enonce():
    TRX["3594_enonce"] = 20
    return cartes_20(set(), r"$20$ cartes identiques, tirées au hasard")


def tr3597_enonce():
    F = Fig(1.0)
    for i, (l, t, p) in enumerate((("P", "pile", True), ("F", "face", False))):
        _piece(F, i * 1.6, 0, l, r=0.5, pile=p)
        _t(F, i * 1.6, -0.62, t, "north", "otInk", "txt")
    _t(F, 2.5, 0.15, "on lance la pièce", "west", "otMuted", "txt")
    _t(F, 2.5, -0.35, "et on compte les « pile »", "west", "otMuted", "txt")
    TRX["3597_enonce"] = 2
    return F.code()


def tr3602_enonce():
    F = Fig(1.0)
    _carte(F, 0, 1.3, 4.6, 0.5, r"Lina gagne : $1$ ou $2$", "otOrange!20", "otOrange!90!black")
    _carte(F, 0, 0.65, 4.6, 0.5, r"Tom gagne : $4$, $5$ ou $6$", "otGreen!20", "otGreenDark")
    _carte(F, 0, 0, 4.6, 0.5, r"$3$ : on relance", "white", "otMuted")
    TRX["3602_enonce"] = (2, 3, 1)
    return F.code()


for _nom in ("tr3588_enonce", "tr3590_enonce", "tr3596_enonce", "tr3594_enonce", "tr3597_enonce", "tr3602_enonce"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== CORRIGÉS
def tr3588_q2_corrige():
    F = Fig(1.0)
    sept = [n for n in range(1, 7) if n == 7]
    tous = [n for n in range(1, 7) if 1 <= n <= 6]
    _t(F, 0, 0.82, r"A, obtenir $7$ : aucune face, impossible ($0$)", "south west", "otMuted", "txt")
    _faces(F, 0, {n: VERT_ for n in sept}, defaut=GRIS_)
    _t(F, 0, -0.88, r"E, entre $1$ et $6$ : les $6$ faces, certain ($1$)", "south west", VE, "txt")
    _faces(F, -1.7, {n: VERT_ for n in tous}, defaut=GRIS_)
    TRX["3588_q2"] = (len(sept), len(tous))
    return F.code()


def tr3588_q3_corrige():
    F = Fig(1.0)
    evs = [("B", [6]), ("C", [2, 4, 6]), ("D", [2, 3, 4, 5, 6])]
    txt = {1: r"$\dfrac{1}{6}$", 3: r"$\dfrac{3}{6} = \dfrac{1}{2}$", 5: r"$\dfrac{5}{6}$"}
    res = []
    for i, (nom, fav) in enumerate(evs):
        y = -i * 1.1
        _t(F, -0.2, y + 0.35, nom, "east", "otInk", "txt")
        _faces(F, y, {n: VERT_ for n in fav}, defaut=GRIS_)
        _t(F, 5.3, y + 0.35, txt[len(fav)], "west", VE)
        res.append(len(fav))
    TRX["3588_q3"] = tuple(res)
    return F.code()


def tr3588_q5_corrige():
    F = Fig(1.0)
    w = 0.9
    for n in range(1, 7):
        _face(F, (n - 1) * w, 0, n, ORANGE_ if n == 1 else VERT_, s=0.8)
    _t(F, 0.4, 0.95, r"obtenir $1$", "south", OR, "txt")
    _t(F, 3 * w + 0.4 - 0.45, 0.95, r"D : $2$, $3$, $4$, $5$, $6$", "south", VE, "txt")
    _t(F, 0, -0.15, r"$\dfrac{1}{6} + \dfrac{5}{6} = \dfrac{6}{6} = 1$", "north west", VE)
    TRX["3588_q5"] = (1, 5)
    return F.code()


def tr3589_q2_corrige():
    F = Fig(1.0)
    liste = [c for c, n in SAC89 for _ in range(n)]
    for i, c in enumerate(liste):
        _bille(F, i * 0.62, 0, c, anneau="otGreenDark" if c == "rouge" else None)
    n = liste.count("rouge")
    _t(F, -0.3, -0.5, r"$%d$ rouges sur $%d$ : $\dfrac{%d}{%d} = 0{,}3 = 30\,\%%$" % (n, len(liste), n, len(liste)),
       "north west", VE, "txt")
    TRX["3589_q2"] = (n, len(liste))
    return F.code()


def tr3589_q5_corrige():
    F = Fig(1.0)
    tot = sum(n for _, n in SAC89)
    k = 7.0 / tot
    x = 0
    noms = {"rouge": "rouge", "bleu": "bleue", "vert": "verte"}
    pc = []
    for c, n in SAC89:
        p = 100 * n // tot
        pc.append(p)
        _hbar(F, x, 0, n * k, 0.9, CLAIR[c], r"\shortstack{%s\\$%d\,\%%$}" % (noms[c], p))
        x += n * k
    _fleche2(F, 0, 1.15, 7.0, 1.15, "otInk")
    _t(F, 3.5, 1.25, r"$100\,\%$ : une bille est forcément tirée", "south", "otInk", "txt")
    _t(F, 0, -0.15, r"$0{,}3 + 0{,}2 + 0{,}5 = 1$", "north west", VE)
    TRX["3589_q5"] = sum(pc)
    return F.code()


def tr3590_q3_corrige():
    F = Fig(1.0)
    fav = [n for n in range(1, 7) if n > 4]
    st = {n: VERT_ for n in fav}
    st[4] = ORANGE_
    _faces(F, 0, st, defaut=GRIS_)
    _t(F, 3 * 0.85 + 0.35, -0.12, r"$4$ : non compté", "north", OR, "txt")
    _t(F, 0, -0.65, r"$5$ et $6$ : $\dfrac{2}{6} = \dfrac{1}{3}$", "north west", VE, "txt")
    TRX["3590_q3"] = (len(fav), 6)
    return F.code()


def tr3590_q4_corrige():
    F = Fig(1.0)
    moins = [n for n in range(1, 7) if n >= 2]
    plus = [n for n in range(1, 7) if n <= 2]
    _t(F, 0, 0.82, r"au moins $2$ : $\dfrac{5}{6}$", "south west", VE, "txt")
    _faces(F, 0, {n: VERT_ for n in moins}, defaut=GRIS_)
    _t(F, 0, -0.88, r"au plus $2$ : $\dfrac{2}{6}$ (à ne pas confondre)", "south west", OR, "txt")
    _faces(F, -1.7, {n: ORANGE_ for n in plus}, defaut=GRIS_)
    TRX["3590_q4"] = (len(moins), len(plus))
    return F.code()


def _cases8(F, cadre_vert, pointilles=()):
    w = 0.72
    for i, c in enumerate(ROUE91):
        x = i * w
        if i + 1 in pointilles:
            F.add(r"\draw[otMuted,line width=.8pt,dash pattern=on 3pt off 2pt] (%s,0) rectangle (%s,0.62);" % (f(x + 0.05), f(x + w - 0.05)))
            _t(F, x + w / 2, 0.31, r"$%d$" % (i + 1), "center", "otMuted")
            continue
        bord = "otGreenDark" if i + 1 in cadre_vert else "otNavy!50"
        lw = "1.6pt" if i + 1 in cadre_vert else ".6pt"
        F.add(r"\filldraw[fill=%s,draw=%s,line width=%s] (%s,0) rectangle (%s,0.62);" % (CLAIR[c], bord, lw, f(x + 0.05), f(x + w - 0.05)))
        _t(F, x + w / 2, 0.31, r"$%d$" % (i + 1), "center", "otInk")
    return w


def tr3591_q1_corrige():
    F = Fig(1.0)
    rouges = [i + 1 for i, c in enumerate(ROUE91) if c == "rouge"]
    _cases8(F, rouges)
    _t(F, 0, 0.8, "les $8$ secteurs, de même taille, dans l'ordre", "south west", "otMuted", "txt")
    _t(F, 0, -0.15, r"$%d$ secteurs rouges sur $8$ : $\dfrac{%d}{8}$" % (len(rouges), len(rouges)), "north west", VE, "txt")
    TRX["3591_q1"] = (len(rouges), 8)
    return F.code()


def tr3591_q5_corrige():
    F = Fig(1.0)
    bleus = [i + 1 for i, c in enumerate(ROUE91) if c == "bleu"]
    autres = [n for n in range(1, 9) if n not in bleus]
    _cases8(F, autres, pointilles=bleus)
    _t(F, 0, 0.8, "en pointillés : les secteurs bleus", "south west", "otMuted", "txt")
    _t(F, 0, -0.15, r"pas bleu : $%d$ sur $8$ ; $1 - \dfrac{%d}{8} = \dfrac{%d}{8}$" % (len(autres), len(bleus), len(autres)),
       "north west", VE, "txt")
    TRX["3591_q5"] = (len(autres), 8)
    return F.code()


def tr3599_q4_corrige():
    F = Fig(1.0)
    W = 6.4
    _hbar(F, 0, 0, W / 2, 0.9, CLAIR["jaune"], r"\shortstack{jaune\\environ $20$}")
    _hbar(F, W / 2, 0, W / 2, 0.9, "white", r"\shortstack{rouge ou bleu\\environ $20$}")
    _fleche2(F, 0, 1.15, W, 1.15, "otInk")
    _t(F, W / 2, 1.25, r"$40$ tours", "south", "otInk", "txt")
    _t(F, 0, -0.15, r"$40 \div 2 = 20$ : un ordre de grandeur", "north west", VE, "txt")
    _t(F, 0, -0.6, r"($17$ ou $22$ fois sont aussi possibles)", "north west", "otMuted", "txt")
    TRX["3599_q4"] = 40 // 2
    return F.code()


def tr3599_q5_corrige():
    F = Fig(1.0)
    ang = 360 // 3
    r = 1.4
    roue(F, [("jaune", ang, ""), ("rouge", ang, ""), ("bleu", ang, "")], r=r, numeros=False)
    for m in (90 - ang / 2, 90 - 3 * ang / 2, 90 - 5 * ang / 2):
        x, y = pol((0, 0), r + 0.2, m)
        _t(F, x, y, r"$%d^\circ$" % ang, "west" if x > 0.3 else ("east" if x < -0.3 else "north"), VE)
    _t(F, 0, -r - 0.65, r"$360 \div 3 = %d$" % ang, "north", VE, "txt")
    TRX["3599_q5"] = ang
    return F.code()


def tr3596_q4_corrige():
    F = Fig(1.0)
    W = 5.0
    for i, (nom, r_, n) in enumerate((("sac A", 3, 5), ("sac C", 6, 10))):
        y = -i * 0.85
        _t(F, -0.15, y + 0.25, nom, "east", "otInk", "txt")
        for j in range(n):
            _hbar(F, j * W / n, y, W / n, 0.5, CLAIR["rouge"] if j < r_ else CLAIR["bleu"])
        _t(F, W + 0.15, y + 0.25, r"$%d$ sur $%d$" % (r_, n), "west", VE, "txt")
    _tiret(F, 3 * W / 5, -0.95, 3 * W / 5, 0.7, OR)
    _t(F, 0, -1.1, r"même part de rouges : $\dfrac{3}{5} = \dfrac{6}{10} = 0{,}6$", "north west", VE, "txt")
    TRX["3596_q4"] = (3 * 10 == 6 * 5)
    return F.code()


def tr3596_q5_corrige():
    F = Fig(1.0)
    X = _droite(F, 0.55, 0.70, 0.05, 6.0)
    pa, pb, pn = 3 / 5, 5 / 8, 4 / 6
    _point(F, X(pa), "otNavy", "A et C")
    _point(F, X(pb), "otNavy", "B")
    _point(F, X(pn), "otGreenDark", r"A $+ 1$ rouge")
    _t(F, -0.2, -0.75, r"$\dfrac{4}{6} \approx 0{,}67$ : plus que $0{,}625$", "north west", VE, "txt")
    TRX["3596_q5"] = (round(pa, 3), round(pb, 3), round(pn, 2))
    return F.code()


def tr3594_q1_corrige():
    m = {n for n in range(1, 21) if n % 5 == 0}
    TRX["3594_q1"] = len(m)
    return cartes_20(m, r"$%d$ multiples de $5$ sur $20$ : $\dfrac{%d}{20} = \dfrac{1}{5} = 20\,\%%$" % (len(m), len(m)))


def tr3594_q4_corrige():
    m = {n for n in range(1, 21) if n >= 10}
    TRX["3594_q4"] = len(m)
    return cartes_20(m, r"de $10$ à $20$ : $%d$ cartes ; $\dfrac{%d}{20} = 55\,\%%$" % (len(m), len(m)))


SUITE97 = "PPFPPPFPFP"


def tr3597_q3_corrige():
    F = Fig(1.0)
    for i, l in enumerate(SUITE97):
        _piece(F, i * 0.68, 0, l, r=0.27, pile=(l == "P"))
    n = SUITE97.count("P")
    _t(F, -0.3, -0.5, r"$%d$ « pile » sur $10$ : $0{,}7$" % n, "north west", VE, "txt")
    _t(F, -0.3, -0.95, "sur si peu de lancers, c'est fréquent", "north west", "otMuted", "txt")
    TRX["3597_q3"] = n
    return F.code()


def tr3597_q5_corrige():
    F = Fig(1.0)
    n, p = PIECE[0][-1], PIECE[1][-1]
    k = 6.0 / n
    _hbar(F, 0, 0, p * k, 0.6, "otGreen!30", r"pile : $%d$" % p)
    _hbar(F, p * k, 0, (n - p) * k, 0.6, "white", r"face : $%d$" % (n - p))
    _tiret(F, n / 2 * k, -0.12, n / 2 * k, 0.9, _R)
    _t(F, n / 2 * k, 0.95, r"moitié : $500$", "south", _R, "txt")
    _t(F, 0, -0.25, r"$\dfrac{%d}{1\,000} = 0{,}497$ : à $0{,}003$ de $0{,}5$" % p, "north west", VE, "txt")
    TRX["3597_q5"] = (p, round(0.5 - p / n, 3))
    return F.code()


def tr3602_q3_corrige():
    F = Fig(1.0)
    lina = [1, 2, 3]
    tom = [4, 5, 6]
    _faces(F, 0, dict([(n, ORANGE_) for n in lina] + [(n, VERT_) for n in tom]))
    _t(F, 0.85 + 0.35, 0.85, r"Lina : $\dfrac{3}{6}$", "south", OR, "txt")
    _t(F, 4 * 0.85 + 0.35, 0.85, r"Tom : $\dfrac{3}{6}$", "south", VE, "txt")
    _t(F, 0, -0.15, "même probabilité : le jeu est équitable", "north west", VE, "txt")
    TRX["3602_q3"] = (len(lina), len(tom))
    return F.code()


def tr3602_q4_corrige():
    F = Fig(1.0)
    passes = [2, 1, 3, 2]
    for i, n in enumerate(passes):
        _face(F, i * 0.85, 0, n, GRIS_)
    F.add(r"\draw[%s,line width=.9pt,-{Stealth[length=1.6mm]}] (3.45,0.35) -- (4.05,0.35);" % OR)
    F.add(r"\draw[otNavy,line width=.9pt,dash pattern=on 3pt off 2pt,rounded corners=3pt] (4.2,0) rectangle (4.9,0.7);")
    _t(F, 4.55, 0.35, "?", "center", "otNavy", "txt")
    _t(F, 0, 0.85, "quatre défaites de Tom", "south west", "otMuted", "txt")
    _t(F, 0, -0.15, r"Tom : toujours $3$ faces sur $6$, soit $\dfrac{1}{2}$", "north west", VE, "txt")
    TRX["3602_q4"] = (3, 6, all(n < 4 for n in passes))
    return F.code()


def tr3600_q1_corrige():
    F = Fig(1.0)
    dorees, total = URNE00[0][1], URNE00[0][1] + URNE00[1][1]
    taille = total // dorees
    for g in range(dorees):
        gx, gy = (g % 2) * 2.75, -(g // 2) * 0.85
        F.add(r"\draw[otNavy!50,line width=.6pt,rounded corners=3pt] (%s,%s) rectangle (%s,%s);"
              % (f(gx), f(gy - 0.3), f(gx + taille * 0.48 + 0.1), f(gy + 0.3)))
        for j in range(taille):
            _bille(F, gx + 0.29 + j * 0.48, gy, "or" if j == 0 else "gris", r=0.17)
    _t(F, 0, -1.3, r"$1$ dorée par groupe de $5$", "north west", "otMuted", "txt")
    _t(F, 0, -1.75, r"$\dfrac{4}{20} = \dfrac{1}{5} = 0{,}2 = 20\,\%$", "north west", VE, "txt")
    TRX["3600_q1"] = (dorees, total, taille)
    return F.code()


def tr3600_q3_corrige():
    F = Fig(1.0)
    prevu = 200 // 5
    _barres(F, ["prévu", "observé"], [prevu, 43], 50, 10, hcm=3.0, w=1.5, cols={1: _VB}, axe="gagnants sur $200$ tirages")
    _t(F, -0.4, -0.65, r"$\dfrac{43}{200} = 0{,}215$ : proche de $0{,}2$", "north west", VE, "txt")
    TRX["3600_q3"] = (prevu, 43 / 200)
    return F.code()


def tr3600_q5_corrige():
    F = Fig(1.0)
    X = _droite(F, 0.15, 0.30, 0.05, 6.0)
    _point(F, X(0.2), "otNavy", "avant")
    F.add(r"\fill[otGreenDark] (%s,0) circle (2.8pt);" % f(X(5 / 21)))
    _t(F, X(5 / 21) + 0.1, 0.22, "après", "south east", VE, "txt")
    _tiret(F, X(0.25), 0, X(0.25), 0.9, _R)
    _t(F, X(0.25), 0.95, r"une chance sur quatre", "south", _R, "txt")
    _t(F, -0.2, -0.75, r"$\dfrac{5}{21} \approx 0{,}24$ : plus que $0{,}2$, moins que $0{,}25$", "north west", VE, "txt")
    TRX["3600_q5"] = round(5 / 21, 2)
    return F.code()


for _nom in ("tr3588_q2_corrige", "tr3588_q3_corrige", "tr3588_q5_corrige", "tr3589_q2_corrige", "tr3589_q5_corrige",
             "tr3590_q3_corrige", "tr3590_q4_corrige", "tr3591_q1_corrige", "tr3591_q5_corrige", "tr3599_q4_corrige",
             "tr3599_q5_corrige", "tr3596_q4_corrige", "tr3596_q5_corrige", "tr3594_q1_corrige", "tr3594_q4_corrige",
             "tr3597_q3_corrige", "tr3597_q5_corrige", "tr3602_q3_corrige", "tr3602_q4_corrige", "tr3600_q1_corrige",
             "tr3600_q3_corrige", "tr3600_q5_corrige"):
    FIGURES[_nom] = globals()[_nom]()
