# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (01/12), exécutées à la fin de figures.py : mêmes outils (barre, disque,
unites, droite, accolades). Les fractions dessinées sont recalculées en fractions exactes dans TRX et recontrôlées
par verif_transition_132.py. Noms : tr<id>_q<k> (corrigés), cours_… (cours)."""
from fractions import Fraction as _F

TRX = {}


def _n(x, y, t, anc="center", col="otInk", extra=""):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt%s] at (%s,%s) {%s};" % (anc, col, extra, f(x), f(y), t)


def _groupes(nu, den, taille, U, h=.5, y=0.0):
    """nu unités de den parts ; les parts sont coloriées par groupes de « taille » (vert, bleu, vert…)."""
    s = []
    for u in range(nu):
        cols = []
        for p in range(den):
            k = u * den + p
            cols.append(VERT if (k // taille) % 2 == 0 else BLEU)
        s.append(barre(u * U, y, U, h, den, cols))
    for u in range(nu + 1):
        s.append(r"\draw[gradF] (%s,%s) -- (%s,%s);" % (f(u * U), f(y - .05), f(u * U), f(y - .22)))
        s.append(r"\node[gradTexte] at (%s,%s) {$%d$};" % (f(u * U), f(y - .27), u))
    return s


# ============================================================== COURS
def cours_egal_1():
    U = 2.2
    s = [barre(0, 1.8, U, .45, 4, [VERT] * 3), _n(U + .3, 2.02, r"$\dfrac{3}{4}$ : moins que $1$", "west", VERTF),
         barre(0, .9, U, .45, 4, [VERT] * 4), _n(U + .3, 1.12, r"$\dfrac{4}{4} = 1$", "west", VERTF),
         barre(0, 0, U, .45, 4, [VERT] * 4), barre(U + .1, 0, U, .45, 4, [VERT]),
         _n(2 * U + .3, .22, r"$\dfrac{5}{4}$ : plus que $1$", "west", VERTF)]
    TRX["cours_egal_1"] = (_F(3, 4) < 1, _F(4, 4) == 1, _F(5, 4) > 1)
    return tikz(s)


def cours_decimal():
    s = [grille(0, 0, 10, 10, .2, 75), _n(2.3, 1.3, r"$75$ cases sur $100$", "west", VERTF),
         _n(2.3, .65, r"$\dfrac{3}{4} = 0{,}75$", "west", VERTF)]
    TRX["cours_decimal"] = _F(75, 100) == _F(3, 4)
    return tikz(s)


def cours_non_decimal():
    s = [droite(3, 3, 6.0, [(1, r"$\dfrac{1}{3} = 0{,}333\ldots$", None, VERTF)], [0, 1]),
         _n(3.0, -.75, r"les $3$ se répètent sans fin : $\dfrac{1}{3}$ n'est pas décimal", "north", ORF)]
    TRX["cours_non_decimal"] = _F(1, 3).denominator
    return tikz(s)


FIGURES["cours_egal_1"] = cours_egal_1()
FIGURES["cours_decimal"] = cours_decimal()
FIGURES["cours_non_decimal"] = cours_non_decimal()


# ============================================================== 3272
def tr3272_q3():
    U = 2.4
    s = []
    lignes = (("a)", 3, 2, 1), ("b)", 10, 7, 1), ("c)", 8, 6, 1), ("d)", 4, 5, 2))
    for i, (lab, den, k, nu) in enumerate(lignes):
        y = -i * .9
        s.append(_n(-.15, y + .2, lab, "east", "otNavy"))
        for u in range(nu):
            pleins = max(0, min(den, k - u * den))
            s.append(barre(u * (U + .1), y, U, .4, den, [VERT] * pleins))
        txt = r"$\dfrac{%d}{%d}$ : plus que $1$" % (k, den) if k > den else r"$\dfrac{%d}{%d}$ : moins que $1$" % (k, den)
        s.append(_n(2 * U + .4 if nu == 2 else U + .3, y + .2, txt, "west", VERTF if k > den else "otNavy"))
    TRX["3272_q3"] = [_F(k, den) < 1 for _, den, k, _ in lignes]
    return tikz(s)


def tr3272_q5():
    r = 1.0
    s = [r"\filldraw[fill=%s,part] (0,0) -- (90:%s) arc[start angle=90,end angle=-90,radius=%s] -- cycle;" % (VERT, f(r), f(r))]
    for a0 in (-90, -150, -210):
        s.append(r"\filldraw[fill=white,part] (0,0) -- (%s:%s) arc[start angle=%s,end angle=%s,radius=%s] -- cycle;"
                 % (f(a0), f(r), f(a0), f(a0 - 60), f(r)))
    s.append(_n(1.4, .35, r"$4$ parts, mais pas égales", "west", ORF))
    s.append(_n(1.4, -.3, r"la part coloriée est une moitié : $\dfrac{1}{2}$", "west", VERTF))
    TRX["3272_q5"] = _F(180, 360)
    return tikz(s)


FIGURES["tr3272_q3"] = tr3272_q3()
FIGURES["tr3272_q5"] = tr3272_q5()


# ============================================================== 3274
def tr3274_q2():
    U = 2.0
    s = unites(3, 5, 3, U)
    s.append(accolade_dessus(0, 3 * U, .55, r"les $3$ bandes bout à bout"))
    s.append(accolade_dessous(0, 3 * U / 5, -.55, r"un cinquième des $3$ bandes\\$= \dfrac{3}{5}$ de bande", VERTF, style="accolV"))
    TRX["3274_q2"] = _F(3, 5)
    return tikz(s)


def tr3274_q5():
    U = 5.0
    s = [barre(0, .9, U, .45, 5, [VERT] * 3), _n(U + .2, 1.12, r"$\dfrac{3}{5}$", "west", VERTF),
         barre(0, 0, U, .45, 10, [VERT] * 6), _n(U + .2, .22, r"$\dfrac{6}{10} = 0{,}6$", "west", VERTF)]
    TRX["3274_q5"] = (_F(3, 5) == _F(6, 10), _F(6, 10))
    return tikz(s)


FIGURES["tr3274_q2"] = tr3274_q2()
FIGURES["tr3274_q5"] = tr3274_q5()


# ============================================================== 3273
def tr3273_q5():
    U = 2.4
    s = [droite(3, 6, U, [(5, r"$B$", None, VERTF)], [0, 1, 2])]
    s.append(accolade_dessous(0, U * 5 / 3, -.5, r"$5$ intervalles : $\dfrac{5}{3}$", VERTF, style="accolV"))
    s.append(_n(U * 5 / 6, -1.75, r"$6$ traits, mais $5$ intervalles", "north", ORF))
    TRX["3273_q5"] = _F(5, 3)
    return tikz(s)


FIGURES["tr3273_q5"] = tr3273_q5()


# ============================================================== 3275
def tr3275_q1():
    U = 1.8
    s = _groupes(3, 4, 3, U)
    s.append(accolade_dessus(0, 3 * U / 4, .5, r"$\dfrac{3}{4}$", VERTF, style="accolV"))
    s.append(_n(1.5 * U, -.75, r"$4$ morceaux de $\dfrac{3}{4}$ remplissent $3$ unités : $4 \times \dfrac{3}{4} = 3$", "north", VERTF))
    TRX["3275_q1"] = 4 * _F(3, 4)
    return tikz(s)


def tr3275_q5():
    U = 2.6
    s = _groupes(2, 5, 2, U)
    s.append(accolade_dessus(0, 2 * U / 5, .5, r"$\dfrac{2}{5}$", VERTF, style="accolV"))
    s.append(_n(U, -.75, r"$5 \times \dfrac{2}{5} = 2$ ; avec $\dfrac{5}{2}$, on trouverait $12{,}5$", "north", VERTF))
    TRX["3275_q5"] = (5 * _F(2, 5), 5 * _F(5, 2))
    return tikz(s)


FIGURES["tr3275_q1"] = tr3275_q1()
FIGURES["tr3275_q5"] = tr3275_q5()


# ============================================================== 3285
def tr3285_q2():
    U = 1.8
    s = unites(3, 4, 9, U)
    s.append(accolade_dessus(0, 2 * U, .55, r"$2$ unités $= \dfrac{8}{4}$", VERTF, style="accolV"))
    s.append(accolade_dessus(2 * U, 2.25 * U, .55, r"$\dfrac{1}{4}$", VERTF, style="accolV"))
    s.append(_n(1.5 * U, -.75, r"$\dfrac{9}{4} = 2 + \dfrac{1}{4}$", "north", VERTF))
    TRX["3285_q2"] = _F(9, 4) - 2
    return tikz(s)


FIGURES["tr3285_q2"] = tr3285_q2()


# ============================================================== 3279
def tr3279_q5():
    U = 4.8
    s = [barre(0, .9, U, .45, 12, [VERT] * 9), _n(U + .2, 1.12, r"$\dfrac{9}{12}$", "west", VERTF),
         barre(0, 0, U, .45, 4, [VERT] * 3), _n(U + .2, .22, r"$\dfrac{3}{4}$", "west", VERTF),
         _n(U / 2, -.15, r"même longueur : $\dfrac{9}{12} = \dfrac{3}{4}$ (on divise par $3$)", "north", VERTF)]
    TRX["3279_q5"] = _F(9, 12) == _F(3, 4)
    return tikz(s)


FIGURES["tr3279_q5"] = tr3279_q5()


# ============================================================== 3278
def tr3278_q3():
    s = []
    for i, (titre, ex, col) in enumerate(((r"entiers", r"$\dfrac{18}{6} = 3$ ; $\dfrac{28}{7} = 4$", VERTF),
                                          (r"décimaux", r"$\dfrac{5}{8} = 0{,}625$ ; $\dfrac{13}{20} = 0{,}65$", "otNavy"),
                                          (r"non décimal", r"$\dfrac{7}{3} = 2{,}333\ldots$", ORF))):
        y = -i * .9
        s.append(r"\filldraw[fill=otSky,draw=otNavy,line width=.7pt,rounded corners=2pt] (0,%s) rectangle (2.2,%s);" % (f(y - .32), f(y + .32)))
        s.append(_n(1.1, y, titre, "center", col))
        s.append(_n(2.4, y, ex, "west", col))
    TRX["3278_q3"] = (_F(18, 6), _F(28, 7), _F(5, 8), _F(13, 20), _F(7, 3))
    return tikz(s)


def tr3278_q5():
    s = [r"\filldraw[fill=otSky!60,draw=otNavy,line width=.8pt,rounded corners=3pt] (0,0) rectangle (3.4,.8);",
         _n(3.25, .4, r"$0{,}8333333333$", "east", "otInk"),
         _n(1.7, -.12, r"la calculatrice coupe l'écriture", "north", "otMuted"),
         _n(3.7, .55, r"$6 \times 0{,}8333333333 = 4{,}9999999998$", "west", ORF),
         _n(3.7, .0, r"ce n'est pas $5$ : valeur approchée", "west", ORF)]
    TRX["3278_q5"] = 6 * _F("0.8333333333")
    return tikz(s)


FIGURES["tr3278_q3"] = tr3278_q3()
FIGURES["tr3278_q5"] = tr3278_q5()


# ============================================================== 3280
def tr3280_q1():
    k = .2
    cols = []
    s = []
    for i in range(7):
        c = VERT if i % 2 == 0 else BLEU
        s.append(r"\filldraw[fill=%s,part] (%s,0) rectangle (%s,.5);" % (c, f(4 * i * k), f(4 * (i + 1) * k)))
    s.append(r"\filldraw[fill=%s,part] (%s,0) rectangle (%s,.5);" % (ORL, f(28 * k), f(30 * k)))
    s.append(accolade_dessus(0, 30 * k, .5, r"$3$ cm $= 30$ mm"))
    s.append(accolade_dessous(28 * k, 30 * k, 0, r"$2$ mm", ORF))
    s.append(_n(0, -.75, r"$30 = 7 \times 4 + 2$ : $7$ parts de $4$ mm, il reste $2$ mm", "north west", VERTF))
    TRX["3280_q1"] = divmod(30, 7)
    return tikz(s)


def tr3280_q4():
    U = 6.3
    pts = [(1, r"$M_1$", None, VERTF), (4, r"$M_4$", None, VERTF)]
    s = [droite(7, 7, U, pts, [0, 1])]
    s.append(_n(0, .35, r"$A$", "south", "otNavy"))
    s.append(_n(U, .35, r"$B$", "south", "otNavy"))
    s.append(_n(U / 2, -.75, r"$AM_4 = \dfrac{4}{7}$ de $3$ cm $= \dfrac{12}{7}$ cm $= 1 + \dfrac{5}{7}$ cm", "north", VERTF))
    TRX["3280_q4"] = (_F(1, 7), _F(4, 7), _F(4, 7) * 3)
    return tikz(s)


FIGURES["tr3280_q1"] = tr3280_q1()
FIGURES["tr3280_q4"] = tr3280_q4()


# ============================================================== 3286
def _part_de(total_txt, n, k, part_txt, w=1.4, reste_txt=None):
    s = [barre(0, 0, n * w, .55, n, [VERT] * k + [ORL] * (n - k))]
    s.append(accolade_dessus(0, n * w, .55, total_txt))
    s.append(accolade_dessous(0, k * w, 0, part_txt, VERTF, style="accolV"))
    if reste_txt:
        s.append(accolade_dessous(k * w, n * w, 0, reste_txt, ORF))
    return tikz(s)


FIGURES["tr3286_q2"] = _part_de(r"ruban de $10$ m : $4$ parts de $10 \div 4 = 2{,}5$ m", 4, 3,
                                r"guirlande : $3 \times 2{,}5 = 7{,}5$ m", w=1.6)
FIGURES["tr3286_q4"] = _part_de(r"budget $45$ € : $5$ parts de $45 \div 5 = 9$ €", 5, 2,
                                r"ballons : $2 \times 9 = 18$ €", w=1.3, reste_txt=r"reste : $45 - 18 = 27$ €")
TRX["3286_q2"] = 10 * _F(3, 4)
TRX["3286_q4"] = (45 * _F(2, 5), 45 - 45 * _F(2, 5))


# ============================================================== 3291
def tr3291_q4():
    U = 1.25
    s = _groupes(5, 4, 5, U)
    s.append(accolade_dessus(0, 5 * U / 4, .5, r"une gourde : $5$ quarts", VERTF, style="accolV"))
    s.append(_n(2.5 * U, -.75, r"$5$ L en $4$ gourdes : $\dfrac{5}{4}$ L $= 1{,}25$ L chacune", "north", VERTF))
    TRX["3291_q4"] = _F(5, 4)
    return tikz(s)


def tr3291_q5():
    U = 1.25
    s = _groupes(5, 3, 5, U)
    s.append(accolade_dessus(0, 5 * U / 3, .5, r"une équipe : $5$ tiers", VERTF, style="accolV"))
    s.append(_n(2.5 * U, -.75, r"$\dfrac{5}{3}$ km $= 1 + \dfrac{2}{3}$ km, environ $1{,}667$ km", "north", VERTF))
    TRX["3291_q5"] = (_F(5, 3) - 1, round(5 / 3, 3))
    return tikz(s)


FIGURES["tr3291_q4"] = tr3291_q4()
FIGURES["tr3291_q5"] = tr3291_q5()
