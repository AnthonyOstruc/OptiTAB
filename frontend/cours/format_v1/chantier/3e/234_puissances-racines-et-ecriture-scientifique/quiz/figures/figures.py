# -*- coding: utf-8 -*-
r"""Figures du quiz « Puissances, racines et écriture scientifique » (3e, notion 234).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : bleu marine = données, orange = seconde donnée,
vert foncé = éléments de réponse (corrigés seulement). Aucune figure d'énoncé : chaque question se lit sans
schéma, et un schéma d'énoncé donnerait la réponse. Largeur ≤ 6,5 cm ; remplissages clairs là où un nombre
est écrit dans une case (texte lisible, aucun trait dessous).
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig234_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, sauts = _cours.f, _cours.sauts

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  petit/.style={font=\otRegular\fontsize{9}{10}\selectfont},
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteG/.style={text=otMuted,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  cadreV/.style={draw=otGreenDark,line width=1pt,rounded corners=3pt,text=otGreenDark,inner sep=4pt,align=center},
  cadreN/.style={draw=otNavy,line width=.8pt,rounded corners=3pt,text=otNavy,inner sep=4pt,align=center},
  cadreO/.style={draw=otOrange!85!black,line width=.8pt,rounded corners=3pt,text=otOrange!85!black,inner sep=4pt,align=center},
  flecheG/.style={otMuted,line width=.8pt,-{Stealth[length=2.2mm]}},
  accol/.style={otMuted,line width=.6pt,decorate,decoration={brace,amplitude=4pt}},
  accolV/.style={accol,otGreenDark,line width=.8pt},
  accolN/.style={accol,otNavy,line width=.7pt},
  accolO/.style={accol,otOrange!85!black,line width=.7pt},
}
"""

ORANGE = "otOrange!85!black"
# remplissages clairs : un nombre peut être écrit dans la case
FB, FO, FV = "otNavy!22", "otOrange!40", "otGreen!35"
FIGURES = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py


def tz(*corps):
    return "\n".join([r"\begin{tikzpicture}", *[c for c in corps if c], r"\end{tikzpicture}"])


def bande(x, y, w, h, n, couleurs, epais=()):
    """Barre de n cases égales : remplissages, séparations fines (épaisses aux rangs « epais »), contour."""
    d = w / n
    s = []
    for i, c in enumerate(couleurs):
        if c:
            s.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (c, f(x + i * d), f(y), f(x + (i + 1) * d), f(y + h)))
    for i in range(1, n):
        st = "otNavy,line width=.8pt" if i in epais else "otNavy!55,line width=.35pt"
        s.append(r"\draw[%s] (%s,%s) -- (%s,%s);" % (st, f(x + i * d), f(y), f(x + i * d), f(y + h)))
    s.append(r"\draw[otNavy,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (f(x), f(y), f(x + w), f(y + h)))
    return "\n".join(s)


def dans(x, y, w, n, h, textes, coul="otInk", style="petit"):
    """Textes au centre des cases d'une barre."""
    d = w / n
    return "\n".join(r"\node[%s,text=%s] at (%s,%s) {%s};" % (style, coul, f(x + (i + .5) * d), f(y + h / 2), t)
                     for i, t in enumerate(textes) if t)


def acc_dessus(x0, x1, y, txt, coul="otInk", st="accol", dy=.1):
    return (r"\draw[%s] (%s,%s) -- (%s,%s);" % (st, f(x0), f(y + dy), f(x1), f(y + dy)) + "\n"
            + r"\node[anchor=south,text=%s,align=center] at (%s,%s) {%s};" % (coul, f((x0 + x1) / 2), f(y + dy + .2), txt))


def acc_dessous(x0, x1, y, txt, coul="otInk", st="accol", dy=.1):
    return (r"\draw[%s] (%s,%s) -- (%s,%s);" % (st, f(x1), f(y - dy), f(x0), f(y - dy)) + "\n"
            + r"\node[anchor=north,text=%s,align=center] at (%s,%s) {%s};" % (coul, f((x0 + x1) / 2), f(y - dy - .2), txt))


def notes(x, y, lignes, dy=.5):
    """lignes : (texte, style) l'une sous l'autre."""
    return "\n".join(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes))


def centre(x, y, lignes, dy=.5):
    """lignes : (texte, couleur), centrées sur x, l'une sous l'autre."""
    return "\n".join(r"\node[anchor=north,text=%s] at (%s,%s) {%s};" % (c, f(x), f(y - dy * i), t) for i, (t, c) in enumerate(lignes))


def carre_aire(c, aire, cote, x=0.0, y=0.0):
    """Carré de côté c (dessin) : aire au centre sur fond bleu pâle, cote verte dessous."""
    return "\n".join([
        r"\draw[otNavy,line width=.9pt,fill=otSky] (%s,%s) rectangle (%s,%s);" % (f(x), f(y), f(x + c), f(y + c)),
        r"\node[text=otNavy,align=center] at (%s,%s) {%s};" % (f(x + c / 2), f(y + c / 2), aire),
        r"\draw[otMuted!70,line width=.4pt] (%s,%s) -- (%s,%s) (%s,%s) -- (%s,%s);"
        % (f(x), f(y - .05), f(x), f(y - .55), f(x + c), f(y - .05), f(x + c), f(y - .55)),
        r"\draw[cote,otGreenDark] (%s,%s) -- (%s,%s);" % (f(x), f(y - .4), f(x + c), f(y - .4)),
        r"\node[coteTexte,text=otGreenDark] at (%s,%s) {%s};" % (f(x + c / 2), f(y - .4), cote)])


def regroupe(haut, gauche, droite, bas, dx=1.6, yb=-3.6):
    """Produit a × 10^n : les nombres d'un côté, les puissances de 10 de l'autre, puis le résultat."""
    return tz(r"\node[text=otInk] (h) at (0,0) {%s};" % haut,
              r"\node[cadreN] (g) at (%s,-1.55) {%s};" % (f(-dx), gauche),
              r"\node[cadreO] (d) at (%s,-1.55) {%s};" % (f(dx), droite),
              r"\node[cadreV] (b) at (0,%s) {%s};" % (f(yb), bas),
              r"\draw[flecheG] (h.south) -- (g.north);",
              r"\draw[flecheG] (h.south) -- (d.north);",
              r"\draw[flecheG] (g.south) -- (b.north);",
              r"\draw[flecheG] (d.south) -- (b.north);")


def droite(X, v0, v1, y, graduations, fleche_fin):
    """Droite graduée horizontale : X(v) donne l'abscisse ; graduations : [(valeur, étiquette)]."""
    s = [r"\draw[axe] (%s,%s) -- (%s,%s);" % (f(X(v0)), f(y), f(fleche_fin), f(y))]
    for v, lab in graduations:
        s.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(X(v)), f(y - .08), f(X(v)), f(y + .08)))
        if lab:
            s.append(r"\node[gradTexte] at (%s,%s) {%s};" % (f(X(v)), f(y - .2), lab))
    return "\n".join(s)


def tableau(cx, larg, entetes, lignes, hauteurs, vert=(2,)):
    """Tableau sans cadre : en-têtes gris, filet, lignes séparées par des filets clairs ; colonnes « vert » en vert."""
    s = [r"\node[petit,text=otMuted,align=center] at (%s,0) {%s};" % (f(x), t) for x, t in zip(cx, entetes)]
    y = -.35
    s.append(r"\draw[otRule,line width=.6pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    for k, (ligne, h) in enumerate(zip(lignes, hauteurs)):
        for j, (x, t) in enumerate(zip(cx, ligne)):
            c = "otGreenDark" if j in vert else ("otInk" if j == 0 else "otNavy")
            s.append(r"\node[text=%s] at (%s,%s) {%s};" % (c, f(x), f(y - h / 2), t))
        y -= h
        if k < len(lignes) - 1:
            s.append(r"\draw[otRule,line width=.4pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    return s, y


# ====================================================================== épreuve : une centrale solaire
def f_x1():
    w, n = 6.3, 14
    d = w / n
    s = [bande(0, 0, w, .6, n, [FB] * 7 + [FO] * 7, epais=(7,)), dans(0, 0, w, n, .6, ["$2$"] * n)]
    s.append(acc_dessus(0, 7 * d, .6, r"rangées : $2^7$", "otNavy", "accolN"))
    s.append(acc_dessus(7 * d, w, .6, r"par rangée : $2^7$", ORANGE, "accolO"))
    s.append(acc_dessous(0, w, 0, r"$7 + 7 = 14$ facteurs égaux à $2$", "otGreenDark", "accolV"))
    s.append(notes(0, -1.05, [(r"$2^7 \times 2^7 = 2^{14} = 16\,384$ panneaux", "noteV")]))
    DONNEES["x1"] = {"cases": n, "groupes": (7, 7), "base": 2, "total": 16384}
    return tz(*s)


FIGURES["x1_corrige"] = f_x1()


def f_x2():
    s = [carre_aire(2.6, r"aire\\$168\,100$ m²", r"$410$ m")]
    s.append(notes(3.0, 2.45, [(r"côté $= \sqrt{168\,100}$", "noteN"), (r"$= 410$ m", "noteV"),
                               (r"car $410^2 = 168\,100$", "noteV"), (r"et $410 \ge 0$", "noteG")], dy=.55))
    DONNEES["x2"] = {"aire": 168100, "cote": 410}
    return tz(*s)


FIGURES["x2_corrige"] = f_x2()


def f_x3():
    s = [carre_aire(2.2, r"aire\\$3{,}24$ m²", r"$1{,}8$ m")]
    s.append(notes(2.65, 2.15, [(r"côté $= \sqrt{3{,}24}$", "noteN"), (r"$= 1{,}8$ m", "noteV"),
                                (r"car $1{,}8^2 = 3{,}24$", "noteV"), (r"(comme $18^2 = 324$)", "noteG")], dy=.55))
    DONNEES["x3"] = {"aire": "3.24", "cote": "1.8"}
    return tz(*s)


FIGURES["x3_corrige"] = f_x3()


def f_x4():
    w = .42
    s = sauts(list("10649600"), 8, 2, r"$\div 10^6$ : $6$ rangs vers la gauche", r"$10\,649\,600$ W $= 10{,}6496$ MW", w=w)
    s.append(centre(4 * w, -.85, [(r"($1$ MW $= 10^6$ W)", "otMuted"), (r"au dixième : $10{,}6496 \approx 10{,}6$ MW", "otGreenDark")], dy=.55))
    DONNEES["x4"] = {"chiffres": "10649600", "depart": 8, "arrivee": 2}
    return tz(*s)


FIGURES["x4_corrige"] = f_x4()

FIGURES["x5_corrige"] = regroupe(r"$(1{,}6384 \times 10^4) \times (6{,}5 \times 10^2)$",
                                 r"nombres :\\$1{,}6384 \times 6{,}5$\\$= 10{,}6496$",
                                 r"puissances :\\$10^4 \times 10^2$\\$= 10^{4 + 2} = 10^6$",
                                 r"$10{,}6496 \times 10^6$\\$= 1{,}06496 \times 10^1 \times 10^6$\\$= 1{,}06496 \times 10^7$ W")
FIGURES["x6_corrige"] = regroupe(r"$(1{,}06496 \times 10^7) \times (1{,}3 \times 10^3)$",
                                 r"nombres :\\$1{,}06496 \times 1{,}3$\\$= 1{,}384\,448$",
                                 r"puissances :\\$10^7 \times 10^3$\\$= 10^{7 + 3} = 10^{10}$",
                                 r"$1{,}384\,448 \times 10^{10} \approx 1{,}4 \times 10^{10}$ Wh\\$= 14 \times 10^9$ Wh $= 14$ GWh")
DONNEES["x5"] = {"a": ("1.6384", "6.5"), "n": (4, 2)}
DONNEES["x6"] = {"a": ("1.06496", "1.3"), "n": (7, 3)}


def f_x7():
    s = [notes(0, 0, [(r"$160$ µm $= 160 \times 10^{-6}$ m", "noteN"),
                      (r"$= 1{,}6 \times 10^2 \times 10^{-6}$ m", "noteN"),
                      (r"$= 1{,}6 \times 10^{-4}$ m", "noteV"),
                      (r"$160$ µm $= 0{,}16$ mm", "noteV")], dy=.55)]
    x0, x1, y0, y1, n = 4.45, 5.05, -2.2, .05, 15
    s.append(r"\fill[otNavy!22] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
    for k in range(1, n):
        y = y0 + k * (y1 - y0) / n
        s.append(r"\draw[otNavy!55,line width=.35pt] (%s,%s) -- (%s,%s);" % (f(x0), f(y), f(x1), f(y)))
    s.append(r"\draw[otNavy,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
    s.append(r"\node[anchor=south,text=otNavy] at (%s,%s) {$2\,500$ cellules};" % (f((x0 + x1) / 2), f(y1 + .12)))
    s.append(r"\draw[otMuted!70,line width=.4pt] (%s,%s) -- (%s,%s) (%s,%s) -- (%s,%s);"
             % (f(x1 + .05), f(y0), f(x1 + .45), f(y0), f(x1 + .05), f(y1), f(x1 + .45), f(y1)))
    s.append(r"\draw[cote,otGreenDark] (%s,%s) -- (%s,%s);" % (f(x1 + .3), f(y0), f(x1 + .3), f(y1)))
    s.append(r"\node[anchor=west,text=otGreenDark] at (%s,%s) {$0{,}4$ m};" % (f(x1 + .4), f((y0 + y1) / 2)))
    s.append(notes(0, -2.5, [(r"$2\,500 \times 1{,}6 \times 10^{-4} = 0{,}4$ m", "noteV")]))
    DONNEES["x7"] = {"um": 160, "nb": 2500, "pile": "0.4"}
    return tz(*s)


FIGURES["x7_corrige"] = f_x7()


def f_x8():
    s = [carre_aire(2.0, r"aire\\$55$ m²", r"$\sqrt{55}$ m")]
    s.append(notes(2.5, 1.95, [(r"$7^2 = 49$ et $8^2 = 64$", "noteN"), (r"$49 < 55 < 64$", "noteN"),
                               (r"donc $7 < \sqrt{55} < 8$", "noteV")], dy=.6))
    U, y = 1.7, -1.6
    X = lambda v: .4 + (v - 6) * U
    s.append(droite(X, 5.8, 9, y, [(v, "$%d$" % v) for v in range(6, 10)], X(9) + .35))
    s.append(r"\draw[bande,otOrange] (%s,%s) -- (%s,%s);" % (f(X(7)), f(y), f(X(8)), f(y)))
    r = math.sqrt(55)
    s.append(r"\fill[otGreenDark] (%s,%s) circle (2.4pt);" % (f(X(r)), f(y)))
    s.append(r"\node[anchor=south,text=otGreenDark] at (%s,%s) {$\sqrt{55} \approx 7{,}42$};" % (f(X(r)), f(y + .15)))
    s.append(notes(0, -2.3, [(r"$x^2 = 55$ : $x = \sqrt{55}$ ou $x = -\sqrt{55}$", "noteG"),
                             (r"une longueur est positive : côté $\sqrt{55}$ m", "noteV")], dy=.55))
    DONNEES["x8"] = {"aire": 55, "encadrement": (7, 8), "U": U}
    return tz(*s)


FIGURES["x8_corrige"] = f_x8()


# ====================================================================== quiz 1 : puissances d'un nombre
def f_a1():
    w, g = .75, .5
    s = _cours._facteurs(3, "-4", r"$(-4)^3$ : $3$ facteurs égaux à $-4$", w=w, g=g)
    s.append(acc_dessous(0, 2 * w + g, 0, r"$(-4) \times (-4) = 16$", "otInk"))
    s.append(notes(-.4, -1.05, [(r"$16 \times (-4) = -64$", "noteV"), (r"exposant $3$ impair : résultat négatif", "noteG")], dy=.55))
    DONNEES["a1"] = {"base": -4, "n": 3}
    return tz(*s)


FIGURES["a1_corrige"] = f_a1()


def f_a2():
    s = [r"\node[cadreN] (a) at (.95,0) {$6^2 = 36$};",
         r"\node[cadreV] (b) at (4.55,0) {$6^{-2} = \dfrac{1}{36}$};",
         r"\draw[flecheG] (a) -- (b);",
         r"\node[anchor=south,text=%s] at (2.7,.1) {inverse};" % ORANGE]
    s.append(notes(0, -.95, [(r"$6^{-2} = \dfrac{1}{6^2}$ : l'inverse de $6^2$", "noteN"),
                             (r"$\dfrac{1}{36} > 0$ : rien à voir avec $-36$", "noteG")], dy=.85))
    DONNEES["a2"] = {"base": 6, "n": -2}
    return tz(*s)


FIGURES["a2_corrige"] = f_a2()


def f_a3():
    U = .52
    X = lambda v: (v + 1.6) * U
    y0 = .12
    s = [droite(X, -1.6, 9.6, 0, [(v, "$%d$" % v) for v in range(-1, 10)], X(9.6) + .25)]

    def arc(a, b, coul, lab):
        d = abs(X(a) - X(b))
        h = .75 * .3915 * d * math.sin(math.radians(60))
        return (r"\draw[%s,line width=.8pt,-{Stealth[length=1.8mm]}] (%s,%s) to[out=120,in=60] (%s,%s);" % (coul, f(X(a)), f(y0), f(X(b)), f(y0))
                + "\n" + r"\node[anchor=south,text=%s] at (%s,%s) {%s};" % (coul, f((X(a) + X(b)) / 2), f(y0 + h + .1), lab))

    s.append(arc(9, 5, ORANGE, r"$+(-4)$"))
    s.append(arc(5, -1, "otGreenDark", r"$-6$"))
    for v, c in ((9, "otNavy"), (5, ORANGE), (-1, "otGreenDark")):
        s.append(r"\fill[%s] (%s,0) circle (2.4pt);" % (c, f(X(v))))
    s.append(notes(0, -.75, [(r"produit : $9 + (-4) = 5$", "noteO"), (r"quotient : $5 - 6 = -1$", "noteV"),
                             (r"$B = 7^{-1}$, donc $n = -1$", "noteV")], dy=.55))
    DONNEES["a3"] = {"etapes": (9, 5, -1)}
    return tz(*s)


FIGURES["a3_corrige"] = f_a3()


def f_a4():
    s, y = tableau((.6, 2.95, 5.6), 6.3, ("puissance", "calcul", "valeur"),
                   [(r"$4^{-1}$", r"$\dfrac{1}{4^1}$", r"$\dfrac{1}{4}$"),
                    (r"$(-3)^3$", r"$(-3) \times (-3) \times (-3)$", r"$-27$"),
                    (r"$-2^4$", r"$-(2 \times 2 \times 2 \times 2)$", r"$-16$"),
                    (r"$8^0$", r"par convention", r"$1$")], (1.15, .75, .75, .75))
    s.append(notes(0, y - .2, [(r"$-2^4$ : l'exposant ne porte que sur $2$", "noteG")]))
    DONNEES["a4"] = {"valeurs": ("1/4", -27, -16, 1)}
    return tz(*s)


FIGURES["a4_corrige"] = f_a4()


def f_a5():
    w, n = 6.24, 13
    d = w / n
    s = [bande(0, 0, w, .6, n, [FB] * 9 + [FO] * 4, epais=(9,)), dans(0, 0, w, n, .6, ["$6$"] * n)]
    s.append(acc_dessus(0, 9 * d, .6, r"$6^9$", "otNavy", "accolN"))
    s.append(acc_dessus(9 * d, w, .6, r"$6^4$", ORANGE, "accolO"))
    s.append(acc_dessous(0, w, 0, r"$9 + 4 = 13$ facteurs : $6^9 \times 6^4 = 6^{13}$", "otGreenDark", "accolV"))
    s.append(notes(0, -1.05, [(r"$(6^9)^4 = 6^{9 \times 4} = 6^{36}$", "noteV")]))
    s.append(notes(0, -1.65, [(r"$\dfrac{6^9}{6^4} = 6^{9 - 4} = 6^5$", "noteV")]))
    s.append(notes(0, -2.75, [(r"$6^9 + 6^4$ : aucune règle, ce n'est pas $6^{13}$", "noteG")]))
    DONNEES["a5"] = {"cases": n, "groupes": (9, 4)}
    return tz(*s)


FIGURES["a5_corrige"] = f_a5()


# ====================================================================== quiz 2 : puissances de 10, notation scientifique
def f_b1():
    U = 1.8
    X = lambda n: .3 + (n + 9) * U
    s = [droite(X, -9.15, -6, 0, [(n, "$10^{%d}$" % n) for n in range(-9, -5)], X(-6) + .4)]
    s.append(r"\node[anchor=south west,text=otMuted] at (0,.75) {épaisseurs en mètres};")
    e = math.log10(1.7e-7)
    s.append(r"\fill[otGreenDark] (%s,0) circle (2.4pt);" % f(X(e)))
    s.append(r"\node[anchor=south,text=otGreenDark] at (%s,.15) {$1{,}7 \times 10^{-7}$};" % f(X(e)))
    s.append(notes(0, -.75, [(r"$170$ nm $= 170 \times 10^{-9}$ m", "noteN"),
                             (r"$= 1{,}7 \times 10^2 \times 10^{-9}$ m", "noteN"),
                             (r"$= 1{,}7 \times 10^{2 + (-9)}$ m $= 1{,}7 \times 10^{-7}$ m", "noteV")], dy=.55))
    DONNEES["b1"] = {"nm": 170, "U": U, "e": e}
    return tz(*s)


FIGURES["b1_corrige"] = f_b1()


def f_b2():
    w = .42
    s = sauts(list("35000"), 5, 1, r"$4$ rangs vers la gauche", r"$35\,000 = 3{,}5 \times 10^4$", w=w)
    s.append(centre(2.5 * w, -.85, [(r"$1 \le 3{,}5 < 10$ : notation scientifique", "otGreenDark"),
                                    (r"$0{,}35 < 1$ : $0{,}35 \times 10^5$ n'en est pas une", "otMuted")], dy=.55))
    DONNEES["b2"] = {"chiffres": "35000", "depart": 5, "arrivee": 1}
    return tz(*s)


FIGURES["b2_corrige"] = f_b2()

FIGURES["b3_corrige"] = regroupe(r"$(6 \times 10^{-3}) \times (7 \times 10^9)$",
                                 r"nombres :\\$6 \times 7 = 42$",
                                 r"puissances :\\$10^{-3} \times 10^9$\\$= 10^{-3 + 9} = 10^6$",
                                 r"$42 \times 10^6 = 4{,}2 \times 10^1 \times 10^6$\\$= 4{,}2 \times 10^7$, donc $n = 7$", yb=-3.4)
DONNEES["b3"] = {"a": (6, 7), "n": (-3, 9)}


def f_b4():
    w = .42
    s = sauts(list("000048"), 1, 5, r"$4$ rangs vers la droite", r"$0{,}000\,48 = 4{,}8 \times 10^{-4}$\\{\small nombre $< 1$ : exposant négatif}", w=w)
    s.append(centre(3 * w, -1.45, [(r"contrôle : $4{,}8 \div 10\,000 = 0{,}000\,48$", "otGreenDark")]))
    DONNEES["b4"] = {"chiffres": "000048", "depart": 1, "arrivee": 5}
    return tz(*s)


FIGURES["b4_corrige"] = f_b4()


def f_b5():
    noms = [("µ", "-6"), ("m", "-3"), ("unité", "0"), ("k", "3"), ("M", "6"), ("G", "9")]
    pas = 1.08
    s = []
    for i, (nom, e) in enumerate(noms):
        c = "otGreenDark" if nom in ("µ", "m", "G") else "otNavy"
        s.append(r"\node[draw=%s,line width=.7pt,rounded corners=3pt,inner sep=2pt,minimum width=.95cm,minimum height=1cm,align=center,text=%s] (p%d) at (%s,0) {%s\\[1pt]$10^{%s}$};"
                 % (c, c, i, f(i * pas), nom, e))
    for i in range(len(noms) - 1):
        s.append(r"\draw[%s,line width=.6pt,-{Stealth[length=1.5mm]}] (p%d.north) to[bend left=50] (p%d.north);" % (ORANGE, i, i + 1))
        s.append(r"\node[anchor=south,text=%s,font=\otRegular\fontsize{8}{9}\selectfont] at (%s,.82) {$\times 10^3$};" % (ORANGE, f((i + .5) * pas)))
    s.append(notes(-.46, -.75, [(r"$3$ GW $= 3 \times 10^9$ W", "noteV"),
                                (r"$2$ µs $= 2 \times 10^{-6}$ s", "noteV"),
                                (r"$46$ mm $= 46 \times 10^{-3}$ m $= 4{,}6 \times 10^{-2}$ m", "noteV"),
                                (r"$10^4 \times 10^{-7} = 10^{4 + (-7)} = 10^{-3}$", "noteV"),
                                (r"$10^{-6} = 0{,}000\,001$ : $5$ zéros après la virgule", "noteV")], dy=.55))
    DONNEES["b5"] = {"prefixes": [(nom, int(e)) for nom, e in noms]}
    return tz(*s)


FIGURES["b5_corrige"] = f_b5()


# ====================================================================== quiz 3 : racine carrée
def f_c1():
    n, k, L = 10, 8, 2.4
    c = L / n
    s = [r"\fill[otGreen!35] (0,0) rectangle (%s,%s);" % (f(k * c), f(k * c)),
         r"\draw[otNavy!30,line width=.3pt] (0,0) grid[step=%s] (%s,%s);" % (f(c), f(L), f(L)),
         r"\draw[otNavy,line width=.9pt] (0,0) rectangle (%s,%s);" % (f(L), f(L)),
         r"\draw[otGreenDark,line width=1.1pt] (0,0) rectangle (%s,%s);" % (f(k * c), f(k * c)),
         r"\draw[cote] (0,-.35) -- (%s,-.35);" % f(L),
         r"\node[coteTexte] at (%s,-.35) {côté $1$};" % f(L / 2),
         r"\draw[cote,otGreenDark] (-.4,0) -- (-.4,%s);" % f(k * c),
         r"\node[coteTexte,text=otGreenDark] at (-.4,%s) {$0{,}8$};" % f(k * c / 2),
         notes(L + .35, L - .05, [(r"$64$ cases sur $100$", "noteN"), (r"$0{,}8^2 = 0{,}64$", "noteV"),
                                  (r"donc $\sqrt{0{,}64} = 0{,}8$", "noteV")], dy=.6)]
    DONNEES["c1"] = {"n": n, "k": k}
    return tz(*s)


FIGURES["c1_corrige"] = f_c1()


def f_c2():
    U = .12
    X = lambda v: .2 + (v + 24) * U
    s = [droite(X, -24, 24, 0, [(v, "$%d$" % v) for v in (-20, -10, 0, 10, 20)], X(24) + .3)]
    s.append(r"\draw[bande,otGreen!85] (%s,0) -- (%s,0);" % (f(X(0)), f(X(24))))
    s.append(r"\node[anchor=south,text=otGreenDark] at (%s,.2) {les carrés : $x^2 \ge 0$};" % f(X(12)))
    s.append(r"\fill[%s] (%s,0) circle (2.6pt);" % (ORANGE, f(X(-20))))
    s.append(r"\node[anchor=south,text=%s] at (%s,.2) {pas un carré};" % (ORANGE, f(X(-20))))
    s.append(notes(0, -.75, [(r"$(+) \times (+) = (+)$ et $(-) \times (-) = (+)$", "noteG"),
                             (r"aucun nombre n'a pour carré $-20$ :", "noteV"),
                             (r"$x^2 = -20$ n'a aucune solution", "noteV")], dy=.55))
    DONNEES["c2"] = {"a": -20}
    return tz(*s)


FIGURES["c2_corrige"] = f_c2()


def f_c3():
    U = 50
    X = lambda v: 1.0 + (v - 7.6) * U
    r = math.sqrt(59)
    s = [droite(X, 7.588, 7.7, 0, [(7.6, "$7{,}6$"), (7.65, "$7{,}65$"), (7.7, "$7{,}7$")], X(7.7) + .35)]
    s.append(r"\draw[bande,otGreen!85] (%s,0) -- (%s,0);" % (f(X(7.65)), f(X(7.7))))
    for v, t in ((7.6, "$57{,}76$"), (7.65, "$58{,}5225$"), (7.7, "$59{,}29$")):
        s.append(r"\node[anchor=south,text=otNavy] at (%s,.2) {%s};" % (f(X(v)), t))
    s.append(r"\node[anchor=south,text=otGreenDark] at (%s,.2) {$59$};" % f(X(r)))
    s.append(r"\fill[otGreenDark] (%s,0) circle (2.4pt);" % f(X(r)))
    s.append(r"\node[gradTexte,text=otGreenDark] at (%s,-.2) {$\sqrt{59}$};" % f(X(r)))
    s.append(r"\node[petit,anchor=east,text=otMuted] at (.3,.42) {$x^2$};")
    s.append(r"\node[petit,anchor=east,text=otMuted] at (.3,-.38) {$x$};")
    s.append(notes(-.3, -.85, [(r"$7{,}6^2 = 57{,}76 < 59 < 59{,}29 = 7{,}7^2$", "noteN"),
                               (r"$7{,}65^2 = 58{,}5225 < 59$ : $\sqrt{59} > 7{,}65$", "noteV"),
                               (r"arrondi au dixième : $7{,}7$ dm", "noteV")], dy=.55))
    DONNEES["c3"] = {"U": U, "N": 59}
    return tz(*s)


FIGURES["c3_corrige"] = f_c3()


def f_c4():
    s, y = tableau((.65, 3.05, 5.65), 6.3, ("expression", "car", "valeur"),
                   [(r"$\sqrt{0{,}49}$", r"$0{,}7^2 = 0{,}49$", r"$0{,}7$"),
                    (r"$\sqrt{\dfrac{25}{36}}$", r"$\left(\dfrac{5}{6}\right)^2 = \dfrac{25}{36}$", r"$\dfrac{5}{6}$"),
                    (r"$\left(\sqrt{13}\right)^2$", r"par définition", r"$13$"),
                    (r"$\sqrt{(-6)^2}$", r"$\sqrt{36}$, et $6 \ge 0$", r"$6$")], (.75, 1.3, .85, .8))
    DONNEES["c4"] = {"valeurs": ("0.7", "5/6", 13, 6)}
    return tz(*s)


FIGURES["c4_corrige"] = f_c4()


def f_c5():
    k = .27
    B, C = (8 * k, 0), (0, 6 * k)
    s = [r"\fill[otSky] (0,0) -- (%s,0) -- (0,%s) -- cycle;" % (f(B[0]), f(C[1])),
         r"\draw[geoTrait] (0,%s) -- (0,0) -- (%s,0);" % (f(C[1]), f(B[0])),
         r"\draw[otGreenDark,line width=1.2pt] (%s,0) -- (0,%s);" % (f(B[0]), f(C[1])),
         r"\draw[otNavy,line width=.5pt] (.2,0) -- (.2,.2) -- (0,.2);",
         r"\node[anchor=north,text=otNavy] at (%s,-.05) {$8$};" % f(B[0] / 2),
         r"\node[anchor=east,text=otNavy] at (-.05,%s) {$6$};" % f(C[1] / 2),
         r"\node[anchor=south west,text=otGreenDark] at (%s,%s) {$10$};" % (f(B[0] / 2 + .05), f(C[1] / 2 + .05))]
    s.append(notes(2.85, 1.75, [(r"$\sqrt{36 + 64} = \sqrt{100}$", "noteN"), (r"$= 10$", "noteV"),
                                (r"$6 + 8 = 14 \neq 10$", "noteG")], dy=.6))
    U, y = 1.7, -1.35
    X = lambda v: .4 + (v - 7) * U
    s.append(droite(X, 6.8, 10, y, [(v, "$%d$" % v) for v in range(7, 11)], X(10) + .35))
    s.append(r"\draw[bande,otOrange] (%s,%s) -- (%s,%s);" % (f(X(8)), f(y), f(X(9)), f(y)))
    r = math.sqrt(75)
    s.append(r"\fill[otGreenDark] (%s,%s) circle (2.4pt);" % (f(X(r)), f(y)))
    s.append(r"\node[anchor=south,text=otGreenDark] at (%s,%s) {$\sqrt{75} \approx 8{,}7$};" % (f(X(r)), f(y + .15)))
    s.append(notes(0, y - .7, [(r"$64 < 75 < 81$, donc $8 < \sqrt{75} < 9$", "noteV"),
                               (r"$\sqrt{-75}$ n'existe pas : $-75 < 0$", "noteG")], dy=.55))
    DONNEES["c5"] = {"triangle": (6, 8, 10), "k": k, "U": U}
    return tz(*s)


FIGURES["c5_corrige"] = f_c5()

TOLERE = {
    "x2_corrige": "aire écrite au centre du carré, sur son fond bleu pâle : aucun trait sous le texte",
    "x3_corrige": "aire écrite au centre du carré, sur son fond bleu pâle : aucun trait sous le texte",
    "x8_corrige": "aire écrite au centre du carré, sur son fond bleu pâle : aucun trait sous le texte",
}
