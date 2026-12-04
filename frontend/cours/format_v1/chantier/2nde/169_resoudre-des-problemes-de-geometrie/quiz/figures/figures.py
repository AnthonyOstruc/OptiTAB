# -*- coding: utf-8 -*-
r"""Figures du quiz « Résoudre des problèmes de géométrie » (mathématiques Seconde, notion 169).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Tout est construit à l'échelle à partir des données (projetés orthogonaux calculés, triangles rectangles aux
vraies proportions, point du cercle placé par l'angle exact, configuration de Thalès, rampe à 6° réels, cône
dont les génératrices sont tangentes à l'ellipse de base, pavés et tente en perspective cavalière avec les arêtes
cachées en pointillés, paraboles tracées point par point). Valeurs exportées dans POINTS et contrôlées par
verif_quiz.py. Énoncés sans vert ni réponse ; corrigés complétés en vert foncé ; jamais de texte sur un trait.
"""
from math import acos, atan, atan2, cos, degrees, hypot, radians, sin, sqrt, tan

PREAMBULE_EXTRA = r"""
\tikzset{
  leg/.style={font=\otRegular\fontsize{9.5}{11.5}\selectfont,text=otInk,inner sep=1.4pt,align=center},
  legG/.style={leg,text=otMuted},
  cel/.style={font=\otRegular\fontsize{9.5}{11}\selectfont,text=otInk,inner sep=1pt,align=center},
}
"""
FIGURES = {}
POINTS = {}
VD = "otGreenDark"
LV = f"leg,text={VD}"
CV = f"cel,text={VD}"
OR = "otOrange!85!black"
LO = f"leg,text={OR}"
BL = "otNavy"
GR = "otMuted"
FLECHE = "-{Stealth[length=2mm]}"
COTE = "{Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}"
W = ",fill=white"
TRAIT = "otInk!85,line width=0.9pt"
FIN = "otInk!60,line width=0.5pt"
CACHE = "otInk!70,line width=0.7pt,dash pattern=on 2.5pt off 1.8pt"
EXT = "otMuted,line width=0.4pt,dash pattern=on 1pt off 1.5pt"


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def c(p):
    return f"({f(p[0])},{f(p[1])})"


def noeud(x, y, t, st="cel", ancre_="center"):
    return f"\\node[{st},anchor={ancre_}] at ({f(x)},{f(y)}) {{{t}}};\n"


def seg(a, b, st=TRAIT):
    return f"\\draw[{st}] {c(a)} -- {c(b)};\n"


def poly(pts, st=TRAIT, ferme=True):
    return f"\\draw[{st}] " + " -- ".join(c(p) for p in pts) + (" -- cycle" if ferme else "") + ";\n"


def remplir(pts, coul):
    return f"\\fill[{coul}] " + " -- ".join(c(p) for p in pts) + " -- cycle;\n"


def unit(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = hypot(dx, dy)
    return dx / L, dy / L


def ancre(nx, ny):
    h = "west" if nx > 0.38 else ("east" if nx < -0.38 else "")
    v = "south" if ny > 0.38 else ("north" if ny < -0.38 else "")
    return (v + " " + h).strip() or "center"


def etiq(a, b, t, st, cote=1, d=0.12, t_pos=0.5):
    """Étiquette d'un segment [ab] : du côté gauche (cote=1) ou droit (cote=-1) du sens a → b."""
    ux, uy = unit(a, b)
    nx, ny = -uy * cote, ux * cote
    mx, my = a[0] + t_pos * (b[0] - a[0]), a[1] + t_pos * (b[1] - a[1])
    return noeud(mx + d * nx, my + d * ny, t, st, ancre(nx, ny))


DIRS = {"north": (0, 1), "south": (0, -1), "east": (1, 0), "west": (-1, 0), "north east": (0.7, 0.7),
        "north west": (-0.7, 0.7), "south east": (0.7, -0.7), "south west": (-0.7, -0.7)}
OPP = {"north": "south", "south": "north", "east": "west", "west": "east", "north east": "south west",
       "north west": "south east", "south east": "north west", "south west": "north east"}


def pt(p, nom, ancre_="south", coul="otInk", r=0.055, st=None, d=0.07):
    s = f"\\fill[{coul}] {c(p)} circle ({r});\n"
    if nom:
        ux, uy = DIRS[ancre_]
        s += noeud(p[0] + d * ux, p[1] + d * uy, nom, st or "leg", OPP[ancre_])
    return s


def nom(p, t, ancre_, st="leg", d=0.07):
    ux, uy = DIRS[ancre_]
    return noeud(p[0] + d * ux, p[1] + d * uy, t, st, OPP[ancre_])


def angle_droit(P, A, B, s=0.17, st="otInk!80,line width=0.6pt"):
    u, v = unit(P, A), unit(P, B)
    p1 = (P[0] + s * u[0], P[1] + s * u[1])
    p2 = (p1[0] + s * v[0], p1[1] + s * v[1])
    p3 = (P[0] + s * v[0], P[1] + s * v[1])
    return f"\\draw[{st}] {c(p1)} -- {c(p2)} -- {c(p3)};\n"


def arc_angle(P, A, B, r, st="otInk!80,line width=0.7pt"):
    a1 = degrees(atan2(A[1] - P[1], A[0] - P[0]))
    a2 = degrees(atan2(B[1] - P[1], B[0] - P[0]))
    while a2 < a1:
        a2 += 360
    if a2 - a1 > 180:
        a1, a2 = a2, a1 + 360
    d = (P[0] + r * cos(radians(a1)), P[1] + r * sin(radians(a1)))
    return f"\\draw[{st}] {c(d)} arc[start angle={a1:.2f}, end angle={a2:.2f}, radius={r}];\n"


def code_milieu(a, b, n=1, s=0.09):
    """Petits traits de codage au milieu de [ab]."""
    ux, uy = unit(a, b)
    nx, ny = -uy, ux
    out = ""
    for i in range(n):
        dec = (i - (n - 1) / 2) * 0.06
        mx = (a[0] + b[0]) / 2 + dec * ux
        my = (a[1] + b[1]) / 2 + dec * uy
        out += seg((mx - s * nx, my - s * ny), (mx + s * nx, my + s * ny), "otInk!80,line width=0.6pt")
    return out


def cote_h(x0, x1, y, t, st="leg", dessous=True):
    s = f"\\draw[otInk!70,line width=0.5pt,{COTE}] ({f(x0)},{f(y)}) -- ({f(x1)},{f(y)});\n"
    return s + noeud((x0 + x1) / 2, y + (-0.07 if dessous else 0.07), t, st, "north" if dessous else "south")


def cote_v(x, y0, y1, t, st="leg", gauche=True):
    s = f"\\draw[otInk!70,line width=0.5pt,{COTE}] ({f(x)},{f(y0)}) -- ({f(x)},{f(y1)});\n"
    return s + noeud(x + (-0.07 if gauche else 0.07), (y0 + y1) / 2, t, st, "east" if gauche else "west")


def tableau(x0, y0, larg, h, lignes, styles=None, fonds=None):
    styles, fonds = styles or {}, fonds or {}
    xs = [x0]
    for w in larg:
        xs.append(xs[-1] + w)
    n = len(lignes)
    s = f"\\fill[otNavy!8] ({f(x0)},{f(y0 - h)}) rectangle ({f(xs[-1])},{f(y0)});\n"
    for (i, j), coul in fonds.items():
        s += f"\\fill[{coul}] ({f(xs[j])},{f(y0 - (i + 1) * h)}) rectangle ({f(xs[j + 1])},{f(y0 - i * h)});\n"
    for i in range(n + 1):
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x0)},{f(y0 - i * h)}) -- ({f(xs[-1])},{f(y0 - i * h)});\n"
    for x in xs:
        s += f"\\draw[otMuted,line width=0.5pt] ({f(x)},{f(y0)}) -- ({f(x)},{f(y0 - n * h)});\n"
    for i, ligne in enumerate(lignes):
        for j, t in enumerate(ligne):
            st = styles.get((i, j), "cel,text=otNavy" if i == 0 else "cel")
            s += noeud((xs[j] + xs[j + 1]) / 2, y0 - (i + 0.5) * h, "\\strut " + t, st)
    return s


def verdicts(lignes, larg, h):
    """Tableau « affirmation | justification | verdict » : verdict vert si vrai, orange sinon."""
    rangs = [["affirmation", "justification", "verdict"]]
    styles, fonds = {}, {}
    for i, (a, j, ok, mot) in enumerate(lignes, start=1):
        rangs.append([a, j, mot])
        styles[(i, 2)] = CV if ok else f"cel,text={OR}"
        if not ok:
            styles[(i, 1)] = f"cel,text={OR}"
            fonds[(i, 2)] = "otOrange!12"
    return tableau(0, 0, larg, h, rangs, styles, fonds)


def repere(xmax, ymax, kx, ky, gx, gy, lx=(), ly=(), nx="$x$", ny=""):
    """Premier quadrant : graduations tous les gx, gy ; étiquettes lx, ly (gris)."""
    s = ""
    v = gx
    while v <= xmax + 1e-9:
        s += f"\\draw[otInk!70,line width=0.5pt] ({f(v * kx)},-0.06) -- ({f(v * kx)},0.06);\n"
        v += gx
    v = gy
    while v <= ymax + 1e-9:
        s += f"\\draw[otInk!70,line width=0.5pt] (-0.06,{f(v * ky)}) -- (0.06,{f(v * ky)});\n"
        v += gy
    s += f"\\draw[otInk!80,line width=0.6pt,{FLECHE}] (0,0) -- ({f(xmax * kx + 0.35)},0);\n"
    s += f"\\draw[otInk!80,line width=0.6pt,{FLECHE}] (0,0) -- (0,{f(ymax * ky + 0.35)});\n"
    s += noeud(-0.07, -0.07, "$0$", "legG", "north east")
    for v in lx:
        s += noeud(v * kx, -0.09, f"${v}$", "legG", "north")
    for v in ly:
        s += noeud(-0.09, v * ky, f"${v}$", "legG", "east")
    s += noeud(xmax * kx + 0.4, 0.05, nx, "legG", "south east")
    if ny:
        s += noeud(0.1, ymax * ky + 0.35, ny, "legG", "west")
    return s


def courbe(fn, a, b, kx, ky, st, n=80):
    pts = [(a + (b - a) * i / n) for i in range(n + 1)]
    return f"\\draw[{st}] " + " -- ".join(f"({f(x * kx)},{f(fn(x) * ky)})" for x in pts) + ";\n"


# ================================================================ quiz 1
KA1 = 0.55
A1 = {"M": (0, 3), "H": (0, 0), "N": (-4, 0), "P": (2, 0)}
POINTS["a1"] = {"MH": 3, "MN": hypot(4, 3), "MP": hypot(2, 3), "H": A1["H"], "M": A1["M"]}


def a1(corrige=False):
    k = KA1
    M, H, N, P = ((x * k, y * k) for x, y in (A1["M"], A1["H"], A1["N"], A1["P"]))
    s = seg((-5.2 * k, 0), (3.6 * k, 0), "otInk!85,line width=1pt")
    s += noeud(3.6 * k, 0.07, "$d$", "leg", "south east")
    s += seg(M, N, "otInk!75,line width=0.9pt") + seg(M, P, "otInk!75,line width=0.9pt")
    s += seg(M, H, f"{VD},line width=1.6pt" if corrige else "otInk!75,line width=0.9pt")
    s += angle_droit(H, P, M, 0.17, f"{VD},line width=0.7pt" if corrige else "otInk!80,line width=0.6pt")
    s += pt(M, "$M$", "north") + pt(H, "$H$", "south") + pt(N, "$N$", "south") + pt(P, "$P$", "south")
    if corrige:
        s += noeud(0.08, 1.5 * k, "$3$", LV, "west")
        s += etiq(N, M, "$5$", "legG", 1, 0.1)
        s += etiq(M, P, "$\\sqrt{13}$", "legG", 1, 0.1)
        s += noeud(-2 * k, 0.06, "$4$", "legG", "south")
        s += noeud(1 * k, 0.06, "$2$", "legG", "south")
        s += noeud(-0.6 * k, -0.5, "distance de $M$ à $d$ : $MH = 3$\\\\(plus court que $MN = 5$ et $MP \\approx 3{,}6$)",
                   LV, "north")
    return fig(s)


FIGURES["a1_enonce"] = a1()
FIGURES["a1_corrige"] = a1(True)

KA2 = 0.14
R2, S2, T2 = (0, 0), (20, 0), (0, 21)
_u = ((T2[0] - S2[0]) / 29, (T2[1] - S2[1]) / 29)
_t = (R2[0] - S2[0]) * _u[0] + (R2[1] - S2[1]) * _u[1]
K2 = (S2[0] + _t * _u[0], S2[1] + _t * _u[1])
POINTS["a2"] = {"K": K2, "RK": hypot(*K2), "ST": hypot(20, 21)}


def a2_corrige():
    k = KA2
    R, S, T, K = ((x * k, y * k) for x, y in (R2, S2, T2, K2))
    s = poly([R, S, T])
    s += angle_droit(R, S, T)
    s += seg(R, K, f"{VD},line width=1.5pt")
    s += angle_droit(K, T, R, 0.15, f"{VD},line width=0.7pt")
    s += pt(R, "$R$", "south west") + pt(S, "$S$", "south east") + pt(T, "$T$", "north west")
    s += pt(K, "$K$", "north east", VD, st=LV)
    s += etiq(R, S, "$20$", "leg", -1, 0.08)
    s += etiq(T, R, "$21$", "leg", -1, 0.08)
    s += etiq(S, T, "$29$", "leg", -1, 0.1, 0.22)
    s += noeud(1.4, -0.55, "aire $= \\frac{20 \\times 21}{2} = 210 = \\frac{29 \\times RK}{2}$\\\\"
               "$RK = \\frac{420}{29} \\approx 14{,}48$", LV, "north")
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()

KA3 = 1.3
A3_L = 0.5 / sin(radians(6))
A3_SOL = 0.5 / tan(radians(6))
POINTS["a3"] = {"L": A3_L, "sol": A3_SOL}


def a3_corrige():
    k = KA3
    O, G, T = (0, 0), (A3_SOL * k, 0), (A3_SOL * k, 0.5 * k)
    s = seg((-0.3, 0), (G[0] + 0.6, 0), "otInk!60,line width=0.8pt")
    for i in range(14):
        x = -0.2 + i * 0.5
        s += seg((x, 0), (x - 0.14, -0.14), "otInk!40,line width=0.4pt")
    s += seg(O, T, f"{VD},line width=1.6pt") + seg(T, G, TRAIT)
    s += angle_droit(G, O, T, 0.13)
    s += arc_angle(O, G, T, 2.2, "otInk!80,line width=0.7pt")
    a = 2.2
    s += seg((a + 0.02, 0.12), (a + 0.3, 0.42), "otInk!50,line width=0.4pt")
    s += noeud(a + 0.32, 0.42, "$6^{\\circ}$", "leg", "south west")
    s += noeud(G[0] + 0.08, 0.25 * k, "$0{,}5$ m", "leg", "west")
    s += noeud(G[0] / 2 + 0.55, -0.25, "$\\sin 6^{\\circ} = \\frac{0{,}5}{L}$ donc $L = \\frac{0{,}5}{\\sin 6^{\\circ}} \\approx 4{,}78$ m",
               LV, "north")
    s += etiq(O, T, "rampe $L$", LV, 1, 0.1, 0.72)
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()

K4, L4, M4 = (0, 0), (4.0, 0), (4.0, 2.5)


def a4(corrige=False):
    s = poly([K4, L4, M4])
    s += angle_droit(L4, K4, M4)
    s += arc_angle(K4, L4, M4, 0.7)
    ang = atan2(M4[1], M4[0]) / 2
    s += noeud(1.02 * cos(ang), 1.02 * sin(ang), "$\\alpha$", "leg")
    s += nom(K4, "$K$", "south west") + nom(L4, "$L$", "south east") + nom(M4, "$M$", "north east")
    if corrige:
        s += etiq(K4, M4, "hypoténuse $[KM]$", LV, 1, 0.1)
        s += noeud(2.0, -0.1, "côté adjacent à $\\alpha$ : $[KL]$", LV, "north")
        s += noeud(4.1, 1.25, "côté opposé\\\\à $\\alpha$ : $[LM]$", LV, "west")
        s += noeud(2.6, -0.65, "$\\cos\\alpha = \\frac{KL}{KM}$ \\quad $\\sin\\alpha = \\frac{LM}{KM}$ \\quad $\\tan\\alpha = \\frac{LM}{KL}$",
                   LV, "north")
    return fig(s)


FIGURES["a4_enonce"] = a4()
FIGURES["a4_corrige"] = a4(True)

KA5 = 0.125


def a5_corrige():
    k = KA5
    P, Q, R = (0, 0), (7 * k, 0), (7 * k, 24 * k)
    s = poly([P, Q, R])
    s += seg(Q, R, f"{VD},line width=1.5pt")
    s += angle_droit(Q, P, R, 0.15)
    s += arc_angle(P, Q, R, 0.4)
    ang = atan2(24, 7) / 2
    s += noeud(0.62 * cos(ang), 0.62 * sin(ang), "$\\alpha$", "leg")
    s += noeud(Q[0] / 2, -0.08, "$7$", "leg", "north")
    s += noeud(Q[0] + 0.08, R[1] / 2, "$24$", LV, "west")
    s += etiq(R, P, "$25$", "leg", -1, 0.1)
    s += noeud(1.75, 2.3, "$\\cos\\alpha = \\frac{7}{25}$", "leg", "west")
    s += noeud(1.75, 1.55, "$\\sin\\alpha = \\frac{24}{25}$", LV, "west")
    s += noeud(1.75, 0.8, "$\\tan\\alpha = \\frac{24}{7}$", LV, "west")
    s += noeud(1.75, 0.05, "$7^{2} + 24^{2} = 625 = 25^{2}$", "legG", "west")
    return fig(s)


FIGURES["a5_corrige"] = a5_corrige()

# ================================================================ quiz 2
KB1 = 0.1
_th = acos(12 / 37)
B1 = {"A": (-18.5, 0), "B": (18.5, 0), "C": (-18.5 + 12 * cos(_th), 12 * sin(_th))}
POINTS["b1"] = {"C": B1["C"], "OC": hypot(*B1["C"]), "AC": 12, "BC": hypot(B1["C"][0] - 18.5, B1["C"][1])}


def b1(corrige=False):
    k = KB1
    A, B, C = ((x * k, y * k) for x, y in (B1["A"], B1["B"], B1["C"]))
    s = f"\\draw[otInk!60,line width=0.8pt] (0,0) circle ({f(18.5 * k)});\n"
    s += poly([A, B, C])
    s += pt((0, 0), "", "south", "otInk!70", 0.04)
    s += pt(A, "$A$", "west") + pt(B, "$B$", "east") + pt(C, "$C$", "north west")
    s += etiq(A, C, "$12$ cm", "leg", 1, 0.24)
    s += noeud(0.75, -0.08, "$37$ cm", "leg", "north")
    if corrige:
        s += seg(C, B, f"{VD},line width=1.5pt")
        s += angle_droit(C, A, B, 0.17, f"{VD},line width=0.7pt")
        s += etiq(C, B, "$35$ cm", LV, 1, 0.18, 0.6)
        s += noeud(0, -2.05, "$BC^{2} = 37^{2} - 12^{2} = 1\\,225$", LV, "north")
    return fig(s)


FIGURES["b1_enonce"] = b1()
FIGURES["b1_corrige"] = b1(True)

KB2 = 0.42
_xc = (100 + 64 - 56.25) / 20
B2 = {"A": (0, 0), "B": (10, 0), "C": (_xc, sqrt(64 - _xc ** 2))}
B2["D"] = (0.4 * B2["B"][0], 0.4 * B2["B"][1])
B2["E"] = (0.4 * B2["C"][0], 0.4 * B2["C"][1])
POINTS["b2"] = {n: p for n, p in B2.items()}


def b2_corrige():
    k = KB2
    A, B, C, D, E = ((x * k, y * k) for x, y in (B2[n] for n in "ABCDE"))
    s = poly([A, B, C])
    s += seg(D, E, f"{VD},line width=1.5pt")
    s += pt(A, "$A$", "west") + pt(B, "$B$", "east") + pt(C, "$C$", "north")
    s += pt(D, "$D$", "south") + pt(E, "$E$", "north west")
    s += noeud(D[0] / 2, -0.08, "$4$", "leg", "north")
    s += cote_h(0, B[0], -0.62, "$10$")
    s += seg((0, -0.12), (0, -0.72), EXT) + seg((B[0], -0.12), (B[0], -0.72), EXT)
    s += etiq(B, C, "$7{,}5$", "leg", -1, 0.1)
    s += etiq(D, E, "$3$", LV, 1, 0.1)
    s += noeud(B[0] + 0.5, 1.7, "$(DE) \\parallel (BC)$\\\\[5pt]$\\frac{DE}{BC} = \\frac{AD}{AB} = \\frac{4}{10}$\\\\[5pt]"
               "$DE = 0{,}4 \\times 7{,}5 = 3$", LV, "west")
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()

KB3 = 0.28


def b3_corrige():
    k = KB3
    a, b, H = 2.5 * k, 0.24, 12 * k
    O = (0, H)
    y0 = -b * b / H
    x0 = a * sqrt(1 - (y0 / b) ** 2)
    POINTS["b3"] = {"tangence": (x0, H + y0), "y0_rel": y0}
    s = f"\\draw[otInk!85,line width=0.9pt] (0,{f(H)}) ellipse ({f(a)} and {f(b)});\n"
    s += seg((0, 0), (x0, H + y0)) + seg((0, 0), (-x0, H + y0))
    s += seg((0, 0), O, CACHE)
    s += seg(O, (a, H), f"{VD},line width=1.2pt")
    s += pt(O, "", "south", "otInk", 0.04)
    s += noeud(a + 0.1, H, "$r = 2{,}5$ cm", "leg", "west")
    s += seg((-0.1, 0), (-1.1, 0), EXT) + seg((-a - 0.1, H), (-1.1, H), EXT)
    s += cote_v(-1.0, 0, H, "$h = 12$ cm")
    s += noeud(0, -0.3, "$V = \\frac{1}{3} \\times \\pi \\times 2{,}5^{2} \\times 12$\\\\$= 25\\pi \\approx 79$ cm$^{3}$", LV, "north")
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()

KB4 = 0.55
B4 = {"A": (2, 1), "B": (5, 2), "C": (4, 5), "D": (1, 4)}
POINTS["b4"] = dict(B4)


def b4(corrige=False):
    k = KB4
    s = ""
    for x in range(-1, 7):
        s += f"\\draw[otRule,line width=0.35pt] ({f(x * k)},{f(-1 * k)}) -- ({f(x * k)},{f(6 * k)});\n"
    for y in range(-1, 7):
        s += f"\\draw[otRule,line width=0.35pt] ({f(-1 * k)},{f(y * k)}) -- ({f(6 * k)},{f(y * k)});\n"
    s += f"\\draw[otInk!75,line width=0.6pt,-{{Stealth[length=1.6mm]}}] ({f(-1 * k)},0) -- ({f(6 * k + 0.25)},0);\n"
    s += f"\\draw[otInk!75,line width=0.6pt,-{{Stealth[length=1.6mm]}}] (0,{f(-1 * k)}) -- (0,{f(6 * k + 0.25)});\n"
    s += noeud(-0.06, -0.06, "$O$", "legG" + W, "north east")
    s += noeud(2 * k, -0.08, "$2$", "legG" + W, "north")
    s += noeud(-0.08, 2 * k, "$2$", "legG" + W, "east")
    P = {n: (x * k, y * k) for n, (x, y) in B4.items()}
    if corrige:
        s += seg(P["A"], P["C"], f"{VD},line width=1pt,dash pattern=on 3pt off 2pt")
        s += seg(P["B"], P["D"], f"{VD},line width=1pt,dash pattern=on 3pt off 2pt")
    s += poly([P["A"], P["B"], P["C"], P["D"]], f"{BL},line width=1.2pt")
    s += pt(P["A"], "$A$", "south", BL, st="leg" + W) + pt(P["B"], "$B$", "east", BL, st="leg" + W)
    s += pt(P["C"], "$C$", "north", BL, st="leg" + W) + pt(P["D"], "$D$", "west", BL, st="leg" + W)
    if corrige:
        s += angle_droit(P["B"], P["A"], P["C"], 0.17, f"{VD},line width=0.8pt")
        s += pt((3 * k, 3 * k), "", "south", VD, 0.06)
        s += noeud(3 * k - 0.285, 3 * k - 0.095, "$I$", LV + W)
        s += etiq(P["B"], P["C"], "$\\sqrt{10}$", LV + W, -1, 0.1)
        s += noeud(2.5 * k, -1 * k - 0.15, "$I(3\\,;3)$ milieu de $[AC]$ et de $[BD]$\\\\angle droit en $B$ ; $AB = BC = \\sqrt{10}$\\\\donc $ABCD$ est un carré", LV, "north")
    return fig(s)


FIGURES["b4_enonce"] = b4()
FIGURES["b4_corrige"] = b4(True)

KB5 = 0.45
DX5 = 0.5 * cos(radians(45))


def pave(x0, L, Hh, P, k, legendes):
    """Pavé L × Hh (face avant) × P (profondeur) en perspective cavalière 45°, coefficient 0,5."""
    dx, dy = P * k * DX5, P * k * DX5
    a, b, cc, d = (x0, 0), (x0 + L * k, 0), (x0 + L * k, Hh * k), (x0, Hh * k)
    a2, b2, c2, d2 = ((p[0] + dx, p[1] + dy) for p in (a, b, cc, d))
    s = poly([a, b, cc, d]) + seg(b, b2) + seg(b2, c2) + seg(c2, d2) + seg(d2, d) + seg(cc, c2)
    s += seg(a, a2, CACHE) + seg(a2, b2, CACHE) + seg(a2, d2, CACHE)
    tL, tH, tP = legendes
    s += noeud((a[0] + b[0]) / 2, -0.08, tL, "leg", "north")
    s += noeud(a[0] - 0.08, Hh * k / 2, tH, "leg", "east")
    s += etiq(b, b2, tP, "leg", -1, 0.08)
    return s, (b2[0], c2[1])


def b5_corrige():
    s, (xd, yh) = pave(0, 6, 3, 3, KB5, ("$6$ cm", "$3$ cm", "$3$ cm"))
    x2 = xd + 2.4
    s2, (xd2, yh2) = pave(x2, 2, 1, 1, KB5, ("$2$ cm", "$1$ cm", "$1$ cm"))
    s += s2
    s += f"\\draw[otInk!70,line width=0.8pt,{FLECHE}] ({f(xd + 0.55)},0.75) -- ({f(x2 - 0.65)},0.75);\n"
    s += noeud((xd + x2) / 2 - 0.1, 0.83, "longueurs\\\\$\\div 3$", "leg", "south")
    POINTS["b5"] = {"grand": 6 * 3 * 3, "petit": 2 * 1 * 1, "face_grand": 18, "face_petit": 2}
    s += noeud((xd2 + 0.3) / 2, -0.75, "face : $18$ cm$^{2} \\to 2$ cm$^{2}$ (aires $\\div 9$)\\\\"
               "volume : $54$ cm$^{3} \\to 2$ cm$^{3}$ (volumes $\\div 27$)", LV, "north")
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()

# ================================================================ quiz 3
KC1X, KC1Y = 0.42, 0.045


def A_c1(x):
    return 72 - 2 * (x - 6) ** 2


def c1_corrige():
    kx, ky = KC1X, KC1Y
    s = repere(12.5, 76, kx, ky, 2, 12, lx=(2, 4, 8, 10, 12), ly=(24, 48), ny="$\\mathcal{A}(x)$")
    s += courbe(A_c1, 0, 12, kx, ky, f"{BL},line width=1.2pt")
    S = (6 * kx, 72 * ky)
    s += seg((S[0], 0), S, f"{VD},line width=0.7pt,dash pattern=on 2pt off 1.5pt")
    s += seg((0, S[1]), S, f"{VD},line width=0.7pt,dash pattern=on 2pt off 1.5pt")
    s += pt(S, "", "north", VD, 0.07)
    s += noeud(S[0], -0.09, "$6$", LV, "north")
    s += noeud(-0.09, S[1], "$72$", LV, "east")
    s += noeud(S[0] + 0.15, S[1] + 0.12, "maximum : $72$ m$^{2}$ pour $x = 6$", LV, "south west")
    POINTS["c1"] = {"sommet": (6, A_c1(6)), "bords": (A_c1(0), A_c1(12))}
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()

KC2X, KC2Y = 0.42, 0.1


def g_c2(x):
    return 30 - (x - 10) ** 2 / 4


def c2_corrige():
    kx, ky = KC2X, KC2Y
    s = repere(12.5, 32, kx, ky, 2, 10, lx=(2, 4, 6, 10, 12), ly=(10, 20), ny="$g(x)$")
    s += seg((8 * kx, 0), (8 * kx, 29 * ky), "otInk!55,line width=0.6pt,dash pattern=on 2pt off 1.5pt")
    s += courbe(g_c2, 0, 8, kx, ky, f"{BL},line width=1.2pt")
    s += courbe(g_c2, 8, 12, kx, ky, "otMuted,line width=1pt,dash pattern=on 3pt off 2pt", 40)
    P8 = (8 * kx, 29 * ky)
    s += seg((0, P8[1]), P8, f"{VD},line width=0.7pt,dash pattern=on 2pt off 1.5pt")
    s += pt(P8, "", "north", VD, 0.07)
    s += noeud(8 * kx, -0.09, "$8$", LV, "north")
    s += noeud(-0.09, P8[1], "$29$", LV, "east")
    S = (10 * kx, 30 * ky)
    s += f"\\draw[{OR},line width=0.8pt,fill=white] {c(S)} circle (0.07);\n"
    s += noeud(S[0] + 0.2, S[1] + 0.12, "sommet $(10\\,;30)$ : $x = 10 > 8$, impossible", LO, "south")
    s += noeud(8 * kx + 0.15, 2.5, "$M$ sur $[AB]$ :\\\\$0 \\leq x \\leq 8$\\\\maximum $g(8) = 29$", LV, "north west")
    POINTS["c2"] = {"g8": g_c2(8), "g0": g_c2(0), "sommet": (10, g_c2(10))}
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()


def murs(Wd, Hh):
    s = seg((0, 0), (Wd, 0), "otInk!85,line width=1.6pt") + seg((0, 0), (0, Hh), "otInk!85,line width=1.6pt")
    i = 0.0
    while i <= Wd - 0.05:
        s += seg((i + 0.12, 0), (i, -0.14), "otInk!45,line width=0.4pt")
        i += 0.25
    j = 0.0
    while j <= Hh - 0.05:
        s += seg((0, j + 0.12), (-0.14, j), "otInk!45,line width=0.4pt")
        j += 0.25
    s += noeud(Wd / 2 + 0.6, -0.2, "mur", "legG", "north")
    s += noeud(-0.2, Hh / 2 + 0.8, "mur", "legG", "east")
    return s


GRILLE = "line width=1.4pt,dash pattern=on 4pt off 1.2pt"


def c3_enonce():
    a, b = 3.6, 2.0
    s = murs(a + 1.4, b + 0.9)
    s += f"\\fill[otNavy!6] (0,0) rectangle ({f(a)},{f(b)});\n"
    s += seg((0, b), (a, b), f"{BL},{GRILLE}") + seg((a, 0), (a, b), f"{BL},{GRILLE}")
    s += noeud(a / 2, b / 2, "enclos", "legG")
    s += noeud(a + 0.1, b / 2, "$x$", "leg", "west")
    s += noeud(a / 2 + 0.2, -0.75, "grillage (en bleu) : $30$ m en tout", "leg", "north")
    return fig(s)


def c3_corrige():
    k = 0.18
    a = 15 * k
    s = murs(a + 1.3, a + 0.8)
    s += f"\\fill[{VD}!10] (0,0) rectangle ({f(a)},{f(a)});\n"
    s += seg((0, a), (a, a), f"{VD},{GRILLE}") + seg((a, 0), (a, a), f"{VD},{GRILLE}")
    s += noeud(a / 2, a / 2, "$225$ m$^{2}$", LV)
    s += noeud(a + 0.1, a / 2, "$x = 15$ m", LV, "west")
    s += noeud(a / 2, a + 0.1, "$30 - x = 15$ m", LV, "south")
    s += noeud(a / 2 + 0.3, -0.75, "$\\mathcal{A}(x) = x(30 - x) = 225 - (x - 15)^{2}$", LV, "north")
    POINTS["c3"] = {"x": 15, "aire": 15 * 15}
    return fig(s)


FIGURES["c3_enonce"] = c3_enonce()
FIGURES["c3_corrige"] = c3_corrige()


def chevron(a, b, t=0.3, s=0.07):
    """Petite flèche de codage du parallélisme sur [ab]."""
    ux, uy = unit(a, b)
    nx, ny = -uy, ux
    m = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
    p1 = (m[0] - s * ux + s * nx, m[1] - s * uy + s * ny)
    p2 = (m[0] - s * ux - s * nx, m[1] - s * uy - s * ny)
    return f"\\draw[otInk!80,line width=0.6pt] {c(p1)} -- {c(m)} -- {c(p2)};\n"


def panneau(dx, dy, corps, titre):
    return f"\\begin{{scope}}[shift={{({f(dx)},{f(dy)})}}]\n{corps}" + noeud(1.1, -0.5, titre, LV, "north") + "\\end{scope}\n"


def c4_corrige():
    P0, P1, P2 = (0, 0), (2.2, 0), (0, 1.4)
    p1 = poly([P0, P1, P2]) + angle_droit(P0, P1, P2, 0.15)
    p1 += noeud(1.1, -0.07, "$a$", "leg", "north") + noeud(-0.07, 0.7, "$b$", "leg", "east")
    p1 += etiq(P1, P2, "$?$", "leg", -1, 0.1)
    p2 = poly([P0, P1, P2]) + angle_droit(P0, P1, P2, 0.15) + arc_angle(P1, P2, P0, 0.55)
    ang = radians(180 - degrees(atan2(1.4, 2.2)) / 2)
    p2 += noeud(2.2 + 0.85 * cos(ang), 0.85 * sin(ang), "$?$", "leg")
    p2 += noeud(1.1, -0.07, "$a$", "leg", "north") + etiq(P1, P2, "$c$", "leg", -1, 0.1)
    A, B, C = (1.1, 1.6), (0, 0), (2.2, 0)
    D, E = (A[0] + 0.45 * (B[0] - A[0]), A[1] + 0.45 * (B[1] - A[1])), (A[0] + 0.45 * (C[0] - A[0]), A[1] + 0.45 * (C[1] - A[1]))
    p3 = poly([A, B, C]) + seg(D, E) + noeud(1.1, D[1] - 0.06, "$?$", "leg", "north")
    p3 += noeud(1.1, -0.07, "$a$", "leg", "north") + chevron(D, E) + chevron(B, C)
    A4, B4_, C4 = (0.7, 1.5), (0, 0), (2.2, 0)
    p4 = poly([A4, B4_, C4]) + seg(A4, (0.7, 0), CACHE) + angle_droit((0.7, 0), C4, A4, 0.14)
    p4 += noeud(0.78, 0.55, "$h$ ?", "leg", "west") + noeud(1.1, -0.07, "base", "leg", "north")
    s = panneau(0, 0, p1, "Pythagore") + panneau(3.6, 0, p2, "trigonométrie")
    s += panneau(0, -3.0, p3, "Thalès") + panneau(3.6, -3.0, p4, "$h = \\frac{2\\mathcal{A}}{\\text{base}}$")
    return fig(s)


FIGURES["c4_corrige"] = c4_corrige()

C5 = [("$\\tan\\alpha = \\frac{\\text{opposé}}{\\text{adjacent}}$", "définition", True, "vrai"),
      ("$\\cos\\alpha = 0{,}28$\\\\$\\Rightarrow \\sin\\alpha = 0{,}72$", "$\\sin^{2}\\alpha = 0{,}9216$\\\\$\\sin\\alpha = 0{,}96$", False, "faux"),
      ("triangle de côtés\\\\$9$, $40$, $41$ rectangle", "$81 + 1\\,600 = 1\\,681$\\\\$= 41^{2}$", True, "vrai"),
      ("$AB^{2} = 45$\\\\$\\Rightarrow AB = 45$", "$AB = \\sqrt{45}$\\\\$\\approx 6{,}71$", False, "faux"),
      ("cosinus dans\\\\tout triangle", "triangle rectangle\\\\obligatoire", False, "faux")]
POINTS["c5"] = [ok for *_, ok, _m in C5]


def c5_corrige():
    return fig(verdicts(C5, [3.2, 3.4, 1.4], 0.95))


FIGURES["c5_corrige"] = c5_corrige()

# ================================================================ épreuve : la tente
KT = 2.0
TENTE = {"BC": 1.6, "AH": 1.5, "long": 2.4}
DPX, DPY = TENTE["long"] * 0.5 * KT * cos(radians(30)), TENTE["long"] * 0.5 * KT * sin(radians(30))
TA, TB, TC, TH = (0, 1.5 * KT), (-0.8 * KT, 0), (0.8 * KT, 0), (0, 0)
TA2, TB2, TC2 = ((p[0] + DPX, p[1] + DPY) for p in (TA, TB, TC))
POINTS["tente"] = {"A": TA, "B": TB, "C": TC, "A'": TA2, "B'": TB2, "C'": TC2}


def prisme(remplir_face=False, hauteur=True, cotes=True):
    s = ""
    if remplir_face:
        s += remplir([TA, TB, TC], f"{VD}!14")
    s += seg(TB, TB2, CACHE) + seg(TB2, TA2, CACHE) + seg(TB2, TC2, CACHE)
    s += poly([TA, TB, TC]) + seg(TA, TA2) + seg(TA2, TC2) + seg(TC, TC2)
    if hauteur:
        s += seg(TA, TH, FIN) + angle_droit(TH, TC, TA, 0.15)
        s += code_milieu(TB, TH) + code_milieu(TH, TC)
        s += nom(TH, "$H$", "south")
    s += nom(TA, "$A$", "north west") + nom(TB, "$B$", "south west") + nom(TC, "$C$", "south east")
    s += nom(TA2, "$A'$", "north") + nom(TB2, "$B'$", "north west") + nom(TC2, "$C'$", "east")
    if cotes:
        s += cote_h(TB[0], TC[0], -0.62, "$1{,}6$ m")
        s += seg((TB[0], -0.1), (TB[0], -0.72), EXT) + seg((TC[0], -0.1), (TC[0], -0.72), EXT)
        s += seg((TB[0] - 0.1, 0), (-2.25, 0), EXT) + seg((TA[0] - 0.1, TA[1]), (-2.25, TA[1]), EXT)
        s += cote_v(-2.15, 0, TA[1], "$1{,}5$ m")
        s += etiq(TC, TC2, "$2{,}4$ m", "leg", -1, 0.1)
    return s


FIGURES["ex_enonce"] = fig(prisme())


def face(k=2.5, hauteur=True, cotes=True):
    A, B, C, H = (0, 1.5 * k), (-0.8 * k, 0), (0.8 * k, 0), (0, 0)
    s = poly([A, B, C])
    if hauteur:
        s += seg(A, H, FIN) + angle_droit(H, C, A, 0.16)
        s += code_milieu(B, H) + code_milieu(H, C) + nom(H, "$H$", "south")
    s += nom(A, "$A$", "north") + nom(B, "$B$", "south west") + nom(C, "$C$", "south east")
    if cotes:
        s += noeud(0.08, 0.8, "$1{,}5$ m", "leg", "west")
    return s, (A, B, C, H)


def x1_corrige():
    s, (A, B, C, H) = face()
    s += remplir([A, B, H], f"{VD}!12")
    s += seg(A, B, f"{VD},line width=1.6pt")
    s += noeud(B[0] / 2, -0.08, "$0{,}8$ m", "leg", "north")
    s += etiq(B, A, "$AB = 1{,}7$ m", LV, 1, 0.12)
    s += noeud(0, -0.6, "$AB^{2} = 0{,}8^{2} + 1{,}5^{2} = 2{,}89$", LV, "north")
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    s, (A, B, C, H) = face(2.2, cotes=False)
    s = remplir([A, B, C], f"{VD}!12") + s
    s += poly([B, C, (C[0], A[1]), (B[0], A[1])], "otMuted,line width=0.6pt,dash pattern=on 2pt off 1.5pt")
    s += noeud(0.08, 0.7, "$1{,}5$ m", "leg", "west")
    s += noeud(0, -0.45, "$1{,}6$ m", "leg", "north")
    s += noeud(0, -0.95, "aire $= \\frac{1{,}6 \\times 1{,}5}{2} = 1{,}2$ m$^{2}$\\\\(la moitié du rectangle)", LV, "north")
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def x3_corrige():
    s = prisme(remplir_face=True, hauteur=False, cotes=False)
    s += noeud(0.3, 0.25, "$\\mathcal{B} = 1{,}2$ m$^{2}$", LV)
    s += etiq(TC, TC2, "$2{,}4$ m", "leg", -1, 0.1)
    s += noeud(0.9, -0.45, "$V = \\mathcal{B} \\times h = 1{,}2 \\times 2{,}4 = 2{,}88$ m$^{3}$", LV, "north")
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()


def x4_corrige():
    s, (A, B, C, H) = face()
    s += arc_angle(B, C, A, 0.6, f"{VD},line width=1pt")
    ang = radians(25)
    s += noeud(B[0] + 1.25 * cos(ang), 1.25 * sin(ang), "$\\approx 62^{\\circ}$", LV)
    s += noeud(B[0] / 2, -0.08, "$0{,}8$ m", "leg", "north")
    s += noeud(0, -0.6, "$\\tan \\widehat{ABH} = \\frac{1{,}5}{0{,}8} = 1{,}875$\\\\$\\widehat{ABH} \\approx 61{,}9^{\\circ}$", LV, "north")
    POINTS["x4"] = degrees(atan(1.5 / 0.8))
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()

K5 = 3.0
_uAB = (0.8 / 1.7, 1.5 / 1.7)
_tk = 0.8 * _uAB[0]
X5K = (-0.8 + _tk * _uAB[0], _tk * _uAB[1])
POINTS["x5"] = {"K": X5K, "HK": hypot(*X5K)}


def x5_corrige():
    k = K5
    A, B, H, K = (0, 1.5 * k), (-0.8 * k, 0), (0, 0), (X5K[0] * k, X5K[1] * k)
    s = poly([A, B, H])
    s += angle_droit(H, B, A, 0.17)
    s += seg(H, K, f"{VD},line width=1.5pt")
    s += angle_droit(K, A, H, 0.15, f"{VD},line width=0.7pt")
    s += nom(A, "$A$", "north") + nom(B, "$B$", "south west") + nom(H, "$H$", "south east")
    s += pt(K, "$K$", "north west", VD, st=LV)
    s += noeud(B[0] / 2, -0.08, "$0{,}8$ m", "leg", "north")
    s += noeud(0.08, A[1] / 2, "$1{,}5$ m", "leg", "west")
    s += etiq(B, A, "$1{,}7$ m", "leg", 1, 0.12, 0.62)
    s += noeud(-0.75, 1.0, "$\\approx 0{,}71$", LV)
    s += noeud(-0.4, -0.6, "aire $= \\frac{0{,}8 \\times 1{,}5}{2} = 0{,}6 = \\frac{1{,}7 \\times HK}{2}$\\\\"
               "$HK = \\frac{1{,}2}{1{,}7} = \\frac{12}{17} \\approx 0{,}71$ m", LV, "north")
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()


def x6_corrige():
    k = 2.5
    s, (A, B, C, H) = face(k, cotes=False)
    yb = 0.9 * k
    r = (1.5 - 0.9) / 1.5
    D, E, M = (B[0] * r, yb), (C[0] * r, yb), (0, yb)
    POINTS["x6"] = {"DE": (E[0] - D[0]) / k, "D": D, "E": E}
    s += seg(D, E, f"{VD},line width=1.6pt")
    s += pt(D, "$D$", "north west", VD, st=LV) + pt(E, "$E$", "east", VD, st=LV)
    s += nom(M, "$M$", "north east")
    s += seg((B[0] - 0.1, 0), (-2.65, 0), EXT) + seg((D[0] - 0.12, yb), (-2.65, yb), EXT)
    s += seg((A[0] - 0.1, A[1]), (-2.65, A[1]), EXT)
    s += cote_v(-2.55, 0, yb, "$0{,}9$ m")
    s += cote_v(-2.55, yb, A[1], "$0{,}6$ m", LV)
    s += noeud(0, -0.45, "$1{,}6$ m", "leg", "north")
    s += noeud(-0.4, -0.95, "$\\frac{DE}{BC} = \\frac{AM}{AH} = \\frac{0{,}6}{1{,}5} = 0{,}4$\\\\$DE = 0{,}4 \\times 1{,}6 = 0{,}64$ m",
               LV, "north")
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()


def x7_corrige():
    k = 2.5
    s, (A, B, C, H) = face(k, hauteur=False, cotes=False)
    h, l = 0.75 * k, 0.8 * k
    P, Q, R, S = (-l / 2, 0), (l / 2, 0), (l / 2, h), (-l / 2, h)
    POINTS["x7"] = {"S_sur_AB": abs(S[1] - (S[0] - B[0]) * (A[1] / -B[0])), "aire": 0.75 * 0.8}
    s = remplir([P, Q, R, S], f"{VD}!14") + s
    s += poly([P, Q, R, S], f"{VD},line width=1.3pt")
    s += nom(P, "$P$", "south") + nom(Q, "$Q$", "south") + nom(R, "$R$", "east") + nom(S, "$S$", "north west")
    s += noeud(0, h / 2, "$0{,}6$ m$^{2}$", LV)
    s += noeud(0, h + 0.07, "$0{,}8$ m", LV, "south")
    s += seg((B[0] - 0.1, 0), (-2.65, 0), EXT) + seg((S[0] - 0.12, h), (-2.65, h), EXT)
    s += cote_v(-2.55, 0, h, "$x = 0{,}75$ m", LV)
    s += noeud(0, -0.45, "$\\mathcal{A}(x) = 0{,}6 - \\frac{16}{15}(x - 0{,}75)^{2} \\leq 0{,}6$", LV, "north")
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()

X8 = [("toile : $8{,}16$ m$^{2}$", "$2 \\times 1{,}7 \\times 2{,}4$", True, "vrai"),
      ("$ABC$ rectangle\\\\en $A$", "$AB^{2} + AC^{2} = 5{,}78$\\\\$\\neq BC^{2} = 2{,}56$", False, "faux"),
      ("$\\widehat{BAC} \\approx 56^{\\circ}$", "$2 \\times 28{,}1^{\\circ}$", True, "vrai"),
      ("maquette :\\\\$1{,}44$ m$^{3}$", "$2{,}88 \\div 8 = 0{,}36$", False, "faux"),
      ("sol : $3{,}84$ m$^{2}$", "$1{,}6 \\times 2{,}4$", True, "vrai")]
POINTS["x8"] = [ok for *_, ok, _m in X8]


def x8_corrige():
    return fig(verdicts(X8, [3.1, 3.3, 1.4], 0.95))


FIGURES["x8_corrige"] = x8_corrige()
