# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les nombres décimaux : CM1 ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/nombres-decimaux-cm1 --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
dessins sont fidèles aux données ci-dessous : jetons dessinés un à un, chiffres
du tableau de numération recalculés, droites graduées à l'échelle (un point à
42,38 est à 38 centièmes de 42), repères de l'aquarium à l'échelle.
../verifier.py relit ces données et les compare à la page.

La page a 3 exercices : ex1_* (écrire les nombres décimaux : jeu du banquier),
ex2_* (comparer, ranger, arrondir : 50 m nage libre) et ex3_* (synthèse :
l'aquarium de la classe).
"""
from fractions import Fraction as F

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
GROS = r"\otRegular\fontsize{12}{14}\selectfont"
FLECHE = "-{Stealth[length=2.2mm]}"


def D(s):
    return F(s.replace(",", "."))


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1 = (("Romy", 3, 4, 6), ("Max", 5, 0, 8), ("Sacha", 0, 34, 0))   # jetons rouges (1), bleus (1/10), verts (1/100)
EX2 = (("Nora", D("42,7")), ("Elio", D("42,38")), ("Anna", D("41,9")), ("Timéo", D("42,06")))   # secondes
EX3_PLEIN, EX3_BROC, EX3_BASSINE, EX3_RESTE = 12, D("2,47"), D("4,9"), D("11,68")             # litres

NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange!90!black", "otRed"
JETON = {"rouge": ("otRed!65", "otRed"), "bleu": ("otNavy!55", "otNavy"), "vert": ("otGreenDark!50", "otGreenDark")}
ENTETE = {"unités": "otRed!18", "dixièmes": "otNavy!14", "centièmes": "otGreenDark!16", "dizaines": "otMuted!14"}
EAU = "otNavy!12"


def f2(x):
    return f"{float(x):.3f}"


def fr(a, b):
    return rf"\dfrac{{{a}}}{{{b}}}"


def tt(q, n=None):
    """Écriture décimale (virgule) de q ; n chiffres après la virgule si demandé."""
    q = F(q)
    e, r = divmod(q.numerator, q.denominator)
    s = ""
    while r and len(s) < 4:
        r *= 10
        c, r = divmod(r, q.denominator)
        s += str(c)
    if n is not None:
        s = (s + "0" * n)[:n]
    return str(e) + ("," + s if s else "")


def lx(q, n=None):
    return tt(q, n).replace(",", "{,}")


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt] at ({f2(x)},{f2(y)}) {{{texte}}};")


def deux_lignes(a, b):
    return rf"\begin{{tabular}}{{@{{}}c@{{}}}}{a}\\{b}\end{{tabular}}"


def accolade_bas(t, xa, xb, y, texte, coul="otMuted", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(xb)},{f2(y)}) -- ({f2(xa)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y - 0.2, texte, ancre="north", coul=coul, police=police)


def accolade_droite(t, x, ya, yb, texte, coul="otMuted", police=TXT):
    """Accolade verticale de ya (bas) à yb (haut), pointe vers la droite, texte à droite."""
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(x)},{f2(yb)}) -- ({f2(x)},{f2(ya)});")
    etiq(t, x + 0.22, (ya + yb) / 2, texte, ancre="west", coul=coul, police=police)


def point(t, x, y, coul=NAVY, r=0.075):
    t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle ({f2(r)});")


def saut(t, xa, xb, y, h, texte, coul=VERT):
    t.append(rf"\draw[{coul}, line width=1.1pt, {FLECHE}] ({f2(xa)},{f2(y)}) .. controls ({f2(xa)},{f2(y + h)}) and ({f2(xb)},{f2(y + h)}) .. ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y + 0.75 * h, texte, ancre="south", coul=coul, police=TXT)


def jeton(t, x, y, couleur, r=0.14):
    fond, bord = JETON[couleur]
    t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.6pt] ({f2(x)},{f2(y)}) circle ({f2(r)});")


def cellule(t, x, y, l, h, texte="", fond="white", coul="otInk", police=GROS):
    t.append(rf"\filldraw[fill={fond}, draw=otInk!55, line width=0.6pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + l)},{f2(y + h)});")
    if texte:
        etiq(t, x + l / 2, y + h / 2, texte, coul=coul, police=police)


def virgule(t, x, ybas, yhaut):
    """La virgule : trait rouge sur la séparation des unités et des dixièmes."""
    t.append(rf"\draw[otRed, line width=1.8pt] ({f2(x)},{f2(ybas)}) -- ({f2(x)},{f2(yhaut)});")


def chiffres(q, rangs):
    """Chiffres de q pour les rangs donnés (1 = dizaines, 0 = unités, -1 = dixièmes, -2 = centièmes)."""
    c = int(F(q) * 100)
    return [str(c // 10 ** (r + 2) % 10) for r in rangs]


# ---------------------------------------------------------------------------
# Exercice 1 : le jeu du banquier
# ---------------------------------------------------------------------------
PAS = 0.36


def rangee(t, x, y, n, couleur, par_ligne=17):
    """n jetons d'une couleur, en lignes de par_ligne ; renvoie l'abscisse après le dernier."""
    for k in range(n):
        jeton(t, x + (k % par_ligne) * PAS, y - (k // par_ligne) * PAS, couleur)
    return x + min(n, par_ligne) * PAS


def ex1_enonce():
    t = debut()
    for k, (couleur, val) in enumerate((("rouge", "$1$"), ("bleu", f"${fr(1, 10)}$"), ("vert", f"${fr(1, 100)}$"))):
        x = 2.2 + 1.7 * k
        jeton(t, x, 4.35, couleur)
        etiq(t, x + 0.22, 4.35, val, ancre="west", coul="otInk", police=TXT)
    etiq(t, 0.3, 4.35, "valeurs :", ancre="west", coul="otMuted", police=TXT)
    for (nom, r, b, v), y in zip(EX1, (3.3, 2.5, 1.7)):
        etiq(t, 0.3, y, nom, ancre="west", coul="otInk", police=GRAS)
        x = 1.8
        for n, couleur in ((r, "rouge"), (b, "bleu"), (v, "vert")):
            if n:
                x = rangee(t, x, y, n, couleur) + 0.15
    return fin(t)


COLS1 = ("unités", "dixièmes", "centièmes")


def tableau_jetons(t, nom, x0, y0, lc=1.75, hc=0.6, zero=None):
    """Tableau de numération unités / dixièmes / centièmes rempli avec les jetons de nom."""
    _, r, b, v = [e for e in EX1 if e[0] == nom][0]
    for j, col in enumerate(COLS1):
        cellule(t, x0 + j * lc, y0 + hc, lc, hc, col, fond=ENTETE[col], police=PETIT)
    for j, n in enumerate((r, b, v)):
        cellule(t, x0 + j * lc, y0, lc, hc, f"${n}$", fond="otOrange!25" if zero == j else "white")
    virgule(t, x0 + lc, y0 - 0.08, y0 + hc + 0.08)
    return r + F(b, 10) + F(v, 100)


def ex1_corrige(q):
    t = debut()
    if q == 1:
        val = tableau_jetons(t, "Romy", 0.4, 1.2)
        etiq(t, 0.4 + 2.625, 0.95, rf"${lx(val)} = {fr(int(val * 100), 100)}$", ancre="north", coul="otInk", police=TXT)
    elif q == 2:
        val = tableau_jetons(t, "Max", 0.4, 1.2, zero=1)
        etiq(t, 0.4 + 2.625, 0.95, f"${lx(val)}$", ancre="north", coul="otInk", police=TXT)
        etiq(t, 0.4 + 2.625, 2.55, "le $0$ garde la place des dixièmes", ancre="south", coul=ORANGE, police=TXT)
    else:
        _, _, b, _ = EX1[2]
        paquets, reste = divmod(b, 10)
        etiq(t, 0.2, 3.0 - PAS / 2, "avant", ancre="west", coul="otMuted", police=TXT)
        etiq(t, 0.2, 1.5, "après", ancre="west", coul="otMuted", police=TXT)
        for p in range(paquets):
            x0 = 1.45 + 2.0 * p
            for k in range(10):
                jeton(t, x0 + (k % 5) * PAS, 3.0 - (k // 5) * PAS, "bleu")
            t.append(rf"\draw[otNavy, line width=0.8pt, dashed, rounded corners=4pt] ({f2(x0 - 0.22)},{f2(3.0 - PAS - 0.22)}) rectangle ({f2(x0 + 4 * PAS + 0.22)},{f2(3.0 + 0.22)});")
            xc = x0 + 2 * PAS
            t.append(rf"\draw[otInk, line width=0.9pt, {FLECHE}] ({f2(xc)},{f2(3.0 - PAS - 0.32)}) -- ({f2(xc)},{f2(1.75)});")
            jeton(t, xc, 1.5, "rouge")
        x0 = 1.45 + 2.0 * paquets
        for k in range(reste):
            jeton(t, x0 + (k % 2) * PAS, 3.0 - (k // 2) * PAS, "bleu")
            jeton(t, x0 + (k % 2) * PAS, 1.5 + PAS / 2 - (k // 2) * PAS, "bleu")
        xr = x0 + PAS / 2
        t.append(rf"\draw[otNavy, line width=0.8pt, dash pattern=on 2pt off 1.5pt, {FLECHE}] ({f2(xr)},{f2(3.0 - PAS - 0.22)}) -- ({f2(xr)},{f2(1.5 + PAS / 2 + 0.22)});")
        etiq(t, 1.45 + 2 * PAS, 3.45, r"$10$ bleus", ancre="south", coul=NAVY, police=PETIT)
        etiq(t, 1.45 + 2 * PAS + 0.2, 1.5, r"$1$ rouge", ancre="west", coul=ROUGE, police=PETIT)
        etiq(t, 0.2, 0.75, rf"${fr(b, 10)} = {paquets} + {fr(reste, 10)} = {lx(F(b, 10))}$", ancre="west", coul="otInk", police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : le 50 mètres nage libre
# ---------------------------------------------------------------------------
def ex2_enonce():
    t = debut()
    xa, xb, hl = 0.3, 7.9, 0.7
    n = len(EX2)
    y0 = 0.4
    t.append(rf"\filldraw[fill={EAU}, draw=otNavy, line width=1.2pt] ({f2(xa)},{f2(y0)}) rectangle ({f2(xb)},{f2(y0 + n * hl)});")
    for k in range(1, n):
        t.append(rf"\draw[otNavy!60, line width=0.8pt, dash pattern=on 3pt off 2pt] ({f2(xa)},{f2(y0 + k * hl)}) -- ({f2(xb)},{f2(y0 + k * hl)});")
    for k, (nom, v) in enumerate(EX2):
        y = y0 + (n - 0.5 - k) * hl
        etiq(t, xa + 0.2, y, nom, ancre="west", coul="otInk", police=GRAS)
        etiq(t, xb - 0.2, y, f"${lx(v)}$ s", ancre="east", coul=NAVY, police=TXT)
    ytop = y0 + n * hl
    t.append(rf"\draw[otMuted, line width=0.8pt, {FLECHE}] ({f2(xa)},{f2(ytop + 0.3)}) -- ({f2(xb)},{f2(ytop + 0.3)});")
    etiq(t, (xa + xb) / 2, ytop + 0.38, r"$50$ m", ancre="south", coul="otMuted", police=TXT)
    etiq(t, xa, ytop + 0.38, "départ", ancre="south west", coul="otMuted", police=PETIT)
    etiq(t, xb, ytop + 0.38, "arrivée", ancre="south east", coul="otMuted", police=PETIT)
    return fin(t)


COLS2 = ("dizaines", "unités", "dixièmes", "centièmes")


def ex2_corrige(q):
    t = debut()
    temps = dict(EX2)
    ordre = sorted(EX2, key=lambda z: z[1])
    if q == 1:
        x0, lc, hc, y0 = 1.3, 1.62, 0.6, 0.9
        for j, col in enumerate(COLS2):
            cellule(t, x0 + j * lc, y0 + 2 * hc, lc, hc, col, fond="otOrange!25" if col == "dixièmes" else ENTETE[col], police=PETIT)
        for i, nom in enumerate(("Nora", "Elio")):
            y = y0 + (1 - i) * hc
            etiq(t, x0 - 0.15, y + hc / 2, nom, ancre="east", coul="otInk", police=GRAS)
            v = temps[nom]
            ch = chiffres(v, (1, 0, -1, -2))
            ajoute = len(tt(v).split(",")[1]) < 2
            for j, c in enumerate(ch):
                gris = ajoute and j == 3
                cellule(t, x0 + j * lc, y, lc, hc, f"${c}$", fond="otOrange!25" if j == 2 else "white", coul="otMuted" if gris else "otInk")
        virgule(t, x0 + 2 * lc, y0 - 0.08, y0 + 2 * hc + 0.04)
        etiq(t, x0 + 2 * lc, y0 - 0.25, rf"${lx(temps['Elio'])} < {lx(temps['Nora'])}$", ancre="north", coul=VERT, police=TXT)
    elif q == 2:
        sol = 1.1
        marches = ((1, 0.6, 1.0), (0, 2.2, 1.4), (2, 3.8, 0.7))     # (rang dans ordre, x gauche, hauteur)
        for rang, x, h in marches:
            nom, v = ordre[rang]
            t.append(rf"\filldraw[fill=otNavy!14, draw=otNavy, line width=0.8pt] ({f2(x)},{f2(sol)}) rectangle ({f2(x + 1.6)},{f2(sol + h)});")
            etiq(t, x + 0.8, sol + h / 2, f"${rang + 1}$", coul=NAVY, police=GROS)
            etiq(t, x + 0.8, sol + h + 0.08, deux_lignes(nom, f"${lx(v)}$ s"), ancre="south", coul="otInk", police=TXT)
        t.append(rf"\draw[otInk, line width=0.8pt] (0.300,{f2(sol)}) -- (7.900,{f2(sol)});")
        nom, v = ordre[3]
        etiq(t, 6.6, sol + 0.08, deux_lignes(nom, f"${lx(v)}$ s"), ancre="south", coul="otMuted", police=TXT)
        etiq(t, 0.3, 0.55, "$" + " < ".join(lx(v) for _, v in ordre) + "$", ancre="west", coul="otInk", police=TXT)
    else:
        X0, U, Y = 0.5, 3.6, 1.6
        a, b = 41, 43
        X = lambda v: X0 + float(v - a) * U  # noqa: E731
        t.append(rf"\draw[otInk, line width=0.9pt, {FLECHE}] ({f2(X(a))},{f2(Y)}) -- ({f2(X(b) + 0.4)},{f2(Y)});")
        for k in range((b - a) * 10 + 1):
            v = a + F(k, 10)
            grand = k % 10 == 0
            h = 0.14 if grand else 0.07
            t.append(rf"\draw[otInk, line width={'0.9' if grand else '0.5'}pt] ({f2(X(v))},{f2(Y - h)}) -- ({f2(X(v))},{f2(Y + h)});")
            if grand:
                etiq(t, X(v), Y - 0.19, f"${v}$", ancre="north", coul="otInk", police=TXT)
        for m in (D("41,5"), D("42,5")):
            t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 2pt] ({f2(X(m))},{f2(Y - 0.55)}) -- ({f2(X(m))},{f2(Y + 0.4)});")
        accolade_bas(t, X(D("41,5")), X(D("42,5")), Y - 0.62, deux_lignes("plus près", "de $42$"), coul=NAVY, police=TXT)
        accolade_bas(t, X(D("42,5")), X(b), Y - 0.62, deux_lignes("plus près", "de $43$"), coul=ORANGE, police=TXT)
        for k, (nom, v) in enumerate(ordre):
            coul = NAVY if v < D("42,5") else ORANGE
            point(t, X(v), Y, coul=coul)
            haut = 0.25 if k % 2 == 0 else 1.05
            if k % 2:
                t.append(rf"\draw[{coul}, line width=0.5pt, dash pattern=on 1pt off 1.5pt] ({f2(X(v))},{f2(Y + 0.12)}) -- ({f2(X(v))},{f2(Y + haut - 0.02)});")
            etiq(t, X(v), Y + haut, deux_lignes(nom, f"${lx(v)}$"), ancre="south", coul=coul, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : l'aquarium
# ---------------------------------------------------------------------------
def broc(t, x, y):
    """Broc : corps plus large en bas, bec verseur en haut à gauche, anse à droite."""
    t.append(rf"\filldraw[fill=otOrange!35, draw=otOrange!90!black, line width=0.8pt] ({f2(x + 0.1)},{f2(y)}) -- ({f2(x + 0.85)},{f2(y)}) -- ({f2(x + 0.75)},{f2(y + 0.85)}) "
             rf"-- ({f2(x + 0.8)},{f2(y + 1.1)}) -- ({f2(x - 0.05)},{f2(y + 1.15)}) -- ({f2(x + 0.2)},{f2(y + 0.85)}) -- cycle;")
    t.append(rf"\draw[otOrange!90!black, line width=1.4pt] ({f2(x + 0.77)},{f2(y + 0.95)}) .. controls ({f2(x + 1.25)},{f2(y + 0.95)}) and ({f2(x + 1.25)},{f2(y + 0.3)}) .. ({f2(x + 0.82)},{f2(y + 0.25)});")


def bassine(t, x, y):
    """Bassine : large et basse, rebord épais, deux oreilles."""
    t.append(rf"\filldraw[fill=otGreenDark!35, draw=otGreenDark, line width=0.8pt] ({f2(x)},{f2(y + 0.6)}) -- ({f2(x + 1.5)},{f2(y + 0.6)}) -- ({f2(x + 1.3)},{f2(y)}) -- ({f2(x + 0.2)},{f2(y)}) -- cycle;")
    t.append(rf"\draw[otGreenDark, line width=2.2pt] ({f2(x - 0.08)},{f2(y + 0.6)}) -- ({f2(x + 1.58)},{f2(y + 0.6)});")
    for xo in (x - 0.08, x + 1.58):
        t.append(rf"\draw[otGreenDark, line width=1.2pt] ({f2(xo)},{f2(y + 0.6)}) -- ({f2(xo + (-0.14 if xo < x else 0.14))},{f2(y + 0.72)});")


def ex3_enonce():
    t = debut()
    xa, xb, ya, yb = 0.4, 3.9, 0.9, 3.1
    t.append(rf"\filldraw[fill=otOrange!20, draw=otOrange!60, line width=0.6pt] ({f2(xa)},{f2(ya)}) rectangle ({f2(xb)},{f2(ya + 0.2)});")
    t.append(rf"\draw[otNavy, line width=1.4pt] ({f2(xa)},{f2(yb + 0.15)}) -- ({f2(xa)},{f2(ya)}) -- ({f2(xb)},{f2(ya)}) -- ({f2(xb)},{f2(yb + 0.15)});")
    t.append(rf"\draw[otNavy!60, line width=0.8pt, dash pattern=on 3pt off 2pt] ({f2(xa)},{f2(yb)}) -- ({f2(xb)},{f2(yb)});")
    etiq(t, (xa + xb) / 2, yb - 0.1, rf"plein : ${EX3_PLEIN}$ L", ancre="north", coul=NAVY, police=TXT)
    etiq(t, (xa + xb) / 2, ya - 0.15, "l’aquarium", ancre="north", coul="otInk", police=GRAS)
    broc(t, 4.65, 1.1)
    etiq(t, 5.1, 0.95, deux_lignes("broc", rf"${lx(EX3_BROC)}$ L"), ancre="north", coul=ORANGE, police=TXT)
    bassine(t, 6.35, 1.1)
    etiq(t, 7.1, 0.95, deux_lignes("bassine", rf"${lx(EX3_BASSINE)}$ L"), ancre="north", coul=VERT, police=TXT)
    return fin(t)


COLS3 = ("unités", "dixièmes", "centièmes")


def ex3_corrige(q):
    t = debut()
    verse = EX3_BROC + EX3_BASSINE
    if q == 1:
        x0, lc, hl = 1.0, 1.75, 0.62
        ytete = 3.3
        for j, col in enumerate(COLS3):
            cellule(t, x0 + j * lc, ytete, lc, 0.5, col, fond=ENTETE[col], police=PETIT)
        lignes = ((EX3_BROC, None), (EX3_BASSINE, "+"), (verse, None))
        ys = (ytete - 0.55, ytete - 0.55 - hl, ytete - 0.55 - 2 * hl - 0.2)
        for (v, signe), y in zip(lignes, ys):
            ch = chiffres(v, (0, -1, -2))
            ajoute = len(tt(v).split(",")[1]) < 2
            for j, c in enumerate(ch):
                etiq(t, x0 + (j + 0.5) * lc, y, f"${c}$", coul="otMuted" if ajoute and j == 2 else "otInk", police=GROS)
            etiq(t, x0 + lc, y - 0.12, "$,$", coul="otRed", police=GROS)
            if signe:
                etiq(t, x0 - 0.3, y, f"${signe}$", coul="otInk", police=GROS)
        yt = (ys[1] + ys[2]) / 2 + 0.03
        t.append(rf"\draw[otInk, line width=1.0pt] ({f2(x0 - 0.5)},{f2(yt)}) -- ({f2(x0 + 3 * lc)},{f2(yt)});")
        d_s, d_a = chiffres(EX3_BROC, (-1,))[0], chiffres(EX3_BASSINE, (-1,))[0]
        retenue = (int(d_s) + int(d_a)) // 10
        etiq(t, x0 + 0.5 * lc - 0.3, ys[0] + 0.28, f"${retenue}$", coul=ROUGE, police=PETIT)
        etiq(t, x0 + 1.5 * lc, ys[2] - 0.4, rf"dixièmes : ${d_s} + {d_a} = {int(d_s) + int(d_a)}$, on écrit ${(int(d_s) + int(d_a)) % 10}$ et on retient ${retenue}$",
             ancre="north", coul=ROUGE, police=PETIT)
    elif q == 2:
        X0, U, Y = 0.5, 1.3, 1.3
        a, b = 7, EX3_PLEIN
        X = lambda v: X0 + float(v - a) * U  # noqa: E731
        t.append(rf"\draw[otInk, line width=0.9pt, {FLECHE}] ({f2(X(a))},{f2(Y)}) -- ({f2(X(b) + 0.4)},{f2(Y)});")
        for k in range(10 * (b - a) + 1):
            v = a + F(k, 10)
            if k % 10 == 0:
                t.append(rf"\draw[otInk, line width=0.9pt] ({f2(X(v))},{f2(Y - 0.14)}) -- ({f2(X(v))},{f2(Y + 0.14)});")
                etiq(t, X(v), Y - 0.19, f"${v}$", ancre="north", coul="otInk", police=TXT)
            elif k < 10:
                t.append(rf"\draw[otInk, line width=0.5pt] ({f2(X(v))},{f2(Y - 0.07)}) -- ({f2(X(v))},{f2(Y + 0.07)});")
        e = int(verse) + 1
        point(t, X(verse), Y, coul=NAVY)
        etiq(t, X(verse), Y + 0.12, f"${lx(verse)}$", ancre="south", coul=NAVY, police=TXT)
        saut(t, X(verse) + 0.05, X(e), Y + 0.55, 0.7, f"$+{lx(e - verse)}$")
        saut(t, X(e), X(b), Y + 0.15, 1.3, f"$+{b - e}$")
        etiq(t, X0, 0.35, rf"${lx(e - verse)} + {b - e} = {lx(b - verse)}$", ancre="west", coul="otInk", police=TXT)
    else:
        x, ya, yb = 2.2, 0.6, 4.6                # repères de 11 L (ya) à 12 L (yb)
        Y = lambda v: ya + float(v - (EX3_PLEIN - 1)) * (yb - ya)  # noqa: E731
        t.append(rf"\filldraw[fill={EAU}, draw=none] (0.600,{f2(ya)}) rectangle ({f2(x)},{f2(Y(EX3_RESTE))});")
        t.append(rf"\draw[otNavy, line width=1.4pt] (0.600,{f2(ya)}) -- (0.600,{f2(yb + 0.3)});")
        t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x)},{f2(ya)}) -- ({f2(x)},{f2(yb)});")
        for k in range(11):
            v = EX3_PLEIN - 1 + F(k, 10)
            grand = k in (0, 5, 10)
            t.append(rf"\draw[otInk, line width={'0.9' if grand else '0.5'}pt] ({f2(x)},{f2(Y(v))}) -- ({f2(x + (0.3 if grand else 0.15))},{f2(Y(v))});")
            if grand:
                etiq(t, x + 0.38, Y(v), f"${lx(v)}$ L", ancre="west", coul="otInk", police=TXT)
        t.append(rf"\draw[otNavy, line width=1.0pt] (0.600,{f2(Y(EX3_RESTE))}) -- ({f2(x)},{f2(Y(EX3_RESTE))});")
        etiq(t, 1.4, Y(EX3_RESTE) - 0.12, rf"${lx(EX3_RESTE)}$ L", ancre="north", coul=NAVY, police=TXT)
        t.append(rf"\draw[otNavy!60, line width=0.8pt, dash pattern=on 3pt off 2pt] (0.600,{f2(yb)}) -- ({f2(x)},{f2(yb)});")
        etiq(t, 1.4, yb + 0.08, "plein", ancre="south", coul=NAVY, police=PETIT)
        ev = EX3_PLEIN - EX3_RESTE
        accolade_droite(t, x + 1.3, Y(EX3_RESTE), yb, rf"${lx(ev)}$ L évaporés", coul=ORANGE)
        dix = F(int(EX3_RESTE * 10) + 1, 10)
        etiq(t, x + 1.5, 1.6, rf"${lx(dix - EX3_RESTE)} + {lx(EX3_PLEIN - dix)} = {lx(ev)}$", ancre="west", coul="otInk", police=TXT)
        etiq(t, x + 1.5, 0.9, rf"${lx(ev)} < {lx(F(1, 2))}$ : moins d’un demi-litre", ancre="west", coul=VERT, police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Nombres décimaux};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · CM1};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Écrire les nombres décimaux", "Comparer, ranger et arrondir", "Synthèse : l’aquarium de la classe"]
    for k, th in enumerate(themes):
        y = 2.9 - 0.7 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    nom, r, b, v = EX1[0]
    x = 5.2
    for n, couleur in ((r, "rouge"), (b, "bleu"), (v, "vert")):
        for k in range(n):
            jeton(t, x + (k % 3) * 0.34, 4.0 - (k // 3) * 0.34, couleur)
        x += 1.15
    return fin(t)


FIGURES = {
    "jetons-de-romy-max-et-sacha": ex1_enonce(),
    "3-unites-4-dixiemes-6-centiemes-egal-3-46": ex1_corrige(1),
    "5-08-zero-au-rang-des-dixiemes": ex1_corrige(2),
    "34-dixiemes-3-echanges-egal-3-4": ex1_corrige(3),
    "temps-du-50-metres-nage-libre": ex2_enonce(),
    "comparer-42-7-et-42-38": ex2_corrige(1),
    "podium-du-50-metres-nage-libre": ex2_corrige(2),
    "arrondir-les-temps-a-la-seconde": ex2_corrige(3),
    "aquarium-broc-et-bassine": ex3_enonce(),
    "addition-posee-2-47-plus-4-9": ex3_corrige(1),
    "de-7-37-a-12-il-manque-4-63": ex3_corrige(2),
    "aquarium-11-68-litres-0-32-evapores": ex3_corrige(3),
    "carte-exercices-nombres-decimaux-cm1": carte(),
}
