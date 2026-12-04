# -*- coding: utf-8 -*-
r"""Figures du quiz « Géométrie repérée dans le plan » (mathématiques Première, notion 159).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Repères orthonormés quadrillés au pas de 1 (step=1, en unités de la figure), droites découpées au cadre par
calcul, cercles, projetés et points d'intersection calculés en Python. Énoncés en bleu marine sans réponse ;
corrigés en vert ; explications sous la figure. Valeurs relues par verif_quiz.py (POINTS).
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
  droiteN/.style={otNavy,line width=1.1pt},
  droiteO/.style={otOrange!85!black,line width=1.1pt},
  droiteV/.style={otGreenDark,line width=1.2pt},
  cercleN/.style={otNavy,line width=1.1pt},
  cercleV/.style={otGreenDark,line width=1.2pt},
  guideN/.style={otMuted,line width=0.6pt,dash pattern=on 3pt off 2pt},
  guideV/.style={otGreenDark,line width=0.9pt,dash pattern=on 3pt off 2pt},
  grille/.style={otMuted!35,line width=0.4pt},
}
"""
FIGURES = {}
POINTS = {}


def f(v):
    s = f"{v:.4f}"
    return "0.0000" if s == "-0.0000" else s


def p(P):
    return f"({f(P[0])},{f(P[1])})"


def fig(corps, u=0.5):
    return (f"\\begin{{tikzpicture}}[x={u}cm,y={u}cm,line cap=round,line join=round]\n"
            f"{corps}\\end{{tikzpicture}}")


def notes(x, y, lignes, pas=0.6):
    """Lignes d'explication sous la figure (départ en unités de la figure, décalage en cm)."""
    return "".join(f"\\node[{st},anchor=north west,align=left,yshift={-pas * i:.2f}cm] at ({f(x)},{f(y)}) {{{t}}};\n"
                   for i, (t, st) in enumerate(lignes))


def pt(P, nom, anc, col="otInk", r=2.0):
    s = f"\\fill[{col}] {p(P)} circle ({r}pt);\n"
    if nom:
        s += f"\\node[lab,anchor={anc}] at {p(P)} {{${nom}$}};\n"
    return s


def unit(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy)
    return dx / n, dy / n


def droit(S, a, b, s=0.35, col="otNavy"):
    """Marque d'angle droit en S entre les directions S→a et S→b (s en unités de la figure)."""
    u, v = unit(S, a), unit(S, b)
    p1 = (S[0] + s * u[0], S[1] + s * u[1])
    p2 = (S[0] + s * (u[0] + v[0]), S[1] + s * (u[1] + v[1]))
    p3 = (S[0] + s * v[0], S[1] + s * v[1])
    return f"\\draw[{col},line width=0.6pt] {p(p1)} -- {p(p2)} -- {p(p3)};\n"


_ANC = ["west", "south west", "south", "south east", "east", "north east", "north", "north west"]


def ancre(ang):
    """Ancre TikZ qui place une étiquette dans la direction ang (degrés) par rapport au point visé."""
    return _ANC[int(round((ang % 360) / 45)) % 8]


def etiq(P, txt, ang, d=0.25, st="lab"):
    """Étiquette posée dans la direction ang (degrés) autour du point P, à d unités."""
    a = math.radians(ang)
    Q = (P[0] + d * math.cos(a), P[1] + d * math.sin(a))
    return f"\\node[{st},anchor={ancre(ang)}] at {p(Q)} {{{txt}}};\n"


def nc(P, txt, ang, d=0.75, st="lab"):
    """Étiquette centrée à d unités de P dans la direction ang : pour un point au croisement de deux traits,
    on vise la bissectrice d'un secteur libre (le texte reste à distance des deux traits)."""
    a = math.radians(ang)
    return f"\\node[{st}] at {p((P[0] + d * math.cos(a), P[1] + d * math.sin(a)))} {{{txt}}};\n"


def repere(x0, x1, y0, y1, ux=True, uy=True, O=True):
    """Quadrillage au pas de 1 unité, axes, origine et graduation 1 sur chaque axe."""
    s = f"\\draw[grille,step=1] ({x0},{y0}) grid ({x1},{y1});\n"
    if y0 <= 0 <= y1:
        s += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.2mm]}}] ({x0},0) -- ({f(x1 + 0.4)},0);\n"
        if ux:
            s += r"\node[legG,anchor=north,inner sep=1pt] at (1,-0.1) {$1$};" + "\n"
    if x0 <= 0 <= x1:
        s += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.2mm]}}] (0,{y0}) -- (0,{f(y1 + 0.4)});\n"
        if uy:
            s += r"\node[legG,anchor=east,inner sep=1pt] at (-0.1,1) {$1$};" + "\n"
    if O and x0 <= 0 <= x1 and y0 <= 0 <= y1:
        s += r"\node[lab,anchor=north east] at (0,0) {$O$};" + "\n"
    return s


def coupe(a, b, c, x0, x1, y0, y1):
    """Segment de la droite ax + by + c = 0 visible dans le cadre [x0 ; x1] × [y0 ; y1]."""
    pts = []
    if b != 0:
        for X in (x0, x1):
            Y = -(a * X + c) / b
            if y0 - 1e-9 <= Y <= y1 + 1e-9:
                pts.append((X, Y))
    if a != 0:
        for Y in (y0, y1):
            X = -(b * Y + c) / a
            if x0 - 1e-9 <= X <= x1 + 1e-9:
                pts.append((X, Y))
    pts = sorted(set((round(X, 6), round(Y, 6)) for X, Y in pts))
    return pts[0], pts[-1]


def droite(a, b, c, cadre, style="droiteN", nom=None, pos=0.92, anc=None, lst="legN"):
    """Droite découpée au cadre ; son nom est posé AU-DELÀ de l'extrémité (pos ≥ 0,5 : fin, sinon début),
    dans le prolongement de la droite : il ne touche jamais le trait."""
    A, B = coupe(a, b, c, *cadre)
    s = f"\\draw[{style}] {p(A)} -- {p(B)};\n"
    if nom:
        E, autre = (B, A) if pos >= 0.5 else (A, B)
        ang = math.degrees(math.atan2(E[1] - autre[1], E[0] - autre[0]))
        s += etiq(E, nom, ang, 0.12, lst)
    return s


def proj(M, a, b, c):
    """Projeté orthogonal de M sur ax + by + c = 0."""
    t = -(a * M[0] + b * M[1] + c) / (a * a + b * b)
    return (M[0] + t * a, M[1] + t * b)


# ====================================================================== quiz 1 : vecteur normal
def a1_corrige():
    cad = (-1, 8, -5, 4)
    P = (2, 1)
    s = repere(*cad) + droite(2, -5, 1, cad, nom=r"$d$", pos=0.95, anc="south east")
    s += f"\\draw[vecV] {p(P)} -- (7,3);\n\\node[legV,anchor=north west] at (5.3,2.0) {{$\\vec{{u}}\\,(5\\,;2)$}};\n"
    s += f"\\draw[vecO] {p(P)} -- (4,-4);\n\\node[legO,anchor=west] at (4.15,-3.6) {{$\\vec{{n}}\\,(2\\,;-5)$}};\n"
    s += droit(P, (7, 3), (4, -4), 0.45, "otGreenDark") + pt(P, "", "")
    s += notes(-1, -5.6, [(r"$2x - 5y + 1 = 0$ : $(a\,;b) = (2\,;-5)$ est normal,", "legV"),
                          (r"$(-b\,;a) = (5\,;2)$ est directeur", "legV")])
    POINTS["a1"] = {"P_sur_d": 2 * P[0] - 5 * P[1] + 1, "ps": 5 * 2 + 2 * (-5)}
    return fig(s, 0.5)


def a2_corrige():
    cad = (-7, 1, -5, 6)
    A = (-4, 1)
    P = (-4.5, -1)                       # autre point de la droite, où l'on dessine le vecteur normal
    s = repere(*cad) + droite(4, -1, 17, cad, style="droiteV", nom=r"$4x - y + 17 = 0$", pos=0.9, lst="legV")
    s += f"\\draw[vecO] {p(P)} -- {p((P[0] + 4, P[1] - 1))};\n"
    s += etiq((P[0] + 2, P[1] - 0.5), r"$\vec{n}\,(4\,;-1)$", -90, 0.45, "legO")
    s += droit(P, (P[0] + 4, P[1] - 1), (-3, 5), 0.45, "otGreenDark") + pt(A, "", "") + etiq(A, "$A$", 0, 0.2)
    s += notes(-7, -5.6, [(r"$4(x + 4) - (y - 1) = 0$", "legV"), (r"$4x - y + 17 = 0$, donc $c = 17$", "legV")])
    POINTS["a2"] = {"A_sur_d": 4 * A[0] - A[1] + 17}
    return fig(s, 0.5)


def a3_corrige():
    cad = (-3, 4, -2, 4)
    I = (1, 1)
    s = repere(*cad)
    s += droite(3, 7, -10, cad, nom=r"$d$", pos=0.06, anc="south")
    s += droite(7, -3, -4, cad, style="droiteV", nom=r"$7x - 3y - 4 = 0$", pos=0.96, anc="west", lst="legV")
    s += droit(I, (1 + 7, 1 - 3), (1 + 3, 1 + 7), 0.4, "otGreenDark") + pt(I, "", "")
    s += notes(-3, -2.6, [(r"vecteurs normaux $(3\,;7)$ et $(7\,;-3)$ :", "legV"),
                          (r"$3 \times 7 + 7 \times (-3) = 0$ : droites perpendiculaires", "legV")])
    POINTS["a3"] = {"I_sur_d": 3 + 7 - 10, "I_sur_p": 7 - 3 - 4}
    return fig(s, 0.6)


def a5_corrige():
    cad = (-4, 3, -3, 5)
    A = (-2, 0)
    s = repere(*cad) + droite(3, -2, 6, cad, nom=r"$d$", pos=0.93, anc="east")
    s += f"\\draw[vecV] {p(A)} -- (0,3);\n\\node[legV,anchor=east] at (-1.25,1.9) {{$\\vec{{u}}\\,(2\\,;3)$}};\n"
    s += f"\\draw[vecO] {p(A)} -- (1,-2);\n\\node[legO,anchor=north] at (0.4,-2.05) {{$\\vec{{n}}\\,(3\\,;-2)$}};\n"
    s += droit(A, (0, 3), (1, -2), 0.4, "otGreenDark") + pt(A, "", "") + etiq(A, "$A$", 118, 0.3)
    s += pt((0, 3), "", "", "otGreenDark") + etiq((0, 3), r"$(0\,;3)$", -30, 0.25)
    s += notes(-4, -3.6, [(r"$3 \times (-2) - 2 \times 0 + 6 = 0$ : $A \in d$", "legV"),
                          (r"$\vec{n}\,(-6\,;4) = -2\,\vec{n}$ est aussi normal", "legV"),
                          (r"$x = 0$ : $-2y + 6 = 0$, $y = 3$", "legV")])
    POINTS["a5"] = {"A_sur_d": 3 * A[0] - 2 * A[1] + 6, "ord_origine": 3}
    return fig(s, 0.6)


# ====================================================================== quiz 2 : projeté, cercle
def b1_corrige():
    W = (-2, 1)
    s = f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.2mm]}}] (-10,0) -- (6.5,0);\n"
    s += f"\\draw[otMuted,line width=0.6pt,-{{Stealth[length=2.2mm]}}] (0,-7) -- (0,9);\n"
    s += r"\node[lab,anchor=north west] at (0,0) {$O$};" + "\n"
    s += f"\\draw[cercleN] {p(W)} circle (7);\n"
    a = math.radians(225)
    R = (W[0] + 7 * math.cos(a), W[1] + 7 * math.sin(a))
    s += f"\\draw[otGreenDark,line width=1pt,-{{Stealth[length=2.2mm]}}] {p(W)} -- {p(R)};\n"
    s += etiq(((W[0] + R[0]) / 2, (W[1] + R[1]) / 2), "$7$", 135, 0.3, "legV")
    s += pt(W, "", "", "otGreenDark") + etiq(W, r"$\Omega$", 90, 0.3, "legV")
    s += f"\\draw[otOrange!85!black,line width=1pt] (1.6,-1.4) -- (2.4,-0.6) (1.6,-0.6) -- (2.4,-1.4);\n"
    s += notes(-9.5, -7.6, [(r"$(x + 2)^2 = (x - (-2))^2$ et $(y - 1)^2$ :", "legV"),
                            (r"centre $\Omega(-2\,;1)$, rayon $\sqrt{49} = 7$ ;", "legV"),
                            (r"la croix orange $(2\,;-1)$ n'est pas le centre", "legO")], pas=0.55)
    return fig(s, 0.36)


B2 = {"M": (-2, 3), "H": (2, 1)}


def b2_fig(cor):
    cad = (-3, 5, -4, 5)
    M, H = B2["M"], B2["H"]
    s = repere(*cad) + droite(2, -1, -3, cad, nom=r"$d : 2x - y - 3 = 0$", pos=0.97, anc="east")
    if cor:
        s += droite(1, 2, -4, cad, style="guideV", nom=r"$\Delta$", pos=0.05, anc="south", lst="legV")
        s += droit(H, M, (4, 5), 0.4, "otGreenDark") + pt(H, "", "", "otGreenDark") + nc(H, "$H$", 288.4)
        s += f"\\draw[otGreenDark,line width=1.4pt] {p(M)} -- {p(H)};\n"
    s += pt(M, "", "") + nc(M, "$M$", 243.4, 0.65)
    if cor:
        s += notes(-3, -4.6, [(r"$\Delta$ : passe par $M$, vecteur normal $\vec{u}\,(1\,;2)$ :", "legV"),
                              (r"$x + 2y - 4 = 0$ ; avec $y = 2x - 3$ : $H(2\,;1)$", "legV")])
    POINTS["b2"] = {"H": proj(M, 2, -1, -3)}
    return fig(s, 0.55)


def b3_corrige():
    cad = (-1, 6, -1, 5)
    M, H = (5, 4), (2, 1)
    s = repere(*cad, ux=False) + droite(1, 1, -3, cad, nom=r"$d$", pos=0.05, anc="west")
    s += droite(-1, 1, 1, cad, style="guideV", nom=r"$\Delta$", pos=0.9, anc="west", lst="legV")
    s += droit(H, M, (0, 3), 0.4, "otGreenDark") + f"\\draw[otGreenDark,line width=1.4pt] {p(M)} -- {p(H)};\n"
    s += pt(H, "", "", "otGreenDark") + r"\node[lab,anchor=west] at (2.45,1) {$H(2\,;1)$};" + "\n"
    s += pt(M, "M(5\\,;4)", "south east")
    s += notes(-1, -1.6, [(r"$\vec{u}\,(-1\,;1)$ dirige $d$ et est normal à $\Delta$ : $-x + y + 1 = 0$", "legV"),
                          (r"$H(2\,;1)$ et $MH = \sqrt{3^2 + 3^2} = 3\sqrt{2}$", "legV")])
    POINTS["b3"] = {"H": proj(M, 1, 1, -3)}
    return fig(s, 0.6)


def b4_corrige():
    W = (2, -5)
    cad = (-5, 9, -12, 2)
    s = repere(*cad, ux=False, uy=False, O=False) + r"\node[lab,anchor=north west] at (0,0) {$O$};" + "\n"
    s += f"\\draw[cercleV] {p(W)} circle (6);\n"
    s += f"\\draw[otGreenDark,line width=1pt,-{{Stealth[length=2.2mm]}}] {p(W)} -- (8,-5);\n\\node[legV,anchor=south] at (5,-4.9) {{$6$}};\n"
    s += pt(W, r"\Omega(2\,;-5)", "north", "otGreenDark")
    s += notes(-5, -12.6, [(r"$x^2 - 4x = (x - 2)^2 - 4$ ; $y^2 + 10y = (y + 5)^2 - 25$", "legV"),
                           (r"$(x - 2)^2 + (y + 5)^2 = 7 + 4 + 25 = 36$ : rayon $6$", "legV")], pas=0.55)
    return fig(s, 0.32)


def b5_corrige():
    W, A = (-1, 3), (1, 7)
    r = math.sqrt(20)
    cad = (-7, 8, -2, 9)
    s = repere(*cad)
    s += f"\\draw[cercleN] {p(W)} circle ({f(r)});\n"
    s += droite(1, 2, -15, cad, style="droiteV", nom=r"$T$", pos=0.97, lst="legV")
    s += f"\\draw[vecV] {p(W)} -- {p(A)};\n" + droit(A, W, (3, 6), 0.45, "otGreenDark")
    s += pt(W, r"\Omega", "north", r=2.0) + pt(A, "A", "south west")
    s += notes(-7, -2.6, [(r"$(1 + 1)^2 + (7 - 3)^2 = 20$ : $A$ est sur le cercle", "legV"),
                          (r"$\overrightarrow{\Omega A}\,(2\,;4)$ normal : $2(x - 1) + 4(y - 7) = 0$", "legV"),
                          (r"soit $x + 2y - 15 = 0$ ; rayon $\sqrt{20} = 2\sqrt{5}$", "legV")])
    POINTS["b5"] = {"A": (A[0] - W[0]) ** 2 + (A[1] - W[1]) ** 2, "T_A": A[0] + 2 * A[1] - 15}
    return fig(s, 0.42)


# ====================================================================== quiz 3 : méthodes et configurations
def c1_corrige():
    A, B, I = (-3, 1), (1, 5), (-1, 3)
    cad = (-4, 3, -1, 6)
    s = repere(*cad)
    s += f"\\draw[droiteN] {p(A)} -- {p(B)};\n"
    s += droite(1, 1, -2, cad, style="droiteV", nom=r"$x + y - 2 = 0$", pos=0.93, anc="west", lst="legV")
    s += droit(I, B, (0, 2), 0.35, "otGreenDark")
    for P in ((-2, 2), (0, 4)):
        s += f"\\draw[otNavy,line width=0.7pt] {p((P[0] - 0.12, P[1] + 0.12))} -- {p((P[0] + 0.12, P[1] - 0.12))};\n"
    s += pt(A, "A", "north") + pt(B, "B", "south") + pt(I, "I", "north", "otGreenDark")
    s += notes(-4, -2.4, [(r"$I(-1\,;3)$ milieu de $[AB]$, $\overrightarrow{AB}\,(4\,;4)$ normal", "legV"),
                          (r"$4(x + 1) + 4(y - 3) = 0 \iff x + y - 2 = 0$", "legV")])
    return fig(s, 0.6)


def c2_corrige():
    A, B, I = (-1, -2), (7, 4), (3, 1)
    cad = (-3, 9, -5, 7)
    s = repere(*cad, ux=False)
    s += f"\\draw[cercleV] {p(I)} circle (5);\n\\draw[droiteN] {p(A)} -- {p(B)};\n"
    s += pt(A, "A", "north east") + pt(B, "B", "south west") + pt(I, "I(3\\,;1)", "north west", "otGreenDark")
    s += notes(-3, -5.6, [(r"centre $I(3\,;1)$, milieu de $[AB]$", "legV"),
                          (r"$AB = \sqrt{8^2 + 6^2} = 10$, rayon $5$ : $k = 5^2 = 25$", "legV")])
    return fig(s, 0.42)


def c3_corrige():
    W, H = (-1, 2), (-2, 4)
    cad = (-6, 3, -1, 7)
    s = repere(*cad, ux=False, O=False) + r"\node[lab,anchor=north west] at (0,0) {$O$};" + "\n"
    s += f"\\draw[cercleN] {p(W)} circle ({f(math.sqrt(5))});\n"
    s += droite(1, -2, 10, cad, nom=r"$d$", pos=0.06, anc="north west")
    s += f"\\draw[otGreenDark,line width=1.4pt] {p(W)} -- {p(H)};\n" + droit(H, W, (0, 5), 0.35, "otGreenDark")
    s += pt(W, r"\Omega", "north", r=2.0) + pt(H, "H", "south east", "otGreenDark")
    s += notes(-6, -1.6, [(r"projeté de $\Omega$ sur $d$ : $H(-2\,;4)$", "legV"),
                          (r"$\Omega H = \sqrt{1 + 4} = \sqrt{5} = r$ : $d$ est tangente en $H$", "legV")])
    POINTS["c3"] = {"H": proj(W, 1, -2, 10)}
    return fig(s, 0.6)


def c4_corrige():
    A, B, C, I = (0, -1), (2, 3), (6, 1), (3, 0)
    cad = (-1, 7, -4, 4)
    s = repere(*cad, ux=False, uy=False, O=False)
    s += f"\\draw[cercleV] {p(I)} circle ({f(math.sqrt(10))});\n"
    s += f"\\draw[droiteN] {p(A)} -- {p(B)} -- {p(C)} -- cycle;\n" + droit(B, A, C, 0.4, "otGreenDark")
    # A, B, C sont sur le cercle : étiquettes vers l'extérieur (direction I → point) ; I est sur [AC] et sur l'axe
    for P, nom in ((A, "A"), (B, "B"), (C, "C")):
        s += pt(P, "", "") + nc(P, f"${nom}$", math.degrees(math.atan2(P[1] - I[1], P[0] - I[0])), 0.55)
    s += pt(I, "", "", "otGreenDark") + nc(I, "$I$", 279, 0.6)
    s += notes(-1, -4.6, [(r"$\overrightarrow{BA}\,(-2\,;-4) \cdot \overrightarrow{BC}\,(4\,;-2) = -8 + 8 = 0$", "legV"),
                          (r"rectangle en $B$ : centre $I(3\,;0)$, milieu de $[AC]$", "legV"),
                          (r"rayon $\dfrac{AC}{2} = \dfrac{\sqrt{40}}{2} = \sqrt{10}$", "legV")], pas=0.65)
    return fig(s, 0.6)


def c5_corrige():
    E, F = (-1, -3), (3, 1)
    cad = (-4, 4, -4, 4)
    s = repere(*cad)
    s += f"\\draw[cercleN] (0,0) circle ({f(math.sqrt(10))});\n"
    s += droite(1, -1, -2, cad, nom=r"$y = x - 2$", pos=0.97, anc="north west")
    s += f"\\draw[otGreenDark,line width=1.8pt] {p(E)} -- {p(F)};\n"
    s += pt(E, "", "", "otGreenDark") + etiq(E, "$E$", 300, 0.15) + pt(F, "", "", "otGreenDark") + etiq(F, "$F$", -10, 0.15)
    s += notes(-4, -4.6, [(r"$x^2 + (x - 2)^2 = 10 \iff x^2 - 2x - 3 = 0$", "legV"),
                          (r"$x = -1$ ou $x = 3$ : $E(-1\,;-3)$, $F(3\,;1)$", "legV"),
                          (r"$EF = \sqrt{4^2 + 4^2} = 4\sqrt{2}$", "legV")])
    return fig(s, 0.6)


# ====================================================================== épreuve : antenne-relais et route
W0, R0 = (2, 3), 5
V0 = (9, 2)
H0 = (3, 5)
E0, F0, G0 = (-1, 7), (7, 3), (1, 6)
CAD = (-4, 10, -3, 9)


def scene(corps="", notes_txt=None, pas=0.6, route=True, om=None):
    s = repere(*CAD)
    s += f"\\draw[otNavy,line width=0.9pt,dash pattern=on 5pt off 2.5pt] {p(W0)} circle ({R0});\n"
    if route:
        s += droite(1, 2, -13, CAD, style="droiteO", nom=r"route", pos=0.03, anc="south west", lst="legO")
    s += corps
    s += f"\\fill[otNavy] {p(W0)} circle (2.4pt);\n"
    s += nc(W0, r"$\Omega$", om, 0.6) if om is not None else f"\\node[lab,anchor=north east] at {p(W0)} {{$\\Omega$}};\n"
    s += f"\\fill[otOrange!85!black] {p(V0)} circle (2.6pt);\n\\node[lab,anchor=north east] at {p(V0)} {{$V$}};\n"
    if notes_txt:
        s += notes(-4, -3.65, notes_txt, pas=pas)
    return fig(s, 0.45)


def ex_enonce():
    """Énoncé : la route n'est PAS tracée (son équation, ses points communs avec le cercle sont demandés) ;
    on montre seulement le disque couvert, le village V et le vecteur normal donné."""
    c = f"\\draw[vecN] {p(V0)} -- (10,4);\n\\node[legN,anchor=south] at (10,4.1) {{$\\vec{{n}}\\,(1\\,;2)$}};\n"
    return scene(c, [(r"zone couverte : disque de centre $\Omega(2\,;3)$", "legN"),
                     (r"et de rayon $5$ km ; unité du quadrillage : $1$ km", "legN")], route=False)


def x1_corrige():
    c = f"\\draw[vecV] {p(V0)} -- (10,4);\n\\node[legV,anchor=west] at (10.05,4.1) {{$\\vec{{n}}\\,(1\\,;2)$}};\n"
    c += droit(V0, (10, 4), (7, 3), 0.4, "otGreenDark")
    return scene(c, [(r"$1(x - 9) + 2(y - 2) = 0 \iff x + 2y - 13 = 0$", "legV")])


def x2_corrige():
    c = f"\\draw[otGreenDark,line width=1.4pt] {p(W0)} -- {p(V0)};\n"
    c += r"\node[legV,anchor=north] at (5.5,2.25) {$\sqrt{50}$};" + "\n"
    return scene(c, [(r"$\Omega V = \sqrt{7^2 + (-1)^2} = \sqrt{50}$ et $7 = \sqrt{49}$", "legV"),
                     (r"$\sqrt{50} > \sqrt{49}$ : $V$ est à plus de $7$ km de l'antenne", "legV")])


def x3_corrige():
    c = droite(-2, 1, 1, CAD, style="guideV", nom=r"$\Delta$", pos=0.86, anc="west", lst="legV")
    c += droit(H0, W0, (7, 3), 0.4, "otGreenDark") + pt(H0, "", "", "otGreenDark") + nc(H0, "$H$", 108.4)
    return scene(c, [(r"$\Delta : -2(x - 2) + (y - 3) = 0$, soit $y = 2x - 1$", "legV"),
                     (r"$x + 2(2x - 1) = 13$ : $x = 3$, $y = 5$, $H(3\,;5)$", "legV")], om=333.4)


def x4_corrige():
    c = f"\\draw[otGreenDark,line width=1.6pt] {p(W0)} -- {p(H0)};\n" + droit(H0, W0, (7, 3), 0.4, "otGreenDark")
    c += pt(H0, "", "", "otGreenDark") + nc(H0, "$H$", 108.4) + r"\node[legV,anchor=west] at (2.85,3.8) {$\sqrt{5}$};" + "\n"
    return scene(c, [(r"$\Omega H = \sqrt{1^2 + 2^2} = \sqrt{5} \approx 2{,}24$ km", "legV")])


def x5_corrige():
    c = f"\\draw[otGreenDark,line width=1.6pt] {p(W0)} -- {p(H0)};\n" + droit(H0, W0, (7, 3), 0.4, "otGreenDark")
    c += f"\\draw[otNavy,line width=1pt,-{{Stealth[length=2.2mm]}}] {p(W0)} -- (-3,3);\n\\node[legN,anchor=south] at (-0.5,3.35) {{$r = 5$}};\n"
    c += pt(E0, "", "", "otGreenDark") + pt(F0, "", "", "otGreenDark") + pt(H0, "", "", "otGreenDark") + nc(H0, "$H$", 108.4)
    return scene(c, [(r"$\Omega H = \sqrt{5} \approx 2{,}24 < 5 = r$ :", "legV"),
                     (r"la route coupe le cercle en deux points", "legV")])


def x6_corrige():
    c = f"\\draw[otGreenDark,line width=1.8pt] {p(E0)} -- {p(F0)};\n"
    c += pt(E0, "", "", "otGreenDark") + nc(E0, "$E$", 95, 0.7) + pt(F0, "", "", "otGreenDark") + nc(F0, "$F$", 30, 0.7)
    c += pt(H0, "H", "north east", "otMuted") + pt(G0, "G", "north east", "otMuted")
    return scene(c, [(r"$x = 13 - 2y$ dans $(x - 2)^2 + (y - 3)^2 = 25$ :", "legV"),
                     (r"$y^2 - 10y + 21 = 0$, $y = 7$ ou $y = 3$ :", "legV"),
                     (r"$E(-1\,;7)$ et $F(7\,;3)$ ;", "legV"),
                     (r"$H$ et $G$ : à l'intérieur ; $V$ : à l'extérieur", "legV")])


def x7_corrige():
    c = f"\\draw[otGreenDark,line width=1.8pt] {p(E0)} -- {p(F0)};\n"
    c += pt(E0, "", "", "otGreenDark") + nc(E0, "$E$", 95, 0.7) + pt(F0, "", "", "otGreenDark") + nc(F0, "$F$", 30, 0.7)
    c += r"\node[legV,anchor=south west] at (3.2,5.15) {$4\sqrt{5}$};" + "\n"
    return scene(c, [(r"$EF = \sqrt{8^2 + (-4)^2} = \sqrt{80} = 4\sqrt{5} \approx 8{,}94$ km", "legV")])


POINTS["antenne"] = {"H": proj(W0, 1, 2, -13), "V_route": V0[0] + 2 * V0[1] - 13,
                     "E": (E0[0] - W0[0]) ** 2 + (E0[1] - W0[1]) ** 2, "F": (F0[0] - W0[0]) ** 2 + (F0[1] - W0[1]) ** 2}

# ====================================================================== tableau des figures
FIGURES["a1_corrige"] = a1_corrige()
FIGURES["a2_corrige"] = a2_corrige()
FIGURES["a3_corrige"] = a3_corrige()
FIGURES["a5_corrige"] = a5_corrige()
FIGURES["b1_corrige"] = b1_corrige()
FIGURES["b2_enonce"], FIGURES["b2_corrige"] = b2_fig(False), b2_fig(True)
FIGURES["b3_corrige"] = b3_corrige()
FIGURES["b4_corrige"] = b4_corrige()
FIGURES["b5_corrige"] = b5_corrige()
FIGURES["c1_corrige"] = c1_corrige()
FIGURES["c2_corrige"] = c2_corrige()
FIGURES["c3_corrige"] = c3_corrige()
FIGURES["c4_corrige"] = c4_corrige()
FIGURES["c5_corrige"] = c5_corrige()
FIGURES["ex_enonce"] = ex_enonce()
for _n in ("x1", "x2", "x3", "x4", "x5", "x6", "x7"):
    FIGURES[f"{_n}_corrige"] = globals()[f"{_n}_corrige"]()

for _n in list(FIGURES):
    if _n.endswith("_corrige"):
        FIGURES[_n] = FIGURES[_n].replace("[legV", "[leg,text=otGreenDark")
for _n in FIGURES:
    if not _n.endswith("_corrige"):
        assert "otGreen" not in FIGURES[_n] and "legV" not in FIGURES[_n] and "droiteV" not in FIGURES[_n], _n
