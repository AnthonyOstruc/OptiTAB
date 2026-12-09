# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de probabilités (3e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/probabilites-3e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
dessins sont fidèles aux données ci-dessous : nombre exact de billes et de
jetons de chaque couleur, secteurs de la roue à la bonne mesure d'angle,
barres et points proportionnels aux fréquences, probabilités des arbres égales
à celles de la page. ../verifier.py relit ces données et les compare à la page.

La page a 4 exercices : ex1_* (calculer une probabilité), ex2_* (deux
épreuves : tableau et arbres), ex3_* (fréquence et probabilité) et ex4_*
(type brevet : la loterie de la kermesse).
"""
from fractions import Fraction as F
from math import atan2, cos, radians, sin

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
MATH = r"\fontsize{11}{13}\selectfont"
CARTE_NUM = r"\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
# Ex1 : billes du sac, dans l'ordre du dessin (R rouge, V verte, B bleue), 5 par rangée
EX1_SAC = "BVRBVBRVBBVRBVBRVBVR"
EX1_ROUE = [("orange", 135), ("rouge", 90), ("bleu", 90), ("vert", 45)]   # secteurs en degrés, dans le sens direct
EX1_ROUE_DEPART = 60                                                      # le premier secteur commence à 60°
EX1_CARTES = 30                                                           # cartes numérotées de 1 à 30
# Ex2 : deux dés (somme) et urne
EX2_URNE = "RRN"                                                          # 2 boules rouges, 1 noire
# Ex3 : lancers d'un dé équilibré (nombre de lancers, nombre de 6 obtenus), punaise, dé de Tom
EX3_LANCERS = [(10, 3), (50, 11), (100, 15), (500, 79), (1000, 171), (5000, 838)]
EX3_PUNAISE = (800, 488)                                                  # lancers, « sur le dos »
EX3_PUNAISE_PREVISION = 3000
EX3_AUTRE_DE = (60, 14)                                                   # dé de Tom : lancers, nombre de 6
# Ex4 : loterie ; positions des jetons gagnants dans le sac (8 par rangée)
EX4_GAGNANTS = {1, 4, 6, 9, 15, 18, 20, 26, 29, 31, 35, 38}
EX4_NB = 40
EX4_PRIX, EX4_LOT, EX4_PARTIES = 2, 5, 200                                # € par partie, € par lot, parties prévues
EX4_CIBLE = F(1, 4)                                                       # probabilité de gagner voulue
EX4_FIN = {"G": 3, "P": 7}                                                # dernier tirage : jetons restants

COUL = {"R": "otRed", "V": "otGreenDark", "B": "otNavy", "N": "otInk",
        "orange": "otOrange", "rouge": "otRed", "bleu": "otNavy", "vert": "otGreenDark"}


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
    """Lignes de texte (ancre nord-ouest) ; une ligne avec \\dfrac prend plus de place. Renvoie le bas."""
    for coul, texte in lignes:
        t.append(rf"\node[anchor=north west, text={coul}, font={police}, inner sep=0pt] at ({f2(x)},{f2(y)}) {{{texte}}};")
        y -= PAS_FRAC if r"\dfrac" in texte else PAS
    return y


def dec(x, d):
    return f"{float(x):.{d}f}".replace(".", "{,}")


def num(n):
    """Entier écrit à la française pour LaTeX : 5\\,000."""
    s = str(n)
    return s if len(s) <= 3 else f"{s[:-3]}\\,{s[-3:]}"


def frac(a, b):
    return rf"$\frac{{{a}}}{{{b}}}$"


# ---------------------------------------------------------------------------
# Éléments de dessin
# ---------------------------------------------------------------------------
def bille(t, x, y, coul, r=0.15, pale=False):
    remplir = f"{coul}!22" if pale else coul
    trait = f"{coul}!45" if pale else f"{coul}!70!black"
    t.append(rf"\filldraw[fill={remplir}, draw={trait}, line width=0.6pt] ({f2(x)},{f2(y)}) circle ({f2(r)});")
    if not pale:
        t.append(rf"\fill[white, opacity=0.5] ({f2(x - r * 0.35)},{f2(y + r * 0.35)}) circle ({f2(r * 0.3)});")


def sac(t, x0, y0, larg, haut):
    """Contour d'un sac vu de face ; l'intérieur va de x0 à x0 + larg et de y0 à y0 + haut."""
    xm = x0 + larg / 2
    t.append(rf"\draw[otMuted, line width=1.1pt, rounded corners=8pt] ({f2(x0 - 0.05)},{f2(y0 + haut + 0.12)}) -- "
             rf"({f2(x0 - 0.25)},{f2(y0 - 0.15)}) -- ({f2(x0 + larg + 0.25)},{f2(y0 - 0.15)}) -- ({f2(x0 + larg + 0.05)},{f2(y0 + haut + 0.12)});")
    t.append(rf"\draw[otMuted, line width=1.1pt] ({f2(x0 - 0.05)},{f2(y0 + haut + 0.12)}) .. controls ({f2(xm - 0.3)},{f2(y0 + haut + 0.42)}) and "
             rf"({f2(xm + 0.3)},{f2(y0 + haut + 0.42)}) .. ({f2(x0 + larg + 0.05)},{f2(y0 + haut + 0.12)});")


SAC1_PAS, SAC1_PAR_LIGNE = 0.4, 5


def sac_billes(t, x0, y0, garder=None):
    """Sac de l'exercice 1 et ses 20 billes ; garder = couleurs vives (les autres pâles)."""
    rangees = -(-len(EX1_SAC) // SAC1_PAR_LIGNE)
    sac(t, x0, y0, 0.4 + (SAC1_PAR_LIGNE - 1) * SAC1_PAS, 0.4 + (rangees - 1) * SAC1_PAS)
    for k, c in enumerate(EX1_SAC):
        i, j = k % SAC1_PAR_LIGNE, k // SAC1_PAR_LIGNE
        bille(t, x0 + 0.2 + i * SAC1_PAS, y0 + 0.2 + j * SAC1_PAS, COUL[c], pale=garder is not None and c not in garder)


def secteurs():
    """(nom, angle de départ, angle de fin) de chaque secteur de la roue."""
    a, sortie = EX1_ROUE_DEPART, []
    for nom, ang in EX1_ROUE:
        sortie.append((nom, a, a + ang))
        a += ang
    return sortie


def roue(t, cx, cy, r, garder=None, angles=True):
    """Roue de loterie : chaque secteur à sa mesure ; mesures écrites à l'extérieur ; flèche fixe en haut."""
    for nom, a, b in secteurs():
        coul = COUL[nom]
        pale = garder is not None and nom != garder
        remplir = f"{coul}!18" if pale else f"{coul}!70"
        t.append(rf"\fill[{remplir}] ({f2(cx)},{f2(cy)}) -- ({f2(cx + r * cos(radians(a)))},{f2(cy + r * sin(radians(a)))}) "
                 rf"arc[start angle={a:.3f}, end angle={b:.3f}, radius={f2(r)}] -- cycle;")
    for nom, a, b in secteurs():
        t.append(rf"\draw[white, line width=1.3pt] ({f2(cx)},{f2(cy)}) -- ({f2(cx + r * cos(radians(a)))},{f2(cy + r * sin(radians(a)))});")
    t.append(rf"\draw[otInk, line width=1.1pt] ({f2(cx)},{f2(cy)}) circle ({f2(r)});")
    t.append(rf"\fill[otInk] ({f2(cx)},{f2(cy)}) circle (2.2pt);")
    t.append(rf"\fill[otInk] ({f2(cx - 0.14)},{f2(cy + r + 0.34)}) -- ({f2(cx + 0.14)},{f2(cy + r + 0.34)}) -- ({f2(cx)},{f2(cy + r + 0.03)}) -- cycle;")
    if angles:
        for nom, a, b in secteurs():
            m = (a + b) / 2
            pale = garder is not None and nom != garder
            ancre = f"{(m + 180) % 360:.1f}"
            etiq(t, cx + (r + 0.07) * cos(radians(m)), cy + (r + 0.07) * sin(radians(m)), rf"${b - a}^{{\circ}}$",
                 ancre=ancre, coul="otMuted" if pale else "otInk", police=MATH)


def premier(n):
    return n > 1 and all(n % k for k in range(2, int(n ** 0.5) + 1))


CARTE_W, CARTE_H, CARTE_GAP, CARTE_COL = 0.68, 0.5, 0.08, 10


def cartes(t, x0, y0, garder=None):
    """Cartes de 1 à 30, 10 par rangée, coin haut-gauche en (x0 ; y0) ; garder(n) vrai = carte mise en valeur."""
    for n in range(1, EX1_CARTES + 1):
        i, j = (n - 1) % CARTE_COL, (n - 1) // CARTE_COL
        x, y = x0 + i * (CARTE_W + CARTE_GAP), y0 - j * (CARTE_H + CARTE_GAP)
        vif = garder is not None and garder(n)
        fond = "otGreen!35" if vif else "white"
        bord = "otGreenDark" if vif else ("otMuted" if garder is None else "otRule")
        t.append(rf"\filldraw[fill={fond}, draw={bord}, line width={1.2 if vif else 0.7}pt, rounded corners=2pt] "
                 rf"({f2(x)},{f2(y)}) rectangle ({f2(x + CARTE_W)},{f2(y - CARTE_H)});")
        etiq(t, x + CARTE_W / 2, y - CARTE_H / 2, f"${n}$", coul="otMuted" if (garder is not None and not vif) else "otInk", police=CARTE_NUM)


PIPS = {1: [(0.5, 0.5)], 2: [(0.27, 0.73), (0.73, 0.27)], 3: [(0.27, 0.73), (0.5, 0.5), (0.73, 0.27)],
        4: [(0.27, 0.27), (0.27, 0.73), (0.73, 0.27), (0.73, 0.73)],
        5: [(0.27, 0.27), (0.27, 0.73), (0.73, 0.27), (0.73, 0.73), (0.5, 0.5)],
        6: [(0.27, 0.22), (0.27, 0.5), (0.27, 0.78), (0.73, 0.22), (0.73, 0.5), (0.73, 0.78)]}


def de(t, x, y, coul, valeur, c=0.7):
    """Dé vu de face (face « valeur »), coin bas-gauche en (x ; y)."""
    t.append(rf"\filldraw[fill={coul}!15, draw={coul}, line width=1.1pt, rounded corners=4pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + c)},{f2(y + c)});")
    for u, v in PIPS[valeur]:
        t.append(rf"\fill[{coul}!85!black] ({f2(x + u * c)},{f2(y + v * c)}) circle ({f2(c * 0.075)});")


def urne(t, x0, y0, larg=1.9, haut=1.25):
    """Bocal ouvert et ses boules (EX2_URNE), de gauche à droite."""
    t.append(rf"\draw[otMuted, line width=1.1pt, rounded corners=10pt] ({f2(x0)},{f2(y0 + haut)}) -- ({f2(x0)},{f2(y0)}) -- "
             rf"({f2(x0 + larg)},{f2(y0)}) -- ({f2(x0 + larg)},{f2(y0 + haut)});")
    t.append(rf"\draw[otMuted, line width=1.1pt] ({f2(x0 - 0.12)},{f2(y0 + haut)}) -- ({f2(x0 + 0.22)},{f2(y0 + haut)});")
    t.append(rf"\draw[otMuted, line width=1.1pt] ({f2(x0 + larg - 0.22)},{f2(y0 + haut)}) -- ({f2(x0 + larg + 0.12)},{f2(y0 + haut)});")
    pas = larg / (len(EX2_URNE) + 1)
    for k, c in enumerate(EX2_URNE):
        bille(t, x0 + pas * (k + 1), y0 + 0.36, COUL[c], r=0.24)


CELL = 0.62


def tableau_sommes(t, x0, y0, marque):
    """Tableau à double entrée des sommes de deux dés, coin haut-gauche (x0 ; y0) ; marque = {somme: couleur}."""
    etiq(t, x0 + 4 * CELL, y0 + 0.08, "dé bleu", ancre="south", coul="otNavy", police=PETIT)
    t.append(rf"\node[rotate=90, anchor=south, text=otRed, font={PETIT}, inner sep=1.3pt] at ({f2(x0 - 0.08)},{f2(y0 - 4 * CELL)}) {{dé rouge}};")
    for i in range(7):
        for j in range(7):
            x, y = x0 + i * CELL, y0 - j * CELL
            if i == 0 and j == 0:
                t.append(rf"\filldraw[fill=otSky, draw=otRule, line width=0.6pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + CELL)},{f2(y - CELL)});")
                etiq(t, x + CELL / 2, y - CELL / 2, "$+$", police=MATH)
                continue
            if i == 0 or j == 0:
                v, coul = (j, "otRed") if i == 0 else (i, "otNavy")
                t.append(rf"\filldraw[fill={coul}!12, draw=otRule, line width=0.6pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + CELL)},{f2(y - CELL)});")
                etiq(t, x + CELL / 2, y - CELL / 2, rf"$\mathbf{{{v}}}$", coul=coul, police=MATH)
                continue
            s = i + j
            fond = marque.get(s, "white")
            t.append(rf"\filldraw[fill={fond}, draw=otRule, line width=0.6pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + CELL)},{f2(y - CELL)});")
            etiq(t, x + CELL / 2, y - CELL / 2, f"${s}$", coul="otInk" if s in marque else "otMuted", police=MATH)


def arbre(t, x0, y0, p1, p2, feuilles, chemin, entetes, dx=2.1, dy1=2.4, dy2=1.1):
    """Arbre à deux épreuves.
    p1 = [(issue, texte de la probabilité)] ; p2[issue] = [(issue, texte)] ;
    feuilles[(i1, i2)] = texte écrit au bout du chemin ; chemin = (i1, i2) en rouge."""
    n1 = len(p1)
    ys1 = [y0 + dy1 * ((n1 - 1) / 2 - k) for k in range(n1)]
    haut = y0
    for (i1, q1), y1 in zip(p1, ys1):
        vif1 = chemin[0] == i1
        coul1 = "otRed" if vif1 else "otNavy"
        t.append(rf"\draw[{coul1}, line width={1.6 if vif1 else 1.0}pt] ({f2(x0)},{f2(y0)}) -- ({f2(x0 + dx - 0.25)},{f2(y1)});")
        xm, ym = x0 + (dx - 0.25) / 2, (y0 + y1) / 2
        etiq(t, xm - 0.1, ym + (0.18 if y1 > y0 else -0.18), q1, ancre="south east" if y1 > y0 else "north east", coul=coul1, police=MATH)
        etiq(t, x0 + dx, y1, f"${i1}$", coul=coul1, police=MATH)
        lst = p2[i1]
        n2 = len(lst)
        ys2 = [y1 + dy2 * ((n2 - 1) / 2 - k) for k in range(n2)]
        for (i2, q2), y2 in zip(lst, ys2):
            vif2 = vif1 and chemin[1] == i2
            coul2 = "otRed" if vif2 else "otNavy"
            t.append(rf"\draw[{coul2}, line width={1.6 if vif2 else 1.0}pt] ({f2(x0 + dx + 0.25)},{f2(y1)}) -- ({f2(x0 + 2 * dx - 0.25)},{f2(y2)});")
            xm2, ym2 = x0 + 1.5 * dx, (y1 + y2) / 2
            if y2 > y1:
                etiq(t, xm2 - 0.05, ym2 + 0.12, q2, ancre="south east", coul=coul2, police=MATH)
            elif y2 < y1:
                etiq(t, xm2 - 0.05, ym2 - 0.12, q2, ancre="north east", coul=coul2, police=MATH)
            else:
                etiq(t, xm2, y2 + 0.1, q2, ancre="south", coul=coul2, police=MATH)
            etiq(t, x0 + 2 * dx, y2, f"${i2}$", coul=coul2, police=MATH)
            if (i1, i2) in feuilles:
                etiq(t, x0 + 2 * dx + 0.35, y2, feuilles[(i1, i2)], ancre="west", coul=coul2, police=MATH)
            haut = max(haut, y2)
    t.append(rf"\fill[otInk] ({f2(x0)},{f2(y0)}) circle (1.8pt);")
    etiq(t, x0 + dx, haut + 0.55, entetes[0], ancre="south", coul="otMuted", police=PETIT)
    etiq(t, x0 + 2 * dx, haut + 0.55, entetes[1], ancre="south", coul="otMuted", police=PETIT)


def axe_y(t, x0, y0, k, vmax, ticks):
    """Axe vertical des fréquences, avec graduations (petits traits, pas de quadrillage)."""
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(x0)},{f2(y0)}) -- ({f2(x0)},{f2(y0 + vmax * k + 0.35)});")
    for g in ticks:
        t.append(rf"\draw[otInk, line width=0.7pt] ({f2(x0 - 0.08)},{f2(y0 + g * k)}) -- ({f2(x0)},{f2(y0 + g * k)});")
        etiq(t, x0 - 0.12, y0 + g * k, dec(g, 1), ancre="east", coul="otMuted", police=PETIT)


def barres(t, x0, y0, valeurs, etiquettes, k, pas, larg, couleurs=None):
    """Barres de hauteur valeur × k (même échelle pour toutes) ; renvoie l'abscisse de fin de l'axe."""
    xfin = x0 + 0.3 + pas * len(valeurs)
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x0)},{f2(y0)}) -- ({f2(xfin)},{f2(y0)});")
    for i, (v, e) in enumerate(zip(valeurs, etiquettes)):
        x = x0 + 0.3 + pas * i + (pas - larg) / 2
        coul = (couleurs or ["otNavy"] * len(valeurs))[i]
        t.append(rf"\filldraw[fill={coul}!55, draw={coul}, line width=0.8pt] ({f2(x)},{f2(y0)}) rectangle ({f2(x + larg)},{f2(y0 + float(v) * k)});")
        etiq(t, x + larg / 2, y0 - 0.1, e, ancre="north", coul="otInk", police=PETIT)
    return xfin


def etoile(t, x, y, r=0.105):
    pts = []
    for i in range(10):
        a = radians(90 + 36 * i)
        rr = r if i % 2 == 0 else r * 0.42
        pts.append(f"({f2(x + rr * cos(a))},{f2(y + rr * sin(a))})")
    t.append(r"\fill[white] " + " -- ".join(pts) + " -- cycle;")


JETON_PAS, JETON_PAR_LIGNE = 0.42, 8


def jetons(t, x0, y0, total, nouveaux=0):
    """Jetons en grille (8 par rangée) : gagnants (orange, étoile) aux positions EX4_GAGNANTS, perdants gris ;
    les « nouveaux » perdants (les derniers) sont entourés de rouge."""
    for k in range(total):
        i, j = k % JETON_PAR_LIGNE, k // JETON_PAR_LIGNE
        x, y = x0 + 0.2 + i * JETON_PAS, y0 + 0.2 + j * JETON_PAS
        if k in EX4_GAGNANTS:
            t.append(rf"\filldraw[fill=otOrange, draw=otOrange!70!black, line width=0.6pt] ({f2(x)},{f2(y)}) circle (0.165);")
            etoile(t, x, y)
        else:
            nouveau = k >= total - nouveaux
            t.append(rf"\filldraw[fill=otMuted!30, draw={'otRed' if nouveau else 'otMuted'}, line width={1.4 if nouveau else 0.6}pt] "
                     rf"({f2(x)},{f2(y)}) circle (0.165);")


def sac_jetons(t, x0, y0, total, nouveaux=0):
    rangees = -(-total // JETON_PAR_LIGNE)
    sac(t, x0, y0, 0.4 + (JETON_PAR_LIGNE - 1) * JETON_PAS, 0.4 + (rangees - 1) * JETON_PAS)
    jetons(t, x0, y0, total, nouveaux)


# ---------------------------------------------------------------------------
# Exercice 1 : calculer une probabilité
# ---------------------------------------------------------------------------
def ex1_enonce():
    t = debut()
    sac_billes(t, 0.5, 2.75)
    roue(t, 5.4, 3.55, 1.1)
    cartes(t, 0.25, 1.75)
    return fin(t)


def ex1_corrige(q):
    t = debut()
    if q == 1:
        sac_billes(t, 0.3, 0.4, garder="R")
        legende(t, 2.85, 2.35, [("otRed", "5 billes rouges"), ("otInk", "sur 20 billes en tout"),
                                ("otInk", r"$P(R) = \dfrac{5}{20} = \dfrac{1}{4}$")])
    elif q == 2:
        sac_billes(t, 0.3, 0.4, garder="RB")
        legende(t, 2.85, 2.35, [("otInk", "13 billes ne sont pas vertes"), ("otGreenDark", r"$P(V) = \dfrac{7}{20}$"),
                                ("otInk", r"$P(\overline{V}) = 1 - \dfrac{7}{20} = \dfrac{13}{20}$")])
    elif q == 3:
        roue(t, 1.75, 1.65, 1.25, garder="vert")
        legende(t, 3.95, 2.75, [("otGreenDark", "secteur vert : 45°"), ("otInk", "tour complet : 360°"),
                                ("otInk", r"$P(\text{vert}) = \dfrac{45}{360} = \dfrac{1}{8}$")])
    else:
        cartes(t, 0.25, 3.2, garder=premier)
        legende(t, 0.25, 1.35, [("otGreenDark", "10 nombres premiers : 2, 3, 5, 7, 11, 13, 17, 19, 23, 29"),
                                ("otInk", r"$P(\text{premier}) = \dfrac{10}{30} = \dfrac{1}{3}$")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : deux épreuves
# ---------------------------------------------------------------------------
def ex2_enonce():
    t = debut()
    de(t, 0.3, 0.75, "otRed", 3)
    de(t, 1.35, 0.75, "otNavy", 5)
    etiq(t, 1.175, 0.45, "Partie A", ancre="north", coul="otMuted", police=PETIT)
    urne(t, 3.3, 0.55)
    etiq(t, 4.25, 0.45, "Partie B", ancre="north", coul="otMuted", police=PETIT)
    return fin(t)


def proba_urne(remise):
    """Probabilités exactes de l'arbre de l'urne : p1[c], p2[(c1, c2)]."""
    n = len(EX2_URNE)
    p1 = {c: F(EX2_URNE.count(c), n) for c in "RN"}
    p2 = {}
    for c1 in "RN":
        reste = EX2_URNE if remise else EX2_URNE.replace(c1, "", 1)
        for c2 in "RN":
            if reste.count(c2):
                p2[(c1, c2)] = F(reste.count(c2), len(reste))
    return p1, p2


def ftex(q):
    q = F(q)
    return f"${q.numerator}$" if q.denominator == 1 else frac(q.numerator, q.denominator)


def ex2_corrige(q):
    t = debut()
    if q in (1, 2):
        marque = {7: "otGreen!35"} if q == 1 else {8: "otOrange!35", 4: "otNavy!20"}
        tableau_sommes(t, 0.55, 4.75, marque)
        x = 0.55 + 7 * CELL + 0.35
        if q == 1:
            legende(t, x, 4.35, [("otInk", r"$6 \times 6 = 36$ issues"), ("otGreenDark", "6 issues de somme 7"),
                                 ("otInk", r"$P(7) = \dfrac{6}{36} = \dfrac{1}{6}$")])
        else:
            legende(t, x, 4.35, [("otOrange!80!black", "somme 8 : 5 issues"), ("otNavy", "somme 4 : 3 issues"),
                                 ("otInk", r"$P(8) = \dfrac{5}{36}$"), ("otInk", r"$P(4) = \dfrac{3}{36}$")])
    else:
        remise = q == 3
        p1, p2 = proba_urne(remise)
        branches1 = [(c, ftex(p1[c])) for c in "RN"]
        branches2 = {c1: [(c2, ftex(p2[(c1, c2)])) for c2 in "RN" if (c1, c2) in p2] for c1 in "RN"}
        feuilles = {k: ftex(p1[k[0]] * v) for k, v in p2.items()}
        arbre(t, 0.35, 3.0, branches1, branches2, feuilles, ("R", "R"), ("1er tirage", "2e tirage"))
        a, b = p1["R"], p2[("R", "R")]
        legende(t, 0.35, 0.45, [("otMuted", "avec remise : l’urne est la même au 2e tirage" if remise
                                 else "sans remise : il reste 1 rouge et 1 noire"),
                                ("otRed", rf"$P(RR) = \dfrac{{{a.numerator}}}{{{a.denominator}}} \times \dfrac{{{b.numerator}}}{{{b.denominator}}} "
                                          rf"= \dfrac{{{(a * b).numerator}}}{{{(a * b).denominator}}}$")],
                police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : fréquence et probabilité
# ---------------------------------------------------------------------------
SOL = 0.5
PUNAISE_D, PUNAISE_L = 0.9, 0.7        # diamètre de la tête, longueur de la pointe


def punaise(t, x, dos):
    """Punaise posée sur le sol y = SOL : sur le dos (pointe en l'air) ou sur le côté
    (appuyée sur le bord de la tête et sur la pointe, la pointe perpendiculaire à la tête)."""
    r, L = PUNAISE_D / 2, PUNAISE_L
    if dos:
        t.append(rf"\draw[otNavy, line width=3pt, line cap=round] ({f2(x - r)},{f2(SOL + 0.05)}) -- ({f2(x + r)},{f2(SOL + 0.05)});")
        t.append(rf"\draw[otInk, line width=1.2pt] ({f2(x)},{f2(SOL + 0.05)}) -- ({f2(x)},{f2(SOL + 0.05 + L)});")
        return
    # angle a de la tête avec l'horizontale : le bord bas et la pointe touchent le sol (r sin a = L cos a)
    a = atan2(L, r)
    u, n = (cos(a), sin(a)), (sin(a), -cos(a))
    cx, cy = x, SOL + r * sin(a) + 0.05
    t.append(rf"\draw[otNavy, line width=3pt, line cap=round] ({f2(cx - r * u[0])},{f2(cy - r * u[1])}) -- ({f2(cx + r * u[0])},{f2(cy + r * u[1])});")
    t.append(rf"\draw[otInk, line width=1.2pt] ({f2(cx)},{f2(cy)}) -- ({f2(cx + L * n[0])},{f2(cy + L * n[1])});")


def ex3_enonce():
    t = debut()
    de(t, 0.4, SOL, "otNavy", 6, c=0.85)
    etiq(t, 0.825, SOL - 0.2, "le dé de Noé", ancre="north", coul="otMuted", police=PETIT)
    t.append(rf"\draw[otInk, line width=1.1pt] (2.3,{SOL}) -- (6.2,{SOL});")
    punaise(t, 3.2, True)
    etiq(t, 3.2, SOL - 0.2, "sur le dos", ancre="north", coul="otMuted", police=PETIT)
    punaise(t, 5.0, False)
    etiq(t, 5.15, SOL - 0.2, "sur le côté", ancre="north", coul="otMuted", police=PETIT)
    etiq(t, 4.25, 1.55, "la punaise de Lina", ancre="south", coul="otMuted", police=PETIT)
    return fin(t)


K3 = 9.0            # 1 de fréquence ↔ 9 cm (0,1 ↔ 0,9 cm)


def ex3_corrige(q):
    t = debut()
    if q == 1:
        donnees = [EX3_LANCERS[0], EX3_LANCERS[-1]]
        axe_y(t, 1.0, 0.6, K3, 0.32, (0.1, 0.2, 0.3))
        xfin = barres(t, 1.0, 0.6, [F(k, n) for n, k in donnees], [num(n) for n, _ in donnees], K3, pas=1.5, larg=0.8)
        for i, (n, k) in enumerate(donnees):
            x = 1.0 + 0.3 + 1.5 * i + 0.75
            etiq(t, x, 0.6 + float(F(k, n)) * K3 + 0.06, f"${dec(F(k, n), 4 if i else 1)}$", ancre="south", coul="otNavy", police=MATH)
        legende(t, xfin + 0.45, 3.5, [("otInk", r"$f_{10} = \dfrac{3}{10} = 0{,}3$"),
                                      ("otInk", r"$f_{5\,000} = \dfrac{838}{5\,000}$"), ("otInk", r"$f_{5\,000} = 0{,}1676$")])
        etiq(t, 1.0 + (xfin - 1.0) / 2, 0.1, "nombre de lancers", ancre="north", coul="otMuted", police=PETIT)
        etiq(t, 0.9, 0.6 + 0.32 * K3 + 0.4, "fréquence du 6", ancre="south west", coul="otMuted", police=PETIT)
    elif q == 2:
        axe_y(t, 0.85, 0.75, K3, 0.32, (0.1, 0.2, 0.3))
        vals = [F(k, n) for n, k in EX3_LANCERS]
        xfin = barres(t, 0.85, 0.75, vals, [num(n) for n, _ in EX3_LANCERS], K3, pas=0.95, larg=0.55)
        y6 = 0.75 + K3 / 6
        t.append(rf"\draw[otRed, line width=1.2pt, dash pattern=on 4pt off 2.5pt] (0.85,{f2(y6)}) -- ({f2(xfin)},{f2(y6)});")
        etiq(t, xfin + 0.08, y6, r"$\frac{1}{6} \approx 0{,}167$", ancre="west", coul="otRed", police=MATH)
        etiq(t, 0.85 + (xfin - 0.85) / 2, 0.25, "nombre de lancers", ancre="north", coul="otMuted", police=PETIT)
        etiq(t, 0.75, 0.75 + 0.32 * K3 + 0.4, "fréquence du 6", ancre="south west", coul="otMuted", police=PETIT)
    elif q == 3:
        n, k = EX3_PUNAISE
        L, x0, y0 = 6.4, 0.4, 2.0
        xs = x0 + L * k / n
        t.append(rf"\filldraw[fill=otNavy!22, draw=otNavy, line width=0.9pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(xs)},{f2(y0 + 0.7)});")
        t.append(rf"\filldraw[fill=otMuted!22, draw=otMuted, line width=0.9pt] ({f2(xs)},{f2(y0)}) rectangle ({f2(x0 + L)},{f2(y0 + 0.7)});")
        etiq(t, (x0 + xs) / 2, y0 + 0.35, f"sur le dos : {k}", coul="otNavy", police=GRAS)
        etiq(t, (xs + x0 + L) / 2, y0 + 0.35, f"côté : {n - k}", coul="otInk", police=TXT)
        etiq(t, x0 + L / 2, y0 + 0.82, f"{n} lancers", ancre="south", coul="otMuted", police=PETIT)
        legende(t, x0, y0 - 0.3, [("otInk", rf"$f = \dfrac{{{k}}}{{{n}}} = {dec(F(k, n), 2)}$"),
                                  ("otRed", f"sur {num(EX3_PUNAISE_PREVISION)} lancers : environ "
                                            f"{num(int(EX3_PUNAISE_PREVISION * F(k, n)))} fois sur le dos")])
    else:
        lignes = [("Noé, 10 lancers", F(EX3_LANCERS[0][1], EX3_LANCERS[0][0]), "otNavy"),
                  ("Noé, 50 lancers", F(EX3_LANCERS[1][1], EX3_LANCERS[1][0]), "otNavy"),
                  ("Noé, 100 lancers", F(EX3_LANCERS[2][1], EX3_LANCERS[2][0]), "otNavy"),
                  ("Tom, 60 lancers", F(EX3_AUTRE_DE[1], EX3_AUTRE_DE[0]), "otOrange!85!black"),
                  (f"Noé, {num(5000)} lancers", F(EX3_LANCERS[-1][1], EX3_LANCERS[-1][0]), "otNavy")]
        xa, k, ybas, pas = 3.0, 13.0, 0.75, 0.55      # 1 de fréquence ↔ 13 cm
        ytop = ybas + 0.35 + pas * len(lignes)
        t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(xa)},{f2(ybas)}) -- ({f2(xa + 0.35 * k + 0.2)},{f2(ybas)});")
        for g in (0, 0.1, 0.2, 0.3):
            t.append(rf"\draw[otInk, line width=0.7pt] ({f2(xa + g * k)},{f2(ybas)}) -- ({f2(xa + g * k)},{f2(ybas - 0.08)});")
            etiq(t, xa + g * k, ybas - 0.12, dec(g, 1) if g else "0", ancre="north", coul="otMuted", police=PETIT)
        x6 = xa + k / 6
        t.append(rf"\draw[otRed, line width=1.1pt, dash pattern=on 4pt off 2.5pt] ({f2(x6)},{f2(ybas)}) -- ({f2(x6)},{f2(ytop)});")
        etiq(t, x6, ytop + 0.05, r"$\frac{1}{6}$", ancre="south", coul="otRed", police=MATH)
        for i, (nom, v, coul) in enumerate(lignes):
            y = ytop - 0.35 - pas * i
            etiq(t, xa - 0.15, y, nom, ancre="east", coul=coul, police=PETIT)
            t.append(rf"\draw[otRule, line width=0.5pt, dash pattern=on 1pt off 2pt] ({f2(xa)},{f2(y)}) -- ({f2(xa + float(v) * k - 0.12)},{f2(y)});")
            t.append(rf"\fill[{coul}] ({f2(xa + float(v) * k)},{f2(y)}) circle (2.6pt);")
            etiq(t, xa + 0.35 * k + 0.35, y, f"${dec(v, 3)}$", ancre="west", coul=coul, police=MATH)
        etiq(t, xa + 0.35 * k / 2, ybas - 0.55, "fréquence du 6", ancre="north", coul="otMuted", police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : type brevet, la loterie de la kermesse
# ---------------------------------------------------------------------------
def legende_jetons(t, x, y):
    t.append(rf"\filldraw[fill=otOrange, draw=otOrange!70!black, line width=0.6pt] ({f2(x)},{f2(y)}) circle (0.165);")
    etoile(t, x, y)
    etiq(t, x + 0.3, y, "jeton gagnant", ancre="west", police=TXT)
    t.append(rf"\filldraw[fill=otMuted!30, draw=otMuted, line width=0.6pt] ({f2(x)},{f2(y - 0.55)}) circle (0.165);")
    etiq(t, x + 0.3, y - 0.55, "jeton perdant", ancre="west", police=TXT)


def ex4_enonce():
    t = debut()
    sac_jetons(t, 0.3, 0.3, EX4_NB)
    legende_jetons(t, 4.55, 2.2)
    etiq(t, 4.4, 0.95, f"une partie : {EX4_PRIX} €", ancre="west", coul="otMuted", police=TXT)
    etiq(t, 4.4, 0.45, f"un lot : {EX4_LOT} €", ancre="west", coul="otMuted", police=TXT)
    return fin(t)


def ex4_corrige(q):
    t = debut()
    g = len(EX4_GAGNANTS)
    n = EX4_NB
    if q == 1:
        sac_jetons(t, 0.3, 0.3, n)
        legende(t, 4.35, 2.6, [("otOrange!80!black", f"{g} jetons gagnants"), ("otInk", f"sur {n} jetons en tout"),
                               ("otInk", rf"$P(G) = \dfrac{{{g}}}{{{n}}} = \dfrac{{3}}{{10}}$")])
    elif q == 2:
        recette = EX4_PRIX * EX4_PARTIES
        lots = int(EX4_PARTIES * F(g, n))
        cout = lots * EX4_LOT
        k = 3.0 / 400                          # 100 € ↔ 0,75 cm
        x0, y0 = 0.4, 0.6
        t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x0)},{f2(y0)}) -- ({f2(x0 + 3.5)},{f2(y0)});")
        for i, (v, e, c) in enumerate(((recette, "recette", "otGreenDark"), (cout, "lots", "otOrange"))):
            x = x0 + 0.3 + 1.45 * i
            t.append(rf"\filldraw[fill={c}!55, draw={c}, line width=0.8pt] ({f2(x)},{f2(y0)}) rectangle ({f2(x + 0.95)},{f2(y0 + v * k)});")
            etiq(t, x + 0.475, y0 + v * k + 0.06, f"{v} €", ancre="south", coul=c if c != "otOrange" else "otOrange!80!black", police=TXT)
            etiq(t, x + 0.475, y0 - 0.1, e, ancre="north", coul="otInk", police=PETIT)
        xb = x0 + 0.3 + 1.45 + 0.95
        t.append(rf"\draw[otRed, line width=0.6pt, dash pattern=on 2pt off 1.5pt] ({f2(x0 + 0.3 + 0.95)},{f2(y0 + recette * k)}) -- ({f2(xb + 0.45)},{f2(y0 + recette * k)});")
        t.append(rf"\draw[otRed, line width=1.2pt, {{Stealth[length=1.8mm]}}-{{Stealth[length=1.8mm]}}] ({f2(xb + 0.3)},{f2(y0 + cout * k)}) -- ({f2(xb + 0.3)},{f2(y0 + recette * k)});")
        etiq(t, xb + 0.42, y0 + (cout + recette) / 2 * k, f"{recette - cout} €", ancre="west", coul="otRed", police=GRAS)
        legende(t, 5.0, 3.55, [("otGreenDark", rf"recette : ${EX4_PARTIES} \times {EX4_PRIX} = {recette}$ €"),
                               ("otInk", rf"lots : ${EX4_PARTIES} \times 0{{,}}3 = {lots}$"),
                               ("otOrange!80!black", rf"coût : ${lots} \times {EX4_LOT} = {cout}$ €"),
                               ("otRed", rf"bénéfice : ${recette} - {cout} = {recette - cout}$ €")], police=TXT)
    elif q == 3:
        x = int(g / EX4_CIBLE - n)
        sac_jetons(t, 0.3, 0.3, n + x, nouveaux=x)
        legende(t, 4.35, 3.0, [("otRed", f"{x} jetons perdants ajoutés"), ("otInk", rf"${n} + {x} = {n + x}$ jetons"),
                               ("otInk", rf"$P(G) = \dfrac{{{g}}}{{{n + x}}} = \dfrac{{1}}{{4}}$")])
    else:
        G, P = EX4_FIN["G"], EX4_FIN["P"]
        N = G + P
        b1 = [("G", frac(G, N)), ("P", frac(P, N))]
        b2 = {"G": [("G", frac(G - 1, N - 1)), ("P", frac(P, N - 1))], "P": [("G", frac(G, N - 1)), ("P", frac(P - 1, N - 1))]}
        reste = {"G": (G - 1, P), "P": (G, P - 1)}
        feuilles = {}
        for a in "GP":
            for b in "GP":
                pa = G if a == "G" else P
                pb = reste[a][0] if b == "G" else reste[a][1]
                feuilles[(a, b)] = frac(pa * pb, N * (N - 1))
        arbre(t, 0.35, 3.0, b1, b2, feuilles, ("G", "G"), ("1er jeton", "2e jeton"))
        gg = F(G * (G - 1), N * (N - 1))
        pp = F(P * (P - 1), N * (N - 1))
        legende(t, 0.35, 0.45, [("otRed", rf"$P(GG) = \dfrac{{{G}}}{{{N}}} \times \dfrac{{{G - 1}}}{{{N - 1}}} = \dfrac{{{G * (G - 1)}}}{{{N * (N - 1)}}} "
                                          rf"= \dfrac{{{gg.numerator}}}{{{gg.denominator}}}$"),
                                ("otGreenDark", rf"au moins un $G$ : $1 - \dfrac{{{P * (P - 1)}}}{{{N * (N - 1)}}} = \dfrac{{{(1 - pp).numerator}}}{{{(1 - pp).denominator}}}$")],
                police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Probabilités};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 3e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Calculer une probabilité", "Deux dés, arbres, urne", "Fréquence et probabilité", "Type brevet : la kermesse"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    roue(t, 7.15, 2.2, 1.05, angles=False)
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "sac-de-20-billes-roue-de-loterie-et-cartes-de-1-a-30": ex1_enonce(),
    "probabilite-bille-rouge-5-sur-20-egal-1-sur-4": ex1_corrige(1),
    "evenement-contraire-bille-pas-verte-13-sur-20": ex1_corrige(2),
    "roue-secteur-vert-45-degres-probabilite-1-sur-8": ex1_corrige(3),
    "nombres-premiers-de-1-a-30-probabilite-1-sur-3": ex1_corrige(4),
    "deux-des-et-urne-deux-boules-rouges-une-noire": ex2_enonce(),
    "tableau-des-36-issues-de-deux-des-somme-7": ex2_corrige(1),
    "somme-8-cinq-issues-somme-4-trois-issues": ex2_corrige(2),
    "arbre-tirage-avec-remise-deux-rouges-4-sur-9": ex2_corrige(3),
    "arbre-tirage-sans-remise-deux-rouges-1-sur-3": ex2_corrige(4),
    "de-et-punaise-sur-le-dos-ou-sur-le-cote": ex3_enonce(),
    "frequence-du-6-apres-10-et-5000-lancers": ex3_corrige(1),
    "frequences-du-6-se-rapprochent-de-1-sur-6": ex3_corrige(2),
    "punaise-sur-le-dos-488-fois-sur-800-frequence-0-61": ex3_corrige(3),
    "peu-de-lancers-frequences-tres-dispersees": ex3_corrige(4),
    "loterie-de-la-kermesse-12-jetons-gagnants-28-perdants": ex4_enonce(),
    "probabilite-de-gagner-12-sur-40-egal-0-3": ex4_corrige(1),
    "200-parties-recette-400-euros-lots-300-euros": ex4_corrige(2),
    "ajouter-8-jetons-perdants-probabilite-1-sur-4": ex4_corrige(3),
    "arbre-deux-jetons-sans-remise-1-sur-15": ex4_corrige(4),
    "carte-exercices-probabilites-3e": carte(),
}
