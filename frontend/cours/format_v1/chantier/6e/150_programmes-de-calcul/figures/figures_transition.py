# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (classe Fig, appliquer(),
remonter(), ecr(), lab(), fleches(), barre(), lignes_programmes(), remonter_fig(), programmes P22… du chapitre).
Toutes les valeurs écrites dans les cases sont calculées par appliquer() / remonter() (fractions exactes) et
recontrôlées dans verif_transition_150.py (TRX). Coordonnées en cm (k = 1)."""
TRX = {}
_R = "otRed!85!black"
_BL = "otNavy!70"
_VB = "otGreen!60!otGreenDark"
P22R = [("x", 4), ("-", 3), ("x", 2)]
P25 = [("x", 2), ("-", 3)]
P23A = [("+", 4), ("x", 5)]
P23B = [("x", 5), ("+", 4)]
P42A = [("x", 2), ("+", 7)]
P42B = [("+", 2), ("x", 3)]
P27A = [("x", "1.5"), ("+", 3)]


def _t(F, x, y, txt, anc="center", coul="otInk", style="lab"):
    F.texte((x, y), txt, anc, style, coul, reel=False)


def _carte(F, x, y, w, h, txt, fond="otSky", bord="otNavy", coul="otInk"):
    F.add(r"\filldraw[fill=%s,draw=%s,line width=.8pt,rounded corners=3pt] (%s,%s) rectangle (%s,%s);"
          % (fond, bord, f(x), f(y), f(x + w), f(y + h)))
    F.texte((x + w / 2, y + h / 2), txt, "center", "txt,align=center", coul, reel=False)


def _tiret(F, x0, y0, x1, y1, coul="otMuted"):
    F.add(r"\draw[%s,line width=.9pt,dash pattern=on 3pt off 2pt] (%s,%s) -- (%s,%s);" % (coul, f(x0), f(y0), f(x1), f(y1)))


def _fleche2(F, x0, y0, x1, y1, coul):
    F.add(r"\draw[%s,line width=.9pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] (%s,%s) -- (%s,%s);"
          % (coul, f(x0), f(y0), f(x1), f(y1)))


def _v(x):
    """Valeur numérique simple (int si entier) d'une Fraction."""
    return int(x) if x.denominator == 1 else float(x)


def _grille(F, ymax, pas, sy, L):
    y = 0
    while y <= ymax + 1e-9:
        F.add(r"\draw[otRule,line width=.45pt] (0,%s) -- (%s,%s);" % (f(y * sy), f(L), f(y * sy)))
        _t(F, -0.12, y * sy, r"\small " + ecr(Fr(y)), "east")
        y += pas
    F.add(r"\draw[otInk,line width=.8pt] (0,0) -- (%s,0);" % f(L))
    F.add(r"\draw[otInk,line width=.8pt] (0,0) -- (0,%s);" % f(ymax * sy + 0.2))


def _paires(F, cats, va, vb, ymax, pas, hcm=3.0, w=1.3, noms=("A", "B"), cols=("otNavy!45", "otOrange!75"), egal=None, axe=None,
           pas_leg=2.6):
    """Barres groupées par deux, valeurs au-dessus sur fond blanc, légende en haut."""
    sy = hcm / ymax
    _grille(F, ymax, pas, sy, len(cats) * w)
    for i, (c, a, b) in enumerate(zip(cats, va, vb)):
        x0 = i * w + 0.15
        for j, (v, col) in enumerate(((a, cols[0]), (b, cols[1]))):
            xx = x0 + j * 0.5
            F.add(r"\fill[%s] (%s,0) rectangle (%s,%s);" % (col, f(xx), f(xx + 0.45), f(v * sy)))
            _t(F, xx + 0.225, v * sy + 0.06, r"\scriptsize " + ecr(Fr(v).limit_denominator(100)), "south", "otInk", "lab,fill=white,inner sep=1pt")
        _t(F, x0 + 0.475, -0.12, c, "north", VE if egal == i else "otInk", "txt,align=center")
    for j, (col, t) in enumerate(zip(cols, noms)):
        F.add(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (col, f(0.3 + j * pas_leg), f(ymax * sy + 0.4), f(0.58 + j * pas_leg), f(ymax * sy + 0.68)))
        _t(F, 0.7 + j * pas_leg, ymax * sy + 0.54, t, "west", "otInk", "txt")
    if axe:
        _t(F, 0, -0.95, axe, "north west", "otMuted", "txt")
    return sy


def _inverses(F, prog, titres=True):
    for i, (o, b) in enumerate(prog):
        y = -i * 0.8
        _carte(F, 0, y, 1.4, 0.56, lab(o, b), "otOrange!20", "otOrange!90!black")
        _fleche2(F, 1.55, y + 0.28, 2.85, y + 0.28, "otMuted")
        _carte(F, 3.0, y, 1.4, 0.56, lab(INV[o], b), "otGreen!20", "otGreenDark")
    if titres:
        _t(F, 0.7, 0.7, "étape", "south", OR, "txt")
        _t(F, 3.7, 0.7, "elle se défait par", "south", VE, "txt")
    ok = all(OPS[INV[o]](OPS[o](Fr(7), Fr(b)), Fr(b)) == 7 for o, b in prog)
    return ok


def _vide(F, prog, y=0.0, etiquette=None, w=1.05, g=1.2):
    fleches(F, ["$?$"] + [None] * len(prog), [lab(o, b) for o, b in prog], y=y, w=w, g=g)
    if etiquette:
        _t(F, -0.15, y + 0.33, etiquette, "east", "otNavy", "txt")


# ====================================================================== COURS
def cours_inverses():
    F = Fig(1.0)
    ok = _inverses(F, [("+", 5), ("x", 3)])
    TRX["cours_inverses"] = ok
    return F.code()


def cours_parentheses():
    F = Fig(1.0)
    a = appliquer(5, [("+", 3), ("x", 2)])
    b = appliquer(5, [("x", 2), ("+", 3)])
    _t(F, 0, 0.55, r"ajouter $3$, puis multiplier par $2$ :", "south west", "otMuted", "txt")
    _t(F, 0, 0.25, r"$\underbrace{(5 + 3)}_{%s} \times 2 = %s$" % (ecr(a[1])[1:-1], ecr(a[2])[1:-1]), "north west", VE)
    _t(F, 0, -1.05, r"multiplier par $2$, puis ajouter $3$ :", "south west", "otMuted", "txt")
    _t(F, 0, -1.35, r"$\underbrace{5 \times 2}_{%s} + 3 = %s$" % (ecr(b[1])[1:-1], ecr(b[2])[1:-1]), "north west", OR)
    TRX["cours_parentheses"] = (_v(a[2]), _v(b[2]))
    return F.code()


def cours_essais():
    F = Fig(1.0)
    prog = [("x", 3), ("+", 4)]
    essais = [5, 8, 7]
    res = [_v(appliquer(n, prog)[-1]) for n in essais]
    sy = 3.0 / 30
    w = 1.4
    _grille(F, 30, 5, sy, len(essais) * w)
    cols = ["otNavy!60", "otOrange!75", _VB]
    for i, (n, r) in enumerate(zip(essais, res)):
        x0 = i * w + 0.35
        F.add(r"\fill[%s] (%s,0) rectangle (%s,%s);" % (cols[i], f(x0), f(x0 + 0.7), f(r * sy)))
        _t(F, x0 + 0.35, r * sy + 0.08, r"\small $%d$" % r, "south", "otInk", "lab,fill=white,inner sep=1pt")
        _t(F, x0 + 0.35, -0.12, r"essai\\avec $%d$" % n, "north", "otInk", "txt,align=center")
    _tiret(F, 0, 25 * sy, len(essais) * w + 0.2, 25 * sy, _R)
    _t(F, len(essais) * w + 0.3, 25 * sy, r"voulu : $25$", "west", _R, "txt")
    _t(F, 0, 30 * sy + 0.32, r"résultat de $\times 3$, puis $+ 4$", "south west", "otMuted", "txt")
    TRX["cours_essais"] = tuple(res)
    return F.code()


def cours_abonnement():
    F = Fig(1.0)
    n = [1, 2, 3, 4]
    avec = [_v(appliquer(k, [("x", 4), ("+", 12)])[-1]) for k in n]
    sans = [k * 10 for k in n]
    _paires(F, [r"$%d$" % k for k in n], avec, sans, 40, 10, hcm=3.2, noms=("avec abonnement", "sans abonnement"),
            egal=avec.index(sans[1]) if avec[1] == sans[1] else None, axe="nombre de séances ; prix en €", pas_leg=3.7)
    TRX["cours_abonnement"] = (avec, sans)
    return F.code()


for _nom in ("cours_inverses", "cours_parentheses", "cours_essais", "cours_abonnement"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== ÉNONCÉS
def tr3822_enonce():
    F = Fig(1.0)
    _vide(F, P22R)
    _t(F, 0.525, -0.15, "nombre choisi", "north", "otMuted", "txt")
    _t(F, 3 * 2.25 + 0.525, -0.15, "résultat", "north", "otMuted", "txt")
    TRX["3822_enonce"] = len(P22R)
    return F.code()


def tr3823_enonce():
    F = Fig(1.0)
    _vide(F, P23A, 0, "A")
    _vide(F, P23B, -1.2, "B")
    TRX["3823_enonce"] = (len(P23A), len(P23B))
    return F.code()


def tr3825_enonce():
    F = Fig(1.0)
    _vide(F, P25)
    _t(F, 0.525, -0.15, "nombre choisi", "north", "otMuted", "txt")
    _t(F, 2 * 2.25 + 0.525, -0.15, "résultat", "north", "otMuted", "txt")
    TRX["3825_enonce"] = len(P25)
    return F.code()


def tr3828_enonce():
    F = Fig(1.0)
    _vide(F, P28, w=0.85, g=0.95)
    TRX["3828_enonce"] = len(P28)
    return F.code()


PROG29 = [("1", r"$+ 3$, puis $\times 2$"), ("2", r"$\times 2$, puis $+ 3$"), ("3", r"$- 1$, puis $\times 4$"),
          ("4", r"$\times 4$, puis $- 1$")]
ECR29 = [("a", r"$5 \times 4 - 1$"), ("b", r"$(5 + 3) \times 2$"), ("c", r"$5 \times 2 + 3$"), ("d", r"$(5 - 1) \times 4$")]


def _colonnes29(F):
    for i, (k, t) in enumerate(PROG29):
        _carte(F, 0, -i * 0.72, 3.0, 0.56, r"%s : %s" % (k, t), "otSky", "otNavy")
    for i, (k, t) in enumerate(ECR29):
        _carte(F, 4.6, -i * 0.72, 2.6, 0.56, r"%s. %s" % (k, t), "white", "otNavy")


def tr3829_enonce():
    F = Fig(1.0)
    _colonnes29(F)
    _t(F, 1.5, 0.7, "programmes", "south", "otMuted", "txt")
    _t(F, 5.9, 0.7, "écritures", "south", "otMuted", "txt")
    TRX["3829_enonce"] = (len(PROG29), len(ECR29))
    return F.code()


def tr3827_enonce():
    F = Fig(1.0)
    # taxi vu de côté
    F.add(r"\filldraw[fill=otOrange!45,draw=otInk,line width=.9pt,rounded corners=4pt] (0,0.25) rectangle (2.6,0.85);")
    F.add(r"\filldraw[fill=otOrange!45,draw=otInk,line width=.9pt,rounded corners=3pt] (0.55,0.85) -- (0.85,1.3) -- (1.85,1.3) -- (2.15,0.85) -- cycle;")
    F.add(r"\filldraw[fill=otSky,draw=otInk,line width=.6pt] (0.9,0.92) -- (1.05,1.22) -- (1.3,1.22) -- (1.3,0.92) -- cycle;")
    F.add(r"\filldraw[fill=otSky,draw=otInk,line width=.6pt] (1.42,0.92) -- (1.42,1.22) -- (1.67,1.22) -- (1.82,0.92) -- cycle;")
    for x in (0.6, 2.0):
        F.add(r"\filldraw[fill=otInk,draw=otInk] (%s,0.25) circle (0.24);" % f(x))
        F.add(r"\fill[white] (%s,0.25) circle (0.09);" % f(x))
    _carte(F, 3.1, 0.75, 4.0, 0.52, r"A : $3$ €, puis $1{,}50$ € par km", "otSky", "otNavy")
    _carte(F, 3.1, 0.05, 4.0, 0.52, r"B : $2$ € par km", "otOrange!20", "otOrange!90!black")
    TRX["3827_enonce"] = (3, 1.5, 2)
    return F.code()


def tr3831_enonce():
    F = Fig(1.0)
    F.add(r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (1.75,1.25) ellipse (1.6 and 0.72);")
    _t(F, 1.75, 1.25, r"je pense\\à un nombre", "center", "otNavy", "txt,align=center")
    for (x, y, r) in ((0.45, 0.35, 0.13), (0.2, 0.05, 0.08)):
        F.add(r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt] (%s,%s) circle (%s);" % (f(x), f(y), f(r)))
    _carte(F, 4.2, 0.0, 2.2, 0.55, r"j'obtiens $9$", "otGreen!20", "otGreenDark")
    TRX["3831_enonce"] = 9
    return F.code()


def tr3842_enonce():
    F = Fig(1.0)
    _vide(F, P42A, 0, "A")
    _vide(F, P42B, -1.2, "B")
    TRX["3842_enonce"] = (len(P42A), len(P42B))
    return F.code()


for _nom in ("tr3822_enonce", "tr3823_enonce", "tr3825_enonce", "tr3828_enonce", "tr3829_enonce", "tr3827_enonce",
             "tr3831_enonce", "tr3842_enonce"):
    FIGURES[_nom] = globals()[_nom]()


# ====================================================================== CORRIGÉS
def tr3822_q2_corrige():
    r1, r2 = appliquer(1, P22R)[-1], appliquer("2.5", P22R)[-1]
    TRX["3822_q2"] = (_v(r1), _v(r2))
    return lignes_programmes([("", 1, P22R), ("", "2.5", P22R)],
                             [(r"avec $1$ : $%s$ ; avec $2{,}5$ : $%s$" % (ecr(r1)[1:-1], ecr(r2)[1:-1]), "otGreenDark")], w=.95, g=1.0)


def tr3822_q4_corrige():
    F = Fig(1.0)
    v = appliquer(5, P22R)
    faux = 5 * 4 - 3 * 2
    _t(F, 0, 0, r"$\underbrace{(5 \times 4 - 3)}_{%d} \times 2 = %d$" % (_v(v[2]), _v(v[3])), "north west", VE)
    _t(F, 0, -1.25, r"sans parenthèses : $5 \times 4 - 3 \times 2 = %d$" % faux, "north west", _R, "txt")
    _t(F, 0, -1.7, r"le $\times 2$ ne porterait que sur le $3$", "north west", "otMuted", "txt")
    TRX["3822_q4"] = (_v(v[3]), faux)
    return F.code()


def tr3822_q5_corrige():
    r = remonter(0, P22R)
    TRX["3822_q5"] = _v(r[-1])
    return remonter_fig(0, P22R, r"on remonte depuis $0$ : on trouve $0{,}75$")


def tr3823_q3_corrige():
    F = Fig(1.0)
    a, b = appliquer(3, P23A), appliquer(3, P23B)
    _t(F, 0, 0.3, r"A : $\underbrace{(3 + 4)}_{%d} \times 5 = %d$" % (_v(a[1]), _v(a[2])), "north west", VE)
    _t(F, 0, -1.2, r"B : $\underbrace{3 \times 5}_{%d} + 4 = %d$" % (_v(b[1]), _v(b[2])), "north west", OR)
    TRX["3823_q3"] = (_v(a[2]), _v(b[2]))
    return F.code()


def tr3823_q5_corrige():
    F = Fig(1.0)
    wn, w4 = 0.95, 0.42
    for i in range(5):
        barre(F, i * (wn + w4), 0, wn, 0.5, "$?$", "otSky")
        barre(F, i * (wn + w4) + wn, 0, w4, 0.5, r"\small $4$", "otOrange!30")
    for i in range(5):
        barre(F, i * wn, -0.95, wn, 0.5, "$?$", "otSky")
    barre(F, 5 * wn, -0.95, w4, 0.5, r"\small $4$", "otOrange!30")
    _t(F, -0.15, 0.25, "A", "east", "otNavy", "txt")
    _t(F, -0.15, -0.7, "B", "east", "otNavy", "txt")
    _t(F, 0, -1.15, r"$? $ : le nombre choisi, $5$ fois dans A et dans B", "north west", "otMuted", "txt")
    _t(F, 0, -1.6, r"les $4$ : $5 \times 4 = 20$ dans A, $4$ dans B ; $20 - 4 = 16$", "north west", VE, "txt")
    TRX["3823_q5"] = (5 * 4, 4, 5 * 4 - 4)
    return F.code()


def tr3825_q2_corrige():
    res = [_v(appliquer(n, P25)[-1]) for n in ("7.5", 10, 20)]
    TRX["3825_q2"] = tuple(res)
    return lignes_programmes([("", "7.5", P25), ("", 10, P25), ("", 20, P25)],
                             [(r"$7{,}5 \times 2 = 15$ : on n'oublie pas les dixièmes", "otGreenDark")])


def tr3825_q5_corrige():
    r = remonter(0, P25)
    TRX["3825_q5"] = _v(r[-1])
    return remonter_fig(0, P25, r"$0 + 3 = 3$ ; $3 \div 2 = 1{,}5$")


def tr3824_q2_corrige():
    F = Fig(1.0)
    TRX["3824_q2"] = _inverses(F, P24)
    return F.code()


def tr3824_q5_corrige():
    r = remonter(7, P24)
    TRX["3824_q5"] = _v(r[-1])
    return remonter_fig(7, P24, r"on remonte depuis $7$ : on trouve $5$")


def tr3826_q1_corrige():
    F = Fig(1.0)
    v = appliquer(4, P26_A)
    avant = v[1]
    apres = remonter(v[-1], P26_A[2:])[-1]
    fleches(F, [ecr(v[0]), ecr(avant), ecr(apres), ecr(v[-1])], [lab(*P26_A[0]), "$?$", lab(*P26_A[2])],
            coul_cases={1: "otOrange!20", 2: "otGreen!20"})
    _t(F, 1 * 2.25 + 0.525, -0.15, "on avance", "north", OR, "txt")
    _t(F, 2 * 2.25 + 0.525, -0.15, r"on recule : $10 \times 2$", "north", VE, "txt")
    _t(F, 0, -0.75, r"l'étape effacée transforme $%s$ en $%s$" % (ecr(avant)[1:-1], ecr(apres)[1:-1]), "north west", "otInk", "txt")
    TRX["3826_q1"] = (_v(avant), _v(apres))
    return F.code()


def tr3826_q5_corrige():
    r = appliquer(10, P26_A)[-1]
    TRX["3826_q5"] = _v(r)
    return lignes_programmes([("", 10, P26_A)], [(r"avec $10$, on obtient $%s$" % ecr(r)[1:-1], "otGreenDark")])


def tr3828_q2_corrige():
    a, b = appliquer(8, P28)[-1], appliquer("2.5", P28)[-1]
    TRX["3828_q2"] = (_v(a), _v(b))
    return lignes_programmes([("", 8, P28), ("", "2.5", P28)],
                             [(r"chaque fois, on retrouve le nombre choisi", "otGreenDark")], w=.85, g=.95)


def tr3828_q5_corrige():
    F = Fig(1.0)
    W, w6 = 2.0, 0.9
    y1 = 1.9
    for i in range(2):
        barre(F, i * (W + w6), y1, W, 0.55, "nombre", "otSky")
        barre(F, i * (W + w6) + W, y1, w6, 0.55, "$6$", "otOrange!30")
    _t(F, -0.15, y1 + 0.27, r"après $\times\,2$", "east", "otInk", "txt")
    y2 = 0.95
    barre(F, 0, y2, W, 0.55, "nombre", "otSky")
    barre(F, W + w6, y2, W, 0.55, "nombre", "otSky")
    barre(F, 2 * W + w6, y2, w6, 0.55, "$6$", "otOrange!30")
    F.add(r"\draw[%s,line width=.9pt,dash pattern=on 3pt off 2pt] (%s,%s) rectangle (%s,%s);" % (_R, f(W), f(y2), f(W + w6), f(y2 + 0.55)))
    _t(F, -0.15, y2 + 0.27, r"après $-\,6$", "east", "otInk", "txt")
    y3 = 0.0
    barre(F, 0, y3, W, 0.55, "nombre", "otSky")
    barre(F, W, y3, w6 / 2, 0.55, r"\small $3$", "otOrange!30")
    _t(F, -0.15, y3 + 0.27, r"après $\div\,2$", "east", "otInk", "txt")
    _t(F, 0, -0.15, r"résultat : le nombre choisi $+ 3$ ; avec $5$ : $8$", "north west", VE, "txt")
    v = appliquer(5, [("+", 6), ("x", 2), ("-", 6), (":", 2)])[-1]
    TRX["3828_q5"] = _v(v)
    return F.code()


ASSOC29 = {"1": "b", "2": "c", "3": "d", "4": "a"}


def tr3829_q1_corrige():
    F = Fig(1.0)
    _colonnes29(F)
    lettres = [k for k, _ in ECR29]
    for i, (k, _) in enumerate(PROG29):
        j = lettres.index(ASSOC29[k])
        F.add(r"\draw[otGreenDark,line width=1pt] (3.05,%s) -- (4.55,%s);" % (f(-i * 0.72 + 0.28), f(-j * 0.72 + 0.28)))
    _t(F, 0, -2.35, "parenthèses : l'addition ou la soustraction est faite d'abord", "north west", VE, "txt")
    ok = all(_v(appliquer(5, p)[-1]) == v for p, v in (([("+", 3), ("x", 2)], (5 + 3) * 2), ([("x", 2), ("+", 3)], 5 * 2 + 3),
                                                      ([("-", 1), ("x", 4)], (5 - 1) * 4), ([("x", 4), ("-", 1)], 5 * 4 - 1)))
    TRX["3829_q1"] = (tuple(sorted(ASSOC29.items())), ok)
    return F.code()


def tr3829_q4_corrige():
    p1, p3 = [("+", 3), ("x", 2)], [("-", 1), ("x", 4)]
    a, b = appliquer(6, p1)[-1], appliquer(6, p3)[-1]
    TRX["3829_q4"] = (_v(a), _v(b))
    return lignes_programmes([("1", 6, p1), ("3", 6, p3)], [(r"avec $6$ : $%d$ et $%d$, différents" % (_v(a), _v(b)), "otGreenDark")])


def tr3827_q3_corrige():
    r = remonter(24, P27A)
    TRX["3827_q3"] = _v(r[-1])
    return remonter_fig(24, P27A, r"$24 - 3 = 21$ ; $21 \div 1{,}5 = 14$ : $14$ km")


def tr3827_q5_corrige():
    F = Fig(1.0)
    d = [4, 5, 6, 7]
    a = [_v(appliquer(k, P27A)[-1]) for k in d]
    b = [2 * k for k in d]
    eg = [i for i in range(len(d)) if a[i] == b[i]]
    _paires(F, [r"$%d$ km" % k for k in d], a, b, 15, 5, hcm=3.0, noms=("compagnie A", "compagnie B"),
            egal=eg[0] if eg else None, axe=r"même prix pour $6$ km : $12$ €", pas_leg=3.0)
    TRX["3827_q5"] = (d[eg[0]] if eg else None, a, b)
    return F.code()


def tr3831_q3_corrige():
    F = Fig(1.0)
    lea = [("" , 0)]
    v_lea = [Fr(9)]
    for o, b in [(INV[o], b) for o, b in P31]:
        v_lea.append(OPS[o](v_lea[-1], Fr(b)))
    v_ok = remonter(9, P31)
    fleches(F, [ecr(x) for x in v_lea], [lab(INV[o], b) for o, b in P31], y=0, coul_ops={i: _R for i in range(3)},
            coul_cases={3: "otRed!15"})
    fleches(F, [ecr(x) for x in v_ok], [lab(INV[o], b) for o, b in reversed(P31)], y=-1.3,
            coul_ops={i: "otGreenDark" for i in range(3)}, coul_cases={3: "otGreen!20"})
    _t(F, -0.15, 0.33, "Léa", "east", _R, "txt")
    _t(F, -0.15, -0.97, "juste", "east", VE, "txt")
    _t(F, 0, -1.5, "il faut défaire d'abord la dernière étape", "north west", VE, "txt")
    TRX["3831_q3"] = (_v(v_lea[-1]), _v(v_ok[-1]))
    return F.code()


def tr3831_q5_corrige():
    r = appliquer(4, P31)[-1]
    TRX["3831_q5"] = _v(r)
    return lignes_programmes([("", 4, P31)], [(r"avec $4$, on retrouve $4$", "otGreenDark")])


def tr3842_q4_corrige():
    F = Fig(1.0)
    xs = [0, 1, 2, 3, 4]
    A = [_v(appliquer(x, P42A)[-1]) for x in xs]
    B = [_v(appliquer(x, P42B)[-1]) for x in xs]
    sx, sy = 1.25, 0.17
    _grille(F, 20, 5, sy, 4 * sx + 0.3)
    for x in xs:
        _t(F, x * sx, -0.15, r"\small $%d$" % x, "north")
    for vals, col in ((A, "otNavy"), (B, "otOrange!90!black")):
        F.add(r"\draw[%s,line width=1pt] %s;" % (col, " -- ".join("(%s,%s)" % (f(x * sx), f(v * sy)) for x, v in zip(xs, vals))))
        for x, v in zip(xs, vals):
            F.add(r"\fill[%s] (%s,%s) circle (2.4pt);" % (col, f(x * sx), f(v * sy)))
    _t(F, 4 * sx + 0.4, A[-1] * sy, r"A : $+ 2$ à chaque fois", "west", "otNavy", "txt")
    _t(F, 4 * sx + 0.4, B[-1] * sy, r"B : $+ 3$ à chaque fois", "west", OR, "txt")
    _t(F, 0, -0.65, r"nombre choisi ; égalité pour $1$, puis B passe devant", "north west", "otMuted", "txt")
    TRX["3842_q4"] = (A[1] - A[0], B[1] - B[0], [x for x, a, b in zip(xs, A, B) if a == b])
    return F.code()


def tr3842_q5_corrige():
    a, b = appliquer("0.5", P42A)[-1], appliquer("0.5", P42B)[-1]
    TRX["3842_q5"] = (_v(a), _v(b))
    return lignes_programmes([("A", "0.5", P42A), ("B", "0.5", P42B)],
                             [(r"A : $8$ ; B : $7{,}5$ : A donne le plus grand", "otGreenDark")])


for _nom in ("tr3822_q2_corrige", "tr3822_q4_corrige", "tr3822_q5_corrige", "tr3823_q3_corrige", "tr3823_q5_corrige",
             "tr3825_q2_corrige", "tr3825_q5_corrige", "tr3824_q2_corrige", "tr3824_q5_corrige", "tr3826_q1_corrige",
             "tr3826_q5_corrige", "tr3828_q2_corrige", "tr3828_q5_corrige", "tr3829_q1_corrige", "tr3829_q4_corrige",
             "tr3827_q3_corrige", "tr3827_q5_corrige", "tr3831_q3_corrige", "tr3831_q5_corrige", "tr3842_q4_corrige",
             "tr3842_q5_corrige"):
    FIGURES[_nom] = globals()[_nom]()
