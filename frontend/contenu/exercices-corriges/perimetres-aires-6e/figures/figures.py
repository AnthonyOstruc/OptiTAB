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
# Exercice 1 : jardin clôturé, demi-périmètre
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
# Exercice 2 : roue de vélo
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
# Carreaux et contour d'une figure sur quadrillage (carte d'aperçu)
# ---------------------------------------------------------------------------
def rect(x0, y0, l, h):
    return {(x, y) for x in range(x0, x0 + l) for y in range(y0, y0 + h)}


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


def cases_tikz(cases, c, couleur):
    return [rf"\fill[{couleur}] ({f2(x * c)},{f2(y * c)}) rectangle ++({f2(c)},{f2(c)});" for (x, y) in sorted(cases)]


def trace_contour(cases, c, epaisseur="1.6pt", couleur="otNavy"):
    return [rf"\draw[{couleur}, line width={epaisseur}, line cap=round] ({f2(a[0] * c)},{f2(a[1] * c)}) -- ({f2(b[0] * c)},{f2(b[1] * c)});" for a, b in contour(cases)]


# ---------------------------------------------------------------------------
# Exercice 3 : 1 dm² = 100 cm²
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
# Exercice 4 : terrain 24 m × 15 m, potager 6 m × 6 m, portail 3 m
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
    themes = ["Périmètre d’un polygone", "Cercle et nombre $\\pi$", "Aires et unités d’aire", "Figures composées"]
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
    "jardin-rectangulaire-cloture-portail": jardin(),
    "demi-perimetre-rectangle-longueur-largeur": demi_perimetre(),
    "roue-de-velo-diametre": roue_diametre(),
    "perimetre-cercle-roue-deroulee": roue_deroulee(),
    "un-decimetre-carre-cent-centimetres-carres": decimetre_carre(),
    "plan-terrain-potager-portail": terrain(),
    "doubler-les-dimensions-aire-fois-4": doubler(),
    "carte-exercices-perimetres-aires-6e": carte(),
}
