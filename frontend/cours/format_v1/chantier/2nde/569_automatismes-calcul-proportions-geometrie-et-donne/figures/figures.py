# -*- coding: utf-8 -*-
"""Figures de la notion 569 « Automatismes : calcul, proportions, géométrie et données » (Seconde, programme 2026).

Compilation : python ../../../outils/figures_livre.py <dossier_notion> [noms…] [--planche]
Toutes les longueurs, valeurs et points sont calculés à partir des données des exercices.
"""
import math

PREAMBULE_EXTRA = r"""
\tikzset{
  axe/.style={otMuted,line width=.7pt,-{Stealth[length=2.2mm]}},
  grille/.style={otRule!75,line width=.35pt},
  grad/.style={font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted,inner sep=1pt},
  geo/.style={otNavy,line width=1.1pt,line join=round},
  aide/.style={otMuted,line width=.6pt,dash pattern=on 2.5pt off 1.8pt},
  fl/.style={otMuted,line width=.9pt,-{Stealth[length=2.4mm]}},
}
"""
FIGURES = {}
ORANGE = "otOrange!85!black"


def f(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


def P(p):
    return "(%s,%s)" % (f(p[0]), f(p[1]))


def angle_droit(S, A, B, t=.24):
    """Petit carré d’angle droit en S, entre les directions SA et SB."""
    ua = ((A[0] - S[0]) / math.dist(S, A), (A[1] - S[1]) / math.dist(S, A))
    ub = ((B[0] - S[0]) / math.dist(S, B), (B[1] - S[1]) / math.dist(S, B))
    p1 = (S[0] + t * ua[0], S[1] + t * ua[1])
    p2 = (p1[0] + t * ub[0], p1[1] + t * ub[1])
    p3 = (S[0] + t * ub[0], S[1] + t * ub[1])
    return r"\draw[otNavy,line width=.6pt] %s -- %s -- %s;" % (P(p1), P(p2), P(p3))


def pt(p, nom, ang, d=.28, coul="otInk"):
    return r"\node[text=%s] at (%s,%s) {%s};" % (coul, f(p[0] + d * math.cos(math.radians(ang))), f(p[1] + d * math.sin(math.radians(ang))), nom)


def cote(p, q, txt, cotev=1, d=.3, coul="otInk"):
    """Étiquette au milieu de [pq], décalée perpendiculairement (cotev = 1 : à gauche du sens p → q)."""
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    L = math.dist(p, q)
    nx, ny = -(q[1] - p[1]) / L * cotev, (q[0] - p[0]) / L * cotev
    return r"\node[text=%s] at (%s,%s) {%s};" % (coul, f(m[0] + d * nx), f(m[1] + d * ny), txt)


def arc_angle(S, A, B, r=.55, coul=ORANGE, txt=None, d=.85):
    a1 = math.degrees(math.atan2(A[1] - S[1], A[0] - S[0]))
    a2 = math.degrees(math.atan2(B[1] - S[1], B[0] - S[0]))
    if a2 < a1:
        a1, a2 = a2, a1
    if a2 - a1 > 180:
        a1, a2 = a2, a1 + 360
    L = [r"\draw[%s,line width=.9pt] (%s,%s) arc (%s:%s:%s);" % (coul, f(S[0] + r * math.cos(math.radians(a1))), f(S[1] + r * math.sin(math.radians(a1))), f(a1), f(a2), f(r))]
    if txt:
        am = math.radians((a1 + a2) / 2)
        L.append(r"\node[text=%s] at (%s,%s) {%s};" % (coul, f(S[0] + d * math.cos(am)), f(S[1] + d * math.sin(am)), txt))
    return L


# ------------------------------------------------------------------ cours : triangle rectangle et trigonométrie
def trigo():
    A, B, C = (0, 0), (4.8, 0), (4.8, 2.8)
    L = [r"\begin{tikzpicture}[font=\normalsize]"]
    L.append(r"\draw[geo,fill=otSky] %s -- %s -- %s -- cycle;" % (P(A), P(B), P(C)))
    L.append(angle_droit(B, A, C))
    L += arc_angle(A, B, C, r=.8, txt=r"$\alpha$", d=1.15)
    L.append(cote(A, B, r"côté adjacent à $\alpha$", -1, .3, "otNavy"))
    L.append(r"\node[text=otNavy,anchor=west] at (%s,%s) {côté opposé à $\alpha$};" % (f(4.95), f(1.4)))
    m = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
    a = math.atan2(C[1] - A[1], C[0] - A[0])
    L.append(r"\node[text=otGreenDark,anchor=south east] at (%s,%s) {hypoténuse};"
             % (f(m[0] - .18 * math.sin(a)), f(m[1] + .18 * math.cos(a))))
    L.append(r"\node[anchor=north west,text=otInk,align=left,font=\small] at (5.0,.75) {$\cos \alpha = \dfrac{\text{adjacent}}{\text{hypoténuse}}$\\[3pt]$\sin \alpha = \dfrac{\text{opposé}}{\text{hypoténuse}}$\\[3pt]$\tan \alpha = \dfrac{\text{opposé}}{\text{adjacent}}$};")
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["c569_trigo"] = trigo()


# ------------------------------------------------------------------ Thalès (cours et exercice)
def thales(AD, AB, AE, AC, k_labels, montre_reponse=False, rep=None):
    """Triangle ABC avec D sur [AB], E sur [AC], (DE) // (BC). Longueurs proportionnelles à l’échelle."""
    s = .62
    A = (0, 0)
    B = (AB * s, 0)
    ang = math.radians(38)
    C = (AC * s * math.cos(ang) * 1.0, AC * s * math.sin(ang))
    D = (AD * s, 0)
    E = (C[0] * AE / AC, C[1] * AE / AC)
    L = [r"\begin{tikzpicture}[font=\normalsize]"]
    L.append(r"\draw[geo] %s -- %s -- %s -- cycle;" % (P(A), P(B), P(C)))
    L.append(r"\draw[otOrange,line width=1.1pt] %s -- %s;" % (P(D), P(E)))
    L += [pt(A, "$A$", 200), pt(B, "$B$", -20), pt(C, "$C$", 70), pt(D, "$D$", -90), pt(E, "$E$", 110)]
    for (p, q, txt, sens) in k_labels:
        L.append(cote({"A": A, "B": B, "C": C, "D": D, "E": E}[p], {"A": A, "B": B, "C": C, "D": D, "E": E}[q], txt, sens, .32,
                      "otGreenDark" if "?" not in txt and montre_reponse and rep and rep in txt else "otInk"))
    L.append(r"\node[anchor=south west,text=%s,font=\small] at (%s,%s) {$(DE) \parallel (BC)$};" % (ORANGE, f(A[0] - .2), f(C[1] + .3)))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["c569_thales"] = thales(3, 5, 4.2, 7, [("A", "D", "$3$", -1), ("D", "B", "$2$", -1), ("A", "E", "$4{,}2$", 1)])
FIGURES["e569_thales_enonce"] = thales(3, 5, 4.5, 7.5, [("A", "D", "$3$", -1), ("D", "B", "$2$", -1), ("B", "C", "$10$", -1), ("D", "E", "?", 1)])
FIGURES["e569_thales_corrige"] = thales(3, 5, 4.5, 7.5, [("A", "D", "$3$", -1), ("D", "B", "$2$", -1), ("B", "C", "$10$", -1), ("D", "E", "$6$", 1), ("A", "E", "$4{,}5$", 1)],
                                        montre_reponse=True, rep="6")


# ------------------------------------------------------------------ triangle rectangle de l’exercice (6, 8, 10)
def triangle_exo(corrige):
    s = .45
    A, B, C = (0, 0), (0, 6 * s), (8 * s, 0)
    L = [r"\begin{tikzpicture}[font=\normalsize]"]
    L.append(r"\draw[geo,fill=otSky] %s -- %s -- %s -- cycle;" % (P(A), P(B), P(C)))
    L.append(angle_droit(A, B, C))
    L += [pt(A, "$A$", 225), pt(B, "$B$", 90), pt(C, "$C$", -10)]
    L.append(cote(A, B, "$6$", 1, .3))
    L.append(cote(A, C, "$8$", -1, .3))
    if corrige:
        L.append(cote(B, C, "$BC = 10$", 1, .45, "otGreenDark"))
        L += arc_angle(B, A, C, r=.5, txt=r"$\widehat{B}$", d=.85)
    else:
        L.append(cote(B, C, "?", 1, .35))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["e569_triangle_enonce"] = triangle_exo(False)
FIGURES["e569_triangle_corrige"] = triangle_exo(True)


def triangle_ds():
    s = .3
    A, B, C = (0, 0), (0, 5 * s), (12 * s, 0)
    L = [r"\begin{tikzpicture}[font=\normalsize]"]
    L.append(r"\draw[geo,fill=otSky] %s -- %s -- %s -- cycle;" % (P(A), P(B), P(C)))
    L.append(angle_droit(A, B, C))
    L.append(cote(A, B, "$5$", 1, .3))
    L.append(cote(A, C, "$12$", -1, .3))
    L.append(cote(B, C, "$13$", 1, .35, "otGreenDark"))
    L.append(r"\node[anchor=west,text=otGreenDark,font=\small] at (%s,%s) {$5^2 + 12^2 = 169 = 13^2$};" % (f(12 * s + .3), f(1.0)))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["e569_ds_triangle"] = triangle_ds()


# ------------------------------------------------------------------ courbe de f(x) = x² - 2x - 3 (lecture graphique)
def fexo(x):
    return x * x - 2 * x - 3


def repere(x0, x1, y0, y1, ux, uy, xt, yt, noms=("$x$", "$y$")):
    L = [r"\draw[grille,xstep=%s,ystep=%s] (%s,%s) grid (%s,%s);" % (f(ux), f(uy), f(x0 * ux), f(y0 * uy), f(x1 * ux), f(y1 * uy))]
    L.append(r"\draw[axe] (%s,0) -- (%s,0);" % (f(x0 * ux), f(x1 * ux + .4)))
    L.append(r"\draw[axe] (0,%s) -- (0,%s);" % (f(y0 * uy), f(y1 * uy + .4)))
    for k in xt:
        L.append(r"\draw[otMuted,line width=.5pt] (%s,-.07) -- (%s,.07);" % (f(k * ux), f(k * ux)))
        L.append(r"\node[grad,anchor=north,fill=white] at (%s,-.1) {$%s$};" % (f(k * ux), str(k)))
    for k in yt:
        L.append(r"\draw[otMuted,line width=.5pt] (-.07,%s) -- (.07,%s);" % (f(k * uy), f(k * uy)))
        L.append(r"\node[grad,anchor=east,fill=white] at (-.1,%s) {$%s$};" % (f(k * uy), str(k)))
    L.append(r"\node[text=otMuted,anchor=west] at (%s,0) {%s};" % (f(x1 * ux + .4), noms[0]))
    L.append(r"\node[text=otMuted,anchor=south] at (0,%s) {%s};" % (f(y1 * uy + .4), noms[1]))
    return L


def courbe(corrige, ux=.8, uy=.4):
    L = [r"\begin{tikzpicture}[font=\normalsize]"]
    L += repere(-2.5, 4.5, -4.8, 5.8, ux, uy, [-2, -1, 1, 2, 3, 4], [-4, -3, 2, 4])
    pts = " -- ".join(P((x / 20 * ux, fexo(x / 20) * uy)) for x in range(-40, 81))
    L.append(r"\draw[otNavy,line width=1.3pt] %s;" % pts)
    L.append(r"\fill[otNavy] %s circle (2pt) %s circle (2pt);" % (P((-2 * ux, fexo(-2) * uy)), P((4 * ux, fexo(4) * uy))))
    L.append(r"\node[text=otNavy,anchor=west] at (%s,%s) {$\mathcal{C}_f$};" % (f(4.15 * ux), f(fexo(4) * uy)))
    if corrige:
        L.append(r"\draw[otGreenDark,line width=.8pt,dash pattern=on 3pt off 2pt] (%s,%s) -- (%s,%s);" % (f(.08), f(-3 * uy), f(4.5 * ux), f(-3 * uy)))
        for x in (-1, 3):
            L.append(r"\fill[%s] (%s,0) circle (2.6pt);" % (ORANGE, f(x * ux)))
        for x in (0, 2):
            L.append(r"\fill[otGreenDark] (%s,%s) circle (2.6pt);" % (f(x * ux), f(-3 * uy)))
        L.append(r"\fill[otNavy] (%s,%s) circle (2.6pt);" % (f(1 * ux), f(-4 * uy)))
        L.append(r"\node[text=otNavy,anchor=north west,font=\small] at (%s,%s) {minimum $(1\,;-4)$};" % (f(1.15 * ux), f(-4.05 * uy)))
        L.append(r"\draw[%s,line width=3pt,opacity=.6] (%s,0) -- (%s,0);" % (ORANGE, f(-1 * ux), f(3 * ux)))
        L.append(r"\node[text=otGreenDark,anchor=south west,font=\small] at (%s,%s) {$y = -3$};" % (f(3.45 * ux), f(-2.95 * uy)))
        L.append(r"\node[text=%s,align=center,font=\small] at (%s,%s) {$f(x) < 0$\\sur $]-1\,;3[$};" % (ORANGE, f(1.6 * ux), f(2.9 * uy)))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["e569_courbe_enonce"] = courbe(False)
FIGURES["e569_courbe_corrige"] = courbe(True)


def lecture_cours():
    """Cours : lire une image et des antécédents sur une courbe (g(x) = -(x - 2)² + 4 sur [-0,5 ; 4,5])."""
    g = lambda x: -(x - 2) ** 2 + 4
    ux, uy = .9, .55
    L = [r"\begin{tikzpicture}[font=\normalsize]"]
    L += repere(-1, 5, -2.5, 4.8, ux, uy, [1, 2, 3, 4], [-2, 1, 2, 4])
    pts = " -- ".join(P((x / 20 * ux, g(x / 20) * uy)) for x in range(-12, 91))
    L.append(r"\draw[otNavy,line width=1.3pt] %s;" % pts)
    # image de 1 : 3
    L.append(r"\draw[otGreenDark,line width=.8pt,dash pattern=on 3pt off 2pt,-{Stealth[length=2mm]}] (%s,0) -- (%s,%s) -- (0,%s);" % (f(1 * ux), f(1 * ux), f(3 * uy), f(3 * uy)))
    L.append(r"\node[grad,anchor=east,text=otGreenDark,fill=white] at (-.1,%s) {$3$};" % f(3 * uy))
    # antécédents de 0 : 0 et 4
    for x in (0, 4):
        L.append(r"\fill[%s] (%s,0) circle (2.6pt);" % (ORANGE, f(x * ux)))
    L.append(r"\node[anchor=west,text=otGreenDark,font=\small,align=left] at (%s,%s) {image de $1$ : $3$};" % (f(2.2 * ux), f(4.5 * uy)))
    L.append(r"\node[anchor=north,text=%s,font=\small] at (%s,%s) {antécédents de $0$ : $0$ et $4$};" % (ORANGE, f(2.05 * ux), f(-.75 * uy)))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["c569_lecture"] = lecture_cours()


# ------------------------------------------------------------------ boîtes à moustaches
def boite(mini, q1, me, q3, maxi, x0, x1, pas, u=.55):
    L = [r"\begin{tikzpicture}[font=\normalsize,x=%scm]" % f(u)]
    L.append(r"\draw[axe] (%s,0) -- (%s,0);" % (f(x0 - .5), f(x1 + .8)))
    for k in range(x0, x1 + 1, pas):
        L.append(r"\draw[otMuted,line width=.5pt] (%s,-.07) -- (%s,.07);" % (f(k), f(k)))
        L.append(r"\node[grad,anchor=north] at (%s,-.1) {$%d$};" % (f(k), k))
    y0, y1 = .55, 1.25
    L.append(r"\draw[otNavy,line width=1pt,fill=otSky] (%s,%s) rectangle (%s,%s);" % (f(q1), f(y0), f(q3), f(y1)))
    L.append(r"\draw[%s,line width=1.6pt] (%s,%s) -- (%s,%s);" % (ORANGE, f(me), f(y0), f(me), f(y1)))
    ym = (y0 + y1) / 2
    L.append(r"\draw[otNavy,line width=1pt] (%s,%s) -- (%s,%s) (%s,%s) -- (%s,%s);" % (f(mini), f(ym), f(q1), f(ym), f(q3), f(ym), f(maxi), f(ym)))
    L.append(r"\draw[otNavy,line width=1pt] (%s,%s) -- (%s,%s) (%s,%s) -- (%s,%s);" % (f(mini), f(ym - .18), f(mini), f(ym + .18), f(maxi), f(ym - .18), f(maxi), f(ym + .18)))
    for v, t, a in ((mini, "min", "south"), (q1, "$Q_1$", "south"), (me, "$Me$", "south"), (q3, "$Q_3$", "south"), (maxi, "max", "south")):
        yy = y1 + .08 if t not in ("min", "max") else ym + .26
        L.append(r"\node[anchor=%s,font=\small,text=%s] at (%s,%s) {%s};" % (a, ORANGE if t == "$Me$" else "otNavy", f(v), f(yy), t))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["c569_boite"] = boite(2, 5, 8, 11, 16, 0, 18, 2, u=.47)
FIGURES["e569_boite"] = boite(8, 10, 12, 14, 18, 6, 20, 2)


# ------------------------------------------------------------------ calcul : fractions sur une barre de 12 parts
def fractions():
    w = .55
    L = [r"\begin{tikzpicture}[font=\normalsize]"]
    for k in range(12):
        coul = "otNavy!70" if k < 8 else ("otOrange!80" if k < 11 else "white")
        L.append(r"\draw[otMuted,line width=.6pt,fill=%s] (%s,0) rectangle (%s,.7);" % (coul, f(k * w), f((k + 1) * w)))
    L.append(r"\draw[otInk,line width=1pt] (0,0) rectangle (%s,.7);" % f(12 * w))
    L.append(r"\draw[otNavy,line width=.8pt,decorate,decoration={brace,amplitude=4pt}] (0,.82) -- (%s,.82);" % f(8 * w))
    L.append(r"\node[text=otNavy,anchor=south] at (%s,1.0) {$\frac{2}{3} = \frac{8}{12}$};" % f(4 * w))
    L.append(r"\draw[%s,line width=.8pt,decorate,decoration={brace,amplitude=4pt}] (%s,.82) -- (%s,.82);" % (ORANGE, f(8 * w), f(11 * w)))
    L.append(r"\node[text=%s,anchor=south] at (%s,1.0) {$\frac{1}{4} = \frac{3}{12}$};" % (ORANGE, f(9.5 * w)))
    L.append(r"\node[text=otGreenDark,anchor=north] at (%s,-.12) {coloriées : $8 + 3 = 11$ parts sur $12$, soit $\frac{11}{12}$};" % f(6 * w))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["e569_fractions"] = fractions()


# ------------------------------------------------------------------ calcul littéral : (x + 4)² en aires
def carre_somme():
    x, a = 2.6, 1.1
    L = [r"\begin{tikzpicture}[font=\normalsize]"]
    L.append(r"\draw[otNavy,line width=.9pt,fill=otSky] (0,0) rectangle (%s,%s);" % (f(x), f(x)))
    L.append(r"\draw[otNavy,line width=.9pt,fill=otOrange!25] (%s,0) rectangle (%s,%s);" % (f(x), f(x + a), f(x)))
    L.append(r"\draw[otNavy,line width=.9pt,fill=otOrange!25] (0,%s) rectangle (%s,%s);" % (f(x), f(x), f(x + a)))
    L.append(r"\draw[otNavy,line width=.9pt,fill=otGreen!30] (%s,%s) rectangle (%s,%s);" % (f(x), f(x), f(x + a), f(x + a)))
    L.append(r"\node at (%s,%s) {$x^2$};" % (f(x / 2), f(x / 2)))
    L.append(r"\node at (%s,%s) {$4x$};" % (f(x + a / 2), f(x / 2)))
    L.append(r"\node at (%s,%s) {$4x$};" % (f(x / 2), f(x + a / 2)))
    L.append(r"\node at (%s,%s) {$16$};" % (f(x + a / 2), f(x + a / 2)))
    L.append(r"\node[anchor=north,text=otMuted] at (%s,-.08) {$x$};" % f(x / 2))
    L.append(r"\node[anchor=north,text=otMuted] at (%s,-.08) {$4$};" % f(x + a / 2))
    L.append(r"\node[anchor=east,text=otMuted] at (-.08,%s) {$x$};" % f(x / 2))
    L.append(r"\node[anchor=east,text=otMuted] at (-.08,%s) {$4$};" % f(x + a / 2))
    L.append(r"\node[anchor=west,text=otGreenDark,align=left] at (%s,%s) {$(x + 4)^2$\\$= x^2 + 4x + 4x + 16$\\$= x^2 + 8x + 16$};" % (f(x + a + .4), f((x + a) / 2)))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["e569_carre_somme"] = carre_somme()


# ------------------------------------------------------------------ évolutions successives
def chaine(valeurs, coefs, titre):
    L = [r"\begin{tikzpicture}[font=\normalsize]"]
    for k, v in enumerate(valeurs):
        L.append(r"\node[draw=otNavy,fill=otSky,line width=.9pt,rounded corners=3pt,minimum width=1.4cm,minimum height=.8cm,text=otNavy] (v%d) at (%s,0) {%s};" % (k, f(k * 3.1), v))
    for k, c in enumerate(coefs):
        L.append(r"\draw[fl] (v%d.east) -- (v%d.west);" % (k, k + 1))
        L.append(r"\node[anchor=south,text=%s,font=\small] at (%s,.12) {%s};" % (ORANGE, f(k * 3.1 + 1.55), c))
    L.append(r"\node[anchor=north,text=otGreenDark,font=\small] at (%s,-.6) {%s};" % (f((len(valeurs) - 1) * 1.55), titre))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["e569_evolutions"] = chaine(["$100$", "$80$", "$96$"], [r"$-20\,\%$ : $\times 0{,}8$", r"$+20\,\%$ : $\times 1{,}2$"],
                                    r"$0{,}8 \times 1{,}2 = 0{,}96$ : baisse globale de $4\,\%$")


# ------------------------------------------------------------------ conversions : longueurs (× 10) et aires (× 100)
def conversions():
    unites = ["m", "dm", "cm", "mm"]
    L = [r"\begin{tikzpicture}[font=\normalsize]"]
    for r, (suff, coef, y) in enumerate([("", r"$\times 10$", 0), ("^2", r"$\times 100$", -1.45)]):
        for k, u in enumerate(unites):
            L.append(r"\node[draw=otNavy,fill=otSky,line width=.9pt,rounded corners=3pt,minimum width=1.25cm,minimum height=.75cm,text=otNavy] (u%d%d) at (%s,%s) {$\mathrm{%s}%s$};" % (r, k, f(k * 2.3), f(y), u, suff))
            if k:
                L.append(r"\draw[fl] (u%d%d.east) -- (u%d%d.west);" % (r, k - 1, r, k))
                L.append(r"\node[anchor=south,text=%s,font=\small] at (%s,%s) {%s};" % (ORANGE, f(k * 2.3 - 1.15), f(y + .12), coef))
    L.append(r"\node[anchor=north,text=otGreenDark,font=\small] at (3.45,-2.0) {$3\ \mathrm{m^2} = 3 \times 100 \times 100\ \mathrm{cm^2} = 30\,000\ \mathrm{cm^2}$};")
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["e569_conversions"] = conversions()


# ------------------------------------------------------------------ problème : plan de la chambre 4 m × 3 m
def chambre():
    s = 1.0
    A, B, C, D = (0, 0), (4 * s, 0), (4 * s, 3 * s), (0, 3 * s)
    L = [r"\begin{tikzpicture}[font=\normalsize]"]
    L.append(r"\draw[geo,fill=otSky] %s -- %s -- %s -- %s -- cycle;" % (P(A), P(B), P(C), P(D)))
    L.append(r"\draw[otGreenDark,line width=1.1pt] %s -- %s;" % (P(A), P(C)))
    L.append(angle_droit(B, A, C))
    L.append(cote(A, B, r"$4\ \mathrm{m}$", -1, .3))
    L.append(cote(B, C, r"$3\ \mathrm{m}$", -1, .45))
    a = math.atan2(3, 4)
    L.append(r"\node[text=otGreenDark,anchor=south east] at (%s,%s) {diagonale : $5\ \mathrm{m}$};"
             % (f(2.9 - .18 * math.sin(a)), f(2.175 + .18 * math.cos(a))))
    L.append(r"\node[text=otNavy,font=\small] at (2.75,.65) {sol : $12\ \mathrm{m^2}$};")
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["e569_chambre"] = chambre()


# ------------------------------------------------------------------ problème : deux forfaits
def forfaits(corrige, prix_a=15):
    ux, uy = .17, .17
    L = [r"\begin{tikzpicture}[font=\normalsize]"]
    L += repere(0, 40, 0, 25, ux, uy, [10, 20, 30, 40], [5, 10, 15, 20, 25], noms=(r"\small Go", r"\small prix (€)"))
    L.append(r"\draw[otNavy,line width=1.3pt] (0,%s) -- (%s,%s);" % (f(prix_a * uy), f(40 * ux), f(prix_a * uy)))
    L.append(r"\draw[otOrange,line width=1.3pt] (0,%s) -- (%s,%s);" % (f(5 * uy), f(40 * ux), f(25 * uy)))
    L.append(r"\node[text=otNavy,anchor=south west,font=\small] at (%s,%s) {forfait A};" % (f(28 * ux), f(prix_a * uy)))
    L.append(r"\node[text=%s,anchor=south east,font=\small] at (%s,%s) {forfait B};" % (ORANGE, f(36 * ux), f(23.5 * uy)))
    if corrige:
        L.append(r"\draw[aide] (%s,0) -- (%s,%s);" % (f(20 * ux), f(20 * ux), f(15 * uy)))
        L.append(r"\draw[aide] (%s,0) -- (%s,%s) -- (0,%s);" % (f(10 * ux), f(10 * ux), f(10 * uy), f(10 * uy)))
        L.append(r"\fill[otGreenDark] (%s,%s) circle (2.6pt);" % (f(20 * ux), f(15 * uy)))
        L.append(r"\fill[otGreenDark] (%s,%s) circle (2.6pt);" % (f(10 * ux), f(10 * uy)))
        L.append(r"\node[text=otGreenDark,anchor=north west,font=\small] at (%s,%s) {$(20\,;15)$};" % (f(20.6 * ux), f(14.6 * uy)))
    L.append(r"\end{tikzpicture}")
    return "\n".join(L)


FIGURES["e569_forfaits_enonce"] = forfaits(False)
FIGURES["e569_forfaits_corrige"] = forfaits(True)
