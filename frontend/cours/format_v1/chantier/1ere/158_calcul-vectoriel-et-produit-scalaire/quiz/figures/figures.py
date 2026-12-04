# -*- coding: utf-8 -*-
r"""Figures du quiz « Calcul vectoriel et produit scalaire » (mathématiques Première, notion 158).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Toutes les figures sont à l'échelle (unité de la figure = 1 unité de longueur × facteur en cm) : points
calculés en Python, angles droits et arcs posés à partir des vraies directions, étiquettes à l'extérieur
des traits. Énoncés en bleu marine sans réponse ; corrigés en vert ; explications sous la figure.
Valeurs relues par verif_quiz.py (POINTS).
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,fill=white,inner sep=1.4pt,align=center},
  legV/.style={leg,text=otGreenDark},
  legN/.style={leg,text=otNavy},
  legO/.style={leg,text=otOrange!80!black},
  legG/.style={leg,text=otMuted},
  lab/.style={inner sep=2.6pt,font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk},
  vecN/.style={otNavy,line width=1.3pt,-{Stealth[length=2.6mm]}},
  vecO/.style={otOrange!85!black,line width=1.3pt,-{Stealth[length=2.6mm]}},
  vecV/.style={otGreenDark,line width=1.3pt,-{Stealth[length=2.6mm]}},
  seg/.style={otNavy,line width=1pt},
  guideN/.style={otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt},
  guideV/.style={otGreenDark,line width=0.8pt,dash pattern=on 3pt off 2pt},
  coteV/.style={otGreenDark,line width=.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  coteN/.style={otNavy,line width=.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  coteG/.style={otMuted,line width=.6pt,{Stealth[length=1.6mm]}-{Stealth[length=1.6mm]}},
  arcN/.style={otNavy,line width=0.8pt},
  arcV/.style={otGreenDark,line width=1.1pt},
  grille/.style={otMuted!35,line width=0.4pt},
}
"""
FIGURES = {}
POINTS = {}


def f(v):
    s = f"{v:.4f}"
    return "0.0000" if s == "-0.0000" else s


def p(pt):
    return f"({f(pt[0])},{f(pt[1])})"


def fig(corps, u=1.0):
    return (f"\\begin{{tikzpicture}}[x={u}cm,y={u}cm,line cap=round,line join=round]\n"
            f"{corps}\\end{{tikzpicture}}")


def notes(x, y, lignes, pas=0.55):
    """Lignes d'explication sous la figure (départ en unités de la figure, décalage en cm)."""
    return "".join(f"\\node[{st},anchor=north west,align=left,yshift={-pas * i:.2f}cm] at ({f(x)},{f(y)}) {{{t}}};\n"
                   for i, (t, st) in enumerate(lignes))


def pt(P, nom, anc, col="otInk", r=1.9):
    s = f"\\fill[{col}] {p(P)} circle ({r}pt);\n"
    if nom:
        s += f"\\node[lab,anchor={anc}] at {p(P)} {{${nom}$}};\n"
    return s


def unit(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy)
    return dx / n, dy / n


def droit(S, a, b, s=0.28, col="otNavy"):
    """Marque d'angle droit en S entre les directions S→a et S→b (s en unités de la figure)."""
    u, v = unit(S, a), unit(S, b)
    p1 = (S[0] + s * u[0], S[1] + s * u[1])
    p2 = (S[0] + s * (u[0] + v[0]), S[1] + s * (u[1] + v[1]))
    p3 = (S[0] + s * v[0], S[1] + s * v[1])
    return f"\\draw[{col},line width=0.6pt] {p(p1)} -- {p(p2)} -- {p(p3)};\n"


def ang(P):
    return math.degrees(math.atan2(P[1], P[0]))


def arc(S, a, b, r, style="arcN", lab=None, lst="leg", rl=None):
    """Arc d'angle en S de la direction S→a vers S→b (sens direct, le plus petit angle)."""
    t1 = ang((a[0] - S[0], a[1] - S[1]))
    t2 = ang((b[0] - S[0], b[1] - S[1]))
    while t2 < t1:
        t2 += 360
    if t2 - t1 > 180:
        t1, t2 = t2, t1 + 360
    s = f"\\draw[{style}] ({f(S[0] + r * math.cos(math.radians(t1)))},{f(S[1] + r * math.sin(math.radians(t1)))}) " \
        f"arc[start angle={t1:.3f},end angle={t2:.3f},radius={r}];\n"
    if lab:
        tm = math.radians((t1 + t2) / 2)
        rr = rl if rl else r + 0.45
        s += f"\\node[{lst}] at ({f(S[0] + rr * math.cos(tm))},{f(S[1] + rr * math.sin(tm))}) {{{lab}}};\n"
    return s


def grille(x0, x1, y0, y1, axes=True, un=True):
    """Quadrillage au pas de 1 unité (step=1 : en unités de la figure, pas en cm)."""
    s = f"\\draw[grille,step=1] ({x0},{y0}) grid ({x1},{y1});\n"
    if axes:
        s += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.2mm]}}] ({x0},0) -- ({f(x1 + 0.35)},0);\n"
        s += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.2mm]}}] (0,{y0}) -- (0,{f(y1 + 0.35)});\n"
        s += r"\node[lab,anchor=north east] at (0,0) {$O$};" + "\n"
    if un:
        s += r"\node[legG,anchor=north,inner sep=1pt] at (1,-0.08) {$1$};" + "\n"
    if un is True:
        s += r"\node[legG,anchor=east,inner sep=1pt] at (-0.08,1) {$1$};" + "\n"
    return s


# ====================================================================== quiz 1
def a1_corrige():
    """‖u‖ = 2, ‖v‖ = 9, angle 2π/3 : produit négatif, projeté de u de l'autre côté de O."""
    O = (0, 0)
    V = (9, 0)
    U = (2 * math.cos(2 * math.pi / 3), 2 * math.sin(2 * math.pi / 3))
    H = (U[0], 0)
    s = f"\\draw[guideN] (-2.4,0) -- (0,0);\n"
    s += f"\\draw[vecN] {p(O)} -- {p(V)};\n\\node[legN,anchor=south] at (6.3,0.1) {{$\\vec{{v}}$, $\\|\\vec{{v}}\\| = 9$}};\n"
    s += f"\\draw[vecO] {p(O)} -- {p(U)};\n\\node[legO,anchor=east] at {p((U[0] - 0.1, U[1] + 0.05))} {{$\\vec{{u}}$, $\\|\\vec{{u}}\\| = 2$}};\n"
    s += arc(O, V, U, 0.75, "arcV", r"$\dfrac{2\pi}{3}$", "legV", rl=1.55)
    s += f"\\draw[guideV] {p(U)} -- {p(H)};\n" + droit(H, U, V, 0.22, "otGreenDark")
    s += f"\\draw[coteV] ({f(H[0])},-0.5) -- (0,-0.5);\n\\node[legV,anchor=north] at ({f(H[0] / 2)},-0.58) {{$1$}};\n"
    s += pt(O, "O", "north west", r=1.6)
    s += notes(-3.4, -1.45, [(r"angle obtus : le projeté de $\vec{u}$ sur la droite", "legV"),
                             (r"de $\vec{v}$ est du côté opposé à $\vec{v}$, donc $\vec{u} \cdot \vec{v} < 0$", "legV"),
                             (r"$\vec{u} \cdot \vec{v} = 2 \times 9 \times \cos\dfrac{2\pi}{3} = 18 \times \left(-\dfrac{1}{2}\right) = -9$", "legV")],
                pas=0.62)
    POINTS["a1"] = {"uv": 2 * 9 * math.cos(2 * math.pi / 3), "proj": U[0] * 9}
    return fig(s, 0.7)


def a2_fig(cor):
    A, B, C = (0, 0), (6, 0), (5, 5)
    H = (5, 0)
    s = f"\\draw[seg] {p(A)} -- {p(B)} -- {p(C)} -- cycle;\n"
    s += arc(A, B, C, 0.85, "arcN", r"$45^\circ$", "legN", rl=1.45)
    s += f"\\draw[coteG] (0,-0.55) -- (6,-0.55);\n\\node[legG,anchor=north] at (3,-0.62) {{$AB = 6$}};\n" if not cor else ""
    s += f"\\node[legN,anchor=south east] at (2.35,2.6) {{$AC = 5\\sqrt{{2}}$}};\n"
    if cor:
        s += f"\\draw[guideV] {p(C)} -- {p(H)};\n" + droit(H, C, A, 0.3, "otGreenDark")
        s += f"\\draw[coteV] (0,-0.55) -- (5,-0.55);\n\\node[legV,anchor=north] at (2.5,-0.62) {{$AH = 5$}};\n"
        s += pt(H, "H", "north west", "otGreenDark")
    s += pt(A, "A", "north east") + pt(B, "B", "north west") + pt(C, "C", "south")
    if cor:
        s += notes(-1.3, -1.55, [
            (r"$\overrightarrow{AB} \cdot \overrightarrow{AC} = 6 \times 5\sqrt{2} \times \dfrac{\sqrt{2}}{2} = 6 \times 5 = 30$", "legV"),
            (r"contrôle : $H$ projeté de $C$ sur $(AB)$, $AB \times AH = 6 \times 5 = 30$", "legV")], pas=0.85)
    POINTS["a2"] = {"AC": math.hypot(*C), "angle": math.degrees(math.atan2(C[1], C[0])), "ps": B[0] * C[0] + B[1] * C[1]}
    return fig(s, 0.75)


def a3_fig(cor):
    A, B, C = (0, 0), (5, 0), (-2, 2.5)
    H = (-2, 0)
    s = f"\\draw[guideN] (-3,0) -- (0,0);\n\\draw[seg] {p(A)} -- {p(B)} -- {p(C)} -- cycle;\n"
    s += f"\\draw[guideN] {p(C)} -- {p(H)};\n" + droit(H, C, A, 0.3, "otNavy")
    s += f"\\draw[coteG] (0,-0.55) -- (5,-0.55);\n\\node[legG,anchor=north] at (2.5,-0.62) {{$AB = 5$}};\n"
    if cor:
        s += f"\\draw[coteV] (-2,-0.55) -- (0,-0.55);\n\\node[legV,anchor=north] at (-1,-0.62) {{$AH = 2$}};\n"
        s += f"\\draw[vecV] (0,0.0) -- (-2,0.0);\n\\draw[vecN] (0,0) -- (5,0);\n"
        s += arc(A, B, C, 0.6, "arcV", r"obtus", "legV", rl=1.25)
    else:
        s += f"\\draw[coteG] (-2,-0.55) -- (0,-0.55);\n\\node[legG,anchor=north] at (-1,-0.62) {{$AH = 2$}};\n"
    s += pt(A, "A", "north") + pt(B, "B", "north west") + pt(C, "C", "south") + pt(H, "H", "north east")
    if cor:
        s += notes(-3, -1.5, [
            (r"$H$ est de l'autre côté de $A$ : $\overrightarrow{AH}$ et $\overrightarrow{AB}$", "legV"),
            (r"sont de sens contraires, donc", "legV"),
            (r"$\overrightarrow{AB} \cdot \overrightarrow{AC} = -AB \times AH = -5 \times 2 = -10$", "legV")], pas=0.6)
    POINTS["a3"] = {"ps": B[0] * C[0] + B[1] * C[1]}
    return fig(s, 0.8)


HEX = {}
for _i, _n in enumerate("ABCDEF"):
    _t = math.radians(-120 + 60 * _i)  # A en bas à gauche, B en bas à droite
    HEX[_n] = (1 + 2 * math.cos(_t), math.sqrt(3) + 2 * math.sin(_t))


def a4_fig(cor):
    H = HEX
    s = ""
    if cor:
        s += f"\\draw[guideN] (-1.7,0) -- (3.7,0);\n"
        for n, anc in (("C", None), ("D", None), ("E", None), ("F", None)):
            s += f"\\draw[guideV] {p(H[n])} -- ({f(H[n][0])},0);\n"
    s += "\\draw[seg] " + " -- ".join(p(H[n]) for n in "ABCDEF") + " -- cycle;\n"
    s += f"\\draw[vecN] {p(H['A'])} -- {p(H['B'])};\n"
    anc = {"A": "north east", "B": "north west", "C": "west", "D": "south", "E": "south", "F": "east"}
    if cor:
        anc = {"A": "north", "B": "north", "C": "west", "D": "south", "E": "south", "F": "east"}
        s += f"\\fill[otGreenDark] (3,0) circle (1.9pt);\n\\node[legV,anchor=north] at (3,-0.08) {{$3$}};\n"
        s += f"\\fill[otGreenDark] (-1,0) circle (1.9pt);\n\\node[legV,anchor=north] at (-1,-0.08) {{$-1$}};\n"
    for n in "ABCDEF":
        s += pt(H[n], n, anc[n])
    if cor:
        s += notes(-1.7, -0.8, [
            (r"projetés sur $(AB)$ (abscisses depuis $A$, $AB = 2$) :", "legV"),
            (r"$C \to 3$ : $\overrightarrow{AB} \cdot \overrightarrow{AC} = 2 \times 3 = 6$", "legV"),
            (r"$D \to B$ : $\overrightarrow{AB} \cdot \overrightarrow{AD} = 2 \times 2 = 4$", "legV"),
            (r"$E \to A$ : $\overrightarrow{AB} \cdot \overrightarrow{AE} = 0$", "legV"),
            (r"$F \to -1$ : $\overrightarrow{AB} \cdot \overrightarrow{AF} = -2 \times 1 = -2$", "legV")], pas=0.6)
    else:
        s += f"\\node[legG,anchor=north] at (1,-0.35) {{côté $2$}};\n"
    AB = (H["B"][0] - H["A"][0], H["B"][1] - H["A"][1])
    POINTS["a4"] = {n: AB[0] * (H[n][0] - H["A"][0]) + AB[1] * (H[n][1] - H["A"][1]) for n in "BCDEF"}
    return fig(s, 1.1)


def a5_corrige():
    O = (0, 0)
    U = (4, 0)
    t = math.radians(150)
    V = (3 * math.cos(t), 3 * math.sin(t))
    s = f"\\draw[vecN] {p(O)} -- {p(U)};\n\\node[legN,anchor=north] at (2.6,-0.1) {{$\\|\\vec{{u}}\\| = 4$}};\n"
    s += f"\\draw[vecO] {p(O)} -- {p(V)};\n\\node[legO,anchor=south] at {p((V[0] + 0.2, V[1] + 0.12))} {{$\\|\\vec{{v}}\\| = 3$}};\n"
    s += arc(O, U, V, 0.75, "arcV", r"$150^\circ$", "legV", rl=1.3)
    s += pt(O, "O", "north", r=1.6)
    s += notes(-3.2, -0.9, [
        (r"$\cos(\vec{u}, \vec{v}) = \dfrac{-6\sqrt{3}}{4 \times 3} = -\dfrac{\sqrt{3}}{2}$", "legV"),
        (r"produit négatif : angle obtus, $150^\circ$", "legV")], pas=0.95)
    POINTS["a5"] = {"cos": 4 * 3 * math.cos(t) / 12}
    return fig(s, 0.75)


# ====================================================================== quiz 2
def b1_corrige():
    O = (0, 0)
    V = (12, 0)
    t = math.radians(60)
    U = (5 * math.cos(t), 5 * math.sin(t))
    S = (V[0] + U[0], V[1] + U[1])
    s = f"\\draw[guideN] {p(U)} -- {p(S)} -- {p(V)};\n"
    s += f"\\draw[vecN] {p(O)} -- {p(V)};\n\\node[legN,anchor=north] at (6,-0.15) {{$\\|\\vec{{v}}\\| = 12$}};\n"
    s += f"\\draw[vecO] {p(O)} -- {p(U)};\n\\node[legO,anchor=east] at {p((U[0] / 2 - 0.25, U[1] / 2 + 0.1))} {{$\\|\\vec{{u}}\\| = 5$}};\n"
    s += f"\\draw[vecV] {p(O)} -- {p(S)};\n\\node[legV,anchor=south east] at {p((S[0] * 0.55 - 0.1, S[1] * 0.55 + 0.25))} {{$\\vec{{u}} + \\vec{{v}}$}};\n"
    s += arc(O, V, U, 2.4, "arcN", r"$60^\circ$", "legN", rl=3.3)
    s += notes(-1.0, -1.7, [
        (r"$\|\vec{u} + \vec{v}\|^2 = 25 + 2\,\vec{u} \cdot \vec{v} + 144$", "legV"),
        (r"$= 169 = 13^2$ seulement si $\vec{u} \cdot \vec{v} = 0$", "legV"),
        (r"ici ($60^\circ$) : $\vec{u} \cdot \vec{v} = 30$, $\|\vec{u} + \vec{v}\| = \sqrt{229} \approx 15{,}1$", "legV")], pas=0.6)
    POINTS["b1"] = {"norme": math.hypot(*S), "uv": U[0] * V[0] + U[1] * V[1]}
    return fig(s, 0.45)


def b2_corrige():
    O = (0, 0)
    V = (5, 0)
    c = 6.5 / 10
    t = math.acos(c)
    U = (2 * math.cos(t), 2 * math.sin(t))
    s = f"\\draw[vecN] {p(O)} -- {p(V)};\n\\node[legN,anchor=north] at (2.5,-0.12) {{$\\|\\vec{{v}}\\| = 5$}};\n"
    s += f"\\draw[vecO] {p(O)} -- {p(U)};\n\\node[legO,anchor=east] at {p((U[0] / 2 - 0.15, U[1] / 2 + 0.1))} {{$\\|\\vec{{u}}\\| = 2$}};\n"
    s += f"\\draw[vecV] {p(V)} -- {p(U)};\n\\node[legV,anchor=south west] at {p(((U[0] + V[0]) / 2 + 0.1, (U[1] + V[1]) / 2 + 0.05))} {{$\\vec{{u}} - \\vec{{v}}$, norme $4$}};\n"
    s += pt(O, "O", "north east", r=1.6)
    s += notes(-0.4, -0.85, [
        (r"$\|\vec{u} - \vec{v}\|^2 = \|\vec{u}\|^2 - 2\,\vec{u} \cdot \vec{v} + \|\vec{v}\|^2$", "legV"),
        (r"$16 = 4 - 2\,\vec{u} \cdot \vec{v} + 25$, donc $\vec{u} \cdot \vec{v} = \dfrac{13}{2}$", "legV")], pas=0.85)
    POINTS["b2"] = {"uv": U[0] * V[0] + U[1] * V[1], "umv": math.hypot(U[0] - V[0], U[1] - V[1])}
    return fig(s, 1.0)


def b4_corrige():
    O = (0, 0)
    U, V = (5, 1), (-3, 2)
    s = grille(-4, 6, -1, 3, un="x")
    s += f"\\draw[vecN] {p(O)} -- {p(U)};\n\\node[legN,anchor=north] at (4.4,0.75) {{$\\vec{{u}}\\,(5\\,;1)$}};\n"
    s += f"\\draw[vecO] {p(O)} -- {p(V)};\n\\node[legO,anchor=south] at (-3,2.08) {{$\\vec{{v}}\\,(-3\\,;2)$}};\n"
    s += arc(O, U, V, 1.0, "arcV")
    s += r"\node[legV] at (1.05,1.5) {$135^\circ$};" + "\n"
    s += pt(O, "O", "north east", r=1.6)
    s += notes(-4, -1.25, [
        (r"$\vec{u} \cdot \vec{v} = 5 \times (-3) + 1 \times 2 = -13$", "legV"),
        (r"$\|\vec{u}\| = \sqrt{26}$ et $\|\vec{v}\| = \sqrt{13}$", "legV"),
        (r"$\cos(\vec{u}, \vec{v}) = \dfrac{-13}{\sqrt{26} \times \sqrt{13}} = \dfrac{-13}{13\sqrt{2}} = -\dfrac{\sqrt{2}}{2}$", "legV")],
        pas=0.62)
    POINTS["b4"] = {"angle": math.degrees(math.acos((U[0] * V[0] + U[1] * V[1]) / math.hypot(*U) / math.hypot(*V)))}
    return fig(s, 0.62)


def b5_fig(cor):
    A, B = (2, 1), (5, 3)
    C = (-2, 7)
    s = grille(-3, 6, 0, 8)
    s += f"\\draw[otOrange!85!black,line width=0.9pt,dash pattern=on 4pt off 2pt] (-3,7) -- (6,7);\n"
    s += f"\\node[legO,anchor=west] at (6.1,7) {{$y = 7$}};\n"
    s += f"\\draw[vecN] {p(A)} -- {p(B)};\n"
    if cor:
        s += f"\\draw[vecV] {p(A)} -- {p(C)};\n" + droit(A, B, C, 0.45, "otGreenDark")
        s += pt(C, "C", "north east", "otGreenDark")
    s += pt(A, "A", "north") + pt(B, "B", "west")
    if cor:
        s += notes(-3, -0.85, [
            (r"$C(k\,;7)$, $\overrightarrow{AB}\,(3\,;2)$ et $\overrightarrow{AC}\,(k - 2\,;6)$", "legV"),
            (r"$3(k - 2) + 2 \times 6 = 3k + 6 = 0$, donc $k = -2$", "legV")], pas=0.6)
    else:
        s += notes(-3, -0.85, [(r"$C(k\,;7)$ est sur la droite orange d'équation $y = 7$", "legO")])
    POINTS["b5"] = {"ps": (B[0] - A[0]) * (C[0] - A[0]) + (B[1] - A[1]) * (C[1] - A[1])}
    return fig(s, 0.55)


# ====================================================================== quiz 3
def c3_fig(cor):
    A, B, C = (0, 0), (7, 0), (4, 4)
    H = (4, 0)
    s = f"\\draw[seg] {p(A)} -- {p(B)} -- {p(C)} -- cycle;\n"
    s += arc(A, B, C, 0.9, "arcN", r"$45^\circ$", "legN", rl=1.5)
    s += f"\\draw[coteG] (0,-0.55) -- (7,-0.55);\n\\node[legG,anchor=north] at (3.5,-0.62) {{$AB = 7$}};\n"
    s += f"\\node[legN,anchor=south east] at (1.9,2.1) {{$AC = 4\\sqrt{{2}}$}};\n"
    if cor:
        s += f"\\draw[otGreenDark,line width=1.6pt] {p(B)} -- {p(C)};\n"
        s += f"\\node[legV,anchor=south west] at (5.6,2.1) {{$BC = 5$}};\n"
        s += f"\\draw[guideV] {p(C)} -- {p(H)};\n" + droit(H, C, B, 0.3, "otGreenDark")
        s += f"\\node[legV,anchor=east] at (3.95,1.6) {{$4$}};\n"
        s += f"\\node[legV,anchor=south] at (5.5,0.05) {{$3$}};\n"
        s += pt(H, "H", "north", "otGreenDark")
    else:
        s += f"\\node[legN,anchor=south west] at (5.6,2.1) {{$BC = \\,?$}};\n"
    s += pt(A, "A", "north east") + pt(B, "B", "north west") + pt(C, "C", "south")
    if cor:
        s += notes(-0.6, -1.45, [
            (r"$BC^2 = 32 + 49 - 2 \times 4\sqrt{2} \times 7 \times \dfrac{\sqrt{2}}{2}$", "legV"),
            (r"$BC^2 = 81 - 56 = 25$, donc $BC = 5$", "legV"),
            (r"contrôle : $CH = 4$, $HB = 3$, $\sqrt{4^2 + 3^2} = 5$", "legV")], pas=0.95)
    POINTS["c3"] = {"BC": math.hypot(B[0] - C[0], B[1] - C[1]), "AC": math.hypot(*C)}
    return fig(s, 0.7)


def c4_corrige():
    A, B = (0, 0), (12, 0)
    I = (6, 0)
    t = math.radians(65)
    M = (I[0] + 3 * math.cos(t), I[1] + 3 * math.sin(t))
    s = f"\\draw[otGreenDark,line width=1.3pt] {p(I)} circle (3);\n"
    s += f"\\draw[seg] {p(A)} -- {p(B)};\n"
    s += f"\\draw[guideN] {p(M)} -- {p(A)};\n\\draw[guideN] {p(M)} -- {p(B)};\n"
    s += f"\\draw[coteV] {p(I)} -- {p(M)};\n\\node[legV,anchor=west] at {p(((I[0] + M[0]) / 2 + 0.15, (I[1] + M[1]) / 2))} {{$3$}};\n"
    s += f"\\draw[coteG] (0,-3.6) -- (12,-3.6);\n\\node[legG,anchor=north] at (6,-3.7) {{$AB = 12$}};\n"
    s += f"\\draw[guideN] (0,-0.25) -- (0,-3.75);\n\\draw[guideN] (12,-0.25) -- (12,-3.75);\n"
    s += pt(A, "A", "east") + pt(B, "B", "west") + pt(I, "I", "north") + pt(M, "M", "south west", "otGreenDark")
    s += notes(-0.5, -5.0, [
        (r"$\overrightarrow{MA} \cdot \overrightarrow{MB} = MI^2 - \dfrac{AB^2}{4} = MI^2 - 36$", "legV"),
        (r"$MI^2 - 36 = -27 \iff MI^2 = 9 \iff MI = 3$", "legV")], pas=0.95)
    MA, MB = (A[0] - M[0], A[1] - M[1]), (B[0] - M[0], B[1] - M[1])
    POINTS["c4"] = {"ps": MA[0] * MB[0] + MA[1] * MB[1]}
    return fig(s, 0.42)


def c5_fig(cor):
    A, B = (0, 0), (8, 0)
    M = (2, math.sqrt(45))
    I = (4, 0)
    s = f"\\draw[seg] {p(A)} -- {p(B)} -- {p(M)} -- cycle;\n"
    s += f"\\draw[{'otGreenDark,line width=1.4pt' if cor else 'guideN'}] {p(M)} -- {p(I)};\n"
    for x in (2, 6):  # codage des moitiés égales
        s += f"\\draw[otNavy,line width=0.7pt] ({x - 0.08},-0.22) -- ({x + 0.08},0.22);\n"
    s += f"\\node[legN,anchor=east] at (0.75,3.5) {{$MA = 7$}};\n"
    s += f"\\node[legN,anchor=west] at (5.3,3.5) {{$MB = 9$}};\n"
    s += f"\\draw[coteG] (0,-0.7) -- (8,-0.7);\n\\node[legG,anchor=north] at (4,-0.8) {{$AB = 8$}};\n"
    s += pt(A, "A", "east") + pt(B, "B", "west") + pt(M, "M", "south") + pt(I, "I", "north west")
    if cor:
        s += f"\\node[legV,anchor=west] at (3.85,1.1) {{$MI = 7$}};\n"
        s += notes(-2.2, -1.75, [
            (r"$MA^2 + MB^2 = 2MI^2 + \dfrac{AB^2}{2}$", "legV"),
            (r"$49 + 81 = 2MI^2 + 32$, donc $MI^2 = 49$ et $MI = 7$", "legV")], pas=0.95)
    else:
        s += f"\\node[legN,anchor=west] at (3.85,1.1) {{$MI = \\,?$}};\n"
    POINTS["c5"] = {"MA": math.hypot(*M), "MB": math.hypot(M[0] - 8, M[1]), "MI": math.hypot(M[0] - 4, M[1])}
    return fig(s, 0.5)


# ====================================================================== épreuve : régate
RA, RB, RC = (1, 1), (9, 7), (5, 9)
RH = (RA[0] + 0.8 * 8, RA[1] + 0.8 * 6)   # projeté de C sur (AB) : AH = 8 sur AB = 10
RI = (5, 4)                               # milieu de [AB]
_D = unit(RA, RB)                         # direction de (AB) : (0,8 ; 0,6)
_N = (_D[1], -_D[0])                      # normale côté bas-droite : (0,6 ; −0,8)


def _dec(P, k):
    return (P[0] + k * _N[0], P[1] + k * _N[1])


def regate(corps="", parcours=True, notes_txt=None, pas=0.6, ny=-0.75):
    s = grille(0, 10, 0, 10)
    if parcours:
        s += f"\\draw[seg] {p(RA)} -- {p(RB)} -- {p(RC)} -- cycle;\n"
        for a, b in ((RA, RB), (RB, RC), (RC, RA)):
            m, d = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), unit(a, b)
            s += (f"\\draw[otNavy,line width=1pt,-{{Stealth[length=2.6mm]}}] {p((m[0] - 0.25 * d[0], m[1] - 0.25 * d[1]))}"
                  f" -- {p((m[0] + 0.25 * d[0], m[1] + 0.25 * d[1]))};\n")
    s += corps
    for P, n, anc in ((RA, "A", "north west"), (RB, "B", "west"), (RC, "C", "south")):
        s += f"\\fill[otOrange!85!black] {p(P)} circle (3pt);\n"
        s += f"\\node[lab,anchor={anc},inner sep=4pt] at {p(P)} {{${n}$}};\n"
    if notes_txt:
        s += notes(0, ny, notes_txt, pas=pas)
    return fig(s, 0.55)


def ex_enonce():
    c = r"\node[legG,anchor=west,align=left] at (10.5,1.2) {unité :\\$100$ m};" + "\n"
    c += r"\node[legN,anchor=west,align=left] at (10.5,8.6) {parcours :\\$A \to B \to C \to A$};" + "\n"
    return regate(c)


def x1_corrige():
    c = f"\\draw[guideV] {p(RA)} -- (9,1) -- {p(RB)};\n\\draw[guideV] {p(RA)} -- (5,1) -- {p(RC)};\n"
    c += f"\\draw[vecV] {p(RA)} -- {p(RB)};\n\\draw[vecV] {p(RA)} -- {p(RC)};\n"
    c += r"\node[legV,anchor=north] at (7,0.92) {$8$};" + "\n" + r"\node[legV,anchor=west] at (9.08,4) {$6$};" + "\n"
    c += r"\node[legV,anchor=north] at (3,0.92) {$4$};" + "\n" + r"\node[legV,anchor=east] at (4.92,6.5) {$8$};" + "\n"
    return regate(c, parcours=False, ny=-0.85, notes_txt=[
        (r"$\overrightarrow{AB}\,(9 - 1\,;7 - 1) = (8\,;6)$ et $\overrightarrow{AC}\,(4\,;8)$", "legV"),
        (r"$\overrightarrow{AB} \cdot \overrightarrow{AC} = 8 \times 4 + 6 \times 8 = 80$", "legV")])


def x2_corrige():
    c = f"\\draw[guideV] {p(RA)} -- (9,1) -- {p(RB)};\n" + droit((9, 1), RA, RB, 0.45, "otGreenDark")
    c += f"\\draw[otGreenDark,line width=1.6pt] {p(RA)} -- {p(RB)};\n"
    c += r"\node[legV,anchor=north] at (5,0.92) {$8$ ($800$ m)};" + "\n" + r"\node[legV,anchor=west] at (9.08,4) {$6$};" + "\n"
    m = _dec(((RA[0] + RB[0]) / 2, (RA[1] + RB[1]) / 2), -0.7)
    c += f"\\node[legV] at {p(m)} {{$10$}};\n"
    return regate(c, parcours=False, ny=-0.85, notes_txt=[
        (r"$AB = \sqrt{8^2 + 6^2} = \sqrt{100} = 10$ unités", "legV"),
        (r"soit $10 \times 100 = 1\,000$ m (et non $800 + 600$)", "legV")])


def x3_corrige():
    c = arc(RA, RB, RC, 2.2, "arcV", r"$26{,}6^\circ$", "legV", rl=4.4)
    return regate(c, pas=0.95, notes_txt=[
        (r"$\cos\widehat{BAC} = \dfrac{80}{10 \times \sqrt{80}} = \dfrac{8}{\sqrt{80}} \approx 0{,}894$", "legV"),
        (r"$\widehat{BAC} \approx 26{,}6^\circ$ (touche $\cos^{-1}$)", "legV")])


def x4_corrige():
    c = droit(RC, RA, RB, 0.6, "otGreenDark")
    c += f"\\draw[vecV] {p(RC)} -- {p(RA)};\n\\draw[vecV] {p(RC)} -- {p(RB)};\n"
    return regate(c, notes_txt=[
        (r"$\overrightarrow{CA}\,(-4\,;-8)$ et $\overrightarrow{CB}\,(4\,;-2)$", "legV"),
        (r"$\overrightarrow{CA} \cdot \overrightarrow{CB} = -16 + 16 = 0$ : angle droit en $C$", "legV")])


def _H():
    s = f"\\fill[otGreenDark] {p(RH)} circle (2.2pt);\n"
    s += f"\\node[legV,anchor=west,inner sep=1pt] at {p((RH[0] + 0.3, RH[1] - 0.25))} {{$H$}};\n"
    return s


def x5_corrige():
    c = f"\\draw[guideV] {p(RC)} -- {p(RH)};\n" + droit(RH, RC, RA, 0.45, "otGreenDark")
    c += f"\\draw[otGreenDark,line width=2.4pt] {p(RA)} -- {p(RH)};\n"
    c += f"\\node[legV] at {p(_dec(((RA[0] + RH[0]) / 2, (RA[1] + RH[1]) / 2), 1.3))} {{$AH = 8$}};\n" + _H()
    return regate(c, notes_txt=[
        (r"$\overrightarrow{AB} \cdot \overrightarrow{AC} = AB \times AH$ ($H$ du côté de $B$)", "legV"),
        (r"$80 = 10 \times AH$, donc $AH = 8$, soit $800$ m", "legV")])


def x6_corrige():
    c = f"\\draw[otGreenDark,line width=1.6pt] {p(RC)} -- {p(RH)};\n" + droit(RH, RC, RA, 0.45, "otGreenDark")
    m = ((RC[0] + RH[0]) / 2 - 0.5 * _D[0], (RC[1] + RH[1]) / 2 - 0.5 * _D[1])
    c += f"\\node[legV] at {p(m)} {{$4$}};\n"
    c += f"\\draw[otGreenDark,line width=2.4pt] {p(RH)} -- {p(RB)};\n"
    c += f"\\node[legV] at {p(_dec(((RH[0] + RB[0]) / 2, (RH[1] + RB[1]) / 2), 0.6))} {{$2$}};\n" + _H()
    return regate(c, notes_txt=[
        (r"$CH^2 = AC^2 - AH^2 = 80 - 64 = 16$ : $CH = 4$ ($400$ m)", "legV"),
        (r"$HB = 10 - 8 = 2$ ($200$ m) : $H$ est sur le segment $[AB]$", "legV")])


def x7_corrige():
    a0, a1 = 32, 222
    P0 = (RI[0] + 5 * math.cos(math.radians(a0)), RI[1] + 5 * math.sin(math.radians(a0)))
    c = (f"\\draw[otGreenDark,line width=0.9pt,dash pattern=on 4pt off 2pt] {p(P0)} "
         f"arc[start angle={a0},end angle={a1},radius=5];\n")
    c += f"\\draw[otGreenDark,line width=1.6pt] {p(RC)} -- {p(RI)};\n"
    c += f"\\fill[otGreenDark] {p(RI)} circle (2.2pt);\n\\node[legV,anchor=north west,inner sep=1pt] at {p((RI[0] + 0.1, RI[1] - 0.15))} {{$I$}};\n"
    c += f"\\node[legV,anchor=west] at (5.1,6.3) {{$5$}};\n"
    return regate(c, pas=0.95, notes_txt=[
        (r"$CA^2 + CB^2 = 2CI^2 + \dfrac{AB^2}{2}$ : $80 + 20 = 2CI^2 + 50$", "legV"),
        (r"$CI^2 = 25$, $CI = 5$ ($500$ m) = $\dfrac{AB}{2}$ : $C$ est sur le cercle", "legV"),
        (r"de diamètre $[AB]$ (triangle rectangle en $C$)", "legV")])


POINTS["regate"] = {"H": RH, "CH": math.hypot(RC[0] - RH[0], RC[1] - RH[1]), "CI": math.hypot(RC[0] - RI[0], RC[1] - RI[1]),
                    "angle": math.degrees(math.acos(80 / (10 * math.sqrt(80))))}


# ====================================================================== tableau des figures
FIGURES["a1_corrige"] = a1_corrige()
FIGURES["a2_enonce"], FIGURES["a2_corrige"] = a2_fig(False), a2_fig(True)
FIGURES["a3_enonce"], FIGURES["a3_corrige"] = a3_fig(False), a3_fig(True)
FIGURES["a4_enonce"], FIGURES["a4_corrige"] = a4_fig(False), a4_fig(True)
FIGURES["a5_corrige"] = a5_corrige()
FIGURES["b1_corrige"] = b1_corrige()
FIGURES["b2_corrige"] = b2_corrige()
FIGURES["b4_corrige"] = b4_corrige()
FIGURES["b5_enonce"], FIGURES["b5_corrige"] = b5_fig(False), b5_fig(True)
FIGURES["c3_enonce"], FIGURES["c3_corrige"] = c3_fig(False), c3_fig(True)
FIGURES["c4_corrige"] = c4_corrige()
FIGURES["c5_enonce"], FIGURES["c5_corrige"] = c5_fig(False), c5_fig(True)
FIGURES["ex_enonce"] = ex_enonce()
FIGURES["x1_corrige"] = x1_corrige()
FIGURES["x2_corrige"] = x2_corrige()
FIGURES["x3_corrige"] = x3_corrige()
FIGURES["x4_corrige"] = x4_corrige()
FIGURES["x5_corrige"] = x5_corrige()
FIGURES["x6_corrige"] = x6_corrige()
FIGURES["x7_corrige"] = x7_corrige()

for _n in list(FIGURES):
    if _n.endswith("_corrige"):
        FIGURES[_n] = FIGURES[_n].replace("[legV", "[leg,text=otGreenDark")
for _n in FIGURES:
    if not _n.endswith("_corrige"):
        assert "otGreen" not in FIGURES[_n] and "legV" not in FIGURES[_n] and "arcV" not in FIGURES[_n], _n
