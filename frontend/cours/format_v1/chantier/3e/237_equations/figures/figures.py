# -*- coding: utf-8 -*-
"""Figures de la notion « Équations » (3e), style des livres.

Compilées par outils/figures_livre.py. Bleu marine = données, vert foncé = éléments
de réponse (corrigés), orange = repères d'aide.
"""

PREAMBULE_EXTRA = r"""
\tikzset{
  txt/.style={font=\otMedium\fontsize{9}{11}\selectfont,inner sep=0pt,text=otInk},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,inner sep=0pt,text=otMuted},
  boite/.style={draw=otNavy,fill=otSky,line width=.8pt,rounded corners=1pt},
  masse/.style={draw=otOrange!80!black,fill=otOrange!25,line width=.8pt},
  accol/.style={decorate,decoration={brace,amplitude=5pt},otMuted,line width=.7pt},
}
\newcommand{\coteV}[4][0.35]{\draw[cote] ($(#2)!#1cm!90:(#3)$) -- ($(#3)!#1cm!-90:(#2)$) node[midway,coteTexte,text=otGreenDark]{#4};
  \draw[otMuted!70,line width=.4pt] (#2) -- ($(#2)!#1cm+2pt!90:(#3)$) (#3) -- ($(#3)!#1cm+2pt!-90:(#2)$);}
"""

V = r"\textcolor{otGreenDark}{%s}"


def figure(corps, opt="line cap=round"):
    return "\n".join([r"\begin{tikzpicture}[%s]" % opt] + corps + [r"\end{tikzpicture}"])


# ================================================================== BALANCE
def plateau(cx, y0, n, m, vert=False):
    """Objets posés sur un plateau centré en cx (haut du plateau en y0) : n boîtes x et une masse m."""
    s = []
    lb, gap, lm = .56, .1, .78
    larg = n * lb + max(n - 1, 0) * gap + (gap + lm if (m and n) else (lm if m else 0))
    x = cx - larg / 2
    bord = "otGreenDark" if vert else "otNavy"
    fond = "otGreen!18" if vert else "otSky"
    for _ in range(n):
        s.append(r"\draw[boite,draw=%s,fill=%s] (%.3f,%.3f) rectangle (%.3f,%.3f);"
                 % (bord, fond, x, y0, x + lb, y0 + lb))
        s.append(r"\node[text=%s] at (%.3f,%.3f) {$x$};" % ("otGreenDark" if vert else "otInk", x + lb / 2, y0 + lb / 2))
        x += lb + gap
    if m:
        h = .5
        s.append(r"\draw[masse] (%.3f,%.3f) -- (%.3f,%.3f) -- (%.3f,%.3f) -- (%.3f,%.3f) -- cycle;"
                 % (x, y0, x + lm, y0, x + lm - .1, y0 + h, x + .1, y0 + h))
        s.append(r"\node[text=otInk] at (%.3f,%.3f) {$%s$};" % (x + lm / 2, y0 + h / 2, m))
    return s


def balance(g, d, oy=0, eg=None, ed=None, vert=False):
    """g, d : (n boîtes, masse) ; eg, ed : expressions écrites sous les plateaux."""
    E = 2.05
    s = [
        # socle et colonne
        r"\fill[otMuted!30] (-1,%.2f) -- (1,%.2f) -- (.6,%.2f) -- (-.6,%.2f) -- cycle;" % (oy, oy, oy + .25, oy + .25),
        r"\draw[otMuted,line width=.8pt] (-1,%.2f) -- (1,%.2f) -- (.6,%.2f) -- (-.6,%.2f) -- cycle;" % (oy, oy, oy + .25, oy + .25),
        r"\draw[otMuted,line width=2.2pt] (0,%.2f) -- (0,%.2f);" % (oy + .25, oy + 1.1),
        r"\fill[otMuted] (0,%.2f) circle (2.4pt);" % (oy + 1.1),
        # fléau
        r"\draw[otNavy,line width=1.6pt] (%.2f,%.2f) -- (%.2f,%.2f);" % (-E, oy + 1.1, E, oy + 1.1),
    ]
    for cx in (-E, E):
        s += [r"\draw[otNavy,line width=1.6pt] (%.2f,%.2f) -- (%.2f,%.2f);" % (cx, oy + 1.1, cx, oy + 1.45),
              r"\draw[otNavy,line width=1.8pt] (%.2f,%.2f) -- (%.2f,%.2f);" % (cx - 1.75, oy + 1.5, cx + 1.75, oy + 1.5)]
    s += plateau(-E, oy + 1.6, *g, vert=vert)
    s += plateau(E, oy + 1.6, *d, vert=vert)
    c = "otGreenDark" if vert else "otInk"
    if eg:
        s.append(r"\node[text=%s] at (%.2f,%.2f) {$%s$};" % (c, -E, oy + .6, eg))
    if ed:
        s.append(r"\node[text=%s] at (%.2f,%.2f) {$%s$};" % (c, E, oy + .6, ed))
    return s


def fleche(t):
    return [r"\draw[otOrange!90!black,line width=1pt,-{Stealth[length=2.4mm]}] (%s,2.9) -- (%s,2.4);" % (x, x) for x in (-3.15, 3.15)] \
        + [r"\node[txt] at (0,2.65) {%s};" % t]


FIGURES = {}

# cours et fiche : 3x + 2 = x + 8, puis 2x = 6
FIGURES["cours_balance"] = figure(
    balance((3, "2"), (1, "8"), oy=3.1, eg="3x + 2", ed="x + 8")
    + fleche("on enlève $x$ et $2$ sur chaque plateau")
    + balance((2, None), (0, "6"), oy=0, eg="2x", ed="6", vert=True)
    + [r"\node[txt,text=otGreenDark,anchor=west] at (-3.8,-.45) {donc $x = 6 \div 2 = 3$};"])

# exercice 2201 : 4x + 3 = x + 12
FIGURES["ex2201_enonce"] = figure(balance((4, "3"), (1, "12")))
FIGURES["ex2201_corrige"] = figure(
    balance((4, "3"), (1, "12"), oy=3.1, eg="4x + 3", ed="x + 12")
    + fleche("on enlève $x$ et $3$ sur chaque plateau")
    + balance((3, None), (0, "9"), oy=0, eg="3x", ed="9", vert=True)
    + [r"\node[txt,text=otGreenDark,anchor=west] at (-3.8,-.45) {donc $x = 9 \div 3 = 3$};"])


# ================================================================== COURBES
def axe(opts, corps):
    return "\n".join([r"\begin{tikzpicture}", r"\begin{axis}[otWeb, %s]" % opts] + corps
                     + [r"\end{axis}", r"\end{tikzpicture}"])


def produit_cours():
    return axe(
        r"width=7.4cm, height=6.4cm, xmin=-4.4, xmax=3.6, ymin=-7, ymax=8.4,"
        r"xtick={-4,-2,-1,1,3}, ytick={-4,-2,2,4,6}",
        [r"\addplot[courbe,domain=-4.2:3.2] {(x-2)*(x+3)};",
         r"\fill[otGreenDark] (axis cs:-3,0) circle (2.6pt);",
         r"\fill[otGreenDark] (axis cs:2,0) circle (2.6pt);",
         r"\node[text=otGreenDark,anchor=north east,inner sep=1pt] at (axis cs:-3.1,-.35) {$-3$};",
         r"\node[text=otGreenDark,anchor=north west,inner sep=1pt] at (axis cs:2.1,-.35) {$2$};",
])


FIGURES["cours_produit"] = produit_cours()


def tarifs_cours():
    return axe(
        r"width=6.6cm, height=5.6cm, xmin=0, xmax=10.6, ymin=0, ymax=56,"
        r"xtick={1,2,3,4,5,7,8,9,10}, ytick={10,20,40,50}, xlabel={séances}, ylabel={prix en €},"
        r"every axis x label/.style={at={(axis cs:10.6,0)},anchor=north east,yshift=-14pt,font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted},"
        r"every axis y label/.style={at={(axis cs:0,56)},anchor=south west,font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted}",
        [r"\addplot[courbe,domain=0:10] {5*x};",
         r"\addplot[courbe2,domain=0:10] {3*x+12};",
         r"\draw[guide] (axis cs:6,0) -- (axis cs:6,30) -- (axis cs:0,30);",
         r"\fill[otGreenDark] (axis cs:6,30) circle (2.6pt);",
         r"\node[text=otGreenDark,anchor=north,inner sep=1pt,yshift=-2.5pt] at (axis cs:6,0) {$6$};",
         r"\node[text=otGreenDark,anchor=east,inner sep=1pt,xshift=-2pt] at (axis cs:0,30) {$30$};",
         r"\node[text=otNavy,anchor=west] at (axis cs:10.1,50) {$y = 5x$};",
         r"\node[text=otGreenDark,anchor=west] at (axis cs:10.1,42) {$y = 3x + 12$};"])


FIGURES["cours_tarifs"] = tarifs_cours()


def graphe_2214(corr):
    c = [r"\addplot[courbe,domain=-2.2:4.2] {(x+1)*(x-3)};",
         r"\draw[seuil] (axis cs:-2.6,-3) -- (axis cs:4.6,-3);",
         r"\node[text=otOrange!80!black,anchor=west] at (axis cs:4.65,-3) {$y = -3$};",
         r"\node[text=otNavy,anchor=west] at (axis cs:3.3,6.3) {$\mathcal{C}_f$};"]
    if corr:
        c += [r"\fill[otGreenDark] (axis cs:-1,0) circle (2.6pt);",
              r"\fill[otGreenDark] (axis cs:3,0) circle (2.6pt);",
              r"\fill[otGreenDark] (axis cs:0,-3) circle (2.6pt);",
              r"\fill[otGreenDark] (axis cs:2,-3) circle (2.6pt);"]
    return axe(
        r"width=6.6cm, height=6.2cm, xmin=-2.6, xmax=4.6, ymin=-4.8, ymax=7,"
        r"xtick={-2,-1,1,2,3,4}, xticklabels={}, ytick={-4,2,4,6},"
        # la courbe passe à gauche de la graduation -2 : son étiquette va à droite de l'axe
        r"extra y ticks={-2}, extra y tick style={grid=major,yticklabel style={anchor=south west,xshift=3.5pt}}",
        c)


FIGURES["ex2214_enonce"] = graphe_2214(False)
FIGURES["ex2214_corrige"] = graphe_2214(True)

XLAB = {
    "ex2214_enonce": [(-2, "c", "-2"), (-1, "g", "-1"), (1, "c", "1"), (2, "c", "2"), (3, "d", "3"), (4, "c", "4")],
    "ex2214_corrige": [(-2, "c", "-2"), (-1, "g", "-1"), (1, "c", "1"), (2, "c", "2"), (3, "d", "3"), (4, "c", "4")],
}


def graphe_2220(corr):
    c = [r"\addplot[courbe,domain=0:14] {9*x};",
         r"\addplot[courbe2,domain=0:14] {40+4*x};",
         r"\node[text=otNavy,anchor=west] at (axis cs:14.2,126) {tarif A};",
         r"\node[text=otGreenDark,anchor=west] at (axis cs:14.2,96) {tarif B};"]
    if corr:
        c += [r"\draw[guide] (axis cs:8,0) -- (axis cs:8,72) -- (axis cs:0,72);",
              r"\fill[otGreenDark] (axis cs:8,72) circle (2.6pt);",
              r"\node[text=otGreenDark,anchor=north,inner sep=1pt,yshift=-2.5pt] at (axis cs:8,0) {$8$};",
              r"\node[text=otGreenDark,anchor=east,inner sep=1pt,xshift=-2pt] at (axis cs:0,72) {$72$};"]
    xt = "{2,4,6,10,12,14}" if corr else "{2,4,6,8,10,12,14}"
    return axe(
        r"width=7.2cm, height=6cm, xmin=0, xmax=15, ymin=0, ymax=136,"
        r"xtick=%s, ytick={20,40,60,80,100,120}, minor xtick={1,3,...,15}, minor ytick={10,30,...,130},"
        r"grid=both, minor grid style={otRule!45,line width=.3pt},"
        r"xlabel={séances}, ylabel={prix en €},"
        r"every axis x label/.style={at={(axis cs:15,0)},anchor=north east,yshift=-14pt,font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted},"
        r"every axis y label/.style={at={(axis cs:0,136)},anchor=south west,font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted}" % xt,
        c)


FIGURES["ex2220_enonce"] = graphe_2220(False)
FIGURES["ex2220_corrige"] = graphe_2220(True)


# ================================================================== SCHÉMAS DE SITUATION
def billets(corr):
    L, H = 8.0, .9
    a = L * 12 / 28
    s = [r"\fill[otSky] (0,0) rectangle (%.2f,%.2f);" % (a, H),
         r"\fill[otOrange!18] (%.2f,0) rectangle (%.2f,%.2f);" % (a, L, H),
         r"\draw[otNavy,line width=.9pt] (0,0) rectangle (%.2f,%.2f);" % (L, H),
         r"\draw[otNavy,line width=.9pt] (%.2f,0) -- (%.2f,%.2f);" % (a, a, H),
         r"\node[txt] at (%.2f,%.2f) {billets jeunes};" % (a / 2, H / 2),
         r"\node[txt] at (%.2f,%.2f) {autres billets};" % ((a + L) / 2, H / 2),
         r"\draw[accol] (0,%.2f) -- (%.2f,%.2f);" % (H + .12, a, H + .12),
         r"\draw[accol] (%.2f,%.2f) -- (%.2f,%.2f);" % (a, H + .12, L, H + .12),
         r"\draw[accol] (%.2f,-.12) -- (0,-.12);" % L]
    if corr:
        s += [r"\node[text=otGreenDark,anchor=south] at (%.2f,%.2f) {$12$ billets à $6$ € : $72$ €};" % (a / 2, H + .38),
              r"\node[text=otGreenDark,anchor=south] at (%.2f,%.2f) {$16$ billets à $10$ € : $160$ €};" % ((a + L) / 2, H + .38),
              r"\node[text=otGreenDark,anchor=north] at (%.2f,-.4) {$28$ billets, $72 + 160 = 232$ €};" % (L / 2)]
    else:
        s += [r"\node[anchor=south] at (%.2f,%.2f) {$x$ billets à $6$ €};" % (a / 2, H + .38),
              r"\node[anchor=south] at (%.2f,%.2f) {$28 - x$ billets à $10$ €};" % ((a + L) / 2, H + .38),
              r"\node[anchor=north] at (%.2f,-.4) {$28$ billets en tout, $232$ €};" % (L / 2)]
    return figure(s)


FIGURES["ex2215_enonce"] = billets(False)
FIGURES["ex2215_corrige"] = billets(True)


def rectangle(corr):
    L, l = 5.4, 3.3
    s = [r"\fill[otSky] (0,0) rectangle (%.2f,%.2f);" % (L, l),
         r"\draw[geoTrait] (0,0) rectangle (%.2f,%.2f);" % (L, l),
         r"\coordinate (A) at (0,0); \coordinate (B) at (%.2f,0); \coordinate (C) at (%.2f,%.2f); \coordinate (D) at (0,%.2f);" % (L, L, l, l),
         r"\angledroit{B}{A}{D} \angledroit{A}{B}{C} \angledroit{B}{C}{D} \angledroit{C}{D}{A}"]
    s += [r"\cote[.45]{B}{A}{$x + 7$}", r"\cote[.45]{A}{D}{$x$}"]
    if corr:
        s += [r"\node[txt,text=otGreenDark] at (%.2f,%.2f) {largeur : $x = 11$ cm};" % (L / 2, l * .64),
              r"\node[txt,text=otGreenDark] at (%.2f,%.2f) {longueur : $x + 7 = 18$ cm};" % (L / 2, l * .36)]
    else:
        s += [r"\node[txt] at (%.2f,%.2f) {périmètre : $58$ cm};" % (L / 2, l / 2)]
    return figure(s)


FIGURES["ex2216_enonce"] = rectangle(False)
FIGURES["ex2216_corrige"] = rectangle(True)


def aires(corr):
    u = .42
    c, a, b = 6 * u, 4 * u, 9 * u
    ox = c + 1.6
    s = [r"\fill[otSky] (0,0) rectangle (%.2f,%.2f);" % (c, c),
         r"\draw[geoTrait] (0,0) rectangle (%.2f,%.2f);" % (c, c),
         r"\fill[otOrange!18] (%.2f,0) rectangle (%.2f,%.2f);" % (ox, ox + b, a),
         r"\draw[geoTrait] (%.2f,0) rectangle (%.2f,%.2f);" % (ox, ox + b, a),
         r"\coordinate (A) at (0,0); \coordinate (B) at (%.2f,0); \coordinate (C) at (%.2f,%.2f); \coordinate (D) at (0,%.2f);" % (c, c, c, c),
         r"\coordinate (E) at (%.2f,0); \coordinate (F) at (%.2f,0); \coordinate (G) at (%.2f,%.2f); \coordinate (H) at (%.2f,%.2f);" % (ox, ox + b, ox + b, a, ox, a),
         r"\angledroit{B}{A}{D} \angledroit{F}{E}{H}"]
    s += [r"\cote[.45]{B}{A}{$x + 2$}", r"\cote[.45]{A}{D}{$x + 2$}",
          r"\cote[.45]{F}{E}{$x + 5$}", r"\cote[.45]{E}{H}{$x$}"]
    if corr:
        s += [r"\node[txt,text=otGreenDark] at (%.2f,%.2f) {côté $6$ cm};" % (c / 2, c * .62),
              r"\node[txt,text=otGreenDark] at (%.2f,%.2f) {aire $36$ cm²};" % (c / 2, c * .38),
              r"\node[txt,text=otGreenDark] at (%.2f,%.2f) {$4$ cm sur $9$ cm};" % (ox + b / 2, a * .66),
              r"\node[txt,text=otGreenDark] at (%.2f,%.2f) {aire $36$ cm²};" % (ox + b / 2, a * .34)]
    else:
        s += [r"\node[txt] at (%.2f,%.2f) {carré};" % (c / 2, c / 2),
              r"\node[txt] at (%.2f,%.2f) {rectangle};" % (ox + b / 2, a / 2)]
    return figure(s)


FIGURES["ex2219_enonce"] = aires(False)
FIGURES["ex2219_corrige"] = aires(True)


def ages(corr):
    xs = (0, 3.8, 6.3)
    s = [r"\draw[otMuted,line width=.8pt,-{Stealth[length=2.4mm]}] (-.6,0) -- (7.2,0);",
         r"\node[petit,anchor=west] at (7.3,0) {temps};"]
    quand = ("il y a $7$ ans", "aujourd'hui", "dans $5$ ans")
    if corr:
        age = (V % "$12$ ans", V % "$19$ ans", V % "$24$ ans")
    else:
        age = ("$x - 7$", "$x$", "$x + 5$")
    for x, q, g in zip(xs, quand, age):
        s += [r"\draw[otNavy,line width=1pt] (%.2f,-.12) -- (%.2f,.12);" % (x, x),
              r"\fill[otNavy] (%.2f,0) circle (2.2pt);" % x,
              r"\node[petit,anchor=south] at (%.2f,.3) {%s};" % (x, q),
              r"\node[anchor=north] at (%.2f,-.3) {%s};" % (x, g)]
    s += [r"\draw[accol] (%.2f,.85) -- (%.2f,.85) node[midway,above=8pt,petit] {$7$ ans};" % (xs[0], xs[1]),
          r"\draw[accol] (%.2f,.85) -- (%.2f,.85) node[midway,above=8pt,petit] {$5$ ans};" % (xs[1], xs[2])]
    if corr:
        s.append(r"\node[txt,text=otGreenDark] at (3.15,-1.45) {$24 = 2 \times 12$ : l'âge dans $5$ ans est le double};")
    else:
        s.append(r"\node[txt] at (3.15,-1.45) {âge dans $5$ ans $=$ double de l'âge d'il y a $7$ ans};")
    return figure(s)


FIGURES["ex2221_enonce"] = ages(False)
FIGURES["ex2221_corrige"] = ages(True)


# ------------------------------------------------------------------ reprise des schémas (17/11)
def _b(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


def deux_tarifs_barres():
    u, H = .9, .55
    s = []

    def bloc(x, y, w, txt, fond, bord):
        s.append(r"\filldraw[fill=%s,draw=%s,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (fond, bord, _b(x), _b(y), _b(x + w), _b(y + H)))
        s.append(r"\node[text=otInk] at (%s,%s) {%s};" % (_b(x + w / 2), _b(y + H / 2), txt))

    for i in range(5):
        bloc(i * u, 0, u, "$x$", "otSky" if i < 3 else "otGreen!30", "otNavy" if i < 3 else "otGreenDark")
    for i in range(3):
        bloc(i * u, -.85, u, "$x$", "otSky", "otNavy")
    bloc(3 * u, -.85, 2 * u, "$12$", "otOrange!25", "otOrange!85!black")
    s.append(r"\node[anchor=east,text=otInk] at (-.2,%s) {tarif A : $5x$};" % _b(H / 2))
    s.append(r"\node[anchor=east,text=otInk] at (-.2,%s) {tarif B : $3x + 12$};" % _b(-.85 + H / 2))
    s.append(r"\draw[otMuted,line width=.6pt,dash pattern=on 2pt off 2pt] (%s,%s) -- (%s,%s);" % (_b(3 * u), _b(H + .15), _b(3 * u), _b(-.95)))
    s.append(r"\node[anchor=north west,text=otGreenDark,align=left] at (-2.6,-1.05) {même prix : on enlève $3x$ des deux côtés, les deux $x$ verts valent $12$ :\\$2x = 12$, donc $x = 6$ séances};")
    return figure(s)


FIGURES["cours_tarifs_barres"] = deux_tarifs_barres()


# ================================================================== TRANSITION TEXTE → IMAGES (29/11)
def _f(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


def _tz(*corps):
    return "\n".join([r"\begin{tikzpicture}", *corps, r"\end{tikzpicture}"])


PETIT = r"\otRegular\fontsize{9}{10}\selectfont"
ORANGE = "otOrange!85!black"


def _pile(etapes, ops, coul_fin="otGreenDark", dy=1.2):
    """Résolution en colonne : une équation par boîte, l'opération faite des deux côtés à droite de la flèche."""
    s = []
    for i, e in enumerate(etapes):
        c = coul_fin if i == len(etapes) - 1 else "otNavy"
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (p%d) at (0,%s) {%s};" % (c, c, i, _f(-dy * i), e))
    for i, o in enumerate(ops):
        s.append(r"\draw[otMuted,line width=.8pt,-{Stealth[length=2mm]}] (p%d.south) -- (p%d.north);" % (i, i + 1))
        if o:
            s.append(r"\node[anchor=west,text=%s,font=%s] at (.25,%s) {%s};" % (ORANGE, PETIT, _f(-dy * i - dy / 2), o))
    return _tz(*s)


def _membres(gauche, droite, signe, verdict, coul):
    return _tz(
        r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=5pt,align=center,text=otInk] at (0,0) {%s};" % gauche,
        r"\node[text=%s,font=\Large] at (2.65,0) {$%s$};" % (coul, signe),
        r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=5pt,align=center,text=otInk] at (5.3,0) {%s};" % droite,
        r"\node[anchor=north,text=%s] at (2.65,-.75) {%s};" % (coul, verdict))


def _branches(haut, g1, g2, d1, d2, note=None):
    s = [r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=otInk] (h) at (0,0) {%s};" % haut,
         r"\node[draw=otNavy,line width=.7pt,rounded corners=3pt,inner sep=4pt,text=otInk] (g) at (-2.1,-1.3) {%s};" % g1,
         r"\node[draw=otNavy,line width=.7pt,rounded corners=3pt,inner sep=4pt,text=otInk] (d) at (2.1,-1.3) {%s};" % d1,
         r"\node[draw=otGreenDark,line width=.8pt,rounded corners=3pt,inner sep=4pt,text=otGreenDark] (g2) at (-2.1,-2.6) {%s};" % g2,
         r"\node[draw=otGreenDark,line width=.8pt,rounded corners=3pt,inner sep=4pt,text=otGreenDark] (d2) at (2.1,-2.6) {%s};" % d2,
         r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (h.south) -- (g.north);",
         r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (h.south) -- (d.north);",
         r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (g.south) -- (g2.north);",
         r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (d.south) -- (d2.north);",
         r"\node[text=%s] at (0,-1.3) {ou};" % ORANGE]
    if note:
        s.append(r"\node[anchor=north,text=%s,font=%s,align=center] at (0,-3.1) {%s};" % (ORANGE, PETIT, note))
    return _tz(*s)


def _parabole(lignes, legende=None, U=.55, V=.11):
    """Courbe de y = x² ; lignes = [(a, texte, couleur)] : droite y = a et ses points d'intersection."""
    s = [r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (%s,0) -- (%s,0);" % (_f(-4.8 * U), _f(4.9 * U)),
         r"\draw[otMuted,line width=.6pt,-{Stealth[length=2mm]}] (0,%s) -- (0,%s);" % (_f(-11 * V), _f(24 * V)),
         r"\draw[otNavy,line width=1.3pt,domain=-4.6:4.6,samples=80] plot ({\x*%s},{\x*\x*%s});" % (_f(U), _f(V)),
         r"\node[anchor=south west,text=otNavy,font=%s] at (%s,%s) {$y = x^2$};" % (PETIT, _f(4.65 * U), _f(21 * V))]
    for k in (-4, -2, 2, 4):
        s.append(r"\draw[otMuted,line width=.5pt] (%s,-.06) -- (%s,.06);" % (_f(k * U), _f(k * U)))
        s.append(r"\node[anchor=north,text=otMuted,font=%s] at (%s,-.08) {$%d$};" % (PETIT, _f(k * U), k))
    for a, txt, coul in lignes:
        s.append(r"\draw[%s,line width=.8pt,dash pattern=on 4pt off 2.5pt] (%s,%s) -- (%s,%s);" % (coul, _f(-4.8 * U), _f(a * V), _f(4.8 * U), _f(a * V)))
        if a > 0:
            r = a ** .5
            for x in (-r, r):
                s.append(r"\fill[%s] (%s,%s) circle (2.5pt);" % (coul, _f(x * U), _f(a * V)))
        elif a == 0:
            s.append(r"\fill[%s] (0,0) circle (2.5pt);" % coul)
        if txt:
            s.append(r"\node[anchor=west,text=%s,font=%s] at (%s,%s) {%s};" % (coul, PETIT, _f(4.95 * U), _f(a * V), txt))
    if legende:
        s.append(r"\node[anchor=north,text=otGreenDark] at (0,%s) {%s};" % (_f(-11 * V - .3), legende))
    return _tz(*s)


# ---------------------------------------------------------------- cours
FIGURES["tr_cours_test"] = _membres(r"à gauche\\$4 \times 3 - 1 = 11$", r"à droite\\$2 \times 3 + 5 = 11$", "=",
                                    r"les deux membres sont égaux : $3$ est solution", "otGreenDark")
FIGURES["tr_cours_etapes"] = _pile([r"$5x - 7 = 2x + 8$", r"$3x - 7 = 8$", r"$3x = 15$", r"$x = 5$"],
                                   [r"$-2x$ des deux côtés", r"$+7$ des deux côtés", r"$\div 3$ des deux côtés"])
FIGURES["tr_cours_x2a"] = _parabole([(9, r"$a = 9 > 0$ : deux solutions", "otGreenDark"), (0, r"$a = 0$ : une solution", ORANGE),
                                     (-6, r"$a = -6 < 0$ : aucune", "otRed!75!black")])
FIGURES["tr_cours_probleme"] = _pile([r"1. choisir l’inconnue $x$", r"2. exprimer les quantités avec $x$", r"3. écrire l’équation",
                                      r"4. la résoudre", r"5. vérifier et conclure par une phrase"], ["", "", "", ""], dy=1.0)

# ---------------------------------------------------------------- énoncés
FIGURES["tr_en2202"] = _tz(*[r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=otInk] at (%s,0) {%s};" % (_f(k * 3.2), t)
                             for k, t in enumerate((r"$+\,5$ \ $\leftrightarrow$ \ $-\,5$", r"$\times\,4$ \ $\leftrightarrow$ \ $\div\,4$"))] + [
    r"\node[anchor=north,text=otMuted,font=%s] at (1.6,-.45) {on défait une opération par l’opération inverse, des deux côtés};" % PETIT])
FIGURES["tr_en2206"] = figure(balance((2, "5"), (0, "11")))
FIGURES["tr_en2210"] = _tz(
    r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=6pt,text=otInk] (h) at (0,0) {$A \times B = 0$};",
    r"\node[draw=otGreenDark,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=otGreenDark] (g) at (-1.8,-1.4) {$A = 0$};",
    r"\node[draw=otGreenDark,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=otGreenDark] (d) at (1.8,-1.4) {$B = 0$};",
    r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (h.south) -- (g.north);",
    r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (h.south) -- (d.north);",
    r"\node[text=%s] at (0,-1.4) {ou};" % ORANGE)
FIGURES["tr_en2211"] = _parabole([])
FIGURES["tr_en2213"] = _tz(*[r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,align=center,text=otInk,minimum width=2.7cm] at (%s,0) {\textcolor{%s}{%s}\\[2pt]%s};"
                             % (c, _f(k * 3.0), c, t, ex) for k, (t, ex, c) in enumerate((
                                 ("premier degré", r"$ax + b = cx + d$", "otNavy"), ("produit nul", r"$(\ldots)(\ldots) = 0$", "otGreenDark"),
                                 (r"type $x^2 = a$", r"$x^2 = 25$", ORANGE)))])

# ---------------------------------------------------------------- corrigés
FIGURES["tr2202_q4"] = _pile([r"$7x - 5 = 30$", r"$7x = 35$", r"$x = 5$"], [r"$+5$ des deux côtés", r"$\div 7$ des deux côtés"])
FIGURES["tr2202_q5"] = _pile([r"$5 - 3x = 11$", r"$-3x = 6$", r"$x = -2$"], [r"$-5$ des deux côtés", r"$\div (-3)$ des deux côtés"])
FIGURES["tr2203_q2"] = _pile([r"$3x + 3 = -12$", r"$3x = -15$", r"$x = -5$"], [r"$-3$ des deux côtés", r"$\div 3$ des deux côtés"])
FIGURES["tr2204_q2"] = _pile([r"$6x - 15 = 4x + 9$", r"$2x - 15 = 9$", r"$2x = 24$", r"$x = 12$"],
                             [r"$-4x$ des deux côtés", r"$+15$ des deux côtés", r"$\div 2$ des deux côtés"])
_U = 9.0
_s = [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (-.2,0) -- (%s,0);" % _f(_U + .4)]
for _k in range(11):
    _s.append(r"\draw[otMuted,line width=.5pt] (%s,-.07) -- (%s,.07);" % (_f(_k * _U / 10), _f(_k * _U / 10)))
for _k in range(4):
    _s.append(r"\draw[otNavy,line width=.8pt] (%s,-.15) -- (%s,.15);" % (_f(_k * _U / 3), _f(_k * _U / 3)))
_s += [r"\node[anchor=north,text=otMuted,font=%s] at (0,-.18) {$2$};" % PETIT, r"\node[anchor=north,text=otMuted,font=%s] at (%s,-.18) {$2{,}3$};" % (PETIT, _f(3 * _U / 10)),
       r"\node[anchor=north,text=otMuted,font=%s] at (%s,-.18) {$2{,}4$};" % (PETIT, _f(4 * _U / 10)), r"\node[anchor=north,text=otMuted,font=%s] at (%s,-.18) {$3$};" % (PETIT, _f(_U)),
       r"\fill[otGreenDark] (%s,0) circle (2.6pt);" % _f(_U / 3),
       r"\node[anchor=south,text=otGreenDark] at (%s,.2) {$\dfrac{7}{3} = 2{,}333\ldots$};" % _f(_U / 3),
       r"\node[anchor=north,text=otGreenDark,align=center] at (%s,-.7) {$\dfrac{7}{3}$ tombe entre deux décimaux, à chaque zoom :\\pas d’écriture décimale exacte};" % _f(_U / 2)]
FIGURES["tr2205_q2"] = _tz(*_s)
FIGURES["tr2206_q1"] = _membres(r"à gauche\\$2 \times 3 + 5 = 11$", r"à droite\\$11$", "=", r"égalité vraie : $3$ est solution", "otGreenDark")
FIGURES["tr2206_q5"] = _membres(r"à gauche\\$(-1)^2 + 3 \times (-1) = -2$", r"à droite\\$2 \times (-1) - 1 = -3$", r"\neq",
                                r"égalité fausse : $-1$ n’est pas solution", ORANGE)
_s = []
for _k, (_t, _c) in enumerate(((r"$x$", "otNavy"), (r"$2x$", "otNavy"), (r"$19$", "otNavy"))):
    _s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,minimum width=1.1cm,inner sep=4pt,text=%s] (a%d) at (%s,0) {%s};" % (_c, _c, _k, _f(_k * 2.6), _t))
for _k, (_t, _c) in enumerate(((r"$6$", "otGreenDark"), (r"$12$", "otGreenDark"), (r"$19$", "otNavy"))):
    _s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,minimum width=1.1cm,inner sep=4pt,text=%s] (b%d) at (%s,-1.6) {%s};" % (_c, _c, _k, _f(_k * 2.6), _t))
_s += [r"\draw[otNavy,line width=.8pt,-{Stealth[length=2mm]}] (a0) -- node[above,text=otNavy,font=%s] {$\times 2$} (a1);" % PETIT,
       r"\draw[otNavy,line width=.8pt,-{Stealth[length=2mm]}] (a1) -- node[above,text=otNavy,font=%s] {$+7$} (a2);" % PETIT,
       r"\draw[otGreenDark,line width=.8pt,-{Stealth[length=2mm]}] (b2) -- node[below,text=otGreenDark,font=%s] {$-7$} (b1);" % PETIT,
       r"\draw[otGreenDark,line width=.8pt,-{Stealth[length=2mm]}] (b1) -- node[below,text=otGreenDark,font=%s] {$\div 2$} (b0);" % PETIT,
       r"\node[anchor=west,text=otNavy,font=%s] at (5.9,0) {la phrase : $2x + 7 = 19$};" % PETIT,
       r"\node[anchor=west,text=otGreenDark,font=%s] at (5.9,-1.6) {on défait : $x = 6$};" % PETIT]
FIGURES["tr2207_q1"] = _tz(*_s)
FIGURES["tr2208_q2"] = _pile([r"$\dfrac{x}{3} + \dfrac{x}{4} = 14$", r"$4x + 3x = 168$", r"$7x = 168$", r"$x = 24$"],
                             [r"$\times 12$ des deux côtés", r"on réduit", r"$\div 7$ des deux côtés"])
FIGURES["tr2209_q2"] = _pile([r"$4(x - 2) = 4x + 1$", r"$4x - 8 = 4x + 1$", r"$-8 = 1$ : toujours faux"],
                             [r"on développe", r"$-4x$ des deux côtés : les $x$ disparaissent"], coul_fin=ORANGE)
FIGURES["tr2210_q2"] = _branches(r"$(2x - 7)(x + 4) = 0$", r"$x = \dfrac{7}{2}$", r"$x = \dfrac{7}{2}$", r"$x + 4 = 0$", r"$x = -4$")
FIGURES["tr2210_q2"] = _branches(r"$(2x - 7)(x + 4) = 0$", r"$2x - 7 = 0$", r"$x = \dfrac{7}{2}$", r"$x + 4 = 0$", r"$x = -4$")
FIGURES["tr2211_q2"] = _parabole([(12, r"$y = 12$", "otGreenDark")], legende=r"$x = -\sqrt{12} \approx -3{,}46$ ou $x = \sqrt{12} \approx 3{,}46$")
FIGURES["tr2211_q4"] = _parabole([(-9, r"$y = -9$", ORANGE)], legende=r"la droite $y = -9$ ne coupe jamais la courbe : aucune solution")
FIGURES["tr2212_q2"] = _branches(r"$x^2 = 5x \iff x(x - 5) = 0$", r"$x = 0$", r"$x = 0$", r"$x - 5 = 0$", r"$x = 5$",
                                 note=r"diviser par $x$ fait perdre la solution $0$")
FIGURES["tr2212_q2"] = _branches(r"$x^2 - 5x = 0 \iff x(x - 5) = 0$", r"facteur $x$", r"$x = 0$", r"$x - 5 = 0$", r"$x = 5$",
                                 note=r"diviser par $x$ (comme Sami) fait perdre la solution $0$")
FIGURES["tr2213_q4"] = _branches(r"$(2x + 1)^2 = 9$", r"$2x + 1 = 3$", r"$x = 1$", r"$2x + 1 = -3$", r"$x = -2$")
_s = [r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt] (0,0) rectangle (4.2,2.2);",
      r"\draw[cote] (.04,2.5) -- (4.16,2.5);", r"\node[anchor=south,text=otInk] at (2.1,2.56) {$x + 7$};",
      r"\draw[cote] (-.3,.04) -- (-.3,2.16);", r"\node[anchor=east,text=otInk] at (-.38,1.1) {$x$};",
      r"\node[anchor=west,text=otGreenDark,align=left] at (4.6,1.1) {périmètre :\\$x + (x + 7) + x + (x + 7)$\\$= 2x + 2(x + 7) = 58$};"]
FIGURES["tr2216_q2"] = _tz(*_s)
_s = [r"\node[text=otMuted,font=%s] at (0,0) {$x$};" % PETIT, r"\node[text=otNavy,font=%s] at (0,-.6) {A : $x + 12$};" % PETIT,
      r"\node[text=%s,font=%s] at (0,-1.2) {B : $2x + 1$};" % (ORANGE, PETIT)]
for _k, _x in enumerate((10, 11, 12)):
    _X = 1.9 + _k * 1.3
    if _x == 11:
        _s.append(r"\fill[otGreen!25] (%s,-1.5) rectangle (%s,.3);" % (_f(_X - .55), _f(_X + .55)))
    _s += [r"\node[text=otInk] at (%s,0) {$%d$};" % (_f(_X), _x), r"\node[text=otNavy] at (%s,-.6) {$%d$};" % (_f(_X), _x + 12),
           r"\node[text=%s] at (%s,-1.2) {$%d$};" % (ORANGE, _f(_X), 2 * _x + 1)]
_s.append(r"\node[anchor=north,text=otGreenDark] at (3.2,-1.65) {$x + 12 = 2x + 1$ pour $x = 11$ : les deux donnent $23$};")
FIGURES["tr2217_q4"] = _tz(*_s)
_s = [r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt] (0,0) rectangle (3.4,.8);",
      r"\filldraw[fill=otOrange!20,draw=otNavy,line width=.8pt] (3.4,0) rectangle (8.0,.8);",
      r"\node[text=otNavy] at (1.7,.4) {$x$ jeunes};", r"\node[text=%s] at (5.7,.4) {$28 - x$ autres};" % ORANGE,
      r"\node[anchor=south,text=otNavy,font=%s] at (1.7,.9) {$6x$ €};" % PETIT, r"\node[anchor=south,text=%s,font=%s] at (5.7,.9) {$10(28 - x)$ €};" % (ORANGE, PETIT),
      r"\draw[decorate,decoration={brace,amplitude=5pt,mirror},otGreenDark,line width=.8pt] (0,-.12) -- (8.0,-.12);",
      r"\node[anchor=north,text=otGreenDark] at (4.0,-.45) {$28$ billets pour $232$ € : $6x + 10(28 - x) = 232$};"]
FIGURES["tr2215_q2"] = _tz(*_s)
_s = []
for _k, (_n, _a, _b) in enumerate(((5, 45, 60), (12, 108, 88))):
    _y = -_k * 1.7
    _s += [r"\node[anchor=east,text=otInk] at (-.15,%s) {$%d$ séances};" % (_f(_y - .3), _n),
           r"\fill[otNavy!55] (0,%s) rectangle (%s,%s);" % (_f(_y), _f(_a * .06), _f(_y + .4)),
           r"\node[anchor=west,text=otNavy,font=%s] at (%s,%s) {A : $%d$ €};" % (PETIT, _f(_a * .06 + .1), _f(_y + .2), _a),
           r"\fill[otGreen!70] (0,%s) rectangle (%s,%s);" % (_f(_y - .6), _f(_b * .06), _f(_y - .2)),
           r"\node[anchor=west,text=otGreenDark,font=%s] at (%s,%s) {B : $%d$ €};" % (PETIT, _f(_b * .06 + .1), _f(_y - .4), _b)]
_s.append(r"\node[anchor=north,text=otGreenDark] at (2.8,-2.55) {$5$ séances : A est moins cher ; $12$ séances : B est moins cher};")
FIGURES["tr2220_q4"] = _tz(*_s)
