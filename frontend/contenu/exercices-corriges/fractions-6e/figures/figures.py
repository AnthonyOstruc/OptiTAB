# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les fractions (6e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/fractions-6e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
dessins sont fidèles aux données ci-dessous : parts égales (rectangle, disque,
galettes, bandes), demi-droites graduées à l'échelle (un point d'abscisse
a/b est à a/b unités de l'origine), bandes de même longueur quand on les
compare, frise des horaires proportionnelle aux durées. ../verifier.py relit
ces données et les compare à la page.

La page a 4 exercices : ex1_* (lire, écrire et placer une fraction), ex2_*
(simplifier et comparer : tournoi de tennis de table), ex3_* (additionner,
fraction d'une quantité : descente en canoë) et ex4_* (synthèse : spectacle
de fin d'année).
"""
from fractions import Fraction as F
from math import cos, radians, sin

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
GRAND = r"\otRegular\fontsize{12}{14}\selectfont"
TAB = r"\otRegular\fontsize{9.5}{11}\selectfont"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_RECT = (8, 3)                  # rectangle a : parts égales, parts coloriées (grille 4 × 2)
EX1_DISQUE = (6, 5)                # disque b : parts égales, parts coloriées
EX1_GALETTES, EX1_AMIS = 3, 4
EX1_DEN, EX1_MAX = 5, 3            # demi-droite graduée en cinquièmes, de 0 à 3
EX1_A, EX1_B, EX1_C = F(4, 5), F(7, 5), F(11, 5)
EX2 = {"Jade": (8, 12), "Lina": (15, 24), "Mia": (5, 12), "Zoé": (9, 12)}    # matchs gagnés, matchs joués
EX3_KM, EX3_MATIN, EX3_APM = 24, F(3, 8), F(1, 2)
EX3_TOURS, EX3_TOUR = 3, F(5, 8)   # tours de l'île, longueur d'un tour (km)
EX4_DUREE = 120                    # minutes
EX4_PARTS = {"chorale": F(1, 3), "théâtre": F(5, 12), "danse": F(1, 6)}      # le reste : l'entracte
EX4_DEBUT = (18, 30)
EX4_ORDRE = ("chorale", "théâtre", "entracte", "danse")

NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange", "otRed"
C_COL = "otNavy!35"                # parts coloriées


def f2(x):
    return f"{float(x):.3f}"


def fr(a, b):
    return rf"\dfrac{{{a}}}{{{b}}}"


def fm(q):
    q = F(q)
    return f"${q}$" if q.denominator == 1 else f"${fr(q.numerator, q.denominator)}$"


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT, extra=""):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{extra}] at ({f2(x)},{f2(y)}) {{{texte}}};")


def cellule(t, x, y, larg, haut, texte="", fond="white", bord="otMuted!70", police=TAB, coul="otInk"):
    t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.6pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + larg)},{f2(y + haut)});")
    if texte != "":
        etiq(t, x + larg / 2, y + haut / 2, texte, coul=coul, police=police)


def bande(t, x0, y0, n, larg, h, couleurs):
    """Bande de n parts égales de largeur larg ; couleurs[k] = remplissage de la part k (None : blanche)."""
    for k in range(n):
        c = couleurs[k] if k < len(couleurs) and couleurs[k] else "white"
        t.append(rf"\filldraw[fill={c}, draw=otInk!55, line width=0.5pt] ({f2(x0 + k * larg)},{f2(y0)}) rectangle ({f2(x0 + (k + 1) * larg)},{f2(y0 + h)});")
    t.append(rf"\draw[otInk, line width=1pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + n * larg)},{f2(y0 + h)});")


def accolade_bas(t, xa, xb, y, texte, coul="otMuted", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt, mirror}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y - 0.2, texte, ancre="north", coul=coul, police=police)


def accolade_haut(t, xa, xb, y, texte, coul="otMuted", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y + 0.2, texte, ancre="south", coul=coul, police=police)


def secteurs(t, cx, cy, r, n, colories, coul=C_COL, depart=90):
    """Disque partagé en n secteurs égaux ; colories = numéros des secteurs coloriés (sens direct depuis depart)."""
    for k in colories:
        a1, a2 = depart + 360 * k / n, depart + 360 * (k + 1) / n
        t.append(rf"\fill[{coul}] ({f2(cx)},{f2(cy)}) -- ({f2(cx + r * cos(radians(a1)))},{f2(cy + r * sin(radians(a1)))}) "
                 rf"arc[start angle={a1:.1f}, end angle={a2:.1f}, radius={f2(r)}] -- cycle;")
    for k in range(n):
        a = depart + 360 * k / n
        t.append(rf"\draw[otInk!55, line width=0.5pt] ({f2(cx)},{f2(cy)}) -- ({f2(cx + r * cos(radians(a)))},{f2(cy + r * sin(radians(a)))});")
    t.append(rf"\draw[otInk, line width=1pt] ({f2(cx)},{f2(cy)}) circle ({f2(r)});")


# ---------------------------------------------------------------------------
# Exercice 1 : lire, écrire et placer une fraction
# ---------------------------------------------------------------------------
RX, RY, RL, RH = 0.3, 2.35, 3.2, 1.2          # rectangle a (grille 4 × 2)
DX, DY, DR = 6.0, 2.95, 0.72                   # disque b
AX, AY, AU = 0.35, 0.55, 2.4                   # demi-droite : origine, hauteur, unité (cm)


def rectangle_a(t):
    cols, lignes = 4, 2
    lc, hc = RL / cols, RH / lignes
    colories = [(0, 1), (1, 1), (2, 1)][:EX1_RECT[1]]                 # trois cases de la ligne du haut
    for i in range(cols):
        for j in range(lignes):
            c = C_COL if (i, j) in colories else "white"
            t.append(rf"\filldraw[fill={c}, draw=otInk!55, line width=0.5pt] ({f2(RX + i * lc)},{f2(RY + j * hc)}) rectangle ({f2(RX + (i + 1) * lc)},{f2(RY + (j + 1) * hc)});")
    t.append(rf"\draw[otInk, line width=1pt] ({f2(RX)},{f2(RY)}) rectangle ({f2(RX + RL)},{f2(RY + RH)});")


def disque_b(t):
    secteurs(t, DX, DY, DR, EX1_DISQUE[0], range(EX1_DISQUE[1]))


def x1(q):
    return AX + float(q) * AU


def demi_droite(t, x0, y, unite, den, nmax, entiers=True, police=PETIT):
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(x0)},{f2(y)}) -- ({f2(x0 + nmax * unite + 0.45)},{f2(y)});")
    for k in range(den * nmax + 1):
        x = x0 + k * unite / den
        h = 0.14 if k % den == 0 else 0.08
        t.append(rf"\draw[otInk, line width={'0.9' if k % den == 0 else '0.6'}pt] ({f2(x)},{f2(y - h)}) -- ({f2(x)},{f2(y + h)});")
        if entiers and k % den == 0:
            etiq(t, x, y - 0.17, f"${k // den}$", ancre="north", coul="otInk", police=police)


def point(t, x, y, coul=NAVY, r=0.065):
    t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle ({f2(r)});")


def ex1_enonce():
    t = debut()
    rectangle_a(t)
    etiq(t, RX + RL / 2, RY - 0.12, "figure a", ancre="north", coul="otMuted", police=PETIT)
    disque_b(t)
    etiq(t, DX, DY - DR - 0.12, "figure b", ancre="north", coul="otMuted", police=PETIT)
    demi_droite(t, AX, AY, AU, EX1_DEN, EX1_MAX)
    for nom, q in (("A", EX1_A), ("B", EX1_B)):
        point(t, x1(q), AY)
        etiq(t, x1(q), AY + 0.12, f"${nom}$", ancre="south", coul=NAVY)
    return fin(t)


def ex1_corrige(q):
    t = debut()
    if q == 1:
        rectangle_a(t)
        disque_b(t)
        etiq(t, RX + RL / 2, RY - 0.15, rf"${EX1_RECT[1]}$ parts coloriées sur ${EX1_RECT[0]}$", ancre="north", coul="otMuted", police=PETIT)
        etiq(t, RX + RL / 2, RY - 0.65, rf"{fm(F(*EX1_RECT[::-1]))} : trois huitièmes", ancre="north", coul=NAVY, police=LEG)
        etiq(t, DX, DY - DR - 0.15, rf"${EX1_DISQUE[1]}$ parts coloriées sur ${EX1_DISQUE[0]}$", ancre="north", coul="otMuted", police=PETIT)
        etiq(t, DX, DY - DR - 0.65, rf"{fm(F(*EX1_DISQUE[::-1]))} : cinq sixièmes", ancre="north", coul=NAVY, police=LEG)
    elif q == 2:
        r, y = 0.62, 1.75
        for g in range(EX1_GALETTES):
            cx = 0.75 + 1.5 * g
            t.append(rf"\fill[otOrange!16] ({f2(cx)},{f2(y)}) circle ({f2(r)});")
            secteurs(t, cx, y, r, EX1_AMIS, [0], coul="otOrange!85", depart=0)
        etiq(t, 2.25, y - r - 0.12, r"un quart de chaque galette", ancre="north", coul="otMuted", police=PETIT)
        t.append(rf"\draw[otInk, line width=1pt, -{{Stealth[length=2.2mm]}}] (4.6,{f2(y)}) -- (5.35,{f2(y)});")
        cx = 6.35
        for k in range(EX1_GALETTES):
            a1, a2 = 90 * k, 90 * (k + 1)
            t.append(rf"\fill[otOrange!85] ({f2(cx)},{f2(y)}) -- ({f2(cx + r * cos(radians(a1)))},{f2(y + r * sin(radians(a1)))}) "
                     rf"arc[start angle={a1}, end angle={a2}, radius={f2(r)}] -- cycle;")
        t.append(rf"\draw[otInk, line width=1pt] ({f2(cx + r)},{f2(y)}) -- ({f2(cx)},{f2(y)}) -- ({f2(cx)},{f2(y - r)}) "
                 rf"arc[start angle=270, end angle=0, radius={f2(r)}];")
        t.append(rf"\draw[otInk!55, line width=0.5pt] ({f2(cx)},{f2(y)}) -- ({f2(cx)},{f2(y + r)}) ({f2(cx)},{f2(y)}) -- ({f2(cx - r)},{f2(y)});")
        t.append(rf"\draw[otMuted, line width=0.7pt, dash pattern=on 2pt off 2pt] ({f2(cx)},{f2(y - r)}) arc[start angle=270, end angle=360, radius={f2(r)}];")
        etiq(t, cx, y - r - 0.12, rf"\begin{{tabular}}{{@{{}}c@{{}}}}la part d’un ami :\\$3$ quarts $=$ {fm(F(EX1_GALETTES, EX1_AMIS))} de galette\end{{tabular}}", ancre="north", coul=VERT, police=PETIT)
        etiq(t, 3.55, -0.15, rf"${EX1_GALETTES} \div {EX1_AMIS} = 0{{,}}75$", ancre="north", coul=NAVY, police=LEG)
    elif q in (3, 4):
        y = 1.0 if q == 3 else 1.15
        demi_droite(t, AX, y, AU, EX1_DEN, EX1_MAX)
        if q == 3:
            accolade_haut(t, AX, AX + AU / EX1_DEN, y + 0.18, fm(F(1, EX1_DEN)), coul="otMuted")
            for nom, v, coul in (("A", EX1_A, NAVY), ("B", EX1_B, NAVY), ("C", EX1_C, ORANGE + "!90!black")):
                point(t, x1(v), y, coul=coul)
                etiq(t, x1(v), y + 0.12, f"${nom}$", ancre="south", coul=coul)
                etiq(t, x1(v), y - 0.17, fm(v), ancre="north", coul=coul, police=PETIT)
        else:
            accolade_haut(t, AX, x1(2), y + 0.2, rf"$2 = {fr(10, 5)}$", coul=NAVY, police=TXT)
            accolade_haut(t, x1(2), x1(EX1_C), y + 0.2, fm(F(1, 5)), coul=ORANGE + "!90!black", police=TXT)
            point(t, x1(EX1_C), y, coul=ORANGE + "!90!black")
            etiq(t, x1(EX1_C), y - 0.17, "$C$", ancre="north", coul=ORANGE + "!90!black", police=PETIT)
            etiq(t, x1(1.5), 0.05, rf"${fr(11, 5)} = 2 + {fr(1, 5)}$ \quad donc \quad $2 < {fr(11, 5)} < 3$", ancre="north", coul="otInk", police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : tournoi de tennis de table
# ---------------------------------------------------------------------------
COUL2 = {"Jade": "otNavy!40", "Lina": "otRed!40", "Mia": "otOrange!55", "Zoé": "otGreen!50"}


def raquette(t, cx, cy, r=0.5):
    a = radians(-58)
    ux, uy = cos(a), sin(a)
    vx, vy = -uy, ux
    l, e = 0.62, 0.11
    x0, y0 = cx + (r - 0.08) * ux, cy + (r - 0.08) * uy
    pts = [(x0 + e * vx, y0 + e * vy), (x0 + l * ux + e * vx, y0 + l * uy + e * vy), (x0 + l * ux - e * vx, y0 + l * uy - e * vy), (x0 - e * vx, y0 - e * vy)]
    t.append(r"\filldraw[fill=otOrange!55, draw=otOrange!70!black, line width=0.6pt] " + " -- ".join(f"({f2(x)},{f2(y)})" for x, y in pts) + " -- cycle;")
    t.append(rf"\filldraw[fill=otRed!75, draw=otRed!80!black, line width=0.8pt] ({f2(cx)},{f2(cy)}) circle ({f2(r)});")
    t.append(rf"\filldraw[fill=white, draw=otMuted, line width=0.6pt] ({f2(cx + 0.42)},{f2(cy + 0.62)}) circle (0.1);")


def ex2_enonce():
    t = debut()
    l0, l, h, yh = 1.85, 2.6, 0.62, 3.2
    cellule(t, 0, yh - h, l0, h, "Joueuse", fond="otNavy!8", police=r"\otRegular\bfseries\fontsize{9.5}{11}\selectfont")
    cellule(t, l0, yh - h, l, h, "Matchs gagnés", fond="otNavy!8", police=r"\otRegular\bfseries\fontsize{9.5}{11}\selectfont")
    cellule(t, l0 + l, yh - h, l, h, "Matchs joués", fond="otNavy!8", police=r"\otRegular\bfseries\fontsize{9.5}{11}\selectfont")
    for i, (nom, (g, j)) in enumerate(EX2.items()):
        y = yh - (i + 2) * h
        cellule(t, 0, y, l0, h, nom)
        cellule(t, l0, y, l, h, f"${g}$")
        cellule(t, l0 + l, y, l, h, f"${j}$")
    raquette(t, l0 + 2 * l + 0.75, 1.85, r=0.45)
    return fin(t)


def ex2_corrige(q):
    t = debut()
    if q == 1:
        L, h = 6.0, 0.55
        g, j = EX2["Jade"]
        bande(t, 1.0, 1.75, j, L / j, h, [COUL2["Jade"]] * g)
        bande(t, 1.0, 0.85, 3, L / 3, h, [COUL2["Jade"]] * 2)
        for k in (1, 2):
            t.append(rf"\draw[otNavy, line width=1.6pt] ({f2(1.0 + k * L / 3)},1.75) -- ({f2(1.0 + k * L / 3)},{f2(1.75 + h)});")
        t.append(rf"\draw[otRed, line width=0.9pt, dash pattern=on 3pt off 2pt] ({f2(1.0 + L * 2 / 3)},0.7) -- ({f2(1.0 + L * 2 / 3)},{f2(1.75 + h + 0.15)});")
        etiq(t, 0.85, 1.75 + h / 2, f"${fr(g, j)}$", ancre="east", coul=NAVY, police=TXT)
        etiq(t, 0.85, 0.85 + h / 2, f"${fr(2, 3)}$", ancre="east", coul=NAVY, police=TXT)
        etiq(t, 1.0 + L / 2, 0.62, rf"${fr(8, 12)} = {fr(r'8 \div 4', r'12 \div 4')} = {fr(2, 3)}$", ancre="north", coul="otInk", police=TXT)
    elif q == 2:
        lignes = (("Lina", (15, 24), (5, 8), r"$15 = 3 \times 5$ et $24 = 3 \times 8$"),
                  ("Zoé", (9, 12), (3, 4), r"$9 = 3 \times 3$ et $12 = 3 \times 4$"),
                  ("Mia", (5, 12), None, r"irréductible : $12$ n’est pas dans la table de $5$"))
        for i, (nom, (a, b), res, com) in enumerate(lignes):
            y = 4.9 - 2.2 * i if res else 0.95
            etiq(t, 0, y, nom, ancre="west", coul="otMuted", police=TXT)
            etiq(t, 1.55, y, f"${fr(a, b)}$", coul=NAVY, police=GRAND)
            if res:
                etiq(t, 3.35, y, f"${fr(*res)}$", coul=VERT, police=GRAND)
                etiq(t, 2.45, y, "$=$", coul="otInk", police=GRAND)
                for s in (1, -1):
                    ya = y + s * 0.42
                    t.append(rf"\draw[otOrange!90!black, line width=0.9pt, -{{Stealth[length=1.6mm]}}] (1.75,{f2(ya)}) .. controls (2.45,{f2(ya + s * 0.36)}) .. (3.15,{f2(ya)});")
                    etiq(t, 2.45, ya + s * 0.27, r"$\div\, 3$", ancre="south" if s > 0 else "north", coul=ORANGE + "!90!black", police=PETIT)
                etiq(t, 4.05, y, com, ancre="west", coul="otMuted", police=PETIT)
            else:
                etiq(t, 2.2, y, com, ancre="west", coul="otMuted", police=PETIT)
    elif q == 3:
        L, h = 6.0, 0.5
        for i, nom in enumerate(("Mia", "Jade", "Zoé")):
            g, j = EX2[nom]
            y = 2.3 - 0.8 * i
            bande(t, 1.0, y, j, L / j, h, [COUL2[nom]] * g)
            etiq(t, 0.85, y + h / 2, nom, ancre="east", coul="otInk", police=TXT)
            etiq(t, 1.0 + L + 0.15, y + h / 2, f"${fr(g, j)}$", ancre="west", coul="otInk", police=TXT)
        etiq(t, 1.0 + L / 2, 0.55, rf"${fr(5, 12)} < {fr(8, 12)} < {fr(9, 12)}$", ancre="north", coul=NAVY, police=TXT)
    elif q == 4:
        L, h = 5.76, 0.42
        classement = sorted(EX2, key=lambda n: -F(*EX2[n]))
        for i, nom in enumerate(classement):
            g, j = EX2[nom]
            k = 24 // j
            y = 3.0 - 0.78 * i
            bande(t, 1.15, y, 24, L / 24, h, [COUL2[nom]] * (g * k))
            etiq(t, 1.0, y + h / 2, rf"{i + 1}. {nom}", ancre="east", coul="otInk", police=TXT)
            texte = f"${fr(g, j)} = {fr(g * k, 24)}$" if k > 1 else f"${fr(g, j)}$"
            etiq(t, 1.15 + L + 0.12, y + h / 2, texte, ancre="west", coul="otInk", police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : descente en canoë
# ---------------------------------------------------------------------------
def riviere(t, xa, xb, y, e=0.9):
    n = 40
    haut = [(xa + (xb - xa) * k / n, y + e / 2 + 0.12 * sin(k / n * 6.6)) for k in range(n + 1)]
    bas = [(x, yy - e) for x, yy in haut]
    chemin = " -- ".join(f"({f2(x)},{f2(yy)})" for x, yy in haut + bas[::-1])
    t.append(rf"\fill[otSky!80!otNavy!12] {chemin} -- cycle;")
    for bord in (haut, bas):
        t.append(r"\draw[otNavy!45, line width=0.8pt] " + " -- ".join(f"({f2(x)},{f2(yy)})" for x, yy in bord) + ";")
    return haut, bas


def canoe(t, cx, cy):
    """Canoë vu de côté au milieu de la rivière, avec un pagayeur et sa pagaie."""
    t.append(rf"\filldraw[fill=otOrange!85, draw=otOrange!70!black, line width=0.6pt] ({f2(cx - 0.5)},{f2(cy + 0.02)}) .. controls ({f2(cx - 0.25)},{f2(cy - 0.16)}) and ({f2(cx + 0.25)},{f2(cy - 0.16)}) .. ({f2(cx + 0.5)},{f2(cy + 0.02)}) -- cycle;")
    t.append(rf"\draw[otNavy, line width=1.4pt] ({f2(cx)},{f2(cy + 0.0)}) -- ({f2(cx)},{f2(cy + 0.2)});")
    t.append(rf"\fill[otNavy] ({f2(cx)},{f2(cy + 0.27)}) circle (0.065);")
    t.append(rf"\draw[otInk!80, line width=0.9pt] ({f2(cx - 0.28)},{f2(cy + 0.3)}) -- ({f2(cx + 0.3)},{f2(cy - 0.18)});")


def drapeau(t, x, y, coul):
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x)},{f2(y)}) -- ({f2(x)},{f2(y + 0.62)});")
    t.append(rf"\fill[{coul}] ({f2(x)},{f2(y + 0.62)}) -- ({f2(x + 0.34)},{f2(y + 0.5)}) -- ({f2(x)},{f2(y + 0.38)}) -- cycle;")


def ile(t, cx, cy, rx=0.55, ry=0.3):
    t.append(rf"\fill[otSky!80!otNavy!12] ({f2(cx)},{f2(cy)}) ellipse ({f2(rx + 0.42)} and {f2(ry + 0.36)});")
    t.append(rf"\filldraw[fill=otGreen!45, draw=otGreenDark, line width=0.8pt] ({f2(cx)},{f2(cy)}) ellipse ({f2(rx)} and {f2(ry)});")
    t.append(rf"\draw[otNavy, line width=0.9pt, -{{Stealth[length=1.8mm]}}] ({f2(cx + rx + 0.2)},{f2(cy)}) arc[start angle=0, end angle=300, x radius={f2(rx + 0.2)}, y radius={f2(ry + 0.18)}];")


X3, L3 = 0.55, 7.2          # bandes du parcours : début, longueur


def ex3_enonce():
    t = debut()
    xa, xb, y = 0.35, 8.3, 2.35
    riviere(t, xa, xb, y)
    canoe(t, 1.45, y + 0.12 * sin((1.45 - xa) / (xb - xa) * 6.6))
    drapeau(t, 0.6, y + 0.6, "otGreenDark")
    drapeau(t, 8.0, y + 0.6, "otRed")
    etiq(t, 0.6, y + 1.28, "départ", ancre="south", coul="otMuted", police=PETIT)
    etiq(t, 8.0, y + 1.28, "arrivée", ancre="south", coul="otMuted", police=PETIT)
    t.append(rf"\draw[otMuted!70, line width=0.4pt] (0.6,{f2(y - 0.68)}) -- (0.6,1.15) (8.0,{f2(y - 0.68)}) -- (8.0,1.15);")
    t.append(r"\draw[cote] (0.6,1.3) -- (8.0,1.3) node[midway, coteTexte] {$24$ km};")
    etiq(t, 0.35, 0.72, rf"matin : les {fm(EX3_MATIN)} du parcours", ancre="north west", coul=NAVY, police=PETIT)
    etiq(t, 0.35, -0.12, r"après-midi : la moitié du parcours", ancre="north west", coul=VERT, police=PETIT)
    ile(t, 6.75, 0.25)
    etiq(t, 6.75, -0.45, rf"l’île : un tour $=$ {fm(EX3_TOUR)} km", ancre="north", coul="otMuted", police=PETIT)
    return fin(t)


def ex3_corrige(q):
    t = debut()
    if q in (1, 2):
        n, y, h = 8, 1.3, 0.6
        l = L3 / n
        m, a = int(EX3_MATIN * n), int(EX3_APM * n)
        if q == 1:
            bande(t, X3, y, n, l, h, ["otNavy!40"] * m + ["otGreen!50"] * a)
            accolade_haut(t, X3, X3 + m * l, y + h + 0.08, rf"matin : {fm(EX3_MATIN)}", coul=NAVY, police=PETIT)
            accolade_haut(t, X3 + m * l, X3 + (m + a) * l, y + h + 0.08, rf"après-midi : ${fr(1, 2)} = {fr(4, 8)}$", coul=VERT, police=PETIT)
            accolade_bas(t, X3, X3 + (m + a) * l, y - 0.08, rf"${fr(3, 8)} + {fr(4, 8)} = {fr(7, 8)}$ du parcours", coul="otInk", police=TXT)
        else:
            bande(t, X3, y, n, l, h, ["otMuted!35"] * (m + a) + ["otOrange!85"])
            accolade_haut(t, X3, X3 + (m + a) * l, y + h + 0.08, rf"fait dans la journée : {fm(F(7, 8))}", coul="otMuted", police=PETIT)
            accolade_haut(t, X3 + (m + a) * l, X3 + n * l, y + h + 0.08, rf"reste : {fm(F(1, 8))}", coul=ORANGE + "!90!black", police=PETIT)
            etiq(t, X3 + L3 / 2, y - 0.2, rf"${fr(8, 8)} - {fr(7, 8)} = {fr(1, 8)}$", ancre="north", coul="otInk", police=TXT)
    elif q == 3:
        y, h = 1.35, 0.55
        k = L3 / EX3_KM
        km_m, km_a = int(EX3_KM * EX3_MATIN), int(EX3_KM * EX3_APM)
        deux = r"\begin{{tabular}}{{@{{}}c@{{}}}}{}\\${}$ km\end{{tabular}}"
        segs = ((0, km_m, "otNavy!40", NAVY, deux.format("matin", km_m)), (km_m, km_m + km_a, "otGreen!50", VERT, deux.format("après-midi", km_a)),
                (km_m + km_a, EX3_KM, "otOrange!85", ORANGE + "!90!black", deux.format("reste", EX3_KM - km_m - km_a)))
        for a, b, fond, coul, texte in segs:
            t.append(rf"\filldraw[fill={fond}, draw=otInk!55, line width=0.5pt] ({f2(X3 + a * k)},{f2(y)}) rectangle ({f2(X3 + b * k)},{f2(y + h)});")
            accolade_haut(t, X3 + a * k, X3 + b * k, y + h + 0.08, texte, coul=coul, police=PETIT)
        for g in range(3, EX3_KM, 3):
            t.append(rf"\draw[otInk!55, line width=0.5pt] ({f2(X3 + g * k)},{f2(y)}) -- ({f2(X3 + g * k)},{f2(y + h)});")
        t.append(rf"\draw[otInk, line width=1pt] ({f2(X3)},{f2(y)}) rectangle ({f2(X3 + L3)},{f2(y + h)});")
        for g in range(0, EX3_KM + 1, 3):
            t.append(rf"\draw[otInk, line width=0.6pt] ({f2(X3 + g * k)},{f2(y)}) -- ({f2(X3 + g * k)},{f2(y - 0.1)});")
            etiq(t, X3 + g * k, y - 0.14, f"${g}$", ancre="north", coul="otMuted", police=PETIT)
        etiq(t, X3 + L3 + 0.25, y - 0.14, "km", ancre="north west", coul="otMuted", police=PETIT)
        etiq(t, X3 + L3 / 2, y - 0.62, rf"une part : $24 \div 8 = 3$ km \quad ; \quad $9 + 12 + 3 = 24$", ancre="north", coul="otInk", police=PETIT)
    elif q == 4:
        x0, y, u, den = 0.45, 0.95, 3.5, 8
        demi_droite(t, x0, y, u, den, 2)
        for i in range(EX3_TOURS):
            xa, xb = x0 + float(EX3_TOUR * i) * u, x0 + float(EX3_TOUR * (i + 1)) * u
            t.append(rf"\draw[otOrange!90!black, line width=1pt, -{{Stealth[length=1.8mm]}}] ({f2(xa)},{f2(y + 0.1)}) .. controls ({f2((xa + xb) / 2)},{f2(y + 1.0)}) .. ({f2(xb)},{f2(y + 0.1)});")
            etiq(t, (xa + xb) / 2, y + 0.84, fm(EX3_TOUR), ancre="south", coul=ORANGE + "!90!black", police=PETIT)
        xf = x0 + float(EX3_TOURS * EX3_TOUR) * u
        point(t, xf, y, coul=NAVY)
        etiq(t, xf, y - 0.17, fm(EX3_TOURS * EX3_TOUR), ancre="north", coul=NAVY, police=PETIT)
        accolade_bas(t, xf, x0 + 2 * u, y - 0.98, rf"il manque {fm(F(1, 8))} km", coul="otMuted", police=PETIT)
        etiq(t, x0 + 2 * u + 0.12, y + 0.22, rf"$2 = {fr(16, 8)}$", ancre="south", coul="otInk", police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : spectacle de fin d'année
# ---------------------------------------------------------------------------
COUL4 = {"chorale": "otNavy!40", "théâtre": "otGreen!50", "danse": "otOrange!60", "entracte": "otRed!45"}
X4, L4 = 0.6, 7.2


def douziemes():
    """Nombre de douzièmes de chaque partie, dans l'ordre chorale, théâtre, danse, entracte."""
    d = {n: int(q * 12) for n, q in EX4_PARTS.items()}
    d["entracte"] = 12 - sum(d.values())
    return d


def ex4_enonce():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (6.6,5.5);")
    t.append(r"\draw[otNavy!50, line width=0.6pt, rounded corners=4pt] (0.12,0.12) rectangle (6.48,5.38);")
    etiq(t, 3.3, 4.95, "Spectacle de fin d’année", coul=NAVY, police=r"\otRegular\bfseries\fontsize{12.5}{15}\selectfont")
    t.append(r"\draw[otOrange, line width=1.6pt] (2.4,4.52) -- (4.2,4.52);")
    lignes = ((r"durée totale : $2$ h", "otInk"), (rf"chorale : {fm(EX4_PARTS['chorale'])} de la durée", NAVY),
              (rf"théâtre : {fm(EX4_PARTS['théâtre'])} de la durée", VERT), (rf"danse : {fm(EX4_PARTS['danse'])} de la durée", ORANGE + "!80!black"),
              ("entracte : le reste du temps", ROUGE))
    y = 4.1
    for texte, coul in lignes:
        etiq(t, 0.55, y, texte, ancre="west", coul=coul, police=TXT)
        y -= 0.74
    etiq(t, 6.05, 0.45, r"début : $18$ h $30$", ancre="east", coul="otMuted", police=PETIT)
    # notes de musique
    for x, yy in ((5.2, 3.35), (5.75, 3.65)):
        t.append(rf"\fill[otNavy!70] ({f2(x)},{f2(yy)}) ellipse (0.11 and 0.08);")
        t.append(rf"\draw[otNavy!70, line width=0.9pt] ({f2(x + 0.1)},{f2(yy)}) -- ({f2(x + 0.1)},{f2(yy + 0.55)});")
    t.append(r"\draw[otNavy!70, line width=1.6pt] (5.3,3.9) -- (5.85,4.2);")
    return fin(t)


def ex4_corrige(q):
    t = debut()
    d = douziemes()
    l = L4 / 12
    if q == 1:
        y, h = 1.75, 0.6
        couleurs = [COUL4["chorale"]] * d["chorale"] + [COUL4["théâtre"]] * d["théâtre"] + [COUL4["danse"]] * d["danse"]
        bande(t, X4, y, 12, l, h, couleurs)
        k = 0
        for nom in ("chorale", "théâtre", "danse"):
            xa, xb = X4 + k * l, X4 + (k + d[nom]) * l
            etiq(t, (xa + xb) / 2, y + h + 0.1, nom, ancre="south", coul="otInk", police=PETIT)
            q_ = EX4_PARTS[nom]
            texte = f"${fr(d[nom], 12)}$" if q_.denominator == 12 else f"${fr(q_.numerator, q_.denominator)} = {fr(d[nom], 12)}$"
            etiq(t, (xa + xb) / 2, y - 0.12, texte, ancre="north", coul="otInk", police=PETIT)
            k += d[nom]
        accolade_bas(t, X4, X4 + 11 * l, y - 0.95, rf"${fr(4, 12)} + {fr(5, 12)} + {fr(2, 12)} = {fr(11, 12)}$", coul=NAVY, police=TXT)
    elif q == 2:
        y, h = 2.6, 0.55
        bande(t, X4, y, 12, l, h, ["otMuted!30"] * 11 + [COUL4["entracte"]])
        etiq(t, X4 + L4, y + h + 0.1, rf"entracte : ${fr(12, 12)} - {fr(11, 12)} = {fr(1, 12)}$", ancre="south east", coul=ROUGE, police=PETIT)
        for i, (nom, n_, texte) in enumerate((("chorale", d["chorale"], rf"${fr(1, 3)} = {fr(4, 12)}$"), ("théâtre", d["théâtre"], f"${fr(5, 12)}$"))):
            yy = 1.35 - 0.85 * i
            bande(t, X4 + 1.05, yy, n_, l, h, [COUL4[nom]] * n_)
            etiq(t, X4 + 0.95, yy + h / 2, nom, ancre="east", coul="otInk", police=PETIT)
            etiq(t, X4 + 1.05 + n_ * l + 0.12, yy + h / 2, texte, ancre="west", coul="otInk", police=PETIT)
        t.append(rf"\draw[otMuted, line width=0.7pt, dash pattern=on 2pt off 2pt] ({f2(X4 + 1.05 + 4 * l)},0.35) -- ({f2(X4 + 1.05 + 4 * l)},{f2(1.35 + h + 0.12)});")
    elif q == 3:
        y, h = 1.35, 0.6
        couleurs = []
        for nom in ("chorale", "théâtre", "danse", "entracte"):
            couleurs += [COUL4[nom]] * d[nom]
        bande(t, X4, y, 12, l, h, couleurs)
        k = 0
        for nom in ("chorale", "théâtre", "danse", "entracte"):
            xa, xb = X4 + k * l, X4 + (k + d[nom]) * l
            mn = d[nom] * EX4_DUREE // 12
            if nom == "entracte":
                etiq(t, xb + 0.06, y + h + 0.1, rf"\begin{{tabular}}{{@{{}}c@{{}}}}{nom}\\${mn}$ min\end{{tabular}}", ancre="south west", coul="otInk", police=PETIT, extra=", xshift=-14pt")
            else:
                etiq(t, (xa + xb) / 2, y + h + 0.1, rf"\begin{{tabular}}{{@{{}}c@{{}}}}{nom}\\${mn}$ min\end{{tabular}}", ancre="south", coul="otInk", police=PETIT)
            k += d[nom]
        for g in (0, 40, 90, 110, 120):
            x = X4 + g / EX4_DUREE * L4
            etiq(t, x, y - 0.1, f"${g}$", ancre="north", coul="otMuted", police=PETIT)
        etiq(t, X4 + L4 + 0.3, y - 0.1, "min", ancre="north west", coul="otMuted", police=PETIT)
        etiq(t, X4 + L4 / 2, y - 0.6, rf"une part : $120 \div 12 = 10$ min \quad ; \quad $40 + 50 + 20 + 10 = 120$", ancre="north", coul="otInk", police=PETIT)
    elif q == 4:
        y, h, k = 1.55, 0.55, 0.065
        x0 = 0.55
        m = 0
        bords = [0]
        for nom in EX4_ORDRE:
            mn = d[nom] * EX4_DUREE // 12
            t.append(rf"\filldraw[fill={COUL4[nom]}, draw=otInk!55, line width=0.5pt] ({f2(x0 + m * k)},{f2(y)}) rectangle ({f2(x0 + (m + mn) * k)},{f2(y + h)});")
            if nom == "entracte":
                etiq(t, x0 + (m + mn / 2) * k, y + h + 0.55, nom, ancre="south", coul="otInk", police=PETIT)
                t.append(rf"\draw[otMuted, line width=0.5pt] ({f2(x0 + (m + mn / 2) * k)},{f2(y + h + 0.06)}) -- ({f2(x0 + (m + mn / 2) * k)},{f2(y + h + 0.52)});")
            else:
                etiq(t, x0 + (m + mn / 2) * k, y + h + 0.1, nom, ancre="south", coul="otInk", police=PETIT)
            m += mn
            bords.append(m)
        t.append(rf"\draw[otInk, line width=1pt] ({f2(x0)},{f2(y)}) rectangle ({f2(x0 + m * k)},{f2(y + h)});")
        h0, m0 = EX4_DEBUT
        for i, b in enumerate(bords):
            hh, mm = divmod(h0 * 60 + m0 + b, 60)
            x = x0 + b * k
            bas = i in (1, 3)
            yl = y - (0.62 if bas else 0.12)
            if bas:
                t.append(rf"\draw[otMuted, line width=0.5pt] ({f2(x)},{f2(y - 0.04)}) -- ({f2(x)},{f2(yl + 0.02)});")
            else:
                t.append(rf"\draw[otInk, line width=0.7pt] ({f2(x)},{f2(y)}) -- ({f2(x)},{f2(y - 0.1)});")
            etiq(t, x, yl, rf"${hh}$ h ${mm:02d}$", ancre="north", coul=NAVY, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Fractions};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 6e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Lire et placer une fraction", "Simplifier et comparer", "Additionner des fractions", "Synthèse : un spectacle"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    secteurs(t, 7.45, 3.05, 0.85, 4, range(3), coul="otOrange!80", depart=90)
    etiq(t, 7.45, 1.95, f"${fr(3, 4)}$", ancre="north", coul=NAVY, police=r"\otRegular\fontsize{14}{17}\selectfont")
    return fin(t)


FIGURES = {
    "rectangle-et-disque-colories-demi-droite-graduee": ex1_enonce(),
    "trois-huitiemes-du-rectangle-cinq-sixiemes-du-disque": ex1_corrige(1),
    "trois-galettes-partagees-entre-quatre-amis-trois-quarts": ex1_corrige(2),
    "demi-droite-en-cinquiemes-points-a-b-et-c": ex1_corrige(3),
    "onze-cinquiemes-egal-deux-plus-un-cinquieme": ex1_corrige(4),
    "resultats-du-tournoi-de-tennis-de-table": ex2_enonce(),
    "huit-douziemes-egal-deux-tiers-deux-bandes": ex2_corrige(1),
    "simplifier-15-24-en-5-8-et-9-12-en-3-4": ex2_corrige(2),
    "cinq-huit-et-neuf-douziemes-mia-jade-zoe": ex2_corrige(3),
    "classement-en-vingt-quatriemes-zoe-jade-lina-mia": ex2_corrige(4),
    "descente-de-la-riviere-en-canoe-24-km": ex3_enonce(),
    "trois-huitiemes-plus-un-demi-egal-sept-huitiemes": ex3_corrige(1),
    "il-reste-un-huitieme-du-parcours": ex3_corrige(2),
    "parcours-de-24-km-9-km-12-km-et-3-km": ex3_corrige(3),
    "trois-tours-de-5-8-km-egal-15-8-km": ex3_corrige(4),
    "programme-du-spectacle-de-fin-d-annee": ex4_enonce(),
    "chorale-theatre-et-danse-11-douziemes": ex4_corrige(1),
    "entracte-1-douzieme-theatre-plus-long-que-chorale": ex4_corrige(2),
    "durees-en-minutes-40-50-20-et-10": ex4_corrige(3),
    "horaires-du-spectacle-de-18-h-30-a-20-h-30": ex4_corrige(4),
    "carte-exercices-fractions-6e": carte(),
}
