# -*- coding: utf-8 -*-
r"""Figures du quiz « Fractions, quotients et comparaisons » (5e, notion 265).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les outils du cours (figures/figures.py : barre(), accolades, droite() graduée en fractions, point()) :
barres partagées, sauts sur une droite graduée, flèches « × 5 », tableaux de contrôle, droites en sixièmes,
seizièmes et tiers, bandes de quantités, le potager de l'épreuve (24 carrés).
Énoncés (a1, b3, allée, potager) sans vert et sans réponse ; réponses en vert foncé ; erreurs en orange ; aucun
texte posé sur un trait ; largeur ≤ 730 px. Valeurs dessinées calculées ici (VALEURS), relues par verif_quiz.py.
"""
import importlib.util
from fractions import Fraction as Fr
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig265_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  saut/.style={otGreenDark,line width=.9pt,-{Stealth[length=2mm]}},
  flN/.style={otMuted,line width=.7pt,-{Stealth[length=2mm]}},
}
"""
FIGURES = {}
VALEURS = {}
VD, NAVY, OR, INK = "otGreenDark", "otNavy", "otOrange!85!black", "otInk"
FB, FV, FG = "otNavy!28", "otGreen!55", "otMuted!28"   # remplissages : bleu (donnée), vert (réponse), gris
f, barre, acc_bas, acc_haut, point, droite = _c.f, _c.barre, _c.accolade_dessous, _c.accolade_dessus, _c.point, _c.droite
FT = r"\otMedium\fontsize{9}{11}\selectfont"


def pic(*L):
    return "\n".join([r"\begin{tikzpicture}"] + [x for x in L if x] + [r"\end{tikzpicture}"])


def T(x, y, s, anc="center", c=INK):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center] at (%s,%s) {%s};" % (anc, c, f(x), f(y), s)


def tableau(entetes, lignes, larg, h=0.52, verts=(), oranges=()):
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


# ====================================================================== quiz 1
A1 = (5, 7)
VALEURS["a1"] = A1
FIGURES["a1_enonce"] = pic(barre(0, 0, 6.3, .8, A1[1], [FB] * A1[0]))
FIGURES["a1_corrige"] = pic(barre(0, 0, 6.3, .8, A1[1], [FV] * A1[0]),
                            acc_haut(0, 6.3 * A1[0] / A1[1], .8, r"$5$ parts coloriées", VD, style="accolV"),
                            acc_bas(0, 6.3, 0, r"$7$ parts égales", VD, style="accolV"),
                            T(3.15, -1.05, r"$\dfrac{5}{7}$ de la barre", "north", VD))


def a2():
    U = 1.2
    X = lambda k: U * k / 6  # noqa: E731
    L = [droite(6, 30, U, [(0, None, None, NAVY, 0), (30, None, None, VD, 0)], [0, 1, 2, 3, 4, 5])]
    for i in range(6):
        x1, x2 = X(5 * i), X(5 * i + 5)
        L.append(r"\draw[saut] (%s,.14) .. controls (%s,.62) and (%s,.62) .. (%s,.14);" % (f(x1 + .03), f(x1 + .15), f(x2 - .15), f(x2 - .03)))
        L.append(T((x1 + x2) / 2, .52, r"$\frac{5}{6}$", "south", VD))
    L.append(T(3, -.62, r"$6$ sauts de $\dfrac{5}{6}$ : $6 \times \dfrac{5}{6} = \dfrac{30}{6} = 5$", "north", VD))
    return pic(*L)


FIGURES["a2_corrige"] = a2()
FIGURES["a3_corrige"] = pic(droite(11, 11, 6.0, [(6, r"$\dfrac{6}{11}$", None, VD, .3)], [0, 1]),
                            T(3, -.62, r"$11 \times \dfrac{6}{11} = 6$", "north", VD),
                            T(3, -1.32, r"$6 \div 11 = 0{,}5454\ldots$ : on garde $\dfrac{6}{11}$", "north", VD))
VALEURS["a3"] = Fr(6, 11)


def a4():
    gros = r"\fontsize{16}{19}\selectfont"
    return pic(r"\node[text=%s,font=%s] at (0,0) {$\dfrac{5}{12}$};" % (NAVY, gros),
               r"\node[text=%s,font=%s] at (1.3,0) {$=$};" % (INK, gros),
               r"\node[text=%s,font=%s] at (2.6,0) {$\dfrac{25}{60}$};" % (VD, gros),
               r"\draw[saut] (.15,.55) .. controls (.6,1.1) and (2.0,1.1) .. (2.45,.55);",
               T(1.3, .98, r"$\times 5$", "south", VD),
               r"\draw[saut] (.15,-.55) .. controls (.6,-1.1) and (2.0,-1.1) .. (2.45,-.55);",
               T(1.3, -.98, r"$\times 5$", "north", VD),
               T(4.0, .1, r"le même nombre", "west", VD), T(4.0, -.4, r"en haut et en bas", "west", VD))


FIGURES["a4_corrige"] = a4()


def a5():
    lignes = [[r"$\dfrac{14}{18}$", r"$7 \times 2$ et $9 \times 2$", "oui"], [r"$\dfrac{8}{10}$", r"$7 + 1$ et $9 + 1$", "non"],
              [r"$\dfrac{35}{45}$", r"$7 \times 5$ et $9 \times 5$", "oui"], [r"$\dfrac{49}{81}$", r"$7 \times 7$ et $9 \times 9$", "non"],
              [r"$\dfrac{70}{90}$", r"$7 \times 10$ et $9 \times 10$", "oui"]]
    juste = [0, 2, 4]
    t, W, H = tableau(["fraction", "les deux termes", "égale ?"], lignes, [1.6, 3.4, 1.3], h=.85,
                      verts=[(i, 2) for i in juste], oranges=[(i, 2) for i in range(5) if i not in juste])
    return pic(t, T(0, H - .25, r"même multiplicateur en haut et en bas", "north west", VD))


FIGURES["a5_corrige"] = a5()
VALEURS["a5"] = [(14, 18), (8, 10), (35, 45), (49, 81), (70, 90)]

# ====================================================================== quiz 2
B1 = [(3, 4, 28), (2, 9, 45), (5, 6, 42), (4, 7, 49)]
VALEURS["b1"] = B1


def b1():
    lignes = [[r"$\dfrac{%d}{%d}$ de $%d$" % (a, b, q), r"$%d \div %d = %d$" % (q, b, q // b), r"$%d \times %d = %d$" % (a, q // b, a * q // b)]
              for a, b, q in B1]
    t, W, H = tableau(["calcul", "une part", "résultat"], lignes, [2.3, 2.1, 2.1], h=.85, verts=[(i, 2) for i in range(4)])
    return pic(t, T(0, H - .25, r"diviser par le dénominateur,", "north west", VD),
               T(0, H - .75, r"puis multiplier par le numérateur", "north west", VD))


FIGURES["b1_corrige"] = b1()


def b2():
    return pic(T(0, 2.15, r"$\dfrac{1}{9}$ : l’unité partagée en $9$", "south west", NAVY),
               barre(0, 1.55, 6.3, .55, 9, [FB]),
               T(0, .6, r"$\dfrac{1}{5}$ : l’unité partagée en $5$", "south west", VD),
               barre(0, 0, 6.3, .55, 5, [FV]),
               T(3.15, -.15, r"une part de $9$ est plus petite : $\dfrac{1}{9} < \dfrac{1}{5}$", "north", VD))


FIGURES["b2_corrige"] = b2()

B3 = 13
VALEURS["b3"] = Fr(B3, 6)
FIGURES["b3_enonce"] = pic(droite(6, 18, 2.0, [(B3, r"$M$", None, NAVY, .3)], [0, 1, 2, 3]))
FIGURES["b3_corrige"] = pic(droite(6, 18, 2.0, [(B3, r"$M\left(\dfrac{13}{6}\right)$", None, VD, .3)], [0, 1, 2, 3]),
                            acc_bas(0, 2.0 * B3 / 6, -.5, r"$13$ intervalles de $\dfrac{1}{6}$", VD, style="accolV"))


def b4():
    U = .75
    X = lambda k: U * (k - 8)  # noqa: E731
    L = [r"\draw[axe] (-.3,0) -- (%s,0);" % f(X(16) + .45)]
    for k in range(8, 17):
        h = .13 if k in (8, 16) else .08
        L.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(X(k)), f(-h), f(X(k)), f(h)))
    L += [r"\node[gradTexte] at (%s,-.2) {$\frac{1}{2}$};" % f(X(8)), r"\node[gradTexte] at (%s,-.2) {$1$};" % f(X(16)),
          point(X(10), 0, NAVY), point(X(12), 0, NAVY), point(X(11), 0, VD),
          T(X(10) + .12, .2, r"$\dfrac{5}{8} = \dfrac{10}{16}$", "south east", NAVY),
          T(X(12) - .12, .2, r"$\dfrac{3}{4} = \dfrac{12}{16}$", "south west", NAVY),
          T(X(11), -.22, r"$\dfrac{11}{16}$", "north", VD),
          T(X(12), -1.25, r"en seizièmes : $\dfrac{10}{16} < \dfrac{11}{16} < \dfrac{12}{16}$", "north", VD)]
    return pic(*L)


FIGURES["b4_corrige"] = b4()
B5 = (45, Fr(2, 5), Fr(1, 3))
VALEURS["b5"] = B5


def b5():
    n, fj, fn = B5
    j, na = int(n * fj), int(n * fn)
    t = n - j - na
    u = .14
    L = [r"\filldraw[fill=%s,part] (0,0) rectangle (%s,.7);" % (FV, f(j * u)),
         r"\filldraw[fill=%s,part] (%s,0) rectangle (%s,.7);" % (FB, f(j * u), f((j + na) * u)),
         r"\filldraw[fill=%s,part] (%s,0) rectangle (%s,.7);" % (FG, f((j + na) * u), f(n * u)),
         T(j * u / 2, -.1, r"judo : $%d$" % j, "north", VD), T((j + na / 2) * u, -.1, r"natation : $%d$" % na, "north", NAVY),
         T((j + na + t / 2) * u, -.1, r"tennis : $%d$" % t, "north", INK),
         r"\draw[%s,line width=.8pt] (%s,.7) -- (%s,1.0);" % (NAVY, f(n * u / 2), f(n * u / 2)),
         T(n * u / 2, 1.02, r"moitié : $22{,}5$", "south", NAVY),
         T(0, -.75, r"judo : $45 \div 5 = 9$ et $2 \times 9 = 18$", "north west", VD),
         T(0, -1.25, r"natation : $45 \div 3 = 15$", "north west", VD),
         T(0, -1.75, r"tennis : $45 - 18 - 15 = 12$", "north west", VD)]
    return pic(*L)


FIGURES["b5_corrige"] = b5()

# ====================================================================== épreuve : le potager de Zoé
C = .75
ZONES = {"tomates": ("red!40", [(c, r) for c in range(3) for r in range(1, 4)]),
         "salades": ("blue!22", [(c, r) for c in range(3, 6) for r in range(2, 4)]),
         "fraises": ("magenta!30", [(c, r) for c in range(3, 5) for r in range(2)]),
         "herbes": ("orange!40", [(5, r) for r in range(2)]),
         "allée": ("black!9", [(c, 0) for c in range(3)])}
VALEURS["potager"] = {k: len(v[1]) for k, v in ZONES.items()}


def potager(verts=(), bleus=(), legende=()):
    L = []
    for nom, (coul, cases) in ZONES.items():
        c2 = FV if nom in verts else (FB if nom in bleus else coul)
        for (c, r) in cases:
            L.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (c2, f(c * C), f(r * C), f((c + 1) * C), f((r + 1) * C)))
    for k in range(7):
        L.append(r"\draw[otMuted!70,line width=.45pt] (%s,0) -- (%s,%s);" % (f(k * C), f(k * C), f(4 * C)))
    for k in range(5):
        L.append(r"\draw[otMuted!70,line width=.45pt] (0,%s) -- (%s,%s);" % (f(k * C), f(6 * C), f(k * C)))
    L.append(r"\draw[otNavy,line width=.9pt] (0,0) rectangle (%s,%s);" % (f(6 * C), f(4 * C)))
    for i, (nom, (coul, cases)) in enumerate(ZONES.items()):
        c2 = FV if nom in verts else (FB if nom in bleus else coul)
        y = 4 * C - .3 - i * .58
        L.append(r"\filldraw[fill=%s,draw=otMuted!70,line width=.45pt] (%s,%s) rectangle (%s,%s);" % (c2, f(6 * C + .45), f(y - .17), f(6 * C + .79), f(y + .17)))
        L.append(T(6 * C + .9, y, nom, "west", VD if nom in verts else NAVY))
    for i, (t, c) in enumerate(legende):
        L.append(T(0, -.15 - .95 * i, t, "north west", c))
    return pic(*L)


FIGURES["x_contexte"] = potager()
FIGURES["x1_corrige"] = potager({"salades"}, (), [(r"$6$ carrés de salades sur $6 \times 4 = 24$ carrés : $\dfrac{6}{24}$", VD)])


def x2():
    return pic(T(0, 2.15, r"$\dfrac{9}{24} = \dfrac{3}{8}$ (on divise par $3$)", "south west", VD),
               barre(0, 1.55, 6.4, .55, 8, [FV] * 3),
               T(0, .6, r"$\dfrac{10}{25} = \dfrac{2}{5}$ (on a ajouté $1$)", "south west", OR),
               barre(0, 0, 6.4, .55, 5, ["otOrange!35"] * 2),
               T(3.2, -.15, r"longueurs coloriées différentes :", "north", VD),
               T(3.2, -.65, r"$\dfrac{9}{24} \neq \dfrac{10}{25}$", "north", VD))


FIGURES["x2_corrige"] = x2()
FIGURES["x3_corrige"] = potager({"fraises"}, (), [(r"fraises : $\dfrac{1}{6} = \dfrac{4}{24}$ ; allée : $\dfrac{1}{8} = \dfrac{3}{24}$", VD),
                                                         (r"$4 > 3$, donc $\dfrac{1}{6} > \dfrac{1}{8}$", VD)])
X4 = [("tomates", Fr(3, 8)), ("salades", Fr(1, 4)), ("fraises", Fr(1, 6)), ("herbes", Fr(1, 12))]
VALEURS["x4"] = X4


def x4():
    lignes = [[nom, r"$\dfrac{%d}{%d}$" % (q.numerator, q.denominator), r"$\dfrac{%d}{24}$" % (q * 24)] for nom, q in X4]
    t, W, H = tableau(["culture", "fraction", "en vingt-quatrièmes"], lignes, [1.6, 1.5, 3.7], h=.85, verts=[(i, 2) for i in range(4)])
    return pic(t, T(0, H - .25, r"$2 < 4 < 6 < 9$ : $\dfrac{1}{12} < \dfrac{1}{6} < \dfrac{1}{4} < \dfrac{3}{8}$", "north west", VD))


FIGURES["x4_corrige"] = x4()
X5 = 14
VALEURS["x5"] = Fr(X5, 3)
FIGURES["x5_corrige"] = pic(droite(3, 15, 1.2, [(X5, None, None, VD, 0)], [0, 1, 2, 3, 4, 5]),
                            T(1.2 * X5 / 3 + .2, .2, r"tuteur : $\dfrac{14}{3}$", "south east", VD),
                            T(3.0, -.62, r"$\dfrac{14}{3} = \dfrac{12}{3} + \dfrac{2}{3} = 4 + \dfrac{2}{3}$ : entre $4$ et $5$", "north", VD))
ALLEE = {"R": 1, "S": 8, "T": 13}
VALEURS["allee"] = {k: Fr(v, 3) for k, v in ALLEE.items()}
FIGURES["x_allee"] = pic(droite(3, 15, 1.2, [(k, r"$%s$" % nm, None, NAVY, .3) for nm, k in ALLEE.items()], [0, 1, 2, 3, 4, 5]))
FIGURES["x6_corrige"] = pic(droite(3, 15, 1.2, [(k, r"$%s\left(\frac{%d}{3}\right)$" % (nm, k), None, VD, .3) for nm, k in ALLEE.items()],
                                   [0, 1, 2, 3, 4, 5]),
                            acc_bas(1.2 * ALLEE["R"] / 3, 1.2 * ALLEE["T"] / 3, -.5, r"$13 - 1 = 12$ intervalles de $\dfrac{1}{3}$", VD, style="accolV"))
FIGURES["x7_corrige"] = potager({"tomates"}, (), [(r"$\dfrac{3}{8}$ du potager : $9$ carrés sur $24$", VD),
                                                  (r"$96 \div 8 = 12$ m² et $3 \times 12 = 36$ m²", VD)])
X8 = (60, Fr(5, 12), Fr(1, 3))
VALEURS["x8"] = X8


def x8():
    w = 6.0
    d = w / 12
    L = [barre(0, 0, w, .6, 12, [FB] * 5 + [FG] * 4 + [FV] * 3),
         acc_bas(0, 5 * d, 0, r"données : $25$ kg", NAVY),
         acc_haut(5 * d, 9 * d, .6, r"vendues : $\dfrac{1}{3} = \dfrac{4}{12}$, $20$ kg", INK),
         acc_bas(9 * d, w, 0, r"reste : $15$ kg", VD, style="accolV"),
         T(0, -1.0, r"une part : $60 \div 12 = 5$ kg", "north west", VD),
         T(0, -1.5, r"reste : $60 - 25 - 20 = 15$ kg", "north west", VD)]
    return pic(*L)


FIGURES["x8_corrige"] = x8()
