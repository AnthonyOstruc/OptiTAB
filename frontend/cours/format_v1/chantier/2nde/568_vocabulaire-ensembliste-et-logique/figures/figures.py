# -*- coding: utf-8 -*-
"""Figures de la notion 568 « Vocabulaire ensembliste et logique » (Seconde, programme 2026).

Compilation : python ../../../outils/figures_livre.py <dossier_notion> [noms…] [--planche]
Toutes les positions et les contenus (éléments des ensembles, bornes) sont calculés à partir des données.
"""
from fractions import Fraction

PREAMBULE_EXTRA = r"""
\tikzset{
  axe/.style={otMuted,line width=.7pt,-{Stealth[length=2.2mm]}},
  grad/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,inner sep=1pt},
  cel/.style={draw=otRule,line width=.6pt,minimum width=1.55cm,minimum height=.62cm,inner sep=1pt,font=\small},
}
"""
FIGURES = {}
ORANGE = "otOrange!85!black"


def f(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


# ------------------------------------------------------------------ ensembles de nombres emboîtés
def emboites(elements):
    """elements = {"N": [...], "Z": [...], "D": [...], "Q": [...], "R": [...]} (textes LaTeX)."""
    boites = [("R", 0, 0, 9.0, 5.0), ("Q", .25, .25, 7.4, 4.2), ("D", .5, .5, 5.8, 3.4),
              ("Z", .75, .75, 4.2, 2.6), ("N", 1.0, 1.0, 2.6, 1.8)]
    couleurs = {"R": "otNavy", "Q": "otGreenDark", "D": ORANGE, "Z": "otRed!85!black", "N": "otNavy"}
    fonds = {"R": "otSky!60", "Q": "white", "D": "otSky!60", "Z": "white", "N": "otSky!60"}
    L = [r"\begin{tikzpicture}[font=\normalsize]"]
    for nom, x0, y0, w, h in boites:
        L.append(r"\draw[%s,line width=.9pt,fill=%s,rounded corners=6pt] (%s,%s) rectangle (%s,%s);"
                 % (couleurs[nom], fonds[nom], f(x0), f(y0), f(x0 + w), f(y0 + h)))
        L.append(r"\node[anchor=north west,text=%s,inner sep=1pt] at (%s,%s) {$\mathbb{%s}$};"
                 % (couleurs[nom], f(x0 + .12), f(y0 + h - .08), nom))
    # zones libres : intérieur de N, puis bande droite de chaque anneau
    zones = {"N": (2.3, 1.75), "Z": (4.28, 1.9), "D": (5.63, 1.9), "Q": (6.98, 1.9), "R": (8.33, 1.9)}
    for nom, liste in elements.items():
        x, yc = zones[nom]
        n = len(liste)
        for k, t in enumerate(liste):
            y = yc + (n - 1) * .36 - k * .72
            if nom == "N":
                x, y = 1.75 + k * 1.1, 1.75
            L.append(r"\node[text=otInk] at (%s,%s) {%s};" % (f(x), f(y), t))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["c568_nombres"] = emboites({"N": ["$0$", "$7$"], "Z": ["$-3$", "$-12$"], "D": ["$0{,}25$", "$-1{,}7$"],
                                    "Q": [r"$\frac{1}{3}$", r"$-\frac{2}{7}$"], "R": [r"$\sqrt{2}$", r"$\pi$"]})
FIGURES["e568_nombres"] = emboites({"N": ["$5$", r"$\sqrt{9}$"], "Z": ["$-4$"], "D": [r"$\frac{3}{4}$", "$-2{,}5$"],
                                    "Q": [r"$\frac{2}{3}$"], "R": [r"$\sqrt{5}$", r"$\frac{\pi}{2}$"]})


# ------------------------------------------------------------------ diagrammes (ensembles A et B dans E)
CA, CB, R = (-.65, 0), (.65, 0), 1.15
FENTE = (-2.6, -1.6, 2.6, 1.6)
CASES = {"A": [(-1.35, .35), (-1.35, -.35), (-.88, .78), (-.88, -.78)],
         "AB": [(0, .42), (0, -.42), (0, 0)],
         "B": [(1.35, .35), (1.35, -.35), (.88, .78), (.88, -.78)],
         "E": [(-2.2, -1.22), (2.2, -1.22), (-2.2, 0), (2.2, 0), (0, 1.36), (0, -1.36)]}


def ombre(zone):
    x0, y0, x1, y1 = FENTE
    cA = "(%s,%s) circle (%s)" % (f(CA[0]), f(CA[1]), f(R))
    cB = "(%s,%s) circle (%s)" % (f(CB[0]), f(CB[1]), f(R))
    rect = "(%s,%s) rectangle (%s,%s)" % (f(x0), f(y0), f(x1), f(y1))
    if zone == "AB":
        return [r"\begin{scope}\clip %s; \fill[otGreen!40] %s;\end{scope}" % (cA, cB)]
    if zone == "A":
        return [r"\fill[otGreen!40] %s;" % cA]
    if zone == "union":
        return [r"\fill[otGreen!40] %s %s;" % (cA, cB)]
    if zone == "nonA":
        return [r"\fill[otGreen!40,even odd rule] %s %s;" % (rect, cA)]
    if zone == "ni":
        return [r"\fill[otGreen!40] %s;" % rect, r"\fill[white] %s %s;" % (cA, cB)]
    return []


def venn(contenu, zone=None, noms=("A", "B"), titre=None, univers="E", univers_en_bas=False):
    """contenu = {"A": [...], "AB": [...], "B": [...], "E": [...]} : textes placés dans chaque zone."""
    x0, y0, x1, y1 = FENTE
    L = [r"\begin{tikzpicture}[font=\normalsize]"]
    L += ombre(zone)
    L.append(r"\draw[otMuted,line width=.7pt,rounded corners=3pt] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x1), f(y1)))
    L.append(r"\draw[otNavy,line width=1pt] (%s,%s) circle (%s);" % (f(CA[0]), f(CA[1]), f(R)))
    L.append(r"\draw[otOrange,line width=1pt] (%s,%s) circle (%s);" % (f(CB[0]), f(CB[1]), f(R)))
    L.append(r"\node[text=otNavy,font=\bfseries] at (-1.95,1.05) {$%s$};" % noms[0])
    L.append(r"\node[text=%s,font=\bfseries] at (1.95,1.05) {$%s$};" % (ORANGE, noms[1]))
    if univers_en_bas:
        L.append(r"\node[text=otMuted,anchor=south west] at (%s,%s) {$%s$};" % (f(x0 + .05), f(y0 + .02), univers))
    else:
        L.append(r"\node[text=otMuted,anchor=north west] at (%s,%s) {$%s$};" % (f(x0 + .05), f(y1 - .02), univers))
    for z, liste in contenu.items():
        for (x, y), t in zip(CASES[z], liste):
            L.append(r"\node[text=otInk] at (%s,%s) {%s};" % (f(x), f(y), t))
    if titre:
        L.append(r"\node[anchor=north,text=otGreenDark,font=\small] at (0,%s) {%s};" % (f(y0 - .12), titre))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


def trois_venn():
    """Cours : A ∩ B, A ∪ B et le complémentaire de A, côte à côte (réduits)."""
    parts = []
    for i, (zone, t1, t2) in enumerate([("AB", r"$A \cap B$", r"dans $A$ et dans $B$"),
                                        ("union", r"$A \cup B$", r"dans $A$ ou dans $B$"),
                                        ("nonA", r"$\overline{A}$", r"dans $E$, hors de $A$")]):
        code = venn({}, zone=zone, univers_en_bas=True)
        code = code.replace(r"\begin{tikzpicture}[font=\normalsize]", r"\begin{scope}[xshift=%scm,scale=.6]" % f(i * 3.45))
        code = code.replace(r"\end{tikzpicture}", r"\end{scope}")
        parts.append(code)
        parts.append(r"\node[anchor=north,text=otGreenDark,align=center,font=\small] at (%s,-1.08) {%s\\%s};" % (f(i * 3.45), t1, t2))
    return "\n".join([r"\begin{tikzpicture}[font=\normalsize]"] + parts + [r"\end{tikzpicture}"])


FIGURES["c568_operations"] = trois_venn()

# exercice : E = {1, ..., 12}, A = pairs, B = multiples de 3
E12 = set(range(1, 13))
A12 = {n for n in E12 if n % 2 == 0}
B12 = {n for n in E12 if n % 3 == 0}


def contenu(E, A, B, fmt="$%d$"):
    return {"A": [fmt % n for n in sorted(A - B)], "AB": [fmt % n for n in sorted(A & B)],
            "B": [fmt % n for n in sorted(B - A)], "E": [fmt % n for n in sorted(E - A - B)]}


FIGURES["e568_venn_enonce"] = venn(contenu(E12, A12, B12))
FIGURES["e568_venn_corrige"] = venn(contenu(E12, A12, B12), zone="AB", titre=r"$A \cap B = \{6\,;12\}$ : multiples de $6$")

# DS : classe de 30 élèves, football 12, natation 9, les deux 4
FOOT, NAT, DEUX, TOTAL = 12, 9, 4, 30
FIGURES["e568_ds_classe"] = venn({"A": ["$%d$" % (FOOT - DEUX)], "AB": ["$%d$" % DEUX], "B": ["$%d$" % (NAT - DEUX)],
                                  "E": ["$%d$" % (TOTAL - FOOT - NAT + DEUX)]}, zone="ni", noms=("F", "N"),
                                 titre=r"ni football ni natation : $30 - 17 = 13$ élèves", univers="C")


# ------------------------------------------------------------------ intervalles sur une droite graduée
def crochet(x, y, cote, ferme, coul, u):
    """Crochet en x : cote = 'g' (borne gauche) ou 'd' (borne droite)."""
    s = .1 / u
    sens = 1 if (cote == "g") == ferme else -1
    return r"\draw[%s,line width=1.4pt] (%s,%s) -- (%s,%s) -- (%s,%s) -- (%s,%s);" % (
        coul, f(x + sens * s), f(y + .2), f(x), f(y + .2), f(x), f(y - .2), f(x + sens * s), f(y - .2))


def intervalles(lignes, xmin, xmax, grads, u=.7, largeur_nom=0.0):
    """lignes = [(nom, [(a, fa, b, fb), …], couleur)] ; a = None pour -inf, b = None pour +inf ;
    fa / fb : borne fermée ? Une droite graduée par ligne, les noms à gauche."""
    L = [r"\begin{tikzpicture}[x=%scm,font=\normalsize]" % f(u)]
    for k, (nom, morceaux, coul) in enumerate(lignes):
        y = -k * 1.05
        L.append(r"\draw[axe] (%s,%s) -- (%s,%s);" % (f(xmin - .3), f(y), f(xmax + .4), f(y)))
        for g in grads:
            L.append(r"\draw[otMuted,line width=.5pt] (%s,%s) -- (%s,%s);" % (f(g), f(y - .07), f(g), f(y + .07)))
            L.append(r"\node[grad,anchor=north] at (%s,%s) {$%s$};" % (f(g), f(y - .26), str(g).replace("-", "-")))
        for a, fa, b, fb in morceaux:
            xa = xmin - .3 if a is None else a
            xb = xmax + .4 if b is None else b
            L.append(r"\draw[%s,line width=3pt,opacity=.85] (%s,%s) -- (%s,%s);" % (coul, f(xa), f(y), f(xb), f(y)))
            if a is not None:
                L.append(crochet(a, y, "g", fa, coul, u))
            if b is not None:
                L.append(crochet(b, y, "d", fb, coul, u))
        L.append(r"\node[anchor=east,text=%s] at (%s,%s) {%s};" % (coul, f(xmin - .45), f(y), nom))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["c568_intervalles"] = intervalles([
    (r"$I = [-2\,;3]$", [(-2, True, 3, True)], "otNavy"),
    (r"$J = \,]1\,;5]$", [(1, False, 5, True)], ORANGE),
    (r"$I \cap J = \,]1\,;3]$", [(1, False, 3, True)], "otGreenDark"),
    (r"$I \cup J = [-2\,;5]$", [(-2, True, 5, True)], "otGreenDark")], -3, 6, [-2, 0, 1, 3, 5], u=.75)

FIGURES["e568_intervalles"] = intervalles([
    (r"$I = [-4\,;2[$", [(-4, True, 2, False)], "otNavy"),
    (r"$J = [0\,;+\infty[$", [(0, True, None, False)], ORANGE),
    (r"$I \cap J = [0\,;2[$", [(0, True, 2, False)], "otGreenDark"),
    (r"$I \cup J = [-4\,;+\infty[$", [(-4, True, None, False)], "otGreenDark")], -5, 4, [-4, 0, 2], u=.75)

FIGURES["e568_negation_intervalle"] = intervalles([
    (r"$-1 < x \leq 4$", [(-1, False, 4, True)], "otNavy"),
    (r"$x \leq -1$ ou $x > 4$", [(None, False, -1, True), (4, False, None, False)], "otGreenDark")], -3, 6, [-1, 0, 4], u=.72)

FIGURES["e568_qcm_complementaire"] = intervalles([
    (r"$x \in [2\,;5]$", [(2, True, 5, True)], "otNavy"),
    (r"$x \notin [2\,;5]$", [(None, False, 2, False), (5, False, None, False)], "otGreenDark")], -1, 8, [0, 2, 5], u=.72)


# ------------------------------------------------------------------ produit cartésien
def grille(lignes, colonnes, titre_l, titre_c, w=1.55):
    L = [r"\begin{tikzpicture}[font=\normalsize]"]
    for j, c in enumerate(colonnes):
        L.append(r"\node[text=%s] at (%s,.55) {$%s$};" % (ORANGE, f(j * w), c))
    for i, l in enumerate(lignes):
        L.append(r"\node[text=otNavy] at (%s,%s) {$%s$};" % (f(-.95), f(-i * .62), l))
        for j, c in enumerate(colonnes):
            L.append(r"\node[cel,minimum width=%scm] at (%s,%s) {$(%s\,;%s)$};" % (f(w), f(j * w), f(-i * .62), l, c))
    L.append(r"\node[anchor=south,text=%s,font=\small] at (%s,.85) {%s};" % (ORANGE, f((len(colonnes) - 1) * w / 2), titre_c))
    L.append(r"\node[anchor=east,text=otNavy,font=\small,align=right] at (-1.3,%s) {%s};" % (f(-(len(lignes) - 1) * .31), titre_l))
    L.append(r"\node[anchor=north,text=otGreenDark,font=\small] at (%s,%s) {$%d \times %d = %d$ couples};"
             % (f((len(colonnes) - 1) * w / 2), f(-(len(lignes) - .45) * .62), len(lignes), len(colonnes), len(lignes) * len(colonnes)))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["c568_produit"] = grille(["1", "2", "3"], [r"\text{P}", r"\text{F}"], r"élément\\de $A$", r"élément de $B$")
FIGURES["e568_menus"] = grille(["E_1", "E_2", "E_3"], ["P_1", "P_2", "P_3", "P_4"], r"entrée", r"plat", w=1.45)


# ------------------------------------------------------------------ contre-exemple : rectangle non carré
FIGURES["e568_rectangle"] = r"""
\begin{tikzpicture}[font=\normalsize]
  \draw[otNavy,line width=1.1pt,fill=otSky] (0,0) rectangle (1.8,1.8);
  \foreach \p in {(0,0),(1.8,0),(1.8,1.8),(0,1.8)} {\draw[otNavy,line width=.6pt] \p ++(0,0) rectangle +(0,0);}
  \draw[otNavy,line width=.6pt] (0,.22) -- (.22,.22) -- (.22,0);
  \node[anchor=north,text=otNavy,font=\small,align=center] at (.9,-.15) {carré : quatre angles\\droits, donc rectangle};
  \draw[otGreenDark,line width=1.1pt,fill=otGreen!15] (3.4,.3) rectangle (6.6,1.5);
  \draw[otGreenDark,line width=.6pt] (3.4,.52) -- (3.62,.52) -- (3.62,.3);
  \node[anchor=north,text=otGreenDark,font=\small,align=center] at (5.0,-.15) {rectangle de côtés $4$ et $1{,}5$ :\\pas un carré (contre-exemple)};
  \node[anchor=south,text=otGreenDark,font=\small] at (5.0,1.55) {$4$};
  \node[anchor=west,text=otGreenDark,font=\small] at (6.65,.9) {$1{,}5$};
\end{tikzpicture}
"""


# ------------------------------------------------------------------ contre-exemple : x² < x pour 0 < x < 1
def carre_inferieur():
    u = 3.4
    pts = " -- ".join("(%s,%s)" % (f(k / 50 * u), f((k / 50) ** 2 * u)) for k in range(0, 61))
    L = [r"\begin{tikzpicture}[font=\normalsize]"]
    L.append(r"\draw[axe] (-.2,0) -- (%s,0);" % f(1.45 * u))
    L.append(r"\draw[axe] (0,-.2) -- (0,%s);" % f(1.45 * u))
    for g, t in ((.5, "0{,}5"), (1, "1")):
        L.append(r"\draw[otMuted,line width=.5pt] (%s,-.07) -- (%s,.07);" % (f(g * u), f(g * u)))
        L.append(r"\node[grad,anchor=north] at (%s,-.12) {$%s$};" % (f(g * u), t))
    for g, t in ((.25, "0{,}25"), (.5, "0{,}5"), (1, "1")):
        L.append(r"\draw[otMuted,line width=.5pt] (-.07,%s) -- (.07,%s);" % (f(g * u), f(g * u)))
        L.append(r"\node[grad,anchor=east] at (-.12,%s) {$%s$};" % (f(g * u), t))
    L.append(r"\draw[otNavy,line width=1.3pt] (0,0) -- (%s,%s);" % (f(1.3 * u), f(1.3 * u)))
    L.append(r"\draw[otOrange,line width=1.3pt] %s;" % pts)
    L.append(r"\node[anchor=south east,text=otNavy] at (%s,%s) {$y = x$};" % (f(1.05 * u), f(1.2 * u)))
    L.append(r"\node[anchor=west,text=%s] at (%s,%s) {$y = x^2$};" % (ORANGE, f(1.24 * u), f(1.42 * u)))
    L.append(r"\draw[otGreenDark,line width=.7pt,dash pattern=on 2pt off 1.5pt] (%s,0) -- (%s,%s);" % (f(.5 * u), f(.5 * u), f(.5 * u)))
    L.append(r"\fill[otGreenDark] (%s,%s) circle (2.4pt);" % (f(.5 * u), f(.25 * u)))
    L.append(r"\fill[otNavy] (%s,%s) circle (2.4pt);" % (f(.5 * u), f(.5 * u)))
    L.append(r"\node[anchor=west,text=otGreenDark,font=\small,align=left] at (%s,%s) {pour $x = 0{,}5$ :\\$x^2 = 0{,}25 < 0{,}5$};" % (f(.62 * u), f(.2 * u)))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["e568_carre"] = carre_inferieur()


# ------------------------------------------------------------------ contraposée : a ≤ 5 et b ≤ 5 donne a + b ≤ 10
def contraposee():
    u = .36
    L = [r"\begin{tikzpicture}[font=\normalsize]"]
    L.append(r"\fill[otGreen!25] (0,0) rectangle (%s,%s);" % (f(5 * u), f(5 * u)))
    L.append(r"\draw[axe] (-.2,0) -- (%s,0);" % f(11 * u))
    L.append(r"\draw[axe] (0,-.2) -- (0,%s);" % f(11 * u))
    for g in (5, 10):
        L.append(r"\draw[otMuted,line width=.5pt] (%s,-.07) -- (%s,.07);" % (f(g * u), f(g * u)))
        L.append(r"\node[grad,anchor=north] at (%s,-.12) {$%d$};" % (f(g * u), g))
        L.append(r"\draw[otMuted,line width=.5pt] (-.07,%s) -- (.07,%s);" % (f(g * u), f(g * u)))
        L.append(r"\node[grad,anchor=east] at (-.12,%s) {$%d$};" % (f(g * u), g))
    L.append(r"\draw[otGreenDark,line width=.9pt] (%s,0) -- (%s,%s) -- (0,%s);" % (f(5 * u), f(5 * u), f(5 * u), f(5 * u)))
    L.append(r"\draw[otNavy,line width=1.3pt] (0,%s) -- (%s,0);" % (f(10 * u), f(10 * u)))
    L.append(r"\fill[otNavy] (%s,%s) circle (2.4pt);" % (f(5 * u), f(5 * u)))
    L.append(r"\node[anchor=south west,text=otNavy,font=\small] at (%s,%s) {$a + b = 10$};" % (f(6.6 * u), f(3.6 * u)))
    L.append(r"\node[text=otGreenDark,font=\small,align=center] at (%s,%s) {$a \leq 5$\\et $b \leq 5$};" % (f(2.5 * u), f(2.5 * u)))
    L.append(r"\node[anchor=west,text=otNavy,font=\small] at (%s,%s) {$(5\,;5)$};" % (f(5.2 * u), f(5.55 * u)))
    L.append(r"\node[text=otMuted,anchor=west] at (%s,0) {$a$};" % f(11 * u + .05))
    L.append(r"\node[text=otMuted,anchor=south] at (0,%s) {$b$};" % f(11 * u + .05))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["e568_contraposee"] = contraposee()


# ------------------------------------------------------------------ disjonction des cas : n pair / n impair
FIGURES["e568_disjonction"] = r"""
\begin{tikzpicture}[font=\normalsize,
  b/.style={draw=otNavy,fill=otSky,line width=.9pt,rounded corners=3pt,minimum height=.9cm,inner xsep=6pt,align=center,text=otInk},
  fl/.style={otMuted,line width=.9pt,-{Stealth[length=2.4mm]}}]
  \node[b] (n) at (0,0) {$n$ entier};
  \node[b] (p) at (-2.6,-1.6) {$n = 2k$\\$n(n+1) = 2\,k(2k+1)$};
  \node[b] (i) at (2.6,-1.6) {$n = 2k + 1$\\$n(n+1) = 2\,(2k+1)(k+1)$};
  \node[b,draw=otGreenDark,fill=otGreen!15,text=otGreenDark] (c) at (0,-3.3) {dans les deux cas, $n(n+1)$ est pair};
  \draw[fl] (n) -- (p); \draw[fl] (n) -- (i); \draw[fl] (p) -- (c); \draw[fl] (i) -- (c);
  \node[anchor=east,text=otNavy,font=\small] at ($(n)!.5!(p)+(-.15,.1)$) {cas pair};
  \node[anchor=west,text=otNavy,font=\small] at ($(n)!.5!(i)+(.15,.1)$) {cas impair};
\end{tikzpicture}
"""
