# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (outils f(), tikz(), VERT du
chapitre). verif_136_origine : figures d'énoncé sans réponse ni vert ; figures de corrigé nommées « …corrige ».
Les nombres dessinés sont recalculés dans TRX (π ≈ 3,14 en fractions exactes) et recontrôlés par verif_transition_136."""
import math as _m
from fractions import Fraction as Fr

TRX = {}
_VC = "otGreen!30"
_OC = "otOrange!28"
_NC = "otSky"
_OR = "otOrange!85!black"
P314 = Fr(314, 100)


def D_(s):
    return Fr(str(s).replace(",", "."))


def _n(x, y, t, anc="center", col="otInk", extra=""):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt%s] at (%s,%s) {%s};" % (anc, col, extra, f(x), f(y), t)


def _blocs(valeurs, k, x0=0.0, y=0.0, h=.5, cols=None, textes=None):
    L, x = [], x0
    for i, v_ in enumerate(valeurs):
        c = (cols or {}).get(i, _VC)
        w = float(v_) * k
        L.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,%s) rectangle (%s,%s);" % (c, f(x), f(y), f(x + w), f(y + h)))
        if textes and textes.get(i):
            L.append(_n(x + w / 2, y + h / 2, textes[i], "center", "otInk"))
        x += w
    return L, x


def _cercle(cx, cy, r, fond="otSky", col="otNavy", lw="1pt"):
    return r"\filldraw[fill=%s,draw=%s,line width=%s] (%s,%s) circle (%s);" % (fond, col, lw, f(cx), f(cy), f(r))


def _diam(cx, cy, r, col="otNavy"):
    return [r"\draw[%s,line width=.8pt] (%s,%s) -- (%s,%s);" % (col, f(cx - r), f(cy), f(cx + r), f(cy)),
            r"\fill[%s] (%s,%s) circle (1.5pt);" % (col, f(cx), f(cy))]


def _droite(v0, v1, k, pas, etiquettes, y=0.0):
    L = [r"\draw[otNavy,line width=.7pt,-{Stealth[length=2mm]}] (%s,%s) -- (%s,%s);" % (f(-.2), f(y), f((v1 - v0) * k + .35), f(y))]
    n = int(round((v1 - v0) / pas))
    for i in range(n + 1):
        val = v0 + i * pas
        h = .13 if any(abs(val - e) < 1e-9 for e in etiquettes) else .07
        L.append(r"\draw[otNavy,line width=.6pt] (%s,%s) -- (%s,%s);" % (f((val - v0) * k), f(y - h), f((val - v0) * k), f(y + h)))
    for val, t in etiquettes.items():
        L.append(_n((val - v0) * k, y - .17, t, "north", "otNavy"))
    return L


def _lignes(rangs, x_nom=1.2, x_calc=2.9, x_res=5.0):
    L = []
    for i, (nom, calc, res) in enumerate(rangs):
        y = -i * .62
        L += [_n(x_nom, y, nom, "east", "otNavy"), _n(x_calc, y, calc, "center", "otInk"),
              r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (%s,%s) -- (%s,%s);" % (f(x_res - .75), f(y), f(x_res - .15), f(y)),
              _n(x_res, y, res, "west", VERT)]
    return L


# ============================================================== COURS
def cours_demi_perimetre():
    W, H = 3.6, 2.25
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=1pt] (0,0) rectangle (%s,%s);" % (f(W), f(H)),
         r"\draw[%s,line width=2.4pt] (0,0) -- (%s,0) -- (%s,%s);" % (_OR, f(W), f(W), f(H)),
         r"\fill[%s] (0,0) circle (2.2pt) (%s,%s) circle (2.2pt);" % (_OR, f(W), f(H)),
         _n(W / 2, -.12, r"$12$ m", "north", "otNavy"), _n(W + .14, H / 2, r"$7{,}5$ m", "west", "otNavy"),
         _n(0, -.65, r"demi-tour, en orange : $12 + 7{,}5 = 19{,}5$ m", "north west", _OR),
         _n(0, -1.15, r"tour complet : $2 \times 19{,}5 = 39$ m", "north west", "otNavy")]
    TRX["cours_demi_perimetre"] = (12 + D_("7.5"), 2 * (12 + D_("7.5")))
    return tikz(L)


def cours_retrouver():
    k = .2
    L = [_n(0, 1.82, r"carré de périmètre $30$ cm : $30 \div 4 = 7{,}5$ cm", "south west", "otNavy")]
    L += _blocs([D_("7.5")] * 4, k, y=1.25, cols={i: _NC for i in range(4)}, textes={i: r"$7{,}5$" for i in range(4)})[0]
    L.append(_n(0, .58, r"rectangle : demi-périmètre $50 \div 2 = 25$ m", "south west", "otNavy"))
    L += _blocs([16, 9], k, cols={0: _NC, 1: _OC}, textes={0: r"$16$", 1: r"$9$"})[0]
    L.append(_n(0, -.12, r"largeur : $25 - 16 = 9$ m", "north west", _OR))
    TRX["cours_retrouver"] = (Fr(30, 4), Fr(50, 2) - 16)
    return tikz(L)


def cours_proportionnel():
    L = [_cercle(.8, 1.2, .6), _cercle(3.6, 1.2, 1.2)] + _diam(.8, 1.2, .6) + _diam(3.6, 1.2, 1.2)
    L += [_n(.8, -.15, r"diamètre $D$", "north", "otNavy"), _n(.8, -.65, r"tour $P$", "north", "otNavy"),
          _n(3.6, -.15, r"diamètre $2 \times D$", "north", "otNavy"), _n(3.6, -.65, r"tour $2 \times P$", "north", _OR)]
    TRX["cours_proportionnel"] = abs(_m.pi * 2.4 / (_m.pi * 1.2) - 2) < 1e-12
    return tikz(L)


def cours_pi_valeur():
    k = 60
    L = _droite(3.1, 3.2, k, .01, {3.1: r"$3{,}1$", 3.14: r"$3{,}14$", 3.2: r"$3{,}2$"})
    xp = (_m.pi - 3.1) * k
    L += [r"\fill[%s] (%s,0) circle (2.6pt);" % (_OR, f(xp)), _n(xp, .2, r"$\pi = 3{,}14159\ldots$", "south", _OR)]
    L.append(_n(3.0, -.7, r"$\pi \approx 3{,}14$ : arrondi au centième", "north", "otNavy"))
    TRX["cours_pi_valeur"] = round(_m.pi, 2)
    return tikz(L)


def cours_rayon_moitie():
    r = 1.1
    L = [_cercle(0, 0, r), r"\draw[%s,line width=2.4pt] (%s,0) arc (0:180:%s);" % (_OR, f(r), f(r)),
         r"\draw[otNavy,line width=.8pt] (0,0) -- (%s,0);" % f(r), r"\fill[otNavy] (0,0) circle (1.5pt);",
         _n(r / 2, .06, r"$R$", "south", "otNavy"),
         _n(1.55, .65, r"demi-cercle, en orange : $\pi \times R$", "west", _OR),
         _n(1.55, -.35, r"cercle entier : $\pi \times D = 2 \times \pi \times R$", "west", "otNavy")]
    TRX["cours_rayon_moitie"] = True
    return tikz(L)


def cours_dalles():
    k = 4.0
    L = _droite(18, 19.5, k, .5, {18: r"$18$", 18.5: r"$18{,}5$", 19: r"$19$", 19.5: r"$19{,}5$"})
    xb = (18.84 - 18) * k
    L += [r"\fill[otNavy] (%s,0) circle (2.4pt) (%s,0) circle (2.4pt);" % (f(.5 * k), f(1 * k)),
          r"\fill[%s] (%s,0) circle (2.6pt);" % (_OR, f(xb)),
          _n(.5 * k, .2, r"$37$ dalles", "south", "otNavy"), _n(1 * k, .2, r"$38$ dalles", "south", "otNavy"),
          _n(xb, -.65, r"tour du bassin : $18{,}84$ m", "north", _OR)]
    TRX["cours_dalles"] = (37 * Fr(1, 2), 2 * P314 * 3, 38 * Fr(1, 2))
    return tikz(L)


FIGURES["cours_demi_perimetre"] = cours_demi_perimetre()
FIGURES["cours_retrouver"] = cours_retrouver()
FIGURES["cours_proportionnel"] = cours_proportionnel()
FIGURES["cours_pi_valeur"] = cours_pi_valeur()
FIGURES["cours_rayon_moitie"] = cours_rayon_moitie()
FIGURES["cours_dalles"] = cours_dalles()


# ============================================================== ÉNONCÉS (sans réponse, sans vert)
def tr3762_enonce():
    L = [_cercle(.9, .9, .8)] + _diam(.9, .9, .8)
    L += [_cercle(3.8, .9, .8), r"\draw[%s,line width=1.2pt,dash pattern=on 3pt off 2pt] (3.8,.9) circle (.92);" % _OR]
    L += [_n(.9, -.12, r"$D$ : à la règle", "north", "otNavy"), _n(3.8, -.12, r"$P$ : avec une ficelle", "north", _OR)]
    TRX["3762_enonce"] = 2
    return tikz(L)


def tr3767_enonce():
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=1pt] (0,0) rectangle (3.2,1.5);",
         _n(1.6, -.12, "longueur ?", "north", "otNavy"), _n(3.34, .75, "largeur ?", "west", "otNavy"),
         _n(1.6, 1.62, r"périmètre : $20$ cm", "south", "otNavy")]
    TRX["3767_enonce"] = 20
    return tikz(L)


FIGURES["tr3762_enonce"] = tr3762_enonce()
FIGURES["tr3767_enonce"] = tr3767_enonce()


# ============================================================== CORRIGÉS
def tr3761_q3_corrige():
    k = .4
    L = [r"\fill[otOrange!18] (0,0) rectangle (%s,%s);" % (f(9 * k), f(4 * k))]
    for i in range(1, 9):
        L.append(r"\draw[otOrange!60,line width=.4pt] (%s,0) -- (%s,%s);" % (f(i * k), f(i * k), f(4 * k)))
    for j in range(1, 4):
        L.append(r"\draw[otOrange!60,line width=.4pt] (0,%s) -- (%s,%s);" % (f(j * k), f(9 * k), f(j * k)))
    L.append(r"\draw[%s,line width=1.8pt] (0,0) rectangle (%s,%s);" % (VERT, f(9 * k), f(4 * k)))
    L += [_n(0, -.15, r"aire : $9 \times 4 = 36$ cm² (les carreaux)", "north west", _OR),
          _n(0, -.65, r"périmètre : $2 \times (9 + 4) = 26$ cm (le contour)", "north west", VERT)]
    TRX["3761_q3"] = (9 * 4, 2 * (9 + 4))
    return tikz(L)


def tr3761_q4_corrige():
    k = .2
    L = []
    for i, (nom, v_, c) in enumerate(((r"carré", 28, _VC), (r"rectangle", 26, _NC))):
        y = -i * .65
        L.append(_n(-.15, y + .22, nom, "east", "otNavy"))
        L += _blocs([v_], k, y=y, h=.44, cols={0: c})[0]
        L.append(_n(28 * k + .15, y + .22, r"$%d$ cm" % v_, "west", "otInk"))
    L.append(r"\draw[%s,line width=.7pt,dash pattern=on 2.5pt off 1.5pt] (%s,-.65) rectangle (%s,-.21);" % (_OR, f(26 * k), f(28 * k)))
    L.append(_n(0, -.85, r"$28 - 26 = 2$ : le carré a $2$ cm de plus", "north west", VERT))
    TRX["3761_q4"] = 28 - 26
    return tikz(L)


def tr3762_q1_corrige():
    L = _lignes(((r"pièce", r"$8{,}2 \div 2{,}6$", r"$3{,}15$"), (r"boîte", r"$23{,}6 \div 7{,}5$", r"$3{,}15$"),
                 (r"assiette", r"$75{,}4 \div 24$", r"$3{,}14$")))
    L.append(_n(0, -1.65, r"arrondis au centième : tous proches de $\pi \approx 3{,}14$", "north west", VERT))
    TRX["3762_q1"] = [round(8.2 / 2.6, 2), round(23.6 / 7.5, 2), round(75.4 / 24, 2)]
    return tikz(L)


def _deux_cercles(r1, r2, haut1, bas1, haut2, bas2, fleche="$\\times 2$"):
    x2 = r1 + .9 + r2 + .3
    L = [_cercle(r1 + .1, r2, r1), _cercle(x2, r2, r2)] + _diam(r1 + .1, r2, r1) + _diam(x2, r2, r2)
    L += [r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (%s,%s) -- (%s,%s);" % (f(2 * r1 + .25), f(r2), f(x2 - r2 - .15), f(r2)),
          _n((2 * r1 + .25 + x2 - r2 - .15) / 2, r2 + .08, fleche, "south", "otNavy")]
    L += [_n(0, -.12, haut1 + " ; " + bas1, "north west", "otNavy"), _n(0, -.62, haut2 + " ; " + bas2, "north west", VERT)]
    return L


def tr3762_q3_corrige():
    L = _deux_cercles(.6, 1.2, r"assiette : $24$ cm", r"tour : $75{,}4$ cm", r"plat : $48$ cm", r"tour : $2 \times 75{,}4 = 150{,}8$ cm")
    TRX["3762_q3"] = 2 * D_("75.4")
    return tikz(L)


def tr3765_q1_corrige():
    s = .4
    r1, r2 = 3 * s, 3.5 * s
    c1, c2 = (r1 + .1, r2), (2 * r1 + .9 + r2, r2)
    L = [_cercle(*c1, r1), _cercle(*c2, r2)] + _diam(*c1, r1, VERT) + _diam(*c2, r2)
    L += [r"\draw[otNavy,line width=.8pt] (%s,%s) -- (%s,%s);" % (f(c1[0]), f(c1[1]), f(c1[0] + r1 * _m.cos(1.0)), f(c1[1] + r1 * _m.sin(1.0))),
          _n(c1[0] + .2, c1[1] + .5, r"$3$ cm", "east", "otNavy"),
          _n(c2[0], c2[1] + .08, r"$7$ cm", "south", "otNavy")]
    L += [_n(c1[0], -.12, r"$\mathcal{C}_1$ : diamètre $6$ cm", "north", VERT),
          _n(c2[0], -.12, r"$\mathcal{C}_2$ : rayon $3{,}5$ cm", "north", VERT)]
    TRX["3765_q1"] = (2 * 3, Fr(7, 2))
    return tikz(L)


def tr3765_q4_corrige():
    r = 1.2
    L = [_cercle(0, 0, r), r"\draw[%s,line width=2.4pt] (%s,0) arc (0:180:%s);" % (_OR, f(r), f(r)),
         r"\draw[otNavy,line width=.8pt] (0,0) -- (%s,0);" % f(r), r"\fill[otNavy] (0,0) circle (1.5pt);",
         _n(r / 2, .06, r"$3$ cm", "south", "otNavy"),
         _n(1.6, .65, r"Mia : $3{,}14 \times 3 = 9{,}42$ cm", "west", _OR),
         _n(1.6, .15, r"seulement le demi-cercle", "west", _OR),
         _n(1.6, -.5, r"cercle entier : $3{,}14 \times 6 = 18{,}84$ cm", "west", VERT)]
    TRX["3765_q4"] = (P314 * 3, P314 * 6)
    return tikz(L)


def tr3765_q5_corrige():
    L = _deux_cercles(.6, 1.2, r"rayon $3$ cm", r"$P \approx 18{,}84$ cm", r"rayon $6$ cm", r"$P \approx 2 \times 18{,}84 = 37{,}68$ cm")
    TRX["3765_q5"] = (2 * P314 * 6, P314 * 12)
    return tikz(L)


def tr3763_q2_corrige():
    k = .25
    L = [_n(0, .62, r"demi-périmètre : $46 \div 2 = 23$ m", "south west", "otNavy")]
    L += _blocs([14, 9], k, cols={0: _NC, 1: _VC}, textes={0: r"longueur $14$", 1: r"$9$"})[0]
    L.append(_n(0, -.12, r"largeur : $23 - 14 = 9$ m", "north west", VERT))
    TRX["3763_q2"] = Fr(46, 2) - 14
    return tikz(L)


def tr3763_q3_corrige():
    k = .12
    L = [_n(0, .62, r"$1$ m $= 100$ cm ; demi-périmètre : $100 \div 2 = 50$ cm", "south west", "otNavy")]
    L += _blocs([18, 32], k, cols={0: _NC, 1: _VC}, textes={0: r"$18$", 1: r"longueur $32$"})[0]
    L.append(_n(0, -.12, r"longueur : $50 - 18 = 32$ cm", "north west", VERT))
    TRX["3763_q3"] = Fr(100, 2) - 18
    return tikz(L)


def tr3764_q4_corrige():
    k = .45
    W, H, r = 8 * k, 5 * k, 2 * k
    x1, x2 = W / 2 - r, W / 2 + r
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=1pt] (0,0) -- (%s,0) -- (%s,%s) -- (%s,%s) arc (0:-180:%s) -- (0,%s) -- cycle;"
         % (f(W), f(W), f(H), f(x2), f(H), f(r), f(H)),
         r"\fill[white] (%s,%s) arc (0:-180:%s) -- cycle;" % (f(x2), f(H), f(r)),
         r"\draw[%s,line width=2.2pt] (%s,%s) arc (0:-180:%s);" % (_OR, f(x2), f(H), f(r)),
         r"\draw[otMuted,line width=.7pt,dash pattern=on 2.5pt off 1.5pt] (%s,%s) -- (%s,%s);" % (f(x1), f(H), f(x2), f(H)),
         _n(W / 2, H + .08, r"$4$ cm", "south", "otMuted"),
         _n(W / 2, .55, r"arc $\approx 6{,}28$ cm", "center", _OR),
         _n(W + .4, H - .2, r"rectangle : $26$ cm", "west", "otNavy"),
         _n(W + .4, H - .8, r"figure 3 : $28{,}28$ cm", "west", "otNavy"),
         _n(W + .4, H - 1.4, r"$6{,}28 - 4 = 2{,}28$ cm de plus", "west", VERT)]
    TRX["3764_q4"] = (P314 * 4 / 2 - 4, 8 + 5 + 5 + (8 - 4) + P314 * 4 / 2 - 2 * (8 + 5))
    return tikz(L)


def tr3766_q3_corrige():
    k = .05
    L = _blocs([25] * 5, k, y=.7, cols={i: _NC for i in range(5)}, textes={i: r"$25$" for i in range(5)})[0]
    L.append(_n(-.15, .95, "rouleaux", "east", "otNavy"))
    L += _blocs([D_("107.4")], k, cols={0: _VC}, textes={0: r"à poser : $107{,}4$ m"})[0]
    L.append(r"\draw[%s,line width=.7pt,dash pattern=on 2.5pt off 1.5pt] (%s,0) rectangle (%s,.5);" % (_OR, f(107.4 * k), f(125 * k)))
    L.append(_n(-.15, .25, "grillage", "east", "otNavy"))
    L.append(_n(116.2 * k, -.1, r"reste $17{,}6$ m", "north", _OR))
    L.append(_n(0, -.65, r"$4$ rouleaux ($100$ m) ne suffisent pas : il en faut $5$", "north west", VERT))
    TRX["3766_q3"] = (4 * 25, 30 + 30 + 20 + P314 * 10 - 4, 5 * 25 - (80 + P314 * 10 - 4))
    return tikz(L)


def tr3767_q1_corrige():
    W, H = 3.2, 1.5
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=1pt] (0,0) rectangle (%s,%s);" % (f(W), f(H)),
         r"\draw[%s,line width=2.4pt] (0,0) -- (%s,0) -- (%s,%s);" % (_OR, f(W), f(W), f(H)),
         _n(W / 2, -.12, "longueur", "north", _OR), _n(W + .14, H / 2, "largeur", "west", _OR),
         _n(0, -.65, r"un demi-tour : longueur $+$ largeur $= 20 \div 2 = 10$ cm", "north west", VERT)]
    TRX["3767_q1"] = Fr(20, 2)
    return tikz(L)


def tr5572_q3_corrige():
    r = 1.5
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=1.2pt] (%s,0) arc (0:180:%s) -- cycle;" % (f(r), f(r)),
         r"\draw[%s,line width=2.4pt] (%s,0) -- (%s,0);" % (_OR, f(-r), f(r)),
         _n(0, r + .1, r"arc $\approx 15{,}7$ cm", "south", "otNavy"),
         _n(0, -.12, r"diamètre $[AB]$ : $10$ cm, oublié par Tom", "north", _OR),
         _n(0, -.65, r"$P \approx 15{,}7 + 10 = 25{,}7$ cm", "north", VERT)]
    TRX["5572_q3"] = (P314 * 10 / 2, P314 * 10 / 2 + 10)
    return tikz(L)


def tr5573_q4_corrige():
    k = .03
    L = _droite(1400, 1600, k, 50, {1400: r"$1\,400$", 1500: r"$1\,500$", 1600: r"$1\,600$"})
    xs = (1538.6 - 1400) * k
    L += [r"\fill[otNavy] (%s,0) circle (2.4pt);" % f(100 * k), r"\fill[%s] (%s,0) circle (2.6pt);" % (VERT, f(xs)),
          _n(100 * k, .2, "collège", "south east", "otNavy"), _n(xs, .2, r"$700$ tours", "south west", VERT),
          _n(0, -.7, r"$700 \times 219{,}8$ cm $= 1\,538{,}6$ m : Sarah est arrivée", "north west", VERT)]
    TRX["5573_q4"] = 700 * P314 * 70 / 100
    return tikz(L)


def tr5573_q5_corrige():
    R1, R2 = .7, .35
    L = [r"\draw[otMuted,line width=.8pt] (-.3,0) -- (4.2,0);", _cercle(.8, R1, R1), _cercle(3.2, R2, R2),
         r"\fill[otNavy] (.8,%s) circle (1.5pt) (3.2,%s) circle (1.5pt);" % (f(R1), f(R2)),
         _n(.8, -.12, r"$70$ cm : $219{,}8$ cm par tour", "north", "otNavy"),
         _n(3.2, -.62, r"$35$ cm : $109{,}9$ cm par tour", "north", "otNavy"),
         _n(0, -1.2, r"$219{,}8 \div 109{,}9 = 2$ : $100 \times 2 = 200$ tours", "north west", VERT)]
    TRX["5573_q5"] = (P314 * 70 / (P314 * 35), 100 * 2)
    return tikz(L)


def tr3760_q3_corrige():
    k = 1.2
    L = [r"\fill[otGreen!25] (%s,-.14) rectangle (%s,.14);" % (f(2 * k), f(4.3 * k))]
    L += _droite(398, 403, k, 1, {398: r"$398$", 399: r"$399$", 400: r"$400$", 401: r"$401$", 402: r"$402$", 403: r"$403$"})
    xa, xb = (399.22 - 398) * k, (401.104 - 398) * k
    L += [r"\fill[%s] (%s,0) circle (2.6pt);" % (_OR, f(xa)), r"\fill[%s] (%s,0) circle (2.6pt);" % (VERT, f(xb)),
          _n(xa, .22, r"A : $399{,}22$ m", "south", _OR), _n(xb, .22, r"B : $401{,}1$ m", "south", VERT),
          _n(3.15 * k, -.65, r"en vert : de $400$ m à $402{,}3$ m, piste homologuée", "north", VERT)]
    TRX["3760_q3"] = (170 + P314 * 73, 170 + P314 * D_("73.6"))
    return tikz(L)


for _nom, _fn in (("tr3761_q3_corrige", tr3761_q3_corrige), ("tr3761_q4_corrige", tr3761_q4_corrige),
                  ("tr3762_q1_corrige", tr3762_q1_corrige), ("tr3762_q3_corrige", tr3762_q3_corrige),
                  ("tr3765_q1_corrige", tr3765_q1_corrige), ("tr3765_q4_corrige", tr3765_q4_corrige),
                  ("tr3765_q5_corrige", tr3765_q5_corrige), ("tr3763_q2_corrige", tr3763_q2_corrige),
                  ("tr3763_q3_corrige", tr3763_q3_corrige), ("tr3764_q4_corrige", tr3764_q4_corrige),
                  ("tr3766_q3_corrige", tr3766_q3_corrige), ("tr3767_q1_corrige", tr3767_q1_corrige),
                  ("tr5572_q3_corrige", tr5572_q3_corrige), ("tr5573_q4_corrige", tr5573_q4_corrige),
                  ("tr5573_q5_corrige", tr5573_q5_corrige), ("tr3760_q3_corrige", tr3760_q3_corrige)):
    FIGURES[_nom] = _fn()
