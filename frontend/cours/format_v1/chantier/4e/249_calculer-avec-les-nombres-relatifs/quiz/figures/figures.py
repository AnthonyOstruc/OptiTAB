# -*- coding: utf-8 -*-
r"""Figures du quiz « Calculer avec les nombres relatifs » (4e, notion 249).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : bleu marine = données, orange = baisses et facteurs
négatifs, vert foncé = éléments de réponse (corrigés seulement). Droites graduées et jauges à l'échelle.
Énoncés sans vert et sans réponse ; largeur ≤ 7 cm.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig249_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, nb, droite, point, arc_dessus = _cours.f, _cours.nb, _cours.droite, _cours.point, _cours.arc_dessus
thermometre, _ligne_signes, _pile = _cours.thermometre, _cours._ligne_signes, _cours._pile
VERT, ORANGE = _cours.VERT, _cours.ORANGE

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteG/.style={text=otMuted,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  cel/.style={text=otInk,inner sep=1pt},
  tabT/.style={otNavy,line width=.6pt},
}
"""

FIGURES = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py


def tz(*corps):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]", *[c for c in corps if c], r"\end{tikzpicture}"])


def notes(x, y, lignes, dy=.5):
    """lignes : (texte, style) l'une sous l'autre."""
    return "\n".join(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes))


def tableau(lignes, larg, h=.55, verts=(), fonds_entete=True, style="cel"):
    """Tableau : première ligne en en-tête (fond bleu clair) ; cases de « verts » en vert (corrigés)."""
    xs = [0.0]
    for w in larg:
        xs.append(xs[-1] + w)
    s = []
    for i, lig in enumerate(lignes):
        for j, t in enumerate(lig):
            x0, x1, y0, y1 = xs[j], xs[j + 1], -h * i, -h * (i + 1)
            st = style
            if (i, j) in verts:
                s.append(r"\fill[otGreen!14] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
                st = style + ",text=otGreenDark"
            elif i == 0 and fonds_entete:
                s.append(r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
                st = style + ",text=otNavy"
            if t:
                s.append(r"\node[%s] at (%s,%s) {%s};" % (st, f((x0 + x1) / 2), f((y0 + y1) / 2), t))
    bas = -h * len(lignes)
    for i in range(len(lignes) + 1):
        s.append(r"\draw[tabT] (0,%s) -- (%s,%s);" % (f(-h * i), f(xs[-1]), f(-h * i)))
    for x in xs:
        s.append(r"\draw[tabT] (%s,0) -- (%s,%s);" % (f(x), f(x), f(bas)))
    return "\n".join(s), xs[-1], bas


def famille(a, op, res, retour, y=0.0):
    """Quotient et contrôle : case a → (op) → case res (vert), flèche retour (retour) dessous."""
    s = [r"\node[draw=otNavy,fill=otSky,line width=.8pt,rounded corners=2pt,minimum width=1.2cm,minimum height=.62cm,text=otInk] (A) at (0,%s) {$%s$};" % (f(y), a),
         r"\node[draw=otGreenDark,fill=otGreen!12,line width=.8pt,rounded corners=2pt,minimum width=1.2cm,minimum height=.62cm,text=otGreenDark] (B) at (3.4,%s) {$%s$};" % (f(y), res),
         r"\draw[fleche] (A.north east) .. controls (1.2,%s) and (2.2,%s) .. (B.north west);" % (f(y + .85), f(y + .85)),
         r"\node[anchor=south,text=otInk] at (1.7,%s) {$%s$};" % (f(y + .72), op),
         r"\draw[otGreenDark,line width=.8pt,-{Stealth[length=2.2mm]}] (B.south west) .. controls (2.2,%s) and (1.2,%s) .. (A.south east);" % (f(y - .85), f(y - .85)),
         r"\node[anchor=north,text=otGreenDark] at (1.7,%s) {$%s$ : contrôle};" % (f(y - .72), retour)]
    return "\n".join(s)


def vaxe(lo, hi, pas, U, pas_lab=None, titre=None, x=0.0):
    """Axe vertical gradué (labels à gauche) ; renvoie (code, Y)."""
    pas_lab = pas_lab or pas
    Y = lambda v: U * (v - lo)
    s = [r"\draw[axe] (%s,%s) -- (%s,%s);" % (f(x), f(Y(lo) - .15), f(x), f(Y(hi) + .4))]
    v = lo
    while v <= hi:
        s.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(x - .08), f(Y(v)), f(x + .08), f(Y(v))))
        if (v - lo) % pas_lab == 0:
            s.append(r"\node[gradTexteG] at (%s,%s) {$%s$};" % (f(x - .14), f(Y(v)), nb(v)))
        v += pas
    if titre:
        s.append(r"\node[anchor=south,petit,text=otMuted] at (%s,%s) {%s};" % (f(x), f(Y(hi) + .45), titre))
    return "\n".join(s), Y


def fleche_v(x, y1, y2, coul):
    return r"\draw[%s,line width=1.1pt,-{Stealth[length=2.4mm]}] (%s,%s) -- (%s,%s);" % (coul, f(x), f(y1), f(x), f(y2))


def lien(x1, x2, y):
    return r"\draw[otMuted,line width=.5pt,densely dotted] (%s,%s) -- (%s,%s);" % (f(x1), f(y), f(x2), f(y))


def etiq(x, y, t, coul="otInk", anc="west", st=""):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt%s] at (%s,%s) {%s};" % (anc, coul, ("," + st) if st else "", f(x), f(y), t)


# ====================================================================== quiz 1
def f_a1():
    c, X = droite(-14, 1, .4, labels={-13, -10, -5, 0})
    s = [c, arc_dessus(X(-13), X(-5), 0, .55, "deplV", r"$+8$", VERT), point(X(-13), 0, "otNavy", 2.6), point(X(-5), 0, VERT, 2.8)]
    s.append(notes(-.3, -.75, [(r"signes contraires : $13 - 8 = 5$,", "noteN"), (r"signe de $-13$, le plus loin de zéro", "noteN")]))
    s.append(notes(-.3, -1.85, [(r"$(-13) + 8 = -5$", "noteV")]))
    DONNEES["a1"] = {"depart": -13, "pas": 8, "arrivee": -5}
    return tz(*s)


FIGURES["a1_corrige"] = f_a1()


def f_a2():
    s = _ligne_signes(["(-5)", "(-9)"], "45", None, 0, w=1.35)
    s.append(notes(-.45, -.6, [(r"même signe : produit positif", "noteV"), (r"distances à zéro : $5 \times 9 = 45$", "noteN"),
                               (r"la somme $(-5) + (-9) = -14$, elle, est négative", "noteG")]))
    return tz(*s)


FIGURES["a2_corrige"] = f_a2()


def f_a3():
    c, X = droite(-8, 6, .42, labels={-7, 0, 5})
    c2, _ = droite(-8, 6, .42, y=-1.6, labels={-7, 0, 2, 5})
    s = [c, arc_dessus(X(-7), X(5), 0, .6, "deplV", r"$+12$", VERT),
         point(X(-7), 0, "otNavy", 2.6), point(X(5), 0, VERT, 2.8),
         c2, arc_dessus(X(5), X(2), -1.6, .45, "deplO", r"$-3$", ORANGE),
         point(X(5), -1.6, "otNavy", 2.6), point(X(2), -1.6, VERT, 2.8)]
    s.append(notes(-.3, -2.35, [(r"$-(-12) = +12$ : $B = -7 + 12 + (-3)$", "noteN"), (r"$-7 + 12 = 5$, puis $5 + (-3) = 2$", "noteV")]))
    DONNEES["a3"] = {"depart": -7, "bonds": (12, -3), "etapes": (5, 2)}
    return tz(*s)


FIGURES["a3_corrige"] = f_a3()


A4 = (((-3, -8), r"$(-3) \times (-8)$"), ((-4, 6), r"$(-4) \times 6$"), ((0.4, -15), r"$0{,}4 \times (-15)$"),
      ((-0.25, -40), r"$(-0{,}25) \times (-40)$"))


def f_a4():
    lignes = [["produit", "distances", "valeur"]]
    for (a, b), t in A4:
        lignes.append([t, r"$%s \times %s$" % (nb(abs(a)), nb(abs(b))), r"$%s$" % nb(a * b)])
    s, w, bas = tableau(lignes, [2.7, 1.7, 1.3], .58, verts={(i, 2) for i in range(1, 5)})
    return tz(s, notes(0, bas - .2, [(r"même signe : $+$ ; signes contraires : $-$", "noteV")]))


FIGURES["a4_corrige"] = f_a4()


A5 = ("(-5)", "7", "(-20)", "(-1)", "3")


def f_a5():
    s = _ligne_signes(list(A5), None, None, 0, w=1.38)
    k = 0
    for i, v in enumerate(A5):
        if v.startswith("(-"):
            k += 1
            s.append(etiq(i * 1.38, -.42, r"$%d$" % k, ORANGE, "north", "petit"))
    s.append(notes(-.45, -.95, [(r"$3$ facteurs négatifs : impair, $P$ est négatif", "noteV"),
                                (r"$(-5) \times (-20) = 100$ et $7 \times 3 = 21$", "noteN"),
                                (r"$P = -(100 \times 21) = -2\,100$", "noteV")]))
    DONNEES["a5"] = {"facteurs": [-5, 7, -20, -1, 3], "negatifs": k}
    return tz(*s)


FIGURES["a5_corrige"] = f_a5()


# ====================================================================== quiz 2
def f_b1():
    return tz(famille("-56", r": 8", "-7", r"\times 8"),
              notes(-.6, -1.35, [(r"signes contraires : quotient négatif", "noteV"), (r"$56 : 8 = 7$ et $(-7) \times 8 = -56$", "noteN")]))


FIGURES["b1_corrige"] = f_b1()


def f_b2():
    return tz(famille(r"\dfrac{-48}{-6}", r"\dfrac{-a}{-b} = \dfrac{a}{b}", "8", r"8 \times (-6) = -48"),
              notes(-.6, -1.35, [(r"même signe : quotient positif", "noteV"), (r"$\dfrac{-48}{-6} = \dfrac{48}{6} = 8$", "noteN")], dy=.6))


FIGURES["b2_corrige"] = f_b2()


def f_b3():
    return tz(famille("26", r": (-4)", r"-6{,}5", r"\times (-4)"),
              notes(-.6, -1.35, [(r"signes contraires : quotient négatif", "noteV"), (r"$26 : 4 = 6{,}5$ et $(-6{,}5) \times (-4) = 26$", "noteN")]))


FIGURES["b3_corrige"] = f_b3()


B4 = ((-36, -4), (36, -4), (0, -4), (-4, 0))


def f_b4():
    lignes = [["quotient", "valeur", "contrôle"]]
    for a, b in B4:
        q = r"$\dfrac{%s}{%s}$" % (nb(a), nb(b))
        if b == 0:
            lignes.append([q, "n'existe pas", r"$\ldots \times 0 \neq -4$"])
        else:
            v = a // b if a % b == 0 else a / b
            v = 0 if v == 0 else v
            lignes.append([q, r"$%s$" % nb(v), r"$%s \times (%s) = %s$" % (nb(v), nb(b), nb(a))])
    s, w, bas = tableau(lignes, [1.7, 2.1, 2.8], .8, verts={(i, 1) for i in range(1, 5)}, style="cel,petit")
    return tz(s)


FIGURES["b4_corrige"] = f_b4()


def f_b5():
    s = [r"\node[draw=otNavy,fill=otSky,line width=.8pt,rounded corners=2pt,inner sep=4pt,text=otInk,anchor=west] at (0,0) {$(-12{,}5) \times (-8) = 100$};"]
    s.append(notes(0, -.55, [(r"$100 : (-8) = -12{,}5$ \quad vrai", "noteV"), (r"$(-100) : (-8) = 12{,}5$ \quad vrai", "noteV")], dy=.55))
    s.append(notes(0, -1.65, [(r"$\dfrac{100}{-12{,}5} = -8 = \dfrac{-100}{12{,}5}$ \quad vrai", "noteV")]))
    s.append(notes(0, -2.75, [(r"$100 : (-12{,}5) = -8$, et non $8$", "noteG"), (r"$(-100) : 8 = -12{,}5$, et non $12{,}5$", "noteG")]))
    return tz(*s)


FIGURES["b5_corrige"] = f_b5()


# ====================================================================== quiz 3
def pile(etapes, notes_, dy=1.05):
    return _pile([(e, VERT if i == len(etapes) - 1 else "otNavy") for i, e in enumerate(etapes)], notes_, dy=dy)


FIGURES["c1_corrige"] = pile([r"$8 - 3 \times (-5)$", r"$8 - (-15)$", r"$8 + 15$", r"$23$"],
                             [r"$\times$ d'abord : $3 \times (-5) = -15$", r"ajouter l'opposé", r"$8 + 15 = 23$"])
FIGURES["c2_corrige"] = pile([r"$-42 : 7 \times (-3)$", r"$-6 \times (-3)$", r"$18$"],
                             [r"de gauche à droite : $-42 : 7 = -6$", r"même signe : produit positif"])
FIGURES["c3_corrige"] = pile([r"$-2 \times \left[7 - 3 \times (-4 + 1)\right]$", r"$-2 \times \left[7 - 3 \times (-3)\right]$",
                              r"$-2 \times \left[7 + 9\right]$", r"$-2 \times 16$", r"$-32$"],
                             [r"parenthèse : $-4 + 1 = -3$", r"$3 \times (-3) = -9$", r"crochet : $7 + 9 = 16$", r"$-2 \times 16 = -32$"], dy=1.12)

C4 = {"t0": 4, "pente": -2.75, "heures": 8}


def f_c4():
    t1 = C4["t0"] + C4["heures"] * C4["pente"]
    xd = 1.25

    def fleche(Y):
        return (r"\draw[deplO] (%s,%s) -- (%s,%s);" % (f(xd), f(Y(C4["t0"])), f(xd), f(Y(t1)))
                + "\n" + r"\node[anchor=west,text=%s,align=left] at (%s,%s) {$8 \times (-2{,}75)$\\$= -22$ °C};"
                % (ORANGE, f(xd + .15), f((Y(C4["t0"]) + Y(t1)) / 2)))
    s = thermometre(-20, 6, .155, [(C4["t0"], r"$4$ °C", "otNavy"), (t1, r"$-18$ °C", VERT)], pas_label=4, extra=fleche)
    s += "\n" + notes(-2.0, -1.35, [(r"$4 + (-22) = -18$ °C", "noteV")])
    DONNEES["c4"] = {"t0": C4["t0"], "t1": t1}
    return tz(s)


FIGURES["c4_corrige"] = f_c4()

C5 = {"depart": 2, "trajets": (-5, 9, -7)}


def f_c5():
    U = .36
    lo, hi = -4, 7
    c, Y = vaxe(lo, hi, 1, U, titre="étage")
    s = [r"\fill[otSky] (.12,%s) rectangle (3.0,%s);" % (f(Y(lo)), f(Y(0))), c,
         r"\draw[otNavy!60,line width=.9pt] (.12,%s) -- (3.0,%s);" % (f(Y(0)), f(Y(0)))]
    e = C5["depart"]
    niveaux = [e]
    xs = (.65, 1.35, 2.05)
    for k, (dv, x) in enumerate(zip(C5["trajets"], xs)):
        col = VERT if dv > 0 else ORANGE
        if k:
            s.append(lien(xs[k - 1], x, Y(e)))
        s.append(fleche_v(x, Y(e), Y(e + dv), col))
        s.append(etiq(x + .05, Y(e + .65 * dv), r"$%s%s$" % ("+" if dv > 0 else "", nb(dv)), col, "west", "petit"))
        e += dv
        niveaux.append(e)
    s.append(point(xs[0], Y(C5["depart"]), "otNavy", 2.8) + "\n" + point(xs[-1], Y(e), VERT, 3.0))
    s.append(r"\draw[cote,otGreenDark] (2.75,%s) -- (2.75,%s);" % (f(Y(max(niveaux))), f(Y(min(niveaux)))))
    s.append(etiq(2.85, Y(4), r"écart\\$6 - (-3)$\\$= 9$", VERT, "west", "align=left"))
    s.append(etiq(3.05, Y(0), r"rez-de-chaussée", "otNavy!80", "west", "petit"))
    s.append(notes(-.5, Y(lo) - .35, [(r"$2 - 5 = -3$ ; $-3 + 9 = 6$ ; $6 - 7 = -1$", "noteV"),
                                      (r"variation : $(-5) + 9 + (-7) = -3$", "noteV")]))
    DONNEES["c5"] = {"niveaux": niveaux}
    return tz(*s)


FIGURES["c5_corrige"] = f_c5()


# ====================================================================== épreuve : le réservoir du barrage
X = {"n0": 18, "variations": (-7, -9, 4, -12, 5), "jours": ("lun.", "mar.", "mer.", "jeu.", "ven.")}


def soirs():
    n, out = X["n0"], []
    for v in X["variations"]:
        n += v
        out.append(n)
    return out


def f_contexte():
    lignes = [["jour"] + list(X["jours"]), ["variation (cm)"] + [r"$%s%s$" % ("+" if v > 0 else "", nb(v)) for v in X["variations"]]]
    s, w, bas = tableau(lignes, [2.4] + [.82] * 5, .58)
    return tz(s, notes(0, bas - .2, [(r"lundi matin : niveau $18$ cm", "noteN")]))


FIGURES["x_contexte"] = f_contexte()


def f_x1():
    U = .19
    c, Y = vaxe(-2, 20, 2, U, pas_lab=4, titre="niveau (cm)")
    n0, (v1, v2) = X["n0"], X["variations"][:2]
    s = [c, r"\draw[otNavy,line width=1.4pt] (.1,%s) -- (2.2,%s);" % (f(Y(0)), f(Y(0))),
         etiq(1.45, Y(0) - .05, "marque", "otNavy", "north west", "petit"),
         fleche_v(.65, Y(n0), Y(n0 + v1), ORANGE), etiq(.6, (Y(n0) + Y(n0 + v1)) / 2, r"$%s$" % nb(v1), ORANGE, "east", "petit"),
         lien(.65, 1.25, Y(n0 + v1)),
         fleche_v(1.25, Y(n0 + v1), Y(n0 + v1 + v2), ORANGE), etiq(1.3, (Y(n0 + v1) + Y(n0 + v1 + v2)) / 2, r"$%s$" % nb(v2), ORANGE, "west", "petit"),
         point(.65, Y(n0), "otNavy", 2.8), point(1.25, Y(n0 + v1 + v2), VERT, 3.0),
         etiq(.85, Y(n0), r"lundi matin : $18$ cm", "otNavy"), etiq(1.4, Y(n0 + v1), r"lundi soir : $11$ cm", "otInk"),
         etiq(1.45, Y(n0 + v1 + v2), r"mardi soir : $2$ cm", VERT)]
    s.append(notes(-.5, Y(-2) - .35, [(r"$18 + (-7) = 11$ ; $11 + (-9) = 2$", "noteV")]))
    DONNEES["x1"] = {"niveaux": (n0, n0 + v1, n0 + v1 + v2)}
    return tz(*s)


FIGURES["x1_corrige"] = f_x1()


def f_x2():
    c, Xd = droite(-13, 1, .42, labels={-12, -6, 0})
    s = [c, arc_dessus(Xd(0), Xd(-12), 0, .6, "deplO", r"$24 \times (-0{,}5)$", ORANGE), point(Xd(0), 0, "otNavy", 2.6), point(Xd(-12), 0, VERT, 2.8)]
    s.append(notes(-.3, -.75, [(r"$24$ heures de $-0{,}5$ cm", "noteN"), (r"signes contraires : produit négatif", "noteV"),
                               (r"$24 \times (-0{,}5) = -12$ cm : vrai", "noteV")]))
    return tz(*s)


FIGURES["x2_corrige"] = f_x2()


def f_x3():
    U = .55
    c, Xd = droite(-10, 1, U, labels={-9, -6, -3, 0})
    s = [c]
    for k in range(6):
        a, b = -1.5 * k, -1.5 * (k + 1)
        s.append(r"\draw[deplO] (%s,.1) .. controls (%s,.45) and (%s,.45) .. (%s,.1);" % (f(Xd(a)), f(Xd(a) - .1), f(Xd(b) + .1), f(Xd(b))))
        s.append(etiq((Xd(a) + Xd(b)) / 2, .42, r"$%d$" % (k + 1), ORANGE, "south", "petit"))
    s += [point(Xd(0), 0, "otNavy", 2.6), point(Xd(-9), 0, VERT, 2.8)]
    s.append(notes(-.3, -.75, [(r"$-9$ cm en $6$ bonds égaux", "noteN"), (r"$(-9) : 6 = -1{,}5$ cm par heure", "noteV"),
                               (r"contrôle : $(-1{,}5) \times 6 = -9$", "noteV")]))
    DONNEES["x3"] = {"bonds": 6, "pas": -1.5}
    return tz(*s)


FIGURES["x3_corrige"] = f_x3()


def f_x4():
    U = .2
    Xd = lambda v: U * (v + 29)
    s = [r"\draw[axe] (%s,0) -- (%s,0);" % (f(Xd(-29) - .1), f(Xd(1) + .35))]
    for k in range(9):
        v = -3.5 * k or 0.0
        s.append(r"\draw[grad] (%s,-.08) -- (%s,.08);" % (f(Xd(v)), f(Xd(v))))
        if k % 2 == 0:
            s.append(r"\node[gradTexte] at (%s,-.16) {$%s$};" % (f(Xd(v)), nb(v)))
    for k in range(8):
        a, b = -3.5 * k, -3.5 * (k + 1)
        s.append(r"\draw[otGreenDark,line width=.8pt,-{Stealth[length=1.8mm]}] (%s,.08) .. controls (%s,.45) and (%s,.45) .. (%s,.08);"
                 % (f(Xd(a)), f(Xd(a) - .1), f(Xd(b) + .1), f(Xd(b))))
        s.append(etiq((Xd(a) + Xd(b)) / 2, .4, r"$%d$" % (k + 1), VERT, "south", "petit"))
    s += [point(Xd(0), 0, "otNavy", 2.6), point(Xd(-28), 0, VERT, 2.8)]
    s.append(notes(-.2, -.75, [(r"$8$ bonds de $-3{,}5$ cm, de $0$ à $-28$", "noteN"),
                               (r"$(-28) : (-3{,}5) = 8$ : même signe, positif", "noteV")]))
    DONNEES["x4"] = {"bonds": 8, "pas": -3.5}
    return tz(*s)


FIGURES["x4_corrige"] = f_x4()

FIGURES["x5_corrige"] = pile([r"$-1 + 3 \times (-4) + 2 \times 5$", r"$-1 + (-12) + 10$", r"$-13 + 10$", r"$-3$"],
                             [r"les $\times$ d'abord", r"de gauche à droite", r"signes contraires"])
FIGURES["x6_corrige"] = pile([r"$\dfrac{(-7) + (-9) + 4 + (-12) + 5}{5}$", r"$\dfrac{-28 + 9}{5}$", r"$\dfrac{-19}{5}$", r"$-3{,}8$"],
                             [r"numérateur d'abord", r"$-28 + 9 = -19$", r"signes contraires"], dy=1.35)


def f_x7():
    U = .22
    Xd = lambda v: U * (v + 8)
    niv = [X["n0"]] + soirs()
    s = [r"\draw[axe] (%s,0) -- (%s,0);" % (f(Xd(-8) - .1), f(Xd(20) + .35))]
    for v in range(-8, 21, 2):
        s.append(r"\draw[grad] (%s,-.08) -- (%s,.08);" % (f(Xd(v)), f(Xd(v))))
        if v % 6 == 0:
            s.append(r"\node[gradTexte] at (%s,-.16) {$%s$};" % (f(Xd(v)), nb(v)))
    for v in niv:
        c = VERT if v in (max(niv), min(niv)) else "otNavy"
        s.append(point(Xd(v), 0, c, 2.8))
        s.append(etiq(Xd(v), .3, r"$%s$" % nb(v), c, "south", "petit"))
    s.append(r"\draw[cote,otGreenDark] (%s,-.75) -- (%s,-.75);" % (f(Xd(min(niv))), f(Xd(max(niv)))))
    s.append(etiq((Xd(min(niv)) + Xd(max(niv))) / 2, -.83, r"écart : $18 - (-6) = 24$ cm", VERT, "north"))
    s.append(notes(-.2, -1.45, [(r"plus haut : $18$ cm (lundi matin)", "noteN"), (r"plus bas : $-6$ cm (jeudi soir)", "noteN")]))
    DONNEES["x7"] = {"niveaux": niv}
    return tz(*s)


FIGURES["x7_corrige"] = f_x7()


def f_x8():
    U = .3
    c, Y = vaxe(-3, 12, 1, U, pas_lab=3, titre="niveau (cm)")
    s = [c, r"\draw[otNavy,line width=1.4pt] (.1,%s) -- (1.6,%s);" % (f(Y(0)), f(Y(0))),
         etiq(1.65, Y(0) + .03, "marque", "otNavy", "south west", "petit"),
         fleche_v(.65, Y(-1), Y(10), VERT), etiq(.7, Y(4.5), r"$+11$", VERT, "west"),
         point(.65, Y(-1), "otNavy", 2.8), point(.65, Y(10), VERT, 3.0),
         etiq(.85, Y(-1) - .05, r"vendredi soir : $-1$ cm", "otNavy", "north west"), etiq(.85, Y(10), r"objectif : $10$ cm", VERT)]
    s.append(notes(-.5, Y(-3) - .35, [(r"variation $=$ valeur finale $-$ valeur initiale", "noteN"), (r"$10 - (-1) = 10 + 1 = 11$ cm", "noteV")]))
    return tz(*s)


FIGURES["x8_corrige"] = f_x8()
