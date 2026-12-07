# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les périmètres et les aires (6e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/perimetres-aires-6e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
figures sont à l'échelle : le pentagone de l'exercice 1 a vraiment les côtés
de l'énoncé, les plans respectent les proportions ; ../verifier.py recontrôle
les longueurs, les aires et les périmètres dessinés.
"""
from math import atan2, cos, pi, radians, sin, sqrt

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"


def f2(x):
    return f"{x:.3f}"


# ---------------------------------------------------------------------------
# Exercice 1 : pentagone ABCDE (AB = 5, BC = 3,1, CD = 2,8, DE = 4,2, EA = 3,5 cm)
# ---------------------------------------------------------------------------
COTES_PENTAGONE = [("A", "B", 5.0, "5 cm"), ("B", "C", 3.1, "31 mm"), ("C", "D", 2.8, "2,8 cm"),
                   ("D", "E", 4.2, "42 mm"), ("E", "A", 3.5, "3,5 cm")]


def pentagone():
    A = (0.0, 0.0)
    B = (5.0, 0.0)
    C = (B[0] + 3.1 * cos(radians(75)), B[1] + 3.1 * sin(radians(75)))
    E = (A[0] + 3.5 * cos(radians(100)), A[1] + 3.5 * sin(radians(100)))
    # D : intersection des cercles (C ; 2,8) et (E ; 4,2), la plus haute
    dx, dy = E[0] - C[0], E[1] - C[1]
    d = sqrt(dx * dx + dy * dy)
    a = (2.8 ** 2 - 4.2 ** 2 + d * d) / (2 * d)
    h = sqrt(2.8 ** 2 - a * a)
    mx, my = C[0] + a * dx / d, C[1] + a * dy / d
    D1 = (mx - h * dy / d, my + h * dx / d)
    D2 = (mx + h * dy / d, my - h * dx / d)
    D = D1 if D1[1] > D2[1] else D2
    return {"A": A, "B": B, "C": C, "D": D, "E": E}


def figure_pentagone():
    P = pentagone()
    gx = sum(p[0] for p in P.values()) / 5
    gy = sum(p[1] for p in P.values()) / 5
    t = [r"\begin{tikzpicture}"]
    t.append(r"\fill[otSky] " + " -- ".join(f"({f2(P[k][0])},{f2(P[k][1])})" for k in "ABCDE") + " -- cycle;")
    t.append(r"\draw[geoTrait] " + " -- ".join(f"({f2(P[k][0])},{f2(P[k][1])})" for k in "ABCDE") + " -- cycle;")
    for k in "ABCDE":
        x, y = P[k]
        ang = atan2(y - gy, x - gx)
        t.append(rf"\fill[otNavy] ({f2(x)},{f2(y)}) circle (1.6pt);")
        t.append(rf"\node[text=otInk] at ({f2(x + 0.32 * cos(ang))},{f2(y + 0.32 * sin(ang))}) {{${k}$}};")
    for p, q, _, lib in COTES_PENTAGONE:
        (x1, y1), (x2, y2) = P[p], P[q]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        nx, ny = -(y2 - y1), (x2 - x1)          # normale ; vers l'extérieur
        nn = sqrt(nx * nx + ny * ny)
        nx, ny = nx / nn, ny / nn
        if (mx - gx) * nx + (my - gy) * ny < 0:
            nx, ny = -nx, -ny
        ang = atan2(ny, nx)
        ancre = "west" if cos(ang) > 0.5 else "east" if cos(ang) < -0.5 else "south" if sin(ang) > 0 else "north"
        t.append(rf"\node[anchor={ancre}, text=otInk, inner sep=2pt] at ({f2(mx + 0.12 * nx)},{f2(my + 0.12 * ny)}) {{{lib}}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def contour_deplie():
    s = 0.45
    couleurs = ["otNavy", "otGreenDark", "otOrange!90!black", "otRed", "otMuted"]
    t = [r"\begin{tikzpicture}"]
    x = 0.0
    lettres = ["A", "B", "C", "D", "E", "A"]
    t.append(rf"\node[anchor=north, text=otInk, inner sep=2pt] at (0,-0.12) {{${lettres[0]}$}};")
    for k, (_, _, long, _) in enumerate(COTES_PENTAGONE):
        x2 = x + long * s
        c = couleurs[k]
        t.append(rf"\draw[{c}, line width=3pt] ({f2(x)},0) -- ({f2(x2)},0);")
        lib = f"{long:.1f}".replace(".", "{,}").replace("{,}0", "")
        t.append(rf"\node[anchor=south, text={c}, inner sep=2pt] at ({f2((x + x2) / 2)},0.12) {{${lib}$}};")
        t.append(rf"\draw[otInk, line width=0.7pt] ({f2(x2)},-0.1) -- ({f2(x2)},0.1);")
        t.append(rf"\node[anchor=north, text=otInk, inner sep=2pt] at ({f2(x2)},-0.12) {{${lettres[k + 1]}$}};")
        x = x2
    t.append(r"\draw[otInk, line width=0.7pt] (0,-0.1) -- (0,0.1);")
    t.append(rf"\draw[otMuted, line width=0.6pt, decorate, decoration={{brace, amplitude=5pt, mirror}}] (0,-0.62) -- ({f2(x)},-0.62) node[midway, below=6pt, text=otInk] {{périmètre : $5 + 3{{,}}1 + 2{{,}}8 + 4{{,}}2 + 3{{,}}5 = 18{{,}}6$ cm}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 2 : jardin clôturé, demi-périmètre
# ---------------------------------------------------------------------------
def jardin():
    s = 0.55
    L, H, porte, x0p = 12.5 * s, 8 * s, 1.5 * s, 7.0 * s
    t = [r"\begin{tikzpicture}"]
    t.append(rf"\fill[otGreen!14] (0,0) rectangle ({f2(L)},{f2(H)});")
    t.append(rf"\draw[otGreenDark, line width=2pt] ({f2(x0p)},0) -- (0,0) -- (0,{f2(H)}) -- ({f2(L)},{f2(H)}) -- ({f2(L)},0) -- ({f2(x0p + porte)},0);")
    t.append(rf"\draw[otOrange!90!black, line width=1.2pt] ({f2(x0p)},0) -- ({f2(x0p + porte * 0.92)},{f2(porte * 0.38)});")
    t.append(rf"\node[anchor=south, text=otOrange!80!black, font={PETIT}] at ({f2(x0p + porte / 2)},{f2(porte * 0.38 + 0.08)}) {{portail}};")
    t.append(rf"\node[text=otGreenDark, font={TXT}] at ({f2(L / 2)},{f2(H * 0.6)}) {{jardin}};")
    t.append(rf"\coordinate (O) at (0,0); \coordinate (X) at ({f2(L)},0); \coordinate (Y) at (0,{f2(H)});")
    t.append(rf"\coordinate (P1) at ({f2(x0p)},0); \coordinate (P2) at ({f2(x0p + porte)},0);")
    t.append(r"\cote[1.25]{X}{O}{$12{,}5$ m}")
    t.append(r"\cote[0.45]{O}{Y}{$8$ m}")
    t.append(rf"\draw[otMuted!70, line width=0.4pt] ({f2(x0p)},-0.05) -- ({f2(x0p)},-0.5) ({f2(x0p + porte)},-0.05) -- ({f2(x0p + porte)},-0.5);")
    t.append(rf"\draw[cote] ({f2(x0p)},-0.38) -- ({f2(x0p + porte)},-0.38);")
    t.append(rf"\node[anchor=north, text=otInk, inner sep=2pt] at ({f2(x0p + porte / 2)},-0.48) {{$1{{,}}5$ m}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def demi_perimetre():
    s = 0.42
    L, H = 9 * s, 6 * s
    t = [r"\begin{tikzpicture}"]
    t.append(rf"\fill[otSky] (0,0) rectangle ({f2(L)},{f2(H)});")
    t.append(rf"\draw[otNavy!45, line width=1pt] (0,0) rectangle ({f2(L)},{f2(H)});")
    t.append(rf"\draw[otGreenDark, line width=2.6pt] (0,0) -- ({f2(L)},0) -- ({f2(L)},{f2(H)});")
    t.append(rf"\node[anchor=north, text=otGreenDark, inner sep=3pt] at ({f2(L / 2)},-0.06) {{$L = 9$ cm}};")
    t.append(rf"\node[anchor=west, text=otGreenDark, inner sep=3pt] at ({f2(L + 0.06)},{f2(H / 2)}) {{$\ell$}};")
    t.append(rf"\node[anchor=north, text=otInk, align=center, font={PETIT}] at ({f2(L / 2)},-0.75) {{en vert, la moitié du contour :\\$L + \ell = 30 \div 2 = 15$ cm}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 3 : roue de vélo
# ---------------------------------------------------------------------------
def roue(cx, cy, r, rayons=True, point=None):
    t = []
    if rayons:
        for k in range(12):
            a = k * pi / 6
            t.append(rf"\draw[otMuted!60, line width=0.4pt] ({f2(cx)},{f2(cy)}) -- ({f2(cx + 0.9 * r * cos(a))},{f2(cy + 0.9 * r * sin(a))});")
    t.append(rf"\draw[otInk, line width={max(2.0, r * 2.2):.1f}pt] ({f2(cx)},{f2(cy)}) circle ({f2(r * 0.95)});")
    t.append(rf"\fill[otNavy] ({f2(cx)},{f2(cy)}) circle (1.8pt);")
    if point is not None:
        t.append(rf"\fill[otGreenDark] ({f2(cx + r * cos(point))},{f2(cy + r * sin(point))}) circle (2.6pt);")
    return t


def roue_diametre():
    r = 1.6
    t = [r"\begin{tikzpicture}"]
    t += roue(0, 0, r)
    t.append(rf"\draw[otOrange!90!black, line width=1.1pt] ({f2(-r)},0) -- ({f2(r)},0);")
    t.append(rf"\draw[otMuted!70, line width=0.4pt] ({f2(-r)},0) -- ({f2(-r)},{f2(-r - 0.55)}) ({f2(r)},0) -- ({f2(r)},{f2(-r - 0.55)});")
    t.append(rf"\draw[cote] ({f2(-r)},{f2(-r - 0.4)}) -- ({f2(r)},{f2(-r - 0.4)}) node[midway, coteTexte] {{$70$ cm}};")
    t.append(rf"\node[anchor=north, text=otOrange!80!black, font={PETIT}] at (0,{f2(-r - 0.62)}) {{diamètre de la roue}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def roue_deroulee():
    r = 0.7                                # diamètre dessiné 1,4 cm pour 70 cm
    tour = pi * 2 * r
    t = [r"\begin{tikzpicture}"]
    t.append(rf"\draw[otMuted, line width=0.8pt] (-0.5,0) -- ({f2(tour + 1.2)},0);")
    t += roue(0, r, r, rayons=True, point=-pi / 2)
    t += roue(tour, r, r, rayons=True, point=-pi / 2)
    t.append(rf"\draw[otGreenDark, line width=3pt] (0,0) -- ({f2(tour)},0);")
    t.append(rf"\draw[otMuted, line width=0.8pt, -{{Stealth[length=2mm]}}, dash pattern=on 3pt off 2pt] ({f2(r * 1.25)},{f2(r * 1.9)}) .. controls ({f2(tour * 0.4)},{f2(r * 2.6)}) and ({f2(tour * 0.6)},{f2(r * 2.6)}) .. ({f2(tour - r * 1.25)},{f2(r * 1.9)});")
    t.append(rf"\node[anchor=south, text=otMuted, font={PETIT}] at ({f2(tour / 2)},{f2(r * 2.45)}) {{un tour de roue}};")
    t.append(rf"\node[anchor=north, text=otGreenDark, inner sep=4pt] at ({f2(tour / 2)},-0.05) {{$\pi \times 70 \approx 219{{,}}9$ cm}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 4 : stade et fenêtre
# ---------------------------------------------------------------------------
def stade():
    s = 0.04
    L, D = 100 * s, 60 * s
    R = D / 2
    t = [r"\begin{tikzpicture}"]
    chemin = (f"(0,0) -- ({f2(L)},0) arc[start angle=-90, end angle=90, radius={f2(R)}] "
              f"-- (0,{f2(D)}) arc[start angle=90, end angle=270, radius={f2(R)}] -- cycle")
    t.append(rf"\fill[otGreen!18] {chemin};")
    t.append(rf"\draw[otOrange!90!black, line width=2.4pt] {chemin};")
    t.append(rf"\draw[guide] (0,0) -- (0,{f2(D)}) ({f2(L)},0) -- ({f2(L)},{f2(D)});")
    t.append(rf"\coordinate (A) at (0,{f2(D)}); \coordinate (B) at ({f2(L)},{f2(D)});")
    t.append(r"\cote[0.5]{A}{B}{$100$ m}")
    t.append(rf"\coordinate (C) at ({f2(L + R)},0); \coordinate (E) at ({f2(L + R)},{f2(D)});")
    t.append(rf"\draw[otMuted!70, line width=0.4pt] ({f2(L)},0) -- ({f2(L + R + 0.6)},0) ({f2(L)},{f2(D)}) -- ({f2(L + R + 0.6)},{f2(D)});")
    t.append(rf"\draw[cote] ({f2(L + R + 0.45)},0) -- ({f2(L + R + 0.45)},{f2(D)}) node[midway, coteTexte] {{$60$ m}};")
    t.append(rf"\node[text=otGreenDark, font={TXT}] at ({f2(L / 2)},{f2(R)}) {{terrain}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def fenetre():
    s = 1.6
    l, h = 1.0 * s, 1.5 * s
    r = l / 2
    t = [r"\begin{tikzpicture}"]
    chemin = f"(0,0) -- ({f2(l)},0) -- ({f2(l)},{f2(h)}) arc[start angle=0, end angle=180, radius={f2(r)}] -- cycle"
    t.append(rf"\fill[otSky] {chemin};")
    t.append(rf"\draw[otMuted, line width=0.7pt] (0,{f2(h)}) -- ({f2(l)},{f2(h)}) ({f2(l / 2)},0) -- ({f2(l / 2)},{f2(h)});")
    t.append(rf"\draw[otNavy, line width=2pt, line join=round] {chemin};")
    t.append(rf"\coordinate (O) at (0,0); \coordinate (X) at ({f2(l)},0); \coordinate (Y) at (0,{f2(h)});")
    t.append(r"\cote[0.45]{X}{O}{$1$ m}")
    t.append(r"\cote[0.45]{O}{Y}{$1{,}5$ m}")
    t.append(rf"\draw[otMuted, line width=0.6pt] ({f2(l / 2 + r * cos(radians(40)))},{f2(h + r * sin(radians(40)))}) -- ({f2(l + 0.55)},{f2(h + r * 0.95)});")
    t.append(rf"\node[anchor=west, text=otInk, font={PETIT}] at ({f2(l + 0.55)},{f2(h + r * 0.95)}) {{demi-cercle}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def stade_cercle():
    s = 0.04
    L, D = 100 * s, 60 * s
    R = D / 2
    t = [r"\begin{tikzpicture}"]
    # les deux lignes droites
    t.append(rf"\draw[otNavy, line width=2.4pt] (0,{f2(D)}) -- ({f2(L)},{f2(D)});")
    t.append(rf"\draw[otNavy, line width=2.4pt] (0,0) -- ({f2(L)},0);")
    t.append(rf"\node[anchor=south, text=otNavy] at ({f2(L / 2)},{f2(D + 0.08)}) {{$100$ m}};")
    t.append(rf"\node[anchor=south, text=otNavy] at ({f2(L / 2)},0.08) {{$100$ m}};")
    # les deux demi-cercles rassemblés en un cercle
    cx = L + 1.0 + R
    t.append(rf"\draw[otOrange!90!black, line width=2.4pt] ({f2(cx)},{f2(D)}) arc[start angle=90, end angle=270, radius={f2(R)}];")
    t.append(rf"\draw[otGreenDark, line width=2.4pt] ({f2(cx)},0) arc[start angle=-90, end angle=90, radius={f2(R)}];")
    t.append(rf"\draw[guide] ({f2(cx - R)},{f2(R)}) -- ({f2(cx + R)},{f2(R)});")
    t.append(rf"\node[anchor=south, text=otInk, fill=white, inner sep=1pt] at ({f2(cx)},{f2(R + 0.06)}) {{$60$ m}};")
    t.append(rf"\node[anchor=north, text=otInk, align=center, font={PETIT}] at ({f2(cx)},-0.15) {{deux demi-cercles\\= un cercle : $\pi \times 60$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 5 : figures sur quadrillage (mêmes figures que l'outil)
# ---------------------------------------------------------------------------
def rect(x0, y0, l, h):
    return {(x, y) for x in range(x0, x0 + l) for y in range(y0, y0 + h)}


FIG_A = rect(0, 0, 4, 3)
FIG_B = rect(5, 0, 5, 1) | rect(5, 1, 4, 1) | rect(5, 2, 3, 1)
FIG_C = rect(11, 0, 5, 1) | rect(11, 1, 1, 2) | rect(13, 1, 1, 2) | rect(15, 1, 1, 3)


def contour(cases):
    """Segments unitaires du contour d'un ensemble de cases (x, y) — y vers le haut."""
    seg = []
    for (x, y) in cases:
        if (x, y + 1) not in cases:
            seg.append(((x, y + 1), (x + 1, y + 1)))
        if (x, y - 1) not in cases:
            seg.append(((x, y), (x + 1, y)))
        if (x - 1, y) not in cases:
            seg.append(((x, y), (x, y + 1)))
        if (x + 1, y) not in cases:
            seg.append(((x + 1, y), (x + 1, y + 1)))
    return seg


def grille(c, x0, x1, y0, y1):
    return [rf"\draw[otRule, line width=0.5pt] ({f2(x0 * c)},{f2(y0 * c)}) grid[step={f2(c)}] ({f2(x1 * c)},{f2(y1 * c)});"]


def cases_tikz(cases, c, couleur):
    return [rf"\fill[{couleur}] ({f2(x * c)},{f2(y * c)}) rectangle ++({f2(c)},{f2(c)});" for (x, y) in sorted(cases)]


def trace_contour(cases, c, epaisseur="1.6pt", couleur="otNavy"):
    return [rf"\draw[{couleur}, line width={epaisseur}, line cap=round] ({f2(a[0] * c)},{f2(a[1] * c)}) -- ({f2(b[0] * c)},{f2(b[1] * c)});" for a, b in contour(cases)]


def figures_quadrillage():
    c = 0.4
    t = [r"\begin{tikzpicture}"]
    t += grille(c, -0.5, 20.5, -0.5, 4.5)
    for cases, coul in ((FIG_A, "otNavy!30"), (FIG_B, "otGreen!40"), (FIG_C, "otOrange!40")):
        t += cases_tikz(cases, c, coul)
        t += trace_contour(cases, c, "1.1pt")
    # triangle D, angle droit en bas à gauche
    t.append(rf"\fill[otRed!25] ({f2(17 * c)},0) -- ({f2(20 * c)},0) -- ({f2(17 * c)},{f2(3 * c)}) -- cycle;")
    t.append(rf"\draw[otNavy, line width=1.1pt, line join=round] ({f2(17 * c)},0) -- ({f2(20 * c)},0) -- ({f2(17 * c)},{f2(3 * c)}) -- cycle;")
    for lib, x in (("A", 2), ("B", 7.5), ("C", 13.5), ("D", 18.5)):
        t.append(rf"\node[anchor=north, text=otInk, font=\bfseries] at ({f2(x * c)},{f2(-0.55 * c)}) {{${lib}$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def perimetres_quadrillage():
    c = 0.45
    t = [r"\begin{tikzpicture}"]
    t += grille(c, -0.5, 16.5, -0.5, 4.5)
    for cases, coul, lib, x, p in ((FIG_A, "otNavy!30", "A", 2, 14), (FIG_B, "otGreen!40", "B", 7.5, 16), (FIG_C, "otOrange!40", "C", 13.5, 26)):
        t += cases_tikz(cases, c, coul)
        t += trace_contour(cases, c, "2.2pt", "otNavy!80!black")
        t.append(rf"\node[anchor=north, text=otInk, align=center, font={PETIT}] at ({f2(x * c)},{f2(-0.6 * c)}) {{${lib}$ : 12 carreaux\\périmètre {p}}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def triangle_demi_carreaux():
    c = 0.75
    t = [r"\begin{tikzpicture}"]
    t += grille(c, 0, 3, 0, 3)
    for (x, y) in [(0, 0), (1, 0), (0, 1)]:
        t.append(rf"\fill[otNavy!35] ({f2(x * c)},{f2(y * c)}) rectangle ++({f2(c)},{f2(c)});")
    for (x, y) in [(2, 0), (1, 1), (0, 2)]:
        t.append(rf"\fill[otGreen!55] ({f2(x * c)},{f2(y * c)}) -- ({f2((x + 1) * c)},{f2(y * c)}) -- ({f2(x * c)},{f2((y + 1) * c)}) -- cycle;")
    t.append(rf"\draw[otRule, line width=0.5pt] (0,0) grid[step={f2(c)}] ({f2(3 * c)},{f2(3 * c)});")
    t.append(rf"\draw[guide] ({f2(3 * c)},0) -- ({f2(3 * c)},{f2(3 * c)}) -- (0,{f2(3 * c)});")
    t.append(rf"\draw[otNavy, line width=1.3pt, line join=round] (0,0) -- ({f2(3 * c)},0) -- (0,{f2(3 * c)}) -- cycle;")
    x0 = 3 * c + 0.45
    t.append(rf"\fill[otNavy!35] ({f2(x0)},1.55) rectangle ++(0.32,0.32);")
    t.append(rf"\node[anchor=west, text=otInk, font={PETIT}] at ({f2(x0 + 0.42)},1.71) {{3 carreaux entiers}};")
    t.append(rf"\fill[otGreen!55] ({f2(x0)},0.95) -- ++(0.32,0) -- ++(-0.32,0.32) -- cycle;")
    t.append(rf"\node[anchor=west, text=otInk, font={PETIT}] at ({f2(x0 + 0.42)},1.11) {{3 demi-carreaux}};")
    t.append(rf"\node[anchor=west, text=otInk] at ({f2(x0)},0.35) {{$3 + 1{{,}}5 = 4{{,}}5$ carreaux}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 6 : 1 dm² = 100 cm²
# ---------------------------------------------------------------------------
def decimetre_carre():
    c = 0.3
    t = [r"\begin{tikzpicture}"]
    t.append(rf"\fill[otSky] (0,0) rectangle ({f2(10 * c)},{f2(10 * c)});")
    t.append(rf"\fill[otOrange!55] (0,{f2(9 * c)}) rectangle ({f2(c)},{f2(10 * c)});")
    t.append(rf"\draw[otNavy!40, line width=0.4pt] (0,0) grid[step={f2(c)}] ({f2(10 * c)},{f2(10 * c)});")
    t.append(rf"\draw[otNavy, line width=1.3pt] (0,0) rectangle ({f2(10 * c)},{f2(10 * c)});")
    t.append(rf"\coordinate (O) at (0,0); \coordinate (X) at ({f2(10 * c)},0); \coordinate (Y) at (0,{f2(10 * c)});")
    t.append(r"\cote[0.45]{X}{O}{$1$ dm $= 10$ cm}")
    t.append(r"\cote[0.45]{O}{Y}{$10$ cm}")
    xl = 10 * c + 0.45
    t.append(rf"\draw[otOrange!85!black, line width=0.8pt, -{{Stealth[length=2mm]}}] (0.75,{f2(10 * c + 0.42)}) -- ({f2(0.55 * c)},{f2(10 * c + 0.05)});")
    t.append(rf"\node[anchor=west, text=otOrange!80!black, font={PETIT}] at (0.8,{f2(10 * c + 0.42)}) {{1 cm²}};")
    t.append(rf"\node[anchor=west, text=otInk, align=left] at ({f2(xl + 0.05)},{f2(4.5 * c)}) {{10 rangées\\de 10 cm² :\\$1$ dm² $= 100$ cm²}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 7 : pièce en L (8 m × 6 m privé d'un coin de 3 m × 2 m)
# ---------------------------------------------------------------------------
def contour_L(s, x0=0.0):
    pts = [(0, 0), (8, 0), (8, 4), (5, 4), (5, 6), (0, 6)]
    return " -- ".join(f"({f2(x0 + x * s)},{f2(y * s)})" for x, y in pts) + " -- cycle"


def plan_L():
    s = 0.55
    t = [r"\begin{tikzpicture}"]
    t.append(rf"\fill[otSky] {contour_L(s)};")
    t.append(rf"\draw[otNavy, line width=2.4pt, line join=miter] {contour_L(s)};")
    t.append(rf"\coordinate (O) at (0,0); \coordinate (X) at ({f2(8 * s)},0); \coordinate (Y) at (0,{f2(6 * s)});")
    t.append(rf"\coordinate (H1) at ({f2(5 * s)},{f2(6 * s)}); \coordinate (H2) at ({f2(8 * s)},{f2(6 * s)});")
    t.append(rf"\coordinate (D1) at ({f2(8 * s)},{f2(6 * s)}); \coordinate (D2) at ({f2(8 * s)},{f2(4 * s)});")
    t.append(r"\cote[0.5]{X}{O}{$8$ m}")
    t.append(r"\cote[0.5]{O}{Y}{$6$ m}")
    t.append(rf"\draw[guide] ({f2(5 * s)},{f2(6 * s)}) -- ({f2(8 * s)},{f2(6 * s)}) -- ({f2(8 * s)},{f2(4 * s)});")
    t.append(r"\cote[0.45]{H1}{H2}{$3$ m}")
    t.append(r"\cote[0.45]{D1}{D2}{$2$ m}")
    t.append(rf"\node[text=otNavy, font={TXT}] at ({f2(3 * s)},{f2(2.6 * s)}) {{pièce}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def deux_methodes():
    s = 0.4
    d = 8 * s + 1.3
    t = [r"\begin{tikzpicture}"]
    # découpage
    t.append(rf"\fill[otNavy!22] (0,0) rectangle ({f2(8 * s)},{f2(4 * s)});")
    t.append(rf"\fill[otGreen!35] (0,{f2(4 * s)}) rectangle ({f2(5 * s)},{f2(6 * s)});")
    t.append(rf"\draw[otNavy, line width=1.8pt, line join=miter] {contour_L(s)};")
    t.append(rf"\draw[otNavy, line width=0.8pt, dash pattern=on 3pt off 2pt] (0,{f2(4 * s)}) -- ({f2(5 * s)},{f2(4 * s)});")
    t.append(rf"\node[text=otInk, font={PETIT}] at ({f2(4 * s)},{f2(2 * s)}) {{$8 \times 4 = 32$}};")
    t.append(rf"\node[text=otInk, font={PETIT}] at ({f2(2.5 * s)},{f2(5 * s)}) {{$5 \times 2 = 10$}};")
    t.append(rf"\node[anchor=north, text=otInk] at ({f2(4 * s)},-0.15) {{$32 + 10 = 42$ m²}};")
    # grand rectangle moins le coin
    t.append(rf"\fill[otNavy!22] ({f2(d)},0) rectangle ({f2(d + 8 * s)},{f2(6 * s)});")
    t.append(rf"\fill[white] ({f2(d + 5 * s)},{f2(4 * s)}) rectangle ({f2(d + 8 * s)},{f2(6 * s)});")
    t.append(rf"\fill[pattern=north east lines, pattern color=otRed!70] ({f2(d + 5 * s)},{f2(4 * s)}) rectangle ({f2(d + 8 * s)},{f2(6 * s)});")
    t.append(rf"\draw[otRed!80, line width=1pt, dash pattern=on 3pt off 2pt] ({f2(d + 5 * s)},{f2(4 * s)}) rectangle ({f2(d + 8 * s)},{f2(6 * s)});")
    t.append(rf"\draw[otNavy, line width=1.8pt, line join=miter] {contour_L(s, d)};")
    t.append(rf"\node[text=otInk, font={PETIT}] at ({f2(d + 3 * s)},{f2(2 * s)}) {{$8 \times 6 = 48$}};")
    t.append(rf"\node[anchor=south, text=otRed!85!black, font={PETIT}, fill=white, inner sep=1.5pt] at ({f2(d + 6.5 * s)},{f2(6 * s + 0.1)}) {{$3 \times 2 = 6$}};")
    t.append(rf"\node[anchor=north, text=otInk] at ({f2(d + 4 * s)},-0.15) {{$48 - 6 = 42$ m²}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 8 : terrain 24 m × 15 m, potager 6 m × 6 m, portail 3 m
# ---------------------------------------------------------------------------
def terrain():
    s = 0.3
    L, H, p = 24 * s, 15 * s, 6 * s
    x0p, porte = 17 * s, 3 * s
    t = [r"\begin{tikzpicture}"]
    t.append(rf"\fill[otGreen!16] (0,0) rectangle ({f2(L)},{f2(H)});")
    t.append(rf"\fill[otOrange!30] (0,{f2(H - p)}) rectangle ({f2(p)},{f2(H)});")
    t.append(rf"\draw[otOrange!90!black, line width=1pt] (0,{f2(H - p)}) rectangle ({f2(p)},{f2(H)});")
    t.append(rf"\node[text=otOrange!80!black, font={PETIT}] at ({f2(p / 2)},{f2(H - p / 2)}) {{potager}};")
    t.append(rf"\node[text=otGreenDark, font={TXT}] at ({f2(L * 0.58)},{f2(H * 0.45)}) {{gazon}};")
    t.append(rf"\draw[otGreenDark, line width=2pt] ({f2(x0p)},0) -- (0,0) -- (0,{f2(H)}) -- ({f2(L)},{f2(H)}) -- ({f2(L)},0) -- ({f2(x0p + porte)},0);")
    t.append(rf"\draw[otOrange!90!black, line width=1.2pt] ({f2(x0p)},0) -- ({f2(x0p + porte * 0.92)},{f2(porte * 0.38)});")
    t.append(rf"\coordinate (O) at (0,0); \coordinate (X) at ({f2(L)},0); \coordinate (Y) at (0,{f2(H)});")
    t.append(rf"\coordinate (P1) at ({f2(x0p)},0); \coordinate (P2) at ({f2(x0p + porte)},0);")
    t.append(rf"\coordinate (Q1) at (0,{f2(H)}); \coordinate (Q2) at ({f2(p)},{f2(H)});")
    t.append(r"\cote[0.95]{X}{O}{$24$ m}")
    t.append(r"\cote[0.45]{O}{Y}{$15$ m}")
    t.append(r"\cote[0.4]{P2}{P1}{$3$ m}")
    t.append(r"\cote[0.4]{Q1}{Q2}{$6$ m}")
    t.append(rf"\node[anchor=south, text=otOrange!80!black, font={PETIT}] at ({f2(x0p + porte / 2)},{f2(porte * 0.38 + 0.08)}) {{portail}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def doubler():
    l, h = 1.6, 1.0
    d = l + 1.4
    t = [r"\begin{tikzpicture}"]
    t.append(rf"\fill[otNavy!25] (0,0) rectangle ({f2(l)},{f2(h)});")
    t.append(rf"\draw[otNavy, line width=1.2pt] (0,0) rectangle ({f2(l)},{f2(h)});")
    t.append(rf"\node[anchor=north, text=otInk] at ({f2(l / 2)},-0.08) {{$L$}};")
    t.append(rf"\node[anchor=east, text=otInk] at (-0.08,{f2(h / 2)}) {{$\ell$}};")
    t.append(rf"\draw[otMuted, line width=0.9pt, -{{Stealth[length=2.2mm]}}] ({f2(l + 0.35)},{f2(h / 2)}) -- ({f2(d - 0.35)},{f2(h / 2)});")
    for i in range(2):
        for j in range(2):
            t.append(rf"\fill[otNavy!25] ({f2(d + i * l)},{f2(j * h)}) rectangle ++({f2(l)},{f2(h)});")
    t.append(rf"\draw[otNavy, line width=0.8pt, dash pattern=on 3pt off 2pt] ({f2(d + l)},0) -- ({f2(d + l)},{f2(2 * h)}) ({f2(d)},{f2(h)}) -- ({f2(d + 2 * l)},{f2(h)});")
    t.append(rf"\draw[otNavy, line width=1.2pt] ({f2(d)},0) rectangle ({f2(d + 2 * l)},{f2(2 * h)});")
    t.append(rf"\node[anchor=north, text=otInk] at ({f2(d + l)},-0.08) {{$2 \times L$}};")
    t.append(rf"\node[anchor=west, text=otInk] at ({f2(d + 2 * l + 0.08)},{f2(h)}) {{$2 \times \ell$}};")
    t.append(rf"\node[anchor=north, text=otGreenDark, font={TXT}] at ({f2(d + l)},-0.6) {{4 fois l’aire de départ}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Périmètres et aires};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 6e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Périmètre d’un polygone", "Cercle et nombre $\\pi$", "Aires sur quadrillage", "Figures composées"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # à droite : une figure en L sur quadrillage et un cercle
    c, ox, oy = 0.36, 5.55, 0.7
    cases = rect(0, 0, 6, 2) | rect(0, 2, 3, 3)
    t.append(rf"\draw[otRule, line width=0.5pt] ({f2(ox - 0.2)},{f2(oy - 0.2)}) grid[step={f2(c)}] ({f2(ox + 6 * c + 0.2)},{f2(oy + 5 * c + 0.2)});")
    t.append(rf"\begin{{scope}}[shift={{({f2(ox)},{f2(oy)})}}]")
    t += cases_tikz(cases, c, "otNavy!28")
    t += trace_contour(cases, c, "1.4pt")
    t.append(r"\end{scope}")
    t.append(rf"\fill[white] ({f2(ox + 4.6 * c)},{f2(oy + 3.6 * c)}) circle (0.5);")
    t.append(rf"\draw[otOrange!90!black, line width=1.6pt] ({f2(ox + 4.6 * c)},{f2(oy + 3.6 * c)}) circle (0.46);")
    t.append(rf"\draw[otOrange!90!black, line width=0.8pt] ({f2(ox + 4.6 * c - 0.46)},{f2(oy + 3.6 * c)}) -- ({f2(ox + 4.6 * c + 0.46)},{f2(oy + 3.6 * c)});")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "polygone-perimetre-cotes-en-cm-et-mm": figure_pentagone(),
    "perimetre-polygone-contour-deplie": contour_deplie(),
    "jardin-rectangulaire-cloture-portail": jardin(),
    "demi-perimetre-rectangle-longueur-largeur": demi_perimetre(),
    "roue-de-velo-diametre": roue_diametre(),
    "perimetre-cercle-roue-deroulee": roue_deroulee(),
    "piste-stade-deux-demi-cercles": stade(),
    "fenetre-demi-cercle-contour": fenetre(),
    "stade-deux-demi-cercles-un-cercle": stade_cercle(),
    "figures-quadrillage-meme-aire": figures_quadrillage(),
    "perimetre-quadrillage-contour-compte": perimetres_quadrillage(),
    "aire-triangle-demi-carreaux": triangle_demi_carreaux(),
    "un-decimetre-carre-cent-centimetres-carres": decimetre_carre(),
    "plan-piece-en-l-dimensions": plan_L(),
    "aire-figure-composee-deux-methodes": deux_methodes(),
    "plan-terrain-potager-portail": terrain(),
    "doubler-les-dimensions-aire-fois-4": doubler(),
    "carte-exercices-perimetres-aires-6e": carte(),
}
