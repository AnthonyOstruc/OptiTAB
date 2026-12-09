# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les fonctions (3e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/fonctions-3e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Toutes
les figures sont tracées à partir des données ci-dessous (fonctions, points,
tarifs) : ../verifier.py relit ces données et les compare à la page.
"""
from fractions import Fraction as F

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
ORANGE = "otOrange!90!black"
ORANGE_T = "otOrange!80!black"


def f2(x):
    return f"{float(x):.3f}"


def liste(valeurs):
    return "{" + ",".join(str(v) for v in valeurs) + "}"


def axe(options):
    return r"\begin{axis}[otWeb, " + options + "]"


# Graduations placées à la main, du côté où aucune courbe ne passe (une courbe
# qui coupe un axe sur une graduation traverserait son nombre).
SANS_GRAD = "xticklabels={}, yticklabels={}, xticklabel style={fill=none}, yticklabel style={fill=none}"
GRAD = r"font=\otRegular\fontsize{9}{10}\selectfont, text=otMuted, fill=white, inner sep=1pt"
COTE_X = {"c": "anchor=north, yshift=-2.5pt", "g": "anchor=north east, xshift=-0.5pt, yshift=-2.5pt",
          "d": "anchor=north west, xshift=0.5pt, yshift=-2.5pt"}
COTE_Y = {"ga": "anchor=south east, xshift=-1pt, yshift=1pt", "gb": "anchor=north east, xshift=-1pt, yshift=-1pt",
          "da": "anchor=south west, xshift=1pt, yshift=1pt", "db": "anchor=north west, xshift=1pt, yshift=-1pt"}


def graduations(xs, ys, cote_x=None, cote_y=None):
    cote_x, cote_y = cote_x or {}, cote_y or {}
    t = [rf"\node[{GRAD}, {COTE_X[cote_x.get(v, 'c')]}] at (axis cs:{v},0) {{${v}$}};" for v in xs]
    t += [rf"\node[{GRAD}, {COTE_Y[cote_y.get(v, 'ga')]}] at (axis cs:0,{v}) {{${v}$}};" for v in ys]
    return "\n".join(t)


def un_sur_deux(valeurs, garder):
    """Étiquettes d'une graduation sur deux : quadrillage régulier, nombres lisibles."""
    return "{" + ",".join(str(v) if garder(v) else "{}" for v in valeurs) + "}"


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------


def h(x):
    """Exercice 2 : courbe donnée sans sa formule."""
    return x * x - 2 * x - 3


H_DOMAINE = (-2, 4)
H_DROITES = [(5, "otGreenDark", "deux points"), (-4, ORANGE, "un point"), (-5, "otRed", "aucun point")]
COEF_LIN = F(-3, 2)                              # exercice 3 : f(x) = -1,5x
LIN_POINTS = [4, -2]
REMISE = F(85, 100)                              # exercice 3 : p(x) = 0,85x
SOLDES = [(60, "otGreenDark"), (40, ORANGE)]     # (prix de départ, couleur)
POINT_A, POINT_B = (2, 1), (5, 10)               # exercice 4 : f(2) = 1, f(5) = 10
IMAGE_DEMANDEE = -1                              # exercice 4 : image de -1
TARIFS = {"A": (9, 0), "B": (4, 60), "C": (0, 180)}   # exercice 5 : prix = a·x + b
TARIF_DE = {"d1": "B", "d2": "C", "d3": "A"}
COULEUR_TARIF = {"A": "otNavy", "B": "otGreenDark", "C": ORANGE}


def tarif(nom, x):
    a, b = TARIFS[nom]
    return a * x + b


# ---------------------------------------------------------------------------
# Exercice 1 : lecture graphique sur la courbe de h
# ---------------------------------------------------------------------------
def courbe_h(mode):
    a, b = H_DOMAINE
    xs, ys = [-2, -1, 1, 2, 3, 4], [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]
    t = [r"\begin{tikzpicture}",
         axe(rf"width=6.2cm, height=7.4cm, xmin=-2.7, xmax=4.7, ymin=-5.8, ymax=6.2, "
             rf"xtick={liste(xs)}, ytick={liste(ys)}, {SANS_GRAD}")]
    # la courbe coupe l'axe des abscisses en -1 et 3, et l'axe des ordonnées en -3 (le -3 passe à droite, où la courbe est plus bas)
    # (et, dans la correction, le pointillé de lecture descend de l'axe en 2)
    t.append(graduations(xs, ys, {-1: "g", 3: "d", **({2: "g"} if mode == "lecture" else {})}, {-3: "da"}))
    if mode == "lecture":
        t.append(r"\draw[seuil] (axis cs:-2.7,-3) -- (axis cs:4.7,-3);")
        t.append(r"\guidev{2}{-3}")
    if mode == "compter":
        for y, coul, _ in H_DROITES:
            t.append(rf"\draw[{coul}, line width=0.9pt, dash pattern=on 4pt off 2.5pt] (axis cs:-2.7,{y}) -- (axis cs:4.7,{y});")
    t.append(rf"\addplot[courbe, domain={a}:{b}] {{x^2 - 2*x - 3}};")
    t.append(rf"\pnt{{{a}}}{{{h(a)}}} \pnt{{{b}}}{{{h(b)}}}")
    t.append(r"\node[etiq, anchor=east, text=otNavy] at (axis cs:-1.75,2.2) {$\mathcal{C}_h$};")
    if mode == "lecture":
        t.append(rf"\pnt[{ORANGE}]{{0}}{{-3}} \pnt[{ORANGE}]{{2}}{{-3}} \pnt[otGreenDark]{{3}}{{0}}")
    if mode == "compter":
        for y, coul, txt in H_DROITES:
            t.append(rf"\node[anchor=west, text={coul}, font={PETIT}] at (axis cs:4.78,{y}) {{{txt}}};")
            for x in range(a, b + 1):
                if h(x) == y:
                    t.append(rf"\pnt[{coul}]{{{x}}}{{{y}}}")
    t.append(r"\end{axis}")
    if mode == "lecture":
        t.append(rf"\node[anchor=north, text={ORANGE_T}, font={PETIT}, align=center] at ([yshift=-0.35cm]current axis.south) {{en orange : les antécédents de $-3$ sont $0$ et $2$}};")
        t.append(rf"\node[anchor=north, text=otGreenDark, font={PETIT}] at ([yshift=-0.85cm]current axis.south) {{en vert : $h(3) = 0$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 2 : soldes ; fonction linéaire ; prix soldé
# ---------------------------------------------------------------------------
def etiquette():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(rf"\draw[{ORANGE}, line width=1pt, fill=otOrange!12, rounded corners=3pt] (0.7,0) -- (4.1,0) -- (4.8,0.8) -- (4.1,1.6) -- (0.7,1.6) -- cycle;")
    t.append(rf"\draw[{ORANGE}, line width=0.9pt, fill=white] (4.25,0.8) circle (0.12);")
    t.append(r"\node[text=otRed, font=\otRegular\bfseries\fontsize{22}{24}\selectfont] at (2.4,0.98) {$-15\,\%$};")
    t.append(rf"\node[text=otInk, font={PETIT}] at (2.4,0.36) {{sur tous les prix}};")
    boite = r"draw=otNavy, line width=0.8pt, rounded corners=4pt, minimum width=2.5cm, minimum height=1.1cm, align=center, text=otInk, font=" + TXT
    t.append(rf"\node[{boite}] (av) at (0.9,-1.45) {{prix de départ\\$x$ €}};")
    t.append(rf"\node[{boite.replace('otNavy', 'otGreenDark')}] (ap) at (4.6,-1.45) {{prix soldé\\$p(x)$ €}};")
    t.append(r"\draw[otInk, line width=0.9pt, -{Stealth[length=2.2mm]}] (av.east) -- (ap.west);")
    t.append(rf"\node[anchor=south, text=otRed, font={PETIT}] at (2.75,-1.33) {{$-15\,\%$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def lineaire():
    a = COEF_LIN
    xs, ys = [-3, -2, -1, 1, 2, 3, 4, 5], [-7, -6, -5, -4, -3, -2, -1, 1, 2, 3, 4, 5]
    t = [r"\begin{tikzpicture}",
         axe(rf"width=6.2cm, height=7.0cm, xmin=-3.4, xmax=5.4, ymin=-7.6, ymax=5.7, "
             rf"xtick={liste(xs)}, ytick={liste(ys)}, {SANS_GRAD}")]
    # le pointillé de lecture descend de l'axe des abscisses en 4
    t.append(graduations(xs, ys, {4: "g"}))
    t.append(rf"\addplot[courbe, domain=-3.3:5] {{{float(a)}*x}};")
    for x in LIN_POINTS:
        t.append(rf"\guides{{{x}}}{{{float(a * x):g}}}")
    t.append(r"\pnt[otGreenDark]{0}{0}")
    for x in LIN_POINTS:
        t.append(rf"\pnt[{ORANGE}]{{{x}}}{{{float(a * x):g}}}")
    t.append(r"\node[anchor=west, text=otNavy] at (axis cs:5.05,-7.5) {$y = -1{,}5x$};")
    t.append(r"\end{axis}")
    t.append(rf"\node[anchor=north, text={ORANGE_T}, font={PETIT}] at ([yshift=-0.35cm]current axis.south) {{en orange : $f(4) = -6$ et $f(-2) = 3$}};")
    t.append(rf"\node[anchor=north, text=otGreenDark, font={PETIT}] at ([yshift=-0.85cm]current axis.south) {{en vert : l’origine, car $f(0) = 0$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def soldes():
    r = REMISE
    t = [r"\begin{tikzpicture}",
         axe(r"width=6.4cm, height=5.8cm, xmin=0, xmax=106, ymin=0, ymax=96, "
             r"xtick={10,20,30,40,50,60,70,80,90,100}, ytick={10,20,30,40,50,60,70,80,90}, "
             r"xlabel={$x$}, ylabel={$p(x)$}, xticklabel style={font=\otRegular\fontsize{8}{9}\selectfont}")]
    t.append(rf"\addplot[courbe, domain=0:100] {{{float(r)}*x}};")
    for x, coul in SOLDES:
        y = r * x
        t.append(rf"\guides{{{x}}}{{{float(y):g}}}")
        t.append(rf"\pnt[{coul}]{{{x}}}{{{float(y):g}}}")
    t.append(r"\node[etiq, anchor=south east, text=otNavy] at (axis cs:89,80) {$y = 0{,}85x$};")
    t.append(r"\end{axis}")
    (x1, c1), (x2, c2) = SOLDES
    t.append(rf"\node[anchor=north, text=otInk, font={PETIT}, align=center] at ([yshift=-0.35cm]current axis.south) "
             rf"{{\textcolor{{{c1}}}{{en vert : $p({x1}) = {float(r * x1):g}$}} ; \textcolor{{{c2}}}{{en orange : $p({x2}) = {float(r * x2):g}$}}\\"
             r"\textcolor{otMuted}{$x$ : prix de départ ; $p(x)$ : prix soldé, en euros}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Outils de tracé des droites
# ---------------------------------------------------------------------------
def domaine(a, b, xmin, xmax, ymin, ymax):
    """Abscisses extrêmes de la droite y = ax + b dans la fenêtre."""
    lo, hi = F(xmin), F(xmax)
    if a:
        bornes = sorted(((F(ymin) - b) / a, (F(ymax) - b) / a))
        lo, hi = max(lo, bornes[0]), min(hi, bornes[1])
    return lo, hi


# ---------------------------------------------------------------------------
# Exercice 3 : deux points, puis la droite y = 3x - 5
# ---------------------------------------------------------------------------
def deux_points(corrige):
    (xa, ya), (xb, yb) = POINT_A, POINT_B
    a = F(yb - ya, xb - xa)
    b = ya - a * xa
    xs, ys = [-1, 1, 2, 3, 4, 5, 6], [-8, -6, -4, -2, 2, 4, 6, 8, 10]
    t = [r"\begin{tikzpicture}",
         axe(rf"width=6.0cm, height=8.0cm, xmin=-1.7, xmax=6.4, ymin=-9.6, ymax=11.6, "
             rf"xtick={liste(xs)}, ytick={liste(ys)}, {SANS_GRAD}")]
    # correction : le pointillé de lecture descend de l'axe des abscisses en -1,
    # et la droite passe à gauche de l'axe des ordonnées juste sous -5
    t.append(graduations(xs, ys, {-1: "g"} if corrige else {}, {-6: "da"} if corrige else {}))
    im = a * IMAGE_DEMANDEE + b
    x0 = -b / a
    if corrige:
        lo, hi = domaine(a, b, -1.6, 6.3, -9.45, 11.45)
        t.append(rf"\guides{{{IMAGE_DEMANDEE}}}{{{float(im):g}}}")
        t.append(rf"\addplot[courbe, domain={f2(lo)}:{f2(hi)}] {{{float(a)}*x + {float(b)}}};")
        t.append(rf"\draw[otGreenDark, line width=1pt, -{{Stealth[length=2mm]}}] (axis cs:{xa},{ya}) -- (axis cs:{xb},{ya});")
        t.append(rf"\draw[{ORANGE}, line width=1pt, -{{Stealth[length=2mm]}}] (axis cs:{xb},{ya}) -- (axis cs:{xb},{yb});")
        t.append(rf"\node[etiq, anchor=south, text=otGreenDark, font={PETIT}] at (axis cs:{(xa + xb) / 2},{ya + 0.5}) {{$+{xb - xa}$}};")
        t.append(rf"\node[etiq, anchor=west, text={ORANGE_T}, font={PETIT}] at (axis cs:{xb + 0.12},{(ya + yb) / 2}) {{$+{yb - ya}$}};")
        t.append(rf"\pnt[{ORANGE}]{{{IMAGE_DEMANDEE}}}{{{float(im):g}}}")
        t.append(rf"\pnt[otGreenDark]{{0}}{{{float(b):g}}}")
        t.append(rf"\pntv[{ORANGE}]{{{f2(x0)}}}{{0}}")
    t.append(rf"\pnt{{{xa}}}{{{ya}}} \pnt{{{xb}}}{{{yb}}}")
    if corrige:
        t.append(rf"\node[etiq, anchor=south east, text=otNavy] at (axis cs:{xa - 0.12},{ya + 0.35}) {{$A$}};")
        t.append(rf"\node[etiq, anchor=south east, text=otNavy] at (axis cs:{xb - 0.12},{yb + 0.2}) {{$B$}};")
    else:
        t.append(rf"\node[etiq, anchor=west, text=otNavy] at (axis cs:{xa + 0.15},{ya}) {{$A({xa}\,;\,{ya})$}};")
        t.append(rf"\node[etiq, anchor=east, text=otNavy] at (axis cs:{xb - 0.15},{yb}) {{$B({xb}\,;\,{yb})$}};")
    t.append(r"\end{axis}")
    if corrige:
        t.append(rf"\node[anchor=north, text=otInk, font={PETIT}, align=center] at ([yshift=-0.35cm]current axis.south) "
                 rf"{{droite $(AB)$ : $y = 3x - 5$, avec $a = \dfrac{{{yb - ya}}}{{{xb - xa}}} = {a}$ et \textcolor{{otGreenDark}}{{$b = {b}$}}\\"
                 rf"\textcolor{{{ORANGE_T}}}{{$f({IMAGE_DEMANDEE}) = {im}$ ; antécédent de $0$ : $\dfrac{{{x0.numerator}}}{{{x0.denominator}}}$}}}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 4 : trois tarifs
# ---------------------------------------------------------------------------
def tarifs(corrige):
    xs, ys = list(range(2, 41, 2)), list(range(20, 301, 20))
    t = [r"\begin{tikzpicture}",
         axe(rf"width=7.4cm, height=6.0cm, xmin=0, xmax=41, ymin=0, ymax=300, "
             rf"xtick={liste(xs)}, xticklabels={un_sur_deux(xs, lambda v: v % 4 == 0)}, "
             rf"ytick={liste(ys)}, yticklabels={un_sur_deux(ys, lambda v: v % 40 == 0)}, "
             r"ylabel={prix payé (€)}, "
             r"every axis y label/.style={at={(current axis.above origin)},anchor=south,font=\otRegular\fontsize{9}{11}\selectfont,text=otMuted}")]
    if corrige:
        t.append(r"\addplot[otGreen, line width=6pt, opacity=0.3, sharp plot, samples at={0,12,30,40}] {min(9*x, 4*x + 60, 180)};")
    for nom, tf in TARIF_DE.items():
        a, b = TARIFS[tf]
        hi = min(F(40), F(300 - b, a)) if a else F(40)
        t.append(rf"\addplot[{COULEUR_TARIF[tf]}, line width=1.35pt, domain=0:{f2(hi)}] {{{a}*x + {b}}};")
    for nom in ("d1", "d2"):
        t.append(rf"\node[anchor=west, text={COULEUR_TARIF[TARIF_DE[nom]]}] at (axis cs:41.3,{tarif(TARIF_DE[nom], 40)}) {{$d_{nom[1]}$}};")
    a3, b3 = TARIFS[TARIF_DE["d3"]]
    t.append(rf"\node[anchor=south west, text={COULEUR_TARIF[TARIF_DE['d3']]}] at (axis cs:{float(F(300 - b3, a3)) + 0.4:.2f},300) {{$d_3$}};")
    if corrige:
        for (n1, n2), lab in ((("A", "B"), "south east"), (("B", "C"), "north west")):
            a1, b1 = TARIFS[n1]
            a2, b2 = TARIFS[n2]
            xi = F(b2 - b1, a1 - a2)
            yi = a1 * xi + b1
            t.append(rf"\guidev{{{xi}}}{{{yi}}}")
            t.append(rf"\pnt[otInk]{{{xi}}}{{{yi}}}")
            dx, dy = (-1.2, 13) if lab == "south east" else (1.2, -12)
            t.append(rf"\node[etiq, anchor={lab}, text=otInk, font={PETIT}] at (axis cs:{float(xi) + dx:g},{float(yi) + dy:g}) {{$({xi}\,;\,{yi})$}};")
        bandes = (("A", 0, 12), ("B", 12, 30), ("C", 30, 41))
        for nom, x0, x1 in bandes:
            t.append(rf"\draw[{COULEUR_TARIF[nom]}, line width=5pt] (axis cs:{x0 + 0.3},-55) -- (axis cs:{x1 - 0.3},-55);")
            t.append(rf"\node[anchor=north, text={COULEUR_TARIF[nom]}, font={PETIT}] at (axis cs:{(x0 + x1) / 2},-62) {{tarif {nom}}};")
    t.append(r"\end{axis}")
    if corrige:
        t.append(rf"\node[anchor=north, text=otInk, font={PETIT}] at ([yshift=-1.75cm]current axis.south) {{le tarif le moins cher selon le nombre de séances $x$}};")
    else:
        t.append(rf"\node[anchor=north, text=otMuted, font={PETIT}] at ([yshift=-0.6cm]current axis.south) {{$x$ : nombre de séances dans l’année}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Fonctions};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 3e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Image et antécédent", "Lecture graphique", "Fonctions linéaires", "Fonctions affines"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petit repère : une droite et une parabole
    ox, oy = 6.35, 1.75
    t.append(r"\begin{scope}[shift={(%s,%s)}]" % (ox, oy))
    for k in range(-2, 3):
        t.append(rf"\draw[otRule, line width=0.4pt] ({k * 0.5},-1.0) -- ({k * 0.5},2.6);")
    for k in range(-2, 6):
        t.append(rf"\draw[otRule, line width=0.4pt] (-1.15,{k * 0.5}) -- (1.15,{k * 0.5});")
    t.append(r"\draw[otMuted, line width=0.7pt, -{Stealth[length=1.8mm]}] (-1.2,0) -- (1.35,0);")
    t.append(r"\draw[otMuted, line width=0.7pt, -{Stealth[length=1.8mm]}] (0,-1.05) -- (0,2.8);")
    t.append(r"\draw[otNavy, line width=1.3pt, domain=-1.1:1.1, smooth, samples=40] plot (\x, {1.8*\x*\x - 0.6});")
    t.append(r"\draw[otGreenDark, line width=1.3pt] (-1.1,-0.95) -- (1.1,2.35);")
    t.append(r"\fill[otOrange] (0.5,1.25) circle (0.07);")
    t.append(r"\end{scope}")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "courbe-d-une-fonction-lecture-graphique-3e": courbe_h("enonce"),
    "lire-une-image-et-des-antecedents-sur-une-courbe": courbe_h("lecture"),
    "nombre-d-antecedents-droites-horizontales-et-courbe": courbe_h("compter"),
    "etiquette-soldes-moins-15-pourcent-prix": etiquette(),
    "fonction-lineaire-droite-passant-par-l-origine": lineaire(),
    "prix-solde-fonction-lineaire-0-85x-graphique": soldes(),
    "deux-points-a-et-b-d-une-fonction-affine": deux_points(False),
    "droite-y-egal-3x-moins-5-coefficient-directeur": deux_points(True),
    "graphique-trois-tarifs-salle-escalade-fonctions": tarifs(False),
    "tarif-le-plus-avantageux-lecture-graphique-brevet": tarifs(True),
    "carte-exercices-fonctions-3e": carte(),
}
