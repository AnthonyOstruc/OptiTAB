# -*- coding: utf-8 -*-
r"""Figures du quiz « Développer, réduire et démontrer » (5e, notion 269).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les outils du cours (figures/figures.py : aires() rectangles découpés, programme(), arbre()) :
tableau des natures, modèles d'aire (distributivité, factorisation, calcul mental), barres à réduire, tableaux de
tests, programme démontré, tableaux « preuve ou contre-exemple » ; épreuve : le tatami du club de judo.
Énoncés sans vert et sans réponse ; réponses en vert foncé ; erreurs en orange ; aucun texte posé sur un trait ;
largeur ≤ 730 px. Valeurs dessinées calculées ici (VALEURS), relues par verif_quiz.py.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig269_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
VALEURS = {}
VD, NAVY, OR, INK = "otGreenDark", "otNavy", "otOrange!85!black", "otInk"
f, aires, programme, arbre, DEUX = _c.f, _c.aires, _c.programme, _c.arbre, _c.DEUX
TROIS = [[_c.FILL["bleu"], _c.FILL["orange"], _c.FILL["vert"]]]
FT = r"\otMedium\fontsize{8}{10}\selectfont"


def pic(*L):
    out = []
    for x in L:
        if isinstance(x, list):
            out += x
        elif x:
            out.append(x)
    return "\n".join([r"\begin{tikzpicture}"] + out + [r"\end{tikzpicture}"])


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


def barres(groupes, w=.6, h=.55):
    """Rangée de barres : groupes = [(nombre, lettre, fond, étiquette de l'accolade, couleur, barré ?)]."""
    L, x = [], 0.0
    for nb, let, fond, lab, coul, barre in groupes:
        x0 = x
        for _ in range(nb):
            L.append(r"\filldraw[fill=%s,draw=otNavy,line width=.8pt] (%s,0) rectangle (%s,%s);" % (fond, f(x), f(x + w), f(h)))
            L.append(r"\node[text=otInk] at (%s,%s) {$%s$};" % (f(x + w / 2), f(h / 2), let))
            if barre:
                L.append(r"\draw[%s,line width=1.2pt,dashed] (%s,%s) rectangle (%s,%s);" % (OR, f(x + .07), f(.07), f(x + w - .07), f(h - .07)))
            x += w
        L.append(r"\draw[otMuted,line width=.7pt,decorate,decoration={brace,amplitude=4pt,mirror}] (%s,-.12) -- (%s,-.12);" % (f(x0 + .04), f(x - .04)))
        L.append(r"\node[anchor=north,text=%s] at (%s,-.34) {%s};" % (coul, f((x0 + x) / 2), lab))
    return L, x


# ====================================================================== quiz 1 : somme ou produit, distributivité
A1 = [(r"7 + 2x", "une somme", "+"), (r"7(2 + x)", "un produit", r"\times"), (r"7x - 2", "une différence", "-"),
      (r"(7 + x) \div 2", "un quotient", r"\div")]
VALEURS["a1"] = A1


def a1():
    lignes = [["$%s$" % e, "$%s$" % o, n] for e, n, o in A1]
    t, W, H = tableau(["expression", "en dernier", "nature"], lignes, [2.2, 1.9, 2.4], verts=[(i, 2) for i in range(4)])
    return pic(t, T(0, H - .25, r"la nature est donnée par la dernière opération,", "north west", NAVY),
               T(0, H - .8, r"celle que l’on fait en dernier avec les priorités", "north west", NAVY))


FIGURES["a1_corrige"] = a1()
A2 = (3, 20, 7)
VALEURS["a2"] = A2
FIGURES["a2_corrige"] = pic(aires([(3.4, "$20$"), (1.4, "$7$")], [(1.4, "$3$")], [["$60$", "$21$"]], DEUX, cell_col=VD),
                            T(0, -.25, r"en entier : $3 \times 27 = 81$", "north west", VD),
                            T(0, -.85, r"morceau par morceau : $60 + 21 = 81$", "north west", VD))
A3 = (7, 3)
VALEURS["a3"] = A3
FIGURES["a3_corrige"] = pic(aires([(3.4, "$x$"), (1.5, "$3$")], [(1.4, "$7$")], [["$7x$", "$21$"]], DEUX, col_txt=[VD, VD]),
                            T(0, -.25, r"$7x + 21 = 7 \times x + 7 \times 3$", "north west", VD),
                            T(0, -.85, r"$= 7(x + 3)$ ; contrôle : $7(x + 3) = 7x + 21$", "north west", VD))
A4 = (16, 98)
VALEURS["a4"] = A4


def a4():
    L = aires([(4.2, "$98$"), (.9, "$2$")], [(1.4, "$16$")], [[r"$16 \times 98$", "$32$"]], [[_c.FILL["bleu"], "otOrange!30"]])
    L += [r"\draw[cote] (.04,-.3) -- (5.06,-.3);", T(2.55, -.36, r"$100$", "north", NAVY),
          T(0, -1.0, r"$16 \times 100 = 1\,600$ ; on retire $16 \times 2 = 32$", "north west", NAVY),
          T(0, -1.6, r"$16 \times 98 = 1\,600 - 32 = 1\,568$", "north west", VD)]
    return pic(L)


FIGURES["a4_corrige"] = a4()
A5 = (8, 5)
VALEURS["a5"] = A5
FIGURES["a5_enonce"] = pic(aires([(3.4, "$x$"), (2.0, "$5$")], [(1.5, "$8$")], couleurs=DEUX))
FIGURES["a5_corrige"] = pic(aires([(3.4, "$x$"), (2.0, "$5$")], [(1.5, "$8$")], [["$8x$", "$40$"]], DEUX, cell_col=VD),
                            T(0, -.25, r"en entier : $8(x + 5)$", "north west", VD),
                            T(0, -.85, r"morceau par morceau :", "north west", VD),
                            T(0, -1.45, r"$8 \times x + 8 \times 5 = 8x + 40$", "north west", VD))

# ====================================================================== quiz 2 : réduire, tester, démontrer
B1 = (6, 4, 2, 1)   # 6y + 4 + 2y − 1
VALEURS["b1"] = B1


def b1():
    L, x = barres([(6, "y", _c.FILL["bleu"], "$6y$", NAVY, False), (2, "y", _c.FILL["orange"], "$2y$", NAVY, False)])
    L += [r"\draw[cote] (.04,.85) -- (%s,.85);" % f(x - .04), T(x / 2, .91, "$8y$", "south", VD),
          T(0, -1.0, r"les nombres : $4 - 1 = 3$", "north west", NAVY),
          T(0, -1.6, r"$6y + 4 + 2y - 1 = 8y + 3$", "north west", VD)]
    return pic(L)


FIGURES["b1_corrige"] = b1()
VALEURS["b2"] = 7


def b2():
    L, x = barres([(6, "a", _c.FILL["bleu"], "$6a$", VD, False), (1, "a", "otOrange!30", r"on enlève $a$", OR, True)])
    L += [T(0, -1.05, r"$a = 1a$ : $7a - 1a = (7 - 1)a = 6a$", "north west", VD)]
    return pic(L)


FIGURES["b2_corrige"] = b2()
B3 = [1, 2, 4, 8]   # 3x + 8 = 7x
VALEURS["b3"] = B3


def b3():
    lignes = [["$%d$" % v, r"$3 \times %d + 8 = %d$" % (v, 3 * v + 8), r"$7 \times %d = %d$" % (v, 7 * v),
               "oui" if 3 * v + 8 == 7 * v else "non"] for v in B3]
    ok = [i for i, v in enumerate(B3) if 3 * v + 8 == 7 * v]
    t, W, H = tableau(["$x$", "$3x + 8$", "$7x$", "égaux ?"], lignes, [.8, 2.6, 1.9, 1.5],
                      verts=[(i, 3) for i in ok], oranges=[(i, 3) for i in range(4) if i not in ok])
    return pic(t, T(0, H - .25, r"on calcule séparément les deux membres", "north west", NAVY))


FIGURES["b3_corrige"] = b3()
B4 = ["Choisir un nombre", "Ajouter $3$", "Multiplier par $4$", r"Soustraire le nombre\\de départ", "Soustraire $12$"]
VALEURS["b4"] = (3, 4, 12)
FIGURES["b4_enonce"] = pic(programme(B4, largeur=3.3))
FIGURES["b4_corrige"] = pic(programme(B4, ["$x$", "$x + 3$", "$4(x + 3)$", "$4(x + 3) - x$", "$4(x + 3) - x - 12$"], largeur=3.0),
                            T(-1.5, -5.4, r"$= 4x + 12 - x - 12$", "north west", VD),
                            T(-1.5, -6.0, r"$= 3x$ : le triple du nombre choisi", "north west", VD))

B5 = [("multiples de $5$", r"$5p + 5q = 5(p + q)$", True), ("deux impairs", r"$3 + 5 = 8$", False),
      (r"$4(x + 1)$", r"$4x + 4 \times 1$", True), (r"$x + x = x^2$", r"$x = 3$ : $6 \neq 9$", False),
      ("triple d’un pair", r"$3 \times 2n = 2 \times 3n$", True)]
VALEURS["b5"] = [ok for _, _, ok in B5]


def tableau_preuves(cas, larg):
    lignes = [[a, p, "vraie" if ok else "fausse"] for a, p, ok in cas]
    oui = [i for i, c in enumerate(cas) if c[2]]
    t, W, H = tableau(["affirmation", "preuve", "bilan"], lignes, larg,
                      verts=[(i, 2) for i in oui], oranges=[(i, 2) for i in range(len(cas)) if i not in oui])
    return t, H


def b5():
    t, H = tableau_preuves(B5, [2.4, 3.0, 1.4])
    return pic(t, T(0, H - .25, r"vraie : une preuve avec des lettres ;", "north west", VD),
               T(0, H - .8, r"fausse : un seul contre-exemple suffit", "north west", OR))


FIGURES["b5_corrige"] = b5()

# ====================================================================== épreuve : le tatami du club de judo
LARG, ECH = 6, 4     # tatami de 6 m de large ; zone d'échauffement de 4 m ; zone de combat x m
VALEURS.update(larg=LARG, ech=ECH)
CF = r",font=\otRegular\fontsize{9}{11}\selectfont"
FIGURES["x_contexte"] = pic(aires([(3.3, "$x$ m"), (2.7, "$4$ m")], [(1.8, "$6$ m")], [["combat", "échauffement"]], DEUX,
                                  cell_col=NAVY, cell_font=CF))
FIGURES["x1_corrige"] = pic(arbre(0, r"\times", "6", ("+", "x", "4"), r"$6(x + 4)$",
                                  r"on calcule $x + 4$ d’abord ;\\la dernière opération est $\times$ :\\c’est un \textbf{produit}", "a"))
FIGURES["x2_corrige"] = pic(aires([(3.6, "$x$"), (2.4, "$4$")], [(1.6, "$6$")], [["$6x$", "$24$"]], DEUX, cell_col=VD),
                            T(-.7, -.25, r"$6(x + 4) = 6x + 24$", "north west", VD),
                            T(-.7, -.85, r"$6x + 4$ : le $4$ n’est pas multiplié par $6$", "north west", OR))
X3 = 11
VALEURS["x3"] = X3
FIGURES["x3_corrige"] = pic(aires([(3.6, "$11$"), (2.4, "$4$")], [(1.6, "$6$")], [["$66$", "$24$"]], DEUX, cell_col=VD),
                            T(-.7, -.25, r"$6 \times (11 + 4) = 6 \times 15 = 90$", "north west", VD),
                            T(-.7, -.85, r"ou $6 \times 11 + 24 = 66 + 24 = 90$", "north west", VD))


def x4():
    W, H = 4.6, 1.8
    L = [r"\filldraw[fill=otSky,draw=otNavy,line width=1.6pt] (0,0) rectangle (%s,%s);" % (f(W), f(H))]
    L += [r"\draw[cote] (.04,%s) -- (%s,%s);" % (f(H + .3), f(W - .04), f(H + .3)), T(W / 2, H + .36, "$x + 4$", "south", VD),
          r"\draw[cote] (.04,-.3) -- (%s,-.3);" % f(W - .04), T(W / 2, -.36, "$x + 4$", "north", VD),
          r"\draw[cote] (-.3,.04) -- (-.3,%s);" % f(H - .04), T(-.38, H / 2, "$6$", "east", VD),
          r"\draw[cote] (%s,.04) -- (%s,%s);" % (f(W + .3), f(W + .3), f(H - .04)), T(W + .38, H / 2, "$6$", "west", VD),
          T(-.6, -1.0, r"$x + x = 2x$ ; $4 + 6 + 4 + 6 = 20$", "north west", NAVY),
          T(-.6, -1.6, r"$P = 2x + 20$", "north west", VD)]
    return pic(L)


FIGURES["x4_corrige"] = x4()
X5 = 5
VALEURS["x5"] = X5


def test(valeurs, larg=(.8, 2.4, 2.1, 1.5)):
    lignes = [["$%d$" % v, r"$6 \times %d = %d$" % (v + ECH, LARG * (v + ECH)), r"$10 \times %d = %d$" % (v, 10 * v),
               "oui" if LARG * (v + ECH) == 10 * v else "non"] for v in valeurs]
    ok = [i for i, v in enumerate(valeurs) if LARG * (v + ECH) == 10 * v]
    return tableau(["$x$", "$6(x + 4)$", "$10x$", "égaux ?"], lignes, list(larg),
                   verts=[(i, 3) for i in ok], oranges=[(i, 3) for i in range(len(valeurs)) if i not in ok])


t5, W5, H5 = test([X5])
FIGURES["x5_corrige"] = pic(t5, T(0, H5 - .25, r"$54 \neq 50$ : l’égalité est fausse pour $x = 5$", "north west", VD))
X6 = (6, 1)
VALEURS["x6"] = X6
t6, W6, H6 = test(list(X6))
FIGURES["x6_corrige"] = pic(t6, T(0, H6 - .25, r"vraie pour $x = 6$, mais fausse pour $x = 1$ :", "north west", NAVY),
                            T(0, H6 - .8, r"$x = 1$ est un contre-exemple", "north west", VD))
X7 = [(r"$2x + 20 = 22x$", r"$x = 2$ : $24 \neq 44$", False), (r"$6(x + 4) = 6x + 24$", "on développe", True),
      (r"$2x + 20$ pair", r"$2(x + 10)$", True), (r"$6x + 24$ multiple de $6$", r"$6(x + 4)$", True),
      (r"$2x + 20$ multiple de $4$", r"$x = 1$ : $22$", False)]
VALEURS["x7"] = [ok for _, _, ok in X7]


def x7():
    t, H = tableau_preuves(X7, [3.1, 2.3, 1.3])
    return pic(t, T(0, H - .25, r"($x$ entier pour les trois dernières)", "north west", NAVY))


FIGURES["x7_corrige"] = x7()
X8 = 3
VALEURS["x8"] = X8
FIGURES["x8_corrige"] = pic(aires([(3.0, "$x$"), (1.3, "$3$"), (2.0, "$4$")], [(1.6, "$6$")], [["", "$18$", ""]], [[_c.FILL["bleu"], "otGreen!20", _c.FILL["orange"]]], cell_col=VD),
                            T(-.7, -.25, r"la bande ajoutée : $6 \times 3 = 18$ m²", "north west", VD),
                            T(-.7, -.85, r"$6(x + 7) - 6(x + 4) = 6x + 42 - 6x - 24$", "north west", NAVY),
                            T(-.7, -1.45, r"$= 18$, quelle que soit la longueur $x$", "north west", VD))
