# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les fractions : CM1 ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/fractions-cm1 --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
dessins sont fidèles aux données ci-dessous : bandes de même largeur, comptées
une à une ; demi-droite graduée à l'échelle (un point à a/5 m est à a
cinquièmes de 0) ; parcelles du potager comptées une à une.
../verifier.py relit ces données et les compare à la page.

La page a 3 exercices : ex1_* (lire et écrire des fractions : drapeaux), ex2_*
(placer des fractions sur une demi-droite : sauts de grenouilles) et ex3_*
(synthèse : potager de l'école).
"""
from fractions import Fraction as F

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
FLECHE = "-{Stealth[length=2.2mm]}"

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1 = (("Aigles", 4, 3, "otNavy!60"), ("Loups", 6, 2, "otRed!55"), ("Dauphins", 5, 3, "otGreenDark!50"))   # bandes, peintes
EX1_MOTS = {(3, 4): "trois quarts", (2, 6): "deux sixièmes", (3, 5): "trois cinquièmes",
            (1, 4): "un quart", (4, 6): "quatre sixièmes", (2, 5): "deux cinquièmes"}
EX2_DEN, EX2_UNITES = 5, 3
EX2 = (("P", "Pistache", 3), ("R", "Réglisse", 8), ("M", "Myrtille", 12))   # numérateurs (cinquièmes)
EX3_RANGEES, EX3_COLONNES = 3, 4
EX3_TOMATES, EX3_CAROTTES = F(1, 4), F(1, 3)  # un quart (une colonne) ; un tiers (une rangée)

NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange!90!black", "otRed"
C_TOM, C_CAR, C_SAL, C_TERRE = "otRed!45", "otOrange!55", "otGreenDark!40", "otOrange!8"


def f2(x):
    return f"{float(x):.3f}"


def fr(a, b):
    return rf"\dfrac{{{a}}}{{{b}}}"


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt] at ({f2(x)},{f2(y)}) {{{texte}}};")


def deux_lignes(a, b):
    return rf"\begin{{tabular}}{{@{{}}c@{{}}}}{a}\\{b}\end{{tabular}}"


def trois_lignes(a, b, c):
    return rf"\begin{{tabular}}{{@{{}}c@{{}}}}{a}\\{b}\\{c}\end{{tabular}}"


def accolade_bas(t, xa, xb, y, texte, coul="otMuted", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(xb)},{f2(y)}) -- ({f2(xa)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y - 0.2, texte, ancre="north", coul=coul, police=police)


def accolade_haut(t, xa, xb, y, texte, coul="otMuted", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y + 0.2, texte, ancre="south", coul=coul, police=police)


def point(t, x, y, coul=NAVY, r=0.075):
    t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle ({f2(r)});")


# ---------------------------------------------------------------------------
# Exercice 1 : les drapeaux
# ---------------------------------------------------------------------------
LD, HD = 2.2, 1.3                       # taille d'un drapeau
XD = (0.45, 3.35, 6.25)                 # bord gauche de chaque drapeau


def drapeau(t, x0, y0, n, k, coul):
    """Mât et drapeau de n bandes verticales de même largeur, les k premières peintes."""
    t.append(rf"\draw[otInk!60, line width=1.6pt] ({f2(x0 - 0.06)},{f2(y0 - 0.1)}) -- ({f2(x0 - 0.06)},{f2(y0 + HD + 0.3)});")
    t.append(rf"\fill[otInk!60] ({f2(x0 - 0.06)},{f2(y0 + HD + 0.3)}) circle (0.07);")
    for i in range(n):
        t.append(rf"\filldraw[fill={coul if i < k else 'white'}, draw=otInk, line width=0.8pt] ({f2(x0 + i * LD / n)},{f2(y0)}) rectangle ({f2(x0 + (i + 1) * LD / n)},{f2(y0 + HD)});")


def drapeaux(t, y0, noms=True):
    for x0, (nom, n, k, coul) in zip(XD, EX1):
        drapeau(t, x0, y0, n, k, coul)
        if noms:
            etiq(t, x0 + LD / 2, y0 + HD + 0.1, nom, ancre="south", coul="otInk", police=GRAS)


def ex1_enonce():
    t = debut()
    drapeaux(t, 1.3)
    return fin(t)


def ex1_corrige(q):
    t = debut()
    y0 = 1.6
    drapeaux(t, y0)
    for x0, (nom, n, k, coul) in zip(XD, EX1):
        xc = x0 + LD / 2
        if q == 1:
            etiq(t, xc, y0 - 0.15, deux_lignes(rf"${fr(k, n)}$", EX1_MOTS[(k, n)]), ancre="north", coul="otInk", police=TXT)
        elif q == 2:
            t.append(rf"\draw[otInk, line width=1.2pt, dashed] ({f2(xc)},{f2(y0 - 0.06)}) -- ({f2(xc)},{f2(y0 + HD + 0.06)});")
            plus = 2 * k > n
            moitie = f"{n // 2} bandes" if n % 2 == 0 else f"{n // 2} bandes et demie"
            etiq(t, xc, y0 - 0.2, trois_lignes("plus de la moitié" if plus else "moins de la moitié", "la moitié :", moitie),
                 ancre="north", coul=VERT if plus else ROUGE, police=PETIT)
        else:
            accolade_bas(t, x0 + k * LD / n, x0 + LD, y0 - 0.1, rf"blanc : ${fr(n - k, n)}$", coul="otInk", police=TXT)
            etiq(t, xc, y0 - 1.05, rf"${fr(k, n)} + {fr(n - k, n)} = 1$", ancre="north", coul="otInk", police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : les sauts de grenouilles
# ---------------------------------------------------------------------------
X0, U2, Y2 = 0.5, 2.5, 1.3              # demi-droite : origine, longueur d'un mètre, ordonnée
COUL2 = {"P": VERT, "R": NAVY, "M": ORANGE}


def X(n):
    """Abscisse du point situé à n cinquièmes de mètre."""
    return X0 + n * U2 / EX2_DEN


def demi_droite(t):
    t.append(rf"\draw[otInk, line width=0.9pt, {FLECHE}] ({f2(X0)},{f2(Y2)}) -- ({f2(X(EX2_DEN * EX2_UNITES) + 0.45)},{f2(Y2)});")
    for k in range(EX2_DEN * EX2_UNITES + 1):
        grand = k % EX2_DEN == 0
        h = 0.14 if grand else 0.08
        t.append(rf"\draw[otInk, line width={'0.9' if grand else '0.5'}pt] ({f2(X(k))},{f2(Y2 - h)}) -- ({f2(X(k))},{f2(Y2 + h)});")
        if grand:
            etiq(t, X(k), Y2 - 0.19, str(k // EX2_DEN), ancre="north", coul="otInk", police=PETIT)
    etiq(t, X(EX2_DEN * EX2_UNITES) + 0.45, Y2 - 0.19, "m", ancre="north", coul="otMuted", police=PETIT)


def grenouille(t, x, y, coul):
    t.append(rf"\filldraw[fill={coul}!45, draw={coul}, line width=0.7pt] ({f2(x)},{f2(y)}) ellipse (0.3 and 0.2);")
    for dx in (-0.13, 0.13):
        t.append(rf"\filldraw[fill=white, draw={coul}, line width=0.6pt] ({f2(x + dx)},{f2(y + 0.19)}) circle (0.08);")
        t.append(rf"\fill[otInk] ({f2(x + dx)},{f2(y + 0.19)}) circle (0.03);")


def placer(t, lettres=("P", "R", "M"), haut=True):
    for lettre, _, n in EX2:
        if lettre in lettres:
            point(t, X(n), Y2, coul=COUL2[lettre])
            etiq(t, X(n), Y2 + 0.12, f"${lettre}$", ancre="south", coul=COUL2[lettre], police=TXT)
            if haut:
                etiq(t, X(n), Y2 + 0.55, rf"${fr(n, EX2_DEN)}$", ancre="south", coul=COUL2[lettre], police=TXT)


def ex2_enonce():
    t = debut()
    demi_droite(t)
    for k, (lettre, nom, _) in enumerate(EX2):
        x = 1.1 + 2.6 * k
        grenouille(t, x, 2.75, COUL2[lettre])
        etiq(t, x + 0.4, 2.75, nom, ancre="west", coul=COUL2[lettre], police=TXT)
    return fin(t)


def ex2_corrige(q):
    t = debut()
    demi_droite(t)
    if q == 1:
        placer(t)
        etiq(t, X0, 0.35, rf"${fr(EX2_DEN, EX2_DEN)} = 1$ \quad ${fr(2 * EX2_DEN, EX2_DEN)} = 2$", ancre="west", coul="otMuted", police=TXT)
    elif q == 2:
        placer(t, ("R", "M"), haut=False)
        for lettre, _, n in EX2:
            if lettre == "P":
                continue
            e, r = divmod(n, EX2_DEN)
            accolade_haut(t, X(e * EX2_DEN), X(n), Y2 + 0.55, rf"${fr(n, EX2_DEN)} = {e} + {fr(r, EX2_DEN)}$", coul=COUL2[lettre], police=TXT)
        bornes = [rf"${n // EX2_DEN} < {fr(n, EX2_DEN)} < {n // EX2_DEN + 1}$" for lettre, _, n in EX2 if lettre != "P"]
        etiq(t, X0, 0.3, r" \quad ".join(bornes), ancre="west", coul="otInk", police=TXT)
    else:
        placer(t, haut=False)
        nr, nm = EX2[1][2], EX2[2][2]
        t.append(rf"\draw[{VERT}, line width=1.1pt, {FLECHE}] ({f2(X(nr))},{f2(Y2 + 0.5)}) .. controls ({f2(X(nr))},{f2(Y2 + 1.2)}) and ({f2(X(nm))},{f2(Y2 + 1.2)}) .. ({f2(X(nm))},{f2(Y2 + 0.5)});")
        etiq(t, (X(nr) + X(nm)) / 2, Y2 + 1.1, rf"$+{fr(nm - nr, EX2_DEN)}$", ancre="south", coul=VERT, police=TXT)
        ordre = sorted(EX2, key=lambda z: z[2])
        etiq(t, X0, 0.3, "$" + " < ".join(fr(n, EX2_DEN) for _, _, n in ordre) + "$", ancre="west", coul="otInk", police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : le potager
# ---------------------------------------------------------------------------
LC, HC = 1.0, 0.75                      # taille d'une parcelle (énoncé et plans)
XP, YP = 0.5, 0.6                       # coin bas-gauche du potager
XL = 4.95                               # légendes, à droite du potager
TOTAL = EX3_RANGEES * EX3_COLONNES
N_TOM = int(EX3_TOMATES * TOTAL)        # 3 parcelles : une colonne
N_CAR = int(EX3_CAROTTES * TOTAL)       # 4 parcelles : un carré de 2 sur 2
N_SAL = TOTAL - N_TOM - N_CAR


def potager(t, fonds, x0=XP, y0=YP, lc=LC, hc=HC, epais=()):
    """fonds[i][j] : fond de la parcelle de la rangée i (0 en haut) et de la colonne j (0 à gauche).
    epais : traits épais de partage, ("col", j) avant la colonne j ou ("rang", i) avant la rangée i."""
    for i in range(EX3_RANGEES):
        for j in range(EX3_COLONNES):
            x, y = x0 + j * lc, y0 + (EX3_RANGEES - 1 - i) * hc
            t.append(rf"\filldraw[fill={fonds[i][j]}, draw=otInk!60, line width=0.6pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + lc)},{f2(y + hc)});")
    for sorte, k in epais:
        if sorte == "col":
            t.append(rf"\draw[otInk, line width=1.4pt] ({f2(x0 + k * lc)},{f2(y0)}) -- ({f2(x0 + k * lc)},{f2(y0 + EX3_RANGEES * hc)});")
        else:
            yy = y0 + (EX3_RANGEES - k) * hc
            t.append(rf"\draw[otInk, line width=1.4pt] ({f2(x0)},{f2(yy)}) -- ({f2(x0 + EX3_COLONNES * lc)},{f2(yy)});")
    t.append(rf"\draw[otInk, line width=1.4pt] ({f2(x0)},{f2(y0)}) rectangle ({f2(x0 + EX3_COLONNES * lc)},{f2(y0 + EX3_RANGEES * hc)});")


def plan(salades=False):
    """Un plan possible : les tomates dans la 1re colonne, les carottes dans un carré de 2 sur 2 en haut des
    colonnes 2 et 3, le reste (salades) dans la 4e colonne et en bas des colonnes 2 et 3."""
    fonds = []
    for i in range(EX3_RANGEES):
        ligne = []
        for j in range(EX3_COLONNES):
            if j == 0:
                ligne.append(C_TOM)
            elif j in (1, 2) and i in (0, 1):
                ligne.append(C_CAR)
            else:
                ligne.append(C_SAL if salades else C_TERRE)
        fonds.append(ligne)
    return fonds


def legende(t, x, y, lignes):
    for k, (fond, texte) in enumerate(lignes):
        yy = y - 0.5 * k
        t.append(rf"\filldraw[fill={fond}, draw=otInk!60, line width=0.6pt] ({f2(x)},{f2(yy - 0.15)}) rectangle ({f2(x + 0.4)},{f2(yy + 0.15)});")
        etiq(t, x + 0.55, yy, texte, ancre="west", coul="otInk", police=TXT)


def ex3_enonce():
    t = debut()
    potager(t, [[C_TERRE] * EX3_COLONNES for _ in range(EX3_RANGEES)])
    etiq(t, XP + EX3_COLONNES * LC / 2, YP + EX3_RANGEES * HC + 0.12, "le potager de l’école", ancre="south", coul=VERT, police=GRAS)
    legende(t, XL, 2.3, [(C_TOM, "tomates"), (C_CAR, "carottes"), (C_SAL, "salades")])
    return fin(t)


def ex3_corrige(q):
    t = debut()
    if q == 1:
        lc, hc, y0 = 0.8, 0.6, 1.75
        xa, xb = 0.4, 4.6
        potager(t, [[C_TOM if j == 0 else C_TERRE for j in range(EX3_COLONNES)] for _ in range(EX3_RANGEES)],
                x0=xa, y0=y0, lc=lc, hc=hc, epais=[("col", j) for j in range(1, EX3_COLONNES)])
        potager(t, [[C_CAR if i == 0 else C_TERRE for j in range(EX3_COLONNES)] for i in range(EX3_RANGEES)],
                x0=xb, y0=y0, lc=lc, hc=hc, epais=[("rang", i) for i in range(1, EX3_RANGEES)])
        for x0, part, n, f_, coul in ((xa, "un quart : une colonne", N_TOM, EX3_TOMATES, ROUGE), (xb, "un tiers : une rangée", N_CAR, EX3_CAROTTES, ORANGE)):
            xc = x0 + EX3_COLONNES * lc / 2
            etiq(t, xc, y0 - 0.15, deux_lignes(part, f"{n} parcelles"), ancre="north", coul=coul, police=TXT)
            etiq(t, xc, y0 - 1.15, rf"${fr(f_.numerator, f_.denominator)} = {fr(n, TOTAL)}$", ancre="north", coul=coul, police=TXT)
    elif q == 2:
        potager(t, plan())
        legende(t, XL, 2.3, [(C_TOM, f"tomates : {N_TOM} parcelles"), (C_CAR, f"carottes : {N_CAR} parcelles")])
        etiq(t, XL, 1.0, rf"${fr(N_TOM, TOTAL)} + {fr(N_CAR, TOTAL)} = {fr(N_TOM + N_CAR, TOTAL)}$", ancre="west", coul="otInk", police=TXT)
    else:
        potager(t, plan(salades=True))
        legende(t, XL, 2.6, [(C_TOM, f"tomates : {N_TOM} parcelles"), (C_CAR, f"carottes : {N_CAR} parcelles"), (C_SAL, f"salades : {N_SAL} parcelles")])
        etiq(t, XL, 0.85, rf"${fr(TOTAL, TOTAL)} - {fr(N_TOM + N_CAR, TOTAL)} = {fr(N_SAL, TOTAL)}$", ancre="west", coul="otInk", police=TXT)
        ordre = sorted((N_TOM, N_CAR, N_SAL))
        etiq(t, XP + EX3_COLONNES * LC / 2, YP - 0.15, "$" + " < ".join(fr(n, TOTAL) for n in ordre) + "$", ancre="north", coul=VERT, police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Fractions};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · CM1};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Lire et écrire des fractions", "Placer sur une demi-droite", "Synthèse : le potager de l’école"]
    for k, th in enumerate(themes):
        y = 2.9 - 0.7 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    nom, n, k, coul = EX1[0]
    for i in range(n):
        t.append(rf"\filldraw[fill={coul if i < k else 'white'}, draw=otInk, line width=0.8pt] ({f2(5.9 + i * 0.6)},3.700) rectangle ({f2(5.9 + (i + 1) * 0.6)},4.700);")
    return fin(t)


FIGURES = {
    "drapeaux-des-trois-equipes-en-bandes": ex1_enonce(),
    "trois-quarts-deux-sixiemes-trois-cinquiemes": ex1_corrige(1),
    "comparer-trois-drapeaux-a-la-moitie": ex1_corrige(2),
    "parties-blanches-un-quart-quatre-sixiemes-deux-cinquiemes": ex1_corrige(3),
    "demi-droite-graduee-en-cinquiemes-de-0-a-3": ex2_enonce(),
    "placer-3-5-8-5-et-12-5": ex2_corrige(1),
    "encadrer-8-5-et-12-5-entre-deux-entiers": ex2_corrige(2),
    "de-8-5-a-12-5-quatre-cinquiemes": ex2_corrige(3),
    "potager-de-12-parcelles": ex3_enonce(),
    "un-quart-et-un-tiers-du-potager": ex3_corrige(1),
    "tomates-et-carottes-7-douziemes": ex3_corrige(2),
    "salades-5-douziemes": ex3_corrige(3),
    "carte-exercices-fractions-cm1": carte(),
}
