# -*- coding: utf-8 -*-
r"""Figures du quiz « Additionner et soustraire des fractions » (5e, notion 266).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend les outils du cours (figures/figures.py : barre(), accolades, légendes, styles part / groupe / accol) :
barres partagées, entiers écrits en fractions, tableaux de contrôle, tablette de chocolat, parcours du triathlon,
le mur de la fresque de l'épreuve (16 panneaux en 4 blocs de 4).
Énoncés (tablette, mur) sans vert et sans réponse ; réponses en vert foncé ; erreurs en orange ; aucun texte posé
sur un trait ; largeur ≤ 730 px. Valeurs dessinées calculées ici (VALEURS), relues par verif_quiz.py.
"""
import importlib.util
from fractions import Fraction as Fr
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig266_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
FIGURES = {}
VALEURS = {}
VD, NAVY, OR, INK = "otGreenDark", "otNavy", "otOrange!85!black", "otInk"
FB, FV, FG = "otNavy!28", "otGreen!55", "otMuted!28"   # remplissages : bleu (donnée), vert (réponse), gris
FO = "otOrange!35"
f, barre, acc_bas, acc_haut, legende = _c.f, _c.barre, _c.accolade_dessous, _c.accolade_dessus, _c.legende
FT = r"\otMedium\fontsize{9}{11}\selectfont"


def pic(*L):
    return "\n".join([r"\begin{tikzpicture}"] + [x for x in L if x] + [r"\end{tikzpicture}"])


def T(x, y, s, anc="center", c=INK):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center] at (%s,%s) {%s};" % (anc, c, f(x), f(y), s)


def fr(a, b):
    return r"\dfrac{%d}{%d}" % (a, b)


def tableau(entetes, lignes, larg, h=0.85, verts=(), oranges=()):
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


# ====================================================================== quiz 1 : même dénominateur, multiple
A1 = (5, 2, 9)
VALEURS["a1"] = A1


def a1():
    a, b, n = A1
    u = .7
    return pic(barre(0, 0, n * u, .7, n, [FB] * a + [FV] * b),
               acc_haut(0, (a + b) * u, .7, r"$%s + %s = %s$" % (fr(a, n), fr(b, n), fr(a + b, n)), VD, style="accolV"),
               acc_bas(0, a * u, 0, r"$%s$" % fr(a, n), NAVY),
               acc_bas(a * u, (a + b) * u, 0, r"$%s$" % fr(b, n), VD, style="accolV"))


FIGURES["a1_corrige"] = a1()
A2 = (5, 8)
VALEURS["a2"] = A2


def a2():
    a, n = A2
    u = .8
    return pic(barre(0, 0, n * u, .7, n, [FB] * a + [FV] * (n - a)),
               acc_haut(0, n * u, .7, r"$1 = %s$ : la barre entière" % fr(n, n), NAVY),
               acc_bas(0, a * u, 0, r"$%s$ retirés" % fr(a, n), NAVY),
               acc_bas(a * u, n * u, 0, r"$%s - %s = %s$" % (fr(n, n), fr(a, n), fr(n - a, n)), VD, style="accolV"))


FIGURES["a2_corrige"] = a2()
A3 = (3, 2, 7)
VALEURS["a3"] = A3


def a3():
    e, a, n = A3
    u, h, p = .7, .45, .65
    L = []
    for r in range(e):
        L.append(barre(0, (e - r) * p, n * u, h, n, [FB] * n))
    L.append(barre(0, 0, n * u, h, n, [FV] * a))
    top = e * p + h
    L.append(r"\draw[accol] (%s,%s) -- (%s,%s);" % (f(n * u + .15), f(top), f(n * u + .15), f(p)))
    L.append(T(n * u + .4, (top + p) / 2, r"$%d = %s$" % (e, fr(e * n, n)), "west", NAVY))
    L.append(T(n * u + .4, h / 2, r"$%s$" % fr(a, n), "west", VD))
    L.append(T(n * u / 2, -.2, r"$%s + %s = %s$" % (fr(e * n, n), fr(a, n), fr(e * n + a, n)), "north", VD))
    return pic(*L)


FIGURES["a3_corrige"] = a3()
A4 = (8, 15, 1, 5)
VALEURS["a4"] = A4


def a4():
    a, n, b, m = A4
    k = n // m
    W = 6.0
    return pic(T(0, 3.45, r"$%s$ : $%d$ part sur $%d$" % (fr(b, m), b, m), "south west", NAVY),
               barre(0, 2.9, W, .5, m, [FB] * b),
               T(0, 2.0, r"$%s = %s$ : $%d$ parts sur $%d$ (même longueur)" % (fr(b, m), fr(b * k, n), b * k, n), "south west", NAVY),
               barre(0, 1.45, W, .5, n, [FB] * (b * k)),
               T(0, .55, r"$%s + %s = %s$" % (fr(a, n), fr(b * k, n), fr(a + b * k, n)), "south west", VD),
               barre(0, 0, W, .5, n, [FB] * a + [FV] * (b * k)))


FIGURES["a4_corrige"] = a4()
# (a, b, c, d, signe, proposé (p, q)) : a/b ± c/d = p/q proposé
A5 = [(5, 6, 1, 12, "+", (11, 12)), (2, 3, 1, 9, "-", (1, 6)), (3, 10, 3, 5, "+", (9, 10)), (7, 8, 1, 4, "-", (5, 8)),
      (4, 7, 3, 14, "+", (7, 21))]
VALEURS["a5"] = A5


def a5():
    lignes, juste = [], []
    for i, (a, b, c, d, s, (p, q)) in enumerate(A5):
        n = max(b, d)
        a2_, c2_ = a * n // b, c * n // d
        r = a2_ + c2_ if s == "+" else a2_ - c2_
        ok = Fr(r, n) == Fr(p, q)
        if ok:
            juste.append(i)
        lignes.append([r"$%s %s %s = %s$" % (fr(a, b), s, fr(c, d), fr(p, q)),
                       r"$%s %s %s = %s$" % (fr(a2_, n), s, fr(c2_, n), fr(r, n)), "oui" if ok else "non"])
    t, W, H = tableau(["calcul", r"\fontsize{8}{10}\selectfont même dénominateur", "juste ?"], lignes, [2.5, 3.2, 1.2],
                      verts=[(i, 2) for i in juste], oranges=[(i, 2) for i in range(5) if i not in juste])
    return pic(t, T(0, H - .25, r"on ne change jamais le dénominateur commun", "north west", VD))


FIGURES["a5_corrige"] = a5()

# ====================================================================== quiz 2 : simplifier, contrôler, partager
B1 = [(5, 4, 12, "+"), (11, 3, 10, "-"), (7, 4, 9, "-"), (9, 1, 16, "-")]
VALEURS["b1"] = B1


def b1():
    lignes = []
    for a, b, n, s in B1:
        r = a + b if s == "+" else a - b
        q = Fr(r, n)
        k = n // q.denominator
        lignes.append([r"$%s %s %s$" % (fr(a, n), s, fr(b, n)), r"$%s$" % fr(r, n),
                       r"$%s$ ($\div %d$)" % (fr(q.numerator, q.denominator), k)])
    t, W, H = tableau(["calcul", "résultat", "simplifié"], lignes, [2.6, 1.7, 2.2], verts=[(i, 2) for i in range(4)])
    return pic(t, T(0, H - .25, r"diviser les deux termes par un même nombre", "north west", VD))


FIGURES["b1_corrige"] = b1()
B2 = (3, 5, 11)
VALEURS["b2"] = B2


def b2():
    a, b, n = B2
    W = 6.6
    return pic(T(0, 3.35, r"$%s$ : l’un des deux termes" % fr(b, n), "south west", NAVY),
               barre(0, 2.8, W, .5, n, [FB] * b),
               T(0, 1.95, r"$%s = %s$ : plus court que $%s$, impossible" % (fr(a + b, 2 * n), fr((a + b) // 2, n), fr(b, n)), "south west", OR),
               barre(0, 1.4, W, .5, 2 * n, [FO] * (a + b)),
               T(0, .55, r"$%s + %s = %s$" % (fr(a, n), fr(b, n), fr(a + b, n)), "south west", VD),
               barre(0, 0, W, .5, n, [FV] * (a + b)))


FIGURES["b2_corrige"] = b2()
B3 = (7, 12, 1, 6)
VALEURS["b3"] = B3


def b3():
    a, n, b, m = B3
    u = .5
    c = b * n // m
    L = [barre(0, 0, n * u, .6, n, [FB] * a + [FV] * c)]
    for k in (3, 6, 9):
        L.append(r"\draw[groupe] (%s,0) -- (%s,.6);" % (f(k * u), f(k * u)))
    L.append(r"\draw[groupe] (0,0) rectangle (%s,.6);" % f(n * u))
    q = Fr(a + c, n)
    L += [acc_haut(0, (a + c) * u, .6, r"$%s = %s$ : $%d$ quarts" % (fr(a + c, n), fr(q.numerator, q.denominator), q.numerator), VD, style="accolV"),
          acc_bas(0, a * u, 0, r"$%s$" % fr(a, n), NAVY),
          acc_bas(a * u, (a + c) * u, 0, r"$%s = %s$" % (fr(b, m), fr(c, n)), VD, style="accolV")]
    return pic(*L)


FIGURES["b3_corrige"] = b3()
B4 = (Fr(1, 6), Fr(5, 12))
VALEURS["b4"] = B4
CT = .75
CHOCO = "brown!30"


def tablette(couleurs):
    """12 carrés (6 colonnes × 2 rangées), remplis colonne par colonne ; couleurs : liste de 12."""
    L = []
    for k, c in enumerate(couleurs):
        x, y = (k // 2) * CT, (1 - k % 2) * CT
        L.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (c, f(x), f(y), f(x + CT), f(y + CT)))
    for k in range(7):
        L.append(r"\draw[brown!65!black,line width=.5pt] (%s,0) -- (%s,%s);" % (f(k * CT), f(k * CT), f(2 * CT)))
    for k in range(3):
        L.append(r"\draw[brown!65!black,line width=.5pt] (0,%s) -- (%s,%s);" % (f(k * CT), f(6 * CT), f(k * CT)))
    L.append(r"\draw[brown!65!black,line width=1pt] (0,0) rectangle (%s,%s);" % (f(6 * CT), f(2 * CT)))
    return L


def b4(corrige):
    m, s = (int(x * 12) for x in B4)
    if not corrige:
        return pic(*tablette([CHOCO] * 12), T(3 * CT, -.15, r"la tablette : $12$ carrés égaux", "north", NAVY))
    L = tablette([FB] * m + [FG] * s + [FV] * (12 - m - s))
    L += [legende(0, -.55, FB, r"Malik : $%s = %s$" % (fr(1, 6), fr(m, 12)), NAVY),
          legende(0, -1.5, FG, r"Sofia : $%s$ ; mangé : $%s$" % (fr(s, 12), fr(m + s, 12)), INK),
          legende(0, -2.45, FV, r"reste : $1 - %s = %s$" % (fr(m + s, 12), fr(12 - m - s, 12)), VD)]
    return pic(*L)


FIGURES["b4_enonce"] = b4(False)
FIGURES["b4_corrige"] = b4(True)
B5 = (32, Fr(1, 16), Fr(5, 8))
VALEURS["b5"] = B5


def b5():
    d, fn, fv = B5
    n, v = int(fn * 16), int(fv * 16)
    c = 16 - n - v
    u, k = .4, d // 16
    return pic(barre(0, 0, 16 * u, .6, 16, [FB] * n + [FG] * v + [FV] * c),
               r"\draw[otNavy,line width=.6pt] (%s,.6) -- (%s,.95);" % (f(n * u / 2), f(n * u / 2)),
               T(0, .97, r"nage : $%d$ km" % (n * k), "south west", NAVY),
               T((n + v / 2) * u, -.1, r"vélo : $%d$ km" % (v * k), "north", INK),
               T((n + v + c / 2) * u, -.1, r"course : $%d$ km" % (c * k), "north", VD),
               T(0, -.85, r"$%s + %s = %s$ ; course : $%s$" % (fr(n, 16), fr(v, 16), fr(n + v, 16), fr(c, 16)), "north west", VD),
               T(0, -1.85, r"$%d \div 16 = %d$ km par seizième :" % (d, k), "north west", VD),
               T(0, -2.4, r"vélo $%d \times %d = %d$ km, course $%d \times %d = %d$ km" % (v, k, v * k, c, k, c * k), "north west", VD))


FIGURES["b5_corrige"] = b5()

# ====================================================================== épreuve : la fresque de Nils
CM = .8
FRESQUE = {"lundi": 3, "mardi": 5, "mercredi": 4}   # panneaux, sur 16 ; mercredi = 1/4
AIRE = 32
X5 = 5      # jeudi : proposition de 5/16 de plus
X8 = (96, Fr(5, 8), Fr(1, 4))
VALEURS.update(fresque=FRESQUE, aire=AIRE, x5=Fr(X5, 16), x8=X8)


def mur(couleurs=(), blocs=False):
    """16 panneaux (8 colonnes × 2 rangées) remplis colonne par colonne ; un bloc de 4 = un quart."""
    L = []
    for k, c in enumerate(couleurs):
        if c:
            x, y = (k // 2) * CM, (1 - k % 2) * CM
            L.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (c, f(x), f(y), f(x + CM), f(y + CM)))
    for k in range(9):
        L.append(r"\draw[otMuted!70,line width=.45pt] (%s,0) -- (%s,%s);" % (f(k * CM), f(k * CM), f(2 * CM)))
    for k in range(3):
        L.append(r"\draw[otMuted!70,line width=.45pt] (0,%s) -- (%s,%s);" % (f(k * CM), f(8 * CM), f(k * CM)))
    if blocs:
        for k in (2, 4, 6):
            L.append(r"\draw[groupe] (%s,0) -- (%s,%s);" % (f(k * CM), f(k * CM), f(2 * CM)))
    L.append(r"\draw[otNavy,line width=1pt] (0,0) rectangle (%s,%s);" % (f(8 * CM), f(2 * CM)))
    return L


def cumul(*jours):
    return sum(FRESQUE[j] for j in jours)


FIGURES["x_contexte"] = pic(*mur(), T(4 * CM, -.15, r"le mur : $%d$ m², partagé en $16$ panneaux égaux" % AIRE, "north", NAVY))
lu, ma, me = FRESQUE["lundi"], FRESQUE["mardi"], FRESQUE["mercredi"]
FIGURES["x1_corrige"] = pic(*mur(["otGreen!25"] * lu + [FV] * ma),
                            legende(0, -.5, "otGreen!25", r"lundi : $%s$" % fr(lu, 16), VD),
                            legende(3.4, -.5, FV, r"mardi : $%s$" % fr(ma, 16), VD),
                            T(0, -1.15, r"$%s + %s = %s$ : la moitié du mur" % (fr(lu, 16), fr(ma, 16), fr(lu + ma, 16)), "north west", VD))
FIGURES["x2_corrige"] = pic(T(0, 1.95, r"lundi : $%d$ panneaux" % lu, "south west", NAVY),
                            barre(0, 1.3, 6.4, .5, 16, [FB] * lu),
                            T(0, .55, r"mardi : $%d$ panneaux" % ma, "south west", NAVY),
                            barre(0, 0, 6.4, .5, 16, [FB] * lu + [FV] * (ma - lu)),
                            acc_bas(lu * .4, ma * .4, 0, r"$%s - %s = %s$" % (fr(ma, 16), fr(lu, 16), fr(ma - lu, 16)), VD, style="accolV"))
FIGURES["x3_corrige"] = pic(*mur([FG] * (lu + ma) + [FV] * me),
                            r"\draw[groupe] (%s,0) rectangle (%s,%s);" % (f(4 * CM), f(6 * CM), f(2 * CM)),
                            legende(0, -.5, FG, r"lundi et mardi : $%s$" % fr(lu + ma, 16), INK),
                            legende(0, -1.45, FV, r"mercredi : $%s = %s$ (un bloc de $4$)" % (fr(1, 4), fr(me, 16)), VD),
                            T(0, -2.0, r"$%s + %s = %s$" % (fr(lu + ma, 16), fr(me, 16), fr(lu + ma + me, 16)), "north west", VD))
FIGURES["x4_corrige"] = pic(*mur([FV] * cumul("lundi", "mardi", "mercredi"), blocs=True),
                            T(0, -.15, r"$%s = %s = %s$" % (fr(12, 16), r"\dfrac{12 \div 4}{16 \div 4}", fr(3, 4)), "north west", VD),
                            T(0, -1.1, r"$3$ blocs de $4$ panneaux sur $4$ blocs", "north west", VD))


def x5():
    u = .37
    p = cumul("lundi", "mardi", "mercredi")
    L = [barre(0, 0, 16 * u, .6, 16, [FB] * p + [FV] * (16 - p)),
         r"\filldraw[fill=%s,draw=otOrange!85!black,dashed,line width=.7pt] (%s,0) rectangle (%s,.6);" % (FO, f(16 * u), f(17 * u)),
         acc_haut(p * u, (p + X5) * u, .6, r"$%s$ proposés" % fr(X5, 16), NAVY),
         acc_bas(0, 16 * u, 0, r"le mur : $%s = 1$" % fr(16, 16), NAVY),
         T(0, -1.35, r"$%s + %s = %s = 1 + %s$" % (fr(p, 16), fr(X5, 16), fr(p + X5, 16), fr(p + X5 - 16, 16)), "north west", VD),
         T(0, -2.3, r"un panneau de trop : impossible", "north west", OR)]
    return pic(*L)


FIGURES["x5_corrige"] = x5()
c6 = ["otNavy!45"] * lu + [FB] * ma + [FG] * me + [FV] * (16 - lu - ma - me)
pa = AIRE // 16
FIGURES["x6_corrige"] = pic(*mur(c6),
                            legende(0, -.5, "otNavy!45", r"lundi : $%d$ m²" % (lu * pa), NAVY),
                            legende(3.4, -.5, FB, r"mardi : $%d$ m²" % (ma * pa), NAVY),
                            legende(0, -1.1, FG, r"mercredi : $%d$ m²" % (me * pa), INK),
                            legende(3.4, -1.1, FV, r"jeudi : $%d$ m²" % ((16 - lu - ma - me) * pa), VD),
                            T(0, -1.55, r"un panneau : $%d \div 16 = %d$ m²" % (AIRE, pa), "north west", VD),
                            T(0, -2.1, r"jeudi : $1 - %s = %s = %s$" % (fr(12, 16), fr(4, 16), fr(1, 4)), "north west", VD))
FIGURES["x7_corrige"] = pic(*mur([FG] * 12 + [FB] * 2 + [FV] * 2),
                            acc_haut(6 * CM, 8 * CM, 2 * CM, r"avant jeudi : $%s$" % fr(4, 16), NAVY),
                            legende(0, -.5, FB, r"matin : la moitié du reste ($2$ panneaux)", NAVY),
                            legende(0, -1.45, FV, r"reste : $%s - %s = %s = %s$" % (fr(4, 16), fr(2, 16), fr(2, 16), fr(1, 8)), VD))


def x8():
    s, fp, fq = X8
    p, q = int(fp * 8), int(fq * 8)
    r = 8 - p - q
    u, k = .8, s // 8
    return pic(barre(0, 0, 8 * u, .7, 8, [FB] * p + [FG] * q + [FV] * r),
               acc_bas(0, p * u, 0, r"peinture : $%d$ €" % (p * k), NAVY),
               acc_haut(p * u, (p + q) * u, .7, r"pinceaux : $%d$ €" % (q * k), INK),
               acc_bas((p + q) * u, 8 * u, 0, r"reste : $%d$ €" % (r * k), VD, style="accolV"),
               T(0, -1.05, r"$%s + %s = %s$ ; reste : $%s$" % (fr(p, 8), fr(q, 8), fr(p + q, 8), fr(r, 8)), "north west", VD),
               T(0, -2.0, r"$%d \div 8 = %d$ € ; $%d + %d + %d = %d$ €" % (s, k, p * k, q * k, r * k, s), "north west", VD))


FIGURES["x8_corrige"] = x8()
