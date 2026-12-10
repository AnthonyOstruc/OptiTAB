# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les fractions (CM2) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/fractions-cm2 --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
dessins sont fidèles aux données ci-dessous : droites graduées à l'échelle (un
point à a/6 km est à a/6 unités du départ, un lancer de 21,48 m est à 48
centièmes de 21), parts égales des bandes, pots de confiture comptés un par un.
../verifier.py relit ces données et les compare à la page.

La page a 3 exercices : ex1_* (lire et placer des fractions : sentier de
randonnée), ex2_* (fractions décimales et nombres décimaux : lancer de vortex)
et ex3_* (synthèse : marché de Noël).
"""
from fractions import Fraction as F
from math import ceil

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
TAB = r"\otRegular\fontsize{9.5}{11}\selectfont"
TETE = r"\otRegular\fontsize{7.5}{9}\selectfont"
FLECHE = "-{Stealth[length=2.2mm]}"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_KM, EX1_DEN = 3, 6                                   # sentier de 3 km, chaque km en 6 parts
EX1_POINTS = (("P", "pont", 5), ("C", "cabane", 8), ("K", "cascade", 17))   # numérateurs (sixièmes)
EX2 = (("Noah", ((21, 1), (4, 10), (8, 100))),          # 21 + 4/10 + 8/100
       ("Léna", ((215, 10),)),                           # 215/10
       ("Hugo", ((21, 1), (39, 100))))                   # 21 + 39/100
EX2_ECART = ("Noah", "Hugo")
EX3_POTS, EX3_DEN, EX3_MATIN, EX3_APM = 48, 12, 5, 3

NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange!90!black", "otRed"


def valeur(termes):
    return sum(F(a, b) for a, b in termes)


# ---------------------------------------------------------------------------
# Écriture des nombres
# ---------------------------------------------------------------------------
def f2(x):
    return f"{float(x):.3f}"


def tx(q):
    """Écriture décimale exacte à la française : 21,48."""
    q = F(q)
    e, r = divmod(q.numerator, q.denominator)
    d = ""
    while r:
        r *= 10
        c, r = divmod(r, q.denominator)
        d += str(c)
    return str(e) + ("," + d if d else "")


def m(q):
    return tx(q).replace(",", "{,}")


def m2(q):
    """Nombre en LaTeX avec deux chiffres après la virgule : 21{,}40."""
    c = int(F(q) * 100)
    return f"{c // 100}{{,}}{c % 100:02d}"


def fr(a, b):
    return rf"\dfrac{{{a}}}{{{b}}}"


def ecrit(termes):
    """21 + \\dfrac{4}{10} + \\dfrac{8}{100}."""
    return " + ".join(str(a) if b == 1 else fr(a, b) for a, b in termes)


# ---------------------------------------------------------------------------
# Outils de dessin
# ---------------------------------------------------------------------------
def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT, extra=""):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt{extra}] at ({f2(x)},{f2(y)}) {{{texte}}};")


def rect(t, x1, y1, x2, y2, fond="white", bord="otInk!55", ep="0.5"):
    t.append(rf"\filldraw[fill={fond}, draw={bord}, line width={ep}pt] ({f2(x1)},{f2(y1)}) rectangle ({f2(x2)},{f2(y2)});")


def cellule(t, x, y, larg, haut, texte="", fond="white", police=TAB, coul="otInk"):
    rect(t, x, y, x + larg, y + haut, fond=fond, bord="otMuted!70", ep="0.6")
    if texte != "":
        etiq(t, x + larg / 2, y + haut / 2, texte, coul=coul, police=police)


def accolade_haut(t, xa, xb, y, texte, coul="otMuted", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y + 0.2, texte, ancre="south", coul=coul, police=police)


def accolade_bas(t, xa, xb, y, texte, coul="otMuted", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt, mirror}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y - 0.2, texte, ancre="north", coul=coul, police=police)


def point(t, x, y, coul=NAVY, r=0.075):
    t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle ({f2(r)});")


def droite(t, x0, y, unite, den, nb, etiquettes=None, police=PETIT, fin_fleche=0.45):
    """Droite graduée : nb unités de unite cm, chacune en den parts ; etiquettes[k] sous la graduation entière k."""
    t.append(rf"\draw[otInk, line width=0.9pt, {FLECHE}] ({f2(x0)},{f2(y)}) -- ({f2(x0 + nb * unite + fin_fleche)},{f2(y)});")
    for k in range(den * nb + 1):
        x = x0 + k * unite / den
        grand = k % den == 0
        h = 0.14 if grand else 0.08
        t.append(rf"\draw[otInk, line width={'0.9' if grand else '0.5'}pt] ({f2(x)},{f2(y - h)}) -- ({f2(x)},{f2(y + h)});")
        if grand and etiquettes is not None and etiquettes[k // den] != "":
            etiq(t, x, y - 0.19, etiquettes[k // den], ancre="north", police=police)


def saut(t, xa, xb, y, haut, coul, texte):
    t.append(rf"\draw[{coul}, line width=1.1pt, {FLECHE}] ({f2(xa)},{f2(y + 0.1)}) .. controls ({f2(xa)},{f2(y + haut)}) and ({f2(xb)},{f2(y + haut)}) .. ({f2(xb)},{f2(y + 0.1)});")
    etiq(t, (xa + xb) / 2, y + 0.75 * haut + 0.04, texte, ancre="south", coul=coul, police=PETIT)


# ---------------------------------------------------------------------------
# Exercice 1 : le sentier de randonnée
# ---------------------------------------------------------------------------
X0, U1 = 0.55, 2.6                                     # départ et longueur d'un kilomètre (cm)


def xk(n):
    """Abscisse du point à n sixièmes de kilomètre."""
    return X0 + n * U1 / EX1_DEN


def sentier(t, y):
    droite(t, X0, y, U1, EX1_DEN, EX1_KM, [f"${k}$" for k in range(EX1_KM + 1)])


def ex1_enonce():
    t = debut()
    y = 1.35
    sentier(t, y)
    etiq(t, X0, y + 0.2, "départ", ancre="south", coul="otMuted", police=PETIT)
    for lettre, nom, n in EX1_POINTS:
        point(t, xk(n), y)
        etiq(t, xk(n), y + 0.16, f"${lettre}$", ancre="south", coul=NAVY, police=GRAS)
    etiq(t, X0 + EX1_KM * U1 + 0.45, y - 0.19, "km", ancre="north", coul="otMuted", police=PETIT)
    etiq(t, 0.2, 0.2, r"$P$ : le pont \quad $C$ : la cabane \quad $K$ : la cascade", ancre="west", coul="otMuted", police=PETIT)
    return fin(t)


def ex1_corrige(q):
    t = debut()
    lettre, nom, n = EX1_POINTS[0]
    if q == 1:
        x0, u, y = 0.8, 6.6, 1.55
        droite(t, x0, y, u, EX1_DEN, 1, ["$0$", "$1$ km"], police=TXT)
        t.append(rf"\draw[otNavy!55, line width=3pt] ({f2(x0)},{f2(y)}) -- ({f2(x0 + n * u / EX1_DEN)},{f2(y)});")
        for k in range(EX1_DEN):
            etiq(t, x0 + (k + 0.5) * u / EX1_DEN, y + 0.14, f"${k + 1}$", ancre="south", coul=NAVY if k < n else "otMuted", police=PETIT)
        xp = x0 + n * u / EX1_DEN
        point(t, xp, y, coul=ORANGE)
        etiq(t, xp, y - 0.19, rf"$P = {fr(n, EX1_DEN)}$", ancre="north", coul=ORANGE, police=TXT)
        accolade_bas(t, x0, xp, y - 1.2, rf"${n}$ parts sur ${EX1_DEN}$ : ${n}$ sixièmes", coul=NAVY, police=TXT)
    elif q == 2:
        y = 1.0
        sentier(t, y)
        (lc, _, nc), (lk, _, nkk) = EX1_POINTS[1], EX1_POINTS[2]
        for lettre_, n_ in ((lc, nc), (lk, nkk)):
            point(t, xk(n_), y, coul=ORANGE)
            etiq(t, xk(n_), y - 0.19, f"${lettre_}$", ancre="north", coul=ORANGE, police=GRAS)
        accolade_haut(t, xk(0), xk(nc), y + 0.25, rf"${EX1_DEN} + {nc - EX1_DEN} = {nc}$ sixièmes : ${fr(nc, EX1_DEN)}$ km", coul=NAVY)
        k_ent = nkk // EX1_DEN
        somme = " + ".join([str(EX1_DEN)] * k_ent + [str(nkk - k_ent * EX1_DEN)])
        accolade_haut(t, xk(0), xk(nkk), y + 1.45, rf"${somme} = {nkk}$ sixièmes : ${fr(nkk, EX1_DEN)}$ km", coul=VERT)
    else:
        y = 1.15
        sentier(t, y)
        lk, _, nkk = EX1_POINTS[2]
        k_ent = nkk // EX1_DEN
        reste = nkk - k_ent * EX1_DEN
        point(t, xk(nkk), y, coul=ORANGE)
        etiq(t, xk(nkk), y + 0.16, f"${lk}$", ancre="south", coul=ORANGE, police=GRAS)
        accolade_haut(t, xk(0), xk(k_ent * EX1_DEN), y + 0.25, rf"${k_ent} = {fr(k_ent * EX1_DEN, EX1_DEN)}$", coul=NAVY, police=TXT)
        accolade_bas(t, xk(k_ent * EX1_DEN), xk(nkk), y - 0.7, rf"${fr(reste, EX1_DEN)}$", coul=ORANGE, police=TXT)
        etiq(t, 0.3, -1.1, rf"${fr(nkk, EX1_DEN)} = {k_ent} + {fr(reste, EX1_DEN)}$ \quad donc \quad ${k_ent} < {fr(nkk, EX1_DEN)} < {k_ent + 1}$", ancre="west", police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : le lancer de vortex
# ---------------------------------------------------------------------------
def ex2_enonce():
    t = debut()
    etiq(t, 0.3, 3.55, "Carnet de l’enseignant · lancer de vortex", ancre="west", coul=NAVY, police=GRAS)
    h, l1, l2 = 0.82, 2.0, 4.4
    y = 2.75
    cellule(t, 0.3, y, l1, 0.55, "élève", fond="otNavy!8", police=TXT)
    cellule(t, 0.3 + l1, y, l2, 0.55, "résultat (en mètres)", fond="otNavy!8", police=TXT)
    for k, (nom, termes) in enumerate(EX2):
        yb = y - (k + 1) * h
        cellule(t, 0.3, yb, l1, h, nom, police=TXT)
        cellule(t, 0.3 + l1, yb, l2, h, f"${ecrit(termes)}$", police=TXT)
    return fin(t)


COLS = ("dizaines", "unités", "dixièmes", "centièmes")


def chiffres(q):
    """Chiffres des dizaines, unités, dixièmes, centièmes (centièmes vide s'ils sont nuls)."""
    c = int(q * 100)
    d = [c // 1000, c // 100 % 10, c // 10 % 10, c % 10]
    return [str(v) for v in d[:3]] + ([str(d[3])] if d[3] else [""])


def ex2_corrige(q):
    t = debut()
    vals = [(nom, valeur(termes)) for nom, termes in EX2]
    if q == 1:
        x, y, ln, lc, lr, h = 0.2, 2.55, 1.2, 1.45, 1.4, 0.6
        cellule(t, x, y, ln, h, "", fond="otNavy!8")
        for i, c in enumerate(COLS):
            cellule(t, x + ln + i * lc, y, lc, h, c, fond="otNavy!8", police=TETE)
        cellule(t, x + ln + 4 * lc, y, lr, h, "nombre", fond="otNavy!8", police=TETE)
        for k, (nom, v) in enumerate(vals):
            yb = y - (k + 1) * h
            cellule(t, x, yb, ln, h, nom, police=TXT)
            for i, c in enumerate(chiffres(v)):
                cellule(t, x + ln + i * lc, yb, lc, h, f"${c}$" if c else "", police=GRAS, coul=NAVY if i >= 2 else "otInk")
            cellule(t, x + ln + 4 * lc, yb, lr, h, f"${m(v)}$", police=GRAS, coul=NAVY)
        xv = x + ln + 2 * lc
        t.append(rf"\draw[{ROUGE}, line width=1.8pt] ({f2(xv)},{f2(y - 3 * h)}) -- ({f2(xv)},{f2(y + h)});")
        etiq(t, xv, y + h + 0.06, "virgule", ancre="south", coul=ROUGE, police=PETIT)
    elif q == 2:
        x0, y, u = 0.75, 1.3, 0.25                         # u : un centième
        a = F(213, 10)

        def X(v):
            return x0 + float((v - a) * 100) * u
        droite(t, x0, y, 10 * u, 10, 3, [f"${m(a + F(k, 10))}$" for k in range(4)])
        ordre = sorted(vals, key=lambda z: z[1])
        for k, (nom, v) in enumerate(ordre):
            point(t, X(v), y, coul=ORANGE if k == len(ordre) - 1 else NAVY)
            etiq(t, X(v), y + 0.16, rf"{nom} ${m(v)}$", ancre="south west" if k == len(ordre) - 1 else "south east",
                 coul=ORANGE if k == len(ordre) - 1 else NAVY, police=PETIT)
        etiq(t, x0 + 1.5, 0.15, "$" + " > ".join(m(v) for _, v in reversed(ordre)) + "$", ancre="west", police=TXT)
    else:
        grand, petit = (dict(vals)[n] for n in EX2_ECART)
        a, b = petit - F(1, 100), grand + F(1, 100)
        x0, y, u = 0.6, 1.55, 0.68

        def X(v):
            return x0 + float((v - a) * 100) * u
        n = int((b - a) * 100)
        t.append(rf"\draw[otInk, line width=0.9pt, {FLECHE}] ({f2(x0 - 0.2)},{f2(y)}) -- ({f2(X(b) + 0.35)},{f2(y)});")
        for k in range(n + 1):
            x = x0 + k * u
            t.append(rf"\draw[otInk, line width=0.5pt] ({f2(x)},{f2(y - 0.08)}) -- ({f2(x)},{f2(y + 0.08)});")
        rond = F(ceil(petit * 10), 10)
        etiq(t, X(petit), y - 0.19, f"${m2(petit)}$", ancre="north east", coul=NAVY, police=PETIT)
        etiq(t, X(rond), y - 0.19, f"${m2(rond)}$", ancre="north west", police=PETIT)
        etiq(t, X(grand), y - 0.19, f"${m2(grand)}$", ancre="north", coul=ORANGE, police=PETIT)
        point(t, X(petit), y, coul=NAVY)
        point(t, X(grand), y, coul=ORANGE)
        etiq(t, X(petit), y - 0.6, EX2_ECART[1], ancre="north east", coul=NAVY, police=PETIT)
        etiq(t, X(grand), y - 0.6, EX2_ECART[0], ancre="north", coul=ORANGE, police=PETIT)
        saut(t, X(petit), X(rond), y, 0.75, VERT, f"$+{m2(rond - petit)}$")
        saut(t, X(rond), X(grand), y, 1.0, VERT, f"$+{m2(grand - rond)}$")
        etiq(t, 0.3, 0.15, rf"${m2(rond - petit)} + {m2(grand - rond)} = {m2(grand - petit)}$ \quad ${m2(petit)} + {m2(grand - petit)} = {m2(grand)}$", ancre="west", police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : le marché de Noël
# ---------------------------------------------------------------------------
LIGNES3 = EX3_POTS // EX3_DEN                    # 4 pots par colonne
PJ, HJ = 0.6, 0.72                               # pas horizontal et vertical des pots


def pot(t, x, y, fond="otRed!55"):
    """Pot de confiture : corps arrondi et couvercle (coin bas gauche du corps en x, y)."""
    t.append(rf"\filldraw[fill={fond}, draw=otInk!60, line width=0.5pt, rounded corners=1.5pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + 0.42)},{f2(y + 0.4)});")
    t.append(rf"\filldraw[fill=otOrange!70, draw=otInk!60, line width=0.5pt] ({f2(x - 0.03)},{f2(y + 0.4)}) rectangle ({f2(x + 0.45)},{f2(y + 0.5)});")


def pots(t, x0, y0, vendus=0, fond_vendu="otNavy!45"):
    """EX3_POTS pots en LIGNES3 rangées de EX3_DEN ; les colonnes < vendus sont colorées."""
    for c in range(EX3_DEN):
        for r in range(LIGNES3):
            pot(t, x0 + c * PJ, y0 + r * HJ, fond=fond_vendu if c < vendus else "otRed!55")


def ex3_enonce():
    t = debut()
    pots(t, 0.7, 0.4)
    etiq(t, 0.7, 3.4, rf"Stand du marché de Noël : ${EX3_POTS}$ pots de confiture", ancre="west", coul=NAVY, police=GRAS)
    return fin(t)


def bande12(t, x0, y0, couleurs, larg=0.6, h=0.55):
    for k in range(EX3_DEN):
        rect(t, x0 + k * larg, y0, x0 + (k + 1) * larg, y0 + h, fond=couleurs[k] if k < len(couleurs) and couleurs[k] else "white")
    t.append(rf"\draw[otInk, line width=1pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + EX3_DEN * larg)},{f2(y0 + h)});")


def ex3_corrige(q):
    t = debut()
    un = EX3_POTS // EX3_DEN
    if q == 1:
        x0, y0 = 0.7, 1.15
        pots(t, x0, y0, vendus=EX3_MATIN)
        for c in range(EX3_DEN):
            t.append(rf"\draw[otMuted, line width=0.5pt, dash pattern=on 1.5pt off 1.5pt] ({f2(x0 + c * PJ - 0.06)},{f2(y0 - 0.08)}) rectangle ({f2(x0 + c * PJ + 0.48)},{f2(y0 + (LIGNES3 - 1) * HJ + 0.58)});")
        yh = y0 + (LIGNES3 - 1) * HJ + 0.68
        accolade_haut(t, x0 - 0.06, x0 + (EX3_MATIN - 1) * PJ + 0.48, yh, rf"${fr(EX3_MATIN, EX3_DEN)}$ des pots : ${EX3_MATIN} \times {un} = {EX3_MATIN * un}$", coul=NAVY, police=TXT)
        c1 = EX3_MATIN + 1
        accolade_bas(t, x0 + c1 * PJ - 0.06, x0 + c1 * PJ + 0.48, y0 - 0.16, rf"${fr(1, EX3_DEN)}$ : ${EX3_POTS} \div {EX3_DEN} = {un}$ pots", coul=ROUGE, police=TXT)
    elif q == 2:
        x0, y0 = 0.9, 1.6
        tot = EX3_MATIN + EX3_APM
        bande12(t, x0, y0, ["otNavy!45"] * EX3_MATIN + ["otOrange!60"] * EX3_APM)
        L = 0.6
        accolade_haut(t, x0, x0 + EX3_MATIN * L, y0 + 0.6, rf"matin : ${fr(EX3_MATIN, EX3_DEN)}$", coul=NAVY, police=TXT)
        accolade_haut(t, x0 + EX3_MATIN * L, x0 + tot * L, y0 + 0.6, rf"après-midi : ${fr(EX3_APM, EX3_DEN)}$", coul=ORANGE, police=TXT)
        accolade_bas(t, x0, x0 + tot * L, y0 - 0.06, rf"${fr(EX3_MATIN, EX3_DEN)} + {fr(EX3_APM, EX3_DEN)} = {fr(tot, EX3_DEN)}$", coul="otInk", police=TXT)
        etiq(t, 0.4, 0.15, rf"${tot} \times {un} = {tot * un}$ pots \quad ${EX3_MATIN * un} + {EX3_APM * un} = {tot * un}$", ancre="west", police=TXT)
    else:
        x0, L = 1.9, 0.5
        tot = EX3_MATIN + EX3_APM
        moitie = EX3_DEN // 2
        bande12(t, x0, 2.35, ["otGreen!55"] * tot, larg=L)
        bande12(t, x0, 1.2, ["otMuted!35"] * moitie, larg=L)
        etiq(t, x0 - 0.12, 2.35 + 0.275, "vendus", ancre="east", coul=VERT, police=PETIT)
        etiq(t, x0 - 0.12, 1.2 + 0.275, "moitié", ancre="east", coul="otMuted", police=PETIT)
        t.append(rf"\draw[{ROUGE}, line width=1pt, dash pattern=on 3pt off 2pt] ({f2(x0 + moitie * L)},{f2(0.95)}) -- ({f2(x0 + moitie * L)},{f2(2.95)});")
        accolade_haut(t, x0 + tot * L, x0 + EX3_DEN * L, 2.95, rf"il reste ${fr(EX3_DEN - tot, EX3_DEN)}$ : ${EX3_DEN - tot} \times {un} = {(EX3_DEN - tot) * un}$ pots", coul=ROUGE, police=PETIT)
        etiq(t, 0.4, 0.45, rf"${fr(tot, EX3_DEN)} > {fr(moitie, EX3_DEN)}$ \quad et \quad ${fr(1, 2)} = {fr(moitie, EX3_DEN)}$", ancre="west", police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Fractions};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · CM2};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Lire et placer des fractions", "Fractions décimales", "Synthèse : le marché de Noël"]
    for k, th in enumerate(themes):
        y = 2.9 - 0.7 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    for k in range(6):
        rect(t, 5.9 + k * 0.42, 4.15, 5.9 + (k + 1) * 0.42, 4.65, fond="otNavy!45" if k < 5 else "white")
    t.append(r"\draw[otInk, line width=1pt] (5.9,4.15) rectangle (8.42,4.65);")
    droite(t, 5.9, 3.1, 2.5, 6, 1, ["$0$", "$1$"], fin_fleche=0.3)
    point(t, 5.9 + 5 * 2.5 / 6, 3.1, coul=ORANGE)
    return fin(t)


FIGURES = {
    "sentier-de-3-km-gradue-en-sixiemes": ex1_enonce(),
    "le-pont-a-5-sixiemes-de-km": ex1_corrige(1),
    "cabane-8-sixiemes-et-cascade-17-sixiemes": ex1_corrige(2),
    "17-sixiemes-egal-2-plus-5-sixiemes": ex1_corrige(3),
    "carnet-du-lancer-de-vortex-fractions-decimales": ex2_enonce(),
    "tableau-de-numeration-21-48-21-5-21-39": ex2_corrige(1),
    "ranger-21-5-21-48-21-39-sur-la-droite-graduee": ex2_corrige(2),
    "ecart-0-09-entre-21-48-et-21-39": ex2_corrige(3),
    "48-pots-de-confiture-du-marche-de-noel": ex3_enonce(),
    "5-douziemes-de-48-egal-20-pots": ex3_corrige(1),
    "5-douziemes-plus-3-douziemes-egal-8-douziemes": ex3_corrige(2),
    "8-douziemes-plus-de-la-moitie-16-pots-restants": ex3_corrige(3),
    "carte-exercices-fractions-cm2": carte(),
}
