# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (outils f(), VERT, ORANGE,
SKY du chapitre). Les quadrillages et les rectangles sont à l'échelle ; les nombres sont recalculés en fractions
exactes dans TRX et recontrôlés par verif_transition_137.py."""
from fractions import Fraction as Fr

TRX = {}
_VC = "otGreen!30"
_OC = "otOrange!28"
_NC = "otSky"


def D_(s):
    return Fr(str(s).replace(",", "."))


def _fig(L, s=1.0):
    return "\n".join([r"\begin{tikzpicture}[x=%scm,y=%scm,line cap=round,line join=round]" % (f(s), f(s))] + L
                     + [r"\end{tikzpicture}"])


def _n(x, y, t, anc="center", col="otInk", extra=""):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt%s] at (%s,%s) {%s};" % (anc, col, extra, f(x), f(y), t)


def _carte(x, y, w, h, texte, fond="white", col="otInk"):
    return [r"\filldraw[fill=%s,draw=otNavy,line width=.7pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (fond, f(x), f(y), f(x + w), f(y + h)),
            _n(x + w / 2, y + h / 2, texte, "center", col, ",align=center")]


def _fl(x1, y1, x2, y2, col="otNavy", lab=None, dessous=False):
    L = [r"\draw[%s,line width=.8pt,-{Stealth[length=2mm]}] (%s,%s) -- (%s,%s);" % (col, f(x1), f(y1), f(x2), f(y2))]
    if lab:
        L.append(_n((x1 + x2) / 2, (min(y1, y2) - .08) if dessous else (max(y1, y2) + .08), lab, "north" if dessous else "south", col))
    return L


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


def _barres(lignes, k):
    L = []
    for i, (nom, v_, t, c) in enumerate(lignes):
        y = -i * .6
        L.append(_n(-.15, y + .2, nom, "east", "otNavy"))
        L += _blocs([v_], k, y=y, h=.4, cols={0: c})[0]
        L.append(_n(float(v_) * k + .12, y + .2, t, "west", "otInk"))
    return L


def _grille(x0, y0, nx, ny, s, fond=_NC, trait="otNavy!30", bord="otNavy"):
    """Rectangle quadrillé de nx × ny carreaux de s cm, coin en (x0, y0) (en cm)."""
    L = [r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (fond, f(x0), f(y0), f(x0 + nx * s), f(y0 + ny * s))]
    for i in range(1, nx):
        L.append(r"\draw[%s,line width=.4pt] (%s,%s) -- (%s,%s);" % (trait, f(x0 + i * s), f(y0), f(x0 + i * s), f(y0 + ny * s)))
    for j in range(1, ny):
        L.append(r"\draw[%s,line width=.4pt] (%s,%s) -- (%s,%s);" % (trait, f(x0), f(y0 + j * s), f(x0 + nx * s), f(y0 + j * s)))
    L.append(r"\draw[%s,line width=1.1pt] (%s,%s) rectangle (%s,%s);" % (bord, f(x0), f(y0), f(x0 + nx * s), f(y0 + ny * s)))
    return L


# ============================================================== COURS
def cours_reperes_aires():
    L = []
    for i, (u, t) in enumerate((("mm²", "la tête d'une punaise"), ("cm²", r"un ticket de métro : environ $20$ cm²"),
                                ("dm²", r"une feuille A4 : environ $6$ dm²"), ("m²", r"une chambre : environ $12$ m²"),
                                ("km²", "une ville : des dizaines de km²"))):
        y = -i * .65
        L += _carte(0, y, 1.2, .48, u, "otSky", "otNavy")
        L.append(_n(1.4, y + .24, t, "west", "otInk"))
    TRX["cours_reperes_aires"] = 5
    return _fig(L)


def cours_conversion():
    L = []
    for i, u in enumerate(("m²", "dm²", "cm²")):
        L += _carte(i * 2.7, 0, 1.1, .55, u, "otSky", "otNavy")
    for i in range(2):
        x1, x2 = i * 2.7 + 1.2, i * 2.7 + 2.6
        L += _fl(x1, .42, x2, .42, "otNavy", r"$\times 100$")
        L += _fl(x2, .13, x1, .13, ORANGE, r"$\div 100$", dessous=True)
    L.append(_n(0, -.75, "vers une unité plus petite : on multiplie par $100$", "north west", "otNavy"))
    TRX["cours_conversion"] = 100 * 100
    return _fig(L)


def cours_etagere():
    s = .25
    L = _grille(0, 0, 20, 4, s)
    L += [_n(10 * s, -.12, r"$20$ dm (soit $2$ m)", "north", "otNavy"), _n(20 * s + .12, 2 * s, r"$4$ dm (soit $40$ cm)", "west", "otNavy"),
          _n(0, -.65, r"$20 \times 4 = 80$ dm², soit $0{,}8$ m²", "north west", "otNavy")]
    TRX["cours_etagere"] = (20 * 4, Fr(80, 100))
    return _fig(L)


def cours_largeur():
    s = .42
    L = _grille(0, 0, 8, 4, s)
    L += [_n(4 * s, -.12, r"$8$ m", "north", "otNavy"), _n(8 * s + .12, 2 * s, r"largeur : $4$ m", "west", ORANGE),
          _n(0, -.65, r"$8 \times 4 = 32$ : $4$ rangées de $8$ m²", "north west", "otNavy")]
    TRX["cours_largeur"] = Fr(32, 8)
    return _fig(L)


FIGURES["cours_reperes_aires"] = cours_reperes_aires()
FIGURES["cours_conversion"] = cours_conversion()
FIGURES["cours_etagere"] = cours_etagere()
FIGURES["cours_largeur"] = cours_largeur()


# ============================================================== CORRIGÉS
def tr3398_q4_corrige():
    s = .5
    A = [(0, 0), (4, 0), (4, 2), (0, 2)]
    B = [(6, 0), (10, 0), (9, 2), (5, 2)]
    pts = lambda P_: " -- ".join("(%s,%s)" % (f(x * s), f(y * s)) for x, y in P_)
    L = [r"\fill[%s] %s -- cycle;" % (_NC, pts(A)), r"\fill[%s] %s -- cycle;" % (_VC, pts([(0, 0), (1, 0), (0, 2)])),
         r"\fill[%s] %s -- cycle;" % (_NC, pts(B)), r"\fill[%s] %s -- cycle;" % (_VC, pts([(9, 0), (10, 0), (9, 2)]))]
    L.append(r"\draw[otNavy!30,line width=.4pt,step=%s] (0,0) grid (%s,%s);" % (f(s), f(10 * s), f(2 * s)))
    L += [r"\draw[otNavy,line width=1.1pt] %s -- cycle;" % pts(A), r"\draw[otNavy,line width=1.1pt] %s -- cycle;" % pts(B),
          r"\draw[%s,line width=1pt,dash pattern=on 3pt off 2pt] %s;" % (VERT, pts([(1, 0), (0, 2)])),
          r"\draw[%s,line width=1pt,dash pattern=on 3pt off 2pt] %s;" % (VERT, pts([(9, 0), (9, 2)]))]
    L += [_n(2 * s, -.12, r"$A$ : $8$ carreaux", "north", "otNavy"), _n(7.5 * s, -.12, r"$B$ : $8$ carreaux", "north", "otNavy"),
          _n(0, -.65, r"$B$ est plus longue, mais a la même aire que $A$", "north west", VERT)]
    TRX["3398_q4"] = (4 * 2, 4 * 2)
    return _fig(L)


def tr3399_q5_corrige():
    L = _barres([(r"$B$", 5, r"$5$ cm²", _VC), (r"$C$", 6, r"$6$ cm²", _NC), (r"$D$", 6, r"$6$ cm²", _NC), (r"$A$", 7, r"$7$ cm²", _VC)], .6)
    L.append(_n(-.5, -2.55, r"$B < C = D < A$ : $C$ et $D$ ont la même aire", "north west", VERT))
    TRX["3399_q5"] = sorted([7, 5, 6, 6])
    return _fig(L)


def tr3402_q4_corrige():
    s = .4
    L = [r"\filldraw[fill=%s,draw=otNavy,line width=.8pt] (0,0) -- (%s,0) -- (0,%s) -- cycle;" % (_VC, f(s), f(s)),
         r"\filldraw[fill=%s,draw=otNavy,line width=.8pt] (1.3,0) rectangle (%s,%s);" % (_VC, f(1.3 + s), f(s)),
         r"\filldraw[fill=%s,draw=otNavy,line width=.8pt] (2.6,0) rectangle (%s,%s);" % (_VC, f(2.6 + 2 * s), f(s)),
         r"\filldraw[fill=%s,draw=otNavy,line width=.8pt] (4.3,0) rectangle (%s,%s);" % (_VC, f(4.3 + 2 * s), f(2 * s))]
    for x, t in ((s / 2, r"$t$ : $24$"), (1.3 + s / 2, r"$u$ : $12$"), (2.6 + s, r"$v$ : $6$"), (4.3 + s, r"$w$ : $3$")):
        L.append(_n(x, -.12, t, "north", "otNavy"))
    L += _fl(0, -.75, 5.1, -.75, "otMuted", None)
    L += [_n(2.55, -.83, "unité de plus en plus grande : nombre de plus en plus petit", "north", VERT)]
    TRX["3402_q4"] = [24, 12, 6, 3]
    return _fig(L)


def tr3402_q5_corrige():
    s = .35
    L = []
    for r_ in range(3):
        for c in range(3):
            x, y = c * 2 * s, r_ * s
            L += [r"\filldraw[fill=%s,draw=otNavy,line width=1pt] (%s,%s) rectangle (%s,%s);" % (_VC, f(x), f(y), f(x + 2 * s), f(y + s)),
                  r"\draw[otNavy,line width=.5pt,dash pattern=on 2pt off 1.5pt] (%s,%s) -- (%s,%s);" % (f(x + s), f(y), f(x + s), f(y + s))]
    L += [_n(6 * s + .2, 1.5 * s, r"$9$ dominos", "west", "otNavy"),
          _n(0, -.15, r"$9 \times 2 = 18$ carreaux $u$", "north west", VERT)]
    TRX["3402_q5"] = 9 * 2
    return _fig(L)


def tr3401_q1_corrige():
    L = []
    for i, (t, u) in enumerate((("un timbre-poste", "cm²"), ("l'écran d'une tablette", "dm²"), ("un terrain de football", "m²"),
                                ("la ville de Paris", "km²"), ("une tête d'épingle", "mm²"))):
        y = -i * .65
        L.append(_n(4.2, y + .24, t, "east", "otInk"))
        L += _carte(4.4, y, 1.1, .48, u, _VC, VERT)
    TRX["3401_q1"] = 5
    return _fig(L)


def tr3401_q3_corrige():
    L = _carte(0, .9, 1.6, .55, r"$4$ dm²") + _carte(3.2, .9, 1.8, .55, r"$400$ cm²", _VC)
    L += _fl(1.7, 1.175, 3.1, 1.175, "otNavy", r"$\times 100$")
    L += _carte(0, 0, 1.6, .55, r"$850$ cm²") + _carte(3.2, 0, 1.8, .55, r"$8{,}5$ dm²", _VC)
    L += _fl(1.7, .275, 3.1, .275, ORANGE, r"$\div 100$")
    L.append(_n(5.2, 1.175, "unité plus petite", "west", "otNavy"))
    L.append(_n(5.2, .275, "unité plus grande", "west", ORANGE))
    TRX["3401_q3"] = (4 * 100, Fr(850, 100))
    return _fig(L)


def tr3401_q4_corrige():
    s = .24
    L = _grille(0, 0, 10, 10, s)
    L.append(r"\filldraw[fill=%s,draw=%s,line width=.9pt] (0,0) rectangle (%s,%s);" % (_OC, ORANGE, f(10 * s), f(s)))
    L += [_n(10 * s + .15, .5 * s, r"une rangée : $10$ cm²", "west", ORANGE),
          _n(10 * s + .15, 6 * s, r"le carré : $100$ cm² $= 1$ dm²", "west", "otNavy"),
          _n(0, -.15, r"$5$ dm² $= 5 \times 100$ cm² $= 500$ cm², pas $50$ cm²", "north west", VERT)]
    TRX["3401_q4"] = (10 * 10, 5 * 100)
    return _fig(L)


def tr3401_q5_corrige():
    k = 12.0
    X = lambda v_: (v_ - 2.7) * k
    L = [r"\draw[otNavy,line width=.7pt,-{Stealth[length=2mm]}] (-.2,0) -- (%s,0);" % f(X(3.1) + .35)]
    for i in range(5):
        v_ = 2.7 + i * .1
        L.append(r"\draw[otNavy,line width=.6pt] (%s,-.12) -- (%s,.12);" % (f(X(v_)), f(X(v_))))
        L.append(_n(X(v_), -.17, (r"$%s$" % ("%.1f" % v_).replace(".", "{,}")).replace("{,}0$", "$"), "north", "otNavy"))
    for v_, t, anc, dx in ((2.8, r"$2{,}8$ m²", "south", 0), (2.95, r"$2{,}95$ m²", "south", 0),
                           (3.05, r"$305$ dm² $= 3{,}05$ m²", "south west", -.1)):
        L += [r"\fill[%s] (%s,0) circle (2.5pt);" % (VERT, f(X(v_))), _n(X(v_) + dx, .2, t, anc, VERT)]
    TRX["3401_q5"] = (D_("2.8") < D_("2.95") < Fr(305, 100))
    return _fig(L)


def tr3404_q3_corrige():
    s = .9
    W, H = 3.5 * s, 2.4 * s
    L = [r"\filldraw[fill=%s,draw=otNavy,line width=1.1pt] (0,0) rectangle (%s,%s);" % (_NC, f(W), f(H)),
         _n(W / 2, -.12, r"$3{,}5$ m", "north", "otNavy"), _n(W + .12, H / 2, r"$2{,}4$ m", "west", "otNavy"),
         _n(W / 2, H / 2, r"$3{,}5 \times 2{,}4 = 8{,}4$ m²", "center", VERT)]
    TRX["3404_q3"] = D_("3.5") * D_("2.4")
    return _fig(L)


def tr3404_q5_corrige():
    s = .35
    L = _grille(0, 0, 9, 5, s)
    L += [_n(4.5 * s, -.12, r"$9$ cm", "north", "otNavy"), _n(9 * s + .12, 2.5 * s, r"largeur : $5$ cm", "west", VERT),
          _n(0, -.65, r"$9 \times 5 = 45$ : $5$ rangées de $9$ cm²", "north west", VERT)]
    TRX["3404_q5"] = Fr(45, 9)
    return _fig(L)


def tr3404_q6_corrige():
    s = .3
    L = _grille(0, 0, 7, 7, s)
    L += [_n(3.5 * s, -.12, r"$7$ cm", "north", VERT), _n(7 * s + .12, 3.5 * s, r"$7$ cm", "west", VERT),
          _n(7 * s + .12, 5.5 * s, r"$7 \times 7 = 49$", "west", VERT)]
    TRX["3404_q6"] = 7 * 7
    return _fig(L)


def tr3406_q1_corrige():
    s = .35
    Lp = [(0, 0), (11, 0), (11, 3), (5, 3), (5, 7), (0, 7)]
    pts = " -- ".join("(%s,%s)" % (f(x * s), f(y * s)) for x, y in Lp)
    L = [r"\filldraw[fill=%s,draw=otNavy,line width=1.1pt] %s -- cycle;" % (_NC, pts),
         r"\draw[%s,line width=2pt] (%s,%s) -- (%s,%s) -- (%s,%s);" % (VERT, f(11 * s), f(3 * s), f(5 * s), f(3 * s), f(5 * s), f(7 * s)),
         _n(5.5 * s, -.12, r"$11$ m", "north", "otNavy"), _n(-.12, 3.5 * s, r"$7$ m", "east", "otNavy"),
         _n(11 * s + .12, 1.5 * s, r"$3$ m", "west", "otNavy"), _n(2.5 * s, 7 * s + .1, r"$5$ m", "south", "otNavy"),
         _n(8 * s, 3 * s + .1, r"$11 - 5 = 6$ m", "south", VERT), _n(5 * s + .12, 6 * s, r"$7 - 3 = 4$ m", "west", VERT)]
    TRX["3406_q1"] = (11 - 5, 7 - 3)
    return _fig(L)


def tr3411_q2_corrige():
    L = [_n(-.5, .75, "aires", "west", "otNavy")]
    L += _barres([(r"$E$", 12, r"$12$ cm²", _VC), (r"$F$", 12, r"$12$ cm²", _VC), (r"$G$", 10, r"$10$ cm²", _NC), (r"$H$", 8, r"$8$ cm²", _NC)], .3)
    L.append(_n(-.5, -2.55, r"$E$ et $F$ : même aire, mais périmètres $14$ cm et $16$ cm", "north west", VERT))
    TRX["3411_q2"] = [12, 12, 10, 8]
    return _fig(L)


def tr3411_q3_corrige():
    L = [_n(-.5, .75, "périmètres", "west", "otNavy")]
    L += _barres([(r"$E$", 14, r"$14$ cm", _VC), (r"$F$", 16, r"$16$ cm", _NC), (r"$G$", 14, r"$14$ cm", _VC), (r"$H$", 18, r"$18$ cm", _NC)], .25)
    L.append(_n(-.5, -2.55, r"$E$ et $G$ : même périmètre, mais aires $12$ cm² et $10$ cm²", "north west", VERT))
    TRX["3411_q3"] = [14, 16, 14, 18]
    return _fig(L)


def tr3417_q2_corrige():
    s = .4
    L = _grille(0, 0, 5, 5, s)
    L += [_n(2.5 * s, -.12, r"$50$ cm $= 5$ dm", "north", "otNavy"), _n(5 * s + .12, 2.5 * s, r"$5 \times 5 = 25$ dm²", "west", VERT)]
    TRX["3417_q2"] = 5 * 5
    return _fig(L)


def tr3417_q5_corrige():
    s = .25
    L = []
    n = 0
    for b in range(6):
        bx, by = (b % 3) * (5 * s + .25), -(b // 3) * (2 * s + .3)
        for j in range(2):
            for i in range(5):
                n += 1
                c = _VC if n <= 56 else "otOrange!60"
                L.append(r"\filldraw[fill=%s,draw=otNavy!50,line width=.4pt] (%s,%s) rectangle (%s,%s);" % (c, f(bx + i * s), f(by + j * s), f(bx + (i + 1) * s), f(by + (j + 1) * s)))
        L.append(r"\draw[otNavy,line width=1pt] (%s,%s) rectangle (%s,%s);" % (f(bx), f(by), f(bx + 5 * s), f(by + 2 * s)))
    L += [_n(3 * (5 * s + .25), .25, r"$6$ boîtes de $10$", "west", "otNavy"),
          _n(3 * (5 * s + .25), -.55, r"$4$ carreaux restent", "west", ORANGE),
          _n(0, -1.05, r"$6 \times 18{,}90 = 113{,}40$ €", "north west", VERT)]
    TRX["3417_q5"] = (60 - 56, 6 * D_("18.90"))
    return _fig(L)


def tr3403_q2_corrige():
    s = .9
    L = [r"\filldraw[fill=white,draw=otNavy,line width=1.1pt] (0,0) rectangle (%s,%s);" % (f(.9 * s), f(2.1 * s)),
         r"\filldraw[fill=white,draw=otNavy,line width=1.1pt] (2.6,0.6) rectangle (%s,%s);" % (f(2.6 + 1.2 * s), f(.6 + 1 * s)),
         _n(.45 * s, -.12, r"$0{,}9$ m", "north", "otNavy"), _n(.9 * s + .12, 1.05 * s, r"$2{,}1$ m", "west", "otNavy"),
         _n(2.6 + .6 * s, .48, r"$1{,}2$ m", "north", "otNavy"), _n(2.6 + 1.2 * s + .12, .6 + .5 * s, r"$1$ m", "west", "otNavy"),
         _n(0, -.65, r"porte : $0{,}9 \times 2{,}1 = 1{,}89$ m²", "north west", VERT),
         _n(0, -1.15, r"fenêtre : $1{,}2 \times 1 = 1{,}2$ m²", "north west", VERT)]
    TRX["3403_q2"] = (D_("0.9") * D_("2.1"), D_("1.2") * 1)
    return _fig(L)


def tr3403_q4_corrige():
    k = .3
    L = [_n(-.15, .95, "pots", "east", "otNavy")]
    L += _blocs([5, 5, 5, 5], k, y=.7, cols={i: _NC for i in range(4)}, textes={i: r"$5$" for i in range(4)})[0]
    L.append(_n(-.15, .25, "à peindre", "east", "otNavy"))
    L += _blocs([D_("19.82")], k, cols={0: _VC}, textes={0: r"$2 \times 9{,}91 = 19{,}82$ m²"})[0]
    L.append(_n(0, -.15, r"$3$ pots : $15$ m², trop peu ; $4$ pots : $20$ m², assez", "north west", VERT))
    TRX["3403_q4"] = (2 * D_("9.91"), 3 * 5, 4 * 5)
    return _fig(L)


def tr3400_q5_corrige():
    k = .07
    L = [_n(-.15, .95, "sachets", "east", "otNavy")]
    L += _blocs([20] * 4, k, y=.7, cols={i: _NC for i in range(4)}, textes={i: r"$20$" for i in range(4)})[0]
    L.append(_n(-.15, .25, "pelouse", "east", "otNavy"))
    L += _blocs([73], k, cols={0: _VC}, textes={0: r"$73$ m²"})[0]
    L.append(_n(0, -.15, r"$3$ sachets : $60$ m², trop peu ; $4$ sachets : $80$ m²", "north west", VERT))
    TRX["3400_q5"] = (3 * 20, 4 * 20)
    return _fig(L)


def tr3400_q6_corrige():
    s = .4
    L = _grille(0, 0, 10, 6, s, fond=_OC, trait="otOrange!70", bord=ORANGE)
    L += [_n(5 * s, -.12, r"$5$ m $= 50$ dm : $10$ carrés", "north", "otNavy"),
          _n(10 * s + .12, 3 * s, r"$3$ m $= 30$ dm : $6$ carrés", "west", "otNavy"),
          _n(0, -.65, r"un carré de $5$ dm sur $5$ dm $= 25$ dm² ; $10 \times 6 = 60$ salades", "north west", VERT)]
    TRX["3400_q6"] = (10 * 6, Fr(1500, 25))
    return _fig(L)


for _nom, _fn in (("tr3398_q4_corrige", tr3398_q4_corrige), ("tr3399_q5_corrige", tr3399_q5_corrige),
                  ("tr3402_q4_corrige", tr3402_q4_corrige), ("tr3402_q5_corrige", tr3402_q5_corrige),
                  ("tr3401_q1_corrige", tr3401_q1_corrige), ("tr3401_q3_corrige", tr3401_q3_corrige),
                  ("tr3401_q4_corrige", tr3401_q4_corrige), ("tr3401_q5_corrige", tr3401_q5_corrige),
                  ("tr3404_q3_corrige", tr3404_q3_corrige), ("tr3404_q5_corrige", tr3404_q5_corrige),
                  ("tr3404_q6_corrige", tr3404_q6_corrige), ("tr3406_q1_corrige", tr3406_q1_corrige),
                  ("tr3411_q2_corrige", tr3411_q2_corrige), ("tr3411_q3_corrige", tr3411_q3_corrige),
                  ("tr3417_q2_corrige", tr3417_q2_corrige), ("tr3417_q5_corrige", tr3417_q5_corrige),
                  ("tr3403_q2_corrige", tr3403_q2_corrige), ("tr3403_q4_corrige", tr3403_q4_corrige),
                  ("tr3400_q5_corrige", tr3400_q5_corrige), ("tr3400_q6_corrige", tr3400_q6_corrige)):
    FIGURES[_nom] = _fn()


# Contrôle « texte sur un trait » : faux positif vérifié à la loupe le 01/12. Les étiquettes « potager / 15 m² » et
# « massif / 8 m² » ont un fond blanc (quadrillage renforcé, règle de lisibilité) ; une ligne du quadrillage longe
# exactement le bord de ce fond blanc, sans passer sous le texte.
try:
    TOLERE
except NameError:
    TOLERE = {}
TOLERE["ex3400_corrige"] = "quadrillage le long du fond blanc des étiquettes, aucun trait sous le texte (vu le 01/12)"
