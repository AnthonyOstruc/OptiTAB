# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les équations (4e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/equations-4e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
dessins sont fidèles aux données ci-dessous : balances chargées des masses de
l'énoncé, sauts sur les droites graduées à l'échelle, barres de prix et
figures géométriques à l'échelle. ../verifier.py relit ces données et les
compare à la page.

La page a 4 exercices : ex1_* (tester une solution, équations simples),
ex2_* (résoudre une équation du premier degré), ex3_* (mettre un problème en
équation) et ex4_* (synthèse : le triangle et le carré).
"""
from fractions import Fraction as F
from math import sqrt

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
EQ = r"\fontsize{11.5}{14}\selectfont"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_BALANCE = (3, 2, 14)            # 3 boîtes de x kg et 2 kg équilibrent 14 kg
EX1_TEST = ((3, 5, 1, 1), (-2, 4))  # 3x + 5 = x + 1, nombres testés −2 et 4
EX1_SIMPLES = ((7, 3), (-5, -2))    # x + 7 = 3 et x − 5 = −2
EX1_PRODUIT = ((5, -35), (3, 6))    # 5x = −35 et x / 3 = 6
EX2 = [
    [("7x - 4", "3x + 12"), ("4x - 4", "12"), ("4x", "16"), ("x", "4")],
    [("5 - 2x", "11"), ("-2x", "6"), ("x", "-3")],
    [("3(x - 2)", "x + 8"), ("3x - 6", "x + 8"), ("2x - 6", "8"), ("2x", "14"), ("x", "7")],
    [("2(3x + 1) - (x - 4)", "4x + 5"), ("6x + 2 - x + 4", "4x + 5"), ("5x + 6", "4x + 5"), ("x + 6", "5"), ("x", "-1")],
]
EX2_SOLUTIONS = (4, -3, 7, -1)
EX3_AGES = (3, 32)                  # Léa a 3 fois l'âge de Tom, total 32 ans
EX3_RECT = (5, 38)                  # longueur = largeur + 5, périmètre 38 cm
EX3_TARIFS = (9, 30, 6)             # A : 9 € la place ; B : 30 € puis 6 € la place
EX3_CONSECUTIFS = 84
EX4_TRI = (1, 2)                    # côté du triangle équilatéral : x + 2
EX4_CAR = (1, -1)                   # côté du carré : x − 1
EX4_TEST = 5
EX4_DOUBLE = F(14, 5)               # 3x + 6 = 2(4x − 4)


def f2(x):
    return f"{float(x):.3f}"


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT, fond=False):
    f = "fill=white, " if fond else ""
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, {f}inner sep=1.3pt] at ({f2(x)},{f2(y)}) {{{texte}}};")


def legende(t, x, y, lignes, police=LEG, pas=0.58):
    for coul, texte in lignes:
        t.append(rf"\node[anchor=north west, text={coul}, font={police}, inner sep=0pt] at ({f2(x)},{f2(y)}) {{{texte}}};")
        y -= 1.0 if r"\dfrac" in texte else pas
    return y


def dec(v):
    """Nombre écrit à la française pour LaTeX : 2,8 → 2{,}8."""
    v = F(v)
    if v.denominator == 1:
        return str(v.numerator)
    s = f"{float(v):.6f}".rstrip("0")
    return s.replace(".", "{,}")


# ---------------------------------------------------------------------------
# Balance de Roberval : plateaux au-dessus du fléau
# ---------------------------------------------------------------------------
BOITE, POIDS = "otNavy", "otOrange"


def balance(t, cx, by, gauche, droite, larg=5.6, plateau=None, fantomes=None):
    """gauche, droite : listes de ("x", None) pour une boîte ou ("p", masse) pour un poids.
    fantomes : indices (côté, k) des poids retirés des deux côtés, dessinés en pointillés."""
    fantomes = fantomes or set()
    t.append(rf"\fill[otMuted!35] ({f2(cx - 0.9)},{f2(by)}) -- ({f2(cx + 0.9)},{f2(by)}) -- ({f2(cx + 0.5)},{f2(by + 0.26)}) -- ({f2(cx - 0.5)},{f2(by + 0.26)}) -- cycle;")
    t.append(rf"\draw[otMuted, line width=2.2pt] ({f2(cx)},{f2(by + 0.26)}) -- ({f2(cx)},{f2(by + 1.15)});")
    t.append(rf"\draw[otInk!70, line width=2.4pt, line cap=round] ({f2(cx - larg / 2)},{f2(by + 1.15)}) -- ({f2(cx + larg / 2)},{f2(by + 1.15)});")
    t.append(rf"\fill[otInk!70] ({f2(cx)},{f2(by + 1.15)}) circle (0.09);")
    for cote, items in ((-1, gauche), (1, droite)):
        px = cx + cote * larg / 2
        largs = [0.62 if genre == "x" else 0.5 + 0.12 * len(str(m)) for genre, m in items]
        total = sum(largs) + 0.08 * (len(items) - 1)
        demi = plateau or max(1.0, total / 2 + 0.15)
        t.append(rf"\draw[otInk!70, line width=1.6pt] ({f2(px)},{f2(by + 1.15)}) -- ({f2(px)},{f2(by + 1.5)});")
        t.append(rf"\draw[otInk!70, line width=2.6pt, line cap=round] ({f2(px - demi)},{f2(by + 1.5)}) -- ({f2(px + demi)},{f2(by + 1.5)});")
        x = px - total / 2
        for k, ((genre, m), w) in enumerate(zip(items, largs)):
            y0 = by + 1.57
            if genre == "x":
                t.append(rf"\filldraw[fill={BOITE}!18, draw={BOITE}, line width=0.9pt, rounded corners=1.5pt] ({f2(x)},{f2(y0)}) rectangle ({f2(x + w)},{f2(y0 + 0.62)});")
                etiq(t, x + w / 2, y0 + 0.31, "$x$", coul=BOITE)
            elif (cote, k) in fantomes:
                t.append(rf"\draw[otMuted, line width=0.8pt, dash pattern=on 2pt off 1.5pt] ({f2(x)},{f2(y0)}) -- ({f2(x + w)},{f2(y0)}) -- ({f2(x + w - 0.08)},{f2(y0 + 0.5)}) -- ({f2(x + 0.08)},{f2(y0 + 0.5)}) -- cycle;")
                etiq(t, x + w / 2, y0 + 0.24, f"${m}$", coul="otMuted", police=TXT)
            else:
                t.append(rf"\filldraw[fill={POIDS}!22, draw={POIDS}!85!black, line width=0.9pt] ({f2(x)},{f2(y0)}) -- ({f2(x + w)},{f2(y0)}) -- ({f2(x + w - 0.08)},{f2(y0 + 0.5)}) -- ({f2(x + 0.08)},{f2(y0 + 0.5)}) -- cycle;")
                etiq(t, x + w / 2, y0 + 0.24, f"${m}$", coul="otOrange!75!black", police=TXT)
            x += w + 0.08


def droite_graduee(t, y, a, b, u, x0=0.3, pas=1, labels=None):
    """Droite graduée de a à b (unité u cm) ; renvoie la fonction abscisse → x en cm."""
    X = lambda v: x0 + (v - a) * u
    t.append(rf"\draw[otMuted, line width=0.8pt, -{{Stealth[length=2mm]}}] ({f2(X(a) - 0.2)},{f2(y)}) -- ({f2(X(b) + 0.35)},{f2(y)});")
    v = a
    while v <= b:
        t.append(rf"\draw[otMuted, line width=0.7pt] ({f2(X(v))},{f2(y - 0.09)}) -- ({f2(X(v))},{f2(y + 0.09)});")
        if labels is None or v in labels:
            etiq(t, X(v), y - 0.14, f"${v}$" if v >= 0 else f"$-{-v}$", ancre="north", coul="otMuted", police=PETIT)
        v += pas
    return X


def saut(t, X, y, v1, v2, texte, coul, haut=0.55, cote="above"):
    t.append(rf"\draw[{coul}, line width=1.1pt, -{{Stealth[length=2.2mm]}}] ({f2(X(v1))},{f2(y + 0.08)}) .. controls ({f2(X(v1))},{f2(y + haut)}) and ({f2(X(v2))},{f2(y + haut)}) .. ({f2(X(v2))},{f2(y + 0.08)});")
    if texte:
        etiq(t, (X(v1) + X(v2)) / 2, y + 0.75 * haut + 0.07, texte, ancre="south", coul=coul, police=PETIT)


def point(t, x, y, coul="otRed", r=0.07):
    t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle ({r});")


# ---------------------------------------------------------------------------
# Schéma des étapes d'une résolution : lignes alignées sur « = », opérations des deux côtés
# ---------------------------------------------------------------------------
def etapes(t, lignes, ops, xeg=3.6, y0=0.0, pas=1.0, coul_fin="otRed"):
    """lignes : [(gauche, droite)] en LaTeX, alignées sur « = » ; ops[k] : ce qu'on fait entre les lignes k et k + 1."""
    n = len(lignes)
    for k, (g, d) in enumerate(lignes):
        y = y0 - k * pas
        coul = coul_fin if k == n - 1 else "otInk"
        etiq(t, xeg - 0.16, y, f"${g}$", ancre="east", coul=coul, police=EQ)
        etiq(t, xeg, y, "$=$", coul=coul, police=EQ)
        etiq(t, xeg + 0.16, y, f"${d}$", ancre="west", coul=coul, police=EQ)
    for k, op in enumerate(ops):
        y = y0 - (k + 0.5) * pas
        etiq(t, xeg, y, rf"$\downarrow$ {op}", coul="otGreenDark", police=PETIT)
    return y0 - (n - 1) * pas


def cadre_verif(t, x, y, lignes, larg=6.6):
    h = 0.25 + 0.5 * len(lignes)
    t.append(rf"\filldraw[fill=otGreen!8, draw=otGreenDark, line width=0.7pt, rounded corners=3pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + larg)},{f2(y - h)});")
    for k, (coul, texte) in enumerate(lignes):
        etiq(t, x + 0.18, y - 0.37 - 0.5 * k, texte, ancre="west", coul=coul, police=TXT)


def ex1_enonce():
    n, p, m = EX1_BALANCE
    t = debut()
    balance(t, 3.9, 0, [("x", None)] * n + [("p", "1")] * p, [("p", f"{m}")], larg=5.0)
    etiq(t, 3.9, -0.3, "La balance est en équilibre.", ancre="north", coul="otInk", police=LEG)
    legende(t, 0.6, -0.95, [("otNavy", r"$x$ : masse d’une boîte, en kg"),
                            ("otOrange!75!black", r"les masses marquées sont en kg")])
    return fin(t)


def ex1_tester():
    (a, b, c, d), (v1, v2) = EX1_TEST
    t = debut()
    etiq(t, 0.2, 2.35, "Équation : $3x + 5 = x + 1$", ancre="west", coul="otInk", police=LEG)
    cg, cd = 3.35, 6.35
    etiq(t, cg, 1.75, "on calcule $3x + 5$", coul="otMuted", police=PETIT)
    etiq(t, cd, 1.75, "on calcule $x + 1$", coul="otMuted", police=PETIT)
    for k, v in enumerate((v1, v2)):
        y = 1.15 - 0.95 * k
        g, dr = a * v + b, c * v + d
        vv = f"({v})" if v < 0 else f"{v}"
        egal = g == dr
        coul = "otGreenDark" if egal else "otRed"
        t.append(rf"\filldraw[fill={'otGreen' if egal else 'otRed'}!7, draw={coul}, line width=0.7pt, rounded corners=3pt] (0.15,{f2(y + 0.36)}) rectangle (8.35,{f2(y - 0.36)});")
        etiq(t, 0.3, y, f"$x = {v}$", ancre="west", coul=coul, police=GRAS)
        etiq(t, cg, y, rf"$3 \times {vv} + 5 = {g}$", coul="otInk", police=TXT)
        etiq(t, cd, y, rf"${vv} + 1 = {dr}$", coul="otInk", police=TXT)
        etiq(t, 8.0, y, r"$=$" if egal else r"$\neq$", coul=coul, police=GRAS)
    legende(t, 0.2, -0.45, [("otGreenDark", r"$-2$ est solution : les deux membres valent $-1$"),
                            ("otRed", r"$4$ n’est pas solution : $17 \neq 5$")])
    return fin(t)


def ex1_simples():
    (a1, r1), (a2, r2) = EX1_SIMPLES
    s1, s2 = r1 - a1, r2 - a2
    t = debut()
    u = 0.54
    etiq(t, 0.1, 2.05, r"$x + 7 = 3$ : on avance de $7$ depuis $x$ et on arrive à $3$", ancre="west", coul="otInk", police=PETIT)
    X = droite_graduee(t, 0.9, -6, 6, u, x0=0.45)
    saut(t, X, 0.9, s1, r1, "$+7$", "otGreenDark", haut=0.85)
    point(t, X(s1), 0.9)
    point(t, X(r1), 0.9, coul="otNavy")
    etiq(t, X(s1), 1.05, "$x$", ancre="south east", coul="otRed", police=TXT)
    etiq(t, 0.1, -0.15, r"$x - 5 = -2$ : on recule de $5$ depuis $x$ et on arrive à $-2$", ancre="west", coul="otInk", police=PETIT)
    X2 = droite_graduee(t, -1.3, -6, 6, u, x0=0.45)
    saut(t, X2, -1.3, s2, r2, "$-5$", "otGreenDark", haut=0.85)
    point(t, X2(s2), -1.3)
    point(t, X2(r2), -1.3, coul="otNavy")
    etiq(t, X2(s2), -1.15, "$x$", ancre="south west", coul="otRed", police=TXT)
    legende(t, 0.1, -2.15, [("otRed", r"$x = 3 - 7 = -4$ et $x = -2 + 5 = 3$")])
    return fin(t)


def ex1_produit():
    (a1, r1), (d2, r2) = EX1_PRODUIT
    s1, s2 = F(r1, a1), r2 * d2
    t = debut()
    etiq(t, 0.1, 2.15, rf"$5x = {r1}$ : cinq sauts égaux à $x$, de $0$ jusqu’à ${r1}$", ancre="west", coul="otInk", police=PETIT)
    u = 0.2
    X = droite_graduee(t, 0.9, r1, 0, u, x0=0.5, pas=7)
    for k in range(a1):
        saut(t, X, 0.9, s1 * k, s1 * (k + 1), "$x$", "otGreenDark", haut=0.62)
    point(t, X(s1), 0.9)
    etiq(t, 0.1, -0.05, rf"donc $x = {r1} \div {a1} = {s1}$ : le premier saut arrive à ${s1}$", ancre="west", coul="otRed", police=PETIT)
    etiq(t, 0.1, -0.85, rf"$x \div {d2} = {r2}$ : le tiers de $x$ vaut ${r2}$", ancre="west", coul="otInk", police=PETIT)
    lp = 1.6
    for k in range(d2):
        x = 0.5 + k * lp
        t.append(rf"\filldraw[fill=otNavy!{18 if k == 0 else 8}, draw=otNavy, line width=0.8pt] ({f2(x)},-1.95) rectangle ({f2(x + lp)},-1.35);")
        etiq(t, x + lp / 2, -1.65, f"${r2}$", coul="otNavy", police=TXT)
    t.append(rf"\draw[otRed, line width=0.8pt, |-|] (0.5,-2.25) -- ({f2(0.5 + d2 * lp)},-2.25);")
    etiq(t, 0.5 + d2 * lp / 2, -2.33, rf"$x = {d2} \times {r2} = {s2}$", ancre="north", coul="otRed", police=TXT)
    return fin(t)


def ex1_balance_etapes():
    n, p, m = EX1_BALANCE
    t = debut()
    balance(t, 3.9, 0, [("x", None)] * n + [("p", "1")] * p, [("p", "1")] * p + [("p", f"{m - p}")], larg=5.0,
            fantomes={(-1, n), (-1, n + 1), (1, 0), (1, 1)})
    etiq(t, 3.9, -0.3, r"on retire $2$ kg de chaque plateau : $3x = 12$", ancre="north", coul="otGreenDark", police=TXT)
    balance(t, 3.9, -2.95, [("x", None)], [("p", f"{(m - p) // n}")], larg=5.0)
    etiq(t, 3.9, -3.25, r"on partage chaque plateau en $3$ : $x = 4$", ancre="north", coul="otRed", police=TXT)
    return fin(t)


def ex2_enonce():
    t = debut()
    etiq(t, 0.1, 4.0, r"\textbf{Règle 1} : on peut ajouter ou retirer", ancre="west", coul="otGreenDark", police=PETIT)
    etiq(t, 0.1, 3.55, "la même quantité des deux côtés.", ancre="west", coul="otGreenDark", police=PETIT)
    balance(t, 1.75, 0.85, [("x", None), ("p", "1")], [("p", "3")], larg=2.4, plateau=0.8)
    balance(t, 6.15, 0.85, [("x", None)], [("p", "2")], larg=2.4, plateau=0.8)
    t.append(r"\draw[otGreenDark, line width=1pt, -{Stealth[length=2.2mm]}] (3.55,1.6) -- (4.35,1.6);")
    etiq(t, 3.95, 1.7, "$-1$", ancre="south", coul="otGreenDark", police=PETIT)
    etiq(t, 0.1, 0.4, r"\textbf{Règle 2} : on peut multiplier ou diviser", ancre="west", coul="otNavy", police=PETIT)
    etiq(t, 0.1, -0.05, "les deux côtés par un même nombre non nul.", ancre="west", coul="otNavy", police=PETIT)
    balance(t, 1.75, -2.6, [("x", None), ("x", None)], [("p", "6")], larg=2.4, plateau=0.8)
    balance(t, 6.15, -2.6, [("x", None)], [("p", "3")], larg=2.4, plateau=0.8)
    t.append(r"\draw[otNavy, line width=1pt, -{Stealth[length=2.2mm]}] (3.55,-1.85) -- (4.35,-1.85);")
    etiq(t, 3.95, -1.75, r"$\div 2$", ancre="south", coul="otNavy", police=PETIT)
    etiq(t, 0.1, -3.05, r"But : isoler $x$, c’est-à-dire obtenir « $x = \dots$ ».", ancre="west", coul="otRed", police=TXT)
    return fin(t)


def ex2_resolution(q):
    lignes = EX2[q]
    ops = {
        0: [r"$-3x$ des deux côtés", r"$+4$ des deux côtés", r"$\div 4$ des deux côtés"],
        1: [r"$-5$ des deux côtés", r"$\div(-2)$ des deux côtés"],
        2: ["on développe", r"$-x$ des deux côtés", r"$+6$ des deux côtés", r"$\div 2$ des deux côtés"],
        3: ["on développe", "on réduit", r"$-4x$ des deux côtés", r"$-6$ des deux côtés"],
    }[q]
    verif = {
        0: [("otInk", r"à gauche : $7 \times 4 - 4 = 24$"), ("otInk", r"à droite : $3 \times 4 + 12 = 24$"),
            ("otGreenDark", r"égalité vraie : $x = 4$ convient")],
        1: [("otInk", r"à gauche : $5 - 2 \times (-3) = 5 + 6 = 11$"), ("otInk", r"à droite : $11$"),
            ("otGreenDark", r"égalité vraie : $x = -3$ convient")],
        2: [("otInk", r"à gauche : $3 \times (7 - 2) = 15$"), ("otInk", r"à droite : $7 + 8 = 15$"),
            ("otGreenDark", r"égalité vraie : $x = 7$ convient")],
        3: [("otInk", r"à gauche : $2 \times (-2) - (-5) = 1$"), ("otInk", r"à droite : $4 \times (-1) + 5 = 1$"),
            ("otGreenDark", r"égalité vraie : $x = -1$ convient")],
    }[q]
    t = debut()
    xeg = 4.0 if q == 3 else 3.4
    y = etapes(t, lignes, ops, xeg=xeg)
    etiq(t, 0.1, y - 0.62, "Vérification", ancre="west", coul="otGreenDark", police=GRAS)
    cadre_verif(t, 0.1, y - 0.92, verif)
    return fin(t)


def rect_cote(t, x0, y0, L, l, lab_L, lab_l, coul="otNavy", remplir=12):
    t.append(rf"\filldraw[fill={coul}!{remplir}, draw={coul}, line width=1pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + L)},{f2(y0 + l)});")
    etiq(t, x0 + L / 2, y0 - 0.06, lab_L, ancre="north", coul=coul, police=TXT)
    etiq(t, x0 - 0.06, y0 + l / 2, lab_l, ancre="east", coul=coul, police=TXT)


def ex3_enonce():
    t = debut()
    W, H = 4.3, 2.2
    cases = [(0.0, 2.4), (4.5, 2.4), (0.0, 0.0), (4.5, 0.0)]
    for k, (x0, y0) in enumerate(cases):
        t.append(rf"\draw[otMuted, line width=0.7pt, rounded corners=4pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + W)},{f2(y0 + H)});")
        etiq(t, x0 + 0.18, y0 + H - 0.27, f"Question {k + 1}", ancre="west", coul="otMuted", police=GRAS)
    # 1 : les âges
    for j, ligne in enumerate(("Léa a trois fois", "l’âge de Tom.", "Ensemble : $32$ ans.")):
        etiq(t, 0.2, 3.95 - 0.45 * j, ligne, ancre="west", coul="otInk", police=PETIT)
    # 2 : le rectangle (largeur x, longueur x + 5)
    t.append(r"\filldraw[fill=otNavy!12, draw=otNavy, line width=1pt] (5.25,2.95) rectangle (7.85,3.85);")
    etiq(t, 6.55, 2.91, "$x + 5$", ancre="north", coul="otNavy", police=PETIT)
    etiq(t, 5.21, 3.4, "$x$", ancre="east", coul="otNavy", police=PETIT)
    etiq(t, 6.55, 3.4, "$P = 38$ cm", coul="otNavy", police=PETIT)
    # 3 : les tarifs
    a, b, c = EX3_TARIFS
    for j, (ligne, coul) in enumerate(((rf"Tarif A : ${a}$ € la place", "otGreenDark"),
                                       (rf"Tarif B : carte à ${b}$ €", "otOrange!80!black"),
                                       (rf"puis ${c}$ € la place", "otOrange!80!black"))):
        etiq(t, 0.2, 1.55 - 0.45 * j, ligne, ancre="west", coul=coul, police=PETIT)
    # 4 : les entiers consécutifs
    etiq(t, 4.7, 1.55, "Trois entiers consécutifs :", ancre="west", coul="otInk", police=PETIT)
    for j in range(3):
        x0 = 4.85 + 0.88 * j
        t.append(rf"\draw[otNavy, line width=0.8pt] ({f2(x0)},0.45) rectangle ({f2(x0 + 0.5)},0.95);")
        etiq(t, x0 + 0.69, 0.7, "$+$" if j < 2 else "$=$", coul="otInk", police=TXT)
    etiq(t, 4.85 + 2 * 0.88 + 0.85, 0.7, "$84$", ancre="west", coul="otInk", police=TXT)
    return fin(t)


def ex3_ages():
    k, total = EX3_AGES
    x = F(total, k + 1)
    u = 0.75
    t = debut()
    etiq(t, 0.1, 1.55, "Tom", ancre="west", coul="otNavy", police=GRAS)
    t.append(rf"\filldraw[fill=otNavy!15, draw=otNavy, line width=0.9pt] (1.2,1.3) rectangle ({f2(1.2 + 2 * u)},1.8);")
    etiq(t, 1.2 + u, 1.55, "$x$", coul="otNavy")
    etiq(t, 0.1, 0.75, "Léa", ancre="west", coul="otOrange!80!black", police=GRAS)
    for j in range(k):
        x0 = 1.2 + j * 2 * u
        t.append(rf"\filldraw[fill=otOrange!18, draw=otOrange!85!black, line width=0.9pt] ({f2(x0)},0.5) rectangle ({f2(x0 + 2 * u)},1.0);")
        etiq(t, x0 + u, 0.75, "$x$", coul="otOrange!80!black")
    xd = 1.2 + k * 2 * u + 0.25
    t.append(rf"\draw[otRed, line width=0.9pt] ({f2(xd)},1.8) -- ({f2(xd + 0.15)},1.8) -- ({f2(xd + 0.15)},0.5) -- ({f2(xd)},0.5);")
    etiq(t, xd + 0.25, 1.15, "$32$ ans", ancre="west", coul="otRed", police=TXT)
    legende(t, 0.1, 0.1, [("otInk", rf"$x + {k}x = {total}$, soit ${k + 1}x = {total}$"),
                          ("otRed", rf"$x = {x}$ : Tom a ${x}$ ans et Léa ${k * x}$ ans")])
    return fin(t)


def ex3_rectangle():
    d, p = EX3_RECT
    l = F(p - 2 * d, 4)
    L = l + d
    s = 0.36                     # 0,36 cm pour 1 cm : rectangle de 7 cm sur 12 cm à l'échelle
    t = debut()
    rect_cote(t, 0.9, 0.6, float(L) * s, float(l) * s, f"$x + 5 = {L}$ cm", f"$x = {l}$ cm")
    etiq(t, 0.9 + float(L) * s / 2, 0.6 + float(l) * s / 2, rf"$P = 2 \times ({l} + {L}) = {p}$ cm", coul="otNavy", police=TXT)
    legende(t, 0.1, -0.15, [("otInk", rf"$2(x + x + 5) = {p}$, soit $4x + 10 = {p}$"),
                            ("otRed", rf"$4x = 28$, donc $x = {l}$")])
    return fin(t)


def ex3_tarifs():
    a, b, c = EX3_TARIFS
    places = (8, 10, 12)
    ky = 0.028                   # 0,028 cm par euro
    t = debut()
    for j in range(0, 5):
        y = j * 25 * ky
        t.append(rf"\draw[otRule!75, line width=0.35pt] (0.6,{f2(y)}) -- (7.9,{f2(y)});")
        etiq(t, 0.5, y, f"${j * 25}$", ancre="east", coul="otMuted", police=PETIT)
    for i, nb in enumerate(places):
        x = 1.1 + i * 2.35
        for k, (prix, coul) in enumerate(((a * nb, "otGreen"), (b + c * nb, "otOrange"))):
            xx = x + k * 0.75
            t.append(rf"\filldraw[fill={coul}!{45 if nb == 10 else 25}, draw={coul}!80!black, line width=0.7pt] ({f2(xx)},0) rectangle ({f2(xx + 0.62)},{f2(prix * ky)});")
            etiq(t, xx + 0.31, prix * ky + 0.04, f"${prix}$", ancre="south", coul=f"{coul}!70!black", police=PETIT)
        etiq(t, x + 0.68, -0.1, f"${nb}$ places", ancre="north", coul="otInk" if nb != 10 else "otRed", police=PETIT if nb != 10 else GRAS)
    t.append(r"\draw[otMuted, line width=0.6pt] (0.6,0) -- (7.9,0);")
    etiq(t, 0.6, 4 * 25 * ky + 0.45, "prix en €", ancre="west", coul="otMuted", police=PETIT)
    t.append(r"\filldraw[fill=otGreen!35, draw=otGreen!80!black] (4.3,3.4) rectangle (4.55,3.62);")
    etiq(t, 4.62, 3.51, "tarif A", ancre="west", coul="otGreenDark", police=PETIT)
    t.append(r"\filldraw[fill=otOrange!35, draw=otOrange!80!black] (5.9,3.4) rectangle (6.15,3.62);")
    etiq(t, 6.22, 3.51, "tarif B", ancre="west", coul="otOrange!75!black", police=PETIT)
    legende(t, 0.1, -0.75, [("otInk", rf"${a}x = {b} + {c}x$, donc ${a - c}x = {b}$"),
                            ("otRed", rf"$x = {F(b, a - c)}$ : $10$ places coûtent $90$ € avec les deux tarifs")])
    return fin(t)


def ex3_consecutifs():
    s = EX3_CONSECUTIFS
    n = (s - 3) // 3
    t = debut()
    X = droite_graduee(t, 0.8, n - 2, n + 4, 1.05, x0=0.55)
    for k, coul in enumerate(("otNavy", "otGreenDark", "otOrange!85!black")):
        point(t, X(n + k), 0.8, coul=coul, r=0.1)
        etiq(t, X(n + k), 1.0, ["$n$", "$n + 1$", "$n + 2$"][k], ancre="south", coul=coul, police=TXT)
    legende(t, 0.1, -0.05, [("otInk", rf"$n + (n + 1) + (n + 2) = {s}$, soit $3n + 3 = {s}$"),
                            ("otRed", rf"$3n = {s - 3}$, donc $n = {n}$ : ${n} + {n + 1} + {n + 2} = {s}$")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : synthèse, le triangle et le carré
# ---------------------------------------------------------------------------
def triangle_eq(t, x0, y0, c, coul="otNavy", lab=None, lab_cotes=None):
    h = c * sqrt(3) / 2
    A, B, C = (x0, y0), (x0 + c, y0), (x0 + c / 2, y0 + h)
    t.append(rf"\filldraw[fill={coul}!12, draw={coul}, line width=1pt, line join=round] ({f2(A[0])},{f2(A[1])}) -- ({f2(B[0])},{f2(B[1])}) -- ({f2(C[0])},{f2(C[1])}) -- cycle;")
    if lab_cotes:
        etiq(t, x0 + c / 2, y0 - 0.06, lab_cotes, ancre="north", coul=coul, police=TXT)
    if lab:
        etiq(t, x0 + c / 2, y0 + h / 2.8, lab, coul=coul, police=PETIT)
    for (p, q) in ((A, C), (C, B)):
        mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
        dx, dy = q[0] - p[0], q[1] - p[1]
        nrm = sqrt(dx * dx + dy * dy)
        ux, uy = -dy / nrm * 0.09, dx / nrm * 0.09
        t.append(rf"\draw[{coul}, line width=0.8pt] ({f2(mx - ux)},{f2(my - uy)}) -- ({f2(mx + ux)},{f2(my + uy)});")
    t.append(rf"\draw[{coul}, line width=0.8pt] ({f2(x0 + c / 2)},{f2(y0 - 0.09)}) -- ({f2(x0 + c / 2)},{f2(y0 + 0.09)});")
    return h


def carre(t, x0, y0, c, coul="otOrange!85!black", lab=None, lab_cote=None):
    t.append(rf"\filldraw[fill=otOrange!12, draw={coul}, line width=1pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + c)},{f2(y0 + c)});")
    for k in range(4):
        pass
    if lab_cote:
        etiq(t, x0 + c / 2, y0 - 0.06, lab_cote, ancre="north", coul=coul, police=TXT)
    if lab:
        etiq(t, x0 + c / 2, y0 + c / 2, lab, coul=coul, police=PETIT)
    for (mx, my, vert) in ((x0 + c / 2, y0, True), (x0 + c / 2, y0 + c, True), (x0, y0 + c / 2, False), (x0 + c, y0 + c / 2, False)):
        if vert:
            t.append(rf"\draw[{coul}, line width=0.8pt] ({f2(mx)},{f2(my - 0.09)}) -- ({f2(mx)},{f2(my + 0.09)});")
        else:
            t.append(rf"\draw[{coul}, line width=0.8pt] ({f2(mx - 0.09)},{f2(my)}) -- ({f2(mx + 0.09)},{f2(my)});")


def ex4_enonce():
    t = debut()
    triangle_eq(t, 0.5, 0.4, 3.2, lab_cotes="$x + 2$")
    carre(t, 5.0, 0.4, 2.6, lab_cote="$x - 1$")
    legende(t, 0.4, -0.35, [("otInk", "triangle équilatéral et carré ;"),
                            ("otInk", "longueurs en cm, avec $x > 1$")])
    return fin(t)


def ex4_test():
    v = EX4_TEST
    a, b = EX4_TRI
    c, d = EX4_CAR
    ct, cc = a * v + b, c * v + d
    s = 0.5
    t = debut()
    h = triangle_eq(t, 0.5, 0.55, ct * s, lab_cotes=f"${ct}$ cm")
    carre(t, 5.2, 0.55, cc * s, lab_cote=f"${cc}$ cm")
    etiq(t, 0.5 + ct * s / 2, 0.55 + h + 0.12, rf"$P = 3 \times {ct} = {3 * ct}$ cm", ancre="south", coul="otNavy", police=PETIT)
    etiq(t, 5.2 + cc * s / 2, 0.55 + cc * s + 0.12, rf"$P = 4 \times {cc} = {4 * cc}$ cm", ancre="south", coul="otOrange!80!black", police=PETIT)
    legende(t, 0.1, -0.2, [("otInk", rf"pour $x = {v}$ : côtés $5 + 2 = {ct}$ cm et $5 - 1 = {cc}$ cm"),
                           ("otRed", rf"${3 * ct} \neq {4 * cc}$ : les périmètres ne sont pas égaux")])
    return fin(t)


def ex4_developper():
    t = debut()
    u = 0.62               # longueur dessinée pour « x » (non mesurée) et pour 1 cm
    y = 1.4
    etiq(t, 0.1, y + 0.62, "Périmètre du triangle : trois côtés $x + 2$", ancre="west", coul="otNavy", police=PETIT)
    x = 0.1
    for k in range(3):
        t.append(rf"\filldraw[fill=otNavy!15, draw=otNavy, line width=0.7pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + 1.3)},{f2(y + 0.4)});")
        etiq(t, x + 0.65, y + 0.2, "$x$", coul="otNavy", police=PETIT)
        x += 1.3
        t.append(rf"\filldraw[fill=otOrange!22, draw=otOrange!85!black, line width=0.7pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + 2 * u * 0.5)},{f2(y + 0.4)});")
        etiq(t, x + u * 0.5, y + 0.2, "$2$", coul="otOrange!75!black", police=PETIT)
        x += 2 * u * 0.5
    etiq(t, x + 0.12, y + 0.2, r"$= 3x + 6$", ancre="west", coul="otNavy", police=TXT)
    y = 0.05
    etiq(t, 0.1, y + 0.62, "Périmètre du carré : quatre côtés $x - 1$", ancre="west", coul="otOrange!80!black", police=PETIT)
    x = 0.1
    for k in range(4):
        t.append(rf"\filldraw[fill=otNavy!15, draw=otNavy, line width=0.7pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + 1.3)},{f2(y + 0.4)});")
        etiq(t, x + 0.65, y + 0.2, "$x$", coul="otNavy", police=PETIT)
        t.append(rf"\fill[pattern=north east lines, pattern color=otRed] ({f2(x + 1.3 - u * 0.5)},{f2(y)}) rectangle ({f2(x + 1.3)},{f2(y + 0.4)});")
        x += 1.3 + 0.12
    etiq(t, x + 0.05, y + 0.2, r"$= 4x - 4$", ancre="west", coul="otOrange!80!black", police=TXT)
    legende(t, 0.1, -0.35, [("otRed", "hachures : on retire $1$ cm à chaque côté"),
                            ("otInk", r"$P_T = 3(x + 2) = 3x + 6$ et $P_C = 4(x - 1) = 4x - 4$")])
    return fin(t)


def ex4_egalite():
    a, b = EX4_TRI
    c, d = EX4_CAR
    v = F(b * 3 - d * 4, c * 4 - a * 3)       # 3x + 6 = 4x − 4
    ct, cc = a * v + b, c * v + d
    s = 0.26
    t = debut()
    triangle_eq(t, 0.4, 0.55, float(ct) * s, lab_cotes=f"${ct}$ cm")
    carre(t, 5.1, 0.55, float(cc) * s, lab_cote=f"${cc}$ cm")
    etiq(t, 0.4 + float(ct) * s / 2, 0.55 + float(ct) * s * sqrt(3) / 2 + 0.12, rf"$P = 3 \times {ct} = {3 * ct}$ cm", ancre="south", coul="otNavy", police=PETIT)
    etiq(t, 5.1 + float(cc) * s / 2, 0.55 + float(cc) * s + 0.12, rf"$P = 4 \times {cc} = {4 * cc}$ cm", ancre="south", coul="otOrange!80!black", police=PETIT)
    legende(t, 0.1, -0.2, [("otInk", r"$3x + 6 = 4x - 4$, donc $10 = x$"),
                           ("otRed", rf"pour $x = {v}$, les deux périmètres valent ${3 * ct}$ cm")])
    return fin(t)


def ex4_double():
    a, b = EX4_TRI
    c, d = EX4_CAR
    v = EX4_DOUBLE
    ct, cc = a * v + b, c * v + d
    s = 0.62
    t = debut()
    triangle_eq(t, 0.4, 0.55, float(ct) * s, lab_cotes=f"${dec(ct)}$ cm")
    carre(t, 5.6, 0.55, float(cc) * s, lab_cote=f"${dec(cc)}$ cm")
    etiq(t, 0.4 + float(ct) * s / 2, 0.55 + float(ct) * s * sqrt(3) / 2 + 0.12, rf"$P_T = {dec(3 * ct)}$ cm", ancre="south", coul="otNavy", police=PETIT)
    etiq(t, 5.6 + float(cc) * s / 2, 0.55 + float(cc) * s + 0.12, rf"$P_C = {dec(4 * cc)}$ cm", ancre="south", coul="otOrange!80!black", police=PETIT)
    legende(t, 0.1, -0.2, [("otInk", r"$3x + 6 = 2(4x - 4)$, soit $3x + 6 = 8x - 8$"),
                           ("otRed", rf"$x = {dec(v)}$ et ${dec(3 * ct)} = 2 \times {dec(4 * cc)}$")])
    return fin(t)


def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Équations};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 4e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Tester une solution", "Résoudre une équation", "Mettre en équation", "Synthèse : deux figures"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    balance(t, 6.9, 2.95, [("x", None), ("x", None)], [("p", "6")], larg=2.3, plateau=0.68)
    etiq(t, 6.9, 2.35, "$2x = 6$", coul="otNavy", police=EQ)
    etiq(t, 6.9, 1.75, "$x = 3$", coul="otRed", police=EQ)
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "balance-en-equilibre-trois-boites-et-2-kg-contre-14-kg": ex1_enonce(),
    "tester-si-moins-2-et-4-sont-solutions-de-3x-plus-5-egal-x-plus-1": ex1_tester(),
    "equations-x-plus-7-egal-3-et-x-moins-5-egal-moins-2-sur-une-droite-graduee": ex1_simples(),
    "equations-5x-egal-moins-35-et-x-sur-3-egal-6": ex1_produit(),
    "balance-retirer-2-kg-puis-partager-en-3-x-egal-4": ex1_balance_etapes(),
    "regles-pour-resoudre-une-equation-balance-en-equilibre": ex2_enonce(),
    "resolution-7x-moins-4-egal-3x-plus-12-solution-4": ex2_resolution(0),
    "resolution-5-moins-2x-egal-11-solution-moins-3": ex2_resolution(1),
    "resolution-3-fois-x-moins-2-egal-x-plus-8-solution-7": ex2_resolution(2),
    "resolution-avec-parentheses-solution-moins-1": ex2_resolution(3),
    "problemes-rectangle-tarifs-ages-entiers-consecutifs": ex3_enonce(),
    "schema-en-barres-ages-x-plus-3x-egal-32": ex3_ages(),
    "rectangle-de-7-cm-sur-12-cm-perimetre-38-cm": ex3_rectangle(),
    "deux-tarifs-de-cinema-egaux-pour-10-places": ex3_tarifs(),
    "trois-entiers-consecutifs-27-28-29-de-somme-84": ex3_consecutifs(),
    "triangle-equilateral-de-cote-x-plus-2-et-carre-de-cote-x-moins-1": ex4_enonce(),
    "perimetres-pour-x-egal-5-21-cm-et-16-cm": ex4_test(),
    "perimetre-du-triangle-3x-plus-6-et-du-carre-4x-moins-4": ex4_developper(),
    "meme-perimetre-36-cm-pour-x-egal-10": ex4_egalite(),
    "perimetre-du-triangle-double-de-celui-du-carre-x-egal-2-8": ex4_double(),
    "carte-exercices-equations-4e": carte(),
}
