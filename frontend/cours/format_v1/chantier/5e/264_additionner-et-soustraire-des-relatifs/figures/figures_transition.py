# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (30/11), exécutées à la fin de figures.py (mêmes outils : droite(),
point(), arc(), thermometre(), fleche_v()). Valeurs recalculées ici ; TRX est relu par verif_transition_264.py.
Noms : tr<id>_q<k> (corrigés), en<id> (énoncés), cours_… (cours)."""
from fractions import Fraction as Fr

TRX = {}
PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
FT = r"\otMedium\fontsize{9}{11}\selectfont"


def pic(L):
    return "\n".join([r"\begin{tikzpicture}"] + [x for x in L if x] + [r"\end{tikzpicture}"])


def T(x, y, s, anc="center", c="otInk", font=""):
    fo = ",font=%s" % font if font else ""
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center%s] at (%s,%s) {%s};" % (anc, c, fo, f(x), f(y), s)


def ligne(a, b, U, y=0.0, labels=None, pas=1):
    """Droite graduée de a à b ; étiquettes seulement pour les valeurs de « labels » (toutes si None)."""
    X = lambda v: U * (v - a)
    L = [r"\draw[axe] (%s,%s) -- (%s,%s);" % (f(X(a) - .3), f(y), f(X(b) + .45), f(y))]
    for k in range(a, b + 1, pas):
        L.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(X(k)), f(y - .08), f(X(k)), f(y + .08)))
        if labels is None or k in labels:
            L.append(r"\node[gradTexte] at (%s,%s) {$%s$};" % (f(X(k)), f(y - .16), nb(k)))
    return L, X


def acc_h(x1, x2, y, txt, c=VERT, dessous=True):
    m = ",mirror" if dessous else ""
    return [r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt%s}] (%s,%s) -- (%s,%s);" % (c, m, f(x1), f(y), f(x2), f(y)),
            T((x1 + x2) / 2, y - .2 if dessous else y + .2, txt, "north" if dessous else "south", c)]


def acc_v(x, y1, y2, txt, c=VERT):
    """Accolade verticale à gauche d'un axe (de y1 en bas à y2 en haut), texte à gauche."""
    return [r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] (%s,%s) -- (%s,%s);" % (c, f(x), f(y2), f(x), f(y1)),
            T(x - .22, (y1 + y2) / 2, txt, "east", c)]


def calc(nom, tokens, y, groupes, c=VERT):
    """Une ligne de calcul en morceaux, avec des accolades sous certains morceaux (i, j, valeur)."""
    L = [r"\node[anchor=base west,inner sep=1pt] (%s0) at (0,%s) {$%s$};" % (nom, f(y), tokens[0])]
    for i, t in enumerate(tokens[1:], 1):
        L.append(r"\node[anchor=base west,inner sep=1pt] (%s%d) at (%s%d.base east) {$%s$};" % (nom, i, nom, i - 1, t))
    for i, j, txt in groupes:
        L.append(r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] ([yshift=-2pt]%s%d.south west) -- ([yshift=-2pt]%s%d.south east) node[midway,below=4pt,text=%s,inner sep=1pt] {$%s$};"
                 % (c, nom, i, nom, j, c, txt))
    return L


def barre(x0, y, w, h, txt, rem, c):
    return [r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (rem, f(x0), f(y), f(x0 + w), f(y + h)),
            r"\draw[%s,line width=.7pt] (%s,%s) rectangle (%s,%s);" % (c, f(x0), f(y), f(x0 + w), f(y + h)),
            T(x0 + w / 2, y + h / 2, txt, c=c) if txt else ""]


def lignes_fleches(rows, xg=3.6, xd=4.5):
    """Lignes « avant → après » (texte gauche aligné à droite, flèche, texte droit)."""
    L = []
    for i, (a, b, c) in enumerate(rows):
        y = -i * .62
        L += [T(xg, y, a, "east", "otNavy"), r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (%s,%s) -- (%s,%s);" % (f(xg + .12), f(y), f(xd - .12), f(y)),
              T(xd, y, b, "west", c)]
    return L


# ============================================================== 2772
def oppose_somme():
    L, X = ligne(-8, 2, .6)
    L += [arc(X(-7), X(0), 0, .55, "deplV", "$+7$", VERT), point(X(-7), 0, BLEU), point(X(0), 0, VERT, 2.8),
          T(X(-3), -.75, "$(-7) + (+7) = 0$ : deux nombres opposés", "north", VERT)]
    TRX["2772_q2"] = -7 + 7
    return pic(L)


FIGURES["tr2772_q2"] = oppose_somme()


def regles():
    u = .22
    L = [T(-.15, .3, "a)", "east", "otNavy"), T(-.15, -1.45, "b)", "east", "otNavy")]
    L += barre(0, 0, 12 * u, .6, "$12$", "otOrange!20", ORANGE) + barre(12 * u, 0, 9 * u, .6, "$9$", "otOrange!20", ORANGE)
    L += acc_h(0, 21 * u, -.1, "même signe : $12 + 9 = 21$, donc $-21$", ORANGE)
    L += barre(0, -1.3, 15 * u, .45, "$15$", "otGreen!25", VERT) + barre(0, -1.9, 23 * u, .45, "$23$", "otOrange!20", ORANGE)
    L += acc_h(15 * u, 23 * u, -2.0, "", ORANGE)
    L.append(T(23 * u / 2 + .6, -2.25, "signes contraires : $23 - 15 = 8$, donc $-8$", "north", ORANGE))
    TRX["2772_q3"] = (-12 + -9, 15 + -23, Fr(-35, 10) + Fr(82, 10))
    return pic(L)


FIGURES["tr2772_q3"] = regles()


def tom():
    L, X = ligne(-11, 1, .52, labels=[-10, -8, -6, -4, -2, 0])   # toutes les étiquettes se toucheraient
    L += [arc(X(0), X(-6), 0, .55, "deplO", "$-6$", ORANGE), arc(X(-6), X(-10), 0, .9, "deplO", "$-4$", ORANGE),
          point(X(-10), 0, ORANGE, 2.8), T(X(-5), -.75, "on recule encore : $(-6) + (-4) = -10$", "north", ORANGE)]
    TRX["2772_q4"] = -6 + -4
    return pic(L)


FIGURES["tr2772_q4"] = tom()

# ============================================================== 2773
FIGURES["tr2773_q2"] = pic(lignes_fleches([("$-3 - (-8)$", "$-3 + 8 = 5$", VERT), ("$2{,}5 - (+6)$", "$2{,}5 + (-6) = -3{,}5$", VERT),
                                            ("$-1{,}2 - (-1{,}2)$", "$-1{,}2 + 1{,}2 = 0$", VERT), ("$0 - (+5)$", "$0 + (-5) = -5$", VERT)], xg=2.4, xd=3.3)
                           + [T(2.9, -2.4, "on soustrait : on ajoute l'opposé", "north", "otNavy")])
TRX["2773_q2"] = (-3 + 8, Fr(25, 10) - 6, Fr(-12, 10) + Fr(12, 10), 0 - 5)


def opposes_4_9():
    L, X = ligne(-6, 6, .55)
    L += [point(X(-5), 0, ORANGE, 2.8), point(X(5), 0, VERT, 2.8)]
    L += acc_h(X(-5) + .03, X(0) - .03, .3, "$4 - 9 = -5$", ORANGE, dessous=False) + acc_h(X(0) + .03, X(5) - .03, .3, "$9 - 4 = 5$", VERT, dessous=False)
    L.append(T(X(0), -.7, "deux résultats opposés", "north", "otNavy"))
    TRX["2773_q4"] = (4 - 9, 9 - 4)
    return pic(L)


FIGURES["tr2773_q4"] = opposes_4_9()

# ============================================================== 2768
def nuit():
    ex = lambda Y: fleche_v(1.25, Y(-2), Y(-6), "deplO") + "\n" + T(1.45, (Y(-2) + Y(-6)) / 2, "$-4$", "west", ORANGE)
    TRX["2768_q5"] = -6 - (-2)
    return pic([thermometre(-7, 4, .3, [(-2, "18 h : $-2$ °C", BLEU), (-6, "nuit : $-6$ °C", ORANGE)], pas_label=1, extra=ex)])


FIGURES["tr2768_q5"] = nuit()


def ecart_journee():
    def ex(Y):
        return "\n".join([r"\draw[%s,line width=.7pt,decorate,decoration={brace,amplitude=5pt}] (1.2,%s) -- (1.2,%s);" % (VERT, f(Y(3)), f(Y(-6))),
                          T(1.45, (Y(3) + Y(-6)) / 2, "écart : $3 - (-6) = 9$ °C", "west", VERT)])
    TRX["2768_q6"] = 3 - (-6)
    return pic([thermometre(-7, 4, .3, [(3, "midi : $3$ °C", BLEU), (-6, "nuit : $-6$ °C", ORANGE)], pas_label=1, extra=ex)])


FIGURES["tr2768_q6"] = ecart_journee()

# ============================================================== 2779
def regrouper_d():
    u = .32
    L = [T(-.15, .25, "positifs", "east", VERT), T(-.15, -.55, "négatifs", "east", ORANGE)]
    x = 0
    for v in (4, 12, 1):
        L += barre(x, 0, v * u, .5, "$%d$" % v, "otGreen!25", VERT)
        x += v * u
    x = 0
    for v in (7, 9, 3):
        L += barre(x, -.8, v * u, .5, "$%d$" % v, "otOrange!20", ORANGE)
        x += v * u
    L += [T(17 * u + .12, .25, "$17$", "west", VERT), T(19 * u + .12, -.55, "$19$", "west", ORANGE),
          T(3.0, -1.05, "$D = 17 + (-19) = -2$", "north", "otInk")]
    TRX["2779_D"] = -7 + 4 - 9 + 12 - 3 + 1
    return pic(L)


FIGURES["tr2779_q2"] = regrouper_d()


def opposes_e():
    termes = ["13{,}6", "-8", "+5", "-13{,}6", "+8", "-11"]
    L, pas = [], 1.1
    for i, t in enumerate(termes):
        c = "otMuted" if i in (0, 1, 3, 4) else "otNavy"
        L += [r"\draw[%s,line width=.7pt,rounded corners=2pt,fill=%s] (%s,-.25) rectangle (%s,.25);" % (c, "otMuted!8" if c == "otMuted" else "otSky", f(i * pas - .45), f(i * pas + .45)),
              T(i * pas, 0, "$%s$" % t, c=c)]
    L += [r"\draw[%s,line width=.8pt] (0,.3) .. controls (0,1.0) and (%s,1.0) .. (%s,.3);" % (VERT, f(3 * pas), f(3 * pas)),
          T(1.5 * pas, .9, "somme $0$", "south", VERT),
          r"\draw[%s,line width=.8pt] (%s,-.3) .. controls (%s,-1.0) and (%s,-1.0) .. (%s,-.3);" % (VERT, f(pas), f(pas), f(4 * pas), f(4 * pas)),
          T(2.5 * pas, -.9, "somme $0$", "north", VERT),
          T(2.75, -1.4, "il reste $5 - 11 = -6$", "north", "otNavy")]
    TRX["2779_E"] = Fr(136, 10) - 8 + 5 - Fr(136, 10) + 8 - 11
    return pic(L)


FIGURES["tr2779_q3"] = opposes_e()

# ============================================================== 2780
VSUITE = r"{} \textcolor{otGreenDark}{= %s}"   # suite du calcul, en vert, collée à la ligne
OSUITE = r"{} \textcolor{otOrange!85!black}{= %s}"
FIGURES["tr2780_q1"] = pic(calc("f", [r"F = 8 - {}", r"(3 - 5)", VSUITE % r"8 - (-2) = 8 + 2 = 10"], 0, [(1, 1, "-2")]))
FIGURES["tr2780_q2"] = pic(calc("g", [r"G = {}", r"(-4 + 9)", r"{} - {}", r"(2 - 10)", VSUITE % r"5 + 8 = 13"], 0,
                                [(1, 1, "5"), (3, 3, "-8")]))
FIGURES["tr2780_q4"] = pic([T(0, .1, "$K = 15 - 7 - 3 = 8 - 3 = 5$", "west", "otNavy")]
                           + calc("l", [r"L = 15 - {}", r"(7 - 3)", OSUITE % r"15 - 4 = 11"], -1.0, [(1, 1, "4")], ORANGE))
TRX["2780"] = (8 - (3 - 5), (-4 + 9) - (2 - 10), Fr(-65, 10) + (Fr(15, 10) - 4) - (-3), 15 - 7 - 3, 15 - (7 - 3))

# ============================================================== 2769
FIGURES["tr2769_q4"] = pic(lignes_fleches([("$(-5) + \\ldots = 2$", "$\\ldots = 2 - (-5) = 7$", VERT),
                                            ("$\\ldots + (-8) = -3$", "$\\ldots = -3 - (-8) = 5$", VERT),
                                            ("$\\ldots - 6 = -10$", "$\\ldots = -10 + 6 = -4$", VERT)], xg=2.6, xd=3.5))
TRX["2769_q4"] = (2 - (-5), -3 - (-8), -10 + 6)

# ============================================================== 2787
def parcours():
    u = .15
    L = []
    x = 0
    for v, rem, c in ((-12, "otOrange!20", ORANGE), (7, "otGreen!25", VERT), (-18, "otOrange!20", ORANGE)):
        L += barre(x, 0, abs(v) * u, .55, "$%s$" % sg(v), rem, c)
        x += abs(v) * u
    L.append(T(x / 2, .6, "les trois déplacements : descente, montée, descente", "south", "otNavy", PETIT))
    L += acc_h(0, x, -.1, "distance parcourue : $12 + 7 + 18 = 37$ m", "otNavy")
    L += barre(0, -1.55, 23 * u, .45, "$23$", "otOrange!20", ORANGE)
    L.append(T(23 * u + .15, -1.33, "variation : $-23$ m", "west", ORANGE, PETIT))
    TRX["2787_q4"] = (12 + 7 + 18, -12 + 7 - 18)
    return pic(L)


FIGURES["tr2787_q4"] = parcours()


def goeland():
    U = .065
    Y = lambda a: (a + 40) * U
    L = [r"\fill[otSky] (.12,%s) rectangle (1.6,%s);" % (f(Y(-40)), f(Y(0))),
         r"\draw[otNavy!55,line width=.9pt] (.12,%s) -- (1.6,%s);" % (f(Y(0)), f(Y(0))),
         r"\draw[axeV] (0,%s) -- (0,%s);" % (f(Y(-40) - .1), f(Y(10) + .35))]
    for a in range(-40, 11, 10):
        L += [r"\draw[grad] (-.08,%s) -- (.08,%s);" % (f(Y(a)), f(Y(a))), r"\node[gradTexteG] at (-.14,%s) {$%s$};" % (f(Y(a)), nb(a))]
    L += [point(.9, Y(8), BLEU, 2.8), T(1.05, Y(8), "goéland : $8$ m", "west", BLEU),
          point(.9, Y(-38), ORANGE, 2.8), T(1.05, Y(-38), "sous-marin : $-38$ m", "west", ORANGE)]
    L += acc_v(-.75, Y(-38), Y(8), "$46$ m", VERT)
    L.append(T(1.05, Y(-15), "$8 - (-38) = 46$", "west", VERT))
    TRX["2787_q5"] = 8 - (-38)
    return pic(L)


FIGURES["tr2787_q5"] = goeland()

# ============================================================== 2786
SOLDES = [("1/3", Fr(-1250, 100)), ("3/3", Fr(625, 100)), ("5/3", Fr(-315, 100)), ("9/3", Fr(-1775, 100)), ("12/3", Fr(-1150, 100))]


def soldes():
    k, pas = .1, 1.25
    TRX["2786_soldes"] = [v for _, v in SOLDES]
    L = [r"\draw[otMuted,line width=.8pt] (-.3,0) -- (%s,0);" % f(len(SOLDES) * pas - .3), T(-.35, 0, "$0$", "east", "otMuted")]
    for i, (d_, v) in enumerate(SOLDES):
        x = i * pas
        c, rem = (VERT, "otGreen!25") if v > 0 else (ORANGE, "otOrange!20")
        L += barre(x, 0 if v > 0 else float(v) * k, .7, abs(float(v)) * k, "", rem, c)
        L.append(T(x + .35, float(v) * k + (.08 if v > 0 else -.08), "$%s$" % nb(v), "south" if v > 0 else "north", c, PETIT))
        L.append(T(x + .35, 1.05, d_, "south", "otNavy", PETIT))
    L.append(T(2.7, -2.4, "le plus bas : le 9 mars, $-17{,}75$ €", "north", ORANGE))
    return pic(L)


FIGURES["tr2786_q2"] = soldes()


def objectif20():
    U = .085
    Y = lambda a: (a + 14) * U
    L = [r"\draw[axeV] (0,%s) -- (0,%s);" % (f(Y(-14)), f(Y(22) + .3))]
    for a in (-10, 0, 10, 20):
        L += [r"\draw[grad] (-.08,%s) -- (.08,%s);" % (f(Y(a)), f(Y(a))), r"\node[gradTexteG] at (-.14,%s) {$%s$};" % (f(Y(a)), nb(a))]
    L += [point(0, Y(-11.5), ORANGE, 2.8), T(.2, Y(-11.5), "solde le 12 mars : $-11{,}50$ €", "west", ORANGE),
          point(0, Y(20), VERT, 2.8), T(.2, Y(20), "objectif : $20$ €", "west", VERT)]
    L += acc_v(-.8, Y(-11.5), Y(0), "$11{,}50$", ORANGE) + acc_v(-.8, Y(0), Y(20), "$20$", VERT)
    L.append(T(.2, Y(5), "versement : $20 - (-11{,}50) = 31{,}50$ €", "west", VERT))
    TRX["2786_q6"] = (0 - Fr(-1150, 100), 20 - Fr(-1150, 100))
    return pic(L)


FIGURES["tr2786_q6"] = objectif20()


def en_compte():
    U = .09
    Y = lambda a: (a + 15) * U
    L = [r"\draw[axeV] (0,%s) -- (0,%s);" % (f(Y(-15)), f(Y(5) + .3)),
         r"\draw[otNavy!55,line width=.9pt] (-.2,%s) -- (3.6,%s);" % (f(Y(0)), f(Y(0))),
         T(3.65, Y(0), "compte vide : $0$ €", "west", "otNavy", PETIT),
         point(0, Y(-12.5), ORANGE, 2.8), T(.2, Y(-12.5), "1er mars : $-12{,}50$ €", "west", ORANGE),
         T(.2, Y(-6), "solde négatif : le club doit de l'argent", "west", "otMuted", PETIT)]
    return pic(L)


FIGURES["en2786"] = en_compte()

# ============================================================== 2770
JOURS = [("lun.", -8, 3), ("mar.", Fr(-115, 10), -1), ("mer.", -5, Fr(45, 10)), ("jeu.", Fr(-25, 10), 6), ("ven.", -6, 2)]


def amplitudes():
    k, pas = .16, 1.25
    TRX["2770_ampl"] = [mx - mn for _, mn, mx in JOURS]
    L = [r"\draw[otMuted,line width=.6pt,dash pattern=on 2pt off 1.5pt] (-.3,0) -- (%s,0);" % f(len(JOURS) * pas - .3),
         T(-.35, 0, "$0$ °C", "east", "otMuted", PETIT)]
    for i, (j, mn, mx) in enumerate(JOURS):
        x = i * pas
        big = (mx - mn) == max(TRX["2770_ampl"])
        c, rem = (VERT, "otGreen!25") if big else (BLEU, "otNavy!14")
        L += barre(x, float(mn) * k, .6, float(mx - mn) * k, "", rem, c)
        # amplitude sous la barre (au-dessus, celle de mardi tomberait sur la ligne du zéro) ; jour en haut
        L += [T(x + .3, float(mn) * k - .06, "$%s$" % nb(mx - mn), "north", c, PETIT), T(x + .3, 6 * k + .3, j, "south", "otNavy", PETIT)]
    L.append(T(2.8, -2.45, "chaque barre va de la minimale à la maximale ;\\\\dessous, l'amplitude", "north", "otInk", PETIT))
    return pic(L)


FIGURES["tr2770_q2"] = amplitudes()


def samedi():
    U = .32
    Y = lambda a: (a + 12) * U
    L = [r"\draw[axeV] (0,%s) -- (0,%s);" % (f(Y(-12)), f(Y(0) + .35))]
    for a in range(-12, 1, 2):
        L += [r"\draw[grad] (-.08,%s) -- (.08,%s);" % (f(Y(a)), f(Y(a))), r"\node[gradTexteG] at (-.14,%s) {$%s$};" % (f(Y(a)), nb(a))]
    L += [point(0, Y(-6), BLEU, 2.8), T(.2, Y(-6), "ven. min : $-6$", "west", BLEU),
          point(0, Y(-10.5), ORANGE, 2.8), T(.2, Y(-10.5), "sam. min : $-6 - 4{,}5 = -10{,}5$", "west", ORANGE),
          point(0, Y(-1.5), VERT, 2.8), T(.2, Y(-1.5), "sam. max : $-10{,}5 + 9 = -1{,}5$", "west", VERT)]
    TRX["2770_sam"] = (-6 - Fr(45, 10), -6 - Fr(45, 10) + 9)
    return pic(L)


FIGURES["tr2770_q6"] = samedi()

# ============================================================== 2771
def carte_cachee():
    L, X = ligne(-7, 2, .62)
    L += [point(X(-6), 0, BLEU), arc(X(-6), X(-2), 0, .55, "deplV", "$+4$", VERT), point(X(-2), 0, VERT, 2.8),
          T(X(-2.5), -.75, "de $-6$ à $-2$ : $-2 - (-6) = +4$", "north", VERT)]
    TRX["2771_q3"] = -2 - (-6)
    return pic(L)


FIGURES["tr2771_q3"] = carte_cachee()


def distance_pions():
    L, X = ligne(-3, 2, 1.0)
    L += [point(X(1), 0, VERT, 2.8), T(X(1), .2, "Anaïs", "south", VERT), point(X(-2), 0, ORANGE, 2.8), T(X(-2), .2, "Bastien", "south", ORANGE)]
    L += acc_h(X(-2) + .03, X(1) - .03, -.62, "$1 - (-2) = 3$ cases", "otNavy")
    TRX["2771"] = (4 + -7 + -2 + 6, -3 + 5 + -8, 1 - (-2))
    return pic(L)


FIGURES["tr2771_q4"] = distance_pions()

# ============================================================== cours
def meme_signe():
    u = .35
    L = [T(-.15, .3, "$(-6) + (-3)$", "east", "otNavy")]
    L += barre(0, 0, 6 * u, .6, "$6$", "otOrange!20", ORANGE) + barre(6 * u, 0, 3 * u, .6, "$3$", "otOrange!20", ORANGE)
    L += acc_h(0, 9 * u, -.1, "$6 + 3 = 9$, signe $-$ : $-9$", ORANGE)
    return pic(L)


FIGURES["cours_meme_signe"] = meme_signe()


def signes_contraires():
    u = .35
    L = [T(-.15, .25, "$-9$", "east", ORANGE), T(-.15, -.45, "$+4$", "east", VERT)]
    L += barre(0, 0, 9 * u, .5, "", "otOrange!20", ORANGE) + barre(0, -.7, 4 * u, .5, "", "otGreen!25", VERT)
    L += acc_h(4 * u, 9 * u, -.8, "$9 - 4 = 5$, signe de $-9$ : $-5$", ORANGE)
    return pic(L)


FIGURES["cours_signes_contraires"] = signes_contraires()
FIGURES["cours_simplifiee"] = pic(lignes_fleches([("$+\\,(+5)$", "$+\\,5$", VERT), ("$+\\,(-5)$", "$-\\,5$", ORANGE),
                                                   ("$-\\,(+5)$", "$-\\,5$", ORANGE), ("$-\\,(-5)$", "$+\\,5$", VERT)], xg=1.4, xd=2.3)
                                  + [T(3.4, -.93, "deux signes pareils : $+$\\\\deux signes contraires : $-$", "west", "otNavy")])


def terme_manquant():
    L, X = ligne(-1, 8, .62)
    L += [point(X(7), 0, VERT, 2.8), arc(X(7), X(3), 0, .55, "deplO", "$-4$", ORANGE), point(X(3), 0, BLEU),
          T(X(5), -.75, "$\\ldots + (-4) = 3$ : on part de $3 - (-4) = 7$", "north", "otInk")]
    return pic(L)


FIGURES["cours_terme_manquant"] = terme_manquant()
FIGURES["cours_parentheses"] = pic(calc("p", [r"10 - {}", r"(2 - 6)", VSUITE % r"10 - (-4) = 10 + 4 = 14"], 0, [(1, 1, "-4")]))
