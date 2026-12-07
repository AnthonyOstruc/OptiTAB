# -*- coding: utf-8 -*-
r"""Figures du quiz « Découvrir les nombres relatifs » (5e, notion 263).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les outils du cours (figures/figures.py : droite(), point(), nom_dessus(), thermometre(), repere()) :
droites graduées dont les abscisses sont placées par le programme, thermomètre, repères du plan (pgfplots),
tableaux. Énoncés (a3, a5, b3, carte) sans vert et sans réponse ; réponses en vert foncé ; erreurs en orange ;
aucun texte posé sur un trait ; largeur ≤ 730 px. Points relus par verif_quiz.py (POINTS).
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig263_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  cote/.style={otMuted,line width=.55pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  coteV/.style={otGreenDark,line width=.7pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  flV/.style={otGreenDark,line width=.8pt,-{Stealth[length=2.2mm]}},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
NAVY = "otNavy"
OR = "otOrange!85!black"
f, nb, droite, point, nom_dessus, nom_dessus_haut, thermometre, repere = (
    _c.f, _c.nb, _c.droite, _c.point, _c.nom_dessus, _c.nom_dessus_haut, _c.thermometre, _c.repere)
FT = r"\otMedium\fontsize{9}{11}\selectfont"


def repere(points, **kw):
    """Repère du cours ; les étiquettes des points ont un fond blanc (le quadrillage passe dessous)."""
    code = _c.repere([(x, y, "", a, c) for x, y, t, a, c in points], **kw)
    pts = [(k, x, y, t, a, c) for k, (x, y, t, a, c) in enumerate(points) if t]
    coords = "\n".join(r"\coordinate (lab%d) at (axis cs:%s,%s);" % (k, f(x), f(y)) for k, x, y, t, a, c in pts)
    # étiquettes posées après le repère (au-dessus du quadrillage), sur fond blanc
    noms = "\n".join(r"\node[anchor=%s,text=%s,fill=white,inner sep=1.2pt,outer sep=3pt] at (lab%d) {%s};" % (a, c, k, t)
                     for k, x, y, t, a, c in pts)
    return code.replace(r"\end{axis}", coords + "\n" + r"\end{axis}" + "\n" + noms)


def pic(*L):
    return "\n".join([r"\begin{tikzpicture}"] + [x for x in L if x] + [r"\end{tikzpicture}"])


def T(x, y, s, anc="center", c="otInk"):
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
            c = VD if (i, j) in verts else (OR if (i, j) in oranges else "otInk")
            L.append(r"\node[text=%s,font=%s] at (%s,%s) {%s};" % (c, FT, f((X[j] + X[j + 1]) / 2), f(-(i + 1.5) * h), v))
    return "\n".join(L), X[-1], -n * h


def accolade(x1, x2, y, coul, texte, dessous=False):
    deco = "decorate,decoration={brace,amplitude=4pt%s}" % (",mirror" if dessous else "")
    s = r"\draw[%s,line width=.7pt,%s] (%s,%s) -- (%s,%s);" % (coul, deco, f(x1), f(y), f(x2), f(y))
    return s + "\n" + T((x1 + x2) / 2, y + (-0.18 if dessous else 0.18), texte, "north" if dessous else "south", coul)


# ====================================================================== quiz 1
FIGURES["a1_corrige"] = pic(
    thermometre(-20, 4, .14, [(-18, r"$-18$ °C", VD)], pas_label=4),
    T(1.25, .14 * 2, r"$18$ degrés sous zéro :", "west", VD),
    T(1.25, .14 * 2 - .5, r"signe $-$", "west", VD))


def a2():
    c, X = droite(-3, 3, .9)
    return pic(c,
               accolade(X(-3), X(0) - .04, .3, NAVY, "nombres négatifs"),
               accolade(X(0) + .04, X(3), .3, NAVY, "nombres positifs"),
               point(X(0), 0, VD, 3),
               T(X(0), -.62, r"$0$ est dans les deux : positif et négatif", "north", VD))


FIGURES["a2_corrige"] = a2()


def droite_points(a, b, U, pas, pts, corrige, labels):
    """pts = [(abscisse, nom)] ; énoncé : noms seuls ; corrigé : noms et abscisses en vert."""
    c, X = droite(a, b, U, pas=pas, labels=labels)
    L = [c]
    for v, nm in pts:
        L.append(point(X(v), 0, VD if corrige else NAVY, 2.8))
        L.append(nom_dessus(X(v), 0, (r"$%s(%s)$" % (nm, nb(v))) if corrige else r"$%s$" % nm, VD if corrige else NAVY))
    return L, X


L, X = droite_points(-2, 1, 1.8, .25, [(-1.25, "K")], False, [-2, -1, 0, 1])
FIGURES["a3_enonce"] = pic(*L)
L, X = droite_points(-2, 1, 1.8, .25, [(-1.25, "K")], True, [-2, -1, 0, 1])
FIGURES["a3_corrige"] = pic(*L, accolade(X(-1.25), X(0), -.62, VD, r"$5$ intervalles de $0{,}25$ : $1{,}25$", dessous=True))
POINTS["a3"] = {"K": -1.25}

L, X = droite_points(-2, 1, 1.9, .1, [(-1.7, "T")], True, [-2, -1, 0, 1])
FIGURES["a4_corrige"] = pic(*L, accolade(X(-1.7), X(0), -.62, VD, r"$17$ intervalles de $0{,}1$, vers la gauche", dessous=True))
POINTS["a4"] = {"T": -1.7}

A5 = [(-1.4, "A"), (.6, "B"), (-.2, "C")]
L, X = droite_points(-2, 1, 1.8, .2, A5, False, [-2, -1, 0, 1])
FIGURES["a5_enonce"] = pic(*L)
L, X = droite_points(-2, 1, 1.8, .2, A5, True, [-2, -1, 0, 1])
FIGURES["a5_corrige"] = pic(*L, accolade(X(0), X(1), -.62, VD, r"$5$ intervalles : $1 \div 5 = 0{,}2$", dessous=True))
POINTS["a5"] = {nm: v for v, nm in A5}


# ====================================================================== quiz 2
def b1():
    t, W, H = tableau(["nombre", "distance à zéro", "opposé"],
                      [[r"$-3{,}8$", r"$3{,}8$", r"$3{,}8$"], [r"$8{,}3$", r"$8{,}3$", r"$-8{,}3$"],
                       [r"$-0{,}4$", r"$0{,}4$", r"$0{,}4$"], [r"$0$", r"$0$", r"$0$"]],
                      [1.6, 2.6, 1.6], verts=[(i, 2) for i in range(4)])
    return pic(t, T(0, H - .25, "même distance à zéro, signe contraire", "north west", VD))


FIGURES["b1_corrige"] = b1()


def b2():
    c, X = droite(-12, 1, .45, labels=[-11, -6, 0])
    return pic(c, point(X(-11), 0, VD, 2.8), point(X(-6), 0, NAVY, 2.8),
               r"\draw[flV] (%s,.75) -- (%s,.75);" % (f(X(-12)), f(X(1))),
               T(X(-5.5), .82, "les nombres augmentent vers la droite", "south", VD),
               T(X(-5.5), -.7, r"$-11$ est à gauche de $-6$ : $-11 < -6$", "north", VD))


FIGURES["b2_corrige"] = b2()

B3 = (1, -4)
FIGURES["b3_enonce"] = pic(repere([(B3[0], B3[1], r"$K$", "north west", NAVY)], xmin=-3, xmax=4, ymin=-5, ymax=2, w=5.2))
GUIDES_B3 = (r"\draw[%s,line width=.7pt,dash pattern=on 2.5pt off 1.8pt] (axis cs:1,-4) -- (axis cs:0,-4);" % VD + "\n"
             + r"\draw[%s,line width=.7pt,dash pattern=on 2.5pt off 1.8pt] (axis cs:1,-4) -- (axis cs:1,-.62);" % VD)
FIGURES["b3_corrige"] = pic(repere([(B3[0], B3[1], r"$K(1\,;\,-4)$", "west", VD)], xmin=-3, xmax=4, ymin=-5, ymax=2, w=5.2,
                                   extra=GUIDES_B3))
POINTS["b3"] = {"K": B3}

B4 = {"E": (-5, 1), "F": (5, -1), "G": (-5, -1), "H": (1, 5)}
ZONE = r"\fill[otGreen!30,fill opacity=.35] (axis cs:-6.5,0) rectangle (axis cs:0,6.5);"
FIGURES["b4_corrige"] = pic(repere([(x, y, r"$%s$" % nm, a, VD if nm == "E" else NAVY)
                                    for (nm, (x, y)), a in zip(B4.items(), ("south", "north", "north", "west"))],
                                   xmin=-5, xmax=5, ymin=-2, ymax=5, w=6.0),
                            T(3.0, -.35, r"$E$ : abscisse $-5$ négative, ordonnée $1$ positive", "north", VD))
POINTS["b4"] = B4


def b5():
    c, X = droite(-3.5, 1.5, 1.15, pas=.5, labels=[-3, -2, -1, 0, 1])
    L = [c]
    for v, haut in ((-3, False), (-2.5, True), (-2.05, False), (.5, False), (1, True)):
        L.append(point(X(v), 0, VD, 2.6))
        L.append((nom_dessus_haut if haut else nom_dessus)(X(v), 0, r"$%s$" % nb(v), VD))
    L.append(T(X(-1), -.65, r"$-3 < -2{,}5 < -2{,}05 < 0{,}5 < 1$", "north", VD))
    return pic(*L)


FIGURES["b5_corrige"] = b5()
POINTS["b5"] = [-3, -2.5, -2.05, .5, 1]


# ====================================================================== épreuve : le jeu de piste de Maël
SCORES = [("Rouge", -3, "red!70"), ("Bleue", 2.5, "blue!60"), ("Verte", -7.5, "green!45!black!70"),
          ("Jaune", -0.5, "yellow!80!orange"), ("Orange", -1.5, "orange!85")]
POINTS["scores"] = {nm: v for nm, v, _ in SCORES}


def tableau_scores(verts=(), oranges=(), col3=None):
    ent = ["équipe", "score"] + ([col3[0]] if col3 else [])
    lignes = [[r"\phantom{M}\quad %s" % nm, r"$%s$" % nb(v)] + ([col3[1][i]] if col3 else []) for i, (nm, v, _) in enumerate(SCORES)]
    larg = [2.4, 1.6] + ([2.6] if col3 else [])
    t, W, H = tableau(ent, lignes, larg, verts=verts, oranges=oranges)
    pastilles = [r"\filldraw[fill=%s,draw=otInk!60,line width=.4pt] (.32,%s) circle (.13);" % (c, f(-(i + 1.5) * .52))
                 for i, (_, _, c) in enumerate(SCORES)]
    return [t] + pastilles, W, H


L, W, H = tableau_scores()
FIGURES["x_contexte"] = pic(T(W / 2, .12, "tableau des scores", "south", NAVY), *L)

L, W, H = tableau_scores(verts=[(1, 1)], oranges=[(i, 1) for i in (0, 2, 3, 4)])
FIGURES["x1_corrige"] = pic(*L, T(0, H - .25, r"seul $2{,}5$ est positif ; les autres ont le signe $-$", "north west", VD))


def x2():
    c, X = droite(-8, 1, .66)
    return pic(c, point(X(-7.5), 0, VD, 2.8), point(X(-3), 0, VD, 2.8),
               nom_dessus(X(-7.5), 0, r"Verte : $-7{,}5$", VD), nom_dessus(X(-3), 0, r"Rouge : $-3$", VD),
               T(X(-3.5), -.65, r"$-7{,}5$ est plus à gauche que $-3$", "north", VD))


FIGURES["x2_corrige"] = x2()

L, W, H = tableau_scores(verts=[(2, 2)], col3=("distance à zéro", [r"$%s$" % nb(abs(v)) for _, v, _ in SCORES]))
FIGURES["x3_corrige"] = pic(*L, T(0, H - .25, r"la plus grande : $7{,}5$ (Verte), pas $2{,}5$", "north west", VD))


def x4():
    c, X = droite(-2, 2, 1.5, pas=.5, labels=[-2, -1, 0, 1, 2])
    return pic(c, point(X(-1.5), 0, NAVY, 2.8), point(X(1.5), 0, VD, 2.8),
               nom_dessus(X(-1.5), 0, r"$-1{,}5$", NAVY), nom_dessus(X(1.5), 0, r"$1{,}5$", VD),
               r"\draw[coteV] (%s,-.62) -- (%s,-.62);" % (f(X(-1.5)), f(X(0))),
               r"\draw[coteV] (%s,-.62) -- (%s,-.62);" % (f(X(0)), f(X(1.5))),
               T(X(-.75), -.68, r"$1{,}5$", "north", VD), T(X(.75), -.68, r"$1{,}5$", "north", VD),
               T(X(0), -1.2, "même distance à zéro, signe contraire", "north", VD))


FIGURES["x4_corrige"] = x4()

CARTE = {"T": (-2, 3), "C": (3, -1), "P": (0, -2), "D": (-5, -3)}
ANCRES = {"T": "south east", "C": "north west", "P": "north west", "D": "south west"}
POINTS["carte"] = CARTE
FIGURES["x_carte"] = pic(repere([(x, y, r"$%s$" % nm, ANCRES[nm], NAVY) for nm, (x, y) in CARTE.items()],
                                xmin=-6, xmax=4, ymin=-4, ymax=4, w=6.0))
GUIDES_T = (r"\draw[%s,line width=.7pt,dash pattern=on 2.5pt off 1.8pt] (axis cs:-2,3) -- (axis cs:-2,0);" % VD + "\n"
            + r"\draw[%s,line width=.7pt,dash pattern=on 2.5pt off 1.8pt] (axis cs:-2,3) -- (axis cs:-.55,3);" % VD)
FIGURES["x5_corrige"] = pic(repere([(-2, 3, r"$T(-2\,;\,3)$", "south east", VD)]
                                   + [(x, y, r"$%s$" % nm, ANCRES[nm], NAVY) for nm, (x, y) in CARTE.items() if nm != "T"],
                                   xmin=-6, xmax=4, ymin=-4, ymax=4, w=6.0, extra=GUIDES_T))
ANCRES6 = {"T": "south east", "C": "north", "P": "north west", "D": "south west"}
FIGURES["x6_corrige"] = pic(repere([(x, y, r"$%s(%s\,;\,%s)$" % (nm, x, y), ANCRES6[nm], NAVY if nm == "T" else VD)
                                    for nm, (x, y) in CARTE.items()], xmin=-6, xmax=4, ymin=-4, ymax=4, w=6.0))


def x7():
    c, X = droite(-8, 3, .56)
    L = [c]
    for nm, v, _ in SCORES:
        haut = nm in ("Jaune",)
        L.append(point(X(v), 0, VD, 2.6))
        L.append((nom_dessus_haut if haut else nom_dessus)(X(v), 0, r"$%s$" % nb(v), VD))
    L.append(T(X(-2.5), -.65, r"$-7{,}5 < -3 < -1{,}5 < -0{,}5 < 2{,}5$", "north", VD))
    return pic(*L)


FIGURES["x7_corrige"] = x7()


def x8():
    c, X = droite(-4, 0, 1.5, pas=.5, labels=[-4, -3, -2, -1, 0])
    return pic(c, point(X(-3), 0, NAVY, 2.8), point(X(-1.5), 0, NAVY, 2.8), point(X(-2), 0, VD, 3.2),
               nom_dessus(X(-3), 0, "Rouge", NAVY), nom_dessus(X(-1.5), 0, "Orange", NAVY),
               nom_dessus_haut(X(-2), 0, r"$-2$", VD, .7),
               T(X(-2), -.65, r"$-3 < -2 < -1{,}5$ : seul entier possible", "north", VD))


FIGURES["x8_corrige"] = x8()
