# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les nombres relatifs (4e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/nombres-relatifs-4e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Toutes
les figures sont tracées à partir des données ci-dessous (pyramide, facteurs,
températures, arbres de calcul, programme, QCM) : ../verifier.py relit ces
données et les compare à la page.
"""
from fractions import Fraction as F

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
NB = r"\fontsize{12}{14}\selectfont"
ORANGE = "otOrange!90!black"
ORANGE_T = "otOrange!75!black"
FOND_NEG = "otOrange!20"
FOND_POS = "otGreen!16"
FLECHE = "-{Stealth[length=2.2mm]}"


def m(v):
    """Nombre en écriture mathématique : -2 ; 2{,}5 ; 10\\,000."""
    v = F(v)
    if v.denominator == 1:
        s = str(abs(v.numerator))
        if len(s) > 4:
            s = f"{abs(v.numerator):,}".replace(",", r"\,")
    else:
        s = f"{abs(float(v)):g}".replace(".", "{,}")
    return ("-" if v < 0 else "") + s


def couleur(v):
    return "otGreenDark" if v > 0 else ORANGE_T if v < 0 else "otNavy"


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
PYRAMIDE_BAS = [-2, 3, -1, -2]          # exercice 1 : rangée du bas


def etages(bas):
    t = [list(bas)]
    while len(t[-1]) > 1:
        r = t[-1]
        t.append([a * b for a, b in zip(r, r[1:])])
    return t


PYRAMIDE = etages(PYRAMIDE_BAS)
P_FACTEURS = [-2, -3, -5, 4]
Q_FACTEURS = [-1, 3, -2, -5, -4]
R_FACTEURS = [-6, 0, -3]
P_PAIRES, Q_PAIRES = [(0, 1)], [(0, 2), (3, 4)]          # rangs des facteurs négatifs groupés par deux
THERMO = [(18, 6), (23, -9)]            # exercice 2 : (heure, température)
BAISSE = F(THERMO[1][1] - THERMO[0][1], THERMO[1][0] - THERMO[0][0])
HEURES = list(range(18, 26))            # de 18 h à 1 h du matin (25 h)


def temperature(h):
    return THERMO[0][1] + (h - THERMO[0][0]) * BAISSE


MANQUANT = (-6, 42)                     # exercice 2 : (−6) × … = 42
ARBRE_D = (-2, 3, -4, -5)               # exercice 3 : D = [a − b × c] ÷ d


def valeurs_d():
    a, b, c, d = ARBRE_D
    r1 = b * c
    r2 = a - r1
    return r1, r2, F(r2, d)


A_EXPR = (-5, 3, -4)                    # A = a + b × c ; B = (a + b) × c


BONNE, MAUVAISE, SANS = 4, -3, 0       # exercice 4
NB_QUESTIONS = 20
GRILLE_INES = "BBMBBVBMBBMBBMBVBMBM"     # B bonne, M mauvaise, V sans réponse
SCORES = [30, -4, 17, -11, 3]
BARRES = list(range(6, 12))             # nombres de bonnes réponses du diagramme


def score_tout_repondu(b):
    return b * BONNE + (NB_QUESTIONS - b) * MAUVAISE


# ---------------------------------------------------------------------------
# Exercice 1 : pyramide de produits ; signe d'un produit
# ---------------------------------------------------------------------------
def pyramide(corrige):
    W, H = 1.35, 0.74
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    for k, rang in enumerate(PYRAMIDE):
        for i, v in enumerate(rang):
            x, y = k * W / 2 + i * W, k * H
            if k == 0:
                fond, texte, coul = "otSky", m(v), "otInk"
            elif corrige:
                fond, texte, coul = (FOND_POS if v > 0 else FOND_NEG), m(v), couleur(v)
            else:
                fond, texte, coul = "white", "", "otInk"
            t.append(rf"\draw[otNavy, line width=0.9pt, fill={fond}, rounded corners=2pt] ({x:.3f},{y:.3f}) rectangle ({x + W:.3f},{y + H:.3f});")
            if texte:
                t.append(rf"\node[text={coul}, font={NB}] at ({x + W / 2:.3f},{y + H / 2:.3f}) {{${texte}$}};")
    if not corrige:
        # la règle, sur deux briques quelconques
        x0, w, h = 4 * W + 0.75, 1.05, 0.6
        t.append(rf"\node[anchor=south, text=otMuted, font={PETIT}] at ({x0 + w:.3f},{2 * h + 0.12:.3f}) {{la règle :}};")
        for i, lettre in enumerate("ab"):
            t.append(rf"\draw[otNavy, line width=0.8pt, fill=white, rounded corners=2pt] ({x0 + i * w:.3f},0) rectangle ({x0 + (i + 1) * w:.3f},{h});")
            t.append(rf"\node[text=otInk] at ({x0 + i * w + w / 2:.3f},{h / 2}) {{${lettre}$}};")
        t.append(rf"\draw[otGreenDark, line width=0.8pt, fill={FOND_POS}, rounded corners=2pt] ({x0 + w / 2:.3f},{h}) rectangle ({x0 + 1.5 * w:.3f},{2 * h});")
        t.append(rf"\node[text=otGreenDark] at ({x0 + w:.3f},{1.5 * h:.3f}) {{$a \times b$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def signe_produit():
    pas, larg, haut = 1.12, 0.8, 0.6
    lignes = [("P", P_FACTEURS, P_PAIRES, r"trois facteurs négatifs : une paire\\et un facteur seul, donc $P$ est négatif"),
              ("Q", Q_FACTEURS, Q_PAIRES, r"quatre facteurs négatifs : deux paires,\\donc $Q$ est positif"),
              ("R", R_FACTEURS, [], r"un facteur est nul,\\donc $R = 0$")]
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    for r, (nom, facteurs, paires, conclusion) in enumerate(lignes):
        y = -2.35 * r
        t.append(rf"\node[anchor=east, text=otInk, font={NB}] at (0.95,{y:.3f}) {{${nom} =$}};")
        xs = [1.0 + larg / 2 + i * pas for i in range(len(facteurs))]
        for i, (v, x) in enumerate(zip(facteurs, xs)):
            fond, trait = (FOND_NEG, ORANGE) if v < 0 else ("otSky", "otNavy") if v == 0 else ("white", "otMuted")
            epais = "1.3pt" if v == 0 else "0.9pt"
            t.append(rf"\node[draw={trait}, line width={epais}, fill={fond}, rounded corners=3pt, minimum width={larg}cm, minimum height={haut}cm, text=otInk, font={NB}] ({nom}{i}) at ({x:.3f},{y:.3f}) {{${m(v)}$}};")
            if i:
                t.append(rf"\node[text=otMuted] at ({(xs[i - 1] + x) / 2:.3f},{y:.3f}) {{$\times$}};")
        # avec un facteur nul, le compte des facteurs négatifs ne sert à rien
        seuls = [] if 0 in facteurs else [i for i, v in enumerate(facteurs) if v < 0 and not any(i in p for p in paires)]
        for a, b in paires:
            yb = y - haut / 2 - 0.32
            t.append(rf"\draw[{ORANGE}, line width=1pt] ({xs[a]:.3f},{y - haut / 2 - 0.06:.3f}) -- ({xs[a]:.3f},{yb:.3f}) -- ({xs[b]:.3f},{yb:.3f}) -- ({xs[b]:.3f},{y - haut / 2 - 0.06:.3f});")
            t.append(rf"\node[circle, draw=otGreenDark, fill=otGreen!15, text=otGreenDark, line width=0.8pt, inner sep=0pt, minimum size=0.4cm, font=\bfseries] at ({(xs[a] + xs[b]) / 2:.3f},{yb - 0.27:.3f}) {{$+$}};")
        for i in seuls:
            t.append(rf"\node[anchor=north, text={ORANGE_T}, font={PETIT}] at ({xs[i]:.3f},{y - haut / 2 - 0.1:.3f}) {{reste seul}};")
        if 0 in facteurs:
            i = facteurs.index(0)
            t.append(rf"\node[anchor=north, text=otNavy, font={PETIT}] at ({xs[i]:.3f},{y - haut / 2 - 0.1:.3f}) {{facteur nul}};")
        t.append(rf"\node[anchor=north west, text=otInk, font={PETIT}, align=left] at (0.25,{y - 1.08:.3f}) {{{conclusion}}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 2 : thermomètres, nombre manquant, baisse de température
# ---------------------------------------------------------------------------
def thermometres():
    k, tmin, tmax = 0.19, -15, 10

    def Y(d):
        return (d - tmin) * k

    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    for x0, (h, temp) in zip((1.05, 4.75), THERMO):
        t.append(rf"\draw[otMuted, line width=0.9pt, fill=white, rounded corners=0.19cm] ({x0 - 0.19:.3f},{Y(tmin) - 0.42:.3f}) rectangle ({x0 + 0.19:.3f},{Y(tmax) + 0.3:.3f});")
        t.append(rf"\fill[otRed] ({x0 - 0.085:.3f},{Y(tmin) - 0.45:.3f}) rectangle ({x0 + 0.085:.3f},{Y(temp):.3f});")
        t.append(rf"\draw[otRed!80!black, line width=0.8pt, fill=otRed] ({x0:.3f},{Y(tmin) - 0.72:.3f}) circle (0.34);")
        for d in range(tmin, tmax + 1):
            lg = 0.24 if d % 5 == 0 else 0.12
            ep = "0.8pt" if d == 0 else "0.5pt"
            t.append(rf"\draw[otMuted, line width={ep}] ({x0 - 0.19:.3f},{Y(d):.3f}) -- ({x0 - 0.19 - lg:.3f},{Y(d):.3f});")
            if d % 5 == 0:
                t.append(rf"\node[anchor=east, text=otMuted, font={PETIT}, inner sep=1pt] at ({x0 - 0.47:.3f},{Y(d):.3f}) {{${m(d)}$}};")
        # repère de la température lue
        t.append(rf"\draw[otNavy, fill=otNavy] ({x0 + 0.27:.3f},{Y(temp):.3f}) -- ({x0 + 0.45:.3f},{Y(temp) + 0.1:.3f}) -- ({x0 + 0.45:.3f},{Y(temp) - 0.1:.3f}) -- cycle;")
        t.append(rf"\node[anchor=west, text=otNavy, font={GRAS}] at ({x0 + 0.5:.3f},{Y(temp):.3f}) {{${m(temp)}$\,°C}};")
        t.append(rf"\node[anchor=south, text=otInk, font={GRAS}] at ({x0:.3f},{Y(tmax) + 0.42:.3f}) {{à {h} h}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def nombre_manquant():
    facteur, produit = MANQUANT
    boite = r"draw=otNavy, line width=0.9pt, fill=otSky, rounded corners=4pt, minimum width=1.3cm, minimum height=0.78cm, font=" + NB
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(rf"\node[{boite}, text=otNavy] (g) at (0,0) {{$?$}};")
    t.append(rf"\node[{boite}, text=otInk] (d) at (4.2,0) {{${m(produit)}$}};")
    t.append(rf"\draw[otNavy, line width=1pt, {FLECHE}] (g.north east) to[bend left=38] (d.north west);")
    t.append(rf"\node[anchor=south, text=otNavy, font={NB}] at (2.1,1.02) {{$\times ({m(facteur)})$}};")
    t.append(rf"\draw[otGreenDark, line width=1pt, {FLECHE}] (d.south west) to[bend left=38] (g.south east);")
    t.append(rf"\node[anchor=north, text=otGreenDark, font={NB}] at (2.1,-1.02) {{$\div ({m(facteur)})$}};")
    t.append(rf"\node[anchor=north, text=otGreenDark, font={TXT}] at (2.1,-1.72) {{le nombre cherché : ${m(produit)} \div ({m(facteur)}) = {m(F(produit, facteur))}$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def baisse_temperature():
    hx, hy, tmin, tmax = 0.8, 0.17, -16, 8

    def X(h):
        return (h - HEURES[0]) * hx

    def Y(v):
        return (v - tmin) * hy

    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    for h in HEURES:
        t.append(rf"\draw[otRule, line width=0.4pt] ({X(h):.3f},0) -- ({X(h):.3f},{Y(tmax):.3f});")
        t.append(rf"\node[anchor=north, text=otMuted, font={PETIT}] at ({X(h):.3f},-0.1) {{{h % 24} h}};")
    for v in range(-15, 7, 3):
        ep, coul = ("0.8pt", "otMuted") if v == 0 else ("0.4pt", "otRule")
        t.append(rf"\draw[{coul}, line width={ep}] (0,{Y(v):.3f}) -- ({X(HEURES[-1]):.3f},{Y(v):.3f});")
        t.append(rf"\node[anchor=east, text=otMuted, font={PETIT}, inner sep=1pt] at (-0.1,{Y(v):.3f}) {{${m(v)}$}};")
    t.append(rf"\node[anchor=south east, text=otMuted, font={PETIT}] at (-0.1,{Y(tmax) - 0.2:.3f}) {{°C}};")
    pts = " -- ".join(f"({X(h):.3f},{Y(temperature(h)):.3f})" for h in HEURES)
    t.append(rf"\draw[otNavy, line width=1.3pt] {pts};")
    for h in HEURES:
        t.append(rf"\fill[otNavy] ({X(h):.3f},{Y(temperature(h)):.3f}) circle (0.07);")
    # le pas : 1 h, −3 °C
    h0, h1 = HEURES[0], HEURES[1]
    t.append(rf"\draw[otGreenDark, line width=0.9pt, dash pattern=on 3pt off 2pt] ({X(h0):.3f},{Y(temperature(h0)):.3f}) -- ({X(h1):.3f},{Y(temperature(h0)):.3f});")
    t.append(rf"\draw[otGreenDark, line width=1pt, {FLECHE}] ({X(h1):.3f},{Y(temperature(h0)):.3f}) -- ({X(h1):.3f},{Y(temperature(h1)) + 0.04:.3f});")
    t.append(rf"\node[anchor=west, text=otGreenDark, font={PETIT}, fill=white, inner sep=1pt] at ({X(h1) + 0.08:.3f},{Y(temperature(h0) - 1.6):.3f}) {{${m(BAISSE)}$\,°C en 1 h}};")
    # 21 h et 1 h
    t.append(rf"\fill[otGreenDark] ({X(21):.3f},{Y(temperature(21)):.3f}) circle (0.11);")
    t.append(rf"\node[anchor=south west, text=otGreenDark, font={GRAS}, fill=white, inner sep=1pt] at ({X(21) + 0.12:.3f},{Y(temperature(21)) + 0.1:.3f}) {{${m(temperature(21))}$\,°C à 21 h}};")
    t.append(rf"\fill[{ORANGE}] ({X(25):.3f},{Y(temperature(25)):.3f}) circle (0.11);")
    t.append(rf"\node[anchor=west, text={ORANGE_T}, font={GRAS}, align=left] at ({X(25) + 0.15:.3f},{Y(temperature(25)) + 0.15:.3f}) {{${m(temperature(25))}$\,°C\\à 1 h}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 3 : arbres de calcul
# ---------------------------------------------------------------------------
def feuille(nom, x, y, v):
    return (rf"\node[draw=otNavy, line width=0.8pt, fill=otSky, rounded corners=3pt, minimum width=0.95cm, minimum height=0.6cm, "
            rf"text=otInk, font={NB}] ({nom}) at ({x:.3f},{y:.3f}) {{${m(v)}$}};")


def operation(nom, x, y, sym, finale=False):
    coul = "otGreenDark" if finale else "otNavy"
    return (rf"\node[circle, draw={coul}, line width={'1.3pt' if finale else '0.9pt'}, fill=white, minimum size=0.58cm, inner sep=0pt, "
            rf"text={coul}, font=\fontsize{{13}}{{15}}\selectfont] ({nom}) at ({x:.3f},{y:.3f}) {{${sym}$}};")


def case(nom, x, y, v):
    """Case du résultat d'une opération : vide (énoncé) ou remplie (corrigé)."""
    if v is None:
        return (rf"\node[draw=otNavy, line width=0.8pt, dash pattern=on 3pt off 2pt, fill=white, rounded corners=3pt, minimum width=1.05cm, "
                rf"minimum height=0.6cm] ({nom}) at ({x:.3f},{y:.3f}) {{}};")
    return (rf"\node[draw=otGreenDark, line width=1pt, fill={FOND_POS}, rounded corners=3pt, minimum width=1.05cm, minimum height=0.6cm, "
            rf"text={couleur(v)}, font={NB}] ({nom}) at ({x:.3f},{y:.3f}) {{${m(v)}$}};")


def liens(*paires):
    return "\n".join(rf"\draw[otNavy, line width=0.8pt] ({a}) -- ({b});" for a, b in paires)


def arbre_d(corrige):
    a, b, c, d = ARBRE_D
    r1, r2, r3 = valeurs_d() if corrige else (None, None, None)
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t += [feuille("l1", 0.6, 0, a), feuille("l2", 2.5, 0, b), feuille("l3", 4.0, 0, c),
          operation("o1", 3.25, 1.05, r"\times"), case("r1", 3.25, 1.95, r1),
          operation("o2", 1.9, 3.0, "-"), case("r2", 1.9, 3.9, r2), feuille("l4", 4.6, 3.9, d),
          operation("o3", 3.25, 4.95, r"\div"), case("r3", 3.25, 5.85, r3)]
    t.append(liens(("l2.north", "o1"), ("l3.north", "o1"), ("o1", "r1.south"), ("l1.north", "o2"), ("r1.north", "o2"),
                   ("o2", "r2.south"), ("r2.north", "o3"), ("l4.north", "o3"), ("o3", "r3.south")))
    t.append(r"\node[anchor=east, text=otInk, font=\fontsize{13}{15}\selectfont] at ([xshift=-0.12cm]r3.west) {$D =$};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def deux_arbres():
    a, b, c = A_EXPR
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    # A = a + b × c
    t += [feuille("al1", 0.45, 0, a), feuille("al2", 1.75, 0, b), feuille("al3", 3.05, 0, c),
          operation("ao1", 2.4, 1.05, r"\times"), case("ar1", 2.4, 1.95, b * c),
          operation("ao2", 1.3, 3.0, "+", True), case("ar2", 1.3, 3.9, a + b * c)]
    t.append(liens(("al2.north", "ao1"), ("al3.north", "ao1"), ("ao1", "ar1.south"), ("al1.north", "ao2"), ("ar1.north", "ao2"), ("ao2", "ar2.south")))
    t.append(rf"\node[anchor=south, text=otInk] at (1.75,4.42) {{$A = {m(a)} + {m(b)} \times ({m(c)})$}};")
    t.append(rf"\node[anchor=north, text=otMuted, font={PETIT}] at (1.75,-0.48) {{dernière opération : $+$}};")
    # B = (a + b) × c
    o = 4.45
    t += [feuille("bl1", o + 0.45, 0, a), feuille("bl2", o + 1.75, 0, b), feuille("bl3", o + 3.05, 0, c),
          operation("bo1", o + 1.1, 1.05, "+"), case("br1", o + 1.1, 1.95, a + b),
          operation("bo2", o + 2.2, 3.0, r"\times", True), case("br2", o + 2.2, 3.9, (a + b) * c)]
    t.append(liens(("bl1.north", "bo1"), ("bl2.north", "bo1"), ("bo1", "br1.south"), ("br1.north", "bo2"), ("bl3.north", "bo2"), ("bo2", "br2.south")))
    t.append(rf"\node[anchor=south, text=otInk] at ({o + 1.75:.3f},4.42) {{$B = ({m(a)} + {m(b)}) \times ({m(c)})$}};")
    t.append(rf"\node[anchor=north, text=otMuted, font={PETIT}] at ({o + 1.75:.3f},-0.48) {{dernière opération : $\times$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Exercice 4 : QCM
# ---------------------------------------------------------------------------
def cellule(x, y, etat, c=0.66):
    h = c / 2
    if etat == "B":
        t = [rf"\draw[otGreenDark, line width=0.8pt, fill=otGreen!14, rounded corners=2pt] ({x - h:.3f},{y - h:.3f}) rectangle ({x + h:.3f},{y + h:.3f});",
             rf"\draw[otGreenDark, line width=1.6pt, line cap=round, line join=round] ({x - 0.17:.3f},{y + 0.01:.3f}) -- ({x - 0.05:.3f},{y - 0.13:.3f}) -- ({x + 0.18:.3f},{y + 0.16:.3f});"]
    elif etat == "M":
        t = [rf"\draw[otRed, line width=0.8pt, fill=otRed!10, rounded corners=2pt] ({x - h:.3f},{y - h:.3f}) rectangle ({x + h:.3f},{y + h:.3f});",
             rf"\draw[otRed, line width=1.6pt, line cap=round] ({x - 0.14:.3f},{y - 0.14:.3f}) -- ({x + 0.14:.3f},{y + 0.14:.3f}) ({x - 0.14:.3f},{y + 0.14:.3f}) -- ({x + 0.14:.3f},{y - 0.14:.3f});"]
    else:
        t = [rf"\draw[otMuted, line width=0.8pt, fill=otRule!70, rounded corners=2pt] ({x - h:.3f},{y - h:.3f}) rectangle ({x + h:.3f},{y + h:.3f});"]
    return "\n".join(t)


def grille_qcm():
    pas = 0.76
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(rf"\node[anchor=south west, text=otInk, font={GRAS}] at (-0.33,1.0) {{QCM d’Inès : grille corrigée}};")
    for i, etat in enumerate(GRILLE_INES):
        ligne, col = divmod(i, 10)
        x, y = col * pas, -1.3 * ligne
        t.append(rf"\node[anchor=south, text=otMuted, font={PETIT}] at ({x:.3f},{y + 0.38:.3f}) {{{i + 1}}};")
        t.append(cellule(x, y, etat))
    legendes = [("B", "bonne réponse : $+4$ points"), ("M", "mauvaise réponse : $-3$ points"), ("V", "sans réponse : $0$ point")]
    for k, (etat, txt) in enumerate(legendes):
        y = -2.45 - 0.62 * k
        t.append(cellule(0, y, etat, 0.48))
        t.append(rf"\node[anchor=west, text=otInk, font={PETIT}] at (0.4,{y:.3f}) {{{txt}}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def bonds_score():
    s, vmin, vmax = 0.13, -4, 54
    nb_b, nb_m = GRILLE_INES.count("B"), GRILLE_INES.count("M")
    gain, perte = nb_b * BONNE, nb_m * MAUVAISE

    def X(v):
        return (v - vmin) * s

    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(rf"\draw[otMuted, line width=0.8pt, -{{Stealth[length=2.2mm]}}] ({X(vmin):.3f},0) -- ({X(vmax) + 0.2:.3f},0);")
    for v in range(-2, vmax, 2):
        lg = 0.13 if v % 10 == 0 else 0.07
        t.append(rf"\draw[otMuted, line width=0.5pt] ({X(v):.3f},{-lg}) -- ({X(v):.3f},{lg});")
        if v % 10 == 0 and v != gain + perte:
            t.append(rf"\node[anchor=north, text=otMuted, font={PETIT}] at ({X(v):.3f},-0.15) {{${v}$}};")
    t.append(rf"\draw[otGreenDark, line width=1.3pt, {FLECHE}] ({X(0):.3f},0.12) .. controls ({X(0) + 1.2:.3f},2.0) and ({X(gain) - 1.2:.3f},2.0) .. ({X(gain):.3f},0.12);")
    t.append(rf"\node[anchor=south, text=otGreenDark, font={TXT}] at ({X(gain / 2):.3f},1.6) {{$+{gain}$ : {nb_b} bonnes réponses}};")
    t.append(rf"\draw[{ORANGE}, line width=1.3pt, {FLECHE}] ({X(gain):.3f},-0.12) .. controls ({X(gain) - 0.3:.3f},-1.25) and ({X(gain + perte) + 0.3:.3f},-1.25) .. ({X(gain + perte):.3f},-0.12);")
    t.append(rf"\node[anchor=north, text={ORANGE_T}, font={TXT}] at ({X(gain + perte / 2):.3f},-1.05) {{${perte}$ : {nb_m} mauvaises}};")
    t.append(rf"\fill[otNavy] ({X(0):.3f},0) circle (0.07);")
    t.append(rf"\fill[otNavy] ({X(gain):.3f},0) circle (0.07);")
    t.append(rf"\node[anchor=south west, text=otNavy, font={PETIT}] at ({X(gain) + 0.06:.3f},0.1) {{${gain}$}};")
    t.append(rf"\fill[otGreenDark] ({X(gain + perte):.3f},0) circle (0.1);")
    t.append(rf"\node[anchor=south, text=otGreenDark, font={GRAS}] at ({X(gain + perte):.3f},0.16) {{score : ${gain + perte}$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def moyenne_scores():
    s, vmin, vmax = 0.155, -15, 35
    moy = F(sum(SCORES), len(SCORES))

    def X(v):
        return (v - vmin) * s

    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(rf"\draw[otMuted, line width=0.8pt, -{{Stealth[length=2.2mm]}}] ({X(vmin):.3f},0) -- ({X(vmax) + 0.15:.3f},0);")
    for v in range(vmin + 1, vmax, 1):
        if v % 5:
            continue
        lg = 0.13 if v % 10 == 0 else 0.07
        t.append(rf"\draw[otMuted, line width=0.5pt] ({X(v):.3f},{-lg}) -- ({X(v):.3f},{lg});")
        if v % 10 == 0:
            t.append(rf"\node[anchor=north, text=otMuted, font={PETIT}] at ({X(v):.3f},-0.17) {{${m(v)}$}};")
    for v in SCORES:
        coul = "otGreenDark" if v > 0 else ORANGE
        t.append(rf"\fill[{coul}] ({X(v):.3f},0) circle (0.09);")
        t.append(rf"\node[anchor=south, text={couleur(v)}, font={NB}] at ({X(v):.3f},0.13) {{${m(v)}$}};")
    t.append(rf"\draw[otNavy, line width=1.1pt, {FLECHE}] ({X(moy):.3f},1.12) -- ({X(moy):.3f},0.1);")
    t.append(rf"\node[anchor=south, text=otNavy, font={GRAS}] at ({X(moy):.3f},1.14) {{moyenne : ${m(moy)}$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def diagramme_scores():
    k, larg = 0.1, 0.64

    def X(b):
        return 0.95 + (b - BARRES[0]) * 1.08

    xd = X(BARRES[-1]) + 0.55
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    for v in (-10, 0, 10):
        ep, coul = ("0.8pt", "otMuted") if v == 0 else ("0.4pt", "otRule")
        t.append(rf"\draw[{coul}, line width={ep}] (0.45,{v * k:.3f}) -- ({xd:.3f},{v * k:.3f});")
        t.append(rf"\node[anchor=east, text=otMuted, font={PETIT}] at (0.4,{v * k:.3f}) {{${m(v)}$}};")
    for b in BARRES:
        v = score_tout_repondu(b)
        fond, trait = ("otGreen!45", "otGreenDark") if v > 0 else ("otOrange!45", ORANGE)
        t.append(rf"\draw[{trait}, line width=0.8pt, fill={fond}] ({X(b) - larg / 2:.3f},0) rectangle ({X(b) + larg / 2:.3f},{v * k:.3f});")
        if v > 0:
            t.append(rf"\node[anchor=south, text={couleur(v)}, font={GRAS}] at ({X(b):.3f},{v * k + 0.05:.3f}) {{${m(v)}$}};")
        else:
            t.append(rf"\node[anchor=north, text={couleur(v)}, font={GRAS}] at ({X(b):.3f},{v * k - 0.05:.3f}) {{${m(v)}$}};")
        t.append(rf"\node[anchor=north, text=otInk, font={TXT}] at ({X(b):.3f},-2.3) {{${b}$}};")
    t.append(rf"\node[anchor=north, text=otMuted, font={PETIT}, align=center] at ({(X(BARRES[0]) + X(BARRES[-1])) / 2:.3f},-2.8) {{nombre de bonnes réponses\\(les 20 questions sont répondues)}};")
    t.append(rf"\node[anchor=north west, text=otNavy, font={PETIT}, align=left] at (0.55,2.5) {{une bonne réponse de plus :\\le score augmente de $7$ points}};")
    t.append(rf"\node[anchor=south east, text=otMuted, font={PETIT}] at (0.4,{10 * k + 0.22:.3f}) {{score}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


# ---------------------------------------------------------------------------
# Carte de la page
# ---------------------------------------------------------------------------
def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Nombres relatifs};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 4e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Multiplication", "Division", "Priorités opératoires", "Problème de synthèse"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # la règle des signes du produit
    x0, y0, c = 5.55, 0.75, 0.82
    entetes = ["+", "-"]
    t.append(rf"\node[text=otMuted, font=\fontsize{{13}}{{15}}\selectfont] at ({x0 + c / 2:.2f},{y0 + 2.5 * c:.2f}) {{$\times$}};")
    for i, s in enumerate(entetes):
        t.append(rf"\node[text=otNavy, font=\fontsize{{14}}{{16}}\selectfont] at ({x0 + (i + 1.5) * c:.2f},{y0 + 2.5 * c:.2f}) {{${s}$}};")
        t.append(rf"\node[text=otNavy, font=\fontsize{{14}}{{16}}\selectfont] at ({x0 + c / 2:.2f},{y0 + (1.5 - i) * c:.2f}) {{${s}$}};")
    for i, a in enumerate(entetes):
        for j, b in enumerate(entetes):
            pos = a == b
            fond, coul = (FOND_POS, "otGreenDark") if pos else (FOND_NEG, ORANGE_T)
            x, y = x0 + (j + 1) * c, y0 + (1 - i) * c
            t.append(rf"\draw[otRule, line width=0.6pt, fill={fond}] ({x:.2f},{y:.2f}) rectangle ({x + c:.2f},{y + c:.2f});")
            t.append(rf"\node[text={coul}, font=\fontsize{{15}}{{17}}\selectfont] at ({x + c / 2:.2f},{y + c / 2:.2f}) {{${'+' if pos else '-'}$}};")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "pyramide-de-produits-nombres-relatifs-a-completer": pyramide(False),
    "signe-d-un-produit-nombre-de-facteurs-negatifs": signe_produit(),
    "pyramide-de-produits-nombres-relatifs-completee": pyramide(True),
    "thermometres-6-degres-a-18-h-et-moins-9-degres-a-23-h": thermometres(),
    "nombre-manquant-multiplication-et-division-reciproques": nombre_manquant(),
    "baisse-de-temperature-moins-3-degres-par-heure": baisse_temperature(),
    "arbre-de-calcul-expression-avec-nombres-relatifs": arbre_d(False),
    "priorites-operatoires-deux-arbres-de-calcul": deux_arbres(),
    "arbre-de-calcul-complete-resultat-moins-2": arbre_d(True),
    "grille-de-reponses-qcm-bonnes-mauvaises-sans-reponse": grille_qcm(),
    "score-qcm-sur-une-droite-graduee-plus-48-moins-18": bonds_score(),
    "moyenne-de-scores-positifs-et-negatifs-droite-graduee": moyenne_scores(),
    "score-qcm-selon-le-nombre-de-bonnes-reponses": diagramme_scores(),
    "carte-exercices-nombres-relatifs-4e": carte(),
}
