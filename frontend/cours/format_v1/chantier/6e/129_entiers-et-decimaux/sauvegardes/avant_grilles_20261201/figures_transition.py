# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py : mêmes outils (tableaux de
numération, bandes et carrés partagés en 10 et en 100, droites graduées). Les nombres dessinés sont relus dans
TRX et recontrôlés par verif_transition_129.py. Noms : tr<id>_enonce, tr<id>_q<k>, cours_…"""
from fractions import Fraction as _Fr

TRX = {}
_CL = ["otRed!80!black", "otOrange!90!black", "otGreenDark", "otNavy"]


def _tk(L):
    return "\n".join([r"\begin{tikzpicture}"] + L + [r"\end{tikzpicture}"])


def _n(x, y, t, anc="center", col="otInk", extra=""):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt%s] at (%s,%s) {%s};" % (anc, col, extra, f(x), f(y), t)


def _chiffres(seq, x0=0.0, y=0.0, dx=.42, couleurs=None, fonds=None, taille=r"\Large"):
    """Écrit une suite de caractères (chiffres et virgule) ; renvoie (code, abscisses)."""
    L, xs, x = [], [], x0
    for k, ch in enumerate(seq):
        w = dx * (.45 if ch == "," else 1)
        xc = x + w / 2
        xs.append(xc)
        if fonds and k in fonds:
            L.append(r"\fill[%s,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (fonds[k], f(xc - .19), f(y - .3), f(xc + .19), f(y + .32)))
        col = (couleurs or {}).get(k, "otInk")
        t = "," if ch == "," else "$%s$" % ch
        # ancre « base » : la virgule reste sur la ligne d'écriture (centrée, elle monterait à mi-hauteur)
        L.append(r"\node[text=%s,inner sep=1pt,font=%s,anchor=base] at (%s,%s) {%s};" % (col, taille, f(xc), f(y - .16), t))
        x += w
    return L, xs


def _accolade(xa, xb, y, texte, col, dessous=False):
    if dessous:
        return [r"\draw[accol,%s] (%s,%s) -- (%s,%s);" % (col, f(xb), f(y), f(xa), f(y)),
                _n((xa + xb) / 2, y - .2, texte, "north", col)]
    return [r"\draw[accol,%s] (%s,%s) -- (%s,%s);" % (col, f(xa), f(y), f(xb), f(y)),
            _n((xa + xb) / 2, y + .2, texte, "south", col)]


def _classes_mots(chiffres, mots):
    """Grand nombre coloré par classes, puis une ligne par classe : « 052 : cinquante-deux millions »."""
    n = len(chiffres)
    groupes = []
    k = n % 3 or 3
    groupes.append(chiffres[:k])
    while k < n:
        groupes.append(chiffres[k:k + 3])
        k += 3
    cols = _CL[-len(groupes):]
    L, x = [], 0.0
    for g, c in zip(groupes, cols):
        L.append(_n(x, 0, r"$%s$" % g, "west", c, r",font=\Large"))
        x += .42 * len(g) + .3
    for i, (g, m, c) in enumerate(zip(groupes, mots, cols)):
        L.append(_n(0, -.7 - .5 * i, r"$%s$ : %s" % (g, m), "west", c))
    return _tk(L), groupes


def _petit_tableau(rangs, lignes, w=.72, h=.55, gauche=None):
    """Tableau compact : en-têtes « rangs », lignes = (liste de chiffres, couleur, étiquette à droite)."""
    L = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(len(rangs) * w), f(h))]
    for j, r in enumerate(rangs):
        L.append(r"\node[entete] at (%s,%s) {%s};" % (f((j + .5) * w), f(h / 2), r))
    for i, (ch, col, droite) in enumerate(lignes):
        y = -(i + 1) * h
        for j, c in enumerate(ch):
            L.append(r"\draw[otNavy!45,line width=.5pt] (%s,%s) rectangle (%s,%s);" % (f(j * w), f(y), f((j + 1) * w), f(y + h)))
            if c:
                L.append(_n((j + .5) * w, y + h / 2, r"$%s$" % c, "center", col, r",font=\large"))
        if droite:
            L.append(_n(len(rangs) * w + .15, y + h / 2, droite, "west", col))
        if gauche:
            L.append(_n(-.15, y + h / 2, gauche[i], "east", col))
    return L


# ============================================================== COURS
FIGURES["cours_lettres"], _g = _classes_mots("4207350018", ["quatre milliards", "deux-cent-sept millions",
                                                            "trois-cent-cinquante-mille", "dix-huit"])
TRX["cours_lettres"] = _g


def cours_dixiemes():
    L = [bande(0, .9, 1, L=2.6, h=.5, coul="otGreen!50")]
    L.append(_n(1.3, .78, r"$1$ dixième $= \dfrac{1}{10}$", "north", VERT))
    L.append(carre(3.3, 0, colonnes=0, cases=1, c=.16, coul="otGreen!60"))
    L.append(_n(3.3 + .8, -.12, r"$1$ centième $= \dfrac{1}{100}$", "north", VERT))
    TRX["cours_dixiemes"] = (_Fr(1, 10), _Fr(1, 100))
    return _tk(L)


def cours_058():
    L = [carre(0, 0, colonnes=5, cases=8, c=.2, coul="otGreen!45")]
    L.append(_n(2.3, 1.3, r"$5$ colonnes et $8$ carrés", "west", VERT))
    L.append(_n(2.3, .7, r"$0{,}58 = \dfrac{58}{100}$", "west", VERT))
    TRX["cours_058"] = 5 * 10 + 8
    return _tk(L)


def cours_zeros():
    code, X = droite(3, 4, 6.0, pas=.1, labels=(3, 3.5, 4))
    L = [code, point(X(3.5), 0, VERT), _n(X(3.5), .2, r"$3{,}5 = 3{,}50 = 3{,}500$", "south", VERT),
         point(X(3.05), 0, ORANGE), _n(X(3.05), -.55, r"$3{,}05$ : pas le même nombre", "north west", ORANGE)]
    TRX["cours_zeros"] = (_Fr(35, 10) == _Fr(350, 100) == _Fr(3500, 1000), _Fr(305, 100))
    return _tk(L)


def cours_pourcent():
    L = [carre(0, 0, colonnes=0, cases=7, c=.2, coul="otGreen!60")]
    L.append(_n(2.3, 1.0, r"$7\,\% = \dfrac{7}{100} = 0{,}07$", "west", VERT))
    TRX["cours_pourcent"] = _Fr(7, 100)
    return _tk(L)


FIGURES["cours_dixiemes"] = cours_dixiemes()
FIGURES["cours_058"] = cours_058()
FIGURES["cours_zeros"] = cours_zeros()
FIGURES["cours_pourcent"] = cours_pourcent()

# ============================================================== ÉNONCÉS
FIGURES["tr3169_enonce"] = fig_tableau_decimal(None)
FIGURES["tr3171_enonce"] = fig_tableau_entiers("7485213906", NAVY)


def tr3172_enonce():
    c = .15
    L = []
    for k in range(3):
        L.append(carre(k * (10 * c + .25), 0, colonnes=10, c=c, coul="otNavy!35"))
    L.append(carre(3 * (10 * c + .25), 0, colonnes=4, c=c, coul="otNavy!35"))
    L.append(_n(3.4, -.12, r"un grand carré $=$ une unité", "north", "otMuted"))
    TRX["3172_enonce"] = _Fr(3 * 100 + 40, 100)
    return _tk(L)


def tr3173_enonce():
    L = []
    # bouteille
    L.append(r"\filldraw[fill=otOrange!30,draw=otNavy,line width=.8pt,rounded corners=3pt] (.25,0) rectangle (1.05,1.3);")
    L.append(r"\filldraw[fill=otOrange!30,draw=otNavy,line width=.8pt] (.5,1.3) rectangle (.8,1.6);")
    L.append(_n(.65, -.12, r"jus\\$1$ L $250$ mL", "north", "otInk", ",align=center"))
    # paquet
    L.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt] (2.35,0) -- (3.45,0) -- (3.3,1.3) -- (2.5,1.3) -- cycle;")
    L.append(_n(2.9, -.12, r"farine\\$2$ kg $75$ g", "north", "otInk", ",align=center"))
    # ruban
    L.append(r"\draw[otRed!70,line width=2.2pt] (4.4,.4) .. controls (4.8,1.1) and (5.2,-.2) .. (5.6,.6) .. controls (5.8,1.0) and (6.0,.9) .. (6.1,.7);")
    L.append(_n(5.25, -.12, r"ruban\\$3$ m $8$ cm", "north", "otInk", ",align=center"))
    TRX["3173_enonce"] = (1250, 2075, 308)
    return _tk(L)


def tr3174_enonce():
    k = 6.0 / 4500
    L = [r"\draw[otMuted,line width=.6pt] (0,0) -- (6.3,0);"]
    L.append(r"\fill[otOrange!70] (0,0) circle (.09);")
    L.append(_n(0, -.15, "Soleil", "north", "otMuted"))
    xt, xn = 150 * k, 4500 * k
    L.append(r"\fill[otNavy] (%s,0) circle (.05);" % f(xt))
    L.append(r"\draw[otNavy!60,line width=.4pt] (%s,.08) -- (.6,.55);" % f(xt))
    L.append(_n(.6, .55, r"Terre : cent-cinquante millions de km", "south west", "otNavy"))
    L.append(r"\fill[otNavy] (%s,0) circle (.08);" % f(xn))
    L.append(_n(xn, -.15, r"Neptune : $4{,}5$ milliards de km", "north east", "otNavy"))
    L.append(_n(3.0, -.75, r"distances à l'échelle", "north", "otMuted"))
    TRX["3174_enonce"] = round(xn / xt, 6)
    return _tk(L)


FIGURES["tr3172_enonce"] = tr3172_enonce()
FIGURES["tr3173_enonce"] = tr3173_enonce()
FIGURES["tr3174_enonce"] = tr3174_enonce()

# ============================================================== 3167
FIGURES["tr3167_q2"], _g = _classes_mots("6052708300", ["six milliards", "cinquante-deux millions",
                                                        "sept-cent-huit-mille", "trois-cents"])
TRX["3167_q2"] = _g


def tr3167_q3():
    L = []
    for i, (lab, ch) in enumerate((("a)", "40605"), ("b)", "3200000"), ("c)", "9018000700"))):
        y = -i * .8
        n = len(ch)
        zeros = {k: "otOrange!25" for k, c in enumerate(ch) if c == "0"}
        code, xs = nombre_espace(ch, x0=.6, y0=y, fond=zeros)
        L.append(code)
        L.append(_n(0, y, lab, "west", "otNavy"))
    L.append(_n(0, -2.15, r"une classe vide s'écrit $000$ (zéros en orange)", "north west", ORANGE))
    TRX["3167_q3"] = (40605, 3200000, 9018000700)
    return _tk(L)


def tr3167_q4():
    L = []
    for i, (ch, mot) in enumerate((("70080", "soixante-dix-mille-quatre-vingts"), ("200000000", "deux-cents millions"))):
        y = -i * 1.3
        code, xs = nombre_espace(ch, x0=0, y0=y)
        L.append(code)
        L.append(_n(0, y - .42, mot, "north west", VERT))
    TRX["3167_q4"] = (70080, 200000000)
    return _tk(L)


FIGURES["tr3167_q3"] = tr3167_q3()
FIGURES["tr3167_q4"] = tr3167_q4()


# ============================================================== 3170
def tr3170_q1():
    c = .14
    L = [bande(0, .5, 1, L=2.6, h=.5, coul="otGreen!50"), _n(1.3, .38, r"$\dfrac{1}{10}$", "north", VERT)]
    L.append(carre(3.0, 0, colonnes=0, cases=1, c=c, coul="otGreen!60"))
    L.append(_n(3.7, -.12, r"$\dfrac{1}{100}$", "north", VERT))
    L.append(carre(4.8, 0, colonnes=1, c=c, coul="otGreen!45"))
    L.append(_n(5.5, -.12, r"$\dfrac{1}{10} = \dfrac{10}{100}$", "north", VERT))
    TRX["3170_q1"] = (_Fr(1, 10), _Fr(1, 100), _Fr(10, 100))
    return _tk(L)


def tr3170_q4():
    c = .17
    L = [carre(0, 0, colonnes=10, c=c, coul="otGreen!45"), carre(10 * c + .3, 0, colonnes=4, cases=5, c=c, coul="otGreen!45")]
    L.append(_n(2 * 10 * c + .55, 1.1, r"$1 + \dfrac{45}{100}$", "west", VERT))
    L.append(_n(2 * 10 * c + .55, .35, r"$= \dfrac{145}{100} = 1{,}45$", "west", VERT))
    TRX["3170_q4"] = _Fr(100 + 45, 100)
    return _tk(L)


FIGURES["tr3170_q1"] = tr3170_q1()
FIGURES["tr3170_q4"] = tr3170_q4()

# ============================================================== 3169
FIGURES["tr3169_q1"] = fig_tableau_decimal(["", "2", "3", "0", "5", ""], VERT,
                                           (r"$\dfrac{2\,305}{100} = 23{,}05$ : le dernier chiffre va aux centièmes", VERT))
TRX["3169_q1"] = _Fr(2305, 100)


def tr3169_q3():
    L = [bande(0, .9, 5, L=3.0, h=.5, coul="otGreen!50"), _n(1.5, .78, r"$\dfrac{5}{10}$", "north", VERT)]
    L.append(carre(3.6, 0, colonnes=5, c=.18, coul="otGreen!45"))
    L.append(_n(3.6 + .9, -.12, r"$\dfrac{50}{100}$", "north", VERT))
    L.append(_n(2.7, -1.0, r"$0{,}5 = \dfrac{5}{10} = \dfrac{50}{100} = \dfrac{500}{1\,000}$", "north", VERT))
    TRX["3169_q3"] = _Fr(5, 10) == _Fr(50, 100) == _Fr(500, 1000)
    return _tk(L)


FIGURES["tr3169_q3"] = tr3169_q3()


# ============================================================== 3168
def tr3168_q3():
    code, xs = _chiffres("306,048", couleurs={5: VERT, 6: ORANGE}, fonds={5: "otGreen!20", 6: "otOrange!20"})
    L = code
    L.append(r"\draw[%s,line width=.7pt,-{Stealth[length=2mm]}] (%s,-.35) -- (%s,-.95);" % (VERT, f(xs[5]), f(xs[5] - .6)))
    L.append(_n(xs[5] - .6, -1.0, r"$\dfrac{4}{100} = 0{,}04$", "north east", VERT))
    L.append(r"\draw[%s,line width=.7pt,-{Stealth[length=2mm]}] (%s,-.35) -- (%s,-.95);" % (ORANGE, f(xs[6]), f(xs[6] + .6)))
    L.append(_n(xs[6] + .6, -1.0, r"$\dfrac{8}{1\,000} = 0{,}008$", "north west", ORANGE))
    L.append(_n(xs[3], .45, r"dizaines : $0$ ; dixièmes : $0$ ; millièmes : $8$", "south", "otNavy"))
    TRX["3168_q3"] = (_Fr(4, 100), _Fr(8, 1000))
    return _tk(L)


def tr3168_q5():
    L = _petit_tableau(["d", "u", r"$\frac{1}{10}$", r"$\frac{1}{100}$", r"$\frac{1}{1000}$"],
                       [(["5", "2{,}", "0", "7", ""], VERT, r"$52{,}07$"), (["", "4{,}", "3", "0", "9"], VERT, r"$4{,}309$")],
                       gauche=["a)", "b)"])
    TRX["3168_q5"] = (50 + 2 + _Fr(7, 100), 4 + _Fr(3, 10) + _Fr(9, 1000))
    return _tk(L)


FIGURES["tr3168_q3"] = tr3168_q3()
FIGURES["tr3168_q5"] = tr3168_q5()


# ============================================================== 3171
def tr3171_q2():
    code, xs = _chiffres("52,836", couleurs={3: VERT}, fonds={3: "otGreen!22"})
    L = code + _accolade(xs[0] - .2, xs[3] + .2, .42, r"nombre de dixièmes : $528$", "otNavy")
    L += _accolade(xs[0] - .2, xs[4] + .2, -.42, r"nombre de centièmes : $5\,283$", ORANGE, dessous=True)
    L.append(_n(xs[5] + .35, 0, r"chiffre des dixièmes : $8$", "west", VERT))
    TRX["3171_q2"] = (8, 528, 5283)
    return _tk(L)


def tr3171_q3():
    code, xs = _chiffres("6,25")
    L = code + _accolade(xs[0] - .2, xs[2] + .2, .42, r"$62$ dixièmes", VERT)
    L += _accolade(xs[0] - .2, xs[3] + .2, -.42, r"$625$ centièmes", "otNavy", dessous=True)
    L.append(_n(xs[3] + .4, 0, r"et non $25$ dixièmes", "west", ORANGE))
    TRX["3171_q3"] = (int(_Fr(625, 100) * 10), int(_Fr(625, 100) * 100))
    return _tk(L)


FIGURES["tr3171_q2"] = tr3171_q2()
FIGURES["tr3171_q3"] = tr3171_q3()


# ============================================================== 3172
def tr3172_q4():
    L = []
    for i, (avant, inutiles, apres) in enumerate((("05,30", {0, 4}, "5{,}3"), ("40,050", {5}, "40{,}05"),
                                                  ("300,0", {3, 4}, "300"), ("0,700", {3, 4}, "0{,}7"))):
        y = -i * .62
        code, xs = _chiffres(avant, y=y, dx=.34, couleurs={k: "otMuted!55" for k in inutiles}, taille=r"\large")
        L += code
        L.append(r"\draw[%s,line width=.7pt,-{Stealth[length=2mm]}] (2.0,%s) -- (2.7,%s);" % (VERT, f(y), f(y)))
        L.append(_n(2.85, y, r"$%s$" % apres, "west", VERT, r",font=\large"))
    L.append(_n(0, -2.3, r"zéros inutiles en gris", "north west", "otMuted"))
    TRX["3172_q4"] = ("5,3", "40,05", "300", "0,7")
    return _tk(L)


def tr3172_q5():
    L = [carre(0, 0, colonnes=3, cases=5, c=.2, coul="otGreen!45")]
    L.append(_n(2.3, 1.3, r"$35$ carrés sur $100$", "west", VERT))
    L.append(_n(2.3, .65, r"$35\,\% = \dfrac{35}{100} = 0{,}35$", "west", VERT))
    TRX["3172_q5"] = _Fr(35, 100)
    return _tk(L)


FIGURES["tr3172_q4"] = tr3172_q4()
FIGURES["tr3172_q5"] = tr3172_q5()


# ============================================================== 3177
def tr3177_q4():
    code, X = droite(3.2, 3.3, 50.0, pas=.01, labels=(3.2, 3.3))
    L = [code, point(X(3.26), 0, VERT), _n(X(3.26), .2, r"$F$ : $3{,}26$ cm", "south", VERT)]
    L.append(_n(X(3.25), -.65, r"$3{,}26 = \dfrac{326}{100} = 3 + \dfrac{26}{100}$", "north", VERT))
    TRX["3177_q4"] = _Fr(326, 100)
    return _tk(L)


FIGURES["tr3177_q4"] = tr3177_q4()


# ============================================================== 3173
def tr3173_q1():
    L = []
    for i, (gros, petit, tot, lab_g, unite) in enumerate(((1000, 250, 1250, r"$1$ L $= 1\,000$ mL", "mL"),
                                                          (2000, 75, 2075, r"$2$ kg $= 2\,000$ g", "g"),
                                                          (300, 8, 308, r"$3$ m $= 300$ cm", "cm"))):
        y = -i * .8
        k = 3.6 / tot
        L.append(r"\fill[otNavy!25] (0,%s) rectangle (%s,%s);" % (f(y), f(gros * k), f(y + .45)))
        L.append(r"\fill[otGreen!55] (%s,%s) rectangle (%s,%s);" % (f(gros * k), f(y), f(tot * k), f(y + .45)))
        L.append(r"\draw[otNavy,line width=.7pt] (0,%s) rectangle (%s,%s);" % (f(y), f(tot * k), f(y + .45)))
        L.append(_n(gros * k / 2, y + .225, lab_g, "center", "otNavy"))
        L.append(_n(3.75, y + .225, r"$+ %d$ : $%s$ %s" % (petit, num_fr(tot), unite), "west", VERT))
    TRX["3173_q1"] = (1250, 2075, 308)
    return _tk(L)


def num_fr(n):
    s = str(n)
    return s if len(s) <= 3 else s[:-3] + r"\," + s[-3:]


def tr3173_q4():
    L = _petit_tableau(["L", "dL", "cL", "mL"], [(["0{,}", "3", "3", "0"], VERT, r"$330$ mL")], w=.62)
    T = _petit_tableau(["kg", "hg", "dag", "g"], [(["0{,}", "8", "0", "0"], VERT, r"$800$ g")], w=.62)
    L += [r"\begin{scope}[xshift=4.1cm]"] + T + [r"\end{scope}"]
    TRX["3173_q4"] = (int(_Fr(33, 100) * 1000), int(_Fr(8, 10) * 1000))
    return _tk(L)


def tr3173_q5():
    k = 5.0 / 2000
    L = [r"\fill[otNavy!25] (0,0) rectangle (%s,.5);" % f(1250 * k),
         r"\fill[otGreen!55] (%s,0) rectangle (%s,.5);" % (f(1250 * k), f(2000 * k)),
         r"\draw[otNavy,line width=.7pt] (0,0) rectangle (%s,.5);" % f(2000 * k),
         _n(1250 * k / 2, .6, r"jus : $1\,250$ mL", "south", "otNavy"),
         _n((1250 + 2000) * k / 2, .6, r"$750$ mL", "south", VERT),
         _n(2.5, -.12, r"$2$ L $= 2\,000$ mL ; il manque $2\,000 - 1\,250 = 750$ mL $= 0{,}75$ L", "north", VERT)]
    TRX["3173_q5"] = (2000 - 1250, _Fr(750, 1000))
    return _tk(L)


FIGURES["tr3173_q1"] = tr3173_q1()
FIGURES["tr3173_q4"] = tr3173_q4()
FIGURES["tr3173_q5"] = tr3173_q5()


# ============================================================== 3174
def tr3174_q2():
    k = 5.0 / 8000
    L = []
    for i, (an, v, col) in enumerate(((1974, 4000, "otNavy!35"), (2022, 8000, "otGreen!55"))):
        y = -i * .75
        L.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (0,%s) rectangle (%s,%s);" % (col, f(y), f(v * k), f(y + .45)))
        L.append(_n(-.15, y + .225, r"$%d$" % an, "east", "otNavy"))
    L.append(r"\draw[%s,line width=.8pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (%s,-.95) -- (%s,-.95);" % (VERT, f(4000 * k), f(8000 * k)))
    L.append(_n(6000 * k, -1.05, r"$+ 4\,000$ millions", "north", VERT))
    L.append(_n(4000 * k + .15, .225, r"$4$ milliards", "west", "otNavy"))
    L.append(_n(8000 * k + .15, -.525, r"$8$ milliards", "west", "otNavy"))
    TRX["3174_q2"] = (8000 - 4000, 8 * 10**9 - 4 * 10**9)
    return _tk(L)


def tr3174_q4():
    L = []
    for i, t in enumerate((r"$2\,450\,000\,000$ vis", r"$2\,450\,000$ boîtes", r"$2\,450$ cartons")):
        y = -i * 1.1
        L.append(r"\filldraw[fill=%s,draw=otNavy,line width=.8pt,rounded corners=2pt] (0,%s) rectangle (3.4,%s);"
                 % ("otGreen!30" if i == 2 else "otSky", f(y), f(y + .55)))
        L.append(_n(1.7, y + .275, t, "center", VERT if i else "otNavy"))
        if i:
            L.append(r"\draw[%s,line width=.8pt,-{Stealth[length=2mm]}] (1.7,%s) -- (1.7,%s);" % (VERT, f(y + 1.05), f(y + .6)))
            L.append(_n(1.85, y + .82, r"$\div 1\,000$", "west", VERT))
    TRX["3174_q4"] = (2450000000 // 1000, 2450000000 // 10**6)
    return _tk(L)


FIGURES["tr3174_q2"] = tr3174_q2()
FIGURES["tr3174_q4"] = tr3174_q4()


# ============================================================== 3181
def tr3181_q7():
    code, xs = _chiffres("3,408")
    L = code + _accolade(xs[0] - .2, xs[3] + .2, .42, r"$340$ centièmes", VERT)
    TRX["3181_q7"] = int(_Fr(3408, 1000) * 100)
    return _tk(L)


def tr3181_q8():
    L = _petit_tableau(["u", r"$\frac{1}{10}$", r"$\frac{1}{100}$", r"$\frac{1}{1000}$"],
                       [(["3{,}", "4", "0", "8"], VERT, r"$3{,}408$ : aucun centième"),
                        (["3{,}", "4", "8", ""], ORANGE, r"$3{,}48$ : $8$ centièmes")], w=.9)
    L.append(r"\draw[otGreenDark,line width=1.3pt,rounded corners=2pt] (1.8,-1.1) rectangle (2.7,.55);")
    L.append(_n(2.25, .6, "centièmes", "south", VERT))
    TRX["3181_q8"] = (int(_Fr(3408, 1000) * 100) % 10, int(_Fr(348, 100) * 100) % 10)   # chiffre des centièmes
    return _tk(L)


FIGURES["tr3181_q7"] = tr3181_q7()
FIGURES["tr3181_q8"] = tr3181_q8()
