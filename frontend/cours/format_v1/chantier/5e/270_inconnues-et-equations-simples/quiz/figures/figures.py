# -*- coding: utf-8 -*-
r"""Figures du quiz « Inconnues et équations simples » (5e, notion 270).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les outils du cours (figures/figures.py : balance(), etapes() balances de Roberval, bande() schémas en
barres, programme() programme de calcul à l'endroit et à l'envers) : vocabulaire d'une équation, tableaux de tests,
essais, opérations inverses, problèmes mis en équation ; épreuve : la kermesse de la 5e B.
Énoncés sans vert et sans réponse ; réponses en vert foncé ; erreurs en orange ; aucun texte posé sur un trait ;
largeur ≤ 730 px. Valeurs dessinées calculées ici (VALEURS), relues par verif_quiz.py.
"""
import importlib.util
from decimal import Decimal
from fractions import Fraction as Fr
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig270_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
VALEURS = {}
VD, NAVY, OR, INK = "otGreenDark", "otNavy", "otOrange!85!black", "otInk"
f, balance, etapes, bande, programme = _c.f, _c.balance, _c.etapes, _c.bande, _c.programme
FT = r"\otMedium\fontsize{8}{10}\selectfont"


def nb(v):
    """Nombre exact → écriture française ($6{,}3$ sans les dollars)."""
    v = Fr(v)
    if v.denominator == 1:
        return str(v.numerator)
    d = Decimal(v.numerator) / Decimal(v.denominator)
    s = format(d.normalize(), "f")
    assert Fr(s) == v, v
    return s.replace(".", "{,}")


def eur(v):
    """Prix en euros : deux décimales s'il n'est pas entier ($21{,}60$)."""
    v = Fr(v)
    if v.denominator == 1:
        return str(v.numerator)
    c = v * 100
    assert c.denominator == 1
    return "%d{,}%02d" % (c.numerator // 100, c.numerator % 100)


def pic(*L):
    out = []
    for x in L:
        if isinstance(x, list):
            out += x
        elif x:
            out.append(x)
    return "\n".join([r"\begin{tikzpicture}[line cap=round]"] + out + [r"\end{tikzpicture}"])


def ajoute(fig, *L):
    """Ajoute des lignes à une figure déjà fermée (programme())."""
    fin = r"\end{tikzpicture}"
    assert fig.endswith(fin)
    return fig[: -len(fin)] + "\n".join(L) + "\n" + fin


def T(x, y, s, anc="center", c=INK):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center] at (%s,%s) {%s};" % (anc, c, f(x), f(y), s)


def tableau(entetes, lignes, larg, h=0.62, verts=(), oranges=()):
    X = [0]
    for w in larg:
        X.append(X[-1] + w)
    n = len(lignes) + 1
    L = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(X[-1]), f(-h))]
    for (i, j) in verts:
        L.append(r"\fill[otGreen!20] (%s,%s) rectangle (%s,%s);" % (f(X[j]), f(-(i + 1) * h), f(X[j + 1]), f(-(i + 2) * h)))
    for (i, j) in oranges:
        L.append(r"\fill[otOrange!14] (%s,%s) rectangle (%s,%s);" % (f(X[j]), f(-(i + 1) * h), f(X[j + 1]), f(-(i + 2) * h)))
    for k in range(n + 1):
        L.append(r"\draw[otMuted!55,line width=.5pt] (0,%s) -- (%s,%s);" % (f(-k * h), f(X[-1]), f(-k * h)))
    for x in X:
        L.append(r"\draw[otMuted!55,line width=.5pt] (%s,0) -- (%s,%s);" % (f(x), f(x), f(-n * h)))
    for j, e in enumerate(entetes):
        L.append(r"\node[text=otNavy,font=%s] at (%s,%s) {%s};" % (FT, f((X[j] + X[j + 1]) / 2), f(-h / 2), e))
    for i, ligne in enumerate(lignes):
        for j, v in enumerate(ligne):
            c = VD if (i, j) in verts else (OR if (i, j) in oranges else INK)
            L.append(r"\node[text=%s,font=%s] at (%s,%s) {%s};" % (c, FT, f((X[j] + X[j + 1]) / 2), f(-(i + 1.5) * h), v))
    return "\n".join(L), X[-1], -n * h


def membres(a, b, c, d, y0):
    """Valeurs des deux membres de ax − b = cx + d pour x = y0."""
    return a * y0 - b, c * y0 + d


# ====================================================================== quiz 1 : équation, inconnue, solution
A1 = (4, 7, 2, 3, 5)          # 4y − 7 = 2y + 3 ; y = 5
VALEURS["a1"] = A1


def a1():
    a, b, c, d, s = A1
    g, dr = membres(a, b, c, d, s)
    boite = r"\node[draw=otNavy,fill=otSky,line width=.8pt,rounded corners=2pt,minimum height=.68cm,inner sep=5pt] at (%s,0) {%s};"
    L = [boite % ("1.25", r"$%dy - %d$" % (a, b)), T(2.6, 0, "$=$"), boite % ("3.95", r"$%dy + %d$" % (c, d)),
         r"\draw[accolv] (2.15,-.48) -- (.35,-.48);", r"\draw[accolv] (4.85,-.48) -- (3.05,-.48);",
         T(1.25, -.78, r"membre\\de gauche", "north", VD), T(3.95, -.78, r"membre\\de droite", "north", VD),
         T(0, -1.95, r"l’inconnue : la lettre $y$", "north west", VD),
         T(0, -2.55, r"pour $y = %d$ : $%d \times %d - %d = %d$" % (s, a, s, b, g), "north west", NAVY),
         T(0, -3.15, r"et $%d \times %d + %d = %d$" % (c, s, d, dr), "north west", NAVY),
         T(0, -3.75, r"égalité vraie : $%d$ est la solution" % s, "north west", VD)]
    assert g == dr
    return pic(L)


FIGURES["a1_corrige"] = a1()
A2 = (7, 9)
VALEURS["a2"] = A2


def a2():
    u, v = A2
    t, W, H = tableau(["écriture", "une lettre ?", "nature"],
                      [[r"$%d + %d = %d$" % (u, v, u + v), "non", "une égalité"], [r"$n + %d = %d$" % (v, u + v), "oui : $n$", "une équation"]],
                      [2.1, 1.9, 2.3], verts=[(0, 2)])
    return pic(t, T(0, H - .25, r"$%d + %d = %d$ ne contient aucune inconnue :" % (u, v, u + v), "north west", NAVY),
               T(0, H - .85, r"c’est une égalité, pas une équation", "north west", VD))


FIGURES["a2_corrige"] = a2()
A3 = (4, 3, 7, 9, [2, 3, 4, 6])    # 4x + 3 = 7x − 9
VALEURS["a3"] = A3


def a3():
    a, b, c, d, vals = A3
    lignes, ok = [], []
    for i, v in enumerate(vals):
        g, dr = a * v + b, c * v - d
        lignes.append(["$%d$" % v, r"$%d \times %d + %d = %d$" % (a, v, b, g), r"$%d \times %d - %d = %d$" % (c, v, d, dr), "oui" if g == dr else "non"])
        if g == dr:
            ok.append(i)
    t, W, H = tableau(["$x$", r"$%dx + %d$" % (a, b), r"$%dx - %d$" % (c, d), "égaux ?"], lignes, [.7, 2.35, 2.35, 1.2],
                      verts=[(i, 3) for i in ok], oranges=[(i, 3) for i in range(len(vals)) if i not in ok])
    assert len(ok) == 1
    return pic(t, T(0, H - .25, r"seul $%d$ rend les deux membres égaux :" % vals[ok[0]], "north west", VD),
               T(0, H - .85, r"c’est la solution", "north west", VD))


FIGURES["a3_corrige"] = a3()
A4 = 56
VALEURS["a4"] = A4


def a4():
    lignes, k = [], None
    for i, n in enumerate(range(5, 9)):
        p = n * (n + 1)
        lignes.append(["$%d$" % n, r"$%d \times %d = %d$" % (n, n + 1, p), "trop petit" if p < A4 else ("égal" if p == A4 else "trop grand")])
        if p == A4:
            k = i
    t, W, H = tableau(["$n$", r"$n \times (n + 1)$", r"comparé à $%d$" % A4], lignes, [.8, 2.6, 2.4], verts=[(k, 1), (k, 2)],
                      oranges=[(i, 2) for i in range(4) if i != k])
    return pic(t, T(0, H - .25, r"essais : le produit augmente avec $n$ ;", "north west", NAVY),
               T(0, H - .85, r"$n = %d$ convient : $%d \times %d = %d$" % (5 + k, 5 + k, 6 + k, A4), "north west", VD))


FIGURES["a4_corrige"] = a4()
A5 = [(r"$2x + 6 = 3x$", lambda x: (2 * x + 6, 3 * x)), (r"$4x - 5 = 7$", lambda x: (4 * x - 5, 7)),
      (r"$x^2 = 3x$", lambda x: (x * x, 3 * x)), (r"$5x = 53$", lambda x: (5 * x, 53)),
      (r"$\frac{x}{3} + 4 = 2x - 1$", lambda x: (Fr(x, 3) + 4, 2 * x - 1))]
VALEURS["a5"] = [(e, *g(3)) for e, g in A5]


def a5():
    lignes, ok = [], []
    for i, (e, g) in enumerate(A5):
        u, v = g(3)
        lignes.append([e, "$%s$" % nb(u), "$%s$" % nb(v), "oui" if u == v else "non"])
        if u == v:
            ok.append(i)
    t, W, H = tableau(["équation", "gauche", "droite", "solution ?"], lignes, [2.6, 1.3, 1.3, 1.4], h=.7,
                      verts=[(i, 3) for i in ok], oranges=[(i, 3) for i in range(len(A5)) if i not in ok])
    return pic(t, T(0, .3, r"on remplace $x$ par $3$ dans chaque membre", "south west", NAVY),
               T(0, H - .25, r"$5x$ vaut $5 \times 3 = 15$, et non « $53$ »", "north west", OR))


FIGURES["a5_corrige"] = a5()

# ====================================================================== quiz 2 : opérations inverses, problèmes
B1 = (Fr("2.7"), 9)
VALEURS["b1"] = B1
FIGURES["b1_enonce"] = _c.figure(balance((1, nb(B1[0])), (0, nb(B1[1]))))
FIGURES["b1_corrige"] = etapes([((1, nb(B1[0])), (0, nb(B1[1])), r"x + %s" % nb(B1[0]), nb(B1[1])),
                                ((1, None), (0, nb(B1[1] - B1[0])), "x", nb(B1[1] - B1[0]))],
                               [r"on enlève $%s$ sur chaque plateau" % nb(B1[0])],
                               conclusion=r"$x = %s - %s = %s$" % (nb(B1[1]), nb(B1[0]), nb(B1[1] - B1[0])))
B2 = (7, Fr("1.5"))
VALEURS["b2"] = B2
FIGURES["b2_corrige"] = pic(bande([(1, r"$%s$" % nb(B2[1]), "n")] * B2[0], .8, total=r"$x$ partagé en $%d$ parts égales" % B2[0],
                                  sous=[(0, B2[0] - 1, r"$x = %s \times %d = %s$" % (nb(B2[1]), B2[0], nb(B2[1] * B2[0])))]),
                            T(0, -1.05, r"vérification : $%s \div %d = %s$" % (nb(B2[1] * B2[0]), B2[0], nb(B2[1])), "north west", VD))
B3 = (8, 14)
VALEURS["b3"] = B3


def b3():
    a, c = B3
    lignes = [[r"$x - %d = %d$" % (a, c), r"ajouter $%d$" % a, "$%s$" % nb(c + a)],
              [r"$%dx = %d$" % (a, c), r"diviser par $%d$" % a, "$%s$" % nb(Fr(c, a))],
              [r"$\frac{x}{%d} = %d$" % (a, c), r"multiplier par $%d$" % a, "$%s$" % nb(c * a)],
              [r"$x + %d = %d$" % (a, c), r"soustraire $%d$" % a, "$%s$" % nb(c - a)]]
    t, W, H = tableau(["équation", "on défait par", "solution"], lignes, [2.1, 2.7, 1.5], h=.7, verts=[(i, 2) for i in range(4)])
    return pic(t, T(0, H - .25, r"contrôle : $%s - %d = %d$ ; $%d \times %s = %d$ ;" % (nb(c + a), a, c, a, nb(Fr(c, a)), c), "north west", VD),
               T(0, H - .85, r"$%s \div %d = %d$ ; $%s + %d = %d$" % (nb(c * a), a, c, nb(c - a), a, c), "north west", VD))


FIGURES["b3_corrige"] = b3()
B4 = (9, 126)
VALEURS["b4"] = B4
FIGURES["b4_enonce"] = pic(bande([(1, "$%d$" % B4[0], "n")] * 3 + [(1, r"$\ldots$", "n"), (1, "$%d$" % B4[0], "n")], .9,
                                 total=r"$%d$ roses" % B4[1]),
                           T(0, -.25, r"une case : un bouquet de $%d$ roses" % B4[0], "north west", NAVY))


def b4():
    r, tot = B4
    k = tot // r
    assert k * r == tot
    return pic(bande([(1, "$%d$" % r, "n")] * k, .45, total=r"$%d$ roses" % tot, sous=[(0, k - 1, r"$%d$ bouquets" % k)]),
               T(0, -1.05, r"$%db = %d$, donc $b = %d \div %d = %d$" % (r, tot, tot, r, k), "north west", VD),
               T(0, -1.65, r"vérification : $%d \times %d = %d$" % (r, k, tot), "north west", VD))


FIGURES["b4_corrige"] = b4()
B5 = (4, Fr("5.6"), Fr("21.6"))
VALEURS["b5"] = B5


def b5():
    n, t_, tot = B5
    s = tot - t_
    L = bande([(1, "$x$", "x")] * n + [(1.3, r"$%s$ €" % eur(t_), "n")], 1.0, total=r"$%s$ €" % eur(tot),
              sous=[(0, n - 1, r"$%s - %s = %s$ €" % (eur(tot), eur(t_), eur(s)))])
    L += [T(n + .65, -.2, "trousse", "north", NAVY),
          T(0, -1.2, r"un classeur : $%s \div %d = %s$ €" % (eur(s), n, eur(s / n)), "north west", VD),
          T(0, -1.8, r"vérification : $%d \times %s + %s = %s$" % (n, eur(s / n), eur(t_), eur(tot)), "north west", VD)]
    return pic(L)


FIGURES["b5_corrige"] = b5()

# ====================================================================== épreuve : la kermesse de la 5e B
STANDS = [("tombola", r"$2$ € le ticket"), ("pop-corn", r"? le cornet"), ("crêpes", r"$1{,}50$ € la crêpe"),
          ("chamboule-tout", r"$1$ € la partie de $3$ balles"), ("maquillage", r"? le maquillage"), ("gâteaux", r"$2{,}50$ € la part")]
VALEURS["stands"] = STANDS


def contexte():
    t, W, H = tableau(["stand", "prix"], [[a, b] for a, b in STANDS], [2.8, 3.8], h=.6)
    return pic(t, T(0, .3, r"Kermesse : les stands de la 5e B", "south west", NAVY))


FIGURES["x_contexte"] = contexte()
X1 = (2, 86)
VALEURS["x1"] = X1
FIGURES["x1_corrige"] = pic(bande([(1, r"$%d$ €" % X1[0], "n")] * 3 + [(1, r"$\ldots$", "n"), (1, r"$%d$ €" % X1[0], "n")], 1.1,
                                  total=r"$%d$ €" % X1[1], sous=[(0, 4, r"$n$ tickets")]),
                            T(0, -1.05, r"$n$ tickets à $%d$ € : $%d \times n = %d$" % (X1[0], X1[0], X1[1]), "north west", NAVY),
                            T(0, -1.65, r"l’équation : $%dn = %d$" % X1, "north west", VD))
X2 = (45, 36, Fr("0.8"))
VALEURS["x2"] = X2


def x2():
    n, r, p = X2
    assert p == Fr("0.80") and n * p == r
    t, W, H = tableau(["$p$", r"$%d \times p$" % n, "recette", "égaux ?"],
                      [[r"$0{,}80$", r"$%d \times 0{,}80 = %s$" % (n, nb(n * p)), "$%d$" % r, "oui"]], [1.0, 2.7, 1.3, 1.3], verts=[(0, 3)])
    return pic(t, T(0, H - .25, r"$0{,}80$ est solution de $%dp = %d$ :" % (n, r), "north west", VD),
               T(0, H - .85, r"un cornet de pop-corn coûte $0{,}80$ €", "north west", VD))


FIGURES["x2_corrige"] = x2()
X3 = (Fr("1.5"), 72)
VALEURS["x3"] = X3
_c3 = X3[1] / X3[0]
FIGURES["x3_corrige"] = ajoute(programme([r"$c$", r"$%d$" % X3[1]], [r"$\times %s$" % nb(X3[0])],
                                         retour=([r"$%s$" % nb(_c3), r"$%d$" % X3[1]], [r"$\div %s$" % nb(X3[0])])),
                               T(-.65, -2.9, r"$c = %d \div %s = %s$ crêpes" % (X3[1], nb(X3[0]), nb(_c3)), "north west", VD),
                               T(-.65, -3.5, r"vérification : $%s \times %s = %d$" % (nb(X3[0]), nb(_c3), X3[1]), "north west", VD))
X4 = (3, 64)
VALEURS["x4"] = X4
FIGURES["x4_corrige"] = ajoute(programme([r"$b$", r"$%d$" % X4[1]], [r"$\div %d$" % X4[0]],
                                         retour=([r"$%d$" % (X4[0] * X4[1]), r"$%d$" % X4[1]], [r"$\times %d$" % X4[0]])),
                               T(-.65, -2.9, r"$b = %d \times %d = %d$ balles" % (X4[1], X4[0], X4[0] * X4[1]), "north west", VD),
                               T(-.65, -3.5, r"vérification : $%d \div %d = %d$" % (X4[0] * X4[1], X4[0], X4[1]), "north west", VD))
X5 = (28, 95, 67)
VALEURS["x5"] = X5
FIGURES["x5_corrige"] = ajoute(programme([r"$x$", r"$%d$" % X5[1]], [r"$- %d$" % X5[0]],
                                         retour=([r"$%d$" % (X5[1] + X5[0]), r"$%d$" % X5[1]], [r"$+ %d$" % X5[0]])),
                               T(-.65, -2.9, r"$x = %d + %d = %d$ lots" % (X5[1], X5[0], X5[1] + X5[0]), "north west", VD),
                               T(-.65, -3.5, r"avec $%d$ : $%d - %d = %d \neq %d$" % (X5[2], X5[2], X5[0], X5[2] - X5[0], X5[1]), "north west", OR))
X6 = (5, 3, 38)
VALEURS["x6"] = X6


def x6():
    n, p, tot = X6
    s = tot - p
    L = bande([(1, "$x$", "x")] * n + [(.9, "$%d$" % p, "n")], 1.0, total=r"$%d$ €" % tot, sous=[(0, n - 1, r"$%d - %d = %d$ €" % (tot, p, s))])
    L += [T(n + .45, -.2, "paillettes", "north", NAVY),
          T(0, -1.2, r"un maquillage : $%d \div %d = %s$ €" % (s, n, nb(Fr(s, n))), "north west", VD),
          T(0, -1.8, r"vérification : $%d \times %s + %d = %d$" % (n, nb(Fr(s, n)), p, tot), "north west", VD)]
    return pic(L)


FIGURES["x6_corrige"] = x6()
X7 = (Fr("2.5"), 65)
VALEURS["x7"] = X7


def x7():
    p, r = X7
    g = r / p
    lignes = [[r"$%sg = %d$" % (nb(p), r), "juste"], [r"$g = %d - %s$" % (r, nb(p)), "faux : on divise"],
              [r"$g = %d \div %s = %s$" % (r, nb(p), nb(g)), "juste"], [r"$%s \times %s = %d$" % (nb(p), nb(g), r), "juste"],
              [r"« $%s$ € de gâteaux »" % nb(g), r"faux : $%s$ parts" % nb(g)]]
    t, W, H = tableau(["affirmation", "bilan"], lignes, [3.3, 2.7], verts=[(0, 1), (2, 1), (3, 1)], oranges=[(1, 1), (4, 1)])
    return pic(t, T(0, H - .25, r"$g$ est un nombre de parts :", "north west", VD),
               T(0, H - .85, r"la réponse $%s$ est bien entière" % nb(g), "north west", VD))


FIGURES["x7_corrige"] = x7()
X8 = (5, 8, 63)
VALEURS["x8"] = X8


def x8():
    a, b, r = X8
    m = r - b
    n = Fr(m, a)
    fig = programme([r"$n$", r"$%dn$" % a, r"$%d$" % r], [r"$\times %d$" % a, r"$+ %d$" % b],
                    retour=([r"$%s$" % nb(n), r"$%d$" % m, r"$%d$" % r], [r"$\div %d$" % a, r"$- %d$" % b]))
    return ajoute(fig, T(-.65, -2.9, r"on part de la fin : $%d - %d = %d$," % (r, b, m), "north west", VD),
                  T(-.65, -3.5, r"puis $%d \div %d = %s$" % (m, a, nb(n)), "north west", VD),
                  T(-.65, -4.1, r"vérification : $%s \times %d + %d = %d$" % (nb(n), a, b, r), "north west", VD))


FIGURES["x8_corrige"] = x8()
