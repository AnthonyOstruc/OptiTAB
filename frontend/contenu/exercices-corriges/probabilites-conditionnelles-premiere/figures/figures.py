# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de probabilités conditionnelles (1re) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/probabilites-conditionnelles-premiere --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
dessins sont fidèles aux données ci-dessous : aires du diagramme en mosaïque
proportionnelles aux effectifs, probabilités des arbres, barres partagées à
l'échelle, carré unité de l'indépendance, courbe tracée point par point.
../verifier.py relit ces données et les compare à la page.

La page a 4 exercices : ex1_* (tableau croisé), ex2_* (arbre pondéré et
probabilités totales), ex3_* (indépendance) et ex4_* (type bac : le test de
dépistage).
"""
from fractions import Fraction as F

PETIT = r"\otRegular\fontsize{9}{11}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
MATH = r"\fontsize{11}{13}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_TOTAL, EX1_D, EX1_DS, EX1_NDS = 600, 360, 108, 48     # élèves, demi-pensionnaires, D et AS, externes et AS
EX2_A, EX2_DA, EX2_DB = F(7, 10), F(2, 100), F(5, 100)    # part du fournisseur A, défauts chez A et chez B
EX3_A, EX3_B, EX3_C = {2, 4, 6}, {1, 2, 3, 4}, {4, 5, 6}  # dé : pair, au plus 4, au moins 4
EX3_PA, EX3_PB = F(4, 10), F(1, 4)                        # événements indépendants de la question 2
EX3_TIR = F(8, 10)                                        # réussite d'un tir
EX4_M, EX4_SENS, EX4_FP = F(2, 100), F(95, 100), F(3, 100)  # malades, test positif si malade, si sain
EX4_POP = 10000                                           # population de référence (fréquences naturelles)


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


def dec(x, d=None):
    """Écriture décimale française exacte (ou arrondie à d décimales) pour LaTeX."""
    x = F(x)
    if d is None:
        d = 0
        while (x * 10 ** d).denominator != 1:
            d += 1
    s = f"{float(x):.{d}f}"
    return s.replace(".", "{,}")


def num(n):
    s = str(n)
    return s if len(s) <= 3 else f"{s[:-3]}\\,{s[-3:]}"


# ---------------------------------------------------------------------------
# Exercice 1 : tableau croisé, diagramme en mosaïque
# ---------------------------------------------------------------------------
MW, MH = 6.0, 3.2     # mosaïque : 600 élèves sur 6 cm × 3,2 cm


def tableau_ex1():
    """Effectifs complets : lignes S, non S, total ; colonnes D, non D, total."""
    nD = EX1_TOTAL - EX1_D
    S = EX1_DS + EX1_NDS
    return [[EX1_DS, EX1_NDS, S],
            [EX1_D - EX1_DS, nD - EX1_NDS, EX1_TOTAL - S],
            [EX1_D, nD, EX1_TOTAL]]


DONNES_EX1 = {(0, 0), (0, 1), (2, 0), (2, 2)}   # cases données dans l'énoncé


def mosaique(t, x0, y0, montrer, cadre=None, vif=None, effectifs=True):
    """Rectangle des 600 élèves : colonne D (largeur 360/600) et colonne non D ;
    en bas de chaque colonne, la part des élèves de l'AS (hauteur proportionnelle).
    montrer : cases dont on écrit l'effectif ; cadre : liste de rectangles ('D', 'nD', 'S') entourés ;
    vif : cases mises en valeur."""
    tab = tableau_ex1()
    wD = MW * F(EX1_D, EX1_TOTAL)
    hS = [MH * F(EX1_DS, EX1_D), MH * F(EX1_NDS, EX1_TOTAL - EX1_D)]
    cols = [(x0, wD), (x0 + wD, MW - wD)]
    vif = vif or set()
    cases = {}
    for j, (xc, w) in enumerate(cols):
        for i, (yb, h) in enumerate(((y0, hS[j]), (y0 + hS[j], MH - hS[j]))):
            if i == 0:
                fond = "otGreen!35" if (i, j) in vif else "otGreen!15"
            else:
                fond = ("otNavy!25" if (i, j) in vif else "otNavy!8") if j == 0 else ("otOrange!30" if (i, j) in vif else "otOrange!10")
            t.append(rf"\filldraw[fill={fond}, draw=otInk, line width=0.7pt] ({f2(xc)},{f2(yb)}) rectangle ({f2(xc + w)},{f2(yb + h)});")
            cases[(i, j)] = (xc, yb, w, h)
            if effectifs and (i, j) in montrer:
                etiq(t, xc + float(w) / 2, yb + float(h) / 2, f"${tab[i][j]}$", police=MATH, coul="otInk")
    for c in cadre or []:
        if c == "D":
            xa, ya, xb, yb_ = x0, y0, x0 + wD, y0 + MH
        elif c == "nD":
            xa, ya, xb, yb_ = x0 + wD, y0, x0 + MW, y0 + MH
        else:
            continue
        t.append(rf"\draw[otRed, line width=2pt] ({f2(xa)},{f2(ya)}) rectangle ({f2(xb)},{f2(yb_)});")
    if cadre and "S" in cadre:
        # les deux cases de l'AS, contour en escalier
        t.append(rf"\draw[otRed, line width=2pt] ({f2(x0)},{f2(y0)}) -- ({f2(x0 + MW)},{f2(y0)}) -- ({f2(x0 + MW)},{f2(y0 + hS[1])}) -- "
                 rf"({f2(x0 + wD)},{f2(y0 + hS[1])}) -- ({f2(x0 + wD)},{f2(y0 + hS[0])}) -- ({f2(x0)},{f2(y0 + hS[0])}) -- cycle;")
    # titres des colonnes
    etiq(t, x0 + float(wD) / 2, y0 + MH + 0.08, "demi-pensionnaires", ancre="south", coul="otNavy", police=PETIT)
    etiq(t, x0 + float(wD) + float(MW - wD) / 2, y0 + MH + 0.08, "externes", ancre="south", coul="otOrange!85!black", police=PETIT)
    return cases


def ex1_enonce():
    t = debut()
    mosaique(t, 0.3, 0.5, montrer={(0, 0), (0, 1)})
    t.append(r"\draw[otMuted, line width=0.6pt, {Stealth[length=1.5mm]}-{Stealth[length=1.5mm]}] (0.3,0.3) -- (6.3,0.3);")
    etiq(t, 0.3 + 3.0, 0.18, "600 élèves", ancre="north", coul="otMuted", police=PETIT)
    legende(t, 6.7, 3.4, [("otNavy", "360 demi-"), ("otNavy", "pensionnaires"), ("otGreenDark", "en vert :"), ("otGreenDark", "élèves de l’AS")], police=PETIT)
    return fin(t)


def ex1_corrige(q):
    t = debut()
    tab = tableau_ex1()
    if q == 1:
        # tableau croisé complété : cases calculées en orange
        lignes = ["AS ($S$)", r"pas AS ($\overline{S}$)", "total"]
        cols = ["$D$", r"$\overline{D}$", "total"]
        x0, y0, wl, wc, h = 0.2, 0.3, 2.6, 1.6, 0.62
        for j, c in enumerate(cols):
            x = x0 + wl + j * wc
            t.append(rf"\filldraw[fill=otNavy!10, draw=otRule, line width=0.6pt] ({f2(x)},{f2(y0 + 3 * h)}) rectangle ({f2(x + wc)},{f2(y0 + 4 * h)});")
            etiq(t, x + wc / 2, y0 + 3.5 * h, c, police=MATH, coul="otNavy")
        for i, l in enumerate(lignes):
            y = y0 + (2 - i) * h
            t.append(rf"\filldraw[fill=otNavy!10, draw=otRule, line width=0.6pt] ({f2(x0)},{f2(y)}) rectangle ({f2(x0 + wl)},{f2(y + h)});")
            etiq(t, x0 + 0.12, y + h / 2, l, ancre="west", coul="otNavy", police=PETIT)
            for j in range(3):
                x = x0 + wl + j * wc
                calc = (i, j) not in DONNES_EX1
                t.append(rf"\filldraw[fill={'otOrange!18' if calc else 'white'}, draw=otRule, line width=0.6pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + wc)},{f2(y + h)});")
                etiq(t, x + wc / 2, y + h / 2, f"${num(tab[i][j])}$", police=MATH, coul="otOrange!85!black" if calc else "otInk")
        legende(t, x0, y0 - 0.25, [("otOrange!85!black", "en orange : les cases calculées")], police=PETIT)
    elif q == 2:
        mosaique(t, 0.3, 0.4, montrer={(0, 0), (0, 1), (1, 0), (1, 1)}, vif={(0, 0)}, cadre=["D"])
        legende(t, 6.7, 3.75, [("otRed", r"$P(D) = 0{,}6$"), ("otGreenDark", r"$P(S) = 0{,}26$"), ("otInk", r"$P(D \cap S)$"), ("otInk", r"$= 0{,}18$")])
        etiq(t, 0.3, 0.12, "cadre rouge : D ; case foncée : D et S", ancre="north west", coul="otMuted", police=PETIT)
    elif q == 3:
        mosaique(t, 0.3, 0.4, montrer={(0, 0), (0, 1), (1, 0), (1, 1)}, vif={(0, 0), (0, 1)}, cadre=["D", "nD"])
        legende(t, 6.7, 3.75, [("otGreenDark", r"$P_D(S)$"), ("otGreenDark", r"$= \dfrac{108}{360} = 0{,}3$"),
                               ("otOrange!85!black", r"$P_{\overline{D}}(S)$"), ("otOrange!85!black", r"$= \dfrac{48}{240} = 0{,}2$")])
        etiq(t, 0.3, 0.12, "chaque colonne devient l’univers", ancre="north west", coul="otMuted", police=PETIT)
    else:
        mosaique(t, 0.3, 0.4, montrer={(0, 0), (0, 1)}, vif={(0, 0)}, cadre=["S"])
        legende(t, 6.7, 3.75, [("otRed", r"$P_S(D)$"), ("otRed", r"$= \dfrac{108}{156}$"), ("otRed", r"$= \dfrac{9}{13} \approx 0{,}69$")])
        etiq(t, 0.3, 0.12, "l’univers : les 156 élèves de l’AS", ancre="north west", coul="otMuted", police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Arbres pondérés à deux épreuves (exercices 2, 3 et 4)
# ---------------------------------------------------------------------------
def arbre(t, x0, y0, p1, p2, feuilles, chemins, entetes, dx=2.1, dy1=2.4, dy2=1.1):
    """p1 = [(issue, texte)] ; p2[issue] = [(issue, texte)] ; feuilles[(i1, i2)] = texte au bout du chemin ;
    chemins = ensemble des chemins (i1, i2) tracés en rouge."""
    n1 = len(p1)
    ys1 = [y0 + dy1 * ((n1 - 1) / 2 - k) for k in range(n1)]
    haut = y0
    premiers = {c[0] for c in chemins}
    for (i1, q1), y1 in zip(p1, ys1):
        vif1 = i1 in premiers
        coul1 = "otRed" if vif1 else "otNavy"
        t.append(rf"\draw[{coul1}, line width={1.6 if vif1 else 1.0}pt] ({f2(x0)},{f2(y0)}) -- ({f2(x0 + dx - 0.3)},{f2(y1)});")
        xm, ym = x0 + (dx - 0.3) / 2, (y0 + y1) / 2
        etiq(t, xm - 0.1, ym + (0.18 if y1 > y0 else -0.18), q1, ancre="south east" if y1 > y0 else "north east", coul=coul1, police=MATH)
        etiq(t, x0 + dx, y1, f"${i1}$", coul=coul1, police=MATH)
        lst = p2[i1]
        n2 = len(lst)
        ys2 = [y1 + dy2 * ((n2 - 1) / 2 - k) for k in range(n2)]
        for (i2, q2), y2 in zip(lst, ys2):
            vif2 = (i1, i2) in chemins
            coul2 = "otRed" if vif2 else "otNavy"
            t.append(rf"\draw[{coul2}, line width={1.6 if vif2 else 1.0}pt] ({f2(x0 + dx + 0.3)},{f2(y1)}) -- ({f2(x0 + 2 * dx - 0.3)},{f2(y2)});")
            xm2, ym2 = x0 + 1.5 * dx, (y1 + y2) / 2
            if y2 > y1:
                etiq(t, xm2 - 0.05, ym2 + 0.12, q2, ancre="south east", coul=coul2, police=MATH)
            else:
                etiq(t, xm2 - 0.05, ym2 - 0.12, q2, ancre="north east", coul=coul2, police=MATH)
            etiq(t, x0 + 2 * dx, y2, f"${i2}$", coul=coul2, police=MATH)
            if (i1, i2) in feuilles:
                etiq(t, x0 + 2 * dx + 0.35, y2, feuilles[(i1, i2)], ancre="west", coul=coul2, police=MATH)
            haut = max(haut, y2)
    t.append(rf"\fill[otInk] ({f2(x0)},{f2(y0)}) circle (1.8pt);")
    etiq(t, x0 + dx, haut + 0.5, entetes[0], ancre="south", coul="otMuted", police=PETIT)
    etiq(t, x0 + 2 * dx, haut + 0.5, entetes[1], ancre="south", coul="otMuted", police=PETIT)


def arbre_proba(a, sachant_a, sachant_na, n1, n2):
    """Probabilités d'un arbre à deux épreuves : n1 / non n1, puis n2 / non n2."""
    p1 = {n1: a, rf"\overline{{{n1}}}": 1 - a}
    p2 = {(n1, n2): sachant_a, (n1, rf"\overline{{{n2}}}"): 1 - sachant_a,
          (rf"\overline{{{n1}}}", n2): sachant_na, (rf"\overline{{{n1}}}", rf"\overline{{{n2}}}"): 1 - sachant_na}
    return p1, p2


def dessiner_arbre(t, x0, y0, a, sa, sna, n1, n2, chemins=frozenset(), feuilles=None, entetes=("", ""), dx=2.1, dy1=2.4, dy2=1.1):
    p1, p2 = arbre_proba(a, sa, sna, n1, n2)
    i1s = list(p1)
    arbre(t, x0, y0, [(i, f"${dec(p1[i])}$") for i in i1s],
          {i: [(j, f"${dec(p2[(i, j)])}$") for (ii, j) in p2 if ii == i] for i in i1s},
          feuilles or {}, set(chemins), entetes, dx, dy1, dy2)


# ---------------------------------------------------------------------------
# Exercice 2 : fournisseurs de batteries
# ---------------------------------------------------------------------------
def batterie(t, x, y, coul, defaut=False, w=0.42, h=0.78):
    t.append(rf"\filldraw[fill={coul}!20, draw={coul}, line width=0.9pt, rounded corners=2pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + w)},{f2(y + h)});")
    t.append(rf"\fill[{coul}] ({f2(x + w * 0.3)},{f2(y + h)}) rectangle ({f2(x + w * 0.7)},{f2(y + h + 0.08)});")
    t.append(rf"\draw[{coul}, line width=1.2pt] ({f2(x + w / 2)},{f2(y + h * 0.3)}) -- ({f2(x + w / 2)},{f2(y + h * 0.7)}) "
             rf"({f2(x + w * 0.3)},{f2(y + h * 0.5)}) -- ({f2(x + w * 0.7)},{f2(y + h * 0.5)});")


def ex2_enonce():
    t = debut()
    nA = int(EX2_A * 10)
    for k in range(10):
        coul = "otNavy" if k < nA else "otOrange"
        batterie(t, 0.3 + k * 0.62 + (0.25 if k >= nA else 0), 1.2, coul)
    etiq(t, 0.3 + nA * 0.62 / 2, 1.0, "fournisseur A", ancre="north", coul="otNavy", police=PETIT)
    etiq(t, 0.3 + nA * 0.62 + 0.25 + (10 - nA) * 0.62 / 2, 1.0, "fournisseur B", ancre="north", coul="otOrange!85!black", police=PETIT)
    etiq(t, 0.3 + nA * 0.62 / 2, 0.55, "2 \\% défectueuses", ancre="north", coul="otRed", police=PETIT)
    etiq(t, 0.3 + nA * 0.62 + 0.25 + (10 - nA) * 0.62 / 2, 0.55, "5 \\% défectueuses", ancre="north", coul="otRed", police=PETIT)
    etiq(t, 0.3, 2.45, "sur 10 batteries vendues : 7 de A, 3 de B", ancre="west", coul="otMuted", police=PETIT)
    return fin(t)


def ex2_corrige(q):
    t = debut()
    a, sa, sb = EX2_A, EX2_DA, EX2_DB
    ent = ("fournisseur", "batterie")
    if q == 1:
        dessiner_arbre(t, 0.3, 2.2, a, sa, sb, "A", "D", entetes=ent)
        legende(t, 5.4, 3.9, [("otMuted", "D : défectueuse"), ("otMuted", r"$\overline{A}$ : fournisseur B"),
                              ("otMuted", "branches d’un nœud :"), ("otMuted", "somme égale à 1")], police=PETIT)
    elif q == 2:
        dessiner_arbre(t, 0.3, 2.2, a, sa, sb, "A", "D", chemins={("A", "D")},
                       feuilles={("A", "D"): r"$0{,}7 \times 0{,}02 = 0{,}014$"}, entetes=ent)
    elif q == 3:
        dessiner_arbre(t, 0.3, 2.2, a, sa, sb, "A", "D", chemins={("A", "D"), (r"\overline{A}", "D")},
                       feuilles={("A", "D"): r"$0{,}014$", (r"\overline{A}", "D"): r"$0{,}3 \times 0{,}05 = 0{,}015$"}, entetes=ent)
        legende(t, 0.3, -0.25, [("otRed", r"$P(D) = 0{,}014 + 0{,}015 = 0{,}029$")])
    else:
        # parmi les batteries défectueuses : part de A et part de B (barre à l'échelle)
        pAD, pBD = a * sa, (1 - a) * sb
        L = 8.0
        wA = L * pAD / (pAD + pBD)
        t.append(rf"\filldraw[fill=otNavy!25, draw=otNavy, line width=0.9pt] (0.3,1.6) rectangle ({f2(0.3 + wA)},2.4);")
        t.append(rf"\filldraw[fill=otOrange!25, draw=otOrange, line width=0.9pt] ({f2(0.3 + wA)},1.6) rectangle ({f2(0.3 + L)},2.4);")
        etiq(t, 0.3 + float(wA) / 2, 2.0, r"$0{,}014$ (A)", police=MATH, coul="otNavy")
        etiq(t, 0.3 + float(wA) + float(L - wA) / 2, 2.0, r"$0{,}015$ (B)", police=MATH, coul="otOrange!85!black")
        etiq(t, 0.3, 2.55, r"toutes les batteries défectueuses : $P(D) = 0{,}029$", ancre="south west", coul="otMuted", police=PETIT)
        legende(t, 0.3, 1.3, [("otNavy", r"$P_D(A) = \dfrac{0{,}014}{0{,}029} = \dfrac{14}{29} \approx 0{,}483$")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : indépendance
# ---------------------------------------------------------------------------
PIPS = {1: [(0.5, 0.5)], 2: [(0.27, 0.73), (0.73, 0.27)], 3: [(0.27, 0.73), (0.5, 0.5), (0.73, 0.27)],
        4: [(0.27, 0.27), (0.27, 0.73), (0.73, 0.27), (0.73, 0.73)],
        5: [(0.27, 0.27), (0.27, 0.73), (0.5, 0.5), (0.73, 0.27), (0.73, 0.73)],
        6: [(0.27, 0.22), (0.27, 0.5), (0.27, 0.78), (0.73, 0.22), (0.73, 0.5), (0.73, 0.78)]}
DE_C, DE_PAS = 0.62, 0.95


def face(t, x, y, v, fond="white"):
    t.append(rf"\filldraw[fill={fond}, draw=otInk, line width=0.9pt, rounded corners=2.5pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + DE_C)},{f2(y + DE_C)});")
    for px, py in PIPS[v]:
        t.append(rf"\fill[otInk] ({f2(x + px * DE_C)},{f2(y + py * DE_C)}) circle (1.5pt);")


def des_et_ensembles(t, x0, y0, vifs=()):
    """Les six faces, puis une ligne par événement (A, B, C) avec une pastille sous chaque issue favorable.
    vifs : colonnes (issues) mises en valeur."""
    lignes = (("A", EX3_A, "otNavy"), ("B", EX3_B, "otGreenDark"), ("C", EX3_C, "otOrange"))
    for v in range(1, 7):
        x = x0 + (v - 1) * DE_PAS
        if v in vifs:
            t.append(rf"\fill[otRed!12] ({f2(x - 0.12)},{f2(y0 - 3 * 0.5 - 0.15)}) rectangle ({f2(x + DE_C + 0.12)},{f2(y0 + DE_C + 0.12)});")
        face(t, x, y0, v)
    for k, (nom, ens, coul) in enumerate(lignes):
        y = y0 - (k + 1) * 0.5 + 0.12
        etiq(t, x0 - 0.18, y, f"${nom}$", ancre="east", coul=coul if coul != "otOrange" else "otOrange!85!black", police=MATH)
        for v in sorted(ens):
            t.append(rf"\fill[{coul}] ({f2(x0 + (v - 1) * DE_PAS + DE_C / 2)},{f2(y)}) circle (0.11);")


def cible(t, cx, cy, r=0.75):
    for k, c in enumerate(("otRed!30", "white", "otRed!30", "white")):
        t.append(rf"\filldraw[fill={c}, draw=otRed, line width=0.7pt] ({f2(cx)},{f2(cy)}) circle ({f2(r * (1 - k * 0.25))});")
    t.append(rf"\fill[otRed] ({f2(cx)},{f2(cy)}) circle (0.08);")


def ex3_enonce():
    t = debut()
    des_et_ensembles(t, 0.75, 1.75)
    cible(t, 7.4, 1.5)
    etiq(t, 7.4, 0.6, "tir réussi : 0,8", ancre="north", coul="otRed", police=PETIT)
    return fin(t)


CARRE = 3.6   # carré unité de l'indépendance


def carre_unite(t, x0, y0, region):
    """Carré de côté 1 (3,6 cm) : E = bande verticale de largeur P(E), F = bande horizontale de hauteur P(F).
    region : 'inter' (E et F), 'union' (E ou F) ou 'a_nonb' (E et non F), mise en valeur."""
    a, b = float(EX3_PA) * CARRE, float(EX3_PB) * CARRE
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + CARRE)},{f2(y0 + CARRE)});")
    if region == "union":
        t.append(rf"\fill[otGreen!30] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + a)},{f2(y0 + CARRE)});")
        t.append(rf"\fill[otGreen!30] ({f2(x0 + a)},{f2(y0)}) rectangle ({f2(x0 + CARRE)},{f2(y0 + b)});")
    elif region == "inter":
        t.append(rf"\fill[otRed!30] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + a)},{f2(y0 + b)});")
    else:
        t.append(rf"\fill[otOrange!30] ({f2(x0)},{f2(y0 + b)}) rectangle ({f2(x0 + a)},{f2(y0 + CARRE)});")
    t.append(rf"\draw[otNavy, line width=1.1pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + a)},{f2(y0 + CARRE)});")
    t.append(rf"\draw[otGreenDark, line width=1.1pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + CARRE)},{f2(y0 + b)});")
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + CARRE)},{f2(y0 + CARRE)});")
    # cotes
    t.append(rf"\draw[otNavy, line width=0.6pt, {{Stealth[length=1.4mm]}}-{{Stealth[length=1.4mm]}}] ({f2(x0)},{f2(y0 + CARRE + 0.22)}) -- ({f2(x0 + a)},{f2(y0 + CARRE + 0.22)});")
    etiq(t, x0 + a / 2, y0 + CARRE + 0.3, r"$P(E) = 0{,}4$", ancre="south", coul="otNavy", police=MATH)
    t.append(rf"\draw[otGreenDark, line width=0.6pt, {{Stealth[length=1.4mm]}}-{{Stealth[length=1.4mm]}}] ({f2(x0 - 0.22)},{f2(y0)}) -- ({f2(x0 - 0.22)},{f2(y0 + b)});")
    etiq(t, x0 - 0.3, y0 + b / 2, r"$0{,}25$", ancre="east", coul="otGreenDark", police=MATH)
    etiq(t, x0 + CARRE / 2, y0 - 0.12, "côté 1 : aire = probabilité", ancre="north", coul="otMuted", police=PETIT)


def ex3_corrige(q):
    t = debut()
    if q == 1:
        des_et_ensembles(t, 0.75, 1.75, vifs=sorted(EX3_A & EX3_B))
        legende(t, 6.5, 2.4, [("otGreenDark", r"$A \cap B$ : 2 et 4"), ("otOrange!85!black", r"$A \cap C$ : 4 et 6")], police=PETIT)
        legende(t, 0.3, 0.05, [("otGreenDark", r"$P(A) \times P(B) = \dfrac{1}{2} \times \dfrac{2}{3} = \dfrac{1}{3} = P(A \cap B)$"),
                               ("otOrange!85!black", r"$P(A) \times P(C) = \dfrac{1}{4} \neq \dfrac{1}{3} = P(A \cap C)$")])
    elif q == 2:
        carre_unite(t, 1.6, 0.6, "union")
        t.append(rf"\fill[otRed!45] (1.6,0.6) rectangle ({f2(1.6 + float(EX3_PA) * CARRE)},{f2(0.6 + float(EX3_PB) * CARRE)});")
        legende(t, 5.6, 4.0, [("otRed", r"$P(E \cap F)$"), ("otRed", r"$= 0{,}4 \times 0{,}25$"), ("otRed", r"$= 0{,}1$"),
                              ("otGreenDark", r"$P(E \cup F)$"), ("otGreenDark", r"$= 0{,}55$")])
    elif q == 3:
        carre_unite(t, 1.6, 0.6, "a_nonb")
        legende(t, 5.6, 4.0, [("otOrange!85!black", r"$P(E \cap \overline{F})$"), ("otOrange!85!black", r"$= 0{,}4 - 0{,}1$"),
                              ("otOrange!85!black", r"$= 0{,}3$"), ("otOrange!85!black", r"$= 0{,}4 \times 0{,}75$")])
    else:
        p = EX3_TIR
        dessiner_arbre(t, 0.3, 2.2, p, p, p, "R_1", "R_2", chemins={("R_1", r"\overline{R_2}"), (r"\overline{R_1}", "R_2")},
                       feuilles={("R_1", "R_2"): r"$0{,}64$", ("R_1", r"\overline{R_2}"): r"$0{,}16$",
                                 (r"\overline{R_1}", "R_2"): r"$0{,}16$", (r"\overline{R_1}", r"\overline{R_2}"): r"$0{,}04$"},
                       entetes=("1er tir", "2e tir"))
        legende(t, 0.3, -0.25, [("otRed", r"exactement une fois : $0{,}16 + 0{,}16 = 0{,}32$"),
                                ("otInk", r"au moins une fois : $1 - 0{,}04 = 0{,}96$")])
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : type bac, le test de dépistage
# ---------------------------------------------------------------------------
def personnes(t, x0, y0, n_col=50, n_lig=20, pas=0.15):
    """1 000 personnes : une pastille par personne, les malades en rouge (2 %), réparties régulièrement."""
    malades = int(EX4_M * n_col * n_lig)
    cols = [7, 33, 18, 44, 2, 26, 39, 12, 48, 21, 5, 36, 15, 29, 42, 9, 24, 47, 1, 31]   # un malade par ligne, colonnes dispersées
    rouges = {c + n_col * j for j, c in enumerate(cols)}
    assert len(rouges) == malades
    for k in range(n_col * n_lig):
        i, j = k % n_col, k // n_col
        coul = "otRed" if k in rouges else "otMuted!45"
        t.append(rf"\fill[{coul}] ({f2(x0 + i * pas)},{f2(y0 + j * pas)}) circle ({0.055 if coul == 'otRed' else 0.04});")
    return malades


def ex4_enonce():
    t = debut()
    m = personnes(t, 0.4, 0.4)
    etiq(t, 0.3, 3.45, f"1 000 personnes : {m} malades (en rouge)", ancre="west", coul="otMuted", police=PETIT)
    return fin(t)


def f_ppv(p):
    """P_T(M) quand la maladie touche une proportion p de la population."""
    p = F(p)
    return EX4_SENS * p / (EX4_SENS * p + EX4_FP * (1 - p))


SEUIL = F(1, 2)
P_SEUIL = EX4_FP * SEUIL / (EX4_SENS - SEUIL * (EX4_SENS - EX4_FP))   # p tel que f(p) = 1/2


def ex4_corrige(q):
    t = debut()
    m, s, fp = EX4_M, EX4_SENS, EX4_FP
    ent = ("personne", "test")
    if q == 1:
        dessiner_arbre(t, 0.3, 2.2, m, s, fp, "M", "T", chemins={("M", "T")}, feuilles={("M", "T"): r"$0{,}02 \times 0{,}95 = 0{,}019$"}, entetes=ent)
    elif q == 2:
        dessiner_arbre(t, 0.3, 2.2, m, s, fp, "M", "T", chemins={("M", "T"), (r"\overline{M}", "T")},
                       feuilles={("M", "T"): r"$0{,}019$", (r"\overline{M}", "T"): r"$0{,}98 \times 0{,}03 = 0{,}029\,4$"}, entetes=ent)
        legende(t, 0.3, -0.25, [("otRed", r"$P(T) = 0{,}019 + 0{,}029\,4 = 0{,}048\,4$")])
    elif q == 3:
        # sur 10 000 personnes : 484 tests positifs, dont 190 malades et 294 sains (barre à l'échelle)
        vrais, faux_ = int(EX4_POP * m * s), int(EX4_POP * (1 - m) * fp)
        L = 8.0
        wv = L * F(vrais, vrais + faux_)
        t.append(rf"\filldraw[fill=otRed!25, draw=otRed, line width=0.9pt] (0.3,1.6) rectangle ({f2(0.3 + wv)},2.4);")
        t.append(rf"\filldraw[fill=otNavy!12, draw=otNavy, line width=0.9pt] ({f2(0.3 + wv)},1.6) rectangle ({f2(0.3 + L)},2.4);")
        etiq(t, 0.3 + float(wv) / 2, 2.0, f"{vrais} malades", police=TXT, coul="otRed")
        etiq(t, 0.3 + float(wv) + float(L - wv) / 2, 2.0, f"{faux_} personnes saines", police=TXT, coul="otNavy")
        etiq(t, 0.3, 2.55, f"sur 10 000 personnes : {vrais + faux_} tests positifs", ancre="south west", coul="otMuted", police=PETIT)
        legende(t, 0.3, 1.3, [("otRed", r"$P_T(M) = \dfrac{0{,}019}{0{,}048\,4} \approx 0{,}393$")])
    else:
        # courbe de f(p) = 0,95p / (0,92p + 0,03) pour p de 0 à 0,1
        X0, Y0, KX, KY = 0.9, 0.6, 70.0, 3.2
        t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(X0)},{f2(Y0)}) -- ({f2(X0 + 0.1 * KX + 0.4)},{f2(Y0)});")
        t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(X0)},{f2(Y0)}) -- ({f2(X0)},{f2(Y0 + KY + 0.35)});")
        for k in range(0, 11, 2):
            x = X0 + k / 100 * KX
            t.append(rf"\draw[otInk, line width=0.7pt] ({f2(x)},{f2(Y0 - 0.08)}) -- ({f2(x)},{f2(Y0 + 0.08)});")
            etiq(t, x, Y0 - 0.12, f"${dec(F(k, 100))}$" if k else "$0$", ancre="north", police=r"\fontsize{9}{11}\selectfont")
        for v in (F(1, 2), F(1)):
            y = Y0 + float(v) * KY
            t.append(rf"\draw[otInk, line width=0.7pt] ({f2(X0 - 0.08)},{f2(y)}) -- ({f2(X0 + 0.08)},{f2(y)});")
            etiq(t, X0 - 0.12, y, f"${dec(v)}$", ancre="east", police=r"\fontsize{9}{11}\selectfont")
        pts = [(X0 + float(F(k, 1000)) * KX, Y0 + float(f_ppv(F(k, 1000))) * KY) for k in range(0, 101)]
        t.append(r"\draw[otNavy, line width=1.4pt] " + " -- ".join(f"({f2(x)},{f2(y)})" for x, y in pts) + ";")
        ys = Y0 + float(SEUIL) * KY
        xs = X0 + float(P_SEUIL) * KX
        t.append(rf"\draw[otRed, line width=0.8pt, dash pattern=on 3pt off 2pt] ({f2(X0)},{f2(ys)}) -- ({f2(X0 + 0.1 * KX)},{f2(ys)});")
        t.append(rf"\draw[otRed, line width=0.8pt, dash pattern=on 3pt off 2pt] ({f2(xs)},{f2(Y0)}) -- ({f2(xs)},{f2(ys)});")
        t.append(rf"\fill[otRed] ({f2(xs)},{f2(ys)}) circle (2.4pt);")
        xm, ym = X0 + float(EX4_M) * KX, Y0 + float(f_ppv(EX4_M)) * KY
        t.append(rf"\fill[otOrange] ({f2(xm)},{f2(ym)}) circle (2.4pt);")
        legende(t, 4.3, 1.95, [("otOrange!85!black", r"$p = 0{,}02$ : $P_T(M) \approx 0{,}393$"),
                               ("otRed", r"$P_T(M) = 0{,}5$ pour $p \approx 0{,}031$")], police=PETIT)
        etiq(t, X0 + 0.1 * KX + 0.45, Y0, "$p$", ancre="west", police=MATH)
        etiq(t, X0 + 0.15, Y0 + KY + 0.3, r"$P_T(M)$", ancre="west", coul="otNavy", police=MATH)
    return fin(t)


def carte():
    t = [r"\begin{tikzpicture}[x=1cm,y=1cm]"]
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15}{18}\selectfont] at (0.45,4.75) {Probabilités conditionnelles};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 1re};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Tableau croisé", "Arbre pondéré", "Indépendance", "Type bac : dépistage"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petit arbre décoratif
    x0, y0 = 5.6, 1.9
    for dy in (0.9, -0.9):
        t.append(rf"\draw[otNavy, line width=1.2pt] ({x0},{y0}) -- ({x0 + 1.2},{y0 + dy});")
        for dy2 in (0.4, -0.4):
            t.append(rf"\draw[otNavy, line width=1.2pt] ({x0 + 1.4},{y0 + dy}) -- ({x0 + 2.6},{y0 + dy + dy2});")
    t.append(rf"\draw[otRed, line width=2pt] ({x0},{y0}) -- ({x0 + 1.2},{y0 + 0.9}) ({x0 + 1.4},{y0 + 0.9}) -- ({x0 + 2.6},{y0 + 1.3});")
    t.append(rf"\fill[otInk] ({x0},{y0}) circle (2pt);")
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


FIGURES = {
    "tableau-croise-600-eleves-demi-pensionnaires-et-association-sportive": ex1_enonce(),
    "tableau-croise-complete-effectifs-156-et-444": ex1_corrige(1),
    "probabilite-intersection-d-et-s-0-18": ex1_corrige(2),
    "probabilite-conditionnelle-p-d-de-s-0-3-et-0-2": ex1_corrige(3),
    "probabilite-conditionnelle-p-s-de-d-9-sur-13": ex1_corrige(4),
    "batteries-fournisseur-a-70-pour-cent-et-b-30-pour-cent": ex2_enonce(),
    "arbre-pondere-fournisseur-et-batterie-defectueuse": ex2_corrige(1),
    "arbre-chemin-a-et-d-probabilite-0-014": ex2_corrige(2),
    "formule-des-probabilites-totales-p-d-0-029": ex2_corrige(3),
    "probabilite-p-d-de-a-14-sur-29-formule-de-bayes": ex2_corrige(4),
    "de-a-pair-b-au-plus-4-c-au-moins-4-et-cible": ex3_enonce(),
    "evenements-independants-a-et-b-mais-pas-a-et-c": ex3_corrige(1),
    "carre-unite-p-e-inter-f-0-1-et-p-e-union-f-0-55": ex3_corrige(2),
    "e-et-non-f-independants-0-3": ex3_corrige(3),
    "arbre-deux-tirs-independants-exactement-un-0-32": ex3_corrige(4),
    "depistage-1000-personnes-dont-20-malades": ex4_enonce(),
    "arbre-depistage-malade-et-test-positif-0-019": ex4_corrige(1),
    "probabilite-test-positif-0-0484": ex4_corrige(2),
    "sur-484-tests-positifs-190-malades-p-t-de-m-0-393": ex4_corrige(3),
    "courbe-p-t-de-m-selon-la-proportion-de-malades-seuil-0-031": ex4_corrige(4),
    "carte-exercices-probabilites-conditionnelles-premiere": carte(),
}
