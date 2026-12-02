# -*- coding: utf-8 -*-
"""Figures de la transition texte → images (30/11), exécutées à la fin de figures.py (mêmes outils : barre(), disque(),
droite(), bandes_cmp(), accolade_dessus/dessous(), fr()). Valeurs recalculées ici (fractions exactes) ; TRX est relu par
verif_transition_265.py. Noms : tr<id>_q<k> (corrigés), cours_… (cours)."""
from fractions import Fraction as Fr

TRX = {}
PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
VERTC = "otGreen!25"   # cases vertes qui portent un nombre : vert clair (le vert soutenu passe pour un trait)


def T(x, y, s, anc="center", c="otInk", font=""):
    fo = ",font=%s" % font if font else ""
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center%s] at (%s,%s) {%s};" % (anc, c, fo, f(x), f(y), s)


def nbd(q):
    """Fraction décimale -> écriture française."""
    s = ("%.4f" % float(q)).rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def ligne_simple(a, b, U, ticks, labels, y=0.0):
    """Droite de a à b (U cm par unité) ; graduations aux valeurs « ticks », étiquettes {valeur: texte}."""
    X = lambda v: (v - a) * U
    L = [r"\draw[axe] (%s,%s) -- (%s,%s);" % (f(-.3), f(y), f(X(b) + .45), f(y))]
    for v in ticks:
        L.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(X(v)), f(y - .08), f(X(v)), f(y + .08)))
    for v, t in labels.items():
        L.append(r"\draw[gradF] (%s,%s) -- (%s,%s);" % (f(X(v)), f(y - .13), f(X(v)), f(y + .13)))
        L.append(r"\node[gradTexte] at (%s,%s) {%s};" % (f(X(v)), f(y - .2), t))
    return L, X


def fleche(x1, x2, y, txt):
    return [r"\draw[otMuted,line width=.7pt,-{Stealth[length=2mm]}] (%s,%s) -- (%s,%s);" % (f(x1), f(y), f(x2), f(y)),
            T((x1 + x2) / 2, y + .08, txt, "south", "otMuted", PETIT)]


# ============================================================== 2789
FIGURES["tr2789_q4"] = tikz([droite(10, 20, 3.2, [(12.5, "", "", VERTF, .2), (14, "", "", VERTF, .2)], [0, 1, 2]),
                            T(3.2 * 1.25 + .02, .2, r"$\dfrac{5}{4} = 1{,}25$", "south east", VERTF),
                            T(3.2 * 1.4 - .02, .2, r"$\dfrac{7}{5} = 1{,}4$", "south west", VERTF)])
TRX["2789"] = (Fr(5, 4), Fr(7, 5), 3 * Fr(67, 100), Fr(5, 4) * 4, Fr(2, 7) * 7, Fr(4, 9) * 9)

# ============================================================== 2803
def parts_quantite():
    L = []
    for y, (a, b, tot, u, lab) in ((0, (2, 5, 35, "€", "a)")), (-2.05, (5, 6, 30, "min", "b)"))):
        w = 6.0
        L.append(barre(0, y, w, .55, b, [VERTC] * a))
        for i in range(b):
            L.append(T(w / b * (i + .5), y + .275, "$%d$" % (tot // b), c="otInk", font=PETIT))
        L.append(T(-.15, y + .275, lab, "east", "otNavy"))
        L.append(accolade_dessous(0, w / b * a, y, r"%s de $%d$ %s $= %d$ %s" % (fr(a, b), tot, u, a * tot // b, u), VERTF, style="accolV"))
    TRX["2803_q2"] = (Fr(2, 5) * 35, Fr(5, 6) * 30, Fr(3, 10) * 200)
    return tikz(L)


FIGURES["tr2803_q2"] = parts_quantite()


def heures():
    L = [disque(.8, 0, .75, [VERT] * 3 + [None]), T(.8, -1.0, r"%s h $= 3 \times 15 = 45$ min" % fr(3, 4), "north", VERTF),
         disque(3.6, 0, .75, [VERT] * 4), disque(5.3, 0, .75, [VERT] + [None] * 3),
         T(4.45, -1.0, r"%s h $= 5 \times 15 = 75$ min" % fr(5, 4), "north", VERTF)]
    for cx in (.8, 3.6, 5.3):
        L.append(T(cx, .95, "$1$ h", "south", "otMuted", PETIT))
    TRX["2803_q4"] = (Fr(3, 4) * 60, Fr(5, 4) * 60)
    return tikz(L)


FIGURES["tr2803_q4"] = heures()

# ============================================================== 2794
def simplifier():
    L = []
    for i, (a, b, k) in enumerate(((18, 24, 6), (15, 35, 5), (42, 56, 14), (60, 45, 15))):
        y = -i * 1.05
        L += [T(0, y, fr(a, b), "west"), ] + fleche(1.0, 2.3, y, r"$\div %d$" % k) + [T(2.45, y, fr(a // k, b // k), "west", VERTF)]
    TRX["2794_q3"] = [Fr(18, 24), Fr(15, 35), Fr(42, 56), Fr(60, 45)]
    return tikz(L)


FIGURES["tr2794_q3"] = simplifier()
FIGURES["tr2794_q4"] = bandes_cmp([(1, 2, fr(1, 2), BLEU), (4, 8, r"$=$ " + fr(4, 8), BLEU), (3, 8, fr(3, 8), ORANGE)],
                                  r"en huitièmes : %s et %s" % (fr(4, 8), fr(3, 8)), W=6.0)

# ============================================================== 2790
FIGURES["tr2790_q1"] = bandes_cmp([(7, 9, fr(7, 9), VERT), (5, 9, fr(5, 9), BLEU)],
                                  r"même dénominateur : $7 > 5$, donc %s $>$ %s" % (fr(7, 9), fr(5, 9)), W=6.0)
FIGURES["tr2790_q3"] = bandes_cmp([(5, 6, fr(5, 6), BLEU), (10, 12, r"$=$ " + fr(10, 12), BLEU), (11, 12, fr(11, 12), VERT)],
                                  r"en douzièmes : $10 < 11$", W=6.0)
TRX["2790"] = (Fr(5, 6) < Fr(11, 12), Fr(7, 5) > Fr(13, 10), Fr(2, 3) > Fr(5, 9), Fr(3, 8) > Fr(5, 16))

# ============================================================== 2800
def encadrer():
    L, X = ligne_simple(3, 6, 2.0, [3 + k / 10 for k in range(31)], {3: "$3$", 4: "$4$", 5: "$5$", 6: "$6$"})
    for v, t, h in ((3.1, fr(31, 10), .2), (3.4, fr(17, 5), 1.15), (5.75, fr(23, 4), .2)):
        L.append(point(X(v), 0, VERTF))
        if h > .3:
            L.append(r"\draw[%s,line width=.4pt] (%s,.1) -- (%s,%s);" % (VERTF, f(X(v)), f(X(v)), f(h - .05)))
        L.append(T(X(v), h, t, "south", VERTF))
    TRX["2800_q3"] = (Fr(17, 5), Fr(23, 4), Fr(31, 10))
    return tikz(L)


FIGURES["tr2800_q3"] = encadrer()


def intercaler():
    L, X = ligne_simple(Fr(7, 20), Fr(11, 20), 20.0, [Fr(k, 20) for k in range(7, 12)], {})
    for k, t, c, h in ((8, r"%s $=$ %s" % (fr(2, 5), fr(8, 20)), "otNavy", .2), (9, fr(9, 20), VERTF, .2),
                       (10, r"%s $=$ %s" % (fr(1, 2), fr(10, 20)), "otNavy", .2)):
        L += [point(X(Fr(k, 20)), 0, c), T(X(Fr(k, 20)), -.18 if c == "otNavy" else h, t, "north" if c == "otNavy" else "south", c)]
    TRX["2800_q4"] = (Fr(2, 5) < Fr(9, 20) < Fr(1, 2), Fr(3, 4) < Fr(7, 8) < 1)
    return tikz(L)


FIGURES["tr2800_q4"] = intercaler()

# ============================================================== 2801
def decomposer():
    L = []
    for y, (n, lab) in ((0, (9, fr(9, 4))), (-1.0, (11, fr(11, 4)))):
        for u in range(3):
            pris = min(4, max(0, n - 4 * u))
            L.append(barre(u * 1.7, y, 1.6, .5, 4, [VERT] * pris))
        L.append(T(-.15, y + .25, lab, "east"))
        L.append(T(5.2, y + .25, r"$= 2 +$ %s" % fr(n - 8, 4), "west", VERTF))
    TRX["2801"] = (Fr(9, 4) - 2, Fr(11, 4) - 2)
    return tikz(L)


FIGURES["tr2801_q3"] = decomposer()

# ============================================================== 2793
FIGURES["tr2793_q3"] = bandes_cmp([(3, 4, fr(3, 4), VERT), (5, 8, fr(5, 8), BLEU)],
                                  r"%s $=$ %s $>$ %s : la table A" % (fr(3, 4), fr(6, 8), fr(5, 8)), W=6.0)


def six_pizzas():
    L = [disque(.5 + 1.05 * i, 0, .45, [VERT] * 4) for i in range(6)]
    L.append(T(3.1, -.65, r"$8 \times \dfrac{3}{4} = \dfrac{24}{4} = 6$ pizzas", "north", VERTF))
    TRX["2793"] = (Fr(3, 4), Fr(5, 8), 8 * Fr(3, 4))
    return tikz(L)


FIGURES["tr2793_q5"] = six_pizzas()

# ============================================================== 2808
def gourdes_cmp():
    k = .06
    L = [barre(0, 0, 50 * k, .5, 5, [VERT] * 4), T(-.15, .25, "Alice ($50$ cL)", "east"),
         T(50 * k + .15, .25, r"%s : $40$ cL" % fr(4, 5), "west", VERTF),
         barre(0, -.9, 100 * k, .5, 10, [BLEU] * 7), T(-.15, -.65, "Bilal ($100$ cL)", "east"),
         T(3.0, -1.0, r"%s : $70$ cL" % fr(7, 10), "north", "otNavy")]
    TRX["2808"] = (Fr(4, 5) * 50, Fr(7, 10) * 100, Fr(1, 5) * 50, Fr(3, 10) * 100, Fr(4, 5) * 100)
    return tikz(L)


FIGURES["tr2808_q2"] = gourdes_cmp()

# ============================================================== 2807
def mardi():
    w = 1.5
    L = [barre(0, 0, 5 * w, .6, 5, [ORANGE, ORANGE, BLEU])]
    for i in range(5):
        L.append(T(w * (i + .5), .3, "$30$ L", font=PETIT))
    L += [accolade_dessus(0, 2 * w, .6, "lundi : %s" % fr(2, 5), ORF),
          accolade_dessus(2 * w, 3 * w, .6, "mardi", "otNavy"),
          accolade_dessus(3 * w, 5 * w, .6, "reste : $60$ L", VERTF),
          accolade_dessous(2 * w, 3 * w, 0, r"$30$ L $=$ %s de $150$ L" % fr(1, 5), "otNavy")]
    TRX["2807"] = (Fr(2, 5) * 150, Fr(1, 3) * 90, Fr(90, 150), Fr(30, 150), 150 - 60 - 30)
    return tikz(L)


FIGURES["tr2807_q4"] = mardi()

# ============================================================== 2809
def part_5e():
    w = 1.3
    L = [barre(0, 0, 5 * w, .55, 5, [VERTC] * 2)]
    for i in range(5):
        L.append(T(w * (i + .5), .275, "$60$", font=PETIT))
    L += [accolade_dessus(0, 5 * w, .55, "les $300$ participants"),
          accolade_dessous(0, 2 * w, 0, r"$120$ élèves de 5e : %s" % fr(2, 5), VERTF, style="accolV")]
    TRX["2809_q2"] = (Fr(5, 8) * 480, Fr(120, 300))
    return tikz(L)


FIGURES["tr2809_q2"] = part_5e()
FIGURES["tr2809_q5"] = bandes_cmp([(7, 8, fr(7, 8), VERT), (3, 4, fr(3, 4), BLEU)],
                                  r"%s $>$ %s $=$ %s : Inès est en tête" % (fr(7, 8), fr(6, 8), fr(3, 4)), W=6.0)


def tom_98():
    w = .75
    L = [barre(0, 0, 8 * w, .5, 8, [BLEU] * 8), barre(8 * w, 0, w, .5, 1, [ORANGE]),
         r"\draw[%s,line width=1.4pt] (%s,-.25) -- (%s,.85);" % (VERTF, f(8 * w), f(8 * w)),
         T(8 * w, .9, "arrivée", "south", VERTF, PETIT),
         T(4.5 * w, -.2, r"%s : une part de plus que le parcours entier" % fr(9, 8), "north", ORF)]
    TRX["2809_q7"] = Fr(9, 8) > 1
    return tikz(L)


FIGURES["tr2809_q7"] = tom_98()


def eau():
    w = .8
    L = [barre(0, 0, 8 * w, .55, 8, [VERTC] * 5), T(-.15, .275, "$1$ L", "east")]
    for i in range(8):
        L.append(T(w * (i + .5), .275, "$12{,}5$", font=PETIT))
    L.append(accolade_dessous(0, 5 * w, 0, r"%s L $= 5 \times 12{,}5 = 62{,}5$ cL" % fr(5, 8), VERTF, style="accolV"))
    TRX["2809_q8"] = (Fr(5, 8), Fr(5, 8) * 100)
    return tikz(L)


FIGURES["tr2809_q8"] = eau()
TRX["2809"] = (Fr(5, 4) * 1000, Fr(3, 4) * 2, Fr(7, 8) > Fr(3, 4))

# ============================================================== cours
def valeur_approchee():
    L, X = ligne_simple(Fr(82, 100), Fr(85, 100), 200.0, [Fr(k, 1000) for k in range(820, 851, 5)],
                        {Fr(82, 100): "$0{,}82$", Fr(83, 100): "$0{,}83$", Fr(84, 100): "$0{,}84$", Fr(85, 100): "$0{,}85$"})
    L += [point(X(Fr(5, 6)), 0, VERTF), T(X(Fr(5, 6)), .2, r"%s $= 0{,}8333\ldots$" % fr(5, 6), "south", VERTF)]
    return tikz(L)


FIGURES["cours_valeur_approchee"] = valeur_approchee()


def simplifier_cours():
    L = [T(0, 0, fr(24, 36), "west")]
    x = 1.0
    for k, (a, b) in ((2, (12, 18)), (2, (6, 9)), (3, (2, 3))):
        L += fleche(x, x + 1.1, 0, r"$\div %d$" % k) + [T(x + 1.2, 0, fr(a, b), "west", VERTF if (a, b) == (2, 3) else "otInk")]
        x += 2.1
    return tikz(L)


FIGURES["cours_simplifier"] = simplifier_cours()


def ranger_cours():
    L = [droite(20, 11, 12.0, [(6, fr(3, 10), "", "otNavy", .2), (7, fr(7, 20), "", "otNavy", 1.15),
                               (8, fr(2, 5), "", "otNavy", .2), (10, fr(1, 2), "", "otNavy", .2)], [0])]
    L.append(T(12.0 * 11 / 40, -.7, r"en vingtièmes : $6 < 7 < 8 < 10$", "north", VERTF))
    return tikz(L)


FIGURES["cours_ranger"] = ranger_cours()
FIGURES["cours_minutes"] = tikz([disque(.8, 0, .75, [VERT] * 2 + [None]),
                                 T(.8, -1.0, r"%s h $= 2 \times 20 = 40$ min" % fr(2, 3), "north", VERTF),
                                 T(.8, .95, "$1$ h $= 60$ min", "south", "otMuted", PETIT)])


def reference():
    k = .06
    L = [barre(0, 0, 100 * k, .5, 2, [VERT]), T(-.15, .25, "$1$ L", "east"), T(100 * k + .15, .25, r"%s : $50$ cL" % fr(1, 2), "west", VERTF),
         barre(0, -.9, 50 * k, .5, 4, [ORANGE] * 3), T(-.15, -.65, "$50$ cL", "east"),
         T(50 * k + .15, -.65, r"%s : $37{,}5$ cL" % fr(3, 4), "west", ORF)]
    return tikz(L)


FIGURES["cours_reference"] = reference()
