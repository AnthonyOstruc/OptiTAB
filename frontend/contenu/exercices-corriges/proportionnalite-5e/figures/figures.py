# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de proportionnalité (5e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/proportionnalite-5e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
dessins sont fidèles aux données ci-dessous : cases des tableaux égales aux
données de la page, points des graphiques à leurs coordonnées, barres à
l'échelle (même échelle dans un schéma), 28 perles sur le bracelet, 35 cases
sur 100 pour 35 %, plans du jardin aux bonnes proportions. ../verifier.py
relit ces données et les compare à la page.

La page a 4 exercices : ex1_* (reconnaître une situation de proportionnalité),
ex2_* (quatrième proportionnelle : bracelets de perles), ex3_* (proportions et
pourcentages : emprunts d'une médiathèque) et ex4_* (synthèse : plan d'un
jardin partagé, échelles et pourcentage).
"""
from fractions import Fraction as F
from math import cos, radians, sin

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
TAB = r"\otRegular\fontsize{9.5}{11}\selectfont"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_A = ([2, 5, 8], [F(36, 10), F(9), F(144, 10)])     # stylos → prix (€)
EX1_B = ([1, 2, 3], [F(12), F(20), F(28)])             # durée de location du paddle (h) → prix (€)
EX1_C = ([3, 5, 7], [F(12), F(20), F(28)])             # côté du carré (cm) → périmètre (cm)
EX1_STYLOS = 12                                       # question 2 : prix de 12 stylos
EX1_FORFAIT, EX1_PAR_HEURE = 4, 8                      # tarif du paddle : forfait + prix par heure
EX1_HEURES = 5                                         # question 4 : prix pour 5 h
EX2_BRACELETS, EX2_PERLES = 5, 140                     # 5 bracelets identiques : 140 perles
EX2_HUIT = 8
EX2_TRIPLE, EX2_SOMME = 15, 13                         # 15 = 3 × 5 ; 13 = 5 + 8
EX2_CHERCHE = 476                                      # perles → combien de bracelets ?
EX2_STOCK = 1000                                       # réserve de perles
EX3_SAMEDI = {"total": 240, "BD": 84, "DVD": 36}       # le reste : des livres
EX3_DIMANCHE = {"total": 200, "BD": 76}
EX3_CARTE, EX3_REDUC, EX3_HAUSSE = 24, 25, 5           # carte annuelle (€), réduction et hausse (%)
EX4_ECHELLE = 200                                      # 1/200
EX4_PLAN = (9, 6)                                      # jardin sur le plan (cm)
EX4_POTAGER = 40                                       # % de l'aire du jardin, bande le long du grand côté
EX4_ALLEE = 15                                         # allée droite (m)
EX4_AFFICHE = F(45, 10)                                # longueur du jardin sur l'affiche (cm)

NAVY, VERT, ORANGE, ROUGE, CIEL = "otNavy", "otGreenDark", "otOrange", "otRed", "otSky"


def f2(x):
    return f"{float(x):.3f}"


def dec(x, d=2):
    """Nombre à la française, au plus d décimales, sans zéro inutile : 1{,}8 ; 86{,}4 ; 12."""
    s = f"{float(x):.{d}f}"
    if "." in s:
        s = s.rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def prix(x):
    """Prix en euros, deux décimales : 3{,}60 ; 21{,}60."""
    return f"{float(x):.2f}".replace(".", "{,}")


def num(n):
    s = str(n)
    return s if len(s) <= 3 else f"{s[:-3]}\\,{s[-3:]}"


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT, extra=""):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{extra}] at ({f2(x)},{f2(y)}) {{{texte}}};")


PAS_LEG, PAS_FRAC = 0.56, 1.05


def legende(t, x, y, lignes, police=LEG):
    """Lignes de texte (ancre nord-ouest) ; une ligne avec \\dfrac prend plus de place. Renvoie le bas."""
    for coul, texte in lignes:
        t.append(rf"\node[anchor=north west, text={coul}, font={police}, inner sep=0pt] at ({f2(x)},{f2(y)}) {{{texte}}};")
        y -= PAS_FRAC if r"\dfrac" in texte else PAS_LEG
    return y


def pastille(t, x, y, coul, texte, police=LEG):
    t.append(rf"\filldraw[fill={coul}!40, draw={coul}, line width=0.7pt] ({f2(x)},{f2(y - 0.12)}) rectangle ({f2(x + 0.24)},{f2(y + 0.12)});")
    t.append(rf"\node[anchor=west, text=otInk, font={police}, inner sep=0pt] at ({f2(x + 0.36)},{f2(y)}) {{{texte}}};")


def cellule(t, x, y, larg, haut, texte="", fond="white", bord="otMuted!70", police=TAB, coul="otInk"):
    t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.6pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + larg)},{f2(y + haut)});")
    if texte != "":
        etiq(t, x + larg / 2, y + haut / 2, texte, coul=coul, police=police)


def tableau(t, x0, yhaut, lignes, l0, l, h=0.62, fonds=None, couleurs=None):
    """Tableau horizontal : lignes = [(titre, [cases])], de haut en bas. Renvoie les centres des colonnes, les
    centres des lignes, le bord droit et le bas."""
    fonds, couleurs = fonds or {}, couleurs or {}
    xs = [x0 + l0 + l * j + l / 2 for j in range(len(lignes[0][1]))]
    ys = []
    for i, (titre, cases) in enumerate(lignes):
        y = yhaut - (i + 1) * h
        cellule(t, x0, y, l0, h, titre, fond="otNavy!8")
        for j, c in enumerate(cases):
            cellule(t, x0 + l0 + l * j, y, l, h, c, fond=fonds.get((i, j), "white"), coul=couleurs.get((i, j), "otInk"))
        ys.append(y + h / 2)
    return xs, ys, x0 + l0 + l * len(lignes[0][1]), yhaut - len(lignes) * h


def crochet(t, xa, xb, y, texte, coul, haut=True, h=0.34):
    """Flèche en crochet d'une case à une autre, au-dessus (haut=True) ou au-dessous du tableau ; texte au milieu."""
    s = 1 if haut else -1
    yh = y + s * h
    t.append(rf"\draw[{coul}, line width=0.9pt, -{{Stealth[length=1.8mm]}}] ({f2(xa)},{f2(y)}) -- ({f2(xa)},{f2(yh)}) -- ({f2(xb)},{f2(yh)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, yh + s * 0.05, texte, ancre="south" if haut else "north", coul=coul, police=PETIT)


def cote_droite(t, x, ya, yb, texte, coul, l=0.32):
    """Flèche en crochet sur le côté droit d'un tableau, d'une ligne à l'autre ; texte à droite."""
    t.append(rf"\draw[{coul}, line width=0.9pt, -{{Stealth[length=1.8mm]}}] ({f2(x)},{f2(ya)}) -- ({f2(x + l)},{f2(ya)}) -- ({f2(x + l)},{f2(yb)}) -- ({f2(x)},{f2(yb)});")
    etiq(t, x + l + 0.08, (ya + yb) / 2, texte, ancre="west", coul=coul, police=PETIT)


def cote_gauche(t, x, ya, yb, texte, coul, l=0.32):
    t.append(rf"\draw[{coul}, line width=0.9pt, -{{Stealth[length=1.8mm]}}] ({f2(x)},{f2(ya)}) -- ({f2(x - l)},{f2(ya)}) -- ({f2(x - l)},{f2(yb)}) -- ({f2(x)},{f2(yb)});")
    etiq(t, x - l - 0.08, (ya + yb) / 2, texte, ancre="east", coul=coul, police=PETIT)


def axes(t, x0, y0, kx, ky, xmax, ymax, xticks, yticks, titre_x, titre_y, yticks_coul=None):
    """Repère : axes fléchés, graduations et nombres ; titres au bout des axes."""
    xa, ya = x0 + xmax * kx + 0.3, y0 + ymax * ky + 0.3
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(x0)},{f2(y0)}) -- ({f2(xa)},{f2(y0)});")
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(x0)},{f2(y0)}) -- ({f2(x0)},{f2(ya)});")
    for g in xticks:
        x = x0 + g * kx
        t.append(rf"\draw[otInk, line width=0.7pt] ({f2(x)},{f2(y0 - 0.07)}) -- ({f2(x)},{f2(y0)});")
        etiq(t, x, y0 - 0.1, f"${g}$", ancre="north", coul="otMuted", police=PETIT)
    for g in yticks:
        y = y0 + g * ky
        t.append(rf"\draw[otInk, line width=0.7pt] ({f2(x0 - 0.07)},{f2(y)}) -- ({f2(x0)},{f2(y)});")
        etiq(t, x0 - 0.1, y, f"${g}$", ancre="east", coul=(yticks_coul or {}).get(g, "otMuted"), police=PETIT)
    etiq(t, xa, y0 - 0.1, titre_x, ancre="north east", coul="otMuted", police=PETIT, extra=", yshift=-11pt")
    etiq(t, x0, ya + 0.05, titre_y, ancre="south west", coul="otMuted", police=PETIT, extra=", xshift=-6pt")


def point(t, x, y, coul=NAVY, r=0.075):
    t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle ({f2(r)});")


def barre(t, x, y0, larg, h, coul, pale=40, epais=0.8):
    t.append(rf"\filldraw[fill={coul}!{pale}, draw={coul}, line width={epais}pt] ({f2(x)},{f2(y0)}) rectangle ({f2(x + larg)},{f2(y0 + h)});")


def accolade_bas(t, xa, xb, y, texte, coul="otMuted"):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt, mirror}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y - 0.2, texte, ancre="north", coul=coul, police=PETIT)


def accolade_haut(t, xa, xb, y, texte, coul="otMuted"):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y + 0.2, texte, ancre="south", coul=coul, police=PETIT)


# ---------------------------------------------------------------------------
# Exercice 1 : reconnaître une situation de proportionnalité
# ---------------------------------------------------------------------------
TITRES1 = {"A": ("Prix de stylos", "stylos", "prix (€)"), "B": ("Location d’un paddle", "durée (h)", "prix (€)"),
           "C": ("Périmètre d’un carré", "côté (cm)", "périmètre (cm)")}
L0_1, L1 = 2.8, 1.4


def cases1(nom, v):
    return f"${prix(v)}$" if nom == "A" else f"${dec(v)}$"


def ex1_tableau(t, nom, y, quotient=False):
    haut_, bas_, valeurs = TITRES1[nom][1], TITRES1[nom][2], {"A": EX1_A, "B": EX1_B, "C": EX1_C}[nom]
    lignes = [(haut_, [f"${v}$" for v in valeurs[0]]), (bas_, [cases1(nom, v) for v in valeurs[1]])]
    couleurs = {}
    if quotient:
        q = [b / a for a, b in zip(*valeurs)]
        prop = len(set(q)) == 1
        ecrits = [f"${dec(v)}$" if v.denominator in (1, 2, 5, 10) else rf"$\approx {dec(v)}$" for v in q]
        lignes.append(("quotient", ecrits))
        couleurs = {(2, j): VERT if prop else ROUGE for j in range(3)}
    return tableau(t, 0.0, y, lignes, L0_1, L1, couleurs=couleurs)


def ex1_enonce():
    t = debut()
    y = 0.0
    for nom in "ABC":
        etiq(t, 0.0, y + 0.08, rf"{nom}.\ \ {TITRES1[nom][0]}", ancre="south west", coul=NAVY, police=GRAS)
        _, _, _, bas = ex1_tableau(t, nom, y)
        y = bas - 0.75
    return fin(t)


def ex1_corrige(q):
    t = debut()
    if q == 1:
        y = 0.0
        for nom in "ABC":
            valeurs = {"A": EX1_A, "B": EX1_B, "C": EX1_C}[nom]
            prop = len({b / a for a, b in zip(*valeurs)}) == 1
            verdict = "proportionnelle" if prop else "non proportionnelle"
            court = {"A": "Stylos", "B": "Paddle", "C": "Carré"}[nom]
            etiq(t, 0.0, y + 0.08, rf"{nom}.\ \ {court} : {verdict}", ancre="south west", coul=VERT if prop else ROUGE, police=GRAS)
            _, _, _, bas = ex1_tableau(t, nom, y, quotient=True)
            y = bas - 0.75
        etiq(t, 0.0, y + 0.45, r"quotient : nombre du bas $\div$ nombre du haut", ancre="north west", coul="otMuted", police=PETIT)
    elif q == 2:
        stylos, prixs = EX1_A
        coef = prixs[0] / stylos[0]
        lignes = [("stylos", [f"${v}$" for v in stylos] + [f"${EX1_STYLOS}$"]),
                  ("prix (€)", [f"${prix(v)}$" for v in prixs] + [f"${prix(EX1_STYLOS * coef)}$"])]
        l0, l = 1.75, 1.3
        xs, ys, xd, bas = tableau(t, 0.0, 0.0, lignes, l0, l, fonds={(0, 3): "otOrange!18", (1, 3): "otOrange!18"})
        cote_droite(t, xd + 0.05, ys[0], ys[1], rf"$\times {dec(coef)}$", VERT)
        legende(t, 0.0, bas - 0.3, [(VERT, rf"coefficient : ${prix(prixs[0])} \div {stylos[0]} = {dec(coef)}$"),
                                     ("otInk", rf"un stylo coûte ${prix(coef)}$ €"),
                                     (ORANGE, rf"${EX1_STYLOS} \times {dec(coef)} = {prix(EX1_STYLOS * coef)}$ €")])
    elif q == 3:
        # deux repères l'un sous l'autre : situation B (en haut) et situation C (en bas)
        ky = 0.1
        for k_, (nom, x_max, kx, xt, titre_x, titre_y, y0) in enumerate((
                ("B", 4, 1.5, [0, 1, 2, 3, 4], "durée (h)", "prix (€)", 0.0),
                ("C", 8, 0.75, [0, 1, 2, 3, 4, 5, 6, 7, 8], "côté (cm)", "périmètre (cm)", -5.85))):
            valeurs = EX1_B if nom == "B" else EX1_C
            pente = (valeurs[1][1] - valeurs[1][0]) / (valeurs[0][1] - valeurs[0][0])
            ordo = valeurs[1][0] - pente * valeurs[0][0]
            coul = ROUGE if ordo else VERT
            etiq(t, -0.55, y0 + 3.95, rf"{nom}.\ \ {TITRES1[nom][0]}", ancre="south west", coul=NAVY, police=GRAS)
            axes(t, 0.0, y0, kx, ky, x_max, 32, xt, [0, 10, 20, 30], titre_x, titre_y,
                 yticks_coul=None)
            xfin = float((31 - ordo) / pente)
            xa = float(valeurs[0][0])
            # la droite qui porte les points ; jusqu'à l'axe des ordonnées en pointillés
            t.append(rf"\draw[{coul}, line width=1.1pt] ({f2(xa * kx)},{f2(y0 + float(pente * valeurs[0][0] + ordo) * ky)}) -- ({f2(xfin * kx)},{f2(y0 + 31 * ky)});")
            t.append(rf"\draw[{coul}, line width=1.1pt, dash pattern=on 3pt off 2pt] (0,{f2(y0 + float(ordo) * ky)}) -- ({f2(xa * kx)},{f2(y0 + float(pente * valeurs[0][0] + ordo) * ky)});")
            for a, b in zip(*valeurs):
                point(t, float(a) * kx, y0 + float(b) * ky, NAVY)
            point(t, 0.0, y0 + float(ordo) * ky, coul, r=0.09)
            if ordo:
                etiq(t, -0.1, y0 + float(ordo) * ky, f"${dec(ordo)}$", ancre="east", coul=ROUGE, police=PETIT)
            legende(t, -0.55, y0 - 0.95, [(coul, "points alignés avec l’origine : proportionnelle" if not ordo else
                                           rf"la droite coupe l’axe en ${dec(ordo)}$ : pas par l’origine")], police=PETIT)
    else:
        k = 0.075
        heures = [1, 2, 3, EX1_HEURES]
        t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] (0,0) -- (0,{f2(50 * k)});")
        for g in (0, 10, 20, 30, 40):
            t.append(rf"\draw[otInk, line width=0.7pt] (-0.07,{f2(g * k)}) -- (0,{f2(g * k)});")
            etiq(t, -0.1, g * k, f"${g}$", ancre="east", coul="otMuted", police=PETIT)
        etiq(t, 0.0, 50 * k + 0.05, "prix (€)", ancre="south west", coul="otMuted", police=PETIT, extra=", xshift=-6pt")
        t.append(r"\draw[otInk, line width=0.9pt] (0,0) -- (7.0,0);")
        for i, h in enumerate(heures):
            x = 0.6 + 1.65 * i
            p = EX1_FORFAIT + EX1_PAR_HEURE * h
            barre(t, x, 0, 0.9, EX1_FORFAIT * k, ORANGE)
            barre(t, x, EX1_FORFAIT * k, 0.9, EX1_PAR_HEURE * h * k, NAVY, pale=30)
            etiq(t, x + 0.45, -0.1, f"${h}$ h", ancre="north", coul="otInk", police=PETIT)
            etiq(t, x + 0.45, p * k + 0.06, f"${p}$ €", ancre="south", coul=VERT if h == EX1_HEURES else "otInk", police=PETIT)
        pastille(t, 0.0, -0.95, ORANGE, rf"forfait : ${EX1_FORFAIT}$ €", police=PETIT)
        pastille(t, 3.6, -0.95, NAVY, rf"${EX1_PAR_HEURE}$ € pour chaque heure", police=PETIT)
        legende(t, 0.0, -1.35, [(VERT, rf"${EX1_HEURES}$ h : ${EX1_FORFAIT} + {EX1_PAR_HEURE} \times {EX1_HEURES} = {EX1_FORFAIT + EX1_PAR_HEURE * EX1_HEURES}$ €")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : bracelets de perles (quatrième proportionnelle)
# ---------------------------------------------------------------------------
PAR_BRACELET = F(EX2_PERLES, EX2_BRACELETS)
COUL_PERLES = [NAVY, VERT, ORANGE, CIEL]


def perles(n):
    return int(n * PAR_BRACELET)


def bracelet(t, cx, cy, r, n, rp=0.085):
    """Bracelet : fil circulaire et n perles régulièrement espacées, couleurs en alternance."""
    t.append(rf"\draw[otMuted, line width=0.6pt] ({f2(cx)},{f2(cy)}) circle ({f2(r)});")
    for i in range(n):
        a = radians(90 - 360 * i / n)
        coul = COUL_PERLES[i % len(COUL_PERLES)]
        t.append(rf"\filldraw[fill={coul}!60, draw={coul}, line width=0.5pt] ({f2(cx + r * cos(a))},{f2(cy + r * sin(a))}) circle ({f2(rp)});")


def anneau(t, cx, cy, r=0.3):
    """Bracelet stylisé (sans perles à compter), pour l'énoncé."""
    t.append(rf"\draw[{NAVY}!70, line width=2.4pt] ({f2(cx)},{f2(cy)}) circle ({f2(r)});")


def ex2_enonce():
    t = debut()
    # sac de perles
    t.append(r"\filldraw[fill=otSky!35, draw=otNavy, line width=0.9pt, rounded corners=4pt] (0,0) -- (2.2,0) -- (1.95,1.3) -- (0.25,1.3) -- cycle;")
    t.append(r"\draw[otNavy, line width=0.9pt] (0.25,1.3) -- (0.15,1.55) -- (2.05,1.55) -- (1.95,1.3);")
    etiq(t, 1.1, 0.62, rf"${EX2_PERLES}$ perles", coul="otInk", police=PETIT)
    t.append(rf"\draw[otMuted, line width=1pt, -{{Stealth[length=2.2mm]}}] (2.45,0.75) -- (3.2,0.75);")
    for i in range(EX2_BRACELETS):
        anneau(t, 3.75 + 0.82 * i, 0.75)
    etiq(t, 3.4, 0.15, rf"${EX2_BRACELETS}$ bracelets identiques", ancre="north west", coul="otInk", police=TXT)
    cols = [EX2_BRACELETS, 1, EX2_HUIT, EX2_TRIPLE, EX2_SOMME, "?"]
    pls = [EX2_PERLES, "?", "?", "?", "?", EX2_CHERCHE]
    lignes = [("bracelets", [f"${c}$" if c != "?" else "?" for c in cols]),
              ("perles", [f"${c}$" if c != "?" else "?" for c in pls])]
    couleurs = {(0, 5): ORANGE}
    couleurs.update({(1, j): ORANGE for j in range(1, 5)})
    tableau(t, 0.0, -0.75, lignes, 1.6, 1.1, couleurs=couleurs)
    return fin(t)


def ex2_corrige(q):
    t = debut()
    l0, l = 1.6, 1.1
    if q == 1:
        bracelet(t, 1.0, 0.0, 0.85, int(PAR_BRACELET))
        etiq(t, 1.0, 0.0, rf"${PAR_BRACELET}$", coul="otInk", police=GRAS)
        etiq(t, 1.0, -1.05, "un bracelet", ancre="north", coul="otMuted", police=PETIT)
        lignes = [("bracelets", [f"${EX2_BRACELETS}$", "$1$", f"${EX2_HUIT}$"]),
                  ("perles", [f"${EX2_PERLES}$", f"${PAR_BRACELET}$", f"${perles(EX2_HUIT)}$"])]
        xs, ys, xd, bas = tableau(t, 2.55, 0.62, lignes, l0, l, fonds={(1, 1): "otGreen!15", (1, 2): "otOrange!18"})
        crochet(t, xs[0], xs[1] - 0.12, 0.62, rf"$\div {EX2_BRACELETS}$", VERT)
        crochet(t, xs[1] + 0.12, xs[2], 0.62, rf"$\times {EX2_HUIT}$", ORANGE)
        crochet(t, xs[0], xs[1] - 0.12, bas, rf"$\div {EX2_BRACELETS}$", VERT, haut=False)
        crochet(t, xs[1] + 0.12, xs[2], bas, rf"$\times {EX2_HUIT}$", ORANGE, haut=False)
        legende(t, 0.0, -1.75, [(VERT, rf"un bracelet : ${EX2_PERLES} \div {EX2_BRACELETS} = {PAR_BRACELET}$ perles"),
                                (ORANGE, rf"${EX2_HUIT}$ bracelets : ${EX2_HUIT} \times {PAR_BRACELET} = {perles(EX2_HUIT)}$ perles")])
    elif q == 2:
        cols = [EX2_BRACELETS, EX2_TRIPLE, EX2_HUIT, EX2_SOMME]
        lignes = [("bracelets", [f"${c}$" for c in cols]), ("perles", [f"${perles(c)}$" for c in cols])]
        xs, ys, xd, bas = tableau(t, 0.0, 0.0, lignes, l0, 1.35,
                                  fonds={(1, 1): "otNavy!10", (1, 3): "otGreen!15"})
        fac = EX2_TRIPLE // EX2_BRACELETS
        crochet(t, xs[0], xs[1], 0.0, rf"$\times {fac}$", NAVY)
        crochet(t, xs[0], xs[1], bas, rf"$\times {fac}$", NAVY, haut=False)
        crochet(t, xs[2], xs[3], 0.0, rf"$+\ {EX2_BRACELETS}$", VERT)
        crochet(t, xs[2], xs[3], bas, rf"$+\ {EX2_PERLES}$", VERT, haut=False)
        legende(t, 0.0, bas - 1.0, [(NAVY, rf"${EX2_TRIPLE} = {fac} \times {EX2_BRACELETS}$, donc ${fac} \times {EX2_PERLES} = {perles(EX2_TRIPLE)}$ perles"),
                                    (VERT, rf"${EX2_SOMME} = {EX2_HUIT} + {EX2_BRACELETS}$, donc ${perles(EX2_HUIT)} + {EX2_PERLES} = {perles(EX2_SOMME)}$ perles")])
    elif q == 3:
        cols = [EX2_BRACELETS, EX2_HUIT, EX2_TRIPLE, EX2_SOMME, int(EX2_CHERCHE / PAR_BRACELET)]
        lignes = [("bracelets", [f"${c}$" for c in cols]), ("perles", [f"${perles(c)}$" for c in cols])]
        x0 = 1.15
        xs, ys, xd, bas = tableau(t, x0, 0.0, lignes, l0, 0.95, fonds={(0, 4): "otOrange!18", (1, 4): "otOrange!18"})
        cote_droite(t, xd + 0.05, ys[0], ys[1], rf"$\times {PAR_BRACELET}$", NAVY)
        cote_gauche(t, x0 - 0.05, ys[1], ys[0], rf"$\div {PAR_BRACELET}$", ORANGE)
        legende(t, 0.0, bas - 0.3, [(NAVY, rf"perles $=$ bracelets $\times\ {PAR_BRACELET}$"),
                                    (ORANGE, rf"bracelets $=$ perles $\div\ {PAR_BRACELET}$ : ${EX2_CHERCHE} \div {PAR_BRACELET} = {int(EX2_CHERCHE / PAR_BRACELET)}$")])
    else:
        k = F(78, 10000)                     # cm par perle : 1 000 perles → 7,8 cm
        n_b = EX2_STOCK // PAR_BRACELET      # bracelets complets
        reste = EX2_STOCK - n_b * PAR_BRACELET
        seg = PAR_BRACELET * k
        for i in range(int(n_b)):
            coul = "otNavy!55" if i % 2 == 0 else "otNavy!22"
            t.append(rf"\filldraw[fill={coul}, draw=otNavy, line width=0.3pt] ({f2(i * seg)},0) rectangle ({f2((i + 1) * seg)},0.6);")
        x_r = n_b * seg
        t.append(rf"\filldraw[fill=otOrange!45, draw=otOrange, line width=0.6pt] ({f2(x_r)},0) rectangle ({f2(x_r + reste * k)},0.6);")
        accolade_haut(t, 0.0, float(EX2_STOCK * k), 0.7, rf"${num(EX2_STOCK)}$ perles")
        accolade_bas(t, 0.0, float(x_r), -0.1, rf"${n_b}$ bracelets : ${n_b} \times {PAR_BRACELET} = {num(n_b * PAR_BRACELET)}$ perles", coul=NAVY)
        t.append(rf"\draw[{ORANGE}, line width=0.7pt] ({f2(x_r + reste * k / 2)},-0.05) -- ({f2(x_r + reste * k / 2)},-1.0);")
        etiq(t, float(x_r + reste * k / 2), -1.05, rf"reste : ${num(EX2_STOCK)} - {num(n_b * PAR_BRACELET)} = {reste}$ perles", ancre="north east", coul=ORANGE, police=PETIT)
        legende(t, 0.0, -1.65, [("otInk", rf"${num(EX2_STOCK)} \div {PAR_BRACELET} \approx {dec(F(EX2_STOCK) / PAR_BRACELET, 1)}$ : seulement ${n_b}$ bracelets complets")],
                police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : emprunts d'une médiathèque (proportions et pourcentages)
# ---------------------------------------------------------------------------
LIVRES = EX3_SAMEDI["total"] - EX3_SAMEDI["BD"] - EX3_SAMEDI["DVD"]


def pc(part, total):
    return F(100 * part, total)


def ex3_enonce():
    t = debut()

    def categorie(x, y, coul, txt):
        t.append(rf"\filldraw[fill={coul}!40, draw={coul}, line width=0.6pt] ({f2(x)},{f2(y - 0.11)}) rectangle ({f2(x + 0.22)},{f2(y + 0.11)});")
        etiq(t, x + 0.34, y, txt, ancre="west", coul="otInk", police=TXT)

    # carte du samedi (en haut), puis carte du dimanche
    t.append(r"\filldraw[fill=otNavy!5, draw=otNavy, line width=0.9pt, rounded corners=5pt] (0,2.15) rectangle (8.9,4.85);")
    etiq(t, 0.3, 4.55, "Samedi", ancre="north west", coul=NAVY, police=GRAS)
    etiq(t, 2.45, 4.55, rf"${EX3_SAMEDI['total']}$ documents empruntés", ancre="north west", coul="otInk", police=TXT)
    categorie(0.35, 3.45, ORANGE, rf"${EX3_SAMEDI['BD']}$ bandes dessinées")
    categorie(4.9, 3.45, NAVY, rf"${EX3_SAMEDI['DVD']}$ DVD")
    categorie(0.35, 2.75, VERT, "le reste : des livres")
    t.append(r"\filldraw[fill=otNavy!5, draw=otNavy, line width=0.9pt, rounded corners=5pt] (0,0) rectangle (8.9,1.85);")
    etiq(t, 0.3, 1.55, "Dimanche", ancre="north west", coul=NAVY, police=GRAS)
    etiq(t, 2.45, 1.55, rf"${EX3_DIMANCHE['total']}$ documents empruntés", ancre="north west", coul="otInk", police=TXT)
    categorie(0.35, 0.6, ORANGE, rf"${EX3_DIMANCHE['BD']}$ bandes dessinées")
    return fin(t)


def barre_100(t, y, parts, k=0.08, h=0.6, ecrits_haut=True, ecrits_bas=None):
    """Barre de 100 % découpée en parts (pourcentage, couleur) ; textes au-dessus (pourcentages) et au-dessous."""
    x = 0.0
    centres = []
    for i, (p, coul) in enumerate(parts):
        t.append(rf"\filldraw[fill={coul}!35, draw={coul}, line width=0.7pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + float(p) * k)},{f2(y + h)});")
        centres.append(x + float(p) * k / 2)
        if ecrits_haut:
            etiq(t, centres[-1], y + h + 0.06, rf"${dec(p, 1)}$ \%", ancre="south", coul="otInk", police=PETIT)
        if ecrits_bas:
            etiq(t, centres[-1], y - 0.08, ecrits_bas[i], ancre="north", coul="otMuted", police=PETIT)
        x += float(p) * k
    return centres


def ex3_corrige(q):
    t = debut()
    S, D = EX3_SAMEDI, EX3_DIMANCHE
    if q == 1:
        c = 0.3
        n = int(pc(S["BD"], S["total"]))
        for i in range(100):
            ligne, col = divmod(i, 10)
            fond = "otOrange!45" if i < n else "white"
            t.append(rf"\filldraw[fill={fond}, draw=otMuted!70, line width=0.4pt] ({f2(col * c)},{f2(-ligne * c)}) rectangle ({f2((col + 1) * c)},{f2(-(ligne + 1) * c)});")
        legende(t, 3.4, 0.0, [("otInk", rf"${S['BD']}$ BD sur ${S['total']}$ documents"),
                              (ORANGE, rf"$\dfrac{{{S['BD']}}}{{{S['total']}}} = {dec(F(S['BD'], S['total']))} = \dfrac{{{n}}}{{100}}$"),
                              (ORANGE, rf"soit ${n}$ cases sur $100$ : ${n}$ \%")])
    elif q == 2:
        parts = [(pc(S["BD"], S["total"]), ORANGE), (pc(S["DVD"], S["total"]), NAVY), (pc(LIVRES, S["total"]), VERT)]
        barre_100(t, 0.0, parts, ecrits_bas=["BD", "DVD", "livres"])
        legende(t, 0.0, -0.7, [(ORANGE, rf"BD : ${S['BD']} \div {S['total']} = {dec(F(S['BD'], S['total']))}$"),
                               (NAVY, rf"DVD : ${S['DVD']} \div {S['total']} = {dec(F(S['DVD'], S['total']))}$"),
                               (VERT, rf"livres : ${S['total']} - {S['BD']} - {S['DVD']} = {LIVRES}$, et ${LIVRES} \div {S['total']} = {dec(F(LIVRES, S['total']))}$"),
                               ("otInk", rf"total : ${dec(parts[0][0])} + {dec(parts[1][0])} + {dec(parts[2][0])} = 100$ \%")], police=PETIT)
    elif q == 3:
        ps, pd = pc(S["BD"], S["total"]), pc(D["BD"], D["total"])
        for y, jour, p, n_bd, tot in ((1.3, "samedi", ps, S["BD"], S["total"]), (0.0, "dimanche", pd, D["BD"], D["total"])):
            etiq(t, 0.0, y + 0.3, jour, ancre="east", coul="otInk", police=PETIT, extra=", xshift=-3pt")
            t.append(rf"\filldraw[fill=white, draw=otMuted, line width=0.6pt] (0,{f2(y)}) rectangle (6.5,{f2(y + 0.6)});")
            t.append(rf"\filldraw[fill=otOrange!40, draw=otOrange, line width=0.7pt] (0,{f2(y)}) rectangle ({f2(float(p) * 0.065)},{f2(y + 0.6)});")
            etiq(t, float(p) * 0.065 + 0.1, y + 0.3, rf"${n_bd}$ sur ${tot}$ : ${dec(p, 1)}$ \%", ancre="west", coul="otInk", police=PETIT)
        t.append(rf"\draw[otMuted, line width=0.5pt, dash pattern=on 2pt off 2pt] (6.5,-0.15) -- (6.5,2.05);")
        etiq(t, 6.5, 2.08, r"$100$ \%", ancre="south", coul="otMuted", police=PETIT)
        legende(t, -1.0, -0.4, [(ORANGE, rf"${dec(pd, 1)}$ \% $>$ ${dec(ps, 1)}$ \% : la part de BD est plus grande dimanche"),
                                ("otMuted", rf"même s’il y a moins de BD : ${D['BD']} < {S['BD']}$")], police=PETIT)
    else:
        k = 0.12
        reduc = F(EX3_CARTE * EX3_REDUC, 100)
        hausse = F(EX3_CARTE * EX3_HAUSSE, 100)
        t.append(r"\draw[otInk, line width=0.9pt] (-0.3,0) -- (7.6,0);")
        x = 0.2
        barre(t, x, 0, 1.4, EX3_CARTE * k, NAVY, pale=30)
        etiq(t, x + 0.7, EX3_CARTE * k + 0.06, rf"${EX3_CARTE}$ €", ancre="south", coul="otInk", police=PETIT)
        etiq(t, x + 0.7, -0.1, "prix de la carte", ancre="north", coul="otMuted", police=PETIT)
        x = 2.85
        barre(t, x, 0, 1.4, float(EX3_CARTE - reduc) * k, VERT, pale=30)
        t.append(rf"\draw[{ROUGE}, line width=0.8pt, dash pattern=on 3pt off 2pt] ({f2(x)},{f2(float(EX3_CARTE - reduc) * k)}) rectangle ({f2(x + 1.4)},{f2(EX3_CARTE * k)});")
        etiq(t, x + 0.7, float(EX3_CARTE - reduc + reduc / 2) * k, rf"$-\,{dec(reduc)}$ €", coul=ROUGE, police=PETIT)
        etiq(t, x + 0.7, EX3_CARTE * k + 0.06, rf"${dec(EX3_CARTE - reduc)}$ €", ancre="south", coul=VERT, police=PETIT)
        etiq(t, x + 0.7, -0.1, rf"moins de $18$ ans", ancre="north", coul="otMuted", police=PETIT)
        x = 5.5
        barre(t, x, 0, 1.4, EX3_CARTE * k, NAVY, pale=30)
        barre(t, x, EX3_CARTE * k, 1.4, float(hausse) * k, ORANGE, pale=45)
        etiq(t, x + 0.7, float(EX3_CARTE + hausse) * k + 0.06, rf"${prix(EX3_CARTE + hausse)}$ €", ancre="south", coul=ORANGE, police=PETIT)
        etiq(t, x + 0.7, -0.1, "l’an prochain", ancre="north", coul="otMuted", police=PETIT)
        legende(t, -0.3, -0.75, [(ROUGE, rf"réduction : ${EX3_REDUC}$ \% de ${EX3_CARTE}$ €, soit ${EX3_CARTE} \times {EX3_REDUC} \div 100 = {dec(reduc)}$ €"),
                                 (ORANGE, rf"hausse : ${EX3_HAUSSE}$ \% de ${EX3_CARTE}$ €, soit ${EX3_CARTE} \times {EX3_HAUSSE} \div 100 = {prix(hausse)}$ €")], police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : synthèse, le plan du jardin partagé
# ---------------------------------------------------------------------------
LONG_M = F(EX4_PLAN[0] * EX4_ECHELLE, 100)          # 18 m
LARG_M = F(EX4_PLAN[1] * EX4_ECHELLE, 100)          # 12 m
AIRE = LONG_M * LARG_M
POTAGER_LARG_M = LARG_M * EX4_POTAGER / 100         # bande de 18 m sur 4,8 m
ALLEE_PLAN = F(EX4_ALLEE * 100, EX4_ECHELLE)        # 7,5 cm
ECHELLE_AFFICHE = LONG_M * 100 / EX4_AFFICHE        # 400


def jardin(t, x0, y0, long_, larg, potager=True, cotes=None, allee=None, textes=True, police=PETIT):
    """Jardin rectangulaire (long_ × larg, en cm de dessin) ; bande du potager le long du grand côté, en haut."""
    t.append(rf"\filldraw[fill=otGreen!10, draw=otInk, line width=1pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + long_)},{f2(y0 + larg)});")
    if potager:
        hp = larg * EX4_POTAGER / 100
        t.append(rf"\filldraw[fill=otOrange!22, draw=otOrange, line width=0.8pt] ({f2(x0)},{f2(y0 + larg - hp)}) rectangle ({f2(x0 + long_)},{f2(y0 + larg)});")
        if textes:
            etiq(t, x0 + long_ / 2, y0 + larg - hp / 2, "potager", coul="otInk", police=police)
            etiq(t, x0 + long_ / 2, y0 + (larg - hp) * 0.72, "gazon", coul="otInk", police=police)
    if allee:
        xa, xb, ya = allee
        t.append(rf"\draw[otMuted!80!black, line width=2.6pt, line cap=butt] ({f2(xa)},{f2(ya)}) -- ({f2(xb)},{f2(ya)});")
    if cotes:
        bas, droite = cotes
        t.append(rf"\draw[otMuted, line width=0.6pt, {{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] ({f2(x0)},{f2(y0 - 0.3)}) -- ({f2(x0 + long_)},{f2(y0 - 0.3)});")
        etiq(t, x0 + long_ / 2, y0 - 0.36, bas, ancre="north", coul="otInk", police=police)
        t.append(rf"\draw[otMuted, line width=0.6pt, {{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] ({f2(x0 + long_ + 0.3)},{f2(y0)}) -- ({f2(x0 + long_ + 0.3)},{f2(y0 + larg)});")
        etiq(t, x0 + long_ + 0.38, y0 + larg / 2, droite, ancre="west", coul="otInk", police=police)


def ex4_enonce():
    t = debut()
    s = 0.8                                   # le plan est dessiné réduit : 1 cm du plan → 0,8 cm
    jardin(t, 0, 0, EX4_PLAN[0] * s, EX4_PLAN[1] * s, cotes=(f"${EX4_PLAN[0]}$ cm", f"${EX4_PLAN[1]}$ cm"), police=TXT)
    etiq(t, 0.0, EX4_PLAN[1] * s + 0.1, rf"plan du jardin \quad échelle $\dfrac{{1}}{{{EX4_ECHELLE}}}$", ancre="south west", coul=NAVY, police=TXT)
    return fin(t)


def ex4_corrige(q):
    t = debut()
    if q == 1:
        r = 0.3                                   # réalité : 0,3 cm de dessin par mètre, en bas
        L, H = float(LONG_M) * r, float(LARG_M) * r
        jardin(t, 0, 0, L, H, potager=False, cotes=(f"${dec(LONG_M)}$ m", f"${dec(LARG_M)}$ m"))
        etiq(t, 0.0, H + 0.08, "en réalité", ancre="south west", coul="otMuted", police=PETIT)
        s = 0.3                                   # plan : 0,3 cm de dessin par cm du plan, en haut
        yp = H + 1.15
        jardin(t, 0, yp, EX4_PLAN[0] * s, EX4_PLAN[1] * s, potager=False, cotes=(f"${EX4_PLAN[0]}$ cm", f"${EX4_PLAN[1]}$ cm"))
        etiq(t, 0.0, yp + EX4_PLAN[1] * s + 0.08, "sur le plan", ancre="south west", coul="otMuted", police=PETIT)
        xf = 4.4
        t.append(rf"\draw[{VERT}, line width=1.2pt, -{{Stealth[length=2.2mm]}}] ({f2(xf)},{f2(yp + 0.9)}) -- ({f2(xf)},{f2(H + 0.15)});")
        etiq(t, xf + 0.12, (yp + 0.9 + H + 0.15) / 2, rf"$\times {EX4_ECHELLE}$", ancre="west", coul=VERT, police=PETIT)
        legende(t, 0.0, -0.95, [(VERT, rf"${EX4_PLAN[0]} \times {EX4_ECHELLE} = {num(EX4_PLAN[0] * EX4_ECHELLE)}$ cm $= {dec(LONG_M)}$ m"),
                                (VERT, rf"${EX4_PLAN[1]} \times {EX4_ECHELLE} = {num(EX4_PLAN[1] * EX4_ECHELLE)}$ cm $= {dec(LARG_M)}$ m")])
    elif q == 2:
        s = 0.8
        L, H = EX4_PLAN[0] * s, EX4_PLAN[1] * s
        marge = (EX4_PLAN[0] - ALLEE_PLAN) / 2 * s
        ya = H * (1 - EX4_POTAGER / 100) * 0.35
        jardin(t, 0, 0, L, H, cotes=(f"${EX4_PLAN[0]}$ cm", f"${EX4_PLAN[1]}$ cm"), allee=(float(marge), float(marge + ALLEE_PLAN * s), ya))
        etiq(t, L / 2, ya + 0.12, rf"allée : ${dec(ALLEE_PLAN)}$ cm sur le plan", ancre="south", coul="otInk", police=PETIT)
        legende(t, 0.0, -0.95, [("otInk", rf"${EX4_ALLEE}$ m $= {num(EX4_ALLEE * 100)}$ cm en réalité"),
                                (VERT, rf"${num(EX4_ALLEE * 100)} \div {EX4_ECHELLE} = {dec(ALLEE_PLAN)}$ cm sur le plan")])
    elif q == 3:
        r = 0.4                                   # 0,4 cm de dessin par mètre
        L, H = float(LONG_M) * r, float(LARG_M) * r
        jardin(t, 0, 0, L, H, cotes=(f"${dec(LONG_M)}$ m", f"${dec(LARG_M)}$ m"), textes=False)
        hp = H * EX4_POTAGER / 100
        etiq(t, L / 2, H - hp / 2, rf"potager : ${dec(AIRE * EX4_POTAGER / 100)}$ m$^2$", coul="otInk", police=PETIT)
        etiq(t, L / 2, (H - hp) / 2, rf"gazon : ${dec(AIRE - AIRE * EX4_POTAGER / 100)}$ m$^2$", coul="otInk", police=PETIT)
        legende(t, 0.0, -0.95, [("otInk", rf"aire du jardin : ${dec(LONG_M)} \times {dec(LARG_M)} = {dec(AIRE)}$ m$^2$"),
                                (ORANGE, rf"potager : ${dec(AIRE)} \times {EX4_POTAGER} \div 100 = {dec(AIRE * EX4_POTAGER / 100)}$ m$^2$")])
    else:
        s = 0.45
        jardin(t, 0, 0, EX4_PLAN[0] * s, EX4_PLAN[1] * s, cotes=(f"${EX4_PLAN[0]}$ cm", f"${EX4_PLAN[1]}$ cm"), textes=False)
        etiq(t, 0.0, EX4_PLAN[1] * s + 0.08, rf"plan : $\dfrac{{1}}{{{EX4_ECHELLE}}}$", ancre="south west", coul="otMuted", police=PETIT)
        xa = EX4_PLAN[0] * s + 1.3
        la, ha = float(EX4_AFFICHE) * s, float(EX4_AFFICHE * EX4_PLAN[1] / EX4_PLAN[0]) * s
        jardin(t, xa, 0, la, ha, cotes=(rf"${dec(EX4_AFFICHE)}$ cm", rf"${dec(EX4_AFFICHE * EX4_PLAN[1] / EX4_PLAN[0])}$ cm"), textes=False)
        etiq(t, xa, ha + 0.08, rf"affiche : $\dfrac{{1}}{{{ECHELLE_AFFICHE}}}$", ancre="south west", coul=ORANGE, police=PETIT)
        legende(t, 0.0, -0.95, [("otInk", rf"${dec(LONG_M)}$ m $= {num(int(LONG_M * 100))}$ cm en réalité"),
                                (ORANGE, rf"${num(int(LONG_M * 100))} \div {dec(EX4_AFFICHE)} = {ECHELLE_AFFICHE}$"),
                                (ORANGE, rf"$1$ cm sur l’affiche représente ${ECHELLE_AFFICHE}$ cm")])
    return fin(t)


# ---------------------------------------------------------------------------
# Carte (aperçu de la page)
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Proportionnalité};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 5e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Reconnaître la proportionnalité", "Quatrième proportionnelle", "Proportions et pourcentages", "Synthèse : plan et échelle"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petit repère : points alignés avec l'origine
    t.append(r"\draw[otInk, line width=0.8pt, -{Stealth[length=1.6mm]}] (7.15,0.7) -- (8.6,0.7);")
    t.append(r"\draw[otInk, line width=0.8pt, -{Stealth[length=1.6mm]}] (7.15,0.7) -- (7.15,3.4);")
    t.append(r"\draw[otGreenDark, line width=1.2pt] (7.15,0.7) -- (8.45,2.65);")
    for a in (0.4, 0.8, 1.2):
        t.append(rf"\fill[otNavy] ({7.15 + a:.2f},{0.7 + a * 1.5:.2f}) circle (0.07);")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "trois-tableaux-stylos-paddle-et-carre": ex1_enonce(),
    "quotients-des-trois-tableaux-proportionnels-ou-non": ex1_corrige(1),
    "coefficient-1-8-prix-de-12-stylos-21-60-euros": ex1_corrige(2),
    "graphiques-paddle-et-carre-droite-par-l-origine": ex1_corrige(3),
    "prix-du-paddle-forfait-4-euros-et-8-euros-par-heure": ex1_corrige(4),
    "bracelets-de-perles-tableau-a-completer": ex2_enonce(),
    "un-bracelet-de-28-perles-passage-par-l-unite": ex2_corrige(1),
    "linearite-15-bracelets-420-perles-13-bracelets-364-perles": ex2_corrige(2),
    "coefficient-28-476-perles-pour-17-bracelets": ex2_corrige(3),
    "1000-perles-35-bracelets-et-20-perles-restantes": ex2_corrige(4),
    "emprunts-de-la-mediatheque-samedi-et-dimanche": ex3_enonce(),
    "35-pourcent-de-bandes-dessinees-35-cases-sur-100": ex3_corrige(1),
    "repartition-des-emprunts-35-15-et-50-pourcent": ex3_corrige(2),
    "part-des-bd-35-pourcent-samedi-38-pourcent-dimanche": ex3_corrige(3),
    "carte-annuelle-24-euros-reduction-et-hausse": ex3_corrige(4),
    "plan-du-jardin-partage-a-l-echelle-1-200": ex4_enonce(),
    "dimensions-reelles-du-jardin-18-m-sur-12-m": ex4_corrige(1),
    "allee-de-15-m-7-5-cm-sur-le-plan": ex4_corrige(2),
    "potager-40-pourcent-86-4-m2": ex4_corrige(3),
    "affiche-4-5-cm-echelle-1-400": ex4_corrige(4),
    "carte-exercices-proportionnalite-5e": carte(),
}
