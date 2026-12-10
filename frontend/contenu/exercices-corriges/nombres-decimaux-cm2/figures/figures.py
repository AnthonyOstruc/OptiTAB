# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les nombres décimaux : CM2 ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/nombres-decimaux-cm2 --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
dessins sont fidèles aux données ci-dessous : chaque chiffre est dans la colonne
de son rang (tableaux de numération, opérations posées virgule sous virgule),
droites graduées à l'échelle (un point d'abscisse x est à sa place), parcours de
la sortie à vélo à l'échelle des distances. ../verifier.py relit ces données et
les compare à la page.

La page a 3 exercices : ex1_* (écrire et décomposer : dictée de nombres), ex2_*
(comparer, ranger, arrondir : course d'escargots) et ex3_* (synthèse : sortie à
vélo).
"""
from fractions import Fraction as F
from math import floor

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
TAB = r"\otRegular\fontsize{9.5}{11}\selectfont"
TETE = r"\otRegular\fontsize{6.8}{8.5}\selectfont"
CHIF = r"\otRegular\fontsize{13}{15}\selectfont"       # chiffres des tableaux et des opérations posées
GROS = r"\otRegular\fontsize{24}{28}\selectfont"       # nombre écrit en grand
RET = r"\otRegular\fontsize{7.5}{9}\selectfont"        # retenues


def D(s):
    return F(s.replace(",", "."))


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1 = (("A", "quinze unités et quatre dixièmes", D("15,4")),
       ("B", "trois unités et soixante-quatre millièmes", D("3,064")),
       ("C", "six-cent-sept millièmes", D("0,607")))
EX2 = (("Turbo", D("1,27")), ("Caramel", D("1,207")), ("Noisette", D("1,072")), ("Biscotte", D("1,2")))
EX2_PRALINE = D("1,203")
EX3_ETAPES = (("lundi", D("12,68")), ("mardi", D("9,8")), ("mercredi", D("14,265")))
EX3_LIEUX = ("départ", "le lac", "le moulin", "le château")
EX3_DEFI, EX3_TRONCONS = 40, 5

NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange!90!black", "otRed"
C_VIRG = "otRed"                            # virgule dessinée


def f2(x):
    return f"{float(x):.3f}"


def tx(q, mini=0):
    """Écriture décimale exacte à la française, sans espace : 3,028 ; au moins `mini` décimales."""
    q = F(q)
    e, r = divmod(q.numerator, q.denominator)
    dec, k = "", 0
    while (r or k < mini) and k < 8:
        r *= 10
        c, r = divmod(r, q.denominator)
        dec += str(c)
        k += 1
    assert r == 0, q
    return str(e) + ("," + dec if dec else "")


def lx(q, mini=0):
    """Même écriture en LaTeX : 3{,}028 ; 1\\,000."""
    ent, _, dec = tx(q, mini).partition(",")
    if len(ent) >= 4:
        g = []
        while ent:
            g.insert(0, ent[-3:])
            ent = ent[:-3]
        ent = r"\,".join(g)
    return ent + ("{,}" + dec if dec else "")


def tt(q, mini=0):
    """Nombre écrit dans la police du site (légendes sans calcul) : 3,028."""
    return lx(q, mini).replace("{,}", ",")


def ndec(q):
    return len(tx(q).partition(",")[2])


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


def point(t, x, y, coul=NAVY, r=0.065):
    t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle ({f2(r)});")


def fleche(t, coul, xa, ya, xb, yb):
    t.append(rf"\draw[{coul}, line width=0.9pt, -{{Stealth[length=1.8mm]}}] ({f2(xa)},{f2(ya)}) -- ({f2(xb)},{f2(yb)});")


def deux_lignes(a, b):
    return rf"\begin{{tabular}}{{@{{}}c@{{}}}}{a}\\{b}\end{{tabular}}"


# ---------------------------------------------------------------------------
# Chiffres posés : un chiffre par colonne, virgule dessinée entre deux colonnes
# ---------------------------------------------------------------------------
W = 0.44                                   # largeur d'une colonne d'opération posée


def chiffre(t, x, y, c, coul="otInk", police=CHIF):
    """Un chiffre, posé sur sa ligne de base y."""
    t.append(rf"\node[anchor=base, text={coul}, font={police}, inner sep=0pt] at ({f2(x)},{f2(y)}) {{{c}}};")


def virgule(t, x, y):
    """Virgule dessinée (point et queue), à la limite des unités et des dixièmes, sur la ligne de base y."""
    t.append(rf"\fill[{C_VIRG}] ({f2(x)},{f2(y + 0.045)}) circle (0.05);")
    t.append(rf"\draw[{C_VIRG}, line width=1.1pt] ({f2(x + 0.035)},{f2(y + 0.03)}) -- ({f2(x - 0.03)},{f2(y - 0.1)});")


def ecrire(t, xd, y, s, couls=None, police=CHIF, w=W):
    """Écrit la chaîne s (« 3,028 », « 42 ») chiffre par chiffre, le dernier chiffre en xd.
    couls[k] = couleur du k-ième chiffre en partant de la gauche (virgule non comptée)."""
    n = len([c for c in s if c != ","])
    col, k = 0, n
    for c in reversed(s):
        if c == ",":
            virgule(t, xd - (col - 0.5) * w, y)
            continue
        k -= 1
        coul = couls[k] if couls and k < len(couls) and couls[k] else "otInk"
        chiffre(t, xd - col * w, y, c, coul, police)
        col += 1


def ecrire_unites(t, xu, y, q, mini=0, couls=None, w=W):
    """Écrit q avec son chiffre des unités en xu (pour poser virgule sous virgule)."""
    s = tx(q, mini)
    nd = len(s.partition(",")[2])
    ecrire(t, xu + nd * w, y, s, couls, w=w)


def signe(t, x, y, s, coul="otInk"):
    t.append(rf"\node[anchor=base, text={coul}, font={CHIF}, inner sep=0pt] at ({f2(x)},{f2(y)}) {{${s}$}};")


def trait(t, xa, xb, y):
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")


def rangs(q, mini=0):
    """{rang: chiffre} ; rang 0 = unités, 1 = dizaines, -1 = dixièmes…"""
    ent, _, dec = tx(q, mini).partition(",")
    r = {i: c for i, c in enumerate(reversed(ent))}
    r.update({-(j + 1): c for j, c in enumerate(dec)})
    return r


NOM_RANG = {2: "centaines", 1: "dizaines", 0: "unités", -1: "dixièmes", -2: "centièmes", -3: "millièmes"}


def tableau(t, x0, ytop, liste_rangs, lc, hh, hr, lignes, gauche=None, droite=None):
    """Tableau de numération. lignes = [(nombre ou None, mini, couls par rang)] ;
    gauche = (largeur, titre, [textes]) et droite = (largeur, titre, [textes]) : colonnes de texte.
    Renvoie (x du centre de chaque rang, x de la limite unités/dixièmes, y bas du tableau)."""
    x = x0
    xs = {}
    if gauche:
        cellule(t, x, ytop - hh, gauche[0], hh, gauche[1], fond="otNavy!8", police=TETE)
        x += gauche[0]
    for r in liste_rangs:
        cellule(t, x, ytop - hh, lc, hh, NOM_RANG[r], fond="otNavy!8" if r >= 0 else "otOrange!12", police=TETE)
        xs[r] = x + lc / 2
        x += lc
    if droite:
        cellule(t, x, ytop - hh, droite[0], hh, droite[1], fond="otNavy!8", police=TETE)
    for i, (q, mini, couls) in enumerate(lignes):
        yb = ytop - hh - (i + 1) * hr
        xx = x0
        if gauche:
            cellule(t, xx, yb, gauche[0], hr, gauche[2][i], police=TAB)
            xx += gauche[0]
        for r in liste_rangs:
            cellule(t, xx, yb, lc, hr)
            xx += lc
        if droite:
            cellule(t, xx, yb, droite[0], hr, droite[2][i], police=TAB)
        if q is not None:
            for r, c in rangs(q, mini).items():
                chiffre(t, xs[r], yb + 0.24, c, (couls or {}).get(r, "otInk"))
            if any(r < 0 for r in rangs(q, mini)):
                virgule(t, xs[0] + lc / 2, yb + 0.24)
    xv = xs[0] + lc / 2
    ybas = ytop - hh - len(lignes) * hr
    t.append(rf"\draw[{C_VIRG}, line width=1.4pt] ({f2(xv)},{f2(ybas)}) -- ({f2(xv)},{f2(ytop)});")
    return xs, xv, ybas


# ---------------------------------------------------------------------------
# Droites graduées et sauts
# ---------------------------------------------------------------------------
def graduation(t, x0, y, u, a, b, pas, grand, decimales=0, police=PETIT):
    """Graduation de a à b (pas : petit intervalle, grand : intervalle des grandes graduations, étiquetées) ;
    u = longueur d'une unité (cm). Renvoie la fonction abscisse → x."""
    def X(v):
        return x0 + float((F(v) - a) * u)
    t.append(rf"\draw[otInk, line width=0.9pt, -{{Stealth[length=2mm]}}] ({f2(x0)},{f2(y)}) -- ({f2(X(b) + 0.4)},{f2(y)});")
    n = int((b - a) / pas)
    for k in range(n + 1):
        v = a + k * pas
        gr = (v - a) % grand == 0
        h = 0.14 if gr else 0.08
        t.append(rf"\draw[otInk, line width={'0.9' if gr else '0.5'}pt] ({f2(X(v))},{f2(y - h)}) -- ({f2(X(v))},{f2(y + h)});")
        if gr:
            etiq(t, X(v), y - 0.17, tt(v, decimales), ancre="north", coul="otInk", police=police)
    return X


def saut(t, xa, xb, y, haut, coul, texte, ancre="south", xl=None, yl=None):
    t.append(rf"\draw[{coul}, line width=1.1pt, -{{Stealth[length=2.2mm]}}] ({f2(xa)},{f2(y + 0.1)}) .. controls ({f2(xa)},{f2(y + haut)}) and ({f2(xb)},{f2(y + haut)}) .. ({f2(xb)},{f2(y + 0.1)});")
    etiq(t, (xa + xb) / 2 if xl is None else xl, y + 0.75 * haut + 0.04 if yl is None else yl, texte, ancre=ancre, coul=coul, police=PETIT)


# ---------------------------------------------------------------------------
# Exercice 1 : dictée de nombres
# ---------------------------------------------------------------------------
R1 = (1, 0, -1, -2, -3)
A_, B_, C_ = (v for _, _, v in EX1)


def ex1_enonce():
    t = debut()
    t.append(r"\filldraw[fill=otNavy!6, draw=otNavy, line width=1pt, rounded corners=5pt] (0.2,2.75) rectangle (8.6,5.05);")
    etiq(t, 0.5, 4.7, "Dictée de nombres", ancre="west", coul=NAVY, police=GRAS)
    for k, (lettre, mots, _) in enumerate(EX1):
        etiq(t, 0.6, 4.15 - 0.5 * k, rf"${lettre}$ : {mots}", ancre="west", police=TXT)
    tableau(t, 0.2, 2.35, R1, 1.3, 0.55, 0.62, [(None, 0, None)] * 3, gauche=(0.9, "", [rf"${lettre}$" for lettre, _, _ in EX1]))
    return fin(t)


def ex1_corrige(q):
    t = debut()
    if q == 1:
        lignes = []
        for lettre, _, v in EX1:
            couls = {r: (NAVY if r >= 0 else ORANGE) for r in rangs(v)}
            if lettre == "B":
                couls[-1] = ROUGE                       # le 0 qui garde la place des dixièmes
            lignes.append((v, 0, couls))
        xs, xv, yb = tableau(t, 0.2, 3.3, R1, 1.3, 0.55, 0.72, lignes, gauche=(0.9, "", [rf"${lettre}$" for lettre, _, _ in EX1]),
                             droite=(1.5, "nombre", [tt(v) for _, _, v in EX1]))
        mil = int((B_ - int(B_)) * 1000)
        etiq(t, 0.2, yb - 0.2, rf"${mil}$ millièmes : $\dfrac{{{mil}}}{{1\,000}} = {lx(F(mil, 1000))}$", ancre="north west", coul="otInk", police=TXT)
        etiq(t, 0.2, yb - 0.95, "le 0 en rouge garde la place des dixièmes", ancre="north west", coul=ROUGE, police=PETIT)
    elif q == 2:
        y, xd, w = 2.3, 5.0, 0.6
        ecrire(t, xd, y, tx(B_), ["otInk", ROUGE, NAVY, ORANGE], police=GROS, w=w)
        x3, x0_, x2, x8 = xd - 3 * w, xd - 2 * w, xd - w, xd
        r = rangs(B_)
        fleche(t, "otMuted", x3, y + 0.7, 1.75, 3.62)
        etiq(t, 0.3, 3.75, f"{r[0]} unités", ancre="west", coul="otMuted", police=TXT)
        fleche(t, ROUGE, x0_ + 0.05, y + 0.7, 5.75, 3.62)
        etiq(t, 5.85, 3.75, f"{r[-1]} dixième", ancre="west", coul=ROUGE, police=TXT)
        fleche(t, NAVY, x2, y - 0.15, 3.5, 1.5)
        etiq(t, 0.3, 1.1, rf"{r[-2]} centièmes : $\dfrac{{{r[-2]}}}{{100}} = {lx(F(int(r[-2]), 100))}$", ancre="west", coul=NAVY, police=TXT)
        fleche(t, ORANGE, x8, y - 0.15, 5.35, 1.5)
        etiq(t, 4.7, 1.1, rf"{r[-3]} millièmes : $\dfrac{{{r[-3]}}}{{1\,000}} = {lx(F(int(r[-3]), 1000))}$", ancre="west", coul=ORANGE, police=TXT)
        sans0 = int(B_) + F(int(r[-2] + r[-3]), 100)
        etiq(t, 4.45, 0.3, rf"${lx(A_)} = {lx(A_, 2)}$ \quad mais \quad ${lx(B_)} < {lx(sans0)}$", coul="otInk", police=TXT)
    else:
        rb, rc = rangs(B_), rangs(C_)
        for xu, termes, total in ((1.25, ((int(B_), 1), (int(rb[-2]), 100), (int(rb[-3]), 1000)), B_),
                                  (5.6, ((int(rc[-1]), 10), (int(rc[-3]), 1000)), C_)):
            ys = (4.1, 3.15, 2.2)[:len(termes)]
            for k, (yy, (num, den)) in enumerate(zip(ys, termes)):
                v = F(num, den)
                s = tx(v)
                couls = [NAVY if v >= 1 else ("otMuted" if c == "0" else ORANGE) for c in s if c != ","]
                ecrire_unites(t, xu, yy, v, couls=couls)
                if k:
                    signe(t, xu - 1.15 * W, yy, "+")
                xl = xu + 4 * W + 0.25
                if v >= 1:
                    etiq(t, xl, yy + 0.12, f"{tx(v)} unités", ancre="west", coul=NAVY, police=PETIT)
                else:
                    etiq(t, xl, yy + 0.12, rf"$\dfrac{{{num}}}{{{lx(den)}}}$", ancre="west", coul=ORANGE, police=TXT)
            yt = ys[-1] - 0.3
            trait(t, xu - 1.4 * W, xu + 3.5 * W, yt)
            ecrire_unites(t, xu, yt - 0.55, total, couls=[NAVY] * 4)
        etiq(t, 0.3, 0.45, rf"${lx(B_)} = \dfrac{{{lx(B_ * 1000)}}}{{1\,000}}$", ancre="west", coul="otInk", police=TXT)
        etiq(t, 4.9, 0.45, rf"${lx(C_)} = \dfrac{{{lx(C_ * 1000)}}}{{1\,000}}$", ancre="west", coul="otInk", police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : course d'escargots
# ---------------------------------------------------------------------------
def escargot(t, cx, y0):
    """Escargot posé sur le sol y0, tourné vers la droite ; coquille de rayon 0,38."""
    t.append(rf"\filldraw[fill=otOrange!22, draw=otOrange!60!black, line width=0.6pt, rounded corners=2pt] ({f2(cx - 0.62)},{f2(y0)}) rectangle ({f2(cx + 0.5)},{f2(y0 + 0.16)});")
    t.append(rf"\filldraw[fill=otOrange!22, draw=otOrange!60!black, line width=0.6pt, rounded corners=3pt] ({f2(cx + 0.32)},{f2(y0)}) rectangle ({f2(cx + 0.6)},{f2(y0 + 0.42)});")
    for xa, xb, yb in ((cx + 0.4, cx + 0.36, y0 + 0.7), (cx + 0.53, cx + 0.62, y0 + 0.68)):
        t.append(rf"\draw[otInk!70, line width=0.6pt] ({f2(xa)},{f2(y0 + 0.42)}) -- ({f2(xb)},{f2(yb)});")
        t.append(rf"\fill[otInk!70] ({f2(xb)},{f2(yb)}) circle (0.035);")
    t.append(rf"\filldraw[fill=otRed!35, draw=otOrange!60!black, line width=0.7pt] ({f2(cx - 0.12)},{f2(y0 + 0.5)}) circle (0.38);")
    t.append(rf"\draw[otOrange!60!black, line width=0.6pt] ({f2(cx - 0.08)},{f2(y0 + 0.48)}) circle (0.24);")
    t.append(rf"\draw[otOrange!60!black, line width=0.6pt] ({f2(cx - 0.05)},{f2(y0 + 0.47)}) circle (0.11);")


def ex2_enonce():
    t = debut()
    etiq(t, 0.3, 3.85, "Distances parcourues au bout de vingt minutes", ancre="west", coul=NAVY, police=GRAS)
    y0 = 2.0
    t.append(rf"\draw[otGreenDark!55, line width=1.2pt] (0.2,{f2(y0)}) -- (8.8,{f2(y0)});")
    for k, (nom, v) in enumerate(EX2):
        cx = 1.1 + 2.2 * k
        escargot(t, cx, y0)
        etiq(t, cx, y0 + 1.05, nom, ancre="south", coul="otInk", police=TXT)
        etiq(t, cx, y0 - 0.2, rf"{tt(v)} m", ancre="north", coul=NAVY, police=TXT)
    return fin(t)


def arrondi_dixieme(v):
    """Arrondi au dixième : on regarde le chiffre des centièmes."""
    base = F(floor(v * 10), 10)
    return base + (F(1, 10) if int(rangs(v, 2)[-2]) >= 5 else 0)


def ex2_corrige(q):
    t = debut()
    if q == 1:
        R = (0, -1, -2, -3)
        lignes = []
        for nom, v in EX2:
            nd = ndec(v)
            lignes.append((v, 3, {r: "otMuted" for r in range(-3, -nd)}))
        xs, xv, yb = tableau(t, 0.2, 3.6, R, 1.3, 0.55, 0.62, lignes, gauche=(1.7, "", [nom for nom, _ in EX2]))
        ordre = sorted(v for _, v in EX2)
        etiq(t, 0.2 + (1.7 + 4 * 1.3) / 2, yb - 0.2, "$" + " < ".join(lx(v) for v in ordre) + "$", ancre="north", coul="otInk", police=TXT)
        etiq(t, 0.2 + (1.7 + 4 * 1.3) / 2, yb - 0.85, "zéros ajoutés à la fin : en gris", ancre="north", coul="otMuted", police=PETIT)
    elif q == 2:
        v = dict(EX2)
        bas, haut = F(floor(v["Caramel"] * 100), 100), F(floor(v["Caramel"] * 100) + 1, 100)
        X = graduation(t, 0.7, 1.7, 750, bas, haut, F(1, 1000), F(1, 100), decimales=2)
        for lettre, val, coul in (("B", v["Biscotte"], NAVY), ("P", EX2_PRALINE, VERT), ("C", v["Caramel"], ORANGE)):
            point(t, X(val), 1.7, coul=coul)
            etiq(t, X(val), 1.86, f"${lettre}$", ancre="south", coul=coul, police=TXT)
            etiq(t, X(val), 2.32, tt(val), ancre="south", coul="otMuted", police=PETIT)
        etiq(t, 0.4, 0.75, r"$B$ : Biscotte \quad $P$ : Praline \quad $C$ : Caramel", ancre="west", coul="otMuted", police=PETIT)
        etiq(t, 0.4, 0.2, rf"${lx(bas, 2)} < {lx(v['Caramel'])} < {lx(haut)}$ \quad et \quad ${lx(v['Biscotte'])} < {lx(EX2_PRALINE)} < {lx(v['Caramel'])}$",
             ancre="west", coul="otInk", police=TXT)
    else:
        larg = (1.7, 1.9, 2.0, 2.0)
        tetes = ("Escargot", "Distance (m)", deux_lignes("Chiffre des", "centièmes"), deux_lignes("Arrondi", "au dixième"))
        x, yt = 0.2, 3.9
        for l_, tete in zip(larg, tetes):
            cellule(t, x, yt - 0.7, l_, 0.7, tete, fond="otNavy!8", police=TETE)
            x += l_
        ars = [arrondi_dixieme(v) for _, v in EX2]
        for i, ((nom, v), ar) in enumerate(zip(EX2, ars)):
            y = yt - 0.7 - (i + 1) * 0.6
            fond = "otOrange!14" if ars.count(ar) > 1 else "white"
            x = 0.2
            for l_, val in zip(larg, (nom, tt(v), rangs(v, 2)[-2], tt(ar))):
                cellule(t, x, y, l_, 0.6, val, fond=fond)
                x += l_
        egaux = [(nom, v) for (nom, v), ar in zip(EX2, ars) if ars.count(ar) > 1]
        (n1, v1), (n2, v2) = sorted(egaux, key=lambda z: -z[1])
        yc = yt - 0.7 - 4 * 0.6
        etiq(t, 0.2, yc - 0.2, f"même arrondi pour {n1} et {n2},", ancre="north west", coul="otInk", police=TXT)
        etiq(t, 0.2, yc - 0.7, rf"mais ${lx(v1)} > {lx(v2)}$ : {n1} est devant {n2}", ancre="north west", coul="otInk", police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : sortie à vélo
# ---------------------------------------------------------------------------
S3 = 0.21                                   # 1 km = 0,21 cm
COUL3 = (NAVY, ORANGE, VERT)


def velo(t, bx, by):
    for x in (bx, bx + 0.75):
        t.append(rf"\draw[otInk!75, line width=0.8pt] ({f2(x)},{f2(by)}) circle (0.22);")
    t.append(rf"\draw[otNavy, line width=1pt] ({f2(bx)},{f2(by)}) -- ({f2(bx + 0.3)},{f2(by + 0.32)}) -- ({f2(bx + 0.62)},{f2(by + 0.32)}) -- ({f2(bx + 0.75)},{f2(by)});")
    t.append(rf"\draw[otNavy, line width=1pt] ({f2(bx)},{f2(by)}) -- ({f2(bx + 0.38)},{f2(by)}) -- ({f2(bx + 0.62)},{f2(by + 0.32)});")
    t.append(rf"\draw[otNavy, line width=1pt] ({f2(bx + 0.3)},{f2(by + 0.32)}) -- ({f2(bx + 0.38)},{f2(by)});")
    t.append(rf"\draw[otInk, line width=1.4pt] ({f2(bx + 0.22)},{f2(by + 0.42)}) -- ({f2(bx + 0.36)},{f2(by + 0.42)});")
    t.append(rf"\draw[otInk, line width=1pt] ({f2(bx + 0.62)},{f2(by + 0.32)}) -- ({f2(bx + 0.66)},{f2(by + 0.46)}) -- ({f2(bx + 0.76)},{f2(by + 0.46)});")


def ex3_enonce():
    t = debut()
    etiq(t, 0.3, 3.25, "Les trois étapes de la sortie à vélo", ancre="west", coul=NAVY, police=GRAS)
    velo(t, 7.3, 3.08)
    y = 1.6
    xs = [0.5]
    for _, km in EX3_ETAPES:
        xs.append(xs[-1] + float(km) * S3)
    for k, (jour, km) in enumerate(EX3_ETAPES):
        t.append(rf"\draw[{COUL3[k]}, line width=2.2pt] ({f2(xs[k])},{f2(y)}) -- ({f2(xs[k + 1])},{f2(y)});")
        etiq(t, (xs[k] + xs[k + 1]) / 2, y + 0.2, deux_lignes(jour, f"{tt(km)} km"), ancre="south", coul=COUL3[k], police=TXT)
    for k, lieu in enumerate(EX3_LIEUX):
        t.append(rf"\filldraw[fill=white, draw=otInk, line width=1pt] ({f2(xs[k])},{f2(y)}) circle (0.09);")
        etiq(t, xs[k], y - 0.2, lieu, ancre="north", coul="otInk", police=PETIT)
    return fin(t)


def division_posee(dividende, diviseur):
    """Division posée chiffre par chiffre : (chiffres du quotient, lignes [(nombre, rang du dernier chiffre)])."""
    rg = rangs(dividende)
    chiffres_ = [(r, int(rg[r])) for r in sorted(rg, reverse=True)]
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
    lignes.append((cur, chiffres_[-1][0]))
    return lignes


def ex3_corrige(q):
    t = debut()
    vals = [km for _, km in EX3_ETAPES]
    tot = sum(vals)
    if q == 1:
        xu = 2.0
        for k, (v, yy) in enumerate(zip(vals, (3.7, 3.1, 2.5))):
            s = tx(v, 3)
            nd = ndec(v)
            n = len(s) - 1
            couls = [("otMuted" if i >= n - (3 - nd) else "otInk") for i in range(n)]
            ecrire_unites(t, xu, yy, v, mini=3, couls=couls)
            if k:
                signe(t, xu - 2.3 * W, yy, "+")
        trait(t, xu - 2.5 * W, xu + 3.5 * W, 2.22)
        ecrire_unites(t, xu, 1.65, tot, mini=3, couls=[NAVY] * 5)
        retenue = 0
        for r in range(-3, 2):
            s_ = sum(int(rangs(v, 3).get(r, "0")) for v in vals) + retenue
            retenue = s_ // 10
            if retenue:
                chiffre(t, xu - (r + 1) * W, 4.15, str(retenue), ORANGE, RET)
        etiq(t, 4.4, 3.6, deux_lignes("zéros ajoutés : en gris", "retenues : en orange"), ancre="west", coul="otMuted", police=PETIT)
        og = [floor(v + F(1, 2)) for v in vals]
        etiq(t, 4.4, 2.75, "ordre de grandeur :", ancre="west", coul="otInk", police=TXT)
        etiq(t, 4.4, 2.3, "$" + " + ".join(str(o) for o in og) + f" = {sum(og)}$", ancre="west", coul="otInk", police=TXT)
        etiq(t, 4.4, 1.75, rf"${lx(tot)}$ est proche de ${sum(og)}$", ancre="west", coul=NAVY, police=TXT)
    elif q == 2:
        x0, y, u = 0.7, 1.2, 1.9
        e = floor(tot) + 1
        X = graduation(t, x0, y, u, F(floor(tot)), F(EX3_DEFI), F(1, 10), F(1))
        point(t, X(tot), y, coul=NAVY)
        etiq(t, X(tot), y - 0.19, tt(tot), ancre="north east", coul=NAVY, police=PETIT)
        saut(t, X(tot), X(e), y, 0.6, VERT, f"$+{lx(e - tot)}$", ancre="south east", xl=X(e) - 0.12, yl=y + 0.66)
        saut(t, X(e), X(EX3_DEFI), y, 1.3, VERT, f"$+{EX3_DEFI - e}$")
        etiq(t, 0.4, 0.3, rf"${lx(e - tot)} + {EX3_DEFI - e} = {lx(EX3_DEFI - tot)}$ \quad ${lx(tot)} + {lx(EX3_DEFI - tot)} = {EX3_DEFI}$", ancre="west", coul="otInk", police=TXT)
    else:
        div = vals[-1]
        qt = div / EX3_TRONCONS
        xu = 1.35
        ecrire_unites(t, xu, 4.2, div)
        xp = xu + ndec(div) * W + 0.4
        t.append(rf"\draw[otInk, line width=1pt] ({f2(xp)},4.550) -- ({f2(xp)},-0.700);")
        t.append(rf"\draw[otInk, line width=1pt] ({f2(xp)},4.020) -- ({f2(xp + 1.9)},4.020);")
        chiffre(t, xp + 0.35, 4.2, str(EX3_TRONCONS))
        ecrire(t, xp + 0.35 + ndec(qt) * W, 3.55, tx(qt), [NAVY] * 4)
        y = 3.6
        partiels = []
        lignes = division_posee(div, EX3_TRONCONS)
        for i, (n, r) in enumerate(lignes):
            s = str(n)
            xd = xu - r * W
            produit = i % 2 == 0 and i < len(lignes) - 1
            ecrire(t, xd, y, s, ["otMuted"] * len(s) if produit else None)
            if produit:
                signe(t, xd - (len(s) - 1) * W - 0.9 * W, y, "-", coul="otMuted")
                trait(t, xd - (len(s) - 1) * W - 1.1 * W, xd + 0.3, y - 0.22)
            else:
                partiels.append((n, y))
            y -= 0.55
        xa = xp + 2.2
        p0 = floor(div)                            # premier dividende partiel : les unités
        etiq(t, xa, 4.32, rf"${p0} = {EX3_TRONCONS} \times {p0 // EX3_TRONCONS} + {p0 % EX3_TRONCONS}$", ancre="west", coul="otMuted", police=TXT)
        for n, yy in partiels[:-1]:
            qd, rr = divmod(n, EX3_TRONCONS)
            texte = rf"${n} = {EX3_TRONCONS} \times {qd}" + (rf" + {rr}$" if rr else "$")
            etiq(t, xa, yy + 0.12, texte, ancre="west", coul="otMuted", police=TXT)
        etiq(t, xa, -0.35, rf"${EX3_TRONCONS} \times {lx(qt)} = {lx(div)}$", ancre="west", coul=NAVY, police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Nombres décimaux};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · CM2};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Écrire jusqu’aux millièmes", "Comparer, ranger, arrondir", "Synthèse : la sortie à vélo"]
    for k, th in enumerate(themes):
        y = 2.9 - 0.7 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    ecrire(t, 8.0, 3.55, tx(B_), ["otInk", ROUGE, NAVY, ORANGE], police=GROS, w=0.6)
    return fin(t)


FIGURES = {
    "dictee-de-nombres-decimaux-jusqu-aux-milliemes": ex1_enonce(),
    "tableau-de-numeration-15-4-3-064-0-607": ex1_corrige(1),
    "valeur-des-chiffres-de-3-064": ex1_corrige(2),
    "3-064-egal-3-plus-6-centiemes-plus-4-milliemes": ex1_corrige(3),
    "course-d-escargots-1-27-1-207-1-072-1-2": ex2_enonce(),
    "ranger-1-072-1-2-1-207-1-27": ex2_corrige(1),
    "encadrer-1-207-entre-1-20-et-1-21": ex2_corrige(2),
    "arrondir-au-dixieme-1-27-1-207-1-072-1-2": ex2_corrige(3),
    "sortie-a-velo-trois-etapes-en-km": ex3_enonce(),
    "addition-posee-12-68-plus-9-8-plus-14-265": ex3_corrige(1),
    "de-36-745-a-40-il-manque-3-255": ex3_corrige(2),
    "division-posee-14-265-divise-par-5": ex3_corrige(3),
    "carte-exercices-nombres-decimaux-cm2": carte(),
}
