# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py (outils f(), nb(), regle(),
segment_sur_regle(), VERT, NAVY, ORANGE du chapitre). Les longueurs dessinées sont à l'échelle indiquée ; les
nombres sont recalculés en fractions exactes dans TRX et recontrôlés par verif_transition_135.py."""
import math as _m
from fractions import Fraction as Fr

TRX = {}
_VC = "otGreen!30"
_OC = "otOrange!28"
_NC = "otSky"


def D_(s):
    return Fr(str(s).replace(",", "."))


def _fig(L):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]"] + L + [r"\end{tikzpicture}"])


def _n(x, y, t, anc="center", col="otInk", extra=""):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt%s] at (%s,%s) {%s};" % (anc, col, extra, f(x), f(y), t)


def _carte(x, y, w, h, texte, fond="white", col="otInk"):
    return [r"\filldraw[fill=%s,draw=otNavy,line width=.7pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (fond, f(x), f(y), f(x + w), f(y + h)),
            _n(x + w / 2, y + h / 2, texte, "center", col, ",align=center")]


def _fl(x1, y1, x2, y2, col="otNavy", lab=None, col_lab=None):
    L = [r"\draw[%s,line width=.8pt,-{Stealth[length=2mm]}] (%s,%s) -- (%s,%s);" % (col, f(x1), f(y1), f(x2), f(y2))]
    if lab:
        L.append(_n((x1 + x2) / 2, max(y1, y2) + .08, lab, "south", col_lab or col))
    return L


def _blocs(valeurs, k, x0=0.0, y=0.0, h=.5, cols=None, textes=None):
    L, x = [], x0
    for i, v in enumerate(valeurs):
        c = (cols or {}).get(i, _VC)
        w = float(v) * k
        L.append(r"\filldraw[fill=%s,draw=otNavy,line width=.6pt] (%s,%s) rectangle (%s,%s);" % (c, f(x), f(y), f(x + w), f(y + h)))
        if textes and textes.get(i):
            L.append(_n(x + w / 2, y + h / 2, textes[i], "center", "otInk"))
        x += w
    return L, x


def _ancre(nx, ny):
    a = _m.degrees(_m.atan2(ny, nx))
    return {0: "west", 1: "south west", 2: "south", 3: "south east", 4: "east", 5: "north east",
            6: "north", 7: "north west"}[int(((a + 22.5) % 360) // 45)]


def _cote(P, Q, t, col="otNavy"):
    """Étiquette d'un côté d'un polygone parcouru dans le sens direct : à l'extérieur, au milieu du côté."""
    dx, dy = Q[0] - P[0], Q[1] - P[1]
    lg = _m.hypot(dx, dy)
    nx, ny = dy / lg, -dx / lg
    return _n((P[0] + Q[0]) / 2 + .1 * nx, (P[1] + Q[1]) / 2 + .1 * ny, t, _ancre(nx, ny), col)


def _code(P, Q, col="otNavy"):
    dx, dy = Q[0] - P[0], Q[1] - P[1]
    lg = _m.hypot(dx, dy)
    nx, ny = -dy / lg * .11, dx / lg * .11
    mx, my = (P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2
    return r"\draw[%s,line width=.75pt] (%s,%s) -- (%s,%s);" % (col, f(mx - nx), f(my - ny), f(mx + nx), f(my + ny))


def _poly(P, fond="otSky", col="otNavy"):
    pts = " -- ".join("(%s,%s)" % (f(x), f(y)) for x, y in P)
    return r"\filldraw[fill=%s,draw=%s,line width=1pt] %s -- cycle;" % (fond, col, pts)


def _barres(lignes, k, col_nom="otNavy"):
    """Barres horizontales rangées : (nom, valeur, texte, couleur de fond)."""
    L = []
    for i, (nom, v, t, c) in enumerate(lignes):
        y = -i * .6
        L.append(_n(-.15, y + .2, nom, "east", col_nom))
        L += _blocs([v], k, y=y, h=.4, cols={0: c})[0]
        L.append(_n(float(v) * k + .12, y + .2, t, "west", "otInk"))
    return L


def _droite(v0, v1, k, pas, etiquettes, y=0.0):
    """Demi-droite graduée de v0 à v1 (k cm par unité), petits traits tous les « pas », étiquettes {valeur: texte}."""
    L = [r"\draw[otNavy,line width=.7pt,-{Stealth[length=2mm]}] (%s,%s) -- (%s,%s);" % (f(-.2), f(y), f((v1 - v0) * k + .35), f(y))]
    n = int(round((v1 - v0) / pas))
    for i in range(n + 1):
        v = v0 + i * pas
        h = .13 if any(abs(v - e) < 1e-9 for e in etiquettes) else .07
        L.append(r"\draw[otNavy,line width=.6pt] (%s,%s) -- (%s,%s);" % (f((v - v0) * k), f(y - h), f((v - v0) * k), f(y + h)))
    for v, t in etiquettes.items():
        L.append(_n((v - v0) * k, y - .17, t, "north", "otNavy"))
    return L


# ============================================================== COURS
def cours_reperes():
    L = []
    for i, (u, t) in enumerate(((r"$1$ mm", "l'épaisseur d'une carte bancaire"), (r"$1$ cm", "la largeur de l'ongle du petit doigt"),
                                (r"$1$ m", "un grand pas d'adulte"), (r"$1$ km", "un quart d'heure de marche"))):
        y = -i * .68
        L += _carte(0, y, 1.3, .5, u, "otSky", "otNavy")
        L.append(_n(1.5, y + .25, t, "west", "otInk"))
    TRX["cours_reperes"] = 4
    return _fig(L)


def cours_convertir():
    L = _carte(0, 1.0, 1.8, .55, r"$4{,}2$ km", "otSky") + _carte(3.4, 1.0, 1.8, .55, r"$4\,200$ m", "otSky")
    L += _fl(1.9, 1.275, 3.3, 1.275, "otNavy", r"$\times 1\,000$")
    L += _carte(0, 0, 1.8, .55, r"$58$ cm", _OC) + _carte(3.4, 0, 1.8, .55, r"$0{,}58$ m", _OC)
    L += _fl(1.9, .275, 3.3, .275, ORANGE, r"$\div 100$")
    L.append(_n(5.4, 1.275, "unité plus petite", "west", "otNavy"))
    L.append(_n(5.4, .275, "unité plus grande", "west", ORANGE))
    TRX["cours_convertir"] = (D_("4.2") * 1000, Fr(58, 100))
    return _fig(L)


def cours_m_cm():
    k = 6.0
    L = _droite(3, 4, k, .1, {3: r"$3$ m", 4: r"$4$ m"})
    x1, x2 = (3.06 - 3) * k, (3.6 - 3) * k
    L += [r"\fill[otNavy] (%s,0) circle (2.6pt);" % f(x1), r"\fill[%s] (%s,0) circle (2.6pt);" % (ORANGE, f(x2))]
    L.append(_n(x1 - .1, .2, r"$3$ m $6$ cm $= 3{,}06$ m", "south west", "otNavy"))
    L.append(_n(x2, -.55, r"$3{,}6$ m, c'est $3$ m $60$ cm", "north", ORANGE))
    TRX["cours_m_cm"] = (3 + Fr(6, 100), D_("3.6") - 3)
    return _fig(L)


def cours_comparer():
    k = .045
    L = [_n(-.15, .9, r"$1{,}2$ m", "east", "otNavy"), _n(-.15, .2, r"$98$ cm", "east", "otNavy")]
    L += _blocs([120], k, y=.7, h=.4, cols={0: _NC}, textes={0: r"$120$ cm"})[0]
    L += _blocs([98], k, y=0, h=.4, cols={0: _NC}, textes={0: r"$98$ cm"})[0]
    L.append(r"\draw[%s,line width=.7pt,dash pattern=on 2.5pt off 1.5pt] (%s,0) rectangle (%s,.4);" % (ORANGE, f(98 * k), f(120 * k)))
    L.append(_n(120 * k + .1, .2, r"$22$ cm de plus", "west", ORANGE))
    TRX["cours_comparer"] = 120 - 98
    return _fig(L)


def cours_triangle_equi():
    A, B, C = (0, 0), (3.2, 0), (1.6, 1.6 * _m.sqrt(3))
    L = [_poly([A, B, C]), _code(A, B), _code(B, C), _code(C, A), _cote(A, B, r"$3{,}2$ cm")]
    L.append(_n(1.6, -.65, r"$P = 3 \times 3{,}2 = 9{,}6$ cm", "north", "otNavy"))
    TRX["cours_triangle_equi"] = 3 * D_("3.2")
    return _fig(L)


FIGURES["cours_reperes"] = cours_reperes()
FIGURES["cours_convertir"] = cours_convertir()
FIGURES["cours_m_cm"] = cours_m_cm()
FIGURES["cours_comparer"] = cours_comparer()
FIGURES["cours_triangle_equi"] = cours_triangle_equi()


# ============================================================== ÉNONCÉS (données seules)
def tr3378_enonce():
    L = []
    for i, (u, p) in enumerate((("km", "kilo"), ("hm", "hecto"), ("dam", "déca"), ("m", ""), ("dm", "déci"), ("cm", "centi"), ("mm", "milli"))):
        x = i * 1.08
        L += _carte(x, 0, .95, .55, u, "otSky" if u != "m" else "white", "otNavy")
        if p:
            L.append(_n(x + .475, -.1, p, "north", "otMuted"))
    TRX["3378_enonce"] = 7
    return _fig(L)


def tr3381_enonce():
    L = []
    for i, (nom, t) in enumerate((("Léa", r"$2{,}6$ m $= 2{,}60$ cm"), ("Hugo", r"$1$ km $50$ m $= 1{,}50$ km"))):
        y = -i * 1.0
        L.append(_n(0, y + .3, nom + " :", "east", "otNavy"))
        L += _carte(.25, y, 4.1, .6, "« " + t + " »", "white")
    TRX["3381_enonce"] = 2
    return _fig(L)


def tr3384_enonce():
    L = [r"\fill[otMuted!25] (0,0) rectangle (3,.5);",
         r"\filldraw[fill=white,draw=otNavy,line width=.6pt] (3,0) rectangle (3.2,.5);",
         r"\filldraw[fill=otOrange!22,draw=otOrange!85!black,line width=.6pt] (3.2,-.1) rectangle (7,.6);",
         r"\fill[otOrange!85!black] (6.1,.25) ellipse (.12 and .07);",
         r"\draw[otNavy,line width=.7pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}] (3.2,.9) -- (6.1,.9);",
         r"\draw[otMuted,line width=.4pt] (3.2,.62) -- (3.2,1.0) (6.1,.34) -- (6.1,1.0);",
         _n(4.65, 1.0, "longueur du saut", "south", "otNavy"),
         _n(1.5, -.1, "élan", "north", "otMuted"), _n(3.1, -.18, "planche", "north", "otMuted"),
         _n(5.1, -.18, "sable", "north", "otMuted")]
    TRX["3384_enonce"] = 1
    return _fig(L)


FIGURES["tr3378_enonce"] = tr3378_enonce()
FIGURES["tr3381_enonce"] = tr3381_enonce()
FIGURES["tr3384_enonce"] = tr3384_enonce()


# ============================================================== CORRIGÉS
def tr3377_q4_corrige():
    L = []
    k = .8
    X = regle(L, 0, 0, 8, k)
    segment_sur_regle(L, X, 0, 1, 7.5, "C", "D")
    dim = r"\draw[%s,line width=.7pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] (%s,%s) -- (%s,%s);"
    L += [dim % (ORANGE, f(X(0)), 1.0, f(X(1)), 1.0), dim % (VERT, f(X(1)), 1.0, f(X(7.5)), 1.0)]
    L += [_n(X(.5), 1.08, r"$1$ cm", "south", ORANGE), _n((X(1) + X(7.5)) / 2, 1.08, r"$7{,}5 - 1 = 6{,}5$ cm", "south", VERT)]
    TRX["3377_q4"] = D_("7.5") - 1
    return _fig(L)


def tr3377_q5_corrige():
    k = .8
    x3 = (25 - D_("2.7") ** 2 + D_("6.5") ** 2) / (2 * D_("6.5"))
    y3 = _m.sqrt(25 - float(x3) ** 2)
    A, B, C = (0, 0), (6.5 * k, 0), (float(x3) * k, y3 * k)
    L = [_poly([A, B, C]), _cote(A, B, r"$6{,}5$ cm"), _cote(B, C, r"$2{,}7$ cm"), _cote(C, A, r"$5$ cm")]
    L.append(_n(2.6, -.6, r"$P = 5 + 6{,}5 + 2{,}7 = 14{,}2$ cm", "north", VERT))
    TRX["3377_q5"] = (5 + D_("6.5") + D_("2.7"), abs(_m.hypot(C[0] - B[0], C[1]) / k - 2.7) < 1e-9)
    return _fig(L)


def tr3378_q3_corrige():
    L = []
    for i, (t, u) in enumerate((("l'épaisseur d'un cahier", "mm"), ("la longueur d'un crayon", "cm"),
                                ("la hauteur d'un immeuble", "m"), ("la distance entre deux villes", "km"))):
        y = -i * .68
        L.append(_n(4.6, y + .25, t, "east", "otInk"))
        L += _carte(4.8, y, .9, .5, u, _VC, VERT)
    TRX["3378_q3"] = 4
    return _fig(L)


def tr3378_q4_corrige():
    L = []
    for i, (obj, faux, juste, ok) in enumerate((("salle de classe", r"$9$ cm", r"$9$ m", False), ("marathon", r"$42$ m", r"$42$ km", False),
                                                ("règle", r"$30$ cm", "juste", True), ("coccinelle", r"$7$ m", r"$7$ mm", False))):
        y = -i * .62
        L.append(_n(2.4, y, obj, "east", "otNavy"))
        L.append(_n(3.2, y, faux, "center", VERT if ok else ORANGE))
        L += _fl(3.85, y, 4.6, y, "otMuted")
        L.append(_n(4.75, y, juste, "west", VERT))
    TRX["3378_q4"] = 3
    return _fig(L)


def tr3378_q5_corrige():
    w, h = .9 * .9, 2 * .9
    L = [r"\draw[otMuted,line width=.8pt] (-.3,0) -- (2.0,0);",
         r"\filldraw[fill=otOrange!25,draw=otNavy,line width=.9pt] (0,0) rectangle (%s,%s);" % (f(w), f(h)),
         r"\fill[otNavy] (%s,%s) circle (.05);" % (f(w - .14), f(h / 2)),
         r"\draw[%s,line width=.7pt,{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] (1.15,0) -- (1.15,%s);" % (VERT, f(h)),
         _n(1.25, h / 2, r"$2$ m", "west", VERT),
         _n(2.4, 1.3, r"$20$ cm : bien trop petit", "west", "otMuted"),
         _n(2.4, .6, r"$20$ m : bien trop grand", "west", "otMuted")]
    TRX["3378_q5"] = 2
    return _fig(L)


def tr3380_q3_corrige():
    k = .28
    L, x = _blocs([5, D_("3.5"), 4, 3, D_("4.5"), 6], k, cols={5: _OC},
                  textes={0: r"$5$", 1: r"$3{,}5$", 2: r"$4$", 3: r"$3$", 4: r"$4{,}5$", 5: r"$6$"})
    L.append(_n(20 * k / 2, .6, r"contour : $20$ cm", "south", VERT))
    L.append(_n(23 * k, .6, r"diagonale $AC$", "south", ORANGE))
    L.append(_n(0, -.15, r"Tom compte $6$ cm de trop : $26$ cm au lieu de $20$ cm", "north west", ORANGE))
    TRX["3380_q3"] = (5 + D_("3.5") + 4 + 3 + D_("4.5"), 5 + D_("3.5") + 4 + 3 + D_("4.5") + 6)
    return _fig(L)


def tr3380_q4_corrige():
    c = 2.5
    A, B, C, Dd = (0, 0), (c, 0), (c, c), (0, c)
    L = [_poly([A, B, C, Dd]), _code(A, B), _code(B, C), _code(C, Dd), _code(Dd, A), _cote(A, B, r"$5$ cm")]
    L += [_n(3.0, 1.9, r"$5 + 5 + 5 + 5 = 20$ cm", "west", VERT), _n(3.0, 1.25, r"pentagone : $20$ cm", "west", "otNavy"),
          _n(3.0, .6, "même périmètre", "west", VERT)]
    TRX["3380_q4"] = 4 * 5
    return _fig(L)


def tr3381_q4_corrige():
    k = 2.2
    L, x = _blocs([1, 1, D_("0.35")], k, cols={2: _OC}, textes={0: r"$1$ m", 1: r"$1$ m"})
    L.append(_n(2 * k + .35 * k / 2, .6, r"$35$ cm", "south", ORANGE))
    L.append(_n(0, -.15, r"$35$ cm $= 0{,}35$ m", "north west", "otNavy"))
    L.append(_n(0, -.7, r"$2$ m $35$ cm $= 2{,}35$ m", "north west", VERT))
    TRX["3381_q4"] = 2 + Fr(35, 100)
    return _fig(L)


def tr3381_q5_corrige():
    L = _carte(0, 1.0, 1.5, .55, r"$2{,}6$ m") + _carte(2.8, 1.0, 1.5, .55, r"$260$ cm", _VC)
    L += _fl(1.6, 1.275, 2.7, 1.275, "otNavy", r"$\times 100$")
    L += _carte(0, 0, 2.0, .55, r"$1$ km $50$ m") + _carte(3.1, 0, 1.5, .55, r"$1\,050$ m")
    L += _fl(2.1, .275, 3.0, .275, "otNavy", "en m")
    L += _carte(5.9, 0, 1.5, .55, r"$1{,}05$ km", _VC) + _fl(4.7, .275, 5.8, .275, "otNavy", r"$\div 1\,000$")
    TRX["3381_q5"] = (D_("2.6") * 100, Fr(1050, 1000))
    return _fig(L)


def tr3384_q1_corrige():
    L = []
    for i, (nom, v, op, res) in enumerate((("Inès", r"$3{,}42$ m", r"$\times 100$", r"$342$ cm"), ("Malo", r"$335$ cm", "", r"$335$ cm"),
                                           ("Sami", r"$3$ m $8$ cm", r"$300 + 8$", r"$308$ cm"), ("Jade", r"$3\,450$ mm", r"$\div 10$", r"$345$ cm"),
                                           ("Noé", r"$33{,}9$ dm", r"$\times 10$", r"$339$ cm"))):
        y = -i * .62
        L.append(_n(1.0, y, nom, "east", "otNavy"))
        L.append(_n(2.1, y, v, "center", "otInk"))
        L += _fl(3.05, y, 4.15, y, "otMuted", op or None, "otNavy")
        L.append(_n(4.3, y, res, "west", VERT))
    TRX["3384_q1"] = [D_("3.42") * 100, 335, 300 + 8, Fr(3450, 10), D_("33.9") * 10]
    return _fig(L)


def tr3384_q4_corrige():
    k = 6.0
    L = _droite(3, 4, k, .1, {3: r"$3$ m", 4: r"$4$ m"})
    x1, x2 = (3.08 - 3) * k, (3.8 - 3) * k
    L += [r"\fill[%s] (%s,0) circle (2.6pt);" % (VERT, f(x1)), r"\fill[%s] (%s,0) circle (2.6pt);" % (ORANGE, f(x2))]
    L.append(_n(x1 - .1, .2, r"Sami : $3$ m $8$ cm $= 3{,}08$ m", "south west", VERT))
    L.append(_n(x2, -.55, r"$3{,}8$ m, c'est $3$ m $80$ cm", "north", ORANGE))
    TRX["3384_q4"] = (3 + Fr(8, 100), D_("3.8"))
    return _fig(L)


def tr3384_q5_corrige():
    k = .016
    L, x = _blocs([345, 55], k, cols={0: _NC, 1: _OC}, textes={0: r"Jade : $345$ cm"})
    L.append(_n(345 * k + 55 * k / 2, .6, r"$55$ cm", "south", ORANGE))
    L.append(_n(345 * k / 2, .6, r"record : $4$ m $= 400$ cm", "south", "otNavy"))
    L.append(_n(0, -.15, r"$400 - 345 = 55$ cm", "north west", VERT))
    TRX["3384_q5"] = 400 - 345
    return _fig(L)


def tr3385_q4_corrige():
    k = .28
    L, x = _blocs([5, D_("4.5"), 6, D_("3.8"), D_("4.7")], k, cols={i: _NC for i in range(4)},
                  textes={0: r"$5$", 1: r"$4{,}5$", 2: r"$6$", 3: r"$3{,}8$", 4: r"$4{,}7$"})
    L.append(_n(x / 2, .6, r"périmètre : $24$ cm", "south", "otNavy"))
    L.append(_n(0, -.15, r"côtés connus : $5 + 4{,}5 + 6 + 3{,}8 = 19{,}3$ cm", "north west", "otNavy"))
    L.append(_n(0, -.7, r"cinquième côté : $24 - 19{,}3 = 4{,}7$ cm", "north west", VERT))
    TRX["3385_q4"] = 24 - (5 + D_("4.5") + 6 + D_("3.8"))
    return _fig(L)


def tr3385_q5_corrige():
    c = 4.5 * .7
    A, B, C = (0, 0), (c, 0), (c / 2, c / 2 * _m.sqrt(3))
    L = [_poly([A, B, C]), _code(A, B), _code(B, C), _code(C, A)]
    L += [_cote(A, B, r"$4{,}5$ cm", VERT), _cote(B, C, r"$4{,}5$ cm", VERT), _cote(C, A, r"$4{,}5$ cm", VERT)]
    L.append(_n(c / 2, -.65, r"$13{,}5 \div 3 = 4{,}5$ cm", "north", VERT))
    TRX["3385_q5"] = D_("13.5") / 3
    return _fig(L)


def tr3387_q1_corrige():
    A, B, H = (0, 0), (2.5, 0), (1.25, 1.9)
    L = [r"\draw[otNavy,line width=1.2pt] (0,0) -- (2.5,0);",
         r"\fill[otNavy] (0,0) circle (2.2pt) (2.5,0) circle (2.2pt);",
         r"\draw[otMuted,line width=1.6pt] (1.25,1.9) -- (0,.04);",
         r"\draw[otMuted,line width=1.6pt] (1.25,1.9) -- (2.42,.12);",
         r"\fill[%s] (2.42,.12) -- (2.5,0) -- (2.36,.08) -- cycle;" % ORANGE,
         r"\draw[otMuted,line width=2.4pt] (1.25,1.9) -- (1.25,2.3);",
         r"\filldraw[fill=white,draw=otMuted,line width=.6pt] (1.25,1.9) circle (.08);",
         _n(-.05, -.08, r"$A$", "north east", "otNavy"), _n(2.55, -.08, r"$B$", "north west", "otNavy"),
         _n(.4, 1.0, "pointe en $A$", "east", "otNavy"), _n(2.1, 1.0, "mine en $B$", "west", "otNavy"),
         _n(1.25, -.5, r"écartement du compas : la longueur $AB$", "north", VERT)]
    TRX["3387_q1"] = (_m.dist(A, B), H[0] == 1.25)
    return _fig(L)


def tr3387_q5_corrige():
    k = 1.3
    r = 2.5 * k
    L = [r"\draw[otNavy,line width=1.2pt] (0,0) -- (%s,0);" % f(3 * k),
         r"\fill[otNavy] (0,0) circle (2.2pt) (%s,0) circle (2.2pt);" % f(3 * k),
         r"\draw[%s,line width=.9pt] (%s,%s) arc (-25:25:%s);" % (ORANGE, f(r * _m.cos(_m.radians(-25))), f(r * _m.sin(_m.radians(-25))), f(r)),
         r"\draw[%s,line width=.6pt,dash pattern=on 2.5pt off 1.5pt] (0,0) -- (%s,%s);" % (ORANGE, f(r * _m.cos(_m.radians(25))), f(r * _m.sin(_m.radians(25)))),
         r"\fill[%s] (%s,0) circle (2.2pt);" % (VERT, f(r)),
         _n(-.05, -.1, r"$C$", "north east", "otNavy"), _n(3 * k + .05, -.1, r"$D$", "north west", "otNavy"),
         _n(1.4, .75, r"rayon $AB$", "south east", ORANGE),
         _n(1.95, -1.55, r"l'arc coupe $[CD]$ avant $D$ : $CD$ est plus long que $AB$", "north", VERT)]
    TRX["3387_q5"] = 3 > D_("2.5")
    return _fig(L)


def tr3390_q3_corrige():
    k = .065
    L, x = _blocs([D_("3.5"), D_("98.5")], k, cols={0: "otOrange!60"}, textes={1: r"grillage : $98{,}5$ m"})
    L.append(_n(.35, .72, r"portail : $3{,}5$ m", "south west", ORANGE))
    L.append(r"\draw[%s,line width=.7pt,-{Stealth[length=1.6mm]}] (.42,.74) -- (.13,.54);" % ORANGE)
    L.append(r"\draw[otNavy,line width=.6pt] (0,-.12) -- (0,-.28) -- (%s,-.28) -- (%s,-.12);" % (f(x), f(x)))
    L.append(_n(x / 2, -.36, r"périmètre : $102$ m", "north", "otNavy"))
    L.append(_n(0, -.9, r"$102 - 3{,}5 = 98{,}5$ m", "north west", VERT))
    TRX["3390_q3"] = 102 - D_("3.5")
    return _fig(L)


def tr3390_q5_corrige():
    k = 2.6
    L = _droite(98, 100, k, .5, {98: r"$98$", 98.5: r"$98{,}5$", 99: r"$99$", 99.5: r"$99{,}5$", 100: r"$100$"})
    L += [r"\fill[otNavy] (%s,0) circle (2.6pt);" % f(.5 * k), r"\fill[%s] (%s,0) circle (2.6pt);" % (VERT, f(1 * k))]
    L.append(_n(.5 * k, .2, "besoin", "south", "otNavy"))
    L.append(_n(1 * k + .05, .2, r"achat : $99$ m", "south west", VERT))
    L.append(_n(0, -.75, r"$99 \times 3{,}80 = 376{,}20$ € ; il reste $0{,}5$ m de grillage", "north west", VERT))
    TRX["3390_q5"] = (99 * D_("3.8"), 99 - D_("98.5"))
    return _fig(L)


def tr3391_q2_corrige():
    L = _barres([(r"$CF$", 950, r"$950$ m", _VC), (r"$FV$", 1700, r"$1\,700$ m", _VC), (r"$ML$", 1800, r"$1\,800$ m", _VC),
                 (r"$VM$", 2400, r"$2\,400$ m", _VC), (r"$LC$", 3150, r"$3\,150$ m", _VC)], .0018)
    TRX["3391_q2"] = sorted([2400, 1800, 3150, 950, 1700])
    return _fig(L)


def tr3391_q5_corrige():
    L = [r"\draw[otNavy,line width=1.1pt] (0,0) -- (4,0);"]
    for x in (0, 2, 4):
        L.append(r"\draw[otNavy,line width=.8pt] (%s,-.1) -- (%s,.1);" % (f(x), f(x)))
    for x in (0, 2):
        L.append(r"\draw[%s,line width=.8pt,-{Stealth[length=1.8mm]}] (%s,.15) to[bend left=40] (%s,.15);" % (ORANGE, f(x + .05), f(x + 1.95)))
        L.append(_n(x + 1, .62, r"$50$ cm", "south", ORANGE))
    L.append(_n(2, -.2, r"$1$ m $= 100$ cm : $2$ pas", "north", "otNavy"))
    L.append(_n(2, -.75, r"$8\,500$ m : $8\,500 \times 2 = 17\,000$ pas", "north", VERT))
    TRX["3391_q5"] = (Fr(100, 50), 8500 * 2)
    return _fig(L)


def tr3396_q2_corrige():
    L = _barres([(r"$EF$", 75, r"$75$ m", _VC), (r"$CD$", 80, r"$80$ m", _VC), (r"$BC$", 95, r"$95$ m", _VC),
                 (r"$DE$", 110, r"$110$ m", _VC), (r"$AB$", 120, r"$120$ m", _VC)], .045)
    TRX["3396_q2"] = sorted([120, 95, 80, 110, 75])
    return _fig(L)


def tr3396_q4_corrige():
    k = .003
    L = _droite(0, 2200, k, 550, {0: r"$0$", 550: r"$550$", 1100: r"$1\,100$", 1650: r"$1\,650$", 2200: r"$2\,200$"})
    for i in range(1, 5):
        L.append(_n(i * 550 * k, .2, r"%d tour%s" % (i, "s" if i > 1 else ""), "south", VERT if i == 4 else "otNavy"))
    L.append(r"\draw[%s,line width=1pt,dash pattern=on 2.5pt off 1.5pt] (%s,-.12) -- (%s,.14);" % (ORANGE, f(2000 * k), f(2000 * k)))
    L.append(_n(2000 * k, -.62, r"objectif : $2\,000$ m", "north", ORANGE))
    TRX["3396_q4"] = ([i * 550 for i in range(1, 5)], 3 * 550 < 2000 <= 4 * 550)
    return _fig(L)


for _nom, _fn in (("tr3377_q4_corrige", tr3377_q4_corrige), ("tr3377_q5_corrige", tr3377_q5_corrige),
                  ("tr3378_q3_corrige", tr3378_q3_corrige), ("tr3378_q4_corrige", tr3378_q4_corrige),
                  ("tr3378_q5_corrige", tr3378_q5_corrige), ("tr3380_q3_corrige", tr3380_q3_corrige),
                  ("tr3380_q4_corrige", tr3380_q4_corrige), ("tr3381_q4_corrige", tr3381_q4_corrige),
                  ("tr3381_q5_corrige", tr3381_q5_corrige), ("tr3384_q1_corrige", tr3384_q1_corrige),
                  ("tr3384_q4_corrige", tr3384_q4_corrige), ("tr3384_q5_corrige", tr3384_q5_corrige),
                  ("tr3385_q4_corrige", tr3385_q4_corrige), ("tr3385_q5_corrige", tr3385_q5_corrige),
                  ("tr3387_q1_corrige", tr3387_q1_corrige), ("tr3387_q5_corrige", tr3387_q5_corrige),
                  ("tr3390_q3_corrige", tr3390_q3_corrige), ("tr3390_q5_corrige", tr3390_q5_corrige),
                  ("tr3391_q2_corrige", tr3391_q2_corrige), ("tr3391_q5_corrige", tr3391_q5_corrige),
                  ("tr3396_q2_corrige", tr3396_q2_corrige), ("tr3396_q4_corrige", tr3396_q4_corrige)):
    FIGURES[_nom] = _fn()
