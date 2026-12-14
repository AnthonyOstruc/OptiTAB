# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de topologie : boules, ouverts et fermés » (supérieur).

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-maths-superieur/topologie-boules-ouverts-fermes --planche --jobs 2

Noms de fichiers en mots séparés par des tirets (recherche d'images). Tout est
à l'échelle : les boules, les points et les courbes sont calculés à partir des
données ci-dessous, que ../verifier.py compare au texte de la page.

Une couleur par norme dans toute la page : norme 1 en orange, norme
euclidienne en bleu, norme infinie en vert. Un bord en pointillés n'appartient
pas à la partie (ouvert), un bord en trait plein lui appartient ; un rond vide
rouge est un point qui manque.

La page a 4 exercices : ex1_* (normes du plan et boules), ex2_* (parties
ouvertes ou fermées), ex3_* (intérieur, adhérence, frontière) et ex4_* (type
concours : normes infinie et 1 sur C([0, 1])).
"""
from fractions import Fraction as F
from math import cos, floor, pi, radians, sin, sqrt

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
EQ = r"\fontsize{11}{13}\selectfont"

N1 = "otOrange!85!black"       # norme 1
N2 = "otNavy"                  # norme euclidienne
NI = "otGreenDark"             # norme infinie
ROUGE = "otRed"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
PT_A = (-1, 3)                              # exercice 1 : A et B
PT_B = (2, -1)
X_Q4 = (1, 1)                               # ex1 q4 : point x et rayon de la grande boule
R_Q4 = 2
RHO_Q4 = R_Q4 - sqrt(2)                     # 2 − √2
U_N = [F(1) - F(1, n) for n in range(2, 8)]          # ex2 q1 : u_n = (0, 1 − 1/n)
H_N = [(n, F(1, n)) for n in (1, 2, 3, 4)]           # ex2 q2 : (n, 1/n) sur l'hyperbole
RHO_H = F(9, 20)                                     # ex2 q2 : rayon de la boule tracée autour de (1, 1)
S_N = [F(1) - F(1, n) for n in range(2, 8)]          # ex2 q3 : s_n = (1 − 1/n, 1/2)
RHO_S = F(3, 20)                                     # ex2 q3 : rayon de la boule tracée autour de (0, 1/2)
RAYONS_INTER = [1 + F(1, n) for n in range(1, 6)]    # ex2 q4 : B(0, 1 + 1/n)
RAYONS_UNION = [1 - F(1, n) for n in range(2, 7)]    # ex2 q4 : B_f(0, 1 − 1/n)
B_POINTS = [F(1, n) for n in range(1, 11)]           # ex3 : les points 1/n tracés
RACINE2 = sqrt(2)
Q_DEC = [floor(10 ** n * RACINE2) / 10 ** n for n in range(0, 4)]   # 1 ; 1,4 ; 1,41 ; 1,414
ANGLE_X = 25                                         # ex3 q4 : x sur la sphère de rayon 2
R_BOULE = 2
NS_BOULE = range(2, 7)
NS_PUISSANCES = (1, 2, 5, 20)                        # ex4 q2 : t^n tracées
NS_GN = (2, 4, 10)                                   # ex4 q4 : g_n tracées
DEMI_BANDE = 0.6                                     # ex4 q3 : |h(0)|


def f_enonce(t):        # ex4, énoncé : f(t) = 1 − 3t
    return 1 - 3 * t


def f_sin(t):           # ex4 q1
    return sin(pi * t)


def h_bande(t):         # ex4 q3 : h(0) = 0,6
    return 0.6 + t - t ** 2


def g_bande(t):         # ex4 q3 : une fonction g de la bande
    return h_bande(t) - 0.45 * cos(4 * t)


def g_n(n, t):          # ex4 q4
    return min(n * t, 1)


# ---------------------------------------------------------------------------
# Outils de dessin
# ---------------------------------------------------------------------------
def r4(v):
    return f"{float(v):.4f}"


def p(x, y):
    return f"({r4(x)},{r4(y)})"


def repere(x0, x1, y0, y1, xs, ys, grille=None, nom_x="$x$", nom_y="$y$", gx="north", gy="east"):
    """Axes du plan, grille entière dans le rectangle « grille » et graduations."""
    t = []
    if grille:
        a, b, c, d = grille
        t.append(rf"\draw[otRule, line width=0.35pt, step=1] {p(a, c)} grid {p(b, d)};")
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=2.2mm]}}] {p(x0, 0)} -- {p(x1, 0)};")
    t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=2.2mm]}}] {p(0, y0)} -- {p(0, y1)};")
    if nom_x:
        t.append(rf"\node[anchor=west, text=otMuted, inner sep=1pt] at {p(x1, 0)} {{{nom_x}}};")
    if nom_y:
        t.append(rf"\node[anchor=south, text=otMuted, inner sep=1pt] at {p(0, y1)} {{{nom_y}}};")
    for v in xs:
        t.append(rf"\draw[otMuted, line width=0.5pt] ({r4(v)},0) -- ++(0,-2.5pt);")
        t.append(rf"\node[anchor={gx}, text=otMuted, fill=white, inner sep=1pt, font={PETIT}] at ({r4(v)},0) [yshift={'-3pt' if gx.startswith('north') else '3pt'}] {{${entier(v)}$}};")
    for v in ys:
        t.append(rf"\draw[otMuted, line width=0.5pt] (0,{r4(v)}) -- ++(-2.5pt,0);")
        t.append(rf"\node[anchor={gy}, text=otMuted, fill=white, inner sep=1pt, font={PETIT}] at (0,{r4(v)}) [xshift={'-3pt' if gy == 'east' else '3pt'}] {{${entier(v)}$}};")
    return t


def entier(v):
    v = float(v)
    if v == int(v):
        return f"{int(v)}".replace("-", "-")
    return f"{v:g}".replace(".", "{,}")


def point(x, y, coul="otNavy", rayon="2.1pt"):
    return rf"\fill[{coul}] {p(x, y)} circle ({rayon});"


def point_vide(x, y, coul=ROUGE, rayon="2.3pt"):
    return rf"\draw[{coul}, fill=white, line width=0.9pt] {p(x, y)} circle ({rayon});"


def etiq(x, y, texte, ancre, coul="otInk", police="", fond=True, dx=0, dy=0):
    f = "fill=white, " if fond else ""
    pol = f"font={police}, " if police else ""
    dec = f", xshift={dx}pt, yshift={dy}pt" if (dx or dy) else ""
    return rf"\node[anchor={ancre}, text={coul}, {f}{pol}inner sep=1.2pt{dec}] at {p(x, y)} {{{texte}}};"


def lignes_sous(x, y, lignes, pas=0.5, ancre="north west", police=TXT):
    """Lignes de texte l'une sous l'autre, à partir du point (x, y) (en unités de la figure)."""
    return [rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=0pt] at {p(x, y - pas * k)} {{{texte}}};"
            for k, (texte, coul) in enumerate(lignes)]


def losange(r, style):
    return rf"\draw[{style}] {p(r, 0)} -- {p(0, r)} -- {p(-r, 0)} -- {p(0, -r)} -- cycle;"


def carre(r, style):
    return rf"\draw[{style}] {p(-r, -r)} rectangle {p(r, r)};"


def cercle(cx, cy, r, style):
    return rf"\draw[{style}] {p(cx, cy)} circle ({r4(r)});"


def tikz(echelle, corps):
    return "\n".join([rf"\begin{{tikzpicture}}[x={echelle}cm,y={echelle}cm]"] + corps + [r"\end{tikzpicture}"])


PLEIN = "line width=1.3pt"
POINTILLE = "line width=1.2pt, dash pattern=on 4pt off 2.5pt"


# ---------------------------------------------------------------------------
# Exercice 1 : normes du plan, boules
# ---------------------------------------------------------------------------
def ex1_enonce():
    c = repere(-2.45, 3.55, -2.45, 4.55, [-2, -1, 1, 2, 3], [-2, -1, 1, 2, 3, 4], grille=(-2, 3, -2, 4))
    for nom, (x, y), ancre in (("A", PT_A, "south east"), ("B", PT_B, "north west")):
        c.append(point(x, y))
        c.append(etiq(x, y, f"${nom}$", ancre, coul="otNavy"))
    c += lignes_sous(4.6, 3.6, [(r"Pour $u = (x, y)$ :", "otInk"),
                                (r"$\|u\|_1 = |x| + |y|$", N1),
                                (r"$\|u\|_2 = \sqrt{x^2 + y^2}$", N2),
                                (r"$\|u\|_\infty = \max\left(|x|, |y|\right)$", NI)], pas=1.35)
    return tikz(0.62, c)


def ex1_distances():
    (xa, ya), (xb, yb) = PT_A, PT_B
    c = repere(-2.45, 3.6, -2.45, 4.6, [-2, -1, 1, 3], [-2, -1, 1, 4], grille=(-2, 3, -2, 4))
    c.append(rf"\draw[{N1}, line width=1.8pt, line join=round] {p(xa, ya)} -- {p(xb, ya)} -- {p(xb, yb)};")
    c.append(rf"\draw[{N2}, line width=1.5pt] {p(xa, ya)} -- {p(xb, yb)};")
    c.append(rf"\draw[{NI}, line width=1pt, decorate, decoration={{brace, amplitude=5pt}}] {p(xb + 0.3, ya)} -- {p(xb + 0.3, yb)};")
    c.append(etiq(xb + 0.55, (ya + yb) / 2, r"$4$", "west", coul=NI))
    c.append(etiq((xa + xb) / 2, ya, r"$3$", "south", coul=N1, dy=2))
    c.append(etiq(xb, 1.6, r"$4$", "east", coul=N1, dx=-6))
    c.append(etiq(0.47, 0.88, r"$5$", "north east", coul=N2))
    c.append(point(xa, ya))
    c.append(point(xb, yb))
    c.append(etiq(xa, ya, "$A$", "south east", coul="otNavy"))
    c.append(etiq(xb, yb, "$B$", "north west", coul="otNavy"))
    c += lignes_sous(-2.4, -3.2, [(r"$d_1(A, B) = 3 + 4 = 7$ : le chemin orange", N1),
                                  (r"$d_2(A, B) = 5$ : le segment bleu", N2),
                                  (r"$d_\infty(A, B) = \max(3, 4) = 4$ : l’accolade verte", NI)], pas=0.95)
    return tikz(0.85, c)


def ex1_boules():
    c = repere(-1.45, 1.6, -1.45, 1.6, [], [], grille=None)
    c.append(carre(1, f"{NI}, {PLEIN}, fill={NI}, fill opacity=0.06"))
    c.append(etiq(1.04, 0, r"$(1, 0)$", "north west", coul="otInk", police=PETIT, dy=-2))
    c.append(etiq(0, 1.04, r"$(0, 1)$", "south west", coul="otInk", police=PETIT, dx=2))
    c.append(etiq(1.04, 1.04, r"$(1, 1)$", "south west", coul=NI, police=PETIT))
    c.append(cercle(0, 0, 1, f"{N2}, {PLEIN}, fill={N2}, fill opacity=0.07"))
    c.append(losange(1, f"{N1}, {PLEIN}, fill={N1}, fill opacity=0.12"))
    c += lignes_sous(-1.45, -1.75, [(r"losange : $D_1(1)$, \enspace $|x| + |y| \leqslant 1$", N1),
                                    (r"disque : $D_2(1)$, \enspace $x^2 + y^2 \leqslant 1$", N2),
                                    (r"carré : $D_\infty(1)$, \enspace $|x| \leqslant 1$ et $|y| \leqslant 1$", NI)], pas=0.3)
    return tikz(2.0, c)


def ex1_inclusions():
    c = repere(-2.45, 2.65, -2.45, 2.65, [-2, 2], [-2, 2], grille=None)
    c.append(losange(2, f"{N1}, {PLEIN}, fill={N1}, fill opacity=0.07"))
    c.append(carre(1, f"{NI}, {PLEIN}"))
    c.append(cercle(0, 0, 1, f"{N2}, {PLEIN}"))
    c.append(losange(1, f"{N1}, {PLEIN}"))
    for x, y in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        c.append(point(x, y, ROUGE))
    c.append(point(1, 0, "otInk"))
    c.append(etiq(1, 1, r"$(1, 1)$", "south west", coul=ROUGE, dx=1, dy=1))
    c.append(etiq(1.6, 0, r"$(1, 0)$", "south west", coul="otInk", dy=1))
    c.append(rf"\draw[otInk, line width=0.5pt, -{{Stealth[length=1.6mm]}}] {p(1.62, 0.12)} to[bend right=25] {p(1.08, 0.04)};")
    c.append(etiq(-1.55, 1.55, r"$D_1(2)$", "south east", coul=N1))
    c += lignes_sous(-2.45, -2.75, [(r"$D_1(1) \subset D_2(1) \subset D_\infty(1) \subset D_1(2)$", "otInk"),
                                    (r"en $(1, 0)$, les trois normes valent $1$", "otInk"),
                                    (r"en $(1, 1)$, $\|u\|_1 = 2 = 2\|u\|_\infty$", ROUGE)], pas=0.42)
    return tikz(1.35, c)


def ex1_boule_ouverte():
    xx, xy = X_Q4
    tx, ty = R_Q4 / sqrt(2), R_Q4 / sqrt(2)
    c = repere(-2.45, 2.75, -2.45, 2.75, [-1, 1], [-1, 1], grille=None)
    c.append(cercle(0, 0, R_Q4, f"{N2}, {POINTILLE}, fill={N2}, fill opacity=0.07"))
    c.append(cercle(xx, xy, RHO_Q4, f"{N1}, {POINTILLE}, fill={N1}, fill opacity=0.15"))
    c.append(rf"\draw[otMuted, line width=0.8pt] {p(0, 0)} -- {p(xx, xy)};")
    c.append(rf"\draw[{N1}, line width=1.1pt] {p(xx, xy)} -- {p(tx, ty)};")
    c.append(point(0, 0, "otInk"))
    c.append(point(xx, xy, "otInk"))
    c.append(point(tx, ty, N1, "1.6pt"))
    c.append(etiq(0.62, 0.5, r"$\sqrt{2}$", "north west", coul="otMuted", dx=3))
    c.append(etiq(xx, xy, r"$x$", "north", coul="otInk", dy=-2, fond=False))
    c.append(etiq((xx + tx) / 2, (xy + ty) / 2, r"$\rho$", "south east", coul=N1, dx=-1, fond=False))
    c.append(etiq(-1.5, 1.5, r"$B(0, 2)$", "south east", coul=N2))
    c.append(etiq(2, 0, r"$2$", "north west", coul="otMuted", police=PETIT, dx=2, dy=-2))
    c += lignes_sous(-2.45, -2.75, [(r"$\rho = 2 - \sqrt{2} \approx 0{,}59$ : la petite boule $B(x, \rho)$", N1),
                                    (r"touche le bord de $B(0, 2)$ sans en sortir", N1),
                                    (r"bords en pointillés : boules ouvertes", "otMuted")], pas=0.42)
    return tikz(1.35, c)


# ---------------------------------------------------------------------------
# Exercice 2 : parties ouvertes ou fermées
# ---------------------------------------------------------------------------
def parabole(x0, x1, n=60):
    return " -- ".join(p(x0 + (x1 - x0) * i / n, (x0 + (x1 - x0) * i / n) ** 2 - 1) for i in range(n + 1))


def hyperbole(x0, x1, n=80):
    """Points de y = 1/x pour x de x0 à x1 (même signe), resserrés près de l'axe des y."""
    xs = sorted({x0 * (x1 / x0) ** (i / n) for i in range(n + 1)})
    return " -- ".join(p(x, 1 / x) for x in xs)


def ex2_enonce():
    GRIS = "otMuted, line width=1pt"
    c = [r"\begin{tikzpicture}"]
    # U
    c.append(r"\begin{scope}[x=0.8cm, y=0.8cm]")
    c += repere(-1.7, 1.8, -1.35, 1.65, [], [], nom_x="", nom_y="")
    r2 = sqrt(2)
    c.append(rf"\fill[otNavy, fill opacity=0.12] {parabole(-r2, r2)} -- cycle;")
    c.append(rf"\draw[{GRIS}] {parabole(-r2, r2)} -- cycle;")
    c.append(etiq(0.75, 0.35, "$U$", "center", coul="otNavy", fond=False))
    c.append(etiq(0, -1.9, r"$x^2 - 1 < y < 1$", "north", coul="otInk", police=PETIT, fond=False))
    c.append(r"\end{scope}")
    # H
    c.append(r"\begin{scope}[x=0.38cm, y=0.38cm, xshift=3.2cm]")
    c += repere(-3.2, 3.4, -2.8, 3.25, [], [], nom_x="", nom_y="")
    c.append(rf"\draw[{GRIS}] {hyperbole(1 / 3.0, 3.0)};")
    c.append(rf"\draw[{GRIS}] {hyperbole(-1 / 3.0, -3.0)};")
    c.append(etiq(1.9, 1.6, "$H$", "center", coul="otNavy", fond=False))
    c.append(etiq(0, -3.8, r"$xy = 1$", "north", coul="otInk", police=PETIT, fond=False))
    c.append(r"\end{scope}")
    # S
    c.append(r"\begin{scope}[x=1.3cm, y=1.3cm, xshift=5.75cm, yshift=-0.7cm]")
    c += repere(-0.3, 1.45, -0.3, 1.4, [], [], nom_x="", nom_y="")
    c.append(r"\fill[otNavy, fill opacity=0.12] (0,0) rectangle (1,1);")
    c.append(rf"\draw[{GRIS}] (0,0) rectangle (1,1);")
    c.append(etiq(0.5, 0.5, "$S$", "center", coul="otNavy", fond=False))
    c.append(etiq(0.5, -0.6, r"$\left[0, 1\right[ \times \left[0, 1\right[$", "north", coul="otInk", police=PETIT, fond=False))
    c.append(r"\end{scope}")
    c.append(rf"\node[anchor=north, text=otMuted, font={PETIT}, inner sep=0pt] at (3.4,-2.25) {{bords en gris : appartiennent-ils à la partie ?}};")
    c.append(r"\end{tikzpicture}")
    return "\n".join(c)


def ex2_U():
    r2 = sqrt(2)
    c = repere(-1.85, 1.95, -1.4, 1.75, [], [], grille=None)
    c.append(rf"\fill[otNavy, fill opacity=0.10] {parabole(-r2, r2)} -- cycle;")
    c.append(rf"\draw[otNavy, {POINTILLE}] {parabole(-r2, r2)} -- cycle;")
    for y in U_N:
        c.append(point(0, y, "otNavy", "1.7pt"))
    c.append(point_vide(0, 1))
    c.append(etiq(0, 1, r"$(0, 1) \notin U$", "south west", coul=ROUGE, dx=3, dy=2))
    c.append(etiq(0, float(U_N[0]), r"$u_2$", "west", coul="otNavy", dx=3, fond=False))
    c.append(etiq(0, float(U_N[-1]), r"$u_n$", "east", coul="otNavy", dx=-3, dy=-4, fond=False))
    c.append(etiq(-0.6, 0.3, "$U$", "center", coul="otNavy", fond=False))
    c.append(etiq(1.35, 1.0, r"$y = 1$", "south west", coul="otNavy", dy=2))
    c.append(etiq(1.38, 0.9, r"$y = x^2 - 1$", "north west", coul="otNavy", dx=4, dy=-6))
    c += lignes_sous(-1.85, -1.65, [(r"bord en pointillés : il n’est pas dans $U$, $U$ est ouvert", "otNavy"),
                                    (r"$u_n = \left(0, 1 - \frac{1}{n}\right) \in U$ tend vers $(0, 1) \notin U$", ROUGE),
                                    (r"donc $U$ n’est pas fermé", ROUGE)], pas=0.3)
    return tikz(1.7, c)


def ex2_H():
    c = repere(-4.4, 4.6, -4.4, 4.6, [2, 4], [2, 4], grille=None)
    c.append(rf"\draw[otNavy, {PLEIN}] {hyperbole(0.235, 4.3)};")
    c.append(rf"\draw[otNavy, {PLEIN}] {hyperbole(-0.235, -4.3)};")
    c.append(cercle(1, 1, RHO_H, f"{N1}, {POINTILLE}, fill={N1}, fill opacity=0.12"))
    for n, y in H_N[1:]:
        c.append(point(n, y, "otNavy", "1.8pt"))
    c.append(point(1, 1, "otInk"))
    c.append(point(1 + RHO_H / 2, 1, ROUGE, "1.6pt"))
    c.append(etiq(1, 1, r"$(1, 1)$", "north east", coul="otInk", dx=-5, dy=-5))
    c.append(etiq(3, float(F(1, 3)), r"$\left(n, \frac{1}{n}\right)$", "south west", coul="otNavy", dx=2, dy=4))
    c.append(etiq(-2.2, -0.9, "$H$", "north east", coul="otNavy", fond=False))
    c += lignes_sous(-4.4, -5.0, [(r"trait plein : $H = \{xy = 1\}$ est fermé", "otNavy"),
                                  (r"la boule autour de $(1, 1)$ sort de $H$ : pas ouvert", N1),
                                  (r"$\left(n, \frac{1}{n}\right) \in H$ part à l’infini : $H$ n’est pas borné", "otNavy")], pas=0.7)
    return tikz(0.72, c)


def ex2_S():
    c = repere(-0.42, 1.35, -0.28, 1.3, [1], [1], grille=None)
    c.append(r"\fill[otNavy, fill opacity=0.10] (0,0) rectangle (1,1);")
    c.append(rf"\draw[otNavy, {PLEIN}] (0,1) -- (0,0) -- (1,0);")
    c.append(rf"\draw[otNavy, {POINTILLE}] (1,0) -- (1,1) -- (0,1);")
    c.append(cercle(0, F(1, 2), RHO_S, f"{N1}, {POINTILLE}, fill={N1}, fill opacity=0.12"))
    for x in S_N:
        c.append(point(x, F(1, 2), "otNavy", "1.6pt"))
    c.append(point(0, F(1, 2), "otInk"))
    c.append(point(-RHO_S / 2, F(1, 2), ROUGE, "1.5pt"))
    c.append(point_vide(1, F(1, 2)))
    c.append(point(0, 0, "otNavy", "1.8pt"))
    for x, y in ((1, 0), (0, 1), (1, 1)):
        c.append(point_vide(x, y, "otNavy", "1.9pt"))
    c.append(etiq(0, 0.5, r"$\left(0, \frac{1}{2}\right)$", "north west", coul="otInk", dx=6, dy=-6))
    c.append(etiq(1, 0.5, r"$\left(1, \frac{1}{2}\right) \notin S$", "west", coul=ROUGE, dx=4))
    c.append(etiq(0.5, 0.5, r"$s_2$", "south", coul="otNavy", dy=3, fond=False))
    c.append(etiq(0.3, 0.8, "$S$", "center", coul="otNavy", fond=False))
    c += lignes_sous(-0.42, -0.42, [(r"trait plein : bords dans $S$ ; pointillés : bords hors de $S$", "otNavy"),
                                    (r"pas ouvert : la boule autour de $\left(0, \frac{1}{2}\right)$ sort de $S$", N1),
                                    (r"pas fermé : $s_n = \left(1 - \frac{1}{n}, \frac{1}{2}\right) \to \left(1, \frac{1}{2}\right) \notin S$", ROUGE)], pas=0.17)
    return tikz(3.3, c)


def ex2_inter_union():
    c = [r"\begin{tikzpicture}"]
    c.append(r"\begin{scope}[x=0.86cm, y=0.86cm]")
    for r in RAYONS_INTER:
        c.append(cercle(0, 0, r, "otNavy, line width=0.8pt, dash pattern=on 3pt off 2pt"))
    c.append(cercle(0, 0, 1, f"{NI}, {PLEIN}, fill={NI}, fill opacity=0.18"))
    c.append(point(0, 0, "otInk", "1.5pt"))
    c.append(etiq(0, -2.35, r"$\bigcap\limits_{n \geqslant 1} B\left(0, 1 + \frac{1}{n}\right) = B_f(0, 1)$", "north", coul="otInk", police=EQ, fond=False))
    c.append(etiq(0, 2.08, r"rayons $2$, $\frac{3}{2}$, $\frac{4}{3}$, $\frac{5}{4}$, $\frac{6}{5}$", "south", coul="otNavy", police=PETIT))
    c.append(r"\end{scope}")
    c.append(r"\begin{scope}[x=1.6cm, y=1.6cm, xshift=5.0cm]")
    for r in RAYONS_UNION:
        c.append(cercle(0, 0, r, "otNavy, line width=0.8pt"))
    c.append(cercle(0, 0, 1, f"{NI}, {POINTILLE}, fill={NI}, fill opacity=0.12"))
    c.append(point(0, 0, "otInk", "1.5pt"))
    c.append(etiq(0, -1.277, r"$\bigcup\limits_{n \geqslant 2} B_f\left(0, 1 - \frac{1}{n}\right) = B(0, 1)$", "north", coul="otInk", police=EQ, fond=False))
    c.append(etiq(0, 1.13, r"rayons $\frac{1}{2}$, $\frac{2}{3}$, $\frac{3}{4}$, $\frac{4}{5}$, $\frac{5}{6}$", "south", coul="otNavy", police=PETIT))
    c.append(r"\end{scope}")
    c.append(r"\end{tikzpicture}")
    return "\n".join(c)


# ---------------------------------------------------------------------------
# Exercice 3 : intérieur, adhérence, frontière
# ---------------------------------------------------------------------------
def droite_reelle(x0, x1, y, echelle, graduations, etiquettes=True):
    """Droite réelle horizontale (coordonnées en cm : abscisse v ↦ echelle·v)."""
    t = [rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=2.2mm]}}] ({r4(echelle * x0)},{r4(y)}) -- ({r4(echelle * x1)},{r4(y)});"]
    for v, texte in graduations:
        t.append(rf"\draw[otMuted, line width=0.6pt] ({r4(echelle * v)},{r4(y - 0.08)}) -- ({r4(echelle * v)},{r4(y + 0.08)});")
        if etiquettes and texte:
            t.append(rf"\node[anchor=north, text=otMuted, font={PETIT}, inner sep=1pt] at ({r4(echelle * v)},{r4(y - 0.13)}) {{{texte}}};")
    return t


def pt_cm(v, y, echelle, coul="otNavy", rayon="2.1pt"):
    return rf"\fill[{coul}] ({r4(echelle * v)},{r4(y)}) circle ({rayon});"


def ptv_cm(v, y, echelle, coul="otNavy", rayon="2.3pt"):
    return rf"\draw[{coul}, fill=white, line width=0.9pt] ({r4(echelle * v)},{r4(y)}) circle ({rayon});"


def seg_cm(a, b, y, echelle, coul, epaisseur="2.6pt"):
    return rf"\draw[{coul}, line width={epaisseur}] ({r4(echelle * a)},{r4(y)}) -- ({r4(echelle * b)},{r4(y)});"


def ex3_enonce():
    e1, e2 = 2.6, 7.0
    c = [r"\begin{tikzpicture}"]
    c.append(rf"\node[anchor=west, text=otInk, font={TXT}, inner sep=0pt] at (-1.0,2.55) {{$A = \left[0, 1\right[ \cup \{{2\}}$}};")
    c += droite_reelle(-0.38, 2.55, 1.85, e1, [(0, "$0$"), (1, "$1$"), (2, "$2$")])
    c.append(seg_cm(0, 1, 1.85, e1, "otNavy"))
    c.append(pt_cm(0, 1.85, e1))
    c.append(ptv_cm(1, 1.85, e1))
    c.append(pt_cm(2, 1.85, e1))
    c.append(rf"\node[anchor=west, text=otInk, font={TXT}, inner sep=0pt] at (-1.0,0.75) {{$B = \left\{{\frac{{1}}{{n}} : n \in \mathbb{{N}}^*\right\}}$}};")
    c += droite_reelle(-0.14, 1.12, 0, e2, [(0, "$0$"), (F(1, 4), r"$\frac{1}{4}$"), (F(1, 3), r"$\frac{1}{3}$"), (F(1, 2), r"$\frac{1}{2}$"), (1, "$1$")])
    for v in B_POINTS:
        c.append(pt_cm(v, 0, e2, "otNavy", "1.5pt"))
    c.append(rf"\node[anchor=south, text=otNavy, font={PETIT}, inner sep=1pt] at ({r4(e2 * 0.05)},0.12) {{$\cdots$}};")
    c.append(r"\end{tikzpicture}")
    return "\n".join(c)


def ex3_A():
    e = 2.6
    c = [r"\begin{tikzpicture}"]
    gr = [(0, "$0$"), (1, "$1$"), (2, "$2$")]
    lignes = ((2.6, r"intérieur : $\mathring{A} = \left]0, 1\right[$", NI), (1.3, r"adhérence : $\overline{A} = [0, 1] \cup \{2\}$", "otNavy"),
              (0, r"frontière : $\mathrm{Fr}(A) = \{0, 1, 2\}$", ROUGE))
    for y, texte, coul in lignes:
        c.append(rf"\node[anchor=west, text={coul}, font={TXT}, inner sep=0pt] at (-0.98,{r4(y + 0.55)}) {{{texte}}};")
        c += droite_reelle(-0.38, 2.55, y, e, gr)
    c.append(seg_cm(0, 1, 2.6, e, NI))
    c.append(ptv_cm(0, 2.6, e, NI))
    c.append(ptv_cm(1, 2.6, e, NI))
    c.append(seg_cm(0, 1, 1.3, e, "otNavy"))
    for v in (0, 1, 2):
        c.append(pt_cm(v, 1.3, e))
        c.append(pt_cm(v, 0, e, ROUGE, "2.4pt"))
    c.append(r"\end{tikzpicture}")
    return "\n".join(c)


def ex3_B():
    e = 7.0
    c = [r"\begin{tikzpicture}"]
    c += droite_reelle(-0.14, 1.12, 0, e, [(0, "$0$"), (F(1, 4), r"$\frac{1}{4}$"), (F(1, 3), r"$\frac{1}{3}$"), (F(1, 2), r"$\frac{1}{2}$"), (1, "$1$")])
    for v in B_POINTS:
        c.append(pt_cm(v, 0, e, "otNavy", "1.5pt"))
    c.append(pt_cm(0, 0, e, ROUGE, "2.2pt"))
    c.append(rf"\draw[otNavy, line width=0.8pt, -{{Stealth[length=2mm]}}] ({r4(e * 0.36)},0.55) -- ({r4(e * 0.04)},0.55);")
    c.append(rf"\node[anchor=south, text=otNavy, font={TXT}, inner sep=1pt] at ({r4(e * 0.2)},0.62) {{$\frac{{1}}{{n}} \to 0$}};")
    a, b = F(1, 2) - F(1, 25), F(1, 2) + F(1, 25)
    c.append(rf"\draw[{N1}, line width=1.1pt] ({r4(e * a)},0.3) -- ({r4(e * a)},0.42) -- ({r4(e * b)},0.42) -- ({r4(e * b)},0.3);")
    c.append(rf"\node[anchor=west, text={N1}, font={PETIT}, inner sep=1pt] at ({r4(e * b + 0.12)},0.42) {{intervalle autour de $\frac{{1}}{{2}}$}};")
    c.append(rf"\node[anchor=north west, text={ROUGE}, font={TXT}, inner sep=0pt] at (-0.9,-0.85) {{$0 \notin B$ mais $0 \in \overline{{B}}$ : $B$ n’est pas fermé}};")
    c.append(rf"\node[anchor=north west, text={N1}, font={TXT}, inner sep=0pt] at (-0.9,-1.4) {{aucun intervalle autour de $\frac{{1}}{{2}}$ n’est inclus dans $B$}};")
    c.append(r"\end{tikzpicture}")
    return "\n".join(c)


def ex3_Q():
    L = 6.6
    c = [r"\begin{tikzpicture}"]
    ys = (3.4, 1.7, 0)
    for k in range(3):
        a = Q_DEC[k]
        pas = 10.0 ** (-k)
        y = ys[k]
        def X(v, a=a, pas=pas):  # noqa: E306
            return L * (v - a) / pas
        c.append(rf"\draw[otMuted, line width=0.6pt] (0,{y}) -- ({L},{y});")
        for i in range(11):
            h = 0.12 if i in (0, 10) else 0.07
            c.append(rf"\draw[otMuted, line width=0.5pt] ({r4(L * i / 10)},{r4(y - h)}) -- ({r4(L * i / 10)},{r4(y + h)});")
        g = Q_DEC[k + 1]
        c.append(rf"\draw[{N1}, line width=3pt] ({r4(X(g))},{y}) -- ({r4(X(g + pas / 10))},{y});")
        c.append(rf"\draw[{ROUGE}, line width=1.2pt] ({r4(X(RACINE2))},{r4(y + 0.05)}) -- ({r4(X(RACINE2))},{r4(y + 0.38)});")
        c.append(rf"\node[anchor=south, text={ROUGE}, font={PETIT}, inner sep=1pt] at ({r4(X(RACINE2))},{r4(y + 0.38)}) {{$\sqrt{{2}}$}};")
        dec = k
        c.append(rf"\node[anchor=north, text=otMuted, font={PETIT}, inner sep=1pt] at (0,{r4(y - 0.16)}) {{${entier_dec(a, dec)}$}};")
        c.append(rf"\node[anchor=north, text=otMuted, font={PETIT}, inner sep=1pt] at ({L},{r4(y - 0.16)}) {{${entier_dec(a + pas, dec)}$}};")
        c.append(rf"\node[anchor=north west, text={N1}, font={PETIT}, inner sep=1pt, xshift=-2pt] at ({r4(X(g))},{r4(y - 0.16)}) {{$q_{k + 1} = {entier_dec(g, k + 1)}$}};")
        if k < 2:
            c.append(rf"\node[anchor=west, text=otMuted, font={PETIT}, inner sep=1pt] at ({L + 0.15},{r4(y)}) {{loupe $\times 10$ :}};")
            c.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=1.8mm]}}] ({L + 0.75},{r4(y - 0.22)}) -- ({L + 0.75},{r4(ys[k + 1] + 0.25)});")
    c.append(rf"\node[anchor=north west, text={ROUGE}, font={TXT}, inner sep=0pt] at (0,-0.8) {{$0 \leqslant \sqrt{{2}} - q_n < 10^{{-n}}$ : les rationnels $q_n$ tendent vers $\sqrt{{2}}$}};")
    c.append(r"\end{tikzpicture}")
    return "\n".join(c)


def entier_dec(v, dec):
    return f"{v:.{dec}f}".replace(".", "{,}")


def ex3_boule():
    ang = radians(ANGLE_X)
    ux, uy = cos(ang), sin(ang)
    x0, y0 = R_BOULE * ux, R_BOULE * uy
    c = []
    c.append(cercle(0, 0, R_BOULE, f"otNavy, draw=none, fill=otNavy, fill opacity=0.10"))
    c.append(cercle(0, 0, R_BOULE, f"{ROUGE}, line width=1.4pt"))
    c.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 1.6pt] (0,0) -- {p(1.55 * x0, 1.55 * y0)};")
    for n in NS_BOULE:
        k1, k2 = 1 - 1 / n, 1 + 1 / n
        c.append(point(k1 * x0, k1 * y0, "otNavy", "1.6pt"))
        c.append(point(k2 * x0, k2 * y0, N1, "1.6pt"))
    c.append(point(0, 0, "otInk"))
    c.append(point(x0, y0, ROUGE, "2.3pt"))
    c.append(etiq(0, 0, "$a$", "north east", coul="otInk", dx=-1, dy=-1))
    c.append(etiq(x0, y0, "$x$", "north west", coul=ROUGE, dx=1, dy=-4))
    c.append(etiq(0.65 * x0, 0.65 * y0, r"$x_n$", "south east", coul="otNavy", dy=3))
    c.append(etiq(1.33 * x0, 1.33 * y0, r"$y_n$", "south east", coul=N1, dy=4))
    c.append(etiq(-1.414, -1.414, r"$S(a, r)$", "north east", coul=ROUGE))
    c.append(etiq(-0.4, 0.9, r"$B(a, r)$", "center", coul="otNavy", fond=False))
    c += lignes_sous(-2.3, -2.55, [(r"$x_n = a + \left(1 - \frac{1}{n}\right)(x - a) \in B(a, r)$", "otNavy"),
                                   (r"$y_n = a + \left(1 + \frac{1}{n}\right)(x - a) \notin B_f(a, r)$", N1),
                                   (r"$x_n \to x$ et $y_n \to x$ : $x$ est adhérent, mais pas intérieur", ROUGE)], pas=0.5)
    return tikz(1.15, c)


# ---------------------------------------------------------------------------
# Exercice 4 : normes infinie et 1 sur C([0, 1])
# ---------------------------------------------------------------------------
def coords(fn, a=0.0, b=1.0, n=200):
    return " ".join(f"({a + (b - a) * i / n:.4f},{fn(a + (b - a) * i / n):.4f})" for i in range(n + 1))


def axe_t(y0, y1, yt, w=6.0, h=4.0, autres="", xt="0.5,1"):
    ys = ",".join(str(v) for v in yt)
    return (rf"\begin{{axis}}[otWeb, width={w}cm, height={h}cm, xmin=0, xmax=1.08, ymin={y0}, ymax={y1}, xlabel={{$t$}}, ylabel={{}},"
            rf" xtick={{{xt}}}, ytick={{{ys}}}{autres}]")


def noeud(x, y, texte, ancre, coul="otNavy", fond=False, police=""):
    f = "fill=white, " if fond else ""
    pol = f"font={police}, " if police else ""
    return rf"  \node[anchor={ancre}, text={coul}, {f}{pol}inner sep=1.2pt] at (axis cs:{r4(x)},{r4(y)}) {{{texte}}};"


def legende(lignes, decale=8, pas=16):
    return [rf"  \node[anchor=north, text={coul}, inner sep=1pt, yshift=-{decale + pas * k}pt] at (rel axis cs:0.5,0) {{{texte}}};"
            for k, (texte, coul) in enumerate(lignes)]


def figure_axe(corps):
    return "\n".join([r"\begin{tikzpicture}"] + corps + [r"\end{axis}", r"\end{tikzpicture}"])


def ex4_enonce():
    c = [axe_t(-2.3, 2.5, [-2, -1, 1, 2], w=6.0, h=4.6, xt="1")]
    t0 = 1 / 3
    c.append(rf"  \fill[{N1}, fill opacity=0.25] (axis cs:0,0) -- {' -- '.join(f'(axis cs:{x:.4f},{abs(f_enonce(x)):.4f})' for x in (0, t0, 1))} -- (axis cs:1,0) -- cycle;")
    c.append(rf"  \addplot[otMuted, line width=1pt, dash pattern=on 4pt off 2.5pt] coordinates {{{coords(f_enonce, n=2)}}};")
    c.append(rf"  \addplot[otNavy, line width=1.4pt] coordinates {{(0,1) ({t0:.4f},0) (1,2)}};")
    c.append(rf"  \draw[{NI}, line width=1pt, dash pattern=on 4pt off 2.5pt] (axis cs:0,2) -- (axis cs:1,2);")
    c.append(noeud(0.62, 0.92, r"$|f|$", "south east", coul="otNavy", fond=True))
    c.append(noeud(0.7, -1.2, r"$f$", "north east", coul="otMuted", fond=True))
    c += legende([(r"$\|f\|_\infty$ : la plus grande valeur de $|f|$ (en vert)", NI),
                  (r"$\|f\|_1$ : l’aire sous la courbe de $|f|$ (en orange)", N1)])
    return figure_axe(c)


def ex4_sin():
    c = [axe_t(0, 1.3, [0.5, 1], w=6.0, h=3.8)]
    c.append(rf"  \fill[{N1}, fill opacity=0.28] (axis cs:0,0) -- {' -- '.join(f'(axis cs:{x:.4f},{f_sin(x):.4f})' for x in [i / 120 for i in range(121)])} -- cycle;")
    c.append(rf"  \draw[{NI}, line width=1pt, dash pattern=on 4pt off 2.5pt] (axis cs:0,1) -- (axis cs:1,1) -- (axis cs:1,0);")
    c.append(rf"  \addplot[otNavy, line width=1.4pt] coordinates {{{coords(f_sin)}}};")
    c.append(r"  \guides{0.5}{1}")
    c.append(r"  \pnt[otRed]{0.5}{1}")
    c.append(noeud(0.5, 1, r"$\left(\frac{1}{2}, 1\right)$", "south", coul=ROUGE, fond=True))
    c.append(noeud(0.3, 0.33, r"$\frac{2}{\pi}$", "center", coul="otInk"))
    c += legende([(r"$\|f\|_\infty = 1$ : le rectangle vert a une aire de $1$", NI),
                  (r"$\|f\|_1 = \frac{2}{\pi} \approx 0{,}64$ : l’aire orange, plus petite", N1)], decale=20)
    return figure_axe(c)


COUL_N = {1: "otNavy", 2: "otGreenDark", 5: "otOrange!85!black", 20: "otRed"}


def ex4_puissances():
    c = [axe_t(0, 1.15, [0.5, 1], w=6.0, h=4.0)]
    c.append(rf"  \fill[otRed, fill opacity=0.22] (axis cs:0,0) -- {' -- '.join(f'(axis cs:{x:.4f},{x ** 20:.4f})' for x in [i / 200 for i in range(201)])} -- (axis cs:1,0) -- cycle;")
    for n in NS_PUISSANCES:
        c.append(rf"  \addplot[{COUL_N[n]}, line width=1.3pt] coordinates {{{coords(lambda t, n=n: t ** n)}}};")
    c.append(noeud(0.42, 0.42, r"$n = 1$", "south east", coul=COUL_N[1]))
    c.append(noeud(0.6, 0.36, r"$n = 2$", "north west", coul=COUL_N[2], fond=True))
    c.append(noeud(0.78, 0.3, r"$n = 5$", "north west", coul=COUL_N[5], fond=True))
    c.append(noeud(0.91, 0.16, r"$n = 20$", "north west", coul=COUL_N[20], fond=True))
    c.append(r"  \pnt[otInk]{1}{1}")
    c += legende([(r"$\|f_n\|_\infty = 1$ pour tout $n$ (point $(1, 1)$)", "otInk"),
                  (r"aires $\frac{1}{2}$, $\frac{1}{3}$, $\frac{1}{6}$, $\frac{1}{21}$ : $\|f_n\|_1 = \frac{1}{n + 1} \to 0$", "otInk")], decale=20)
    return figure_axe(c)


def ex4_bande():
    c = [axe_t(-0.3, 1.65, [0.5, 1, 1.5], w=6.0, h=4.2)]
    haut = " -- ".join(f"(axis cs:{t:.4f},{h_bande(t) + DEMI_BANDE:.4f})" for t in [i / 100 for i in range(101)])
    bas = " -- ".join(f"(axis cs:{t:.4f},{h_bande(t) - DEMI_BANDE:.4f})" for t in [1 - i / 100 for i in range(101)])
    c.append(rf"  \fill[{NI}, fill opacity=0.12] {haut} -- {bas} -- cycle;")
    c.append(rf"  \addplot[{NI}, line width=1pt, dash pattern=on 4pt off 2.5pt] coordinates {{{coords(lambda t: h_bande(t) + DEMI_BANDE, n=100)}}};")
    c.append(rf"  \addplot[{NI}, line width=1pt, dash pattern=on 4pt off 2.5pt] coordinates {{{coords(lambda t: h_bande(t) - DEMI_BANDE, n=100)}}};")
    c.append(rf"  \addplot[otNavy, line width=1.4pt] coordinates {{{coords(h_bande)}}};")
    c.append(rf"  \addplot[{N1}, line width=1.3pt] coordinates {{{coords(g_bande)}}};")
    c.append(r"  \pnt[otNavy]{0}{0.6}")
    c.append(rf"  \pnt[otOrange!85!black]{{0}}{{{r4(g_bande(0))}}}")
    c.append(r"  \pntv[otRed]{0}{0}")
    c.append(noeud(0.62, h_bande(0.62), r"$h$", "south", coul="otNavy"))
    c.append(noeud(0.3, g_bande(0.3), r"$g$", "north west", coul=N1))
    c += legende([(r"bande verte : $\|g - h\|_\infty < 0{,}6 = |h(0)|$", NI),
                  (r"en $t = 0$, la bande est $\left]0, 1{,}2\right[$ : $g(0) > 0$, donc $g \notin F$", N1)])
    return figure_axe(c)


def ex4_gn():
    c = [axe_t(0, 1.25, [0.5, 1], w=6.0, h=3.9)]
    c.append(rf"  \fill[{N1}, fill opacity=0.3] (axis cs:0,0) -- (axis cs:0,1) -- (axis cs:0.25,1) -- cycle;")
    c.append(r"  \draw[otRed!45, line width=3.2pt] (axis cs:0,1) -- (axis cs:1,1);")
    for n in NS_GN:
        c.append(rf"  \addplot[otNavy, line width=1.2pt] coordinates {{(0,0) ({1 / n:.4f},1) (1,1)}};")
    c.append(r"  \pnt[otNavy]{0}{0}")
    c.append(r"  \pnt[otRed]{0}{1}")
    for n in NS_GN:
        c.append(noeud(1 / n, 1.04, rf"$g_{{{n}}}$", "south", coul="otNavy", fond=True))
    c.append(noeud(0.15, 0.88, r"$\frac{1}{8}$", "center", coul="otInk"))
    c += legende([(r"rouge clair : la fonction constante $1$, qui vaut $1$ en $0$", ROUGE),
                  (r"aire orange $= \|g_4 - 1\|_1 = \frac{1}{8}$ ; en général $\frac{1}{2n} \to 0$", N1)], decale=20)
    return figure_axe(c)


# ---------------------------------------------------------------------------
# Carte de la page
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Topologie};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Supérieur};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Normes et boules", "Ouverts et fermés", "Intérieur, adhérence", "Sujet type concours"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    cx, cy, r = 6.95, 2.55, 1.25
    t.append(rf"\draw[{NI}, line width=1.4pt, fill={NI}, fill opacity=0.06] ({cx - r:.3f},{cy - r:.3f}) rectangle ({cx + r:.3f},{cy + r:.3f});")
    t.append(rf"\draw[{N2}, line width=1.4pt, fill={N2}, fill opacity=0.07] ({cx},{cy}) circle ({r});")
    t.append(rf"\draw[{N1}, line width=1.4pt, fill={N1}, fill opacity=0.12] ({cx + r:.3f},{cy}) -- ({cx},{cy + r:.3f}) -- ({cx - r:.3f},{cy}) -- ({cx},{cy - r:.3f}) -- cycle;")
    t.append(rf"\fill[otInk] ({cx},{cy}) circle (0.05);")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "points-a-et-b-et-normes-1-2-et-infinie-du-plan": ex1_enonce(),
    "distance-de-a-a-b-pour-les-normes-1-2-et-infinie-7-5-et-4": ex1_distances(),
    "boules-unites-des-normes-1-2-et-infinie-losange-disque-carre": ex1_boules(),
    "inclusions-des-boules-unites-et-normes-equivalentes-du-plan": ex1_inclusions(),
    "boule-ouverte-est-un-ouvert-rayon-2-moins-racine-de-2": ex1_boule_ouverte(),
    "trois-parties-du-plan-u-h-et-s-a-etudier": ex2_enonce(),
    "partie-ouverte-entre-une-parabole-et-une-droite-non-fermee": ex2_U(),
    "hyperbole-xy-egal-1-partie-fermee-non-ouverte-non-bornee": ex2_H(),
    "carre-semi-ouvert-ni-ouvert-ni-ferme-suite-qui-sort": ex2_S(),
    "intersection-de-boules-ouvertes-et-reunion-de-boules-fermees": ex2_inter_union(),
    "parties-a-et-b-de-la-droite-reelle-a-etudier": ex3_enonce(),
    "interieur-adherence-et-frontiere-de-0-1-union-2": ex3_A(),
    "adherence-de-l-ensemble-des-1-sur-n-point-limite-0": ex3_B(),
    "densite-de-q-dans-r-approximations-decimales-de-racine-de-2": ex3_Q(),
    "adherence-de-la-boule-ouverte-et-interieur-de-la-boule-fermee": ex3_boule(),
    "norme-infinie-et-norme-1-d-une-fonction-continue": ex4_enonce(),
    "normes-de-sin-pi-t-norme-infinie-1-et-norme-1-2-sur-pi": ex4_sin(),
    "fonctions-t-puissance-n-norme-1-egale-1-sur-n-plus-1": ex4_puissances(),
    "boule-de-la-norme-infinie-autour-de-h-hors-de-f": ex4_bande(),
    "fonctions-gn-dans-f-qui-tendent-vers-1-en-norme-1": ex4_gn(),
    "carte-exercices-topologie-boules-ouverts-fermes": carte(),
}
