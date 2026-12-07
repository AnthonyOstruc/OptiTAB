# -*- coding: utf-8 -*-
r"""Figures du quiz « Nombres rationnels et fractions » (3e, notion 233).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : bleu marine = données, orange = seconde donnée,
vert foncé = éléments de réponse (corrigés seulement) ; barres de parts égales à l'échelle, droites graduées
à l'échelle. Remplissages clairs là où un nombre est écrit dans une part (texte lisible, aucun trait dessous).
Énoncés sans vert et sans réponse ; largeur ≤ 6,5 cm.
"""
import importlib.util
from fractions import Fraction as Fr
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig233_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, axe, point = _cours.f, _cours.axe, _cours.point

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  petit/.style={font=\otRegular\fontsize{9}{10}\selectfont},
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteG/.style={text=otMuted,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  cadreV/.style={draw=otGreenDark,line width=.8pt,rounded corners=3pt,text=otGreenDark,inner sep=4pt},
  cadreN/.style={draw=otNavy,line width=.8pt,rounded corners=3pt,text=otNavy,inner sep=4pt},
  cadreG/.style={draw=otMuted,line width=.7pt,rounded corners=3pt,text=otMuted,inner sep=4pt},
  flecheV/.style={otGreenDark,line width=.9pt,-{Stealth[length=2.2mm]}},
  flecheG/.style={otMuted,line width=.8pt,-{Stealth[length=2.2mm]}},
  accolV/.style={accol,otGreenDark},
}
"""

# remplissages : clairs (texte possible dans la part) ou soutenus (aucun texte dedans)
FB, FO, FV = "otNavy!22", "otOrange!40", "otGreen!35"
FVF = "otGreen!55"
FIGURES = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py


def tz(*corps):
    return "\n".join([r"\begin{tikzpicture}", *[c for c in corps if c], r"\end{tikzpicture}"])


def bande(x, y, w, h, n, couleurs, epais=()):
    """Barre de n parts égales : remplissages, séparations fines (épaisses aux rangs « epais »), contour."""
    d = w / n
    s = []
    for i, c in enumerate(couleurs):
        if c:
            s.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (c, f(x + i * d), f(y), f(x + (i + 1) * d), f(y + h)))
    for i in range(1, n):
        st = "otNavy,line width=.8pt" if i in epais else "otNavy!55,line width=.35pt"
        s.append(r"\draw[%s] (%s,%s) -- (%s,%s);" % (st, f(x + i * d), f(y), f(x + i * d), f(y + h)))
    s.append(r"\draw[otNavy,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (f(x), f(y), f(x + w), f(y + h)))
    return "\n".join(s)


def dans(x, y, w, n, h, textes, coul="otInk", style="petit"):
    """Textes au centre des parts d'une bande."""
    d = w / n
    return "\n".join(r"\node[%s,text=%s] at (%s,%s) {%s};" % (style, coul, f(x + (i + .5) * d), f(y + h / 2), t)
                     for i, t in enumerate(textes) if t)


def acc_dessus(x0, x1, y, txt, coul="otInk", st="accol", dy=.1, anchor="south", xt=None):
    xt = (x0 + x1) / 2 if xt is None else xt
    return (r"\draw[%s] (%s,%s) -- (%s,%s);" % (st, f(x0), f(y + dy), f(x1), f(y + dy)) + "\n"
            + r"\node[anchor=%s,text=%s,align=center] at (%s,%s) {%s};" % (anchor, coul, f(xt), f(y + dy + .2), txt))


def acc_dessous(x0, x1, y, txt, coul="otInk", st="accol", dy=.1, anchor="north", xt=None):
    xt = (x0 + x1) / 2 if xt is None else xt
    return (r"\draw[%s] (%s,%s) -- (%s,%s);" % (st, f(x1), f(y - dy), f(x0), f(y - dy)) + "\n"
            + r"\node[anchor=%s,text=%s,align=center] at (%s,%s) {%s};" % (anchor, coul, f(xt), f(y - dy - .2), txt))


def notes(x, y, lignes, dy=.5):
    """lignes : (texte, style) l'une sous l'autre."""
    return "\n".join(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes))


# ====================================================================== épreuve : le trail en relais (81 km)
T = 81
INES, MALO, SACHA_RESTE = Fr(2, 9), Fr(7, 27), Fr(4, 7)


def f_x1():
    """Division posée 2 ÷ 9 : le reste 2 revient."""
    cx = [0.0, .5, .95, 1.4]
    dy = .5
    s = []

    def ch(i, r, t, c="otInk"):
        s.append(r"\node[text=%s] at (%s,%s) {$%s$};" % (c, f(cx[i]), f(-r * dy), t))

    for i, t in enumerate("2000"):
        ch(i, 0, t)
    s.append(r"\node[text=otInk] at (.25,-.12) {,};")
    for r, (a, b) in ((1, (0, 1)), (3, (1, 2)), (5, (2, 3))):
        ch(a, r, "1")
        ch(b, r, "8")
        s.append(r"\node[text=otInk] at (%s,%s) {$-$};" % (f(cx[a] - .33), f(-r * dy)))
        s.append(r"\draw[otMuted,line width=.5pt] (%s,%s) -- (%s,%s);" % (f(cx[a] - .5), f(-(r + .5) * dy), f(cx[b] + .2), f(-(r + .5) * dy)))
    for r, (a, b) in ((2, (1, 2)), (4, (2, 3))):
        ch(a, r, "2", "otGreenDark")
        ch(b, r, "0")
    ch(3, 6, "2", "otGreenDark")
    s.append(r"\draw[otInk,line width=.6pt] (1.85,.3) -- (1.85,-.85);")
    s.append(r"\draw[otInk,line width=.6pt] (1.85,-.28) -- (3.6,-.28);")
    s.append(r"\node[text=otInk] at (2.3,0) {$9$};")
    s.append(r"\node[text=otGreenDark,anchor=west] at (1.95,-.6) {$0{,}222\ldots$};")
    s.append(notes(2.0, -1.35, [(r"le reste $2$ revient :", "noteV"), (r"le chiffre $2$ se répète", "noteV"),
                                (r"sans fin", "noteV")], dy=.48))
    return tz(*s)


FIGURES["x1_corrige"] = f_x1()


def f_x2():
    w = 6.3
    s = [bande(0, 0, w, .65, 9, [FV, FV]), dans(0, 0, w, 9, .65, ["$9$"] * 9)]
    s.append(acc_dessus(0, w, .65, r"parcours : $81$ km"))
    s.append(acc_dessous(0, 2 * w / 9, 0, r"$\dfrac{2}{9}$ du parcours : $2 \times 9 = 18$ km", "otGreenDark", "accolV",
                         anchor="north west", xt=0))
    s.append(notes(0, -1.45, [(r"une part : $81 \div 9 = 9$ km", "noteG")]))
    DONNEES["x2"] = {"parts": 9, "vertes": 2, "valeur": 9}
    return tz(*s)


FIGURES["x2_corrige"] = f_x2()


def f_x3():
    w, n = 6.0, 27
    d = w / n
    s = [bande(0, 0, w, .6, n, [FB] * 6 + [FO] * 7, epais=range(3, 27, 3))]
    s.append(acc_dessous(0, 6 * d, 0, r"Inès\\[3pt]$\dfrac{6}{27}$", "otNavy"))
    s.append(acc_dessous(6 * d, 13 * d, 0, r"Malo\\[3pt]$\dfrac{7}{27}$", "otOrange!85!black"))
    s.append(acc_dessus(0, 13 * d, .6, r"$\dfrac{6}{27} + \dfrac{7}{27} = \dfrac{13}{27}$", "otGreenDark", "accolV",
                        anchor="south west", xt=0))
    s.append(acc_dessus(24 * d, w, .6, r"$\dfrac{1}{9} = \dfrac{3}{27}$", "otMuted"))
    DONNEES["x3"] = {"parts": n, "ines": 6, "malo": 7, "neuviemes": 3}
    return tz(*s)


FIGURES["x3_corrige"] = f_x3()


def f_x4():
    x0, w, n = 1.1, 5.0, 27
    d = w / n
    s = [bande(x0, 0, w, .5, n, [FB] * 6), bande(x0, -.85, w, .5, n, [FO] * 6 + [FVF])]
    s.append(r"\node[anchor=east,text=otNavy] at (%s,.25) {Inès};" % f(x0 - .1))
    s.append(r"\node[anchor=east,text=otOrange!85!black] at (%s,-.6) {Malo};" % f(x0 - .1))
    s.append(r"\draw[otGreenDark,line width=.8pt,dash pattern=on 3pt off 2pt] (%s,.75) -- (%s,-1.05);" % (f(x0 + 6 * d), f(x0 + 6 * d)))
    s.append(notes(0, -1.3, [(r"Inès : $\dfrac{2}{9} = \dfrac{6}{27}$, soit $18$ km", "noteN"),
                             (r"Malo : $\dfrac{7}{27}$, soit $21$ km", "noteN"),
                             (r"$6 < 7$ : Malo court $\dfrac{1}{27}$ de plus, $3$ km", "noteV")], dy=.85))
    DONNEES["x4"] = {"parts": n, "ines": 6, "malo": 7}
    return tz(*s)


FIGURES["x4_corrige"] = f_x4()


def f_x5():
    pas, n = .5, 12
    s = [r"\draw[axe] (-.15,0) -- (%s,0);" % f(n * pas + .45)]
    for k in range(n + 1):
        s.append(r"\draw[grad] (%s,-.08) -- (%s,.08);" % (f(k * pas), f(k * pas)))
    for k in range(n):
        s.append(r"\draw[otGreenDark,line width=.7pt,-{Stealth[length=1.3mm]}] (%s,.1) to[out=65,in=115] (%s,.1);"
                 % (f(k * pas + .04), f((k + 1) * pas - .04)))
        s.append(r"\node[petit,text=otGreenDark,anchor=south] at (%s,.3) {$%d$};" % (f((k + .5) * pas), k + 1))
    s.append(r"\node[gradTexte] at (0,-.2) {$0$};")
    s.append(r"\node[gradTexte] at (%s,-.2) {$81$ km};" % f(n * pas))
    s.append(notes(-.15, 1.45, [(r"chaque bond : $\dfrac{27}{4}$ km $= 6{,}75$ km", "noteG")]))
    s.append(notes(-.15, -.7, [(r"$81 \div \dfrac{27}{4} = 81 \times \dfrac{4}{27} = 12$ bonds", "noteV")]))
    DONNEES["x5"] = {"bonds": n, "longueur": Fr(27, 4)}
    return tz(*s)


FIGURES["x5_corrige"] = f_x5()


def f_x6():
    w, n = 6.0, 27
    d = w / n
    s = [bande(0, 0, w, .6, n, [FB] * 6 + [FO] * 7 + [FVF] * 8, epais=range(13, 27, 2))]
    s.append(acc_dessus(0, 13 * d, .6, r"Inès et Malo\\[3pt]$\dfrac{13}{27}$", "otMuted"))
    s.append(acc_dessus(13 * d, w, .6, r"reste : $\dfrac{14}{27}$\\$7$ paquets de $2$ parts", "otMuted"))
    s.append(acc_dessous(13 * d, 21 * d, 0, r"Sacha : $4$ paquets sur $7$\\[3pt]$\dfrac{4}{7} \times \dfrac{14}{27} = \dfrac{8}{27}$\\[3pt]$\dfrac{8}{27} \times 81 = 24$ km",
                         "otGreenDark", "accolV"))
    DONNEES["x6"] = {"parts": n, "avant": 13, "paquet": 2, "sacha": 8}
    return tz(*s)


FIGURES["x6_corrige"] = f_x6()


def f_x7():
    w, n = 6.3, 7
    d = w / n
    s = [bande(0, 0, w, .6, n, [FV] * 3 + [FB] * 4), dans(0, 0, w, n, .6, ["$3$ km"] * n)]
    s.append(acc_dessus(0, w, .6, r"$21$ km en $\dfrac{7}{3}$ h"))
    for i in range(n):
        s.append(r"\node[petit,text=otMuted,anchor=north] at (%s,-.12) {$\dfrac{1}{3}$ h};" % f((i + .5) * d))
    s.append(acc_dessous(0, 3 * d, -1.0, r"$1$ h $= \dfrac{3}{3}$ h : $3 \times 3 = 9$ km", "otGreenDark", "accolV",
                         anchor="north west", xt=0))
    s.append(notes(0, -2.2, [(r"vitesse : $9$ km/h", "noteV"),
                             (r"durée : $\dfrac{7}{3}$ h $= 2$ h $20$ min", "noteV")], dy=.55))
    DONNEES["x7"] = {"parts": n, "km_part": 3, "vertes": 3}
    return tz(*s)


FIGURES["x7_corrige"] = f_x7()


def f_x8():
    U = 1.3
    s = []
    X = lambda q: .4 + (q - 5) * U
    s.append(r"\draw[axe] (0,0) -- (%s,0);" % f(X(9) + .5))
    for q in range(5, 10):
        s.append(r"\draw[grad] (%s,-.08) -- (%s,.08);" % (f(X(q)), f(X(q))))
    for q, nom, c, lab in ((6, "Inès, Lou", "otGreenDark", r"$\dfrac{2}{9} = \dfrac{6}{27}$"),
                           (7, "Malo", "otNavy", r"$\dfrac{7}{27}$"), (8, "Sacha", "otNavy", r"$\dfrac{8}{27}$")):
        s.append(point(X(q), 0, c))
        s.append(r"\node[anchor=south,text=%s] at (%s,.15) {%s};" % (c, f(X(q)), lab))
        s.append(r"\node[petit,anchor=north,text=otMuted] at (%s,-.18) {%s};" % (f(X(q)), nom))
    y2 = -2.3
    Y = lambda q: .4 + (q + 9) * U
    s.append(r"\draw[axe] (0,%s) -- (%s,%s);" % (f(y2), f(Y(-5) + .5), f(y2)))
    for q in range(-9, -4):
        s.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(Y(q)), f(y2 - .08), f(Y(q)), f(y2 + .08)))
    for q, c in ((-8, "otGreenDark"), (-7, "otNavy")):
        s.append(point(Y(q), y2, c))
        s.append(r"\node[anchor=south,text=%s] at (%s,%s) {$-\dfrac{%d}{27}$};" % (c, f(Y(q)), f(y2 + .15), -q))
    s.append(r"\node[petit,anchor=north east,text=otMuted] at (%s,%s) {vers $0$};" % (f(Y(-5) + .5), f(y2 - .15)))
    s.append(notes(0, y2 - .75, [(r"$-\dfrac{8}{27}$ est plus loin de $0$ : $-\dfrac{8}{27} < -\dfrac{7}{27}$", "noteV"),
                                 (r"$\dfrac{7}{27} = 0{,}259\,259\ldots \approx 0{,}26$", "noteV")], dy=.85))
    DONNEES["x8"] = {"positifs": (6, 7, 8), "negatifs": (-8, -7)}
    return tz(*s)


FIGURES["x8_corrige"] = f_x8()


# ====================================================================== quiz 1
def f_a1():
    cx = (.6, 2.75, 5.45)
    s = [r"\node[petit,text=otMuted,align=center] at (%s,0) {%s};" % (f(x), t)
         for x, t in zip(cx, ("nombre", r"quotient\\d'entiers", "rationnel ?"))]
    s.append(r"\draw[otRule,line width=.6pt] (0,-.5) -- (6.4,-.5);")
    lignes = [(r"$\dfrac{22}{7}$", r"$\dfrac{22}{7}$", "oui"), (r"$0{,}36$", r"$\dfrac{36}{100} = \dfrac{9}{25}$", "oui"),
              (r"$-6$", r"$\dfrac{-6}{1}$", "oui"), (r"$\sqrt{11}$", "aucun", "non")]
    for k, ligne in enumerate(lignes):
        y = -1.25 - k * 1.0
        c = "otGreenDark" if k == 3 else "otNavy"
        for x, t in zip(cx, ligne):
            s.append(r"\node[text=%s] at (%s,%s) {%s};" % ("otInk" if (x == cx[0] and k < 3) else c, f(x), f(y), t))
    s.append(r"\draw[otGreenDark,line width=.8pt,rounded corners=3pt] (0,-3.8) rectangle (6.4,-4.7);")
    s.append(notes(0, -4.9, [(r"$\sqrt{11} = 3{,}316\,6\ldots$ : illimitée, non périodique", "noteV")]))
    return tz(*s)


FIGURES["a1_corrige"] = f_a1()


def f_a2():
    s = [r"\node[anchor=east,text=otInk] at (2.0,0) {$91 = 7 \times {}$};",
         r"\node[cadreV,anchor=west,inner sep=2.5pt] at (2.05,0) {$13$};",
         r"\node[anchor=east,text=otInk] at (2.0,-.85) {$143 = 11 \times {}$};",
         r"\node[cadreV,anchor=west,inner sep=2.5pt] at (2.05,-.85) {$13$};",
         r"\node[anchor=west,text=otGreenDark] at (3.0,-.42) {facteur commun};"]
    s.append(notes(0, -1.45, [(r"$\dfrac{91}{143} = \dfrac{7 \times 13}{11 \times 13} = \dfrac{7}{11}$", "noteV")]))
    return tz(*s)


FIGURES["a2_corrige"] = f_a2()


def f_a3():
    s = [r"\node[anchor=east,text=otMuted] at (2.55,0) {multiples de $14$ :};",
         r"\node[anchor=east,text=otMuted] at (2.55,-.8) {multiples de $21$ :};"]
    for x, t in ((3.0, "14"), (3.8, "28"), (4.6, "42")):
        s.append(r"\node[text=%s] at (%s,0) {$%s$};" % ("otGreenDark" if t == "42" else "otInk", f(x), t))
    for x, t in ((3.4, "21"), (4.6, "42")):
        s.append(r"\node[text=%s] at (%s,-.8) {$%s$};" % ("otGreenDark" if t == "42" else "otInk", f(x), t))
    s.append(r"\draw[otGreenDark,line width=.8pt,rounded corners=4pt] (4.22,.32) rectangle (4.98,-1.12);")
    s.append(notes(0, -1.4, [(r"$\dfrac{3}{14} = \dfrac{9}{42}$ et $\dfrac{5}{21} = \dfrac{10}{42}$", "noteV"),
                             (r"$A = \dfrac{9 + 10}{42} = \dfrac{19}{42}$", "noteV")], dy=.9))
    return tz(*s)


FIGURES["a3_corrige"] = f_a3()


def f_a4():
    cx = (.5, 2.2, 4.6)
    s = [r"\node[petit,text=otMuted] at (%s,0) {%s};" % (f(x), t) for x, t in zip(cx, ("fraction", "calcul", "écriture décimale"))]
    s.append(r"\draw[otRule,line width=.6pt] (0,-.3) -- (6.0,-.3);")
    lignes = [(r"$\dfrac{7}{16}$", r"$7 \div 16$", r"$0{,}4375$"), (r"$\dfrac{5}{11}$", r"$5 \div 11$", r"$0{,}454\,545\ldots$"),
              (r"$\dfrac{13}{20}$", r"$\dfrac{65}{100}$", r"$0{,}65$"), (r"$\dfrac{11}{4}$", r"$11 \div 4$", r"$2{,}75$")]
    for k, ligne in enumerate(lignes):
        y = -1.0 - k * 1.0
        for x, t, c in zip(cx, ligne, ("otInk", "otMuted", "otGreenDark")):
            s.append(r"\node[text=%s] at (%s,%s) {%s};" % (c, f(x), f(y), t))
    s.append(notes(0, -4.6, [(r"$5 \div 11$ : le reste $5$ revient,", "noteV"), (r"les chiffres $4$ et $5$ se répètent", "noteV")], dy=.48))
    return tz(*s)


FIGURES["a4_corrige"] = f_a4()


def f_a5():
    ech = 6.0 / 60
    a, b, c = 16 * ech, 21 * ech, 23 * ech
    s = [r"\fill[%s] (0,0) rectangle (%s,.7);" % (FB, f(a)),
         r"\fill[%s] (%s,0) rectangle (%s,.7);" % (FO, f(a), f(a + b)),
         r"\fill[%s] (%s,0) rectangle (6,.7);" % (FV, f(a + b)),
         r"\draw[otNavy,line width=.6pt] (%s,0) -- (%s,.7) (%s,0) -- (%s,.7);" % (f(a), f(a), f(a + b), f(a + b)),
         r"\draw[otNavy,line width=.8pt] (0,0) rectangle (6,.7);"]
    for x0, x1, t in ((0, a, "potager"), (a, a + b, "pelouse"), (a + b, 6, "fleurs")):
        s.append(r"\node[petit,text=otInk] at (%s,.35) {%s};" % (f((x0 + x1) / 2), t))
    s.append(acc_dessous(0, a, 0, r"$\dfrac{16}{60}$", "otNavy"))
    s.append(acc_dessous(a, a + b, 0, r"$\dfrac{21}{60}$", "otOrange!85!black"))
    s.append(acc_dessous(a + b, 6, 0, r"$\dfrac{23}{60}$", "otGreenDark", "accolV"))
    s.append(r"\draw[otMuted,line width=.7pt,dash pattern=on 2pt off 1.5pt] (3,.78) -- (3,1.15);")
    s.append(r"\node[petit,anchor=south,text=otMuted] at (3,1.15) {moitié : $\dfrac{30}{60}$};")
    s.append(notes(0, -1.45, [(r"$\dfrac{16}{60} + \dfrac{21}{60} = \dfrac{37}{60}$", "noteV"),
                              (r"fleurs : $1 - \dfrac{37}{60} = \dfrac{23}{60} < \dfrac{30}{60}$", "noteV")], dy=.9))
    DONNEES["a5"] = {"total": 60, "parts": (16, 21, 23)}
    return tz(*s)


FIGURES["a5_corrige"] = f_a5()


# ====================================================================== quiz 2
def f_b1():
    s = [r"\node[cadreN] (A) at (0,0) {$-\dfrac{4}{11}$};",
         r"\node[cadreV] (B) at (3.6,0) {$-\dfrac{11}{4}$};",
         r"\draw[flecheV] (A.north east) to[bend left=35] node[above,text=otGreenDark] {inverse : produit $= 1$} (B.north west);",
         r"\node[cadreG] (C) at (0,-2.1) {$\dfrac{4}{11}$};",
         r"\draw[flecheG] (A.south) -- node[right,text=otMuted] {opposé : somme $= 0$} (C.north);"]
    s.append(notes(-.6, -3.0, [(r"$-\dfrac{4}{11} \times \left(-\dfrac{11}{4}\right) = \dfrac{44}{44} = 1$", "noteV")]))
    return tz(*s)


FIGURES["b1_corrige"] = f_b1()


def f_b2():
    s = [r"\node[cadreN] (A) at (0,0) {$\dfrac{9}{20} \times \dfrac{8}{15}$};",
         r"\node[cadreN] (B) at (0,-1.8) {$\dfrac{72}{300}$};",
         r"\node[cadreV] (C) at (0,-3.6) {$\dfrac{6}{25}$};",
         r"\draw[flecheG] (A.south) -- node[right,text=otMuted,align=left] {$9 \times 8$ en haut\\$20 \times 15$ en bas} (B.north);",
         r"\draw[flecheV] (B.south) -- node[right,text=otGreenDark,align=left] {$\div 12$ en haut\\et en bas} (C.north);"]
    return tz(*s)


FIGURES["b2_corrige"] = f_b2()


def f_b3():
    s = [r"\node[anchor=east,text=otInk] at (1.75,0) {$C = \dfrac{9}{8} -$};",
         r"\node[cadreV,anchor=west] (P) at (1.8,0) {$\dfrac{5}{9} \times \dfrac{27}{16}$};",
         r"\node[text=otGreenDark] (R) at (2.75,-1.75) {$\dfrac{5 \times 3 \times 9}{9 \times 16} = \dfrac{15}{16}$};",
         r"\draw[flecheV] (P.south) -- (P.south |- R.north);",
         r"\node[petit,anchor=west,text=otMuted] at (2.62,-.95) {d'abord le produit};"]
    s.append(notes(0, -2.55, [(r"puis $C = \dfrac{18}{16} - \dfrac{15}{16} = \dfrac{3}{16}$", "noteV")]))
    return tz(*s)


FIGURES["b3_corrige"] = f_b3()


def f_b4():
    V = lambda t: r"\textcolor{otGreenDark}{%s}" % t
    num = r"5 \times %s \times %s \times %s \times 3" % (V("7"), V("2"), V("3"))
    den = r"%s \times 2 \times 2 \times %s \times %s \times 7" % (V("2"), V("3"), V("7"))
    s = [notes(0, 0, [(r"signe : un négatif fois un positif, résultat négatif", "noteG")]),
         r"\node[anchor=west,text=otInk] at (0,-1.15) {$-\dfrac{%s}{%s}$};" % (num, den),
         notes(0, -1.8, [(r"en vert : les facteurs communs $2$, $3$ et $7$", "noteV"),
                         (r"$= -\dfrac{5 \times 3}{2 \times 2 \times 7} = -\dfrac{15}{28}$", "noteV")], dy=.55)]
    return tz(*s)


FIGURES["b4_corrige"] = f_b4()


def f_b5():
    s = [r"\node[petit,anchor=south,text=otMuted] at (1.5,.35) {$14 + 7 = 21$ points};"]
    for r in range(3):
        y = -.6 * r
        c = "otOrange!85!black" if r == 2 else "otNavy"
        for k in range(7):
            s.append(r"\fill[%s] (%s,%s) circle (.11);" % (c, f(.3 + .4 * k), f(y)))
        s.append(r"\draw[otGreenDark,line width=.8pt,rounded corners=4pt] (.05,%s) rectangle (2.95,%s);" % (f(y - .24), f(y + .24)))
        s.append(r"\node[petit,anchor=west,text=otGreenDark] at (3.05,%s) {$7$};" % f(y))
    s.append(notes(0, -1.65, [(r"$\dfrac{14 + 7}{7} = \dfrac{21}{7} = 3$ groupes de $7$", "noteV"),
                              (r"et non $14 + 1 = 15$", "noteG")], dy=.85))
    DONNEES["b5"] = {"lignes": 3, "par_ligne": 7, "bleues": 2}
    return tz(*s)


FIGURES["b5_corrige"] = f_b5()


# ====================================================================== quiz 3
def f_c1():
    w, n = 6.3, 14
    d = w / n
    s = [bande(0, 0, w, .6, n, [FVF] * 11)]
    s.append(acc_dessus(0, w, .6, r"salle : $840$ places"))
    s.append(acc_dessous(0, 11 * d, 0, r"$\dfrac{11}{14}$ : $11 \times 60 = 660$ spectateurs", "otGreenDark", "accolV"))
    s.append(notes(0, -1.45, [(r"une part : $840 \div 14 = 60$ places", "noteG")]))
    DONNEES["c1"] = {"parts": n, "vertes": 11}
    return tz(*s)


FIGURES["c1_corrige"] = f_c1()


def f_c2():
    U = 1.1
    X = lambda q: .3 + (q + 47) * U
    s = [r"\draw[axe] (0,0) -- (%s,0);" % f(X(-42) + .5)]
    for q in range(-47, -41):
        s.append(r"\draw[grad] (%s,-.08) -- (%s,.08);" % (f(X(q)), f(X(q))))
    s.append(point(X(-44), 0, "otNavy"))
    s.append(r"\node[anchor=south,text=otNavy] at (%s,.15) {$-\dfrac{4}{5} = -\dfrac{44}{55}$};" % f(X(-44)))
    s.append(point(X(-45), 0, "otGreenDark"))
    s.append(r"\node[anchor=north,text=otGreenDark] at (%s,-.15) {$-\dfrac{9}{11} = -\dfrac{45}{55}$};" % f(X(-45)))
    s.append(r"\node[petit,anchor=north east,text=otMuted] at (%s,-.15) {vers $0$};" % f(X(-42) + .5))
    s.append(r"\node[petit,anchor=south west,text=otMuted] at (0,1.25) {une graduation : $\dfrac{1}{55}$};")
    s.append(notes(0, -1.35, [(r"$-\dfrac{45}{55}$ est plus loin de $0$ :", "noteV"),
                              (r"$-\dfrac{9}{11} < -\dfrac{4}{5}$", "noteV")], dy=.8))
    DONNEES["c2"] = {"de": -47, "a": -42, "points": (-45, -44)}
    return tz(*s)


FIGURES["c2_corrige"] = f_c2()


def f_c3():
    w, n = 6.05, 11
    d = w / n
    s = [bande(0, 0, w, .6, n, [FB] * 2 + [FVF] * 4)]
    s.append(acc_dessus(0, 2 * d, .6, r"salle\\[3pt]$\dfrac{2}{11}$", "otNavy"))
    s.append(acc_dessus(2 * d, w, .6, r"reste : $\dfrac{9}{11}$, soit $9$ parts", "otMuted"))
    s.append(acc_dessous(2 * d, 6 * d, 0, r"matériel : $4$ parts sur les $9$ du reste\\[3pt]$\dfrac{4}{9} \times \dfrac{9}{11} = \dfrac{4}{11}$ du budget",
                         "otGreenDark", "accolV", anchor="north west", xt=0))
    DONNEES["c3"] = {"parts": n, "salle": 2, "materiel": 4}
    return tz(*s)


FIGURES["c3_corrige"] = f_c3()

C4_POINTS = {"G": Fr(3, 11), "E": Fr(5, 13), "H": Fr(8, 13), "F": Fr(13, 15)}


def droite_c4(corrige):
    U, x0 = 5.6, .4
    X = lambda v: x0 + U * float(v)
    s = [r"\draw[axe] (.1,0) -- (%s,0);" % f(X(1) + .45)]
    for v, t in ((0, "$0$"), (1, "$1$")):
        s.append(r"\draw[grad] (%s,-.08) -- (%s,.08);" % (f(X(v)), f(X(v))))
        s.append(r"\node[gradTexte] at (%s,-.2) {%s};" % (f(X(v)), t))
    if corrige:
        s.append(r"\draw[otMuted,line width=.6pt,dash pattern=on 2pt off 1.5pt] (%s,-.12) -- (%s,.5);" % (f(X(Fr(1, 2))), f(X(Fr(1, 2)))))
        s.append(r"\node[petit,anchor=south,text=otMuted] at (%s,.5) {$\dfrac{1}{2}$};" % f(X(Fr(1, 2))))
    for nom, v in C4_POINTS.items():
        s.append(point(X(v), 0, "otNavy"))
        s.append(r"\node[anchor=south,text=otNavy] at (%s,.15) {$%s$};" % (f(X(v)), nom))
        if corrige:
            s.append(r"\node[anchor=north,text=otGreenDark] at (%s,-.2) {$\dfrac{%d}{%d}$};" % (f(X(v)), v.numerator, v.denominator))
    if corrige:
        s.append(notes(0, -1.35, [(r"$\dfrac{3}{11} < \dfrac{5}{13} < \dfrac{1}{2} < \dfrac{8}{13} < \dfrac{13}{15}$", "noteV")]))
    DONNEES["c4"] = {"U": U, "x0": x0}
    return tz(*s)


FIGURES["c4_enonce"] = droite_c4(False)
FIGURES["c4_corrige"] = droite_c4(True)


def f_c5():
    w, n = 6.0, 6
    s = [bande(0, 0, w, 1.15, n, [FV] * n), dans(0, 0, w, n, 1.15, [r"$\dfrac{11}{6}$"] * n, style="inner sep=1pt")]
    s.append(acc_dessus(0, w, 1.15, r"ruban : $11$ m, $6$ morceaux de $\dfrac{11}{6}$ m"))
    s.append(notes(0, -.3, [(r"$11 \div 6 = 1{,}8333\ldots \approx 1{,}83$", "noteV"),
                            (r"$6 \times 1{,}83 = 10{,}98$ m : il manque $2$ cm", "noteG")], dy=.55))
    DONNEES["c5"] = {"parts": n, "longueur": 11}
    return tz(*s)


FIGURES["c5_corrige"] = f_c5()
