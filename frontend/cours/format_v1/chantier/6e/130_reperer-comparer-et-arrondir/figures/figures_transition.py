# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py : mêmes outils (droite,
point, dessus, dessus_haut, accolade, figure_arrondi), positions calculées en fractions exactes. Les valeurs
dessinées sont rangées dans TRX et recontrôlées par verif_transition_130.py."""

TRX = {}


def _tk(L):
    return "\n".join([r"\begin{tikzpicture}"] + L + [r"\end{tikzpicture}"])


def _n(x, y, t, anc="center", col="otInk", extra=""):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt%s] at (%s,%s) {%s};" % (anc, col, extra, f(x), f(y), t)


def _pts(X, vals, col=VERT, noms=None, haut=None):
    L = []
    for i, v in enumerate(vals):
        L.append(point(X(v), 0, col))
        if noms:
            h = (haut or {}).get(i)
            L.append(dessus_haut(X(v), 0, noms[i], col, h) if h else dessus(X(v), 0, noms[i], col))
    return L


# ============================================================== COURS
def cours_ranger():
    vals = ["5,08", "5,18", "5,8", "5,801"]
    c, X = droite(5, 6, 6.0, Fr(1, 10), labels=[5, F("5,5"), 6])
    L = [c] + _pts(X, vals, VERT)
    for v, t, anc, dx in (("5,08", r"$5{,}08$", "south east", .04), ("5,18", r"$5{,}18$", "south west", -.04),
                          ("5,8", r"$5{,}8 = 5{,}80$", "south east", -.04), ("5,801", r"$5{,}801$", "south west", .06)):
        L.append(r"\node[anchor=%s,text=%s,inner sep=1.5pt] at (%s,.17) {%s};" % (anc, VERT, f(X(v) + dx), t))
    L.append(_n(3.0, -.7, r"$5{,}08 < 5{,}18 < 5{,}8 = 5{,}80 < 5{,}801$", "north", VERT))
    TRX["cours_ranger"] = sorted(F(v) for v in vals) == [F(v) for v in vals]
    return _tk(L)


def cours_intercaler():
    c, X = droite("1,7", "1,8", 50, Fr(1, 100), labels=[F("1,7"), F("1,8")], moyens=[F("1,75")])
    L = [c, point(X("1,75"), 0, VERT), dessus(X("1,75"), 0, r"$1{,}75$", VERT)]
    L.append(_n(2.5, -.7, r"entre $1{,}7$ et $1{,}8$, on trouve $1{,}75$ (et bien d'autres)", "north", VERT))
    TRX["cours_intercaler"] = F("1,7") < F("1,75") < F("1,8")
    return _tk(L)


def cours_unite():
    c, X = droite(8, 9, 6.0, Fr(1, 10), labels=[8, F("8,5"), 9])
    L = [c, point(X("8,463"), 0, VERT),
         r"\node[anchor=south east,text=%s,inner sep=1.5pt] at (%s,.17) {$8{,}463$};" % (VERT, f(X("8,463") + .05))]
    L.append(r"\draw[otOrange,line width=.9pt,dash pattern=on 3pt off 2pt] (%s,-.15) -- (%s,.9);" % (f(X("8,5")), f(X("8,5"))))
    L.append(_n(X("8,5"), .92, r"milieu : $8{,}5$", "south", ORANGE))
    L.append(_n(3.0, -.7, r"avant le milieu : l'arrondi à l'unité de $8{,}463$ est $8$", "north", VERT))
    TRX["cours_unite"] = F("8,463") < F("8,5")
    return _tk(L)


def cours_symboles():
    L = []
    for i, (s, sens, ex) in enumerate(((r"$<$", "est strictement inférieur à", r"$4{,}8 < 5$"),
                                       (r"$>$", "est strictement supérieur à", r"$9{,}1 > 9{,}09$"),
                                       (r"$\leqslant$", "est inférieur ou égal à", r"$4{,}8 \leqslant 4{,}80$"),
                                       (r"$\geqslant$", "est supérieur ou égal à", r"$7{,}02 \geqslant 7$"))):
        y = -i * .55
        L.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.6pt,rounded corners=2pt] (0,%s) rectangle (.6,%s);" % (f(y - .22), f(y + .22)))
        L.append(_n(.3, y, s, "center", "otNavy", r",font=\large"))
        L.append(_n(.75, y, sens, "west", "otInk"))
        L.append(_n(5.0, y, ex, "west", VERT))
    TRX["cours_symboles"] = (F("4,8") < 5, F("9,1") > F("9,09"), F("4,8") <= F("4,80"), F("7,02") >= 7)
    return _tk(L)


def cours_non_decimal():
    c, X = droite("0,3", "0,4", 50, Fr(1, 100), labels=[F("0,3"), F("0,4")], moyens=[F("0,35")])
    v = Fr(1, 3)
    L = [c, point(X(v), 0, VERT), dessus(X(v), 0, r"$\dfrac{1}{3} = 0{,}333\ldots$", VERT)]
    L.append(_n(2.5, -.7, r"au dixième : $0{,}3$ ; au centième : $0{,}33$", "north", VERT))
    TRX["cours_non_decimal"] = (F("0,3") < v < F("0,35"), F("0,33") < v < F("0,335"))
    return _tk(L)


FIGURES["cours_ranger"] = cours_ranger()
FIGURES["cours_intercaler"] = cours_intercaler()
FIGURES["cours_unite"] = cours_unite()
FIGURES["cours_symboles"] = cours_symboles()
FIGURES["cours_non_decimal"] = cours_non_decimal()


# ============================================================== ÉNONCÉS (sans la réponse)
def tr3213_enonce():
    c, X = droite("4,7", "4,8", 50, Fr(1, 100), labels=[F("4,7"), F("4,8")])
    L = [c, _n(2.5, -.7, r"demi-droite graduée en centièmes, de $4{,}7$ à $4{,}8$", "north", "otMuted")]
    TRX["3213_enonce"] = "4,738" not in c
    return _tk(L)


def tr3211_enonce():
    c, X = droite(23, 24, 6.0, Fr(1, 10), labels=[23, 24])
    L = [c, _n(3.0, -.7, r"de $23$ à $24$, graduée en dixièmes", "north", "otMuted")]
    TRX["3211_enonce"] = True
    return _tk(L)


def tr3215_enonce():
    L = [r"\filldraw[fill=white,draw=otNavy,line width=.8pt] (-.1,0) -- (1.9,0) -- (1.9,2.0) -- (-.1,2.0) -- cycle;"]
    L.append(_n(.9, 1.7, "Addition", "center", "otNavy"))
    for y in (1.3, 1.0, .7):
        L.append(r"\draw[otMuted!60,line width=.5pt] (.15,%s) -- (1.65,%s);" % (f(y), f(y)))
    L.append(_n(.9, .3, r"total : $47$ €", "center", "otInk"))
    for i in range(3):
        x = 2.6 + i * 1.1
        L.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt] (%s,1.35) circle (.22);" % f(x))
        L.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt] (%s,.4) arc (180:0:.38) -- cycle;" % f(x - .38))
        L.append(_n(x, .25, r"$\dfrac{1}{3}$", "north", "otNavy"))
    TRX["3215_enonce"] = 47
    return _tk(L)


def tr3214_enonce():
    L = []
    for i, (art, prix) in enumerate((("cahier", "2{,}95"), ("stylos", "4{,}10"), ("classeur", "6{,}85"), ("trousse", "8{,}49"))):
        x = i * 1.7
        L.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt,rounded corners=2pt] (%s,0) rectangle (%s,1.0);" % (f(x), f(x + 1.4)))
        L.append(_n(x + .7, .7, art, "center", "otNavy"))
        L.append(r"\filldraw[fill=white,draw=otOrange!80!black,line width=.6pt] (%s,.12) rectangle (%s,.45);" % (f(x + .15), f(x + 1.25)))
        L.append(_n(x + .7, .285, r"$%s$ €" % prix, "center", "otInk"))
    TRX["3214_enonce"] = 4
    return _tk(L)


def tr3212_enonce():
    c, X = droite("6,4", "6,6", 30, Fr(1, 100), labels=[F("6,4"), F("6,5"), F("6,6")])
    L = [c, _n(3.0, -.7, r"de $6{,}4$ à $6{,}6$, graduée en centièmes", "north", "otMuted")]
    TRX["3212_enonce"] = True
    return _tk(L)


FIGURES["tr3213_enonce"] = tr3213_enonce()
FIGURES["tr3211_enonce"] = tr3211_enonce()
FIGURES["tr3215_enonce"] = tr3215_enonce()
FIGURES["tr3214_enonce"] = tr3214_enonce()
FIGURES["tr3212_enonce"] = tr3212_enonce()


# ============================================================== 3209
def tr3209_q1():
    c, X = droite(0, 1, 6.0, Fr(1, 10), labels=[0, 1], origine=True)
    L = [c, accolade(X(0), X(Fr(1, 10)), .2, r"$0{,}1$", VERT)]
    L.append(_n(3.0, -.7, r"$10$ intervalles égaux entre $0$ et $1$ : chacun vaut $0{,}1$", "north", VERT))
    TRX["3209_q1"] = Fr(1, 10)
    return _tk(L)


def tr3209_q4():
    c, X = droite(1, F("1,1"), 50, Fr(1, 100), labels=[1, F("1,1")], moyens=[F("1,05")])
    L = [c, point(X("1,05"), 0, VERT), dessus(X("1,05"), 0, r"$F(1{,}05)$", VERT)]
    L.append(_n(2.5, -.7, r"$1{,}05$ est au milieu de $1$ et $1{,}1$", "north", VERT))
    TRX["3209_q4"] = (F(1) + F("1,1")) / 2 == F("1,05")
    return _tk(L)


FIGURES["tr3209_q1"] = tr3209_q1()
FIGURES["tr3209_q4"] = tr3209_q4()


# ============================================================== 3210 : comparer rang par rang
def tr3210_q1():
    w, h = .62, .5
    rangs = ["u", "", r"$\frac{1}{10}$", r"$\frac{1}{100}$", r"$\frac{1}{1000}$"]
    L = []
    for j, r in enumerate(rangs):
        if r:
            L.append(_n((j + .5) * w + .9, .35, r, "center", "otMuted"))
    lignes = [("a)", ["2", ",", "5", "0", ""], ["2", ",", "1", "5", ""], 2), ("c)", ["12", ",", "0", "9", ""], ["12", ",", "1", "0", ""], 2),
              ("f)", ["0", ",", "3", "0", "5"], ["0", ",", "3", "5", "0"], 3)]
    y = 0.0
    for lab, n1, n2, k in lignes:
        L.append(_n(0, y - .25, lab, "west", "otNavy"))
        for r_i, nn in enumerate((n1, n2)):
            yy = y - .25 - r_i * h
            for j, c in enumerate(nn):
                col = VERT if j == k else "otInk"
                if c == ",":   # virgule posée sur la ligne d'écriture (centrée, elle monterait)
                    L.append(r"\node[anchor=base,text=otInk,inner sep=1pt] at (%s,%s) {,};" % (f((j + .5) * w + .9), f(yy - .12)))
                elif c:
                    L.append(_n((j + .5) * w + .9, yy, r"$%s$" % c, "center", col))
        L.append(r"\draw[%s,line width=1pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);"
                 % (VERT, f(k * w + .9 + .03), f(y - .25 - h - .22), f((k + 1) * w + .9 - .03), f(y - .25 + .24)))
        y -= 1.3
    L.append(_n(4.3, -.5, r"$5 > 1$ : $2{,}5 > 2{,}15$", "west", VERT))
    L.append(_n(4.3, -1.8, r"$0 < 1$ : $12{,}09 < 12{,}1$", "west", VERT))
    L.append(_n(4.3, -3.1, r"$0 < 5$ : $0{,}305 < 0{,}35$", "west", VERT))
    TRX["3210_q1"] = (F("2,5") > F("2,15"), F("12,09") < F("12,1"), F("0,305") < F("0,35"))
    return _tk(L)


FIGURES["tr3210_q1"] = tr3210_q1()


# ============================================================== 3213
def tr3213_q1():
    c, X = droite(9, 10, 6.0, Fr(1, 10), labels=[9, F("9,5"), 10])
    L = [c, point(X("9,96"), 0, VERT), dessus(X("9,96"), 0, r"$9{,}96$", VERT)]
    L.append(_n(3.0, -.7, r"$9{,}96$ est tout près de $10$ : à l'unité $10$, au dixième $10{,}0$", "north", VERT))
    TRX["3213_q1"] = (abs(F("9,96") - 10) < abs(F("9,96") - 9), abs(F("9,96") - 10) < abs(F("9,96") - F("9,9")))
    return _tk(L)


def tr3213_q3():
    c, X = droite("0,6", "0,7", 50, Fr(1, 100), labels=[F("0,6"), F("0,7")], moyens=[F("0,65")])
    v = Fr(2, 3)
    L = [c, point(X(v), 0, VERT), dessus(X(v), 0, r"$\dfrac{2}{3} = 0{,}666\ldots$", VERT)]
    L.append(_n(2.5, -.7, r"après le milieu $0{,}65$ : au dixième $0{,}7$ ; au centième $0{,}67$", "north", VERT))
    TRX["3213_q3"] = (v > F("0,65"), v > F("0,665"))
    return _tk(L)


FIGURES["tr3213_q1"] = tr3213_q1()
FIGURES["tr3213_q3"] = tr3213_q3()


# ============================================================== 3216
def tr3216_q3():
    c, X = droite("5,3", "5,4", 50, Fr(1, 100), labels=[F("5,3"), F("5,4")], moyens=[F("5,35")])
    L = [c, point(X("5,35"), 0, VERT), dessus(X("5,35"), 0, r"$N(5{,}35)$", VERT),
         point(X("5,325"), 0, VERT), dessus_haut(X("5,325"), 0, r"$R(5{,}325)$", VERT, .7)]
    L.append(_n(2.5, -.7, r"$R$ : au milieu de $5{,}32$ et $5{,}33$", "north", VERT))
    TRX["3216_q3"] = (F("5,32") + F("5,33")) / 2 == F("5,325")
    return _tk(L)


FIGURES["tr3216_q3"] = tr3216_q3()
FIGURES["tr3216_q4"] = figure_arrondi("5,3", "5,37", lab_point=r"$M(5{,}37)$", d_gauche=r"$7$ centièmes",
                                      d_droite=r"$3$ centièmes", conclusion=r"$M$ est plus proche de $5{,}4$ : arrondi $5{,}4$")
TRX["3216_q4"] = F("5,4") - F("5,37") < F("5,37") - F("5,3")


# ============================================================== 3217
def tr3217_q3():
    c, X = droite("30,9", "31,6", 9, Fr(1, 100), labels=[F("30,9"), 31, F("31,5")], moyens=[F("31,1"), F("31,2"), F("31,3"), F("31,4")])
    L = [c]
    L.append(r"\draw[otOrange,line width=1pt,dash pattern=on 3pt off 2pt] (%s,-.15) -- (%s,1.15);" % (f(X("31,45")), f(X("31,45"))))
    L.append(_n(X("31,45"), 1.17, r"limite : $31{,}45$ s", "south", ORANGE))
    for v, nom in (("30,98", "C"), ("31,05", "B")):
        L += [point(X(v), 0, VERT), dessus(X(v), 0, "$%s$" % nom, VERT)]
    for v, nom in (("31,4", "Z"), ("31,45", "H")):   # étiquettes à gauche du point : rien sur la ligne limite
        L += [point(X(v), 0, VERT), r"\node[anchor=south east,text=%s,inner sep=1.5pt] at (%s,.17) {$%s$};" % (VERT, f(X(v) - .05), nom)]
    L += [point(X("31,5"), 0, ORANGE), r"\node[anchor=south west,text=%s,inner sep=1.5pt] at (%s,.17) {$I = M$};" % (ORANGE, f(X("31,5") + .05))]
    L.append(_n(X(F("31,25")), -.7, r"temps $\leqslant 31{,}45$ s : Chloé, Bastien, Zoé, Hugo", "north", VERT))
    qual = [v for v in ("30,98", "31,05", "31,4", "31,45", "31,5") if F(v) <= F("31,45")]
    TRX["3217_q3"] = qual
    return _tk(L)


def tr3217_q4():
    L = []
    vals = ["4,9", "4,19", "4,1", "4,091", "4,09"]
    for i, v in enumerate(vals):
        y = -i * .5
        e, d = v.split(",")
        d3 = d.ljust(3, "0")
        L.append(_n(.6, y, r"$%s{,}$" % e, "east", "otInk"))
        for j, ch in enumerate(d3):
            col = "otMuted!60" if j >= len(d) else "otInk"
            L.append(_n(.75 + j * .28, y, r"$%s$" % ch, "center", col))
        L.append(_n(1.75, y, r"$= %s$" % v.replace(",", "{,}"), "west", VERT))
    L.append(_n(0, -2.65, r"zéros ajoutés en gris : $900 > 190 > 100 > 091 > 090$", "north west", VERT))
    TRX["3217_q4"] = sorted((F(v) for v in vals), reverse=True) == [F(v) for v in vals]
    return _tk(L)


FIGURES["tr3217_q3"] = tr3217_q3()
FIGURES["tr3217_q4"] = tr3217_q4()


# ============================================================== 3211
def tr3211_q2():
    c, X = droite("4,6", "4,7", 50, Fr(1, 100), labels=[F("4,6"), F("4,7")], moyens=[F("4,65")])
    L = [c, point(X("4,65"), 0, VERT), dessus(X("4,65"), 0, r"$4{,}65$", VERT)]
    L.append(_n(2.5, -.7, r"au centième, des nombres entre $4{,}6$ et $4{,}7$", "north", VERT))
    TRX["3211_q2"] = F("4,6") < F("4,65") < F("4,7")
    return _tk(L)


def tr3211_q4():
    c, X = droite("4,6", "4,7", 50, Fr(1, 100), labels=[F("4,6"), F("4,7")])
    L = [c]
    vals = [F("4,6") + Fr(k, 100) for k in range(1, 10)]
    for v in vals:
        L.append(point(X(v), 0, VERT, 2.2))
    L.append(_n(2.5, .2, r"$4{,}61$ ; $4{,}62$ ; … ; $4{,}69$", "south", VERT))
    L.append(_n(2.5, -.7, r"$9$ nombres à deux chiffres après la virgule", "north", VERT))
    TRX["3211_q4"] = len(vals)
    return _tk(L)


FIGURES["tr3211_q2"] = tr3211_q2()
FIGURES["tr3211_q4"] = tr3211_q4()


# ============================================================== 3215
def tr3215_q3():
    c, X = droite("46,97", "47,03", 80, Fr(1, 100), labels=[F("46,98"), 47, F("47,01")])
    L = [c, point(X(47), 0, "otNavy"), dessus(X(47), 0, r"$47$ €", "otNavy"),
         point(X("47,01"), 0, ORANGE), dessus_haut(X("47,01"), 0, r"$3 \times 15{,}67$", ORANGE, .7),
         point(X("46,98"), 0, ORANGE), dessus(X("46,98"), 0, r"$3 \times 15{,}66$", ORANGE)]
    L.append(_n(X(47), -.7, r"$47{,}01$ : $1$ centime de trop ; $46{,}98$ : $2$ centimes de moins", "north", VERT))
    TRX["3215_q3"] = (3 * F("15,67"), 3 * F("15,66"))
    return _tk(L)


def tr3215_q5():
    L = []
    for i, p in enumerate(("15{,}67", "15{,}67", "15{,}66")):
        x = i * 1.5
        L.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt] (%s,1.1) circle (.22);" % f(x))
        L.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt] (%s,.15) arc (180:0:.38) -- cycle;" % f(x - .38))
        L.append(_n(x, .05, r"$%s$ €" % p, "north", VERT))
    L.append(_n(1.5, -.65, r"$15{,}67 + 15{,}67 + 15{,}66 = 47$ €", "north", VERT))
    TRX["3215_q5"] = F("15,67") * 2 + F("15,66")
    return _tk(L)


FIGURES["tr3215_q3"] = tr3215_q3()
FIGURES["tr3215_q5"] = tr3215_q5()


# ============================================================== 3214
def tr3214_q4():
    c, X = droite("21,6", "22,6", 6.0, Fr(1, 10), labels=[22, F("22,5")])
    L = [c, point(X(22), 0, "otNavy"), dessus(X(22), 0, r"$22$ € en poche", "otNavy"),
         point(X("22,39"), 0, ORANGE), dessus_haut(X("22,39"), 0, r"$22{,}39$ € à payer", ORANGE, .7)]
    L.append(_n(3.0, -.7, r"$22{,}39 > 22$ : il manque $0{,}39$ €", "north", VERT))
    TRX["3214_q4"] = F("22,39") - 22
    return _tk(L)


def tr3214_q5():
    k = 5.0 / 35
    L = [r"\filldraw[fill=otGreen!45,draw=otNavy,line width=.6pt] (0,0) rectangle (%s,.45);" % f(3 * 9.8 * k),
         r"\draw[otNavy,line width=.6pt,dash pattern=on 3pt off 2pt] (%s,-.15) -- (%s,.75);" % (f(30 * k), f(30 * k)),
         r"\draw[otOrange!85!black,line width=1pt] (%s,-.15) -- (%s,.75);" % (f(35 * k), f(35 * k)),
         _n(30 * k, .78, r"$3 \times 10 = 30$", "south east", "otNavy"),
         _n(35 * k, .78, r"$35$ €", "south west", ORANGE),
         _n(0, -.15, r"$3 \times 9{,}80$, moins que $30$, donc moins que $35$ €", "north west", VERT)]
    TRX["3214_q5"] = (3 * F("9,80") < 30, 30 < 35)
    return _tk(L)


FIGURES["tr3214_q4"] = tr3214_q4()
FIGURES["tr3214_q5"] = tr3214_q5()


# ============================================================== 3212
def _mystere(debut, fin, texte, nom):
    c, X = droite("6,4", "6,6", 30, Fr(1, 100), labels=[F("6,4"), F("6,5"), F("6,6")])
    vals = [F(debut) + Fr(k, 100) for k in range(int((F(fin) - F(debut)) * 100) + 1)]
    L = [c] + [point(X(v), 0, VERT, 2.2) for v in vals]
    L.append(_n((X(vals[0]) + X(vals[-1])) / 2, .2, texte, "south", VERT))
    TRX[nom] = (len(vals), str(vals[0]), str(vals[-1]))
    return _tk(L)


FIGURES["tr3212_q2"] = _mystere("6,45", "6,54", r"arrondi au dixième $6{,}5$ : de $6{,}45$ à $6{,}54$", "3212_q2")
FIGURES["tr3212_q3"] = _mystere("6,45", "6,49", r"arrondi à l'unité $6$ : de $6{,}45$ à $6{,}49$", "3212_q3")


# ============================================================== 3229
def tr3229_q5():
    c, X = droite("3,46", "3,51", 80, Fr(1, 100), labels=[F("3,47"), F("3,5")])
    L = [c, point(X("3,47"), 0, "otNavy"), dessus(X("3,47"), 0, "Nathan", "otNavy"),
         point(X("3,5"), 0, "otNavy"), dessus(X("3,5"), 0, "Emma", "otNavy"),
         point(X("3,48"), 0, VERT), point(X("3,49"), 0, VERT)]
    L.append(_n((X("3,48") + X("3,49")) / 2, -.62, r"Paul : $3{,}48$ m ou $3{,}49$ m", "north", VERT))
    vals = [F("3,47") + Fr(k, 100) for k in range(1, 3)]
    TRX["3229_q5"] = [v for v in vals if F("3,47") < v < F("3,5")]
    return _tk(L)


FIGURES["tr3229_q5"] = tr3229_q5()
