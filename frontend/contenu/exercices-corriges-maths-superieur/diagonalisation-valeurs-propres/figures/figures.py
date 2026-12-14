# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de diagonalisation : valeurs propres et vecteurs propres » (supérieur).

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-maths-superieur/diagonalisation-valeurs-propres --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Tout est
calculé à partir des matrices ci-dessous, que ../verifier.py compare au texte
de la page : images de vecteurs, droites propres, courbes et trajectoires.

Couleurs : la plus grande valeur propre en bleu, l'autre en orange ; un
vecteur et son image ont la même couleur, l'image en plus clair et plus
épais. Dans les vues en perspective (exercice 2), la partie d'une droite
cachée par le plan est en pointillés.

La page a 4 exercices : ex1_* (matrice 2 × 2, puissances), ex2_* (matrice
3 × 3 symétrique), ex3_* (diagonalisable ou non) et ex4_* (type concours :
système différentiel linéaire).
"""
from fractions import Fraction as F
from math import atan2, cos, degrees, exp, log, pi, radians, sin, sqrt

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
BLEU = "otNavy"
ORANGE = "otOrange!85!black"
VERT = "otGreenDark"
ROUGE = "otRed"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_A = ((4, 1), (2, 3))
EX1_V = {5: (1, 1), 2: (1, -2)}               # valeur propre : vecteur propre
EX1_N = range(0, 7)                           # n tracés pour A^n e1
EX2_A = ((2, 1, 1), (1, 2, 1), (1, 1, 2))
EX2_V = ((1, -1, 0), (0, 1, -1), (1, 1, 1))   # v1, v2 (valeur propre 1), v3 (valeur propre 4)
EX3_M1 = ((3, 1), (-1, 1))
EX3_M2 = ((0, -1), (1, 0))
EX3_M3 = ((1, 2), (2, 1))
EX3_U = (2, 1)                                # vecteur tourné par M2
EX4_A = ((-2, 1), (1, -2))
EX4_X0 = (3, 1)                               # x(0), y(0)
EX4_T = (0, 0.5, 1, 2)                        # instants marqués sur la trajectoire


def mul(M, v):
    return tuple(sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M)))


def puissance_e1(n):
    """A^n e1 pour la matrice de l'exercice 1 (calcul exact)."""
    v = (F(1), F(0))
    for _ in range(n):
        v = mul(EX1_A, v)
    return v


def ex4_x(t):
    return 2 * exp(-t) + exp(-3 * t)


def ex4_y(t):
    return 2 * exp(-t) - exp(-3 * t)


def ex4_sol(a, b, t):
    """a e^{-t} (1, 1) + b e^{-3t} (1, -1)."""
    return (a * exp(-t) + b * exp(-3 * t), a * exp(-t) - b * exp(-3 * t))


T_MAX = 0.5 * log(1.5)                        # maximum de y(t)


# ---------------------------------------------------------------------------
# Outils de dessin
# ---------------------------------------------------------------------------
def r4(v):
    return f"{float(v):.4f}"


def p(x, y):
    return f"({r4(x)},{r4(y)})"


def entier(v):
    v = float(v)
    return f"{int(v)}" if v == int(v) else f"{v:g}".replace(".", "{,}")


def tikz(echelle, corps):
    return "\n".join([rf"\begin{{tikzpicture}}[x={echelle}cm,y={echelle}cm]"] + corps + [r"\end{tikzpicture}"])


def repere(x0, x1, y0, y1, xs=(), ys=(), grille=None, nom_x="$x$", nom_y="$y$", gx="north"):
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
        t.append(rf"\node[anchor={gx}, text=otMuted, fill=white, inner sep=1pt, font={PETIT}] at ({r4(v)},0) [yshift={'-3pt' if gx == 'north' else '3pt'}] {{${entier(v)}$}};")
    for v in ys:
        t.append(rf"\draw[otMuted, line width=0.5pt] (0,{r4(v)}) -- ++(-2.5pt,0);")
        t.append(rf"\node[anchor=east, text=otMuted, fill=white, inner sep=1pt, font={PETIT}] at (0,{r4(v)}) [xshift=-3pt] {{${entier(v)}$}};")
    return t


def fleche(a, b, coul, epais="1.3pt"):
    return rf"\draw[{coul}, line width={epais}, -{{Stealth[length=2.6mm]}}] {p(*a)} -- {p(*b)};"


def image(a, b, coul):
    """Image d'un vecteur : même couleur, plus claire et plus épaisse, sous le vecteur."""
    return rf"\draw[{coul}!40, line width=3.2pt, -{{Stealth[length=3.4mm, width=3.6mm]}}] {p(*a)} -- {p(*b)};"


def etiq(x, y, texte, ancre, coul="otInk", fond=True, police=""):
    f = "fill=white, " if fond else ""
    pol = f"font={police}, " if police else ""
    return rf"\node[anchor={ancre}, text={coul}, {f}{pol}inner sep=1.2pt] at {p(x, y)} {{{texte}}};"


def droite(dx, dy, tmin, tmax, coul, style="line width=0.9pt, dash pattern=on 4pt off 2.5pt"):
    return rf"\draw[{coul}, {style}] {p(dx * tmin, dy * tmin)} -- {p(dx * tmax, dy * tmax)};"


def point(x, y, coul="otInk", rayon="2.1pt"):
    return rf"\fill[{coul}] {p(x, y)} circle ({rayon});"


def lignes_sous(x, y, lignes, pas=0.55, ancre="north west", police=TXT):
    return [rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=0pt] at {p(x, y - pas * k)} {{{texte}}};"
            for k, (texte, coul) in enumerate(lignes)]


def axe(x0, x1, y0, y1, xt, yt, xl, yl, w=6.0, h=4.2, autres=""):
    def liste(v):
        return ",".join(str(t) for t in v) if v else r"\empty"
    return (rf"\begin{{axis}}[otWeb, width={w}cm, height={h}cm, xmin={x0}, xmax={x1}, ymin={y0}, ymax={y1},"
            rf" xtick={{{liste(xt)}}}, ytick={{{liste(yt)}}}, xlabel={{{xl}}}, ylabel={{{yl}}}{autres}]")


def courbe(fn, a, b, style, n=160):
    pts = " ".join(f"({a + (b - a) * i / n:.5f},{fn(a + (b - a) * i / n):.5f})" for i in range(n + 1))
    return rf"  \addplot[{style}] coordinates {{{pts}}};"


def noeud(x, y, texte, ancre, coul="otInk", fond=True):
    f = "fill=white, " if fond else ""
    return rf"  \node[anchor={ancre}, text={coul}, {f}inner sep=1.2pt] at (axis cs:{r4(x)},{r4(y)}) {{{texte}}};"


def pnt(x, y, coul="otInk"):
    return rf"  \fill[{coul}] (axis cs:{r4(x)},{r4(y)}) circle (2.1pt);"


def legende(lignes, decale=22, pas=16):
    return [rf"  \node[anchor=north, text={coul}, inner sep=1pt, yshift=-{decale + pas * k}pt] at (rel axis cs:0.5,0) {{{texte}}};"
            for k, (texte, coul) in enumerate(lignes)]


def figure(corps):
    return "\n".join([r"\begin{tikzpicture}"] + corps + [r"\end{axis}", r"\end{tikzpicture}"])


def mat(lignes):
    return r"\begin{pmatrix} " + r" \\ ".join(" & ".join(str(c).replace("-", "-") for c in l) for l in lignes) + r" \end{pmatrix}"


# ---------------------------------------------------------------------------
# Exercice 1 : matrice 2 × 2, valeurs propres, puissances
# ---------------------------------------------------------------------------
def ex1_enonce():
    e1, e2 = (1, 0), (0, 1)
    a1, a2 = mul(EX1_A, e1), mul(EX1_A, e2)
    c = repere(-0.6, 5.7, -0.6, 5.7, xs=(2, 3, 4, 5), ys=(2, 3, 4, 5), grille=(0, 5, 0, 5))
    c.append(rf"\fill[otMuted, fill opacity=0.18] (0,0) rectangle (1,1);")
    c.append(rf"\draw[{BLEU}, line width=1pt, fill={BLEU}, fill opacity=0.08] (0,0) -- {p(*a1)} -- {p(a1[0] + a2[0], a1[1] + a2[1])} -- {p(*a2)} -- cycle;")
    c.append(fleche((0, 0), e1, "otInk"))
    c.append(fleche((0, 0), e2, "otInk"))
    c.append(fleche((0, 0), a1, BLEU, "1.5pt"))
    c.append(fleche((0, 0), a2, ORANGE, "1.5pt"))
    c.append(etiq(0.5, 0, r"$e_1$", "north"))
    c.append(etiq(0, 0.5, r"$e_2$", "east"))
    c.append(etiq(*a1, r"$Ae_1$", "north west", coul=BLEU))
    c.append(etiq(0.95, 3.05, r"$Ae_2$", "south east", coul=ORANGE))
    c += lignes_sous(6.6, 5.3, [(rf"$A = {mat(EX1_A)}$", "otInk")], pas=0)
    c += lignes_sous(6.6, 3.4, [(r"$Ae_1 = (4, 2)$", BLEU), (r"$Ae_2 = (1, 3)$", ORANGE)], pas=0.72)
    c += lignes_sous(6.6, 1.75, [("en gris : le carré unité", "otMuted"), ("en bleu : son image par $A$", BLEU)], pas=0.6, police=PETIT)
    return tikz(0.62, c)


def ex1_polynome():
    def chi(l):
        return l * l - 7 * l + 10
    c = [axe(-0.4, 7.6, -3.4, 11.5, [1, 2, 3, 4, 5, 6, 7], [-2, 2, 4, 6, 8], r"$\lambda$", "", w=6.2, h=4.2)]
    c.append(courbe(chi, 0, 7.07, f"{BLEU}, line width=1.4pt"))
    c.append(pnt(2, 0, ROUGE))
    c.append(pnt(5, 0, ROUGE))
    c.append(rf"  \draw[guide] (axis cs:3.5,0) -- (axis cs:3.5,-2.25);")
    c.append(pnt(3.5, -2.25, BLEU))
    c.append(noeud(5.5, 7, r"$\chi_A$", "center", coul=BLEU, fond=False))
    c += legende([(r"$\chi_A(\lambda) = \lambda^2 - 7\lambda + 10 = (\lambda - 2)(\lambda - 5)$", "otInk"),
                  (r"les racines $2$ et $5$ (en rouge) sont les valeurs propres de $A$", ROUGE)])
    return figure(c)


def ex1_propres():
    v5, v2 = EX1_V[5], EX1_V[2]
    c = repere(-1.6, 5.8, -4.7, 5.8, xs=(1, 2, 3, 4, 5), ys=(-4, -3, -2, 2, 3, 4, 5), grille=(0, 5, -4, 5))
    c.append(droite(1, 1, -1.4, 5.6, BLEU))
    c.append(droite(1, -2, -0.7, 2.2, ORANGE))
    c.append(image((0, 0), mul(EX1_A, v5), BLEU))
    c.append(image((0, 0), mul(EX1_A, v2), ORANGE))
    c.append(fleche((0, 0), v5, BLEU, "1.4pt"))
    c.append(fleche((0, 0), v2, ORANGE, "1.4pt"))
    c.append(etiq(1.35, 0.5, r"$v_1$", "center", coul=BLEU))
    c.append(etiq(1.45, -1.45, r"$v_2$", "center", coul=ORANGE))
    c.append(etiq(5.1, 4.95, r"$Av_1 = 5v_1$", "north west", coul=BLEU))
    c.append(etiq(2.35, -4.05, r"$Av_2 = 2v_2$", "north west", coul=ORANGE))
    c.append(etiq(-1.45, -1.45, r"$E_5$", "east", coul=BLEU))
    c.append(etiq(-0.7, 1.4, r"$E_2$", "south east", coul=ORANGE))
    return tikz(0.5, c)


def ex1_changement_base():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    noeuds = {"X": (0, 2.2, r"$X$"), "AX": (4.4, 2.2, r"$AX$"), "Xp": (0, 0, r"$X'$"), "DXp": (4.4, 0, r"$DX'$")}
    for cle, (x, y, txt) in noeuds.items():
        t.append(rf"\node[draw=otMuted, line width=0.7pt, rounded corners=3pt, minimum width=1.1cm, minimum height=0.7cm, inner sep=2pt] ({cle}) at ({x},{y}) {{{txt}}};")
    fl = r"line width=1.1pt, -{Stealth[length=2.6mm]}"
    t.append(rf"\draw[otInk, {fl}] (X) -- node[above, inner sep=3pt] {{$A$}} (AX);")
    t.append(rf"\draw[{BLEU}, {fl}] (Xp) -- node[below, inner sep=3pt, text={BLEU}] {{$D = {mat(((5, 0), (0, 2)))}$}} (DXp);")
    t.append(rf"\draw[{ORANGE}, {fl}] (X) -- node[left, inner sep=3pt, text={ORANGE}] {{$P^{{-1}}$}} (Xp);")
    t.append(rf"\draw[{ORANGE}, {fl}] (DXp) -- node[right, inner sep=3pt, text={ORANGE}] {{$P$}} (AX);")
    t.append(rf"\node[anchor=west, text=otMuted, font={PETIT}] at (5.15,2.2) {{base $(e_1, e_2)$}};")
    t.append(rf"\node[anchor=west, text=otMuted, font={PETIT}] at (5.15,0) {{base $(v_1, v_2)$}};")
    t.append(rf"\node[anchor=north, text=otInk] at (2.2,-1.45) {{$P = {mat(((1, 1), (1, -2)))}$ \quad $A = PDP^{{-1}}$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex1_rapports():
    pts = []
    for n in EX1_N:
        x, y = puissance_e1(n)
        pts.append((n, float(y / x)))
    c = [axe(-0.3, 6.7, 0, 1.18, list(EX1_N)[1:], [0.5, 1], r"$n$", "", w=6.0, h=3.8)]
    c.append(rf"  \draw[asymptote] (axis cs:0,1) -- (axis cs:6.5,1);")
    c.append(rf"  \addplot[{BLEU}, line width=0.8pt, dash pattern=on 2pt off 1.6pt] coordinates {{{' '.join(f'({n},{r4(r)})' for n, r in pts)}}};")
    for n, r in pts:
        c.append(pnt(n, r, BLEU))
    c.append(noeud(1, 0.5, r"$\frac{1}{2}$", "north west", coul=BLEU))
    c.append(noeud(2, pts[2][1], r"$\frac{7}{9}$", "north west", coul=BLEU))
    c += legende([(r"$A^n e_1 = (x_n, y_n)$ : le rapport $\frac{y_n}{x_n}$ tend vers $1$", BLEU),
                  (r"$A^n e_1$ se rapproche de la droite propre $E_5$ ($y = x$)", "otInk")])
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 2 : matrice 3 × 3 symétrique (vue en perspective)
# ---------------------------------------------------------------------------
def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


S3, S2, S6 = sqrt(3), sqrt(2), sqrt(6)
N_HAT = (1 / S3, 1 / S3, 1 / S3)              # normale au plan x + y + z = 0
VERS_OEIL = (-1 / S2, 0, 1 / S2)              # direction du plan tournée vers l'observateur
DROITE = (1 / S6, -2 / S6, 1 / S6)            # direction du plan vue horizontale, vers la droite
ELEV = radians(30)                            # le plan est vu de 30° au-dessus
HAUT = tuple(N_HAT[i] * cos(ELEV) - VERS_OEIL[i] * sin(ELEV) for i in range(3))
OEIL = tuple(VERS_OEIL[i] * cos(ELEV) + N_HAT[i] * sin(ELEV) for i in range(3))
PATCH = 1.5                                   # le morceau de plan dessiné : s v1 + t v2, |s|, |t| ⩽ 1,5


def proj(X):
    return (dot(X, DROITE), dot(X, HAUT))


def p3(X):
    return p(*proj(X))


def comb(s, a, t, b):
    return tuple(s * a[i] + t * b[i] for i in range(3))


def plan_e1(c):
    v1, v2 = EX2_V[0], EX2_V[1]
    coins = [comb(s * PATCH, v1, t * PATCH, v2) for s, t in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
    c.append(rf"\draw[{VERT}, line width=1pt, fill=otGreen, fill opacity=0.16] {' -- '.join(p3(X) for X in coins)} -- cycle;")
    return coins


def ex2_enonce():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    cote = 0.72
    x0, y0 = 1.0, 0.0
    for i in range(3):
        for j in range(3):
            fond = f"{BLEU}!14" if i == j else "otMuted!10"
            t.append(rf"\draw[otMuted, line width=0.6pt, fill={fond}] ({x0 + j * cote:.3f},{y0 - i * cote:.3f}) rectangle ({x0 + (j + 1) * cote:.3f},{y0 - (i + 1) * cote:.3f});")
            coul = BLEU if i == j else "otInk"
            t.append(rf"\node[text={coul}] at ({x0 + (j + 0.5) * cote:.3f},{y0 - (i + 0.5) * cote:.3f}) {{${EX2_A[i][j]}$}};")
    t.append(rf"\node[anchor=east] at ({x0 - 0.12:.3f},{y0 - 1.5 * cote:.3f}) {{$A =$}};")
    t.append(rf"\node[anchor=west] at ({x0 + 3 * cote + 0.6:.3f},{y0 - 1.5 * cote:.3f}) {{$A{mat((('x',), ('y',), ('z',)))} = {mat((('2x + y + z',), ('x + 2y + z',), ('x + y + 2z',)))}$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def noms_v1_v2(c, coins, coul=VERT):
    """Noms courts de v1 et v2, sous leurs flèches, à l'intérieur du morceau de plan ; E1 à gauche."""
    x1, y1 = proj(EX2_V[0])
    c.append(etiq(x1 + 0.05, y1 - 0.08, r"$v_1$", "north west", coul=coul))
    c.append(etiq(-x1 - 0.05, y1 - 0.08, r"$v_2$", "north east", coul=coul))
    xg, yg = proj(coins[3])
    c.append(etiq(xg, yg, r"$E_1$", "east", coul=VERT))


def ex2_plan():
    c = []
    coins = plan_e1(c)
    v1, v2 = EX2_V[0], EX2_V[1]
    c.append(fleche((0, 0), proj(v1), VERT, "1.5pt"))
    c.append(fleche((0, 0), proj(v2), VERT, "1.5pt"))
    c.append(point(0, 0, "otInk"))
    c.append(etiq(0, -0.05, r"$O$", "north", fond=False))
    noms_v1_v2(c, coins)
    y_bas = min(proj(X)[1] for X in coins)
    c += lignes_sous(0, y_bas - 0.35, [(r"$v_1 = (1, -1, 0)$ et $v_2 = (0, 1, -1)$", VERT),
                                       (r"engendrent le plan $E_1$ : $x + y + z = 0$", VERT)], pas=0.62, ancre="north")
    return tikz(0.75, c)


def droite_e4(c, t_bas=-1.1, t_haut=1.55):
    """La droite E4 = Vect(1, 1, 1) : la partie sous le plan, cachée par le morceau dessiné, est en pointillés."""
    h = S3 * cos(ELEV)                        # (1, 1, 1) monte de √3 cos 30° à l'écran
    y_bord = min(proj(X)[1] for X in (comb(s * PATCH, EX2_V[0], t * PATCH, EX2_V[1]) for s in (-1, 1) for t in (-1, 1)))
    t_cache = y_bord / h                      # sommet bas du losange, sur la verticale de O
    c.append(rf"\draw[{BLEU}, line width=1.2pt] {p(0, t_bas * h)} -- {p(0, t_cache * h)};")
    c.append(rf"\draw[{BLEU}, line width=1.2pt, dash pattern=on 3pt off 2.5pt] {p(0, t_cache * h)} -- (0,0);")
    c.append(rf"\draw[{BLEU}, line width=1.2pt] (0,0) -- {p(0, t_haut * h)};")
    return h


def angle_droit(c):
    """Angle droit entre E4 et v1 (qui est dans E1), posé sur la flèche de v1."""
    e = 0.3
    u1 = tuple(x / S2 for x in EX2_V[0])
    a = proj(tuple(e * x for x in u1))
    b = proj(tuple(e * (u1[i] + N_HAT[i]) for i in range(3)))
    d = proj(tuple(e * x for x in N_HAT))
    c.append(rf"\draw[otInk, line width=0.6pt] {p(*a)} -- {p(*b)} -- {p(*d)};")


def ex2_droite():
    c = []
    coins = plan_e1(c)
    h = droite_e4(c)
    angle_droit(c)
    v1, v2, v3 = EX2_V
    c.append(fleche((0, 0), proj(v1), VERT, "1.3pt"))
    c.append(fleche((0, 0), proj(v2), VERT, "1.3pt"))
    c.append(fleche((0, 0), proj(v3), BLEU, "1.5pt"))
    c.append(point(0, 0, "otInk"))
    noms_v1_v2(c, coins)
    c.append(etiq(0.12, h, r"$v_3 = (1, 1, 1)$", "west", coul=BLEU))
    c.append(etiq(0, 1.55 * h, r"droite $E_4$", "south", coul=BLEU))
    c += lignes_sous(0, -1.1 * h - 0.3, [(r"$E_4$ est orthogonale au plan $E_1$ ;", "otInk"),
                                         (r"en pointillés : la partie de $E_4$ cachée par le plan", "otMuted")], pas=0.62, ancre="north")
    return tikz(0.75, c)


def ex2_diagonale():
    c = []
    coins = plan_e1(c)
    v1, v2, v3 = EX2_V
    h = droite_e4(c, t_bas=-1.0, t_haut=4.35)
    c.append(image((0, 0), proj(mul(EX2_A, v3)), BLEU))
    c.append(fleche((0, 0), proj(v3), BLEU, "1.5pt"))
    c.append(image((0, 0), proj(mul(EX2_A, v1)), VERT))
    c.append(image((0, 0), proj(mul(EX2_A, v2)), VERT))
    c.append(fleche((0, 0), proj(v1), VERT, "1.5pt"))
    c.append(fleche((0, 0), proj(v2), VERT, "1.5pt"))
    c.append(point(0, 0, "otInk"))
    noms_v1_v2(c, coins)
    c.append(etiq(0.2, h, r"$v_3$", "west", coul=BLEU))
    c.append(etiq(0.3, 4 * h - 0.1, r"$Av_3 = 4v_3$", "west", coul=BLEU))
    c += lignes_sous(0, -1.0 * h - 0.3, [(r"$Av_1 = v_1$ et $Av_2 = v_2$ : le plan $E_1$ ne bouge pas", VERT),
                                         (r"$Av_3 = 4v_3$ : la droite $E_4$ est étirée $4$ fois", BLEU)], pas=0.62, ancre="north")
    return tikz(0.62, c)


def ex2_inverse():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    cote = 0.5
    cinq_moins = tuple(tuple(5 * (i == j) - EX2_A[i][j] for j in range(3)) for i in range(3))
    produit = tuple(tuple(sum(EX2_A[i][k] * cinq_moins[k][j] for k in range(3)) for j in range(3)) for i in range(3))
    blocs = [(EX2_A, r"$A$", 0.0), (cinq_moins, r"$5I_3 - A$", 2.35), (produit, r"$4I_3$", 4.95)]
    for M, nom, x0 in blocs:
        for i in range(3):
            for j in range(3):
                fond = f"{BLEU}!14" if i == j else "otMuted!10"
                t.append(rf"\draw[otMuted, line width=0.6pt, fill={fond}] ({x0 + j * cote:.3f},{-i * cote:.3f}) rectangle ({x0 + (j + 1) * cote:.3f},{-(i + 1) * cote:.3f});")
                t.append(rf"\node[font={PETIT}, text={'otNavy' if i == j else 'otInk'}] at ({x0 + (j + 0.5) * cote:.3f},{-(i + 0.5) * cote:.3f}) {{${M[i][j]}$}};")
        t.append(rf"\node[anchor=south, text=otInk] at ({x0 + 1.5 * cote:.3f},0.08) {{{nom}}};")
    t.append(r"\node at (1.92,-0.75) {$\times$};")
    t.append(r"\node at (4.42,-0.75) {$=$};")
    t.append(rf"\node[anchor=north, text={BLEU}] at (3.2,-1.75) {{donc $A^{{-1}} = \frac{{1}}{{4}}\left(5I_3 - A\right)$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 3 : diagonalisable ou non
# ---------------------------------------------------------------------------
def carre_image(c, M, dx, coul):
    s = [(0, 0), (1, 0), (1, 1), (0, 1)]
    c.append(rf"\fill[otMuted, fill opacity=0.2] {' -- '.join(p(x + dx, y) for x, y in s)} -- cycle;")
    im = [mul(M, v) for v in s]
    c.append(rf"\draw[{coul}, line width=1pt, fill={coul}, fill opacity=0.12] {' -- '.join(p(x + dx, y) for x, y in im)} -- cycle;")


def petit_repere(c, dx, x0, x1, y0, y1):
    c.append(rf"\draw[otMuted, line width=0.5pt, -{{Stealth[length=1.6mm]}}] {p(dx + x0, 0)} -- {p(dx + x1, 0)};")
    c.append(rf"\draw[otMuted, line width=0.5pt, -{{Stealth[length=1.6mm]}}] {p(dx, y0)} -- {p(dx, y1)};")


def ex3_enonce():
    c = []
    panneaux = [(EX3_M1, 0.0, (-0.4, 4.6, -1.5, 1.6), "M_1"), (EX3_M2, 7.2, (-1.6, 1.6, -0.4, 1.6), "M_2"),
                (EX3_M3, 10.6, (-0.4, 3.6, -0.4, 3.6), "M_3")]
    for M, dx, (x0, x1, y0, y1), nom in panneaux:
        petit_repere(c, dx, x0, x1, y0, y1)
        carre_image(c, M, dx, BLEU)
        c.append(rf"\node[anchor=south, text=otInk] at {p(dx + (x0 + x1) / 2, 4.1)} {{${nom} = {mat(M)}$}};")
    return tikz(0.55, c)


def ex3_cisaillement():
    c = repere(-1.6, 4.3, -2.7, 1.7, xs=(1, 2, 3), ys=(-2, -1, 1), gx="south")
    w = (1, -1)
    c.append(droite(1, -1, -1.5, 2.4, ORANGE))
    c.append(image((0, 0), mul(EX3_M1, w), ORANGE))
    c.append(fleche((0, 0), w, ORANGE, "1.4pt"))
    c.append(fleche((0, 0), mul(EX3_M1, (1, 0)), "otMuted", "1.2pt"))
    c.append(fleche((0, 0), (1, 0), "otInk", "1.4pt"))
    c.append(etiq(0.45, -1.1, r"$w$", "center", coul=ORANGE))
    c.append(etiq(2.3, -1.9, r"$M_1w = 2w$", "west", coul=ORANGE))
    c.append(etiq(0.5, 0, r"$e_1$", "south", coul="otInk"))
    c.append(etiq(3, -1, r"$M_1e_1 = (3, -1)$", "north west", coul="otMuted"))
    c.append(etiq(-1.55, 1.5, r"$E_2$ : $y = -x$", "east", coul=ORANGE))
    return tikz(0.8, c)


def ex3_rotation():
    u = EX3_U
    vs = [u]
    for _ in range(3):
        vs.append(mul(EX3_M2, vs[-1]))
    r = sqrt(u[0] ** 2 + u[1] ** 2)
    c = repere(-2.9, 3.0, -2.9, 3.0, grille=(-2, 2, -2, 2))
    c.append(rf"\draw[otMuted, line width=0.7pt, dash pattern=on 3pt off 2pt] (0,0) circle ({r4(r)});")
    couls = [BLEU, ORANGE, VERT, ROUGE]
    noms = [r"$u$", r"$M_2u$", r"$M_2^2u = -u$", r"$M_2^3u$"]
    ancres = ["west", "south", "east", "north"]
    for k, (v, coul, nom, an) in enumerate(zip(vs, couls, noms, ancres)):
        c.append(fleche((0, 0), v, coul, "1.4pt"))
        c.append(etiq(v[0] * 1.06, v[1] * 1.06, nom, an, coul=coul))
    a0 = degrees(atan2(u[1], u[0]))
    c.append(rf"\draw[otInk, line width=0.8pt, -{{Stealth[length=2mm]}}] ({r4(0.9 * cos(radians(a0 + 12)))},{r4(0.9 * sin(radians(a0 + 12)))}) arc[start angle={a0 + 12:.2f}, end angle={a0 + 78:.2f}, radius=0.9];")
    return tikz(0.72, c)


def ex3_symetrique():
    c = repere(-3.0, 3.1, -3.0, 3.1, xs=(-2, 2), ys=(-2, 2))
    c.append(droite(1, 1, -2.7, 2.7, BLEU))
    c.append(droite(1, -1, -2.7, 2.7, ORANGE))
    c.append(rf"\draw[otMuted, line width=0.8pt] (0,0) circle (1);")
    ell = " -- ".join(p(*mul(EX3_M3, (cos(2 * pi * k / 120), sin(2 * pi * k / 120)))) for k in range(120))
    c.append(rf"\draw[{BLEU}, line width=1.3pt] {ell} -- cycle;")
    w1, w2 = (1 / sqrt(2), 1 / sqrt(2)), (1 / sqrt(2), -1 / sqrt(2))
    c.append(image((0, 0), mul(EX3_M3, w1), BLEU))
    c.append(fleche((0, 0), w1, BLEU, "1.4pt"))
    c.append(image((0, 0), mul(EX3_M3, w2), ORANGE))
    c.append(fleche((0, 0), w2, ORANGE, "1.4pt"))
    e = 0.22
    c.append(rf"\draw[otInk, line width=0.6pt] {p(e * w1[0], e * w1[1])} -- {p(e * (w1[0] + w2[0]), e * (w1[1] + w2[1]))} -- {p(e * w2[0], e * w2[1])};")
    c.append(etiq(0.62, 0.24, r"$w_1$", "center", coul=BLEU))
    c.append(etiq(0.62, -0.24, r"$w_2$", "center", coul=ORANGE))
    c.append(etiq(2.75, 2.75, r"$E_3$", "south", coul=BLEU))
    c.append(etiq(-2.75, 2.75, r"$E_{-1}$", "south", coul=ORANGE))
    c += lignes_sous(-3.0, -3.45, [(r"en gris : le cercle unité ; en bleu : son image par $M_3$", "otInk"),
                                   (r"$M_3w_1 = 3w_1$ : demi-grand axe $3$, sur $E_3$", BLEU),
                                   (r"$M_3w_2 = -w_2$ : demi-petit axe $1$, sur $E_{-1}$", ORANGE)], pas=0.55, police=PETIT)
    return tikz(0.9, c)


# ---------------------------------------------------------------------------
# Exercice 4 : système différentiel X' = AX
# ---------------------------------------------------------------------------
def ex4_enonce():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    boite = "draw=otNavy, line width=1pt, rounded corners=5pt, minimum width=2.3cm, minimum height=1.1cm, fill=otSky"
    t.append(rf"\node[{boite}, align=center] (c1) at (0,0) {{compartiment 1\\$x(t)$}};")
    t.append(rf"\node[{boite}, align=center] (c2) at (4.6,0) {{compartiment 2\\$y(t)$}};")
    fl = r"line width=1.1pt, -{Stealth[length=2.6mm]}"
    t.append(rf"\draw[{BLEU}, {fl}] ([yshift=8pt]c1.east) -- node[above, text={BLEU}, inner sep=3pt] {{$x$}} ([yshift=8pt]c2.west);")
    t.append(rf"\draw[{ORANGE}, {fl}] ([yshift=-8pt]c2.west) -- node[below, text={ORANGE}, inner sep=3pt] {{$y$}} ([yshift=-8pt]c1.east);")
    t.append(rf"\draw[otMuted, {fl}] (c1.south) -- node[right, text=otMuted, inner sep=3pt] {{$x$}} ++(0,-0.9);")
    t.append(rf"\draw[otMuted, {fl}] (c2.south) -- node[right, text=otMuted, inner sep=3pt] {{$y$}} ++(0,-0.9);")
    t.append(rf"\node[anchor=north, text=otMuted, font={PETIT}] at (2.3,-1.65) {{débits en mg par heure ; flèches grises : élimination}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def ex4_champ():
    c = repere(-3.3, 3.5, -3.3, 3.5)
    c.append(droite(1, 1, -3.1, 3.1, BLEU, "line width=1.1pt"))
    c.append(droite(1, -1, -3.1, 3.1, ORANGE, "line width=1.1pt"))
    for i in range(-3, 4):
        for j in range(-3, 4):
            if (i, j) == (0, 0) or abs(i) + abs(j) > 4:
                continue
            vx, vy = mul(EX4_A, (i, j))
            n = sqrt(vx * vx + vy * vy)
            ln = 0.42
            coul = BLEU if i == j else (ORANGE if i == -j else "otMuted")
            c.append(rf"\draw[{coul}, line width=0.8pt, -{{Stealth[length=1.7mm]}}] {p(i, j)} -- {p(i + ln * vx / n, j + ln * vy / n)};")
    c.append(etiq(2.85, 2.85, r"$E_{-1}$", "north west", coul=BLEU))
    c.append(etiq(2.85, -2.85, r"$E_{-3}$", "south west", coul=ORANGE))
    return tikz(0.6, c)


def trajectoire(a, b, t0=0.0, t1=6.0, n=160):
    return [ex4_sol(a, b, t0 + (t1 - t0) * k / n) for k in range(n + 1)]


ANGLES_PORTRAIT = (15, 45, 75, 105, 135, 165, 195, 225, 255, 285, 315, 345)


def ex4_portrait():
    c = repere(-3.3, 3.5, -3.3, 3.5)
    c.append(droite(1, 1, -3.1, 3.1, BLEU, "line width=1.1pt"))
    c.append(droite(1, -1, -3.1, 3.1, ORANGE, "line width=1.1pt"))
    for ang in ANGLES_PORTRAIT:
        x0, y0 = 3 * cos(radians(ang)), 3 * sin(radians(ang))
        a, b = (x0 + y0) / 2, (x0 - y0) / 2
        if abs(a) < 1e-9 or abs(b) < 1e-9:
            continue
        pts = trajectoire(a, b)
        c.append(rf"\draw[otInk, line width=0.9pt] {' -- '.join(p(*q) for q in pts)};")
        k = 18
        c.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2.2mm]}}] {p(*pts[k])} -- {p(*pts[k + 1])};")
        c.append(point(x0, y0, "otInk", "1.5pt"))
    c.append(etiq(2.85, 2.85, r"$E_{-1}$", "north west", coul=BLEU))
    c.append(etiq(2.85, -2.85, r"$E_{-3}$", "south west", coul=ORANGE))
    return tikz(0.6, c)


def ex4_courbes():
    c = [axe(-0.15, 4.3, 0, 3.4, [1, 2, 3, 4], [1, 2, 3], r"$t$ (h)", "", w=6.0, h=3.9)]
    c.append(courbe(ex4_x, 0, 4.1, f"{BLEU}, line width=1.4pt"))
    c.append(courbe(ex4_y, 0, 4.1, f"{ORANGE}, line width=1.4pt"))
    c.append(rf"  \draw[guide] (axis cs:{r4(T_MAX)},0) -- (axis cs:{r4(T_MAX)},{r4(ex4_y(T_MAX))});")
    c.append(pnt(0, 3, BLEU))
    c.append(pnt(0, 1, ORANGE))
    c.append(pnt(T_MAX, ex4_y(T_MAX), ROUGE))
    c.append(noeud(1.25, ex4_x(1.25), r"$x(t)$", "south west", coul=BLEU))
    c.append(noeud(0.9, ex4_y(0.9), r"$y(t)$", "north east", coul=ORANGE))
    c += legende([(r"maximum de $y$ en $t = \frac{1}{2}\ln\frac{3}{2} \approx 0{,}20$ h : $y \approx 1{,}09$ mg", ROUGE),
                  (r"$x(0) = 3$ mg et $y(0) = 1$ mg ; les deux tendent vers $0$", "otInk")])
    return figure(c)


def ex4_trajectoire():
    c = repere(-0.4, 3.6, -0.4, 3.0, xs=(1, 2, 3), ys=(1, 2), grille=(0, 3, 0, 2))
    c.append(droite(1, 1, 0, 2.75, BLEU, "line width=1.1pt"))
    pts = trajectoire(2, 1, 0, 6)
    c.append(rf"\draw[otInk, line width=1.3pt] {' -- '.join(p(*q) for q in pts)};")
    for t in EX4_T:
        x, y = ex4_sol(2, 1, t)
        c.append(point(x, y, ROUGE))
    noms = {0: r"$t = 0$", 0.5: r"$t = 0{,}5$", 1: r"$t = 1$", 2: r"$t = 2$"}
    ancres = {0: "west", 0.5: "north west", 1: "north west", 2: "north west"}
    for t in EX4_T:
        c.append(etiq(*ex4_sol(2, 1, t), noms[t], ancres[t], coul=ROUGE, police=PETIT))
    c.append(etiq(2.75, 2.75, r"$E_{-1}$ : $y = x$", "west", coul=BLEU))
    c += lignes_sous(-0.4, -0.75, [(r"$x - y = 2e^{-3t}$ tend vers $0$ plus vite que $x + y = 4e^{-t}$", "otInk")], police=PETIT)
    return tikz(1.3, c)


# ---------------------------------------------------------------------------
# Carte de la page
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Diagonalisation};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Supérieur};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Matrice 2 × 2, puissances", "Matrice 3 × 3", "Diagonalisable ou non", "Sujet type concours"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    ox, oy, k = 6.3, 2.2, 0.36
    t.append(rf"\draw[otMuted, line width=0.6pt] ({ox - 0.5:.2f},{oy}) -- ({ox + 2.2:.2f},{oy});")
    t.append(rf"\draw[otMuted, line width=0.6pt] ({ox},{oy - 1.6:.2f}) -- ({ox},{oy + 2.2:.2f});")
    for (vx, vy), lam, coul in (((1, 1), 5, BLEU), ((1, -2), 2, ORANGE)):
        t.append(rf"\draw[{coul}, line width=0.8pt, dash pattern=on 3pt off 2pt] ({ox - 0.55 * vx / abs(vy):.3f},{oy - 0.55 * vy / abs(vy):.3f}) -- ({ox + k * (lam + 0.6) * vx:.3f},{oy + k * (lam + 0.6) * vy:.3f});")
        t.append(rf"\draw[{coul}!40, line width=3pt, -{{Stealth[length=3mm]}}] ({ox},{oy}) -- ({ox + k * lam * vx:.3f},{oy + k * lam * vy:.3f});")
        t.append(rf"\draw[{coul}, line width=1.4pt, -{{Stealth[length=2.4mm]}}] ({ox},{oy}) -- ({ox + k * vx:.3f},{oy + k * vy:.3f});")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "matrice-2x2-image-du-carre-unite-par-a": ex1_enonce(),
    "polynome-caracteristique-racines-2-et-5-valeurs-propres": ex1_polynome(),
    "vecteurs-propres-droites-propres-av-egal-5v-et-2v": ex1_propres(),
    "changement-de-base-a-egal-p-d-p-moins-1": ex1_changement_base(),
    "puissances-de-a-direction-de-a-puissance-n-e1": ex1_rapports(),
    "matrice-3x3-symetrique-a-diagonaliser": ex2_enonce(),
    "sous-espace-propre-plan-x-plus-y-plus-z-egal-0": ex2_plan(),
    "droite-propre-orthogonale-au-plan-propre": ex2_droite(),
    "base-de-vecteurs-propres-matrice-diagonale-1-1-4": ex2_diagonale(),
    "inverse-par-polynome-annulateur-a-fois-5i-moins-a": ex2_inverse(),
    "trois-matrices-2x2-image-du-carre-unite": ex3_enonce(),
    "matrice-non-diagonalisable-une-seule-droite-propre": ex3_cisaillement(),
    "rotation-d-un-quart-de-tour-aucune-valeur-propre-reelle": ex3_rotation(),
    "matrice-symetrique-cercle-image-ellipse-axes-propres": ex3_symetrique(),
    "deux-compartiments-systeme-differentiel-lineaire": ex4_enonce(),
    "champ-de-vecteurs-ax-et-droites-propres": ex4_champ(),
    "portrait-de-phase-trajectoires-tangentes-a-y-egal-x": ex4_portrait(),
    "solutions-x-t-et-y-t-maximum-de-y": ex4_courbes(),
    "trajectoire-depuis-3-1-vers-l-origine": ex4_trajectoire(),
    "carte-exercices-diagonalisation-valeurs-propres": carte(),
}
