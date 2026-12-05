# -*- coding: utf-8 -*-
r"""Figures du quiz « Fractions et nombres premiers » (4e, notion 251).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py) : bleu marine = données, orange = facteurs premiers et
quantités retirées, vert foncé = éléments de réponse (corrigés seulement). Barres et droites graduées à l'échelle.
Largeur ≤ 7 cm.
"""
import importlib.util
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig251_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
f, barre, point, arbre = _cours.f, _cours.barre, _cours.point, _cours.arbre
accolade_dessous, accolade_dessus = _cours.accolade_dessous, _cours.accolade_dessus
_pile, _fraction_facteurs, _tests = _cours._pile, _cours._fraction_facteurs, _cours._tests
BLEU, VERT, ORANGE, GRIS, VERTF, ORF = _cours.BLEU, _cours.VERT, _cours.ORANGE, _cours.GRIS, _cours.VERTF, _cours.ORF

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  cel/.style={text=otInk,inner sep=1pt},
  celP/.style={text=otInk,inner sep=1pt,font=\small},
  tabT/.style={otNavy,line width=.6pt},
  petit/.style={font=\small},
  fin/.style={draw=otNavy,line width=.45pt},
}
"""

FIGURES = {}
DONNEES = {}   # nombres dessinés, relus par verif_quiz.py


def tz(*corps):
    return "\n".join([r"\begin{tikzpicture}[line cap=round,line join=round]", *[c for c in corps if c], r"\end{tikzpicture}"])


def notes(x, y, lignes, dy=.55):
    """lignes : (texte, style) l'une sous l'autre."""
    return "\n".join(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y - dy * i), t) for i, (t, st) in enumerate(lignes))


def etiq(x, y, t, coul="otInk", anc="west", st=""):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt%s] at (%s,%s) {%s};" % (anc, coul, ("," + st) if st else "", f(x), f(y), t)


def tableau(lignes, larg, h=.55, verts=(), style="cel"):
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


def barre_lab(y, w, n, couleurs, lab, h=.55, coul="otInk", trait="part"):
    """Barre de n parts à partir de x = 0, étiquette à gauche."""
    return barre(0, y, w, h, n, couleurs, trait) + "\n" + etiq(-.15, y + h / 2, lab, coul, "east")


def fraction_facteurs(num, den, communs, resultat, gauche, lignes, w=.95):
    """Fraction décomposée (outil du cours) sans la longue légende ; lignes = notes dessous."""
    s = _fraction_facteurs(num, den, communs, resultat, gauche, w)[:-1]
    s.append(notes(-1.9, -.95, lignes))
    return tz(*s)


# ====================================================================== quiz 1
FIGURES["a1_corrige"] = _tests([(r"$\div 2$", r"non : $67$ est impair"), (r"$\div 3$", r"non : $6 + 7 = 13$"),
                                (r"$\div 5$", r"non : finit par $7$"), (r"$\div 7$", r"non : $67 = 7 \times 9 + 4$"),
                                (r"$11$ ?", r"inutile : $11 \times 11 = 121 > 67$")], r"$67$ est premier")


def f_a2():
    s = []
    chiffres = ["2", "7", "5", "4"]
    for i, c in enumerate(chiffres):
        s.append(r"\node[text=otInk,font=\large] at (%s,0) {$%s$};" % (f(1.6 + .42 * i), c))
    s.append(r"\draw[%s,line width=.9pt,rounded corners=2pt] (%s,-.3) rectangle (%s,.3);" % (ORF, f(1.6 + .42 * 2 - .2), f(1.6 + .42 * 3 + .2)))
    s.append(etiq(1.6 + .42 * 3 + .32, 0, r"les deux derniers chiffres", ORF, "west", "petit"))
    U, x0, y = .45, .55, -1.35
    X = lambda v: x0 + U * (v - 48)
    s.append(r"\draw[axe] (%s,%s) -- (%s,%s);" % (f(X(48) - .25), f(y), f(X(60) + .4), f(y)))
    for v in range(48, 61):
        s.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(X(v)), f(y - .07), f(X(v)), f(y + .07)))
    for v in (48, 52, 56, 60):
        s.append(point(X(v), y, "otNavy"))
        s.append(r"\node[gradTexte] at (%s,%s) {$%d$};" % (f(X(v)), f(y - .17), v))
    s.append(point(X(54), y, ORF))
    s.append(r"\node[anchor=south,text=%s,inner sep=1.5pt] at (%s,%s) {$54$};" % (ORF, f(X(54)), f(y + .1)))
    for a in (48, 52, 56):
        s.append(r"\draw[otNavy!60,line width=.5pt,-{Stealth[length=1.5mm]}] (%s,%s) .. controls (%s,%s) and (%s,%s) .. (%s,%s);"
                 % (f(X(a) + .08), f(y + .12), f(X(a) + .5), f(y + .55), f(X(a + 4) - .5), f(y + .55), f(X(a + 4) - .08), f(y + .12)))
    s.append(etiq(X(50), y + .5, r"$+4$", "otNavy", "south", "petit"))
    s.append(notes(-.1, y - .65, [(r"multiples de $4$ : $52 = 4 \times 13$, $56 = 4 \times 14$", "noteN"),
                                  (r"$54$ n'est pas un multiple de $4$,", "noteV"),
                                  (r"donc $2\,754$ n'est pas divisible par $4$.", "noteV")]))
    DONNEES["a2"] = {"multiples": (48, 52, 56, 60), "orange": 54}
    return tz(*s)


FIGURES["a2_corrige"] = f_a2()

FIGURES["a3_corrige"] = arbre(396, [(2, 198), (2, 99), (3, 33), (3, 11)], resultat=r"396 = 2^2 \times 3^2 \times 11",
                              connus=0, corrige=True)


def f_a4():
    lignes = [["nombre", "facteurs premiers", "contrôle"],
              [r"$132$", r"$2^2 \times 3 \times 11$", r"$4 \times 33$"],
              [r"$140$", r"$2^2 \times 5 \times 7$", r"$4 \times 35$"],
              [r"$98$", r"$2 \times 7^2$", r"$2 \times 49$"],
              [r"$195$", r"$3 \times 5 \times 13$", r"$15 \times 13$"]]
    c, _, _ = tableau(lignes, [1.4, 2.9, 2.2], h=.6, verts={(i, 1) for i in range(1, 5)})
    DONNEES["a4"] = [(132, (2, 2, 3, 11)), (140, (2, 2, 5, 7)), (98, (2, 7, 7)), (195, (3, 5, 13))]
    return tz(c)


FIGURES["a4_corrige"] = f_a4()


def f_a5():
    lignes = [["nombre", "ce qu'il faut savoir"],
              [r"$1$", r"un seul diviseur : pas premier"],
              [r"$2$", r"le seul nombre premier pair"],
              [r"$87$", r"$87 = 3 \times 29$ : pas premier"],
              [r"$9$", r"impair, mais $9 = 3 \times 3$"],
              [r"$89$", r"$7^2 = 49 < 89 < 121 = 11^2$"]]
    c, _, bas = tableau(lignes, [1.2, 5.3], h=.58, verts={(1, 1), (2, 1), (5, 1)}, style="celP")
    return tz(c, notes(-.05, bas - .12, [(r"pour $89$ : tester $2$, $3$, $5$ et $7$ suffit", "noteV")]))


FIGURES["a5_corrige"] = f_a5()


# ====================================================================== quiz 2
def f_b1():
    w = 5.5
    s = [barre_lab(0, w, 11, [BLEU] * 6, r"$\dfrac{6}{11}$"),
         barre_lab(-1.1, w, 33, [VERT] * 18, r"$\dfrac{18}{33}$", coul=VERTF, trait="fin"),
         r"\draw[%s,line width=.9pt,densely dashed] (%s,.75) -- (%s,-1.3);" % (VERTF, f(w * 6 / 11), f(w * 6 / 11)),
         notes(-.9, -1.55, [(r"chaque part de $\dfrac{1}{11}$ est coupée en $3$ :", "noteN"),
                            (r"$\dfrac{6 \times 3}{11 \times 3} = \dfrac{18}{33}$, la même longueur", "noteV")], dy=.75)]
    DONNEES["b1"] = {"haut": (6, 11), "bas": (18, 33)}
    return tz(*s)


FIGURES["b1_corrige"] = f_b1()

FIGURES["b2_corrige"] = fraction_facteurs(["5", "13"], ["11", "13"], ([1], [1]), r"$= \dfrac{5}{11}$", r"$\dfrac{65}{143} =$",
                                          [(r"facteur commun en vert : $13$", "noteV"),
                                           (r"contrôle : $65 \times 11 = 143 \times 5 = 715$", "noteN")])

FIGURES["b3_corrige"] = fraction_facteurs(["2", "2", "3", "13"], ["2", "2", "3", "19"], ([0, 1, 2], [0, 1, 2]),
                                          r"$= \dfrac{13}{19}$", r"$\dfrac{156}{228} =$",
                                          [(r"facteurs communs : $2 \times 2 \times 3 = 12$", "noteV"),
                                           (r"$156 \div 12 = 13$ et $228 \div 12 = 19$", "noteN")], w=.9)


def f_b4():
    U, x0, y = .9, .5, 0.0
    X = lambda q: x0 + U * (q + 36)
    s = [r"\draw[axe] (%s,%s) -- (%s,%s);" % (f(X(-36) - .3), f(y), f(X(-30) + .55), f(y))]
    for q in range(-36, -29):
        s.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(X(q)), f(y - .08), f(X(q)), f(y + .08)))
    s.append(r"\node[gradTexte] at (%s,%s) {$-\dfrac{36}{60}$};" % (f(X(-36)), f(y - .2)))
    s.append(r"\node[gradTexte] at (%s,%s) {$-\dfrac{30}{60}$};" % (f(X(-30)), f(y - .2)))
    s.append(etiq(X(-30) + .55, y + .05, r"vers $0$", "otMuted", "south east", "petit"))
    s.append(point(X(-34), y, VERTF))
    s.append(r"\node[anchor=south,text=%s,inner sep=1.5pt] at (%s,%s) {$-\dfrac{34}{60}$};" % (VERTF, f(X(-34)), f(y + .12)))
    s.append(point(X(-33), y, "otNavy"))
    s.append(r"\node[anchor=north,text=otNavy,inner sep=1.5pt] at (%s,%s) {$-\dfrac{33}{60}$};" % (f(X(-33)), f(y - .14)))
    s.append(notes(-.1, y - 1.25, [(r"$-\dfrac{17}{30} = -\dfrac{34}{60}$ et $-\dfrac{11}{20} = -\dfrac{33}{60}$", "noteN")]))
    s.append(notes(-.1, y - 2.25, [(r"le plus à gauche est le plus petit :", "noteN"),
                                   (r"$-\dfrac{17}{30} < -\dfrac{11}{20}$", "noteV")], dy=.6))
    DONNEES["b4"] = {"vert": -34, "bleu": -33, "den": 60}
    return tz(*s)


FIGURES["b4_corrige"] = f_b4()


def f_b5():
    U, x0 = 1.1, .55
    s = []
    for y, sg in ((0.0, 1), (-2.3, -1)):
        lo = 22 if sg > 0 else -27
        X = lambda q, lo=lo: x0 + U * (q - lo)
        s.append(r"\draw[axe] (%s,%s) -- (%s,%s);" % (f(X(lo) - .3), f(y), f(X(lo + 5) + .45), f(y)))
        for q in range(lo, lo + 6):
            s.append(r"\draw[grad] (%s,%s) -- (%s,%s);" % (f(X(q)), f(y - .08), f(X(q)), f(y + .08)))
        for q, haut, coul in ((25 * sg, r"\dfrac{5}{9}", VERTF), (24 * sg, r"\dfrac{8}{15}", "otNavy")):
            s.append(point(X(q), y, coul))
            s.append(r"\node[anchor=south,text=%s,inner sep=1.5pt] at (%s,%s) {$%s%s$};" % (coul, f(X(q)), f(y + .12), "-" if sg < 0 else "", haut))
            s.append(r"\node[gradTexte] at (%s,%s) {$%s\dfrac{%d}{45}$};" % (f(X(q)), f(y - .2), "-" if sg < 0 else "", abs(q)))
    s.append(notes(-.1, -3.45, [(r"$\dfrac{5}{9} > \dfrac{8}{15}$ mais $-\dfrac{5}{9} < -\dfrac{8}{15}$", "noteV")]))
    DONNEES["b5"] = {"positifs": (24, 25), "negatifs": (-25, -24), "den": 45}
    return tz(*s)


FIGURES["b5_corrige"] = f_b5()


# ====================================================================== quiz 3
def f_c1():
    w = 4.6
    s = [barre_lab(0, w, 30, [BLEU] * 7, r"$\dfrac{7}{30}$", trait="fin"),
         barre_lab(-1.05, w, 30, [ORANGE] * 4, r"$\dfrac{2}{15} = \dfrac{4}{30}$", trait="fin"),
         barre_lab(-2.1, w, 30, [VERT] * 11, r"$\dfrac{7}{30} + \dfrac{4}{30} = \dfrac{11}{30}$", coul=VERTF, trait="fin")]
    s.append(accolade_dessous(0, w * 11 / 30, -2.1, r"$7 + 4 = 11$ parts", VERTF))
    DONNEES["c1"] = {"parts": 30, "lignes": (7, 4, 11)}
    return tz(*s)


FIGURES["c1_corrige"] = f_c1()


def f_c2():
    s = [r"\node[draw=otNavy,fill=otSky,line width=.8pt,rounded corners=3pt,inner sep=4pt,text=otInk] (N) at (3.2,0) {$-\dfrac{3}{11}$};",
         r"\node[draw=otNavy,line width=.8pt,rounded corners=3pt,inner sep=4pt,text=otInk] (O) at (1.1,-1.75) {$\dfrac{3}{11}$};",
         r"\node[draw=otGreenDark,fill=otGreen!14,line width=.9pt,rounded corners=3pt,inner sep=4pt,text=otGreenDark] (I) at (5.3,-1.75) {$-\dfrac{11}{3}$};",
         r"\draw[otMuted,line width=.8pt,-{Stealth[length=2.2mm]}] (N.south west) -- (O.north east);",
         r"\draw[otGreenDark,line width=.9pt,-{Stealth[length=2.2mm]}] (N.south east) -- (I.north west);",
         etiq(1.75, -.75, "opposé", "otInk", "south east"),
         etiq(4.65, -.75, "inverse", VERTF, "south west"),
         notes(-.1, -2.6, [(r"opposé : $-\dfrac{3}{11} + \dfrac{3}{11} = 0$", "noteN"),
                           (r"inverse : $-\dfrac{3}{11} \times \left(-\dfrac{11}{3}\right) = 1$", "noteV")], dy=.78)]
    return tz(*s)


FIGURES["c2_corrige"] = f_c2()

FIGURES["c3_corrige"] = _pile([(r"$\dfrac{5}{14} - \dfrac{4}{21}$", "otNavy"), (r"$\dfrac{15}{42} - \dfrac{8}{42}$", "otNavy"),
                               (r"$\dfrac{7}{42}$", "otNavy"), (r"$\dfrac{1}{6}$", VERTF)],
                              (r"$42 = 2 \times 3 \times 7$", r"$15 - 8 = 7$", r"simplifier par $7$"), dy=1.55)

FIGURES["c4_corrige"] = _pile([(r"$-\dfrac{9}{14} \div \dfrac{15}{28}$", "otNavy"), (r"$-\dfrac{9}{14} \times \dfrac{28}{15}$", "otNavy"),
                               (r"$-\dfrac{3 \times 3 \times 2 \times 14}{14 \times 3 \times 5}$", "otNavy"), (r"$-\dfrac{6}{5}$", VERTF)],
                              (r"inverse de $\dfrac{15}{28}$", r"décomposer", r"simplifier par $14$ et $3$"), dy=1.6)


def reste_zoom(n, k, pa, vendus_lab, reste_lab, zoom_n, zoom_k, zoom_val, zoom_lab, x_zoom, w=6.0, coul_vendu=ORANGE):
    """Barre du tout (n parts, k vendues) ; dessous, le reste agrandi en zoom_n parts (zoom_k en vert)."""
    xr = w * k / n
    s = [barre(0, 0, w, .55, n, [coul_vendu] * k, "fin" if n > 15 else "part"),
         accolade_dessus(0, xr, .55, vendus_lab, "otInk"),
         accolade_dessus(xr, w, .55, reste_lab, "otInk")]
    yz = -1.45
    s.append(barre(x_zoom, yz, w - x_zoom, .55, zoom_n, ["otGreen!20"] * zoom_k))
    dz = (w - x_zoom) / zoom_n
    for i in range(zoom_n):
        s.append(r"\node[text=%s,font=\small] at (%s,%s) {$%d$};" % (VERTF if i < zoom_k else "otInk", f(x_zoom + (i + .5) * dz), f(yz + .275), zoom_val))
    s.append(r"\draw[otMuted,line width=.5pt,densely dashed] (%s,-.05) -- (%s,%s);" % (f(xr), f(x_zoom), f(yz + .6)))
    s.append(r"\draw[otMuted,line width=.5pt,densely dashed] (%s,-.05) -- (%s,%s);" % (f(w), f(w), f(yz + .6)))
    s.append(accolade_dessous(x_zoom, x_zoom + zoom_k * dz, yz, zoom_lab, VERTF))
    return s, xr, yz


def f_c5():
    s, xr, yz = reste_zoom(12, 5, 12, r"matin : $60$", r"reste : $84$", 3, 2, 28, r"après-midi : $56$", 2.5)
    s.append(etiq(2.3, yz + .275, r"$84$ en $3$ parts", "otInk", "east", "petit"))
    s.append(notes(-.1, yz - 1.05, [(r"$\dfrac{5}{12} \times 144 = 60$ ; $\dfrac{2}{3} \times 84 = 56$", "noteN"),
                                    (r"le soir : $28$ tulipes, $\dfrac{1}{3} \times \dfrac{7}{12} = \dfrac{7}{36}$", "noteV")], dy=.9))
    DONNEES["c5"] = {"total": 144, "parts": 12, "matin": 5, "zoom": (3, 2, 28)}
    return tz(*s)


FIGURES["c5_corrige"] = f_c5()


# ====================================================================== épreuve
FIGURES["x1_corrige"] = _tests([(r"$\div 2$", r"oui : finit par $4$"), (r"$\div 4$", r"oui : $64 = 4 \times 16$"),
                                (r"$\div 3$", r"oui : $2 + 6 + 4 = 12$"), (r"$\div 9$", r"non : $12$, pas multiple de $9$")],
                               r"$264$ n'est pas divisible par $9$")

FIGURES["x2_corrige"] = arbre(168, [(2, 84), (2, 42), (2, 21), (3, 7)], resultat=r"168 = 2^3 \times 3 \times 7",
                              connus=0, corrige=True)

FIGURES["x3_corrige"] = fraction_facteurs(["2", "2", "2", "3", "7"], ["2", "2", "2", "3", "11"], ([0, 1, 2, 3], [0, 1, 2, 3]),
                                          r"$= \dfrac{7}{11}$", r"$\dfrac{168}{264} =$",
                                          [(r"facteurs communs : $2^3 \times 3 = 24$ sachets", "noteV"),
                                           (r"chacun : $7$ madeleines et $11$ sablés", "noteV")], w=.88)


def f_x4():
    w = 5.5
    s = [barre_lab(0, w, 11, [BLEU] * 5, r"$\dfrac{5}{11}$"),
         barre_lab(-1.05, w, 12, [ORANGE] * 5, r"$\dfrac{5}{12}$"),
         r"\draw[%s,line width=.9pt,densely dashed] (%s,.75) -- (%s,-1.25);" % (VERTF, f(w * 5 / 11), f(w * 5 / 11)),
         notes(-.9, -1.5, [(r"$\dfrac{5}{11} = \dfrac{60}{132}$ et $\dfrac{5}{12} = \dfrac{55}{132}$", "noteN"),
                           (r"$\dfrac{5}{11} > \dfrac{5}{12}$ : des parts plus grandes", "noteV")], dy=.92)]
    DONNEES["x4"] = {"haut": (5, 11), "bas": (5, 12)}
    return tz(*s)


FIGURES["x4_corrige"] = f_x4()


def f_x5():
    w = 4.4
    s = [barre_lab(0, w, 33, [BLEU] * 15, r"$\dfrac{5}{11} = \dfrac{15}{33}$", trait="fin"),
         barre_lab(-1.05, w, 33, [ORANGE] * 11, r"$\dfrac{1}{3} = \dfrac{11}{33}$", trait="fin"),
         barre_lab(-2.1, w, 33, [VERT] * 26, r"$\dfrac{15 + 11}{33} = \dfrac{26}{33}$", coul=VERTF, trait="fin")]
    s.append(accolade_dessous(0, w * 26 / 33, -2.1, r"$26$ parts sur $33$", VERTF))
    DONNEES["x5"] = {"parts": 33, "lignes": (15, 11, 26)}
    return tz(*s)


FIGURES["x5_corrige"] = f_x5()


def f_x6():
    w = 6.05
    d = w / 11
    s = [barre(0, 0, w, .6, 11, [VERT] * 3 + [BLEU] * 2),
         accolade_dessus(0, 5 * d, .6, r"vendus le matin : $\dfrac{5}{11}$", "otInk"),
         accolade_dessous(0, 3 * d, 0, r"au chocolat", VERTF),
         notes(-.1, -1.05, [(r"les $\dfrac{3}{5}$ des $5$ parts : $3$ parts sur $11$", "noteN"),
                            (r"$\dfrac{3}{5} \times \dfrac{5}{11} = \dfrac{3}{11}$, soit $3 \times 24 = 72$ sablés", "noteV")], dy=.92)]
    DONNEES["x6"] = {"parts": 11, "vendus": 5, "chocolat": 3}
    return tz(*s)


FIGURES["x6_corrige"] = f_x6()

FIGURES["x7_corrige"] = _pile([(r"$\dfrac{21}{5} \div \dfrac{1}{40}$", "otNavy"), (r"$\dfrac{21}{5} \times 40$", "otNavy"),
                               (r"$\dfrac{21 \times 5 \times 8}{5}$", "otNavy"), (r"$168$ madeleines", VERTF)],
                              (r"inverse de $\dfrac{1}{40}$ : $40$", r"$40 = 5 \times 8$", r"$21 \times 8 = 168$"), dy=1.5)


def f_x8():
    s, xr, yz = reste_zoom(33, 26, 8, r"vendus : $\dfrac{26}{33}$", r"$\dfrac{7}{33}$", 4, 3, 14, r"donnés : $3 \times 14 = 42$",
                           2.6, w=6.6, coul_vendu=GRIS)
    s.append(etiq(2.4, yz + .275, r"reste : $56$", "otInk", "east"))
    s.append(notes(-.1, yz - 1.05, [(r"reste : $\dfrac{7}{33} \times 264 = 56$ sablés", "noteN"),
                                    (r"les $\dfrac{3}{4}$ du reste : $42$ sablés donnés", "noteV")], dy=.92))
    DONNEES["x8"] = {"total": 264, "parts": 33, "vendus": 26, "zoom": (4, 3, 14)}
    return tz(*s)


FIGURES["x8_corrige"] = f_x8()
