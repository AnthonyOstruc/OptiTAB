# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py. Noms imposés par
verif_133_origine : cours_…, …_enonce, …_corrige. Les nombres dessinés sont recalculés (divisions euclidiennes)
dans TRX et recontrôlés par verif_transition_133.py."""

TRX = {}
_VC = "otGreen!35"
_OC = "otOrange!30"


def _n(x, y, t, anc="center", col="otInk", extra=""):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt%s] at (%s,%s) {%s};" % (anc, col, extra, f(x), f(y), t)


def _carte(x, y, w, h, texte, fond="otSky"):
    return [r"\filldraw[fill=%s,draw=otNavy,line width=.7pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (fond, f(x), f(y), f(x + w), f(y + h)),
            _n(x + w / 2, y + h / 2, texte, "center", "otInk", ",align=center")]


def _blocs(valeurs, k, y=0.0, h=.5, cols=None, textes=None):
    """Barre de blocs de largeurs valeurs*k ; renvoie (lignes, x_fin)."""
    L, x = [], 0.0
    for i, v in enumerate(valeurs):
        c = (cols or {}).get(i, _VC)
        L.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,%s) rectangle (%s,%s);" % (c, f(x), f(y), f(x + v * k), f(y + h)))
        if textes and textes.get(i):
            L.append(_n(x + v * k / 2, y + h / 2, textes[i], "center", "otInk"))
        x += v * k
    return L, x


def _jeton(x, y, c):
    return r"\filldraw[fill=%s,draw=otNavy!70,line width=.4pt] (%s,%s) circle (.11);" % (c, f(x), f(y))


# ============================================================== COURS
def cours_encadrement():
    k = .25
    L = [r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (-.2,0) -- (%s,0);" % f(32 * k)]
    L.append(r"\draw[%s,line width=2.4pt] (%s,0) -- (%s,0);" % (VERT, f(24 * k), f(29 * k)))
    for v in range(0, 31, 6):
        L += [r"\draw[otMuted,line width=.6pt] (%s,-.1) -- (%s,.1);" % (f(v * k), f(v * k)), _n(v * k, -.14, r"$%d$" % v, "north", "otMuted")]
    L += [r"\fill[%s] (%s,0) circle (2.6pt);" % (ORANGE, f(29 * k)), _n(29 * k, .18, r"$29$", "south", ORANGE)]
    L.append(_n(26.5 * k, -.58, r"reste $5$", "north", VERT))
    L.append(_n(3.9, -1.1, r"$6 \times 4 = 24$, avant $29$, avant $30 = 6 \times 5$", "north", VERT))
    TRX["cours_encadrement"] = divmod(29, 6)
    return tikz(L)


def cours_criteres():
    L = []
    for i, (d, chif) in enumerate(((2, r"$0$, $2$, $4$, $6$ ou $8$"), (5, r"$0$ ou $5$"), (10, r"$0$"))):
        y = -i * .62
        L += _carte(0, y - .25, 2.4, .5, r"divisible par $%d$" % d)
        L.append(_n(2.6, y, r"chiffre des unités : %s" % chif, "west", VERT))
    TRX["cours_criteres"] = ([u for u in range(10) if u % 2 == 0], [u for u in range(10) if u % 5 == 0], [0])
    return tikz(L)


def cours_reste_unite():
    k = .64
    L = [r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (-.3,0) -- (6.9,0);"]
    for i in range(11):
        h = .12 if i in (0, 5, 10) else .06
        L.append(r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(i * k), f(-h), f(i * k), f(h)))
    for i, t_ in ((0, r"$4{,}16$"), (5, r"$4{,}165$"), (10, r"$4{,}17$")):
        L.append(_n(i * k, -.16, t_, "north", "otNavy" if i != 5 else "otMuted"))
    xp = (25 / 6 - 4.16) * 1000 * k
    L.append(r"\draw[%s,line width=2.4pt] (%s,0) -- (%s,0);" % (VERT, f(xp), f(10 * k)))
    L += [r"\fill[%s] (%s,0) circle (2.6pt);" % (ORANGE, f(xp)), _n(xp, .18, r"$4{,}1666\ldots$", "south", ORANGE)]
    L.append(_n(3.2, -.7, r"plus près de $4{,}17$ : $\dfrac{25}{6} \approx 4{,}17$", "north", VERT))
    TRX["cours_reste_unite"] = (round(25 / 6, 2), 25 / 6 - 4.165 > 0)
    return tikz(L)


FIGURES["cours_encadrement"] = cours_encadrement()
FIGURES["cours_criteres"] = cours_criteres()
FIGURES["cours_reste_unite"] = cours_reste_unite()


# ============================================================== ÉNONCÉS (sans la réponse)
def tr3251_enonce():
    L = []
    for i, t in enumerate((r"a) $48$ crayons\\sur $6$ tables", r"b) $48$ crayons\\par boîtes de $6$",
                           r"c) $84$ €\\pour $4$ amis", r"d) ruban de $90$ cm\\morceaux de $15$ cm")):
        r_, c_ = divmod(i, 2)
        L += _carte(c_ * 3.4, -r_ * 1.15, 3.2, .95, t)
    TRX["3251_enonce"] = 4
    return tikz(L)


def tr3256_enonce():
    L = []
    for i, (a, b) in enumerate((("917", "4"), (r"1\,432", "7"), (r"6\,048", "8"))):
        x = i * 2.3
        L += [_n(x + .9, .85, r"$%s$" % a, "east", "otInk"), r"\draw[otNavy,line width=.7pt] (%s,1.15) -- (%s,0);" % (f(x + 1.0), f(x + 1.0)),
              r"\draw[otNavy,line width=.7pt] (%s,.6) -- (%s,.6);" % (f(x + 1.0), f(x + 1.9)), _n(x + 1.12, .85, r"$%s$" % b, "west", "otInk")]
    TRX["3256_enonce"] = 3
    return tikz(L)


def tr3258_enonce():
    w = .6
    L = [_n(-.1, .3, r"$24 \times$", "east", "otNavy"), _n(-.1, -.3, r"résultat", "east", "otMuted")]
    for j in range(9):
        L.append(r"\filldraw[fill=otSky,draw=otNavy!60,line width=.5pt] (%s,0) rectangle (%s,.6);" % (f(j * w), f((j + 1) * w)))
        L.append(_n((j + .5) * w, .3, r"$%d$" % (j + 1), "center", "otNavy"))
        L.append(r"\draw[otNavy!60,line width=.5pt] (%s,-.6) rectangle (%s,0);" % (f(j * w), f((j + 1) * w)))
    TRX["3258_enonce"] = 9
    return tikz(L)


def tr3260_enonce():
    L = [r"\draw[otNavy,line width=.8pt,rounded corners=2pt,fill=white] (0,0) rectangle (2.3,1.9);"]
    for i in range(12):
        r_, c_ = divmod(i, 3)
        L.append(r"\filldraw[fill=otSky,draw=otNavy!60,line width=.4pt] (%s,%s) rectangle (%s,%s);" % (f(.2 + c_ * .7), f(1.5 - r_ * .43), f(.7 + c_ * .7), f(1.8 - r_ * .43)))
    L += [_n(2.6, 1.3, r"une page : $12$ photos", "west", "otNavy"), _n(2.6, .6, r"Maya a $250$ photos", "west", "otNavy")]
    TRX["3260_enonce"] = 12
    return tikz(L)


def tr3262_enonce():
    L = []
    for i, nb in enumerate(("345", "1270", "8006", "735", "4441")):
        x = i * 1.45
        debut = nb[:-1] if len(nb) < 4 else nb[0] + r"\," + nb[1:-1]
        L.append(_n(x + .55, .3, r"$%s\textcolor{otOrange!85!black}{%s}$" % (debut, nb[-1]), "center", "otInk", r",font=\large"))
    L.append(_n(3.5, -.15, r"le chiffre des unités est en orange", "north", "otMuted"))
    TRX["3262_enonce"] = 5
    return tikz(L)


def tr3261_enonce():
    L = [r"\filldraw[fill=otOrange!25,draw=otNavy,line width=.8pt,rounded corners=3pt] (0,0) rectangle (.8,1.4);",
         r"\filldraw[fill=otOrange!25,draw=otNavy,line width=.8pt] (.25,1.4) rectangle (.55,1.7);",
         _n(.4, -.12, r"$1{,}8$ L de jus", "north", "otNavy")]
    for i in range(8):
        x = 1.5 + i * .62
        L.append(r"\draw[otNavy,line width=.7pt] (%s,.9) -- (%s,0) -- (%s,0) -- (%s,.9);" % (f(x), f(x + .06), f(x + .4), f(x + .46)))
    L.append(_n(3.95, -.12, r"$8$ verres", "north", "otNavy"))
    TRX["3261_enonce"] = 8
    return tikz(L)


def tr3267_enonce():
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt,rounded corners=4pt] (0,.25) rectangle (3.4,1.45);"]
    for i in range(5):
        L.append(r"\filldraw[fill=white,draw=otNavy!70,line width=.5pt] (%s,.85) rectangle (%s,1.25);" % (f(.25 + i * .6), f(.7 + i * .6)))
    L += [r"\filldraw[fill=otMuted!50,draw=otNavy] (.7,.25) circle (.2);", r"\filldraw[fill=otMuted!50,draw=otNavy] (2.7,.25) circle (.2);",
          _n(1.7, .52, r"$56$ places", "center", "otNavy"),
          _n(3.7, 1.1, r"$214$ élèves", "west", "otInk"), _n(3.7, .55, r"$18$ accompagnateurs", "west", "otInk")]
    TRX["3267_enonce"] = 214 + 18
    return tikz(L)


def tr3268_enonce():
    L = []
    for i, t in enumerate((r"$84$ salades\\à planter", r"$13{,}5$ kg de tomates\\pour $6$ cagettes", r"$158$ radis\\en bottes de $12$")):
        L += _carte(0, -i * 1.1, 4.0, .95, t, "otGreen!15")
    TRX["3268_enonce"] = 3
    return tikz(L)


def tr3271_enonce():
    L = [r"\draw[otOrange!70,line width=4pt] (1.4,.8) ellipse (1.3 and .7);", r"\fill[otGreen!25] (1.4,.8) ellipse (1.0 and .45);",
         _n(1.4, .8, r"$1$ tour : $400$ m", "center", "otNavy"),
         _n(3.0, 1.2, r"course : $5$ km", "west", "otInk"), _n(3.0, .55, r"$347$ coureurs", "west", "otInk")]
    TRX["3271_enonce"] = 400
    return tikz(L)


for _nom, _fn in (("tr3251_enonce", tr3251_enonce), ("tr3256_enonce", tr3256_enonce), ("tr3258_enonce", tr3258_enonce),
                  ("tr3260_enonce", tr3260_enonce), ("tr3262_enonce", tr3262_enonce), ("tr3261_enonce", tr3261_enonce),
                  ("tr3267_enonce", tr3267_enonce), ("tr3268_enonce", tr3268_enonce), ("tr3271_enonce", tr3271_enonce)):
    FIGURES[_nom] = _fn()


# ============================================================== CORRIGÉS
def tr3253_q4_corrige():
    L = []
    for i in range(6):
        for j in range(6):
            L.append(_jeton(i * .95 + .15 + (j % 3) * .28, .55 + (j // 3) * .28, "otNavy!30"))
        L.append(r"\draw[otNavy!60,line width=.5pt,rounded corners=2pt] (%s,.38) rectangle (%s,.98);" % (f(i * .95), f(i * .95 + .85)))
    for j in range(11):
        c = "otGreen!60" if j < 6 else "otOrange!60"
        L.append(_jeton(j * .3 + .15, -.2, c))
    L.append(_n(0, -.5, r"$6 \times 6 = 36$ ; les $11$ billes restantes contiennent encore $6$ billes", "north west", ORANGE))
    TRX["3253_q4"] = (6 * 6 + 11, 11 >= 6, divmod(47, 6))
    return tikz(L)


def tr3256_q3_corrige():
    k = 4.6 / 1432
    L, x = _blocs([1432], k, y=.75, cols={0: "otSky"})
    L += [_n(x + .1, 1.0, r"$1\,432$", "west", "otNavy")]
    L2, x2 = _blocs([172], k, y=0, cols={0: _OC})
    L += L2 + [_n(x2 + .1, .25, r"$7 \times 24 + 4 = 172$ : bien trop petit", "west", ORANGE)]
    L.append(_n(0, -.2, r"il manque le $0$ du quotient : $7 \times 204 + 4 = 1\,432$", "north west", VERT))
    TRX["3256_q3"] = (7 * 24 + 4, 7 * 204 + 4)
    return tikz(L)


def tr3258_q4_corrige():
    k = 6.0 / 70
    X = lambda v: (v - 6950) * k
    L = [r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (%s,0) -- (%s,0);" % (f(X(6950)), f(X(7022)))]
    for v, t, c, anc in ((6960, r"$58 \times 120 = 6\,960$", VERT, "north"), (7000, r"$7\,000$", "otNavy", "south"),
                         (7018, r"$58 \times 121 = 7\,018$", "otMuted", "north")):
        L += [r"\fill[%s] (%s,0) circle (2.4pt);" % (c, f(X(v))), _n(X(v), -.15 if anc == "north" else .15, t, anc, c)]
    L += [r"\draw[%s,line width=1.3pt] (%s,.08) -- (%s,.08);" % (ORANGE, f(X(6960)), f(X(7000))), _n(X(6980), .45, r"reste $40$", "south", ORANGE)]
    TRX["3258_q4"] = divmod(7000, 58)
    return tikz(L)


def tr3260_q4_corrige():
    k = 6.0 / 500
    L, x = _blocs([60] * 8 + [20], k, cols={8: _OC}, textes={i: r"$1$ h" for i in range(8)})
    L.append(_n(x - 10 * k, .7, r"$20$ min", "south", ORANGE))
    L.append(_n(0, -.15, r"$500 = 60 \times 8 + 20$ : $8$ h $20$ min", "north west", VERT))
    TRX["3260_q4"] = divmod(500, 60)
    return tikz(L)


def tr3262_q4_corrige():
    L = [_n(0, .35, r"élèves par équipe", "west", "otNavy"), _n(0, -.25, r"nombre d'équipes", "west", "otNavy")]
    for j, t in enumerate(range(2, 11)):
        x = 2.9 + j * .6
        ok = 36 % t == 0
        col = VERT if ok else "otMuted!70"
        L.append(_n(x, .35, r"$%d$" % t, "center", col))
        L.append(_n(x, -.25, r"$%d$" % (36 // t) if ok else r"$\times$", "center", col))
    L.append(r"\draw[otNavy!50,line width=.5pt] (0,.05) -- (8.4,.05);")
    TRX["3262_q4"] = [(t, 36 // t) for t in range(2, 11) if 36 % t == 0]
    return tikz(L)


def tr3261_q1_corrige():
    k = 6.0 / 23
    L, x = _blocs([5] * 4 + [3], k, y=.9, cols={4: _OC}, textes={**{i: r"$5$ €" for i in range(4)}, 4: r"$3$ €"})
    k2 = 1.3
    x0 = 2.0
    for j in range(4):
        L.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,0) rectangle (%s,.5);" % (_OC, f(x0 + j * .75 * k2), f(x0 + (j + 1) * .75 * k2)))
        L.append(_n(x0 + (j + .5) * .75 * k2, .25, r"$0{,}75$", "center", "otInk"))
    L += [r"\draw[otOrange,densely dashed,line width=.5pt] (%s,.9) -- (%s,.5);" % (f(20 * k), f(x0)),
          r"\draw[otOrange,densely dashed,line width=.5pt] (%s,.9) -- (%s,.5);" % (f(23 * k), f(x0 + 3 * k2))]
    L.append(_n(x0 - .1, .25, r"$3$ € en $4$", "east", ORANGE))
    L.append(_n(0, -.15, r"chacune : $5$ € $+$ $0{,}75$ € $=$ $5{,}75$ €", "north west", VERT))
    TRX["3261_q1"] = (divmod(23, 4), 23 / 4)
    return tikz(L)


def tr3267_q3_corrige():
    k = 6.2 / 214
    L, x = _blocs([9] * 23 + [7], k, cols={23: _OC})
    L.append(_n(x - 3.5 * k, .7, r"$7$ élèves", "south", ORANGE))
    L.append(_n(0, -.15, r"$214 = 9 \times 23 + 7$ : $23$ groupes pleins, plus $1$ pour les $7$ derniers", "north west", VERT))
    TRX["3267_q3"] = divmod(214, 9)
    return tikz(L)


def tr3268_q2_corrige():
    k = 6.0 / 50
    X = lambda v: (v - 100) * k
    L = [r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (-.2,0) -- (%s,0);" % f(X(153))]
    for v in range(100, 151, 10):
        L += [r"\fill[otNavy] (%s,0) circle (2.2pt);" % f(X(v)), _n(X(v), -.15, r"$%d$" % v, "north", "otNavy")]
    for v in range(105, 151, 7):
        L.append(r"\draw[%s,line width=1.1pt] (%s,.12) -- (%s,.36);" % (ORANGE, f(X(v)), f(X(v))))
    L += [r"\draw[%s,line width=1.3pt] (%s,0) circle (.17);" % (VERT, f(X(140))), _n(X(140), .45, r"$140$", "south", VERT)]
    L.append(_n(0, -.65, r"points : multiples de $10$ ; traits orange : multiples de $7$", "north west", "otMuted"))
    TRX["3268_q2"] = [v for v in range(100, 151) if v % 10 == 0 and v % 7 == 0]
    return tikz(L)


def tr3268_q4_corrige():
    k = 6.0 / 170
    L, x = _blocs([12] * 13 + [2, 10], k, cols={13: _OC, 14: "white"})
    L.append(_n(x - 6 * k, .7, r"manque $10$", "south", ORANGE))
    L.append(_n(0, -.15, r"$158 = 12 \times 13 + 2$ : $13$ bottes ; $12 - 2 = 10$ radis manquent", "north west", VERT))
    TRX["3268_q4"] = (divmod(158, 12), 12 - 158 % 12)
    return tikz(L)


def tr3271_q2_corrige():
    k = 6.0 / 420
    L, x = _blocs([52] * 8 + [4], k, cols={8: _OC}, textes={i: r"$52$" for i in range(8)})
    L.append(_n(x, .7, r"réserve $4$", "south east", ORANGE))
    L.append(_n(0, -.15, r"$420 = 8 \times 52 + 4$", "north west", VERT))
    TRX["3271_q2"] = divmod(420, 8)
    return tikz(L)


def tr3271_q5_corrige():
    L = [_n(0, .35, r"coureurs par équipe", "west", "otNavy"), _n(0, -.25, r"équipes", "west", "otNavy")]
    for j, t in enumerate((3, 4, 5, 6)):
        x = 3.2 + j * 1.0
        q, r = divmod(45, t)
        col = VERT if r == 0 else ORANGE
        L.append(_n(x, .35, r"$%d$" % t, "center", col))
        L.append(_n(x, -.25, r"$%d$" % q if r == 0 else r"reste $%d$" % r, "center", col))
    L.append(r"\draw[otNavy!50,line width=.5pt] (0,.05) -- (7.0,.05);")
    TRX["3271_q5"] = [(t, 45 // t) for t in (3, 4, 5, 6) if 45 % t == 0]
    return tikz(L)


for _nom, _fn in (("tr3253_q4_corrige", tr3253_q4_corrige), ("tr3256_q3_corrige", tr3256_q3_corrige),
                  ("tr3258_q4_corrige", tr3258_q4_corrige), ("tr3260_q4_corrige", tr3260_q4_corrige),
                  ("tr3262_q4_corrige", tr3262_q4_corrige), ("tr3261_q1_corrige", tr3261_q1_corrige),
                  ("tr3267_q3_corrige", tr3267_q3_corrige), ("tr3268_q2_corrige", tr3268_q2_corrige),
                  ("tr3268_q4_corrige", tr3268_q4_corrige), ("tr3271_q2_corrige", tr3271_q2_corrige),
                  ("tr3271_q5_corrige", tr3271_q5_corrige)):
    FIGURES[_nom] = _fn()
