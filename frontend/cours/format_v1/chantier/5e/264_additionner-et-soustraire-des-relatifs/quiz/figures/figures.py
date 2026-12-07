# -*- coding: utf-8 -*-
r"""Figures du quiz « Additionner et soustraire des relatifs » (5e, notion 264).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les outils du cours (figures/figures.py : arc(), point(), thermometre(), styles deplV, liaison, accolV) :
déplacements sur une droite graduée (départ en bleu, trajet et arrivée en vert), tableaux de contrôle, étapes d'un
calcul, niveau d'un lac, thermomètre, altitudes d'un spéléologue, l'immeuble de l'épreuve (niveaux −5 à 9).
Contexte sans vert et sans réponse ; réponses en vert foncé ; erreurs en orange ; aucun texte posé sur un trait ;
largeur ≤ 730 px. Toutes les valeurs dessinées sont calculées ici (VALEURS) et relues par verif_quiz.py.
"""
import importlib.util
from fractions import Fraction as Fr
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig264_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  coteV/.style={otGreenDark,line width=.7pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  flN/.style={otMuted,line width=.7pt,-{Stealth[length=2mm]}},
  deplVt/.style={otGreenDark,line width=1.1pt,dash pattern=on 3pt off 2pt,-{Stealth[length=2.4mm]}},
}
"""
FIGURES = {}
VALEURS = {}
VD, NAVY, OR, INK = "otGreenDark", "otNavy", "otOrange!85!black", "otInk"
f, nb, sg, point, arc, thermometre = _c.f, _c.nb, _c.sg, _c.point, _c.arc, _c.thermometre
FT = r"\otMedium\fontsize{9}{11}\selectfont"


def pic(*L):
    return "\n".join([r"\begin{tikzpicture}"] + [x for x in L if x] + [r"\end{tikzpicture}"])


def T(x, y, s, anc="center", c=INK):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center] at (%s,%s) {%s};" % (anc, c, f(x), f(y), s)


def droite(a, b, U, labels, y=0.0):
    """Droite graduée de a à b (entiers), une graduation par unité, nombres écrits seulement pour labels."""
    X = lambda v: U * (v - a)  # noqa: E731
    s = [r"\draw[axe] (%s,%s) -- (%s,%s);" % (f(X(a) - .3), f(y), f(X(b) + .45), f(y))]
    for k in range(a, b + 1):
        s.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(X(k)), f(y - .08), f(X(k)), f(y + .08)))
    for v in labels:
        s.append(r"\node[gradTexte] at (%s,%s) {$%s$};" % (f(X(v)), f(y - .16), nb(v)))
    return "\n".join(s), X


def deplacement(a, b, U, labels, depart, depl, legende, h=.55):
    """Départ en bleu, trajet (arc) et arrivée en vert ; valeurs du départ et de l'arrivée sous la droite."""
    c, X = droite(a, b, U, labels)
    arrivee = depart + depl
    L = [c, arc(X(depart), X(arrivee), 0, h, "deplV", r"$%s$" % sg(depl), VD),
         point(X(depart), 0, NAVY), point(X(arrivee), 0, VD, 3),
         T(X(depart), -.58, r"départ : $%s$" % nb(depart), "north", NAVY),
         T(X(arrivee), -.58, r"arrivée : $%s$" % nb(arrivee), "north", VD)]
    for i, t in enumerate(legende):
        L.append(T(X((a + b) / 2), -1.12 - .5 * i, t, "north", VD))
    return pic(*L)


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


def axe_v(amin, amax, U, labels, titre, pas=1, x=0.0):
    """Axe vertical gradué de amin à amax (graduation tous les pas), nombres écrits pour labels, à gauche."""
    Y = lambda v: U * (v - amin)  # noqa: E731
    s = [r"\draw[axeV] (%s,%s) -- (%s,%s);" % (f(x), f(Y(amin) - .1), f(x), f(Y(amax) + .4)),
         r"\node[anchor=south,petit,text=otMuted] at (%s,%s) {%s};" % (f(x), f(Y(amax) + .45), titre)]
    v = amin
    while v <= amax:
        s.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(x - .07), f(Y(v)), f(x + .07), f(Y(v))))
        v += pas
    for v in labels:
        s.append(r"\node[gradTexteG] at (%s,%s) {$%s$};" % (f(x - .13), f(Y(v)), nb(v)))
    return "\n".join(s), Y


# ====================================================================== quiz 1
VALEURS["a1"] = (-8, -5, -8 + -5)
FIGURES["a1_corrige"] = deplacement(-14, 0, .45, [-14, -12, -10, -8, -6, -4, -2, 0], -8, -5,
                                    [r"même signe : $8 + 5 = 13$, signe $-$", r"$(-8) + (-5) = -13$"])
VALEURS["a2"] = (Fr("4.5"), -7, Fr("4.5") - 7)
FIGURES["a2_corrige"] = deplacement(-4, 6, .6, list(range(-4, 7)), Fr("4.5"), -7,
                                    [r"signes contraires : $7 - 4{,}5 = 2{,}5$, signe de $-7$", r"$(+4{,}5) + (-7) = -2{,}5$"])
VALEURS["a3"] = (-6, 13, -6 + 13)
FIGURES["a3_corrige"] = deplacement(-7, 8, .41, [-6, -4, -2, 0, 2, 4, 6, 8], -6, 13,
                                    [r"soustraire $-13$, c’est ajouter $13$", r"$-6 - (-13) = -6 + 13 = 7$"])
VALEURS["a4"] = (Fr("3.2"), Fr("-8.5"), Fr("3.2") - Fr("8.5"))
FIGURES["a4_corrige"] = deplacement(-6, 4, .6, list(range(-6, 5)), Fr("3.2"), Fr("-8.5"),
                                    [r"$3{,}2 - 8{,}5 = 3{,}2 + (-8{,}5) = -5{,}3$"])


def a5():
    lignes = [[r"$\ldots + (-6) = 4$", r"$4 - (-6) = 10$", "oui"],
              [r"$-9 - (-9) = -18$", r"$-9 + 9 = 0$", "non"],
              [r"$0 - (-5{,}5) = 5{,}5$", r"$0 + 5{,}5 = 5{,}5$", "oui"],
              [r"$\ldots - 7 = -2$", r"$-2 + 7 = 5$", "non"],
              [r"$-1{,}5 - 2{,}5 = -4$", r"$-1{,}5 + (-2{,}5) = -4$", "oui"]]
    juste = [0, 2, 4]
    t, W, H = tableau(["affirmation", "calcul", "juste ?"], lignes, [2.9, 3.1, 1.2],
                      verts=[(i, 2) for i in juste], oranges=[(i, 2) for i in range(5) if i not in juste])
    return pic(t, T(0, H - .25, r"nombres manquants : $10$, puis $5$ (et non $-9$)", "north west", VD))


FIGURES["a5_corrige"] = a5()


# ====================================================================== quiz 2
def b1():
    lignes = [[r"$(+3) - (-8)$", r"$3 + 8$", r"$11$"], [r"$(-3) + (+8)$", r"$-3 + 8$", r"$5$"],
              [r"$(-3) - (+8)$", r"$-3 - 8$", r"$-11$"], [r"$(+3) + (-8)$", r"$3 - 8$", r"$-5$"]]
    t, W, H = tableau(["somme", "écriture simplifiée", "valeur"], lignes, [2.3, 2.9, 1.4], verts=[(i, 1) for i in range(4)])
    return pic(t, T(0, H - .25, r"deux signes pareils : $+$ ; deux signes différents : $-$", "north west", VD))


FIGURES["b1_corrige"] = b1()
VALEURS["b1"] = [(3, 8, 11), (-3, 8, 5), (-3, -8, -11), (3, -8, -5)]

LAC = (-3, -8)


def b2():
    code, Y = axe_v(-10, 2, .3, list(range(-10, 3, 2)), r"niveau (m)")
    av, ap = LAC
    xa = 2.8
    return pic(code,
               r"\draw[%s,line width=1.4pt] (-.12,%s) -- (.22,%s);" % (NAVY, f(Y(av)), f(Y(av))),
               r"\draw[%s,line width=1.4pt] (-.12,%s) -- (.22,%s);" % (VD, f(Y(ap)), f(Y(ap))),
               T(.3, Y(av), r"avant : $%s$ m" % nb(av), "west", NAVY),
               T(.3, Y(ap), r"après : $%s$ m" % nb(ap), "west", VD),
               r"\draw[liaison] (2.4,%s) -- (%s,%s);" % (f(Y(av)), f(xa), f(Y(av))),
               r"\draw[liaison] (2.4,%s) -- (%s,%s);" % (f(Y(ap)), f(xa), f(Y(ap))),
               r"\draw[deplV] (%s,%s) -- (%s,%s);" % (f(xa), f(Y(av)), f(xa), f(Y(ap))),
               T(xa + .08, (Y(av) + Y(ap)) / 2, r"$%s$ m" % sg(ap - av), "west", VD),
               T(1.4, -.35, r"variation : $-8 - (-3) = -5$ m", "north", VD),
               T(1.4, -.85, "une baisse de $5$ m", "north", VD))


FIGURES["b2_corrige"] = b2()
VALEURS["b2"] = LAC


def b3():
    lignes = [(r"$A = 7 - (2 - 9) + (-4)$", NAVY), (r"$A = 7 - (-7) + (-4)$", INK), (r"$A = 7 + 7 - 4$", INK), (r"$A = 10$", VD)]
    notes = [r"la parenthèse d’abord : $2 - 9 = -7$", r"écriture simplifiée : $-\,(-7)$ devient $+\,7$", r"$14 - 4 = 10$"]
    L, dy = [], 1.05
    for i, (t, c) in enumerate(lignes):
        L.append(T(0, -i * dy, t, "west", c))
        if i < 3:
            L.append(r"\draw[flN] (.45,%s) -- (.45,%s);" % (f(-i * dy - .25), f(-(i + 1) * dy + .25)))
            L.append(T(.62, -(i + .5) * dy, notes[i], "west", VD))
    return pic(*L)


FIGURES["b3_corrige"] = b3()
VALEURS["b3"] = 7 - (2 - 9) + (-4)

VILLES = [("Moscou", Fr("-13.5")), ("Lisbonne", Fr("2.5"))]


def b4():
    (n1, t1), (n2, t2) = VILLES

    def ec(Y):
        xd = 1.2
        return (r"\draw[accolV] (%s,%s) -- (%s,%s);" % (f(xd), f(Y(t2)), f(xd), f(Y(t1)))
                + "\n" + r"\node[anchor=west,text=%s,align=left] at (%s,%s) {écart :\\$%s - (%s)$\\$= %s$ °C};"
                % (VD, f(xd + .25), f((Y(t1) + Y(t2)) / 2), nb(t2), nb(t1), nb(t2 - t1)))
    return pic(thermometre(-16, 4, .2, [(t1, r"%s : $%s$ °C" % (n1, nb(t1)), NAVY), (t2, r"%s : $%s$ °C" % (n2, nb(t2)), NAVY)],
                           pas_label=2, extra=ec))


FIGURES["b4_corrige"] = b4()
VALEURS["b4"] = VILLES

SPELEO = (-45, 15, -40)


def b5():
    code, Y = axe_v(-80, 0, .05, list(range(-80, 1, 10)), r"altitude (m)", pas=10)
    a0, m1, m2 = SPELEO
    a1, a2 = a0 + m1, a0 + m1 + m2
    x1, x2, xe = .9, 3.35, 4.85
    return pic(code,
               T(.12, Y(0), "entrée du gouffre", "west", NAVY),
               point(x1, Y(a0), NAVY), T(x1 + .1, Y(a0), r"départ : $%s$ m" % nb(a0), "west", NAVY),
               r"\draw[deplV] (%s,%s) -- (%s,%s);" % (f(x1), f(Y(a0)), f(x1), f(Y(a1))),
               T(x1 - .07, (Y(a0) + Y(a1)) / 2 + .05, r"$%s$" % sg(m1), "east", VD),
               r"\draw[liaison] (%s,%s) -- (%s,%s);" % (f(x1), f(Y(a1)), f(x2), f(Y(a1))),
               point(x1, Y(a1), VD), T((x1 + x2) / 2, Y(a1) + .04, r"$%s$ m" % nb(a1), "south", VD),
               r"\draw[deplV] (%s,%s) -- (%s,%s);" % (f(x2), f(Y(a1)), f(x2), f(Y(a2))),
               T(x2 + .07, Y(-50), r"$%s$" % sg(m2), "west", VD),
               point(x2, Y(a2), VD, 3), T(x2 + .1, Y(a2), r"$%s$ m" % nb(a2), "west", VD),
               r"\draw[otMuted!60,line width=.4pt,dash pattern=on 2pt off 1.6pt] (%s,%s) -- (%s,%s);" % (f(x2 + .1), f(Y(a1)), f(xe + .1), f(Y(a1))),
               r"\draw[otMuted!60,line width=.4pt,dash pattern=on 2pt off 1.6pt] (%s,%s) -- (%s,%s);" % (f(x2 + 1.3), f(Y(a2)), f(xe + .1), f(Y(a2))),
               r"\draw[coteV] (%s,%s) -- (%s,%s);" % (f(xe), f(Y(a1)), f(xe), f(Y(a2))),
               T(xe + .08, (Y(a1) + Y(a2)) / 2, r"écart :\\$%s$ m" % nb(a1 - a2), "west", VD),
               T(2.6, -.35, r"variation : $-70 - (-45) = 15 - 40 = -25$ m", "north", VD))


FIGURES["b5_corrige"] = b5()
VALEURS["b5"] = SPELEO

# ====================================================================== épreuve : l'ascenseur de l'hôtel de Yanis
NIVEAUX = {9: "terrasse", 6: "chambre de Yanis", 0: "accueil", -3: "piscine", -5: "parking"}
VALEURS["niveaux"] = NIVEAUX
UN, XG, XD = .3, .5, 3.6


def Yn(k):
    return UN * (k + 5)


def immeuble(verts=(), extra=(), legende=()):
    L = [r"\fill[otSky!70] (%s,%s) rectangle (%s,%s);" % (f(XG), f(Yn(-.5)), f(XD), f(Yn(9.5))),
         r"\fill[otMuted!16] (%s,%s) rectangle (%s,%s);" % (f(XG), f(Yn(-5.5)), f(XD), f(Yn(-.5))),
         r"\draw[otNavy!70,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (f(XG), f(Yn(-5.5)), f(XD), f(Yn(9.5))),
         r"\node[anchor=south,petit,text=otMuted] at (%s,%s) {niveau};" % (f(XG - .2), f(Yn(9.5) + .06))]
    for k in range(-5, 10):
        L.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(XG), f(Yn(k)), f(XG + .1), f(Yn(k))))
        L.append(r"\node[gradTexteG] at (%s,%s) {$%s$};" % (f(XG - .08), f(Yn(k)), nb(k)))
    for k, nom in NIVEAUX.items():
        c = VD if k in verts else NAVY
        L.append(r"\draw[%s,line width=.6pt] (%s,%s) -- (%s,%s);" % (c, f(XD - .12), f(Yn(k)), f(XD), f(Yn(k))))
        L.append(r"\node[anchor=west,text=%s,inner sep=1.5pt] at (%s,%s) {%s};" % (c, f(XD + .1), f(Yn(k)), nom))
    L += list(extra)
    for i, (t, c) in enumerate(legende):
        L.append(T(2.9, Yn(-5.5) - .2 - .5 * i, t, "north", c))
    return pic(*L)


def trajet(x, k1, k2, ylab, cote="droite", style="deplV"):
    anc, dx = ("west", .07) if cote == "droite" else ("east", -.07)
    return [r"\draw[%s] (%s,%s) -- (%s,%s);" % (style, f(x), f(Yn(k1)), f(x), f(Yn(k2))),
            r"\node[anchor=%s,text=%s,inner sep=1.5pt] at (%s,%s) {$%s$};" % (anc, VD, f(x + dx), f(Yn(ylab)), sg(k2 - k1))]


def liaison(x1, x2, k):
    return r"\draw[liaison] (%s,%s) -- (%s,%s);" % (f(x1), f(Yn(k)), f(x2), f(Yn(k)))


FIGURES["x_contexte"] = immeuble()

FIGURES["x1_corrige"] = immeuble({6}, [point(1.5, Yn(-3), NAVY)] + trajet(1.5, -3, 6, 1.5) + [point(1.5, Yn(6), VD, 3)],
                                 [(r"$(-3) + (+9) = 6$ : la chambre de Yanis", VD)])
FIGURES["x2_corrige"] = immeuble({-5}, [point(1.5, Yn(6), NAVY)] + trajet(1.5, 6, -5, 2.5) + [point(1.5, Yn(-5), VD, 3)],
                                 [(r"$6 + (-11) = -5$ : le parking", VD)])
FIGURES["x3_corrige"] = immeuble({9}, [point(1.5, Yn(-3), NAVY)] + trajet(1.5, -3, 9, 3) + [point(1.5, Yn(9), VD, 3)],
                                 [(r"trajet : $9 - (-3) = 9 + 3 = 12$", VD), (r"contrôle : $(-3) + 12 = 9$", VD)])
FIGURES["x4_corrige"] = immeuble({-5}, [point(1.5, Yn(-3), NAVY)] + trajet(1.5, -3, -5, -4) + [point(1.5, Yn(-5), VD, 3)],
                                 [(r"$(-5) - (-3) = -5 + 3 = -2$", VD), (r"et non $-8$", OR)])
X5 = [6, -11, 14, -7]
VALEURS["x5"] = X5


def x5():
    xs, labs, cotes = [.85, 1.6, 2.35, 3.1], [3, 1.5, -2.5, 5.5], ["droite", "droite", "droite", "gauche"]
    niv, E = 0, [point(.85, Yn(0), NAVY)]
    for i, d in enumerate(X5):
        E += trajet(xs[i], niv, niv + d, labs[i], cotes[i])
        niv += d
        if i < 3:
            E.append(liaison(xs[i], xs[i + 1], niv))
    E.append(point(xs[-1], Yn(niv), VD, 3))
    return immeuble((), E, [(r"$0 + 6 - 11 + 14 - 7 = 20 - 18 = 2$", VD), (r"arrivée : niveau $2$", VD)])


FIGURES["x5_corrige"] = x5()


def x6():
    lignes = [[r"$(6 + 14) + (-11 - 7)$", r"$2$", "oui"], [r"$(+6) + (-11) + (+14) + (-7)$", r"$2$", "oui"],
              [r"$6 - (11 + 14) - 7$", r"$-26$", "non"], [r"$20 - 18$", r"$2$", "oui"], [r"$6 - 11 + 14 + 7$", r"$16$", "non"]]
    juste = [0, 1, 3]
    t, W, H = tableau(["écriture", "valeur", "égale ?"], lignes, [4.1, 1.4, 1.3],
                      verts=[(i, 2) for i in juste], oranges=[(i, 2) for i in range(5) if i not in juste])
    return pic(t, T(0, H - .25, r"positifs : $6 + 14 = 20$ ; négatifs : $-11 - 7 = -18$", "north west", VD),
               T(0, H - .75, r"$6 - 11 + 14 - 7 = 20 - 18 = 2$", "north west", VD))


FIGURES["x6_corrige"] = x6()
FIGURES["x7_corrige"] = immeuble({0}, [point(1.0, Yn(9), NAVY)] + trajet(1.0, 9, -4, 2.5) + [liaison(1.0, 1.6, -4)]
                                 + trajet(1.6, -4, 0, -2) + [point(1.6, Yn(0), VD, 3)] + trajet(2.4, 9, 0, 4.5, style="deplVt"),
                                 [(r"arrivée : $9 - 13 + 4 = 0$", VD), (r"variation : $0 - 9 = -9$", VD)])
VALEURS["x7"] = (9, -13, 4)
FIGURES["x8_corrige"] = immeuble({6, -3}, [r"\draw[coteV] (1.5,%s) -- (1.5,%s);" % (f(Yn(-3)), f(Yn(6))),
                                           point(1.5, Yn(-3), NAVY), point(1.5, Yn(6), NAVY),
                                           T(1.57, Yn(1.5), r"$9$ niveaux", "west", VD)],
                                 [(r"écart : $6 - (-3) = 9$ niveaux", VD), (r"$9 \times 16 = 144$ marches", VD)])
VALEURS["x8"] = (-3, 6, 16)
