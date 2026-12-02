# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (30/11), exécutées à la fin de figures.py (mêmes outils : barre(), fr(),
accolade_dessus/dessous()). Barres en parts égales ; parts ajoutées en vert, parts retirées en rose.
Valeurs recalculées ici (fractions exactes) ; TRX est relu par verif_transition_266.py."""
from fractions import Fraction as Fr

TRX = {}
PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
ORC = "otOrange!22"     # cases qui portent un nombre : couleurs claires
RET = ROSE              # parts retirées


def T(x, y, s, anc="center", c="otInk", font=""):
    fo = ",font=%s" % font if font else ""
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center%s] at (%s,%s) {%s};" % (anc, c, fo, f(x), f(y), s)


def unites(x, y, n_unites, den, couleurs, w=2.4, h=.5, gap=.12):
    """n_unites barres d'une unité côte à côte, chacune en den parts ; couleurs : liste continue des parts."""
    L = []
    for u in range(n_unites):
        L.append(barre(x + u * (w + gap), y, w, h, den, couleurs[u * den:(u + 1) * den]))
    return L


def ligne(y, n, couleurs, gauche, bas, W=6.0, h=.5, cbas=VERTF):
    L = [barre(0, y, W, h, n, couleurs), T(-.15, y + h / 2, gauche, "east")]
    if bas:
        L.append(T(W / 2, y - .12, bas, "north", cbas))
    return L


# ============================================================== 2812
FIGURES["tr2812_q2"] = tikz(ligne(0, 11, [BLEU] * 5 + [VERT] * 4, "a)", r"$\dfrac{5}{11} + \dfrac{4}{11} = \dfrac{9}{11}$")
                            + ligne(-1.75, 12, [BLEU] * 7 + [VERT], "c)", r"$\dfrac{7}{12} + \dfrac{1}{12} = \dfrac{8}{12} = \dfrac{2}{3}$"))
FIGURES["tr2812_q3"] = tikz(ligne(0, 10, [VERT] * 7 + [RET] * 3, "$1$", r"$\dfrac{10}{10} - \dfrac{3}{10} = \dfrac{7}{10}$")
                            + [accolade_dessus(4.2, 6.0, .5, "on retire %s" % fr(3, 10), ORF)])
TRX["2812"] = (Fr(2, 9) + Fr(4, 9), Fr(5, 11) + Fr(4, 11), Fr(13, 7) - Fr(6, 7), Fr(7, 12) + Fr(1, 12), Fr(17, 15) - Fr(8, 15),
               1 - Fr(3, 10), Fr(2, 5) + Fr(1, 5))

# ============================================================== 2814
FIGURES["tr2814_q4"] = tikz(ligne(0, 5, [BLEU], fr(1, 5), "") + ligne(-1.0, 10, [BLEU] * 2 + [VERT] * 7, r"$=$ " + fr(2, 10),
                                                                     r"$\dfrac{2}{10} + \dfrac{7}{10} = \dfrac{9}{10}$"))
TRX["2814"] = (Fr(1, 4) + Fr(3, 8), Fr(1, 5) + Fr(7, 10), Fr(7, 10) - Fr(1, 2), Fr(3, 4) - Fr(5, 12), 2 - Fr(3, 4))

# ============================================================== 2810
def reservoir_l():
    W = 7.2
    L = [barre(0, 0, W, .55, 12, [ORC] * 3 + [BLEU] * 5 + [VERTC] * 4)]
    for i in range(12):
        L.append(T(W / 12 * (i + .5), .275, "$5$ L", font=PETIT))
    L += [accolade_dessus(0, 3 * W / 12, .55, "matin", ORF), accolade_dessus(3 * W / 12, 8 * W / 12, .55, "après-midi", "otNavy"),
          accolade_dessous(8 * W / 12, W, 0, r"reste : %s, soit $20$ L" % fr(4, 12), VERTF, style="accolV")]
    TRX["2810"] = (Fr(1, 4) + Fr(5, 12), 1 - (Fr(1, 4) + Fr(5, 12)), 60 // 12 * 4, 60 // 4, 60 // 12 * 5)
    return tikz(L)


FIGURES["tr2810_q4"] = reservoir_l()

# ============================================================== 2817
FIGURES["tr2817_q1"] = tikz(unites(0, 0, 2, 8, [VERT] * 8 + [RET] * 3) +
                            [T(2.5, -.12, r"$\dfrac{11}{8} - \dfrac{3}{8} = \dfrac{8}{8} = 1$", "north", VERTF)])
FIGURES["tr2817_q2"] = tikz(unites(0, 0, 2, 8, [BLEU] * 4 + [ORANGE] * 3 + [VERT] * 2) +
                            [T(2.5, -.12, r"$\dfrac{4}{8} + \dfrac{3}{8} + \dfrac{2}{8} = \dfrac{9}{8}$", "north", VERTF)])
FIGURES["tr2817_q3"] = tikz(unites(0, 0, 3, 4, [VERT] * 7 + [RET] * 5, w=2.0) +
                            [T(3.1, -.12, r"$\dfrac{12}{4} - \dfrac{5}{4} = \dfrac{7}{4}$", "north", VERTF)])
TRX["2817"] = (Fr(5, 12) + Fr(1, 12), Fr(11, 8) - Fr(3, 8), Fr(13, 15) - Fr(4, 15), Fr(3, 7) + Fr(9, 14), Fr(5, 6) - Fr(2, 3),
               Fr(7, 9) + Fr(1, 3), Fr(11, 12) - Fr(1, 4), Fr(1, 2) + Fr(3, 8) + Fr(1, 4), 3 - Fr(5, 4), Fr(4, 3) - 1)

# ============================================================== 2818
FIGURES["tr2818_q1"] = tikz(ligne(0, 5, [BLEU] + [VERT] * 4, "c)", r"$\dfrac{1}{5} + \dfrac{4}{5} = 1$")
                            + ligne(-1.75, 10, [BLEU] * 5 + [VERT] * 4, "d)", r"$\dfrac{5}{10} + \dfrac{4}{10} = \dfrac{9}{10}$"))
FIGURES["tr2818_q2"] = tikz(unites(0, 0, 2, 8, [BLEU] * 4 + [ORANGE] * 6)
                            + [T(5.1, .25, r"$\dfrac{4}{8} + \dfrac{6}{8} = \dfrac{10}{8}$", "west", "otNavy")]
                            + unites(0, -1.0, 2, 8, [VERT] * 5 + [RET] * 5)
                            + [T(5.1, -.75, r"$\dfrac{10}{8} - \dfrac{5}{8} = \dfrac{5}{8}$", "west", VERTF)])
TRX["2818"] = (Fr(7, 8) - Fr(3, 8), Fr(5, 6) - Fr(1, 3), 1 - Fr(1, 5), Fr(9, 10) - Fr(1, 2),
               Fr(1, 2) + Fr(3, 4) - Fr(5, 8), 2 - Fr(1, 3) - Fr(5, 6))

# ============================================================== 2819
FIGURES["tr2819_q2"] = tikz(ligne(0, 6, [VERT] * 3 + [RET] * 2, "", r"$\dfrac{5}{6} - \dfrac{2}{6} = \dfrac{3}{6} = \dfrac{1}{2}$"))
FIGURES["tr2819_q3"] = tikz(ligne(0, 5, [BLEU] * 3, fr(3, 5), "") + ligne(-.9, 10, [BLEU] * 6, r"$=$ " + fr(6, 10), "")
                            + ligne(-1.8, 10, [ORC] * 3, fr(3, 10), r"%s n'est pas égal à %s" % (fr(3, 5), fr(3, 10)), cbas=ORF))


def plus_que_un():
    W = 4.8
    L = [barre(0, 0, W, .5, 6, [BLEU] * 5 + [VERT]), barre(W + .12, 0, W / 6, .5, 1, [VERT]),
         r"\draw[%s,line width=1.3pt] (%s,-.2) -- (%s,.75);" % (ORF, f(W + .06), f(W + .06)), T(W + .06, .8, "$1$", "south", ORF),
         T(W / 2, -.12, r"$\dfrac{5}{6} + \dfrac{2}{6} = \dfrac{7}{6}$, plus grand que $1$", "north", VERTF)]
    TRX["2819"] = (Fr(3, 4) + Fr(1, 8), Fr(5, 6) - Fr(1, 3), Fr(3, 5) + Fr(1, 10), Fr(5, 6) + Fr(1, 3), 1 - Fr(3, 7))
    return tikz(L)


FIGURES["tr2819_q4"] = plus_que_un()

# ============================================================== 2830
def verres():
    W = 6.0
    L = [barre(0, 0, W, .55, 5, [VERT] * 2 + [BLEU] * 2)]
    L += [accolade_dessous(0, 2 * W / 5, 0, "verre $1$", VERTF, style="accolV"), accolade_dessous(2 * W / 5, 4 * W / 5, 0, "verre $2$", "otNavy"),
          accolade_dessus(4 * W / 5, W, .55, "reste %s L" % fr(1, 8), ORF), T(-.15, .275, "%s L" % fr(5, 8), "east")]
    TRX["2830"] = (Fr(1, 2) + Fr(3, 8), Fr(3, 2) - Fr(7, 8), Fr(5, 8) - Fr(1, 4) - Fr(1, 4), Fr(100, 8))
    return tikz(L)


FIGURES["tr2830_q4"] = verres()

# ============================================================== 2824
def livre_reste():
    W = 7.2
    L = [barre(0, 0, W, .55, 12, [BLEU] * 4 + [ORC] * 5 + [VERTC] * 2)]
    for i in range(12):
        L.append(T(W / 12 * (i + .5), .275, "$20$", font=PETIT))
    L += [accolade_dessus(0, 4 * W / 12, .55, "lundi", "otNavy"), accolade_dessus(4 * W / 12, 9 * W / 12, .55, "mardi", ORF),
          accolade_dessus(9 * W / 12, 11 * W / 12, .55, "mercredi", VERTF),
          accolade_dessous(11 * W / 12, W, 0, r"reste %s : $20$ pages" % fr(1, 12), VERTF, style="accolV")]
    TRX["2824"] = (Fr(1, 3) + Fr(5, 12), 240 // 12 * 9, Fr(40, 240), 1 - Fr(1, 3) - Fr(5, 12) - Fr(1, 6))
    return tikz(L)


FIGURES["tr2824_q5"] = livre_reste()

# ============================================================== 2815
FIGURES["tr2815_q4"] = tikz(ligne(0, 4, [BLEU] * 2, "sport %s" % fr(1, 2), "") + ligne(-.9, 4, [ORANGE], "théâtre %s" % fr(1, 4), "")
                            + [accolade_dessous(1.5, 3.0, -.9, r"écart : $\dfrac{2}{4} - \dfrac{1}{4} = \dfrac{1}{4}$, soit $10$ élèves", VERTF, style="accolV")])
TRX["2815"] = (Fr(1, 2) + Fr(1, 4) + Fr(1, 8), 1 - Fr(7, 8), Fr(1, 2) - Fr(1, 4), (20, 10, 5, 5))

# ============================================================== 2811
def gourde():
    W = 6.0
    L = [barre(0, 0, W, .55, 10, [ORANGE] * 3 + [BLEU] * 5), T(-.15, .275, "$1$ L", "east")]
    L += [accolade_dessus(0, 3 * W / 10, .55, "matin", ORF), accolade_dessus(3 * W / 10, 8 * W / 10, .55, "après-midi", "otNavy"),
          accolade_dessous(8 * W / 10, W, 0, "reste : $20$ cL", VERTF, style="accolV"),
          r"\draw[%s,line width=.8pt,{Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}] (%s,-1.15) -- (%s,-1.15);" % (ORF, f(W - 2.5 * W / 10), f(W)),
          T(W - 1.25 * W / 10, -1.2, r"%s L $= 25$ cL : il en manque" % fr(1, 4), "north", ORF)]
    TRX["2811"] = (Fr(4, 9) + Fr(1, 3), 1 - Fr(7, 9), Fr(4, 9) * 18, Fr(3, 10) + Fr(1, 2), 1 - Fr(4, 5), Fr(1, 4) > Fr(1, 5))
    return tikz(L)


FIGURES["tr2811_q7"] = gourde()

# ============================================================== cours
FIGURES["cours_soustraction"] = tikz(ligne(0, 8, [VERT] * 4 + [RET] * 3, "", r"$\dfrac{7}{8} - \dfrac{3}{8} = \dfrac{4}{8} = \dfrac{1}{2}$"))
FIGURES["cours_un_moins"] = tikz(ligne(0, 10, [VERT] * 7 + [RET] * 3, "$1$", r"$1 - \dfrac{3}{10} = \dfrac{10}{10} - \dfrac{3}{10} = \dfrac{7}{10}$"))
FIGURES["cours_entier"] = tikz(unites(0, 0, 2, 4, [VERT] * 5 + [RET] * 3) +
                               [T(2.5, -.12, r"$2 - \dfrac{3}{4} = \dfrac{8}{4} - \dfrac{3}{4} = \dfrac{5}{4}$", "north", VERTF)])
FIGURES["cours_erreur"] = tikz(ligne(0, 5, [BLEU] * 2 + [VERT], fr(3, 5), r"$\dfrac{2}{5} + \dfrac{1}{5} = \dfrac{3}{5}$")
                               + ligne(-1.75, 10, [ORC] * 3, fr(3, 10), r"%s est plus petit que %s : ce ne peut pas être la somme" % (fr(3, 10), fr(2, 5)), cbas=ORF))
FIGURES["cours_superieur1"] = tikz(unites(0, 0, 2, 4, [BLEU] * 3 + [VERT] * 2) +
                                   [T(2.5, -.12, r"$\dfrac{3}{4} + \dfrac{2}{4} = \dfrac{5}{4} = 1 + \dfrac{1}{4}$", "north", VERTF)])
FIGURES["cours_simplifier"] = tikz(ligne(0, 9, [VERT] * 6, fr(6, 9), "") + ligne(-.9, 3, [VERT] * 2, r"$=$ " + fr(2, 3), "",))
