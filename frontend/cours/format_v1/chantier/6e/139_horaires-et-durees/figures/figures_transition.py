# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (outils frise(), horloge(),
chaine_unites(), hm(), horaire(), duree(), f() du chapitre). Les frises ajoutées ne sont PAS dans FRISES (contrôles
propres à verif_139) : leurs étiquettes sont calculées par horaire() / duree() et recontrôlées dans
verif_transition_139.py (TRX)."""
TRX = {}
_V = "otGreenDark"
_O = "otOrange!85!black"


def _n(x, y, t, anc="center", col="otInk", extra=""):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt%s] at (%s,%s) {%s};" % (anc, col, extra, f(x), f(y), t)


def _ajout(code, lignes):
    return code.replace(r"\end{tikzpicture}", "\n".join(lignes) + "\n" + r"\end{tikzpicture}")


def _fig(L):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]"] + L + [r"\end{tikzpicture}"])


def _blocs(valeurs, k, x0=0.0, y=0.0, h=.5, cols=None, textes=None, trait="otNavy"):
    L, x = [], x0
    for i, v_ in enumerate(valeurs):
        c = (cols or {}).get(i, "otGreen!25")
        w = v_ * k
        L.append(r"\filldraw[fill=%s,draw=%s,line width=.6pt] (%s,%s) rectangle (%s,%s);" % (c, trait, f(x), f(y), f(x + w), f(y + h)))
        if textes and textes.get(i):
            L.append(_n(x + w / 2, y + h / 2, textes[i], "center", "otInk"))
        x += w
    return L, x


def _carte(x, y, w, h, texte, fond="otSky", col="otNavy"):
    return [r"\filldraw[fill=%s,draw=otNavy,line width=.7pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (fond, f(x), f(y), f(x + w), f(y + h)),
            _n(x + w / 2, y + h / 2, texte, "center", col, ",align=center")]


# ============================================================== COURS
def cours_horaire_duree():
    code = frise([(hm(8, 15), "main"), (hm(9, 25), "main")], [(hm(8, 15), hm(9, 25), "V", "durée : " + duree(hm(9, 25) - hm(8, 15)))],
                 largeur=4.5, mini=1.4)
    TRX["cours_horaire_duree"] = duree(hm(9, 25) - hm(8, 15))
    return _ajout(code, [_n(-.45, -1.15, r"un horaire : un instant (un point) ; une durée : un intervalle", "north west", "otNavy")])


def cours_reculer():
    pts = [(hm(11, 45), "res"), (hm(12, 5), "aux"), (hm(14, 5), "main")]
    et = [(hm(11, 45), hm(12, 5), "Vg"), (hm(12, 5), hm(14, 5), "Vg")]
    TRX["cours_reculer"] = (horaire(hm(14, 5) - (2 * 60 + 20)), duree(hm(14, 5) - hm(11, 45)))
    return frise(pts, et, total=(hm(11, 45), hm(14, 5), "on a retiré " + duree(hm(14, 5) - hm(11, 45))), largeur=5.5, mini=1.6)


def cours_addition():
    w, h = 1.15, .52
    rangs = [("", ("1", "47", "35"), "otInk"), ("+", ("2", "28", "50"), "otInk"), ("=", ("3", "75", "85"), _O),
             ("", ("4", "16", "25"), _V)]
    L = []
    for c, t in enumerate(("h", "min", "s")):
        L.append(_n((c + .5) * w, .3, t, "center", "otNavy"))
    for r, (sg, vals, col) in enumerate(rangs):
        y = -r * h
        L.append(_n(-.15, y - h / 2, sg, "east", "otNavy"))
        for c, v_ in enumerate(vals):
            L.append(_n((c + .5) * w, y - h / 2, "$%s$" % v_, "center", col))
    L.append(r"\draw[otNavy,line width=.7pt] (0,0) rectangle (%s,%s);" % (f(3 * w), f(-4 * h)))
    for c in (1, 2):
        L.append(r"\draw[otNavy,line width=.5pt] (%s,0) -- (%s,%s);" % (f(c * w), f(c * w), f(-4 * h)))
    L.append(r"\draw[otNavy,line width=.9pt] (0,%s) -- (%s,%s);" % (f(-2 * h), f(3 * w), f(-2 * h)))
    L.append(r"\draw[otNavy,line width=.5pt] (0,%s) -- (%s,%s);" % (f(-3 * h), f(3 * w), f(-3 * h)))
    L.append(_n(3 * w + .2, -2.5 * h, r"$85$ s $= 1$ min $25$ s", "west", _O))
    L.append(_n(3 * w + .2, -3.5 * h, r"$76$ min $= 1$ h $16$ min", "west", _V))
    TRX["cours_addition"] = divmod(divmod(85, 60)[0] + 75, 60) + (85 % 60,)
    return _fig(L)


def _paquets(total, base, k, lab, unite, titre):
    q, r = divmod(total, base)
    L, x = _blocs([base] * q + ([r] if r else []), k, cols={q: "otOrange!25"} if r else None,
                  textes={i: lab for i in range(q)})
    L.append(_n(x / 2, .62, titre, "south", "otNavy"))
    if r:
        L.append(_n(x + .1, .25, r"$%d$ %s" % (r, unite), "west", _O))
    return L, q, r


def cours_410():
    L, q, r = _paquets(410, 60, .015, r"$60$", "min", r"$410$ min : des paquets de $60$ min")
    L.append(_n(0, -.15, r"$410 = 60 \times %d + %d$ : $%d$ h $%d$ min" % (q, r, q, r), "north west", "otNavy"))
    TRX["cours_410"] = (q, r)
    return _fig(L)


def cours_jours():
    L, q, r = _paquets(100, 24, .055, r"$24$ h", "h", r"$100$ h : des paquets de $24$ h")
    L.append(_n(0, -.15, r"$100 = 24 \times %d + %d$ : $%d$ jours $%d$ h" % (q, r, q, r), "north west", "otNavy"))
    TRX["cours_jours"] = (q, r)
    return _fig(L)


def cours_secondes():
    k = .0012
    h_, reste = divmod(5000, 3600)
    mi, s = divmod(reste, 60)
    L, x = _blocs([3600, 60 * mi, s], k, cols={0: "otSky", 1: "otGreen!25", 2: "otOrange!45"},
                  textes={0: r"$3\,600$ s $= 1$ h", 1: r"$%d$ min" % mi})
    L.append(_n(x, .62, r"$%d$ s" % s, "south east", _O))
    L.append(_n(0, -.15, r"$5\,000 - 3\,600 = 1\,400$ ; $1\,400 = 60 \times %d + %d$" % (mi, s), "north west", "otNavy"))
    L.append(_n(0, -.65, r"$5\,000$ s $=$ $1$ h $%d$ min $%d$ s" % (mi, s), "north west", "otNavy"))
    TRX["cours_secondes"] = (h_, mi, s)
    return _fig(L)


FIGURES["cours_horaire_duree"] = cours_horaire_duree()
FIGURES["cours_reculer"] = cours_reculer()
FIGURES["cours_addition"] = cours_addition()
FIGURES["cours_410"] = cours_410()
FIGURES["cours_jours"] = cours_jours()
FIGURES["cours_secondes"] = cours_secondes()


# ============================================================== ÉNONCÉS (données seules)
def tr3419_enonce():
    L = [horloge(0, 0, couleur="otNavy", trotteuse=False, r=1.1)]
    x0 = 1.8
    L += [r"\filldraw[fill=white,draw=otNavy,line width=.9pt,rounded corners=2pt] (%s,-1.1) rectangle (%s,1.1);" % (f(x0), f(x0 + 2.6)),
          r"\fill[otOrange!35] (%s,.65) rectangle (%s,1.1);" % (f(x0), f(x0 + 2.6)),
          _n(x0 + 1.3, .875, r"$2028$", "center", "otNavy")]
    for i in range(1, 7):
        L.append(r"\draw[otNavy!45,line width=.5pt] (%s,-1.1) -- (%s,.65);" % (f(x0 + i * 2.6 / 7), f(x0 + i * 2.6 / 7)))
    for j in range(1, 5):
        L.append(r"\draw[otNavy!45,line width=.5pt] (%s,%s) -- (%s,%s);" % (f(x0), f(-1.1 + j * 1.75 / 5), f(x0 + 2.6), f(-1.1 + j * 1.75 / 5)))
    TRX["3419_enonce"] = 2
    return _fig(L)


def tr3428_enonce():
    TRX["3428_enonce"] = 135
    return frise([(hm(20, 35), "main"), (hm(22, 50), "main", "?")], [(hm(20, 35), hm(22, 50), "Q", "film : $135$ min")], largeur=4.5, mini=1.4)


def tr3429_enonce():
    k = .045
    L = []
    for i, (nom, s) in enumerate((("nageur 1", 72), ("nageur 2", 85), ("nageur 3", 58), ("nageur 4", 99))):
        y = -i * .6
        L.append(_n(-.15, y + .2, nom, "east", "otNavy"))
        L += _blocs([s], k, y=y, h=.4, cols={0: "otSky"})[0]
        m_, s_ = divmod(s, 60)
        L.append(_n(s * k + .12, y + .2, (r"$%d$ min $%d$ s" % (m_, s_)) if m_ else (r"$%d$ s" % s_), "west"))
    TRX["3429_enonce"] = [72, 85, 58, 99]
    return _fig(L)


def tr3432_enonce():
    L = []
    for i, u in enumerate(("semaines", "jours", "heures", "minutes", "secondes")):
        L += _carte(i * 1.75, 0, 1.55, .55, u, "otSky", "otNavy")
    TRX["3432_enonce"] = 5
    return _fig(L)


def tr3426_enonce():
    L = [r"\filldraw[fill=white,draw=otNavy,line width=1.1pt,rounded corners=6pt] (0,0) rectangle (3.0,2.2);",
         r"\draw[otNavy,line width=.6pt] (0,1.6) -- (3.0,1.6);",
         _n(1.5, 1.9, "Itinéraire", "center", "otNavy"),
         _n(1.5, 1.05, r"durée : $1{,}3$ h", "center", "otNavy", r",font=\large"),
         r"\fill[otNavy!50] (1.2,.25) rectangle (1.8,.35);"]
    TRX["3426_enonce"] = "1,3"
    return _fig(L)


def tr3433_enonce():
    L = [r"\draw[otNavy,line width=1.6pt] (0,0) -- (6.3,0);"]
    for i, g in enumerate(("Tours", "Amboise", "Blois", "Orléans")):
        x = i * 2.1
        L += [r"\filldraw[fill=white,draw=otNavy,line width=1.2pt] (%s,0) circle (.12);" % f(x), _n(x, -.2, g, "north", "otNavy")]
    L.append(_n(3.15, .2, "ligne TER", "south", "otMuted"))
    TRX["3433_enonce"] = 4
    return _fig(L)


def tr3436_enonce():
    L = [horloge(0, 0, 8, 25, None, couleur="otNavy", trotteuse=False, r=1.0),
         horloge(3.0, 0, 4, 35, None, couleur="otNavy", trotteuse=False, r=1.0),
         _n(0, -1.2, r"arrivée : $8$ h $25$", "north", "otNavy"), _n(3.0, -1.2, r"sortie : $16$ h $35$", "north", "otNavy")]
    TRX["3436_enonce"] = (hm(8, 25), hm(16, 35))
    return _fig(L)


def tr3439_enonce():
    L = [r"\draw[otNavy,line width=1.4pt] (0,0) -- (5.2,0);",
         r"\filldraw[fill=white,draw=otNavy,line width=1.2pt] (0,0) circle (.13);",
         r"\filldraw[fill=white,draw=otNavy,line width=1.2pt] (5.2,0) circle (.13);",
         _n(0, -.2, "Mairie", "north", "otNavy"), _n(5.2, -.2, "Musée", "north", "otNavy"),
         r"\filldraw[fill=otOrange!40,draw=otNavy,line width=.8pt,rounded corners=3pt] (1.9,.25) rectangle (3.3,.85);",
         r"\filldraw[fill=white,draw=otNavy,line width=.5pt] (2.05,.5) rectangle (2.45,.75) (2.6,.5) rectangle (3.0,.75);",
         r"\filldraw[fill=otNavy] (2.2,.25) circle (.1) (3.0,.25) circle (.1);",
         _n(2.6, .95, "ligne 7", "south", "otNavy"), _n(-.2, -.65, r"$13$ h $48$ : Mia attend", "north west", "otNavy")]
    TRX["3439_enonce"] = hm(13, 48)
    return _fig(L)


for _nom, _fn in (("tr3419_enonce", tr3419_enonce), ("tr3428_enonce", tr3428_enonce), ("tr3429_enonce", tr3429_enonce),
                  ("tr3432_enonce", tr3432_enonce), ("tr3426_enonce", tr3426_enonce), ("tr3433_enonce", tr3433_enonce),
                  ("tr3436_enonce", tr3436_enonce), ("tr3439_enonce", tr3439_enonce)):
    FIGURES[_nom] = _fn()


# ============================================================== CORRIGÉS
def tr3421_q2_corrige():
    L = [r"\filldraw[fill=otGreen!12,draw=otNavy,line width=1pt,rounded corners=4pt] (0,0) rectangle (3.4,1.1);",
         _n(1.7, .55, r"16:05:30", "center", "otGreenDark", r",font=\Large\ttfamily"),
         _n(1.7, -.15, r"après-midi : $4 + 12 = 16$ h", "north", _V)]
    TRX["3421_q2"] = 4 + 12
    return _fig(L)


def tr3419_q4_corrige():
    w, h = .5, .42
    L = []
    for c, jn in enumerate("LMMJVSD"):
        L.append(_n((c + .5) * w, .2, jn, "center", "otNavy"))
    for d in range(29):
        pos = d + 1   # le 1er février 2028 est un mardi (colonne 1)
        r, c = divmod(pos, 7)
        x, y = c * w, -r * h
        fond = "otGreen!45" if d == 28 else "otSky"
        L.append(r"\filldraw[fill=%s,draw=otNavy!50,line width=.4pt] (%s,%s) rectangle (%s,%s);" % (fond, f(x), f(y), f(x + w), f(y - h)))
        L.append(_n(x + w / 2, y - h / 2, "$%d$" % (d + 1), "center", "otInk"))
    L.append(_n(7 * w + .2, -1.0, r"février $2028$ : $29$ jours", "west", _V))
    L.append(_n(7 * w + .2, -1.5, r"$2028$ : $365 + 1 = 366$ jours", "west", _V))
    TRX["3419_q4"] = (29, 365 + 1)
    return _fig(L)


def tr3423_q1_corrige():
    pts = [(hm(13, 35), "main"), (hm(14), "aux"), (hm(14, 20), "main")]
    et = [(hm(13, 35), hm(14), "V"), (hm(14), hm(14, 20), "V")]
    TRX["3423_q1"] = duree(hm(14, 20) - hm(13, 35))
    return frise(pts, et, total=(hm(13, 35), hm(14, 20)), largeur=4.5, mini=1.6)


def tr3423_q4_corrige():
    pts = [(0, "main", r"10 h 59 min\\40 s"), (20, "aux", "11 h"), (85, "main", r"11 h 01 min\\05 s")]
    et = [(0, 20, "V", "20 s"), (20, 85, "V", "1 min 05 s")]
    TRX["3423_q4"] = (85, divmod(85, 60))
    return frise(pts, et, total=(0, 85, "total : 1 min 25 s, soit 85 s"), largeur=5.5, mini=2.0)


def tr3428_q1_corrige():
    pts = [(hm(20, 35), "main"), (hm(21), "aux"), (hm(22), "aux"), (hm(22, 50), "res")]
    et = [(hm(20, 35), hm(21), "V"), (hm(21), hm(22), "V"), (hm(22), hm(22, 50), "V")]
    TRX["3428_q1"] = (horaire(hm(20, 35) + 135), duree(135))
    return frise(pts, et, total=(hm(20, 35), hm(22, 50), "135 min = " + duree(135)), largeur=5.5, mini=1.5)


def tr3428_q4_corrige():
    pts = [(hm(14, 25), "res"), (hm(15, 10), "aux"), (hm(16, 30), "main")]
    et = [(hm(14, 25), hm(15, 10), "Vg", "four : 45 min"), (hm(15, 10), hm(16, 30), "Vg", "refroidir : " + duree(80))]
    TRX["3428_q4"] = horaire(hm(16, 30) - 80 - 45)
    return frise(pts, et, total=(hm(14, 25), hm(16, 30), "on a retiré " + duree(125)), largeur=5.5, mini=2.2)


def tr3429_q1_corrige():
    L, x = _blocs([60, 25], .05, cols={0: "otGreen!35", 1: "otOrange!30"}, textes={0: r"$60$ min $= 1$ h", 1: r"$25$"})
    L.append(_n(x / 2, .62, r"$85$ min", "south", "otNavy"))
    L.append(_n(0, -.15, r"$3$ h $85$ min $=$ $3$ h $+$ $1$ h $25$ min $=$ $4$ h $25$ min", "north west", _V))
    TRX["3429_q1"] = divmod(85, 60)
    return _fig(L)


def tr3429_q5_corrige():
    k = .018
    L = [_n(-.15, .95, "équipe", "east", "otNavy"), _n(-.15, .25, "record", "east", "otNavy")]
    L += _blocs([314], k, y=.75, h=.4, cols={0: "otGreen!30"})[0]
    L += _blocs([297], k, y=.05, h=.4, cols={0: "otSky"})[0]
    L.append(r"\draw[%s,line width=.7pt,dash pattern=on 2.5pt off 1.5pt] (%s,.05) rectangle (%s,.45);" % (_O, f(297 * k), f(314 * k)))
    L += [_n(314 * k + .12, .95, r"$5$ min $14$ s", "west"), _n(314 * k + .12, .25, r"$4$ min $57$ s", "west"),
          _n(0, -.15, r"écart : $314 - 297 = 17$ s ; le record n'est pas battu", "north west", _O)]
    TRX["3429_q5"] = (314 - 297, 72 + 85 + 58 + 99)
    return _fig(L)


def tr3432_q4_corrige():
    k = .0006
    q1, r1 = divmod(10000, 3600)
    q2, r2 = divmod(r1, 60)
    L, x = _blocs([3600] * q1 + [60 * q2, r2], k, cols={q1: "otGreen!25", q1 + 1: "otOrange!45"},
                  textes={0: r"$1$ h", 1: r"$1$ h", q1: r"$%d$ min" % q2})
    L.append(_n(x, .62, r"$%d$ s" % r2, "south east", _O))
    m1 = (r"%d\,%03d" % divmod(r1, 1000)) if r1 >= 1000 else str(r1)
    L.append(_n(0, -.15, r"$10\,000 = 3\,600 \times %d + %s$ ; $%s = 60 \times %d + %d$" % (q1, m1, m1, q2, r2), "north west", "otNavy"))
    L.append(_n(0, -.65, r"$10\,000$ s $= %d$ h $%d$ min $%d$ s" % (q1, q2, r2), "north west", _V))
    TRX["3432_q4"] = (q1, q2, r2)
    return _fig(L)


def tr3432_q5_corrige():
    k = .012
    j, hr = divmod(500, 24)
    sem, jr = divmod(j, 7)
    L, x = _blocs([168] * sem + [24 * jr, hr], k, cols={sem: "otGreen!25", sem + 1: "otOrange!45"},
                  textes={0: "1 semaine", 1: "1 semaine", sem: "%d jours" % jr})
    L.append(_n(x, .62, r"$%d$ h" % hr, "south east", _O))
    L.append(_n(0, -.15, r"$500 = 24 \times %d + %d$ ; $%d = 7 \times %d + %d$" % (j, hr, j, sem, jr), "north west", "otNavy"))
    TRX["3432_q5"] = (sem, jr, hr)
    return _fig(L)


def tr3426_q5_corrige():
    k = .4
    X = lambda m: (m - 80) * k
    L = [r"\draw[otNavy,line width=.7pt,-{Stealth[length=2mm]}] (-.2,0) -- (%s,0);" % f(X(92) + .35)]
    for m in range(80, 93):
        h = .13 if m % 5 == 0 else .07
        L.append(r"\draw[otNavy,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(X(m)), f(-h), f(X(m)), f(h)))
    for m in (80, 85, 90):
        L.append(_n(X(m), -.17, r"$%d$" % m, "north", "otNavy"))
    for m, t, y, anc in ((84, r"$1{,}4$ h", .62, "south east"), (85, r"$85$ min", .2, "south west"), (90, r"$1$ h $30$", .2, "south")):
        L += [r"\fill[%s] (%s,0) circle (2.5pt);" % (_V, f(X(m))), _n(X(m), y, t, anc, _V)]
    L.append(r"\draw[%s,line width=.5pt] (%s,.1) -- (%s,.6);" % (_V, f(X(84)), f(X(84) - .02)))
    L.append(_n(X(92) + .45, -.15, "min", "north", "otNavy"))
    L.append(_n(0, -.75, r"$1{,}4$ h $= 84$ min : $84 < 85 < 90$", "north west", _V))
    TRX["3426_q5"] = (round(1.4 * 60), 85, 90)
    return _fig(L)


def tr3433_q3_corrige():
    pts = [(hm(8, 31), "main"), (hm(9), "aux"), (hm(9, 22), "main")]
    et = [(hm(8, 31), hm(9), "V"), (hm(9), hm(9, 22), "V")]
    TRX["3433_q3"] = duree(hm(9, 22) - hm(8, 31))
    return frise(pts, et, total=(hm(8, 31), hm(9, 22)), largeur=4.5, mini=1.6)


def tr3436_q2_corrige():
    L, q, r = _paquets(7 * 55, 60, .015, r"$60$", "min", r"$7 \times 55 = 385$ min")
    L.append(_n(0, -.15, r"$385 = 60 \times %d + %d$ : $%d$ h $%d$ min" % (q, r, q, r), "north west", _V))
    TRX["3436_q2"] = (q, r)
    return _fig(L)


def tr3436_q4_corrige():
    k = .004
    L = [_n(-.15, .95, "26 h", "east", "otNavy"), _n(-.15, .25, "cours", "east", "otNavy")]
    L += _blocs([26 * 60], k, y=.75, h=.4, cols={0: "otSky"}, textes={0: r"$26 \times 60 = 1\,560$ min"})[0]
    L += _blocs([26 * 55], k, y=.05, h=.4, cols={0: "otGreen!30"}, textes={0: r"$26 \times 55 = 1\,430$ min"})[0]
    L.append(r"\draw[%s,line width=.7pt,dash pattern=on 2.5pt off 1.5pt] (%s,.05) rectangle (%s,.45);" % (_O, f(1430 * k), f(1560 * k)))
    L.append(_n(0, -.15, r"écart : $1\,560 - 1\,430 = 130$ min $=$ $2$ h $10$ min", "north west", _O))
    TRX["3436_q4"] = (26 * 55, 26 * 60 - 26 * 55, divmod(26 * 60 - 26 * 55, 60))
    return _fig(L)


def tr3439_q2_corrige():
    pts = [(hm(13, 48), "main", r"13 h 48\\Mia"), (hm(13, 56), "alerte", r"13 h 56\\bus 703"),
           (hm(14), "main", r"14 h\\Noé"), (hm(14, 11), "res", r"14 h 11\\bus 705")]
    et = [(hm(13, 48), hm(14), "V", "12 min")]
    TRX["3439_q2"] = (horaire(hm(13, 48) + 12), hm(13, 56) < hm(14) <= hm(14, 11))
    return frise(pts, et, largeur=6.0, mini=1.7)


for _nom, _fn in (("tr3421_q2_corrige", tr3421_q2_corrige), ("tr3419_q4_corrige", tr3419_q4_corrige),
                  ("tr3423_q1_corrige", tr3423_q1_corrige), ("tr3423_q4_corrige", tr3423_q4_corrige),
                  ("tr3428_q1_corrige", tr3428_q1_corrige), ("tr3428_q4_corrige", tr3428_q4_corrige),
                  ("tr3429_q1_corrige", tr3429_q1_corrige), ("tr3429_q5_corrige", tr3429_q5_corrige),
                  ("tr3432_q4_corrige", tr3432_q4_corrige), ("tr3432_q5_corrige", tr3432_q5_corrige),
                  ("tr3426_q5_corrige", tr3426_q5_corrige), ("tr3433_q3_corrige", tr3433_q3_corrige),
                  ("tr3436_q2_corrige", tr3436_q2_corrige), ("tr3436_q4_corrige", tr3436_q4_corrige),
                  ("tr3439_q2_corrige", tr3439_q2_corrige)):
    FIGURES[_nom] = _fn()
FIGURES["tr3419_q2_corrige"] = chaine_unites()
TRX["3419_q2"] = (60, 60, 24, 7)
