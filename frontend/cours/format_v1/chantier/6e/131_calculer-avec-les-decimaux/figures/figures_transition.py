# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py : mêmes outils (glisse, barre,
accolade_haut, accolade_bas). Les nombres dessinés sont recalculés en fractions exactes dans TRX et recontrôlés
par verif_transition_131.py. Noms : tr<id>_enonce, tr<id>_q<k>, cours_…"""
from fractions import Fraction as _F

TRX = {}


def _q(s):
    return _F(str(s).replace(",", "."))


def _tk(L):
    return "\n".join([r"\begin{tikzpicture}"] + L + [r"\end{tikzpicture}"])


def _n(x, y, t, anc="center", col="otInk", extra=""):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt%s] at (%s,%s) {%s};" % (anc, col, extra, f(x), f(y), t)


def _chaine(valeurs, ops, cols, w=1.35, gap=1.15):
    L = []
    for i, (v, c) in enumerate(zip(valeurs, cols)):
        x = i * (w + gap)
        L.append(r"\filldraw[fill=%s,draw=otNavy,line width=.8pt,rounded corners=2pt] (%s,0) rectangle (%s,.6);" % (c, f(x), f(x + w)))
        L.append(_n(x + w / 2, .3, v))
    for i, op in enumerate(ops):
        xa, xb = i * (w + gap) + w + .08, (i + 1) * (w + gap) - .08
        L.append(r"\draw[%s,line width=.9pt,-{Stealth[length=2.2mm]}] (%s,.3) -- (%s,.3);" % (VERT, f(xa), f(xb)))
        L.append(_n((xa + xb) / 2, .4, op, "south", VERT))
    return L


def _objet(x, nom, texte, forme):
    L = []
    if forme == "bouteille":
        L += [r"\filldraw[fill=otOrange!25,draw=otNavy,line width=.8pt,rounded corners=3pt] (%s,0) rectangle (%s,1.2);" % (f(x + .3), f(x + 1.0)),
              r"\filldraw[fill=otOrange!25,draw=otNavy,line width=.8pt] (%s,1.2) rectangle (%s,1.48);" % (f(x + .53), f(x + .77))]
    elif forme == "paquet":
        L.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt] (%s,0) -- (%s,0) -- (%s,1.2) -- (%s,1.2) -- cycle;" % (f(x + .15), f(x + 1.15), f(x + 1.05), f(x + .25)))
    elif forme == "ruban":
        L.append(r"\draw[otRed!70,line width=2.2pt] (%s,.3) .. controls (%s,1.1) and (%s,-.2) .. (%s,.7);" % (f(x), f(x + .5), f(x + .8), f(x + 1.3)))
    else:
        L.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt,rounded corners=3pt] (%s,0) rectangle (%s,1.0);" % (f(x - .1), f(x + 1.4)))
        L.append(_n(x + .65, .5, nom, "center", "otNavy"))
    L.append(_n(x + .65, -.12, texte, "north", "otInk", ",align=center"))
    return L


# ============================================================== COURS
def cours_complements():
    code, xf = barre([(65 * .06, r"$0{,}65$ : $65$ centièmes", "otSky", "otInk"), (35 * .06, r"$0{,}35$", "otGreen!25", VERT)])
    L = [code, accolade_haut(0, xf, .95, r"$100$ centièmes $= 1$")]
    TRX["cours_complements"] = _q("0,65") + _q("0,35")
    return _tk(L)


def cours_virgules():
    L = [_n(0, 1.2, r"$4{,}25$", "west", "otInk", r",font=\large"), _n(1.45, 1.2, r"$2$ chiffres après la virgule", "west", "otNavy"),
         _n(0, .6, r"$3{,}6$", "west", "otInk", r",font=\large"), _n(1.45, .6, r"$1$ chiffre après la virgule", "west", "otNavy"),
         r"\draw[otNavy,line width=.6pt] (0,.25) -- (5.6,.25);",
         _n(0, -.15, r"$15{,}300$", "west", VERT, r",font=\large"), _n(1.45, -.15, r"$2 + 1 = 3$ chiffres : $15{,}3$", "west", VERT),
         _n(0, -.8, r"car $425 \times 36 = 15\,300$", "west", "otMuted")]
    TRX["cours_virgules"] = (_q("4,25") * _q("3,6"), 425 * 36)
    return _tk(L)


FIGURES["cours_complements"] = cours_complements()
FIGURES["cours_virgules"] = cours_virgules()


# ============================================================== ÉNONCÉS (sans la réponse)
def tr3230_enonce():
    L = [_n(.4, 1.2, r"l'addition de Lina", "south west", "otMuted"),
         _n(2.2, .8, r"$8{,}4$", "east", "otInk", r",font=\large"),
         _n(.5, .3, r"$+$", "center", "otInk", r",font=\large"), _n(2.2, .3, r"$2{,}35$", "east", "otInk", r",font=\large"),
         r"\draw[otNavy,line width=.7pt] (.3,0) -- (2.3,0);",
         _n(2.2, -.35, r"$3{,}19$", "east", ORANGE, r",font=\large"),
         _n(2.9, .3, r"derniers chiffres alignés à droite", "west", "otMuted")]
    TRX["3230_enonce"] = 84 + 235
    return _tk(L)


def tr3238_enonce():
    L = _objet(0, "", r"ruban\\$85$ cm", "ruban") + _objet(2.2, "", r"bouteille\\$75$ cL", "bouteille") + \
        _objet(4.4, "", r"paquet\\$350$ g", "paquet")
    TRX["3238_enonce"] = (85, 75, 350)
    return _tk(L)


def tr3239_enonce():
    k = .5
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt] (0,0) rectangle (%s,%s);" % (f(4.7 * k), f(3.2 * k)),
         _n(4.7 * k / 2, -.1, r"$4{,}7$", "north", "otNavy"), _n(4.7 * k + .1, 3.2 * k / 2, r"$3{,}2$", "west", "otNavy"),
         _n(4.7 * k / 2, 3.2 * k / 2, r"aire ?", "center", "otMuted"),
         _n(3.4, 1.2, r"on sait que", "west", "otMuted"), _n(3.4, .7, r"$47 \times 32 = 1\,504$", "west", "otInk")]
    TRX["3239_enonce"] = 47 * 32
    return _tk(L)


def tr3241_enonce():
    c = 1.6
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt] (0,0) rectangle (%s,%s);" % (f(c), f(c))]
    for (x1, y1, x2, y2) in ((.75, -.06, .75, .06), (.85, -.06, .85, .06)):
        pass
    L += [_n(c / 2, -.1, r"côté ?", "north", "otMuted"), _n(c + .3, c / 2, r"périmètre : $9{,}8$ cm", "west", "otNavy")]
    TRX["3241_enonce"] = _q("9,8")
    return _tk(L)


def tr3250_enonce():
    L = []
    for i, (art, info) in enumerate((("tomates", r"$1{,}5$ kg\\à $3{,}40$ €/kg"), ("pommes", r"$2{,}25$ kg\\à $2{,}80$ €/kg"),
                                      ("fromage", r"$0{,}35$ kg\\à $18{,}60$ €/kg"), ("baguettes", r"$3$\\à $1{,}15$ €"))):
        L += _objet(i * 1.95, art, info, "carte")
    TRX["3250_enonce"] = 4
    return _tk(L)


def tr3244_enonce():
    L = []
    for i, (art, info) in enumerate((("farine", r"$4 \times 0{,}95$ €"), ("lait", r"$6 \times 1{,}08$ €"),
                                      ("œufs", r"$3 \times 2{,}15$ €"), ("sucre", r"$0{,}75$ kg\\à $1{,}60$ €/kg"),
                                      ("pâte", r"$7{,}90$ €"))):
        L += _objet(i * 1.62, art, info, "carte")
    TRX["3244_enonce"] = 5
    return _tk(L)


FIGURES["tr3230_enonce"] = tr3230_enonce()
FIGURES["tr3238_enonce"] = tr3238_enonce()
FIGURES["tr3239_enonce"] = tr3239_enonce()
FIGURES["tr3241_enonce"] = tr3241_enonce()
FIGURES["tr3250_enonce"] = tr3250_enonce()
FIGURES["tr3244_enonce"] = tr3244_enonce()

# ============================================================== 3231 : la règle d'Hugo
FIGURES["tr3231_q6"] = glisse(
    [1, 0, -1],
    [(r"$1{,}5$", "1,5", NAVY), (r"$1{,}5 \times 10$", "15", VERT)],
    fleches=(0, 1, 1, VERT),
    dessous=(r"chaque chiffre avance d'un rang : $15$,\\et non $1{,}50$ (qui vaut $1{,}5$)", VERT))
TRX["3231_q6"] = (_q("1,5") * 10, 12 * 10)


# ============================================================== 3232 : en millimètres
def tr3232_q5():
    k = .16
    L = [r"\filldraw[fill=otGreen!20,draw=otNavy,line width=.8pt] (0,0) rectangle (%s,%s);" % (f(24 * k), f(13 * k)),
         _n(24 * k / 2, -.1, r"$24$ mm", "north", "otNavy"), _n(24 * k + .1, 13 * k / 2, r"$13$ mm", "west", "otNavy"),
         _n(24 * k / 2, 13 * k / 2, r"$24 \times 13 = 312$ mm²", "center", VERT),
         _n(24 * k / 2, -.65, r"$312$ mm² $= 3{,}12$ cm²", "north", VERT)]
    TRX["3232_q5"] = (24 * 13, _F(312, 100))
    return _tk(L)


FIGURES["tr3232_q5"] = tr3232_q5()

# ============================================================== 3238
FIGURES["tr3238_q3"] = glisse(
    [1, 0, -1, -2],
    [(r"$7{,}2$", "7,2", NAVY), (r"$7{,}2 \times 0{,}1$", "0,72", VERT)],
    fleches=(0, 1, -1, VERT),
    dessous=(r"$\times 0{,}1$, c'est $\div 10$ : les chiffres reculent\\d'un rang ; $0{,}72$ et non $72$", VERT))
TRX["3238_q3"] = _q("7,2") * _q("0,1")


def tr3238_q5():
    L = []
    for i, (a, op, b) in enumerate(((r"$85$ cm", r"$\times 0{,}01$", r"$0{,}85$ m"), (r"$75$ cL", r"$\times 0{,}01$", r"$0{,}75$ L"),
                                    (r"$350$ g", r"$\times 0{,}001$", r"$0{,}35$ kg"))):
        y = -i * .7
        L += [_n(1.2, y, a, "east", "otNavy"),
              r"\draw[%s,line width=.8pt,-{Stealth[length=2mm]}] (1.35,%s) -- (2.75,%s);" % (VERT, f(y), f(y)),
              _n(2.05, y + .05, op, "south", VERT), _n(2.9, y, b, "west", VERT)]
    TRX["3238_q5"] = (85 * _q("0,01"), 75 * _q("0,01"), 350 * _q("0,001"))
    return _tk(L)


FIGURES["tr3238_q5"] = tr3238_q5()


# ============================================================== 3239
def tr3239_q1():
    L = [_n(0, .6, r"$47 \times 32 = 1\,504$ (aucun chiffre après la virgule)", "west", "otMuted")]
    for i, (prod, n, res) in enumerate(((r"$4{,}7 \times 32$", 1, r"$150{,}4$"), (r"$4{,}7 \times 3{,}2$", 2, r"$15{,}04$"),
                                        (r"$0{,}47 \times 3{,}2$", 3, r"$1{,}504$"), (r"$0{,}47 \times 0{,}32$", 4, r"$0{,}1504$"))):
        y = -i * .55
        L += [_n(0, y, prod, "west", "otInk"), _n(2.3, y, r"$%d$ chiffre%s" % (n, "s" if n > 1 else ""), "west", "otNavy"),
              _n(3.9, y, res, "west", VERT)]
    TRX["3239_q1"] = (_q("4,7") * 32, _q("4,7") * _q("3,2"), _q("0,47") * _q("3,2"), _q("0,47") * _q("0,32"))
    return _tk(L)


def tr3239_q4():
    k = .6
    code1, _ = barre([(8 * k, r"$8$", "otSky", "otInk")], y=.9, h=.55)
    code2, _ = barre([(4 * k, r"$8 \times 0{,}5 = 4$", "otGreen!25", VERT)], y=0, h=.55)
    L = [code1, code2, _n(8 * k + .15, .27, r"plus petit que $8$", "west", VERT)]
    TRX["3239_q4"] = 8 * _q("0,5")
    return _tk(L)


FIGURES["tr3239_q1"] = tr3239_q1()
FIGURES["tr3239_q4"] = tr3239_q4()


# ============================================================== 3240
def tr3240_q2():
    L = _chaine([r"$6{,}4$", r"$64$", r"$32$"], [r"$\times 10$", r"$\div 2$"], ["otSky", "otSky", "otGreen!30"])
    L.append(_n(3.1, -.15, r"$\times 5$, c'est $\times 10$ puis la moitié", "north", VERT))
    TRX["3240_q2"] = (_q("6,4") * 5, _q("6,4") * 10 / 2)
    return _tk(L)


def tr3240_q4():
    k = .12
    L = []
    c1, x1 = barre([(32 * k, r"$3{,}2 \times 10 = 32$", "otSky", "otInk"), (3.2 * k, "", "otGreen!40", VERT)], y=.9, h=.5)
    L += [c1, _n(x1 + .15, 1.15, r"$+ 3{,}2 = 35{,}2$", "west", VERT)]
    c2, x2 = barre([(40.5 * k, r"$4{,}5 \times 10 = 45$", "otSky", "otInk"), (4.5 * k, "", "otOrange!35", ORANGE)], y=0, h=.5)
    L += [c2, _n(x2 + .15, .25, r"$- 4{,}5 = 40{,}5$", "west", ORANGE)]
    TRX["3240_q4"] = (_q("3,2") * 11, _q("4,5") * 9)
    return _tk(L)


FIGURES["tr3240_q2"] = tr3240_q2()
FIGURES["tr3240_q4"] = tr3240_q4()


# ============================================================== 3241
def tr3241_q4():
    c = 1.6
    L = [r"\filldraw[fill=otGreen!20,draw=otNavy,line width=.8pt] (0,0) rectangle (%s,%s);" % (f(c), f(c)),
         _n(c / 2, -.1, r"$2{,}45$ cm", "north", VERT), _n(c + .1, c / 2, r"$2{,}45$ cm", "west", VERT),
         _n(c + 1.6, c / 2 + .1, r"$9{,}8 \div 4 = 2{,}45$", "west", VERT),
         _n(c + 1.6, c / 2 - .45, r"$4 \times 2{,}45 = 9{,}8$", "west", "otMuted")]
    TRX["3241_q4"] = _q("9,8") / 4
    return _tk(L)


FIGURES["tr3241_q4"] = tr3241_q4()


# ============================================================== 3250 : l'étiquette du fromage
def tr3250_q4():
    k = .085
    L = [r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (-.2,0) -- (%s,0);" % f(70 * k + .4)]
    for v in range(0, 71, 10):
        L.append(r"\draw[otMuted,line width=.5pt] (%s,-.08) -- (%s,.08);" % (f(v * k), f(v * k)))
        L.append(_n(v * k, -.12, r"$%d$" % v, "north", "otMuted"))
    for v, t, col, anc in ((6.51, r"$6{,}51$ €", VERT, "south east"), (9.3, r"moitié de $18{,}60$", "otNavy", "south west"),
                           (65.1, r"$65{,}10$ € ?", ORANGE, "south")):
        L.append(r"\fill[%s] (%s,0) circle (2.4pt);" % (col, f(v * k)))
        L.append(_n(v * k, .15, t, anc, col))
    L.append(_n(35 * k, -.7, r"$0{,}35$ kg, moins d'un demi-kilo : moins de $9{,}30$ €", "north", VERT))
    TRX["3250_q4"] = (_q("0,35") * _q("18,6"), _q("18,6") / 2)
    return _tk(L)


FIGURES["tr3250_q4"] = tr3250_q4()


# ============================================================== 3249
def tr3249_q2():
    k = .4
    W, H = 8.5 * k, 6.4 * k
    p = 1.2 * k
    L = [r"\fill[otGreen!12] (0,0) rectangle (%s,%s);" % (f(W), f(H)),
         r"\draw[%s,line width=1.6pt] (%s,0) -- (%s,0) -- (%s,%s) -- (0,%s) -- (0,0) -- (%s,0);"
         % (VERT, f(W / 2 + p / 2), f(W), f(W), f(H), f(H), f(W / 2 - p / 2)),
         r"\draw[otOrange!85!black,line width=1.2pt,dash pattern=on 3pt off 2pt] (%s,0) -- (%s,0);" % (f(W / 2 - p / 2), f(W / 2 + p / 2)),
         _n(W / 2, -.1, r"portail $1{,}2$ m", "north", ORANGE),
         _n(W / 2, H + .1, r"$8{,}5$ m", "south", "otNavy"), _n(W + .1, H / 2, r"$6{,}4$ m", "west", "otNavy"),
         _n(W / 2, -.65, r"$29{,}8 - 1{,}2 = 28{,}6$ m de grillage (en vert)", "north", VERT)]
    TRX["3249_q2"] = (2 * (_q("8,5") + _q("6,4")) - _q("1,2"))
    return _tk(L)


def tr3249_q5():
    L = _chaine([r"$14{,}4$ m²", r"$36$ kg", r"$30{,}60$ €"], [r"$\times 2{,}5$", r"$\times 0{,}85$"],
                ["otSky", "otSky", "otGreen!30"], w=1.5)
    TRX["3249_q5"] = (_q("14,4") * _q("2,5"), 36 * _q("0,85"))
    return _tk(L)


FIGURES["tr3249_q2"] = tr3249_q2()
FIGURES["tr3249_q5"] = tr3249_q5()


# ============================================================== 3244
def tr3244_q4():
    k = .055
    code, xf = barre([(25.83 * k, "", "otOrange!18", "otInk"), (70.17 * k, r"bénéfice : $70{,}17$ €", "otGreen!25", VERT)])
    L = [code, accolade_haut(0, xf, .95, r"recette : $120 \times 0{,}80 = 96$ €"),
         accolade_bas(0, 25.83 * k, -.12, r"dépenses : $25{,}83$ €", ORANGE)]
    TRX["3244_q4"] = (120 * _q("0,8"), 120 * _q("0,8") - _q("25,83"))
    return _tk(L)


def tr3244_q5():
    k = .07
    seg = [(23.39 * k, r"$23{,}39$ €", "otGreen!25", VERT)] * 3
    code, xf = barre(seg)
    L = [code, accolade_haut(0, xf, .95, r"bénéfice : $70{,}17$ €"),
         _n(xf / 2, -.15, r"$70{,}17 \div 3 = 23{,}39$ ; contrôle : $23{,}39 \times 3 = 70{,}17$", "north", VERT)]
    TRX["3244_q5"] = _q("70,17") / 3
    return _tk(L)


def tr3244_q6():
    k = .8
    code, xf = barre([(5.4 * k, r"$120$ crêpes : $5{,}4$ L", "otSky", "otInk"), (.6 * k, "", "otGreen!35", VERT)])
    L = [code, accolade_haut(0, xf, .95, r"$6$ bouteilles : $6$ L"),
         _n(xf + .15, .4, r"reste $0{,}6$ L", "west", VERT)]
    TRX["3244_q6"] = (120 * _q("0,045"), 6 - 120 * _q("0,045"))
    return _tk(L)


FIGURES["tr3244_q4"] = tr3244_q4()
FIGURES["tr3244_q5"] = tr3244_q5()
FIGURES["tr3244_q6"] = tr3244_q6()
