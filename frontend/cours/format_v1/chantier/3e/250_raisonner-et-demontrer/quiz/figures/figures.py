# -*- coding: utf-8 -*-
r"""Figures du quiz « Raisonner et démontrer » (3e, notion 250).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Conventions du cours (../../figures/figures.py, dont les outils sont repris) : bleu marine = données,
orange = angles donnés et contre-exemples, vert foncé = éléments obtenus ou utilisés dans la démonstration
(corrigés seulement). Toutes les figures de géométrie sont à l'échelle (calculées ici) ; les figures d'énoncé
ne portent que les données : aucun angle droit à démontrer, aucun parallélisme à démontrer.
Figures d'énoncé : a4, b1, b2, b3, b5, c3, x5, x6 et x_recette (contexte de l'épreuve). Largeur ≤ 6,9 cm.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig250_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)
f, P, figure, lerp, direc = _c.f, _c.P, _c.figure, _c.lerp, _c.direc
pt, lseg, angle_droit, arc_angle, traits, poly = _c.pt, _c.lseg, _c.angle_droit, _c.arc_angle, _c.traits, _c.poly
ORANGE = _c.ORANGE
G, N = "otGreenDark", "otNavy"

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left,inner sep=1pt,font=\small},
  noteN/.style={text=otInk,anchor=north west,align=left,inner sep=1pt,font=\small},
  noteO/.style={text=otOrange!75!black,anchor=north west,align=left,inner sep=1pt,font=\small},
  fl/.style={line width=.8pt,-{Stealth[length=2.2mm]}},
  bx/.style={rounded corners=3pt,line width=.8pt,align=center,inner sep=3pt,font=\small},
}
"""

FIGURES = {}
TOLERE = {}

# Données relues par verif_quiz.py (longueurs en cm, angles en degrés)
DONNEES = {
    "a4": {"OR": 3, "OP": 7.5, "OS": 2.8, "OQ": 7},
    "b2": {"GH": 6, "HI": 7, "GI": 9.2},
    "b3": {"X": 38, "Y": 52},
    "b5": {"VST": 55, "TSU": 70},
    "x4": (12, 16, 20),
    "x5": {"AB": 8, "BC": 15, "AC": 17},
}


def notes(x, y, lignes, dy=.44):
    out = []
    for t, st in lignes:
        out.append(r"\node[%s] at (%s,%s) {%s};" % (st, f(x), f(y), t))
        y -= (.8 if r"\dfrac" in t else dy)
    return out


def coche(c, coul=G):
    x, y = c
    return [r"\draw[%s,line width=1.1pt,line join=round,line cap=round] (%s,%s) -- (%s,%s) -- (%s,%s);"
            % (coul, f(x - .11), f(y + .01), f(x - .03), f(y - .08), f(x + .12), f(y + .13))]


def chevron(p, q, t=.5, coul=N, n=1):
    """Petite pointe de flèche ouverte sur [pq] (codage du parallélisme), au paramètre t, dans le sens p → q."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = -uy, ux
    out = []
    for k in range(n):
        c = (p[0] + t * dx + (k - (n - 1) / 2) * .11 * ux, p[1] + t * dy + (k - (n - 1) / 2) * .11 * uy)
        a = (c[0] - .11 * ux + .09 * nx, c[1] - .11 * uy + .09 * ny)
        b = (c[0] - .11 * ux - .09 * nx, c[1] - .11 * uy - .09 * ny)
        out.append(r"\draw[%s,line width=.85pt,line join=round] %s -- %s -- %s;" % (coul, P(a), P(c), P(b)))
    return out


def seg(p, q, coul=N, lw=.9):
    return [r"\draw[%s,line width=%spt] %s -- %s;" % (coul, f(lw), P(p), P(q))]


def table(lignes, largeurs, h=.55, h0=None, fonds=None, coul=None, police=r"\small"):
    """Tableau : première ligne d'en-tête (fond bleu clair, hauteur h0). Renvoie (code, largeur, hauteur)."""
    fonds, coul = fonds or {}, coul or {}
    h0 = h0 or h
    X = [0.0]
    for w in largeurs:
        X.append(X[-1] + w)
    W, nr = X[-1], len(lignes)
    Y = [0.0, -h0] + [-h0 - k * h for k in range(1, nr)]
    s = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(W), f(-h0))]
    for (i, j), c in fonds.items():
        s.append(r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (c, f(X[j]), f(Y[i]), f(X[j + 1]), f(Y[i + 1])))
    s.append(r"\draw[otNavy!55,line width=.6pt] (0,0) rectangle (%s,%s);" % (f(W), f(Y[-1])))
    for y in Y[1:-1]:
        s.append(r"\draw[otNavy!55,line width=.6pt] (0,%s) -- (%s,%s);" % (f(y), f(W), f(y)))
    for x in X[1:-1]:
        s.append(r"\draw[otNavy!55,line width=.6pt] (%s,0) -- (%s,%s);" % (f(x), f(x), f(Y[-1])))
    for i, row in enumerate(lignes):
        for j, t in enumerate(row):
            pol = (r"\otRegular\footnotesize" if i == 0 else police)
            s.append(r"\node[text=%s,font=%s,align=center,inner sep=1pt] at (%s,%s) {%s};"
                     % (coul.get((i, j), "otInk"), pol, f((X[j] + X[j + 1]) / 2), f((Y[i] + Y[i + 1]) / 2), t))
    return s, W, -Y[-1]


def implication(y, g, d, coul, fond, titre, larg=2.7, xg=1.45, xd=5.2, h=.8):
    """Une ligne « titre » puis [g] ⟹ [d] (deux boîtes et une flèche)."""
    s = [r"\node[anchor=south west,font=\small\bfseries,text=%s,inner sep=1pt] at (0,%s) {%s};" % (coul if coul != N else "otInk", f(y + h / 2 + .08), titre)]
    s.append(r"\node[bx,draw=%s,fill=%s,text width=%scm,minimum height=%scm] (g%s) at (%s,%s) {%s};"
             % (coul, fond, f(larg), f(h), f(abs(y) * 100), f(xg), f(y), g))
    s.append(r"\node[bx,draw=%s,fill=%s,text width=%scm,minimum height=%scm] (d%s) at (%s,%s) {%s};"
             % (coul, fond, f(larg), f(h), f(abs(y) * 100), f(xd), f(y), d))
    s.append(r"\draw[fl,%s] (g%s.east) -- (d%s.west);" % (coul, f(abs(y) * 100), f(abs(y) * 100)))
    return s


# ================================================================== QUIZ 1 : conjecture, contre-exemple, réciproque
def a1_corrige():
    u = .46

    def X(v):
        return v * u
    s = [r"\draw[otInk,line width=.7pt,-{Stealth[length=2mm]}] (%s,0) -- (%s,0);" % (f(X(-5.5)), f(X(7.6)))]
    for v in range(-5, 8):
        s.append(r"\draw[otInk,line width=.6pt] (%s,-.07) -- (%s,.07);" % (f(X(v)), f(X(v))))
    for v in (-4, 0, 2, 6):
        s.append(r"\node[anchor=north,text=%s,font=\small] at (%s,-.1) {$%d$};" % (G if v == 2 else "otInk", f(X(v)), v))
    s += [r"\fill[%s] (%s,0) circle (2.2pt);" % (N, f(X(-4))), r"\fill[%s] (%s,0) circle (2.2pt);" % (N, f(X(6))),
          r"\fill[%s] (%s,0) circle (2.5pt);" % (G, f(X(2)))]
    s.append(r"\draw[%s,line width=.9pt,-{Stealth[length=2mm]}] (%s,.16) to[bend right=50] (%s,.16);" % (G, f(X(6)), f(X(2))))
    s.append(r"\node[anchor=south,text=%s,font=\small,inner sep=1pt] at (%s,.66) {ajouter $-4$};" % (G, f(X(4))))
    s += notes(X(-5.5), -.62, [(r"$-4 + 6 = 2$ et $2 < 6$ :", "noteV"),
                                (r"la somme n'est pas plus grande que $6$ ;", "noteV"),
                                (r"$-4$ et $6$ forment un contre-exemple.", "noteV")])
    return figure(s)


FIGURES["a1_corrige"] = a1_corrige()


def a2_corrige():
    e, gap = .2, .78
    s = []
    x = 0.0
    for k in (2, 3, 4, 5):
        for i in range(k):
            for j in range(k):
                s.append(r"\fill[%s] (%s,%s) circle (1.8pt);" % (G, f(x + i * e), f(j * e)))
        c = x + (k - 1) * e / 2
        s.append(r"\node[anchor=north,font=\small,text=%s,inner sep=1pt] at (%s,-.16) {$%d = %d^2$};" % (G, f(c), k * k, k))
        s += coche((c, 1.12))
        x += (k - 1) * e + gap
    s.append(r"\draw[otMuted,line width=.7pt,dash pattern=on 2pt off 1.5pt,rounded corners=2pt] (%s,-.05) rectangle (%s,.85);"
             % (f(x - .05), f(x + .7)))
    s.append(r"\node[text=otMuted,font=\large] at (%s,.4) {$?$};" % f(x + .325))
    s.append(r"\node[anchor=north,font=\small,text=otMuted,inner sep=1pt] at (%s,-.16) {et après ?};" % f(x + .325))
    s += notes(-.1, -.75, [(r"$4$ cas vérifiés : une conjecture,", "noteV"),
                           (r"pas une démonstration.", "noteV"),
                           (r"Les cas suivants restent à prouver.", "noteN")])
    return figure(s)


FIGURES["a2_corrige"] = a2_corrige()


def a3_corrige():
    s = implication(0, r"se termine par $0$", r"divisible par $5$", N, "otSky", r"Propriété (vraie)")
    s += [r"\node[anchor=north,font=\footnotesize,text=otInk,inner sep=1pt] at (1.45,-.46) {hypothèse};",
          r"\node[anchor=north,font=\footnotesize,text=otInk,inner sep=1pt] at (5.2,-.46) {conclusion};"]
    s += implication(-1.75, r"divisible par $5$", r"se termine par $0$", "otOrange!85!black", "otOrange!10",
                     r"Réciproque (fausse : contre-exemple $15$)")
    s += implication(-3.4, r"pas divisible par $5$", r"ne se termine pas par $0$", G, "otGreen!14",
                     r"Contraposée (vraie, comme la propriété)", h=.95)
    return figure(s)


FIGURES["a3_corrige"] = a3_corrige()


def config_a4():
    k = .72
    D = DONNEES["a4"]
    O = (0.0, 0.0)
    Pp = (k * D["OP"] * math.cos(math.radians(24)), k * D["OP"] * math.sin(math.radians(24)))
    Q = (k * D["OQ"] * math.cos(math.radians(-20)), k * D["OQ"] * math.sin(math.radians(-20)))
    R = lerp(O, Pp, D["OR"] / D["OP"])
    S = lerp(O, Q, D["OS"] / D["OQ"])
    return O, Pp, Q, R, S


def a4(corrige):
    O, Pp, Q, R, S = config_a4()
    s = seg(O, Pp) + seg(O, Q)
    c = G if corrige else N
    s += seg(R, S, c, 1.1 if corrige else .9) + seg(Pp, Q, c, 1.1 if corrige else .9)
    if corrige:
        s += chevron(R, S, .5, G) + chevron(Pp, Q, .5, G)
    s += pt(O, "O", 180) + pt(Pp, "P", 45) + pt(Q, "Q", 315) + pt(R, "R", 110) + pt(S, "S", 250)
    if corrige:
        s += notes(-.25, -1.95, [(r"$\dfrac{OR}{OP} = \dfrac{3}{7{,}5} = 0{,}4$ et $\dfrac{OS}{OQ} = \dfrac{2{,}8}{7} = 0{,}4$", "noteV"),
                                 (r"$O, R, P$ et $O, S, Q$ alignés dans le même ordre :", "noteN"),
                                 (r"donc $(RS) \parallel (PQ)$.", "noteV")])
    return figure(s)


FIGURES["a4_enonce"] = a4(False)
FIGURES["a4_corrige"] = a4(True)


def a5_corrige():
    O = (1.2, .95)
    s = []
    for a in (25, 155):
        p = (O[0] + 1.2 * math.cos(math.radians(a)), O[1] + 1.2 * math.sin(math.radians(a)))
        q = (O[0] - 1.2 * math.cos(math.radians(a)), O[1] - 1.2 * math.sin(math.radians(a)))
        s += seg(p, q, N, .9)
    Ad = (O[0] + math.cos(math.radians(25)), O[1] + math.sin(math.radians(25)))
    Bd = (O[0] + math.cos(math.radians(-25)), O[1] + math.sin(math.radians(-25)))
    Ag = (O[0] - math.cos(math.radians(25)), O[1] - math.sin(math.radians(25)))
    Bg = (O[0] - math.cos(math.radians(-25)), O[1] - math.sin(math.radians(-25)))
    s += arc_angle(O, Bd, Ad, r=.42, coul=N, coche=True) + arc_angle(O, Ag, Bg, r=.42, coul=N, coche=True)
    s += [r"\fill[%s] %s circle (1.8pt);" % (N, P(O))]
    s += [r"\node[anchor=north,align=center,font=\small,text=otInk] at (1.2,-.12) {angles opposés\\par le sommet :\\même mesure};"]
    T1, T2 = (3.35, 0.0), (6.05, 0.0)
    T3 = (4.7, 1.35 * math.tan(math.radians(40)))
    s += poly([T1, T2, T3], remplir="otGreen!10", trait="otNavy,line width=.9pt,line join=round")
    s += arc_angle(T1, T2, T3, r=.5, coul=G, n=2) + arc_angle(T2, T3, T1, r=.5, coul=G, n=2)
    s += traits(T1, T3, 1, G) + traits(T2, T3, 1, G)
    s += [r"\node[anchor=north,align=center,font=\small,text=otGreenDark] at (4.7,-.12) {angles de même mesure,\\pas opposés par le sommet :\\contre-exemple à la réciproque};"]
    return figure(s)


FIGURES["a5_corrige"] = a5_corrige()


# ================================================================== QUIZ 2 : démontrer en géométrie
R1, S1, T1, U1 = (0.0, 0.0), (4.2, 0.0), (4.2, 2.4), (0.0, 2.4)


def b1(corrige):
    s = poly([R1, S1, T1, U1], remplir="otGreen!10" if corrige else "otSky")
    c = G if corrige else N
    s += seg(R1, T1, c, 1.0) + seg(S1, U1, c, 1.0)
    if corrige:
        for a, b_, d in ((S1, R1, U1), (R1, S1, T1), (S1, T1, U1), (T1, U1, R1)):
            s += angle_droit(a, b_, d, G)
    s += pt(R1, "R", 225) + pt(S1, "S", 315) + pt(T1, "T", 45) + pt(U1, "U", 135)
    lignes = [(r"$RSTU$ est un parallélogramme et $RT = SU$.", "noteN")]
    if corrige:
        lignes = [(r"Parallélogramme dont les diagonales", "noteN"), (r"ont la même longueur :", "noteN"),
                  (r"donc $RSTU$ est un rectangle.", "noteV")]
    s += notes(-.25, -.42, lignes)
    return figure(s)


FIGURES["b1_enonce"] = b1(False)
FIGURES["b1_corrige"] = b1(True)


def tri_b2():
    D = DONNEES["b2"]
    k = .55
    cosH = (D["GH"] ** 2 + D["HI"] ** 2 - D["GI"] ** 2) / (2 * D["GH"] * D["HI"])
    h = math.acos(cosH)
    H = (0.0, 0.0)
    I = (k * D["HI"], 0.0)
    Gp = (k * D["GH"] * math.cos(h), k * D["GH"] * math.sin(h))
    return H, I, Gp, math.degrees(h)


def b2(corrige):
    H, I, Gp, ang = tri_b2()
    s = poly([H, I, Gp])
    s += lseg(H, Gp, "6 cm", 1, d=.16) + lseg(H, I, "7 cm", -1, d=.16)
    s += lseg(Gp, I, r"9{,}2 cm", 1, d=.14, coul=G if corrige else "otInk")
    if corrige:
        s += seg(Gp, I, G, 1.2)          # le plus grand côté, celui dont on compare le carré
        s += arc_angle(H, I, Gp, r=.42, coul=ORANGE)
    s += pt(H, "H", 225) + pt(I, "I", 315) + pt(Gp, "G", 90)
    if corrige:
        s += notes(-.6, -.62, [(r"$GI^2 = 9{,}2^2 = 84{,}64$", "noteV"),
                               (r"$GH^2 + HI^2 = 36 + 49 = 85$", "noteV"),
                               (r"$84{,}64 \neq 85$ : $GHI$ n'est pas rectangle.", "noteV"),
                               (r"En réalité, $\widehat{GHI} \approx 89{,}75^\circ$ : l'œil ne", "noteO"),
                               (r"voit pas la différence avec $90^\circ$.", "noteO")])
    return figure(s)


FIGURES["b2_enonce"] = b2(False)
FIGURES["b2_corrige"] = b2(True)


def tri_b3():
    D = DONNEES["b3"]
    Xp, Yp = (0.0, 0.0), (5.2, 0.0)
    # Z : intersection des demi-droites issues de X (angle 38°) et de Y (angle 52°)
    a, b = math.radians(D["X"]), math.radians(D["Y"])
    t = 5.2 * math.sin(b) / math.sin(math.pi - a - b)          # XZ (loi des sinus)
    Z = (t * math.cos(a), t * math.sin(a))
    return Xp, Yp, Z


def b3(corrige):
    Xp, Yp, Z = tri_b3()
    s = poly([Xp, Yp, Z], remplir="otGreen!10" if corrige else "otSky")
    s += arc_angle(Xp, Yp, Z, r=.6, coul=ORANGE, txt=r"$38^\circ$", rl=1.0)
    s += arc_angle(Yp, Z, Xp, r=.55, coul=ORANGE, txt=r"$52^\circ$", rl=.95)
    if corrige:
        s += angle_droit(Xp, Z, Yp, G, r=.25)
    s += pt(Xp, "X", 225) + pt(Yp, "Y", 315) + pt(Z, "Z", 90)
    if corrige:
        s += notes(-.25, -.42, [(r"$\widehat{Z} = 180^\circ - 38^\circ - 52^\circ = 90^\circ$", "noteV"),
                                (r"donc $XYZ$ est rectangle en $Z$.", "noteV")])
    return figure(s)


FIGURES["b3_enonce"] = b3(False)
FIGURES["b3_corrige"] = b3(True)


def b4_corrige():
    K, L, M, Nn = (-2.2, 0.0), (0.0, -1.3), (2.2, 0.0), (0.0, 1.3)
    O = (0.0, 0.0)
    s = poly([K, L, M, Nn], remplir="otGreen!10")
    s += [r"\draw[%s,line width=.8pt] %s -- %s;" % (G, P(K), P(M)), r"\draw[%s,line width=.8pt] %s -- %s;" % (G, P(L), P(Nn))]
    s += angle_droit(M, O, Nn, G, r=.22)
    for p, q in ((K, L), (L, M), (M, Nn), (Nn, K)):
        s += traits(p, q, 1, G)
    s += pt(K, "K", 180) + pt(L, "L", 270) + pt(M, "M", 0) + pt(Nn, "N", 90)
    s += notes(-2.55, -1.75, [(r"Losange : $KL = LM$ (côtés consécutifs)", "noteV"),
                              (r"ou $(KM) \perp (LN)$ (diagonales).", "noteV"),
                              (r"$KL = MN$ : vrai dans tout parallélogramme.", "noteN"),
                              (r"$KM = LN$ ou un angle droit : rectangle.", "noteO")])
    return figure(s)


FIGURES["b4_corrige"] = b4_corrige()


def tri_b5():
    D = DONNEES["b5"]
    base = math.radians(D["VST"])
    T, U = (0.0, 0.0), (4.0, 0.0)
    S = (2.0, 2.0 * math.tan(base))
    return T, U, S


def b5(corrige):
    T, U, S = tri_b5()
    y = S[1]
    Vp, W = (-.55, y), (4.55, y)
    s = [r"\draw[%s,line width=.9pt] (-.8,%s) -- (4.8,%s);" % (N, f(y), f(y))]
    s += poly([T, U, S], remplir="otGreen!10" if corrige else "otSky")
    s += chevron((-.8, y), (4.8, y), .86, N) + chevron(T, U, .8, N)
    s += [r"\node[anchor=west,text=otInk] at (4.85,%s) {$(d)$};" % f(y)]
    s += arc_angle(S, Vp, T, r=.5, coul=ORANGE, txt=r"$55^\circ$", rl=.95)
    s += arc_angle(S, T, U, r=.42, coul=ORANGE, txt=r"$70^\circ$", rl=.8)
    if corrige:
        s += arc_angle(S, U, W, r=.5, coul=G, n=2, txt=r"$55^\circ$", rl=1.0)
        s += arc_angle(T, U, S, r=.5, coul=G, n=2, txt=r"$55^\circ$", rl=.9)
        s += arc_angle(U, S, T, r=.5, coul=G, n=2, txt=r"$55^\circ$", rl=.9)
        s += traits(T, S, 1, G) + traits(U, S, 1, G)
    s += pt(T, "T", 225) + pt(U, "U", 315) + pt(S, "S", 90) + pt(Vp, "V", 90) + pt(W, "W", 90)
    if corrige:
        s += notes(-.8, -.42, [(r"Angle plat : $\widehat{WSU} = 180^\circ - 55^\circ - 70^\circ = 55^\circ$.", "noteV"),
                               (r"Alternes-internes : $\widehat{STU} = 55^\circ$, $\widehat{SUT} = 55^\circ$.", "noteV"),
                               (r"Deux angles égaux : $STU$ est isocèle en $S$.", "noteV")])
    return figure(s)


FIGURES["b5_enonce"] = b5(False)
FIGURES["b5_corrige"] = b5(True)


# ================================================================== QUIZ 3 : calcul littéral
def c1_corrige():
    e = .36
    s = []

    def groupe(x0, nb):
        out = []
        for i in range(nb):
            for y in (0, e):
                out.append(r"\fill[%s] %s circle (2.5pt);" % (G, P((x0 + i * e, y))))
        out.append(r"\draw[otMuted,line width=.6pt,decorate,decoration={brace,amplitude=4pt}] (%s,%s) -- (%s,%s);"
                   % (f(x0 - .1), f(e + .2), f(x0 + (nb - 1) * e + .1), f(e + .2)))
        return out
    s += groupe(0, 3) + groupe(2.2, 5)
    s += [r"\node[anchor=south,text=otInk,font=\small] at (%s,%s) {$a$ colonnes};" % (f(e), f(e + .4)),
          r"\node[anchor=south,text=otInk,font=\small] at (%s,%s) {$b$ colonnes};" % (f(2.2 + 2 * e), f(e + .4)),
          r"\node[anchor=north,text=otGreenDark] at (%s,-.18) {$2a$};" % f(e),
          r"\node[anchor=north,text=otGreenDark] at (%s,-.18) {$2b$};" % f(2.2 + 2 * e)]
    s += notes(-.25, -.75, [(r"Deux lettres : deux nombres pairs", "noteV"),
                            (r"quelconques, égaux ou non.", "noteV"),
                            (r"Avec $2a$ et $2a$, les deux nombres sont égaux.", "noteO")])
    return figure(s)


FIGURES["c1_corrige"] = c1_corrige()


def c2_corrige():
    w, g = 1.15, .25
    X = [w / 2 + k * (w + g) for k in range(4)]
    s = []
    for x, t in zip(X, (r"$n$", r"$n + 1$", r"$n + 2$", r"$n + 3$")):
        s.append(r"\node[bx,draw=otNavy,fill=otSky,minimum width=%scm,minimum height=.6cm] at (%s,0) {%s};" % (f(w - .1), f(x), t))
    s.append(r"\draw[%s,line width=.9pt] (%s,.33) to[out=60,in=120] (%s,.33);" % (G, f(X[0]), f(X[3])))
    s.append(r"\draw[%s,line width=.9pt] (%s,.33) to[out=60,in=120] (%s,.33);" % (G, f(X[1]), f(X[2])))
    s.append(r"\node[anchor=south,text=otGreenDark,font=\small,inner sep=1pt] at (%s,1.45) {$n + (n + 3) = 2n + 3$};" % f((X[0] + X[3]) / 2))
    s.append(r"\node[anchor=south,text=otGreenDark,font=\small,inner sep=1pt] at (%s,.74) {$2n + 3$};" % f((X[1] + X[2]) / 2))
    s += notes(-.05, -.5, [(r"Somme : $2(2n + 3) = 4n + 6$,", "noteV"),
                           (r"le double d'un entier : un nombre pair.", "noteV")])
    return figure(s)


FIGURES["c2_corrige"] = c2_corrige()


def c3(corrige):
    ops = [r"$\times\, 4$", r"$+\, 6$", r"$\div\, 2$", r"$-$ le nombre de départ"]
    vals = [r"$x$", r"$4x$", r"$4x + 6$", r"$2x + 3$", r"$x + 3$"] if corrige else ["nombre choisi", "", "", "", "résultat"]
    s = []
    for k, t in enumerate(vals):
        fin = corrige and k == 4
        st = "draw=otGreenDark,fill=otGreen!16" if fin else ("draw=otGreenDark,fill=white" if corrige and k else "draw=otNavy,fill=otSky")
        tc = "otGreenDark" if corrige and k else "otInk"
        s.append(r"\node[bx,%s,text=%s,minimum width=2.2cm,minimum height=.55cm] (v%d) at (1.1,%s) {%s};" % (st, tc, k, f(-1.05 * k), t))
    for k, o in enumerate(ops):
        s.append(r"\draw[fl,otNavy] (v%d.south) -- (v%d.north);" % (k, k + 1))
        s.append(r"\node[anchor=west,text=otInk,font=\small] at (1.32,%s) {%s};" % (f(-1.05 * k - .525), o))
    if corrige:
        s += notes(-.05, -4.62, [(r"Contrôle avec $5$ : $20$, $26$, $13$, puis $13 - 5 = 8$,", "noteN"),
                                 (r"et $5 + 3 = 8$.", "noteN")])
    return figure(s)


FIGURES["c3_enonce"] = c3(False)
FIGURES["c3_corrige"] = c3(True)


def c4_corrige():
    u, n = .45, 4
    s = []

    def rect(x0, y0, x1, y1, fond, trait="otNavy"):
        return [r"\fill[%s] (%s,%s) rectangle (%s,%s);" % (fond, f(x0), f(y0), f(x1), f(y1)),
                r"\draw[%s,line width=.7pt] (%s,%s) rectangle (%s,%s);" % (trait, f(x0), f(y0), f(x1), f(y1))]
    a = n * u
    s += rect(0, 0, a, a, "otSky") + rect(a, 0, a + u, a, "otSky") + rect(a + u, 0, a + 2 * u, a, "otOrange!22")
    s += [r"\node[anchor=north,font=\small] at (%s,-.06) {$n + 2$};" % f((a + 2 * u) / 2),
          r"\node[anchor=east,font=\small] at (-.06,%s) {$n$};" % f(a / 2)]
    s += [r"\draw[fl,otMuted] (%s,%s) -- (%s,%s);" % (f(a + 2 * u + .2), f(a / 2), f(a + 2 * u + .85), f(a / 2)),
          r"\node[anchor=south,font=\small,text=otGreenDark] at (%s,%s) {$+\,1$};" % (f(a + 2 * u + .52), f(a / 2 + .05))]
    x0 = a + 2 * u + 1.05
    s += rect(x0, 0, x0 + a, a, "otSky") + rect(x0 + a, 0, x0 + a + u, a, "otSky") + rect(x0, a, x0 + a, a + u, "otOrange!22")
    s += rect(x0 + a, a, x0 + a + u, a + u, "otGreen!40", trait="otGreenDark")
    s += [r"\node[text=otGreenDark,font=\footnotesize] at (%s,%s) {$1$};" % (f(x0 + a + u / 2), f(a + u / 2)),
          r"\node[anchor=north,font=\small] at (%s,-.06) {$n + 1$};" % f(x0 + (a + u) / 2)]
    s += notes(-.25, -.55, [(r"On déplace la bande orange, on ajoute $1$ :", "noteN"),
                            (r"$n(n + 2) + 1 = (n + 1)^2$.", "noteV")])
    return figure(s)


FIGURES["c4_corrige"] = c4_corrige()


def c5_corrige():
    lignes = [[r"$n$", "1", "2", "3", "4"], [r"$6n + 15$", "21", "27", "33", "39"], [r"$\div\, 3$", "7", "9", "11", "13"]]
    coul = {(2, j): "otGreenDark" for j in range(5)}
    coul[(1, 1)] = "otOrange!75!black"
    s, W, H = table(lignes, [1.35, .8, .8, .8, .8], fonds={(1, 1): "otOrange!14"}, coul=coul)
    s += notes(-.05, -H - .2, [(r"$6n + 15 = 3(2n + 5)$ : multiple de $3$ ;", "noteV"),
                               (r"$6n + 15 = 2(3n + 7) + 1$ : impair.", "noteV"),
                               (r"$n = 1$ : $21$ n'est multiple ni de $5$,", "noteO"),
                               (r"ni de $6$, ni de $9$.", "noteO")])
    return figure(s)


FIGURES["c5_corrige"] = c5_corrige()


# ================================================================== ÉPREUVE : la recette de Yasmine
RECETTE = {n: (2 * n, n * n - 1, n * n + 1) for n in (2, 3, 4, 5)}


def x_recette():
    lignes = [[r"$n$", r"côtés\\(cm)", r"carré du\\plus grand\\côté", r"somme des\\carrés des\\deux autres"]]
    for n, (a, b, c) in RECETTE.items():
        lignes.append([r"$%d$" % n, r"$%d$ ; $%d$ ; $%d$" % (a, b, c), r"$%d$" % (c * c), r"$%d$" % (a * a + b * b)])
    s, W, H = table(lignes, [.6, 1.9, 1.6, 1.8], h=.52, h0=1.2)
    return figure(s)


FIGURES["x_recette"] = x_recette()


def cas_testes(teste, autres):
    w, g = .6, .14
    s = [r"\node[anchor=east,font=\small] at (-.05,.3) {$n$ :};"]
    x = 0.0
    for v in teste:
        s.append(r"\node[bx,draw=otGreenDark,fill=otGreen!14,minimum width=%scm,minimum height=.6cm] at (%s,.3) {$%d$};" % (f(w), f(x + w / 2), v))
        s += coche((x + w / 2, -.25))
        x += w + g
    for v in autres:
        s.append(r"\draw[otMuted,line width=.7pt,dash pattern=on 2pt off 1.5pt,rounded corners=2pt] (%s,0) rectangle (%s,.6);" % (f(x), f(x + w)))
        s.append(r"\node[text=otMuted,font=\small] at (%s,.3) {%s};" % (f(x + w / 2), v))
        s.append(r"\node[text=otMuted,font=\small] at (%s,-.25) {$?$};" % f(x + w / 2))
        x += w + g
    return s


def x1_corrige():
    s = cas_testes((2, 3, 4, 5), (r"$6$", r"$7$", r"$\ldots$"))
    s += notes(-.55, -.6, [(r"$4$ cas vérifiés : une conjecture.", "noteV"),
                           (r"Il reste une infinité de valeurs de $n$ :", "noteN"),
                           (r"il faut une démonstration.", "noteN")])
    return figure(s)


FIGURES["x1_corrige"] = x1_corrige()


def tri_rect(a, b, k, lab_a, lab_b, lab_c, coul_c, coul_angle, notes_l, dn=-.6):
    """Triangle rectangle en B : côté vertical a, horizontal b (en cm réels), échelle k."""
    B, A, C = (0.0, 0.0), (0.0, a * k), (b * k, 0.0)
    s = poly([A, B, C], remplir="otGreen!10" if coul_angle == G else "otSky")
    s += angle_droit(A, B, C, coul_angle, r=.22)
    s += lseg(B, A, lab_a, 1, d=.15) + lseg(B, C, lab_b, -1, d=.15) + lseg(A, C, lab_c, 1, d=.14, coul=coul_c)
    s += notes(-.6, dn, notes_l)
    return s


def x2_corrige():
    s = tri_rect(6, 8, .36, "6 cm", "8 cm", "10 cm", G, N,
                 [(r"$n = 3$ : côtés $6$, $8$ et $10$ cm.", "noteN"),
                  (r"Le plus grand côté, $10$, est pair :", "noteV"),
                  (r"$n = 3$ est un contre-exemple.", "noteV")])
    return figure(s)


FIGURES["x2_corrige"] = x2_corrige()


def x3_corrige():
    s = implication(0, r"obtenu par la recette", r"rectangle", N, "otSky", r"Propriété P")
    s += implication(-1.55, r"rectangle", r"obtenu par la recette", G, "otGreen!14", r"Réciproque de P")
    s += notes(-.05, -2.15, [(r"On échange l'hypothèse et la conclusion.", "noteV")])
    return figure(s)


FIGURES["x3_corrige"] = x3_corrige()


def x4_corrige():
    a, b, c = DONNEES["x4"]
    s = tri_rect(a, b, .17, "12 cm", "16 cm", "20 cm", "otInk", G,
                 [(r"$20^2 = 400$ et $12^2 + 16^2 = 144 + 256 = 400$ :", "noteV"),
                  (r"le triangle est rectangle.", "noteV"),
                  (r"Recette : le plus grand côté vaut $n^2 + 1$ ;", "noteO"),
                  (r"$n^2 + 1 = 20$ donne $n^2 = 19$ : aucun entier.", "noteO"),
                  (r"Contre-exemple à la réciproque de P.", "noteV")])
    return figure(s)


FIGURES["x4_corrige"] = x4_corrige()


def tri_abc(k=.28):
    D = DONNEES["x5"]
    B, A, C = (0.0, 0.0), (0.0, D["AB"] * k), (D["BC"] * k, 0.0)
    return A, B, C


def x5(corrige):
    A, B, C = tri_abc(.3)
    s = poly([A, B, C], remplir="otGreen!10" if corrige else "otSky")
    if corrige:
        s += angle_droit(A, B, C, G, r=.25)
    s += lseg(B, A, "8 cm", 1, d=.15) + lseg(B, C, "15 cm", -1, d=.15) + lseg(A, C, "17 cm", 1, d=.14)
    s += pt(A, "A", 90) + pt(B, "B", 225) + pt(C, "C", 315)
    if corrige:
        s += notes(-.6, -.6, [(r"$AC^2 = 17^2 = 289$", "noteV"),
                              (r"$AB^2 + BC^2 = 64 + 225 = 289$", "noteV"),
                              (r"Réciproque de Pythagore : rectangle en $B$.", "noteV")])
    return figure(s)


FIGURES["x5_enonce"] = x5(False)
FIGURES["x5_corrige"] = x5(True)


def x6(corrige):
    A, B, C = tri_abc(.28)
    s = [r"\draw[%s,line width=%spt] (-.6,%s) -- (4.85,%s);" % (G if corrige else N, "1.1" if corrige else ".9", f(A[1]), f(A[1]))]
    s += [r"\node[anchor=west,text=%s] at (4.9,%s) {$(d)$};" % (G if corrige else "otInk", f(A[1]))]
    s += poly([A, B, C], remplir="otGreen!10" if corrige else "otSky")
    s += angle_droit((-1, A[1]), A, B, N, r=.25)
    if corrige:
        s += angle_droit(A, B, C, G, r=.25)
        s += [r"\draw[%s,line width=1.1pt] %s -- %s;" % (G, P(B), P(C))]
        s += chevron((-.6, A[1]), (4.85, A[1]), .8, G) + chevron(B, C, .62, G)
    s += lseg(B, A, "8 cm", 1, d=.15) + lseg(B, C, "15 cm", -1, d=.15) + lseg(A, C, "17 cm", 1, d=.14)
    s += pt(A, "A", 135) + pt(B, "B", 225) + pt(C, "C", 315)
    if corrige:
        s += notes(-.6, -.6, [(r"$(BC) \perp (AB)$ (triangle rectangle en $B$)", "noteV"),
                              (r"et $(d) \perp (AB)$ : donc $(d) \parallel (BC)$.", "noteV")])
    return figure(s)


FIGURES["x6_enonce"] = x6(False)
FIGURES["x6_corrige"] = x6(True)


def x7_corrige():
    k = .3
    B, A, C = (0.0, 0.0), (0.0, 6 * k), (8 * k, 0.0)
    s = poly([A, B, C], remplir="otGreen!10")
    s += angle_droit(A, B, C, G, r=.22)
    s += lseg(B, A, r"$2n$", 1, d=.15) + lseg(B, C, r"$n^2 - 1$", -1, d=.15) + lseg(A, C, r"$n^2 + 1$", 1, d=.14, coul=G)
    s += notes(-.6, -.6, [(r"$(n^2 - 1)^2 = n^4 - 2n^2 + 1$", "noteN"),
                          (r"$(2n)^2 = 4n^2$", "noteN"),
                          (r"Somme : $n^4 + 2n^2 + 1 = (n^2 + 1)^2$", "noteV")])
    return figure(s)


FIGURES["x7_corrige"] = x7_corrige()


def x8_corrige():
    lignes = [[r"$n$", "2", "3", "4", "5"],
              [r"périmètre", "12", "24", "40", "60"],
              [r"$\div\, 4$", "3", "6", "10", "15"]]
    coul = {(2, j): "otGreenDark" for j in range(5)}
    coul[(1, 3)] = "otOrange!75!black"
    s, W, H = table(lignes, [1.5, .8, .8, .8, .8], coul=coul, fonds={(1, 3): "otOrange!14"})
    s += notes(-.05, -H - .2, [(r"Périmètre $= 2n(n + 1)$ et $n(n + 1)$ est pair", "noteV"),
                               (r"(l'un des entiers $n$, $n + 1$ est pair) :", "noteV"),
                               (r"le périmètre est un multiple de $4$.", "noteV"),
                               (r"$n = 4$ : $40$ n'est pas un multiple de $3$.", "noteO")])
    return figure(s)


FIGURES["x8_corrige"] = x8_corrige()
