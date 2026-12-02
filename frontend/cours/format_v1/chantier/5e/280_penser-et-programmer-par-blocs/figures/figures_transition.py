# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py : dessins TikZ directs
(chaînes d'opérations, droite des âges, trajet de retour, économies de Lina). Les valeurs dessinées sont calculées
ici et rangées dans TRX, recontrôlées par verif_transition_280.py (qui réexécute aussi les scripts Scratch)."""

TRX = {}
_GV = "otGreenDark"
_FT = r"\otRegular\fontsize{9.5}{11}\selectfont"


def _f(v):
    s = ("%.3f" % v).rstrip("0").rstrip(".")
    return "0" if s in ("", "-0") else s


def _n(x, y, t, anc="center", col="otInk", extra=""):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,font=%s%s] at (%s,%s) {%s};" % (anc, col, _FT, extra, _f(x), _f(y), t)


def _tk(L):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]"] + L + [r"\end{tikzpicture}"])


def _chaine(valeurs, ops, couleurs, sens=1):
    """Cases de valeurs reliées par des flèches portant l'opération ; sens=-1 : flèches vers la gauche."""
    L, w, gap = [], 1.15, 1.25
    for i, (v, c) in enumerate(zip(valeurs, couleurs)):
        x = i * (w + gap)
        L.append(r"\filldraw[fill=%s,draw=otNavy,line width=.8pt,rounded corners=2pt] (%s,0) rectangle (%s,.6);"
                 % (c, _f(x), _f(x + w)))
        L.append(_n(x + w / 2, .3, v))
    for i, op in enumerate(ops):
        xa, xb = i * (w + gap) + w + .08, (i + 1) * (w + gap) - .08
        if sens < 0:
            xa, xb = xb, xa
        L.append(r"\draw[%s,line width=.9pt,-{Stealth[length=2.2mm]}] (%s,.3) -- (%s,.3);" % (_GV, _f(xa), _f(xb)))
        L.append(_n((xa + xb) / 2, .4, op, "south", _GV))
    return L


# ============================================================== 3104
def tr3104_q4():
    L = _chaine([r"$x$", r"$4x$", r"$4x + 6$"], [r"$\times 4$", r"$+ 6$"], ["otSky", "otSky", "otGreen!30"])
    L.append(_n(3.0, -.15, r"avec $5$ : $5 \times 4 + 6 = 26$", "north", _GV))
    TRX["3104_q4"] = [4 * v + 6 for v in (5, 2.5, 0)]
    return _tk(L)


def tr3104_q5():
    L = _chaine([r"$11$", r"$44$", r"$50$"], [r"$\div 4$", r"$- 6$"], ["otGreen!30", "otSky", "otSky"], sens=-1)
    L.append(_n(3.0, -.15, r"on remonte le programme : $50 - 6 = 44$, puis $44 \div 4 = 11$", "north", _GV))
    TRX["3104_q5"] = ((50 - 6) / 4, 4 * 11 + 6)
    return _tk(L)


FIGURES["tr3104_q4"] = tr3104_q4()
FIGURES["tr3104_q5"] = tr3104_q5()


# ============================================================== 3106 : la condition « réponse < 12 »
def tr3106_q3():
    u = .42
    X = lambda a: (a - 8) * u
    L = [r"\draw[otNavy,line width=.8pt,-{Stealth[length=2mm]}] (%s,0) -- (%s,0);" % (_f(X(7.5)), _f(X(16.6)))]
    for a in range(8, 17):
        L.append(r"\draw[otNavy,line width=.6pt] (%s,-.07) -- (%s,.07);" % (_f(X(a)), _f(X(a))))
        L.append(_n(X(a), -.12, r"$%d$" % a, "north", "otMuted"))
    L.append(r"\draw[%s,line width=3pt,opacity=.55] (%s,.22) -- (%s,.22);" % (_GV, _f(X(7.6)), _f(X(12) - .1)))
    L.append(r"\draw[otGreenDark,line width=1pt,fill=white] (%s,.22) circle (.09);" % _f(X(12)))
    L.append(_n(X(9.5), .34, r"réponse $< 12$ vrai : $6$ €", "south", _GV))
    L.append(r"\draw[otOrange!85!black,line width=3pt,opacity=.55] (%s,-.62) -- (%s,-.62);" % (_f(X(12)), _f(X(16.4))))
    L.append(r"\fill[otOrange!85!black] (%s,-.62) circle (.09);" % _f(X(12)))
    L.append(_n(X(14.2), -.74, r"faux : $9$ €", "north", "otOrange!85!black"))
    L.append(_n(X(12), -1.25, r"$12 < 12$ est faux : à $12$ ans, $9$ €", "north", "otNavy"))
    TRX["3106_q3"] = (12 < 12, [6 if a < 12 else 9 for a in (10, 12, 15)])
    return _tk(L)


FIGURES["tr3106_q3"] = tr3106_q3()


# ============================================================== 3114 : revenir en (0 ; 0)
def tr3114_q4():
    u = .045
    L = []
    for k in range(0, 61, 20):
        L.append(r"\draw[otRule,line width=.4pt] (%s,0) -- (%s,%s);" % (_f(k * u), _f(k * u), _f(60 * u)))
        L.append(r"\draw[otRule,line width=.4pt] (0,%s) -- (%s,%s);" % (_f(k * u), _f(60 * u), _f(k * u)))
        L.append(_n(k * u, -.1, r"$%d$" % k, "north", "otMuted"))
        if k:
            L.append(_n(-.1, k * u, r"$%d$" % k, "east", "otMuted"))
    aller = [(0, 0), (20, 0), (40, 0), (40, 20), (40, 40), (40, 60), (20, 60)]
    L.append(r"\draw[otNavy,line width=1.2pt] %s;" % " -- ".join("(%s,%s)" % (_f(a * u), _f(b * u)) for a, b in aller))
    retour = [(20, 60), (0, 60), (0, 40), (0, 20), (0, 0)]
    for (a, b), (c, d) in zip(retour, retour[1:]):
        L.append(r"\draw[%s,line width=1.4pt,dash pattern=on 3pt off 2pt,-{Stealth[length=2mm]}] (%s,%s) -- (%s,%s);"
                 % (_GV, _f(a * u), _f(b * u), _f(c * u), _f(d * u)))
    L.append(r"\fill[otNavy] (%s,%s) circle (2pt);" % (_f(20 * u), _f(60 * u)))
    L.append(r"\fill[%s] (0,0) circle (2.2pt);" % _GV)
    L.append(_n(60 * u + .25, 60 * u - .1, r"en vert : $1$ fois gauche,\\puis $3$ fois bas", "north west", _GV, ",align=left"))
    TRX["3114_q4"] = (len(retour) - 1, retour[-1])
    return _tk(L)


FIGURES["tr3114_q4"] = tr3114_q4()


# ============================================================== 3115 : 30 + 15 n
def tr3115_q3():
    ux, uy = .38, .011
    L = []
    for v in (0, 50, 100, 150, 200):
        L.append(r"\draw[otRule,line width=.35pt] (0,%s) -- (%s,%s);" % (_f(v * uy), _f(12.6 * ux), _f(v * uy)))
        L.append(_n(-.1, v * uy, r"$%d$" % v, "east", "otMuted"))
    for n in range(0, 13, 2):
        L.append(_n(n * ux, -.1, r"$%d$" % n, "north", "otMuted"))
    L.append(r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (0,0) -- (%s,0);" % _f(13 * ux))
    L.append(r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (0,0) -- (0,%s);" % _f(225 * uy))
    L.append(r"\draw[otOrange!85!black,line width=1pt,dash pattern=on 4pt off 2.5pt] (0,%s) -- (%s,%s);"
             % (_f(200 * uy), _f(12.6 * ux), _f(200 * uy)))
    L.append(_n(12.7 * ux, 200 * uy, r"vélo : $200$ €", "west", "otOrange!85!black"))
    for n in range(13):
        v = 30 + 15 * n
        col = _GV if n == 12 else "otNavy"
        L.append(r"\fill[%s] (%s,%s) circle (%s);" % (col, _f(n * ux), _f(v * uy), "2.4pt" if n == 12 else "1.7pt"))
    L.append(_n(12 * ux, 210 * uy + .08, r"$210$", "south", _GV))
    L.append(_n(6 * ux, -.55, r"semaines $n$ ; tirelire $= 30 + 15 \times n$", "north", "otNavy"))
    TRX["3115_q3"] = ([30 + 15 * n for n in range(9)], next(n for n in range(30) if 30 + 15 * n >= 200))
    return _tk(L)


FIGURES["tr3115_q3"] = tr3115_q3()
