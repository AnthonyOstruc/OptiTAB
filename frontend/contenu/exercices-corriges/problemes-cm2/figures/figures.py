# -*- coding: utf-8 -*-
"""Figures de la page « Problèmes de maths corrigés : CM2 ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/problemes-cm2 --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
dessins sont fidèles aux données ci-dessous : schémas en barres à l'échelle
(une barre a la longueur de la quantité qu'elle représente), divisions posées
chiffre par chiffre, groupes dessinés en nombre exact (bulbes d'une caissette
ou d'une jardinière, parterres, caissettes et jardinières des corrigés).
../verifier.py relit ces données et les compare à la page.

La page a 3 exercices : ex1_* (problème à étapes : stand de crêpes), ex2_*
(diviser et interpréter le reste : bulbes de tulipes) et ex3_* (synthèse :
sablés du goûter, proportionnalité).
"""
PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
TAB = r"\otRegular\fontsize{9.5}{11}\selectfont"
TETE = r"\otRegular\fontsize{8}{9.5}\selectfont"
CHIF = r"\otRegular\fontsize{13}{15}\selectfont"       # chiffres des opérations posées

# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_VENTES = (("sucre", 124, 2), ("chocolat", 58, 3))      # sorte, crêpes vendues, prix (€)
EX1_DEPENSES = (("ingrédients", 47), ("crêpière", 15))      # €
EX1_ECART = 87                                              # le maquillage : 87 € de moins
EX2_BULBES, EX2_CAISSETTE, EX2_JARDINIERE, EX2_PARTERRES = 263, 12, 8, 9
EX3_POUR = 12                                               # la recette est pour 12 sablés
EX3_RECETTE = (("farine", 180), ("beurre", 96), ("sucre", 60))   # g
EX3_CIBLE, EX3_PAQUET = 30, 1000

NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange!90!black", "otRed"
S1 = 0.015                                  # exercice 1 : 1 € = 0,015 cm
S2 = 0.029                                  # exercice 2 : 1 bulbe = 0,029 cm
S3 = 0.0076                                 # exercice 3 : 1 g = 0,0076 cm
W = 0.44                                    # largeur d'une colonne d'opération posée


def f2(x):
    return f"{float(x):.3f}"


def lx(n):
    """Entier en LaTeX : 1\\,000 (espace fine dès 4 chiffres)."""
    s = str(n)
    return r"\,".join([s[max(0, i - 3):i] for i in range(len(s), 0, -3)][::-1]) if len(s) >= 4 else s


def tt(n):
    """Entier dans la police du site : 1 000."""
    return lx(n).replace(r"\,", " ")


def debut():
    return [r"\begin{tikzpicture}[x=1cm,y=1cm]"]


def fin(t):
    t.append(r"\end{tikzpicture}")
    return "\n".join(t)


def etiq(t, x, y, texte, ancre="center", coul="otInk", police=TXT):
    t.append(rf"\node[anchor={ancre}, text={coul}, font={police}, inner sep=1.3pt] at ({f2(x)},{f2(y)}) {{{texte}}};")


def deux_lignes(a, b):
    return rf"\begin{{tabular}}{{@{{}}c@{{}}}}{a}\\{b}\end{{tabular}}"


def cellule(t, x, y, larg, haut, texte="", fond="white", police=TAB, coul="otInk"):
    t.append(rf"\filldraw[fill={fond}, draw=otMuted!70, line width=0.6pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + larg)},{f2(y + haut)});")
    if texte != "":
        etiq(t, x + larg / 2, y + haut / 2, texte, coul=coul, police=police)


def barre(t, xa, xb, y, h, fond, bord="otInk", style=""):
    """Morceau de barre d'un schéma en barres, de xa à xb (longueur = quantité × échelle)."""
    t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.8pt{style}] ({f2(xa)},{f2(y)}) rectangle ({f2(xb)},{f2(y + h)});")


def accolade_haut(t, xa, xb, y, texte, coul="otInk", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y + 0.2, texte, ancre="south", coul=coul, police=police)


def accolade_bas(t, xa, xb, y, texte, coul="otInk", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt, mirror}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y - 0.2, texte, ancre="north", coul=coul, police=police)


def fleche_courbe(t, xa, xb, y, texte, coul=VERT, haut=0.55):
    """Flèche en arc au-dessus d'un tableau, de la colonne xa à la colonne xb."""
    t.append(rf"\draw[{coul}, line width=1.1pt, -{{Stealth[length=2.2mm]}}] ({f2(xa)},{f2(y)}) .. controls ({f2(xa)},{f2(y + haut)}) and ({f2(xb)},{f2(y + haut)}) .. ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y + 0.75 * haut + 0.04, texte, ancre="south", coul=coul, police=TXT)


def bulbe(t, x, y):
    """Bulbe de tulipe (rond, avec sa pousse)."""
    t.append(rf"\draw[otGreenDark, line width=0.8pt] ({f2(x)},{f2(y + 0.08)}) -- ({f2(x)},{f2(y + 0.2)});")
    t.append(rf"\filldraw[fill=otRed!45, draw=otRed!70!black, line width=0.5pt] ({f2(x)},{f2(y)}) circle (0.1);")


# ---------------------------------------------------------------------------
# Chiffres posés et division posée
# ---------------------------------------------------------------------------
def chiffre(t, x, y, c, coul="otInk"):
    t.append(rf"\node[anchor=base, text={coul}, font={CHIF}, inner sep=0pt] at ({f2(x)},{f2(y)}) {{{c}}};")


def ecrire(t, xd, y, s, coul="otInk"):
    """Écrit le nombre entier s chiffre par chiffre, le dernier chiffre en xd."""
    for k, c in enumerate(reversed(s)):
        chiffre(t, xd - k * W, y, c, coul)


def signe(t, x, y, s, coul="otInk"):
    t.append(rf"\node[anchor=base, text={coul}, font={CHIF}, inner sep=0pt] at ({f2(x)},{f2(y)}) {{${s}$}};")


def trait(t, xa, xb, y):
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")


def division_posee(dividende, diviseur):
    """Lignes de la division posée [(nombre, rang de son dernier chiffre)] : produits et dividendes partiels
    alternés, le reste en dernier ; rang 0 = unités, 1 = dizaines."""
    chiffres_ = [(len(str(dividende)) - 1 - i, int(c)) for i, c in enumerate(str(dividende))]
    cur, commence, lignes = 0, False, []
    for r, c in chiffres_:
        cur = cur * 10 + c
        if not commence and cur < diviseur:
            continue
        if commence:
            lignes.append((cur, r))
        commence = True
        qd, cur = divmod(cur, diviseur)
        lignes.append((qd * diviseur, r))
    lignes.append((cur, 0))
    return lignes


def premier_partiel(dividende, diviseur):
    s = str(dividende)
    for k in range(1, len(s) + 1):
        if int(s[:k]) >= diviseur:
            return int(s[:k])
    return dividende


def poser_division(t, a, d, xu, y0, xa):
    """Division posée de a par d (dernier chiffre du dividende en xu, ligne de base y0) et, en xa, l'égalité de chaque
    étape. Renvoie l'ordonnée du bas de la division."""
    ecrire(t, xu, y0, str(a))
    xp = xu + 0.4
    q = a // d
    lignes = division_posee(a, d)
    y_bas = y0 - 0.55 * len(lignes) - 0.25
    t.append(rf"\draw[otInk, line width=1pt] ({f2(xp)},{f2(y0 + 0.35)}) -- ({f2(xp)},{f2(y_bas)});")
    t.append(rf"\draw[otInk, line width=1pt] ({f2(xp)},{f2(y0 - 0.18)}) -- ({f2(xp + 1.5)},{f2(y0 - 0.18)});")
    ecrire(t, xp + 0.35 + (len(str(d)) - 1) * W, y0, str(d))
    ecrire(t, xp + 0.35 + (len(str(q)) - 1) * W, y0 - 0.65, str(q), NAVY)
    y = y0 - 0.55
    p = premier_partiel(a, d)
    etiq(t, xa, y0 + 0.12, rf"${lx(p)} = {d} \times {p // d} + {p % d}$", ancre="west", coul="otMuted")
    for i, (n, r) in enumerate(lignes):
        s = str(n)
        xd = xu - r * W
        if i == len(lignes) - 1:
            ecrire(t, xd, y, s, ORANGE)
        elif i % 2 == 0:
            ecrire(t, xd, y, s, "otMuted")
            signe(t, xd - (len(s) - 1) * W - 0.9 * W, y, "-", coul="otMuted")
            trait(t, xd - (len(s) - 1) * W - 1.1 * W, xd + 0.3, y - 0.22)
        else:
            etiq(t, xa, y + 0.12, rf"${n} = {d} \times {n // d} + {n % d}$", ancre="west", coul="otMuted")
            ecrire(t, xd, y, s)
        y -= 0.55
    etiq(t, xa, y + 0.55 + 0.12, rf"${lx(a)} = {d} \times {q} + {a % d}$", ancre="west", coul=NAVY)
    return y_bas


# ---------------------------------------------------------------------------
# Exercice 1 : le stand de crêpes
# ---------------------------------------------------------------------------
RECETTE1 = sum(n * p for _, n, p in EX1_VENTES)
DEP1 = sum(v for _, v in EX1_DEPENSES)
MAQ1 = RECETTE1 - EX1_ECART


def note(t, xa, ya, xb, yb, titre, lignes):
    t.append(rf"\filldraw[fill=otNavy!5, draw=otNavy!60, line width=0.8pt, rounded corners=3pt] ({f2(xa)},{f2(ya)}) rectangle ({f2(xb)},{f2(yb)});")
    etiq(t, xa + 0.2, yb - 0.3, titre, ancre="west", coul=NAVY, police=GRAS)
    for k, li in enumerate(lignes):
        etiq(t, xa + 0.2, yb - 0.85 - 0.5 * k, li, ancre="west", coul="otInk", police=TXT)


def ex1_enonce():
    t = debut()
    n = 10
    w = 4.3 / n
    for k in range(n):
        t.append(rf"\filldraw[fill={'otRed!55' if k % 2 == 0 else 'white'}, draw=otRed!70, line width=0.6pt] ({f2(0.2 + k * w)},3.950) rectangle ({f2(0.2 + (k + 1) * w)},4.550);")
    for x in (0.35, 4.35):
        t.append(rf"\draw[otInk!60, line width=1.2pt] ({f2(x)},1.550) -- ({f2(x)},3.950);")
    t.append(r"\filldraw[fill=otNavy!6, draw=otNavy, line width=1.2pt, rounded corners=2pt] (0.550,1.900) rectangle (4.150,3.750);")
    etiq(t, 2.35, 3.38, "Crêpes", coul=NAVY, police=GRAS)
    for k, (sorte, _, prix) in enumerate(EX1_VENTES):
        etiq(t, 2.35, 2.83 - 0.52 * k, f"au {sorte} : {prix} €", coul="otInk", police=TXT)
    t.append(r"\filldraw[fill=otOrange!18, draw=otOrange!60!black, line width=0.9pt] (0.200,0.500) rectangle (4.500,1.550);")
    for x in (0.72, 3.98):
        t.append(rf"\filldraw[fill=white, draw=otMuted, line width=0.6pt] ({f2(x)},1.030) ellipse (0.36 and 0.12);")
        t.append(rf"\filldraw[fill=otOrange!40, draw=otOrange!70!black, line width=0.5pt] ({f2(x)},1.055) ellipse (0.25 and 0.075);")
    etiq(t, 2.35, 1.02, "Kermesse", coul=ORANGE, police=GRAS)
    note(t, 4.9, 2.55, 8.8, 4.55, "Ventes", [f"{sorte} : {nb}" for sorte, nb, _ in EX1_VENTES])
    note(t, 4.9, 0.3, 8.8, 2.3, "Dépenses", [f"{quoi} : {v} €" for quoi, v in EX1_DEPENSES])
    return fin(t)


def ex1_corrige(q):
    t = debut()
    x0, h = 1.0, 0.6
    if q == 1:
        y = 1.6
        xa = x0
        for (sorte, nb, prix), fond, coul in zip(EX1_VENTES, ("otNavy!22", "otOrange!30"), (NAVY, ORANGE)):
            xb = xa + nb * prix * S1
            barre(t, xa, xb, y, h, fond)
            etiq(t, (xa + xb) / 2, y + h / 2, f"{nb * prix} €", coul=coul, police=TXT)
            accolade_haut(t, xa, xb, y + h + 0.08, deux_lignes(f"au {sorte}", rf"${nb} \times {prix} = {nb * prix}$"), coul=coul)
            xa = xb
        parts = [nb * prix for _, nb, prix in EX1_VENTES]
        accolade_bas(t, x0, xa, y - 0.08, rf"recette : ${parts[0]} + {parts[1]} = {RECETTE1}$", police=TXT)
    elif q == 2:
        y = 1.55
        xa = x0
        for (_, v), fond in zip(EX1_DEPENSES, ("otRed!35", "otRed!18")):
            barre(t, xa, xa + v * S1, y, h, fond)
            xa += v * S1
        xd = xa
        xb = xd + (RECETTE1 - DEP1) * S1
        barre(t, xd, xb, y, h, "otGreenDark!22")
        etiq(t, (xd + xb) / 2, y + h / 2, f"{RECETTE1 - DEP1} €", coul=VERT, police=TXT)
        accolade_haut(t, x0, xb, y + h + 0.08, f"recette : {RECETTE1} €", police=TXT)
        v1, v2 = (v for _, v in EX1_DEPENSES)
        accolade_bas(t, x0, xd, y - 0.08, deux_lignes("dépenses", rf"${v1} + {v2} = {DEP1}$"), coul=ROUGE)
        accolade_bas(t, xd, xb, y - 0.08, deux_lignes("bénéfice", rf"${RECETTE1} - {DEP1} = {RECETTE1 - DEP1}$"), coul=VERT)
    else:
        x0 = 0.8
        y1, y2 = 2.75, 1.45
        xc = x0 + RECETTE1 * S1
        xm = x0 + MAQ1 * S1
        etiq(t, x0, y1 + h + 0.05, "stand de crêpes", ancre="south west", coul=ORANGE, police=PETIT)
        barre(t, x0, xc, y1, h, "otOrange!30")
        etiq(t, (x0 + xc) / 2, y1 + h / 2, f"{RECETTE1} €", coul=ORANGE, police=TXT)
        etiq(t, x0, y2 + h + 0.05, "stand de maquillage", ancre="south west", coul=NAVY, police=PETIT)
        barre(t, x0, xm, y2, h, "otNavy!22")
        etiq(t, (x0 + xm) / 2, y2 + h / 2, rf"${RECETTE1} - {EX1_ECART} = {MAQ1}$", coul=NAVY, police=TXT)
        barre(t, xm, xc, y2, h, "white", bord="otRed", style=", dashed")
        t.append(rf"\draw[otMuted, line width=0.6pt, dashed] ({f2(xc)},{f2(y1)}) -- ({f2(xc)},{f2(y2 + h)});")
        accolade_bas(t, xm, xc, y2 - 0.08, f"{EX1_ECART} € de moins", coul=ROUGE)
        etiq(t, 4.0, 0.45, rf"ensemble : ${RECETTE1} + {MAQ1} = {RECETTE1 + MAQ1}$", ancre="north", coul="otInk", police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : les bulbes de tulipes
# ---------------------------------------------------------------------------
def ex2_enonce():
    t = debut()
    # la caisse
    t.append(r"\filldraw[fill=otOrange!25, draw=otOrange!60!black, line width=0.9pt] (0.300,0.600) rectangle (2.500,2.400);")
    for y in (1.2, 1.8):
        t.append(rf"\draw[otOrange!60!black, line width=0.6pt] (0.300,{f2(y)}) -- (2.500,{f2(y)});")
    etiq(t, 1.4, 2.55, deux_lignes("caisse de", f"{EX2_BULBES} bulbes"), ancre="south", coul="otInk", police=TXT)
    # la caissette : 2 rangées
    xa, xb, ya, yb = 3.0, 5.6, 2.5, 3.45
    t.append(rf"\filldraw[fill=otOrange!12, draw=otOrange!60!black, line width=0.9pt] ({f2(xa)},{f2(ya)}) rectangle ({f2(xb)},{f2(yb)});")
    par_rangee = EX2_CAISSETTE // 2
    for k in range(EX2_CAISSETTE):
        bulbe(t, xa + 0.3 + (k % par_rangee) * (xb - xa - 0.6) / (par_rangee - 1), ya + 0.22 + 0.42 * (k // par_rangee))
    etiq(t, (xa + xb) / 2, yb + 0.1, f"caissette de {EX2_CAISSETTE} bulbes", ancre="south", coul="otInk", police=PETIT)
    # la jardinière
    xa, xb, ya, yb = 3.0, 5.6, 0.7, 1.25
    t.append(rf"\filldraw[fill=otOrange!35, draw=otOrange!60!black, line width=0.9pt] ({f2(xa)},{f2(yb)}) -- ({f2(xb)},{f2(yb)}) -- ({f2(xb - 0.2)},{f2(ya)}) -- ({f2(xa + 0.2)},{f2(ya)}) -- cycle;")
    for k in range(EX2_JARDINIERE):
        bulbe(t, xa + 0.3 + k * (xb - xa - 0.6) / (EX2_JARDINIERE - 1), yb + 0.12)
    etiq(t, (xa + xb) / 2, ya - 0.1, f"jardinière de {EX2_JARDINIERE} bulbes", ancre="north", coul="otInk", police=PETIT)
    # les parterres
    for k in range(EX2_PARTERRES):
        x, y = 6.55 + 0.95 * (k % 3), 2.55 - 0.8 * (k // 3)
        t.append(rf"\filldraw[fill=otGreenDark!25, draw=otGreenDark, line width=0.7pt] ({f2(x)},{f2(y)}) ellipse (0.38 and 0.25);")
    etiq(t, 7.5, 3.0, f"{EX2_PARTERRES} parterres", ancre="south", coul=VERT, police=PETIT)
    return fin(t)


def barre_groupes(t, x0, y, h, n, taille, fond):
    """n morceaux de barre égaux, de taille bulbes chacun (à l'échelle S2)."""
    for k in range(n):
        barre(t, x0 + k * taille * S2, x0 + (k + 1) * taille * S2, y, h, fond)
    return x0 + n * taille * S2


def ex2_corrige(q):
    t = debut()
    d = (EX2_CAISSETTE, EX2_JARDINIERE, EX2_PARTERRES)[q - 1]
    qt, r = divmod(EX2_BULBES, d)
    poser_division(t, EX2_BULBES, d, 1.2, 4.4, 3.55)
    x0, y, h = 0.4, 0.95, 0.45
    if q == 1:
        xr = barre_groupes(t, x0, y, h, qt, d, "otNavy!22")
        barre(t, xr, xr + r * S2, y, h, "otOrange!45")
        barre(t, xr, xr + d * S2, y, h, "none", bord=ORANGE, style=", dashed")
        accolade_bas(t, x0, xr, y - 0.08, f"{qt} caissettes pleines de {d} bulbes", coul=NAVY)
        etiq(t, xr + d * S2, y + h + 0.08, rf"{r} bulbes : ${qt} + 1 = {qt + 1}$ caissettes", ancre="south east", coul=ORANGE, police=PETIT)
    elif q == 2:
        xr = barre_groupes(t, x0, y, h, qt, d, "otGreenDark!22")
        barre(t, xr, xr + r * S2, y, h, "otOrange!45")
        accolade_bas(t, x0, xr, y - 0.08, f"{qt} jardinières complètes de {d} bulbes", coul=VERT)
        etiq(t, xr + r * S2, y + h + 0.08, rf"reste : {r} bulbes, ${r} < {d}$", ancre="south east", coul=ORANGE, police=PETIT)
    else:
        xr = barre_groupes(t, x0, y, h, d, qt, "otGreenDark!22")
        for k in range(d):
            etiq(t, x0 + (k + 0.5) * qt * S2, y + h / 2, str(qt), coul=VERT, police=PETIT)
        for k in range(r):
            bulbe(t, xr + 0.2 + 0.26 * k, y + h / 2 - 0.05)
        accolade_bas(t, x0, xr, y - 0.08, rf"{d} parterres de {qt} bulbes : ${d} \times {qt} = {d * qt}$", coul=VERT)
        etiq(t, xr + 0.2 + 0.26 * (r - 1) + 0.15, y + h + 0.08, f"{r} bulbes pour l’an prochain", ancre="south east", coul=ORANGE, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : les sablés du goûter
# ---------------------------------------------------------------------------
UN = {nom: m // EX3_POUR for nom, m in EX3_RECETTE}         # masse pour un sablé
NB3 = EX3_PAQUET // UN["farine"]                             # sablés possibles avec le paquet


def ex3_enonce():
    t = debut()
    t.append(r"\filldraw[fill=otOrange!8, draw=otOrange!60!black, line width=1pt, rounded corners=4pt] (0.300,0.400) rectangle (4.900,3.900);")
    etiq(t, 0.6, 3.45, f"Recette pour {EX3_POUR} sablés", ancre="west", coul=ORANGE, police=GRAS)
    for k, (nom, m) in enumerate(EX3_RECETTE):
        etiq(t, 0.75, 2.8 - 0.5 * k, f"{nom} : {m} g", ancre="west", coul="otInk", police=TXT)
    for k in range(3):
        x = 3.6 + 0.62 * (k % 2) - 0.31 * (k // 2)
        y = 2.4 - 0.62 * k
        t.append(rf"\filldraw[fill=otOrange!35, draw=otOrange!70!black, line width=0.7pt] ({f2(x)},{f2(y)}) circle (0.27);")
        for dx, dy in ((-0.09, 0.06), (0.08, 0.08), (0.0, -0.09)):
            t.append(rf"\fill[otOrange!70!black] ({f2(x + dx)},{f2(y + dy)}) circle (0.03);")
    # le paquet de farine
    t.append(r"\filldraw[fill=white, draw=otNavy, line width=1pt] (5.700,0.400) -- (7.900,0.400) -- (7.900,3.200) -- (7.600,3.650) -- (6.000,3.650) -- (5.700,3.200) -- cycle;")
    t.append(r"\draw[otNavy, line width=0.6pt] (5.700,3.200) -- (7.900,3.200);")
    etiq(t, 6.8, 2.35, "farine", coul=NAVY, police=GRAS)
    etiq(t, 6.8, 1.6, f"{tt(EX3_PAQUET)} g", coul=NAVY, police=TXT)
    return fin(t)


def ex3_corrige(q):
    t = debut()
    if q == 1:
        moitie = EX3_POUR // 2
        larg = (2.0, 1.15, 1.15, 3.7)
        x0, ytop, hh, hr = 0.3, 3.3, 0.6, 0.55
        xs = [x0]
        for l_ in larg:
            xs.append(xs[-1] + l_)
        tete = ("sablés", str(EX3_POUR), str(moitie), rf"${EX3_POUR} + {EX3_POUR} + {moitie} = {EX3_CIBLE}$")
        for k, txt in enumerate(tete):
            cellule(t, xs[k], ytop - hh, larg[k], hh, txt, fond="otGreenDark!12" if k == 3 else "otNavy!8")
        for i, (nom, m) in enumerate(EX3_RECETTE):
            yb = ytop - hh - (i + 1) * hr
            ligne = (f"{nom} (g)", str(m), str(m // 2), rf"${m} + {m} + {m // 2} = {2 * m + m // 2}$")
            for k, txt in enumerate(ligne):
                cellule(t, xs[k], yb, larg[k], hr, txt, fond="otGreenDark!12" if k == 3 else "white")
        fleche_courbe(t, xs[1] + larg[1] / 2, xs[2] + larg[2] / 2, ytop + 0.05, r"$\div 2$")
        etiq(t, x0, ytop - hh - 3 * hr - 0.25, f"{moitie} sablés : la moitié de la recette", ancre="north west", coul="otMuted", police=PETIT)
    elif q == 2:
        poser_division(t, EX3_PAQUET, UN["farine"], 1.65, 4.4, 4.0)
        x0, y, h = 0.4, 0.95, 0.45
        xr = x0 + NB3 * UN["farine"] * S3
        barre(t, x0, xr, y, h, "otNavy!15")
        for k in range(1, NB3):
            x = x0 + k * UN["farine"] * S3
            t.append(rf"\draw[otNavy!70, line width=0.35pt] ({f2(x)},{f2(y)}) -- ({f2(x)},{f2(y + h)});")
        reste = EX3_PAQUET - NB3 * UN["farine"]
        barre(t, xr, xr + reste * S3, y, h, "otOrange!60")
        etiq(t, x0, y + h + 0.08, f"1 sablé : {UN['farine']} g", ancre="south west", coul=NAVY, police=PETIT)
        etiq(t, xr + reste * S3, y + h + 0.08, rf"reste : {reste} g, ${reste} < {UN['farine']}$", ancre="south east", coul=ORANGE, police=PETIT)
        accolade_bas(t, x0, xr, y - 0.08, rf"{NB3} sablés : ${UN['farine']} \times {NB3} = {NB3 * UN['farine']}$ g", coul=NAVY)
    else:
        larg = (2.0, 1.4, 1.4, 1.6)
        x0, ytop, hh, hr = 0.3, 3.2, 0.6, 0.55
        xs = [x0]
        for l_ in larg:
            xs.append(xs[-1] + l_)
        for k, txt in enumerate(("sablés", str(EX3_POUR), "1", str(NB3))):
            cellule(t, xs[k], ytop - hh, larg[k], hh, txt, fond="otGreenDark!12" if k == 3 else "otNavy!8")
        lignes = [(nom, m) for nom, m in EX3_RECETTE if nom != "farine"]
        for i, (nom, m) in enumerate(lignes):
            yb = ytop - hh - (i + 1) * hr
            for k, txt in enumerate((f"{nom} (g)", str(m), str(m // EX3_POUR), str(NB3 * (m // EX3_POUR)))):
                cellule(t, xs[k], yb, larg[k], hr, txt, fond="otGreenDark!12" if k == 3 else "white")
        fleche_courbe(t, xs[1] + larg[1] / 2, xs[2] + larg[2] / 2 - 0.08, ytop + 0.05, rf"$\div {EX3_POUR}$")
        fleche_courbe(t, xs[2] + larg[2] / 2 + 0.08, xs[3] + larg[3] / 2, ytop + 0.05, rf"$\times {NB3}$", coul=NAVY)
        yb = ytop - hh - len(lignes) * hr
        for i, (nom, m) in enumerate(lignes):
            u = m // EX3_POUR
            etiq(t, x0, yb - 0.25 - 0.5 * i, rf"{nom} : ${m} \div {EX3_POUR} = {u}$ et ${NB3} \times {u} = {NB3 * u}$", ancre="north west", coul="otInk", police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Problèmes};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · CM2};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Problèmes à étapes", "Diviser et interpréter le reste", "Synthèse : les sablés du goûter"]
    for k, th in enumerate(themes):
        y = 2.9 - 0.7 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    # petit schéma en barres décoratif : deux morceaux et le total cherché
    barre(t, 5.6, 7.1, 3.95, 0.45, "otNavy!22")
    barre(t, 7.1, 8.2, 3.95, 0.45, "otOrange!30")
    accolade_haut(t, 5.6, 8.2, 4.48, "?", coul=VERT, police=GRAS)
    return fin(t)


FIGURES = {
    "stand-de-crepes-prix-et-depenses": ex1_enonce(),
    "recette-124-fois-2-plus-58-fois-3-egal-422": ex1_corrige(1),
    "benefice-422-moins-62-egal-360": ex1_corrige(2),
    "maquillage-87-euros-de-moins-que-les-crepes": ex1_corrige(3),
    "bulbes-de-tulipes-caissettes-jardinieres-parterres": ex2_enonce(),
    "263-divise-par-12-il-faut-22-caissettes": ex2_corrige(1),
    "263-divise-par-8-32-jardinieres-reste-7": ex2_corrige(2),
    "263-divise-par-9-29-bulbes-par-parterre-reste-2": ex2_corrige(3),
    "recette-de-12-sables-farine-beurre-sucre": ex3_enonce(),
    "tableau-de-proportionnalite-12-12-6-30-sables": ex3_corrige(1),
    "paquet-de-1000-g-66-sables-de-15-g": ex3_corrige(2),
    "un-sable-8-g-de-beurre-5-g-de-sucre-66-sables": ex3_corrige(3),
    "carte-exercices-problemes-cm2": carte(),
}
