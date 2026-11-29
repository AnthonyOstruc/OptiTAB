# -*- coding: utf-8 -*-
"""Figures de la notion 460 « Nombres complexes » (MPSI / MP2I).

Style des livres OptiTAB (livre MPSI, chapitre 3) : objets en bleu marine,
éléments de réponse en vert (otGreenDark), mises en garde en orange.
Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Plan complexe : fonction repere() (grille légère, axes, graduations à la main) ;
cercle unité : fonction cercle_u() (étiquettes radiales, jamais sur un trait).
Largeur visée ≤ 6,9 cm (≈ 650 px) : affichage en taille réelle sur téléphone.
"""
import cmath
import math

PI = math.pi

PREAMBULE_EXTRA = r"""
\tikzset{
  axe/.style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
  grille/.style={otRule!75,line width=0.35pt},
  grad/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,inner sep=1.2pt},
  lab/.style={font=\normalsize,inner sep=1.5pt},
  vec/.style={line width=1.1pt,-{Stealth[length=2.4mm]}},
  vecf/.style={line width=0.9pt,-{Stealth[length=2mm]}},
  pointille/.style={otMuted,line width=0.5pt,dash pattern=on 2pt off 1.6pt},
  arcang/.style={otGreenDark,line width=0.8pt,-{Stealth[length=1.6mm]}},
  arcangN/.style={otNavy,line width=0.8pt,-{Stealth[length=1.6mm]}},
  arcangO/.style={otOrange!85!black,line width=0.8pt,-{Stealth[length=1.6mm]}},
  noteF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otMuted,align=center},
  noteV/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otGreenDark,align=center},
  noteO/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otOrange!80!black,align=center},
  noteN/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otNavy,align=center},
}
\newcommand{\pz}[2][otNavy]{\fill[#1] (#2) circle (2.2pt);}
\newcommand{\pzv}[2][otNavy]{\draw[#1,fill=white,line width=0.9pt] (#2) circle (2.4pt);}
"""

V = "otGreenDark"
N = "otNavy"
O_ = "otOrange!80!black"
M_ = "otMuted"


def _n(v):
    return f"{v:.4f}"


def _c(z):
    """Coordonnées TikZ d'un complexe."""
    return "(" + _n(z.real) + "," + _n(z.imag) + ")"


def _pt(t, r=1.0):
    return "(" + _n(r * math.cos(t)) + "," + _n(r * math.sin(t)) + ")"


def _deg(t):
    return f"{math.degrees(t):.3f}"


def tikz(corps, opts="line cap=round,line join=round"):
    return "\\begin{tikzpicture}[" + opts + "]\n" + corps + "\n\\end{tikzpicture}"


def repere(xmin, xmax, ymin, ymax, ux, uy=None, grille=None, tx=(), ty=(), O="sud-ouest", avant=""):
    """Début d'un plan complexe : grille, (avant), axes, graduations.

    tx, ty : (valeur, texte[, ancre]) ; O : position de l'étiquette O (ou None) ;
    avant : remplissages tracés sous les axes et les graduations.
    """
    uy = uy or ux
    s = [rf"\begin{{tikzpicture}}[x={ux}cm,y={uy}cm,line cap=round,line join=round]"]
    if grille:
        gx0, gy0, gx1, gy1 = grille
        s.append(rf"\draw[grille] ({gx0},{gy0}) grid ({gx1},{gy1});")
    if avant:
        s.append(avant)
    s.append(rf"\draw[axe] ({xmin},0) -- ({xmax},0);")
    s.append(rf"\draw[axe] (0,{ymin}) -- (0,{ymax});")
    if O:
        anc = {"sud-ouest": "north east", "nord-ouest": "south east", "sud-est": "north west",
               "nord-est": "south west"}[O]
        s.append(rf"\node[lab,text=otMuted,anchor={anc}] at (0,0) {{$O$}};")
    for item in tx:
        v, t = item[0], item[1]
        a = item[2] if len(item) > 2 else "north"
        s.append(rf"\draw[otMuted,line width=0.5pt] ({v},0) ++(0,-2pt) -- ++(0,4pt);")
        s.append(rf"\node[grad,anchor={a}] at ({v},0) [yshift=-2.5pt] {{$\displaystyle {t}$}};")
    for item in ty:
        v, t = item[0], item[1]
        a = item[2] if len(item) > 2 else "east"
        s.append(rf"\draw[otMuted,line width=0.5pt] (0,{v}) ++(-2pt,0) -- ++(4pt,0);")
        s.append(rf"\node[grad,anchor={a}] at (0,{v}) [xshift=-2.5pt] {{$\displaystyle {t}$}};")
    return "\n".join(s) + "\n"


FIN = "\\end{tikzpicture}"


def cercle_u(R=2.2, points=(), avant="", apres="", lab1="1", labi=r"\mathrm{i}", O="sud-ouest",
             xmin=-1.3, xmax=1.38, ymin=-1.3, ymax=1.38, graduations=True):
    """Cercle unité (unité = rayon R cm).

    points : tuples (t, étiquette, couleur[, ancre|None[, écart]]) ; ancre None =
    étiquette radiale, à l'extérieur du cercle dans la direction du point.
    """
    s = [r"\begin{tikzpicture}[x=" + str(R) + "cm,y=" + str(R) + "cm,line cap=round,line join=round]"]
    s.append(r"\draw[axe] (" + _n(xmin) + ",0) -- (" + _n(xmax) + ",0);")
    s.append(r"\draw[axe] (0," + _n(ymin) + ") -- (0," + _n(ymax) + ");")
    s.append(avant)
    s.append(r"\draw[otNavy,line width=1pt] (0,0) circle (1);")
    if O:
        anc = {"sud-ouest": "north east", "nord-ouest": "south east", "sud-est": "north west",
               "nord-est": "south west"}[O]
        s.append(r"\node[lab,text=otMuted,anchor=" + anc + "] at (0,0) {$O$};")
    if graduations:
        if lab1:
            s.append(r"\node[grad,anchor=north west] at (1.0,-0.01) {$" + lab1 + "$};")
        if labi:
            s.append(r"\node[grad,anchor=south west] at (0.02,1.0) {$" + labi + "$};")
    s.append(apres)
    for p in points:
        t, lab, col = p[0], p[1], p[2]
        anc = p[3] if len(p) > 3 else None
        ecart = p[4] if len(p) > 4 else 0.06
        s.append(r"\fill[" + col + "] " + _pt(t) + " circle (2.2pt);")
        if lab:
            if anc is None:
                deg = (math.degrees(t) + 180) % 360
                anc = f"{deg:.0f}"
            s.append(r"\node[lab,anchor=" + anc + ",text=" + col + "] at " + _pt(t, 1 + ecart) + " {" + lab + "};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(x for x in s if x)


FIGURES = {}

# =====================================================================
# COURS
# =====================================================================

# --- 1. point et vecteur d'affixe z
FIGURES["c_plan"] = repere(-0.9, 4.4, -0.7, 2.95, 1.0, grille=(-0.5, -0.5, 4, 2.6)) + r"""
\draw[pointille] (3,0) -- (3,2) -- (0,2);
\draw[vec,otGreen] (0,0) -- (3,2);
\draw[vecf,otNavy] (0,0) -- (1,0);
\draw[vecf,otNavy] (0,0) -- (0,1);
\node[lab,text=otNavy,anchor=north] at (0.5,-0.05) {$\vec{u}$};
\node[lab,text=otNavy,anchor=east] at (-0.05,0.5) {$\vec{v}$};
\pz{3,2}
\node[lab,text=otNavy,anchor=south west] at (3.03,2.03) {$M(z)$};
\node[lab,text=otGreenDark,anchor=south east] at (1.45,1.05) {$\vec{w}$};
\node[lab,text=otMuted,anchor=north] at (3,-0.06) {$x$};
\node[lab,text=otMuted,anchor=east] at (-0.06,2) {$y$};
\node[noteF,anchor=south east] at (4.35,0.06) {axe réel};
\node[noteF,anchor=west] at (0.12,2.78) {axe imaginaire};
\node[noteV,anchor=north] at (1.9,-0.62) {$z = x + \mathrm{i}y$ : affixe du point $M$\\et du vecteur $\vec{w} = \overrightarrow{OM}$};
""" + FIN

# --- 2. somme de deux complexes : diagonale du parallélogramme
FIGURES["c_somme"] = repere(-0.6, 4.6, -0.6, 3.3, 1.0, grille=(-0.5, -0.5, 4.4, 3.1)) + r"""
\draw[pointille] (3,0.8) -- (4,2.8);
\draw[pointille] (1,2) -- (4,2.8);
\draw[vec,otNavy] (0,0) -- (3,0.8);
\draw[vec,otNavy] (0,0) -- (1,2);
\draw[vec,otGreen] (0,0) -- (4,2.8);
\pz{3,0.8} \pz{1,2} \pz[otGreenDark]{4,2.8}
\node[lab,text=otNavy,anchor=west] at (3.06,0.72) {$z$};
\node[lab,text=otNavy,anchor=south east] at (0.98,2.02) {$z'$};
\node[lab,text=otGreenDark,anchor=south east] at (3.96,2.84) {$z + z'$};
\node[noteV,anchor=north] at (2.0,-0.6) {la somme est la diagonale\\du parallélogramme};
""" + FIN

# --- 3. conjugué, opposé, symétries
FIGURES["c_conjugue"] = repere(-3.2, 3.3, -2.0, 2.15, 0.82, grille=(-3, -1.8, 3, 1.8), O="nord-ouest") + r"""
\draw[pointille] (2.2,1.3) -- (2.2,-1.3);
\draw[pointille] (2.2,1.3) -- (-2.2,1.3);
\draw[pointille] (2.2,1.3) -- (-2.2,-1.3);
\pz{2.2,1.3} \pz[otGreenDark]{2.2,-1.3} \pz[otOrange!85!black]{-2.2,1.3} \pz[otMuted]{-2.2,-1.3}
\node[lab,text=otNavy,anchor=south] at (2.2,1.36) {$M(z)$};
\node[lab,text=otGreenDark,anchor=north] at (2.2,-1.36) {$\overline{z}$};
\node[lab,text=otOrange!80!black,anchor=south] at (-2.2,1.36) {$-\overline{z}$};
\node[lab,text=otMuted,anchor=north] at (-2.2,-1.36) {$-z$};
\node[noteF,anchor=north] at (0,-2.05) {symétriques de $M$ par rapport :\\à l’axe réel : $\overline{z}$ ; à l’axe imaginaire : $-\overline{z}$ ;\\à l’origine : $-z$};
""" + FIN

# --- 4. module : théorème de Pythagore
FIGURES["c_module"] = repere(-0.6, 4.2, -0.6, 2.9, 1.0, grille=(-0.5, -0.5, 4, 2.6)) + r"""
\fill[otNavy!8] (0,0) -- (3.2,0) -- (3.2,2.1) -- cycle;
\draw[otNavy,line width=0.8pt] (3.2,0) -- (3.2,2.1);
\draw[otGreen,line width=1.3pt] (0,0) -- (3.2,2.1);
\draw[otNavy,line width=0.6pt] (2.98,0) -- (2.98,0.22) -- (3.2,0.22);
\pz{3.2,2.1}
\node[lab,text=otNavy,anchor=south west] at (3.23,2.13) {$M(z)$};
\node[lab,text=otGreenDark,anchor=south east] at (1.5,1.1) {$|z|$};
\node[lab,text=otNavy,anchor=north] at (1.6,-0.06) {$|x|$};
\node[lab,text=otNavy,anchor=west] at (3.26,1.05) {$|y|$};
\node[noteV,anchor=north] at (1.8,-0.6) {$|z| = OM = \sqrt{x^2 + y^2}$};
""" + FIN


# --- 5. inégalité triangulaire : cas général et cas d'égalité
def _triangulaire():
    l = []
    # cas général
    l.append(r"\coordinate (O) at (0,0); \coordinate (M) at (2.1,0.5); \coordinate (P) at (2.6,2.1);")
    l.append(r"\draw[vec,otNavy] (O) -- (M);")
    l.append(r"\draw[vec,otNavy] (M) -- (P);")
    l.append(r"\draw[vec,otGreen] (O) -- (P);")
    l.append(r"\pz[otInk]{O} \pz{M} \pz[otGreenDark]{P}")
    l.append(r"\node[lab,text=otInk,anchor=north east] at (O) {$O$};")
    l.append(r"\node[lab,text=otNavy,anchor=north] at (1.05,0.2) {$|z|$};")
    l.append(r"\node[lab,text=otNavy,anchor=west] at (2.4,1.25) {$|z'|$};")
    l.append(r"\node[lab,text=otGreenDark,anchor=south east] at (1.25,1.1) {$|z + z'|$};")
    l.append(r"\node[noteF,anchor=north] at (1.3,-0.45) {en général :\\$|z + z'| < |z| + |z'|$};")
    # cas d'égalité
    l.append(r"\begin{scope}[xshift=3.3cm]")
    l.append(r"\coordinate (O) at (0,0); \coordinate (M) at (1.25,0.77); \coordinate (P) at (2.5,1.54);")
    l.append(r"\draw[otGreen,line width=4pt,opacity=0.45] (O) -- (P);")
    l.append(r"\draw[vec,otNavy] (O) -- (M);")
    l.append(r"\draw[vec,otNavy] (M) -- (P);")
    l.append(r"\pz[otInk]{O} \pz{M} \pz[otGreenDark]{P}")
    l.append(r"\node[lab,text=otInk,anchor=north east] at (O) {$O$};")
    l.append(r"\node[lab,text=otNavy,anchor=north west] at (0.7,0.38) {$|z|$};")
    l.append(r"\node[lab,text=otNavy,anchor=north west] at (1.92,1.13) {$|z'|$};")
    l.append(r"\node[noteV,anchor=north] at (1.25,-0.45) {égalité : $z$ et $z'$\\de même sens};")
    l.append(r"\end{scope}")
    return tikz("\n".join(l))


FIGURES["c_triangulaire"] = _triangulaire()

# --- 6. disque de centre -1 + 2i et de rayon 3
FIGURES["c_disque"] = repere(-4.6, 2.6, -1.6, 5.7, 0.62, grille=(-4.5, -1.5, 2.5, 5.5),
                             tx=((1, "1"),),
                             avant=r"\fill[otGreen!22] (-1,2) circle (3);") + r"""
\draw[otGreenDark,line width=1.1pt] (-1,2) circle (3);
\draw[otNavy,line width=0.8pt] (-1,2) -- (-4,2);
\pz{-1,2}
\node[lab,text=otNavy,anchor=north] at (-1,1.92) {$\Omega$};
\node[lab,text=otNavy,anchor=south] at (-2.5,2.05) {$3$};
\node[noteV,anchor=north] at (-1,-1.6) {disque de centre $\Omega(-1 + 2\mathrm{i})$\\et de rayon $3$};
""" + FIN

# --- 7. e^{it} sur le cercle unité
T7 = 0.9
FIGURES["c_eit"] = cercle_u(
    R=2.2,
    avant=(r"\draw[pointille] " + _pt(T7) + " -- (" + _n(math.cos(T7)) + ",0);" "\n"
           r"\draw[pointille] " + _pt(T7) + " -- (0," + _n(math.sin(T7)) + ");" "\n"
           r"\draw[vec,otGreen] (0,0) -- " + _pt(T7, 0.985) + ";" "\n"
           r"\draw[arcang] (0.26,0) arc (0:" + _deg(T7) + ":0.26);" "\n"
           r"\node[lab,text=otGreenDark] at " + _pt(T7 / 2, 0.4) + " {$t$};" "\n"
           r"\node[lab,anchor=north,text=otNavy] at (" + _n(math.cos(T7)) + r",-0.02) {$\cos t$};" "\n"
           r"\node[lab,anchor=east,text=otNavy] at (-0.02," + _n(math.sin(T7)) + r") {$\sin t$};"),
    points=[(T7, r"$\mathrm{e}^{\mathrm{i}t}$", V)],
    apres=r"\node[noteF,anchor=north] at (0,-1.33) {$\mathrm{e}^{\mathrm{i}t} = \cos t + \mathrm{i}\sin t$,\\de module $1$};",
)

# --- 8. multiplier par e^{ib} : tourner de b
A8, B8 = 0.45, 0.85
FIGURES["c_produit_u"] = cercle_u(
    R=2.2,
    avant=(r"\draw[otNavy,line width=0.8pt] (0,0) -- " + _pt(A8) + ";" "\n"
           r"\draw[otGreenDark,line width=0.8pt] (0,0) -- " + _pt(A8 + B8) + ";" "\n"
           r"\draw[arcangN] (0.3,0) arc (0:" + _deg(A8) + ":0.3);" "\n"
           r"\node[lab,text=otNavy] at " + _pt(A8 / 2, 0.45) + " {$a$};" "\n"
           r"\draw[arcang] " + _pt(A8, 0.5) + " arc (" + _deg(A8) + ":" + _deg(A8 + B8) + ":0.5);" "\n"
           r"\node[lab,text=otGreenDark] at " + _pt(A8 + B8 / 2, 0.64) + " {$b$};"),
    points=[(A8, r"$\mathrm{e}^{\mathrm{i}a}$", N), (A8 + B8, r"$\mathrm{e}^{\mathrm{i}(a + b)}$", V)],
    apres=r"\node[noteV,anchor=north] at (0,-1.33) {multiplier par $\mathrm{e}^{\mathrm{i}b}$ :\\tourner de l’angle $b$ autour de $O$};",
)

# --- 9. angle moitié : losange 0, 1, e^{it}, 1 + e^{it}
T9 = 1.15


def _angle_moitie():
    e = complex(math.cos(T9), math.sin(T9))
    d = 1 + e
    l = [r"\begin{scope}[x=2.4cm,y=2.4cm]"]
    l.append(r"\draw[axe] (-0.25,0) -- (1.85,0);")
    l.append(r"\draw[axe] (0,-0.2) -- (0,1.2);")
    l.append(r"\fill[otNavy!7] (0,0) -- (1,0) -- " + _c(d) + " -- " + _c(e) + " -- cycle;")
    l.append(r"\draw[pointille] (1,0) -- " + _c(d) + ";")
    l.append(r"\draw[pointille] " + _c(e) + " -- " + _c(d) + ";")
    l.append(r"\draw[vec,otNavy] (0,0) -- " + _c(e) + ";")
    l.append(r"\draw[vec,otNavy] (0,0) -- (1,0);")
    l.append(r"\draw[vec,otGreen] (0,0) -- " + _c(d) + ";")
    l.append(r"\draw[arcangN] (0.62,0) arc (0:" + _deg(T9) + ":0.62);")
    l.append(r"\draw[arcang] (0.3,0) arc (0:" + _deg(T9 / 2) + ":0.3);")
    l.append(r"\node[lab,text=otNavy] at " + _pt(T9 * 0.76, 0.76) + " {$t$};")
    l.append(r"\node[lab,text=otGreenDark] at " + _pt(0.27, 0.45) + r" {$\frac{t}{2}$};")
    l.append(r"\pz{1,0} \pz{" + _n(e.real) + "," + _n(e.imag) + r"} \pz[otGreenDark]{" + _n(d.real) + "," + _n(d.imag) + "}")
    l.append(r"\node[lab,text=otMuted,anchor=north east] at (0,0) {$O$};")
    l.append(r"\node[lab,text=otNavy,anchor=north] at (1,-0.03) {$1$};")
    l.append(r"\node[lab,text=otNavy,anchor=south east] at " + _c(e + 0.02j) + r" {$\mathrm{e}^{\mathrm{i}t}$};")
    l.append(r"\node[lab,text=otGreenDark,anchor=south west] at " + _c(d + 0.02) + r" {$1 + \mathrm{e}^{\mathrm{i}t}$};")
    l.append(r"\end{scope}")
    l.append(r"\node[noteV,anchor=north] at (2.0,-0.65) {losange : la diagonale est la bissectrice ;\\$1 + \mathrm{e}^{\mathrm{i}t} = 2\cos\frac{t}{2}\,\mathrm{e}^{\mathrm{i}t/2}$};")
    return tikz("\n".join(l))


FIGURES["c_angle_moitie"] = _angle_moitie()

# --- 10. somme des e^{ikt} : vecteurs unitaires mis bout à bout
T10, N10 = 2 * PI / 9, 5


def _somme_vecteurs():
    pts = [sum(cmath.exp(1j * j * T10) for j in range(k)) for k in range(N10 + 2)]
    c = 1 / (1 - cmath.exp(1j * T10))
    l = [r"\begin{scope}[x=1.75cm,y=1.75cm]"]
    l.append(r"\draw[axe] (-0.8,0) -- (2.35,0);")
    l.append(r"\draw[axe] (0,-0.3) -- (0,3.15);")
    l.append(r"\draw[otRule,line width=0.6pt] " + _c(c) + " circle (" + _n(abs(c)) + ");")
    l.append(r"\draw[pointille] (1,0) -- (1.55,0);")
    for k in range(N10 + 1):
        l.append(r"\draw[vecf,otNavy] " + _c(pts[k]) + " -- " + _c(pts[k + 1]) + ";")
    l.append(r"\draw[vec,otGreen] (0,0) -- " + _c(pts[N10 + 1]) + ";")
    l.append(r"\draw[otNavy,line width=0.7pt] (1.32,0) arc (0:" + _deg(T10) + ":0.32);")
    l.append(r"\node[lab,text=otNavy,anchor=west] at " + _c(1 + 0.38 * cmath.exp(1j * T10 / 2.4)) + " {$t$};")
    for k in range(1, N10 + 2):
        col = "otGreenDark" if k == N10 + 1 else "otNavy"
        l.append(r"\fill[" + col + "] " + _c(pts[k]) + " circle (1.9pt);")
    l.append(r"\node[lab,text=otMuted,anchor=north east] at (0,0) {$O$};")
    l.append(r"\node[lab,text=otNavy,anchor=north] at (0.5,-0.02) {$1$};")
    l.append(r"\node[lab,text=otNavy,anchor=south east] at " + _c((pts[1] + pts[2]) / 2 + (-0.03 + 0.03j)) + r" {$\mathrm{e}^{\mathrm{i}t}$};")
    l.append(r"\node[lab,text=otNavy,anchor=east] at " + _c((pts[2] + pts[3]) / 2 - 0.05) + r" {$\mathrm{e}^{2\mathrm{i}t}$};")
    l.append(r"\node[lab,text=otGreenDark,anchor=east] at " + _c(pts[N10 + 1] - 0.03) + r" {$S$};")
    l.append(r"\end{scope}")
    l.append(r"\node[noteF,anchor=north] at (1.35,-0.62) {ici $t = \frac{2\pi}{9}$ et $n = 5$ : les sommets\\sont sur un même cercle (en gris)};")
    l.append(r"\node[noteV,anchor=north] at (1.35,-1.35) {$S = 1 + \mathrm{e}^{\mathrm{i}t} + \dots + \mathrm{e}^{5\mathrm{i}t}$};")
    return tikz("\n".join(l))


FIGURES["c_somme_vecteurs"] = _somme_vecteurs()

# --- 11. forme trigonométrique
TH11, R11 = 0.62, 3.4
_m11 = complex(R11 * math.cos(TH11), R11 * math.sin(TH11))
FIGURES["c_forme_trigo"] = repere(-0.6, 3.9, -0.6, 2.75, 0.95, grille=(-0.5, -0.5, 3.6, 2.5)) + r"""
\draw[pointille] """ + _c(_m11) + " -- (" + _n(_m11.real) + r""",0);
\draw[pointille] """ + _c(_m11) + " -- (0," + _n(_m11.imag) + r""");
\draw[vec,otNavy] (0,0) -- """ + _c(_m11 * 0.985) + r""";
\draw[arcangO] (1.0,0) arc (0:""" + _deg(TH11) + r""":1.0);
\node[lab,text=otOrange!80!black] at """ + _pt(TH11 / 2, 1.28) + r""" {$\theta$};
\pz""" + "{" + _n(_m11.real) + "," + _n(_m11.imag) + "}" + r"""
\node[lab,text=otNavy,anchor=south west] at """ + _c(_m11 + 0.03 + 0.03j) + r""" {$M(z)$};
\node[lab,text=otNavy,anchor=south east] at """ + _c(_m11 * 0.55 + (-0.04 + 0.06j)) + r""" {$r = |z|$};
\node[lab,text=otMuted,anchor=north] at (""" + _n(_m11.real) + r""",-0.06) {$r\cos\theta$};
\node[lab,text=otMuted,anchor=east] at (-0.06,""" + _n(_m11.imag) + r""") {$r\sin\theta$};
\node[noteF,anchor=north] at (1.6,-0.65) {$z = r\,\mathrm{e}^{\mathrm{i}\theta}$ avec $r > 0$ :\\$\theta$ mesure l’angle $(\vec{u}, \overrightarrow{OM})$};
""" + FIN

# --- 12. a cos t + b sin t = √2 cos(t − 3π/4)
FIGURES["c_acos_bsin"] = r"""
\begin{tikzpicture}
\begin{axis}[otTrig, width=5.7cm, height=3.7cm, xmin=-0.9, xmax=6.95, ymin=-1.9, ymax=2.05,
  xtick={2.3562,5.4978}, xticklabels={}, ytick={-1.4142,1.4142}, yticklabels={$-\sqrt{2}$,$\sqrt{2}$}, ylabel={}]
  \draw[seuil] (axis cs:0.1,1.4142) -- (axis cs:6.6,1.4142);
  \draw[seuil] (axis cs:0.1,-1.4142) -- (axis cs:6.6,-1.4142);
  \addplot[pale, domain=0:6.6] {-cos(x)};
  \addplot[pale, dash pattern=on 4pt off 2pt, domain=0:6.6] {sin(x)};
  \addplot[courbe, domain=0:6.6] {sin(x)-cos(x)};
  \guidev{2.3562}{1.4142}
  \pnt[otGreenDark]{2.3562}{1.4142}
  \node[noteN,anchor=north] (n1) at (axis cs:3.0,-2.0) {en bleu : $f(t) = -\cos t + \sin t$};
  \node[noteF,anchor=north] at (n1.south) {en clair : $-\cos t$, et $\sin t$ en pointillés};
\end{axis}
\end{tikzpicture}"""

# --- 13. racines de l'unité : U_3 et U_6
def _polygone(n, R, labels, couleur="otGreenDark"):
    pts = " -- ".join(_pt(2 * PI * k / n) for k in range(n))
    s = [r"\begin{scope}[x=" + str(R) + "cm,y=" + str(R) + "cm]"]
    s.append(r"\fill[otGreen!13] " + pts + " -- cycle;")
    s.append(r"\draw[axe] (-1.32,0) -- (1.38,0);")
    s.append(r"\draw[axe] (0,-1.3) -- (0,1.36);")
    s.append(r"\draw[otNavy,line width=0.8pt] (0,0) circle (1);")
    s.append(r"\draw[" + couleur + ",line width=1pt] " + pts + " -- cycle;")
    for k in range(n):
        s.append(r"\fill[" + couleur + "] " + _pt(2 * PI * k / n) + " circle (2.2pt);")
    for k, lab in labels:
        t = 2 * PI * k / n
        if abs(math.sin(t)) < 1e-9:  # point sur l'axe réel : étiquette au-dessus de l'axe
            anc = "south west" if math.cos(t) > 0 else "south east"
            s.append(r"\node[lab,anchor=" + anc + ",text=" + couleur + "] at " + _pt(t, 1.03) + " {" + lab + "};")
            continue
        deg = (math.degrees(t) + 180) % 360
        s.append(r"\node[lab,anchor=" + f"{deg:.0f}" + ",text=" + couleur + "] at " + _pt(t, 1.07) + " {" + lab + "};")
    s.append(r"\end{scope}")
    return "\n".join(s)


FIGURES["c_racines_unite"] = tikz(
    _polygone(3, 1.07, [(0, "$1$"), (1, "$j$"), (2, "$j^2$")])
    + "\n" + r"\node[noteF,anchor=north] at (0,-1.62) {$\mathbb{U}_3$ : triangle équilatéral};"
    + "\n" + r"\begin{scope}[xshift=3.1cm]" + "\n"
    + _polygone(6, 1.07, [(0, "$1$"), (1, r"$\omega$"), (2, r"$\omega^2$"), (3, r"$\omega^3$"), (4, r"$\omega^4$"), (5, r"$\omega^5$")])
    + "\n" + r"\node[noteF,anchor=north] at (0,-1.62) {$\mathbb{U}_6$, $\omega = \mathrm{e}^{\mathrm{i}\pi/3}$};"
    + "\n" + r"\end{scope}"
)

# --- 14. racines cubiques de 8 e^{3iπ/4}
def _racines_cubiques():
    l = [r"\begin{scope}[x=0.92cm,y=0.92cm]"]
    l.append(r"\draw[axe] (-2.6,0) -- (2.75,0);")
    l.append(r"\draw[axe] (0,-2.55) -- (0,2.7);")
    l.append(r"\draw[otNavy!40,line width=0.7pt] (0,0) circle (2);")
    zs = [2 * cmath.exp(1j * (PI / 4 + 2 * k * PI / 3)) for k in range(3)]
    l.append(r"\fill[otGreen!13] " + " -- ".join(_c(z) for z in zs) + " -- cycle;")
    l.append(r"\draw[otGreenDark,line width=1pt] " + " -- ".join(_c(z) for z in zs) + " -- cycle;")
    l.append(r"\draw[otNavy,line width=0.7pt] (0,0) -- " + _c(zs[0]) + ";")
    l.append(r"\draw[arcangO] (0.75,0) arc (0:45:0.75);")
    l.append(r"\node[lab,text=otOrange!80!black,anchor=west] at " + _pt(PI / 8, 0.8) + r" {$\frac{\pi}{4}$};")
    labs = [r"$z_0$", r"$z_1$", r"$z_2$"]
    for z, lab in zip(zs, labs):
        t = cmath.phase(z)
        deg = (math.degrees(t) + 180) % 360
        l.append(r"\fill[otGreenDark] " + _c(z) + " circle (2.3pt);")
        l.append(r"\node[lab,text=otGreenDark,anchor=" + f"{deg:.0f}" + "] at " + _c(z * 1.06) + " {" + lab + "};")
    l.append(r"\node[lab,text=otNavy,anchor=south east] at " + _pt(PI / 4, 0.95) + r" {$2$};")
    l.append(r"\node[lab,text=otMuted,anchor=north east] at (0,0) {$O$};")
    l.append(r"\end{scope}")
    l.append(r"\node[noteV,anchor=north] at (0,-2.45) {les trois racines cubiques de $8\,\mathrm{e}^{3\mathrm{i}\pi/4}$ :\\un triangle équilatéral de rayon $2$};")
    return tikz("\n".join(l))


FIGURES["c_racines_cubiques"] = _racines_cubiques()

# --- 15. solutions de e^z = 1 - i√3 : sur une verticale, espacées de 2π
L2 = math.log(2)


def _exp_solutions():
    ys = [-PI / 3 + 2 * k * PI for k in (-1, 0, 1)]
    l = [repere(-0.9, 2.3, -8.6, 6.9, 1.6, 0.38, O="sud-ouest").rstrip("\n")]
    l.append(r"\draw[otGreen!70,line width=0.8pt,dash pattern=on 4pt off 2.5pt] (" + _n(L2) + ",-8.4) -- (" + _n(L2) + ",6.6);")
    l.append(r"\draw[otMuted,line width=0.5pt] (" + _n(L2) + ",0) ++(0,-2pt) -- ++(0,4pt);")
    l.append(r"\node[grad,anchor=south west] at (" + _n(L2) + r",0) [yshift=1.5pt,xshift=2pt] {$\ln 2$};")
    for k, y in zip((-1, 0, 1), ys):
        l.append(r"\fill[otGreenDark] (" + _n(L2) + "," + _n(y) + ") circle (2.3pt);")
        lab = {-1: r"$z_{-1}$", 0: r"$z_0$", 1: r"$z_1$"}[k]
        l.append(r"\node[lab,text=otGreenDark,anchor=west] at (" + _n(L2 + 0.07) + "," + _n(y) + ") {" + lab + "};")
    for y0, y1 in ((ys[0], ys[1]), (ys[1], ys[2])):
        l.append(r"\draw[cote] (" + _n(L2 - 0.35) + "," + _n(y0) + ") -- (" + _n(L2 - 0.35) + "," + _n(y1) + r") node[midway,coteTexte] {$2\pi$};")
    l.append(r"\node[noteV,anchor=west] at (1.25,3.4) {solutions de\\$\mathrm{e}^z = 1 - \mathrm{i}\sqrt{3}$};")
    l.append(r"\node[noteF,anchor=west] at (1.25,-4.6) {$z_k = \ln 2 + \mathrm{i}\,y_k$, avec\\$y_k = -\frac{\pi}{3} + 2k\pi$};")
    l.append(FIN)
    return "\n".join(l)


FIGURES["c_exp_solutions"] = _exp_solutions()


# --- 16. le quotient (c - a)/(b - a) : rapport des longueurs, angle
def _quotient():
    a, b, c = 0 + 0j, 3.0 + 0.6j, 1.4 + 2.2j
    tb, tc = cmath.phase(b - a), cmath.phase(c - a)
    l = []
    l.append(r"\fill[otNavy!6] " + _c(a) + " -- " + _c(b) + " -- " + _c(c) + " -- cycle;")
    l.append(r"\draw[otMuted,line width=0.6pt] " + _c(b) + " -- " + _c(c) + ";")
    l.append(r"\draw[vec,otNavy] " + _c(a) + " -- " + _c(b) + ";")
    l.append(r"\draw[vec,otGreen] " + _c(a) + " -- " + _c(c) + ";")
    l.append(r"\draw[arcangO] " + _pt(tb, 0.8) + " arc (" + _deg(tb) + ":" + _deg(tc) + ":0.8);")
    l.append(r"\node[lab,text=otOrange!80!black] at " + _pt((tb + tc) / 2, 1.08) + r" {$\theta$};")
    l.append(r"\pz{" + _n(a.real) + "," + _n(a.imag) + r"} \pz{" + _n(b.real) + "," + _n(b.imag) + r"} \pz[otGreenDark]{" + _n(c.real) + "," + _n(c.imag) + "}")
    l.append(r"\node[lab,text=otNavy,anchor=north east] at " + _c(a) + " {$A(a)$};")
    l.append(r"\node[lab,text=otNavy,anchor=west] at " + _c(b + 0.06) + " {$B(b)$};")
    l.append(r"\node[lab,text=otGreenDark,anchor=south] at " + _c(c + 0.05j) + " {$C(c)$};")
    l.append(r"\node[noteF,anchor=north] at (1.5,-0.45) {$\left|\dfrac{c - a}{b - a}\right| = \dfrac{AC}{AB}$\\[3pt]$\arg\dfrac{c - a}{b - a} \equiv \theta = (\overrightarrow{AB}, \overrightarrow{AC})$};")
    return tikz("\n".join(l))


FIGURES["c_quotient"] = _quotient()

# --- 17. exemple : A(2), B(1 + i), C(4 + 2i) : rectangle en A, AC = 2 AB
FIGURES["c_rectangle"] = repere(-0.6, 4.7, -0.6, 2.75, 1.0, grille=(-0.5, -0.5, 4.5, 2.5),
                                tx=((1, "1"), (3, "3"), (4, "4")), ty=((1, "1"), (2, "2"))) + r"""
\coordinate (A) at (2,0); \coordinate (B) at (1,1); \coordinate (C) at (4,2);
\draw[otMuted,line width=0.6pt] (B) -- (C);
\draw[vec,otNavy] (A) -- (B);
\draw[vec,otGreen] (A) -- (C);
\angledroit[0.2]{B}{A}{C}
\pz{2,0} \pz{1,1} \pz[otGreenDark]{4,2}
\node[lab,text=otNavy,anchor=north] at (2.08,-0.28) {$A$};
\node[lab,text=otNavy,anchor=south east] at (0.98,1.02) {$B$};
\node[lab,text=otGreenDark,anchor=south west] at (4.02,2.02) {$C$};
\node[noteV,anchor=north] at (2.1,-0.7) {$\dfrac{c - a}{b - a} = -2\mathrm{i}$ : angle droit en $A$\\et $AC = 2AB$};
""" + FIN


# --- 18. homothétie et rotation
def _transformations():
    l = []
    # homothétie de centre Ω, rapport 2
    l.append(r"\coordinate (W) at (0,0); \coordinate (M) at (1.1,0.55); \coordinate (Mp) at (2.2,1.1);")
    l.append(r"\coordinate (P) at (0.55,1.0); \coordinate (Pp) at (1.1,2.0);")
    l.append(r"\draw[pointille] (W) -- (Mp);")
    l.append(r"\draw[pointille] (W) -- (Pp);")
    l.append(r"\draw[otNavy,line width=0.9pt] (M) -- (P);")
    l.append(r"\draw[otGreenDark,line width=1.1pt] (Mp) -- (Pp);")
    l.append(r"\pz[otInk]{W} \pz{M} \pz{P} \pz[otGreenDark]{Mp} \pz[otGreenDark]{Pp}")
    l.append(r"\node[lab,text=otInk,anchor=north east] at (W) {$\Omega$};")
    l.append(r"\node[lab,text=otNavy,anchor=north west] at (M) {$M$};")
    l.append(r"\node[lab,text=otNavy,anchor=east] at (0.5,1.0) {$P$};")
    l.append(r"\node[lab,text=otGreenDark,anchor=north west] at (Mp) {$M'$};")
    l.append(r"\node[lab,text=otGreenDark,anchor=east] at (1.05,2.0) {$P'$};")
    l.append(r"\node[noteF,anchor=north] at (1.1,-0.4) {homothétie, rapport $2$ :\\$z' - \omega = 2(z - \omega)$};")
    # rotation de centre Ω, angle θ
    l.append(r"\begin{scope}[xshift=3.35cm]")
    th = 1.05
    m = complex(1.9, 0.3)
    mp = m * cmath.exp(1j * th)
    l.append(r"\coordinate (W) at (0,0); \coordinate (M) at " + _c(m) + r"; \coordinate (Mp) at " + _c(mp) + ";")
    l.append(r"\draw[otMuted!60,line width=0.6pt,dash pattern=on 3pt off 2pt] " + _pt(cmath.phase(m) - 0.25, abs(m))
             + " arc (" + _deg(cmath.phase(m) - 0.25) + ":" + _deg(cmath.phase(mp) + 0.2) + ":" + _n(abs(m)) + ");")
    l.append(r"\draw[otNavy,line width=0.8pt] (W) -- (M);")
    l.append(r"\draw[otGreenDark,line width=0.8pt] (W) -- (Mp);")
    l.append(r"\draw[arcang] " + _pt(cmath.phase(m), 0.6) + " arc (" + _deg(cmath.phase(m)) + ":" + _deg(cmath.phase(mp)) + ":0.6);")
    l.append(r"\node[lab,text=otGreenDark] at " + _pt(cmath.phase(m) + th / 2, 0.82) + r" {$\theta$};")
    l.append(r"\pz[otInk]{W} \pz{M} \pz[otGreenDark]{Mp}")
    l.append(r"\node[lab,text=otInk,anchor=north east] at (W) {$\Omega$};")
    l.append(r"\node[lab,text=otNavy,anchor=west] at " + _c(m + 0.05) + r" {$M$};")
    l.append(r"\node[lab,text=otGreenDark,anchor=south west] at " + _c(mp + 0.04 + 0.03j) + r" {$M'$};")
    l.append(r"\node[noteF,anchor=north] at (0.95,-0.4) {rotation, angle $\theta$ :\\$z' - \omega = \mathrm{e}^{\mathrm{i}\theta}(z - \omega)$};")
    l.append(r"\end{scope}")
    return tikz("\n".join(l))


FIGURES["c_transformations"] = _transformations()


# --- 19. similitude z -> 2i z + 1 - 2i : centre 1, rapport 2, angle π/2
def _similitude():
    f = lambda z: 2j * z + 1 - 2j
    tri = [2 + 0.0j, 2.6 + 0.3j, 2.15 + 0.35j]
    img = [f(z) for z in tri]
    l = [repere(-0.5, 3.3, -0.5, 3.9, 1.05, grille=(-0.4, -0.4, 3, 3.6),
                O="sud-ouest").rstrip("\n")]
    l.append(r"\fill[otNavy!12] " + " -- ".join(_c(z) for z in tri) + " -- cycle;")
    l.append(r"\fill[otGreen!20] " + " -- ".join(_c(z) for z in img) + " -- cycle;")
    l.append(r"\draw[otNavy,line width=1.2pt] (1,0) -- (2,0);")
    l.append(r"\draw[otGreenDark,line width=1.2pt] (1,0) -- (1,2);")
    l.append(r"\draw[otNavy,line width=0.9pt] " + " -- ".join(_c(z) for z in tri) + " -- cycle;")
    l.append(r"\draw[otGreenDark,line width=1pt] " + " -- ".join(_c(z) for z in img) + " -- cycle;")
    l.append(r"\draw[otGreenDark,line width=0.7pt,-{Stealth[length=1.6mm]}] (1.5,0) arc (0:90:0.5);")
    l.append(r"\node[lab,text=otGreenDark] at " + _c(1 + 0.68 * cmath.exp(1j * PI / 4)) + r" {$\frac{\pi}{2}$};")
    l.append(r"\pz[otInk]{1,0} \pz{2,0} \pz[otGreenDark]{1,2}")
    l.append(r"\node[lab,text=otInk,anchor=north] at (1,-0.06) {$\Omega$};")
    l.append(r"\node[lab,text=otNavy,anchor=north] at (2,-0.06) {$M$};")
    l.append(r"\node[lab,text=otGreenDark,anchor=north east] at (0.96,1.97) {$M'$};")
    l.append(r"\node[lab,text=otNavy,anchor=north] at (1.5,-0.06) {$1$};")
    l.append(r"\node[lab,text=otGreenDark,anchor=west] at (1.03,1.0) {$2$};")
    l.append(r"\node[noteV,anchor=north] at (1.4,-0.6) {$f(z) - 1 = 2\mathrm{i}(z - 1)$ :\\rapport $2$, angle $\frac{\pi}{2}$, centre $\Omega(1)$};")
    l.append(FIN)
    return "\n".join(l)


FIGURES["c_similitude"] = _similitude()


# --- 20. la conjugaison renverse l'orientation
def _reflexion():
    A, B, C = 0.8 + 0.45j, 3.0 + 0.75j, 1.6 + 1.85j
    l = [repere(-0.5, 3.8, -2.25, 2.3, 1.0, O="nord-ouest").rstrip("\n")]
    l.append(r"\fill[otNavy!10] " + _c(A) + " -- " + _c(B) + " -- " + _c(C) + " -- cycle;")
    l.append(r"\draw[otNavy,line width=0.9pt] " + _c(A) + " -- " + _c(B) + " -- " + _c(C) + " -- cycle;")
    Ab, Bb, Cb = A.conjugate(), B.conjugate(), C.conjugate()
    l.append(r"\fill[otGreen!18] " + _c(Ab) + " -- " + _c(Bb) + " -- " + _c(Cb) + " -- cycle;")
    l.append(r"\draw[otGreenDark,line width=1pt] " + _c(Ab) + " -- " + _c(Bb) + " -- " + _c(Cb) + " -- cycle;")
    g = (A + B + C) / 3
    gb = g.conjugate()
    l.append(r"\draw[otNavy,line width=0.8pt,-{Stealth[length=1.6mm]}] " + _c(g + 0.28) + " arc (0:280:0.28);")
    l.append(r"\draw[otGreenDark,line width=0.8pt,-{Stealth[length=1.6mm]}] " + _c(gb + 0.28) + " arc (0:-280:0.28);")
    for P, lab, anc in ((A, "A", "east"), (B, "B", "west"), (C, "C", "south")):
        l.append(r"\pz{" + _n(P.real) + "," + _n(P.imag) + "}")
        l.append(r"\node[lab,text=otNavy,anchor=" + anc + "] at " + _c(P) + " {$" + lab + "$};")
    for P, lab, anc in ((Ab, "A'", "east"), (Bb, "B'", "west"), (Cb, "C'", "north")):
        l.append(r"\pz[otGreenDark]{" + _n(P.real) + "," + _n(P.imag) + "}")
        l.append(r"\node[lab,text=otGreenDark,anchor=" + anc + "] at " + _c(P) + " {$" + lab + "$};")
    l.append(r"\node[noteF,anchor=west] at (2.55,1.75) {sens direct};")
    l.append(r"\node[noteV,anchor=west] at (2.55,-1.75) {sens indirect};")
    l.append(FIN)
    return "\n".join(l)


FIGURES["c_reflexion"] = _reflexion()


# =====================================================================
# EXERCICES
# =====================================================================
def _P(z, col="otNavy", lab=None, anc="south", tcol=None, r="2.2pt", dx=0.0, dy=0.0):
    """Point d'affixe z (complexe) et son étiquette."""
    s = r"\fill[" + col + "] " + _c(z) + " circle (" + r + ");"
    if lab:
        s += "\n" + r"\node[lab,text=" + (tcol or col) + ",anchor=" + anc + "] at " + _c(z + complex(dx, dy)) + " {" + lab + "};"
    return s


def _Pv(z, col="otNavy"):
    """Point exclu (cercle vide)."""
    return r"\draw[" + col + ",fill=white,line width=0.9pt] " + _c(z) + " circle (2.4pt);"


J = cmath.exp(2j * PI / 3)

# ---------------------------------------------------------------- exercice 1
_E1 = {"A": 1 + 1j, "B": -2 + 2j, "C": -1 - 2j}
_E1_T = dict(tx=((-2, "-2"), (-1, "-1"), (1, "1"), (2, "2")), ty=((-2, "-2"), (-1, "-1"), (1, "1"), (2, "2")))


def _e1_base(ymin=-3.6, ymax=2.75, O="sud-est"):
    return repere(-2.9, 3.0, ymin, ymax, 0.82, grille=(-2.5, ymin + 0.1, 2.5, ymax - 0.25), O=None, **_E1_T)


def _e1_points():
    l = [_e1_base(ymin=-2.75).rstrip("\n")]
    l.append(_P(_E1["A"], N, "$A$", "south west"))
    l.append(_P(_E1["B"], N, "$B$", "south"))
    l.append(_P(_E1["C"], N, "$C$", "north east"))
    l.append(FIN)
    return "\n".join(l)


def _e1_parallelogramme():
    A, B, C = _E1["A"], _E1["B"], _E1["C"]
    D = A + C - B
    I = (A + C) / 2
    l = [_e1_base(ymin=-3.75).rstrip("\n")]
    l.append(r"\fill[otGreen!12] " + " -- ".join(_c(z) for z in (A, B, C, D)) + " -- cycle;")
    l.append(r"\draw[pointille] " + _c(A) + " -- " + _c(C) + ";")
    l.append(r"\draw[pointille] " + _c(B) + " -- " + _c(D) + ";")
    l.append(r"\draw[otGreenDark,line width=0.9pt] " + _c(B) + " -- " + _c(C) + " -- " + _c(D) + " -- " + _c(A) + ";")
    l.append(r"\draw[vec,otNavy] " + _c(A) + " -- " + _c(B) + ";")
    l.append(r"\draw[vec,otGreen] " + _c(D) + " -- " + _c(C) + ";")
    l.append(_P(A, N, "$A$", "south west"))
    l.append(_P(B, N, "$B$", "south"))
    l.append(_P(C, N, "$C$", "north east", dx=-0.04, dy=-0.04))
    l.append(_P(D, V, "$D$", "west", dx=0.06))
    l.append(_P(I, V, "$I$", "west", dx=0.08))
    l.append(r"\node[noteV,anchor=north] at (0,-3.85) {$\overrightarrow{AB} = \overrightarrow{DC}$ : $d = a + c - b = 2 - 3\mathrm{i}$};")
    l.append(FIN)
    return "\n".join(l)


def _e1_symetriques():
    A = _E1["A"]
    l = [repere(-2.0, 2.2, -1.85, 1.9, 1.2, grille=(-1.6, -1.6, 1.6, 1.6), O=None,
                tx=((1, "1", "north west"), (-1, "-1", "north east")), ty=((1, "1", "south east"), (-1, "-1", "north east"))).rstrip("\n")]
    l.append(r"\draw[pointille] " + _c(A) + " -- " + _c(A.conjugate()) + ";")
    l.append(r"\draw[pointille] " + _c(A) + " -- " + _c(-A.conjugate()) + ";")
    l.append(r"\draw[pointille] " + _c(A) + " -- " + _c(-A) + ";")
    l.append(_P(A, N, "$A(a)$", "south west"))
    l.append(_P(A.conjugate(), V, r"$A_1(\overline{a})$", "north west"))
    l.append(_P(-A.conjugate(), V, r"$A_2(-\overline{a})$", "south east"))
    l.append(_P(-A, V, "$A_3(-a)$", "north east"))
    l.append(r"\node[lab,text=otMuted,anchor=north west] at (0.02,-0.02) {$O$};")
    l.append(FIN)
    return "\n".join(l)


def _e1_solutions():
    l = [repere(-1.35, 1.55, -1.25, 1.35, 1.75, O="sud-ouest").rstrip("\n")]
    l.append(r"\draw[otNavy!40,line width=0.7pt] (0,0) circle (1);")
    pts = [1, J, J ** 2]
    l.append(r"\draw[otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt] " + " -- ".join(_c(z) for z in pts) + " -- cycle;")
    l.append(_P(0j, V, "", r="2.4pt"))
    l.append(_P(1 + 0j, V, "$1$", "south west", dx=0.02, dy=0.02))
    l.append(_P(J, V, r"$-\frac{1}{2} + \mathrm{i}\frac{\sqrt{3}}{2}$", "south east", dy=0.03))
    l.append(_P(J ** 2, V, r"$-\frac{1}{2} - \mathrm{i}\frac{\sqrt{3}}{2}$", "north east", dy=-0.03))
    l.append(r"\node[noteV,anchor=north] at (0,-1.3) {les solutions : $O$ et les trois sommets\\d’un triangle équilatéral inscrit dans $\mathbb{U}$};")
    l.append(FIN)
    return "\n".join(l)


FIGURES["e1_points"] = _e1_points()
FIGURES["e1_parallelogramme"] = _e1_parallelogramme()
FIGURES["e1_symetriques"] = _e1_symetriques()
FIGURES["e1_solutions"] = _e1_solutions()


# ---------------------------------------------------------------- exercice 2
def _e2_formes():
    z1, z2 = -2 + 2j, complex(-1, -math.sqrt(3))
    z4 = 3 * cmath.exp(7j * PI / 6)
    l = [repere(-3.35, 3.4, -2.0, 2.55, 0.8, grille=(-3, -1.8, 3, 2.3), O="sud-est",
                tx=((1, "1"), (2, "2"))).rstrip("\n")]
    l.append(r"\draw[otOrange!85!black,line width=0.7pt,dash pattern=on 3pt off 2pt] " + _c(-z4) + " -- " + _c(z4) + ";")
    l.append(r"\draw[otNavy,line width=0.8pt] (0,0) -- " + _c(z1) + ";")
    l.append(r"\draw[otNavy,line width=0.8pt] (0,0) -- " + _c(z2) + ";")
    l.append(r"\draw[arcang] (0.55,0) arc (0:135:0.55);")
    l.append(r"\node[lab,text=otGreenDark,anchor=south west] at " + _pt(0.95, 0.62) + r" {$\frac{3\pi}{4}$};")
    # rayon 0,78 : l'arc ne touche plus la graduation 1 de l'axe réel
    l.append(r"\draw[arcangN] (0.78,0) arc (0:-120:0.78);")
    l.append(r"\node[lab,text=otNavy,anchor=north west] at " + _pt(-0.75, 0.98) + r" {$-\frac{2\pi}{3}$};")
    l.append(_P(z1, N, "$z_1$", "south east"))
    l.append(_P(z2, N, "$z_2$", "north"))
    l.append(_P(z4, V, "$z_4$", "north"))
    l.append(_P(-z4, O_, r"$3\,\mathrm{e}^{\mathrm{i}\pi/6}$", "south west", tcol="otOrange!80!black"))
    l.append(r"\node[noteF,anchor=north] at (0,-2.05) {$z_4 = -3\,\mathrm{e}^{\mathrm{i}\pi/6}$ : le signe $-$ fait faire\\un demi-tour autour de $O$\\au point $3\,\mathrm{e}^{\mathrm{i}\pi/6}$ (en orange)};")
    l.append(FIN)
    return "\n".join(l)


FIGURES["e2_formes"] = _e2_formes()

FIGURES["e2_courbe"] = r"""
\begin{tikzpicture}
\begin{axis}[otTrig, width=5.7cm, height=3.9cm, xmin=-3.6, xmax=3.75, ymin=-4.4, ymax=4.3,
  xtick={-0.5236,2.618}, xticklabels={}, ytick=\empty, ylabel={}]
  \addplot[courbe, domain=-3.1416:3.1416] {2*sqrt(3)*cos(x+pi/6)};
  \guidev{-0.5236}{3.4641}
  \guidev{2.618}{-3.4641}
  \pnt[otGreenDark]{-0.5236}{3.4641}
  \pnt[otGreenDark]{2.618}{-3.4641}
  \node[anchor=south west,text=otNavy,inner sep=1pt] at (axis cs:0.9,2.3) {$y = f(t)$};
  \node[anchor=south,text=otGreenDark,inner sep=1.5pt] at (axis cs:-0.5236,3.55) {$2\sqrt{3}$};
  \node[anchor=north,text=otGreenDark,inner sep=1.5pt] at (axis cs:2.618,-3.55) {$-2\sqrt{3}$};
\end{axis}
\end{tikzpicture}"""


# ---------------------------------------------------------------- exercice 3
def _e3_parallelogramme():
    z, zp = 3.0 + 0.6j, 1.0 + 1.8j
    l = []
    l.append(r"\fill[otNavy!6] (0,0) -- " + _c(z) + " -- " + _c(z + zp) + " -- " + _c(zp) + " -- cycle;")
    l.append(r"\draw[otNavy,line width=1pt] (0,0) -- " + _c(z) + " -- " + _c(z + zp) + " -- " + _c(zp) + " -- cycle;")
    l.append(r"\draw[otGreenDark,line width=1.2pt] (0,0) -- " + _c(z + zp) + ";")
    l.append(r"\draw[otOrange!85!black,line width=1.2pt] " + _c(z) + " -- " + _c(zp) + ";")
    l.append(_P(0j, "otInk", "$O$", "north east"))
    l.append(_P(z, N, "$M(z)$", "north west", dx=0.02))
    l.append(_P(zp, N, "$M'(z')$", "south east"))
    l.append(_P(z + zp, V, "$P(z + z')$", "south west"))
    l.append(r"\node[lab,text=otNavy,anchor=north] at " + _c(z / 2 - 0.04j) + " {$|z|$};")
    l.append(r"\node[lab,text=otNavy,anchor=east] at " + _c(zp / 2 - 0.06) + " {$|z'|$};")

    l.append(r"\node[noteN,anchor=north] at (2.0,-0.55) {côtés $|z|$ et $|z'|$ en bleu ;};")
    l.append(r"\node[noteV,anchor=north] at (2.0,-1.05) {diagonale $OP = |z + z'|$ en vert ;};")
    l.append(r"\node[noteO,anchor=north] at (2.0,-1.55) {diagonale $M'M = |z - z'|$ en orange};")
    return tikz("\n".join(l), "x=0.85cm,y=0.85cm,line cap=round,line join=round")


FIGURES["e3_parallelogramme"] = _e3_parallelogramme()


def _e3_ensembles_1():
    l = [repere(-2.6, 4.75, -3.55, 4.6, 0.68, grille=(-2.2, -3.3, 4.4, 4.3), O="sud-ouest",
                tx=((1, "1"),), ty=((1, "1"),)).rstrip("\n")]
    l.append(r"\draw[otNavy,line width=1.1pt] (2,-1) circle (2);")
    l.append(r"\fill[otGreen!25] (-1,2) circle (1);")
    l.append(r"\draw[otGreenDark,line width=1pt,dash pattern=on 3pt off 2pt] (-1,2) circle (1);")
    l.append(r"\draw[otOrange!85!black,line width=1.1pt] (-0.15,4.45) -- (2.45,-3.35);")
    l.append(r"\draw[pointille] (3,0) -- (0,-1);")
    l.append(_P(2 - 1j, N, r"$\Omega_1$", "west", dx=0.08))
    l.append(_P(-1 + 2j, V, r"$\Omega_2$", "north", dy=-0.05))
    l.append(_P(3 + 0j, "otOrange!85!black", "$A$", "south west", tcol="otOrange!80!black"))
    l.append(_P(-1j, "otOrange!85!black", "$B$", "north east", tcol="otOrange!80!black"))
    l.append(r"\node[lab,text=otNavy,anchor=north west] at (3.45,-2.4) {$E_1$};")
    l.append(r"\node[lab,text=otGreenDark,anchor=east] at (-2.05,2.7) {$E_2$};")
    l.append(r"\node[lab,text=otOrange!80!black,anchor=west] at (0.15,4.2) {$E_3$};")
    l.append(FIN)
    return "\n".join(l)


FIGURES["e3_ensembles_1"] = _e3_ensembles_1()


def _e3_ensembles_2():
    l = []
    # E4 : couronne
    l.append(r"\begin{scope}[x=0.5cm,y=0.5cm]")
    l.append(r"\draw[grille] (-2.5,-1.5) grid (2.5,3.5);")
    l.append(r"\fill[otGreen!25,even odd rule] (0,1) circle (2) (0,1) circle (1);")
    l.append(r"\draw[axe] (-2.8,0) -- (2.9,0);")
    l.append(r"\draw[axe] (0,-1.6) -- (0,3.75);")
    l.append(r"\draw[otGreenDark,line width=1pt] (0,1) circle (2);")
    l.append(r"\draw[otGreenDark,line width=1pt] (0,1) circle (1);")
    l.append(r"\fill[otNavy] (0,1) circle (2.2pt);")
    l.append(r"\node[lab,text=otNavy,anchor=west] at (0.08,1.05) {$\mathrm{i}$};")
    l.append(r"\node[lab,text=otMuted,anchor=north east] at (0,0) {$O$};")
    l.append(r"\node[noteV,anchor=north] at (0,-1.75) {$E_4$ : couronne};")
    l.append(r"\end{scope}")
    # E5 : disque fermé de centre 1 - i
    l.append(r"\begin{scope}[xshift=3.3cm,x=0.5cm,y=0.5cm]")
    l.append(r"\draw[grille] (-1.5,-2.5) grid (2.5,2.5);")
    l.append(r"\fill[otGreen!25] (1,-1) circle (1);")
    l.append(r"\draw[axe] (-1.7,0) -- (2.9,0);")
    l.append(r"\draw[axe] (0,-2.6) -- (0,2.75);")
    l.append(r"\draw[otGreenDark,line width=1pt] (1,-1) circle (1);")
    l.append(r"\fill[otNavy] (1,-1) circle (2.2pt);")
    l.append(r"\fill[otOrange!85!black] (1,1) circle (2.2pt);")
    l.append(r"\node[lab,text=otNavy,anchor=north] at (1,-1.08) {$1 - \mathrm{i}$};")
    l.append(r"\node[lab,text=otOrange!80!black,anchor=south] at (1,1.08) {$1 + \mathrm{i}$};")
    l.append(r"\node[lab,text=otMuted,anchor=north east] at (0,0) {$O$};")
    l.append(r"\node[noteV,anchor=north] at (0.5,-2.75) {$E_5$ : disque fermé};")
    l.append(r"\end{scope}")
    l.append(r"\node[noteO,anchor=north] at (1.65,-1.95) {en orange : le point $1 + \mathrm{i}$,\\qui n’est pas le centre de $E_5$};")
    return tikz("\n".join(l))


FIGURES["e3_ensembles_2"] = _e3_ensembles_2()


def _e3_segment():
    l = []
    l.append(r"\begin{scope}[x=1.55cm,y=1.55cm]")
    l.append(r"\draw[axe] (-1.75,0) -- (1.85,0);")
    l.append(r"\draw[otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt] (-1,0) -- (0.35,0.75) -- (1,0);")
    l.append(r"\draw[otGreen,line width=3.2pt,line cap=butt] (-1,0) -- (1,0);")
    l.append(r"\fill[otGreenDark] (-1,0) circle (2.4pt);")
    l.append(r"\fill[otGreenDark] (1,0) circle (2.4pt);")
    l.append(r"\fill[otNavy] (0.35,0.75) circle (2.2pt);")
    l.append(r"\node[lab,text=otGreenDark,anchor=north] at (-1,-0.08) {$A(-1)$};")
    l.append(r"\node[lab,text=otGreenDark,anchor=north] at (1,-0.08) {$B(1)$};")
    l.append(r"\node[lab,text=otNavy,anchor=south] at (0.35,0.8) {$M$};")
    l.append(r"\end{scope}")
    l.append(r"\node[noteF,anchor=north] at (0,-0.65) {hors du segment : $MA + MB > AB$} ;")
    l.append(r"\node[noteV,anchor=north] at (0,-1.1) {sur le segment vert : $MA + MB = AB = 2$};")
    return tikz("\n".join(l))


FIGURES["e3_segment"] = _e3_segment()


def _e3_majoration():
    l = [repere(-3.6, 5.85, -4.4, 4.6, 0.57, O="sud-ouest").rstrip("\n")]
    l.append(r"\draw[otNavy!45,line width=0.7pt,dash pattern=on 3pt off 2pt] (0,0) circle (4);")
    l.append(r"\draw[otGreenDark,line width=1.1pt] (1,0) circle (4);")
    l.append(r"\fill[otNavy] (1,0) circle (2pt);")
    l.append(r"\node[lab,text=otNavy,anchor=north] at (1,-0.05) {$1$};")
    l.append(r"\fill[otGreenDark] (5,0) circle (2.4pt);")
    l.append(r"\fill[otGreenDark] (-3,0) circle (2.4pt);")
    l.append(r"\draw[cote] (0,0.55) -- (5,0.55) node[midway,coteTexte] {$5$};")
    l.append(r"\draw[cote] (0,-0.75) -- (-3,-0.75) node[midway,coteTexte] {$3$};")
    # étiquettes écartées du cercle vert (« −3 » à l'intérieur : le cercle pointillé est juste à gauche)
    l.append(r"\node[lab,text=otGreenDark,anchor=north west] at (5.22,-0.08) {$5$};")
    l.append(r"\node[lab,text=otGreenDark,anchor=south west] at (-2.72,0.08) {$-3$};")
    l.append(r"\node[noteV,anchor=west] at (3.0,3.9) {$z^2 + 1$};")
    l.append(r"\node[noteF,anchor=east] at (-2.55,3.5) {$|z^2| = 4$};")
    l.append(r"\node[noteF,anchor=north] at (1,-4.45) {en vert : le cercle de centre $1$ et de rayon $4$,\\décrit par $z^2 + 1$ ; distances à $O$ entre $3$ et $5$};")
    l.append(FIN)
    return "\n".join(l)


FIGURES["e3_majoration"] = _e3_majoration()


# ---------------------------------------------------------------- exercice 4
TH4 = 1.0
FIGURES["e4_conjuguees"] = cercle_u(
    R=2.0,
    avant=(r"\draw[pointille] " + _pt(TH4) + " -- " + _pt(-TH4) + ";" "\n"
           r"\draw[otNavy,line width=0.7pt] (0,0) -- " + _pt(TH4) + ";" "\n"
           r"\draw[otNavy,line width=0.7pt] (0,0) -- " + _pt(-TH4) + ";" "\n"
           r"\draw[arcangN] (0.3,0) arc (0:" + _deg(TH4) + ":0.3);" "\n"
           r"\node[lab,text=otNavy] at " + _pt(TH4 / 2, 0.45) + r" {$\theta$};" "\n"
           r"\fill[otNavy] (" + _n(math.cos(TH4)) + ",0) circle (1.8pt);" "\n"
           r"\node[lab,text=otNavy,anchor=north west] at (" + _n(math.cos(TH4) + 0.02) + r",-0.02) {$\cos\theta$};"),
    points=[(TH4, r"$\mathrm{e}^{\mathrm{i}\theta}$", V), (-TH4, r"$\mathrm{e}^{-\mathrm{i}\theta}$", V)],
    lab1="", labi="",
    apres=r"\node[noteV,anchor=north] at (0,-1.32) {deux solutions conjuguées,\\de somme $2\cos\theta$ et de produit $1$};",
)


def _e4_racines():
    l = [repere(-1.45, 1.6, -1.3, 2.55, 1.55, grille=(-1.2, -1.1, 1.3, 2.3), O="sud-ouest").rstrip("\n")]
    l.append(r"\draw[otNavy!40,line width=0.7pt] (0,0) circle (1);")
    l.append(_P(2j, V, r"$2\mathrm{i}$", "west", dx=0.06))
    l.append(_P(J, V, "$j$", "south east"))
    l.append(_P(J ** 2, V, "$j^2$", "north east"))
    l.append(r"\node[noteV,anchor=north] at (0.1,-1.35) {solutions de $P(z) = 0$ :\\$2\mathrm{i}$, $j$ et $j^2$};")
    l.append(FIN)
    return "\n".join(l)


FIGURES["e4_racines"] = _e4_racines()


# ---------------------------------------------------------------- exercice 5
T5 = 2.05


def _e5_thales(corrige):
    m = cmath.exp(1j * T5)
    s = [r"\begin{tikzpicture}[x=2.1cm,y=2.1cm,line cap=round,line join=round]"]
    s.append(r"\draw[axe] (-1.35,0) -- (1.4,0);")
    s.append(r"\draw[axe] (0,-1.25) -- (0,1.3);")
    s.append(r"\draw[otNavy,line width=1pt] (0,0) circle (1);")
    s.append(r"\draw[otNavy!60,line width=0.6pt] (-1,0) -- (1,0);")
    s.append(r"\fill[otNavy!7] (-1,0) -- " + _c(m) + " -- (1,0) -- cycle;")
    s.append(r"\draw[otNavy,line width=0.9pt] (-1,0) -- " + _c(m) + " -- (1,0);")
    if corrige:
        s.append(r"\coordinate (A) at (-1,0); \coordinate (I) at (1,0); \coordinate (M) at " + _c(m) + ";")
        s.append(r"\draw[otGreenDark,line width=0.9pt] ($(M)!0.12!(A)$) -- ($(M)!0.12!(A)+(M)!0.12!(I)-(M)$) -- ($(M)!0.12!(I)$);")
    s.append(r"\fill[otNavy] (-1,0) circle (2.2pt); \fill[otNavy] (1,0) circle (2.2pt);")
    s.append(r"\fill[" + ("otGreenDark" if corrige else "otNavy") + "] " + _c(m) + " circle (2.3pt);")
    s.append(r"\node[lab,text=otNavy,anchor=south east] at (-1.02,0.02) {$A$};")
    s.append(r"\node[lab,text=otNavy,anchor=south west] at (1.02,0.02) {$I$};")
    s.append(r"\node[lab,text=" + ("otGreenDark" if corrige else "otNavy") + ",anchor=south east] at " + _c(m * 1.04) + r" {$M(z)$};")
    s.append(r"\node[lab,text=otMuted,anchor=north east] at (0,0) {$O$};")
    if corrige:
        s.append(r"\node[noteV,anchor=north] at (0,-1.3) {$\frac{z + 1}{z - 1}$ imaginaire pur :\\angle droit en $M$};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["e5_thales_enonce"] = _e5_thales(False)
FIGURES["e5_thales"] = _e5_thales(True)

T5C = 2.15


def _e5_corde():
    m = cmath.exp(1j * T5C)
    h = (1 + m) / 2
    s = [r"\begin{tikzpicture}[x=2.1cm,y=2.1cm,line cap=round,line join=round]"]
    s.append(r"\draw[axe] (-1.3,0) -- (1.4,0);")
    s.append(r"\draw[axe] (0,-1.25) -- (0,1.3);")
    s.append(r"\draw[otNavy,line width=1pt] (0,0) circle (1);")
    s.append(r"\draw[otNavy,line width=0.8pt] (1,0) -- (0,0) -- " + _c(m) + ";")
    s.append(r"\draw[pointille] (0,0) -- " + _c(h) + ";")
    s.append(r"\draw[otGreen,line width=1.6pt] (1,0) -- " + _c(m) + ";")
    s.append(r"\coordinate (O) at (0,0); \coordinate (H) at " + _c(h) + r"; \coordinate (I) at (1,0);")
    s.append(r"\angledroit[0.16]{O}{H}{I}")
    s.append(r"\draw[arcangN] (0.27,0) arc (0:" + _deg(T5C) + ":0.27);")
    s.append(r"\node[lab,text=otNavy] at " + _pt(T5C * 0.25, 0.4) + r" {$t$};")
    s.append(r"\fill[otNavy] (1,0) circle (2.2pt);")
    s.append(r"\fill[otNavy] " + _c(m) + " circle (2.2pt);")
    s.append(r"\node[lab,text=otNavy,anchor=south west] at (1.02,0.02) {$I$};")
    s.append(r"\node[lab,text=otNavy,anchor=south east] at " + _c(m * 1.04) + r" {$M$};")
    s.append(r"\node[lab,text=otMuted,anchor=north east] at (0,0) {$O$};")
    s.append(r"\node[lab,text=otGreenDark,anchor=south west] at " + _c(h + 0.05 * cmath.exp(1j * (T5C / 2))) + r" {$2\sin\frac{t}{2}$};")
    s.append(r"\node[noteF,anchor=north] at (0,-1.3) {$OI = OM = 1$ ; la hauteur issue de $O$\\coupe l’angle $t$ en deux angles $\frac{t}{2}$};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["e5_corde"] = _e5_corde()


def _e5_losange():
    a, b = cmath.exp(1j * PI / 4), 1j
    z = a + b
    s = [r"\begin{tikzpicture}[x=2.2cm,y=2.2cm,line cap=round,line join=round]"]
    s.append(r"\draw[axe] (-0.45,0) -- (1.35,0);")
    s.append(r"\draw[axe] (0,-0.25) -- (0,2.05);")
    s.append(r"\draw[otNavy!35,line width=0.6pt] (1,0) arc (0:84:1);")
    s.append(r"\fill[otNavy!7] (0,0) -- " + _c(a) + " -- " + _c(z) + " -- " + _c(b) + " -- cycle;")
    s.append(r"\draw[pointille] " + _c(a) + " -- " + _c(z) + " -- " + _c(b) + ";")
    s.append(r"\draw[vec,otNavy] (0,0) -- " + _c(a) + ";")
    s.append(r"\draw[vec,otNavy] (0,0) -- " + _c(b) + ";")
    s.append(r"\draw[vec,otGreen] (0,0) -- " + _c(z * 0.99) + ";")
    s.append(r"\draw[arcang] (0.42,0) arc (0:67.5:0.42);")
    s.append(r"\node[lab,text=otGreenDark,anchor=west] at " + _pt(0.36, 0.45) + r" {$\frac{3\pi}{8}$};")
    s.append(r"\fill[otNavy] " + _c(a) + " circle (2.1pt); \\fill[otNavy] " + _c(b) + " circle (2.1pt);")
    s.append(r"\fill[otGreenDark] " + _c(z) + " circle (2.3pt);")
    s.append(r"\node[lab,text=otNavy,anchor=west] at " + _c(a + 0.04) + r" {$\mathrm{e}^{\mathrm{i}\pi/4}$};")
    s.append(r"\node[lab,text=otNavy,anchor=east] at " + _c(b - 0.04) + r" {$\mathrm{i}$};")
    s.append(r"\node[lab,text=otGreenDark,anchor=south west] at " + _c(z + 0.03) + r" {$Z$};")
    s.append(r"\node[lab,text=otMuted,anchor=north east] at (0,0) {$O$};")
    s.append(r"\node[noteV,anchor=north] at (0.5,-0.3) {$|Z| = 2\cos\frac{\pi}{8}$, argument $\frac{3\pi}{8}$};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["e5_losange"] = _e5_losange()

# ---------------------------------------------------------------- exercice 6
FIGURES["e6_aire"] = r"""
\begin{tikzpicture}
\begin{axis}[otTrig, width=5.4cm, height=3.6cm, xmin=-0.25, xmax=1.95, ymin=-0.12, ymax=1.18,
  xtick={0.7854,1.5708}, xticklabels={}, ytick={0.375,1}, yticklabels={$\frac{3}{8}$,$1$}, ylabel={}]
  \addplot[draw=none, fill=otGreen!28, domain=0:1.5708, samples=120] {sin(x)^4} \closedcycle;
  \draw[otOrange!85!black,line width=0.9pt,dash pattern=on 4pt off 2.5pt] (axis cs:0,0.375) -- (axis cs:1.5708,0.375) -- (axis cs:1.5708,0);
  \addplot[courbe, domain=0:1.75, samples=120] {sin(x)^4};
  \node[anchor=south east,text=otNavy,inner sep=1pt] at (axis cs:1.2,0.75) {$y = \sin^4 t$};
\end{axis}
\end{tikzpicture}"""

_T5_RAC = [math.cos((2 * k + 1) * PI / 10) for k in range(5)]
FIGURES["e6_tchebychev"] = r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=5.4cm, height=3.8cm, xmin=-1.3, xmax=1.35, ymin=-1.45, ymax=1.5,
  xtick={-1,1}, ytick={-1,1}, xticklabels={}, yticklabels={,$1$}, xlabel={$x$}, ylabel={}]
  % graduations placées là où la courbe ne passe pas (elle frôle (±1, 0) et atteint -1 en -0,309)
  \node[anchor=north east,text=otMuted,font=\otRegular\fontsize{9}{10}\selectfont,inner sep=1pt] at (axis cs:-1,0) [xshift=-3pt,yshift=-2pt] {$-1$};
  \node[anchor=north west,text=otMuted,font=\otRegular\fontsize{9}{10}\selectfont,inner sep=1pt] at (axis cs:1,0) [xshift=3pt,yshift=-2pt] {$1$};
  \node[anchor=north east,text=otMuted,font=\otRegular\fontsize{9}{10}\selectfont,inner sep=1pt] at (axis cs:0,-1) [xshift=-2pt,yshift=-2pt] {$-1$};
  \draw[seuil] (axis cs:-1,1) -- (axis cs:1,1);
  \draw[seuil] (axis cs:-1,-1) -- (axis cs:1,-1);
  \addplot[courbe, domain=-1.015:1.015, samples=300] {16*x^5-20*x^3+5*x};
""" + "\n".join(r"  \pnt[otGreenDark]{" + f"{x:.5f}" + "}{0}" for x in _T5_RAC) + r"""
  \node[anchor=north west,text=otNavy,inner sep=1pt] at (axis cs:0.25,-1.1) {$y = T_5(x)$};
\end{axis}
\end{tikzpicture}"""


# ---------------------------------------------------------------- exercice 7
def _e7_ligne():
    t, n = PI / 3, 4
    coeffs = [math.comb(n, k) for k in range(n + 1)]
    pts = [0j]
    for k in range(n + 1):
        pts.append(pts[-1] + coeffs[k] * cmath.exp(1j * k * t))
    fin = pts[-1]
    l = [r"\begin{scope}[x=0.62cm,y=0.62cm]"]
    l.append(r"\draw[axe] (-5.3,0) -- (3.9,0);")
    l.append(r"\draw[axe] (0,-0.6) -- (0,9.6);")
    for k in range(n + 1):
        l.append(r"\draw[vec,otNavy] " + _c(pts[k]) + " -- " + _c(pts[k + 1]) + ";")
    l.append(r"\draw[vec,otGreen] (0,0) -- " + _c(fin) + ";")
    l.append(r"\draw[arcang] (1.4,0) arc (0:120:1.4);")
    l.append(r"\node[lab,text=otGreenDark,anchor=south west] at " + _pt(PI / 3, 1.45) + r" {$\frac{2\pi}{3}$};")
    labs = [("$1$", "north"), (r"$4\,\mathrm{e}^{\mathrm{i}t}$", "west"), (r"$6\,\mathrm{e}^{2\mathrm{i}t}$", "south west"),
            (r"$4\,\mathrm{e}^{3\mathrm{i}t}$", "south"), (r"$\mathrm{e}^{4\mathrm{i}t}$", "east")]
    offs = [-0.15j, 0.15, 0.12 + 0.12j, 0.15j, -0.25]
    for k, ((lab, anc), off) in enumerate(zip(labs, offs)):
        mid = (pts[k] + pts[k + 1]) / 2
        l.append(r"\node[lab,text=otNavy,anchor=" + anc + "] at " + _c(mid + off) + " {" + lab + "};")
    for k in range(1, n + 1):
        l.append(r"\fill[otNavy] " + _c(pts[k]) + " circle (1.8pt);")
    l.append(r"\fill[otGreenDark] " + _c(fin) + " circle (2.3pt);")
    l.append(r"\node[lab,text=otMuted,anchor=north east] at (0,0) {$O$};")
    l.append(r"\node[lab,text=otGreenDark,anchor=north east] at " + _c(fin * 0.55 - 0.15) + r" {$9$};")
    l.append(r"\end{scope}")
    l.append(r"\node[noteF,anchor=north] at (-0.4,-0.6) {$n = 4$, $t = \frac{\pi}{3}$ : les vecteurs $\binom{4}{k}\mathrm{e}^{\mathrm{i}kt}$ bout à bout};")
    l.append(r"\node[noteV,anchor=north] at (-0.4,-1.15) {somme : $\left(1 + \mathrm{e}^{\mathrm{i}t}\right)^4 = (\sqrt{3})^4\,\mathrm{e}^{2\mathrm{i}\pi/3} = 9\,\mathrm{e}^{2\mathrm{i}\pi/3}$};")
    return tikz("\n".join(l))


FIGURES["e7_ligne"] = _e7_ligne()

# ---------------------------------------------------------------- exercice 8
Z8 = 0.8 + 0.9j


def _e8_config():
    A, M, N2 = 1 + 0j, Z8, Z8 ** 2
    l = [repere(-0.75, 1.65, -0.45, 1.85, 1.75, grille=(-0.5, -0.3, 1.4, 1.6), O="sud-ouest",
                tx=((1, "1", "north west"),), ty=((1, "1"),)).rstrip("\n")]
    l.append(r"\fill[otNavy!8] " + _c(A) + " -- " + _c(M) + " -- " + _c(N2) + " -- cycle;")
    l.append(r"\draw[otNavy,line width=0.9pt] " + _c(A) + " -- " + _c(M) + " -- " + _c(N2) + " -- cycle;")
    l.append(_P(A, N, "$A$", "south west", dx=0.03))
    l.append(_P(M, N, "$M(z)$", "west", dx=0.06))
    l.append(_P(N2, N, "$N(z^2)$", "south east", dx=-0.04, dy=0.03))
    l.append(r"\node[noteF,anchor=north] at (0.45,-0.42) {exemple : $z = 0{,}8 + 0{,}9\mathrm{i}$};")
    l.append(FIN)
    return "\n".join(l)


FIGURES["e8_config"] = _e8_config()


def _e8_lieux():
    l = [repere(-2.0, 1.5, -1.65, 1.75, 1.3, grille=(-1.8, -1.5, 1.3, 1.5), O=None,
                ty=((1, "1", "south east"),)).rstrip("\n")]
    l.append(r"\draw[otOrange!85!black,line width=1.6pt] (-1,-1.5) -- (-1,1.55);")
    l.append(r"\draw[otNavy,line width=1.8pt] (0,-1.5) -- (0,1.55);")
    l.append(r"\draw[otGreenDark,line width=1.6pt] (-0.5,0) circle (0.5);")
    l.append(_Pv(-1 + 0j, "otInk"))
    l.append(_Pv(0j, "otInk"))
    l.append(_P(1 + 0j, "otInk", "$A$", "south west", r="2pt"))
    l.append(r"\node[noteO,anchor=east] at (-1.06,1.3) {rectangle\\en $A$};")
    l.append(r"\node[noteN,anchor=west] at (0.06,1.3) {rectangle\\en $M$};")
    l.append(r"\node[noteV,anchor=west] at (0.3,-0.55) {rectangle\\en $N$};")
    l.append(r"\node[noteF,anchor=north] at (-0.25,-1.7) {les points $-1$ et $0$\\(cercles vides) sont exclus};")
    l.append(FIN)
    return "\n".join(l)


FIGURES["e8_lieux"] = _e8_lieux()


def _e8_equilateral():
    l = [repere(-1.35, 1.55, -1.25, 1.35, 1.6, O="sud-ouest").rstrip("\n")]
    l.append(r"\draw[otNavy!40,line width=0.7pt] (0,0) circle (1);")
    pts = [1 + 0j, J, J ** 2]
    l.append(r"\fill[otGreen!15] " + " -- ".join(_c(z) for z in pts) + " -- cycle;")
    l.append(r"\draw[otGreenDark,line width=1pt] " + " -- ".join(_c(z) for z in pts) + " -- cycle;")
    l.append(_P(1 + 0j, V, "$A(1)$", "south west", dx=0.02, dy=0.02))
    l.append(_P(J, V, "$M(j)$", "south east"))
    l.append(_P(J ** 2, V, "$N(j^2)$", "north east"))
    l.append(r"\node[noteV,anchor=north] at (0,-1.3) {pour $z = j$ : le triangle équilatéral $\mathbb{U}_3$};")
    l.append(FIN)
    return "\n".join(l)


FIGURES["e8_equilateral"] = _e8_equilateral()


# ---------------------------------------------------------------- exercice 9
def _a9_carre():
    zs = [2 * cmath.exp(1j * (PI / 6 + k * PI / 2)) for k in range(4)]
    l = [r"\begin{scope}[x=0.95cm,y=0.95cm]"]
    l.append(r"\draw[axe] (-2.7,0) -- (2.85,0);")
    l.append(r"\draw[axe] (0,-2.6) -- (0,2.75);")
    l.append(r"\draw[otNavy!40,line width=0.7pt] (0,0) circle (2);")
    l.append(r"\fill[otGreen!13] " + " -- ".join(_c(z) for z in zs) + " -- cycle;")
    l.append(r"\draw[otGreenDark,line width=1pt] " + " -- ".join(_c(z) for z in zs) + " -- cycle;")
    l.append(r"\draw[otNavy,line width=0.7pt] (0,0) -- " + _c(zs[0]) + ";")
    l.append(r"\draw[arcangO] (0.8,0) arc (0:30:0.8);")
    l.append(r"\node[lab,text=otOrange!80!black,anchor=west] at " + _pt(PI / 12, 0.85) + r" {$\frac{\pi}{6}$};")
    labs = [r"$z_0$", r"$z_1$", r"$z_2$", r"$z_3$"]
    for z, lab in zip(zs, labs):
        t = cmath.phase(z)
        deg = (math.degrees(t) + 180) % 360
        l.append(r"\fill[otGreenDark] " + _c(z) + " circle (2.3pt);")
        l.append(r"\node[lab,text=otGreenDark,anchor=" + f"{deg:.0f}" + "] at " + _c(z * 1.06) + " {" + lab + "};")
    l.append(r"\node[lab,text=otMuted,anchor=north east] at (0,0) {$O$};")
    l.append(r"\end{scope}")
    l.append(r"\node[noteV,anchor=north] at (0,-2.55) {un carré inscrit dans le cercle de rayon $2$ ;\\$z_0 = \sqrt{3} + \mathrm{i}$, puis on multiplie par $\mathrm{i}$};")
    return tikz("\n".join(l))


FIGURES["a9_carre"] = _a9_carre()


def _a9_enneagone():
    R = 1.9
    l = [r"\begin{scope}[x=" + str(R) + "cm,y=" + str(R) + "cm]"]
    l.append(r"\draw[axe] (-1.35,0) -- (1.42,0);")
    l.append(r"\draw[axe] (0,-1.3) -- (0,1.38);")
    l.append(r"\draw[otNavy!45,line width=0.8pt] (0,0) circle (1);")
    l.append(r"\draw[otOrange!85!black,line width=0.8pt,dash pattern=on 3pt off 2pt] " + " -- ".join(_pt(2 * PI * k / 3) for k in range(3)) + " -- cycle;")
    for k in range(9):
        t = 2 * PI * k / 9
        sol = k % 3 != 0
        col = "otGreenDark" if sol else "otOrange!85!black"
        tcol = "otGreenDark" if sol else "otOrange!80!black"
        l.append(r"\fill[" + col + "] " + _pt(t) + " circle (2.3pt);")
        lab = "$1$" if k == 0 else (r"$\omega$" if k == 1 else r"$\omega^{" + str(k) + "}$")
        if k == 0:
            l.append(r"\node[lab,text=" + tcol + ",anchor=south west] at " + _pt(t, 1.03) + " {" + lab + "};")
        else:
            deg = (math.degrees(t) + 180) % 360
            l.append(r"\node[lab,text=" + tcol + ",anchor=" + f"{deg:.0f}" + "] at " + _pt(t, 1.07) + " {" + lab + "};")
    l.append(r"\node[lab,text=otMuted,anchor=north east] at (0,0) {$O$};")
    l.append(r"\end{scope}")
    l.append(r"\node[noteV,anchor=north] at (0,-2.55) {en vert : les six solutions ($\omega = \mathrm{e}^{2\mathrm{i}\pi/9}$)};")
    l.append(r"\node[noteO,anchor=north] at (0,-2.95) {en orange : $\mathbb{U}_3$, exclu};")
    return tikz("\n".join(l))


FIGURES["a9_enneagone"] = _a9_enneagone()

# ---------------------------------------------------------------- exercice 10
L2_ = math.log(2)
_A10 = [-L2_, 0.0, L2_]
_B10 = [-PI / 2, 0.0, PI / 4, PI / 2, PI]


def _a10_grille():
    l = [r"\begin{tikzpicture}[x=1.45cm,y=0.62cm,line cap=round,line join=round]"]
    l.append(r"\fill[otNavy!6] (-1.55,-3.1416) rectangle (1.55,3.1416);")
    l.append(r"\draw[otNavy!35,line width=0.5pt,dash pattern=on 2pt off 2pt] (-1.55,-3.1416) -- (1.55,-3.1416);")
    l.append(r"\draw[otNavy!35,line width=0.5pt] (-1.55,3.1416) -- (1.55,3.1416);")
    l.append(r"\draw[axe] (-1.7,0) -- (1.85,0);")
    l.append(r"\draw[axe] (0,-3.9) -- (0,4.0);")
    for b in _B10:
        l.append(r"\draw[otGreenDark,line width=1pt] (-1.55," + _n(b) + ") -- (1.55," + _n(b) + ");")
    for a in _A10:
        l.append(r"\draw[otNavy,line width=1pt] (" + _n(a) + ",-3.6) -- (" + _n(a) + ",3.6);")
    labb = {-PI / 2: r"-\frac{\pi}{2}", 0.0: "0", PI / 4: r"\frac{\pi}{4}", PI / 2: r"\frac{\pi}{2}", PI: r"\pi"}
    for b in _B10:
        if b == 0.0:
            continue
        l.append(r"\node[grad,anchor=west] at (1.58," + _n(b) + r") {$b = " + labb[b] + "$};")
    l.append(r"\node[grad,anchor=north west] at (1.58,-0.05) {$b = 0$};")
    for a, t in zip(_A10, (r"-\ln 2", "0", r"\ln 2")):
        l.append(r"\node[grad,anchor=north] at (" + _n(a) + r",-3.65) {$" + t + "$};")
    l.append(r"\node[grad,anchor=north east] at (-1.12,-3.65) {$a =$};")
    l.append(r"\node[noteF,anchor=south] at (0,4.05) {la bande $B$ est teintée};")
    l.append(r"\end{tikzpicture}")
    return "\n".join(l)


FIGURES["a10_grille"] = _a10_grille()


def _a10_images():
    l = [r"\begin{tikzpicture}[x=1.05cm,y=1.05cm,line cap=round,line join=round]"]
    l.append(r"\draw[axe] (-2.45,0) -- (2.6,0);")
    l.append(r"\draw[axe] (0,-2.4) -- (0,2.55);")
    for b in _B10:
        l.append(r"\draw[otGreenDark,line width=1pt] " + _pt(b, 0.06) + " -- " + _pt(b, 2.3) + ";")
    for a in _A10:
        l.append(r"\draw[otNavy,line width=1pt] (0,0) circle (" + _n(math.exp(a)) + ");")
    l.append(r"\draw[otInk,fill=white,line width=0.9pt] (0,0) circle (2.4pt);")
    # rayons écrits juste à droite de chaque cercle, sans le toucher
    l.append(r"\node[lab,text=otNavy,anchor=north west] at (0.56,-0.03) {$\frac{1}{2}$};")
    l.append(r"\node[lab,text=otNavy,anchor=north west] at (1.07,-0.03) {$1$};")
    l.append(r"\node[lab,text=otNavy,anchor=north west] at (2.07,-0.03) {$2$};")
    l.append(r"\node[noteN,anchor=north] at (0,-2.45) {en bleu : images des verticales,\\cercles de rayons $\frac{1}{2}$, $1$, $2$};")
    l.append(r"\node[noteV,anchor=north] at (0,-3.25) {en vert : images des horizontales,\\demi-droites issues de $O$ ($O$ exclu)};")
    l.append(r"\end{tikzpicture}")
    return "\n".join(l)


FIGURES["a10_images"] = _a10_images()


def _a10_solutions():
    ys = [PI / 6 + 2 * k * PI / 3 for k in (-2, -1, 0, 1, 2)]
    l = [repere(-0.7, 2.1, -4.6, 5.6, 1.6, 0.52, O="sud-ouest").rstrip("\n")]
    l.append(r"\draw[otGreen!70,line width=0.8pt,dash pattern=on 4pt off 2.5pt] (" + _n(L2_) + ",-4.4) -- (" + _n(L2_) + ",5.3);")
    l.append(r"\draw[otMuted,line width=0.5pt] (" + _n(L2_) + ",0) ++(0,-2pt) -- ++(0,4pt);")
    l.append(r"\node[grad,anchor=north east] at (" + _n(L2_) + r",0) [yshift=-2pt,xshift=-2pt] {$\ln 2$};")
    for y in ys:
        l.append(r"\fill[otGreenDark] (" + _n(L2_) + "," + _n(y) + ") circle (2.3pt);")
    l.append(r"\draw[cote] (" + _n(L2_ + 0.35) + "," + _n(ys[2]) + ") -- (" + _n(L2_ + 0.35) + "," + _n(ys[3]) + r") node[midway,coteTexte] {$\frac{2\pi}{3}$};")
    l.append(r"\node[lab,text=otGreenDark,anchor=west] at (" + _n(L2_ + 0.07) + "," + _n(ys[2]) + r") {$z_0$};")
    l.append(r"\node[noteV,anchor=west] at (1.25,-2.6) {solutions de\\$\mathrm{e}^{3z} = 8\mathrm{i}$ :\\écart $\frac{2\pi}{3}$};")
    l.append(FIN)
    return "\n".join(l)


FIGURES["a10_solutions"] = _a10_solutions()


# ---------------------------------------------------------------- exercice 11
def _napoleon_pts():
    a, b, c = 0 + 0j, 4 + 0j, 1.2 + 2.7j
    ap = -J ** 2 * b - J * c
    bp = -J ** 2 * c - J * a
    cp = -J ** 2 * a - J * b
    p, q, r = (b + c + ap) / 3, (c + a + bp) / 3, (a + b + cp) / 3
    return a, b, c, ap, bp, cp, p, q, r


def _t11_napoleon(corrige):
    a, b, c, ap, bp, cp, p, q, r = _napoleon_pts()
    l = [r"\begin{scope}[x=0.66cm,y=0.66cm]"]
    for tri in ((b, ap, c), (c, bp, a), (a, cp, b)):
        l.append(r"\fill[otNavy!8] " + " -- ".join(_c(z) for z in tri) + " -- cycle;")
        l.append(r"\draw[otNavy!55,line width=0.6pt] " + " -- ".join(_c(z) for z in tri) + " -- cycle;")
    l.append(r"\draw[otInk,line width=1.1pt] " + _c(a) + " -- " + _c(b) + " -- " + _c(c) + " -- cycle;")
    if corrige:
        g = (a + b + c) / 3
        l.append(r"\fill[otGreen!25] " + _c(p) + " -- " + _c(q) + " -- " + _c(r) + " -- cycle;")
        l.append(r"\draw[otGreenDark,line width=1.2pt] " + _c(p) + " -- " + _c(q) + " -- " + _c(r) + " -- cycle;")
        l.append(r"\fill[otOrange!85!black] " + _c(g) + " circle (2pt);")
        l.append(r"\node[lab,text=otOrange!80!black,anchor=south west] at " + _c(g + 0.02) + " {$G$};")
    for z, lab, anc in ((a, "$A$", "north east"), (b, "$B$", "north west"), (c, "$C$", "south")):
        l.append(r"\fill[otInk] " + _c(z) + " circle (2pt);")
        l.append(r"\node[lab,text=otInk,anchor=" + anc + "] at " + _c(z) + " {" + lab + "};")
    for z, lab, anc in ((ap, "$A'$", "west"), (bp, "$B'$", "east"), (cp, "$C'$", "north")):
        l.append(r"\fill[otNavy] " + _c(z) + " circle (2pt);")
        l.append(r"\node[lab,text=otNavy,anchor=" + anc + "] at " + _c(z) + " {" + lab + "};")
    col = "otGreenDark" if corrige else "otNavy"
    for z, lab, anc in ((p, "$P$", "west"), (q, "$Q$", "east"), (r, "$R$", "north")):
        l.append(r"\fill[" + col + "] " + _c(z) + " circle (2.2pt);")
        l.append(r"\node[lab,text=" + col + ",anchor=" + anc + "] at " + _c(z + {"west": 0.08, "east": -0.08, "north": -0.08j}[anc]) + " {" + lab + "};")
    l.append(r"\end{scope}")
    if corrige:
        l.append(r"\node[noteV,anchor=north] at (1.35,-2.75) {$PQR$ est équilatéral, et a le même\\centre de gravité $G$ que $ABC$};")
    else:
        l.append(r"\node[noteF,anchor=north] at (1.35,-2.75) {$P$, $Q$, $R$ : centres des triangles\\équilatéraux construits à l’extérieur};")
    return tikz("\n".join(l))


FIGURES["t11_enonce"] = _t11_napoleon(False)
FIGURES["t11_napoleon"] = _t11_napoleon(True)


def _t11_composee():
    o, w1, w2 = 0j, 1 + 1j, 1 + 0j
    o1 = 3 * o - 2 - 2j
    o2 = -1j * o1 + 1 + 1j
    w = (4 + 3j) / 5
    l = [repere(-2.6, 2.1, -2.6, 3.65, 1.0, grille=(-2.3, -2.3, 1.8, 3.3), O=None,
                ty=((1, "1", "south east"),)).rstrip("\n")]
    l.append(r"\draw[pointille] " + _c(w1) + " -- " + _c(o1) + ";")
    l.append(r"\draw[otMuted!70,line width=0.6pt] " + _c(w2) + " -- " + _c(o1) + ";")
    l.append(r"\draw[otMuted!70,line width=0.6pt] " + _c(w2) + " -- " + _c(o2) + ";")
    th1, th2 = cmath.phase(o1 - w2), cmath.phase(o2 - w2)
    # rayon 1,3 : l'arc passe à droite de l'axe imaginaire près de la graduation 1
    l.append(r"\draw[arcangN] " + _c(w2 + 1.3 * cmath.exp(1j * th1)) + " arc (" + _deg(th1) + ":" + _deg(th1 - PI / 2) + ":1.3);")
    l.append(r"\node[lab,text=otNavy] at " + _c(w2 + 1.7 * cmath.exp(1j * (th1 - PI / 4))) + r" {$-\frac{\pi}{2}$};")
    l.append(_P(o, "otInk", "$O$", "north west", r="2pt"))
    l.append(_P(w1, N, r"$\Omega_1$", "west", dx=0.08))
    l.append(_P(w2, N, r"$\Omega_2$", "north west", dx=0.04, dy=-0.04))
    l.append(_P(o1, N, r"$f_1(O)$", "north west"))
    l.append(_P(o2, V, r"$g(O)$", "south west"))
    l.append(_P(w, V, r"$\omega$", "west", dx=0.08))
    l.append(r"\node[noteF,anchor=north] at (-0.25,-2.65) {$f_1$ : homothétie de centre $\Omega_1$, rapport $3$ ;\\$f_2$ : rotation de centre $\Omega_2$, angle $-\frac{\pi}{2}$};")
    l.append(FIN)
    return "\n".join(l)


FIGURES["t11_composee"] = _t11_composee()


# ---------------------------------------------------------------- exercice 12
def _t12(corrige):
    R = 1.85
    l = [r"\begin{scope}[x=" + str(R) + "cm,y=" + str(R) + "cm]"]
    l.append(r"\draw[axe] (-1.4,0) -- (1.42,0);")
    l.append(r"\draw[axe] (0,-1.55) -- (0,1.6);")
    pale = "!45" if corrige else ""
    l.append(r"\draw[otNavy" + ("!35" if corrige else "!45") + ",line width=0.8pt] (0,0) circle (1);")
    l.append(r"\draw[otMuted" + ("!50" if corrige else "") + ",line width=0.6pt] " + " -- ".join(_pt(2 * PI * k / 7) for k in range(7)) + " -- cycle;")
    for k in range(7):
        t = 2 * PI * k / 7
        if k == 0:
            col, tcol = "otMuted", "otMuted"
        elif k in (1, 2, 4):
            col, tcol = "otNavy" + pale, "otNavy" + pale
        else:
            col, tcol = "otOrange!85!black" + ("" if not corrige else ""), "otOrange!80!black"
        l.append(r"\fill[" + col + "] " + _pt(t) + " circle (2.3pt);")
        lab = "$1$" if k == 0 else (r"$\omega$" if k == 1 else r"$\omega^{" + str(k) + "}$")
        if k == 0:
            l.append(r"\node[lab,text=" + tcol + ",anchor=south west] at " + _pt(t, 1.03) + " {" + lab + "};")
        else:
            deg = (math.degrees(t) + 180) % 360
            l.append(r"\node[lab,text=" + tcol + ",anchor=" + f"{deg:.0f}" + "] at " + _pt(t, 1.07) + " {" + lab + "};")
    if corrige:
        s = complex(-0.5, math.sqrt(7) / 2)
        l.append(r"\draw[otGreenDark!70,line width=0.6pt,dash pattern=on 3pt off 2pt] (0,0) circle (" + _n(math.sqrt(2)) + ");")
        l.append(r"\draw[pointille] " + _c(s) + " -- " + _c(s.conjugate()) + ";")
        l.append(r"\fill[otGreenDark] " + _c(s) + " circle (2.5pt);")
        l.append(r"\fill[otGreenDark] " + _c(s.conjugate()) + " circle (2.5pt);")
        l.append(r"\node[lab,text=otGreenDark,anchor=east] at " + _c(s - 0.05) + " {$S$};")
        l.append(r"\node[lab,text=otGreenDark,anchor=east] at " + _c(s.conjugate() - 0.05) + " {$T$};")
        l.append(r"\fill[otGreenDark] (-0.5,0) circle (1.8pt);")
        l.append(r"\node[lab,text=otGreenDark,anchor=north east] at (-0.52,-0.02) {$-\frac{1}{2}$};")
    l.append(r"\node[lab,text=otMuted,anchor=north east] at (0,0) {$O$};")
    l.append(r"\end{scope}")
    if corrige:
        l.append(r"\node[noteV,anchor=north] at (0,-3.0) {$S = \frac{-1 + \mathrm{i}\sqrt{7}}{2}$ et $T = \overline{S}$, de module $\sqrt{2}$};")
    else:
        l.append(r"\node[noteN,anchor=north] at (0,-3.0) {en bleu : les termes de $S$}; ")
        l.append(r"\node[noteO,anchor=north] at (0,-3.4) {en orange : les termes de $T$};")
    return tikz("\n".join(l))


FIGURES["t12_heptagone"] = _t12(False)
FIGURES["t12_gauss"] = _t12(True)


XLAB = {
    "c_acos_bsin": [(2.3562, "c", r"\frac{3\pi}{4}"), (5.4978, "h", r"\frac{7\pi}{4}")],
    "e2_courbe": [(-0.5236, "c", r"-\frac{\pi}{6}"), (2.618, "h", r"\frac{5\pi}{6}")],
    "e6_aire": [(0.7854, "c", r"\frac{\pi}{4}"), (1.5708, "c", r"\frac{\pi}{2}")],
}


# ------------------------------------------------------------------ reprise des schémas (17/11)
FIGURES["cours_racines_carrees"] = r"""
\begin{tikzpicture}[x=.42cm,y=.42cm,line cap=round]
  \draw[-{Stealth[length=2mm]},otMuted,line width=.6pt] (-5,0) -- (10,0) node[anchor=west,text=otMuted] {$x$};
  \draw[-{Stealth[length=2mm]},otMuted,line width=.6pt] (0,-7) -- (0,3.4) node[anchor=south,text=otMuted] {$y$};
  \node[anchor=north east,text=otMuted,font=\small] at (-.1,-.1) {$O$};
  \draw[otMuted,line width=.6pt,dash pattern=on 3pt off 2pt] (0,0) circle ({sqrt(10)});
  \draw[otNavy,line width=.8pt] (0,0) -- (8,-6);
  \draw[otGreenDark,line width=1pt] (-3,1) -- (3,-1);
  \fill[otNavy] (8,-6) circle (2.6pt);
  \fill[otGreenDark] (3,-1) circle (2.6pt);
  \fill[otGreenDark] (-3,1) circle (2.6pt);
  \node[anchor=west,text=otNavy] at (8.3,-6) {$Z = 8 - 6\mathrm{i}$};
  \node[anchor=west,text=otGreenDark] at (3.4,-1.15) {$w_0 = 3 - \mathrm{i}$};
  \node[anchor=south east,text=otGreenDark] at (-3.15,1.15) {$-w_0 = -3 + \mathrm{i}$};
  \node[anchor=north,text=otInk,align=center] at (2.5,-7.6) {$|w_0| = \sqrt{|Z|} = \sqrt{10}$ (cercle en pointillés), $\arg w_0 = \frac{1}{2}\arg Z$\\l'autre racine carrée, $-w_0$, est le symétrique de $w_0$ par rapport à $O$};
\end{tikzpicture}
"""
