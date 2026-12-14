# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de mécanique des fluides : statique et Bernoulli » (supérieur).

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges-physique-superieur/mecanique-des-fluides-statique-et-bernoulli --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
dessins sont à l'échelle (échelle indiquée quand elle compte) et les courbes
sont calculées à partir des données ci-dessous, que ../verifier.py recalcule
et compare au texte de la page.

Conventions : eau en bleu ciel, forces en rouge (flèche partant du point
d'application), vitesses en orange, cotes en gris ; courbes : la grandeur
étudiée en bleu, une limite ou un seuil en rouge pointillé.

La page a 4 exercices : ex1_* (pression dans un lac, force sur un barrage),
ex2_* (atmosphère isotherme, ballon-sonde), ex3_* (vidange d'un réservoir,
Torricelli) et ex4_* (type concours : tube de Venturi, débit et cavitation).
"""
from math import exp, log, pi, sqrt

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
BLEU = "otNavy"
ORANGE = "otOrange!85!black"
ROUGE = "otRed"
VERT = "otGreenDark"
EAU = "otSky"
PAROI = "otInk, line width=0.9pt"
FORCE = f"{ROUGE}, line width=1.2pt, -{{Stealth[length=2.6mm]}}"
VITESSE = f"{ORANGE}, line width=1.2pt, -{{Stealth[length=2.6mm]}}"
COTE = "otMuted, line width=0.6pt, {Stealth[length=1.8mm]}-{Stealth[length=1.8mm]}"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
G = 9.81                       # m/s²
RHO = 1.0e3                    # kg/m³ : eau
P0 = 1.013e5                   # Pa
# exercice 1 : lac et barrage
EX1_H, EX1_L = 20.0, 50.0      # m
EX1_PFOND = P0 + RHO * G * EX1_H
EX1_F = RHO * G * EX1_L * EX1_H ** 2 / 2
EX1_ZC = EX1_H / 3
# exercice 2 : atmosphère isotherme et ballon-sonde
EX2_T, EX2_M, R_GP = 288.0, 29e-3, 8.314
EX2_MHE, EX2_V = 4.0e-3, 10.0
EX2_HAUT = R_GP * EX2_T / (EX2_M * G)            # hauteur d'échelle, m
EX2_EVEREST = 8849.0
EX2_RHO_AIR = P0 * EX2_M / (R_GP * EX2_T)
EX2_RHO_HE = P0 * EX2_MHE / (R_GP * EX2_T)
EX2_PI = EX2_RHO_AIR * EX2_V * G                 # poussée d'Archimède au sol
EX2_PHE = EX2_RHO_HE * EX2_V * G                 # poids de l'hélium
EX2_MMAX = (EX2_RHO_AIR - EX2_RHO_HE) * EX2_V    # masse maximale soulevée (enveloppe et charge)
# exercice 3 : vidange d'un réservoir
EX3_D, EX3_DTROU, EX3_H = 1.0, 1.0e-2, 2.0       # m
EX3_S, EX3_s = pi * EX3_D ** 2 / 4, pi * EX3_DTROU ** 2 / 4
EX3_V0 = sqrt(2 * G * EX3_H)
EX3_Q0 = EX3_s * EX3_V0
EX3_T = EX3_S / EX3_s * sqrt(2 * EX3_H / G)      # durée de la vidange, s
EX3_TMOITIE = EX3_T * (1 - 1 / sqrt(2))          # première moitié du volume
# exercice 4 : tube de Venturi
EX4_D1, EX4_D2, EX4_DH = 0.10, 0.050, 0.10       # m
EX4_RHOHG = 13.6e3
EX4_S1, EX4_S2 = pi * EX4_D1 ** 2 / 4, pi * EX4_D2 ** 2 / 4
EX4_DP = (EX4_RHOHG - RHO) * G * EX4_DH
EX4_K = 1 - (EX4_S2 / EX4_S1) ** 2
EX4_V2 = sqrt(2 * EX4_DP / (RHO * EX4_K))
EX4_V1 = EX4_V2 * EX4_S2 / EX4_S1
EX4_Q = EX4_S2 * EX4_V2
EX4_P1, EX4_PSAT = 2.0e5, 2.3e3
EX4_V2MAX = sqrt(2 * (EX4_P1 - EX4_PSAT) / (RHO * EX4_K))
EX4_QMAX = EX4_S2 * EX4_V2MAX


def ex1_p(z):
    """Pression absolue (Pa) à la hauteur z au-dessus du fond du lac."""
    return P0 + RHO * G * (EX1_H - z)


def ex2_p(z):
    """Pression (Pa) à l'altitude z (m), atmosphère isotherme."""
    return P0 * exp(-z / EX2_HAUT)


def ex3_h(t):
    """Hauteur d'eau (m) à l'instant t (s) pendant la vidange."""
    r = sqrt(EX3_H) - EX3_s / EX3_S * sqrt(G / 2) * t
    return r * r if r > 0 else 0.0


def ex4_p2(q):
    """Pression au col (Pa) pour un débit q (m³/s), P1 restant égale à 2,0 bar."""
    v2 = q / EX4_S2
    return EX4_P1 - RHO * v2 ** 2 * EX4_K / 2


# ---------------------------------------------------------------------------
# Outils de dessin
# ---------------------------------------------------------------------------
def r4(v):
    return f"{float(v):.4f}"


def liste(v):
    return ",".join(str(t) for t in v) if v else r"\empty"


def note(x, y, texte, ancre, coul="otMuted", font=PETIT):
    return rf"  \node[anchor={ancre}, text={coul}, inner sep=1.5pt, font={font}, align=center] at ({x:.3f},{y:.3f}) {{{texte}}};"


def nom(x, y, texte, ancre, coul="otInk"):
    return rf"  \node[anchor={ancre}, text={coul}, inner sep=1.5pt, font={TXT}] at ({x:.3f},{y:.3f}) {{{texte}}};"


def fleche(x1, y1, x2, y2, style=FORCE):
    return rf"  \draw[{style}] ({x1:.3f},{y1:.3f}) -- ({x2:.3f},{y2:.3f});"


def cote_v(x, y1, y2, texte, ancre="east"):
    return "\n".join([rf"  \draw[{COTE}] ({x:.3f},{y1:.3f}) -- ({x:.3f},{y2:.3f});",
                      rf"  \node[anchor={ancre}, text=otMuted, inner sep=2pt, font={TXT}] at ({x:.3f},{(y1 + y2) / 2:.3f}) {{{texte}}};"])


def cote_h(x1, x2, y, texte, ancre="north"):
    return "\n".join([rf"  \draw[{COTE}] ({x1:.3f},{y:.3f}) -- ({x2:.3f},{y:.3f});",
                      rf"  \node[anchor={ancre}, text=otMuted, inner sep=2pt, font={TXT}] at ({(x1 + x2) / 2:.3f},{y:.3f}) {{{texte}}};"])


def sol(x1, x2, y):
    """Sol hachuré sous la ligne y."""
    return "\n".join([rf"  \fill[pattern=north east lines, pattern color=otMuted!70] ({x1:.3f},{y - 0.25:.3f}) rectangle ({x2:.3f},{y:.3f});",
                      rf"  \draw[{PAROI}] ({x1:.3f},{y:.3f}) -- ({x2:.3f},{y:.3f});"])


def surface(x, y):
    """Petit triangle ∇ qui repère une surface libre."""
    return rf"  \draw[otNavy, line width=0.7pt] ({x - 0.12:.3f},{y + 0.17:.3f}) -- ({x + 0.12:.3f},{y + 0.17:.3f}) -- ({x:.3f},{y + 0.01:.3f}) -- cycle;"


def legende_tikz(x, y, lignes, pas=0.5):
    return [rf"  \node[anchor=north, text={c}, font={TXT}, inner sep=1pt] at ({x:.3f},{y - pas * k:.3f}) {{{t}}};" for k, (t, c) in enumerate(lignes)]


def tikz(corps):
    return "\n".join([r"\begin{tikzpicture}[x=1cm, y=1cm]"] + corps + [r"\end{tikzpicture}"])


def axe(x0, x1, y0, y1, xt, yt, xl, yl, w=6.2, h=3.9, autres=""):
    return (rf"\begin{{axis}}[otWeb, axis lines=left, width={w}cm, height={h}cm, xmin={x0}, xmax={x1}, ymin={y0}, ymax={y1},"
            rf" xtick={{{liste(xt)}}}, ytick={{{liste(yt)}}}, xlabel={{{xl}}}, ylabel={{{yl}}},"
            rf" x label style={{at={{(rel axis cs:1,0)}}, anchor=west}}, y label style={{at={{(rel axis cs:0,1)}}, anchor=south}}{autres}]")


def points(fn, a, b, n=200):
    return [(a + (b - a) * k / n, fn(a + (b - a) * k / n)) for k in range(n + 1)]


def trace(pts, style):
    return rf"  \addplot[{style}] coordinates {{{' '.join(f'({x:.5f},{y:.5f})' for x, y in pts)}}};"


def courbe(fn, a, b, style, n=200):
    return trace(points(fn, a, b, n), style)


def pnt(x, y, coul=ROUGE):
    return rf"  \fill[{coul}] (axis cs:{r4(x)},{r4(y)}) circle (2.1pt);"


def ligne(x0, y0, x1, y1, style="asymptote"):
    return rf"  \draw[{style}] (axis cs:{r4(x0)},{r4(y0)}) -- (axis cs:{r4(x1)},{r4(y1)});"


def etiq(x, y, texte, ancre, coul="otInk"):
    return rf"  \node[anchor={ancre}, text={coul}, inner sep=1.5pt, font={TXT}] at (axis cs:{r4(x)},{r4(y)}) {{{texte}}};"


def legende(lignes, decale=24, pas=17):
    return [rf"  \node[anchor=north, text={c}, inner sep=1pt, font={TXT}, yshift=-{decale + pas * k}pt] at (rel axis cs:0.5,0) {{{t}}};"
            for k, (t, c) in enumerate(lignes)]


def figure(corps):
    return "\n".join([r"\begin{tikzpicture}"] + corps + [r"\end{axis}", r"\end{tikzpicture}"])


FONC = f"{BLEU}, line width=1.4pt"


# ---------------------------------------------------------------------------
# Exercice 1 : pression dans un lac et force sur un barrage (1 cm pour 5 m)
# ---------------------------------------------------------------------------
E1 = 0.2                       # cm par mètre
X_PAROI = 5.0                  # parement amont du barrage (vertical)


def barrage(x0=0.0, longueur=X_PAROI, cotes=True):
    """Coupe : lac de profondeur H à gauche du parement vertical x = x0 + longueur, barrage-poids en béton."""
    xp, h = x0 + longueur, EX1_H * E1
    c = [rf"  \fill[{EAU}] ({x0:.3f},0) rectangle ({xp:.3f},{h:.3f});",
         rf"  \draw[otNavy!70, line width=0.8pt] ({x0:.3f},{h:.3f}) -- ({xp:.3f},{h:.3f});",
         rf"  \fill[otMuted!30] ({xp:.3f},0) -- ({xp:.3f},{h + 0.6:.3f}) -- ({xp + 0.6:.3f},{h + 0.6:.3f}) -- ({xp + 2.0:.3f},0) -- cycle;",
         rf"  \draw[{PAROI}] ({xp:.3f},0) -- ({xp:.3f},{h + 0.6:.3f}) -- ({xp + 0.6:.3f},{h + 0.6:.3f}) -- ({xp + 2.0:.3f},0);",
         sol(x0 - 0.3, xp + 2.5, 0), surface(x0 + 0.5 * longueur, h)]
    return c


def ex1_enonce():
    h = EX1_H * E1
    c = barrage()
    c.append(nom(2.5, 2.0, r"lac", "center", "otNavy"))
    c.append(nom(X_PAROI + 0.85, 0.42, r"barrage", "center"))
    c.append(note(2.5, h + 0.3, r"air : $P_0$", "south", "otInk", TXT))
    c.append(cote_v(-0.5, 0, h, r"$H$"))
    c.append(rf"  \draw[otInk, line width=0.8pt, -{{Stealth[length=2.2mm]}}] (-1.05,0) -- (-1.05,{h + 0.7:.3f});")
    c.append(nom(-1.05, h + 0.7, r"$z$", "south"))
    c.append(nom(-1.05, 0, r"$O$", "east"))
    c.append(note(3.3, -0.45, r"coupe verticale, avec $H = 20$ m ; le barrage est large\\de $L = 50$ m, perpendiculairement à la figure", "north"))
    return tikz(c)


K1 = 1.6 / (RHO * G * EX1_H)   # cm par Pa : ρgH ↔ 1,6 cm


def fleches_pression(xp, pas=0.5):
    """Forces de pression relative sur le parement : horizontales, partant du point d'application sur la paroi,
    dirigées de l'eau vers le barrage, de longueur proportionnelle à ρg(H − z)."""
    c = []
    h = EX1_H * E1
    y = pas / 2
    while y < h:
        long = K1 * RHO * G * (EX1_H - y / E1)
        c.append(fleche(xp, y, xp + long, y, f"{ROUGE}, line width=0.9pt, -{{Stealth[length=2mm]}}"))
        y += pas
    c.append(rf"  \draw[{ROUGE}, line width=0.7pt, dash pattern=on 3pt off 2pt] ({xp:.3f},{h:.3f}) -- ({xp + K1 * RHO * G * EX1_H:.3f},0);")
    return c


def ex1_pression():
    c = [axe(0, 3.4, 0, 23, [1, 2, 3], [5, 10, 15, 20], r"$P$ (bar)", r"$z$ (m)")]
    c.append(ligne(P0 / 1e5, 0, P0 / 1e5, 22, "guide"))
    c.append(trace([(ex1_p(z) / 1e5, z) for z in (0.0, EX1_H)], FONC))
    c.append(pnt(ex1_p(EX1_H) / 1e5, EX1_H))
    c.append(pnt(ex1_p(0) / 1e5, 0))
    c.append(etiq(P0 / 1e5 + 0.05, 22, r"$P_0$", "west", "otMuted"))
    c += legende([(r"$P(z) = P_0 + \rho g\,(H - z)$ : une droite", "otInk"),
                  (r"$1{,}01$ bar en surface, $2{,}98$ bar au fond", ROUGE),
                  (r"$+1$ bar environ tous les $10$ m de profondeur", BLEU)])
    return figure(c)


def ex1_forces():
    h = EX1_H * E1
    c = barrage()
    c += fleches_pression(X_PAROI)
    c.append(nom(2.5, 2.0, r"lac", "center", "otNavy"))
    c.append(note(3.6, -0.45, r"forces de l’eau sur la paroi, perpendiculaires à elle :\\$\rho g (H - z)$ par unité de surface, de $\rho g H \approx 1{,}96$ bar\\au fond à $0$ en surface ($P_0$ agit des deux côtés)", "north", "otInk"))
    return tikz(c)


def ex1_centre():
    h = EX1_H * E1
    c = barrage()
    b = K1 * RHO * G * EX1_H
    c.append(rf"  \fill[{ROUGE}!18] ({X_PAROI:.3f},{h:.3f}) -- ({X_PAROI + b:.3f},0) -- ({X_PAROI:.3f},0) -- cycle;")
    c.append(rf"  \draw[{ROUGE}, line width=0.7pt, dash pattern=on 3pt off 2pt] ({X_PAROI:.3f},{h:.3f}) -- ({X_PAROI + b:.3f},0);")
    yc = EX1_ZC * E1
    c.append(fleche(X_PAROI, yc, X_PAROI + 1.45, yc, f"{ROUGE}, line width=1.8pt, -{{Stealth[length=3.2mm]}}"))
    c.append(nom(X_PAROI + 0.72, yc + 0.06, r"$\vec{F}$", "south", ROUGE))
    c.append(rf"  \fill[otInk] ({X_PAROI:.3f},{yc:.3f}) circle (2pt);")
    c.append(nom(X_PAROI - 0.08, yc, r"$C$", "east"))
    c.append(nom(2.5, 2.4, r"lac", "center", "otNavy"))
    x_aval = X_PAROI + 2.0 - 1.4 * yc / (h + 0.6)
    c.append(cote_v(X_PAROI + 2.35, 0, yc, r"$\frac{H}{3}$", "west"))
    c.append(rf"  \draw[otMuted, line width=0.5pt, dash pattern=on 2pt off 1.5pt] ({x_aval + 0.05:.3f},{yc:.3f}) -- ({X_PAROI + 2.45:.3f},{yc:.3f});")
    c.append(note(X_PAROI - 1.0, -0.45, r"$F = \rho g L \frac{H^2}{2} \approx 9{,}8 \times 10^7$ N, appliquée en $C$,\\au tiers de la hauteur d’eau en partant du fond", "north", "otInk", TXT))
    return tikz(c)


def ex1_paradoxe():
    """Deux lacs de même profondeur, l'un court, l'autre long : même répartition de pression sur le parement (1 cm pour 10 m)."""
    c = []
    for y0, longueur, titre in ((2.9, 1.5, r"lac court"), (0.0, 4.0, r"lac long")):
        h, xp = EX1_H * 0.1, 0.6 + longueur
        c.append(rf"  \fill[{EAU}] (0.6,{y0:.3f}) rectangle ({xp:.3f},{y0 + h:.3f});")
        c.append(rf"  \draw[otNavy!70, line width=0.8pt] (0.6,{y0 + h:.3f}) -- ({xp:.3f},{y0 + h:.3f});")
        c.append(rf"  \fill[otMuted!30] ({xp:.3f},{y0:.3f}) -- ({xp:.3f},{y0 + h + 0.3:.3f}) -- ({xp + 0.3:.3f},{y0 + h + 0.3:.3f}) -- ({xp + 1.3:.3f},{y0:.3f}) -- cycle;")
        c.append(rf"  \draw[{PAROI}] ({xp:.3f},{y0:.3f}) -- ({xp:.3f},{y0 + h + 0.3:.3f}) -- ({xp + 0.3:.3f},{y0 + h + 0.3:.3f}) -- ({xp + 1.3:.3f},{y0:.3f});")
        c.append(rf"  \draw[{PAROI}] (0.6,{y0 + h + 0.3:.3f}) -- (0.6,{y0:.3f}) -- ({xp + 1.6:.3f},{y0:.3f});")
        c.append(rf"  \fill[{ROUGE}!18] ({xp:.3f},{y0 + h:.3f}) -- ({xp + 0.8:.3f},{y0:.3f}) -- ({xp:.3f},{y0:.3f}) -- cycle;")
        c.append(rf"  \draw[{ROUGE}, line width=0.7pt, dash pattern=on 3pt off 2pt] ({xp:.3f},{y0 + h:.3f}) -- ({xp + 0.8:.3f},{y0:.3f});")
        c.append(fleche(xp, y0 + h / 3, xp + 0.62, y0 + h / 3, f"{ROUGE}, line width=1.6pt, -{{Stealth[length=2.6mm]}}"))
        c.append(nom(xp + 1.6, y0 + h / 2, titre, "west", "otInk"))
        c.append(cote_v(0.25, y0, y0 + h, r"$H$"))
    c.append(note(3.2, -0.45, r"même profondeur $H$ : même pression sur la paroi,\\donc même force $\vec{F}$, quelle que soit\\la longueur du lac", "north", "otInk", TXT))
    return tikz(c)


# ---------------------------------------------------------------------------
# Exercice 2 : atmosphère isotherme et ballon-sonde (1 cm pour 2 km)
# ---------------------------------------------------------------------------
E2 = 0.5e-3                    # cm par mètre


def ballon(x, y, r=0.32):
    """Ballon (cercle) et sa nacelle sous lui ; (x, y) = centre du ballon."""
    return "\n".join([rf"  \draw[otNavy, line width=0.9pt, fill=otSky] ({x:.3f},{y:.3f}) circle ({r});",
                      rf"  \draw[otInk, line width=0.6pt] ({x - 0.12:.3f},{y - r + 0.03:.3f}) -- ({x - 0.1:.3f},{y - r - 0.32:.3f});",
                      rf"  \draw[otInk, line width=0.6pt] ({x + 0.12:.3f},{y - r + 0.03:.3f}) -- ({x + 0.1:.3f},{y - r - 0.32:.3f});",
                      rf"  \draw[otInk, line width=0.7pt, fill=otMuted!40] ({x - 0.13:.3f},{y - r - 0.32:.3f}) rectangle ({x + 0.13:.3f},{y - r - 0.5:.3f});"])


def ex2_enonce():
    c = [sol(-0.2, 6.9, 0)]
    zs = EX2_EVEREST * E2
    c.append(rf"  \fill[otMuted!25] (2.6,0) -- (3.8,{zs * 0.62:.3f}) -- (4.3,{zs * 0.55:.3f}) -- (5.0,{zs:.3f}) -- (5.9,{zs * 0.5:.3f}) -- (6.7,0) -- cycle;")
    c.append(rf"  \draw[otInk, line width=0.8pt] (2.6,0) -- (3.8,{zs * 0.62:.3f}) -- (4.3,{zs * 0.55:.3f}) -- (5.0,{zs:.3f}) -- (5.9,{zs * 0.5:.3f}) -- (6.7,0);")
    c.append(rf"  \draw[otMuted, line width=0.5pt, dash pattern=on 2pt off 1.5pt] (0,{zs:.3f}) -- (5.0,{zs:.3f});")
    c.append(note(5.0, zs + 0.08, r"Everest, $8\,849$ m", "south", "otInk", TXT))
    c.append(ballon(1.5, 0.82))
    c.append(note(1.5, 1.2, r"ballon-sonde,\\$V = 10\ \mathrm{m^3}$ d’hélium", "south", "otInk", PETIT))
    c.append(rf"  \draw[otInk, line width=0.8pt, -{{Stealth[length=2.2mm]}}] (-0.2,0) -- (-0.2,{zs + 0.9:.3f});")
    c.append(nom(-0.2, zs + 0.9, r"$z$", "south"))
    for km in (2, 4, 6, 8):
        y = km * 1e3 * E2
        c.append(rf"  \draw[otMuted, line width=0.5pt] (-0.27,{y:.3f}) -- (-0.13,{y:.3f});")
        c.append(note(-0.3, y, rf"${km}$ km", "east", "otMuted"))
    c.append(note(3.3, -0.45, r"air : gaz parfait de masse molaire $M = 29\ \mathrm{g/mol}$,\\à $T = 288$ K partout ; au sol, $P_0 = 1{,}013$ bar", "north", "otInk"))
    return tikz(c)


def ex2_tranche():
    """Tranche d'air entre z et z + dz : bilan des forces verticales (longueurs exagérées mais cohérentes : 1,6 = 1,2 + 0,4)."""
    c = [rf"  \fill[{EAU}!60] (0,0) rectangle (4.2,1.2);", rf"  \draw[otNavy, line width=0.8pt] (0,0) rectangle (4.2,1.2);"]
    c.append(rf"  \fill[otInk] (0.6,0) circle (1.6pt);")
    c.append(fleche(0.6, 0, 0.6, 1.6))
    c.append(nom(0.6, 1.65, r"$P(z)\,S$", "south", ROUGE))
    c.append(rf"  \fill[otInk] (2.0,1.2) circle (1.6pt);")
    c.append(fleche(2.0, 1.2, 2.0, 0.0))
    c.append(nom(2.0, 1.25, r"$P(z + \mathrm{d}z)\,S$", "south", ROUGE))
    c.append(rf"  \fill[otInk] (3.2,0.6) circle (1.6pt);")
    c.append(fleche(3.2, 0.6, 3.2, 0.2))
    c.append(nom(3.28, 0.4, r"$\mathrm{d}m\,g$", "west", ROUGE))
    c.append(cote_v(-0.35, 0, 1.2, r"$\mathrm{d}z$"))
    c.append(note(4.35, 1.2, r"$z + \mathrm{d}z$", "west"))
    c.append(note(4.35, 0, r"$z$", "west"))
    c.append(note(2.1, -0.45, r"tranche d’air de section $S$ et d’épaisseur $\mathrm{d}z$, au repos :\\la force de pression nette vers le haut équilibre son poids", "north", "otInk"))
    return tikz(c)


def ex2_pression():
    hk = EX2_HAUT / 1e3
    c = [axe(0, 21, 0, 1.12, [5, 10, 15, 20], [0.25, 0.5, 0.75, 1], r"$z$ (km)", r"$P/P_0$",
             autres=r", yticklabels={$0{,}25$,$0{,}5$,$0{,}75$,$1$}")]
    c.append(courbe(lambda z: 1 - z / hk, 0, hk, f"{ORANGE}, line width=1.1pt", n=2))
    c.append(courbe(lambda z: ex2_p(z * 1e3) / P0, 0, 20.5, FONC))
    ze, zm = EX2_EVEREST / 1e3, EX2_HAUT * log(2) / 1e3
    c.append(ligne(ze, 0, ze, ex2_p(EX2_EVEREST) / P0, "guide"))
    c.append(ligne(0, 0.5, zm, 0.5, "guide"))
    c.append(ligne(zm, 0, zm, 0.5, "guide"))
    c.append(pnt(ze, ex2_p(EX2_EVEREST) / P0))
    c.append(pnt(zm, 0.5))
    c += legende([(r"$P = P_0\,e^{-z/H}$, avec $H = \frac{RT}{Mg} \approx 8{,}4$ km", "otInk"),
                  (r"la tangente à l’origine (orange) coupe l’axe en $H$", ORANGE),
                  (r"$P/P_0 = 0{,}5$ à $5{,}8$ km ; $0{,}35$ à l’Everest", ROUGE)])
    return figure(c)


def ex2_ballon():
    """Forces sur le ballon au sol, à l'échelle 1 cm pour 40 N : Π = poids de l'hélium + poids maximal de la charge."""
    k = 1 / 40.0
    x, y, r = 1.6, 2.0, 0.55
    c = [rf"  \draw[otNavy, line width=0.9pt, fill=otSky] ({x:.3f},{y:.3f}) circle ({r});",
         rf"  \draw[otInk, line width=0.6pt] ({x - 0.2:.3f},{y - r + 0.05:.3f}) -- ({x - 0.17:.3f},{y - r - 0.5:.3f});",
         rf"  \draw[otInk, line width=0.6pt] ({x + 0.2:.3f},{y - r + 0.05:.3f}) -- ({x + 0.17:.3f},{y - r - 0.5:.3f});",
         rf"  \draw[otInk, line width=0.7pt, fill=otMuted!40] ({x - 0.22:.3f},{y - r - 0.5:.3f}) rectangle ({x + 0.22:.3f},{y - r - 0.8:.3f});"]
    c.append(rf"  \fill[otInk] ({x:.3f},{y:.3f}) circle (1.8pt);")
    c.append(fleche(x, y, x, y + EX2_PI * k, f"{ROUGE}, line width=1.4pt, -{{Stealth[length=2.8mm]}}"))
    c.append(nom(x + 0.1, y + EX2_PI * k * 0.75, r"$\Pi \approx 120$ N", "west", ROUGE))
    c.append(fleche(x, y, x, y - EX2_PHE * k, f"{BLEU}, line width=1.2pt, -{{Stealth[length=2.2mm]}}"))
    c.append(nom(x - r - 0.1, y - 0.2, r"$m_{\mathrm{He}}\,g \approx 17$ N", "east", BLEU))
    yn = y - r - 0.8
    c.append(rf"  \fill[otInk] ({x:.3f},{yn + 0.15:.3f}) circle (1.6pt);")
    c.append(fleche(x, yn + 0.15, x, yn + 0.15 - (EX2_PI - EX2_PHE) * k, f"{VERT}, line width=1.4pt, -{{Stealth[length=2.8mm]}}"))
    c.append(nom(x + 0.1, yn - 1.0, r"$m_{\max}\,g \approx 104$ N", "west", VERT))
    c.append(note(1.9, yn - 2.85, r"forces à l’échelle : $1$ cm pour $40$ N", "north"))
    return tikz(c)


# ---------------------------------------------------------------------------
# Exercice 3 : vidange d'un réservoir (1 cm pour 0,5 m)
# ---------------------------------------------------------------------------
E3 = 2.0                       # cm par mètre


def reservoir(h_eau, jet=True):
    d, haut = EX3_D * E3, 2.5 * E3
    y_trou = 0.08
    c = [rf"  \fill[otMuted!25] (-0.25,-0.8) rectangle ({d + 0.25:.3f},0);", rf"  \draw[{PAROI}] (-0.25,-0.8) rectangle ({d + 0.25:.3f},0);"]
    c.append(sol(-0.8, 6.4, -0.8))
    c.append(rf"  \fill[{EAU}] (0,0) rectangle ({d:.3f},{h_eau * E3:.3f});")
    c.append(rf"  \draw[otNavy!70, line width=0.8pt] (0,{h_eau * E3:.3f}) -- ({d:.3f},{h_eau * E3:.3f});")
    c.append(surface(d * 0.75, h_eau * E3))
    c.append(rf"  \draw[otInk, line width=1.2pt] (0,{haut:.3f}) -- (0,0) -- ({d:.3f},0) -- ({d:.3f},{y_trou - 0.05:.3f});")
    c.append(rf"  \draw[otInk, line width=1.2pt] ({d:.3f},{y_trou + 0.07:.3f}) -- ({d:.3f},{haut:.3f});")
    if jet:
        v, chute = sqrt(2 * G * h_eau), (y_trou + 0.8) / E3          # m
        portee = v * sqrt(2 * chute / G)                              # m
        pts = [(d + portee * E3 * k / 40, y_trou - G * (portee * k / 40 / v) ** 2 / 2 * E3) for k in range(41)]
        c.append(rf"  \draw[{EAU}!50!otNavy, line width=1.4pt] " + " -- ".join(f"({x:.3f},{y:.3f})" for x, y in pts) + ";")
    return c


def ex3_enonce():
    d = EX3_D * E3
    c = reservoir(EX3_H)
    c.append(cote_v(-0.5, 0, EX3_H * E3, r"$H$"))
    c.append(cote_h(0, d, EX3_H * E3 + 0.45, r"$D = 1{,}0$ m", "south"))
    c.append(note(d + 0.25, 0.4, r"orifice de diamètre\\$d = 1{,}0$ cm", "south west", "otInk"))
    c.append(note(2.6, -1.25, r"réservoir cylindrique ouvert à l’air,\\rempli d’eau sur $H = 2{,}0$ m à $t = 0$", "north", "otInk"))
    return tikz(c)


def ex3_bernoulli():
    d = EX3_D * E3
    c = reservoir(EX3_H, jet=True)
    ya = EX3_H * E3
    c.append(rf"  \draw[otNavy, line width=0.8pt, dash pattern=on 3pt off 2pt] (0.7,{ya:.3f}) .. controls (0.7,1.2) and (1.2,0.12) .. ({d - 0.03:.3f},0.08);")
    c.append(rf"  \fill[otInk] (0.7,{ya:.3f}) circle (2pt);")
    c.append(nom(0.62, ya + 0.05, r"$A$", "south east"))
    c.append(rf"  \fill[otInk] ({d:.3f},0.08) circle (2pt);")
    c.append(nom(d + 0.06, 0.12, r"$B$", "south west"))
    c.append(fleche(d + 0.05, 0.08, d + 1.25, 0.08, VITESSE))
    c.append(nom(d + 0.65, 0.2, r"$\vec{v}_B$", "south", ORANGE))
    c.append(note(d + 0.3, ya, r"en $A$ : $P_A = P_0$,\\$v_A \approx 0$ car $S \gg s$", "west", "otInk"))
    c.append(note(2.6, -1.25, r"ligne de courant de $A$ à $B$ ; en $B$, le jet\\est à l’air libre, donc $P_B = P_0$", "north", "otInk"))
    return tikz(c)


def ex3_vitesse():
    c = [axe(0, 2.25, 0, 7.4, [0.5, 1, 1.5, 2], [2, 4, 6], r"$h$ (m)", r"$v$ (m/s)",
             autres=r", xticklabels={$0{,}5$,$1$,$1{,}5$,$2$}")]
    c.append(courbe(lambda h: sqrt(2 * G * h), 0, 2.2, FONC, n=220))
    c.append(ligne(EX3_H, 0, EX3_H, EX3_V0, "guide"))
    c.append(pnt(EX3_H, EX3_V0))
    c += legende([(r"$v = \sqrt{2gh}$ : la vitesse de chute libre depuis $h$", "otInk"),
                  (r"à $h = 2{,}0$ m, $v \approx 6{,}3$ m/s et $Q_v \approx 0{,}49$ L/s", ROUGE),
                  (r"$v$ diminue quand le réservoir se vide", BLEU)])
    return figure(c)


def ex3_vidange():
    tmin, tm = EX3_T / 60, EX3_TMOITIE / 60
    c = [axe(0, 118, 0, 2.3, [20, 40, 60, 80, 100], [0.5, 1, 1.5, 2], r"$t$ (min)", r"$h$ (m)",
             autres=r", yticklabels={$0{,}5$,$1$,$1{,}5$,$2$}")]
    c.append(courbe(lambda t: ex3_h(t * 60), 0, tmin, FONC, n=240))
    c.append(ligne(tm, 0, tm, EX3_H / 2, "guide"))
    c.append(ligne(0, EX3_H / 2, tm, EX3_H / 2, "guide"))
    c.append(pnt(tm, EX3_H / 2))
    c.append(pnt(tmin, 0))
    c += legende([(r"$h(t) = \left(\sqrt{H} - \frac{s}{S}\sqrt{\frac{g}{2}}\,t\right)^2$", "otInk"),
                  (r"le réservoir est vide à $T \approx 106$ min", BLEU),
                  (r"moitié du volume en $31$ min, l’autre en $75$ min", ROUGE)], decale=26, pas=24)
    return figure(c)


# ---------------------------------------------------------------------------
# Exercice 4 : tube de Venturi (1 cm pour 10 cm)
# ---------------------------------------------------------------------------
E4 = 10.0                      # cm par mètre
R1, R2 = EX4_D1 / 2 * E4, EX4_D2 / 2 * E4
PROFIL = [(0.0, R1), (1.9, R1), (3.0, R2), (3.9, R2), (6.4, R1), (7.4, R1)]   # (x, rayon) en cm


def rayon(x):
    for (xa, ra), (xb, rb) in zip(PROFIL, PROFIL[1:]):
        if xa <= x <= xb:
            return ra + (rb - ra) * (x - xa) / (xb - xa)
    return R1


def tube(y0=0.0):
    haut = " -- ".join(f"({x:.3f},{y0 + r:.3f})" for x, r in PROFIL)
    bas = " -- ".join(f"({x:.3f},{y0 - r:.3f})" for x, r in reversed(PROFIL))
    return [rf"  \fill[{EAU}] {haut} -- {bas} -- cycle;",
            rf"  \draw[otInk, line width=1.1pt] {haut};",
            rf"  \draw[otInk, line width=1.1pt] " + " -- ".join(f"({x:.3f},{y0 - r:.3f})" for x, r in PROFIL) + ";"]


X1, X2 = 1.0, 3.45             # prises de pression


def ex4_enonce():
    c = tube()
    # manomètre en U : branches sous les prises 1 et 2, mercure en bas
    yb, dh = -3.0, EX4_DH * E4
    ng, nd = yb + 0.9 - dh / 2, yb + 0.9 + dh / 2                   # niveaux du mercure (gauche plus bas : P1 > P2)
    for x, ytop in ((X1, -R1), (X2, -R2)):
        c.append(rf"  \fill[{EAU}] ({x - 0.09:.3f},{ytop:.3f}) rectangle ({x + 0.09:.3f},{yb + 0.09:.3f});")
    c.append(rf"  \fill[otMuted!65] ({X1 - 0.09:.3f},{ng:.3f}) rectangle ({X1 + 0.09:.3f},{yb - 0.09:.3f});")
    c.append(rf"  \fill[otMuted!65] ({X2 - 0.09:.3f},{nd:.3f}) rectangle ({X2 + 0.09:.3f},{yb - 0.09:.3f});")
    c.append(rf"  \fill[otMuted!65] ({X1 - 0.09:.3f},{yb - 0.09:.3f}) rectangle ({X2 + 0.09:.3f},{yb + 0.09:.3f});")
    c.append(rf"  \draw[otInk, line width=0.8pt] ({X1 - 0.09:.3f},{-R1:.3f}) -- ({X1 - 0.09:.3f},{yb - 0.09:.3f}) -- ({X2 + 0.09:.3f},{yb - 0.09:.3f}) -- ({X2 + 0.09:.3f},{-R2:.3f});")
    c.append(rf"  \draw[otInk, line width=0.8pt] ({X1 + 0.09:.3f},{-R1:.3f}) -- ({X1 + 0.09:.3f},{yb + 0.09:.3f}) -- ({X2 - 0.09:.3f},{yb + 0.09:.3f}) -- ({X2 - 0.09:.3f},{-R2:.3f});")
    for x, r in ((X1, R1), (X2, R2)):
        c.append(rf"  \fill[{EAU}] ({x - 0.075:.3f},{-r - 0.03:.3f}) rectangle ({x + 0.075:.3f},{-r + 0.03:.3f});")
    c.append(rf"  \draw[otMuted, line width=0.5pt, dash pattern=on 2pt off 1.5pt] ({X1 + 0.15:.3f},{ng:.3f}) -- ({X2 + 0.45:.3f},{ng:.3f});")
    c.append(rf"  \draw[otMuted, line width=0.5pt, dash pattern=on 2pt off 1.5pt] ({X2 + 0.15:.3f},{nd:.3f}) -- ({X2 + 0.45:.3f},{nd:.3f});")
    c.append(cote_v(X2 + 0.4, ng, nd, r"$\Delta h$", "west"))
    c.append(note(X1 + 0.25, yb - 0.15, r"mercure", "north west", "otInk"))
    c.append(fleche(-0.75, 0, -0.1, 0, VITESSE))
    c.append(nom(-0.42, 0.05, r"eau", "south", ORANGE))
    c.append(nom(X1, R1 + 0.05, r"$1$", "south"))
    c.append(nom(X2, R2 + 0.05, r"$2$", "south"))
    c.append(cote_v(7.65, -R1, R1, r"$D_1$", "west"))
    c.append(note(3.6, -3.55, r"$D_1 = 10$ cm, $D_2 = 5{,}0$ cm au col ; $\Delta h = 10$ cm de mercure", "north", "otInk"))
    return tikz(c)


def ex4_vitesses():
    """Vitesses à l'échelle (1 cm pour 2,5 m/s) : 4 fois plus grande au col, où la section est 4 fois plus petite."""
    k = 1 / 2.5
    c = tube()
    for y in (-0.25, 0.0, 0.25):
        c.append(fleche(X1 - k * EX4_V1 / 2, y, X1 + k * EX4_V1 / 2, y, VITESSE))
    for y in (-0.12, 0.12):
        c.append(fleche(X2 - k * EX4_V2 / 2, y, X2 + k * EX4_V2 / 2, y, VITESSE))
    c.append(nom(X1, R1 + 0.05, r"$v_1 \approx 1{,}3$ m/s", "south", ORANGE))
    c.append(nom(X2 + 0.3, R1 + 0.05, r"$v_2 \approx 5{,}1$ m/s", "south", ORANGE))
    c.append(note(3.6, -R1 - 0.3, r"$Q_v = S_1 v_1 = S_2 v_2$ : la section est divisée par $4$,\\la vitesse est multipliée par $4$ (flèches à l’échelle)", "north", "otInk", TXT))
    return tikz(c)


def ex4_pression():
    """Pression le long de l'axe (Bernoulli d'une section à l'autre), pour le débit de l'exercice ; x en cm du dessin."""
    def p(x):
        v = EX4_Q / (pi * (rayon(x) / E4) ** 2)
        return (EX4_P1 - RHO * (v ** 2 - EX4_V1 ** 2) / 2) / 1e3
    c = [axe(0, 7.6, 184, 202, [1, 2, 3, 4, 5, 6, 7], [185, 190, 195, 200], r"$x$ (dm)", r"$P$ (kPa)")]
    c.append(courbe(p, 0, 7.4, FONC, n=296))
    c.append(pnt(X1, p(X1)))
    c.append(pnt(X2, p(X2)))
    c += legende([(r"la pression baisse dans le col, où l’eau va vite :", "otInk"),
                  (r"$P_1 - P_2 = \frac{1}{2}\rho\left(v_2^2 - v_1^2\right) \approx 12$ kPa", ROUGE),
                  (r"puis elle remonte dans le divergent", BLEU)])
    return figure(c)


def ex4_manometre():
    """Branche gauche et branche droite du manomètre : même pression en A et en A', au même niveau dans le mercure."""
    dh = EX4_DH * E4 * 1.6        # agrandi 1,6 fois
    yb = 0.0
    ng, nd = yb + 1.0, yb + 1.0 + dh
    c = []
    for x in (0.0, 2.2):
        c.append(rf"  \fill[{EAU}] ({x - 0.15:.3f},{yb + 1.0:.3f}) rectangle ({x + 0.15:.3f},{yb + 4.4:.3f});")
    c.append(rf"  \fill[otMuted!65] (-0.15,{yb - 0.15:.3f}) rectangle (2.35,{yb + 0.15:.3f});")
    c.append(rf"  \fill[otMuted!65] (-0.15,{yb:.3f}) rectangle (0.15,{ng:.3f});")
    c.append(rf"  \fill[otMuted!65] (2.05,{yb:.3f}) rectangle (2.35,{nd:.3f});")
    c.append(rf"  \draw[otInk, line width=0.8pt] (-0.15,{yb + 4.4:.3f}) -- (-0.15,{yb - 0.15:.3f}) -- (2.35,{yb - 0.15:.3f}) -- (2.35,{yb + 4.4:.3f});")
    c.append(cote_v(-0.9, ng, yb + 4.4, r"$h_1$"))
    c.append(rf"  \draw[otInk, line width=0.8pt] (0.15,{yb + 4.4:.3f}) -- (0.15,{yb + 0.15:.3f}) -- (2.05,{yb + 0.15:.3f}) -- (2.05,{yb + 4.4:.3f});")
    c.append(rf"  \draw[otMuted, line width=0.5pt, dash pattern=on 2pt off 1.5pt] (-0.15,{ng:.3f}) -- (2.9,{ng:.3f});")
    c.append(rf"  \draw[otMuted, line width=0.5pt, dash pattern=on 2pt off 1.5pt] (2.35,{nd:.3f}) -- (2.9,{nd:.3f});")
    c.append(cote_v(2.85, ng, nd, r"$\Delta h$", "west"))
    c.append(rf"  \fill[otInk] (0,{ng:.3f}) circle (1.8pt);")
    c.append(nom(-0.2, ng, r"$A$", "east"))
    c.append(rf"  \fill[otInk] (2.2,{ng:.3f}) circle (1.8pt);")
    c.append(nom(1.98, ng + 0.05, r"$A'$", "south east"))
    c.append(nom(0, yb + 4.45, r"vers $1$", "south", "otMuted"))
    c.append(nom(2.2, yb + 4.45, r"vers $2$", "south", "otMuted"))
    c.append(note(1.1, yb - 0.45, r"$P_A = P_{A'}$, soit $P_1 + \rho g h_1 =$\\$P_2 + \rho g (h_1 - \Delta h) + \rho_{\mathrm{Hg}}\,g\,\Delta h$,\\"
                                  r"d’où $P_1 - P_2 = (\rho_{\mathrm{Hg}} - \rho)\,g\,\Delta h$", "north", "otInk", TXT))
    return tikz(c)


def ex4_cavitation():
    c = [axe(0, 47, -14, 215, [10, 20, 30, 40], [0, 50, 100, 150, 200], r"$Q_v$ (L/s)", r"$P_2$ (kPa)")]
    c.append(ligne(0, EX4_PSAT / 1e3, 45, EX4_PSAT / 1e3))
    c.append(courbe(lambda q: ex4_p2(q / 1e3) / 1e3, 0, EX4_QMAX * 1e3, FONC, n=200))
    c.append(ligne(EX4_QMAX * 1e3, -14, EX4_QMAX * 1e3, EX4_PSAT / 1e3, "guide"))
    c.append(pnt(EX4_QMAX * 1e3, EX4_PSAT / 1e3))
    c.append(pnt(EX4_Q * 1e3, ex4_p2(EX4_Q) / 1e3, BLEU))
    c += legende([(r"$P_2 = P_1 - \frac{1}{2}\rho v_2^2\left(1 - \frac{S_2^2}{S_1^2}\right)$, avec $P_1 = 2{,}0$ bar", "otInk"),
                  (r"en pointillés rouges : $P_{\mathrm{sat}} = 2{,}3$ kPa", ROUGE),
                  (r"cavitation au-delà de $Q_v \approx 40$ L/s", ROUGE)], decale=26, pas=21)
    return figure(c)


# ---------------------------------------------------------------------------
# Carte de la page
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Mécanique des fluides};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · Supérieur};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Pression sur un barrage", "Atmosphère et ballon", "Vidange : Torricelli", "Venturi : type concours"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    ox, oy = 5.55, 2.05
    prof = [(0.0, 0.5), (0.8, 0.5), (1.3, 0.25), (1.75, 0.25), (2.8, 0.5), (3.1, 0.5)]
    haut = " -- ".join(f"({ox + x:.2f},{oy + r:.2f})" for x, r in prof)
    bas = " -- ".join(f"({ox + x:.2f},{oy - r:.2f})" for x, r in reversed(prof))
    t.append(rf"\fill[otSky] {haut} -- {bas} -- cycle;")
    t.append(rf"\draw[otNavy, line width=1.3pt] {haut};")
    t.append(rf"\draw[otNavy, line width=1.3pt] " + " -- ".join(f"({ox + x:.2f},{oy - r:.2f})" for x, r in prof) + ";")
    for y in (-0.2, 0.0, 0.2):
        t.append(rf"\draw[{ORANGE}, line width=1pt, -{{Stealth[length=1.8mm]}}] ({ox + 0.2:.2f},{oy + y:.2f}) -- ({ox + 0.6:.2f},{oy + y:.2f});")
    for y in (-0.1, 0.1):
        t.append(rf"\draw[{ORANGE}, line width=1pt, -{{Stealth[length=1.8mm]}}] ({ox + 0.95:.2f},{oy + y:.2f}) -- ({ox + 2.05:.2f},{oy + y:.2f});")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "barrage-poids-et-lac-de-profondeur-h-coupe": ex1_enonce(),
    "pression-hydrostatique-en-fonction-de-la-profondeur": ex1_pression(),
    "forces-de-pression-sur-la-paroi-d-un-barrage": ex1_forces(),
    "centre-de-poussee-au-tiers-de-la-hauteur-d-eau": ex1_centre(),
    "paradoxe-hydrostatique-force-independante-de-la-longueur-du-lac": ex1_paradoxe(),
    "ballon-sonde-a-l-helium-et-altitude-de-l-everest": ex2_enonce(),
    "equilibre-d-une-tranche-d-air-relation-de-la-statique-des-fluides": ex2_tranche(),
    "pression-atmospherique-exponentielle-atmosphere-isotherme": ex2_pression(),
    "poussee-d-archimede-sur-un-ballon-a-l-helium": ex2_ballon(),
    "vidange-d-un-reservoir-par-un-orifice": ex3_enonce(),
    "theoreme-de-bernoulli-ligne-de-courant-surface-orifice": ex3_bernoulli(),
    "vitesse-d-ejection-formule-de-torricelli": ex3_vitesse(),
    "hauteur-d-eau-pendant-la-vidange-duree-de-vidange": ex3_vidange(),
    "tube-de-venturi-et-manometre-a-mercure": ex4_enonce(),
    "manometre-en-u-difference-de-pression-mercure": ex4_manometre(),
    "conservation-du-debit-vitesse-au-col-du-venturi": ex4_vitesses(),
    "pression-le-long-du-venturi-effet-venturi": ex4_pression(),
    "cavitation-pression-au-col-en-fonction-du-debit": ex4_cavitation(),
    "carte-exercices-mecanique-des-fluides-statique-et-bernoulli": carte(),
}
