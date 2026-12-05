# -*- coding: utf-8 -*-
r"""Figures du quiz « Calcul littéral et distributivité » (4e, notion 255).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : bleu marine = données, orange = règles et pièges,
vert foncé = éléments de réponse (corrigés seulement). Modèles d'aire, flèches de distributivité, tableaux des
produits, chaînes de calcul. Figure du contexte de l'épreuve sans vert ; largeur ≤ 7 cm.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig255_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, aires, rect_cote, QUATRE = _cours.f, _cours.aires, _cours.rect_cote, _cours.QUATRE
_pile, _boite, _arcs, _facteur, _grille, _tri, _deux_valeurs = (_cours._pile, _cours._boite, _cours._arcs, _cours._facteur,
                                                               _cours._grille, _cours._tri, _cours._deux_valeurs)
VERT, ORANGE = _cours.VERT, _cours.ORANGE   # otGreenDark, otOrange!85!black

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  cel/.style={text=otInk,inner sep=1pt},
  celP/.style={text=otInk,inner sep=1pt,font=\small},
  tabT/.style={otNavy,line width=.6pt},
}
"""

FIGURES = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py


def tz(*corps):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]", *[c for c in corps if c], r"\end{tikzpicture}"])


def notes(x, y, lignes, dy=.55):
    """lignes : (texte, style) l'une sous l'autre."""
    return "\n".join(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes))


def tableau(lignes, larg, h=.55, verts=(), oranges=(), style="cel"):
    """Tableau : première ligne en en-tête (fond bleu clair) ; cases « verts » en vert, « oranges » en orange."""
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
            elif (i, j) in oranges:
                st = style + ",text=otOrange!85!black"
            elif i == 0:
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


def chaine(vals, libs, dx=2.1, y=0.0, pref="c"):
    """Boîtes reliées par des flèches légendées ; la dernière boîte en vert."""
    s = []
    for i, v in enumerate(vals):
        der = i == len(vals) - 1
        s.append(_boite("%s%d" % (pref, i), i * dx, y, "$%s$" % v, VERT if der else "otNavy", "white" if der else "otSky"))
    for i in range(len(vals) - 1):
        s.append(r"\draw[fleche] (%s%d.east) -- node[above,pt,text=otMuted,inner sep=3pt] {%s} (%s%d.west);" % (pref, i, libs[i], pref, i + 1))
    return s


def corps(code):
    """Contenu d'une figure du cours, sans son environnement tikzpicture (pour y ajouter des notes)."""
    return code.replace(r"\begin{tikzpicture}[line cap=round,line join=round]", "").replace(r"\end{tikzpicture}", "")


# ====================================================================== épreuve
W_L, W_C, H_X, H_3 = 2.6, 1.8, 1.3, 1.0   # 2x, 5, x, 3 (dessin, x ≈ 1,3 cm)


def f_contexte():
    s = rect_cote(1.4, 0, W_L + W_C, H_X + H_3, "otSky", r"$2x + 5$", r"$x + 3$", nom="jardin")
    DONNEES["contexte"] = {"longueur": "2x + 5", "largeur": "x + 3"}
    return tz(*s)


FIGURES["x_contexte"] = f_contexte()


def f_x1():
    s = rect_cote(2.3, 0, 4.0, 2.2, "otGreen!16", r"$2 \times 2 + 5 = 9$ m", r"$2 + 3 = 5$ m")
    s.append(r"\node[text=%s,align=center] at (4.3,1.1) {aire :\\$9 \times 5 = 45$ m²};" % VERT)
    DONNEES["x1"] = {"x": 2, "longueur": 9, "largeur": 5, "aire": 45}
    return tz(*s)


FIGURES["x1_corrige"] = f_x1()

FIGURES["x2_corrige"] = _tri([("termes en $x$", ["2x", "+x", "+2x", "+x"], "6x", "otSky"),
                              ("nombres", ["5", "+3", "+5", "+3"], "+16", "otOrange!16")],
                             r"périmètre : $6x + 16$")

FIGURES["x3_corrige"] = _arcs("5", ["6x", r"+16"], "30x + 80", r"$5 \times 6x = 30x$ et $5 \times 16 = 80$")

FIGURES["x4_corrige"] = _facteur([("", "10", "3x"), ("+", "10", "8")], "10(3x + 8)",
                                 r"contrôle : $10 \times 3x + 10 \times 8 = 30x + 80$")


def f_x5():
    s = aires([(W_L, "$2x$"), (W_C, "$5$")], [(H_X, "$x$"), (H_3, "$3$")],
              cellules=[["$2x^2$", "$5x$"], ["$6x$", "$15$"]], couleurs=QUATRE, cell_col=VERT, x0=.6)
    s.append(notes(-.1, -.2, [(r"$2x^2 + 5x + 6x + 15$", "noteN"), (r"$= 2x^2 + 11x + 15$", "noteV")], dy=.55))
    DONNEES["x5"] = [["2*x**2", "5*x"], ["6*x", "15"]]
    return tz(*s)


FIGURES["x5_corrige"] = f_x5()


def f_x6():
    x0, W, H = .9, W_L + W_C, H_X + H_3
    s = [r"\filldraw[fill=otGreen!16,draw=otNavy,line width=.8pt] (%s,0) rectangle (%s,%s);" % (f(x0), f(x0 + W), f(H)),
         r"\filldraw[fill=otOrange!22,draw=%s,line width=.9pt] (%s,%s) rectangle (%s,%s);" % (ORANGE, f(x0), f(H - H_X), f(x0 + H_X), f(H)),
         r"\node[text=%s,align=center] at (%s,%s) {terrasse\\$x^2$};" % (ORANGE, f(x0 + H_X / 2), f(H - H_X / 2)),
         r"\node[text=%s] at (%s,%s) {$A$};" % (VERT, f(x0 + H_X + (W - H_X) / 2), f(H / 2 + .1)),
         r"\draw[cote] (%s,%s) -- (%s,%s);" % (f(x0 + .04), f(H + .3), f(x0 + W - .04), f(H + .3)),
         r"\node[anchor=south,text=otInk] at (%s,%s) {$2x + 5$};" % (f(x0 + W / 2), f(H + .36)),
         r"\draw[cote] (%s,%s) -- (%s,%s);" % (f(x0 - .3), f(H - .04), f(x0 - .3), f(.04)),
         r"\node[anchor=east,text=otInk] at (%s,%s) {$x + 3$};" % (f(x0 - .38), f(H / 2))]
    s.append(notes(-.1, -.2, [(r"$A = (2x + 5)(x + 3) - x^2$", "noteN"),
                              (r"$A = 2x^2 + 11x + 15 - x^2$", "noteN"),
                              (r"$A = x^2 + 11x + 15$", "noteV"),
                              (r"pour $x = 2$ : $45 - 4 = 41$ m²", "noteV")], dy=.55))
    DONNEES["x6"] = {"retire": "x**2", "A": "x**2 + 11*x + 15", "A2": 41}
    return tz(*s)


FIGURES["x6_corrige"] = f_x6()

FIGURES["x7_corrige"] = _pile([(r"$A - (x + 5)(x + 6)$", "otNavy"), (r"$x^2 + 11x + 15 - (x^2 + 11x + 30)$", "otNavy"),
                               (r"$x^2 + 11x + 15 - x^2 - 11x - 30$", "otNavy"), (r"$-15$", VERT)],
                              [r"développer", r"changer les signes", r"réduire"], dy=1.2)


def f_x8():
    lignes = [[r"$x$", "longueur", "largeur", "aire", "parité"],
              [r"$1$", r"$7$", r"$4$", r"$28$", "pair"],
              [r"$2$", r"$9$", r"$5$", r"$45$", "impair"],
              [r"$3$", r"$11$", r"$6$", r"$66$", "pair"]]
    c, _, bas = tableau(lignes, [.8, 1.55, 1.4, 1.0, 1.25], h=.58, verts={(2, 3), (2, 4)}, style="celP")
    s = [c, notes(-.05, bas - .12, [(r"contre-exemple : $x = 2$, aire $45$ m²", "noteV"), (r"l'affirmation est fausse", "noteV")])]
    DONNEES["x8"] = [(1, 7, 4, 28), (2, 9, 5, 45), (3, 11, 6, 66)]
    return tz(*s)


FIGURES["x8_corrige"] = f_x8()


# ====================================================================== quiz 1
def f_a1():
    s = chaine(["x", "x + 9", "2(x + 9)"], [r"$+9$", r"$\times 2$"], dx=2.15)
    s.append(notes(-.4, -.6, [(r"dernière opération : $\times 2$, un produit", "noteV"),
                              (r"$2x + 9$ : on ajouterait $9$ en dernier", "noteO")]))
    return tz(*s)


FIGURES["a1_corrige"] = f_a1()

FIGURES["a2_corrige"] = _pile([(r"$3 \times (-5)^2 - 4 \times (-5)$", "otNavy"), (r"$3 \times 25 + 20$", "otNavy"), (r"$95$", VERT)],
                              [r"$(-5)^2 = 25$ et $-4 \times (-5) = +20$", r"$75 + 20$"], dy=1.15)


def f_a3():
    lignes = [["expression", "on calcule", "réduite"],
              [r"$4x + 3x$", r"$(4 + 3)x$", r"$7x$"],
              [r"$4x \times 3x$", r"$4 \times 3 \times x \times x$", r"$12x^2$"],
              [r"$4x \times 7$", r"$4 \times 7 \times x$", r"$28x$"],
              [r"$4x + 7$", "natures différentes", r"$4x + 7$"]]
    c, _, _ = tableau(lignes, [1.7, 3.2, 1.4], h=.6, verts={(i, 2) for i in range(1, 5)}, style="celP")
    DONNEES["a3"] = [("4*x + 3*x", "7*x"), ("4*x*3*x", "12*x**2"), ("4*x*7", "28*x"), ("4*x + 7", "4*x + 7")]
    return tz(c)


FIGURES["a3_corrige"] = f_a3()

FIGURES["a4_corrige"] = _pile([(r"$3 \times (-4)^2 - 5 \times (-4) + 2$", "otNavy"), (r"$3 \times 16 + 20 + 2$", "otNavy"), (r"$70$", VERT)],
                              [r"$(-4)^2 = 16$ et $-5 \times (-4) = +20$", r"$48 + 20 + 2$"], dy=1.15)

FIGURES["a5_corrige"] = _tri([("termes en $x^2$", ["3x^2", "+x^2"], "4x^2", "otGreen!16"),
                              ("termes en $x$", ["-7x", "+2x"], "-5x", "otSky"),
                              ("nombres", ["+5", "-9"], "-4", "otOrange!16")],
                             r"$C = 4x^2 - 5x - 4$")


# ====================================================================== quiz 2
FIGURES["b1_corrige"] = _arcs("6", ["2x", r"-5"], "12x - 30", r"$6 \times 2x = 12x$ et $6 \times 5 = 30$")

FIGURES["b2_corrige"] = _arcs("-4", ["x", r"-7"], "-4x + 28", r"$(-4) \times (-7) = +28$, et non $-28$")


def f_b3():
    s = [corps(_facteur([("", "12", "2x"), ("-", "12", "3")], "12(2x - 3)"))]
    s.append(notes(-.05, -.6, [(r"diviseurs communs de $24$ et $36$ :", "noteN"), (r"$1$, $2$, $3$, $4$, $6$ et $12$", "noteN"),
                               (r"le plus grand : $12$", "noteV")]))
    return tz(*s)


FIGURES["b3_corrige"] = f_b3()

FIGURES["b4_corrige"] = _facteur([("", "5x", "3x"), ("-", "5x", "2")], "5x(3x - 2)",
                                 r"contrôle : $5x \times 3x - 5x \times 2 = 15x^2 - 10x$")

FIGURES["b5_corrige"] = _pile([(r"$2 - 4(3x - 1) + 6x$", "otNavy"), (r"$2 - 12x + 4 + 6x$", "otNavy"), (r"$-6x + 6$", "otNavy"),
                               (r"$-6(x - 1)$", VERT)],
                              [r"$-4 \times (-1) = +4$", r"réduire", r"facteur commun $-6$"], dy=1.05)


# ====================================================================== quiz 3
FIGURES["c1_corrige"] = _grille(["x", "5"], ["x", "+2"], [["x^2", "2x"], ["5x", "10"]], r"$x^2 + 2x + 5x + 10 = x^2 + 7x + 10$")

FIGURES["c2_corrige"] = _deux_valeurs("3x + 1", "4x", "x = 2", r"3 \times 2 + 1 = 7", r"4 \times 2 = 8", False,
                                      "contre-exemple : l'égalité est fausse")

FIGURES["c3_corrige"] = _grille(["2x", "-3"], ["x", "+4"], [["2x^2", "8x"], ["-3x", "-12"]], r"$2x^2 + 5x - 12$, donc $b = 5$",
                                r"$8x - 3x = 5x$")

FIGURES["c4_corrige"] = _pile([(r"$x$", "otNavy"), (r"$5x$", "otNavy"), (r"$5x + 20$", "otNavy"), (r"$(5x + 20) \div 5 = x + 4$", "otNavy"),
                               (r"$x + 4 - x = 4$", VERT)],
                              [r"$\times 5$", r"$+ 20$", r"$\div 5$ : $5x + 20 = 5(x + 4)$", r"$- x$"], dy=1.2)


def f_c5():
    s = [_boite("n0", 0, 0, r"$5n$"), _boite("n1", 1.9, 0, r"$5n + 5$"), _boite("n2", 4.05, 0, r"$5n + 10$"),
         r"\node[font=\large] at (.95,0) {$+$};", r"\node[font=\large] at (2.95,0) {$+$};",
         r"\draw[decorate,decoration={brace,amplitude=4pt,mirror},otMuted,line width=.6pt] (-.45,-.45) -- (4.75,-.45);",
         r"\node[anchor=north,text=%s] at (2.15,-.65) {$15n + 15 = 15(n + 1)$};" % VERT]
    s.append(notes(-.5, -1.3, [(r"$15(n + 1) = 3 \times (5n + 5)$", "noteV"),
                               (r"soit $3$ fois le nombre du milieu", "noteV"),
                               (r"$15 + 20 + 25 = 60$ : un exemple,", "noteO"),
                               (r"qui ne prouve rien", "noteO")]))
    DONNEES["c5"] = ["5*n", "5*n + 5", "5*n + 10"]
    return tz(*s)


FIGURES["c5_corrige"] = f_c5()
