# -*- coding: utf-8 -*-
r"""Figures du quiz « Manipuler les vecteurs du plan » (mathématiques Seconde, notion 168).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Vecteurs tracés à l'échelle sur quadrillage (1 carreau = 1 unité), parallélogrammes et triangles construits à
partir de coordonnées calculées ici (sommets, milieux, quatrième sommet), constructions bout à bout, repères du
trajet du drone, tableaux de contrôle. Valeurs exportées dans POINTS et contrôlées par verif_quiz.py. Énoncés sans
vert ni réponse ; corrigés complétés en vert foncé ; étiquettes sur fond blanc, jamais sur un trait.
"""
from math import hypot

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
W = ",fill=white"


def f(v):
    return f"{v:.3f}"


def fig(corps):
    return "\\begin{tikzpicture}\n" + corps + "\\end{tikzpicture}\n"


def noeud(x, y, t, st="cel", ancre="center"):
    return f"\\node[{st},anchor={ancre}] at ({f(x)},{f(y)}) {{{t}}};\n"


def grille(x0, x1, y0, y1, k):
    s = ""
    for x in range(x0, x1 + 1):
        s += f"\\draw[otRule,line width=0.35pt] ({f(x * k)},{f(y0 * k)}) -- ({f(x * k)},{f(y1 * k)});\n"
    for y in range(y0, y1 + 1):
        s += f"\\draw[otRule,line width=0.35pt] ({f(x0 * k)},{f(y * k)}) -- ({f(x1 * k)},{f(y * k)});\n"
    return s


def axes(x0, x1, y0, y1, k, o="so", ux=True, uy=True):
    s = f"\\draw[otInk!75,line width=0.6pt,-{{Stealth[length=1.6mm]}}] ({f(x0 * k)},0) -- ({f(x1 * k + 0.25)},0);\n"
    s += f"\\draw[otInk!75,line width=0.6pt,-{{Stealth[length=1.6mm]}}] (0,{f(y0 * k)}) -- (0,{f(y1 * k + 0.25)});\n"
    if o == "so":
        s += noeud(-0.06, -0.06, "$O$", "legG" + W, "north east")
    elif o == "se":
        s += noeud(0.06, -0.06, "$O$", "legG" + W, "north west")
    if ux:
        s += noeud(k, -0.08, "$1$", "legG" + W, "north")
    if uy:
        s += noeud(-0.08, k, "$1$", "legG" + W, "east")
    return s


def vec(a, b, k, coul=BL, ep=1.3, pointille=False):
    st = f"{coul},line width={ep}pt,{FLECHE}" + (",dash pattern=on 3pt off 2pt" if pointille else "")
    return f"\\draw[{st}] ({f(a[0] * k)},{f(a[1] * k)}) -- ({f(b[0] * k)},{f(b[1] * k)});\n"


def seg(a, b, k, st="otInk!80,line width=0.9pt"):
    return f"\\draw[{st}] ({f(a[0] * k)},{f(a[1] * k)}) -- ({f(b[0] * k)},{f(b[1] * k)});\n"


def ancre(nx, ny):
    h = "west" if nx > 0.38 else ("east" if nx < -0.38 else "")
    v = "south" if ny > 0.38 else ("north" if ny < -0.38 else "")
    return (v + " " + h).strip() or "center"


def etiq(a, b, k, t, st, cote=1, d=0.12, t_pos=0.5):
    """Étiquette d'un segment [ab] : du côté gauche (cote=1) ou droit (cote=-1) du sens a → b."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = hypot(dx, dy)
    nx, ny = -dy / L * cote, dx / L * cote
    mx, my = (a[0] + t_pos * dx) * k, (a[1] + t_pos * dy) * k
    return noeud(mx + d * nx, my + d * ny, t, st, ancre(nx, ny))


def pt(p, k, nom, ancre_="south", coul="otInk", r=0.06, st=None, d=0.08):
    s = f"\\fill[{coul}] ({f(p[0] * k)},{f(p[1] * k)}) circle ({r});\n"
    if nom:
        dirs = {"north": (0, 1), "south": (0, -1), "east": (1, 0), "west": (-1, 0), "north east": (0.7, 0.7),
                "north west": (-0.7, 0.7), "south east": (0.7, -0.7), "south west": (-0.7, -0.7)}
        ux, uy = dirs[ancre_]
        oppose = {"north": "south", "south": "north", "east": "west", "west": "east", "north east": "south west",
                  "north west": "south east", "south east": "north west", "south west": "north east"}[ancre_]
        s += noeud(p[0] * k + d * ux, p[1] * k + d * uy, nom, st or ("leg" + W), oppose)
    return s


def milieu(a, b):
    return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)


def plus(a, u, c=1):
    return (a[0] + c * u[0], a[1] + c * u[1])


def moins(b, a):
    return (b[0] - a[0], b[1] - a[1])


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


# ================================================================ quiz 1
K1 = 0.5
A1 = {"u": ((0, 6), (3, 8)), "a": ((4, 6), (7, 8)), "b": ((11, 8), (8, 6)), "c": ((0, 0), (6, 4)),
      "d": ((8, 1), (10, 4))}
COTE1 = {"u": 1, "a": 1, "b": -1, "c": -1, "d": 1}
POINTS["a1"] = {n: moins(b, a) for n, (a, b) in A1.items()}


def a1(corrige=False):
    s = grille(0, 11, -1, 9, K1)
    for n, (a, b) in A1.items():
        if not corrige:
            coul, ep = (BL, 1.4) if n == "u" else ("otInk!85", 1.2)
        else:
            coul, ep = {"u": (BL, 1.4), "a": (VD, 1.6)}.get(n, (GR, 1.1))
        s += vec(a, b, K1, coul, ep)
        st = "leg" + W if not corrige else {"u": "leg,text=otNavy" + W, "a": LV + W}.get(n, "legG" + W)
        s += etiq(a, b, K1, f"$\\vec{{{n}}}$", st, COTE1[n], d=0.1)
    if corrige:
        for (a, b) in (A1["u"], A1["a"]):
            c = (b[0], a[1])
            s += seg(a, c, K1, f"{OR},line width=0.8pt,dash pattern=on 2pt off 1.5pt")
            s += seg(c, b, K1, f"{OR},line width=0.8pt,dash pattern=on 2pt off 1.5pt")
            s += noeud((a[0] + c[0]) / 2 * K1, a[1] * K1 - 0.05, "$3$", LO + W, "north")
            s += noeud(c[0] * K1 + 0.05, (c[1] + b[1]) / 2 * K1, "$2$", LO + W, "west")
        s += noeud(0, -K1 - 0.25, "$\\vec{u}\\,(3\\,;2)$ et $\\vec{a}\\,(3\\,;2)$ : vecteurs égaux",
                   LV, "north west")
        s += noeud(0, -K1 - 0.72, "$\\vec{b} = -\\vec{u}$ ; $\\vec{c} = 2\\vec{u}$ ; $\\vec{d}$ : autre direction",
                   LO, "north west")
    return fig(s)


FIGURES["a1_enonce"] = a1()
FIGURES["a1_corrige"] = a1(True)

A2 = {"R": (0, 0), "S": (4, 0.6), "T": (5.2, 2.6), "U": (1.2, 2)}
POINTS["a2"] = dict(A2)


def a2_corrige():
    R, S, T, U = (A2[c] for c in "RSTU")
    I = milieu(R, T)
    s = seg(R, T, 1, f"{GR},line width=0.6pt,dash pattern=on 3pt off 2pt")
    s += seg(S, U, 1, f"{GR},line width=0.6pt,dash pattern=on 3pt off 2pt")
    s += seg(S, T, 1) + seg(U, R, 1)
    s += vec(R, S, 1, VD, 1.6) + vec(U, T, 1, VD, 1.6)
    s += etiq(R, S, 1, "$\\overrightarrow{RS}$", LV, -1, 0.1)
    s += etiq(U, T, 1, "$\\overrightarrow{UT}$", LV, 1, 0.1)
    s += pt(R, 1, "$R$", "south west") + pt(S, 1, "$S$", "south east")
    s += pt(T, 1, "$T$", "north east") + pt(U, 1, "$U$", "north west")
    s += pt(I, 1, "$I$", "north", OR, 0.07, LO, 0.1)
    s += noeud(-0.3, -0.75, "$I$ : milieu commun de $[RT]$ et $[SU]$", LO, "north west")
    s += noeud(-0.3, -1.2, "$RSTU$ parallélogramme, donc $\\overrightarrow{RS} = \\overrightarrow{UT}$", LV, "north west")
    POINTS["a2_I"] = (I, milieu(S, U))
    return fig(s)


FIGURES["a2_corrige"] = a2_corrige()

A3 = {"A": (0, 0), "B": (3.6, -0.8), "C": (1.4, 2.2)}


def a3_corrige():
    A, B, C = (A3[c] for c in "ABC")
    D = plus(B, moins(C, A))
    I = milieu(B, C)
    s = seg(B, D, 1, f"{GR},line width=0.6pt,dash pattern=on 3pt off 2pt")
    s += seg(C, D, 1, f"{GR},line width=0.6pt,dash pattern=on 3pt off 2pt")
    s += seg(B, C, 1)
    s += vec(A, D, 1, VD, 1.6)
    s += vec(A, B, 1, BL, 1.4) + vec(A, C, 1, BL, 1.4)
    s += etiq(A, B, 1, "$\\overrightarrow{AB}$", "leg,text=otNavy", -1, 0.1)
    s += etiq(A, C, 1, "$\\overrightarrow{AC}$", "leg,text=otNavy", 1, 0.1)
    s += pt(A, 1, "$A$", "west") + pt(B, 1, "$B$", "south") + pt(C, 1, "$C$", "north") + pt(D, 1, "$D$", "east")
    s += f"\\fill[{OR}] ({f(I[0])},{f(I[1])}) circle (0.07);\n"
    s += noeud(I[0] + 0.33, I[1] - 0.12, "$I$", LO)
    s += noeud(-0.3, -1.25, "$ABDC$ parallélogramme de centre $I$", "legG", "north west")
    s += noeud(-0.3, -1.7, "$\\overrightarrow{AB} + \\overrightarrow{AC} = \\overrightarrow{AD} = 2\\overrightarrow{AI}$",
               LV, "north west")
    POINTS["a3"] = {"D": D, "I": I, "AD_sur_AI": hypot(*moins(D, A)) / hypot(*moins(I, A))}
    return fig(s)


FIGURES["a3_corrige"] = a3_corrige()

A4 = {"E": (0, 0), "F": (4, 0.4), "G": (2.2, 2.6)}
POINTS["a4"] = dict(A4)


def a4_corrige():
    E, F, G = (A4[c] for c in "EFG")
    s = vec(E, G, 1, VD, 1.6)
    s += vec(E, F, 1, BL, 1.4) + vec(F, G, 1, BL, 1.4)
    s += etiq(E, F, 1, "$\\overrightarrow{EF}$", "leg,text=otNavy", -1, 0.1)
    s += etiq(F, G, 1, "$\\overrightarrow{FG}$", "leg,text=otNavy", -1, 0.1)
    s += etiq(E, G, 1, "$\\overrightarrow{EG}$", LV, 1, 0.1)
    s += pt(E, 1, "$E$", "south west") + pt(F, 1, "$F$", "east") + pt(G, 1, "$G$", "north")
    s += noeud(-0.4, -0.65, "bout à bout : $\\overrightarrow{EF} + \\overrightarrow{FG} = \\overrightarrow{EG}$", LV, "north west")
    s += noeud(-0.4, -1.1, "tour $G \\to E \\to F \\to G$ : $\\overrightarrow{GE} + \\overrightarrow{EF} + \\overrightarrow{FG} = \\vec{0}$",
               LO, "north west")
    return fig(s)


FIGURES["a4_corrige"] = a4_corrige()

A5 = {"K": (0, 0), "L": (4.4, 0), "M": (5.6, 2.4), "N": (1.2, 2.4)}
POINTS["a5"] = dict(A5)


def a5(corrige=False):
    K, L, M, N = (A5[c] for c in "KLMN")
    O = milieu(K, M)
    s = ""
    if not corrige:
        s += seg(K, M, 1, f"{GR},line width=0.6pt,dash pattern=on 3pt off 2pt")
        s += seg(L, N, 1, f"{GR},line width=0.6pt,dash pattern=on 3pt off 2pt")
        s += seg(K, L, 1) + seg(L, M, 1) + seg(M, N, 1) + seg(N, K, 1)
    else:
        s += vec(L, N, 1, OR, 1.1, True)
        s += seg(L, M, 1)
        s += vec(K, M, 1, VD, 1.4)
        s += vec(K, L, 1, VD, 1.6) + vec(N, M, 1, VD, 1.6) + vec(K, N, 1, BL, 1.4)
    s += pt(K, 1, "$K$", "south west") + pt(L, 1, "$L$", "south east")
    s += pt(M, 1, "$M$", "north east") + pt(N, 1, "$N$", "north west")
    s += pt(O, 1, "$O$", "north", "otInk", 0.06, "leg" + W, 0.12)
    if corrige:
        s += noeud(-0.3, -0.6, "$\\overrightarrow{KL} = \\overrightarrow{NM}$ ; $\\overrightarrow{KL} + \\overrightarrow{KN} = \\overrightarrow{KM}$ ;"
                   " $O$ milieu de $[KM]$", LV, "north west")
        s += noeud(-0.3, -1.05, "$\\overrightarrow{LK} + \\overrightarrow{LM} = \\overrightarrow{LN}$, et non $\\overrightarrow{KM}$",
                   LO, "north west")
    return fig(s)


FIGURES["a5_enonce"] = a5()
FIGURES["a5_corrige"] = a5(True)


# ================================================================ quiz 2
def b1_corrige():
    k = 0.85
    s = f"\\draw[otInk!80,line width=0.7pt] ({f(-3.7 * k)},0) -- ({f(4.7 * k)},0);\n"
    for v in range(-3, 5):
        s += f"\\draw[otInk!70,line width=0.5pt] ({f(v * k)},-0.07) -- ({f(v * k)},0.07);\n"
    s += vec((0, 0.42), (4, 0.42), k, BL, 1.4)
    s += vec((0, 0.42), (-3, 0.42), k, VD, 1.6)
    s += noeud(2 * k, 0.5, "$\\overrightarrow{AB}$", "leg,text=otNavy", "south")
    s += noeud(-1.5 * k, 0.5, "$\\overrightarrow{AM} = -\\frac{3}{4}\\overrightarrow{AB}$", LV, "south")
    s += pt((-3, 0), k, "$M$", "south", VD, 0.07) + pt((0, 0), k, "$A$", "south") + pt((4, 0), k, "$B$", "south")
    s += noeud(-3.7 * k, -0.6, "une graduation $= \\frac{1}{4}AB$ : $AM = \\frac{3}{4}AB$, du côté opposé à $B$", LV, "north west")
    POINTS["b1"] = {"A": 0, "B": 4, "M": -3}
    return fig(s)


FIGURES["b1_corrige"] = b1_corrige()


def b2_corrige():
    s = vec((0, 1), (4, 1), 1, BL, 1.4)
    s += noeud(1.5, 1.14, "$\\vec{u}$", "leg,text=otNavy", "south")
    s += vec((3, 0), (1, 0), 1, VD, 1.6)
    s += noeud(2, -0.08, "$\\vec{v} = -\\frac{1}{2}\\vec{u}$", LV, "north")
    for x in range(1, 4):
        s += f"\\draw[otInk!50,line width=0.4pt] ({x},0.92) -- ({x},1.08);\n"
    s += noeud(-0.2, -0.75, "même direction, sens contraire ; $\\|\\vec{v}\\| = \\frac{1}{2}\\|\\vec{u}\\|$", LV, "north west")
    POINTS["b2"] = (4, 2)
    return fig(s)


FIGURES["b2_corrige"] = b2_corrige()


def b3_corrige():
    k = 0.55
    u, v = (2, 1), (-1, 3)
    s = grille(-1, 9, -4, 4, k)
    O = (0, 0)
    chaine = [O]
    for _ in range(3):
        chaine.append(plus(chaine[-1], u))
    for _ in range(2):
        chaine.append(plus(chaine[-1], v, -1))
    w = chaine[-1]
    s += vec(O, w, k, VD, 1.6)
    for i in range(3):
        s += vec(chaine[i], chaine[i + 1], k, BL, 1.3)
    for i in range(3, 5):
        s += vec(chaine[i], chaine[i + 1], k, OR, 1.3)
    s += pt(O, k, "$O$", "west")
    s += etiq(O, chaine[3], k, "$3\\vec{u}$", "leg,text=otNavy" + W, 1, 0.12)
    s += etiq(chaine[3], w, k, "$-2\\vec{v}$", LO + W, 1, 0.12, 0.25)
    s += etiq(O, w, k, "$\\vec{w}$", LV + W, -1, 0.12)
    s += noeud(-1 * k, -4 * k - 0.15, "$\\vec{w} = 3\\vec{u} - 2\\vec{v}$ : $a = 3$ et $b = -2$", LV, "north west")
    POINTS["b3"] = {"chaine": chaine, "w": w}
    return fig(s)


FIGURES["b3_corrige"] = b3_corrige()


def b4_corrige():
    k = 0.36
    P, Q = (-3, 5), (2, -7)
    Kc = (Q[0], P[1])
    I = milieu(P, Q)
    s = grille(-4, 3, -8, 6, k)
    s += seg(P, Kc, k, f"{OR},line width=0.9pt") + seg(Kc, Q, k, f"{OR},line width=0.9pt")
    s += f"\\draw[{OR},line width=0.5pt] ({f(Kc[0] * k - 0.18)},{f(Kc[1] * k)}) -- ({f(Kc[0] * k - 0.18)},{f(Kc[1] * k - 0.18)}) -- ({f(Kc[0] * k)},{f(Kc[1] * k - 0.18)});\n"
    s += seg(P, Q, k, f"{VD},line width=1.5pt")
    s += noeud((P[0] + Kc[0]) / 2 * k, P[1] * k + 0.06, "$5$", LO + W, "south")
    s += noeud(Kc[0] * k + 0.06, (Kc[1] + Q[1]) / 2 * k, "$12$", LO + W, "west")
    s += etiq(P, Q, k, "$PQ = 13$", LV + W, -1, 0.14, 0.7)
    s += pt(P, k, "$P$", "north west") + pt(Q, k, "$Q$", "south")
    s += pt(I, k, "$I$", "east", OR, 0.07, LO + W, 0.1)
    s += noeud(-4 * k, -8 * k - 0.15, "$PQ = \\sqrt{25 + 144} = 13$", LV, "north west")
    s += noeud(-4 * k, -8 * k - 0.6, "$I(-0{,}5\\,;-1)$ : $IP = 6{,}5$", LO, "north west")
    POINTS["b4"] = {"P": P, "Q": Q, "I": I, "PQ": hypot(*moins(Q, P)), "IP": hypot(*moins(P, I))}
    return fig(s)


FIGURES["b4_corrige"] = b4_corrige()


def b5_corrige():
    k = 0.6
    O, u, v = (0, 0), (6, -1), (-2, 3)
    S = plus(u, v)
    s = grille(-3, 7, -2, 4, k)
    s += seg(u, S, k, f"{GR},line width=0.6pt,dash pattern=on 3pt off 2pt")
    s += seg(v, S, k, f"{GR},line width=0.6pt,dash pattern=on 3pt off 2pt")
    s += vec(O, S, k, VD, 1.6)
    s += vec(O, u, k, BL, 1.4) + vec(O, v, k, BL, 1.4)
    s += etiq(O, u, k, "$\\vec{u}$", "leg,text=otNavy" + W, -1, 0.1)
    s += etiq(O, v, k, "$\\vec{v}$", "leg,text=otNavy" + W, 1, 0.1)
    s += pt(S, k, "$\\vec{u} + \\vec{v}\\,(4\\,;2)$", "north east", VD, 0.06, LV + W, 0.06)
    s += pt(O, k, "$O$", "south west")
    s += noeud(-3 * k, -2 * k - 0.15, "$\\|\\vec{u} + \\vec{v}\\| = \\sqrt{20} \\approx 4{,}47$", LV, "north west")
    s += noeud(-3 * k, -2 * k - 0.6, "$\\|\\vec{u}\\| + \\|\\vec{v}\\| = \\sqrt{37} + \\sqrt{13} \\approx 9{,}69$", LO, "north west")
    POINTS["b5"] = {"S": S}
    return fig(s)


FIGURES["b5_corrige"] = b5_corrige()


# ================================================================ quiz 3
def c1_corrige():
    s = noeud(0, 1.55, "$\\vec{u}$", "leg,text=otNavy") + noeud(1.1, 1.55, "$\\vec{v}$", "leg,text=otNavy")
    s += noeud(0, 0.9, "$5$") + noeud(1.1, 0.9, "$3$") + noeud(0, 0, "$-2$") + noeud(1.1, 0, "$4$")
    s += f"\\draw[otInk!80,line width=0.7pt] (-0.42,-0.3) -- (-0.42,1.2);\n"
    s += f"\\draw[otInk!80,line width=0.7pt] (1.52,-0.3) -- (1.52,1.2);\n"
    s += f"\\draw[{VD},line width=1pt] (0.24,0.7) -- (0.86,0.2);\n"
    s += f"\\draw[{OR},line width=1pt] (0.86,0.7) -- (0.24,0.2);\n"
    s += noeud(2.1, 1.0, "$5 \\times 4 = 20$", LV, "west")
    s += noeud(2.1, 0.45, "$3 \\times (-2) = -6$", LO, "west")
    s += noeud(2.1, -0.15, "$\\det(\\vec{u}, \\vec{v}) = 20 - (-6) = 26$", LV, "west")
    POINTS["c1"] = 5 * 4 - 3 * (-2)
    return fig(s)


FIGURES["c1_corrige"] = c1_corrige()


def c2_corrige():
    k = 0.48
    R, S, T = (-2, -1), (1, 1), (8, 6)
    yl = lambda x: R[1] + (S[1] - R[1]) / (S[0] - R[0]) * (x - R[0])  # noqa: E731
    s = grille(-3, 9, -2, 7, k) + axes(-3, 9, -2, 7, k)
    s += seg((-3, yl(-3)), (9, yl(9)), k, f"{BL},line width=1pt,dash pattern=on 4pt off 2pt")
    s += pt(R, k, "$R$", "south east", BL, 0.07) + pt(S, k, "$S$", "north west", BL, 0.07)
    s += pt(T, k, "$T$", "north west", OR, 0.08, LO + W)
    s += noeud(9 * k + 0.05, yl(9) * k, "$(RS)$", "leg,text=otNavy", "west")
    s += noeud(-3 * k, -2 * k - 0.15, "$\\det(\\overrightarrow{RS}, \\overrightarrow{RT}) = 21 - 20 = 1 \\neq 0$ : non alignés", LV, "north west")
    s += noeud(-3 * k, -2 * k - 0.6, "en $x = 8$, la droite passe à $y = \\frac{17}{3} \\approx 5{,}67$, sous $T$", LO, "north west")
    POINTS["c2"] = {"y8": yl(8), "R": R, "S": S, "T": T}
    return fig(s)


FIGURES["c2_corrige"] = c2_corrige()


def c3_corrige():
    k = 0.45
    s = grille(0, 5, 0, 7, k)
    u0, u1 = (0, 0), (4, 6)
    v0, v1 = (2, 0), (4, 3)
    s += vec(u0, u1, k, VD, 1.6) + vec(v0, v1, k, BL, 1.4)
    s += etiq(u0, u1, k, "$\\vec{u}\\,(4\\,;6)$", LV + W, 1, 0.1)
    s += etiq(v0, v1, k, "$\\vec{v}\\,(2\\,;3)$", "leg,text=otNavy" + W, -1, 0.1)
    s += noeud(0, -0.15, "$3m - 12 = 0$ : $m = 4$ et $\\vec{u} = 2\\vec{v}$", LV, "north west")
    POINTS["c3"] = (moins(u1, u0), moins(v1, v0))
    return fig(s)


FIGURES["c3_corrige"] = c3_corrige()

C4 = [((4, -6), (-2, 3)), ((1, 2), (3, 6)), ((2, 1), (-1, 2)), ((0, 0), (5, -2))]
POINTS["c4"] = [u[0] * v[1] - v[0] * u[1] for u, v in C4]


def c4_corrige():
    lignes = [["couple", "déterminant", "conclusion"],
              ["$(4\\,;-6)$, $(-2\\,;3)$", "$12 - 12 = 0$", "$\\vec{v} = -\\frac{1}{2}\\vec{u}$ :\\\\sens contraires"],
              ["$(1\\,;2)$, $(3\\,;6)$", "$6 - 6 = 0$", "$\\vec{v} = 3\\vec{u}$ :\\\\même sens"],
              ["$(2\\,;1)$, $(-1\\,;2)$", "$4 + 1 = 5$", "non colinéaires"],
              ["$\\vec{0}$, $(5\\,;-2)$", "$0 - 0 = 0$", "$\\vec{0} = 0 \\times \\vec{v}$ :\\\\colinéaires"]]
    styles = {(i, 2): CV for i in (1, 2, 4)}
    styles[(3, 2)] = f"cel,text={OR}"
    styles[(3, 1)] = f"cel,text={OR}"
    return fig(tableau(0, 0, [2.6, 2.4, 2.9], 0.95, lignes, styles, {(3, 2): "otOrange!12"}))


FIGURES["c4_corrige"] = c4_corrige()

C5 = [("colinéaires\\\\$\\Rightarrow$ alignés", "propriété du cours", True, "vraie"),
      ("$\\det = 0$\\\\$\\Rightarrow$ distinctes", "parallèles\\\\ou confondues", False, "fausse"),
      ("$\\overrightarrow{AB}\\,(x_A - x_B\\,;\\dots)$", "c'est $\\overrightarrow{BA}$", False, "fausse"),
      ("même norme\\\\$\\Rightarrow$ égaux", "$(3\\,;4)$ et $(5\\,;0)$", False, "fausse"),
      ("$\\overrightarrow{AB} = \\overrightarrow{DC}$", "parallélogramme\\\\$ABCD$", True, "vraie")]
POINTS["c5"] = [ok for *_, ok, _m in C5]


def c5_corrige():
    return fig(verdicts(C5, [2.9, 3.2, 1.5], 1.0))


FIGURES["c5_corrige"] = c5_corrige()

# ================================================================ épreuve : le drone
KD = 0.42
DR = {"E": (-2, 1), "L": (4, 9), "B": (10, 1)}
E, L, B = DR["E"], DR["L"], DR["B"]
D = plus(B, moins(L, E), -1)
Mq = plus(E, moins(L, E), 0.75)
Qp = (7, 13)
Rr, Ss = (2, -1), (-1, -5)
POINTS["drone"] = {"E": E, "L": L, "B": B, "D": D, "M": Mq, "Q": Qp, "R": Rr, "S": Ss}


def base_drone(x0=-3, x1=11, y0=-1, y1=10, k=KD, trajet=True):
    s = grille(x0, x1, y0, y1, k) + axes(x0, x1, y0, y1, k, uy=False)
    if trajet:
        s += vec(E, L, k, BL, 1.1) + vec(L, B, k, BL, 1.1)
    return s


def points_drone(k=KD, avec=("E", "L", "B")):
    pos = {"E": "west", "L": "north", "B": "east"}
    return "".join(pt(DR[n], k, f"${n}$", pos[n], BL, 0.07) for n in avec)


FIGURES["ex_enonce"] = fig(base_drone() + points_drone())


def x1_corrige():
    k = KD
    s = base_drone(trajet=False)
    s += vec(L, B, k, GR, 0.9)
    c = (L[0], E[1])
    s += seg(E, c, k, f"{OR},line width=0.8pt,dash pattern=on 2pt off 1.5pt")
    s += seg(c, L, k, f"{OR},line width=0.8pt,dash pattern=on 2pt off 1.5pt")
    s += vec(E, L, k, VD, 1.6)
    s += noeud((E[0] + c[0]) / 2 * k, E[1] * k - 0.06, "$6$", LO + W, "north")
    s += noeud(c[0] * k + 0.06, 3 * k, "$8$", LO + W, "west")
    s += points_drone()
    s += noeud(-3 * k, -1 * k - 0.15, "$\\overrightarrow{EL}\\,(4 - (-2)\\,;\\,9 - 1) = (6\\,;8)$", LV, "north west")
    return fig(s)


FIGURES["x1_corrige"] = x1_corrige()


def x2_corrige():
    k = KD
    s = grille(-3, 5, -1, 10, k) + axes(-3, 5, -1, 10, k, uy=False)
    c = (L[0], E[1])
    s += seg(E, c, k, f"{OR},line width=0.9pt") + seg(c, L, k, f"{OR},line width=0.9pt")
    s += f"\\draw[{OR},line width=0.5pt] ({f(c[0] * k - 0.18)},{f(c[1] * k)}) -- ({f(c[0] * k - 0.18)},{f(c[1] * k + 0.18)}) -- ({f(c[0] * k)},{f(c[1] * k + 0.18)});\n"
    s += seg(E, L, k, f"{VD},line width=1.6pt")
    s += noeud((E[0] + c[0]) / 2 * k, E[1] * k - 0.06, "$6$", LO + W, "north")
    s += noeud(c[0] * k + 0.06, 5 * k, "$8$", LO + W, "west")
    s += etiq(E, L, k, "$10$", LV + W, -1, 0.12)
    s += pt(E, k, "$E$", "west", BL, 0.07) + pt(L, k, "$L$", "north", BL, 0.07)
    s += noeud(-3 * k, -1 * k - 0.15, "$EL = \\sqrt{6^{2} + 8^{2}} = \\sqrt{100} = 10$ km", LV, "north west")
    return fig(s)


FIGURES["x2_corrige"] = x2_corrige()


def x3_corrige():
    k = KD
    s = base_drone(trajet=False)
    s += vec(E, L, k, BL, 1.2) + vec(L, B, k, BL, 1.2)
    s += etiq(E, L, k, "$10$", "leg,text=otNavy" + W, -1, 0.12)
    s += etiq(L, B, k, "$10$", "leg,text=otNavy" + W, 1, 0.12)
    s += vec(E, B, k, VD, 1.6)
    s += noeud(4 * k, E[1] * k - 0.08, "$EB = 12$", LV + W, "north")
    s += points_drone()
    s += noeud(-3 * k, -1 * k - 0.15, "$\\overrightarrow{EL} + \\overrightarrow{LB} = \\overrightarrow{EB}\\,(12\\,;0)$ : $EB = 12$ km",
               LV, "north west")
    s += noeud(-3 * k, -1 * k - 0.6, "trajet $E \\to L \\to B$ : $10 + 10 = 20$ km", LO, "north west")
    return fig(s)


FIGURES["x3_corrige"] = x3_corrige()


def x4_corrige():
    k = 0.34
    s = grille(-3, 11, -8, 10, k) + axes(-3, 11, -8, 10, k, o="se", ux=False, uy=False)
    Iq = milieu(E, B)
    s += seg(E, B, k, f"{GR},line width=0.6pt,dash pattern=on 3pt off 2pt")
    s += seg(L, D, k, f"{GR},line width=0.6pt,dash pattern=on 3pt off 2pt")
    s += seg(L, B, k) + seg(E, D, k)
    s += vec(E, L, k, VD, 1.6) + vec(D, B, k, VD, 1.6)
    s += points_drone(k)
    s += pt(D, k, "$D(4\\,;-7)$", "east", VD, 0.07, LV + W)
    s += pt(Iq, k, "$(4\\,;1)$", "north east", OR, 0.06, LO + W, 0.06)
    s += noeud(-3 * k, -8 * k - 0.15, "$\\overrightarrow{EL} = \\overrightarrow{DB}$ : $ELBD$ parallélogramme", LV, "north west")
    s += noeud(-3 * k, -8 * k - 0.6, "diagonales $[EB]$ et $[LD]$ : même milieu $(4\\,;1)$", LO, "north west")
    POINTS["x4"] = (Iq, milieu(L, D))
    return fig(s)


FIGURES["x4_corrige"] = x4_corrige()


def x5_corrige():
    k = KD
    s = grille(-3, 5, -1, 10, k) + axes(-3, 5, -1, 10, k, uy=False)
    s += vec(E, L, k, BL, 1.1)
    for t in (0.25, 0.5):
        p = plus(E, moins(L, E), t)
        s += pt(p, k, None, coul=BL, r=0.045)
    s += vec(E, Mq, k, VD, 1.7)
    s += pt(E, k, "$E$", "west", BL, 0.07) + pt(L, k, "$L$", "north", BL, 0.07)
    s += pt(Mq, k, "$M(2{,}5\\,;7)$", "south east", VD, 0.08, LV + W, 0.1)
    s += noeud(-3 * k, -1 * k - 0.15, "$\\overrightarrow{EM} = \\frac{3}{4}\\overrightarrow{EL}\\,(4{,}5\\,;6)$, puis $M = E + (4{,}5\\,;6)$",
               LV, "north west")
    return fig(s)


FIGURES["x5_corrige"] = x5_corrige()


def x6_corrige():
    k = 0.3
    s = grille(-3, 8, -1, 14, k) + axes(-3, 8, -1, 14, k, uy=False)
    s += seg(L, Qp, k, f"{OR},line width=1pt,dash pattern=on 4pt off 2pt")
    s += seg(E, L, k, f"{VD},line width=1.8pt")
    s += pt(E, k, "$E$", "west", BL, 0.07) + pt(L, k, "$L$", "south east", BL, 0.07)
    s += pt(Qp, k, "$Q(7\\,;13)$", "north west", OR, 0.08, LO + W, 0.1)
    s += noeud(-3 * k, -1 * k - 0.15, "$\\overrightarrow{EQ}\\,(9\\,;12) = \\frac{3}{2}\\overrightarrow{EL}$ : aligné,", LV, "north west")
    s += noeud(-3 * k, -1 * k - 0.72, "mais au-delà de $L$, hors de $[EL]$", LO, "north west")
    return fig(s)


FIGURES["x6_corrige"] = x6_corrige()


def x7_corrige():
    k = 0.32
    x0, x1, y0, y1 = -3, 8, -6, 10
    s = grille(x0, x1, y0, y1, k) + axes(x0, x1, y0, y1, k, uy=False)
    pente = 4 / 3
    yEL = lambda x: E[1] + pente * (x - E[0])  # noqa: E731
    yRS = lambda x: Rr[1] + pente * (x - Rr[0])  # noqa: E731
    a1_, b1_ = x0, E[0] + (y1 - E[1]) / pente
    a2_, b2_ = Rr[0] + (y0 - Rr[1]) / pente, x1
    s += seg((a1_, yEL(a1_)), (b1_, yEL(b1_)), k, f"{BL},line width=1.1pt")
    s += seg((a2_, yRS(a2_)), (b2_, yRS(b2_)), k, f"{OR},line width=1.1pt")
    s += pt(E, k, "$E$", "north west", BL, 0.07) + pt(L, k, "$L$", "north west", BL, 0.07)
    s += pt(Rr, k, "$R$", "south east", OR, 0.07, LO + W) + pt(Ss, k, "$S$", "north west", OR, 0.07, LO + W)
    s += noeud(x0 * k, y0 * k - 0.15, "$\\det(\\overrightarrow{EL}, \\overrightarrow{RS}) = 0$ : parallèles", LV, "north west")
    s += noeud(x0 * k, y0 * k - 0.6, "$\\det(\\overrightarrow{EL}, \\overrightarrow{ER}) = -44$ : distinctes", LV, "north west")
    POINTS["x7"] = (yRS(Ss[0]), yEL(L[0]))
    return fig(s)


FIGURES["x7_corrige"] = x7_corrige()

X8 = [("$EB = 20$ km", "$EB = 12$ km", False, "incorrect"),
      ("$\\overrightarrow{EL}\\,(4 - (-2)\\,;\\,9 - 1)$", "arrivée $-$ départ", True, "correct"),
      ("$Q$ sur le\\\\segment $[EL]$", "$k = \\frac{3}{2} > 1$", False, "incorrect"),
      ("$ELBD$\\\\parallélogramme", "$\\overrightarrow{EL} = \\overrightarrow{DB}$", True, "correct"),
      ("$\\overrightarrow{EL} = \\overrightarrow{LB}$", "directions\\\\différentes", False, "incorrect")]
POINTS["x8"] = [ok for *_, ok, _m in X8]


def x8_corrige():
    return fig(verdicts(X8, [3.0, 3.0, 1.9], 0.95).replace("affirmation", "argument").replace("justification", "contrôle"))


FIGURES["x8_corrige"] = x8_corrige()
