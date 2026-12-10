# -*- coding: utf-8 -*-
"""Figures de la page « Problèmes de maths corrigés : CM1 ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/problemes-cm1 --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
dessins sont fidèles aux données ci-dessous : schémas en barres à la même
échelle (une barre a la longueur de la quantité qu'elle représente), pots,
lots et cagettes dessinés en nombre exact, droites graduées et table du robot
à l'échelle. ../verifier.py relit ces données et les compare à la page.

La page a 3 exercices : ex1_* (problème à étapes : bouchons de
l'association), ex2_* (division : miel de l'apicultrice) et ex3_* (synthèse :
robot de la classe, proportionnalité).
"""
PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
GROS = r"\otRegular\fontsize{12}{14}\selectfont"
TAB = r"\otRegular\fontsize{9.5}{11}\selectfont"
FLECHE = "-{Stealth[length=2.2mm]}"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_CE1, EX1_FOIS, EX1_DE_PLUS, EX1_SAC = 845, 3, 1270, 6000          # bouchons
EX2_POTS, EX2_LOT, EX2_PRIX, EX2_CAGETTE, EX2_JOURS = 166, 6, 12, 8, 3  # pots, pots par lot, € le lot, pots par cagette, jours
EX3_DUREE, EX3_DISTANCE, EX3_TABLE = 4, 28, 150                         # s, cm, cm

NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange!90!black", "otRed"
S1 = 0.0011                                  # exercice 1 : 1 bouchon = 0,0011 cm (les quatre schémas)
CM1 = EX1_FOIS * EX1_CE1
CM2 = EX1_CE1 + EX1_DE_PLUS
TOTAL1 = EX1_CE1 + CM1 + CM2
LOTS, HORS_LOT = divmod(EX2_POTS, EX2_LOT)
PLEINES, RESTE_CAG = divmod(EX2_POTS, EX2_CAGETTE)
PAR_JOUR = LOTS // EX2_JOURS
UNE_S = EX3_DISTANCE // EX3_DUREE            # cm parcourus en 1 seconde
SECONDES, RESTE3 = divmod(EX3_TABLE, UNE_S)


def f2(x):
    return f"{float(x):.3f}"


def lx(n):
    """Entier en LaTeX : 1\\,270 (espace fine dès 4 chiffres)."""
    s = str(n)
    return r"\,".join([s[max(0, i - 3):i] for i in range(len(s), 0, -3)][::-1]) if len(s) >= 4 else s


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt] at ({f2(x)},{f2(y)}) {{{texte}}};")


def deux_lignes(a, b):
    return rf"\begin{{tabular}}{{@{{}}c@{{}}}}{a}\\{b}\end{{tabular}}"


def barre(t, xa, xb, y, h, fond, bord="otInk", style=""):
    """Morceau de barre d'un schéma en barres, de xa à xb (longueur = quantité × échelle)."""
    t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.8pt{style}] ({f2(xa)},{f2(y)}) rectangle ({f2(xb)},{f2(y + h)});")


def accolade_haut(t, xa, xb, y, texte, coul="otInk", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y + 0.2, texte, ancre="south", coul=coul, police=police)


def accolade_bas(t, xa, xb, y, texte, coul="otInk", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt, mirror}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y - 0.2, texte, ancre="north", coul=coul, police=police)


def saut(t, xa, xb, y, h, texte, coul=VERT, style="", police=PETIT):
    t.append(rf"\draw[{coul}, line width=1.0pt{style}, {FLECHE}] ({f2(xa)},{f2(y)}) .. controls ({f2(xa)},{f2(y + h)}) and ({f2(xb)},{f2(y + h)}) .. ({f2(xb)},{f2(y)});")
    if texte:
        etiq(t, (xa + xb) / 2, y + 0.75 * h, texte, ancre="south", coul=coul, police=police)


def cellule(t, x, y, larg, haut, texte="", fond="white", police=TAB, coul="otInk"):
    t.append(rf"\filldraw[fill={fond}, draw=otMuted!70, line width=0.6pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + larg)},{f2(y + haut)});")
    if texte != "":
        etiq(t, x + larg / 2, y + haut / 2, texte, coul=coul, police=police)


# ---------------------------------------------------------------------------
# Exercice 1 : les bouchons de l'association
# ---------------------------------------------------------------------------
def sac(t, xc, yb, w, h, fond, bord):
    """Sac fermé par un lien : trapèze arrondi, plus large en bas."""
    t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.9pt, rounded corners=5pt] ({f2(xc - w / 2)},{f2(yb)}) -- ({f2(xc + w / 2)},{f2(yb)}) "
             rf"-- ({f2(xc + 0.36 * w)},{f2(yb + h)}) -- ({f2(xc - 0.36 * w)},{f2(yb + h)}) -- cycle;")
    t.append(rf"\draw[{bord}, line width=0.9pt] ({f2(xc - 0.16)},{f2(yb + h + 0.14)}) -- ({f2(xc)},{f2(yb + h)}) -- ({f2(xc + 0.16)},{f2(yb + h + 0.14)});")


def ex1_enonce():
    t = debut()
    for xc, classe, contenu, sous, fond, bord in (
            (1.0, "CE1", f"${EX1_CE1}$", None, "otNavy!18", NAVY),
            (3.1, "CM1", "?", deux_lignes(f"${EX1_FOIS}$ fois plus", "que les CE1"), "otOrange!22", ORANGE),
            (5.2, "CM2", "?", deux_lignes(f"${lx(EX1_DE_PLUS)}$ de plus", "que les CE1"), "otGreenDark!18", VERT)):
        sac(t, xc, 1.6, 1.3, 1.4, fond, bord)
        etiq(t, xc, 2.2, contenu, coul=bord, police=GROS)
        etiq(t, xc, 1.45, classe, ancre="north", coul="otInk", police=GRAS)
        if sous:
            etiq(t, xc, 1.0, sous, ancre="north", coul=bord, police=PETIT)
    sac(t, 7.6, 1.2, 2.3, 2.1, "otMuted!12", "otInk!70")
    etiq(t, 7.6, 2.15, deux_lignes(f"${lx(EX1_SAC)}$", "bouchons"), coul="otInk", police=TXT)
    etiq(t, 7.6, 1.05, "le grand sac", ancre="north", coul="otInk", police=GRAS)
    return fin(t)


def ex1_corrige(q):
    t = debut()
    h = 0.55
    X = lambda v, x0: x0 + v * S1  # noqa: E731
    if q == 1:
        x0, y1, y2 = 1.3, 2.3, 1.2
        etiq(t, x0 - 0.15, y1 + h / 2, "CE1", ancre="east", coul="otInk", police=GRAS)
        etiq(t, x0 - 0.15, y2 + h / 2, "CM1", ancre="east", coul="otInk", police=GRAS)
        barre(t, x0, X(EX1_CE1, x0), y1, h, "otNavy!22")
        etiq(t, X(EX1_CE1 / 2, x0), y1 + h / 2, f"${EX1_CE1}$", coul=NAVY)
        for k in range(EX1_FOIS):
            barre(t, X(k * EX1_CE1, x0), X((k + 1) * EX1_CE1, x0), y2, h, "otOrange!30")
            etiq(t, X((k + 0.5) * EX1_CE1, x0), y2 + h / 2, f"${EX1_CE1}$", coul=ORANGE)
        t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 2pt] ({f2(X(EX1_CE1, x0))},{f2(y1)}) -- ({f2(X(EX1_CE1, x0))},{f2(y2 + h)});")
        accolade_bas(t, x0, X(CM1, x0), y2 - 0.08, rf"${EX1_FOIS} \times {EX1_CE1} = {lx(CM1)}$", coul=ORANGE, police=TXT)
    elif q == 2:
        x0, ys = 1.3, (3.05, 2.0, 0.95)
        for nom, y in zip(("CE1", "CM1", "CM2"), ys):
            etiq(t, x0 - 0.15, y + h / 2, nom, ancre="east", coul="otInk", police=GRAS)
        barre(t, x0, X(EX1_CE1, x0), ys[0], h, "otNavy!22")
        etiq(t, X(EX1_CE1 / 2, x0), ys[0] + h / 2, f"${EX1_CE1}$", coul=NAVY)
        barre(t, x0, X(CM1, x0), ys[1], h, "otOrange!30")
        etiq(t, X(CM1 / 2, x0), ys[1] + h / 2, f"${lx(CM1)}$", coul=ORANGE)
        barre(t, x0, X(EX1_CE1, x0), ys[2], h, "otNavy!22")
        etiq(t, X(EX1_CE1 / 2, x0), ys[2] + h / 2, f"${EX1_CE1}$", coul=NAVY)
        barre(t, X(EX1_CE1, x0), X(CM2, x0), ys[2], h, "otGreenDark!22")
        etiq(t, X(EX1_CE1 + EX1_DE_PLUS / 2, x0), ys[2] + h / 2, f"${lx(EX1_DE_PLUS)}$", coul=VERT)
        accolade_bas(t, X(EX1_CE1, x0), X(CM2, x0), ys[2] - 0.08, f"${lx(EX1_DE_PLUS)}$ de plus", coul=VERT)
        etiq(t, X(CM1, x0) + 0.15, ys[2] + h / 2, rf"${EX1_CE1} + {lx(EX1_DE_PLUS)} = {lx(CM2)}$", ancre="west", coul=VERT)
        t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 2pt] ({f2(X(CM1, x0))},{f2(ys[1])}) -- ({f2(X(CM1, x0))},{f2(ys[2] + h)});")
        etiq(t, 0.2, -0.1, rf"${lx(CM1)} > {lx(CM2)}$ : les CM1 en ont rassemblé le plus", ancre="west", coul="otInk")
    else:
        x0, y = 0.9, 1.6
        xs = [x0]
        for v, fond, coul in ((EX1_CE1, "otNavy!22", NAVY), (CM1, "otOrange!30", ORANGE), (CM2, "otGreenDark!22", VERT)):
            xs.append(xs[-1] + v * S1)
            barre(t, xs[-2], xs[-1], y, h, fond)
            etiq(t, (xs[-2] + xs[-1]) / 2, y + h / 2, f"${lx(v)}$", coul=coul)
        xf = X(EX1_SAC, x0)
        barre(t, xs[-1], xf, y, h, "white", bord=ROUGE, style=", dash pattern=on 2pt off 1.5pt")
        accolade_haut(t, x0, xf, y + h + 0.08, f"le grand sac : ${lx(EX1_SAC)}$ bouchons", police=TXT)
        accolade_bas(t, x0, xs[-1], y - 0.08, rf"${EX1_CE1} + {lx(CM1)} + {lx(CM2)} = {lx(TOTAL1)}$", police=TXT)
        accolade_bas(t, xs[-1], xf, y - 0.08, deux_lignes("il manque", f"${EX1_SAC - TOTAL1}$"), coul=ROUGE)
        etiq(t, x0, 0.2, rf"${lx(EX1_SAC)} - {lx(TOTAL1)} = {EX1_SAC - TOTAL1}$", ancre="west", coul=ROUGE)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : le miel de l'apicultrice
# ---------------------------------------------------------------------------
def pot_vu_de_cote(t, x, y, s=1.0):
    """Pot de miel vu de côté : corps doré et couvercle rouge (x au centre, y en bas)."""
    t.append(rf"\filldraw[fill=otOrange!55, draw=otOrange!80!black, line width=0.6pt, rounded corners=2pt] ({f2(x - 0.24 * s)},{f2(y)}) rectangle ({f2(x + 0.24 * s)},{f2(y + 0.52 * s)});")
    t.append(rf"\filldraw[fill=otRed!50, draw=otRed!70!black, line width=0.6pt] ({f2(x - 0.27 * s)},{f2(y + 0.52 * s)}) rectangle ({f2(x + 0.27 * s)},{f2(y + 0.64 * s)});")


def pot(t, x, y, r=0.055):
    """Pot de miel vu de dessus (un disque) : c'est lui que l'on compte."""
    t.append(rf"\filldraw[fill=otOrange!55, draw=otOrange!80!black, line width=0.4pt] ({f2(x)},{f2(y)}) circle ({f2(r)});")


def place_vide(t, x, y, r=0.055):
    t.append(rf"\draw[otMuted, line width=0.4pt, dash pattern=on 1pt off 1pt] ({f2(x)},{f2(y)}) circle ({f2(r)});")


LW, LH = 0.62, 0.44                          # un lot (6 pots : 3 sur 2)
CW, CH = 0.84, 0.44                          # une cagette (8 pots : 4 sur 2)


def lot(t, x, y, coul=NAVY):
    t.append(rf"\draw[{coul}, line width=0.7pt, rounded corners=2pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + LW)},{f2(y + LH)});")
    for k in range(EX2_LOT):
        pot(t, x + 0.13 + 0.18 * (k % 3), y + 0.12 + 0.2 * (k // 3))


def cagette(t, x, y, n, style=""):
    t.append(rf"\filldraw[fill=otOrange!10, draw=otOrange!60!black, line width=0.8pt{style}] ({f2(x)},{f2(y)}) rectangle ({f2(x + CW)},{f2(y + CH)});")
    for k in range(EX2_CAGETTE):
        (pot if k < n else place_vide)(t, x + 0.14 + 0.187 * (k % 4), y + 0.12 + 0.2 * (k // 4))


def ex2_enonce():
    t = debut()
    pot_vu_de_cote(t, 1.0, 1.35, s=2.0)
    etiq(t, 1.0, 1.2, deux_lignes(f"${EX2_POTS}$ pots", "de miel"), ancre="north", coul=ORANGE, police=TXT)
    lot(t, 3.0, 1.75)
    etiq(t, 3.0 + LW / 2, 1.6, deux_lignes(f"un lot de ${EX2_LOT}$ pots", f"${EX2_PRIX}$ € le lot"), ancre="north", coul=NAVY, police=TXT)
    cagette(t, 5.6, 1.75, EX2_CAGETTE)
    etiq(t, 5.6 + CW / 2, 1.6, deux_lignes("une cagette", f"de ${EX2_CAGETTE}$ pots"), ancre="north", coul=ORANGE, police=TXT)
    return fin(t)


def ex2_corrige(q):
    t = debut()
    if q == 1:
        x0, ytop, px, py, par = 0.4, 2.7, 0.74, 0.56, 9
        for k in range(LOTS):
            lot(t, x0 + (k % par) * px, ytop - (k // par) * py)
        rangs = (LOTS + par - 1) // par
        etiq(t, x0 + (par * px - (px - LW)) / 2, ytop + LH + 0.12, f"${LOTS}$ lots de ${EX2_LOT}$ pots", ancre="south", coul=NAVY)
        xr, yr = x0 + par * px + 0.2, ytop - (rangs - 1) * py
        t.append(rf"\draw[{ORANGE}, line width=0.7pt, dash pattern=on 2pt off 1.5pt, rounded corners=2pt] ({f2(xr)},{f2(yr)}) rectangle ({f2(xr + 0.44)},{f2(yr + LH)});")
        for k in range(HORS_LOT):
            pot(t, xr + 0.13 + 0.18 * (k % 2), yr + 0.12 + 0.2 * (k // 2))
        etiq(t, xr + 0.22, yr - 0.1, deux_lignes(f"${HORS_LOT}$ pots", "hors lot"), ancre="north", coul=ORANGE, police=PETIT)
        etiq(t, x0, yr - 0.45, rf"${EX2_POTS} = {EX2_LOT} \times {LOTS} + {HORS_LOT}$, avec ${HORS_LOT} < {EX2_LOT}$", ancre="west", coul="otInk")
    elif q == 2:
        x0, ytop, px, py, par = 0.4, 2.7, 0.96, 0.58, 7
        n = PLEINES + (1 if RESTE_CAG else 0)
        for k in range(n):
            x, y = x0 + (k % par) * px, ytop - (k // par) * py
            if k < PLEINES:
                cagette(t, x, y, EX2_CAGETTE)
            else:
                cagette(t, x, y, RESTE_CAG, style=f", draw={ORANGE}, dash pattern=on 2pt off 1.5pt")
                etiq(t, x + CW + 0.1, y + CH / 2, f"${RESTE_CAG}$ pots", ancre="west", coul=ORANGE, police=PETIT)
        rangs = (n + par - 1) // par
        etiq(t, x0 + (par * px - (px - CW)) / 2, ytop + CH + 0.12, f"${PLEINES}$ cagettes pleines de ${EX2_CAGETTE}$ pots, et une de plus", ancre="south", coul="otInk")
        yb = ytop - (rangs - 1) * py
        etiq(t, x0, yb - 0.4, rf"${EX2_POTS} = {EX2_CAGETTE} \times {PLEINES} + {RESTE_CAG}$ : ${PLEINES} + 1 = {n}$ cagettes", ancre="west", coul="otInk")
    else:
        wcol, x0, ytop = 2.42, 0.3, 2.85
        lw, lh, px, py = 0.6, 0.42, 0.7, 0.52
        for j in range(EX2_JOURS):
            xc = x0 + j * (wcol + 0.25)
            t.append(rf"\filldraw[fill=otNavy!5, draw=otNavy!50, line width=0.7pt, rounded corners=3pt] ({f2(xc)},{f2(ytop - 2 * py - 0.16)}) rectangle ({f2(xc + wcol)},{f2(ytop + lh + 0.5)});")
            etiq(t, xc + wcol / 2, ytop + lh + 0.27, f"jour ${j + 1}$", coul=NAVY, police=GRAS)
            for k in range(PAR_JOUR):
                xl, yl = xc + 0.16 + (k % 3) * px, ytop - (k // 3) * py
                t.append(rf"\draw[{NAVY}, line width=0.7pt, rounded corners=2pt] ({f2(xl)},{f2(yl)}) rectangle ({f2(xl + lw)},{f2(yl + lh)});")
                for i in range(EX2_LOT):
                    pot(t, xl + 0.12 + 0.18 * (i % 3), yl + 0.11 + 0.2 * (i // 3), r=0.05)
        yb = ytop - 2 * py - 0.16
        etiq(t, x0, yb - 0.38, rf"${LOTS} \div {EX2_JOURS} = {PAR_JOUR}$ lots par jour ; ${PAR_JOUR} \times {EX2_PRIX} = {PAR_JOUR * EX2_PRIX}$ € par jour", ancre="west", coul="otInk")
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : le robot de la classe
# ---------------------------------------------------------------------------
ROBOT = 8          # longueur du robot dessiné (cm) : il n'est pas dans le texte, mais il est à l'échelle
U3 = 0.044         # échelle de la table entière : 1 cm réel = 0,044 cm sur le dessin
UZ = 0.18          # échelle du « vu de plus près » (question 3)
ZOOM = (120, 160)  # portion de la table vue de plus près (cm depuis le départ de l’avant du robot)


def robot(t, xa, y, larg, style=""):
    """Robot vu de côté : avant en xa, roues posées sur la hauteur y, longueur dessinée larg."""
    s, x = larg / 0.6, xa - larg / 2
    t.append(rf"\filldraw[fill=otNavy!25, draw=otNavy, line width=0.8pt, rounded corners={f2(min(3, 5 * s))}pt{style}] ({f2(x - 0.3 * s)},{f2(y + 0.1 * s)}) rectangle ({f2(x + 0.3 * s)},{f2(y + 0.5 * s)});")
    for dx in (-0.17, 0.17):
        t.append(rf"\filldraw[fill=otInk!70, draw=otInk, line width=0.5pt{style}] ({f2(x + dx * s)},{f2(y + 0.08 * s)}) circle ({f2(0.08 * s)});")
    for dx in (-0.1, 0.1):
        t.append(rf"\filldraw[fill=white, draw=otNavy, line width=0.5pt{style}] ({f2(x + dx * s)},{f2(y + 0.34 * s)}) circle ({f2(0.05 * s)});")
    t.append(rf"\draw[otNavy, line width=0.8pt] ({f2(x)},{f2(y + 0.5 * s)}) -- ({f2(x)},{f2(y + 0.64 * s)});")
    return y + 0.5 * s                       # haut de la caisse


def regle(t, x0, y, u, debut_cm, fin_cm, pas_grand, pas_petit=None, etiquettes=True):
    """Droite graduée en cm : x0 est l'abscisse de debut_cm, u la longueur d'un cm."""
    X = lambda v: x0 + (v - debut_cm) * u  # noqa: E731
    t.append(rf"\draw[otInk, line width=0.9pt, {FLECHE}] ({f2(X(debut_cm))},{f2(y)}) -- ({f2(X(fin_cm) + 0.35)},{f2(y)});")
    if pas_petit:
        for v in range(debut_cm, fin_cm + 1, pas_petit):
            if (v - debut_cm) % pas_grand:
                t.append(rf"\draw[otInk, line width=0.5pt] ({f2(X(v))},{f2(y - 0.07)}) -- ({f2(X(v))},{f2(y + 0.07)});")
    for v in range(debut_cm, fin_cm + 1, pas_grand):
        t.append(rf"\draw[otInk, line width=0.9pt] ({f2(X(v))},{f2(y - 0.14)}) -- ({f2(X(v))},{f2(y + 0.14)});")
        if etiquettes:
            etiq(t, X(v), y - 0.19, f"${v}$", ancre="north", coul="otInk", police=PETIT)
    return X


def planche(t, xa, xb, y, ep=0.15, ouverte=False):
    """Plateau de la table, de xa à xb, dessus à la hauteur y ; ouverte : coupé à gauche (vu de près)."""
    if ouverte:
        t.append(rf"\fill[otOrange!25] ({f2(xa)},{f2(y - ep)}) rectangle ({f2(xb)},{f2(y)});")
        t.append(rf"\draw[otOrange!60!black, line width=0.9pt] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)}) -- ({f2(xb)},{f2(y - ep)}) -- ({f2(xa)},{f2(y - ep)});")
    else:
        t.append(rf"\filldraw[fill=otOrange!25, draw=otOrange!60!black, line width=0.9pt] ({f2(xa)},{f2(y - ep)}) rectangle ({f2(xb)},{f2(y)});")


def ex3_enonce():
    t = debut()
    X = lambda v: 1.0 + v * U3  # noqa: E731
    yt = 1.15                                # dessus de la table
    planche(t, X(-14), X(EX3_TABLE), yt)
    for xp in (X(-14) + 0.15, X(EX3_TABLE) - 0.15):
        t.append(rf"\draw[otOrange!60!black, line width=1.6pt] ({f2(xp)},{f2(yt - 0.15)}) -- ({f2(xp)},{f2(yt - 0.7)});")
    haut = robot(t, X(0), yt, ROBOT * U3)
    robot(t, X(EX3_DISTANCE), yt, ROBOT * U3, style=", dash pattern=on 1.5pt off 1pt")
    y28, y150 = 1.78, 2.6
    for xg, y0, y1 in ((X(0), haut, y150), (X(EX3_DISTANCE), haut, y28), (X(EX3_TABLE), yt, y150)):
        t.append(rf"\draw[otMuted, line width=0.5pt, dash pattern=on 1.5pt off 1.5pt] ({f2(xg)},{f2(y0)}) -- ({f2(xg)},{f2(y1)});")
    t.append(rf"\draw[{VERT}, line width=1.0pt, {FLECHE}] ({f2(X(0))},{f2(y28)}) -- ({f2(X(EX3_DISTANCE))},{f2(y28)});")
    etiq(t, X(0) + 0.1, y28 + 0.08, f"${EX3_DISTANCE}$ cm en ${EX3_DUREE}$ secondes", ancre="south west", coul=VERT)
    t.append(rf"\draw[otInk!70, line width=0.8pt, {{Stealth[length=2.2mm]}}-{{Stealth[length=2.2mm]}}] ({f2(X(0))},{f2(y150)}) -- ({f2(X(EX3_TABLE))},{f2(y150)});")
    etiq(t, (X(0) + X(EX3_TABLE)) / 2, y150 + 0.08, f"${EX3_TABLE}$ cm entre l’avant du robot et le bord", ancre="south", coul="otInk")
    return fin(t)


def ex3_corrige(q):
    t = debut()
    if q == 1:
        cols = (EX3_DUREE, 2 * EX3_DUREE, 3 * EX3_DUREE)
        x0, l0, lc, hc, y0 = 0.4, 2.5, 1.15, 0.55, 1.5
        xs = [x0 + l0 + j * lc for j in range(3)]
        cellule(t, x0, y0 + hc, l0, hc, "durée (s)", fond="otNavy!8")
        cellule(t, x0, y0, l0, hc, "distance (cm)", fond="otNavy!8")
        for j, d in enumerate(cols):
            fond = "white" if j == 0 else "otGreenDark!12"
            cellule(t, xs[j], y0 + hc, lc, hc, f"${d}$", fond=fond)
            cellule(t, xs[j], y0, lc, hc, f"${d // EX3_DUREE * EX3_DISTANCE}$", fond=fond)
        a, b = xs[0] + lc / 2, xs[1] + lc / 2
        saut(t, a, b - 0.06, y0 + 2 * hc + 0.05, 0.55, r"$\times 2$", police=TXT)
        t.append(rf"\draw[{VERT}, line width=1.0pt, {FLECHE}] ({f2(a)},{f2(y0 - 0.05)}) .. controls ({f2(a)},{f2(y0 - 0.6)}) and ({f2(b - 0.06)},{f2(y0 - 0.6)}) .. ({f2(b - 0.06)},{f2(y0 - 0.05)});")
        etiq(t, (a + b) / 2, y0 - 0.5, r"$\times 2$", ancre="north", coul=VERT, police=TXT)
        etiq(t, x0, 0.25, rf"${3 * EX3_DUREE} = {EX3_DUREE} + {2 * EX3_DUREE}$, donc ${EX3_DISTANCE} + {2 * EX3_DISTANCE} = {3 * EX3_DISTANCE}$ cm", ancre="west", coul="otInk")
    elif q == 2:
        y = 1.5
        n = 9
        X = regle(t, 0.5, y, 0.1, 0, 70, UNE_S)
        etiq(t, X(70) + 0.45, y, "cm", ancre="west", coul="otMuted", police=PETIT)
        for k in range(n):
            saut(t, X(k * UNE_S), X((k + 1) * UNE_S) - 0.02, y + 0.06, 0.42, f"$+{UNE_S}$")
        accolade_bas(t, X(0), X(n * UNE_S), y - 0.55, rf"${n} \times {UNE_S} = {n * UNE_S}$ cm en ${n}$ secondes", coul=VERT, police=TXT)
        etiq(t, X(0), y + 0.95, rf"${EX3_DISTANCE} \div {EX3_DUREE} = {UNE_S}$ : ${UNE_S}$ cm en $1$ seconde", ancre="west", coul="otInk")
    else:
        k1 = SECONDES * UNE_S
        # en haut : la table entière, à l'échelle U3
        X = lambda v: 1.0 + v * U3  # noqa: E731
        yt = 3.95
        planche(t, X(-14), X(EX3_TABLE), yt)
        robot(t, X(0), yt, ROBOT * U3, style=", dash pattern=on 1.5pt off 1pt")
        haut = robot(t, X(k1), yt, ROBOT * U3)
        accolade_haut(t, X(0), X(k1), yt + 0.65, rf"en ${SECONDES}$ secondes : ${UNE_S} \times {SECONDES} = {k1}$ cm", coul=VERT, police=TXT)
        za, zb = ZOOM                         # le cadre du haut montre exactement le « vu de plus près »
        t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 1.5pt] ({f2(X(za))},{f2(yt - 0.3)}) rectangle ({f2(X(zb))},{f2(yt + 0.55)});")
        # en bas : vu de plus près, à l'échelle UZ
        fx0, fy0, fy1 = 0.6, 0.55, 3.3
        fx1 = fx0 + (zb - za) * UZ
        Z = lambda v: fx0 + (v - za) * UZ  # noqa: E731
        t.append(rf"\draw[otMuted, line width=0.6pt, dash pattern=on 2pt off 1.5pt] ({f2(fx0)},{f2(fy0)}) rectangle ({f2(fx1)},{f2(fy1)});")
        xm = (X(za) + X(zb)) / 2
        t.append(rf"\draw[otMuted, line width=0.6pt, {FLECHE}] ({f2(xm)},{f2(yt - 0.3)}) -- ({f2(xm)},{f2(fy1)});")
        etiq(t, fx0 + 0.15, fy1 - 0.12, "vu de plus près", ancre="north west", coul="otMuted", police=PETIT)
        yz = 1.65
        planche(t, fx0, Z(EX3_TABLE), yz, ep=0.16, ouverte=True)
        hz = robot(t, Z(k1), yz, ROBOT * UZ)
        ya = (yz + hz) / 2
        t.append(rf"\draw[{ROUGE}, line width=1.0pt, dash pattern=on 2.5pt off 1.5pt, {FLECHE}] ({f2(Z(k1) + 0.06)},{f2(ya)}) -- ({f2(Z(k1 + UNE_S))},{f2(ya)});")
        etiq(t, Z(k1) + 0.12, ya + 0.1, deux_lignes(f"${UNE_S}$ cm de plus :", "trop loin"), ancre="south west", coul=ROUGE, police=PETIT)
        accolade_bas(t, Z(k1), Z(EX3_TABLE), yz - 0.24, rf"${EX3_TABLE} - {k1} = {RESTE3}$ cm", coul=ROUGE, police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Problèmes};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · CM1};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Problèmes à étapes", "Diviser : quotient et reste", "Synthèse : le robot de la classe"]
    for k, th in enumerate(themes):
        y = 2.9 - 0.7 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petit schéma en barres : une part, puis trois fois plus
    barre(t, 5.7, 6.5, 4.45, 0.4, "otNavy!22")
    for k in range(3):
        barre(t, 5.7 + 0.8 * k, 6.5 + 0.8 * k, 3.85, 0.4, "otOrange!30")
    accolade_bas(t, 5.7, 8.1, 3.77, r"$\times 3$", coul=VERT, police=GRAS)
    return fin(t)


FIGURES = {
    "bouchons-des-ce1-cm1-et-cm2": ex1_enonce(),
    "cm1-3-fois-845-egal-2535": ex1_corrige(1),
    "cm2-845-plus-1270-egal-2115": ex1_corrige(2),
    "sac-de-6000-il-manque-505": ex1_corrige(3),
    "pots-de-miel-lots-et-cagettes": ex2_enonce(),
    "166-pots-27-lots-de-6-reste-4": ex2_corrige(1),
    "21-cagettes-pour-166-pots": ex2_corrige(2),
    "27-lots-en-3-jours-9-par-jour": ex2_corrige(3),
    "robot-28-cm-en-4-secondes": ex3_enonce(),
    "tableau-4-8-12-secondes-28-56-84-cm": ex3_corrige(1),
    "7-cm-par-seconde-63-cm-en-9-secondes": ex3_corrige(2),
    "table-de-150-cm-21-secondes-reste-3-cm": ex3_corrige(3),
    "carte-exercices-problemes-cm1": carte(),
}
