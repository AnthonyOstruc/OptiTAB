# -*- coding: utf-8 -*-
"""Figures de la notion 256 (4e : équations et résolution de problèmes), style des livres.

Compilation : python outils/figures_livre.py <dossier_notion>
Balances de Roberval (chaque étape de résolution = une opération sur les deux
plateaux), schémas en barres des partages, frises du temps, figures de géométrie
des problèmes, droite des forfaits, route de la poursuite, frise de Diophante.
Bleu marine = données, vert foncé = éléments de réponse (corrigés), orange = repères.
"""
from math import sqrt, cos, sin, radians, atan2, degrees

PREAMBULE_EXTRA = r"""
\tikzset{
  txt/.style={font=\otMedium\fontsize{9}{11}\selectfont,inner sep=0pt,text=otInk},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,inner sep=0pt,text=otMuted},
  boite/.style={draw=otNavy,fill=otSky,line width=.8pt,rounded corners=1pt},
  masse/.style={draw=otOrange!80!black,fill=otOrange!25,line width=.8pt},
  accol/.style={decorate,decoration={brace,amplitude=5pt},otMuted,line width=.7pt},
  barre/.style={draw=otNavy,line width=.8pt},
  fleche/.style={otOrange!90!black,line width=1pt,-{Stealth[length=2.4mm]}},
  axe/.style={otMuted,line width=.7pt,-{Stealth[length=2.3mm]}},
}
% \coteSous[décalage]{A}{B}{texte} : cote horizontale (A à droite de B), texte vert écrit sous la flèche
\newcommand{\coteSous}[4][0.35]{\draw[cote] ($(#2)!#1cm!90:(#3)$) -- ($(#3)!#1cm!-90:(#2)$) node[midway,below=3pt,inner sep=1pt,text=otGreenDark]{#4};
  \draw[otMuted!70,line width=.4pt] (#2) -- ($(#2)!#1cm+2pt!90:(#3)$) (#3) -- ($(#3)!#1cm+2pt!-90:(#2)$);}
"""

FIGURES = {}
TOLERE = {}   # aucune tolérance : aucun texte n'est posé sur un trait
V = "otGreenDark"


def f(v):
    return ("%.4f" % v).rstrip("0").rstrip(".")


def figure(corps, opt="line cap=round"):
    return "\n".join([r"\begin{tikzpicture}[%s]" % opt] + corps + [r"\end{tikzpicture}"])


def vert(s):
    return r"\textcolor{otGreenDark}{%s}" % s


# ================================================================== BALANCES DE ROBERVAL
E, PW = 1.9, 1.6           # demi-fléau, demi-largeur d'un plateau
LB, GAP, LM, HM = .44, .07, .66, .42


def plateau(cx, y0, n, m, final=False):
    """n boîtes x puis une masse m (texte) posées sur un plateau centré en cx."""
    s = []
    larg = n * LB + max(n - 1, 0) * GAP + ((GAP if n else 0) + LM if m else 0)
    x = cx - larg / 2
    bord, fond, enc = ("otGreenDark", "otGreen!18", "otGreenDark") if final else ("otNavy", "otSky", "otInk")
    for _ in range(n):
        s.append(r"\draw[boite,draw=%s,fill=%s] (%s,%s) rectangle (%s,%s);" % (bord, fond, f(x), f(y0), f(x + LB), f(y0 + LB)))
        s.append(r"\node[text=%s] at (%s,%s) {$x$};" % (enc, f(x + LB / 2), f(y0 + LB / 2)))
        x += LB + GAP
    if m:
        s.append(r"\draw[masse] (%s,%s) -- (%s,%s) -- (%s,%s) -- (%s,%s) -- cycle;"
                 % (f(x), f(y0), f(x + LM), f(y0), f(x + LM - .1), f(y0 + HM), f(x + .1), f(y0 + HM)))
        s.append(r"\node[text=otInk] at (%s,%s) {$%s$};" % (f(x + LM / 2), f(y0 + HM / 2), m))
    return s


def balance(g, d, oy=0.0, eg=None, ed=None, final=False):
    """g, d : (nombre de boîtes, masse ou None) ; eg, ed : membres écrits sous les plateaux."""
    s = [
        r"\fill[otMuted!25] (-1,%s) -- (1,%s) -- (.6,%s) -- (-.6,%s) -- cycle;" % (f(oy), f(oy), f(oy + .25), f(oy + .25)),
        r"\draw[otMuted,line width=.8pt] (-1,%s) -- (1,%s) -- (.6,%s) -- (-.6,%s) -- cycle;" % (f(oy), f(oy), f(oy + .25), f(oy + .25)),
        r"\draw[otMuted,line width=2.2pt] (0,%s) -- (0,%s);" % (f(oy + .25), f(oy + 1.1)),
        r"\draw[otNavy,line width=1.6pt] (%s,%s) -- (%s,%s);" % (f(-E), f(oy + 1.1), f(E), f(oy + 1.1)),
        r"\fill[otMuted] (0,%s) circle (2.4pt);" % f(oy + 1.1),
    ]
    for cx in (-E, E):
        s += [r"\draw[otNavy,line width=1.6pt] (%s,%s) -- (%s,%s);" % (f(cx), f(oy + 1.1), f(cx), f(oy + 1.45)),
              r"\draw[otNavy,line width=1.8pt] (%s,%s) -- (%s,%s);" % (f(cx - PW), f(oy + 1.5), f(cx + PW), f(oy + 1.5))]
    s += plateau(-E, oy + 1.6, *g, final=final)
    s += plateau(E, oy + 1.6, *d, final=final)
    c = V if final else "otInk"
    if eg:
        s.append(r"\node[text=%s] at (%s,%s) {$%s$};" % (c, f(-E), f(oy + .62), eg))
    if ed:
        s.append(r"\node[text=%s] at (%s,%s) {$%s$};" % (c, f(E), f(oy + .62), ed))
    return s


PAS = 3.05   # écart vertical entre deux étapes


def operation(oy, texte):
    """Flèches orange et texte de l'opération, sous la balance dont le socle est en oy."""
    return [r"\draw[fleche] (%s,%s) -- (%s,%s);" % (f(xx), f(oy - .12), f(xx), f(oy - .8)) for xx in (-3.35, 3.35)] \
        + [r"\node[txt] at (0,%s) {%s};" % (f(oy - .46), texte)]


def etapes(liste, ops, conclusion=None):
    """liste : [(g, d, eg, ed)] ; ops : textes entre les étapes ; la dernière étape est en vert."""
    s = []
    for k, (g, d, eg, ed) in enumerate(liste):
        oy = -k * PAS
        s += balance(g, d, oy, eg, ed, final=(k == len(liste) - 1))
        if k < len(liste) - 1:
            s += operation(oy, ops[k])
    if conclusion:
        oy = -(len(liste) - 1) * PAS
        s.append(r"\node[txt,text=otGreenDark] at (0,%s) {%s};" % (f(oy - .5), conclusion))
    return figure(s)


# cours et fiche : 3x + 2 = x + 10
FIGURES["cours_balance"] = etapes(
    [((3, "2"), (1, "10"), "3x + 2", "x + 10"),
     ((2, None), (0, "8"), "2x", "8"),
     ((1, None), (0, "4"), "x", "4")],
    ["on enlève $x$ et $2$ g sur chaque plateau", "on garde la moitié de chaque plateau"])

# exercice 2601
FIGURES["ex2601_balance1"] = figure(balance((3, "4"), (0, "19")))
FIGURES["ex2601_balance2"] = figure(balance((2, "7"), (5, "1")))
FIGURES["ex2601_balance1_corrige"] = etapes(
    [((3, "4"), (0, "19"), "3x + 4", "19"),
     ((3, None), (0, "15"), "3x", "15"),
     ((1, None), (0, "5"), "x", "5")],
    ["on enlève $4$ g sur chaque plateau", "on garde le tiers de chaque plateau"])
FIGURES["ex2601_balance2_corrige"] = etapes(
    [((2, "7"), (5, "1"), "2x + 7", "5x + 1"),
     ((0, "7"), (3, "1"), "7", "3x + 1"),
     ((0, "6"), (3, None), "6", "3x")],
    ["on enlève $2$ boîtes sur chaque plateau", "on enlève $1$ g sur chaque plateau"],
    conclusion=r"donc $3x = 6$ et $x = 6 \div 3 = 2$")


# ================================================================== SCHÉMAS EN BARRES
def barres(lignes, u, H=.56, pas=.82, xlab=-.25, droite=None, total=None, bas=None):
    """lignes : [(nom, [(largeur, texte, style)])] ; style ∈ {'x','n','moins'}.
    droite : textes écrits à droite de chaque ligne ; total : accolade à droite des barres ; bas : texte sous la figure."""
    s, xmax = [], 0.0
    for i, (nom, blocs) in enumerate(lignes):
        y = -i * pas
        s.append(r"\node[txt,anchor=east] at (%s,%s) {%s};" % (f(xlab), f(y + H / 2), nom))
        x = 0.0
        for (w, t, st) in blocs:
            w *= u
            if st == "moins":
                s.append(r"\draw[otOrange!80!black,line width=.8pt,dash pattern=on 2pt off 1.5pt,pattern=north east lines,pattern color=otOrange!70] (%s,%s) rectangle (%s,%s);"
                         % (f(x - w), f(y), f(x), f(y + H)))
                continue
            fond = "otSky" if st == "x" else "otOrange!18"
            s.append(r"\draw[barre,fill=%s] (%s,%s) rectangle (%s,%s);" % (fond, f(x), f(y), f(x + w), f(y + H)))
            s.append(r"\node[text=otInk] at (%s,%s) {%s};" % (f(x + w / 2), f(y + H / 2), t))
            x += w
        xmax = max(xmax, x)
    n = len(lignes)
    if droite:
        for i, t in enumerate(droite):
            s.append(r"\node[anchor=west] at (%s,%s) {%s};" % (f(xmax + .35), f(-i * pas + H / 2), t))
    if total:
        haut, bas_ = H + .05, -(n - 1) * pas - .05
        s.append(r"\draw[accol] (%s,%s) -- (%s,%s);" % (f(xmax + .25), f(haut), f(xmax + .25), f(bas_)))
        s.append(r"\node[anchor=west] at (%s,%s) {%s};" % (f(xmax + .55), f((haut + bas_) / 2), total))
    if bas:
        for j, ligne in enumerate([bas] if isinstance(bas, str) else bas):
            s.append(r"\node[anchor=north] at (%s,%s) {%s};" % (f(xmax / 2), f(-(n - 1) * pas - .3 - .5 * j), ligne))
    return figure(s)


# cours : trois frères, 260 €
U_FR = 1.45
FIGURES["cours_partage"] = barres(
    [("premier", [(1, "$x$", "x")]),
     ("deuxième", [(1, "$x$", "x"), (1 / 3, "$20$", "n")]),
     ("troisième", [(1, "$x$", "x"), (1, "$x$", "x")])],
    U_FR, total=r"$260$ €")

# 2610 : quatre amis, 380 €
U_AM = 1.5
LIGNES_2610 = [("Alice", [(1, "$x$", "x")]),
               ("Bastien", [(1, "$x$", "x"), (.5, "$30$", "n")]),
               ("Chloé", [(1, "$x$", "x"), (1, "$x$", "x")]),
               ("David", [(1, "$x$", "x"), (1, "$x$", "x"), (1 / 6, "", "moins")])]
FIGURES["ex2610_schema"] = barres(
    LIGNES_2610, U_AM,
    droite=["$x$", "$x + 30$", "$2x$", "$2x - 10$"],
    bas=[r"\textcolor{otOrange!80!black}{hachures : les $10$ € en moins de David}",
         r"en tout : $380$ €"])
FIGURES["ex2610_corrige"] = barres(
    LIGNES_2610, U_AM,
    droite=[vert("$60$ €"), vert("$90$ €"), vert("$120$ €"), vert("$110$ €")],
    bas=vert(r"$60 + 90 + 120 + 110 = 380$ €"))


# ================================================================== FRISE DES ÂGES (2607)
def frise_ages(cols, corrige):
    """cols : [(abscisse, quand, âge Léa, âge père)]."""
    xmin, xmax = cols[0][0] - .9, cols[-1][0] + .75
    s = [r"\draw[axe] (%s,0) -- (%s,0);" % (f(xmin), f(xmax)),
         r"\node[petit,anchor=west] at (%s,0) {temps};" % f(xmax + .1),
         r"\node[txt,anchor=east] at (%s,-.75) {Léa};" % f(xmin - .1),
         r"\node[txt,anchor=east] at (%s,-1.45) {père};" % f(xmin - .1)]
    for (x, q, a, b) in cols:
        s += [r"\draw[otNavy,line width=1pt] (%s,-.12) -- (%s,.12);" % (f(x), f(x)),
              r"\fill[otNavy] (%s,0) circle (2.2pt);" % f(x),
              r"\node[petit,anchor=south] at (%s,.3) {%s};" % (f(x), q),
              r"\node at (%s,-.75) {%s};" % (f(x), a),
              r"\node at (%s,-1.45) {%s};" % (f(x), b)]
    return s


FIGURES["ex2607_enonce"] = figure(frise_ages(
    [(0, "aujourd'hui", "$12$ ans", "$40$ ans"),
     (3.6, "dans $x$ années", "?", "?")], False))

_c = [(0, "il y a $5$ ans", vert("$7$ ans"), vert("$35$ ans")),
      (2.1, "aujourd'hui", "$12$ ans", "$40$ ans"),
      (4.6, "dans $16$ ans", vert("$28$ ans"), vert("$56$ ans"))]
FIGURES["ex2607_corrige"] = figure(
    frise_ages(_c, True)
    + [r"\draw[accol] (0,.85) -- (2.1,.85) node[midway,above=6pt,petit] {$5$ ans};",
       r"\draw[accol] (2.1,.85) -- (4.6,.85) node[midway,above=6pt,petit] {$16$ ans};",
       r"\node[txt,text=otGreenDark] at (0,-2.15) {$35 = 5 \times 7$};",
       r"\node[txt,text=otGreenDark] at (4.6,-2.15) {$56 = 2 \times 28$};"])


# ================================================================== TRIANGLE ET RECTANGLE (2608)
def fig2608(corr):
    k = .2
    b, c = 14 * k, 11 * k
    h = sqrt(c * c - (b / 2) ** 2)
    ox = b + 1.3
    lw, LL = 7 * .155, 21 * .155
    s = [r"\coordinate (B) at (0,0); \coordinate (C) at (%s,0); \coordinate (A) at (%s,%s);" % (f(b), f(b / 2), f(h)),
         r"\fill[otSky] (A) -- (B) -- (C) -- cycle;",
         r"\draw[geoTrait] (A) -- (B) -- (C) -- cycle;",
         r"\codage{A}{B} \codage{A}{C}",
         r"\node[anchor=south,yshift=2pt] at (A) {$A$};",
         r"\node[anchor=north east] at (B) {$B$};",
         r"\node[anchor=north west] at (C) {$C$};",
         r"\coordinate (E) at (%s,0); \coordinate (F) at (%s,0); \coordinate (G) at (%s,%s); \coordinate (H) at (%s,%s);"
         % (f(ox), f(ox + LL), f(ox + LL), f(lw), f(ox), f(lw)),
         r"\fill[otOrange!15] (E) rectangle (G);",
         r"\draw[geoTrait] (E) rectangle (G);",
         r"\angledroit{F}{E}{H} \angledroit{E}{F}{G} \angledroit{F}{G}{H} \angledroit{G}{H}{E}",
         r"\node[anchor=north east] at (E) {$E$};", r"\node[anchor=north west] at (F) {$F$};",
         r"\node[anchor=south west] at (G) {$G$};", r"\node[anchor=south east] at (H) {$H$};"]
    # milieux des côtés obliques, étiquettes décalées vers l'extérieur
    mx1, my1 = b / 4, h / 2
    mx2 = 3 * b / 4
    if corr:
        s += [r"\node[text=otGreenDark,anchor=south east] at (%s,%s) {$11$ cm};" % (f(mx1 - .12), f(my1 + .05)),
              r"\node[text=otGreenDark,anchor=south west] at (%s,%s) {$11$ cm};" % (f(mx2 + .12), f(my1 + .05)),
              r"\node[text=otGreenDark,anchor=north] at (%s,-.35) {$14$ cm};" % f(b / 2),
              r"\node[text=otGreenDark,anchor=east] at (%s,%s) {$7$ cm};" % (f(ox - .45), f(lw / 2)),
              r"\node[text=otGreenDark,anchor=north] at (%s,-.35) {$21$ cm};" % f(ox + LL / 2),
              r"\node[txt,text=otGreenDark] at (%s,%s) {aire $147$ cm²};" % (f(ox + LL / 2), f(lw / 2)),
              r"\node[txt,text=otGreenDark,anchor=north] at (%s,-.95) {$11 + 11 + 14 = 36$};" % f(b / 2),
              r"\node[txt,text=otGreenDark,anchor=north] at (%s,-.95) {$2 \times (7 + 21) = 56$};" % f(ox + LL / 2)]
    else:
        s += [r"\node[anchor=south east] at (%s,%s) {$x$};" % (f(mx1 - .12), f(my1 + .05)),
              r"\node[anchor=south west] at (%s,%s) {$x$};" % (f(mx2 + .12), f(my1 + .05)),
              r"\node[anchor=north] at (%s,-.35) {$x + 3$};" % f(b / 2),
              r"\node[anchor=east] at (%s,%s) {$\ell$};" % (f(ox - .45), f(lw / 2)),
              r"\node[txt,anchor=north] at (%s,-.95) {périmètre : $36$ cm};" % f(b / 2),
              r"\node[txt,anchor=north] at (%s,-.95) {périmètre : $56$ cm};" % f(ox + LL / 2)]
    return figure(s)


FIGURES["ex2608_enonce"] = fig2608(False)
FIGURES["ex2608_corrige"] = fig2608(True)


# ================================================================== ANGLES D'UN TRIANGLE (2611)
def fig2611(corr):
    k = .92
    AB = 5 * k
    AC = AB / sin(radians(60)) * sin(radians(40))
    Cx, Cy = AC * cos(radians(80)), AC * sin(radians(80))
    s = [r"\coordinate (A) at (0,0); \coordinate (B) at (%s,0); \coordinate (C) at (%s,%s);" % (f(AB), f(Cx), f(Cy)),
         r"\fill[otSky] (A) -- (B) -- (C) -- cycle;",
         r"\draw[otOrange!85!black,line width=.8pt] (A) ++(0:.55) arc (0:80:.55);",
         r"\draw[otOrange!85!black,line width=.8pt] (B) ++(180:.8) arc (180:140:.8);",
         r"\draw[otOrange!85!black,line width=.8pt] (C) ++(260:.55) arc (260:320:.55);",
         r"\draw[geoTrait] (A) -- (B) -- (C) -- cycle;",
         r"\node[anchor=north east] at (A) {$A$};",
         r"\node[anchor=north west] at (B) {$B$};",
         r"\node[anchor=south,yshift=2pt] at (C) {$C$};"]
    # étiquettes sur les bissectrices, à l'intérieur du triangle
    def lab(px, py, ang, r, t):
        return r"\node[text=%s] at (%s,%s) {%s};" % (V if corr else "otInk", f(px + r * cos(radians(ang))), f(py + r * sin(radians(ang))), t)
    if corr:
        s += [lab(0, 0, 40, 1.05, "$80°$"), lab(AB, 0, 160, 1.45, "$40°$"), lab(Cx, Cy, 290, 1.15, "$60°$")]
    else:
        s += [lab(0, 0, 40, .95, "$2x$"), lab(AB, 0, 160, 1.35, "$x$"), lab(Cx, Cy, 290, 1.3, "$x + 20$")]
    return figure(s)


FIGURES["ex2611_enonce"] = fig2611(False)
FIGURES["ex2611_corrige"] = fig2611(True)


# ================================================================== CARRÉ ET RECTANGLE (2612)
def fig2612(corr):
    if corr:
        k, c, L, l = .4, 4, 8, 2
    else:
        k, c, L, l = .36, 5, 9, 3
    cc, LL, ll = c * k, L * k, l * k
    ox = cc + 1.75
    s = [r"\coordinate (A) at (0,0); \coordinate (B) at (%s,0); \coordinate (C) at (%s,%s); \coordinate (D) at (0,%s);" % (f(cc), f(cc), f(cc), f(cc)),
         r"\coordinate (E) at (%s,0); \coordinate (F) at (%s,0); \coordinate (G) at (%s,%s); \coordinate (H) at (%s,%s);" % (f(ox), f(ox + LL), f(ox + LL), f(ll), f(ox), f(ll)),
         r"\fill[otSky] (A) rectangle (C);", r"\draw[geoTrait] (A) rectangle (C);",
         r"\fill[otOrange!15] (E) rectangle (G);", r"\draw[geoTrait] (E) rectangle (G);",
         r"\angledroit{B}{A}{D} \angledroit{F}{E}{H}"]
    if corr:
        s += [r"\coteSous[.4]{B}{A}{$4$ cm}", r"\cote[.4]{A}{D}{\textcolor{otGreenDark}{$4$}}",
              r"\coteSous[.4]{F}{E}{$8$ cm}", r"\cote[.4]{E}{H}{\textcolor{otGreenDark}{$2$}}",
              r"\node[txt,text=otGreenDark] at (%s,%s) {$16$ cm²};" % (f(cc / 2), f(cc / 2)),
              r"\node[txt,text=otGreenDark] at (%s,%s) {$16$ cm²};" % (f(ox + LL / 2), f(ll / 2))]
    else:
        s += [r"\cote[.4]{B}{A}{$x$}", r"\cote[.4]{A}{D}{$x$}",
              r"\cote[.4]{F}{E}{$x + 4$}", r"\cote[.4]{E}{H}{$x - 2$}",
              r"\node[txt] at (%s,%s) {carré};" % (f(cc / 2), f(cc / 2)),
              r"\node[txt] at (%s,%s) {rectangle};" % (f(ox + LL / 2), f(ll / 2))]
    return figure(s)


FIGURES["ex2612_enonce"] = fig2612(False)
FIGURES["ex2612_corrige"] = fig2612(True)


# ================================================================== FORFAITS (2614)
def fig2614():
    k = .011
    X = lambda m: m * k
    fin = 560
    H0, H1 = .12, .58
    s = [r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f(X(0)), f(H0), f(X(60)), f(H1)),
         r"\fill[otGreen!20] (%s,%s) rectangle (%s,%s);" % (f(X(60)), f(H0), f(X(360)), f(H1)),
         r"\fill[otOrange!20] (%s,%s) rectangle (%s,%s);" % (f(X(360)), f(H0), f(X(fin - 20)), f(H1)),
         r"\draw[otNavy,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (f(X(0)), f(H0), f(X(60)), f(H1)),
         r"\draw[otGreenDark,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (f(X(60)), f(H0), f(X(360)), f(H1)),
         r"\draw[otOrange!80!black,line width=.8pt] (%s,%s) -- (%s,%s) -- (%s,%s) -- (%s,%s);" % (f(X(fin - 20)), f(H1), f(X(360)), f(H1), f(X(360)), f(H0), f(X(fin - 20)), f(H0)),
         r"\node[text=otNavy] at (%s,%s) {A};" % (f(X(30)), f((H0 + H1) / 2)),
         r"\node[text=otGreenDark] at (%s,%s) {B};" % (f(X(210)), f((H0 + H1) / 2)),
         r"\node[text=otOrange!80!black] at (%s,%s) {C};" % (f(X(450)), f((H0 + H1) / 2)),
         r"\node[txt] at (%s,%s) {forfait le moins cher};" % (f(X(280)), f(H1 + .38)),
         r"\draw[axe] (0,0) -- (%s,0);" % f(X(fin)),
         r"\node[petit,anchor=west] at (%s,0) {min};" % f(X(fin) + .1)]
    for m in (0, 60, 360):
        s += [r"\draw[otMuted,line width=.6pt] (%s,-.1) -- (%s,0);" % (f(X(m)), f(X(m))),
              r"\node[petit,anchor=north] at (%s,-.17) {$%d$};" % (f(X(m)), m)]
    s += [r"\node[txt,text=otGreenDark,anchor=north] at (%s,-.68) {A et B : $15$ €};" % f(X(60) + .35),
          r"\node[txt,text=otGreenDark,anchor=north] at (%s,-.68) {B et C : $30$ €};" % f(X(360))]
    return figure(s)


FIGURES["ex2614_corrige"] = fig2614()


# ================================================================== POURSUITE (2615)
def fig2615(corr):
    k = .215
    X = lambda d: d * k
    fin = 26.5
    yL, yM = 1.25, .45
    s = [r"\draw[axe,otNavy] (0,%s) -- (%s,%s);" % (f(yL), f(X(fin)), f(yL)),
         r"\draw[axe,otOrange!85!black] (0,%s) -- (%s,%s);" % (f(yM), f(X(fin)), f(yM)),
         r"\node[txt,anchor=east] at (-.25,%s) {Léo};" % f(yL),
         r"\node[txt,anchor=east] at (-.25,%s) {Mia};" % f(yM),
         r"\node[petit,anchor=west] at (%s,%s) {$15$ km/h};" % (f(X(fin) + .1), f(yL)),
         r"\node[petit,anchor=west] at (%s,%s) {$25$ km/h};" % (f(X(fin) + .1), f(yM))]
    if corr:
        s.append(r"\draw[otMuted,line width=.6pt] (0,-.25) -- (%s,-.25);" % f(X(fin)))
        for d in range(0, 26, 5):
            s += [r"\draw[otMuted,line width=.6pt] (%s,-.35) -- (%s,-.15);" % (f(X(d)), f(X(d))),
                  r"\node[petit,anchor=north] at (%s,-.42) {$%d$};" % (f(X(d)), d)]
        s += [r"\node[petit,anchor=west] at (%s,-.25) {km};" % f(X(fin) + .1),
              r"\draw[otNavy,fill=white,line width=.9pt] (%s,%s) circle (2.4pt);" % (f(X(7.5)), f(yL)),
              r"\node[petit,anchor=south] at (%s,%s) {$14$ h $30$};" % (f(X(7.5)), f(yL + .18)),
              r"\draw[otOrange!85!black,fill=white,line width=.9pt] (0,%s) circle (2.4pt);" % f(yM),
              r"\node[petit,anchor=north west] at (.1,%s) {$14$ h $30$};" % f(yM - .14),
              r"\draw[guide] (%s,%s) -- (%s,-.25);" % (f(X(18.75)), f(yL), f(X(18.75))),
              r"\fill[otGreenDark] (%s,%s) circle (2.8pt);" % (f(X(18.75)), f(yL)),
              r"\fill[otGreenDark] (%s,%s) circle (2.8pt);" % (f(X(18.75)), f(yM)),
              r"\node[txt,text=otGreenDark,anchor=south] at (%s,%s) {$15$ h $15$};" % (f(X(18.75)), f(yL + .18)),
              r"\node[txt,text=otGreenDark,anchor=north] at (%s,-.95) {rattrapage à $18{,}75$ km du départ};" % f(X(13))]
    else:
        s += [r"\draw[guide] (0,%s) -- (0,%s);" % (f(yL), f(yM)),
              r"\node[petit,anchor=north] at (0,%s) {départ};" % f(yM - .32),
              r"\fill[otNavy] (%s,%s) circle (2.6pt);" % (f(X(7.5)), f(yL)),
              r"\fill[otOrange!85!black] (0,%s) circle (2.6pt);" % f(yM),
              r"\draw[accol] (0,%s) -- (%s,%s);" % (f(yL + .2), f(X(7.5)), f(yL + .2)),
              r"\node[petit,anchor=south] at (%s,%s) {avance de Léo : ?};" % (f(X(3.75)), f(yL + .5)),
              r"\node[txt,anchor=south] at (%s,%s) {à $14$ h $30$};" % (f(X(15)), f(yL + .45))]
    return figure(s)


FIGURES["ex2615_enonce"] = fig2615(False)
FIGURES["ex2615_corrige"] = fig2615(True)


# ================================================================== TERRAIN (2616)
def fig2616(xc, corr):
    k = .045
    L, l, c = 120 * k, 80 * k, xc * k
    s = [r"\coordinate (A) at (0,0); \coordinate (B) at (%s,0); \coordinate (C) at (%s,%s); \coordinate (D) at (0,%s);" % (f(L), f(L), f(l), f(l)),
         r"\coordinate (K) at (%s,0); \coordinate (Kh) at (%s,%s);" % (f(c), f(c), f(l)),
         r"\fill[otSky] (A) rectangle (Kh);", r"\fill[otGreen!15] (K) rectangle (C);",
         r"\draw[geoTrait] (A) rectangle (C);",
         r"\draw[otOrange!85!black,line width=1.6pt] (K) -- (Kh);",
         r"\cote[.4]{D}{C}{$120$ m}", r"\cote[.4]{A}{D}{$80$ m}"]
    if corr:
        s += [r"\coteSous[.4]{K}{A}{$80$ m}", r"\coteSous[.4]{B}{K}{$40$ m}",
              r"\node[txt] at (%s,%s) {parcelle 1};" % (f(c / 2), f(l * .6)),
              r"\node[txt,text=otGreenDark] at (%s,%s) {$6\,400$ m²};" % (f(c / 2), f(l * .4)),
              r"\node[txt] at (%s,%s) {parcelle 2};" % (f((c + L) / 2), f(l * .6)),
              r"\node[txt,text=otGreenDark] at (%s,%s) {$3\,200$ m²};" % (f((c + L) / 2), f(l * .4))]
    else:
        s += [r"\cote[.4]{K}{A}{$x$}",
              r"\node[txt] at (%s,%s) {parcelle 1};" % (f(c / 2), f(l / 2)),
              r"\node[txt] at (%s,%s) {parcelle 2};" % (f((c + L) / 2), f(l / 2)),
              r"\node[petit,anchor=north west,text=otOrange!85!black] at (%s,%s) {clôture};" % (f(c + .12), f(l - .12))]
    return figure(s)


FIGURES["ex2616_enonce"] = fig2616(75, False)
FIGURES["ex2616_corrige"] = fig2616(80, True)


# ================================================================== CARRÉ ET TRIANGLE SUR UN SEGMENT (2619)
def fig2619(xv, corr):
    k = .52
    AB, s_ = 12 * k, xv * k
    t = AB - s_
    Qx, Qy = s_ + t / 2, t * sqrt(3) / 2
    s = [r"\coordinate (A) at (0,0); \coordinate (M) at (%s,0); \coordinate (B) at (%s,0);" % (f(s_), f(AB)),
         r"\coordinate (N) at (%s,%s); \coordinate (P) at (0,%s); \coordinate (Q) at (%s,%s);" % (f(s_), f(s_), f(s_), f(Qx), f(Qy)),
         r"\fill[otSky] (A) rectangle (N);", r"\fill[otGreen!15] (M) -- (B) -- (Q) -- cycle;",
         r"\draw[geoTrait] (A) -- (M) -- (N) -- (P) -- cycle;",
         r"\draw[geoTrait] (M) -- (B) -- (Q) -- cycle;",
         r"\angledroit{M}{A}{P} \angledroit{A}{M}{N} \angledroit{M}{N}{P} \angledroit{N}{P}{A}",
         r"\codage[2]{M}{Q} \codage[2]{Q}{B} \codage[2]{M}{B}",
         r"\node[anchor=north east] at (A) {$A$};", r"\node[anchor=north west] at (B) {$B$};",
         r"\node[anchor=south east] at (P) {$P$};", r"\node[anchor=south,yshift=2pt] at (Q) {$Q$};",
         r"\node[anchor=south,yshift=1pt] at (N) {$N$};",
         r"\fill[otNavy] (M) circle (1.8pt);"]
    if corr:
        s += [r"\node[anchor=north west,xshift=1pt,yshift=-1pt] at (M) {$M$};",
              r"\coteSous[.75]{M}{A}{$\frac{36}{7}$ cm}",
              r"\coteSous[.75]{B}{M}{$\frac{48}{7}$ cm}",
              r"\node[txt,text=otGreenDark,anchor=north] at (%s,-1.85) {$4 \times \frac{36}{7} = 3 \times \frac{48}{7} = \frac{144}{7}$ cm};" % f(AB / 2)]
    else:
        s += [r"\node[anchor=north west,xshift=1pt,yshift=-1pt] at (M) {$M$};",
              r"\cote[.75]{M}{A}{$x$}",
              r"\cote[1.5]{B}{A}{$12$ cm}"]
    return figure(s)


FIGURES["ex2619_enonce"] = fig2619(4, False)
FIGURES["ex2619_corrige"] = fig2619(36 / 7, True)


# ================================================================== DIOPHANTE (2620)
def fig2620():
    k = .09
    X = lambda a: a * k
    H = .62
    etapes_ = [(0, 14, r"\frac{x}{6}", "otSky"), (14, 21, r"\frac{x}{12}", "otGreen!18"),
               (21, 33, r"\frac{x}{7}", "otSky"), (33, 38, "5", "otOrange!20"),
               (38, 80, r"\frac{x}{2}", "otGreen!18"), (80, 84, "4", "otOrange!20")]
    s = []
    for (a, b, e, c) in etapes_:
        s += [r"\fill[%s] (%s,0) rectangle (%s,%s);" % (c, f(X(a)), f(X(b)), f(H)),
              r"\node[text=otInk,anchor=south] at (%s,%s) {$%s$};" % (f(X((a + b) / 2)), f(H + .12), e),
              r"\node[text=otGreenDark] at (%s,%s) {$%d$};" % (f(X((a + b) / 2)), f(H / 2), b - a)]
    s.append(r"\draw[barre] (0,0) rectangle (%s,%s);" % (f(X(84)), f(H)))
    for a in (14, 21, 33, 38, 80):
        s.append(r"\draw[barre] (%s,0) -- (%s,%s);" % (f(X(a)), f(X(a)), f(H)))
    for a in (0, 14, 21, 33, 38, 84):
        s.append(r"\node[petit,anchor=north] at (%s,-.1) {$%d$};" % (f(X(a)), a))
    s += [r"\draw[accol] (%s,-.55) -- (0,-.55);" % f(X(84)),
          r"\node[txt,text=otGreenDark,anchor=north] at (%s,-.85) {Diophante a vécu $x = 84$ ans};" % f(X(42)),
          r"\node[petit,anchor=north] at (%s,-1.35) {mariage à $33$ ans ; fils né à $38$ ans};" % f(X(42)),
          r"\node[petit,anchor=north] at (%s,-1.8) {mort du fils à $80$ ans};" % f(X(42))]
    return figure(s)


FIGURES["ex2620_corrige"] = fig2620()


# ------------------------------------------------------------------ reprise des schémas (17/11)
# ================================================================== reprise des schémas (17/11)
FIGURES["ex2606_q6_corrige"] = barres(
    [(r"$x + 10$", [(1, "$x$", "x"), (2, "$10$", "n")]),
     (r"$3x$", [(1, "$x$", "x"), (1, "$x$", "x"), (1, "$x$", "x")])],
    1.3,
    bas=[r"les deux barres ont la même longueur :", r"les $10$ couvrent deux $x$",
         vert(r"$2x = 10$, donc $x = 5$")])


def moyenne_2617():
    u, dx, larg = .14, .95, .3
    notes = [("n° 1", 11), ("n° 2", 14), ("n° 3", 9), ("n° 4", 14)]
    s = []
    for k in range(0, 21, 5):
        s.append(r"\draw[otMuted,line width=.5pt] (-.08,%s) -- (0,%s);" % (f(k * u), f(k * u)))
        s.append(r"\node[anchor=east,text=otMuted,font=\small] at (-.12,%s) {%d};" % (f(k * u), k))
    for i, (nom, v) in enumerate(notes):
        x = (i + .7) * dx
        fond, bord = ("otGreen!45", "otGreenDark") if i == 3 else ("otSky", "otNavy")
        s.append(r"\filldraw[fill=%s,draw=%s,line width=.7pt] (%s,0) rectangle (%s,%s);" % (fond, bord, f(x - larg), f(x + larg), f(v * u)))
        s.append(r"\node[anchor=north,text=otInk,font=\small] at (%s,-.08) {%s};" % (f(x), nom))
        ecart = v - 12
        if ecart:
            s.append(r"\node[anchor=south,text=%s,font=\small] at (%s,%s) {$%+d$};" % ("otGreenDark" if ecart > 0 else "otOrange!85!black", f(x), f(max(v, 12) * u + .05), ecart))
    W = 4.2 * dx
    s.append(r"\draw[otMuted,line width=.6pt] (0,0) -- (%s,0);" % f(W))
    s.append(r"\draw[otMuted,line width=.6pt] (0,0) -- (0,%s);" % f(20.5 * u))
    s.append(r"\draw[otGreenDark,line width=1pt,dash pattern=on 4pt off 2.5pt] (0,%s) -- (%s,%s);" % (f(12 * u), f(W), f(12 * u)))
    s.append(r"\node[anchor=west,text=otGreenDark] at (%s,%s) {moyenne visée : $12$};" % (f(W + .1), f(12 * u)))
    s.append(r"\node[anchor=north west,text=otInk,align=left] at (-.4,-.55) {écarts à $12$ : $-1 + 2 - 3 = -2$ ;\\la dernière note doit rattraper $2$ points :\\\textcolor{otGreenDark}{$12 + 2 = 14$, comme $\dfrac{34 + x}{4} = 12$ donne $x = 14$}};")
    return figure(s)


FIGURES["ex2617_q3_corrige"] = moyenne_2617()


# ================================================================== TRANSITION TEXTE -> IMAGES (30/11)
PREAMBULE_EXTRA += r"""
\tikzset{
  pt/.style={font=\otRegular\fontsize{8.5}{10}\selectfont},
  flg/.style={otMuted,line width=.8pt,-{Stealth[length=2.2mm]}},
  flo/.style={otOrange!85!black,line width=.8pt,-{Stealth[length=1.8mm]}},
}
"""
VERT = "otGreenDark"
ORANGE = "otOrange!85!black"


def _tz(*corps):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]", *corps, r"\end{tikzpicture}"])


def _resol_corps(lignes, ops, fin=None, dy=.9, der=None, fin_col=None, nom=""):
    """Résolution alignée sur le signe = ; entre deux lignes, la même opération sur les deux membres
    (flèches orange de chaque côté). Une opération qui commence par ! (développer, réduire) n'est
    écrite qu'à droite, en gris."""
    der = der or VERT
    n = len(lignes)
    s = [r"\begin{scope}[local bounding box=LG%s]" % nom]
    for k, (g, d) in enumerate(lignes):
        s.append(r"\node[anchor=east,text=%s,inner sep=2pt] (G%s%d) at (-.2,%s) {$%s$};" % (der if k == n - 1 else "otInk", nom, k, f(-dy * k), g))
    s.append(r"\end{scope}")
    s.append(r"\begin{scope}[local bounding box=LD%s]" % nom)
    for k, (g, d) in enumerate(lignes):
        s.append(r"\node[anchor=west,text=%s,inner sep=2pt] (D%s%d) at (.2,%s) {$%s$};" % (der if k == n - 1 else "otInk", nom, k, f(-dy * k), d))
    s.append(r"\end{scope}")
    for k in range(n):
        s.append(r"\node[text=%s] at (0,%s) {$=$};" % (der if k == n - 1 else "otInk", f(-dy * k)))
    for k, op in enumerate(ops):
        un = op.startswith("!")
        lab = op[1:] if un else op
        s.append(r"\draw[flo] ($(LD%s.east |- D%s%d)+(.2,-.17)$) to[bend left=50] ($(LD%s.east |- D%s%d)+(.2,.17)$);" % (nom, nom, k, nom, nom, k + 1))
        s.append(r"\node[anchor=west,text=%s,pt] at ($(LD%s.east |- D%s%d)!.5!(LD%s.east |- D%s%d)+(.44,0)$) {%s};"
                 % ("otMuted" if un else ORANGE, nom, nom, k, nom, nom, k + 1, lab))
        if not un:
            s.append(r"\draw[flo] ($(LG%s.west |- G%s%d)+(-.2,-.17)$) to[bend right=50] ($(LG%s.west |- G%s%d)+(-.2,.17)$);" % (nom, nom, k, nom, nom, k + 1))
            s.append(r"\node[anchor=east,text=%s,pt] at ($(LG%s.west |- G%s%d)!.5!(LG%s.west |- G%s%d)+(-.44,0)$) {%s};"
                     % (ORANGE, nom, nom, k, nom, nom, k + 1, lab))
    if fin:
        s.append(r"\node[anchor=north,text=%s] at (0,%s) {%s};" % (fin_col or VERT, f(-dy * (n - 1) - .45), fin))
    return s


def _resol(lignes, ops, fin=None, dy=.9, der=None, fin_col=None):
    return _tz(*_resol_corps(lignes, ops, fin, dy, der, fin_col))


def _table(lignes, w0=1.0, w=1.3, h=.58, couleurs=None):
    couleurs = couleurs or {}
    nc = len(lignes[0]) - 1
    s = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(w0), f(-len(lignes) * h))]
    for i, ligne in enumerate(lignes):
        y = -(i + .5) * h
        s.append(r"\node[text=otInk,pt] at (%s,%s) {%s};" % (f(w0 / 2), f(y), ligne[0]))
        for j, v in enumerate(ligne[1:]):
            s.append(r"\node[text=%s] at (%s,%s) {%s};" % (couleurs.get((i, j), "otInk"), f(w0 + (j + .5) * w), f(y), v))
    s.append(r"\draw[otNavy,line width=.7pt] (0,0) rectangle (%s,%s);" % (f(w0 + nc * w), f(-len(lignes) * h)))
    for i in range(1, len(lignes)):
        s.append(r"\draw[otNavy!45,line width=.5pt] (0,%s) -- (%s,%s);" % (f(-i * h), f(w0 + nc * w), f(-i * h)))
    for j in range(nc):
        s.append(r"\draw[otNavy!45,line width=.5pt] (%s,0) -- (%s,%s);" % (f(w0 + j * w), f(w0 + j * w), f(-len(lignes) * h)))
    return s


def _test(eg, ed, lignes, w=1.7):
    """Tester des valeurs : membre de gauche et membre de droite calculés séparément."""
    t = [[r"$x$", "$%s$" % eg, "$%s$" % ed, "solution ?"]]
    coul = {(0, 0): "otNavy", (0, 1): "otNavy", (0, 2): "otNavy"}
    for i, (x, a, b, ok) in enumerate(lignes):
        t.append(["$%s$" % x, "$%s$" % a, "$%s$" % b, "oui" if ok else "non"])
        coul[(i + 1, 2)] = VERT if ok else ORANGE
        if ok:
            coul[(i + 1, 0)] = coul[(i + 1, 1)] = VERT
    return _tz(*_table(t, w0=.8, w=w, couleurs=coul))


def _boite(nom, x, y, t, c="otNavy", fond="otSky"):
    return r"\node[draw=%s,fill=%s,line width=.8pt,rounded corners=3pt,inner sep=5pt,text=%s] (%s) at (%s,%s) {%s};" % (
        c, fond, VERT if c == VERT else "otInk", nom, f(x), f(y), t)


def _chaine(lignes, dx=2.3):
    s = []
    for k, (vals, lib, note) in enumerate(lignes):
        y = -1.2 * k
        for i, v in enumerate(vals):
            der = i == len(vals) - 1
            s.append(_boite("c%d%d" % (k, i), i * dx, y, "$%s$" % v, VERT if der else "otNavy", "white" if der else "otSky"))
        for i in range(len(vals) - 1):
            s.append(r"\draw[flg] (c%d%d.east) -- node[above,pt,text=otMuted,inner sep=3pt] {%s} (c%d%d.west);" % (k, i, lib[i], k, i + 1))
        if note:
            s.append(r"\node[anchor=west,text=%s] at ([xshift=8pt]c%d%d.east) {%s};" % (VERT, k, len(vals) - 1, note))
    return _tz(*s)


def _arcs(fac, termes, resultat, note=None):
    s = [r"\node[inner sep=1pt,font=\large] (F) at (0,0) {$%s$};" % fac,
         r"\node[inner sep=1pt,font=\large,right=1pt of F] (o) {$($};"]
    prev = "o"
    for i, t in enumerate(termes):
        s.append(r"\node[inner sep=1pt,font=\large,right=%s of %s] (t%d) {$%s$};" % ("1pt" if i == 0 else "3pt", prev, i, t))
        prev = "t%d" % i
    s.append(r"\node[inner sep=1pt,font=\large,right=1pt of %s] (c) {$)$};" % prev)
    for i in range(len(termes)):
        s.append(r"\draw[flo] ([yshift=3pt]F.north) to[bend left=%d] ([yshift=3pt]t%d.north);" % (50 + 8 * i, i))
    s.append(r"\node[anchor=west,text=%s,font=\large,inner sep=1pt] at ([xshift=8pt]c.east) {$= %s$};" % (VERT, resultat))
    if note:
        s.append(r"\node[anchor=north west,text=%s,pt] at ([yshift=-8pt]F.south west) {%s};" % (ORANGE, note))
    return _tz(*s)


def _membres(g, d, note=None):
    s = [r"\node[anchor=east,font=\large,inner sep=2pt] (G) at (-.26,0) {$%s$};" % g,
         r"\node[font=\large] at (0,0) {$=$};",
         r"\node[anchor=west,font=\large,inner sep=2pt] (D) at (.26,0) {$%s$};" % d,
         r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},otNavy,line width=.7pt] ([yshift=-3pt]G.south west) -- ([yshift=-3pt]G.south east);",
         r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},%s,line width=.7pt] ([yshift=-3pt]D.south west) -- ([yshift=-3pt]D.south east);" % ORANGE,
         r"\node[anchor=north east,text=otNavy,pt] at ([yshift=-.42cm]G.south east) {membre de gauche};",
         r"\node[anchor=north west,text=%s,pt] at ([yshift=-.42cm]D.south west) {membre de droite};" % ORANGE]
    if note:
        s.append(r"\node[anchor=north,text=otMuted,pt] at (0,-1.15) {%s};" % note)
    return _tz(*s)


# ---------------------------------------------------------------- 2600 à 2605
FIGURES["tr2600_q1"] = _test("3x + 5", "20", [("4", "17", "20", False), ("5", "20", "20", True)])
FIGURES["tr2600_q2"] = _test("2x - 1", "x + 3", [("4", "7", "7", True), ("2", "3", "5", False)])
FIGURES["tr2602_q4"] = _resol([(r"\dfrac{x}{3}", "6"), ("x", "18")], [r"$\times 3$"], dy=1.1)
FIGURES["tr2602_q5"] = _resol([("-2x", "9"), ("x", r"-4{,}5")], [r"$: (-2)$"], fin=r"diviser par $-2$, signe compris")
FIGURES["tr2602_q6"] = etapes(
    [((4, "3"), (0, "23"), "4x + 3", "23"),
     ((4, None), (0, "20"), "4x", "20"),
     ((1, None), (0, "5"), "x", "5")],
    ["on enlève $3$ g sur chaque plateau", "on garde le quart de chaque plateau"])
FIGURES["tr2603_q1"] = _resol([("5x - 3", "2x + 9"), ("3x - 3", "9"), ("3x", "12"), ("x", "4")], ["$-2x$", "$+3$", "$: 3$"])
FIGURES["tr2603_q5"] = _resol([("4x + 1", "4x + 3"), ("1", "3")], ["$-4x$"], der=ORANGE,
                              fin=r"$1 = 3$ est fausse : aucune solution")
FIGURES["tr2603_q6"] = _resol([("2(x + 1)", "2x + 2"), ("2x + 2", "2x + 2"), ("2", "2")], ["!on développe", "$-2x$"],
                              fin=r"$2 = 2$ toujours vraie : tous les nombres")
FIGURES["tr2604_q2"] = _resol([("2(x - 4)", "x + 1"), ("2x - 8", "x + 1"), ("x - 8", "1"), ("x", "9")], ["!on développe", "$-x$", "$+8$"])
FIGURES["tr2604_q3"] = _resol([("5(2x - 1)", "3(x + 4)"), ("10x - 5", "3x + 12"), ("7x - 5", "12"), ("7x", "17"), ("x", r"\dfrac{17}{7}")],
                              ["!on développe", "$-3x$", "$+5$", "$: 7$"], dy=.95)
FIGURES["tr2604_q5"] = _resol([("4(x + 1) - 2(x - 3)", "20"), ("4x + 4 - 2x + 6", "20"), ("2x + 10", "20"), ("2x", "10"), ("x", "5")],
                              ["!on développe", "!on réduit", "$-10$", "$: 2$"])


def _tiers():
    s = [r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt] (0,0) rectangle (1.5,.6);",
         r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt] (1.5,0) rectangle (3,.6);",
         r"\filldraw[fill=white,draw=otNavy,line width=.8pt] (3,0) rectangle (4.5,.6);"]
    for x in (.75, 2.25, 3.75):
        s.append(r"\node[text=%s] at (%s,.3) {$5$};" % (VERT, f(x)))
    s += [r"\draw[decorate,decoration={brace,amplitude=4pt},otNavy,line width=.7pt] (0,.7) -- (3,.7);",
          r"\node[anchor=south,text=otInk] at (1.5,.85) {$\dfrac{2}{3}$ de $x$ $= 10$};",
          r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},otMuted,line width=.7pt] (0,-.1) -- (4.5,-.1);",
          r"\node[anchor=north,text=%s] at (2.25,-.3) {$x = 3 \times 5 = 15$};" % VERT]
    return _tz(*s)


FIGURES["tr2605_q3"] = _tiers()
FIGURES["tr2605_q4"] = _resol([(r"\dfrac{x}{4}", r"\dfrac{x}{6} + 1"), ("3x", "2x + 12"), ("x", "12")], [r"$\times 12$", "$-2x$"], dy=1.1)

# ---------------------------------------------------------------- 2606, 2607, 2609, 2610
FIGURES["tr2606_q1"] = barres([(r"$4x + 7$", [(1, "$x$", "x")] * 4 + [(.875, "$7$", "n")]), (r"$39$", [(4.875, "$39$", "n")])], .85,
                              bas=[r"les deux barres ont la même longueur", vert(r"$4x = 39 - 7 = 32$, donc $x = 8$")])
FIGURES["tr2606_q3"] = barres([(r"$n$", [(1, "$n$", "x")]), (r"$n + 1$", [(1, "$n$", "x"), (.25, "$1$", "n")]),
                               (r"$n + 2$", [(1, "$n$", "x"), (.5, "$2$", "n")])], 1.4, total=r"$87$",
                              bas=vert(r"$3n + 3 = 87$, donc $n = 28$ : $28$ ; $29$ ; $30$"))
FIGURES["tr2607_q6"] = _resol([("40 + x", "5(12 + x)"), ("40 + x", "60 + 5x"), ("-20", "4x"), ("x", "-5")],
                              ["!on développe", "$-x - 60$", "$: 4$"], fin=r"il y a $5$ ans : Léa $7$ ans, son père $35$ ans")
FIGURES["tr2609_q1"] = _chaine([(["2", "5", "20"], ["$+3$", r"$\times 4$"], "programme A"),
                                (["2", "12", "10"], [r"$\times 6$", "$-2$"], "programme B")])
FIGURES["tr2609_q4"] = _resol([("4x + 12", "6x - 2"), ("12", "2x - 2"), ("14", "2x"), ("x", "7")], ["$-4x$", "$+2$", "$: 2$"])
FIGURES["tr2610_q3"] = _resol([("6x + 20", "380"), ("6x", "360"), ("x", "60")], ["$-20$", "$: 6$"], fin=r"Alice reçoit $60$ €")


# ---------------------------------------------------------------- 2611 à 2620
def _triangle_def():
    from math import tan, radians, cos, sin
    L = 4.2
    h = L / 2 * tan(radians(36))
    s = [r"\filldraw[fill=otSky!50,draw=otNavy,line width=.9pt] (0,0) -- (%s,0) -- (%s,%s) -- cycle;" % (f(L), f(L / 2), f(h)),
         r"\draw[%s,line width=.8pt] (.6,0) arc (0:36:.6);" % VERT,
         r"\draw[%s,line width=.8pt] (%s,0) arc (180:144:.6);" % (VERT, f(L - .6)),
         r"\draw[%s,line width=.8pt] ($(%s,%s)+(216:.42)$) arc (216:324:.42);" % (ORANGE, f(L / 2), f(h)),
         r"\node[text=%s,pt] at (%s,%s) {$36°$};" % (VERT, f(1.05 * cos(radians(15))), f(1.05 * sin(radians(15)))),
         r"\node[text=%s,pt] at (%s,%s) {$36°$};" % (VERT, f(L - 1.05 * cos(radians(15))), f(1.05 * sin(radians(15)))),
         r"\node[text=%s,pt] at (%s,%s) {$108°$};" % (ORANGE, f(L / 2), f(h - .72)),
         r"\node[anchor=north east,text=otNavy] at (-.05,-.05) {$D$};",
         r"\node[anchor=north west,text=otNavy] at (%s,-.05) {$E$};" % f(L + .05),
         r"\node[anchor=south,text=otNavy] at (%s,%s) {$F$};" % (f(L / 2), f(h + .06)),
         r"\node[anchor=north,text=%s] at (%s,-.55) {$x + x + 3x = 180$, donc $x = 36$};" % (VERT, f(L / 2)),
         r"\node[anchor=north,text=otInk,pt] at (%s,-1.1) {isocèle en $F$, avec un angle obtus de $108°$};" % f(L / 2)]
    return _tz(*s)


FIGURES["tr2611_q3"] = _resol([("2x + x + (x + 20)", "180"), ("4x + 20", "180"), ("4x", "160"), ("x", "40")], ["!on réduit", "$-20$", "$: 4$"])
FIGURES["tr2611_q6"] = _triangle_def()
FIGURES["tr2612_q3"] = _resol([("4x", "4x + 4"), ("0", "4")], ["$-4x$"], der=ORANGE, fin=r"$0 = 4$ est fausse : jamais le même périmètre")
FIGURES["tr2612_q5"] = _resol([("x^2", "x^2 + 2x - 8"), ("0", "2x - 8"), ("8", "2x"), ("x", "4")], ["$-x^2$", "$+8$", "$: 2$"])
FIGURES["tr2613_q2"] = _arcs("4", ["x", "-2"], "4x - 8", r"et non $4x - 2$ : le $4$ multiplie aussi $2$")
FIGURES["tr2613_q3"] = _resol([("-3x", "12"), ("x", "-4")], [r"$: (-3)$"], fin=r"et non $4$ : $-3 \times 4 = -12$")
FIGURES["tr2613_q6"] = _resol([("7 - x", "10"), ("-x", "3"), ("x", "-3")], ["$-7$", r"$\times (-1)$"])
FIGURES["tr2614_q1"] = _tz(*_table([["forfait", "A", "B", "C"], [r"$100$ min", r"$25$ €", r"$17$ €", r"$30$ €"]], w0=1.3, w=1.3,
                                   couleurs={(1, 1): VERT}),
                           r"\node[anchor=north west,text=%s,pt] at (0,-1.3) {pour $100$ minutes, B est le moins cher};" % VERT)
FIGURES["tr2614_q4"] = _resol([(r"0{,}25x", r"12 + 0{,}05x"), (r"0{,}2x", "12"), ("x", "60")], [r"$-0{,}05x$", r"$: 0{,}2$"],
                              fin=r"$60$ minutes : $15$ € avec A comme avec B")
FIGURES["tr2615_q4"] = _resol([("15t", r"25(t - 0{,}5)"), ("15t", r"25t - 12{,}5"), ("0", r"10t - 12{,}5"), (r"12{,}5", "10t"), ("t", r"1{,}25")],
                              ["!on développe", "$-15t$", r"$+12{,}5$", "$: 10$"], fin=r"$1{,}25$ h $= 1$ h $15$ min : à $15$ h $15$")
FIGURES["tr2616_q3"] = _resol([("80x", r"2 \times 80(120 - x)"), ("80x", r"19\,200 - 160x"), ("240x", r"19\,200"), ("x", "80")],
                              ["!on développe", "$+160x$", "$: 240$"], fin=r"la clôture à $80$ m du bord gauche")


def _notes3():
    u, dx, larg = .12, .95, .3
    s = []
    for k in range(0, 21, 5):
        s.append(r"\draw[otMuted,line width=.5pt] (-.08,%s) -- (0,%s);" % (f(k * u), f(k * u)))
        s.append(r"\node[anchor=east,text=otMuted,pt] at (-.12,%s) {%d};" % (f(k * u), k))
    for i, v in enumerate((11, 14, 9)):
        x = (i + .7) * dx
        s.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt] (%s,0) rectangle (%s,%s);" % (f(x - larg), f(x + larg), f(v * u)))
        s.append(r"\node[anchor=north,text=otInk,pt] at (%s,-.08) {n° %d};" % (f(x), i + 1))
        s.append(r"\node[anchor=south,text=otInk,pt] at (%s,%s) {$%d$};" % (f(x), f(max(v, 34 / 3) * u + .06), v))
    W = 3.1 * dx
    m = 34 / 3 * u
    s += [r"\draw[otMuted,line width=.6pt] (0,0) -- (%s,0);" % f(W), r"\draw[otMuted,line width=.6pt] (0,0) -- (0,%s);" % f(20.5 * u),
          r"\draw[%s,line width=1pt,dash pattern=on 4pt off 2.5pt] (0,%s) -- (%s,%s);" % (VERT, f(m), f(W), f(m)),
          r"\node[anchor=west,text=%s] at (%s,%s) {moyenne $\dfrac{34}{3} \approx 11{,}3$};" % (VERT, f(W + .1), f(m))]
    return _tz(*s)


FIGURES["tr2617_q1"] = _notes3()
FIGURES["tr2617_q4"] = _resol([(r"\dfrac{34 + 2x}{5}", "12"), ("34 + 2x", "60"), ("2x", "26"), ("x", "13")], [r"$\times 5$", "$-34$", "$: 2$"], dy=1.0)
FIGURES["tr2618_q4"] = _resol([(r"2x + 0{,}5(40 - x)", "50"), (r"1{,}5x + 20", "50"), (r"1{,}5x", "30"), ("x", "20")],
                              ["!on développe, on réduit", "$-20$", r"$: 1{,}5$"], fin=r"$20$ pièces de $2$ € et $20$ de $0{,}50$ €")
FIGURES["tr2619_q3"] = _resol([("4x", "36 - 3x"), ("7x", "36"), ("x", r"\dfrac{36}{7}")], ["$+3x$", "$: 7$"], dy=1.0,
                              fin=r"$x \approx 5{,}14$ cm")
FIGURES["tr2620_q4"] = _resol([("75x + 756", "84x"), ("756", "9x"), ("x", "84")], ["$-75x$", "$: 9$"], fin=r"Diophante a vécu $84$ ans")


# ---------------------------------------------------------------- énoncés
def _inverses():
    s = [r"\node[anchor=west,text=otMuted,pt] at (-.6,.65) {chaque opération se défait par son inverse};"]
    for k, (a, b) in enumerate(((r"+7", r"-7"), (r"-4", r"+4"), (r"\times 5", r": 5"), (r": 3", r"\times 3"))):
        y = -.72 * k
        s += [_boite("a%d" % k, 0, y, "$%s$" % a), _boite("b%d" % k, 2.4, y, "$%s$" % b, ORANGE, "otOrange!14"),
              r"\draw[otMuted,line width=.8pt,{Stealth[length=2mm]}-{Stealth[length=2mm]}] (a%d.east) -- (b%d.west);" % (k, k)]
    return _tz(*s)


def _programmes():
    s = []
    for j, (titre, et) in enumerate((("Programme A", ["Choisir un nombre", r"Lui ajouter $3$", r"Multiplier par $4$"]),
                                     ("Programme B", ["Choisir un nombre", r"Le multiplier par $6$", r"Soustraire $2$"]))):
        x = j * 3.6
        s.append(r"\node[anchor=south,text=otNavy,font=\bfseries] at (%s,.42) {%s};" % (f(x), titre))
        for k, e in enumerate(et):
            s.append(r"\node[draw=otNavy,fill=otSky,line width=.8pt,rounded corners=3pt,minimum width=3.1cm,inner sep=4pt] (p%d%d) at (%s,%s) {%s};"
                     % (j, k, f(x), f(-.95 * k), e))
            if k:
                s.append(r"\draw[flg] (p%d%d.south) -- (p%d%d.north);" % (j, k - 1, j, k))
    return _tz(*s)


def _partage380():
    parts = [("Alice", 60), ("Bastien", 90), ("Chloé", 120), ("David", 110)]
    k = 6.4 / 380
    s, x = [], 0.0
    for nom, v in parts:
        w = v * k
        s.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.8pt] (%s,0) rectangle (%s,.6);" % (f(x), f(x + w)))
        s.append(r"\node[text=otNavy] at (%s,.3) {?};" % f(x + w / 2))
        s.append(r"\node[anchor=north,text=otInk,pt] at (%s,-.08) {%s};" % (f(x + w / 2), nom))
        x += w
    s += [r"\draw[decorate,decoration={brace,amplitude=4pt},otMuted,line width=.7pt] (0,.7) -- (%s,.7);" % f(x),
          r"\node[anchor=south,text=otInk] at (%s,.85) {$380$ € en tout};" % f(x / 2)]
    return _tz(*s)


def _forfaits():
    s = []
    for k, (n, t) in enumerate((("A", r"$0{,}25$ € par minute, sans abonnement"), ("B", r"$12$ € par mois, plus $0{,}05$ € par minute"),
                                ("C", r"$30$ € par mois, appels illimités"))):
        y = -.8 * k
        s += [r"\node[circle,draw=otNavy,fill=otSky,line width=.8pt,inner sep=2pt,minimum size=.55cm,text=otNavy] (f%d) at (0,%s) {%s};" % (k, f(y), n),
              r"\node[anchor=west,text=otInk] at ([xshift=6pt]f%d.east) {%s};" % (k, t)]
    return _tz(*s)


def _notes_enonce():
    u, dx, larg = .12, .95, .3
    s = []
    for k in range(0, 21, 5):
        s.append(r"\draw[otMuted,line width=.5pt] (-.08,%s) -- (0,%s);" % (f(k * u), f(k * u)))
        s.append(r"\node[anchor=east,text=otMuted,pt] at (-.12,%s) {%d};" % (f(k * u), k))
    for i, v in enumerate((11, 14, 9, None)):
        x = (i + .7) * dx
        if v is None:
            s.append(r"\draw[otOrange!85!black,line width=.8pt,dash pattern=on 3pt off 2pt] (%s,0) rectangle (%s,%s);" % (f(x - larg), f(x + larg), f(20 * u)))
            s.append(r"\node[text=%s] at (%s,%s) {?};" % (ORANGE, f(x), f(10 * u)))
        else:
            s.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt] (%s,0) rectangle (%s,%s);" % (f(x - larg), f(x + larg), f(v * u)))
            s.append(r"\node[anchor=south,text=otInk,pt] at (%s,%s) {$%d$};" % (f(x), f(v * u + .06), v))
        s.append(r"\node[anchor=north,text=otInk,pt] at (%s,-.08) {n° %d};" % (f(x), i + 1))
    W = 4.1 * dx
    s += [r"\draw[otMuted,line width=.6pt] (0,0) -- (%s,0);" % f(W), r"\draw[otMuted,line width=.6pt] (0,0) -- (0,%s);" % f(20.5 * u)]
    return _tz(*s)


def _tirelire():
    s = [r"\draw[otNavy,line width=.9pt,fill=otSky!40,rounded corners=10pt] (0,0) rectangle (4.2,1.9);",
         r"\draw[otNavy,line width=.9pt] (1.7,1.9) -- (2.5,1.9);",
         r"\fill[otNavy] (1.8,1.84) rectangle (2.4,1.96);"]
    for k, (x, y, t) in enumerate(((.65, .55, r"$2$ €"), (1.45, 1.25, r"$0{,}50$"), (2.2, .55, r"$2$ €"), (3.0, 1.2, r"$0{,}50$"), (3.55, .5, r"$0{,}50$"))):
        fond = "otOrange!22" if "2$ " in t else "white"
        s.append(r"\node[circle,draw=otNavy,fill=%s,line width=.7pt,minimum size=.75cm,inner sep=0pt,text=otInk,pt] at (%s,%s) {%s};" % (fond, f(x), f(y), t))
    s.append(r"\node[anchor=north,text=otInk] at (2.1,-.12) {$40$ pièces, $50$ € en tout};")
    return _tz(*s)


def _frise_enonce():
    k = .085
    X = lambda a: a * k
    H = .62
    s = []
    for (a, b, e, c) in ((0, 14, r"\frac{x}{6}", "otSky"), (14, 21, r"\frac{x}{12}", "otGreen!18"), (21, 33, r"\frac{x}{7}", "otSky"),
                         (33, 38, "5", "otOrange!20"), (38, 80, r"\frac{x}{2}", "otGreen!18"), (80, 84, "4", "otOrange!20")):
        s += [r"\fill[%s] (%s,0) rectangle (%s,%s);" % (c, f(X(a)), f(X(b)), f(H)),
              r"\node[text=otInk,anchor=south] at (%s,%s) {$%s$};" % (f(X((a + b) / 2)), f(H + .12), e)]
    s.append(r"\draw[barre] (0,0) rectangle (%s,%s);" % (f(X(84)), f(H)))
    for a in (14, 21, 33, 38, 80):
        s.append(r"\draw[barre] (%s,0) -- (%s,%s);" % (f(X(a)), f(X(a)), f(H)))
    s += [r"\draw[accol] (%s,-.12) -- (0,-.12);" % f(X(84)),
          r"\node[anchor=north,text=otInk] at (%s,-.42) {toute la vie : $x$ ans};" % f(X(42)),
          r"\node[anchor=north,text=otMuted,pt] at (%s,-.95) {enfance, jeunesse, avant le mariage, $5$ ans, vie du fils, $4$ ans};" % f(X(42))]
    return _tz(*s)


FIGURES["tr_en2600"] = _membres("3x + 5", "20", r"on remplace $x$ dans chaque membre, séparément")
FIGURES["tr_en2602"] = _inverses()
FIGURES["tr_en2609"] = _programmes()
FIGURES["tr_en2610"] = _partage380()
FIGURES["tr_en2614"] = _forfaits()
FIGURES["tr_en2617"] = _notes_enonce()
FIGURES["tr_en2618"] = _tirelire()
FIGURES["tr_en2620"] = _frise_enonce()


# ---------------------------------------------------------------- cours
def _cas():
    s = _resol_corps([("3x + 5", "3x - 1"), ("5", "-1")], ["$-3x$"], fin=r"fausse : aucune solution", der=ORANGE, nom="a")
    s.append(r"\begin{scope}[yshift=-2.5cm]")
    s += _resol_corps([("3(x - 2)", "3x - 6"), ("3x - 6", "3x - 6"), ("-6", "-6")], ["!on développe", "$-3x$"],
                      fin=r"toujours vraie : tous les nombres", nom="b")
    s.append(r"\end{scope}")
    return _tz(*s)


FIGURES["tr_cours_membres"] = _membres("4x - 1", "2x + 5")
FIGURES["tr_cours_tester"] = _test("4x - 1", "2x + 5", [("3", "11", "11", True), ("4", "15", "13", False)])
FIGURES["tr_cours_resol"] = _resol([("7x - 5", "3x + 11"), ("4x - 5", "11"), ("4x", "16"), ("x", "4")], ["$-3x$", "$+5$", "$: 4$"])
FIGURES["tr_cours_parentheses"] = _resol([("4(x - 3)", "2(x + 1) + 6"), ("4x - 12", "2x + 8"), ("2x - 12", "8"), ("2x", "20"), ("x", "10")],
                                         ["!on développe, on réduit", "$-2x$", "$+12$", "$: 2$"])
FIGURES["tr_cours_negatif"] = _resol([("8 - 3x", "x - 4"), ("8", "4x - 4"), ("12", "4x"), ("3", "x")], ["$+3x$", "$+4$", "$: 4$"])
FIGURES["tr_cours_cas"] = _cas()
FIGURES["tr_cours_virgules"] = _resol([(r"0{,}5x + 1{,}2", r"3{,}7"), ("5x + 12", "37"), ("5x", "25"), ("x", "5")], [r"$\times 10$", "$-12$", "$: 5$"])
