# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les nombres décimaux (6e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/nombres-decimaux-6e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
dessins sont fidèles aux données ci-dessous : chaque chiffre est dans la colonne
de son rang (tableaux de numération, opérations posées virgule sous virgule),
demi-droites graduées à l'échelle (un point d'abscisse x est à sa place), plan
de la course et bandes à l'échelle des distances et des sommes. ../verifier.py
relit ces données et les compare à la page.

La page a 4 exercices : ex1_* (écrire et décomposer 63,508), ex2_* (comparer,
ranger, encadrer, arrondir : concours de citrouilles), ex3_* (calculer : atelier
de bougies) et ex4_* (synthèse : course d'orientation).
"""
from fractions import Fraction as F
from math import atan2, cos, degrees, hypot, radians, sin

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
LEG = r"\otRegular\fontsize{10.5}{13}\selectfont"
GRAND = r"\otRegular\fontsize{12}{14}\selectfont"
TAB = r"\otRegular\fontsize{9.5}{11}\selectfont"
TETE = r"\otRegular\fontsize{6.8}{8.5}\selectfont"
CHIF = r"\otRegular\fontsize{13}{15}\selectfont"      # chiffres des tableaux et des opérations posées


def D(s):
    return F(s.replace(",", "."))


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_N = D("63,508")
EX1_Q4 = (("a", F(53, 10)), ("b", F(2, 100)), ("c", F(1205, 1000)), ("d", 8 + F(3, 100)))
EX2 = {"Anis": D("12,4"), "Basile": D("12,36"), "Coline": D("12,09"), "Dario": D("12,5"), "Elsa": D("12,405")}
EX2_POINTS = (("A", "Anis"), ("B", "Basile"), ("C", "Coline"), ("D", "Dario"))
EX2_AXE = (D("12"), D("12,6"))              # demi-droite graduée en centièmes
EX2_INTER = D("12,402")
EX3_BLOCS = (D("2,75"), D("1,8"))
EX3_PRIX_KG, EX3_MECHE = D("6,40"), D("0,35")
EX3_PAILLETTES = (1000, 56)                 # nombre de paillettes, masse du sachet (g)
EX3_BOUGIES = 7
EX4_ETAPES = (("départ", "rouge", D("1,35")), ("rouge", "verte", D("0,8")), ("verte", "bleue", D("2,09")), ("bleue", "arrivée", D("1,4")))
EX4_M = D("3,7")
EX4_PARTICIPANTS, EX4_INSCRIPTION, EX4_BOUTEILLE = 28, D("3,75"), D("0,85")

NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange!90!black", "otRed"
C_VIRG = "otRed"                            # virgule dessinée
COUL_BALISE = {"rouge": "otRed", "verte": "otGreenDark", "bleue": "otNavy"}


def f2(x):
    return f"{float(x):.3f}"


def tx(q, mini=0):
    """Écriture décimale exacte à la française, sans espace : 12,405 ; au moins `mini` décimales."""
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
    """Même écriture en LaTeX : 12{,}405 ; 1\\,820."""
    ent, _, dec = tx(q, mini).partition(",")
    if len(ent) >= 4:
        g = []
        while ent:
            g.insert(0, ent[-3:])
            ent = ent[:-3]
        ent = r"\,".join(g)
    return ent + ("{,}" + dec if dec else "")


def mx(q, mini=0):
    return f"${lx(q, mini)}$"


def tt(q, mini=0):
    """Nombre écrit dans la police du site (légendes sans calcul) : 12,405 ; 1\\,000."""
    return lx(q, mini).replace("{,}", ",")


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


def accolade_bas(t, xa, xb, y, texte, coul="otMuted", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt, mirror}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y - 0.2, texte, ancre="north", coul=coul, police=police)


def accolade_haut(t, xa, xb, y, texte, coul="otMuted", police=PETIT, ancre="south", dx=0.0):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2 + dx, y + 0.2, texte, ancre=ancre, coul=coul, police=police)


def point(t, x, y, coul=NAVY, r=0.065):
    t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle ({f2(r)});")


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
    """Écrit la chaîne s (« 4,55 », « 29120 ») chiffre par chiffre, le dernier chiffre en xd.
    couls[k] = couleur du k-ième chiffre en partant de la gauche (virgule non comptée)."""
    chiffres = [c for c in s if c != ","]
    n = len(chiffres)
    col = 0
    k = n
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


def tableau(t, x0, ytop, liste_rangs, lc, hh, hr, lignes, gauche=None, droite=None, fond_col=None):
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
            fond = fond_col.get(r, "white") if fond_col else "white"
            cellule(t, xx, yb, lc, hr, fond=fond)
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
# Demi-droites graduées
# ---------------------------------------------------------------------------
def graduation(t, x0, y, u, a, b, pas, grand, etiquettes=True, police=PETIT, fleche=True, decimales=None):
    """Graduation de a à b (pas : petit intervalle, grand : intervalle des grandes graduations, étiquetées) ;
    u = longueur d'une unité (cm). Renvoie la fonction abscisse → x."""
    def X(v):
        return x0 + float((F(v) - a) * u)
    fin_x = X(b) + (0.4 if fleche else 0)
    t.append(rf"\draw[otInk, line width=0.9pt{', -{Stealth[length=2mm]}' if fleche else ''}] ({f2(x0)},{f2(y)}) -- ({f2(fin_x)},{f2(y)});")
    n = int((b - a) / pas)
    for k in range(n + 1):
        v = a + k * pas
        gr = (v - a) % grand == 0
        h = 0.14 if gr else 0.08
        t.append(rf"\draw[otInk, line width={'0.9' if gr else '0.5'}pt] ({f2(X(v))},{f2(y - h)}) -- ({f2(X(v))},{f2(y + h)});")
        if gr and etiquettes:
            etiq(t, X(v), y - 0.17, tt(v, decimales or 0), ancre="north", coul="otInk", police=police)
    return X


# ---------------------------------------------------------------------------
# Exercice 1 : écrire et décomposer 63,508
# ---------------------------------------------------------------------------
R1 = (1, 0, -1, -2, -3)
X1, Y1, LC1 = 0.25, 2.2, 1.36


def ex1_enonce():
    t = debut()
    t.append(r"\filldraw[fill=otNavy!6, draw=otNavy, line width=1pt, rounded corners=5pt] (2.1,2.65) rectangle (5.15,3.6);")
    etiq(t, 3.625, 3.125, rf"$N =$ {tt(EX1_N)}", coul=NAVY, police=r"\otRegular\fontsize{15}{18}\selectfont")
    tableau(t, X1, Y1, R1, LC1, 0.55, 0.75, [(None, 0, None)])
    return fin(t)


def ex1_corrige(q):
    t = debut()
    if q == 1:
        xs, xv, yb = tableau(t, X1, 3.1, R1, LC1, 0.55, 0.75, [(EX1_N, 0, {r: (NAVY if r >= 0 else ORANGE) for r in R1})])
        accolade_bas(t, xs[1] - LC1 / 2, xs[0] + LC1 / 2, yb - 0.08, deux_lignes("partie entière", tt(int(EX1_N))), coul=NAVY, police=TXT)
        accolade_bas(t, xs[-1] - LC1 / 2, xs[-3] + LC1 / 2, yb - 0.08, deux_lignes("partie décimale", tt(EX1_N - int(EX1_N))), coul=ORANGE, police=TXT)
    elif q == 2:
        y = 2.25
        x6 = 3.0
        couls = ["otMuted", "otInk", NAVY, "otInk", ORANGE]
        ecrire(t, x6 + 4 * 0.55, y, tx(EX1_N), couls, police=r"\otRegular\fontsize{22}{26}\selectfont", w=0.55)
        x5, x8 = x6 + 2 * 0.55, x6 + 4 * 0.55
        etiq(t, 0.9, 3.55, "6 dizaines : 60", ancre="west", coul="otMuted", police=TXT)
        t.append(rf"\draw[otMuted, line width=0.8pt, -{{Stealth[length=1.8mm]}}] ({f2(x6 - 0.05)},{f2(y + 0.62)}) -- ({f2(x6 - 0.3)},3.26);")
        etiq(t, 0.2, 1.05, rf"5 dixièmes : $\dfrac{{5}}{{10}} = 0{{,}}5$", ancre="west", coul=NAVY, police=TXT)
        t.append(rf"\draw[{NAVY}, line width=0.9pt, -{{Stealth[length=1.8mm]}}] ({f2(x5)},{f2(y - 0.18)}) -- ({f2(x5 - 0.55)},1.42);")
        etiq(t, 4.6, 1.05, rf"8 millièmes : $\dfrac{{8}}{{1\,000}} = 0{{,}}008$", ancre="west", coul=ORANGE, police=TXT)
        t.append(rf"\draw[{ORANGE}, line width=0.9pt, -{{Stealth[length=1.8mm]}}] ({f2(x8)},{f2(y - 0.18)}) -- ({f2(x8 + 0.45)},1.42);")
    elif q == 3:
        xu = 1.9
        ys = (3.55, 2.95, 2.35, 1.75)
        termes = (F(60), F(3), F(5, 10), F(8, 1000))
        for k, (yy, v) in enumerate(zip(ys, termes)):
            ecrire_unites(t, xu, yy, v, couls=[NAVY if v >= 1 else ORANGE] * 6)
            if k:
                signe(t, xu - 2.2 * W, yy, "+")
        trait(t, xu - 2.4 * W, xu + 3.5 * W, 1.45)
        ecrire_unites(t, xu, 0.95, EX1_N)
        etiq(t, 3.55, 2.85, rf"${lx(EX1_N)} = 60 + 3 + \dfrac{{5}}{{10}} + \dfrac{{8}}{{1\,000}}$", ancre="west", coul="otInk", police=TXT)
        etiq(t, 3.55, 1.85, rf"${lx(EX1_N)} = \dfrac{{63\,508}}{{1\,000}}$", ancre="west", coul=NAVY, police=TXT)
        etiq(t, 3.55, 1.0, deux_lignes("soixante-trois unités", "et cinq-cent-huit millièmes"), ancre="west", coul="otMuted", police=PETIT)
    elif q == 4:
        R4 = (0, -1, -2, -3)
        gauche = (1.6, "fraction", [rf"$\dfrac{{53}}{{10}}$", rf"$\dfrac{{2}}{{100}}$", rf"$\dfrac{{1\,205}}{{1\,000}}$", rf"$8 + \dfrac{{3}}{{100}}$"])
        droite = (1.3, "nombre", [tt(v) for _, v in EX1_Q4])
        lignes = []
        for _, v in EX1_Q4:
            rg = rangs(v)
            dernier = min(rg)
            lignes.append((v, 0, {r: (ORANGE if r == dernier else "otInk") for r in rg}))
        tableau(t, 0.2, 4.25, R4, 1.36, 0.55, 0.9, lignes, gauche=gauche, droite=droite)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : concours de citrouilles
# ---------------------------------------------------------------------------
X2, Y2, U2 = 0.45, 0.75, 12.0            # demi-droite de 12 à 12,6 : 0,01 = 0,12 cm


def citrouille(t, cx, cy, rx=0.5, ry=0.38):
    t.append(rf"\filldraw[fill=otOrange!70, draw=otOrange!60!black, line width=0.8pt] ({f2(cx)},{f2(cy)}) ellipse ({f2(rx)} and {f2(ry)});")
    for k in (0.55, 0.2):
        t.append(rf"\draw[otOrange!55!black, line width=0.5pt] ({f2(cx)},{f2(cy)}) ellipse ({f2(k * rx)} and {f2(ry)});")
    t.append(rf"\filldraw[fill=otGreenDark!85, draw=otGreenDark, line width=0.5pt] ({f2(cx - 0.05)},{f2(cy + ry - 0.04)}) -- ({f2(cx - 0.02)},{f2(cy + ry + 0.2)}) -- ({f2(cx + 0.09)},{f2(cy + ry + 0.22)}) -- ({f2(cx + 0.06)},{f2(cy + ry - 0.04)}) -- cycle;")


def ex2_enonce():
    t = debut()
    for i, (nom, m) in enumerate(EX2.items()):
        cx = 0.85 + 1.62 * i
        citrouille(t, cx, 2.75)
        etiq(t, cx, 3.45, nom, ancre="south", coul="otInk", police=TXT)
        etiq(t, cx, 2.25, rf"{tt(m)} kg", ancre="north", coul=NAVY, police=TXT)
    graduation(t, X2, Y2, U2, EX2_AXE[0], EX2_AXE[1], F(1, 100), F(1, 10))
    return fin(t)


def ex2_corrige(q):
    t = debut()
    if q == 1:
        R = (1, 0, -1, -2)
        lignes = [(EX2["Anis"], 2, {-2: "otMuted"}), (EX2["Basile"], 2, None)]
        xs, xv, yb = tableau(t, 0.3, 3.0, R, 1.36, 0.55, 0.75, lignes, gauche=(1.5, "", ["Anis", "Basile"]), fond_col={-1: "otOrange!22"})
        etiq(t, xs[-1], yb - 0.12, r"$4 > 3$", ancre="north", coul=ORANGE, police=TXT)
        etiq(t, 3.6, yb - 0.75, rf"donc ${lx(EX2['Anis'])} > {lx(EX2['Basile'])}$", ancre="north", coul=NAVY, police=TXT)
    elif q == 2:
        X = graduation(t, X2, 1.6, U2, EX2_AXE[0], EX2_AXE[1], F(1, 100), F(1, 10))
        hauts = {"A": 0.45, "B": 0.85, "C": 0.45, "D": 0.45}
        for lettre, nom in EX2_POINTS:
            x = X(EX2[nom])
            point(t, x, 1.6, coul=NAVY)
            etiq(t, x, 1.72, f"${lettre}$", ancre="south", coul=NAVY, police=TXT)
            etiq(t, x, 1.6 + hauts[lettre] + 0.12, tt(EX2[nom]), ancre="south", coul="otMuted", police=PETIT)
        ordre = sorted(EX2.values())
        etiq(t, X2 + 3.6, 0.95, "$" + " < ".join(lx(v) for v in ordre) + "$", ancre="north", coul="otInk", police=TXT)
        etiq(t, X2 + 3.6, 0.3, rf"Elsa : {tt(EX2['Elsa'])}, juste après $A$", ancre="north", coul="otMuted", police=PETIT)
    elif q == 3:
        x0, u_h, u_b = 0.7, 70.0, 700.0          # haut : 0,01 = 0,7 cm ; loupe : 0,001 = 0,7 cm
        yh, yb_ = 3.3, 1.35
        Xh = graduation(t, x0, yh, u_h, D("12,4"), D("12,5"), F(1, 100), F(1, 10), decimales=1, fleche=False)
        Xb = graduation(t, x0, yb_, u_b, D("12,40"), D("12,41"), F(1, 1000), F(1, 100), decimales=2, fleche=False)
        for xa, xb in ((Xh(D("12,40")), Xb(D("12,40"))), (Xh(D("12,41")), Xb(D("12,41")))):
            t.append(rf"\draw[otMuted, line width=0.5pt, dash pattern=on 2pt off 2pt] ({f2(xa)},{f2(yh - 0.55)}) -- ({f2(xb)},{f2(yb_ + 0.2)});")
        point(t, Xh(EX2["Anis"]), yh, coul=NAVY)
        point(t, Xh(EX2["Elsa"]), yh, coul=ORANGE)
        etiq(t, Xh(EX2["Anis"]), yh + 0.12, "$A$", ancre="south", coul=NAVY)
        etiq(t, Xh(EX2["Elsa"]), yh + 0.12, "$E$", ancre="south", coul=ORANGE)
        for lettre, v, coul in (("A", EX2["Anis"], NAVY), ("I", EX2_INTER, VERT), ("E", EX2["Elsa"], ORANGE)):
            point(t, Xb(v), yb_, coul=coul)
            etiq(t, Xb(v), yb_ + 0.12, f"${lettre}$", ancre="south", coul=coul)
            if lettre != "A":
                etiq(t, Xb(v), yb_ - 0.17, tt(v, 3), ancre="north", coul=coul, police=PETIT)
        etiq(t, x0 + 3.5, 0.45, rf"$12 < {lx(EX2['Elsa'])} < 13$ \quad ; \quad $12{{,}}4 < {lx(EX2['Elsa'])} < 12{{,}}5$ \quad ; \quad $12{{,}}40 < {lx(EX2['Elsa'])} < 12{{,}}41$",
             ancre="north", coul="otInk", police=PETIT)
    elif q == 4:
        larg = (1.7, 2.0, 2.1, 2.1)
        tetes = ("Participant", "Masse (kg)", deux_lignes("Chiffre des", "centièmes"), deux_lignes("Arrondi", "au dixième"))
        x = 0.2
        yt = 4.6
        for l_, tete in zip(larg, tetes):
            cellule(t, x, yt - 0.7, l_, 0.7, tete, fond="otNavy!8", police=TETE)
            x += l_
        for i, (nom, m) in enumerate(EX2.items()):
            y = yt - 0.7 - (i + 1) * 0.6
            ar = arrondi_dixieme(m)
            fond = "otOrange!14" if ar == D("12,4") else "white"
            valeurs = (nom, tt(m), rangs(m, 2)[-2], tt(ar))
            x = 0.2
            for l_, v in zip(larg, valeurs):
                cellule(t, x, y, l_, 0.6, v, fond=fond)
                x += l_
    return fin(t)


def arrondi_dixieme(m):
    """Arrondi au dixième : on regarde le chiffre des centièmes."""
    base = F(int(m * 10), 10)
    return base + (F(1, 10) if int(rangs(m, 2)[-2]) >= 5 else 0)


# ---------------------------------------------------------------------------
# Exercice 3 : atelier de bougies
# ---------------------------------------------------------------------------
def bloc(t, x, y, l, h, p=0.3):
    t.append(rf"\filldraw[fill=otOrange!12, draw=otOrange!55!black, line width=0.7pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + l)},{f2(y + h)});")
    t.append(rf"\filldraw[fill=otOrange!22, draw=otOrange!55!black, line width=0.7pt] ({f2(x)},{f2(y + h)}) -- ({f2(x + p)},{f2(y + h + 0.6 * p)}) -- ({f2(x + l + p)},{f2(y + h + 0.6 * p)}) -- ({f2(x + l)},{f2(y + h)}) -- cycle;")
    t.append(rf"\filldraw[fill=otOrange!30, draw=otOrange!55!black, line width=0.7pt] ({f2(x + l)},{f2(y)}) -- ({f2(x + l + p)},{f2(y + 0.6 * p)}) -- ({f2(x + l + p)},{f2(y + h + 0.6 * p)}) -- ({f2(x + l)},{f2(y + h)}) -- cycle;")


def bougie(t, cx, y, l=0.55, h=1.25):
    t.append(rf"\filldraw[fill=otRed!22, draw=otRed!60!black, line width=0.7pt] ({f2(cx - l / 2)},{f2(y)}) rectangle ({f2(cx + l / 2)},{f2(y + h)});")
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(cx)},{f2(y + h)}) -- ({f2(cx)},{f2(y + h + 0.14)});")
    yf = y + h + 0.12
    t.append(rf"\filldraw[fill=otOrange!85, draw=otOrange!70!black, line width=0.5pt] ({f2(cx)},{f2(yf)}) .. controls ({f2(cx + 0.17)},{f2(yf + 0.12)}) and ({f2(cx + 0.06)},{f2(yf + 0.36)}) .. ({f2(cx)},{f2(yf + 0.5)}) "
             rf".. controls ({f2(cx - 0.06)},{f2(yf + 0.36)}) and ({f2(cx - 0.17)},{f2(yf + 0.12)}) .. cycle;")


def ex3_enonce():
    t = debut()
    b1, b2 = EX3_BLOCS
    bloc(t, 0.3, 2.35, 2.0, 1.2)
    etiq(t, 1.3, 2.23, rf"{tt(b1)} kg", ancre="north", coul=NAVY, police=TXT)
    bloc(t, 3.0, 2.35, 1.45, 1.05)
    etiq(t, 3.725, 2.23, rf"{tt(b2)} kg", ancre="north", coul=NAVY, police=TXT)
    bougie(t, 6.3, 2.35)
    t.append(r"\draw[otNavy, line width=0.9pt, rounded corners=5pt] (0.3,0.0) rectangle (7.6,1.55);")
    lignes = (rf"cire : {tt(EX3_PRIX_KG, 2)} € le kilogramme", rf"mèche : {tt(EX3_MECHE)} €",
              rf"sachet de {tt(EX3_PAILLETTES[0])} paillettes : {EX3_PAILLETTES[1]} g")
    for k, l_ in enumerate(lignes):
        etiq(t, 0.6, 1.25 - 0.45 * k, l_, ancre="west", coul="otInk", police=TXT)
    return fin(t)


def ex3_corrige(q):
    t = debut()
    b1, b2 = EX3_BLOCS
    if q == 1:
        for xu, op, res in ((1.6, "+", b1 + b2), (5.6, "-", b1 - b2)):
            ecrire_unites(t, xu, 3.2, b1, couls=["otMuted" if op == "-" else None])
            ecrire_unites(t, xu, 2.6, b2, mini=2, couls=[None, None, "otMuted"])
            signe(t, xu - 1.6 * W, 2.6, "+" if op == "+" else "-")
            trait(t, xu - 1.9 * W, xu + 2.5 * W, 2.32)
            ecrire_unites(t, xu, 1.75, res, mini=2, couls=[NAVY] * 3)
        petit = r"\otRegular\fontsize{7.5}{9}\selectfont"
        chiffre(t, 1.6 - 0.14, 3.6, "1", ORANGE, petit)                 # retenue, au-dessus des unités
        etiq(t, 1.6 + W / 2, 1.35, deux_lignes("retenue : 15 dixièmes", "= 1 unité et 5 dixièmes"), ancre="north", coul=ORANGE, police=PETIT)
        chiffre(t, 5.6, 3.6, "1", ORANGE, petit)                        # il reste 1 unité
        chiffre(t, 5.6 + W, 3.6, "17", ORANGE, petit)                     # 7 dixièmes deviennent 17
        etiq(t, 5.6 + W / 2, 1.35, deux_lignes("1 unité échangée contre", "10 dixièmes : 17 − 8 = 9"), ancre="north", coul=ORANGE, police=PETIT)
    elif q == 2:
        R = (1, 0, -1, -2, -3)
        g = [tt(EX3_MECHE), rf"${lx(EX3_MECHE)} \times 10$", rf"${lx(EX3_MECHE)} \times 100$", str(EX3_PAILLETTES[1]), rf"${EX3_PAILLETTES[1]} \div 1\,000$"]
        c1 = {"3": NAVY, "5": ORANGE, "0": "otMuted"}
        c2 = {"5": VERT, "6": ORANGE, "0": "otMuted"}
        valeurs = (EX3_MECHE, EX3_MECHE * 10, EX3_MECHE * 100, F(EX3_PAILLETTES[1]), F(EX3_PAILLETTES[1], EX3_PAILLETTES[0]))
        lignes = []
        for k, v in enumerate(valeurs):
            cc = c1 if k < 3 else c2
            lignes.append((v, 0, {r: cc[c] for r, c in rangs(v).items()}))
        xs, xv, yb = tableau(t, 0.2, 4.4, R, 1.36, 0.55, 0.62, lignes, gauche=(1.95, "", g))
        t.append(rf"\draw[otNavy, line width=1.6pt] (0.2,{f2(4.4 - 0.55 - 3 * 0.62)}) -- ({f2(0.2 + 1.95 + 5 * 1.36)},{f2(4.4 - 0.55 - 3 * 0.62)});")
        etiq(t, 4.6, yb - 0.12, deux_lignes(r"$\times 10$ : 1 rang vers la gauche \quad $\times 100$ : 2 rangs vers la gauche",
                                            r"$\div 1\,000$ : 3 rangs vers la droite"), ancre="north", coul="otMuted", police=PETIT)
    elif q == 3:
        xd = 2.6
        ecrire(t, xd, 3.7, tx(b1 + b2), [NAVY] * 3)
        ecrire(t, xd, 3.15, tx(EX3_PRIX_KG.limit_denominator(10)), [ORANGE] * 2)
        signe(t, xd - 3.2 * W, 3.15, r"\times")
        trait(t, xd - 3.5 * W, xd + 0.25, 2.88)
        a, b = int((b1 + b2) * 100), int(EX3_PRIX_KG * 10)
        ecrire(t, xd, 2.5, str(a * (b % 10)))
        ecrire(t, xd, 1.95, str(a * (b // 10 * 10)), [None, None, None, None, "otMuted"])
        signe(t, xd - 5.2 * W, 1.95, "+")
        trait(t, xd - 5.5 * W, xd + 0.25, 1.68)
        prod = (b1 + b2) * EX3_PRIX_KG
        ecrire(t, xd, 1.25, tx(prod, 3), [NAVY] * 5)
        etiq(t, xd + 0.45, 3.85, "2 chiffres après la virgule", ancre="west", coul=NAVY, police=PETIT)
        etiq(t, xd + 0.45, 3.3, "1 chiffre après la virgule", ancre="west", coul=ORANGE, police=PETIT)
        etiq(t, xd + 0.45, 2.62, rf"${a} \times {b % 10} = {lx(a * (b % 10))}$", ancre="west", coul="otMuted", police=PETIT)
        etiq(t, xd + 0.45, 2.07, rf"${a} \times {b // 10 * 10} = {lx(a * (b // 10 * 10))}$", ancre="west", coul="otMuted", police=PETIT)
        etiq(t, xd + 0.45, 1.37, rf"$2 + 1 = 3$ chiffres après la virgule", ancre="west", coul=NAVY, police=PETIT)
        etiq(t, 4.1, 0.75, rf"${lx(b1 + b2)} \times {lx(EX3_PRIX_KG)} = {lx(prod)}$ \quad ordre de grandeur : $5 \times 6 = 30$", ancre="north", coul="otInk", police=PETIT)
    elif q == 4:
        tot = b1 + b2
        qt = tot / EX3_BOUGIES
        xu = 0.9                                  # colonne des unités du dividende
        ecrire_unites(t, xu, 3.6, tot)
        xp = xu + 2 * W + 0.35                    # barre verticale de la potence
        t.append(rf"\draw[otInk, line width=1pt] ({f2(xp)},{f2(3.95)}) -- ({f2(xp)},{f2(1.05)});")
        t.append(rf"\draw[otInk, line width=1pt] ({f2(xp)},{f2(3.45)}) -- ({f2(xp + 1.9)},{f2(3.45)});")
        chiffre(t, xp + 0.35, 3.6, str(EX3_BOUGIES))
        ecrire(t, xp + 0.35 + 2 * W, 2.95, tx(qt), [NAVY, NAVY, NAVY])
        # 45 dixièmes - 42 = 3 ; on abaisse 5 : 35 centièmes - 35 = 0
        ecrire(t, xu + W, 3.0, "42", ["otMuted", "otMuted"])
        signe(t, xu - 0.95 * W, 3.0, "-", coul="otMuted")
        trait(t, xu - 1.1 * W, xu + 1.4 * W, 2.78)
        ecrire(t, xu + 2 * W, 2.4, "35")
        t.append(rf"\draw[otMuted, line width=0.6pt, -{{Stealth[length=1.4mm]}}] ({f2(xu + 2 * W)},3.5) -- ({f2(xu + 2 * W)},2.72);")
        ecrire(t, xu + 2 * W, 1.8, "35", ["otMuted", "otMuted"])
        signe(t, xu + 0.05 * W, 1.8, "-", coul="otMuted")
        trait(t, xu - 0.1 * W, xu + 2.4 * W, 1.58)
        ecrire(t, xu + 2 * W, 1.2, "0")
        etiq(t, xp + 2.15, 3.0, rf"$4 < 7$ : on écrit $0$, puis la virgule", ancre="west", coul="otMuted", police=PETIT)
        etiq(t, xp + 2.15, 2.45, rf"$45 = 7 \times 6 + 3$", ancre="west", coul="otMuted", police=PETIT)
        etiq(t, xp + 2.15, 1.9, rf"$35 = 7 \times 5$", ancre="west", coul="otMuted", police=PETIT)
        etiq(t, xp + 0.1, 0.75, rf"$7 \times {lx(qt)} = {lx(tot)}$ \quad ; \quad ${lx(qt)}$ kg $= {lx(qt * 1000)}$ g", ancre="west", coul=NAVY, police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : course d'orientation
# ---------------------------------------------------------------------------
S4 = 1.3                                    # plan : 1 km = 1,3 cm
ANGLES4 = (20, -50, 15, -35)
P0_4 = (0.55, 2.95)
X4, U4 = 0.45, 1.2                          # demi-droite : origine, 1 km = 1,2 cm


def sommets4():
    pts = [P0_4]
    for (_, _, dkm), a in zip(EX4_ETAPES, ANGLES4):
        x, y = pts[-1]
        pts.append((x + float(dkm) * S4 * cos(radians(a)), y + float(dkm) * S4 * sin(radians(a))))
    return pts


def cumuls4():
    c, res = F(0), {"départ": F(0)}
    for _, b, dkm in EX4_ETAPES:
        c += dkm
        res[b] = c
    return res


def drapeau(t, x, y, coul):
    t.append(rf"\draw[otInk, line width=0.9pt] ({f2(x)},{f2(y)}) -- ({f2(x)},{f2(y + 0.55)});")
    t.append(rf"\fill[{coul}] ({f2(x)},{f2(y + 0.55)}) -- ({f2(x + 0.3)},{f2(y + 0.45)}) -- ({f2(x)},{f2(y + 0.35)}) -- cycle;")


def balise(t, x, y, coul):
    t.append(rf"\filldraw[fill={coul}, draw=white, line width=0.8pt] ({f2(x)},{f2(y)}) circle (0.14);")


def ex4_enonce():
    t = debut()
    pts = sommets4()
    for a, b in zip(pts, pts[1:]):
        t.append(rf"\draw[otInk!70, line width=1.3pt] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")
    for (a, b), (_, _, dkm), cote in zip(zip(pts, pts[1:]), EX4_ETAPES, (-1, 1, -1, 1)):
        mxx, myy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        th = atan2(b[1] - a[1], b[0] - a[0])
        nx, ny = -sin(th) * cote, cos(th) * cote
        ecart = 0.5 * abs(sin(th)) + 0.16 * abs(cos(th)) + 0.1      # la boîte du texte ne touche pas le trait
        etiq(t, mxx + ecart * nx, myy + ecart * ny, rf"{tt(dkm)} km", ancre="center", coul="otInk", police=PETIT)
    drapeau(t, pts[0][0], pts[0][1], "otGreen")
    etiq(t, pts[0][0] + 0.3, pts[0][1] - 0.12, "départ", ancre="north east", coul="otMuted", police=PETIT)
    for (_, nom, _), p, pos in zip(EX4_ETAPES[:3], pts[1:4], ("south", "north", "south")):
        balise(t, p[0], p[1], COUL_BALISE[nom])
        etiq(t, p[0], p[1] + (0.2 if pos == "south" else -0.2), f"balise {nom}", ancre=pos, coul=COUL_BALISE[nom], police=PETIT)
    drapeau(t, pts[4][0], pts[4][1], "otRed")
    etiq(t, pts[4][0], pts[4][1] - 0.12, "arrivée", ancre="north", coul="otMuted", police=PETIT)
    X = graduation(t, X4, 0.75, U4, F(0), F(6), F(1, 10), F(1))
    etiq(t, X(6) + 0.55, 0.58, "km", ancre="north west", coul="otMuted", police=PETIT)
    point(t, X(EX4_M), 0.75, coul=ORANGE)
    etiq(t, X(EX4_M), 0.87, "$M$", ancre="south", coul=ORANGE)
    return fin(t)


def ex4_corrige(q):
    t = debut()
    cum = cumuls4()
    tot = cum["arrivée"]
    if q == 1:
        y, h = 2.55, 0.5
        couls = ("otRed!40", "otGreen!45", "otNavy!35", "otOrange!50")
        a = F(0)
        for (_, _, dkm), c in zip(EX4_ETAPES, couls):
            t.append(rf"\filldraw[fill={c}, draw=otInk!55, line width=0.5pt] ({f2(X4 + float(a) * U4)},{f2(y)}) rectangle ({f2(X4 + float(a + dkm) * U4)},{f2(y + h)});")
            accolade_haut(t, X4 + float(a) * U4, X4 + float(a + dkm) * U4, y + h + 0.06, tt(dkm), coul="otInk", police=PETIT)
            a += dkm
        t.append(rf"\draw[otInk!55, line width=0.5pt] ({f2(X4 + float(tot) * U4)},{f2(y)}) -- ({f2(X4 + 6 * U4)},{f2(y)});")
        for k in range(7):
            t.append(rf"\draw[otInk, line width=0.6pt] ({f2(X4 + k * U4)},{f2(y)}) -- ({f2(X4 + k * U4)},{f2(y - 0.1)});")
            etiq(t, X4 + k * U4, y - 0.13, f"{k}", ancre="north", coul="otMuted", police=PETIT)
        etiq(t, X4 + 6 * U4 + 0.22, y - 0.13, "km", ancre="north west", coul="otMuted", police=PETIT)
        etiq(t, X4 + 3.6, y - 0.62, "$" + " + ".join(lx(d) for _, _, d in EX4_ETAPES) + rf" = {lx(tot)}$ km", ancre="north", coul=NAVY, police=TXT)
        Z = graduation(t, 1.2, 0.45, 60.0, D("5,6"), D("5,7"), F(1, 100), F(1, 10), decimales=1, fleche=False)
        t.append(rf"\draw[otMuted, line width=0.7pt, dash pattern=on 2pt off 2pt] ({f2(Z(D('5,65')))},0.36) -- ({f2(Z(D('5,65')))},0.74);")
        etiq(t, Z(D("5,65")), 0.27, "milieu", ancre="north", coul="otMuted", police=PETIT)
        point(t, Z(tot), 0.45, coul=NAVY)
        etiq(t, Z(tot), 0.57, tt(tot), ancre="south", coul=NAVY, police=PETIT)
    elif q in (2, 4):
        y = 1.75
        X = graduation(t, X4, y, U4, F(0), F(6), F(1, 10), F(1))
        etiq(t, X(6) + 0.55, y - 0.17, "km", ancre="north west", coul="otMuted", police=PETIT)
        noms = ("rouge", "verte", "bleue") if q == 2 else ("verte", "bleue")
        for nom in noms:
            x = X(cum[nom])
            balise(t, x, y, COUL_BALISE[nom])
            etiq(t, x, y + 0.2, deux_lignes(nom, tt(cum[nom])), ancre="south", coul=COUL_BALISE[nom], police=PETIT)
        xa = X(tot)
        point(t, xa, y, coul="otInk")
        etiq(t, xa, y + 0.2, deux_lignes("arrivée", tt(tot)), ancre="south", coul="otInk", police=PETIT)
        if q == 2:
            xm = X(EX4_M)
            point(t, xm, y, coul=ORANGE)
            t.append(rf"\draw[{ORANGE}, line width=0.5pt] ({f2(xm)},{f2(y - 0.1)}) -- ({f2(xm)},{f2(y - 0.48)});")
            etiq(t, xm, y - 0.5, rf"$M$ : {tt(EX4_M)}", ancre="north", coul=ORANGE, police=PETIT)
            accolade_bas(t, xm, xa, y - 0.98, rf"reste : ${lx(tot)} - {lx(EX4_M)} = {lx(tot - EX4_M)}$ km", coul=ORANGE, police=PETIT)
        else:
            mil = tot / 2
            xr = X(mil)
            point(t, xr, y, coul=ORANGE)
            etiq(t, xr, y + 0.2, deux_lignes("$R$", tt(mil)), ancre="south", coul=ORANGE, police=PETIT)
            accolade_haut(t, X(cum["verte"]), xr, y + 1.0, rf"${lx(mil)} - {lx(cum['verte'])} = {lx(mil - cum['verte'])}$ km", coul=VERT, police=PETIT)
            accolade_bas(t, X(0), xr, y - 0.55, rf"{tt(mil)} km", coul=ORANGE, police=PETIT)
            accolade_bas(t, xr, xa, y - 0.55, rf"{tt(tot - mil)} km", coul=ORANGE, police=PETIT)
            etiq(t, X4 + 3.6, 0.35, rf"${lx(tot)} \div 2 = {lx(mil)}$ \quad ; \quad ${lx(cum['verte'])} < {lx(mil)} < {lx(cum['bleue'])}$", ancre="north", coul="otInk", police=PETIT)
    elif q == 3:
        k = 0.065                                # 1 € = 0,065 cm
        x0, y, h = 0.6, 1.75, 0.55
        rec = EX4_INSCRIPTION * EX4_PARTICIPANTS
        dep = EX4_BOUTEILLE * EX4_PARTICIPANTS
        t.append(rf"\filldraw[fill=otRed!35, draw=otInk!55, line width=0.5pt] ({f2(x0)},{f2(y)}) rectangle ({f2(x0 + float(dep) * k)},{f2(y + h)});")
        t.append(rf"\filldraw[fill=otGreen!45, draw=otInk!55, line width=0.5pt] ({f2(x0 + float(dep) * k)},{f2(y)}) rectangle ({f2(x0 + float(rec) * k)},{f2(y + h)});")
        accolade_haut(t, x0, x0 + float(dep) * k, y + h + 0.06, deux_lignes("bouteilles", rf"{tt(dep)} €"), coul=ROUGE, police=PETIT)
        accolade_haut(t, x0 + float(dep) * k, x0 + float(rec) * k, y + h + 0.06, rf"reste : ${lx(rec)} - {lx(dep)} = {lx(rec - dep)}$ €", coul=VERT, police=PETIT)
        accolade_bas(t, x0, x0 + float(rec) * k, y - 0.06, rf"inscriptions : {tt(rec)} €", coul=NAVY, police=PETIT)
        etiq(t, x0 + float(rec) * k / 2, 0.55, rf"${lx(EX4_INSCRIPTION)} \times {EX4_PARTICIPANTS} = {lx(rec)}$ \quad ; \quad ${lx(EX4_BOUTEILLE)} \times {EX4_PARTICIPANTS} = {lx(dep)}$",
             ancre="north", coul="otInk", police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Nombres décimaux};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 6e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Écrire et décomposer", "Comparer, ranger, arrondir", "Calculer avec des décimaux", "Synthèse : une course"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    xs = (5.95, 6.9, 7.85)
    for x, nom, fond in zip(xs, ("unités", r"$\frac{1}{10}$", r"$\frac{1}{100}$"), ("otNavy!8", "otOrange!12", "otOrange!12")):
        t.append(rf"\filldraw[fill={fond}, draw=otMuted!70, line width=0.6pt] ({x - 0.475:.3f},4.1) rectangle ({x + 0.475:.3f},4.6);")
        t.append(rf"\node[text=otInk, font=\otRegular\fontsize{{7}}{{8.5}}\selectfont, inner sep=0pt] at ({x:.3f},4.35) {{{nom}}};")
        t.append(rf"\draw[otMuted!70, line width=0.6pt] ({x - 0.475:.3f},3.35) rectangle ({x + 0.475:.3f},4.1);")
    for x, c in zip(xs, "475"):
        chiffre(t, x, 3.57, c, NAVY)
    t.append(rf"\draw[{C_VIRG}, line width=1.4pt] (6.425,3.35) -- (6.425,4.6);")
    virgule(t, 6.425, 3.57)
    return fin(t)


FIGURES = {
    "nombre-63-508-et-tableau-de-numeration-vide": ex1_enonce(),
    "63-508-dans-le-tableau-de-numeration": ex1_corrige(1),
    "valeur-du-chiffre-5-et-du-chiffre-8-dans-63-508": ex1_corrige(2),
    "63-508-egal-60-plus-3-plus-5-dixiemes-plus-8-milliemes": ex1_corrige(3),
    "quatre-fractions-decimales-dans-le-tableau-de-numeration": ex1_corrige(4),
    "concours-de-citrouilles-cinq-masses-et-demi-droite": ex2_enonce(),
    "12-4-et-12-36-compares-dans-le-tableau": ex2_corrige(1),
    "points-a-b-c-d-sur-la-demi-droite-de-12-a-12-6": ex2_corrige(2),
    "zoom-entre-12-40-et-12-41-encadrement-de-12-405": ex2_corrige(3),
    "arrondis-au-dixieme-des-cinq-citrouilles": ex2_corrige(4),
    "atelier-de-bougies-blocs-de-cire-et-tarifs": ex3_enonce(),
    "addition-et-soustraction-posees-2-75-et-1-80": ex3_corrige(1),
    "0-35-fois-10-et-100-56-divise-par-1000": ex3_corrige(2),
    "multiplication-posee-4-55-par-6-4-egal-29-12": ex3_corrige(3),
    "division-posee-4-55-par-7-egal-0-65": ex3_corrige(4),
    "course-d-orientation-trois-balises-et-demi-droite": ex4_enonce(),
    "longueur-du-parcours-5-64-km-arrondi-5-6": ex4_corrige(1),
    "balises-a-1-35-2-15-et-4-24-km-point-m-a-3-7": ex4_corrige(2),
    "recettes-105-euros-bouteilles-23-8-reste-81-2": ex4_corrige(3),
    "ravitaillement-au-milieu-du-parcours-a-2-82-km": ex4_corrige(4),
    "carte-exercices-nombres-decimaux-6e": carte(),
}
