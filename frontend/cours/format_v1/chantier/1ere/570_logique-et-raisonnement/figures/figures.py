# -*- coding: utf-8 -*-
"""Figures de la notion 570 « Logique et raisonnement » (Première, programme 2026, écrit le 27/11).

Compilation : python ../../../outils/figures_livre.py <dossier_notion> [noms…] [--planche]
Diagrammes d’ensembles, droites graduées, grille des deux dés, arbres de cas et schéma du raisonnement par l’absurde :
tous les effectifs et toutes les positions sont calculés ici à partir des données des exercices.
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  ens/.style={otMuted, line width=0.7pt},
  cercleA/.style={otNavy, line width=1pt},
  cercleB/.style={otOrange!85!black, line width=1pt},
  zone/.style={font=\normalsize, text=otInk, inner sep=1pt},
  nomA/.style={font=\normalsize, text=otNavy, inner sep=1pt},
  nomB/.style={font=\normalsize, text=otOrange!85!black, inner sep=1pt},
  boite/.style={draw=otNavy, line width=0.8pt, rounded corners=3pt, fill=otNavy!6, inner sep=5pt, align=center,
                font=\otRegular\fontsize{9}{11}\selectfont, text=otInk},
  boiteV/.style={boite, draw=otGreenDark, fill=otGreen!12},
  boiteO/.style={boite, draw=otOrange!85!black, fill=otOrange!12},
  fl/.style={otMuted, line width=0.9pt, -{Stealth[length=2.4mm]}},
  leg/.style={font=\otRegular\fontsize{8.5}{10}\selectfont, text=otInk, align=left, inner sep=1pt},
}
"""
FIGURES = {}


def f(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


# ================================================================ diagrammes de Venn
def venn(nomA, nomB, zones=None, ombre=None, titre=None, w=5.4, h=3.1, r=1.05, d=1.3, legende=None, x0=0.0, coinE=False):
    """Deux ensembles dans un rectangle. zones : textes des régions {"a", "ab", "b", "ext"} ;
    ombre : "inter", "union", "compA" ou None. Le titre est écrit dans une bande réservée en haut du rectangle
    (jamais sur les noms des ensembles) ; coinE : « E » dans le coin bas gauche."""
    bande = 0.45 if titre else 0.0
    H = h + bande
    ca, cb, cy = x0 + w / 2 - d / 2, x0 + w / 2 + d / 2, h / 2
    o = []
    if ombre == "inter":
        o.append(rf"\begin{{scope}}\clip ({f(ca)},{f(cy)}) circle ({f(r)}); \fill[otGreen!35] ({f(cb)},{f(cy)}) circle ({f(r)}); \end{{scope}}")
    elif ombre == "union":
        o.append(rf"\fill[otGreen!35] ({f(ca)},{f(cy)}) circle ({f(r)}); \fill[otGreen!35] ({f(cb)},{f(cy)}) circle ({f(r)});")
    elif ombre == "compA":
        o.append(rf"\fill[otGreen!35, even odd rule] ({f(x0)},0) rectangle ({f(x0 + w)},{f(H)}) ({f(ca)},{f(cy)}) circle ({f(r)});")
    o += [rf"\draw[ens] ({f(x0)},0) rectangle ({f(x0 + w)},{f(H)});",
          rf"\draw[cercleA] ({f(ca)},{f(cy)}) circle ({f(r)});",
          rf"\draw[cercleB] ({f(cb)},{f(cy)}) circle ({f(r)});"]
    a = math.radians(128)
    o.append(rf"\node[nomA, anchor=south east] at ({f(ca + 1.06 * r * math.cos(a))},{f(cy + 1.06 * r * math.sin(a))}) {{{nomA}}};")
    o.append(rf"\node[nomB, anchor=south west] at ({f(cb - 1.06 * r * math.cos(a))},{f(cy + 1.06 * r * math.sin(a))}) {{{nomB}}};")
    if titre:
        o.append(rf"\node[anchor=north west, text=otMuted, font=\otRegular\fontsize{{8.5}}{{10}}\selectfont] at ({f(x0 + 0.08)},{f(H - 0.05)}) {{{titre}}};")
    if coinE:
        o.append(rf"\node[anchor=south west, text=otMuted, font=\otRegular\fontsize{{8.5}}{{10}}\selectfont] at ({f(x0 + 0.04)},0.02) {{$E$}};")
    if zones:
        pos = {"a": (ca - 0.52 * r, cy), "ab": ((ca + cb) / 2, cy), "b": (cb + 0.52 * r, cy), "ext": (x0 + w - 0.12, 0.12)}
        for k, txt in zones.items():
            px, py = pos[k]
            anc = ", anchor=south east" if k == "ext" else ""
            o.append(rf"\node[zone{anc}, align=center] at ({f(px)},{f(py)}) {{{txt}}};")
    if legende:
        o.append(rf"\node[leg, anchor=north west] at ({f(x0)},-0.12) {{{legende}}};")
    return o


def tikz(lignes):
    return "\n".join([r"\begin{tikzpicture}"] + lignes + [r"\end{tikzpicture}"])


_tri = []
for k, (om, lab) in enumerate((("inter", r"$A \cap B$"), ("union", r"$A \cup B$"), ("compA", r"$\overline{A}$"))):
    _tri += venn(r"$A$", r"$B$", ombre=om, w=2.3, h=1.55, r=0.5, d=0.6, x0=k * 2.6, coinE=True)
    _tri.append(rf"\node[text=otGreenDark, anchor=north] at ({f(k * 2.6 + 1.15)},-0.1) {{{lab}}};")
FIGURES["c570_venn_operations"] = tikz(_tri)
FIGURES["c570_venn_classe"] = tikz(venn(r"$S$", r"$M$", zones={"a": "$11$", "ab": "$7$", "b": "$5$", "ext": "$7$"},
                                        titre=r"classe : $30$ élèves",
                                        legende=r"sport seulement : $18 - 7 = 11$ ; musique seulement : $12 - 7 = 5$\\les deux : $7$ ; aucune : $30 - 23 = 7$"))


# ================================================================ produit cartésien (menus)
def produit(n_lignes=3, n_col=4, pas=0.95):
    o = [r"\begin{tikzpicture}[font=\otRegular\fontsize{9}{10}\selectfont]"]
    yh = (n_lignes - 1) * 0.7 + 0.65
    o.append(rf"\node[text=otOrange!85!black, anchor=west] at ({f(1 + (n_col - 1) * pas + 0.5)},{f(yh)}) {{plats}};")
    o.append(rf"\node[text=otNavy, anchor=east] at (0.45,{f(yh)}) {{entrées}};")
    for j in range(n_col):
        o.append(rf"\node[text=otOrange!85!black] at ({f(1 + j * pas)},{f(yh)}) {{$P_{j + 1}$}};")
    for i in range(n_lignes):
        y = (n_lignes - 1 - i) * 0.7
        o.append(rf"\node[text=otNavy, anchor=east] at (0.45,{f(y)}) {{$E_{i + 1}$}};")
        for j in range(n_col):
            o.append(rf"\fill[otGreenDark] ({f(1 + j * pas)},{f(y)}) circle (2.2pt);")
    o.append(rf"\draw[otMuted, line width=0.5pt] (0.6,-0.35) rectangle ({f(1 + (n_col - 1) * pas + 0.4)},{f((n_lignes - 1) * 0.7 + 0.35)});")
    o.append(rf"\node[leg, anchor=north west] at (-0.6,-0.5) {{chaque point est un couple (entrée ; plat) :\\${n_lignes} \times {n_col} = {n_lignes * n_col}$ menus}};")
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)


FIGURES["c570_produit"] = produit()

# ================================================================ x ↦ x³ : f'(0) = 0 sans extremum
FIGURES["c570_cube"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=5.6cm, height=5.0cm, xmin=-1.7, xmax=1.8, ymin=-3.4, ymax=3.6,
  xtick={-1,1}, ytick={-2,2}]
  \addplot[courbe, domain=-1.5:1.5] {x^3};
  \draw[otGreenDark, line width=1.2pt] (axis cs:-1.1,0) -- (axis cs:1.1,0);
  \pnt[otGreenDark]{0}{0}
  \node[etiq, fill=none, text=otNavy, anchor=east] at (axis cs:1.15,2.9) {$y = x^3$};
\end{axis}
\node[anchor=north west, text=otInk, font=\otRegular\fontsize{8.5}{10}\selectfont, align=left] at ($(current axis.outer south west)+(0.1,-0.05)$) {tangente horizontale en $0$ (en vert) : $f'(0) = 0$,\\mais $f$ est croissante : pas d’extremum en $0$};
\end{tikzpicture}"""


# ================================================================ raisonnement par l’absurde (√2)
def flux(etapes, couleurs, ecart=1.05, legende=None):
    """Boîtes d’une ligne, à leur largeur naturelle (pas de « text width », qui étirait les formules)."""
    o = [r"\begin{tikzpicture}"]
    for k, (txt, c) in enumerate(zip(etapes, couleurs)):
        st = {"n": "boite", "v": "boiteV", "o": "boiteO"}[c]
        o.append(rf"\node[{st}] (b{k}) at (0,{f(-k * ecart)}) {{{txt}}};")
        if k:
            o.append(rf"\draw[fl] (b{k - 1}.south) -- (b{k}.north);")
    if legende:
        o.append(rf"\node[leg, anchor=north] at (0,{f(-(len(etapes) - 1) * ecart - 0.5)}) {{{legende}}};")
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)


FIGURES["c570_absurde"] = flux(
    [r"Supposons $\sqrt{2} = \frac{p}{q}$, fraction irréductible",
     r"$p^2 = 2q^2$ est pair, donc $p$ est pair : $p = 2r$",
     r"$4r^2 = 2q^2$, donc $q^2 = 2r^2$ : $q$ est pair",
     r"$p$ et $q$ pairs : $\frac{p}{q}$ se simplifie par $2$",
     r"Contradiction : $\sqrt{2}$ est irrationnel"], "nnnno")


# ================================================================ droites graduées et intervalles
def crochet(x, y, cote, inclus, c, h=0.16, s=0.09):
    """Crochet à l’abscisse x : cote = "g" (borne de gauche) ou "d" ; inclus : crochet tourné vers l’intérieur."""
    sens = (1 if inclus else -1) * (1 if cote == "g" else -1)
    return (rf"\draw[{c}, line width=1.3pt] ({f(x + sens * s)},{f(y + h)}) -- ({f(x)},{f(y + h)}) -- ({f(x)},{f(y - h)}) -- "
            rf"({f(x + sens * s)},{f(y - h)});")


def droite_num(a, b, u, graduations, intervalles, legende=None, inf_g=False, inf_d=False):
    """intervalles : (g, d, g_inclus, d_inclus, couleur, hauteur, étiquette) ; g ou d = None pour ±∞."""
    X = lambda v: (v - a) * u  # noqa: E731
    o = [r"\begin{tikzpicture}[font=\otRegular\fontsize{9}{10}\selectfont]",
         rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=2.3mm]}}] ({f(X(a) - 0.3)},0) -- ({f(X(b) + 0.4)},0);"]
    for g in graduations:
        o.append(rf"\draw[otMuted, line width=0.5pt] ({f(X(g))},0.07) -- ({f(X(g))},-0.07);")
        o.append(rf"\node[text=otMuted, anchor=north] at ({f(X(g))},-0.1) {{${g}$}};")
    for g, d, gi, di, c, y, lab in intervalles:
        xg = X(g) if g is not None else X(a) - 0.25
        xd = X(d) if d is not None else X(b) + 0.3
        o.append(rf"\draw[{c}, line width=2.2pt] ({f(xg)},{f(y)}) -- ({f(xd)},{f(y)});")
        if g is not None:
            o.append(crochet(X(g), y, "g", gi, c))
        if d is not None:
            o.append(crochet(X(d), y, "d", di, c))
        if lab:
            o.append(rf"\node[text={c}, anchor=south] at ({f((xg + xd) / 2)},{f(y + 0.18)}) {{{lab}}};")
    if legende:
        o.append(rf"\node[leg, anchor=north west] at ({f(X(a) - 0.3)},-0.5) {{{legende}}};")
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)


V, O, G = "otNavy", "otOrange!85!black", "otGreenDark"
FIGURES["n570_c1_intervalles"] = droite_num(0, 8, 0.75, range(0, 9),
                                            [(1, 4, True, True, V, 0.85, r"$[1\,;4]$"),
                                             (3, 7, False, True, O, 1.55, r"${]3\,;7]}$"),
                                             (3, 4, False, True, G, 0.0, None)],
                                            r"en vert : l’intersection ${]3\,;4]}$ ; la réunion va de $1$ à $7$")
FIGURES["n570_c3_intervalles"] = droite_num(-4, 6, 0.6, range(-4, 7),
                                            [(-3, 2, True, True, V, 0.85, r"$[-3\,;2]$"),
                                             (0, 5, True, True, O, 1.55, r"$[0\,;5]$"),
                                             (0, 2, True, True, G, 0.0, None)],
                                            r"en vert : la partie commune $[0\,;2]$")
FIGURES["n570_c5_negation"] = droite_num(-3, 6, 0.65, range(-3, 7),
                                         [(-1, 4, False, True, V, 0.85, r"${]-1\,;4]}$"),
                                          (None, -1, None, True, O, 0.0, None), (4, None, False, None, O, 0.0, None)],
                                         r"en orange, la négation : $x \le -1$ ou $x > 4$")


# ================================================================ ensembles de nombres emboîtés
def emboitement():
    noms = [r"$\mathbb{N}$", r"$\mathbb{Z}$", r"$\mathbb{D}$", r"$\mathbb{Q}$", r"$\mathbb{R}$"]
    # rectangles emboîtés, de même bord gauche : l’ensemble k s’étend jusqu’à R_k et de -T_k à T_k ;
    # chaque nom est écrit dans la bande (de hauteur 0,42) au-dessus de l’ensemble précédent, jamais sur un trait
    o = [r"\begin{tikzpicture}[font=\normalsize]"]
    R = [1.6 + 1.05 * k for k in range(5)]
    T = [0.5 + 0.42 * k for k in range(5)]
    for k in reversed(range(5)):
        o.append(rf"\draw[otNavy!{90 - 12 * k}, line width=0.9pt, rounded corners=4pt, fill=otNavy!{3 + 3 * (4 - k)}] (0,{f(-T[k])}) rectangle ({f(R[k])},{f(T[k])});")
    for k in range(5):
        o.append(rf"\node[text=otNavy, anchor=north west, inner sep=1pt] at (0.08,{f(T[k] - 0.04)}) {{{noms[k]}}};")
    nombres = [(0.8, -0.12, r"$3 = \sqrt{9}$")] + [((R[k - 1] + R[k]) / 2, -0.12, t) for k, t in
                                                   ((1, r"$-4$"), (2, r"$\frac{2}{5}$"), (3, r"$\frac{1}{3}$"), (4, r"$\sqrt{2}$"))]
    for x_, y_, t in nombres:
        o.append(rf"\node[text=otOrange!85!black] at ({f(x_)},{f(y_)}) {{{t}}};")
    o.append(rf"\node[leg, anchor=north west] at (0,{f(-T[4] - 0.12)}) {{$\mathbb{{N}} \subset \mathbb{{Z}} \subset \mathbb{{D}} \subset \mathbb{{Q}} \subset \mathbb{{R}}$ : chaque nombre est placé\\dans le plus petit ensemble qui le contient}};")
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)


FIGURES["n570_c1_ensembles"] = emboitement()

# ================================================================ exercice 2 : multiples de 3 et nombres pairs de {1 ; … ; 12}
E2 = set(range(1, 13))
A2 = {n for n in E2 if n % 3 == 0}
B2 = {n for n in E2 if n % 2 == 0}


def liste(s):
    return r"$" + r"\,;".join(str(n) for n in sorted(s)) + r"$"


def liste2(s):
    """Sur deux lignes si plus de trois nombres."""
    s = sorted(s)
    if len(s) <= 3:
        return r"$" + r"\,;".join(map(str, s)) + r"$"
    m = (len(s) + 1) // 2
    return r"$" + r"\,;".join(map(str, s[:m])) + r"$\\$" + r"\,;".join(map(str, s[m:])) + r"$"


FIGURES["n570_e2_venn"] = tikz(venn(r"$A$", r"$B$", titre=r"$E = \{1\,;\ldots\,;12\}$", w=5.8, h=3.3, r=1.15, d=1.4,
                                    legende=r"$A$ : multiples de $3$ ; $B$ : nombres pairs"))
FIGURES["n570_c2_venn"] = tikz(venn(r"$A$", r"$B$", zones={"a": liste2(A2 - B2), "ab": liste2(A2 & B2), "b": liste2(B2 - A2),
                                                         "ext": liste(E2 - A2 - B2)},
                                    titre=r"$E$", w=5.8, h=3.3, r=1.15, d=1.4,
                                    legende=r"$A \cap B = \{6\,;12\}$ ; hors de $A$ et de $B$ : $1$, $5$, $7$, $11$"))

# ================================================================ exercice 4 : club (40 ; F 25 ; K 18 ; les deux 9)
FIGURES["n570_e4_venn"] = tikz(venn(r"$F$ : $25$", r"$K$ : $18$", zones={"ab": "$9$"}, titre=r"club : $40$ lycéens"))
FIGURES["n570_c4_venn"] = tikz(venn(r"$F$", r"$K$", zones={"a": "$16$", "ab": "$9$", "b": "$9$", "ext": "$6$"},
                                    titre=r"club : $40$ lycéens",
                                    legende=r"football seulement : $25 - 9 = 16$ ; basket seulement : $18 - 9 = 9$\\au moins un sport : $34$ ; aucun : $40 - 34 = 6$"))


def grille_des(c=0.55):
    o = [r"\begin{tikzpicture}[font=\otRegular\fontsize{9}{10}\selectfont]"]
    for a in range(1, 7):
        for b in range(1, 7):
            x, y = (b - 1) * c, (6 - a) * c
            fond = "otOrange!45" if a + b == 7 else ("otMuted!30" if a == b else "white")
            o.append(rf"\draw[otMuted, line width=0.4pt, fill={fond}] ({f(x)},{f(y)}) rectangle ({f(x + c)},{f(y + c)});")
    for k in range(1, 7):
        o.append(rf"\node[text=otOrange!85!black] at ({f((k - 0.5) * c)},{f(6 * c + 0.22)}) {{${k}$}};")
        o.append(rf"\node[text=otNavy] at ({f(-0.22)},{f((6 - k + 0.5) * c)}) {{${k}$}};")
    o.append(rf"\node[text=otOrange!85!black, anchor=west] at ({f(6 * c + 0.1)},{f(6 * c + 0.22)}) {{$b$}};")
    o.append(rf"\node[text=otNavy, anchor=north] at ({f(-0.22)},-0.05) {{$a$}};")
    o.append(rf"\node[leg, anchor=north west] at (-0.4,-0.45) {{$36$ couples $(a\,;b)$ ; en orange : $a + b = 7$ ($6$ cases)\\en gris : $a = b$ ($6$ cases) ; au-dessus : $a \lt b$ ($15$ cases)}};".replace(r"\lt", "<"))
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)


FIGURES["n570_c4_des"] = grille_des()

# ================================================================ exercice 6
FIGURES["n570_c6_rectangle"] = r"""\begin{tikzpicture}[font=\normalsize]
\draw[otNavy, line width=1.1pt, line join=round] (0,0) rectangle (4,1.6);
\foreach \x/\y/\a in {0/0/0,4/0/90,4/1.6/180,0/1.6/270}{\draw[otNavy, line width=0.6pt, rotate around={\a:(\x,\y)}] (\x+0.22,\y) -- (\x+0.22,\y+0.22) -- (\x,\y+0.22);}
\node[text=otNavy, anchor=north east] at (-0.05,-0.05) {$A$};
\node[text=otNavy, anchor=north west] at (4.05,-0.05) {$B$};
\node[text=otNavy, anchor=south west] at (4.05,1.65) {$C$};
\node[text=otNavy, anchor=south east] at (-0.05,1.65) {$D$};
\node[text=otInk, anchor=north] at (2,-0.1) {$5$};
\node[text=otInk, anchor=west] at (4.1,0.8) {$2$};
\node[leg, anchor=north west] at (-0.3,-0.6) {quatre angles droits : c’est un rectangle,\\mais $AB \neq BC$ : ce n’est pas un carré};
\end{tikzpicture}"""
FIGURES["n570_c6_carre"] = r"""\begin{tikzpicture}
\begin{axis}[otWeb, width=6.2cm, height=5.4cm, xmin=-5, xmax=5, ymin=-2, ymax=19,
  xtick={-3,3}, ytick={9}]
  \addplot[courbe, domain=-4.3:4.3] {x^2};
  \addplot[otOrange, line width=2.2pt, domain=-4.3:-3] {x^2};
  \addplot[otOrange, line width=2.2pt, domain=3:4.3] {x^2};
  \draw[otGreenDark, line width=0.9pt, dash pattern=on 4pt off 2pt] (axis cs:-4.8,9) -- (axis cs:4.8,9);
  \pnt[otGreenDark]{-4}{16}
  \node[etiq, fill=none, text=otGreenDark, anchor=east] at (axis cs:-4.15,16.4) {$x = -4$};
  \node[etiq, fill=none, text=otGreenDark, anchor=north east] at (axis cs:4.95,8.6) {$y = 9$};
\end{axis}
\node[anchor=north west, text=otInk, font=\otRegular\fontsize{8.5}{10}\selectfont, align=left] at ($(current axis.outer south west)+(0.1,-0.05)$) {en orange : $x^2 > 9$, soit $x < -3$ ou $x > 3$ ;\\$x = -4$ vérifie $x^2 > 9$ sans vérifier $x > 3$};
\end{tikzpicture}"""


# ================================================================ exercice 7 : triangle rectangle (Pythagore)
def triangle_pyth():
    A, B, C = (0, 0), (0, 2.2), (3.6, 0)
    return "\n".join([r"\begin{tikzpicture}[font=\normalsize]",
                      rf"\draw[otNavy, line width=1.1pt, line join=round] {A} -- {B} -- {C} -- cycle;",
                      r"\draw[otNavy, line width=0.6pt] (0.25,0) -- (0.25,0.25) -- (0,0.25);",
                      r"\node[text=otNavy, anchor=north east] at (-0.05,-0.05) {$A$};",
                      r"\node[text=otNavy, anchor=south east] at (-0.05,2.25) {$B$};",
                      r"\node[text=otNavy, anchor=north west] at (3.65,-0.05) {$C$};",
                      r"\node[leg, anchor=north west] at (-0.4,-0.55) {rectangle en $A$ $\iff$ $BC^2 = AB^2 + AC^2$\\($[BC]$ est le côté opposé à l’angle en $A$)};",
                      r"\end{tikzpicture}"])


FIGURES["n570_c7_pythagore"] = triangle_pyth()
FIGURES["n570_c7_cube"] = FIGURES["c570_cube"]


# ================================================================ exercice 8 : arbres de cas
def arbre_cas(racine, cas, conclusion, dx=2.75):
    """Boîtes à leur largeur naturelle (lignes coupées à la main par \\\\)."""
    n = len(cas)
    o = [r"\begin{tikzpicture}",
         rf"\node[boite] (r) at (0,0) {{{racine}}};"]
    for k, (c1, c2) in enumerate(cas):
        x = (k - (n - 1) / 2) * dx
        o.append(rf"\node[boite] (c{k}) at ({f(x)},-1.3) {{{c1}}};")
        o.append(rf"\node[boiteV] (d{k}) at ({f(x)},-2.65) {{{c2}}};")
        o.append(rf"\draw[fl] (r.south) -- (c{k}.north);")
        o.append(rf"\draw[fl] (c{k}.south) -- (d{k}.north);")
    o.append(rf"\node[boiteO] (z) at (0,-4.0) {{{conclusion}}};")
    for k in range(n):
        o.append(rf"\draw[fl] (d{k}.south) -- (z.north);")
    o.append(r"\end{tikzpicture}")
    return "\n".join(o)


FIGURES["n570_c8_pair"] = arbre_cas(r"$n$ entier naturel",
                                    [(r"$n$ pair : $n = 2k$", r"$n(n + 1) = 2k(n + 1)$\\est pair"),
                                     (r"$n$ impair : $n + 1 = 2k$", r"$n(n + 1) = 2kn$\\est pair")],
                                    r"dans tous les cas, $n(n + 1)$ est pair", dx=3.5)
FIGURES["n570_c8_trois"] = arbre_cas(r"$n$ entier naturel",
                                     [(r"$n = 3k$", r"$n^2 = 3 \times 3k^2$\\reste $0$"),
                                      (r"$n = 3k + 1$", r"$n^2 = 3m + 1$\\reste $1$"),
                                      (r"$n = 3k + 2$", r"$n^2 = 3m' + 1$\\reste $1$")],
                                     r"le reste de $n^2$ par $3$ est $0$ ou $1$", dx=2.6)

# ================================================================ exercice 9
FIGURES["n570_c9_absurde"] = FIGURES["c570_absurde"]


def obtus(angle=110, L=2.2, ab=3.0):
    a = math.radians(angle)
    pa = (L * math.cos(a), L * math.sin(a))
    pb = (ab + L * math.cos(math.pi - a), L * math.sin(math.pi - a))
    return "\n".join([r"\begin{tikzpicture}[font=\normalsize]",
                      rf"\draw[otNavy, line width=1.1pt] (0,0) -- ({f(ab)},0);",
                      rf"\draw[otNavy, line width=1.1pt] (0,0) -- {(round(pa[0], 3), round(pa[1], 3))};",
                      rf"\draw[otNavy, line width=1.1pt] ({f(ab)},0) -- {(round(pb[0], 3), round(pb[1], 3))};",
                      rf"\draw[otOrange!85!black, line width=0.9pt] (0.45,0) arc[start angle=0, end angle={angle}, radius=0.45];",
                      rf"\draw[otOrange!85!black, line width=0.9pt] ({f(ab - 0.45)},0) arc[start angle=180, end angle={180 - angle}, radius=0.45];",
                      r"\node[text=otNavy, anchor=north east] at (-0.05,-0.05) {$A$};",
                      rf"\node[text=otNavy, anchor=north west] at ({f(ab + 0.05)},-0.05) {{$B$}};",
                      rf"\node[text=otOrange!85!black, anchor=south west] at (0.42,0.42) {{$> 90°$}};",
                      rf"\node[text=otOrange!85!black, anchor=south east] at ({f(ab - 0.42)},0.42) {{$> 90°$}};",
                      r"\node[leg, anchor=north west] at (-1.0,-0.55) {deux angles obtus en $A$ et en $B$ : les deux autres côtés\\s’écartent et ne se rencontrent pas ; pas de triangle};",
                      r"\end{tikzpicture}"])


FIGURES["n570_c9_obtus"] = obtus()

# ================================================================ DS : théâtre 30, chorale 25, les deux 10, total 120
FIGURES["n570_e10_venn"] = tikz(venn(r"$T$ : $30$", r"$M$ : $25$", zones={"ab": "$10$"}, titre=r"Première : $120$ élèves"))
FIGURES["n570_c10_venn"] = tikz(venn(r"$T$", r"$M$", zones={"a": "$20$", "ab": "$10$", "b": "$15$", "ext": "$75$"},
                                     titre=r"Première : $120$ élèves",
                                     legende=r"théâtre seulement : $20$ ; chorale seulement : $15$ ; les deux : $10$\\au moins un club : $45$ ; aucun : $120 - 45 = 75$"))
