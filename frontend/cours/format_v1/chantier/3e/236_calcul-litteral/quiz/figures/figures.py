# -*- coding: utf-8 -*-
r"""Figures du quiz « Calcul littéral » (3e, notion 236).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions et mêmes outils que le cours (../../figures/figures.py) : rectangles et carrés d'aires (cotes
au-dessus et à gauche), jetons colorés par type de terme (x² bleu, x orange, nombres vert), flèches de la
distributivité, calculs en colonne, programmes de calcul ; vert foncé = éléments de réponse (corrigés seulement).
Aucune figure d'énoncé : chaque question se lit sans schéma, et un schéma d'énoncé donnerait la réponse.
Largeur ≤ 6,5 cm.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig236_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, _quad, _jetons, programme, TYPES = _cours.f, _cours._quad, _cours._jetons, _cours.programme, _cours.TYPES

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  petit/.style={font=\otRegular\fontsize{9}{10}\selectfont},
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteG/.style={text=otMuted,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  fl/.style={otMuted,line width=.8pt,-{Stealth[length=2mm]}},
}
"""

ORANGE = "otOrange!85!black"
FIGURES = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py


def tz(*corps):
    return "\n".join([r"\begin{tikzpicture}", *[c for c in corps if c], r"\end{tikzpicture}"])


def notes(x, y, lignes, dy=.5):
    """lignes : (texte, style) l'une sous l'autre."""
    return "\n".join(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes))


def pile(etapes, ops=None, dy=1.3, x=0.0):
    """Calcul en colonne : boîtes reliées par des flèches, la dernière en vert ; ops (orange) à droite des flèches."""
    s = []
    for i, e in enumerate(etapes):
        c = "otGreenDark" if i == len(etapes) - 1 else "otNavy"
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=4pt,text=%s] (p%d) at (%s,%s) {%s};" % (c, c, i, f(x), f(-dy * i), e))
    for i in range(len(etapes) - 1):
        s.append(r"\draw[fl] (p%d.south) -- (p%d.north);" % (i, i + 1))
        if ops and ops[i]:
            s.append(r"\node[anchor=west,text=%s] at (%s,%s) {%s};" % (ORANGE, f(x + .2), f(-dy * i - dy / 2), ops[i]))
    return s


def tableau(cx, larg, entetes, lignes, hauteurs, couleurs):
    """Tableau sans cadre : en-têtes gris, filet, lignes séparées par des filets clairs ; couleurs[k][j] par case."""
    s = [r"\node[petit,text=otMuted,align=center] at (%s,0) {%s};" % (f(x), t) for x, t in zip(cx, entetes)]
    y = -.35
    s.append(r"\draw[otRule,line width=.6pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    for k, (ligne, h) in enumerate(zip(lignes, hauteurs)):
        for j, (x, t) in enumerate(zip(cx, ligne)):
            s.append(r"\node[text=%s] at (%s,%s) {%s};" % (couleurs[k][j], f(x), f(y - h / 2), t))
        y -= h
        if k < len(lignes) - 1:
            s.append(r"\draw[otRule,line width=.4pt] (0,%s) -- (%s,%s);" % (f(y), f(larg), f(y)))
    return s, y


def boite(x, y, lignes, coul, larg, nom):
    """Cadre arrondi de largeur fixe, lignes centrées (texte, couleur)."""
    corps = r"\\".join(r"\textcolor{%s}{%s}" % (c, t) for t, c in lignes)
    return (r"\node[draw=%s,line width=.8pt,rounded corners=4pt,inner sep=5pt,align=center,minimum width=%scm,anchor=north west] (%s) at (%s,%s) {%s};"
            % (coul, f(larg), nom, f(x), f(y), corps))


def cellules(x0, y0, cols, rows, coul, c=.3):
    """Rectangle de cols × rows cases de côté c ; coul(i, j) = (fond, bord) ou None (case non dessinée) ; i = ligne depuis le haut."""
    s = []
    for i in range(rows):
        for j in range(cols):
            cc = coul(i, j)
            if cc:
                s.append(r"\filldraw[fill=%s,draw=%s,line width=.5pt] (%s,%s) rectangle (%s,%s);"
                         % (cc[0], cc[1], f(x0 + j * c), f(y0 - (i + 1) * c), f(x0 + (j + 1) * c), f(y0 - i * c)))
    return s


# ====================================================================== épreuve : les programmes du club
FIGURES["x1_corrige"] = tz(*pile([r"$(x + 9)^2 - x^2$", r"$(-5 + 9)^2 - (-5)^2$", r"$4^2 - 25 = 16 - 25$", r"$-9$"],
                                 [r"$x$ remplacé par $(-5)$", r"puissances d'abord", r"puis la soustraction"]))
DONNEES["x1"] = {"x": -5, "valeurs": (4, 16, 25, -9)}


def f_x2():
    s = [r"\node[text=otInk] (k) at (0,0) {$9$};", r"\node[text=otInk] at (.32,0) {$($};",
         r"\node[text=otInk] (a) at (.85,0) {$2x$};", r"\node[text=otInk] at (1.38,0) {$+$};",
         r"\node[text=otInk] (b) at (1.85,0) {$9$};", r"\node[text=otInk] at (2.2,0) {$)$};",
         r"\draw[otNavy,line width=.7pt,-{Stealth[length=1.6mm]}] (k.north) .. controls (0,.75) and (.85,.75) .. (a.north);",
         r"\draw[%s,line width=.7pt,-{Stealth[length=1.6mm]}] (k.north) .. controls (0,1.25) and (1.85,1.25) .. (b.north);" % ORANGE,
         notes(-.2, -.45, [(r"$9 \times 2x = 18x$", "noteN"), (r"$9 \times 9 = 81$", "noteO"), (r"$9(2x + 9) = 18x + 81$", "noteV"),
                           (r"et non $18x + 9$", "noteO")], dy=.5)]
    DONNEES["x2"] = {"facteur": 9, "termes": ("2x", 9), "produits": ("18x", 81)}
    return tz(*s)


FIGURES["x2_corrige"] = f_x2()


def f_x3():
    X, N = 3.0, 1.35
    s = _quad(0, 0, [(X, r"$x$"), (N, r"$9$")], [(N, r"$9$"), (X, r"$x$")],
              [[r"$9x$", r"$81$"], [None, r"$9x$"]], [["otGreen!16", "otOrange!16"], ["white", "otGreen!16"]], "otGreenDark")
    s.append(r"\node[text=otMuted,align=center] at (%s,%s) {$x^2$\\retiré};" % (f(X / 2), f(X / 2)))
    s.append(notes(-.75, -.25, [(r"partie en couleur : $(x + 9)^2 - x^2$", "noteN"), (r"$= 9x + 9x + 81 = 18x + 81$", "noteV")], dy=.5))
    DONNEES["x3"] = {"b": 9, "cases": ("9x", "81", "9x")}
    return tz(*s)


FIGURES["x3_corrige"] = f_x3()


def f_x4():
    s = _quad(0, 0, [(2.2, r"$x$"), (2.8, r"$13$")], [(2.2, r"$x$"), (1.1, r"$5$")],
              [[r"$x^2$", r"$13x$"], [r"$5x$", r"$65$"]],
              [["otSky", "otOrange!16"], ["otGreen!16", "otSky!40!otOrange!14"]], "otGreenDark")
    s.append(notes(-.75, -.25, [(r"$x^2 + 13x + 5x + 65$", "noteN"), (r"$= x^2 + 18x + 65$", "noteV")], dy=.5))
    DONNEES["x4"] = {"facteurs": (5, 13), "cases": ("x^2", "13x", "5x", "65")}
    return tz(*s)


FIGURES["x4_corrige"] = f_x4()


def f_x5():
    xa, xb, dy = 0.0, 3.55, 1.3
    s = [r"\node[text=otNavy] at (%s,.75) {programme A};" % f(xa), r"\node[text=otNavy] at (%s,.75) {programme B};" % f(xb)]
    for i, (e, c) in enumerate(((r"$(x + 9)^2 - x^2$", "otNavy"), (r"$x^2 + 18x + 81 - x^2$", "otNavy"), (r"$18x + 81$", "otGreenDark"))):
        s.append(r"\node[draw=%s,line width=.8pt,rounded corners=3pt,inner sep=4pt,text=%s] (a%d) at (%s,%s) {%s};" % (c, c, i, f(xa), f(-dy * i), e))
    s.append(r"\draw[fl] (a0.south) -- (a1.north);")
    s.append(r"\node[anchor=west,text=%s] at (.2,%s) {développer};" % (ORANGE, f(-dy / 2)))
    s.append(r"\draw[fl] (a1.south) -- (a2.north);")
    s.append(r"\node[anchor=west,text=%s] at (.2,%s) {réduire};" % (ORANGE, f(-1.5 * dy)))
    s.append(r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=4pt,text=otNavy] (b0) at (%s,0) {$x \times 18 + 81$};" % f(xb))
    s.append(r"\node[draw=otGreenDark,line width=.8pt,rounded corners=3pt,inner sep=4pt,text=otGreenDark] (b1) at (%s,%s) {$18x + 81$};" % (f(xb), f(-2 * dy)))
    s.append(r"\draw[fl] (b0.south) -- (b1.north);")
    s.append(r"\node[text=otGreenDark,font=\large] at (%s,%s) {$=$};" % (f((xa + xb) / 2), f(-2 * dy)))
    s.append(notes(-1.8, -2 * dy - .55, [(r"nombre choisi : $x$ ; même résultat pour tout $x$", "noteV")]))
    DONNEES["x5"] = {"A": "(x + 9)^2 - x^2", "B": "18x + 81"}
    return tz(*s)


FIGURES["x5_corrige"] = f_x5()


def f_x6():
    s = _quad(0, 0, [(2.7, r"$2x$"), (1.5, r"$9$")], [(1.2, r"$9$")], [[r"$18x$", r"$81$"]], [["otSky", "otOrange!16"]], "otGreenDark")
    s.append(notes(-.75, -.25, [(r"$18x + 81 = 9(2x + 9)$", "noteV"), (r"$x^2 + 18x = x(x + 18)$", "noteV"),
                                (r"avec $a^2 - b^2$ :", "noteG"), (r"$(x + 9 - x)(x + 9 + x) = 9(2x + 9)$", "noteV"),
                                (r"$9(2x + 81) = 18x + 729$ : faux", "noteO")], dy=.5))
    DONNEES["x6"] = {"facteur": 9, "cotes": ("2x", 9), "aires": ("18x", 81)}
    return tz(*s)


FIGURES["x6_corrige"] = f_x6()

FIGURES["x7_corrige"] = tz(*(pile([r"$100^2 - 91^2$", r"$(100 - 91)(100 + 91)$", r"$9 \times 191$", r"$1\,719$"],
                                  [r"$a^2 - b^2 = (a - b)(a + b)$", r"on calcule", r"on multiplie"]) + [
    notes(-1.8, -3 * 1.3 - .45, [(r"contrôle avec B : $91 \times 18 + 81 = 1\,719$", "noteG")])]))
DONNEES["x7"] = {"a": 100, "b": 91, "produit": (9, 191), "resultat": 1719}


def f_x8():
    ns, vals = (-5, 0, 1, 2), (-9, 81, 99, 117)
    cx = (1.0, 2.55, 3.5, 4.45, 5.4)
    s, y = tableau(cx, 5.9, ("nombre", *[r"$%d$" % n for n in ns]), [(r"résultat de A", *[r"$%d$" % v for v in vals])], (.6,),
                   [("otInk", ORANGE, "otGreenDark", "otGreenDark", "otGreenDark")])
    s.append(notes(0, y - .2, [(r"$18n + 81 = 9(2n + 9)$ : multiple de $9$", "noteV"),
                               (r"$18n + 81 = 2(9n + 40) + 1$ : impair", "noteV"),
                               (r"$-9 < 0$ : pas toujours positif", "noteO")], dy=.5))
    DONNEES["x8"] = {"n": ns, "A": vals}
    return tz(*s)


FIGURES["x8_corrige"] = f_x8()

# ====================================================================== quiz 1 : expressions et développement
FIGURES["a1_corrige"] = tz(*pile([r"$4x^2 + 3x$", r"$4 \times (-4)^2 + 3 \times (-4)$", r"$4 \times 16 - 12$", r"$64 - 12 = 52$"],
                                 [r"$x$ remplacé par $(-4)$", r"puissance, puis produits", r"la somme"]))
DONNEES["a1"] = {"x": -4, "valeurs": (16, 64, -12, 52)}


def f_a2():
    x0 = 1.5
    s = [r"\node[anchor=east,text=otInk] at (%s,0) {$(3x - 8)$};" % f(x0 - .2),
         r"\node[anchor=east,text=otInk] at (%s,-1.5) {$-(3x - 8)$};" % f(x0 - .2)]
    s += _jetons([(r"$3x$", "x"), (r"$-8$", "n")], x0=x0, y=0)
    s += _jetons([(r"$-3x$", "x"), (r"$+8$", "n")], x0=x0, y=-1.5)
    for k in range(2):
        xc = x0 + k * 1.15 + .5
        s.append(r"\draw[fl] (%s,-.36) -- (%s,-1.14);" % (f(xc), f(xc)))
    s.append(r"\node[anchor=east,text=%s] at (%s,-.75) {$\times (-1)$};" % (ORANGE, f(x0 - .2)))
    s.append(notes(-.2, -2.05, [(r"$-(3x - 8) = -3x + 8$", "noteV"), (r"tous les signes changent", "noteV")], dy=.5))
    DONNEES["a2"] = {"avant": ("3x", -8), "apres": ("-3x", 8)}
    return tz(*s)


FIGURES["a2_corrige"] = f_a2()


def f_a3():
    termes = [(r"$5x^2$", "x2"), (r"$-2x$", "x"), (r"$+9$", "n"), (r"$-3x^2$", "x2"), (r"$+8x$", "x"), (r"$-4$", "n")]
    s = _jetons(termes, w=.9)
    for k, (t, ty) in enumerate(((r"$5x^2 - 3x^2 = 2x^2$", "x2"), (r"$-2x + 8x = 6x$", "x"), (r"$9 - 4 = 5$", "n"))):
        fond, bord = TYPES[ty]
        s.append(r"\node[draw=%s,fill=%s,line width=.8pt,rounded corners=3pt,text=%s,inner sep=4pt,anchor=west] at (0,%s) {%s};"
                 % (bord, fond, "otInk" if ty == "x2" else bord, f(-1.05 - .68 * k), t))
    s.append(notes(0, -2.85, [(r"$2x^2 + 6x + 5$ : le coefficient de $x$ est $6$", "noteV")]))
    DONNEES["a3"] = {"x2": (5, -3), "x": (-2, 8), "n": (9, -4)}
    return tz(*s)


FIGURES["a3_corrige"] = f_a3()


def f_a4():
    lignes = [(r"$4(2x - 7)$", r"$8x - 28$"), (r"$-5(x - 4)$", r"$-5x + 20$"), (r"$x(x - 5)$", r"$x^2 - 5x$"),
              (r"$(x + 3)(x - 6)$", r"$x^2 - 3x - 18$")]
    s, y = tableau((1.15, 4.2), 5.7, ("expression", "développée et réduite"), lignes, (.58,) * 4, [("otInk", "otGreenDark")] * 4)
    s.append(notes(0, y - .2, [(r"$-5 \times (-4) = +20$", "noteO"), (r"$(x + 3)(x - 6) = x^2 - 6x + 3x - 18$", "noteG")], dy=.5))
    DONNEES["a4"] = {"lignes": lignes}
    return tz(*s)


FIGURES["a4_corrige"] = f_a4()


def f_a5():
    xs = [.55, 1.45, 2.95, 3.85]
    s = [r"\node[text=otInk] at (0,0) {$($};", r"\node[text=otInk] at (2.0,0) {$)$};",
         r"\node[text=otInk] at (2.4,0) {$($};", r"\node[text=otInk] at (4.4,0) {$)$};"]
    for k, t in enumerate((r"$4x$", r"$-1$", r"$x$", r"$+3$")):
        s.append(r"\node[text=otInk] (t%d) at (%s,0) {%s};" % (k, f(xs[k]), t))
    for a, b, h, coul, cote in ((0, 2, .95, "otNavy", "north"), (0, 3, 1.35, "otNavy", "north"), (1, 2, .95, ORANGE, "south"), (1, 3, 1.35, ORANGE, "south")):
        sg = 1 if cote == "north" else -1
        s.append(r"\draw[%s,line width=.7pt,-{Stealth[length=1.6mm]}] (t%d.%s) .. controls (%s,%s) and (%s,%s) .. (t%d.%s);"
                 % (coul, a, cote, f(xs[a]), f(sg * h), f(xs[b]), f(sg * h), b, cote))
    s.append(r"\node[anchor=west,text=otNavy] at (0,-1.6) {$4x \times x = 4x^2$};")
    s.append(r"\node[anchor=west,text=otNavy] at (2.75,-1.6) {$4x \times 3 = 12x$};")
    s.append(r"\node[anchor=west,text=%s] at (0,-2.15) {$-1 \times x = -x$};" % ORANGE)
    s.append(r"\node[anchor=west,text=%s] at (2.75,-2.15) {$-1 \times 3 = -3$};" % ORANGE)
    s.append(notes(-.05, -2.55, [(r"$= 4x^2 + 12x - x - 3 = 4x^2 + 11x - 3$", "noteV"),
                                 (r"contrôle $x = 1$ : $3 \times 4 = 12$ et $4 + 11 - 3 = 12$", "noteG")], dy=.5))
    DONNEES["a5"] = {"facteurs": ((4, -1), (1, 3)), "produits": (4, 12, -1, -3)}
    return tz(*s)


FIGURES["a5_corrige"] = f_a5()

# ====================================================================== quiz 2 : factorisation et identités remarquables


def f_b1():
    s = _quad(0, 0, [(2.9, r"$3x$"), (1.6, r"$2$")], [(1.4, r"$5x$")], [[r"$15x^2$", r"$10x$"]], [["otSky", "otOrange!16"]])
    s.append(notes(-.75, -.25, [(r"$15x^2 = 5x \times 3x$ ; $10x = 5x \times 2$", "noteN"), (r"$15x^2 + 10x = 5x(3x + 2)$", "noteV")], dy=.5))
    DONNEES["b1"] = {"facteur": "5x", "cotes": ("3x", 2), "aires": ("15x^2", "10x")}
    return tz(*s)


FIGURES["b1_corrige"] = f_b1()


def f_b2():
    s = [boite(0, 0, [(r"$(x - 10)^2$", "otInk"), (r"pour $x = 0$ :", "otMuted"), (r"$(-10)^2 = 100$", "otInk")], "otNavy", 2.6, "g"),
         boite(3.75, 0, [(r"$x^2 - 100$", "otInk"), (r"pour $x = 0$ :", "otMuted"), (r"$0 - 100 = -100$", "otInk")], ORANGE, 2.6, "d"),
         r"\node[text=%s,font=\large] at (3.27,-.85) {$\neq$};" % ORANGE,
         notes(0, -2.05, [(r"un contre-exemple : l'égalité est fausse", "noteO"), (r"$(x - 10)^2 = x^2 - 20x + 100$", "noteV")], dy=.5)]
    DONNEES["b2"] = {"x": 0, "valeurs": (100, -100)}
    return tz(*s)


FIGURES["b2_corrige"] = f_b2()

_V = r"\textcolor{otGreenDark}{(x + 4)}"
FIGURES["b3_corrige"] = tz(*pile([r"$%s(2x - 1) - %s(x - 6)$" % (_V, _V), r"$%s\big[(2x - 1) - (x - 6)\big]$" % _V,
                                  r"$%s(2x - 1 - x + 6)$" % _V, r"$(x + 4)(x + 5)$"],
                                 [r"facteur commun", r"le $-$ change les signes", r"on réduit"]))
DONNEES["b3"] = {"facteur": "x + 4", "reste": ("2x - 1", "x - 6"), "b": 5}

FIGURES["b4_corrige"] = tz(*(pile([r"$49x^2 - 36$", r"$(7x)^2 - 6^2$", r"$(7x - 6)(7x + 6)$"],
                                  [r"$49x^2 = (7x)^2$ ; $36 = 6^2$", r"$a^2 - b^2 = (a - b)(a + b)$"]) + [
    notes(-1.6, -2 * 1.3 - .45, [(r"contrôle : $49x^2 + 42x - 42x - 36$", "noteG")])]))
DONNEES["b4"] = {"a": 7, "b": 6}


def f_b5():
    s = _quad(0, 0, [(2.5, r"$x$"), (1.5, r"$11$")], [(2.5, r"$x$"), (1.5, r"$11$")],
              [[r"$x^2$", r"$11x$"], [r"$11x$", r"$121$"]], [["otSky", "otGreen!16"], ["otGreen!16", "otOrange!16"]], "otGreenDark")
    s.append(notes(-.75, -.25, [(r"$(x + 11)^2 = x^2 + 22x + 121$", "noteV"), (r"$(4x - 3)^2 = 16x^2 - 24x + 9$", "noteV"),
                                (r"$51^2 = 2\,500 + 100 + 1 = 2\,601$", "noteV"), (r"$(x + 12)(x - 12) = x^2 - 144$", "noteG")], dy=.5))
    DONNEES["b5"] = {"cote": 11, "cases": ("x^2", "11x", "11x", "121")}
    return tz(*s)


FIGURES["b5_corrige"] = f_b5()

# ====================================================================== quiz 3 : démontrer


def f_c1():
    s = programme("Programme", ["Choisir un nombre", r"Multiplier par $4$", r"Ajouter $6$", r"Diviser par $2$",
                                r"Soustraire le double\\du nombre de départ"],
                  [r"$x$", r"$4x$", r"$4x + 6$", r"$2x + 3$", r"$2x + 3 - 2x = 3$"])
    s[0] = s[0].replace("0.15) {Programme}", "0.45) {Programme de calcul}")
    DONNEES["c1"] = {"etapes": ("x", "4x", "4x + 6", "2x + 3", 3)}
    return tz(*s)


FIGURES["c1_corrige"] = f_c1()


def f_c2():
    n, c = 4, .42
    bleu, orange = ("otSky", "otNavy"), ("otOrange!30", ORANGE)
    s = cellules(0, 0, n + 1, n + 1, lambda i, j: bleu if i >= 1 and j < n else orange, c)
    s.append(r"\node[anchor=east,text=otNavy] at (-.15,%s) {$n^2$ cases};" % f(-(1 + n / 2) * c))
    s.append(r"\node[anchor=west,text=%s] at (%s,%s) {$2n + 1$ cases};" % (ORANGE, f((n + 1) * c + .2), f(-c / 2)))
    s.append(notes(0, -(n + 1) * c - .25, [(r"ici $n = 4$ : $5^2 - 4^2 = 9 = 2 \times 4 + 1$", "noteG"),
                                           (r"$(n + 1)^2 - n^2 = 2n + 1$ : impair", "noteV")], dy=.5))
    DONNEES["c2"] = {"n": n}
    return tz(*s)


FIGURES["c2_corrige"] = f_c2()

FIGURES["c3_corrige"] = tz(*pile([r"$(n + 4)^2 - (n - 4)^2$", r"$(n^2 + 8n + 16) - (n^2 - 8n + 16)$",
                                  r"$n^2 + 8n + 16 - n^2 + 8n - 16$", r"$16n$"],
                                 [r"développer", r"changer les signes", r"réduire"]))
DONNEES["c3"] = {"b": 4, "k": 16}


def f_c4():
    n, c = 5, .3
    bleu, orange, vert = ("otSky", "otNavy"), ("otOrange!30", ORANGE), ("otGreen!30", "otGreenDark")
    s = cellules(0, 0, n + 2, n, lambda i, j: orange if j == n + 1 else bleu, c)
    x1 = (n + 2) * c + 1.0
    s += cellules(x1, 0, n + 1, n + 1, lambda i, j: (vert if j == n else orange) if i == n else bleu, c)
    s.append(r"\draw[fl] (%s,%s) -- (%s,%s);" % (f((n + 2) * c + .2), f(-n * c / 2), f(x1 - .2), f(-n * c / 2)))
    s.append(r"\node[anchor=base,text=otInk] at (%s,%s) {$5 \times 7 + 1$};" % (f((n + 2) * c / 2), f(-(n + 1) * c - .5)))
    s.append(r"\node[anchor=base,text=otGreenDark] at (%s,%s) {$6^2 = 36$};" % (f(x1 + (n + 1) * c / 2), f(-(n + 1) * c - .5)))
    s.append(notes(0, -(n + 1) * c - .75, [(r"$n(n + 2) + 1 = n^2 + 2n + 1$", "noteN"), (r"$= (n + 1)^2$ : un carré", "noteV")], dy=.5))
    DONNEES["c4"] = {"n": n, "rectangle": (n, n + 2), "carre": n + 1}
    return tz(*s)


FIGURES["c4_corrige"] = f_c4()


def f_c5():
    s = [boite(0, 0, [(r"contre-exemple, $x = 1$ :", "otMuted"), (r"$(1 + 1)^2 = 4$ et $1^2 + 1 = 2$", "otInk"),
                      (r"l'égalité est fausse", ORANGE)], ORANGE, 5.5, "h"),
         boite(0, -1.8, [(r"démonstration, $a$, $b$, $c$ entiers :", "otMuted"), (r"$3a + 3b + 3c = 3(a + b + c)$", "otInk"),
                         (r"la somme est un multiple de $3$", "otGreenDark")], "otGreenDark", 5.5, "b")]
    DONNEES["c5"] = {"x": 1, "valeurs": (4, 2)}
    return tz(*s)


FIGURES["c5_corrige"] = f_c5()
