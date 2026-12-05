# -*- coding: utf-8 -*-
r"""Figures du quiz « Transformations du plan » (3e, notion 246).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Mêmes conventions que le cours (../../figures/figures.py, classe Fig) : quadrillage pâle ; bleu marine = figure de
départ et éléments donnés ; vert foncé = images, constructions et résultats (corrigés) ; orange = motif repère.
Toutes les constructions sont exactes (coordonnées entières sur le quadrillage, rotations et homothéties calculées).
Figures d'énoncé (sans vert, sans réponse) : a4, b1, c4, c5, x_voile (contexte de l'épreuve).
Largeur ≤ 6,8 cm.
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig246_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_cours = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_cours)
Fig, angle_droit, codage, triangle, primes, petale, P, f = (_cours.Fig, _cours.angle_droit, _cours.codage, _cours.triangle,
                                                           _cours.primes, _cours.petale, _cours.P, _cours.f)
V, N = _cours.V, _cours.N

PREAMBULE_EXTRA = _cours.PREAMBULE_EXTRA + r"""
\tikzset{
  noteV/.style={text=otGreenDark,anchor=north west,align=left},
  noteG/.style={text=otMuted,anchor=north west,align=left},
  noteN/.style={text=otInk,anchor=north west,align=left},
  noteO/.style={text=otOrange!85!black,anchor=north west,align=left},
  fl/.style={-{Stealth[length=2.2mm]}},
  cot/.style={line width=.7pt,{Stealth[length=1.7mm]}-{Stealth[length=1.7mm]}},
  pointille/.style={line width=.7pt,dash pattern=on 1pt off 1.6pt},
}
"""

FIGURES = {}
DONNEES = {   # relues par verif_quiz.py
    "a1": {"E": (1, 1), "F": (4, 1), "G": (5, 3), "H": (2, 4), "t": (6, 2)},
    "a2": {"M": (1, 1), "N": (5, 3), "O": (6, 5)},
    "a4": {"L": (1, 4), "M": (4, 5), "N": (2, 7), "P": (1, 2), "Q": (6, 0)},
    "a5": {"U": (1, 1), "V": (4, 2), "R": (2, 4), "S": (5, 7)},
    "b1": {"O": (4, 4), "A": (6, 7), "E": (7, 2), "F": (1, 6), "G": (2, 1), "H": (2, 7)},
    "b2": {"I": (1, 1), "J": (5, 1), "K": (2, 4), "axe": 6},
    "b5": {"K": (3, -30), "L": (4.5, -15), "M": (3.2, 5), "angle": 70},
    "voile": {"A": (1, 2), "B": (3, 2), "C": (1, 7), "axe": 5, "O": (6, 5), "P": (8, 1), "Q": (14, 2)},
    "rosace": 9,
}


def ent(v):
    return f(v).replace(".", "{,}")


def notes(g, x, y, lignes):
    """Lignes de texte (style, texte) empilées sous (x, y) ; écart en cm converti en unités de la figure."""
    yy = y
    for t, st in lignes:
        g.brut(r"\node[%s] at %s {%s};" % (st, P((x, yy)), t), haut=True)
        yy -= (.8 if r"\dfrac" in t else .5) / g.U


def cote(g, p, q, txt, sens=1, d=.2, coul="otInk"):
    """Étiquette au milieu de [pq], décalée de d cm du côté « sens » (1 : à gauche de p → q)."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * sens, dx / L * sens
    dd = d / g.U
    m = ((p[0] + q[0]) / 2 + dd * nx, (p[1] + q[1]) / 2 + dd * ny)
    ang = math.degrees(math.atan2(ny, nx))
    noms = ["east", "north east", "north", "north west", "west", "south west", "south", "south east"]
    anc = noms[int(round(((ang + 180) % 360) / 45)) % 8]
    g.brut(r"\node[lab,text=%s,anchor=%s] at %s {%s};" % (coul, anc, P(m), txt), haut=True)


def arc(g, S, r, a1, a2, coul=V, fleche=False, epais=".8pt"):
    d0 = (S[0] + r * math.cos(math.radians(a1)), S[1] + r * math.sin(math.radians(a1)))
    g.brut(r"\draw[%s,line width=%s%s] %s arc[start angle=%s, end angle=%s, radius=%s];"
           % (coul, epais, ",fl" if fleche else "", P(d0), f(a1), f(a2), f(r)), haut=True)


def pol(r, a):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


def tourne(p, c, a):
    x, y = p[0] - c[0], p[1] - c[1]
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
    return (c[0] + x * ca - y * sa, c[1] + x * sa + y * ca)


# ================================================================ quiz 1 : symétries et translation
def a1():
    g = Fig(.5)
    g.grille(0, 0, 12, 7)
    D = DONNEES["a1"]
    pts = [D[k] for k in "EFGH"]
    tx, ty = D["t"]
    img = [(x + tx, y + ty) for x, y in pts]
    g.poly(img, "image")
    g.poly(pts, "depart")
    for p, q in zip(pts, img):
        g.fleche(p, q, "constr,fl")
    for p, n in zip(img, primes("EFGH")):
        g.point(p, n, V)
    for p, n in zip(pts, "EFGH"):
        g.point(p, n)
    notes(g, 0, -.5, [(r"on relie $E'$, $F'$, $G'$, $H'$ dans le même ordre", "noteV")])
    return g.code()


FIGURES["a1_corrige"] = a1()


def a2():
    g = Fig(.45)
    g.grille(0, 0, 12, 10)
    D = DONNEES["a2"]
    M, Nn, O = D["M"], D["N"], D["O"]
    M2, N2 = (2 * O[0] - M[0], 2 * O[1] - M[1]), (2 * O[0] - Nn[0], 2 * O[1] - Nn[1])
    u = (Nn[0] - M[0], Nn[1] - M[1])
    k = 1 / math.hypot(*u)
    u = (u[0] * k * 2, u[1] * k * 2)   # pas de 2 unités le long de la droite (vecteur (2 ; 1) normé ×2)
    l0, l1 = (M[0] - .7 * 2, M[1] - .7), (M[0] + 3.5 * 2, M[1] + 3.5)
    m0, m1 = (N2[0] - 1.25 * 2, N2[1] - 1.25), (N2[0] + 2.5 * 2, N2[1] + 2.5)
    g.seg(l0, l1, "axe", memo=True)
    g.seg(m0, m1, "otGreenDark,line width=1.1pt", memo=True)
    g.texte((l1[0] + .15, l1[1] - .1), r"$(\ell)$", "north west", "otNavy")
    g.texte((m0[0] - .2, m0[1] + .35), r"$(\ell')$", "east", "otGreenDark")
    g.seg(M, M2, "constr")
    g.seg(Nn, N2, "constr")
    codage(g, M, O, 1)
    codage(g, O, M2, 1)
    codage(g, Nn, O, 2)
    codage(g, O, N2, 2)
    g.point(M, "M")
    g.point(Nn, "N")
    g.point(M2, "M'", V)
    g.point(N2, "N'", V)
    g.point(O, "O")
    notes(g, 0, -.5, [(r"$MNM'N'$ : parallélogramme", "noteV"), (r"$(\ell')$ est parallèle à $(\ell)$", "noteV")])
    return g.code()


FIGURES["a2_corrige"] = a2()


def a3():
    g = Fig(.72)
    H = (0, 0)
    u = pol(1, 60)
    n = pol(1, -30)
    K, K2 = (-2.7 * n[0], -2.7 * n[1]), (2.7 * n[0], 2.7 * n[1])
    g.seg((-2.5 * u[0], -2.5 * u[1]), (2.5 * u[0], 2.5 * u[1]), "axe")
    g.texte((2.5 * u[0] + .1, 2.5 * u[1]), r"$(\Delta)$", "south west", "otNavy")
    g.seg(K, H, "otNavy,line width=.9pt")
    g.seg(H, K2, "otGreenDark,line width=1.3pt")
    angle_droit(g, H, K2, (u[0], u[1]), taille=.3)
    codage(g, K, H, 2)
    codage(g, H, K2, 2)
    cote(g, K, H, r"$2{,}7$ cm", 1, .3)
    cote(g, H, K2, r"$2{,}7$ cm", 1, .3, "otGreenDark")
    g.point(K, "K", ang=150)
    g.point(K2, "K'", V, ang=330)
    g.point(H, "H", V, ang=180)
    notes(g, -2.6, -2.6, [(r"$KK' = 2 \times 2{,}7 = 5{,}4$ cm", "noteV")])
    return g.code()


FIGURES["a3_corrige"] = a3()


def a4(corrige):
    g = Fig(.55)
    g.grille(0, 0, 11, 8)
    D = DONNEES["a4"]
    pts = [D[k] for k in "LMN"]
    Pp, Q = D["P"], D["Q"]
    t = (Q[0] - Pp[0], Q[1] - Pp[1])
    g.fleche(Pp, Q, "vect")
    g.point(Pp, "P")
    g.point(Q, "Q")
    if corrige:
        img = [(x + t[0], y + t[1]) for x, y in pts]
        triangle(g, img, primes("LMN"), "image", V)
        for p, q in zip(pts, img):
            g.fleche(p, q, "constr,fl")
    triangle(g, pts, "LMN")
    return g.code()


FIGURES["a4_enonce"] = a4(False)
FIGURES["a4_corrige"] = a4(True)


def a5():
    g = Fig(.55)
    g.grille(0, 0, 9, 9)
    D = DONNEES["a5"]
    U_, V_, R, S = D["U"], D["V"], D["R"], D["S"]
    t = (V_[0] - U_[0], V_[1] - U_[1])
    R2, S2 = (R[0] + t[0], R[1] + t[1]), (S[0] + t[0], S[1] + t[1])
    g.brut(r"\fill[otGreen!14] %s -- %s -- %s -- %s -- cycle;" % (P(U_), P(V_), P(R2), P(R)))
    g.seg(U_, R, "constr")
    g.seg(V_, R2, "constr")
    g.fleche(U_, V_, "vect")
    g.fleche(R, R2, "vectv")
    g.fleche(S, S2, "vectv")
    g.seg(R, S, "otNavy,line width=1.1pt")
    g.seg(R2, S2, "otGreenDark,line width=1.1pt")
    for p, n in ((U_, "U"), (V_, "V"), (R, "R"), (S, "S")):
        g.point(p, n)
    g.point(R2, "R'", V)
    g.point(S2, "S'", V)
    notes(g, 0, -.5, [(r"$RR' = SS' = UV$ ; $R'S' = RS$", "noteV")])
    return g.code()


FIGURES["a5_corrige"] = a5()


# ================================================================ quiz 2 : rotation, conservation, homothétie
def b1(corrige):
    g = Fig(.55)
    g.grille(0, 0, 8, 8)
    D = DONNEES["b1"]
    O, A = D["O"], D["A"]
    if corrige:
        E = D["E"]
        g.seg((O[0], O[1]), (A[0], O[1]), "otNavy,pointille", memo=False)
        g.seg((A[0], O[1]), A, "otNavy,pointille", memo=False)
        g.seg((O[0], O[1]), (E[0], O[1]), "otGreenDark,pointille", memo=False)
        g.seg((E[0], O[1]), E, "otGreenDark,pointille", memo=False)
        g.seg(O, A, "otNavy,line width=.9pt")
        g.seg(O, E, "otGreenDark,line width=1.1pt")
        angle_droit(g, O, A, E, taille=.36)
        a1_ = math.degrees(math.atan2(A[1] - O[1], A[0] - O[0]))
        arc(g, O, 1.5, a1_, a1_ - 84, fleche=True)
    for k in "EFGH":
        g.point(D[k], k, V if (corrige and k == "E") else N)
    g.point(A, "A")
    g.point(O, "O")
    if corrige:
        notes(g, 0, -.5, [(r"$O \to A$ : $2$ à droite, $3$ en haut", "noteN"), (r"$O \to E$ : $3$ à droite, $2$ en bas", "noteV")])
    return g.code()


FIGURES["b1_enonce"] = b1(False)
FIGURES["b1_corrige"] = b1(True)


def b2():
    g = Fig(.5)
    g.grille(0, 0, 12, 5)
    D = DONNEES["b2"]
    x0 = D["axe"]
    pts = [D[k] for k in "IJK"]
    img = [(2 * x0 - x, y) for x, y in pts]
    g.seg((x0, -.4), (x0, 5.4), "axe")
    g.texte((x0 + .2, 5.3), r"$(d)$", "west", "otNavy")
    I, J, K = pts
    aI = math.degrees(math.atan2(K[1] - I[1], K[0] - I[0]))
    for r in (.8, .98):
        arc(g, I, r, 0, aI, "otNavy", epais=".75pt")
        arc(g, img[0], r, 180 - aI, 180, epais=".75pt")
    triangle(g, img, primes("IJK"), "image", V, angs=[315, 240, 90])
    triangle(g, pts, "IJK", angs=[225, 300, 90])
    notes(g, 0, -.5, [(r"$\widehat{JIK} \approx 72^\circ$ et $\widehat{J'I'K'} \approx 72^\circ$", "noteV"),
                      (r"retournée, mais pas déformée", "noteG")])
    return g.code()


FIGURES["b2_corrige"] = b2()


def b3():
    g = Fig(.5)
    A, O, A2 = (-4.2, 0), (0, 0), (6.3, 0)
    g.seg((-4.8, 0), (6.9, 0), "otMuted,line width=.7pt", memo=False)
    g.brut(r"\draw[otNavy,cot] %s -- %s;" % (P((A[0], -.7)), P((0, -.7))))
    g.brut(r"\draw[otGreenDark,cot] %s -- %s;" % (P((0, -.7)), P((A2[0], -.7))))
    g.brut(r"\draw[otGreenDark,cot] %s -- %s;" % (P((A[0], -2.3)), P((A2[0], -2.3))))
    for x in (A[0], A2[0]):
        g.brut(r"\draw[otMuted,line width=.5pt] %s -- %s;" % (P((x, -.25)), P((x, -2.55))))
    g.brut(r"\draw[otMuted,line width=.5pt] %s -- %s;" % (P((0, -.25)), P((0, -.95))))
    g.texte((A[0] / 2, -.85), r"$4{,}2$ cm", "north", "otInk")
    g.texte((A2[0] / 2, -.85), r"$6{,}3$ cm", "north", "otGreenDark")
    g.texte(((A[0] + A2[0]) / 2, -2.45), r"$AA' = 10{,}5$ cm", "north", "otGreenDark")
    g.point(A, "A", ang=90)
    g.point(O, "O", ang=90)
    g.point(A2, "A'", V, ang=90)
    notes(g, -4.8, -3.6, [(r"$OA' = 1{,}5 \times 4{,}2 = 6{,}3$ cm", "noteV"), (r"$k < 0$ : $O$ est entre $A$ et $A'$", "noteG")])
    return g.code()


FIGURES["b3_corrige"] = b3()

B4 = [(.7, r"réduction, même côté que $A$"), (-3, r"agrandissement, autre côté de $O$"),
      (1.2, r"agrandissement, même côté que $A$"), (-.6, r"réduction, autre côté de $O$")]


def b4():
    g = Fig(1.0)
    for i, (k, txt) in enumerate(B4):
        y = -1.75 * i
        g.seg((-3.4, y), (1.6, y), "otMuted,line width=.6pt", memo=False)
        g.texte((-3.6, y), r"$k = %s$" % ent(k), "east", "otNavy")
        g.point((0, y), "O", ang=90)
        g.point((1, y), "A", ang=90)
        g.point((k, y), "A'", V, ang=270)
        g.texte((-3.4, y - .72), txt, "north west", "otGreenDark")
    return g.code()


FIGURES["b4_corrige"] = b4()


def b5():
    g = Fig(.7)
    D = DONNEES["b5"]
    O = (0, 0)
    a = D["angle"]
    pts = [pol(*D[k]) for k in "KLM"]
    img = [tourne(p, O, a) for p in pts]
    K, L = pts[0], pts[1]
    K2, L2 = img[0], img[1]
    g.seg(O, K, "otNavy,line width=.7pt,dash pattern=on 3pt off 2pt")
    g.seg(O, L, "otNavy,line width=.7pt,dash pattern=on 3pt off 2pt")
    g.seg(O, K2, "constr")
    g.seg(O, L2, "constr")
    aK, aL = D["K"][1], D["L"][1]
    arc(g, O, 1.0, aK, aK + a, fleche=True)
    arc(g, O, 2.0, aL, aL + a, fleche=True)
    g.texte(pol(1.42, aK + a / 2), r"$70^\circ$", "center", "otGreenDark")
    g.texte(pol(2.42, aL + a / 2), r"$70^\circ$", "center", "otGreenDark")
    cote(g, O, K, r"$3$ cm", -1, .18)
    triangle(g, img, primes("KLM"), "image", V)
    triangle(g, pts, "KLM")
    g.point(O, "O", ang=200)
    notes(g, -.6, -2.2, [(r"$OK' = OK = 3$ cm", "noteV"), (r"$\widehat{KOK'} = \widehat{LOL'} = 70^\circ$", "noteV"),
                         (r"$K'L' = KL$, rien n'est retourné", "noteV")])
    return g.code()


FIGURES["b5_corrige"] = b5()


# ================================================================ quiz 3 : agrandissement, frises, pavages, rosaces
def c1():
    g = Fig(.45)
    g.brut(r"\draw[repere] (0,0) -- (1,0) -- (0,1) -- cycle;")
    x0 = 2.6
    g.brut(r"\draw[image] %s -- %s -- %s -- cycle;" % (P((x0, 0)), P((x0 + 5, 0)), P((x0, 5))))
    for i in range(1, 5):
        g.brut(r"\draw[otGreenDark,line width=.6pt] %s -- %s;" % (P((x0 + i, 0)), P((x0 + i, 5 - i))))
        g.brut(r"\draw[otGreenDark,line width=.6pt] %s -- %s;" % (P((x0, i)), P((x0 + 5 - i, i))))
        g.brut(r"\draw[otGreenDark,line width=.6pt] %s -- %s;" % (P((x0, i)), P((x0 + i, 0))))
    g.texte((.5, -.3), r"$1$", "north", "otOrange!85!black")
    g.texte((x0 + 2.5, -.3), r"$5$", "north", "otGreenDark")
    notes(g, 0, -1.5, [(r"côtés $\times 5$ : $25$ copies du petit triangle", "noteV"),
                       (r"aire $\times 5^2$ : $8 \times 25 = 200$ cm²", "noteV")])
    return g.code()


FIGURES["c1_corrige"] = c1()


def c2():
    n = 5
    s = [r"\begin{tikzpicture}[x=.6cm,y=.6cm,line cap=round]"]
    for i in range(n):
        t = 360 / n * i
        s.append(r"\draw[%s] %s;" % ("repere" if i == 0 else "depart", petale(t)))
        s.append(r"\node[lab,text=%s] at (%s:3.55) {$%d$};" % ("otOrange!85!black" if i == 0 else "otNavy", f(t), i + 1))
    s.append(r"\draw[otGreenDark,line width=.9pt,fl] (0:2.0) arc (0:70:2.0);")
    s.append(r"\node[lab,text=otGreenDark] at (36:2.75) {$72^\circ$};")
    s.append(r"\fill[otNavy] (0,0) circle (2.2pt);")
    s.append(r"\node[noteV] at (-3.3,-3.9) {$\dfrac{360^\circ}{5} = 72^\circ$};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["c2_corrige"] = c2()


def c3():
    a, b, h = 2.0, .5, 4.0
    k = .4
    ys = h * (1 - k)                       # hauteur de la section
    ty = b * b / h                         # point de contact des génératrices (ellipse de base)
    tx = a * math.sqrt(1 - (ty / b) ** 2)
    t0 = math.degrees(math.asin(ty / b))   # paramètre du point de contact
    s = [r"\begin{tikzpicture}[x=.85cm,y=.85cm,line cap=round,line join=round]"]
    # petit cône (vert clair) : sommet, contour avant de la section
    s.append(r"\fill[otGreen!18] (0,%s) -- (%s,%s) arc[start angle=%s, end angle=%s, x radius=%s, y radius=%s] -- cycle;"
             % (f(h), f(-k * tx), f(ys + k * ty), f(180 - t0), f(360 + t0), f(k * a), f(k * b)))
    # base : arrière caché, avant vu
    s.append(r"\draw[cache] (%s,%s) arc[start angle=%s, end angle=%s, x radius=%s, y radius=%s];" % (f(tx), f(ty), f(t0), f(180 - t0), f(a), f(b)))
    s.append(r"\draw[otNavy,line width=1pt] (%s,%s) arc[start angle=%s, end angle=%s, x radius=%s, y radius=%s];" % (f(-tx), f(ty), f(180 - t0), f(360 + t0), f(a), f(b)))
    # section
    s.append(r"\draw[otGreenDark,line width=.8pt,dash pattern=on 3pt off 2pt] (%s,%s) arc[start angle=%s, end angle=%s, x radius=%s, y radius=%s];"
             % (f(k * tx), f(ys + k * ty), f(t0), f(180 - t0), f(k * a), f(k * b)))
    s.append(r"\draw[otGreenDark,line width=1.1pt] (%s,%s) arc[start angle=%s, end angle=%s, x radius=%s, y radius=%s];"
             % (f(-k * tx), f(ys + k * ty), f(180 - t0), f(360 + t0), f(k * a), f(k * b)))
    # génératrices tangentes
    s.append(r"\draw[otNavy,line width=1pt] (%s,%s) -- (0,%s) -- (%s,%s);" % (f(-tx), f(ty), f(h), f(tx), f(ty)))
    s.append(r"\draw[cache] (0,%s) -- (0,0);" % f(h))
    s.append(r"\fill[otNavy] (0,%s) circle (2pt);" % f(h))
    # cotes de hauteur
    for y in (h, ys, 0):
        s.append(r"\draw[otMuted,line width=.5pt] (%s,%s) -- (3.05,%s);" % (f(.25 if y == h else (k * a + .1 if y == ys else a + .1)), f(y), f(y)))
    s.append(r"\draw[otGreenDark,cot] (2.45,%s) -- (2.45,%s);" % (f(h), f(ys)))
    s.append(r"\node[lab,text=otGreenDark,anchor=east] at (2.35,%s) {$0{,}4\,h$};" % f((h + ys) / 2))
    s.append(r"\draw[otNavy,cot] (2.95,%s) -- (2.95,0);" % f(h))
    s.append(r"\node[lab,text=otNavy,anchor=west] at (3.05,%s) {$h$};" % f(h / 2))
    s.append(r"\node[noteN] at (-2.2,-.75) {grand cône : $875$ cm³};")
    s.append(r"\node[noteN] at (-2.2,-1.25) {$k^3 = 0{,}4^3 = 0{,}064$};")
    s.append(r"\node[noteV] at (-2.2,-1.75) {petit cône : $875 \times 0{,}064 = 56$ cm³};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["c3_corrige"] = c3()

MOTIF = [(.3, .3), (2.9, .3), (2.2, 1.1), (1.1, 1.1), (1.1, 2.4), (.3, 2.4)]
PAS = 3.5


def c4(corrige):
    g = Fig(.2)
    for i in range(9):
        st = "repere" if i == 0 else ("image" if (corrige and i == 8) else "depart")
        g.brut(r"\draw[%s] %s -- cycle;" % (st, " -- ".join(P((x + PAS * i, y)) for x, y in MOTIF)))
        coul = "otOrange!85!black" if i == 0 else ("otGreenDark" if (corrige and i == 8) else "otNavy")
        g.texte((PAS * i + 1.6, -.45), r"$%d$" % (i + 1), "north", coul)
    g.brut(r"\draw[otMuted,line width=.5pt] (.3,2.6) -- (.3,3.4);")
    g.brut(r"\draw[otMuted,line width=.5pt] (3.8,2.6) -- (3.8,3.4);")
    g.brut(r"\draw[otNavy,cot] (.3,3.3) -- (3.8,3.3);")
    g.texte((2.05, 3.5), r"$3{,}5$ cm", "south", "otNavy")
    if corrige:
        x9 = .3 + 8 * PAS
        g.brut(r"\draw[otMuted,line width=.5pt] (.3,.3) -- (.3,-2.9);")
        g.brut(r"\draw[otMuted,line width=.5pt] (%s,.3) -- (%s,-2.9);" % (f(x9), f(x9)))
        g.brut(r"\draw[otGreenDark,line width=1.1pt,fl] (.3,-2.6) -- (%s,-2.6);" % f(x9))
        g.texte(((x9 + .3) / 2, -2.85), r"$8 \times 3{,}5 = 28$ cm", "north", "otGreenDark")
        notes(g, 0, -5.6, [(r"du motif $1$ au motif $9$ : $9 - 1 = 8$ décalages", "noteV")])
    return g.code()


FIGURES["c4_enonce"] = c4(False)
FIGURES["c4_corrige"] = c4(True)

HT = math.sqrt(3) / 2


def tri_pavage():
    """Triangles équilatéraux de côté 1 : (sommets, pointe en haut ?) ; parallélogramme de 3 rangées."""
    out = []
    for j in range(3):
        for i in range(6):
            x0 = i + .5 * j
            out.append(([(x0, j * HT), (x0 + 1, j * HT), (x0 + .5, (j + 1) * HT)], True, (i, j)))
        for i in range(5):
            x0 = i + .5 * j
            out.append(([(x0 + .5, (j + 1) * HT), (x0 + 1.5, (j + 1) * HT), (x0 + 1, j * HT)], False, (i, j)))
    return out


def centre(pts):
    return (sum(p[0] for p in pts) / 3, sum(p[1] for p in pts) / 3)


def c5(corrige):
    s = [r"\begin{tikzpicture}[x=.85cm,y=.85cm,line cap=round,line join=round]"]
    num = {(0, 0, True): "1", (0, 0, False): "2", (3, 0, True): "3"}
    cs = {}
    for pts, haut, (i, j) in tri_pavage():
        lab = num.get((i, j, haut))
        st = "repere" if lab == "1" else "depart"
        s.append(r"\draw[%s] %s -- cycle;" % (st, " -- ".join(P(p) for p in pts)))
        if lab:
            cs[lab] = centre(pts)
    for lab, c in cs.items():
        s.append(r"\node[lab,text=%s] at %s {$%s$};" % ("otOrange!85!black" if lab == "1" else "otNavy", P(c), lab))
    if corrige:
        s.append(r"\draw[otGreenDark,line width=1.6pt,dash pattern=on 3pt off 2pt] (1,0) -- (.5,%s);" % f(HT))
        a, b = cs["1"], cs["3"]
        s.append(r"\draw[vectv] %s -- %s;" % (P((a[0] + .22, a[1] - .05)), P((b[0] - .36, b[1] - .05))))
        s.append(r"\fill[otGreenDark] (2.5,%s) circle (2.6pt);" % f(HT))
        s.append(r"\node[noteV] at (0,-.35) {$1 \to 2$ : symétrie d'axe le côté commun};")
        s.append(r"\node[noteV] at (0,-.95) {$1 \to 3$ : translation (même orientation)};")
        s.append(r"\node[noteV] at (0,-1.55) {point vert : $6 \times 60^\circ = 360^\circ$};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["c5_enonce"] = c5(False)
FIGURES["c5_corrige"] = c5(True)


# ================================================================ épreuve : le fanion du club de voile
VO = DONNEES["voile"]
VA, VB, VC = VO["A"], VO["B"], VO["C"]


def base(g, axe=False, centre_O=False, fleche=False, angO=135):
    g.grille(0, 0, 14, 8)
    if axe:
        g.seg((VO["axe"], -.4), (VO["axe"], 8.4), "axe")
        g.texte((VO["axe"] + .25, 8.45), r"$(d)$", "south west", "otNavy")
    if fleche:
        g.fleche(VO["P"], VO["Q"], "vect")
        g.point(VO["P"], "P", ang=135)
        g.point(VO["Q"], "Q", ang=90)
        g.texte((11, 1.85), r"$\vec{u}$", "south", "otNavy")
    if centre_O:
        g.point(VO["O"], "O", ang=angO)


def voile(g, angs=None):
    triangle(g, [VA, VB, VC], "ABC", angs=angs)


def x_voile():
    g = Fig(.45)
    base(g, True, True, True)
    voile(g)
    return g.code()


FIGURES["x_voile"] = x_voile()


def x1():
    g = Fig(.45)
    base(g, axe=True)
    x0 = VO["axe"]
    img = [(2 * x0 - x, y) for x, y in (VA, VB, VC)]
    Hh = (x0, VB[1])
    g.seg(VB, img[1], "constr")
    angle_droit(g, Hh, img[1], (x0, 6), taille=.36)
    codage(g, VB, Hh, 2)
    codage(g, Hh, img[1], 2)
    triangle(g, img, primes("ABC"), "image", V)
    voile(g)
    notes(g, 0, -.5, [(r"$BB' = 2 + 2 = 4$ carreaux", "noteV")])
    return g.code()


FIGURES["x1_corrige"] = x1()


def x2():
    g = Fig(.45)
    base(g, centre_O=True, angO=290)
    O = VO["O"]
    img = [(2 * O[0] - x, 2 * O[1] - y) for x, y in (VA, VB, VC)]
    for p, q in zip((VA, VB, VC), img):
        g.seg(p, q, "constr")
    for n_, (p, q) in enumerate(zip((VA, VB, VC), img), 1):
        codage(g, p, O, n_)
        codage(g, O, q, n_)
    triangle(g, img, primes("ABC"), "image", V)
    voile(g)
    notes(g, 0, -.5, [(r"demi-tour : la voile est tête en bas,", "noteV"),
                      (r"mais elle n'est pas retournée", "noteV")])
    return g.code()


FIGURES["x2_corrige"] = x2()


def x3():
    g = Fig(.45)
    base(g, fleche=True)
    Pp, Q = VO["P"], VO["Q"]
    t = (Q[0] - Pp[0], Q[1] - Pp[1])
    img = [(x + t[0], y + t[1]) for x, y in (VA, VB, VC)]
    g.seg(Pp, (Q[0], Pp[1]), "otGreenDark,pointille", memo=False)
    g.seg((Q[0], Pp[1]), Q, "otGreenDark,pointille", memo=False)
    g.texte(((Pp[0] + Q[0]) / 2, Pp[1] - .2), r"$6$", "north", "otGreenDark")
    g.texte((Q[0] + .2, (Pp[1] + Q[1]) / 2), r"$1$", "west", "otGreenDark")
    g.fleche(VC, img[2], "vectv")
    triangle(g, img, primes("ABC"), "image", V)
    voile(g)
    notes(g, 0, -.5, [(r"$CC' = PQ$ et $CC'^2 = 6^2 + 1^2 = 37$", "noteN"), (r"$CC' = \sqrt{37} \approx 6{,}1$ cm", "noteV")])
    return g.code()


FIGURES["x3_corrige"] = x3()


def x4():
    g = Fig(.45)
    base(g)
    B1 = tourne(VB, VA, 90)
    arc(g, VA, 2, 0, 86, fleche=True)
    voile(g)
    g.point(B1, "B_1", V, ang=180)
    notes(g, 0, -.5, [(r"$A \to B$ : $2$ vers la droite ; $A \to B_1$ : $2$ vers le haut", "noteV"),
                      (r"$AB_1 = AB = 2$ cm et $\widehat{BAB_1} = 90^\circ$", "noteV")])
    return g.code()


FIGURES["x4_corrige"] = x4()


def x5():
    g = Fig(.25)
    A, B, C = (0, 0), (2, 0), (0, 5)
    B2, C2 = (-6, 0), (0, -15)
    g.poly([A, B2, C2], "image")
    g.poly([A, B, C], "depart")
    g.point(A, "A", ang=135)
    g.point(B, "B", ang=315)
    g.point(C, "C", ang=0)
    g.point(B2, "B'", V, ang=180)
    g.point(C2, "C'", V, ang=0)
    notes(g, 3.4, 5, [(r"voile : $5$ cm²", "noteN"),
                      (r"symétries, rotation,", "noteG"), (r"translation : $5$ cm²", "noteG"),
                      (r"homothétie, $k = -3$ :", "noteV"), (r"aire $\times (-3)^2 = \times 9$", "noteV"),
                      (r"$5 \times 9 = 45$ cm²", "noteV")])
    return g.code()


FIGURES["x5_corrige"] = x5()


def grande_voile(lignes, angle=False):
    g = Fig(.25)
    A, B, C = (0, 0), (2, 0), (0, 5)
    B2, C2 = (7, 0), (0, 17.5)
    g.poly([A, B2, C2], "image")
    g.poly([A, B, C], "depart")
    angle_droit(g, A, B2, C2, taille=.9, coul=V if angle else N)
    g.point(A, "A = A'", N, ang=225)
    g.point(B, "B", ang=270)
    g.point(C, "C", ang=180)
    g.point(B2, "B'", V, ang=315)
    g.point(C2, "C'", V, ang=180)
    cote(g, A, C2, r"$17{,}5$ cm", 1, .5, "otGreenDark")
    cote(g, A, B2, r"$7$ cm", -1, .5, "otGreenDark")
    notes(g, 7.4, 17.5, lignes)
    return g.code()


FIGURES["x6_corrige"] = grande_voile([(r"$A' = A$, le centre", "noteV"), (r"$A'B' = 3{,}5 \times 2 = 7$ cm", "noteV"),
                                      (r"$A'C' = 3{,}5 \times 5 = 17{,}5$ cm", "noteV"), (r"$(B'C')$ parallèle à $(BC)$", "noteV"),
                                      (r"angle en $A'$ : $90^\circ$", "noteV")], angle=True)
FIGURES["x7_corrige"] = grande_voile([(r"aire $\times 3{,}5^2 = \times 12{,}25$", "noteN"), (r"$5 \times 12{,}25 = 61{,}25$ cm²", "noteV"),
                                      (r"contrôle :", "noteG"), (r"$\dfrac{7 \times 17{,}5}{2} = 61{,}25$ cm²", "noteV")])


def x8():
    n = DONNEES["rosace"]
    pas = 360 / n
    C = (0, 0)
    A, B = (0, -5), (2, -5)
    s = [r"\begin{tikzpicture}[x=.55cm,y=.55cm,line cap=round,line join=round]"]
    for i in range(n):
        pts = [tourne(p, C, pas * i) for p in (C, A, B)]
        st = "repere" if i == 0 else ("image" if i == 4 else "depart")
        s.append(r"\draw[%s] %s -- cycle;" % (st, " -- ".join(P(p) for p in pts)))
        g_ = tourne((2 / 3, -10 / 3 - .25), C, pas * i)
        coul = "otOrange!85!black" if i == 0 else ("otGreenDark" if i == 4 else "otNavy")
        s.append(r"\node[lab,text=%s] at %s {$%d$};" % (coul, P(g_), i + 1))
    s.append(r"\draw[otGreenDark,line width=.9pt,fl] (-90:2.5) arc[start angle=-90, end angle=%s, radius=2.5];" % f(-90 + pas - 3))
    s.append(r"\node[lab,text=otGreenDark] at (%s:3.95) {$40^\circ$};" % f(-90 + pas * .78))
    s.append(r"\fill[otNavy] (0,0) circle (2.2pt);")
    s.append(r"\node[noteN] at (-5.6,-5.9) {centre $C$ : le point commun des $9$ voiles};")
    s.append(r"\node[noteV] at (-5.6,-6.85) {$\dfrac{360^\circ}{9} = 40^\circ$ ; de $1$ à $5$ : $4 \times 40^\circ = 160^\circ$};")
    s.append(r"\end{tikzpicture}")
    return "\n".join(s)


FIGURES["x8_corrige"] = x8()
