# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (outils tableau(), verts(),
figure(), f(), VERT, ORANGE du chapitre). verif_134_origine interdit le vert (otGreenDark) dans les figures du cours
et des énoncés. Les nombres dessinés sont recalculés en fractions exactes dans TRX et recontrôlés par
verif_transition_134.py."""
from fractions import Fraction as Fr

TRX = {}
_VC = "otGreen!30"
_OC = "otOrange!28"
_NC = "otSky"


def D(s):
    return Fr(str(s).replace(",", "."))


def _n(x, y, t, anc="center", col="otInk", extra=""):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt%s] at (%s,%s) {%s};" % (anc, col, extra, f(x), f(y), t)


def _carte(x, y, w, h, texte, fond="otSky"):
    return [r"\filldraw[fill=%s,draw=otNavy,line width=.7pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (fond, f(x), f(y), f(x + w), f(y + h)),
            _n(x + w / 2, y + h / 2, texte, "center", "otInk", ",align=center")]


def _blocs(valeurs, k, x0=0.0, y=0.0, h=.5, cols=None, textes=None, dessous=None, col_dessous="otInk"):
    """Barre de blocs de largeurs valeur × k ; textes dans les blocs, dessous = textes sous les blocs."""
    L, x = [], x0
    for i, v in enumerate(valeurs):
        c = (cols or {}).get(i, _VC)
        w = float(v) * k
        L.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,%s) rectangle (%s,%s);" % (c, f(x), f(y), f(x + w), f(y + h)))
        if textes and textes.get(i):
            L.append(_n(x + w / 2, y + h / 2, textes[i], "center", "otInk"))
        if dessous and dessous.get(i):
            L.append(_n(x + w / 2, y - .08, dessous[i], "north", col_dessous))
        x += w
    return L, x


def _double(haut, bas, pas, titres, cols_bas=None, x0=0.0, cols_haut=None):
    """Double droite graduée : durées (ou masses) en haut, valeurs correspondantes en bas."""
    n = len(haut)
    xe = x0 + (n - 1) * pas + .35
    L = [r"\draw[otNavy,line width=.7pt] (%s,.7) -- (%s,.7);" % (f(x0), f(xe)),
         r"\draw[otNavy,line width=.7pt] (%s,0) -- (%s,0);" % (f(x0), f(xe)),
         _n(x0 - .2, .7, titres[0], "east", "otNavy"), _n(x0 - .2, 0, titres[1], "east", "otNavy")]
    for i, (a, b) in enumerate(zip(haut, bas)):
        x = x0 + i * pas
        L += [r"\draw[otNavy,line width=.7pt] (%s,.62) -- (%s,.78);" % (f(x), f(x)),
              r"\draw[otNavy,line width=.7pt] (%s,-.08) -- (%s,.08);" % (f(x), f(x)),
              _n(x, .86, a, "south", (cols_haut or {}).get(i, "otInk")), _n(x, -.16, b, "north", (cols_bas or {}).get(i, "otInk"))]
    return L


# ============================================================== COURS (sans vert)
def cours_cinema():
    k = .055
    L = []
    for i, (nom, vals, txt, cols) in enumerate(((r"$10$ places", [72], {0: r"$72$ €"}, {0: _NC}),
                                               (r"$5$ places", [36], {0: r"$36$ €"}, {0: _OC}),
                                               (r"$15$ places", [72, 36], {0: r"$72$ €", 1: r"$36$ €"}, {0: _NC, 1: _OC}))):
        y = -i * .75
        L += [_n(-.15, y + .25, nom, "east", "otNavy")]
        L += _blocs(vals, k, y=y, cols=cols, textes=txt)[0]
    L.append(_n(0, -1.7, r"$15 = 10 + 5$, donc $72 + 36 = 108$ €", "north west", "otNavy"))
    TRX["cours_cinema"] = (Fr(72, 2), 72 + Fr(72, 2))
    return figure(L)


def cours_marcheur():
    haut = [r"$0$", r"$30$ min", r"$1$ h", r"$1$ h $30$", r"$2$ h", r"$2$ h $30$"]
    bas = [r"$0$", r"$2{,}5$", r"$5$", r"$7{,}5$", r"$10$", r"$12{,}5$"]
    L = _double(haut, bas, 1.15, ("durée", "km"), cols_bas={5: ORANGE}, cols_haut={5: ORANGE})
    TRX["cours_marcheur"] = [Fr(5, 2) * i for i in range(6)]
    return figure(L)


def cours_echelle_sens():
    L = [tableau(("plan (cm)", "réalité (m)"), (("1", "6", "2{,}5"), ("20", "120", "50")), w0=2.3, w=1.1, coef="20",
                 haut=[(0, 1, r"\times 6")], bas=[(0, 2, r"\times 2{,}5")])]
    TRX["cours_echelle_sens"] = (6 * 20, Fr(50, 20))
    return L[0]


FIGURES["cours_cinema"] = cours_cinema()
FIGURES["cours_marcheur"] = cours_marcheur()
FIGURES["cours_echelle_sens"] = cours_echelle_sens()


# ============================================================== ÉNONCÉS (données seules, sans vert)
def tr3357_enonce():
    L = _carte(0, 1.1, 3.6, .95, r"1) tomates\\$3{,}20$ € le kilogramme")
    L += _carte(3.8, 1.1, 3.6, .95, r"2) taxi : $4$ € au départ\\puis $2$ € par km")
    L += _carte(1.9, 0, 3.6, .95, r"3) Lina : $1$ m à $4$ ans\\$1{,}28$ m à $8$ ans")
    TRX["3357_enonce"] = 3
    return figure(L)


def _croissant(x, y):
    return (r"\filldraw[fill=otOrange!45,draw=otOrange!85!black,line width=.7pt] (%s,%s) .. controls (%s,%s) and (%s,%s) .. (%s,%s)"
            r" .. controls (%s,%s) and (%s,%s) .. cycle;" % (f(x - .36), f(y), f(x - .3), f(y + .66), f(x + .3), f(y + .66), f(x + .36), f(y),
                                                           f(x + .12), f(y + .14), f(x - .12), f(y + .14))
            + r"\draw[otOrange!85!black,line width=.5pt] (%s,%s) -- (%s,%s) (%s,%s) -- (%s,%s);"
            % (f(x - .1), f(y + .14), f(x - .16), f(y + .46), f(x + .1), f(y + .14), f(x + .16), f(y + .46)))


def tr3359_enonce():
    L = [_croissant(.4 + i * .85, .2) for i in range(4)]
    L += _carte(3.75, .1, 3.2, .62, r"$4$ croissants : $3{,}60$ €", "white")
    TRX["3359_enonce"] = 4
    return figure(L)


def tr3362_enonce():
    L = []
    for i in range(5):
        x = i * .66
        L.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt,rounded corners=1pt] (%s,0) rectangle (%s,.9);" % (f(x), f(x + .5)))
        for yy in (.2, .45, .7):
            L.append(r"\draw[otNavy,line width=.5pt] (%s,%s) circle (.05);" % (f(x + .1), f(yy)))
    L += _carte(3.6, .15, 3.3, .62, r"$5$ classeurs : $13{,}50$ €", "white")
    TRX["3362_enonce"] = 5
    return figure(L)


def tr3363_enonce():
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt,rounded corners=2pt] (0,0) rectangle (2.2,.55);",
         r"\filldraw[fill=white,draw=otNavy,line width=.5pt] (.45,.07) rectangle (1.75,.48);",
         _n(1.1, .275, r"$2$ kg", "center", "otNavy"),
         r"\draw[otNavy,line width=1pt] (.1,.62) -- (2.1,.62);"]
    for (x, y) in ((.42, .84), (.84, .84), (1.26, .84), (1.68, .84), (.63, 1.22), (1.05, 1.22), (1.47, 1.22)):
        L.append(r"\filldraw[fill=otOrange!70,draw=otOrange!85!black,line width=.5pt] (%s,%s) circle (.19);" % (f(x), f(y)))
    L += _carte(2.6, .3, 3.0, .62, r"$2$ kg : $5{,}60$ €", "white")
    TRX["3363_enonce"] = 7
    return figure(L)


def tr3369_enonce():
    L = _double([r"$0$", r"$15$ min", r"$30$ min", r"$45$ min", r"$60$ min"], [r"$0$", r"$4$ km", "?", "?", "?"], 1.3,
                ("durée", "distance"))
    TRX["3369_enonce"] = 4
    return figure(L)


FIGURES["tr3357_enonce"] = tr3357_enonce()
FIGURES["tr3359_enonce"] = tr3359_enonce()
FIGURES["tr3362_enonce"] = tr3362_enonce()
FIGURES["tr3363_enonce"] = tr3363_enonce()
FIGURES["tr3369_enonce"] = tr3369_enonce()


# ============================================================== CORRIGÉS
def tr3357_q1_corrige():
    TRX["3357_q1"] = [D("3.20") * m for m in (1, 2, 4)]
    return tableau(("masse (kg)", "prix (€)"), (("1", "2", "4"), ("3{,}20", "6{,}40", "12{,}80")), couleurs=verts((0, 1, 2)),
                   w0=2.2, w=1.15, coef="3{,}20", coef_vert=True)


def tr3357_q2_corrige():
    k = .42
    L = []
    for i, (km, vals, tot) in enumerate(((1, [4, 2], r"$1$ km : $6$ €"), (2, [4, 2, 2], r"$2$ km : $8$ €"))):
        y = -i * .8
        lb, x = _blocs(vals, k, y=y, cols={0: _OC, 1: _NC, 2: _NC}, textes={0: r"$4$ €", 1: r"$2$ €", 2: r"$2$ €"})
        L += lb + [_n(x + .15, y + .25, tot, "west", "otNavy")]
    L.append(_n(0, -.95, r"le double de $6$ € serait $12$ € : pas proportionnel", "north west", ORANGE))
    TRX["3357_q2"] = (4 + 2 * 1, 4 + 2 * 2, 2 * (4 + 2))
    return figure(L)


def tr3357_q3_corrige():
    TRX["3357_q3"] = (Fr(8, 4), D("1.28") / 1)
    return tableau(("âge (ans)", "taille (m)"), (("4", "8"), ("1", "1{,}28")), couleurs={(1, 1): ORANGE}, w0=2.2, w=1.15,
                   haut=[(0, 1, r"\times 2")],
                   notes=[(r"l'âge double, la taille ne double pas", ORANGE)])


def tr3359_q4_corrige():
    k = .75
    L, x = _blocs([D("7.20"), D("1.80")], k, cols={1: _NC}, textes={0: r"$8$ croissants", 1: r"$2$"},
                  dessous={0: r"$7{,}20$ €", 1: r"$1{,}80$ €"})
    L.append(_n(x / 2, .62, r"$9$ €", "south", "otNavy"))
    L.append(_n(0, -.65, r"$8 + 2 = 10$ croissants", "north west", VERT))
    TRX["3359_q4"] = (D("7.20") + D("1.80"), 8 + 2)
    return figure(L)


def tr3359_q5_corrige():
    k = .85
    L, x = _blocs([D("3.60"), 2], k, cols={0: _NC, 1: _OC}, textes={0: r"$4$ croissants", 1: r"$2$ €"}, y=.8)
    L.append(_n(x + .15, 1.05, r"$5{,}60$ € : faux", "west", ORANGE))
    L2, x2 = _blocs([D("3.60"), D("1.80")], k, cols={0: _NC}, textes={0: r"$4$ croissants", 1: r"$1{,}80$ €"})
    L += L2 + [_n(x2 + .15, .25, r"$5{,}40$ € : juste", "west", VERT)]
    L.append(_n(0, -.15, r"on ajoute le prix de $2$ croissants, pas $2$ €", "north west", "otMuted"))
    TRX["3359_q5"] = (D("3.60") + 2, D("3.60") + D("3.60") / 2)
    return figure(L)


def tr3362_q1_corrige():
    k = .45
    L, x = _blocs([D("2.70")] * 5, k, textes={i: r"$2{,}70$" for i in range(5)})
    L.append(_n(x / 2, .62, r"$13{,}50$ € pour $5$ classeurs", "south", "otNavy"))
    L.append(_n(0, -.15, r"$13{,}50 \div 5 = 2{,}70$ € par classeur", "north west", VERT))
    TRX["3362_q1"] = D("13.50") / 5
    return figure(L)


def tr3362_q4_corrige():
    k = .2
    L, x = _blocs([D("2.70")] * 11 + [D("0.30")], k, cols={11: "otOrange!60"})
    L.append(_n(11 * 2.7 * k / 2, .62, r"$11$ classeurs : $29{,}70$ €", "south", VERT))
    L.append(_n(x + .1, .72, r"$0{,}30$ €", "south west", ORANGE))
    L.append(r"\draw[%s,line width=.7pt,-{Stealth[length=1.6mm]}] (%s,.74) -- (%s,.54);" % (ORANGE, f(x + .2), f(x - .02)))
    L.append(r"\draw[otNavy,line width=.6pt] (0,-.12) -- (0,-.28) -- (%s,-.28) -- (%s,-.12);" % (f(x), f(x)))
    L.append(_n(x / 2, -.36, r"$30$ €", "north", "otNavy"))
    L.append(_n(0, -.9, r"$12$ classeurs coûteraient $32{,}40$ € : trop cher", "north west", "otMuted"))
    TRX["3362_q4"] = (11 * D("2.70"), 30 - 11 * D("2.70"), 12 * D("2.70"))
    return figure(L)


def tr3363_q3_corrige():
    k = .9
    L, x = _blocs([4, 2, 1], k, cols={1: _NC, 2: _OC}, textes={0: r"$4$ kg", 1: r"$2$ kg", 2: r"$1$ kg"},
                  dessous={0: r"$11{,}20$ €", 1: r"$5{,}60$ €", 2: r"$2{,}80$ €"}, col_dessous=VERT)
    L.append(_n(x / 2, .62, r"$7$ kg $=$ $4$ kg $+$ $2$ kg $+$ $1$ kg", "south", "otNavy"))
    L.append(_n(0, -.7, r"$11{,}20 + 5{,}60 + 2{,}80 = 19{,}60$ €", "north west", VERT))
    L.append(_n(0, -1.2, r"ou bien $7 \times 2{,}80 = 19{,}60$ €", "north west", VERT))
    TRX["3363_q3"] = (D("11.20") + D("5.60") + D("2.80"), 7 * D("2.80"))
    return figure(L)


def tr3363_q5_corrige():
    k = .22
    L, x = _blocs([D("5.60")] * 5, k, textes={i: r"$5{,}60$ €" for i in range(5)}, dessous={i: r"$2$ kg" for i in range(5)},
                  col_dessous=VERT)
    L.append(_n(x / 2, .62, r"$28$ €", "south", "otNavy"))
    L.append(_n(0, -.65, r"$28 = 5 \times 5{,}60$, donc $5 \times 2 = 10$ kg", "north west", VERT))
    TRX["3363_q5"] = (Fr(28) / D("5.60"), 5 * 2)
    return figure(L)


def tr3356_q4_corrige():
    k = .065
    L, x = _blocs([15] * 6, k, y=.8, cols={i: _NC for i in range(6)}, textes={i: r"$15$" for i in range(6)})
    L.append(_n(-.15, 1.05, r"$90$ g", "east", "otNavy"))
    L2, x2 = _blocs([15] * 5, k, textes={i: r"$15$" for i in range(5)})
    L += L2 + [_n(-.15, .25, r"$75$ g", "east", VERT)]
    L.append(_n(0, -.15, r"$15$ g de beurre par personne : $5$ personnes", "north west", VERT))
    TRX["3356_q4"] = (Fr(90, 6), Fr(75, 15))
    return figure(L)


def tr3364_q4_corrige():
    u = .9
    L = []
    for i in range(7):
        col = "otInk" if i % 2 == 0 else "white"
        L.append(r"\fill[%s] (%s,0) rectangle (%s,.2);" % (col, f(i * u), f((i + 1) * u)))
    L.append(r"\draw[otInk,line width=.5pt] (0,0) rectangle (%s,.2);" % f(7 * u))
    for i in range(8):
        L.append(_n(i * u, -.08, r"$%d$" % i, "north", "otMuted"))
    L.append(_n(3.5 * u, .32, r"$3\,500$ m $= 7 \times 500$ m", "south", "otNavy"))
    L.append(_n(3.5 * u, -.55, r"$7$ cm sur la carte", "north", VERT))
    TRX["3364_q4"] = Fr(3500, 500)
    return figure(L)


def tr3364_q5_corrige():
    L = _carte(0, 0, 2.2, .6, r"$500$ m", "white") + _carte(3.6, 0, 2.6, .6, r"$50\,000$ cm", "white")
    L += [r"\draw[fl] (2.3,.3) -- (3.5,.3);", _n(2.9, .42, r"$\times 100$", "south", "otNavy")]
    L.append(_n(0, -.2, r"$1$ cm pour $50\,000$ cm : échelle $\dfrac{1}{50\,000}$", "north west", VERT))
    TRX["3364_q5"] = 500 * 100
    return figure(L)


def tr3366_q1_corrige():
    L = _carte(0, 0, 2.4, .95, r"$1$ cm\\sur le plan", "white") + _carte(3.8, 0, 2.9, .95, r"$200$ cm, soit\\$2$ m en réalité", "white")
    L += [r"\draw[fl] (2.55,.475) -- (3.65,.475);", _n(3.1, .6, r"$\times 200$", "south", "otNavy")]
    TRX["3366_q1"] = Fr(200, 100)
    return figure(L)


def tr3366_q5_corrige():
    k = .25
    W, H = 18 * k, 12 * k
    L = [r"\fill[otGreen!12] (0,0) rectangle (%s,%s);" % (f(W), f(H)),
         r"\draw[%s,line width=1.6pt] (0,0) rectangle (%s,%s);" % (VERT, f(W), f(H)),
         _n(W / 2, H + .1, r"$18$ m", "south", "otNavy"), _n(W / 2, -.1, r"$18$ m", "north", "otNavy"),
         _n(-.1, H / 2, r"$12$ m", "east", "otNavy"), _n(W + .1, H / 2, r"$12$ m", "west", "otNavy"),
         _n(W / 2, H / 2, r"$2 \times (18 + 12) = 60$ m", "center", VERT)]
    TRX["3366_q5"] = 2 * (18 + 12)
    return figure(L)


def tr3376_q1_corrige():
    k = 1.4
    L = []
    for i, (nom, v, txt, vert) in enumerate(((r"paquets de $500$ g", D("2.60"), r"$2{,}60$ €", False),
                                            (r"paquet de $2$ kg", D("2.40"), r"$2{,}40$ €", True),
                                            (r"riz en vrac", D("2.50"), r"$2{,}50$ €", False))):
        y = -i * .7
        c, ct = (_VC, VERT) if vert else (_NC, "otNavy")
        L += [_n(-.15, y + .22, nom, "east", ct)]
        L += _blocs([v], k, y=y, h=.44, cols={0: c})[0]
        L.append(_n(float(v) * k + .12, y + .22, txt, "west", ct))
    L.append(_n(-2.8, -1.65, r"prix d'un kilogramme : le paquet de $2$ kg est le moins cher", "north west", VERT))
    TRX["3376_q1"] = (2 * D("1.30"), D("4.80") / 2, D("2.50"))
    return figure(L)


def tr3376_q3_corrige():
    TRX["3376_q3"] = (4 * D("1.30"), D("4.80"))
    return tableau(("masse (kg)", "prix (€)"), (("0{,}5", "2"), ("1{,}30", "4{,}80")), couleurs={(1, 1): ORANGE}, w0=2.2, w=1.15,
                   haut=[(0, 1, r"\times 4")],
                   notes=[(r"$4 \times 1{,}30 = 5{,}20$ €, pas $4{,}80$ € : pas proportionnel", ORANGE)])


def tr3369_q4_corrige():
    haut = [r"$0$", r"$15$", r"$30$", r"$45$", r"$60$", r"$75$"]
    bas = [r"$0$", r"$4$", r"$8$", r"$12$", r"$16$", r"$20$"]
    L = _double(haut, bas, 1.1, ("min", "km"), cols_bas={5: VERT}, cols_haut={5: VERT})
    L.append(_n(0, -.75, r"$20 = 16 + 4$ : $60 + 15 = 75$ min, soit $1$ h $15$ min", "north west", VERT))
    TRX["3369_q4"] = (Fr(20) / Fr(4, 15), [4 * i for i in range(6)])
    return figure(L)


def _frise(blocs, k, heures, textes, cols, note, ancres=None):
    L, x = _blocs(blocs, k, cols=cols, textes=textes)
    xs = [0.0]
    for b in blocs:
        xs.append(xs[-1] + b * k)
    for j, (xx, h) in enumerate(zip(xs, heures)):
        L += [r"\draw[otNavy,line width=.7pt] (%s,-.08) -- (%s,-.22);" % (f(xx), f(xx)),
              _n(xx, -.26, h, (ancres or {}).get(j, "north"), "otNavy")]
    L.append(_n(0, -.8, note, "north west", VERT))
    return L


def tr3369_q5_corrige():
    L = _frise([60, 45], .06, [r"$9$ h $40$", r"$10$ h $40$", r"$11$ h $25$"],
               {0: r"$16$ km : $1$ h", 1: r"$12$ km : $45$ min"}, {1: _NC}, r"$28 = 16 + 12$ : $1$ h $45$ min de route")
    TRX["3369_q5"] = (16 + 12, Fr(12) / Fr(4, 15), 9 * 60 + 40 + 105 == 11 * 60 + 25)
    return figure(L)


def tr3369_q6_corrige():
    L = _frise([105, 20], .055, [r"$9$ h $40$", r"$11$ h $25$", r"$11$ h $45$"],
               {0: r"$28$ km en $1$ h $45$ min", 1: r"pause"}, {1: _OC}, r"pendant la pause, la distance n'augmente pas",
               ancres={1: "north east", 2: "north west"})
    TRX["3369_q6"] = 9 * 60 + 40 + 105 + 20 == 11 * 60 + 45
    return figure(L)


def tr3375_q1_corrige():
    TRX["3375_q1"] = [6 * v for v in (8, 6, 120, D("1.5"))]
    return tableau(("verres", "citrons", "sucre (g)", "eau (L)"), (("8", "48"), ("6", "36"), ("120", "720"), ("1{,}5", "9")),
                   couleurs={(r, 1): VERT for r in (1, 2, 3)}, w0=2.2, w=1.15, haut=[(0, 1, r"\times 6", True)])


def tr3375_q2_corrige():
    k = .42
    L, x = _blocs([D("1.80")] * 9, k, y=.8, textes={i: r"$1{,}80$" for i in range(9)})
    L.append(_n(x / 2, 1.42, r"$9$ filets : $9 \times 1{,}80 = 16{,}20$ €", "south", "otNavy"))
    L2, x2 = _blocs([D("1.08")], k, cols={0: _OC})
    L += L2 + [_n(x2 + .15, .25, r"sucre : $0{,}72 \times 1{,}50 = 1{,}08$ €", "west", "otNavy")]
    L.append(_n(0, -.15, r"total : $16{,}20 + 1{,}08 = 17{,}28$ €", "north west", VERT))
    TRX["3375_q2"] = (9 * D("1.80"), D("0.72") * D("1.50"), 9 * D("1.80") + D("0.72") * D("1.50"))
    return figure(L)


def tr3375_q4_corrige():
    k = .3
    L = []
    for i, (nom, v, txt, c, ct) in enumerate(((r"$48$ verres", D("6.52"), r"$6{,}52$ €", _NC, "otNavy"),
                                             (r"$96$ verres", D("18.04"), r"$18{,}04$ €", _VC, VERT),
                                             (r"$2 \times 6{,}52$", D("13.04"), r"$13{,}04$ €", _OC, ORANGE))):
        y = -i * .7
        L += [_n(-.15, y + .22, nom, "east", ct)]
        L += _blocs([v], k, y=y, h=.44, cols={0: c})[0]
        L.append(_n(float(v) * k + .12, y + .22, txt, "west", ct))
    L.append(_n(-1.6, -1.65, r"la location de $5$ € ne double pas : Lucas a tort", "north west", VERT))
    TRX["3375_q4"] = (96 * D("0.60") - 2 * D("17.28") - 5, 2 * (48 * D("0.60") - D("17.28") - 5))
    return figure(L)


for _nom, _fn in (("tr3357_q1_corrige", tr3357_q1_corrige), ("tr3357_q2_corrige", tr3357_q2_corrige),
                  ("tr3357_q3_corrige", tr3357_q3_corrige), ("tr3359_q4_corrige", tr3359_q4_corrige),
                  ("tr3359_q5_corrige", tr3359_q5_corrige), ("tr3362_q1_corrige", tr3362_q1_corrige),
                  ("tr3362_q4_corrige", tr3362_q4_corrige), ("tr3363_q3_corrige", tr3363_q3_corrige),
                  ("tr3363_q5_corrige", tr3363_q5_corrige), ("tr3356_q4_corrige", tr3356_q4_corrige),
                  ("tr3364_q4_corrige", tr3364_q4_corrige), ("tr3364_q5_corrige", tr3364_q5_corrige),
                  ("tr3366_q1_corrige", tr3366_q1_corrige), ("tr3366_q5_corrige", tr3366_q5_corrige),
                  ("tr3376_q1_corrige", tr3376_q1_corrige), ("tr3376_q3_corrige", tr3376_q3_corrige),
                  ("tr3369_q4_corrige", tr3369_q4_corrige), ("tr3369_q5_corrige", tr3369_q5_corrige),
                  ("tr3369_q6_corrige", tr3369_q6_corrige), ("tr3375_q1_corrige", tr3375_q1_corrige),
                  ("tr3375_q2_corrige", tr3375_q2_corrige), ("tr3375_q4_corrige", tr3375_q4_corrige)):
    FIGURES[_nom] = _fn()
