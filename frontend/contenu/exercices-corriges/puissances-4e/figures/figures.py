# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de puissances (4e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/puissances-4e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
dessins sont fidèles aux données ci-dessous : nombre exact de carreaux et de
cubes, chiffres de chaque tableau de numération, Terre et Lune à l'échelle
(diamètres et distance), barres de mémoire proportionnelles.
../verifier.py relit ces données et les compare à la page.

La page a 4 exercices : ex1_* (calculer une puissance), ex2_* (règles de
calcul), ex3_* (écriture scientifique) et ex4_* (synthèse : la mémoire d'un
téléphone).
"""
from fractions import Fraction as F
from math import cos, log10, radians, sin

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
MATH = r"\fontsize{11}{13}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
CHIF = r"\fontsize{12}{14}\selectfont"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_A = (3, 4)            # 3^4
EX1_B = (5, 3)            # 5^3
EX1_C = (-2, 6)           # (-2)^6 et -2^6
EX3_LUNE = 384000         # distance Terre-Lune (km), centre à centre
EX3_D_TERRE = 12742       # diamètre de la Terre (km)
EX3_D_LUNE = 3474         # diamètre de la Lune (km)
EX3_GLOBULE = F(8, 10 ** 6)   # diamètre d'un globule rouge (m)
EX3_C = 300000            # vitesse de la lumière (km/s)
EX4_TEL = 128             # Go
EX4_PHOTO = 4             # Mo
EX4_DEBIT = 40            # Mo/s
EX4_DISQUE = 2            # To

COUL = {"a": "otNavy", "b": "otGreenDark", "c": "otOrange", "r": "otRed"}


def f2(x):
    return f"{float(x):.3f}"


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt] at ({f2(x)},{f2(y)}) {{{texte}}};")


PAS, PAS_FRAC = 0.58, 1.02


def legende(t, x, y, lignes, police=LEG):
    for coul, texte in lignes:
        t.append(rf"\node[anchor=north west, text={coul}, font={police}, inner sep=0pt] at ({f2(x)},{f2(y)}) {{{texte}}};")
        y -= PAS_FRAC if r"\dfrac" in texte else PAS
    return y


def num(n):
    """Entier écrit à la française (espaces fines par groupes de trois) pour LaTeX."""
    s = str(abs(n))
    g = []
    while s:
        g.insert(0, s[-3:])
        s = s[:-3]
    return ("-" if n < 0 else "") + "\\,".join(g)


# ---------------------------------------------------------------------------
# Exercice 1 : calculer une puissance
# ---------------------------------------------------------------------------
def anatomie(t, x, y, base, exp, coul_b="otNavy", coul_e="otOrange"):
    """3^4 écrit en grand, nœud (b) : LaTeX place lui-même l'exposant (en couleur), collé à la base comme dans une formule."""
    t.append(rf"\node[anchor=base west, text={coul_b}, font=\fontsize{{26}}{{30}}\selectfont, inner sep=0pt] (b) at ({f2(x)},{f2(y)}) {{${base}^{{\color{{{coul_e}}}{exp}}}$}};")


def carres(t, x0, y0, n, cote=0.24, coul="otNavy", par_ligne=None):
    """n petits carrés en grille, coin bas-gauche (x0 ; y0)."""
    par_ligne = par_ligne or n
    for k in range(n):
        i, j = k % par_ligne, k // par_ligne
        x, y = x0 + i * cote, y0 + j * cote
        t.append(rf"\filldraw[fill={coul}!25, draw={coul}, line width=0.5pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + cote)},{f2(y + cote)});")


def grille_3_4(t, x0, y0, c=0.22):
    """3^4 = 81 carreaux : 9 × 9, en 9 blocs de 3 × 3 (3^2 blocs de 3^2 carreaux)."""
    for i in range(9):
        for j in range(9):
            x, y = x0 + i * c + (i // 3) * 0.08, y0 + j * c + (j // 3) * 0.08
            t.append(rf"\filldraw[fill=otNavy!22, draw=otNavy, line width=0.45pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + c)},{f2(y + c)});")
    return x0 + 9 * c + 0.16, y0 + 9 * c + 0.16


# perspective cavalière : fuyantes à 45°, coefficient 0,5
PX, PY = 0.5 * cos(radians(45)), 0.5 * sin(radians(45))


def cube_5(t, x0, y0, c=0.34):
    """Cube de 5 × 5 × 5 petits cubes (125), en perspective cavalière : face avant, dessus et côté droit quadrillés."""
    n = 5
    L = n * c

    def p(x, y, z):   # x vers la droite, y vers le haut, z en profondeur
        return (x0 + x + z * PX / 0.5 * 0.5, y0 + y + z * PY / 0.5 * 0.5)

    def q(x, y, z):
        X, Y = p(x, y, z)
        return f"({f2(X)},{f2(Y)})"

    # faces pleines
    t.append(rf"\fill[otGreen!25] {q(0, 0, 0)} -- {q(L, 0, 0)} -- {q(L, L, 0)} -- {q(0, L, 0)} -- cycle;")
    t.append(rf"\fill[otGreen!40] {q(0, L, 0)} -- {q(L, L, 0)} -- {q(L, L, L)} -- {q(0, L, L)} -- cycle;")
    t.append(rf"\fill[otGreen!55] {q(L, 0, 0)} -- {q(L, 0, L)} -- {q(L, L, L)} -- {q(L, L, 0)} -- cycle;")
    # quadrillage des trois faces visibles
    for k in range(n + 1):
        s = k * c
        t.append(rf"\draw[otGreenDark, line width=0.45pt] {q(s, 0, 0)} -- {q(s, L, 0)} -- {q(s, L, L)};")
        t.append(rf"\draw[otGreenDark, line width=0.45pt] {q(0, s, 0)} -- {q(L, s, 0)} -- {q(L, s, L)};")
        t.append(rf"\draw[otGreenDark, line width=0.45pt] {q(0, L, s)} -- {q(L, L, s)} -- {q(L, 0, s)};")
    t.append(rf"\draw[otGreenDark, line width=1pt] {q(0, 0, 0)} -- {q(L, 0, 0)} -- {q(L, 0, L)} -- {q(L, L, L)} -- {q(0, L, L)} -- {q(0, L, 0)} -- cycle;")
    t.append(rf"\draw[otGreenDark, line width=1pt] {q(0, L, 0)} -- {q(L, L, 0)} -- {q(L, L, L)} {q(L, L, 0)} -- {q(L, 0, 0)};")
    return p(L, 0, L)[0], p(0, L, L)[1]


def ex1_enonce():
    t = debut()
    anatomie(t, 0.3, 0.8, 3, 4)
    # flèches accrochées au nœud de 3^4 : « base » sous le 3 (largeur d'un chiffre : 0,46 cm), « exposant » depuis le 4
    t.append(r"\draw[otNavy, line width=0.8pt, -{Stealth[length=1.8mm]}] ([xshift=0.23cm, yshift=-0.1cm]b.base west) -- ++(0,-0.4);")
    t.append(rf"\node[anchor=north, text=otNavy, font={PETIT}, inner sep=1.3pt] at ([xshift=0.23cm, yshift=-0.52cm]b.base west) {{base}};")
    t.append(r"\draw[otOrange, line width=0.8pt, -{Stealth[length=1.8mm]}] ([xshift=0.08cm, yshift=0.04cm]b.north east) -- ++(0.4,0.28);")
    t.append(rf"\node[anchor=west, text=otOrange!85!black, font={PETIT}, inner sep=1.3pt] at ([xshift=0.5cm, yshift=0.32cm]b.north east) {{exposant}};")
    # (−2)^6 et −2^6 : un crochet rouge sous ce que l'exposant élève. Ses extrémités sont MESURÉES par des nœuds
    # fantômes de même police posés au même point : « (−2) » pour la 1re ligne, « − » et « −2 » pour encadrer le 2
    # de la 2e ligne. Crochets à la même distance sous la ligne de base sur les deux lignes.
    police = r"\fontsize{22}{26}\selectfont"
    for y, formule, debut_, fin_ in ((1.6, "(-2)^{6}", None, "(-2)"), (0.3, "-2^{6}", "-", "-2")):
        pos = f"({f2(3.4)},{f2(y)})"
        t.append(rf"\node[anchor=base west, text=otInk, font={police}, inner sep=0pt] at {pos} {{${formule}$}};")
        t.append(rf"\node[anchor=base west, font={police}, inner sep=0pt] (fin{y:.0f}) at {pos} {{$\phantom{{{fin_}}}$}};")
        if debut_:
            t.append(rf"\node[anchor=base west, font={police}, inner sep=0pt] (deb{y:.0f}) at {pos} {{$\phantom{{{debut_}}}$}};")
            a = f"deb{y:.0f}.base east"
        else:
            a = f"fin{y:.0f}.base west"
        b = f"fin{y:.0f}.base east"
        t.append(rf"\draw[otRed, line width=1.1pt] ([xshift=0.03cm, yshift=-0.2cm]{a}) -- ([xshift=0.03cm, yshift=-0.3cm]{a}) -- "
                 rf"([xshift=-0.03cm, yshift=-0.3cm]{b}) -- ([xshift=-0.03cm, yshift=-0.2cm]{b});")
    etiq(t, 5.4, 1.15, "l’exposant porte", ancre="west", coul="otRed", police=PETIT)
    etiq(t, 5.4, 0.77, "sur ce qui est souligné", ancre="west", coul="otRed", police=PETIT)
    return fin(t)


def ex1_corrige(q):
    t = debut()
    if q == 1:
        xd, yh = grille_3_4(t, 0.3, 0.35, c=0.2)
        etiq(t, (0.3 + xd) / 2, yh + 0.05, r"$3^{4} = 81$", ancre="south", coul="otNavy", police=MATH)
        xc, yc = cube_5(t, 2.75, 0.35, c=0.3)
        etiq(t, 2.75 + 0.75 + 0.27, yc + 0.08, r"$5^{3} = 125$", ancre="south", coul="otGreenDark", police=MATH)
        legende(t, 5.1, 2.45, [("otNavy", r"$3 \times 3 \times 3 \times 3 = 81$"), ("otMuted", "9 blocs de 9 carreaux"),
                                ("otGreenDark", r"$5 \times 5 \times 5 = 125$"), ("otMuted", "5 couches de 25 cubes")])
    elif q == 2:
        # six facteurs (−2), regroupés par deux : chaque paire donne +4 ; une seule formule, espacement et accolades posés par LaTeX
        paire = r"{\color{otGreenDark}\underbrace{\color{otInk}(-2) \times (-2)}_{\textstyle +4}}"
        t.append(rf"\node[anchor=north west, text=otInk, font={MATH}, inner sep=0pt] at (0.35,2.95) {{${paire} \times {paire} \times {paire}$}};")
        legende(t, 0.35, 1.3, [("otGreenDark", r"$(-2)^{6} = 4 \times 4 \times 4 = 64$ : 6 facteurs négatifs"),
                               ("otRed", r"$-2^{6} = -(2 \times 2 \times 2 \times 2 \times 2 \times 2) = -64$"),
                               ("otOrange!85!black", r"$(-3)^{3} = 9 \times (-3) = -27$ : 3 facteurs négatifs")])
    elif q == 3:
        # arbres de calcul de E = 5 + 2 × 3² et F = (5 + 2) × 3²
        def noeud(x, y, texte, coul="otNavy"):
            t.append(rf"\node[draw={coul}, fill=white, rounded corners=3pt, line width=0.9pt, text=otInk, font={MATH}, inner sep=3pt, minimum width=0.9cm] at ({f2(x)},{f2(y)}) {{{texte}}};")

        def fleche(x1, y1, x2, y2):
            t.append(rf"\draw[otMuted, line width=0.8pt, -{{Stealth[length=1.6mm]}}] ({f2(x1)},{f2(y1)}) -- ({f2(x2)},{f2(y2)});")

        etiq(t, 1.9, 3.9, r"$E = 5 + 2 \times 3^{2}$", coul="otNavy", police=MATH)
        noeud(1.0, 3.0, r"$3^{2} = 9$", "otOrange")
        noeud(1.0, 1.9, r"$2 \times 9 = 18$", "otOrange")
        noeud(1.9, 0.8, r"$5 + 18 = 23$", "otNavy")
        fleche(1.0, 2.72, 1.0, 2.18)
        fleche(1.1, 1.62, 1.6, 1.08)
        etiq(t, 6.1, 3.9, r"$F = (5 + 2) \times 3^{2}$", coul="otGreenDark", police=MATH)
        noeud(5.2, 3.0, r"$5 + 2 = 7$", "otGreenDark")
        noeud(7.0, 3.0, r"$3^{2} = 9$", "otOrange")
        noeud(6.1, 1.6, r"$7 \times 9 = 63$", "otGreenDark")
        fleche(5.3, 2.72, 5.85, 1.88)
        fleche(6.9, 2.72, 6.35, 1.88)
        etiq(t, 1.9, 0.15, "puissance, puis ×, puis +", ancre="north", coul="otMuted", police=PETIT)
        etiq(t, 6.1, 1.0, "parenthèses et puissance, puis ×", ancre="north", coul="otMuted", police=PETIT)
    else:
        # tableau de numération : 10^7 et 10^-5
        cols = ["$10^{7}$", "$10^{6}$", "$10^{5}$", "$10^{4}$", "$10^{3}$", "$10^{2}$", "$10$", "$1$",
                "$10^{-1}$", "$10^{-2}$", "$10^{-3}$", "$10^{-4}$", "$10^{-5}$"]
        w, h = 0.62, 0.5
        x0, y0 = 0.3, 2.6
        for i, c_ in enumerate(cols):
            x = x0 + i * w + (0.12 if i >= 8 else 0)
            t.append(rf"\filldraw[fill={'otNavy!12' if i < 8 else 'otOrange!15'}, draw=otRule, line width=0.6pt] ({f2(x)},{f2(y0)}) rectangle ({f2(x + w)},{f2(y0 + h)});")
            etiq(t, x + w / 2, y0 + h / 2, c_, police=r"\fontsize{8.5}{10}\selectfont")
            for r_, chiffres in ((0, LIGNE_10P7), (1, LIGNE_10M5)):
                y = y0 - (r_ + 1) * h
                t.append(rf"\draw[otRule, line width=0.6pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + w)},{f2(y + h)});")
                if chiffres[i] is not None:
                    etiq(t, x + w / 2, y + h / 2, f"${chiffres[i]}$", coul="otNavy" if r_ == 0 else "otOrange!85!black", police=CHIF)
        xv = x0 + 8 * w + 0.06
        t.append(rf"\fill[otRed] ({f2(xv)},{f2(y0 - 1.5 * h)}) circle (2pt);")
        legende(t, x0, y0 - 2 * h - 0.35, [("otNavy", r"$10^{7} = 10\,000\,000$ : un 1 suivi de 7 zéros"),
                                            ("otOrange!85!black", r"$10^{-5} = 0{,}000\,01$ : 5 chiffres après la virgule"),
                                            ("otGreenDark", r"$2^{-3} = \dfrac{1}{2^{3}} = \dfrac{1}{8} = 0{,}125$")])
    return fin(t)


# lignes du tableau de numération (chiffre ou None), colonnes 10^7 … 10^-5
LIGNE_10P7 = [1, 0, 0, 0, 0, 0, 0, 0, None, None, None, None, None]
LIGNE_10M5 = [None, None, None, None, None, None, None, 0, 0, 0, 0, 0, 1]


# ---------------------------------------------------------------------------
# Exercice 2 : règles de calcul
# ---------------------------------------------------------------------------
CASE = 0.36


def chiffres(t, x0, y0, texte, couleurs):
    """Chiffres dans des cases ; couleurs[i] = couleur de la case i (None : sans case)."""
    for i, (ch, c) in enumerate(zip(texte, couleurs)):
        x = x0 + i * CASE
        if c:
            t.append(rf"\filldraw[fill={c}!15, draw={c}, line width=0.6pt] ({f2(x)},{f2(y0)}) rectangle ({f2(x + CASE)},{f2(y0 + CASE)});")
        etiq(t, x + CASE / 2, y0 + CASE / 2, f"${ch}$", coul="otInk", police=MATH)
    return x0 + len(texte) * CASE


def ex2_enonce():
    t = debut()
    etiq(t, 0.3, 1.25, r"$10^{3} = 10 \times 10 \times 10 =$", ancre="west", police=MATH)
    chiffres(t, 3.45, 1.07, "1000", [None, "otNavy", "otNavy", "otNavy"])
    etiq(t, 3.45 + 2 * CASE + CASE / 2, 0.95, "3 zéros", ancre="north", coul="otNavy", police=PETIT)
    etiq(t, 5.4, 1.25, r"$2^{3} = 2 \times 2 \times 2$", ancre="west", police=MATH)
    etiq(t, 5.4, 0.55, "3 facteurs égaux à 2", ancre="west", coul="otMuted", police=PETIT)
    return fin(t)


def facteurs(t, x0, y0, n, base, coul, barre=0):
    """n cases « base » ; les « barre » premières sont barrées (simplification)."""
    for k in range(n):
        x = x0 + k * 0.5
        t.append(rf"\filldraw[fill={coul}!15, draw={coul}, line width=0.7pt, rounded corners=2pt] ({f2(x)},{f2(y0)}) rectangle ({f2(x + 0.42)},{f2(y0 + 0.42)});")
        etiq(t, x + 0.21, y0 + 0.21, f"${base}$", police=MATH)
        if k < barre:
            t.append(rf"\draw[otRed, line width=1.1pt] ({f2(x + 0.02)},{f2(y0 - 0.02)}) -- ({f2(x + 0.40)},{f2(y0 + 0.44)});")
    return x0 + n * 0.5


def ex2_corrige(q):
    t = debut()
    if q == 1:
        x = chiffres(t, 0.3, 2.3, "10000", [None] + ["otNavy"] * 4)
        etiq(t, x + 0.2, 2.48, r"$\times$", police=MATH)
        x = chiffres(t, x + 0.4, 2.3, "1000000", [None] + ["otOrange"] * 6)
        etiq(t, x + 0.2, 2.48, r"$=$", police=MATH)
        chiffres(t, 0.3, 1.45, "10000000000", [None] + ["otNavy"] * 4 + ["otOrange"] * 6)
        etiq(t, 0.3 + 11 * CASE + 0.2, 1.63, r"$= 10^{10}$", ancre="west", coul="otInk", police=MATH)
        legende(t, 0.3, 1.05, [("otInk", r"$10^{4} \times 10^{6} = 10^{4 + 6} = 10^{10}$ : on additionne les exposants"),
                               ("otInk", r"$\dfrac{10^{9}}{10^{3}} = 10^{9 - 3} = 10^{6}$ et $10^{2} \times 10^{-5} = 10^{-3}$")])
    elif q == 2:
        x = 0.3
        for g in range(4):
            x = chiffres(t, x, 2.3, "000", ["otNavy" if g % 2 == 0 else "otOrange"] * 3) + 0.12
        etiq(t, 0.3, 2.95, r"$(10^{3})^{4} = 10^{3} \times 10^{3} \times 10^{3} \times 10^{3}$ : $4$ groupes de $3$ zéros", ancre="west", police=LEG)
        etiq(t, x + 0.05, 2.48, r"$= 10^{12}$", ancre="west", police=MATH)
        legende(t, 0.3, 1.75, [("otInk", r"$(10^{3})^{4} = 10^{3 \times 4} = 10^{12}$ : on multiplie les exposants"),
                               ("otInk", r"$\dfrac{10^{3}}{10^{8}} = 10^{3 - 8} = 10^{-5}$")])
    elif q == 3:
        x = facteurs(t, 0.3, 2.4, 3, 2, "otNavy")
        etiq(t, x + 0.08, 2.61, r"$\times$", police=MATH)
        x = facteurs(t, x + 0.3, 2.4, 4, 2, "otOrange")
        etiq(t, x + 0.1, 2.61, r"$= 2^{7} = 128$", ancre="west", police=MATH)
        x = facteurs(t, 0.3, 1.5, 8, 7, "otGreenDark", barre=5)
        etiq(t, x + 0.1, 1.71, r"$\div$", ancre="west", police=MATH)
        x = facteurs(t, x + 0.5, 1.5, 5, 7, "otGreenDark", barre=5)
        etiq(t, x + 0.1, 1.71, r"$= 7^{3}$", ancre="west", police=MATH)
        legende(t, 0.3, 1.1, [("otInk", r"$2^{3} \times 2^{4} = 2^{3 + 4} = 2^{7} = 128$"),
                              ("otInk", r"$\dfrac{7^{8}}{7^{5}} = 7^{8 - 5} = 7^{3} = 343$ et $(5^{2})^{3} = 5^{6}$")])
    else:
        # 2^3 + 2^4 = 24 et 2^7 = 128 : barres à la même échelle (1 cm pour 20)
        k = 1 / 20
        for i, (v, e, c) in enumerate(((24, r"$2^{3} + 2^{4} = 24$", "otOrange"), (128, r"$2^{7} = 128$", "otNavy"))):
            y = 2.4 - i * 0.8
            t.append(rf"\filldraw[fill={c}!45, draw={c}, line width=0.8pt] (0.3,{f2(y)}) rectangle ({f2(0.3 + v * k)},{f2(y + 0.45)});")
            etiq(t, 0.3 + v * k + 0.12, y + 0.225, e, ancre="west", coul=c if c != "otOrange" else "otOrange!85!black", police=MATH)
        legende(t, 0.3, 1.2, [("otRed", r"$2^{3} + 2^{4} \neq 2^{7}$ : faux"),
                              ("otGreenDark", r"$3^{2} \times 3^{3} = 3^{5}$ : vrai"),
                              ("otGreenDark", r"$(2 \times 5)^{3} = 2^{3} \times 5^{3} = 1\,000$ : vrai")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : écriture scientifique
# ---------------------------------------------------------------------------
ECH_LUNE = 7.0 / EX3_LUNE        # cm par km : la distance Terre-Lune mesure 7 cm
ZOOM_GLOBULES = 12               # globules dessinés dans l'agrandissement du début du centimètre


def terre_lune(t, x0, y0, rayon_lumiere=False):
    """Terre et Lune à l'échelle (diamètres et distance centre à centre)."""
    rT, rL = EX3_D_TERRE / 2 * ECH_LUNE, EX3_D_LUNE / 2 * ECH_LUNE
    xL = x0 + EX3_LUNE * ECH_LUNE
    t.append(rf"\fill[otNavy] ({f2(x0)},{f2(y0)}) circle ({rT:.4f});")
    t.append(rf"\fill[otMuted] ({f2(xL)},{f2(y0)}) circle ({rL:.4f});")
    etiq(t, x0, y0 + 0.25, "Terre", ancre="south", coul="otNavy", police=PETIT)
    etiq(t, xL, y0 + 0.25, "Lune", ancre="south", coul="otMuted", police=PETIT)
    if rayon_lumiere:
        t.append(rf"\draw[otOrange, line width=1.4pt, -{{Stealth[length=2mm]}}] ({f2(xL - 0.08)},{f2(y0)}) -- ({f2(x0 + 0.12)},{f2(y0)});")
    return xL


def cote_h(t, x1, x2, y, texte, coul="otInk"):
    t.append(rf"\draw[{coul}, line width=0.7pt, {{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] ({f2(x1)},{f2(y)}) -- ({f2(x2)},{f2(y)});")
    t.append(rf"\draw[{coul}, line width=0.5pt] ({f2(x1)},{f2(y - 0.1)}) -- ({f2(x1)},{f2(y + 0.1)}) ({f2(x2)},{f2(y - 0.1)}) -- ({f2(x2)},{f2(y + 0.1)});")
    etiq(t, (x1 + x2) / 2, y - 0.12, texte, ancre="north", coul=coul, police=MATH)


def globule(t, cx, cy, r):
    """Globule rouge vu de face : disque creusé au centre."""
    t.append(rf"\fill[otRed!70] ({f2(cx)},{f2(cy)}) circle ({f2(r)});")
    t.append(rf"\fill[otRed!35] ({f2(cx)},{f2(cy)}) circle ({f2(r * 0.45)});")


def ex3_enonce():
    t = debut()
    xL = terre_lune(t, 0.5, 1.6)
    cote_h(t, 0.5, xL, 1.15, r"$384\,000$ km")
    etiq(t, 0.5 + (xL - 0.5) / 2, 2.35, "Terre et Lune à l’échelle", ancre="south", coul="otMuted", police=PETIT)
    globule(t, 0.95, -0.35, 0.42)
    cote_h(t, 0.53, 1.37, -0.95, r"$0{,}000\,008$ m", coul="otRed")
    etiq(t, 1.65, -0.35, "un globule rouge (très agrandi)", ancre="west", coul="otMuted", police=PETIT)
    return fin(t)


def sauts(t, x0, y0, chiffres_, depart, arrivee, coul):
    """Chiffres en cases et sauts de la virgule de la position « depart » à « arrivee » (positions entre cases)."""
    for i, ch in enumerate(chiffres_):
        x = x0 + i * CASE
        t.append(rf"\draw[otRule, line width=0.5pt] ({f2(x)},{f2(y0)}) rectangle ({f2(x + CASE)},{f2(y0 + CASE)});")
        etiq(t, x + CASE / 2, y0 + CASE / 2, f"${ch}$", police=MATH)
    pas = 1 if arrivee > depart else -1
    for p in range(depart, arrivee, pas):
        xa, xb = x0 + p * CASE, x0 + (p + pas) * CASE
        t.append(rf"\draw[{coul}, line width=0.8pt, -{{Stealth[length=1.4mm]}}] ({f2(xa)},{f2(y0 + CASE + 0.03)}) to[bend left=60] ({f2(xb)},{f2(y0 + CASE + 0.03)});")
    # virgule de départ (cercle vide) et d'arrivée (disque plein)
    t.append(rf"\filldraw[fill=white, draw={coul}, line width=0.8pt] ({f2(x0 + depart * CASE)},{f2(y0 + 0.02)}) circle (2pt);")
    t.append(rf"\fill[{coul}] ({f2(x0 + arrivee * CASE)},{f2(y0 + 0.02)}) circle (2pt);")
    return x0 + len(chiffres_) * CASE


def ex3_corrige(q):
    t = debut()
    if q == 1:
        x = sauts(t, 0.3, 2.2, "384000", 6, 1, "otNavy")
        etiq(t, x + 0.15, 2.38, r"$= 3{,}84 \times 10^{5}$", ancre="west", coul="otNavy", police=MATH)
        etiq(t, 0.3, 2.95, "la virgule recule de 5 rangs", ancre="west", coul="otMuted", police=PETIT)
        x = sauts(t, 0.3, 0.9, "0000008", 1, 7, "otRed")
        etiq(t, x + 0.15, 1.08, r"$= 8 \times 10^{-6}$", ancre="west", coul="otRed", police=MATH)
        etiq(t, 0.3, 1.65, "la virgule avance de 6 rangs", ancre="west", coul="otMuted", police=PETIT)
    elif q == 2:
        x = sauts(t, 0.3, 2.2, "25000", 1, 5, "otGreenDark")
        etiq(t, x + 0.15, 2.38, r"$2{,}5 \times 10^{4} = 25\,000$", ancre="west", coul="otGreenDark", police=MATH)
        etiq(t, 0.3, 2.95, "la virgule avance de 4 rangs", ancre="west", coul="otMuted", police=PETIT)
        x = sauts(t, 0.3, 0.9, "00091", 4, 1, "otOrange!85!black")
        etiq(t, x + 0.15, 1.08, r"$9{,}1 \times 10^{-3} = 0{,}009\,1$", ancre="west", coul="otOrange!85!black", police=MATH)
        etiq(t, 0.3, 1.65, "la virgule recule de 3 rangs", ancre="west", coul="otMuted", police=PETIT)
        legende(t, 0.3, 0.5, [("otNavy", r"$47 \times 10^{3} = 4{,}7 \times 10 \times 10^{3} = 4{,}7 \times 10^{4}$")])
    elif q == 3:
        xL = terre_lune(t, 0.5, 2.0, rayon_lumiere=True)
        etiq(t, 0.5 + (xL - 0.5) / 2, 2.12, "lumière", ancre="south", coul="otOrange!85!black", police=PETIT)
        legende(t, 0.5, 1.45, [("otInk", r"$t = \dfrac{3{,}84 \times 10^{5}}{3 \times 10^{5}} = 1{,}28$ s"),
                               ("otMuted", r"distance en km, vitesse $3 \times 10^{5}$ km/s")])
    else:
        # 1 cm et, très agrandi, le début de la file de globules
        t.append(r"\draw[otInk, line width=1pt] (0.3,2.6) -- (1.3,2.6);")
        t.append(r"\draw[otInk, line width=0.7pt] (0.3,2.5) -- (0.3,2.7) (1.3,2.5) -- (1.3,2.7);")
        etiq(t, 0.8, 2.75, "1 cm", ancre="south", police=PETIT)
        # zoom : les 12 premiers globules occupent 12 × 8 µm = 0,0096 cm du centimètre
        r = 0.29
        fin_zoom = 0.3 + ZOOM_GLOBULES * float(EX3_GLOBULE) * 100
        t.append(rf"\draw[otMuted, line width=0.5pt, dash pattern=on 2pt off 2pt] (0.3,2.5) -- (0.4,1.62) ({fin_zoom:.4f},2.5) -- ({f2(0.4 + 2 * r * ZOOM_GLOBULES)},1.62);")
        for i in range(ZOOM_GLOBULES):
            globule(t, 0.4 + r + 2 * r * i, 1.25, r)
        etiq(t, 0.4 + 2 * r * ZOOM_GLOBULES + 0.1, 1.25, r"$\ldots$", ancre="west", police=MATH)
        etiq(t, 1.55, 2.6, "dessous : son tout début, très agrandi", ancre="west", coul="otMuted", police=PETIT)
        legende(t, 0.3, 0.65, [("otRed", r"$\dfrac{10^{-2}}{8 \times 10^{-6}} = \dfrac{1}{8} \times 10^{4} = 1\,250$ globules")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : synthèse, la mémoire d'un téléphone
# ---------------------------------------------------------------------------
def telephone(t, x, y, h=2.2, plein=None):
    w = h * 0.5
    t.append(rf"\draw[otInk, line width=1.1pt, rounded corners=5pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + w)},{f2(y + h)});")
    t.append(rf"\draw[otMuted, line width=0.6pt, rounded corners=2pt] ({f2(x + 0.08)},{f2(y + 0.22)}) rectangle ({f2(x + w - 0.08)},{f2(y + h - 0.2)});")
    t.append(rf"\fill[otInk] ({f2(x + w / 2)},{f2(y + 0.11)}) circle (1.5pt);")
    return w


def ex4_enonce():
    t = debut()
    w = telephone(t, 0.3, 0.3)
    etiq(t, 0.3 + w / 2, 1.62, "128", police=GRAS, coul="otNavy")
    etiq(t, 0.3 + w / 2, 1.18, "Go", police=GRAS, coul="otNavy")
    # photo
    t.append(r"\draw[otInk, line width=0.9pt, rounded corners=2pt] (2.3,1.7) rectangle (3.5,2.5);")
    t.append(r"\fill[otGreen!60] (2.4,1.8) -- (2.85,2.25) -- (3.1,2.0) -- (3.25,2.15) -- (3.4,1.8) -- cycle;")
    t.append(r"\fill[otOrange] (3.22,2.33) circle (0.07);")
    etiq(t, 2.9, 2.6, "une photo : 4 Mo", ancre="south", police=PETIT)
    # transfert
    t.append(r"\draw[otNavy, line width=1.4pt, -{Stealth[length=2.4mm]}] (2.2,0.55) -- (3.9,0.55);")
    etiq(t, 3.05, 0.67, "40 Mo/s", ancre="south", coul="otNavy", police=PETIT)
    # disque dur
    t.append(r"\filldraw[fill=otSky, draw=otInk, line width=1.1pt, rounded corners=4pt] (4.3,0.3) rectangle (6.1,1.3);")
    t.append(r"\fill[otGreen] (5.85,0.5) circle (2pt);")
    etiq(t, 5.2, 0.8, "2 To", police=GRAS, coul="otNavy")
    etiq(t, 5.2, 1.4, "disque dur", ancre="south", coul="otMuted", police=PETIT)
    legende(t, 6.5, 2.4, [("otMuted", "1 Go = $10^{9}$ octets"), ("otMuted", "1 Mo = $10^{6}$ octets"), ("otMuted", "1 To = $10^{12}$ octets")], police=PETIT)
    return fin(t)


LOG_X0, LOG_PAS, LOG_E0 = 0.45, 1.3, 6     # axe logarithmique : 10^6 à x = 0,45 ; 1,3 cm par puissance de 10


def x_log(v):
    return LOG_X0 + (log10(float(v)) - LOG_E0) * LOG_PAS


def axe_log(t, y, e_max=12):
    """Axe gradué en puissances de 10 (échelle logarithmique) de 10^6 à 10^e_max octets."""
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(LOG_X0 - 0.2)},{f2(y)}) -- ({f2(x_log(10 ** e_max) + 0.5)},{f2(y)});")
    for e in range(LOG_E0, e_max + 1):
        x = x_log(10 ** e)
        t.append(rf"\draw[otInk, line width=0.8pt] ({f2(x)},{f2(y - 0.1)}) -- ({f2(x)},{f2(y + 0.1)});")
        etiq(t, x, y - 0.14, rf"$10^{{{e}}}$", ancre="north", police=r"\fontsize{9.5}{11}\selectfont")
    for e, nom in ((6, "1 Mo"), (9, "1 Go"), (12, "1 To")):
        etiq(t, x_log(10 ** e), y + 0.16, nom, ancre="south", coul="otMuted", police=PETIT)


def point_log(t, v, y, coul):
    t.append(rf"\fill[{coul}] ({f2(x_log(v))},{f2(y)}) circle (2.6pt);")


def fleche_log(t, v1, v2, y, texte, coul):
    """Flèche droite au-dessus de l'axe, de v1 à v2, avec des pointillés qui descendent vers les deux points."""
    x1, x2 = x_log(v1), x_log(v2)
    t.append(rf"\draw[{coul}, line width=0.5pt, dash pattern=on 2pt off 2pt] ({f2(x1)},{f2(y - 0.5)}) -- ({f2(x1)},{f2(y)}) ({f2(x2)},{f2(y - 0.5)}) -- ({f2(x2)},{f2(y)});")
    t.append(rf"\draw[{coul}, line width=1pt, -{{Stealth[length=1.8mm]}}] ({f2(x1)},{f2(y)}) -- ({f2(x2)},{f2(y)});")
    etiq(t, (x1 + x2) / 2, y + 0.08, texte, ancre="south", coul=coul, police=MATH)


def ex4_corrige(q):
    t = debut()
    tel = EX4_TEL * 10 ** 9
    if q == 1:
        y = 1.9
        axe_log(t, y)
        point_log(t, 10 ** 9, y, "otMuted")
        point_log(t, tel, y, "otNavy")
        etiq(t, x_log(tel), y + 0.16, "128 Go", ancre="south", coul="otNavy", police=PETIT)
        fleche_log(t, 10 ** 9, tel, y + 1.05, r"$\times 128$", "otNavy")
        etiq(t, 0.3, 3.75, "chaque graduation : 10 fois plus", ancre="west", coul="otMuted", police=PETIT)
        legende(t, 0.3, 1.05, [("otNavy", r"$128 \times 10^{9} = 1{,}28 \times 10^{2} \times 10^{9}$"),
                               ("otNavy", r"$= 1{,}28 \times 10^{11}$ octets")])
    elif q == 2:
        y = 1.9
        axe_log(t, y)
        photo = EX4_PHOTO * 10 ** 6
        point_log(t, photo, y, "otGreenDark")
        point_log(t, tel, y, "otNavy")
        etiq(t, x_log(photo) - 0.1, y + 0.16, "4 Mo", ancre="south west", coul="otGreenDark", police=PETIT)
        etiq(t, x_log(tel), y + 0.16, "128 Go", ancre="south", coul="otNavy", police=PETIT)
        fleche_log(t, photo, tel, y + 1.05, r"$\times 32\,000$", "otRed")
        etiq(t, 0.3, 3.75, "chaque graduation : 10 fois plus", ancre="west", coul="otMuted", police=PETIT)
        legende(t, 0.3, 1.05, [("otInk", r"$\dfrac{1{,}28 \times 10^{11}}{4 \times 10^{6}} = 0{,}32 \times 10^{5} = 3{,}2 \times 10^{4}$")])
    elif q == 3:
        # cadran : 53 min 20 s sur un tour de 60 min
        cx, cy, r = 1.6, 1.55, 1.1
        ang = 360 * F(3200, 3600)
        t.append(rf"\fill[otNavy!25] ({f2(cx)},{f2(cy)}) -- ({f2(cx)},{f2(cy + r)}) arc[start angle=90, end angle={90 - float(ang):.3f}, radius={f2(r)}] -- cycle;")
        t.append(rf"\draw[otInk, line width=1.1pt] ({f2(cx)},{f2(cy)}) circle ({f2(r)});")
        for m in range(0, 60, 5):
            a = radians(90 - 6 * m)
            t.append(rf"\draw[otInk, line width=0.8pt] ({f2(cx + 0.9 * r * cos(a))},{f2(cy + 0.9 * r * sin(a))}) -- ({f2(cx + r * cos(a))},{f2(cy + r * sin(a))});")
        etiq(t, cx, cy + r + 0.06, "0 min", ancre="south", coul="otMuted", police=PETIT)
        etiq(t, cx + r + 0.06, cy, "15", ancre="west", coul="otMuted", police=PETIT)
        etiq(t, cx, cy - r - 0.06, "30", ancre="north", coul="otMuted", police=PETIT)
        etiq(t, cx - r - 0.06, cy, "45", ancre="east", coul="otMuted", police=PETIT)
        legende(t, 3.3, 2.6, [("otInk", r"$t = \dfrac{1{,}28 \times 10^{11}}{4 \times 10^{7}} = 3\,200$ s"),
                              ("otRed", r"$3\,200$ s $= 53$ min $20$ s")])
    else:
        # disque de 2 000 Go : 15 sauvegardes de 128 Go, et 80 Go qui restent (1 cm pour 250 Go)
        k = 1 / 250
        x = 0.3
        for i in range(15):
            t.append(rf"\filldraw[fill=otNavy!{30 if i % 2 else 50}, draw=otNavy, line width=0.4pt] ({f2(x)},2.0) rectangle ({f2(x + 128 * k)},2.6);")
            x += 128 * k
        t.append(rf"\filldraw[fill=white, draw=otOrange, line width=0.8pt] ({f2(x)},2.0) rectangle ({f2(x + 80 * k)},2.6);")
        etiq(t, 0.3 + 64 * k, 2.68, "128 Go", ancre="south", coul="otNavy", police=PETIT)
        etiq(t, x + 80 * k, 2.68, "80 Go", ancre="south east", coul="otOrange!85!black", police=PETIT)
        cote_h(t, 0.3, x + 80 * k, 1.75, r"$2 \times 10^{12}$ octets $= 2\,000$ Go")
        legende(t, 0.3, 1.05, [("otInk", r"$\dfrac{2 \times 10^{12}}{1{,}28 \times 10^{11}} = 15{,}625$"),
                               ("otRed", "15 sauvegardes complètes, il reste 80 Go")])
    return fin(t)


def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Puissances};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 4e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Calculer une puissance", "Règles de calcul", "Écriture scientifique", "Synthèse : la mémoire"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    t.append(r"\node[anchor=base west, text=otNavy, font=\fontsize{40}{44}\selectfont, inner sep=0pt] at (6.0,2.1) {$10^{\color{otOrange}n}$};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "base-et-exposant-3-puissance-4-et-moins-2-puissance-6": ex1_enonce(),
    "3-puissance-4-egal-81-et-5-puissance-3-egal-125": ex1_corrige(1),
    "moins-2-puissance-6-egal-64-et-moins-2-puissance-6-sans-parentheses": ex1_corrige(2),
    "priorites-de-calcul-avec-une-puissance-23-et-63": ex1_corrige(3),
    "tableau-de-numeration-10-puissance-7-et-10-puissance-moins-5": ex1_corrige(4),
    "10-puissance-3-un-suivi-de-trois-zeros": ex2_enonce(),
    "produit-de-puissances-de-10-on-additionne-les-exposants": ex2_corrige(1),
    "puissance-d-une-puissance-10-puissance-12": ex2_corrige(2),
    "2-puissance-3-fois-2-puissance-4-egal-2-puissance-7": ex2_corrige(3),
    "2-puissance-3-plus-2-puissance-4-different-de-2-puissance-7": ex2_corrige(4),
    "terre-lune-a-l-echelle-384000-km-et-globule-rouge": ex3_enonce(),
    "ecriture-scientifique-3-84-fois-10-puissance-5-et-8-fois-10-puissance-moins-6": ex3_corrige(1),
    "ecriture-decimale-25000-et-0-0091": ex3_corrige(2),
    "lumiere-de-la-lune-a-la-terre-en-1-28-seconde": ex3_corrige(3),
    "1250-globules-rouges-alignes-sur-1-cm": ex3_corrige(4),
    "telephone-128-go-photo-4-mo-transfert-40-mo-par-seconde": ex4_enonce(),
    "128-go-egal-1-28-fois-10-puissance-11-octets": ex4_corrige(1),
    "32000-photos-dans-128-go": ex4_corrige(2),
    "transfert-3200-secondes-53-minutes-20": ex4_corrige(3),
    "disque-2-to-15-telephones-sauvegardes": ex4_corrige(4),
    "carte-exercices-puissances-4e": carte(),
}
