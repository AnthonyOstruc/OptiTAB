# -*- coding: utf-8 -*-
"""Figures de la notion « Compléments de calcul algébrique et de trigonométrie » (MPSI / MP2I).

Style des livres OptiTAB (livre MPSI, chapitre 2) : objets en bleu marine,
éléments de réponse en vert (otGreenDark), mises en garde en orange.
Compilation : python outils/figures_livre.py <dossier_notion> [nom …] [--planche]

Cercles trigonométriques : fonction cercle() (unité = rayon), étiquettes posées
radialement à l'extérieur du cercle, donc jamais sur un trait.
Largeur visée ≤ 7,3 cm (≈ 690 px) : affichage en taille réelle sur téléphone.
"""
import math

PI = math.pi

PREAMBULE_EXTRA = r"""
\colorlet{otNavySoft}{otNavy!16}
\colorlet{otGreenSoft}{otGreen!30}
\colorlet{otOrangeSoft}{otOrange!28}
\tikzset{
  noteF/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otMuted,align=center},
  noteV/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otGreenDark,align=center},
  noteO/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otOrange!80!black,align=center},
  noteN/.style={font=\otRegular\fontsize{8.5}{11}\selectfont,text=otNavy,align=center},
  case/.style={draw=otNavy,line width=0.6pt,rounded corners=1.5pt,minimum width=6.5mm,minimum height=5.2mm,inner sep=1pt},
  axe/.style={otMuted,line width=0.6pt,-{Stealth[length=2.2mm]}},
  arc/.style={otGreen,line width=2.6pt,line cap=butt},
  grad/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted},
}
"""


def _n(v):
    return f"{v:.4f}"


def _pt(t, r=1.0):
    return "(" + _n(r * math.cos(t)) + "," + _n(r * math.sin(t)) + ")"


def tikz(corps, opts="line cap=round,line join=round"):
    return "\\begin{tikzpicture}[" + opts + "]\n" + corps + "\n\\end{tikzpicture}"


def cercle(R=2.4, points=(), ticks=(), avant="", apres="", O="sud-ouest", I=True, J=True,
           xmin=-1.3, xmax=1.38, ymin=-1.3, ymax=1.38, epais=1.0):
    """Cercle trigonométrique (unité = rayon R cm).

    points : tuples (t, étiquette, couleur[, ancre|None[, écart]]) ; ancre None =
    étiquette radiale, à l'extérieur du cercle dans la direction du point.
    """
    s = [r"\begin{tikzpicture}[x=" + str(R) + "cm,y=" + str(R) + "cm,line cap=round,line join=round]"]
    s.append(r"\draw[axe] (" + _n(xmin) + ",0) -- (" + _n(xmax) + ",0);")
    s.append(r"\draw[axe] (0," + _n(ymin) + ") -- (0," + _n(ymax) + ");")
    s.append(avant)
    s.append(r"\draw[otNavy,line width=" + str(epais) + "pt] (0,0) circle (1);")
    for t in ticks:
        s.append(r"\draw[otMuted,line width=0.55pt] " + _pt(t, 0.955) + " -- " + _pt(t, 1.045) + ";")
    if O:
        anc = {"sud-ouest": "north east", "nord-ouest": "south east", "sud-est": "north west", "nord-est": "south west"}[O]
        dx = -0.02 if "ouest" in O else 0.02
        dy = -0.02 if "sud" in O else 0.02
        s.append(r"\node[anchor=" + anc + ",inner sep=1.5pt,text=otInk] at (" + _n(dx) + "," + _n(dy) + ") {$O$};")
    if I:
        s.append(r"\fill[otNavy] (1,0) circle (1.9pt);")
        s.append(r"\node[anchor=north west,inner sep=1.5pt,text=otInk] at (1.02,-0.02) {$I$};")
    if J:
        s.append(r"\fill[otNavy] (0,1) circle (1.9pt);")
        s.append(r"\node[anchor=south west,inner sep=1.5pt,text=otInk] at (0.03,1.02) {$J$};")
    s.append(apres)
    for p in points:
        t, lab, col = p[0], p[1], p[2]
        anc = p[3] if len(p) > 3 else None
        ecart = p[4] if len(p) > 4 else 0.06
        s.append(r"\fill[" + col + "] " + _pt(t) + " circle (2.2pt);")
        if lab:
            lab = lab.replace(r"\frac", r"\dfrac")
            if anc is None:
                deg = (math.degrees(t) + 180) % 360
                anc = f"{deg:.0f}"
            s.append(r"\node[anchor=" + anc + ",inner sep=1.2pt,text=" + col + "] at " + _pt(t, 1 + ecart) + " {" + lab + "};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(x for x in s if x)


def F(num, den, signe=""):
    return "$" + signe + r"\dfrac{" + num + "}{" + den + "}$"


V = "otGreenDark"
N = "otNavy"
O_ = "otOrange!80!black"

FIGURES = {}

# =============================================================== COURS
# --- télescopage : les termes se compensent deux à deux
def _telescopage():
    l = []
    lignes = [("a_1", "a_0"), ("a_2", "a_1"), ("a_3", "a_2"), None, ("a_{n+1}", "a_n")]
    ys = [0, -0.78, -1.56, -2.34, -3.12]
    for k, (ligne, y) in enumerate(zip(lignes, ys)):
        if ligne is None:
            l.append(rf"\node[text=otMuted] (p{k}) at (0,{y}) {{$\vdots$}};")
            l.append(rf"\node[text=otMuted] (m{k}) at (1.7,{y}) {{$\vdots$}};")
            continue
        plus, moins = ligne
        cp = V if k == 4 else "otMuted"
        cm = V if k == 0 else "otMuted"
        sp = "draw=otGreenDark,line width=0.8pt,rounded corners=2pt," if k == 4 else ""
        sm = "draw=otGreenDark,line width=0.8pt,rounded corners=2pt," if k == 0 else ""
        l.append(rf"\node[{sp}text={cp},inner sep=2.5pt,minimum width=11mm] (p{k}) at (0,{y}) {{${plus}$}};")
        l.append(rf"\node[{sm}text={cm},inner sep=2.5pt,minimum width=11mm] (m{k}) at (1.7,{y}) {{$-\,{moins}$}};")
        if k > 0:
            l.append(rf"\node[text=otInk] at (-1.0,{y}) {{$+$}};")
    for k in range(4):
        l.append(rf"\draw[otOrange!85!black,line width=0.7pt,dash pattern=on 3pt off 2pt,shorten <=2pt,shorten >=2pt] (p{k}.south east) -- (m{k + 1}.north west);")
    l.append(r"\draw[otMuted,line width=0.6pt] (-1.25,-3.6) -- (2.45,-3.6);")
    l.append(r"\node[text=otGreenDark,anchor=north] at (0.6,-3.72) {$a_{n+1} - a_0$};")
    l.append(r"\node[noteF,anchor=west] at (2.75,-1.2) {en pointillés :\\deux termes\\opposés qui\\s’annulent};")
    l.append(r"\node[noteV,anchor=west] at (2.75,-3.0) {il ne reste que\\les termes\\encadrés};")
    return tikz("\n".join(l))


FIGURES["c_telescopage"] = _telescopage()


# --- Gauss : deux escaliers forment un rectangle 5 × 6
def _gauss():
    s = 0.52
    l = []
    for r in range(1, 6):
        y0 = (5 - r) * s
        l.append(rf"\fill[otNavy!32] (0,{y0:.3f}) rectangle ({r * s:.3f},{y0 + s:.3f});")
        l.append(rf"\fill[otGreen!42] ({r * s:.3f},{y0:.3f}) rectangle ({6 * s:.3f},{y0 + s:.3f});")
        l.append(rf"\node[text=otNavy,anchor=east] at (-0.12,{y0 + s / 2:.3f}) {{${r}$}};")
        l.append(rf"\node[text=otGreenDark,anchor=west] at ({6 * s + 0.12:.3f},{y0 + s / 2:.3f}) {{${6 - r}$}};")
    l.append(rf"\draw[white,line width=1.2pt] (0,0) grid[step={s}] ({6 * s:.3f},{5 * s:.3f});")
    l.append(rf"\draw[otMuted,line width=0.6pt] (0,0) rectangle ({6 * s:.3f},{5 * s:.3f});")
    l.append(rf"\draw[cote] (0,{5 * s + 0.3:.3f}) -- ({6 * s:.3f},{5 * s + 0.3:.3f}) node[midway,coteTexte] {{$n + 1 = 6$}};")
    l.append(rf"\node[noteN,anchor=north] at ({3 * s:.3f},-0.15) {{en bleu : $1 + 2 + 3 + 4 + 5$}};")
    l.append(rf"\node[noteV,anchor=north] at ({3 * s:.3f},-0.55) {{en vert : $5 + 4 + 3 + 2 + 1$}};")
    l.append(rf"\node[noteF,anchor=north] at ({3 * s:.3f},-0.95) {{au total : $5 \times 6 = 30$ carreaux}};")
    return tikz("\n".join(l))


FIGURES["c_gauss"] = _gauss()


# --- somme triangulaire : lecture par colonnes / par lignes
def _grille_triangle(dx, n, s, surbrillance, titre, lettres=("i", "j"), cond=lambda i, j: i <= j):
    l = []
    li, lj = lettres
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            x0, y0 = dx + (j - 1) * s, -i * s
            if (i, j) in surbrillance:
                l.append(rf"\fill[otGreen!45] ({x0:.3f},{y0:.3f}) rectangle ({x0 + s:.3f},{y0 + s:.3f});")
            elif cond(i, j):
                l.append(rf"\fill[otNavy!16] ({x0:.3f},{y0:.3f}) rectangle ({x0 + s:.3f},{y0 + s:.3f});")
    l.append(rf"\draw[otRule,line width=0.5pt] ({dx:.3f},{-n * s:.3f}) grid[step={s}] ({dx + n * s:.3f},0);")
    l.append(rf"\draw[otMuted,line width=0.6pt] ({dx:.3f},{-n * s:.3f}) rectangle ({dx + n * s:.3f},0);")
    if surbrillance:
        xs = [dx + (j - 1) * s for (_, j) in surbrillance]
        ys = [-i * s for (i, _) in surbrillance]
        l.append(rf"\draw[otGreenDark,line width=1pt] ({min(xs):.3f},{min(ys):.3f}) rectangle ({max(xs) + s:.3f},{max(ys) + s:.3f});")
    for j in range(1, n + 1):
        l.append(rf"\node[grad,anchor=south] at ({dx + (j - 0.5) * s:.3f},0.04) {{{j}}};")
    for i in range(1, n + 1):
        l.append(rf"\node[grad,anchor=east] at ({dx - 0.04:.3f},{-(i - 0.5) * s:.3f}) {{{i}}};")
    l.append(rf"\node[text=otMuted,anchor=west] at ({dx + n * s + 0.06:.3f},{0.2:.3f}) {{${lj}$}};")
    l.append(rf"\node[text=otMuted,anchor=north] at ({dx - 0.2:.3f},{-n * s - 0.06:.3f}) {{${li}$}};")
    if titre:
        l.append(rf"\node[noteV,anchor=north] at ({dx + n * s / 2:.3f},{-n * s - 0.42:.3f}) {{{titre}}};")
    return "\n".join(l)


FIGURES["c_triangle"] = tikz(
    _grille_triangle(0, 5, 0.44, [(i, 4) for i in range(1, 5)], r"$j = 4$ fixé :\\$i$ va de $1$ à $4$")
    + "\n" + _grille_triangle(3.3, 5, 0.44, [(2, j) for j in range(2, 6)], r"$i = 2$ fixé :\\$j$ va de $2$ à $5$")
    + "\n" + r"\node[noteF,anchor=north] at (2.75,-3.6) {cases colorées : les couples $(i, j)$\\tels que $1 \le i \le j \le 5$};"
)


# --- triangle de Pascal
def _pascal(n_max=6, connus=6, vides=(), verts=(), fleches=True, legende=None):
    from math import comb
    dx, dy = 0.72, 0.74
    l = []
    for n in range(n_max + 1):
        y = -n * dy
        l.append(rf"\node[noteF,anchor=east] at ({-n_max / 2 * dx - 0.5:.3f},{y:.3f}) {{$n = {n}$}};")
        for k in range(n + 1):
            x = (k - n / 2) * dx
            nom = f"c{n}_{k}"
            if n in vides:
                l.append(rf"\node[case] ({nom}) at ({x:.3f},{y:.3f}) {{}};")
            elif n in verts:
                l.append(rf"\node[text=otGreenDark,font=\bfseries] ({nom}) at ({x:.3f},{y:.3f}) {{${comb(n, k)}$}};")
            else:
                coul = "otInk"
                if fleches and (n, k) in ((5, 2), (5, 3)):
                    coul = "otNavy"
                if fleches and (n, k) == (6, 3):
                    coul = "otGreenDark"
                l.append(rf"\node[text={coul}] ({nom}) at ({x:.3f},{y:.3f}) {{${comb(n, k)}$}};")
    if fleches:
        l.append(r"\draw[otNavy,line width=0.8pt,-{Stealth[length=2mm]},shorten <=1pt,shorten >=2pt] (c5_2.south) -- (c6_3.north west);")
        l.append(r"\draw[otNavy,line width=0.8pt,-{Stealth[length=2mm]},shorten <=1pt,shorten >=2pt] (c5_3.south) -- (c6_3.north east);")
        l.append(r"\draw[otGreenDark,line width=0.9pt,rounded corners=2pt] ($(c6_3.south west)+(-0.04,-0.02)$) rectangle ($(c6_3.north east)+(0.04,0.02)$);")
    if legende:
        l.append(rf"\node[noteF,anchor=north] at (0,{-n_max * dy - 0.35:.3f}) {{{legende}}};")
    return tikz("\n".join(l))


FIGURES["c_pascal"] = _pascal(legende=r"relation de Pascal : $10 + 10 = 20$,\\soit $\binom{5}{2} + \binom{5}{3} = \binom{6}{3}$")


# --- droites du plan : trois cas
def _droites_cas():
    l = []
    cas = [
        (0.0, [(0.25, 0.55), (1.45, -0.5)], "sécantes :", "un point"),
        (2.2, [(0.2, 0.5), (0.95, 0.5)], "parallèles :", "aucun point"),
        (4.4, [(0.3, 0.6)], "confondues :", "une droite"),
    ]
    for dx, droites, t1, t2 in cas:
        l.append(rf"\begin{{scope}}[shift={{({dx},0)}}]")
        l.append(r"\draw[axe] (-0.15,0) -- (1.85,0);")
        l.append(r"\draw[axe] (0,-0.15) -- (0,1.9);")
        for k, (b, a) in enumerate(droites):
            x0, x1 = 0.0, 1.7
            y0, y1 = b + a * x0, b + a * x1
            if y1 > 1.75:
                x1 = (1.75 - b) / a
                y1 = 1.75
            if y1 < 0.05:
                x1 = (0.05 - b) / a
                y1 = 0.05
            coul = "otNavy" if k == 0 else "otOrange!85!black"
            l.append(rf"\draw[{coul},line width=1.1pt] ({x0:.3f},{y0:.3f}) -- ({x1:.3f},{y1:.3f});")
        if len(droites) == 1:
            b, a = droites[0]
            x1 = min(1.7, (1.75 - b) / a)
            l.append(rf"\draw[otOrange!85!black,line width=1.1pt,dash pattern=on 4pt off 3pt] (0,{b:.3f}) -- ({x1:.3f},{b + a * x1:.3f});")
        if dx == 0.0:
            (b1, a1), (b2, a2) = droites
            xi = (b2 - b1) / (a1 - a2)
            l.append(rf"\fill[otGreenDark] ({xi:.3f},{b1 + a1 * xi:.3f}) circle (2.4pt);")
        l.append(rf"\node[noteF,anchor=north] at (0.9,-0.3) {{{t1}\\{t2}}};")
        l.append(r"\end{scope}")
    return tikz("\n".join(l))


FIGURES["c_droites"] = _droites_cas()


# --- plans de l'espace : un point commun / une droite commune
def _proj(x, y, z):
    return (y - 0.5 * x, z - 0.32 * x)


def _poly(pts, opts):
    c = " -- ".join(f"({p[0]:.3f},{p[1]:.3f})" for p in (_proj(*q) for q in pts))
    return rf"\filldraw[{opts}] {c} -- cycle;"


def _plans_cas():
    l = []
    # (a) trois plans sécants en un point
    l.append(r"\begin{scope}[shift={(0,0)}]")
    a = 1.0
    l.append(_poly([(-a, -a, 0), (a, -a, 0), (a, a, 0), (-a, a, 0)], "fill=otNavy!22,fill opacity=0.75,draw=otNavy,line width=0.6pt"))
    l.append(_poly([(-a, 0, -a), (a, 0, -a), (a, 0, a), (-a, 0, a)], "fill=otGreen!35,fill opacity=0.6,draw=otGreenDark,line width=0.6pt"))
    l.append(_poly([(0, -a, -a), (0, a, -a), (0, a, a), (0, -a, a)], "fill=otOrange!35,fill opacity=0.55,draw=otOrange!85!black,line width=0.6pt"))
    l.append(r"\fill[otGreenDark] (0,0) circle (2.4pt);")
    l.append(r"\node[noteF,anchor=north] at (0,-1.55) {trois plans sécants\\en un seul point};")
    l.append(r"\end{scope}")
    # (b) trois plans contenant une même droite
    l.append(r"\begin{scope}[shift={(3.3,0)}]")
    for th, st in ((0, "fill=otNavy!22,fill opacity=0.7,draw=otNavy"),
                   (62, "fill=otGreen!35,fill opacity=0.55,draw=otGreenDark"),
                   (124, "fill=otOrange!35,fill opacity=0.5,draw=otOrange!85!black")):
        c, s = math.cos(math.radians(th)), math.sin(math.radians(th))
        w = 1.05
        l.append(_poly([(-w * c, -w * s, -1), (w * c, w * s, -1), (w * c, w * s, 1), (-w * c, -w * s, 1)], st + ",line width=0.6pt"))
    p0, p1 = _proj(0, 0, -1.3), _proj(0, 0, 1.3)
    l.append(rf"\draw[otGreenDark,line width=1.8pt] ({p0[0]:.3f},{p0[1]:.3f}) -- ({p1[0]:.3f},{p1[1]:.3f});")
    l.append(r"\node[noteF,anchor=north] at (0,-1.55) {trois plans contenant\\une même droite};")
    l.append(r"\end{scope}")
    return tikz("\n".join(l))


FIGURES["c_plans"] = _plans_cas()


# --- |x - a| <= b sur la droite réelle
FIGURES["c_valeur_absolue"] = tikz(r"""
\draw[axe] (0.2,0) -- (5.95,0);
\draw[otGreen,line width=3pt,line cap=butt] (1,0) -- (5,0);
\fill[otGreenDark] (1,0) circle (2.6pt);
\fill[otGreenDark] (5,0) circle (2.6pt);
\fill[otNavy] (3,0) circle (2.4pt);
\node[anchor=north,text=otGreenDark] at (1,-0.14) {$a - b$};
\node[anchor=north,text=otNavy] at (3,-0.14) {$a$};
\node[anchor=north,text=otGreenDark] at (5,-0.14) {$a + b$};
\draw[cote] (1,0.5) -- (3,0.5) node[midway,coteTexte] {$b$};
\draw[cote] (3,0.5) -- (5,0.5) node[midway,coteTexte] {$b$};
\draw[otMuted!70,line width=0.4pt] (1,0.12) -- (1,0.62);
\draw[otMuted!70,line width=0.4pt] (3,0.12) -- (3,0.62);
\draw[otMuted!70,line width=0.4pt] (5,0.12) -- (5,0.62);
\node[noteV,anchor=north] at (3,-0.75) {en vert : les réels $x$ tels que $|x - a| \le b$,\\à distance au plus $b$ de $a$};
""")

# --- partie entière
_steps = []
for _k in range(-3, 4):
    _x0, _x1 = _k, _k + 1
    _steps.append(rf"\draw[courbe] (axis cs:{max(_x0, -2.6)},{_k}) -- (axis cs:{min(_x1, 3.75)},{_k});")
    if _x0 >= -2.6:
        _steps.append(rf"\pnt{{{_x0}}}{{{_k}}}")
    if _x1 <= 3.75:
        _steps.append(rf"\pntv{{{_x1}}}{{{_k}}}")
FIGURES["c_partie_entiere"] = r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=5.3cm, height=5.5cm, xmin=-2.6, xmax=3.75, ymin=-3.3, ymax=3.6,
  xtick={-2,-1,2,3}, ytick={-3,-2,-1,1,2,3}, yticklabels={$-3$,$-2$,,$1$,$2$,$3$}, grid=major]
  \addplot[otMuted, line width=0.8pt, dash pattern=on 4pt off 2.5pt, domain=-2.6:3.6] {x};
  \addplot[otOrange, line width=0.8pt, dash pattern=on 4pt off 2.5pt, domain=-2.3:3.75] {x-1};
""" + "\n".join(_steps) + r"""
  \node[anchor=south east,text=otMuted] at (axis cs:3.45,3.42) {$y = x$};
  \node[anchor=north west,text=otOrange!80!black] at (axis cs:3.0,1.75) {$y = x - 1$};
  \node[anchor=west,text=otNavy,fill=white,inner sep=1pt] at (axis cs:1.2,-1.9) {$y = \lfloor x \rfloor$};
\end{axis}
\end{tikzpicture}"""

# --- cercle : définition de cos t et sin t
T_CS = 0.9
FIGURES["c_cercle"] = cercle(
    R=2.3,
    avant=(r"\draw[otNavy,line width=0.9pt] (0,0) -- " + _pt(T_CS) + ";" "\n"
           r"\draw[guide] " + _pt(T_CS) + " -- (" + _n(math.cos(T_CS)) + ",0);" "\n"
           r"\draw[guide] " + _pt(T_CS) + " -- (0," + _n(math.sin(T_CS)) + ");" "\n"
           r"\draw[arc] (1,0) arc (0:" + f"{math.degrees(T_CS):.2f}" + ":1);" "\n"
           r"\draw[otGreenDark,line width=0.7pt,-{Stealth[length=1.6mm]}] (0.24,0) arc (0:" + f"{math.degrees(T_CS):.1f}" + ":0.24);" "\n"
           r"\node[text=otGreenDark,inner sep=1pt] at " + _pt(T_CS / 2, 0.36) + " {$t$};" "\n"
           r"\fill[otNavy] (" + _n(math.cos(T_CS)) + ",0) circle (1.6pt);" "\n"
           r"\fill[otNavy] (0," + _n(math.sin(T_CS)) + ") circle (1.6pt);" "\n"
           r"\node[anchor=north,inner sep=2pt,text=otNavy] at (" + _n(math.cos(T_CS)) + r",-0.03) {$\cos t$};" "\n"
           r"\node[anchor=east,inner sep=2pt,text=otNavy] at (-0.03," + _n(math.sin(T_CS)) + r") {$\sin t$};"),
    points=[(T_CS, r"$M(t)$", N)],
    xmax=1.42,
    apres=r"\node[noteV,anchor=north] at (0,-1.33) {en vert : l’arc de $I$ à $M(t)$,\\de longueur $t$};",
)

# --- angles associés (symétries)
X_AS = 0.5
FIGURES["c_associes_pi"] = cercle(
    R=2.2,
    avant=(r"\draw[guide] " + _pt(X_AS) + " -- " + _pt(-X_AS) + ";" "\n"
           r"\draw[guide] " + _pt(X_AS) + " -- " + _pt(PI - X_AS) + ";" "\n"
           r"\draw[guide] " + _pt(X_AS) + " -- " + _pt(PI + X_AS) + ";"),
    points=[(X_AS, r"$M(x)$", N), (-X_AS, r"$M(-x)$", V), (PI - X_AS, r"$M(\pi - x)$", V, None, 0.1),
            (PI + X_AS, r"$M(\pi + x)$", V, None, 0.1)],
    O="nord-ouest", I=False, J=False, xmin=-1.32, xmax=1.4,
)

X_AS2 = 0.42
FIGURES["c_associes_pi2"] = cercle(
    R=2.3,
    avant=(r"\draw[otMuted!70,line width=0.6pt,dash pattern=on 3pt off 2pt] (-0.62,-0.62) -- (0.8,0.8);" "\n"
           r"\draw[guide] " + _pt(X_AS2) + " -- " + _pt(PI / 2 - X_AS2) + ";" "\n"
           r"\draw[otNavy,line width=0.8pt] (0,0) -- " + _pt(X_AS2) + ";" "\n"
           r"\draw[otGreenDark,line width=0.8pt] (0,0) -- " + _pt(PI / 2 + X_AS2) + ";" "\n"
           r"\draw[otGreenDark,line width=0.6pt] " + _pt(X_AS2, 0.13) + " -- " + _pt(X_AS2 + PI / 4, 0.13 * math.sqrt(2)) + " -- " + _pt(PI / 2 + X_AS2, 0.13) + ";"),
    points=[(X_AS2, r"$M(x)$", N), (PI / 2 - X_AS2, r"$M\left(\frac{\pi}{2} - x\right)$", V),
            (PI / 2 + X_AS2, r"$M\left(\frac{\pi}{2} + x\right)$", V)],
    O="sud-est", I=False, J=False, xmin=-1.32, xmax=1.4, ymax=1.42,
    apres=r"\node[noteF,anchor=north] at (0,-1.33) {en pointillés : la droite d’équation $y = x$};",
)


# --- premier quadrant : valeurs usuelles
def _quadrant():
    R = 4.8
    s = [r"\begin{tikzpicture}[x=" + str(R) + "cm,y=" + str(R) + "cm,line cap=round,line join=round]"]
    s.append(r"\draw[axe] (-0.06,0) -- (1.18,0);")
    s.append(r"\draw[axe] (0,-0.06) -- (0,1.18);")
    s.append(r"\draw[otNavy,line width=1pt] (1,0) arc (0:90:1);")
    vals = [(PI / 6, r"\dfrac{\pi}{6}"), (PI / 4, r"\dfrac{\pi}{4}"), (PI / 3, r"\dfrac{\pi}{3}")]
    for t, lab in vals:
        c, sn = math.cos(t), math.sin(t)
        s.append(r"\draw[guide] (" + _n(c) + ",0) -- (" + _n(c) + "," + _n(sn) + ") -- (0," + _n(sn) + ");")
        s.append(r"\draw[otRule,line width=0.6pt] (0,0) -- " + _pt(t) + ";")
    gx = [(0.5, r"\dfrac{1}{2}"), (math.sqrt(2) / 2, r"\dfrac{\sqrt{2}}{2}"), (math.sqrt(3) / 2, r"\dfrac{\sqrt{3}}{2}"), (1, "1")]
    # sur l'axe des ordonnées, √2/2 et √3/2 sont proches : on écarte très légèrement leurs étiquettes
    decal_y = {0.5: 0.0, round(math.sqrt(2) / 2, 6): -0.016, round(math.sqrt(3) / 2, 6): 0.016, 1: 0.0}
    for v, lab in gx:
        s.append(r"\draw[otMuted,line width=0.5pt] (" + _n(v) + ",0) -- (" + _n(v) + ",-0.012);")
        s.append(r"\node[anchor=north,inner sep=1.5pt,text=otMuted] at (" + _n(v) + ",-0.014) {$" + lab + "$};")
        s.append(r"\draw[otMuted,line width=0.5pt] (0," + _n(v) + ") -- (-0.012," + _n(v) + ");")
        s.append(r"\node[anchor=east,inner sep=1.5pt,text=otMuted] at (-0.014," + _n(v + decal_y[round(v, 6)]) + ") {$" + lab + "$};")
    s.append(r"\node[anchor=north east,inner sep=1.5pt,text=otInk] at (-0.01,-0.01) {$O$};")
    for t, lab in vals:
        s.append(r"\fill[otGreenDark] " + _pt(t) + " circle (2.3pt);")
        deg = (math.degrees(t) + 180) % 360
        s.append(r"\node[anchor=" + f"{deg:.0f}" + ",inner sep=1.2pt,text=otGreenDark] at " + _pt(t, 1.035) + " {$" + lab + "$};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["c_quadrant"] = _quadrant()

# --- justification géométrique : produit scalaire
A_AD, B_AD = 2.05, 0.55
FIGURES["c_addition"] = cercle(
    R=2.4,
    avant=(r"\draw[otNavy,line width=1.1pt,-{Stealth[length=2.6mm]}] (0,0) -- " + _pt(A_AD, 0.985) + ";" "\n"
           r"\draw[otNavy,line width=1.1pt,-{Stealth[length=2.6mm]}] (0,0) -- " + _pt(B_AD, 0.985) + ";" "\n"
           r"\draw[otGreenDark,line width=0.9pt,-{Stealth[length=1.8mm]}] " + _pt(B_AD, 0.3) + " arc (" + f"{math.degrees(B_AD):.2f}:{math.degrees(A_AD):.2f}" + ":0.3);" "\n"
           r"\node[text=otGreenDark,inner sep=1pt] at " + _pt((A_AD + B_AD) / 2, 0.44) + r" {$a - b$};" "\n"
           r"\node[text=otNavy,anchor=east,inner sep=1.5pt] at (" + _n(0.6 * math.cos(A_AD) - 0.08) + "," + _n(0.6 * math.sin(A_AD)) + r") {$\vec{u}$};" "\n"
           r"\node[text=otNavy,anchor=north west,inner sep=1.5pt] at " + _pt(B_AD, 0.62) + r" {$\vec{v}$};"),
    points=[(A_AD, r"$M(a)$", N), (B_AD, r"$M(b)$", N)],
    O="sud-ouest", J=False,
)

# --- courbes de sinus et cosinus
FIGURES["c_courbes"] = r"""
\begin{tikzpicture}
\begin{axis}[otTrig, width=5.8cm, height=3.5cm, xmin=-3.75, xmax=6.95, ymin=-1.5, ymax=1.75,
  xtick={-3.1416,-1.5708,1.5708,3.1416,4.7124,6.2832}, xticklabels={}, ytick={-1,1}]
  \addplot[courbe2, domain=-3.5:6.7] {cos(x)};
  \addplot[courbe, domain=-3.5:6.7] {sin(x)};
  \node[etiq,text=otNavy,anchor=south] at (axis cs:1.5708,1.08) {$y = \sin x$};
  \node[etiq,text=otGreenDark,anchor=south] at (axis cs:6.2832,1.08) {$y = \cos x$};
\end{axis}
\end{tikzpicture}"""


# --- sin x <= x <= tan x : trois aires emboîtées
def _aires():
    R = 4.2
    t = 0.72
    c, s_, ta = math.cos(t), math.sin(t), math.tan(t)
    l = [r"\begin{scope}[x=" + str(R) + "cm,y=" + str(R) + "cm]"]
    l.append(r"\fill[otOrange!22] (0,0) -- (1,0) -- (1," + _n(ta) + ") -- cycle;")
    l.append(r"\fill[otGreen!35] (0,0) -- (1,0) arc (0:" + f"{math.degrees(t):.2f}" + ":1) -- cycle;")
    l.append(r"\fill[otNavy!25] (0,0) -- (1,0) -- (" + _n(c) + "," + _n(s_) + ") -- cycle;")
    l.append(r"\draw[axe] (-0.06,0) -- (1.25,0);")
    l.append(r"\draw[axe] (0,-0.06) -- (0,1.12);")
    l.append(r"\draw[otNavy,line width=1pt] (1,0) arc (0:90:1);")
    l.append(r"\draw[otMuted,line width=0.7pt] (1,-0.05) -- (1," + _n(ta + 0.12) + ");")
    l.append(r"\draw[otInk,line width=0.8pt] (0,0) -- (1," + _n(ta) + ");")
    l.append(r"\draw[otNavy,line width=0.8pt] (" + _n(c) + "," + _n(s_) + ") -- (1,0);")
    l.append(r"\draw[guide] (" + _n(c) + "," + _n(s_) + ") -- (" + _n(c) + ",0);")
    l.append(r"\fill[otNavy] (" + _n(c) + "," + _n(s_) + ") circle (2.2pt);")
    l.append(r"\fill[otOrange!85!black] (1," + _n(ta) + ") circle (2.2pt);")
    l.append(r"\fill[otNavy] (1,0) circle (2pt);")
    l.append(r"\node[anchor=south,inner sep=1.5pt,text=otNavy] at (" + _n(c) + "," + _n(s_ + 0.05) + ") {$M$};")
    l.append(r"\node[anchor=west,inner sep=2pt,text=otOrange!80!black] at (1.01," + _n(ta) + ") {$T$};")
    l.append(r"\node[anchor=north west,inner sep=1.5pt,text=otInk] at (1.01,-0.01) {$I$};")
    l.append(r"\node[anchor=north east,inner sep=1.5pt,text=otInk] at (-0.01,-0.01) {$O$};")
    l.append(r"\node[anchor=north,inner sep=1.5pt,text=otNavy] at (" + _n(c) + ",-0.012) {$H$};")
    l.append(r"\node[anchor=west,inner sep=2pt,text=otOrange!80!black] at (1.01," + _n(ta / 2) + r") {$\tan x$};")
    l.append(r"\node[anchor=east,inner sep=2pt,text=otNavy] at (" + _n(c - 0.01) + "," + _n(s_ / 2 + 0.06) + r") {$\sin x$};")
    l.append(r"\node[text=otGreenDark,inner sep=1pt] at " + _pt(t / 2, 0.42) + r" {$x$};")
    l.append(r"\draw[otGreenDark,line width=0.6pt] (0.3,0) arc (0:" + f"{math.degrees(t):.2f}" + ":0.3);")
    l.append(r"\end{scope}")
    l.append(r"\node[noteF,anchor=north] at (2.3,-0.5) {triangle $OIM$ (bleu) $\subset$ secteur (vert)\\$\subset$ triangle $OIT$ (orange)};")
    return tikz("\n".join(l))


FIGURES["c_aires"] = _aires()

# --- interprétation de la tangente sur le cercle
T_TA = 0.68
FIGURES["c_tan_cercle"] = cercle(
    R=2.05,
    avant=(r"\draw[otMuted,line width=0.8pt] (1,-1.25) -- (1,1.3);" "\n"
           r"\node[noteF,anchor=north west] at (1.04,-0.95) {tangente\\en $I$};" "\n"
           r"\draw[otInk,line width=0.7pt] " + _pt(T_TA + PI, 0.5) + " -- (1," + _n(math.tan(T_TA)) + ");" "\n"
           r"\draw[otGreen,line width=3pt,line cap=butt] (1,0) -- (1," + _n(math.tan(T_TA)) + ");" "\n"
           r"\fill[otGreenDark] (1," + _n(math.tan(T_TA)) + ") circle (2.3pt);" "\n"
           r"\node[anchor=west,text=otGreenDark,inner sep=2pt] at (1.04," + _n(math.tan(T_TA)) + r") {$T(1, \tan x)$};" "\n"
           r"\node[anchor=west,text=otGreenDark,inner sep=2pt] at (1.04," + _n(math.tan(T_TA) / 2) + r") {$\tan x$};" "\n"
           r"\node[anchor=south,text=otNavy,inner sep=1pt] at (" + _n(math.cos(T_TA)) + "," + _n(math.sin(T_TA) + 0.1) + r") {$M$};" "\n"
           r"\draw[otGreenDark,line width=0.7pt] (0.22,0) arc (0:" + f"{math.degrees(T_TA):.2f}" + r":0.22);" "\n"
           r"\node[text=otGreenDark,inner sep=1pt] at " + _pt(T_TA / 2, 0.34) + r" {$x$};"),
    points=[(T_TA, "", N)],
    O="nord-ouest", J=False, xmax=1.42, ymax=1.38,
    apres=r"\node[noteF,anchor=north] at (0,-1.33) {$M = M(x)$};",
)

# --- courbe de la tangente
FIGURES["c_courbe_tan"] = r"""
\begin{tikzpicture}
\begin{axis}[otTrig, width=5.8cm, height=4.6cm, xmin=-4.6, xmax=4.7, ymin=-3.4, ymax=3.5,
  xtick={-3.1416,-1.5708,0.7854,1.5708,3.1416}, xticklabels={}, ytick={-3,-2,-1,1,2,3}, grid=major]
  \draw[asymptote] (axis cs:-1.5708,-3.3) -- (axis cs:-1.5708,3.4);
  \draw[asymptote] (axis cs:1.5708,-3.3) -- (axis cs:1.5708,3.4);
  \addplot[courbe, domain=-1.277:1.277, samples=160] {tan(x)};
  \addplot[courbe, domain=-4.418:-1.865, samples=160] {tan(x)};
  \addplot[courbe, domain=1.865:4.418, samples=160] {tan(x)};
  \guides{0.7854}{1}
  \pnt[otGreenDark]{0.7854}{1}
  \pnt{0}{0}
  \node[anchor=west,text=otNavy,fill=white,inner sep=1pt] at (axis cs:-4.45,2.8) {$y = \tan x$};
\end{axis}
\end{tikzpicture}"""


# --- équations cos x = cos a et sin x = sin a
def _equations():
    A = 0.95
    R = 1.2
    l = []
    for dx, cas in ((0.0, "cos"), (3.4, "sin")):
        l.append(rf"\begin{{scope}}[shift={{({dx},0)}},x={R}cm,y={R}cm]")
        l.append(r"\draw[axe] (-1.25,0) -- (1.3,0);")
        l.append(r"\draw[axe] (0,-1.25) -- (0,1.3);")
        l.append(r"\draw[otNavy,line width=1pt] (0,0) circle (1);")
        c, s_ = math.cos(A), math.sin(A)
        if cas == "cos":
            l.append(rf"\draw[otOrange!85!black,line width=0.9pt,dash pattern=on 4pt off 2.5pt] ({c:.4f},-1.18) -- ({c:.4f},1.18);")
            labs = [((c + 0.07, s_ + 0.05), "south west", "$a$"), ((c + 0.07, -s_ - 0.05), "north west", "$-a$")]
            titre = r"$\cos x = \cos a$"
            pts = (A, -A)
        else:
            l.append(rf"\draw[otOrange!85!black,line width=0.9pt,dash pattern=on 4pt off 2.5pt] (-1.18,{s_:.4f}) -- (1.18,{s_:.4f});")
            labs = [((c + 0.04, s_ + 0.07), "south west", "$a$"), ((-c - 0.04, s_ + 0.07), "south east", r"$\pi - a$")]
            titre = r"$\sin x = \sin a$"
            pts = (A, PI - A)
        for t in pts:
            l.append(r"\fill[otGreenDark] " + _pt(t) + " circle (2.3pt);")
        for (x, y), anc, lab in labs:
            l.append(rf"\node[anchor={anc},inner sep=1.2pt,text=otGreenDark] at ({x:.4f},{y:.4f}) {{{lab}}};")
        l.append(rf"\node[anchor=north,text=otNavy] at (0,-1.32) {{{titre}}};")
        l.append(r"\end{scope}")
    return tikz("\n".join(l))


FIGURES["c_equations"] = _equations()

# --- inéquation sin x >= 1/2
C30 = math.cos(PI / 6)


def lab_haut(c, y, texte, cote="d", coul=V):
    """Étiquette au-dessus d'une horizontale, à droite (d) ou à gauche (g) du point d'abscisse c."""
    texte = texte.replace(r"\frac", r"\dfrac")
    if cote == "d":
        return rf"\node[anchor=south west,inner sep=1.2pt,text={coul}] at ({c + 0.04:.4f},{y + 0.06:.4f}) {{{texte}}};"
    return rf"\node[anchor=south east,inner sep=1.2pt,text={coul}] at ({c - 0.04:.4f},{y + 0.06:.4f}) {{{texte}}};"


FIGURES["c_inequation"] = cercle(
    R=2.2,
    avant=(r"\draw[otOrange!85!black,line width=0.9pt,dash pattern=on 4pt off 2.5pt] (-1.18,0.5) -- (1.18,0.5);" "\n"
           r"\draw[arc] " + _pt(PI / 6) + " arc (30:150:1);" "\n"
           r"\node[anchor=north east,text=otOrange!80!black,inner sep=1.5pt] at (-0.02,0.48) {$\dfrac{1}{2}$};"),
    apres=lab_haut(C30, 0.5, r"$\frac{\pi}{6}$", "d") + "\n" + lab_haut(-C30, 0.5, r"$\frac{5\pi}{6}$", "g"),
    points=[(PI / 6, "", V), (5 * PI / 6, "", V)],
    O="sud-ouest", I=False, J=False,
)

XLAB = {
    "c_courbes": [(-3.1416, "g", r"-\pi"), (-1.5708, "d", r"-\frac{\pi}{2}"), (1.5708, "g", r"\frac{\pi}{2}"),
                  (3.1416, "g", r"\pi"), (4.7124, "d", r"\frac{3\pi}{2}"), (6.2832, "d", r"2\pi")],
    "c_courbe_tan": [(-1.5708, "g", r"-\frac{\pi}{2}"), (0.7854, "c", r"\frac{\pi}{4}"), (1.5708, "d", r"\frac{\pi}{2}")],
}

# =============================================================== EXERCICES
# --- nouveau-1 : somme des impairs (équerres)
def _impairs():
    n, s = 5, 0.55
    l = []
    # équerre k = cases (i, j) avec max(i, j) = k : on remplit les carrés du plus grand au plus petit
    for k in range(n, 0, -1):
        coul = "otNavy!20" if k % 2 else "otGreen!30"
        l.append(rf"\fill[{coul}] (0,0) rectangle ({k * s:.3f},{k * s:.3f});")
    l.append(rf"\draw[white,line width=1.2pt] (0,0) grid[step={s}] ({n * s:.3f},{n * s:.3f});")
    for k in range(1, n + 1):
        l.append(rf"\draw[otMuted,line width=0.7pt] ({k * s:.3f},0) -- ({k * s:.3f},{k * s:.3f}) -- (0,{k * s:.3f});")
        coul = "otNavy" if k % 2 else "otGreenDark"
        l.append(rf"\node[text={coul},inner sep=0pt] at ({(k - 0.5) * s:.3f},{(k - 0.5) * s:.3f}) {{${2 * k - 1}$}};")
    l.append(rf"\node[noteF,anchor=north] at ({n * s / 2:.3f},-0.15) {{l’équerre numéro $k$ compte\\$2k - 1$ carreaux : $1 + 3 + 5 + 7 + 9 = 5^2$}};")
    return tikz("\n".join(l))


FIGURES["n1_impairs"] = _impairs()

# --- nouveau-2 : triangle de Pascal à compléter, coefficients de la ligne 10
FIGURES["n2_pascal"] = _pascal(vides=(5, 6), fleches=False)
FIGURES["n2_pascal_corrige"] = _pascal(verts=(5, 6), fleches=False,
                                       legende=r"en vert : les lignes $n = 5$ et $n = 6$")


def _barres10():
    from math import comb
    coords_n = " ".join(f"({k},{comb(10, k)})" for k in range(11) if k != 5)
    return r"""
\begin{tikzpicture}
\begin{axis}[otBarres, width=5.3cm, height=3.6cm, bar width=9pt, bar shift=0pt, ymin=0, ymax=290,
  xtick={0,1,2,3,4,5,6,7,8,9,10}, ytick={50,100,150,200,250}, enlarge x limits=0.07,
  xlabel={$k$}, every axis x label/.style={at={(current axis.right of origin)},anchor=west,font=\normalsize,text=otMuted}]
  \addplot[fill=otNavy!45,draw=otNavy] coordinates {""" + coords_n + r"""};
  \addplot[fill=otGreen!75,draw=otGreenDark] coordinates {(5,252)};
  \node[anchor=south,text=otGreenDark,font=\otRegular\fontsize{9}{10}\selectfont] at (axis cs:5,254) {252};
\end{axis}
\end{tikzpicture}"""


FIGURES["n2_barres"] = _barres10()


# --- nouveau-3 : droites des trois systèmes
def _n3(cas):
    if cas == "a":
        corps = r"""
  \addplot[courbe, domain=-0.8:3.6] {(8-2*x)/3};
  \addplot[otOrange!85!black, line width=1.35pt, domain=0.05:1.75] {(5*x-1)/2};
  \guides{1}{2}
  \pnt[otGreenDark]{1}{2}
  \node[anchor=south west,text=otGreenDark] at (axis cs:1.22,2.02) {$(1, 2)$};
  \node[anchor=south west,text=otNavy] at (axis cs:2.1,1.12) {$2x + 3y = 8$};
  \node[anchor=north west,text=otOrange!80!black] at (axis cs:1.62,3.6) {$5x - 2y = 1$};"""
        ax = "xmin=-0.9, xmax=3.7, ymin=-0.6, ymax=3.7, xtick={1,2,3}, ytick={1,2,3}"
    elif cas == "b":
        corps = r"""
  \addplot[courbe, domain=-0.8:3.7] {(2*x-1)/3};
  \addplot[otOrange!85!black, line width=1.35pt, domain=-0.8:3.7] {2*x/3+5/9};
  \node[anchor=north west,text=otNavy] at (axis cs:2.0,0.85) {$4x - 6y = 2$};
  \node[anchor=north west,text=otOrange!80!black] at (axis cs:0.25,3.3) {$-6x + 9y = 5$};"""
        ax = "xmin=-0.9, xmax=3.7, ymin=-1.0, ymax=3.3, xtick={1,2,3}, ytick={-1,1,2,3}"
    else:
        corps = r"""
  \addplot[courbe, line width=2.6pt, domain=-0.15:3.7] {(x-3)/2};
  \addplot[otOrange!85!black, line width=1.1pt, dash pattern=on 5pt off 3pt, domain=-0.15:3.7] {(x-3)/2};
  \node[anchor=south east,text=otNavy] at (axis cs:2.6,-0.05) {$x - 2y = 3$};
  \node[anchor=north west,text=otOrange!80!black] at (axis cs:0.4,-1.85) {$-3x + 6y = -9$};"""
        ax = "xmin=-0.9, xmax=3.7, ymin=-2.6, ymax=1.0, xtick={1,2,3}, ytick={-2,-1}"
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=4.8cm, height=3.6cm, """ + ax + r"""]""" + corps + r"""
\end{axis}
\end{tikzpicture}"""


FIGURES["n3_a"] = _n3("a")
FIGURES["n3_b"] = _n3("b")
FIGURES["n3_c"] = _n3("c")

# --- nouveau-4 : cercle gradué, points à placer
TICKS_12 = [k * PI / 12 for k in range(24)]
_lab_axes = [(0, "$0$", "otMuted", "south west", 0.03), (PI / 2, r"$\frac{\pi}{2}$", "otMuted", "south west", 0.03),
             (PI, r"$\pi$", "otMuted", "south east", 0.03), (-PI / 2, r"$-\frac{\pi}{2}$", "otMuted", "north west", 0.03)]
FIGURES["n4_cercle"] = cercle(R=2.3, ticks=TICKS_12, points=_lab_axes, O="sud-ouest", I=False, J=False,
                              apres=r"\node[noteF,anchor=north] at (0,-1.32) {une graduation tous les $\pi/12$};")
FIGURES["n4_cercle_corrige"] = cercle(
    R=2.3, ticks=TICKS_12, O="sud-est", I=False, J=False,
    points=_lab_axes + [(PI / 6, r"$M(t_1)$", V), (3 * PI / 4, r"$M(t_2)$", V),
                        (-2 * PI / 3, r"$M(t_3)$", V), (-5 * PI / 6, r"$M(t_4)$", V)],
    avant="\n".join(r"\draw[otGreen!70,line width=0.6pt] (0,0) -- " + _pt(t) + ";" for t in (PI / 6, 3 * PI / 4, -2 * PI / 3, -5 * PI / 6)),
)

T8 = PI / 8
FIGURES["n4_pi8"] = cercle(
    R=2.3,
    avant=(r"\draw[guide] " + _pt(T8) + " -- " + _pt(PI - T8) + ";" "\n"
           r"\draw[guide] " + _pt(T8) + " -- " + _pt(PI + T8) + ";" "\n"
           r"\draw[guide] " + _pt(T8) + " -- " + _pt(PI / 2 - T8) + ";" "\n"
           r"\draw[otMuted!70,line width=0.6pt,dash pattern=on 3pt off 2pt] (-0.45,-0.45) -- (1.02,1.02);"),
    points=[(T8, r"$\frac{\pi}{8}$", N), (PI - T8, r"$\frac{7\pi}{8}$", V), (PI / 2 + T8, r"$\frac{5\pi}{8}$", V),
            (PI / 2 - T8, r"$\frac{3\pi}{8}$", V), (PI + T8, r"$\frac{9\pi}{8}$", V)],
    O="nord-ouest", I=False, J=False,
)


# --- nouveau-6 : tableau des min(i, j), lecture par équerres ; triangle k <= j
def _tableau_min(corrige):
    n, s = 4, 0.62
    couleurs = {1: "otRule!55", 2: "otGreen!26", 3: "otOrange!26", 4: "otNavy!20"}
    l = []
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            v = min(i, j)
            x0, y0 = (j - 1) * s, -i * s
            if corrige:
                l.append(rf"\fill[{couleurs[v]}] ({x0:.3f},{y0:.3f}) rectangle ({x0 + s:.3f},{y0 + s:.3f});")
            l.append(rf"\node[text=otInk] at ({x0 + s / 2:.3f},{y0 + s / 2:.3f}) {{${v}$}};")
    l.append(rf"\draw[otRule,line width=0.5pt] (0,{-n * s:.3f}) grid[step={s}] ({n * s:.3f},0);")
    l.append(rf"\draw[otMuted,line width=0.6pt] (0,{-n * s:.3f}) rectangle ({n * s:.3f},0);")
    if corrige:
        for k in range(2, n + 1):
            x0, y0 = (k - 1) * s, -(k - 1) * s
            l.append(rf"\draw[otGreenDark,line width=1pt] ({x0:.3f},{-n * s:.3f}) rectangle ({n * s:.3f},{y0:.3f});")
    for j in range(1, n + 1):
        l.append(rf"\node[grad,anchor=south] at ({(j - 0.5) * s:.3f},0.04) {{{j}}};")
    for i in range(1, n + 1):
        l.append(rf"\node[grad,anchor=east] at (-0.04,{-(i - 0.5) * s:.3f}) {{{i}}};")
    l.append(rf"\node[text=otMuted,anchor=west] at ({n * s + 0.06:.3f},0.2) {{$j$}};")
    l.append(rf"\node[text=otMuted,anchor=north] at (-0.2,{-n * s - 0.06:.3f}) {{$i$}};")
    if corrige:
        l.append(rf"\node[noteV,anchor=west] at ({n * s + 0.35:.3f},{-n * s / 2:.3f}) {{cadres verts :\\les cases où\\$\min(i, j) \ge k$,\\carrés de côté\\$5 - k$}};")
    return tikz("\n".join(l))


FIGURES["n6_min"] = _tableau_min(False)
FIGURES["n6_min_corrige"] = _tableau_min(True)
FIGURES["n6_triangle"] = tikz(_grille_triangle(0, 5, 0.55, [(k, 4) for k in range(1, 5)],
                                               r"colonne $j = 4$ : $4$ termes égaux à $\frac{1}{4}$",
                                               lettres=("k", "j")))

# --- nouveau-7 : droite réelle, graphe de |x-1|+|x+2|, racine, partie entière
FIGURES["n7_droite"] = tikz(r"""
\begin{scope}[x=0.52cm]
\node[noteF,anchor=east] at (-5.6,0) {a)};
\draw[axe] (-5.3,0) -- (5.6,0);
\draw[otGreen,line width=3pt,line cap=butt] (-1,0) -- (4,0);
\fill[otGreenDark] (-1,0) circle (2.6pt);
\fill[otGreenDark] (4,0) circle (2.6pt);
\fill[otNavy] (1.5,0) circle (2.3pt);
\foreach \x in {-5,-4,-3,-2,0,1,2,3,5}{\draw[otMuted,line width=0.5pt] (\x,-0.06) -- (\x,0.06);}
\node[anchor=north,text=otGreenDark] at (-1,-0.12) {$-1$};
\node[anchor=north,text=otNavy] at (1.5,-0.12) {$\frac{3}{2}$};
\node[anchor=north,text=otGreenDark] at (4,-0.12) {$4$};
\draw[cote] (-1,0.5) -- (1.5,0.5) node[midway,coteTexte] {$\frac{5}{2}$};
\draw[cote] (1.5,0.5) -- (4,0.5) node[midway,coteTexte] {$\frac{5}{2}$};
\end{scope}
\begin{scope}[x=0.52cm,yshift=-1.9cm]
\node[noteF,anchor=east] at (-5.6,0) {b)};
\draw[axe] (-5.3,0) -- (5.6,0);
\draw[otGreen,line width=3pt,line cap=butt] (-5.3,0) -- (-4,0);
\draw[otGreen,line width=3pt,line cap=butt] (2,0) -- (5.3,0);
\draw[otGreenDark,fill=white,line width=1pt] (-4,0) circle (2.6pt);
\draw[otGreenDark,fill=white,line width=1pt] (2,0) circle (2.6pt);
\fill[otNavy] (-1,0) circle (2.3pt);
\foreach \x in {-3,-2,0,1,3,4,5}{\draw[otMuted,line width=0.5pt] (\x,-0.06) -- (\x,0.06);}
\node[anchor=north,text=otGreenDark] at (-4,-0.12) {$-4$};
\node[anchor=north,text=otNavy] at (-1,-0.12) {$-1$};
\node[anchor=north,text=otGreenDark] at (2,-0.12) {$2$};
\draw[cote] (-4,0.5) -- (-1,0.5) node[midway,coteTexte] {$3$};
\draw[cote] (-1,0.5) -- (2,0.5) node[midway,coteTexte] {$3$};
\end{scope}
""")

FIGURES["n7_graphe"] = r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=5.8cm, height=4.4cm, xmin=-4.6, xmax=3.7, ymin=-0.6, ymax=7.6,
  xtick={-4,-3,-2,-1,1,2,3}, ytick={1,2,3,4,5,6,7}, grid=major]
  \addplot[seuil, domain=-4.6:3.6] {5};
  \addplot[courbe, domain=-4.4:3.4, samples=161] {abs(x-1)+abs(x+2)};
  \sol{-3}{2}
  \borneF{-3} \borneF{2}
  \draw[guide] (axis cs:-3,0) -- (axis cs:-3,5);
  \draw[guide] (axis cs:2,0) -- (axis cs:2,5);
  \pnt[otGreenDark]{-3}{5} \pnt[otGreenDark]{2}{5}
  \node[anchor=south,text=otOrange!80!black,fill=white,inner sep=1pt] at (axis cs:-1.3,5.15) {$y = 5$};
  \node[anchor=north west,text=otNavy,fill=white,inner sep=1pt] at (axis cs:0.15,2.6) {$y = f(x)$};
\end{axis}
\end{tikzpicture}"""

FIGURES["n7_racine"] = r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=5.8cm, height=4.4cm, xmin=-4.3, xmax=4.4, ymin=-2.4, ymax=3.6,
  xtick={-4,-3,-2,-1,1,2,3,4}, xticklabels={}, ytick={-2,-1,1,2,3}, grid=major]
  \addplot[otOrange!85!black, line width=1.35pt, domain=-3.4:2.0] {x+1};
  \addplot[courbe, domain=-3:4.2, samples=300] {sqrt(x+3)};
  \sol{-3}{1}
  \borneF{-3} \borneO{1}
  \draw[guide] (axis cs:1,0) -- (axis cs:1,2);
  \pnt[otGreenDark]{1}{2}
  \node[anchor=north west,text=otNavy] at (axis cs:2.35,2.05) {$y = \sqrt{x + 3}$};
  \node[anchor=north west,text=otOrange!80!black] at (axis cs:-2.6,-1.85) {$y = x + 1$};
\end{axis}
\end{tikzpicture}"""

FIGURES["n7_entiere"] = tikz(r"""
\begin{scope}[x=5.4cm]
\draw[otMuted,line width=0.6pt] (-0.05,0) -- (1.05,0);
\draw[otGreen,line width=3pt,line cap=butt] (0,0) -- (0.5,0);
\draw[otOrange,line width=3pt,line cap=butt] (0.5,0) -- (1,0);
\fill[otInk] (0,0) circle (2.3pt);
\fill[otInk] (0.5,0) circle (2.3pt);
\draw[otInk,fill=white,line width=0.9pt] (1,0) circle (2.3pt);
\node[anchor=north,text=otInk] at (0,-0.12) {$n$};
\node[anchor=north,text=otInk] at (0.5,-0.12) {$n + \frac{1}{2}$};
\node[anchor=north,text=otInk] at (1,-0.12) {$n + 1$};
\node[noteV,anchor=south] at (0.25,0.18) {$\lfloor x + \frac{1}{2} \rfloor = n$\\$\lfloor 2x \rfloor = 2n$};
\node[noteO,anchor=south] at (0.75,0.18) {$\lfloor x + \frac{1}{2} \rfloor = n + 1$\\$\lfloor 2x \rfloor = 2n + 1$};
\end{scope}
""")


# --- nouveau-8 : solutions sur le cercle
FIGURES["n8_q1"] = cercle(
    R=2.2, O="sud-ouest", I=False, J=False,
    avant=(r"\draw[otOrange!85!black,line width=0.8pt,dash pattern=on 4pt off 2.5pt] (-1.18,0.5) -- (1.18,0.5);" "\n"
           r"\node[anchor=north east,text=otOrange!80!black,inner sep=1.5pt] at (-0.02,0.48) {$\dfrac{1}{2}$};"),
    apres=lab_haut(C30, 0.5, r"$\frac{\pi}{6}$", "d") + "\n" + lab_haut(-C30, 0.5, r"$\frac{5\pi}{6}$", "g"),
    points=[(PI / 6, "", V), (PI / 2, r"$\frac{\pi}{2}$", V, "south west", 0.04),
            (5 * PI / 6, "", V), (-PI / 2, r"$-\frac{\pi}{2}$", V, "north west", 0.04)],
)

S60 = math.sin(PI / 3)
FIGURES["n8_q4"] = cercle(
    R=2.2, O="sud-est", I=False, J=False,
    avant=(r"\draw[otOrange!85!black,line width=0.8pt,dash pattern=on 4pt off 2.5pt] (-0.5,-1.18) -- (-0.5,1.18);" "\n"
           r"\draw[arc] " + _pt(-2 * PI / 3) + " arc (-120:120:1);" "\n"
           r"\node[anchor=north east,text=otOrange!80!black,inner sep=1.5pt] at (-0.53,-0.02) {$-\dfrac{1}{2}$};" "\n"
           r"\node[anchor=south east,inner sep=1.2pt,text=otGreenDark] at (-0.55," + _n(S60 + 0.05) + r") {$\dfrac{2\pi}{3}$};" "\n"
           r"\node[anchor=north east,inner sep=1.2pt,text=otGreenDark] at (-0.55," + _n(-S60 - 0.05) + r") {$-\dfrac{2\pi}{3}$};"),
    points=[(2 * PI / 3, "", V), (-2 * PI / 3, "", V)],
)

FIGURES["n8_q5"] = cercle(
    R=2.2, O="sud-ouest", I=False, J=False,
    avant=(r"\draw[otOrange!85!black,line width=0.8pt,dash pattern=on 4pt off 2.5pt] (-1.18,0.5) -- (1.18,0.5);" "\n"
           r"\draw[arc] " + _pt(5 * PI / 6) + " arc (150:390:1);" "\n"
           r"\node[anchor=south east,text=otOrange!80!black,inner sep=1.5pt] at (-0.02,0.52) {$\dfrac{1}{2}$};"),
    apres=lab_haut(C30, 0.5, r"$\frac{\pi}{6}$", "d") + "\n" + lab_haut(-C30, 0.5, r"$\frac{5\pi}{6}$", "g"),
    points=[(PI / 6, "", V), (5 * PI / 6, "", V), (0, r"$0$", V, "south west", 0.03)],
)

# --- nouveau-9 : quotient, suite, encadrement de sin
FIGURES["n9_quotient"] = r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=5.4cm, height=3.6cm, xmin=-5.3, xmax=5.7, ymin=-0.85, ymax=0.9,
  xtick={-4,-3,-2,-1,1,2,3,4}, xticklabels={}, ytick={-0.5,0.5}, yticklabels={}, grid=major]
  \addplot[seuil, domain=-5.0:5.5] {0.5};
  \addplot[seuil, domain=-5.0:5.5] {-0.5};
  \addplot[courbe, domain=-5.0:5.5, samples=200] {x/(1+x^2)};
  \node[anchor=east,text=otOrange!80!black,inner sep=1pt] at (axis cs:-5.1,0.5) {$\frac{1}{2}$};
  \node[anchor=east,text=otOrange!80!black,inner sep=1pt] at (axis cs:-5.1,-0.5) {$-\frac{1}{2}$};
  \pnt[otGreenDark]{1}{0.5} \pnt[otGreenDark]{-1}{-0.5}
  \node[anchor=south west,text=otGreenDark,inner sep=1pt] at (axis cs:1.1,0.56) {maximum};
  \node[anchor=north east,text=otGreenDark,inner sep=1pt] at (axis cs:-1.1,-0.56) {minimum};
  \node[anchor=south west,text=otNavy,fill=white,inner sep=1pt] at (axis cs:-5.0,0.08) {$y = \frac{x}{1 + x^2}$};
\end{axis}
\end{tikzpicture}"""


def _suite_b():
    pts_p = " ".join(f"({n},{(-1) ** n + 1 / n:.4f})" for n in range(4, 15, 2))
    pts_i = " ".join(f"({n},{(-1) ** n + 1 / n:.4f})" for n in range(1, 15, 2))
    return r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=5.5cm, height=3.8cm, xmin=-0.6, xmax=15.4, ymin=-1.45, ymax=1.85,
  xtick={2,4,6,8,10,12,14}, ytick={-1,1}, extra y ticks={1.5}, extra y tick labels={$1{,}5$},
  xlabel={$n$}, grid=major]
  \addplot[asymptote, domain=0:15] {-1};
  \addplot[only marks, mark=*, mark size=1.8pt, color=otNavy] coordinates {""" + pts_p + r"""};
  \addplot[only marks, mark=*, mark size=1.8pt, color=otOrange!85!black] coordinates {""" + pts_i + r"""};
  \pnt[otGreenDark]{2}{1.5}
  \draw[otGreenDark,line width=0.9pt] (axis cs:2,1.5) circle (4pt);
  \node[anchor=west,text=otGreenDark,fill=white,inner sep=1pt] at (axis cs:2.6,1.62) {$\max B = b_2$};
  \node[anchor=north,text=otRed!85!black,fill=white,inner sep=1pt] at (axis cs:9,-1.08) {$y = -1$, jamais atteint};
\end{axis}
\end{tikzpicture}"""


FIGURES["n9_suite"] = _suite_b()

FIGURES["n9_sinus"] = r"""
\begin{tikzpicture}
\begin{axis}[otWeb, width=4.9cm, height=4.0cm, xmin=-0.25, xmax=3.5, ymin=-0.9, ymax=2.3,
  xtick={1,2,3}, ytick={-0.5,0.5,1,1.5,2}, grid=major]
  \addplot[otMuted, line width=1.1pt, domain=0:2.1] {x};
  \addplot[courbe2, domain=0:2.79] {x-x^3/6};
  \addplot[courbe, domain=0:3.3] {sin(deg(x))};
  \node[anchor=west,text=otMuted,inner sep=1pt] at (axis cs:2.15,2.1) {$y = x$};
  \node[anchor=north west,text=otNavy,inner sep=1pt] at (axis cs:3.32,-0.18) {$y = \sin x$};
  \node[anchor=west,text=otGreenDark,inner sep=1pt] at (axis cs:2.86,-0.86) {$y = x - \frac{x^3}{6}$};
\end{axis}
\end{tikzpicture}"""


# --- nouveau-10 : pentagone régulier inscrit
def _pentagone(corrige):
    pts = [2 * k * PI / 5 for k in range(5)]
    av = [r"\draw[otNavy,line width=0.9pt] " + " -- ".join(_pt(t) for t in pts) + " -- cycle;"]
    av.append(r"\draw[otMuted,line width=0.6pt] (0,0) -- " + _pt(pts[0]) + ";")
    av.append(r"\draw[otMuted,line width=0.6pt] (0,0) -- " + _pt(pts[1]) + ";")
    av.append(r"\draw[otNavy,line width=0.7pt] (0.25,0) arc (0:72:0.25);")
    av.append(r"\node[text=otNavy,inner sep=1pt] at " + _pt(0.52, 0.6) + r" {$\dfrac{2\pi}{5}$};")
    apres = ""
    if corrige:
        c1, c2 = math.cos(2 * PI / 5), math.cos(4 * PI / 5)
        av.append(r"\draw[otGreenDark,line width=0.8pt,dash pattern=on 2pt off 1.6pt] " + _pt(pts[1]) + " -- (" + _n(c1) + ",0);")
        av.append(r"\fill[otGreenDark] (" + _n(c1) + ",0) circle (2pt);")
        av.append(r"\fill[otGreenDark] (" + _n(c2) + ",0) circle (2pt);")
        av.append(r"\node[anchor=north west,text=otGreenDark,inner sep=1.5pt] at (" + _n(c1 + 0.02) + r",-0.02) {$H_1$};")
        av.append(r"\node[anchor=south west,text=otGreenDark,inner sep=1.5pt] at (" + _n(c2 + 0.03) + r",0.02) {$H_2$};")
        apres = (r"\node[noteV,anchor=north] at (0,-1.3) {en vert : $H_1$ et $H_2$, projetés de $A_1$ et $A_2$ ;\\"
                 r"leurs abscisses : $\cos\frac{2\pi}{5}$ et $\cos\frac{4\pi}{5}$};")
    points = [(pts[0], r"$A_0$", N, "south west", 0.03), (pts[1], r"$A_1$", N), (pts[2], r"$A_2$", N),
              (pts[3], r"$A_3$", N), (pts[4], r"$A_4$", N)]
    return cercle(R=2.3, avant="\n".join(av), apres=apres, points=points, O="nord-ouest", I=False, J=False, xmax=1.42)


FIGURES["n10_pentagone"] = _pentagone(False)
FIGURES["n10_pentagone_corrige"] = _pentagone(True)

# --- nouveau-11 : trois plans en prisme (vue dans la direction de (1, 1, 1))
def _prisme():
    l = []
    # triangle équilatéral de côtés prolongés : chaque côté = un plan vu par la tranche
    S = [(0.0, 1.55), (-1.55, -1.0), (1.55, -1.0)]
    cotes = [(1, 0, "P_1", O_, "west"), (2, 0, "P_2", V, "east"), (1, 2, "P_3", "otNavy", "south")]
    ext = 0.27
    for a, b, nom, coul, anc in cotes:
        (x0, y0), (x1, y1) = S[a], S[b]
        dx, dy = x1 - x0, y1 - y0
        p0 = (x0 - ext * dx, y0 - ext * dy)
        p1 = (x1 + ext * dx, y1 + ext * dy)
        l.append(rf"\draw[{coul},line width=1.2pt] ({p0[0]:.3f},{p0[1]:.3f}) -- ({p1[0]:.3f},{p1[1]:.3f});")
        # étiquette au bout du prolongement « avant » (au-delà du sommet b), écartée du trait
        if nom == "P_3":
            l.append(rf"\node[text={coul},anchor=south west,inner sep=2pt] at ({p1[0] - 0.25:.3f},{p1[1] + 0.06:.3f}) {{${nom}$}};")
        else:
            off = 0.12 if anc == "west" else -0.12
            l.append(rf"\node[text={coul},anchor={anc},inner sep=2pt] at ({p1[0] + off:.3f},{p1[1] - 0.05:.3f}) {{${nom}$}};")
    for (x, y) in S:
        l.append(rf"\fill[otInk] ({x},{y}) circle (2.6pt);")
    l.append(r"\node[text=otInk,anchor=east,inner sep=2pt] at (-0.16,1.55) {$D_{12}$};")
    l.append(r"\node[text=otInk,anchor=north west,inner sep=2pt] at (-1.5,-1.1) {$D_{13}$};")
    l.append(r"\node[text=otInk,anchor=north east,inner sep=2pt] at (1.5,-1.1) {$D_{23}$};")
    l.append(r"\node[noteF,anchor=north] at (0,-1.95) {vue dans la direction de $(1, 1, 1)$ :\\chaque plan est vu comme une droite,\\chaque intersection comme un point};")
    return tikz("\n".join(l))


FIGURES["n11_prisme"] = _prisme()

# --- nouveau-12 : droite D_u issue de A, angle moitié
U12 = 0.6
T12 = 2 * math.atan(U12)


def _droite_A(corrige):
    av = []
    xm, ym = math.cos(T12), math.sin(T12)
    x_end = 1.3
    av.append(r"\draw[otOrange!85!black,line width=1pt] (-1.25," + _n(U12 * (-0.25)) + ") -- (" + _n(x_end) + "," + _n(U12 * (x_end + 1)) + ");")
    av.append(r"\node[anchor=south east,text=otOrange!80!black,inner sep=1.5pt] at (" + _n(x_end - 0.02) + "," + _n(U12 * (x_end + 1) + 0.02) + r") {$D_u$};")
    if corrige:
        av.append(r"\draw[otNavy,line width=0.8pt] (0,0) -- " + _pt(T12) + ";")
        av.append(r"\draw[otGreenDark,line width=0.9pt] (0.26,0) arc (0:" + f"{math.degrees(T12):.2f}" + ":0.26);")
        av.append(r"\node[text=otGreenDark,inner sep=1pt] at " + _pt(T12 / 2, 0.4) + r" {$t$};")
        av.append(r"\draw[otGreenDark,line width=0.9pt] (-0.62,0) arc (0:" + f"{math.degrees(T12 / 2):.2f}" + ":0.38);")
        av.append(r"\node[text=otGreenDark,inner sep=0.5pt] at (" + _n(-1 + 0.56 * math.cos(T12 / 4)) + "," + _n(0.56 * math.sin(T12 / 4)) + r") {$\frac{t}{2}$};")
    apres = r"\node[noteV,anchor=north] at (0,-1.33) {en vert : l’angle $t$ en $O$ et l’angle $\frac{t}{2}$ en $A$ ;\\le point $M_u$ est $M(t)$, avec $u = \tan\frac{t}{2}$};" if corrige else ""
    pts = [(-PI + 1e-9, r"$A$", "otInk", "south east", 0.03), (T12, r"$M_u$", N)]
    return cercle(R=2.3, avant="\n".join(av), apres=apres, points=pts, O="sud-ouest", I=True, J=False,
                  xmin=-1.35, xmax=1.42, ymax=1.5)


FIGURES["n12_cercle"] = _droite_A(False)
FIGURES["n12_cercle_corrige"] = _droite_A(True)

FIGURES["n12_g"] = r"""
\begin{tikzpicture}
\begin{axis}[otTrig, width=5.6cm, height=4.4cm, xmin=-3.75, xmax=3.95, ymin=-3.4, ymax=3.6,
  xtick={-3.1416,-1.5708,1.5708,3.1416}, xticklabels={}, ytick={-3,-2,-1,1,2,3}, grid=major]
  \draw[asymptote] (axis cs:-3.1416,-3.3) -- (axis cs:-3.1416,3.5);
  \draw[asymptote] (axis cs:3.1416,-3.3) -- (axis cs:3.1416,3.5);
  \addplot[courbe, domain=-2.55:2.55, samples=200] {tan(x/2)};
  \guides{1.5708}{1}
  \draw[guide] (axis cs:-1.5708,0) -- (axis cs:-1.5708,-1) -- (axis cs:0,-1);
  \pnt{0}{0} \pnt[otGreenDark]{1.5708}{1} \pnt[otGreenDark]{-1.5708}{-1}
  \node[anchor=north west,text=otNavy,fill=white,inner sep=1pt] at (axis cs:0.35,2.9) {$y = \tan\frac{t}{2}$};
\end{axis}
\end{tikzpicture}"""

XLAB.update({
    "n9_quotient": [(1, "c", "1"), (2, "c", "2"), (3, "c", "3"), (4, "c", "4")],
    "n7_racine": [(-4, "c", "-4"), (-3, "c", "-3"), (-2, "c", "-2"), (-1, "d", "-1"), (1, "c", "1"), (2, "c", "2"),
                  (3, "c", "3"), (4, "c", "4")],
    "n12_g": [(-3.1416, "g", r"-\pi"), (-1.5708, "h", r"-\frac{\pi}{2}"), (1.5708, "c", r"\frac{\pi}{2}"), (3.1416, "d", r"\pi")],
})
