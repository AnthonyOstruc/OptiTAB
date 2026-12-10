# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés de calcul littéral (5e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/calcul-litteral-5e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
dessins sont fidèles aux données ci-dessous : perles comptées une par une,
bandes de longueurs proportionnelles aux nombres, rectangles des aires découpés
selon les termes, parterres à l'échelle (le rectangle et le carré sont dessinés
pour la même valeur de x), tableaux et programmes de calcul recalculés.
../verifier.py relit ces données et les compare à la page.

La page a 4 exercices : ex1_* (écrire une expression : bracelet de perles),
ex2_* (développer, factoriser, réduire : fresque du préau), ex3_* (tester une
égalité et démontrer : programme de calcul) et ex4_* (synthèse : deux parterres).
"""
from fractions import Fraction as F

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
TAB = r"\otRegular\fontsize{9.5}{11}\selectfont"
TETE = r"\otRegular\fontsize{7.5}{9}\selectfont"
FLECHE = "-{Stealth[length=2.2mm]}"
MOINS = "−"                                 # signe moins (police du site)


def D(s):
    return F(s.replace(",", "."))


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1_PETITES = 3                                 # petites perles entre deux grosses
EX1_MOTIFS = (1, 2, 3)                          # bracelets du schéma de l'énoncé
EX1_N = 20                                      # question 3
EX1_CIBLE = 50                                  # question 4 : 50 perles exactement ?
EX2_HAUT, EX2_PLAGE, EX2_TEST = 6, 4, 3         # fresque : 6 m de haut, plage de 4 m ; contrôle pour x = 3
EX2_DEV = ((5, "x", 1, 7), (3, "a", 2, D("1,5")), (4, "y", 1, -3))      # k(c·lettre + b)
EX2_FACT = ((8, "x", 40), (7, "y", 21))                                 # k·lettre + n
EX2_RED = ((("x", 5), ("x", 3)), (("a", 9), (None, 2), ("a", -4)), (("y", D("2,5")), ("y", 1)))
EX3_PROG = (("×", 2), ("+", 7), ("×", 3), ("−", 21))                    # programme de Malo
EX3_EGALITE = ((7, 1), (4, 13), (2, 4))         # 7x + 1 = 4x + 13, testée pour x = 2 et x = 4
EX3_DEPARTS = (4, D("2,5"))
EX3_CONTRE = ((2, 5), 7, (1, 2))                # 2x + 5 = 7x, testée pour x = 1 et x = 2
EX4_ROSES = (7, 3)                              # rectangle : x + 7 sur x + 3
EX4_TULIPES = 5                                 # carré : côté x + 5
EX4_DESSIN = 2                                  # valeur de x des schémas de l'énoncé
EX4_X = 4                                       # question 3
EX4_PRIX, EX4_X2 = 6, D("2,5")                  # 6 € le mètre ; question 4 : x = 4 et x = 2,5

NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange!90!black", "otRed"


# ---------------------------------------------------------------------------
# Écriture des nombres
# ---------------------------------------------------------------------------
def f2(x):
    return f"{float(x):.3f}"


def tx(q):
    """Écriture décimale exacte d'un nombre positif, à la française : 4,5 ; 12."""
    q = F(q)
    e, r = divmod(q.numerator, q.denominator)
    dec = ""
    while r:
        r *= 10
        c, r = divmod(r, q.denominator)
        dec += str(c)
    return str(e) + ("," + dec if dec else "")


def m(q):
    """Nombre en LaTeX : 4{,}5."""
    return tx(q).replace(",", "{,}")


def terme(c, lettre):
    """Monôme en LaTeX : 5x ; x ; 2{,}5y."""
    return lettre if c == 1 else f"{m(c)}{lettre}"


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


def rect(t, x1, y1, x2, y2, fond="white", bord="otInk!70", ep="0.8", extra=""):
    t.append(rf"\filldraw[fill={fond}, draw={bord}, line width={ep}pt{extra}] ({f2(x1)},{f2(y1)}) rectangle ({f2(x2)},{f2(y2)});")


def cellule(t, x, y, larg, haut, texte="", fond="white", police=TAB, coul="otInk"):
    rect(t, x, y, x + larg, y + haut, fond=fond, bord="otMuted!70", ep="0.6")
    if texte != "":
        etiq(t, x + larg / 2, y + haut / 2, texte, coul=coul, police=police)


def fleche(t, xa, ya, xb, yb, coul="otMuted", ep="1"):
    t.append(rf"\draw[{coul}, line width={ep}pt, {FLECHE}] ({f2(xa)},{f2(ya)}) -- ({f2(xb)},{f2(yb)});")


def accolade_haut(t, xa, xb, y, texte, coul="otMuted", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y + 0.2, texte, ancre="south", coul=coul, police=police)


def accolade_bas(t, xa, xb, y, texte, coul="otMuted", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt, mirror}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y - 0.2, texte, ancre="north", coul=coul, police=police)


def cote_h(t, xa, xb, y, texte, coul="otInk", dessous=False):
    """Cote horizontale : flèche double de xa à xb, texte au-dessus (ou au-dessous), jamais sur le trait."""
    t.append(rf"\draw[{coul}, line width=0.6pt, {{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y - 0.07 if dessous else y + 0.07, texte, ancre="north" if dessous else "south", coul=coul)


def cote_v(t, x, ya, yb, texte, coul="otInk"):
    """Cote verticale : flèche double de ya à yb, texte à gauche."""
    t.append(rf"\draw[{coul}, line width=0.6pt, {{Stealth[length=1.6mm]}}-{{Stealth[length=1.6mm]}}] ({f2(x)},{f2(ya)}) -- ({f2(x)},{f2(yb)});")
    etiq(t, x - 0.08, (ya + yb) / 2, texte, ancre="east", coul=coul)


def deux_lignes(a, b):
    return rf"\begin{{tabular}}{{@{{}}c@{{}}}}{a}\\{b}\end{{tabular}}"


# ---------------------------------------------------------------------------
# Exercice 1 : le bracelet de perles
# ---------------------------------------------------------------------------
R_G, R_P = 0.19, 0.11                           # rayons des grosses et des petites perles
D_GP, D_PP = 0.33, 0.26                         # écarts entre centres : grosse–petite, petite–petite


def perle(t, x, y, grosse):
    if grosse:
        t.append(rf"\filldraw[fill=otRed, draw=otInk!60, line width=0.5pt] ({f2(x)},{f2(y)}) circle ({f2(R_G)});")
    else:
        t.append(rf"\filldraw[fill=otNavy!70, draw=otInk!60, line width=0.5pt] ({f2(x)},{f2(y)}) circle ({f2(R_P)});")


def positions(x0, n, gp=D_GP, pp=D_PP):
    """Centres des perles d'un bracelet de n motifs : [(x, grosse)]."""
    xs, x = [(x0, True)], x0
    for _ in range(n):
        for j in range(EX1_PETITES):
            x += gp if j == 0 else pp
            xs.append((x, False))
        x += gp
        xs.append((x, True))
    return xs


def fil(t, xa, xb, y):
    t.append(rf"\draw[otMuted, line width=1pt] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")


def bracelet(t, x0, y, n):
    xs = positions(x0, n)
    fil(t, x0 - 0.35, xs[-1][0] + 0.35, y)
    for x, g in xs:
        perle(t, x, y, g)
    return xs


def legende_perles(t, y):
    perle(t, 0.35, y, True)
    etiq(t, 0.62, y, "grosse perle", ancre="west", police=PETIT)
    perle(t, 2.75, y, False)
    etiq(t, 2.95, y, "petite perle", ancre="west", police=PETIT)


def motifs(n):
    return f"{n} motif" + ("s" if n > 1 else "")


def ex1_enonce():
    t = debut()
    legende_perles(t, 3.35)
    for k, n in enumerate(EX1_MOTIFS):
        y = 2.5 - 0.9 * k
        etiq(t, 0.1, y, motifs(n), ancre="west", police=PETIT)
        bracelet(t, 1.9, y, n)
    return fin(t)


def ex1_corrige(q):
    t = debut()
    if q == 1:
        etiq(t, 7.45, 3.62, "perles", ancre="south", coul=NAVY, police=PETIT)
        for k, n in enumerate((1, 2, 3, 4)):
            y = 3.15 - 0.85 * k
            etiq(t, 0.1, y, motifs(n), ancre="west", coul=VERT if n == 4 else "otInk", police=PETIT)
            xs = bracelet(t, 1.9, y, n)
            etiq(t, 7.45, y, str(len(xs)), coul=NAVY, police=GRAS)
            if k:
                etiq(t, 8.05, y + 0.425, f"+{EX1_PETITES + 1}", coul=VERT, police=PETIT)
    elif q == 2:
        y, x0 = 2.4, 0.9
        gp, pp = 0.42, 0.3                                  # perles plus espacées : place pour « motif 1 », « motif 2 »
        debut_ = positions(x0, 2, gp, pp)                   # motifs 1 et 2
        xn = debut_[-1][0] + 1.0                            # après les points de suspension
        dernier = positions(xn, 1, gp, pp)                  # motif n
        fil(t, x0 - 0.35, debut_[-1][0] + 0.35, y)
        fil(t, xn - 0.35, dernier[-1][0] + 0.35, y)
        etiq(t, (debut_[-1][0] + xn) / 2, y, r"\dots", police=GRAS)
        for x, g in debut_ + dernier:
            perle(t, x, y, g)
        grosses = [x for x, g in debut_ + dernier if g]
        for x, nom in zip(grosses, ("1", "2", "3", "$n$", "$n + 1$")):
            etiq(t, x, y + R_G + 0.08, nom, ancre="south", coul=ROUGE, police=PETIT)
        groupes = [[x for x, g in debut_ if not g][3 * k:3 * k + 3] for k in range(2)] + [[x for x, g in dernier if not g]]
        for grp, nom in zip(groupes, ("motif 1", "motif 2", "motif $n$")):
            accolade_bas(t, grp[0] - R_P, grp[-1] + R_P, y - 0.22, nom, coul=NAVY)
        etiq(t, 0.4, 1.25, rf"$n$ groupes de ${EX1_PETITES}$ petites perles : ${EX1_PETITES} \times n = {EX1_PETITES}n$", ancre="west", coul=NAVY)
        etiq(t, 0.4, 0.78, r"$n + 1$ grosses perles", ancre="west", coul=ROUGE)
        etiq(t, 0.4, 0.3, rf"${EX1_PETITES}n + n + 1 = {EX1_PETITES + 1}n + 1$ perles", ancre="west")
    elif q == 3:
        n = EX1_N
        pe, gr = EX1_PETITES * n, n + 1
        u, x0, y0, h = 0.075, 0.6, 1.55, 0.5
        rect(t, x0, y0, x0 + pe * u, y0 + h, fond="otNavy!55", bord="otInk!60", ep="0.6")
        rect(t, x0 + pe * u, y0, x0 + (pe + gr) * u, y0 + h, fond="otRed!75", bord="otInk!60", ep="0.6")
        accolade_haut(t, x0, x0 + (pe + gr) * u, y0 + h + 0.12, rf"${EX1_PETITES + 1} \times {n} + 1 = {pe + gr}$ perles", coul=NAVY, police=TXT)
        accolade_bas(t, x0, x0 + pe * u, y0 - 0.12, f"{pe} petites", coul=NAVY)
        accolade_bas(t, x0 + pe * u, x0 + (pe + gr) * u, y0 - 0.12, f"{gr} grosses", coul=ROUGE)
        etiq(t, x0, 0.45, rf"${EX1_PETITES} \times {n} = {pe}$ \quad ${n} + 1 = {gr}$ \quad ${pe} + {gr} = {pe + gr}$", ancre="west")
    else:
        a, b, u, y, x0 = 44, 58, 0.5, 2.0, 0.6

        def X(v):
            return x0 + (v - a) * u
        fleche(t, X(a) - 0.3, y, X(b) + 0.45, y, coul="otInk", ep="0.9")
        for v in range(a, b + 1):
            h = 0.07
            t.append(rf"\draw[otInk, line width=0.5pt] ({f2(X(v))},{f2(y - h)}) -- ({f2(X(v))},{f2(y + h)});")
        vals = [(n, (EX1_PETITES + 1) * n + 1) for n in range(11, 15)]
        for (n, v), (_, w) in zip(vals, vals[1:]):
            t.append(rf"\draw[{VERT}, line width=1.2pt, {FLECHE}] ({f2(X(v))},{f2(y + 0.1)}) .. controls ({f2(X(v))},{f2(y + 0.8)}) and ({f2(X(w))},{f2(y + 0.8)}) .. ({f2(X(w))},{f2(y + 0.1)});")
            etiq(t, (X(v) + X(w)) / 2, y + 0.7, f"+{EX1_PETITES + 1}", ancre="south", coul=VERT, police=PETIT)
        for n, v in vals:
            t.append(rf"\fill[{NAVY}] ({f2(X(v))},{f2(y)}) circle (0.085);")
            etiq(t, X(v), y - 0.17, str(v), ancre="north", coul=NAVY, police=GRAS)
            etiq(t, X(v), y - 0.62, rf"$n = {n}$", ancre="north", coul="otMuted", police=PETIT)
        xc = X(EX1_CIBLE)
        t.append(rf"\draw[{ROUGE}, line width=1.3pt] ({f2(xc - 0.1)},{f2(y - 0.1)}) -- ({f2(xc + 0.1)},{f2(y + 0.1)});")
        t.append(rf"\draw[{ROUGE}, line width=1.3pt] ({f2(xc - 0.1)},{f2(y + 0.1)}) -- ({f2(xc + 0.1)},{f2(y - 0.1)});")
        etiq(t, xc, y + 0.13, str(EX1_CIBLE), ancre="south", coul=ROUGE, police=GRAS)
        n1 = (EX1_CIBLE - 1) // (EX1_PETITES + 1)
        etiq(t, x0, 0.5, rf"${EX1_PETITES + 1} \times {n1} + 1 = {(EX1_PETITES + 1) * n1 + 1}$ et ${EX1_PETITES + 1} \times {n1 + 1} + 1 = {(EX1_PETITES + 1) * (n1 + 1) + 1}$ : "
             rf"${EX1_CIBLE}$ n’est jamais atteint", ancre="west", police=PETIT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : la fresque du préau
# ---------------------------------------------------------------------------
S2 = 0.6                                        # cm par mètre pour la fresque
MER_DESSIN = 7                                  # largeur dessinée de la mer (x est inconnu)


def fresque(t, x0, y0, avec_aires=False):
    xm, xp = x0 + MER_DESSIN * S2, x0 + (MER_DESSIN + EX2_PLAGE) * S2
    yh = y0 + EX2_HAUT * S2
    rect(t, x0, y0, xm, yh, fond="otSky")
    rect(t, xm, y0, xp, yh, fond="otOrange!25")
    cote_h(t, x0, xm, yh + 0.3, "$x$")
    cote_h(t, xm, xp, yh + 0.3, f"{EX2_PLAGE} m")
    cote_v(t, x0 - 0.3, y0, yh, f"{EX2_HAUT} m")
    ym = (y0 + yh) / 2
    if avec_aires:
        etiq(t, (x0 + xm) / 2, ym + 0.3, "mer", coul=NAVY, police=PETIT)
        etiq(t, (x0 + xm) / 2, ym - 0.2, rf"${EX2_HAUT} \times x = {EX2_HAUT}x$", coul=NAVY)
        etiq(t, (xm + xp) / 2, ym + 0.3, "plage", coul=ORANGE, police=PETIT)
        etiq(t, (xm + xp) / 2, ym - 0.2, rf"${EX2_HAUT} \times {EX2_PLAGE} = {EX2_HAUT * EX2_PLAGE}$", coul=ORANGE)
    else:
        etiq(t, (x0 + xm) / 2, ym, "mer", coul=NAVY)
        etiq(t, (xm + xp) / 2, ym, "plage", coul=ORANGE)
    return xp


def ex2_enonce():
    t = debut()
    fresque(t, 0.9, 0.3)
    return fin(t)


def modele(t, x0, y0, k, parts, h=0.7, haut=True):
    """Rectangle des aires : hauteur k (à gauche), largeurs = termes (au-dessus), aires (dedans).
    parts = [(largeur en cm, terme écrit au-dessus, aire écrite dedans, couleur)]."""
    x = x0
    for larg, dessus, dedans, coul in parts:
        rect(t, x, y0, x + larg, y0 + h, fond=coul + "!14", bord="otInk!70")
        if haut:
            etiq(t, x + larg / 2, y0 + h + 0.06, dessus, ancre="south", coul=coul)
        etiq(t, x + larg / 2, y0 + h / 2, dedans, coul=coul)
        x += larg
    etiq(t, x0 - 0.08, y0 + h / 2, f"${m(k)}$", ancre="east", coul=ORANGE, police=GRAS)
    return x


def developpe(k, lettre, c, b):
    return rf"{m(k)}({terme(c, lettre)} {'+' if b > 0 else '-'} {m(abs(b))}) = {terme(k * c, lettre)} {'+' if b > 0 else '-'} {m(k * abs(b))}"


def ex2_corrige(q):
    t = debut()
    if q == 1:
        fresque(t, 0.9, 1.3, avec_aires=True)
        H, P, x = EX2_HAUT, EX2_PLAGE, EX2_TEST
        etiq(t, 0.6, 0.9, rf"${H}(x + {P}) = {H}x + {H * P}$", ancre="west", police=GRAS)
        etiq(t, 0.6, 0.4, rf"pour $x = {x}$ : ${H} \times {x + P} = {H * (x + P)}$ et ${H} \times {x} + {H * P} = {H * x + H * P}$", ancre="west", police=PETIT)
    elif q == 2:
        ys = (3.9, 2.45, 0.75)
        for (k, lettre, c, b), y in zip(EX2_DEV, ys):
            if b > 0:
                xf = modele(t, 0.9, y, k, [(2.2, f"${terme(c, lettre)}$", f"${terme(k * c, lettre)}$", NAVY), (1.2, f"${m(b)}$", f"${m(k * b)}$", VERT)])
            else:
                x0, larg, lb = 0.9, 3.4, 1.0
                xf = x0 + larg
                rect(t, x0, y, xf - lb, y + 0.7, fond="otNavy!14")
                rect(t, xf - lb, y, xf, y + 0.7, fond="otRed!18", bord="otRed", extra=", dashed")
                etiq(t, (x0 + xf - lb) / 2, y + 0.35, f"${terme(k * c, lettre)} - {m(k * -b)}$", coul=NAVY)
                etiq(t, xf - lb / 2, y + 0.35, f"${m(k * -b)}$", coul=ROUGE)
                etiq(t, x0 - 0.08, y + 0.35, f"${m(k)}$", ancre="east", coul=ORANGE, police=GRAS)
                cote_h(t, x0, xf, y + 0.95, f"${lettre}$")
                cote_h(t, x0, xf - lb, y - 0.22, f"${lettre} - {m(-b)}$", dessous=True)
                cote_h(t, xf - lb, xf, y - 0.22, f"${m(-b)}$", coul=ROUGE, dessous=True)
            etiq(t, xf + 0.3, y + 0.35, f"${developpe(k, lettre, c, b)}$", ancre="west")
    elif q == 3:
        for (k, lettre, n), y in zip(EX2_FACT, (3.0, 0.95)):
            b = F(n, k)
            modele(t, 0.9, y, k, [(2.3, f"${lettre}$", f"${k}{lettre}$", NAVY), (1.2, f"${m(b)}$", f"${n}$", VERT)])
            etiq(t, 0.3, y - 0.12, rf"${k}{lettre} + {n} = {k} \times {lettre} + {k} \times {m(b)} = {k}({lettre} + {m(b)})$", ancre="north west")
    else:
        B, y_rangs = 0.5, (5.6, 3.4, 0.9)
        # F = 5x + 3x
        (l1, c1), (_, c2) = EX2_RED[0]
        y, x = y_rangs[0], 0.9
        for k in range(c1 + c2):
            coul = NAVY if k < c1 else VERT
            rect(t, x + k * B, y, x + (k + 1) * B, y + B, fond=coul + "!16", bord=coul)
            etiq(t, x + (k + 0.5) * B, y + B / 2, f"${l1}$", coul=coul)
        accolade_haut(t, x, x + c1 * B, y + B + 0.08, f"${c1}{l1}$", coul=NAVY, police=TXT)
        accolade_haut(t, x + c1 * B, x + (c1 + c2) * B, y + B + 0.08, f"${c2}{l1}$", coul=VERT, police=TXT)
        accolade_bas(t, x, x + (c1 + c2) * B, y - 0.08, f"${c1 + c2}{l1}$", coul="otInk", police=TXT)
        etiq(t, x + (c1 + c2) * B + 0.4, y + B / 2, f"${c1}{l1} + {c2}{l1} = {c1 + c2}{l1}$", ancre="west")
        # G = 9a + 2 − 4a
        (l2, ca), (_, nb), (_, cb) = EX2_RED[1]
        y = y_rangs[1]
        garde = ca + cb
        for k in range(ca):
            if k < garde:
                rect(t, x + k * B, y, x + (k + 1) * B, y + B, fond="otNavy!16", bord=NAVY)
                etiq(t, x + (k + 0.5) * B, y + B / 2, f"${l2}$", coul=NAVY)
            else:
                rect(t, x + k * B, y, x + (k + 1) * B, y + B, fond="otRed!12", bord="otRed", extra=", dashed")
        xn = x + ca * B + 0.3
        rect(t, xn, y, xn + B, y + B, fond="otMuted!15", bord="otMuted")
        etiq(t, xn + B / 2, y + B / 2, f"${nb}$")
        accolade_haut(t, x + garde * B, x + ca * B, y + B + 0.08, f"on enlève ${-cb}{l2}$", coul=ROUGE)
        accolade_bas(t, x, x + garde * B, y - 0.08, f"${garde}{l2}$", coul=NAVY, police=TXT)
        etiq(t, xn + B + 0.3, y + B / 2, f"${garde}{l2} + {nb}$", ancre="west")
        etiq(t, x, y - 1.0, f"${ca}{l2} + {nb} - {-cb}{l2} = {garde}{l2} + {nb}$", ancre="west")
        # H = 2,5y + y
        (l3, cc), (_, cd) = EX2_RED[2]
        y = y_rangs[2]
        larg = float(cc) * B
        entiers = int(cc)
        for k in range(entiers):
            rect(t, x + k * B, y, x + (k + 1) * B, y + B, fond="otNavy!16", bord=NAVY)
            etiq(t, x + (k + 0.5) * B, y + B / 2, f"${l3}$", coul=NAVY)
        rect(t, x + entiers * B, y, x + larg, y + B, fond="otNavy!16", bord=NAVY)
        rect(t, x + larg, y, x + larg + float(cd) * B, y + B, fond="otGreenDark!16", bord=VERT)
        etiq(t, x + larg + float(cd) * B / 2, y + B / 2, f"${l3}$", coul=VERT)
        accolade_haut(t, x, x + larg, y + B + 0.08, f"${terme(cc, l3)}$", coul=NAVY, police=TXT)
        accolade_haut(t, x + larg, x + larg + float(cd) * B, y + B + 0.08, f"${terme(cd, l3)}$", coul=VERT, police=TXT)
        accolade_bas(t, x, x + larg + float(cd) * B, y - 0.08, f"${terme(cc + cd, l3)}$", coul="otInk", police=TXT)
        etiq(t, x + larg + float(cd) * B + 0.4, y + B / 2, f"${terme(cc, l3)} + {terme(cd, l3)} = {terme(cc + cd, l3)}$", ancre="west")
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : programme de calcul, tester et démontrer
# ---------------------------------------------------------------------------
PHRASES3 = {("×", 2): "Le multiplier par 2", ("+", 7): "Ajouter 7", ("×", 3): "Multiplier le résultat par 3", ("−", 21): "Soustraire 21"}


def applique(v):
    """Valeurs successives du programme pour le nombre de départ v."""
    res = [F(v)]
    for op, n in EX3_PROG:
        res.append(res[-1] * n if op == "×" else res[-1] + n if op == "+" else res[-1] - n)
    return res


def ex3_enonce():
    t = debut()
    etiq(t, 3.2, 5.45, "Programme de Malo", ancre="south", coul=NAVY, police=GRAS)
    textes = ["Choisir un nombre"] + [PHRASES3[e] for e in EX3_PROG] + ["Annoncer le résultat"]
    h, pas = 0.55, 0.88
    for k, tx_ in enumerate(textes):
        yb = 4.75 - k * pas
        cellule(t, 0.5, yb, 5.4, h, tx_, fond="otNavy!8" if k in (0, len(textes) - 1) else "white", police=TXT)
        if k:
            fleche(t, 3.2, yb + pas - 0.03, 3.2, yb + h + 0.03)
    return fin(t)


def tableau3(t, en_tetes, lignes, y0=2.3):
    larg = (1.2, 1.9, 1.9, 1.6)
    h = 0.55
    x = 0.5
    for l_, e in zip(larg, en_tetes):
        cellule(t, x, y0, l_, h, e, fond="otNavy!8", police=TXT)
        x += l_
    for i, ligne in enumerate(lignes):
        x, y = 0.5, y0 - (i + 1) * h
        for l_, (v, coul) in zip(larg, ligne):
            cellule(t, x, y, l_, h, v, police=GRAS if coul != "otInk" else TAB, coul=coul)
            x += l_
    return y0 - len(lignes) * h


def expr(a, b):
    """ax + b en LaTeX."""
    return f"{terme(a, 'x')} + {b}"


def ex3_corrige(q):
    t = debut()
    if q == 1:
        (a, b), (c, e), tests = EX3_EGALITE
        lignes = []
        for x in tests:
            g, d = a * x + b, c * x + e
            lignes.append(((str(x), "otInk"), (str(g), "otInk"), (str(d), "otInk"), ("vraie", VERT) if g == d else ("fausse", ROUGE)))
        yb = tableau3(t, ("$x$", f"${expr(a, b)}$", f"${expr(c, e)}$", "égalité"), lignes)
        for k, x in enumerate(tests):
            g, d = a * x + b, c * x + e
            rel = "=" if g == d else r"\neq"
            etiq(t, 0.5, yb - 0.25 - 0.5 * k, rf"$x = {x}$ : ${a} \times {x} + {b} = {g}$ et ${c} \times {x} + {e} = {d}$, donc ${g} {rel} {d}$", ancre="north west", police=PETIT)
    elif q == 2:
        larg, h, fl = 0.95, 0.5, 0.75
        for k, v in enumerate(EX3_DEPARTS):
            y = 2.3 - 1.35 * k
            vals = applique(v)
            x = 0.3
            for i, w in enumerate(vals):
                cellule(t, x, y, larg, h, tx(w), fond="otNavy!12" if i == len(vals) - 1 else "white", police=GRAS if i in (0, len(vals) - 1) else TAB,
                        coul=NAVY if i == len(vals) - 1 else "otInk")
                if i < len(vals) - 1:
                    op, n = EX3_PROG[i]
                    fleche(t, x + larg + 0.05, y + h / 2, x + larg + fl - 0.05, y + h / 2)
                    etiq(t, x + larg + fl / 2, y + h / 2 + 0.06, f"{op} {n}", ancre="south", coul=ORANGE, police=PETIT)
                x += larg + fl
        r1, r2 = (applique(v)[-1] for v in EX3_DEPARTS)
        k1, k2 = (applique(v)[-1] / v for v in EX3_DEPARTS)
        etiq(t, 0.3, 0.2, rf"${tx(r1)} = {m(k1)} \times {m(EX3_DEPARTS[0])}$ \quad ${m(r2)} = {m(k2)} \times {m(EX3_DEPARTS[1])}$", ancre="west")
    elif q == 3:
        (_, a), (_, b), (_, c), (_, d) = EX3_PROG
        boites = ["$x$", f"${a}x$", f"${a}x + {b}$", f"${c}({a}x + {b}) = {a * c}x + {b * c}$", f"${a * c}x + {b * c} - {d} = {a * c}x$"]
        h, pas, xc = 0.55, 0.9, 3.0
        for k, b_ in enumerate(boites):
            yb = 4.1 - k * pas
            l_ = 1.7 if k < 3 else 3.9
            cellule(t, xc - l_ / 2, yb, l_, h, b_, fond="otNavy!12" if k == len(boites) - 1 else "white", police=TXT, coul=NAVY if k == len(boites) - 1 else "otInk")
            if k:
                op, n = EX3_PROG[k - 1]
                fleche(t, xc, yb + pas - 0.03, xc, yb + h + 0.03)
                etiq(t, xc + 0.15, yb + h + (pas - h) / 2, f"{op} {n}", ancre="west", coul=ORANGE, police=PETIT)
    else:
        (a, b), c, tests = EX3_CONTRE
        lignes = []
        for x in tests:
            g, d = a * x + b, c * x
            lignes.append(((str(x), "otInk"), (str(g), "otInk"), (str(d), "otInk"), ("vraie", VERT) if g == d else ("fausse", ROUGE)))
        yb = tableau3(t, ("$x$", f"${expr(a, b)}$", f"${c}x$", "égalité"), lignes)
        etiq(t, 0.5, yb - 0.25, "un seul contre-exemple suffit :", ancre="north west", police=PETIT)
        x = tests[-1]
        etiq(t, 0.5, yb - 0.72, rf"${a} \times {x} + {b} = {a * x + b}$ et ${c} \times {x} = {c * x}$", ancre="north west", coul=ROUGE)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : deux parterres de fleurs
# ---------------------------------------------------------------------------
def angle_droit(t, x, y, sx, sy, a=0.16):
    t.append(rf"\draw[otInk!70, line width=0.5pt] ({f2(x + sx * a)},{f2(y)}) -- ({f2(x + sx * a)},{f2(y + sy * a)}) -- ({f2(x)},{f2(y + sy * a)});")


def trait_code(t, x, y, vertical):
    """Petit trait de codage (côtés égaux) au milieu d'un côté."""
    if vertical:
        t.append(rf"\draw[otInk, line width=0.8pt] ({f2(x - 0.1)},{f2(y)}) -- ({f2(x + 0.1)},{f2(y)});")
    else:
        t.append(rf"\draw[otInk, line width=0.8pt] ({f2(x)},{f2(y - 0.1)}) -- ({f2(x)},{f2(y + 0.1)});")


def carre_code(t, x0, y0, c):
    for x, y, v in ((x0 + c / 2, y0, False), (x0 + c / 2, y0 + c, False), (x0, y0 + c / 2, True), (x0 + c, y0 + c / 2, True)):
        trait_code(t, x, y, v)


def ex4_enonce():
    t = debut()
    s, x = 0.36, EX4_DESSIN
    lr, hr = (x + EX4_ROSES[0]) * s, (x + EX4_ROSES[1]) * s
    c = (x + EX4_TULIPES) * s
    x0, y0, xc = 0.9, 0.9, 5.3
    rect(t, x0, y0, x0 + lr, y0 + hr, fond="otRed!18")
    angle_droit(t, x0, y0, 1, 1)
    etiq(t, x0 + lr / 2, y0 + hr + 0.08, "roses", ancre="south", coul=ROUGE, police=GRAS)
    etiq(t, x0 + lr / 2, y0 - 0.1, f"$x + {EX4_ROSES[0]}$", ancre="north")
    etiq(t, x0 - 0.1, y0 + hr / 2, f"$x + {EX4_ROSES[1]}$", ancre="east")
    rect(t, xc, y0, xc + c, y0 + c, fond="otOrange!25")
    angle_droit(t, xc, y0, 1, 1)
    carre_code(t, xc, y0, c)
    etiq(t, xc + c / 2, y0 + c + 0.08, "tulipes", ancre="south", coul=ORANGE, police=GRAS)
    etiq(t, xc + c / 2, y0 - 0.1, f"$x + {EX4_TULIPES}$", ancre="north")
    etiq(t, 0.3, 0.3 - 0.05, "longueurs en mètres", ancre="west", coul="otMuted", police=PETIT)
    return fin(t)


def ex4_corrige(q):
    t = debut()
    a, b = EX4_ROSES
    c = EX4_TULIPES
    if q == 1:
        s = 0.5
        lr, hr = (EX4_DESSIN + a) * s, (EX4_DESSIN + b) * s
        x0, y0 = 1.4, 1.9
        rect(t, x0, y0, x0 + lr, y0 + hr, fond="otRed!18")
        angle_droit(t, x0, y0, 1, 1)
        for xx, yy, ancre, txt in ((x0 + lr / 2, y0 + hr + 0.1, "south", f"$x + {a}$"), (x0 + lr / 2, y0 - 0.1, "north", f"$x + {a}$"),
                                   (x0 - 0.1, y0 + hr / 2, "east", f"$x + {b}$"), (x0 + lr + 0.1, y0 + hr / 2, "west", f"$x + {b}$")):
            etiq(t, xx, yy, txt, ancre=ancre, coul=ROUGE)
        etiq(t, 0.4, 1.1, f"$(x + {a}) + (x + {b}) + (x + {a}) + (x + {b})$", ancre="west")
        etiq(t, 0.4, 0.55, rf"$4$ fois $x$ et ${a} + {b} + {a} + {b} = {2 * (a + b)}$ : $4x + {2 * (a + b)}$", ancre="west")
    elif q == 2:
        s = 0.45
        cc = (EX4_DESSIN + c) * s
        x0, y0 = 1.5, 1.95
        rect(t, x0, y0, x0 + cc, y0 + cc, fond="otOrange!25")
        angle_droit(t, x0, y0, 1, 1)
        carre_code(t, x0, y0, cc)
        for xx, yy, ancre in ((x0 + cc / 2, y0 + cc + 0.15, "south"), (x0 + cc / 2, y0 - 0.15, "north"), (x0 - 0.15, y0 + cc / 2, "east"), (x0 + cc + 0.15, y0 + cc / 2, "west")):
            etiq(t, xx, yy, f"$x + {c}$", ancre=ancre, coul=ORANGE)
        etiq(t, 0.4, 0.95, f"$4(x + {c}) = 4x + {4 * c}$", ancre="west", police=GRAS)
        etiq(t, 0.4, 0.4, "même périmètre que le parterre de roses", ancre="west", coul=NAVY, police=PETIT)
    elif q == 3:
        s, x = 0.3, EX4_X
        lr, hr, cc = x + a, x + b, x + c
        x0, y0, xc = 0.9, 1.75, 5.2
        for (gx, gy, L, H, fond, nom, coul) in ((x0, y0, lr, hr, "otRed!18", "roses", ROUGE), (xc, y0, cc, cc, "otOrange!25", "tulipes", ORANGE)):
            rect(t, gx, gy, gx + L * s, gy + H * s, fond=fond, bord="otInk!70", ep="0.8")
            t.append(rf"\draw[otMuted!45, line width=0.55pt, step={s}] ({f2(gx)},{f2(gy)}) grid ({f2(gx + L * s)},{f2(gy + H * s)});")
            t.append(rf"\draw[otInk!70, line width=0.8pt] ({f2(gx)},{f2(gy)}) rectangle ({f2(gx + L * s)},{f2(gy + H * s)});")
            etiq(t, gx + L * s / 2, gy + H * s + 0.08, nom, ancre="south", coul=coul, police=GRAS)
            etiq(t, gx + L * s / 2, gy - 0.1, f"{L} m", ancre="north")
            etiq(t, gx - 0.1, gy + H * s / 2, f"{H} m", ancre="east")
            etiq(t, gx + L * s / 2, gy - 0.58, rf"${L} \times {H} = {L * H}$ m²", ancre="north", coul=coul)
        etiq(t, 0.3, 0.3, rf"périmètres : ${2 * lr} + {2 * hr} = {2 * (lr + hr)}$ m et $4 \times {cc} = {4 * cc}$ m", ancre="west", police=PETIT)
    else:
        k = EX4_PRIX
        x0, y0 = 1.0, 2.75
        modele(t, x0, y0, k, [(3.4, f"$4x$", f"${4 * k}x$", NAVY), (2.2, f"${4 * c}$", f"${4 * c * k}$", VERT)], h=0.8)
        etiq(t, 0.4, 2.3, rf"${k}(4x + {4 * c}) = {4 * k}x + {4 * c * k}$", ancre="west", police=GRAS)
        for i, x in enumerate((EX4_X, EX4_X2)):
            etiq(t, 0.4, 1.65 - 0.55 * i, rf"$x = {m(x)}$ : ${4 * k} \times {m(x)} + {4 * c * k} = {m(4 * k * x + 4 * c * k)}$ €", ancre="west")
    return fin(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Calcul littéral};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 5e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Écrire une expression", "Développer, factoriser", "Tester et démontrer", "Synthèse : deux parterres"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    xs = positions(6.05, 1)
    fil(t, 5.75, xs[-1][0] + 0.3, 4.5)
    for x, g in xs:
        perle(t, x, 4.5, g)
    modele(t, 6.15, 2.55, 3, [(1.3, "$x$", "$3x$", NAVY), (0.85, "$4$", "$12$", VERT)])
    return fin(t)


FIGURES = {
    "bracelets-de-perles-a-1-2-et-3-motifs": ex1_enonce(),
    "nombre-de-perles-5-9-13-17-plus-4-par-motif": ex1_corrige(1),
    "n-motifs-3n-petites-perles-et-n-plus-1-grosses": ex1_corrige(2),
    "bracelet-de-20-motifs-81-perles": ex1_corrige(3),
    "50-perles-impossible-entre-49-et-53": ex1_corrige(4),
    "fresque-du-preau-mer-et-plage": ex2_enonce(),
    "aire-de-la-fresque-6-fois-x-plus-4": ex2_corrige(1),
    "developper-trois-expressions-modele-des-aires": ex2_corrige(2),
    "factoriser-8x-plus-40-et-7y-plus-21": ex2_corrige(3),
    "reduire-des-sommes-de-termes-en-x-a-et-y": ex2_corrige(4),
    "programme-de-calcul-de-malo": ex3_enonce(),
    "tester-l-egalite-7x-plus-1-egal-4x-plus-13": ex3_corrige(1),
    "programme-applique-a-4-et-a-2-virgule-5": ex3_corrige(2),
    "demonstration-le-resultat-est-6x": ex3_corrige(3),
    "contre-exemple-2x-plus-5-egal-7x": ex3_corrige(4),
    "parterres-de-roses-et-de-tulipes": ex4_enonce(),
    "perimetre-du-rectangle-4x-plus-20": ex4_corrige(1),
    "perimetre-du-carre-4-fois-x-plus-5": ex4_corrige(2),
    "aires-77-et-81-m2-pour-x-egal-4": ex4_corrige(3),
    "prix-de-la-bordure-24x-plus-120": ex4_corrige(4),
    "carte-exercices-calcul-litteral-5e": carte(),
}
