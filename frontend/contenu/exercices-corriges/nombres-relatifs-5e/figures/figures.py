# -*- coding: utf-8 -*-
"""Figures de la page « Exercices corrigés sur les nombres relatifs (5e) ».

Compilation (depuis frontend/) :

    PYTHONUTF8=1 python cours/format_v1/outils/figures_livre.py contenu/exercices-corriges/nombres-relatifs-5e --planche --jobs 3

Noms de fichiers en mots séparés par des tirets (recherche d'images). Les
dessins sont fidèles aux données ci-dessous : droites graduées à l'échelle (un
point d'abscisse x est à sa place, une flèche de +a mesure a unités), jetons
comptés un par un, repère du plan à l'échelle (un point (x ; y) est à sa place),
tableau des différences de buts calculé à partir des scores. ../verifier.py
relit ces données et les compare à la page.

La page a 4 exercices : ex1_* (repérer et comparer : mini-golf), ex2_* (additionner
et soustraire : jetons), ex3_* (repère du plan : parc animalier) et ex4_*
(synthèse : championnat de football).
"""
from fractions import Fraction as F

PETIT = r"\otRegular\fontsize{8.5}{10}\selectfont"
TXT = r"\otRegular\fontsize{10}{12}\selectfont"
GRAS = r"\otRegular\bfseries\fontsize{10}{12}\selectfont"
LETTRE = r"\otRegular\bfseries\fontsize{11}{13}\selectfont"
TAB = r"\otRegular\fontsize{9.5}{11}\selectfont"
TETE = r"\otRegular\fontsize{7.5}{9}\selectfont"
MINI = r"\otRegular\fontsize{7}{8.5}\selectfont"
AXE = r"\otRegular\fontsize{8}{9.5}\selectfont"
FLECHE = "-{Stealth[length=2.2mm]}"
MOINS = "−"                                 # signe moins (police du site)


def D(s):
    return F(s.replace(",", "."))


# ---------------------------------------------------------------------------
# Données de la page (relues par verifier.py)
# ---------------------------------------------------------------------------
EX1 = (("N", "Nora", -4), ("I", "Ilyes", 3), ("S", "Samuel", -1), ("L", "Louna", 5), ("G", "Gabin", 0))
EX1_JADE = 4                                    # Jade : 4 coups de plus que le par
EX1_AXE = (-6, 6)
EX2_JETONS = (-8, 3)                            # (−8) + (+3)
EX2_ADD = ((D("-4,5"), D("-2,7")), (D("9,4"), D("-9,4")))
EX2_SOUS = ((3, 10), (-5, -12), (D("-2,5"), D("1,4")))      # a − b
EX2_A = (7, -12, 5, -10, 4)                     # A = 7 − 12 + 5 − 10 + 4
EX2_TROUS = (("a", -4, -11), ("b", 6, -2), ("c", 3, 8))      # (−4) + … = −11 ; … − (+6) = −2 ; (+3) − … = 8
EX3 = (("G", "girafes", (-3, 4)), ("L", "lions", (5, 1)), ("M", "manchots", (-5, 1)), ("A", "aquarium", (4, -3)))
EX3_NOUVEAUX = (("P", "pandas", (-5, -3)), ("E", "entrée", (0, -5)))
EX3_ECHELLE = 50                                # une unité = 50 m
EX3_REPERE = ((-6, 6), (-6, 5))                 # x de −6 à 6, y de −6 à 5
EQUIPES = ("Aigles", "Loups", "Lynx", "Faucons")
EX4_MATCHS = (("Aigles", 2, 5, "Loups"), ("Lynx", 1, 1, "Faucons"), ("Aigles", 3, 1, "Lynx"),
              ("Loups", 0, 2, "Faucons"), ("Aigles", 1, 0, "Faucons"), ("Loups", 4, 1, "Lynx"))

NAVY, VERT, ORANGE, ROUGE = "otNavy", "otGreenDark", "otOrange!90!black", "otRed"


def couleur(v):
    return VERT if v > 0 else ORANGE if v < 0 else NAVY


def differences():
    """{équipe: {adversaire: différence de buts}} calculé à partir des scores."""
    d = {e: {} for e in EQUIPES}
    for a, ba, bb, b in EX4_MATCHS:
        d[a][b] = ba - bb
        d[b][a] = bb - ba
    return d


def totaux():
    return {e: sum(v.values()) for e, v in differences().items()}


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


def rt(v, plus=True):
    """Nombre relatif en texte (police du site) : +3 ; −4,5 ; 0."""
    v = F(v)
    return (MOINS if v < 0 else "+" if plus and v > 0 else "") + tx(abs(v))


def rm(v, plus=True):
    """Nombre relatif en LaTeX : +3 ; -4{,}5 ; 0."""
    v = F(v)
    return ("-" if v < 0 else "+" if plus and v > 0 else "") + tx(abs(v)).replace(",", "{,}")


def pm(v):
    return "(" + rm(v) + ")"


def pt(x, y):
    """Coordonnées en texte : (−3 ; 4)."""
    return f"({rt(x, False)} ; {rt(y, False)})"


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


def cellule(t, x, y, larg, haut, texte="", fond="white", bord="otMuted!70", police=TAB, coul="otInk"):
    t.append(rf"\filldraw[fill={fond}, draw={bord}, line width=0.6pt] ({f2(x)},{f2(y)}) rectangle ({f2(x + larg)},{f2(y + haut)});")
    if texte != "":
        etiq(t, x + larg / 2, y + haut / 2, texte, coul=coul, police=police)


def point(t, x, y, coul=NAVY, r=0.075):
    t.append(rf"\fill[{coul}] ({f2(x)},{f2(y)}) circle ({f2(r)});")


def accolade_haut(t, xa, xb, y, texte, coul="otMuted", police=PETIT, extra="", dy=0.2):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y + dy, texte, ancre="south", coul=coul, police=police, extra=extra)


def accolade_bas(t, xa, xb, y, texte, coul="otMuted", police=PETIT):
    t.append(rf"\draw[{coul}, line width=0.8pt, decorate, decoration={{brace, amplitude=4pt, mirror}}] ({f2(xa)},{f2(y)}) -- ({f2(xb)},{f2(y)});")
    etiq(t, (xa + xb) / 2, y - 0.2, texte, ancre="north", coul=coul, police=police)


def deux_lignes(a, b):
    return rf"\begin{{tabular}}{{@{{}}c@{{}}}}{a}\\{b}\end{{tabular}}"


def droite(t, x0, y, u, a, b, pas=1, tous=1, sans=(), couls=None, police=PETIT):
    """Droite graduée de a à b (u = longueur d'une unité, en cm) ; graduations tous les `pas`,
    étiquetées tous les `tous` (sauf les valeurs de `sans`). Renvoie la fonction abscisse → x."""
    a, b, pas, tous = F(a), F(b), F(pas), F(tous)

    def X(v):
        return x0 + float((F(v) - a) * u)
    t.append(rf"\draw[otInk, line width=0.9pt, {FLECHE}] ({f2(X(a) - 0.3)},{f2(y)}) -- ({f2(X(b) + 0.45)},{f2(y)});")
    n = int((b - a) / pas)
    for k in range(n + 1):
        v = a + k * pas
        grand = v % tous == 0
        h = 0.13 if grand else 0.07
        t.append(rf"\draw[otInk, line width={'0.9' if grand else '0.5'}pt] ({f2(X(v))},{f2(y - h)}) -- ({f2(X(v))},{f2(y + h)});")
        if grand and v not in [F(s) for s in sans]:
            c = (couls or {}).get(v, "otInk")
            etiq(t, X(v), y - 0.17, rt(v, False), ancre="north", coul=c, police=police)
    return X


def saut(t, xa, xb, y, h, coul, texte, police=PETIT):
    """Flèche courbe au-dessus de la droite (h > 0) ou au-dessous (h < 0), de xa à xb ;
    texte au sommet (le sommet d'une courbe de Bézier est aux 3/4 de la hauteur des points de contrôle)."""
    s = 1 if h > 0 else -1
    y0 = y + s * 0.1
    t.append(rf"\draw[{coul}, line width=1.2pt, {FLECHE}] ({f2(xa)},{f2(y0)}) .. controls ({f2(xa)},{f2(y0 + h)}) and ({f2(xb)},{f2(y0 + h)}) .. ({f2(xb)},{f2(y0)});")
    etiq(t, (xa + xb) / 2, y0 + 0.75 * h + s * 0.04, texte, ancre="south" if h > 0 else "north", coul=coul, police=police)


# ---------------------------------------------------------------------------
# Exercice 1 : le mini-golf
# ---------------------------------------------------------------------------
U1, X1 = 0.65, 0.4


def droite1(t, y, sans=(), couls=None):
    return droite(t, X1, y, U1, EX1_AXE[0], EX1_AXE[1], sans=sans, couls=couls)


def ex1_enonce():
    t = debut()
    lc, l0, h, y0 = 1.45, 1.2, 0.55, 1.8
    x = X1 - 0.3
    cellule(t, x, y0 + h, l0, h, "joueur", fond="otNavy!8", police=TETE)
    cellule(t, x, y0, l0, h, "écart", fond="otNavy!8", police=TETE)
    for k, (_, nom, v) in enumerate(EX1):
        xc = x + l0 + k * lc
        cellule(t, xc, y0 + h, lc, h, nom, fond="otNavy!8", police=TAB)
        cellule(t, xc, y0, lc, h, rt(v), police=GRAS, coul=couleur(v))
    droite1(t, 0.75)
    return fin(t)


def ex1_corrige(q):
    t = debut()
    y = 1.3
    pts = {lettre: v for lettre, _, v in EX1}
    if q == 1:
        X = droite1(t, y)
        for lettre, _, v in EX1:
            point(t, X(v), y, couleur(v))
            etiq(t, X(v), y + 0.17, lettre, ancre="south", coul=couleur(v), police=LETTRE)
        etiq(t, (X(-6) + X(0)) / 2, y - 0.62, "abscisses négatives : à gauche de 0", ancre="north", coul=ORANGE, police=PETIT)
        etiq(t, (X(0) + X(6)) / 2, y - 1.05, "abscisses positives : à droite de 0", ancre="north", coul=VERT, police=PETIT)
    elif q == 2:
        X = droite1(t, y)
        ordre = sorted(EX1, key=lambda e: e[2])
        for rang, (lettre, nom, v) in enumerate(ordre, 1):
            point(t, X(v), y, couleur(v))
            etiq(t, X(v), y + 0.17, lettre, ancre="south", coul=couleur(v), police=LETTRE)
        t.append(rf"\draw[otMuted, line width=1pt, {FLECHE}] ({f2(X(-5))},{f2(y + 0.85)}) -- ({f2(X(5.5))},{f2(y + 0.85)});")
        etiq(t, X(0.25), y + 0.92, "ordre croissant, de gauche à droite", ancre="south", coul="otMuted", police=PETIT)
        rangs = r" \quad ".join(rf"{k}. {nom}" for k, (_, nom, _) in enumerate(ordre, 1))
        etiq(t, X(0), y - 0.62, "$" + " < ".join(rm(v) for _, _, v in ordre) + "$", ancre="north", coul="otInk", police=TXT)
        etiq(t, X(0), y - 1.15, rangs, ancre="north", coul=NAVY, police=PETIT)
    elif q == 3:
        X = droite1(t, y)
        vn, vj = pts["N"], EX1_JADE
        for lettre, v in (("N", vn), ("J", vj)):
            point(t, X(v), y, couleur(v))
            etiq(t, X(v), y - 0.6, lettre, ancre="north", coul=couleur(v), police=LETTRE)
        accolade_haut(t, X(vn), X(0), y + 0.2, f"{abs(vn)} unités", coul=ORANGE)
        accolade_haut(t, X(0), X(vj), y + 0.2, f"{abs(vj)} unités", coul=VERT)
        etiq(t, X(0), y - 1.15, "opposés : même distance à zéro, signes contraires", ancre="north", coul="otInk", police=PETIT)
    else:
        X = droite1(t, y)
        vn, vl = pts["N"], pts["L"]
        for lettre, v in (("N", vn), ("L", vl)):
            point(t, X(v), y, couleur(v))
            etiq(t, X(v), y + 0.17, lettre, ancre="south", coul=couleur(v), police=LETTRE)
        accolade_haut(t, X(vn), X(0), y + 0.75, f"{abs(vn)} unités", coul=ORANGE)
        accolade_haut(t, X(0), X(vl), y + 0.75, f"{abs(vl)} unités", coul=VERT)
        accolade_bas(t, X(vn), X(vl), y - 0.62, rf"${abs(vn)} + {abs(vl)} = {vl - vn}$ unités", coul=NAVY, police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 2 : additionner et soustraire avec des jetons
# ---------------------------------------------------------------------------
R_J, P_J = 0.25, 0.66                           # rayon et pas des jetons


def jeton(t, x, y, signe):
    fond = VERT if signe > 0 else ROUGE
    t.append(rf"\filldraw[fill={fond}, draw=otInk!60, line width=0.5pt] ({f2(x)},{f2(y)}) circle ({f2(R_J)});")
    b = 0.12                                    # demi-longueur des branches du signe, dessiné (pas écrit)
    t.append(rf"\draw[white, line width=1.8pt] ({f2(x - b)},{f2(y)}) -- ({f2(x + b)},{f2(y)});")
    if signe > 0:
        t.append(rf"\draw[white, line width=1.8pt] ({f2(x)},{f2(y - b)}) -- ({f2(x)},{f2(y + b)});")


def rangee(t, x0, y, n, signe):
    for k in range(n):
        jeton(t, x0 + k * P_J, y, signe)


def ex2_enonce():
    t = debut()
    neg, pos = EX2_JETONS
    jeton(t, 0.4, 3.3, 1)
    etiq(t, 0.75, 3.3, "vaut +1", ancre="west", police=PETIT)
    jeton(t, 2.55, 3.3, -1)
    etiq(t, 2.9, 3.3, f"vaut {MOINS}1", ancre="west", police=PETIT)
    jeton(t, 4.75, 3.3, 1)
    jeton(t, 5.3, 3.3, -1)
    etiq(t, 5.65, 3.3, "ensemble : 0", ancre="west", police=PETIT)
    x0 = 1.6
    etiq(t, x0 - 0.45, 2.15, f"${pm(neg)}$", ancre="east", coul=ORANGE, police=TXT)
    rangee(t, x0, 2.15, abs(neg), -1)
    etiq(t, x0 - 0.45, 1.3, f"${pm(pos)}$", ancre="east", coul=VERT, police=TXT)
    rangee(t, x0, 1.3, pos, 1)
    etiq(t, x0 + (abs(neg) - 1) * P_J / 2, 0.55, f"${pm(neg)} + {pm(pos)}$", ancre="north", police=TXT)
    return fin(t)


def ex2_corrige(q):
    t = debut()
    if q == 1:
        neg, pos = EX2_JETONS
        x0, yr, yv = 1.6, 4.55, 3.85
        etiq(t, x0 - 0.45, yr, f"${pm(neg)}$", ancre="east", coul=ORANGE, police=TXT)
        etiq(t, x0 - 0.45, yv, f"${pm(pos)}$", ancre="east", coul=VERT, police=TXT)
        rangee(t, x0, yr, abs(neg), -1)
        rangee(t, x0, yv, pos, 1)
        for k in range(pos):
            x = x0 + k * P_J
            t.append(rf"\draw[otMuted, line width=0.8pt, rounded corners=5pt] ({f2(x - 0.31)},{f2(yv - 0.33)}) rectangle ({f2(x + 0.31)},{f2(yr + 0.33)});")
            etiq(t, x, yv - 0.38, "0", ancre="north", coul="otMuted", police=PETIT)
        reste = abs(neg) - pos
        xa, xb = x0 + pos * P_J - R_J, x0 + (abs(neg) - 1) * P_J + R_J
        accolade_haut(t, xa, xb, yr + 0.36, f"il reste {reste} jetons rouges", coul=ORANGE)
        etiq(t, x0 + (abs(neg) - 1) * P_J / 2, 3.05, f"${pm(neg)} + {pm(pos)} = {rm(neg + pos)}$", ancre="north", police=TXT)
        # (−4,5) + (−2,7) sur une droite graduée
        (a, b), _ = EX2_ADD
        u, y = 0.9, 0.85
        X = droite(t, 0.5, y, u, -8, 1, pas=F(1, 2), sans=(-7,), couls={0: NAVY})
        saut(t, X(0), X(a), y, 0.75, ORANGE, rt(a))
        saut(t, X(a), X(a + b), y, 0.75, ORANGE, rt(b))
        point(t, X(0), y, NAVY)
        point(t, X(a), y, ORANGE)
        point(t, X(a + b), y, ORANGE, r=0.09)
        etiq(t, X(a + b), y - 0.17, rt(a + b, False), ancre="north", coul=ORANGE, police=GRAS)
        etiq(t, X(-3.5), y - 0.62, f"${pm(a)} + {pm(b)} = {rm(a + b)}$", ancre="north", police=TXT)
    elif q == 2:
        u, x0 = 0.5, 0.45
        ys = (5.3, 3.0)
        for (a, b), y in zip(EX2_SOUS[:2], ys):
            r = a - b
            X = droite(t, x0, y, u, -8, 8, couls={F(a): NAVY, F(r): couleur(r)})
            saut(t, X(a), X(r), y, 0.7, couleur(-b), rt(-b))
            point(t, X(a), y, NAVY)
            point(t, X(r), y, couleur(r), r=0.09)
            etiq(t, X(0), y + 1.0, f"${pm(a)} - {pm(b)} = {pm(a)} + {pm(-b)} = {rm(r)}$", ancre="south", police=TXT)
        a, b = EX2_SOUS[2]
        r = a - b
        u, y = 1.8, 0.65
        X = droite(t, 0.3, y, u, D("-4,5"), 0, pas=F(1, 10), tous=F(1, 2), sans=(-4,), couls={F(a): NAVY})
        saut(t, X(a), X(r), y, 0.6, couleur(-b), rt(-b))
        point(t, X(a), y, NAVY)
        point(t, X(r), y, couleur(r), r=0.09)
        etiq(t, X(r), y - 0.17, rt(r, False), ancre="north", coul=couleur(r), police=GRAS)
        etiq(t, X(D("-2,25")), y + 1.0, f"${pm(a)} - {pm(b)} = {pm(a)} + {pm(-b)} = {rm(r)}$", ancre="south", police=TXT)
    elif q == 3:
        u, x0, yax = 0.42, 0.45, 0.75
        X = droite(t, x0, yax, u, -11, 8, tous=2, couls={0: NAVY, -6: ORANGE})
        v, y = 0, 3.65
        point(t, X(0), yax, NAVY)
        t.append(rf"\draw[otMuted, line width=0.5pt, dashed] ({f2(X(0))},{f2(yax + 0.15)}) -- ({f2(X(0))},{f2(y)});")
        for k, p in enumerate(EX2_A):
            yk = y - 0.55 * k
            t.append(rf"\draw[{couleur(p)}, line width=1.3pt, {FLECHE}] ({f2(X(v))},{f2(yk)}) -- ({f2(X(v + p))},{f2(yk)});")
            etiq(t, (X(v) + X(v + p)) / 2, yk + 0.04, rt(p), ancre="south", coul=couleur(p), police=PETIT)
            v += p
            ybas = y - 0.55 * (k + 1) if k < len(EX2_A) - 1 else yax + 0.15
            t.append(rf"\draw[otMuted, line width=0.5pt, dashed] ({f2(X(v))},{f2(yk)}) -- ({f2(X(v))},{f2(ybas)});")
        point(t, X(v), yax, ORANGE, r=0.09)
        pos = [p for p in EX2_A if p > 0]
        neg = [-p for p in EX2_A if p < 0]
        etiq(t, X(-1.5), yax - 0.62, rf"positifs : ${' + '.join(map(str, pos))} = {sum(pos)}$ \quad négatifs : ${' + '.join(map(str, neg))} = {sum(neg)}$", ancre="north", police=PETIT)
        etiq(t, X(-1.5), yax - 1.15, rf"$A = {sum(pos)} + {pm(-sum(neg))} = {rm(v)}$", ancre="north", police=TXT)
    else:
        u, x0 = 0.6, 0.35
        rang = {"a": (-12, 0), "b": (-3, 6), "c": (0, 9)}
        ys = {"a": 5.3, "b": 3.05, "c": 0.8}
        for nom, n, res in EX2_TROUS:
            a, b = rang[nom]
            y = ys[nom]
            if nom == "a":                       # (−4) + x = −11 : de −4 à −11
                x = res - n
                dep, arr, pas_, leg = n, res, x, f"${pm(n)} + {pm(x)} = {rm(res)}$"
            elif nom == "b":                     # x − (+6) = −2 : on ajoute +6 à −2
                x = res + n
                dep, arr, pas_, leg = res, x, n, f"${pm(res)} + {pm(n)} = {rm(x)}$"
            else:                                # (+3) − x = 8 : de 3 à 8, on avance de 5 = − x
                x = n - res
                dep, arr, pas_, leg = n, res, -x, f"${pm(n)} - {pm(x)} = {pm(n)} + {pm(-x)} = {rm(res, False)}$"
            X = droite(t, x0, y, u, a, b, couls={F(dep): NAVY, F(arr): couleur(arr)})
            saut(t, X(dep), X(arr), y, 0.6, couleur(pas_), rt(pas_))
            point(t, X(dep), y, NAVY)
            point(t, X(arr), y, couleur(arr), r=0.09)
            etiq(t, x0 - 0.3, y + 1.0, f"{nom})", ancre="south west", coul=NAVY, police=GRAS)
            etiq(t, x0 + 0.25, y + 1.0, leg, ancre="south west", police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 3 : le plan du parc animalier
# ---------------------------------------------------------------------------
U3 = 0.6
(XMIN3, XMAX3), (YMIN3, YMAX3) = EX3_REPERE
OX3, OY3 = 0.45 - XMIN3 * U3, 1.3 - YMIN3 * U3        # position de l'origine sur la feuille


def P3(x, y):
    return OX3 + x * U3, OY3 + y * U3


def places_graduations(projetes):
    """Graduations traversées par un pointillé de lecture (projeté d'un point sur un axe) :
    {("x", k): "dessus"} si un point d'abscisse k est sous l'axe des abscisses ;
    {("y", k): "droite"} si un point d'ordonnée k est à gauche de l'axe des ordonnées,
    {("y", k): "dessus"} s'il y en a aussi un à droite."""
    pl = {}
    for x, y in projetes:
        if x and y < 0:
            pl[("x", x)] = "dessus"
    for k in {y for _, y in projetes if y}:
        g = any(x < 0 for x, y in projetes if y == k)
        d = any(x > 0 for x, y in projetes if y == k)
        if g:
            pl[("y", k)] = "dessus" if d else "droite"
    return pl


def repere(t, legende=True, sans_x=(), sans_y=(), projetes=()):
    x0, y0 = P3(XMIN3, YMIN3)
    x1, y1 = P3(XMAX3, YMAX3)
    t.append(rf"\draw[otMuted!45, line width=0.55pt, step={U3}] ({f2(x0)},{f2(y0)}) grid ({f2(x1)},{f2(y1)});")
    t.append(rf"\draw[otInk, line width=0.9pt, {FLECHE}] ({f2(x0 - 0.15)},{f2(OY3)}) -- ({f2(x1 + 0.35)},{f2(OY3)});")
    t.append(rf"\draw[otInk, line width=0.9pt, {FLECHE}] ({f2(OX3)},{f2(y0 - 0.15)}) -- ({f2(OX3)},{f2(y1 + 0.35)});")
    pl = places_graduations(projetes)
    fond = ", fill=white, inner sep=0.6pt"
    for x in range(XMIN3, XMAX3 + 1):
        if x and x not in sans_x:
            xx, _ = P3(x, 0)
            if pl.get(("x", x)) == "dessus":
                etiq(t, xx, OY3 + 0.1, rt(x, False), ancre="south", coul="otOrange!90!black", police=AXE, extra=fond)
            else:
                etiq(t, xx, OY3 - 0.1, rt(x, False), ancre="north", coul="otMuted", police=AXE, extra=fond)
    for y in range(YMIN3, YMAX3 + 1):
        if y and y not in sans_y:
            _, yy = P3(0, y)
            place = pl.get(("y", y))
            if place == "droite":
                etiq(t, OX3 + 0.1, yy, rt(y, False), ancre="west", coul="otOrange!90!black", police=AXE, extra=fond)
            elif place == "dessus":
                etiq(t, OX3 - 0.1, yy + 0.08, rt(y, False), ancre="south east", coul="otOrange!90!black", police=AXE, extra=fond)
            else:
                etiq(t, OX3 - 0.1, yy, rt(y, False), ancre="east", coul="otMuted", police=AXE, extra=fond)
    point(t, OX3, OY3, NAVY, r=0.06)
    etiq(t, OX3 + 0.08, OY3 + 0.08, "O", ancre="south west", coul=NAVY, police=GRAS)
    if legende:
        noms = [f"{l} : {n}" for l, n, _ in EX3] + ["O : kiosque"]
        etiq(t, (x0 + x1) / 2, y0 - 0.35, r" \quad ".join(noms[:3]), ancre="north", police=PETIT)
        etiq(t, (x0 + x1) / 2, y0 - 0.8, r" \quad ".join(noms[3:] + [f"1 unité = {EX3_ECHELLE} m"]), ancre="north", police=PETIT)


ANCRE3 = {"G": "south east", "L": "south", "M": "south", "A": "north", "P": "north", "E": "south west", "V": "north west"}


def lieu(t, lettre, x, y, coul=NAVY, coords=False, ancre=None):
    xx, yy = P3(x, y)
    point(t, xx, yy, coul, r=0.09)
    a = ancre or ANCRE3[lettre]
    dx = 0.16 if "west" in a else -0.16 if "east" in a else 0
    dy = 0.16 if "south" in a else -0.16 if "north" in a else 0
    texte = f"{lettre}{pt(x, y)}" if coords else lettre
    etiq(t, xx + dx, yy + dy, texte, ancre=a, coul=coul, police=GRAS if coords else LETTRE, extra=", fill=white, inner sep=0.8pt")


def projections(t, x, y, coul):
    xx, yy = P3(x, y)
    if x:
        t.append(rf"\draw[{coul}, line width=0.8pt, dashed] ({f2(xx)},{f2(yy)}) -- ({f2(OX3)},{f2(yy)});")
    if y:
        t.append(rf"\draw[{coul}, line width=0.8pt, dashed] ({f2(xx)},{f2(yy)}) -- ({f2(xx)},{f2(OY3)});")


def ex3_enonce():
    t = debut()
    repere(t)
    for lettre, _, (x, y) in EX3:
        lieu(t, lettre, x, y)
    return fin(t)


def ex3_corrige(q):
    t = debut()
    # graduations cachées sous un tracé : −5 sous le chemin vers P, 1 sous le segment [ML] ;
    # graduations déplacées hors des pointillés de lecture (questions 1 et 4)
    xg, yg = EX3[0][2]
    proj = [c for _, _, c in EX3] if q == 1 else [(-xg, -yg)] if q == 4 else []
    repere(t, sans_x=(EX3_NOUVEAUX[0][2][0],) if q == 2 else (), sans_y=(EX3[1][2][1],) if q == 3 else (), projetes=proj)
    pts = {l: c for l, _, c in EX3}
    if q == 1:
        for lettre, _, (x, y) in EX3:
            projections(t, x, y, "otOrange!80")
        for lettre, _, (x, y) in EX3:
            lieu(t, lettre, x, y, coords=True)
    elif q == 2:
        for lettre, _, (x, y) in EX3:
            lieu(t, lettre, x, y, coul="otMuted")
        for lettre, _, (x, y) in EX3_NOUVEAUX:
            xa, ya = P3(0, 0)
            xb, yb = P3(x, 0)
            xc, yc = P3(x, y)
            if x:
                t.append(rf"\draw[{ORANGE}, line width=1.5pt] ({f2(xa)},{f2(ya)}) -- ({f2(xb)},{f2(yb)});")
            t.append(rf"\draw[{ORANGE}, line width=1.5pt, {FLECHE}, shorten >=2mm] ({f2(xb)},{f2(yb)}) -- ({f2(xc)},{f2(yc)});")
            lieu(t, lettre, x, y, coul=ORANGE, coords=True)
        x0, y0 = P3(XMIN3, YMIN3)
        x1, _ = P3(XMAX3, YMAX3)
        (_, _, (xp, yp)), (_, _, (xe, ye)) = EX3_NOUVEAUX
        etiq(t, (x0 + x1) / 2, y0 - 1.25, f"P : {abs(xp)} à gauche, puis {abs(yp)} vers le bas \\quad E : {abs(ye)} vers le bas",
             ancre="north", coul=ORANGE, police=PETIT)
    elif q == 3:
        for lettre, _, (x, y) in EX3:
            if lettre not in "ML":
                lieu(t, lettre, x, y, coul="otMuted")
        (xm, ym), (xl, yl) = pts["M"], pts["L"]
        a, b = P3(xm, ym), P3(xl, yl)
        t.append(rf"\draw[{NAVY}, line width=1.6pt] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")
        lieu(t, "M", xm, ym, coords=True, ancre="north")
        lieu(t, "L", xl, yl, coords=True, ancre="north")
        accolade_haut(t, a[0], OX3, a[1] + 0.12, f"{abs(xm)}", coul=ORANGE, police=GRAS, extra=", fill=white, inner sep=0.8pt")
        accolade_haut(t, OX3, b[0], a[1] + 0.12, f"{abs(xl)}", coul=VERT, police=GRAS, extra=", fill=white, inner sep=0.8pt")
        x0, y0 = P3(XMIN3, YMIN3)
        x1, _ = P3(XMAX3, YMAX3)
        etiq(t, (x0 + x1) / 2, y0 - 1.25, rf"$ML = {xl} - {pm(xm)} = {xl - xm}$ unités, soit ${xl - xm} \times {EX3_ECHELLE} = {(xl - xm) * EX3_ECHELLE}$ m", ancre="north", coul=NAVY, police=TXT)
    else:
        for lettre, _, (x, y) in EX3:
            if lettre != "G":
                lieu(t, lettre, x, y, coul="otMuted")
        xg, yg = pts["G"]
        xv, yv = -xg, -yg
        a, b = P3(xg, yg), P3(xv, yv)
        t.append(rf"\draw[{NAVY}, line width=1.3pt] ({f2(a[0])},{f2(a[1])}) -- ({f2(b[0])},{f2(b[1])});")
        for (p, q_) in ((a, (OX3, OY3)), ((OX3, OY3), b)):          # codage : deux longueurs égales
            mx, my = (p[0] + q_[0]) / 2, (p[1] + q_[1]) / 2
            t.append(rf"\draw[{NAVY}, line width=1pt] ({f2(mx - 0.1)},{f2(my - 0.075)}) -- ({f2(mx + 0.1)},{f2(my + 0.075)});")
            t.append(rf"\draw[{NAVY}, line width=1pt] ({f2(mx - 0.06)},{f2(my - 0.13)}) -- ({f2(mx + 0.14)},{f2(my + 0.02)});")
        projections(t, xv, yv, "otOrange!80")
        lieu(t, "G", xg, yg, coords=True)
        lieu(t, "V", xv, yv, coul=ORANGE, coords=True)
    return fin(t)


# ---------------------------------------------------------------------------
# Exercice 4 : le championnat de football
# ---------------------------------------------------------------------------
def ex4_enonce():
    t = debut()
    le, ls, h = 2.4, 0.75, 0.55
    x0, ytop = 0.3, 4.0
    cellule(t, x0, ytop, le, h, "équipe", fond="otNavy!8", police=TETE)
    cellule(t, x0 + le, ytop, 2 * ls, h, "score", fond="otNavy!8", police=TETE)
    cellule(t, x0 + le + 2 * ls, ytop, le, h, "équipe", fond="otNavy!8", police=TETE)
    for k, (a, ba, bb, b) in enumerate(EX4_MATCHS):
        y = ytop - (k + 1) * h
        cellule(t, x0, y, le, h, a)
        cellule(t, x0 + le, y, ls, h, str(ba), police=GRAS)
        cellule(t, x0 + le + ls, y, ls, h, str(bb), police=GRAS)
        cellule(t, x0 + le + 2 * ls, y, le, h, b)
    return fin(t)


def ex4_corrige(q):
    t = debut()
    d = differences()
    tot = totaux()
    if q == 1:
        a, ba, bb, b = EX4_MATCHS[0]
        da, db = ba - bb, bb - ba
        u, y = 0.75, 0.9
        X = droite(t, 0.45, y, u, -5, 5, couls={F(da): couleur(da), F(db): couleur(db), 0: NAVY})
        for nom, v in ((a, da), (b, db)):
            point(t, X(v), y, couleur(v), r=0.09)
            etiq(t, X(v), y + 0.17, nom, ancre="south", coul=couleur(v), police=GRAS)
        accolade_bas(t, X(da), X(0), y - 0.6, f"{abs(da)} buts", coul=ORANGE)
        accolade_bas(t, X(0), X(db), y - 0.6, f"{abs(db)} buts", coul=VERT)
        etiq(t, X(-2.5), y + 0.95, f"{a} : ${ba} - {bb} = {rm(da)}$", ancre="south", coul=ORANGE, police=TXT)
        etiq(t, X(2.5), y + 0.95, f"{b} : ${bb} - {ba} = {rm(db)}$", ancre="south", coul=VERT, police=TXT)
    elif q == 2:
        l0, lc, h, x0, ytop = 1.5, 1.3, 0.55, 0.2, 3.5
        cellule(t, x0, ytop, l0, h, "contre", fond="otNavy!8", police=TETE)
        for k, e in enumerate(EQUIPES):
            cellule(t, x0 + l0 + k * lc, ytop, lc, h, e, fond="otNavy!8", police=TETE)
        cellule(t, x0 + l0 + 4 * lc, ytop, lc, h, "total", fond="otNavy!16", police=TETE)
        for i, e in enumerate(EQUIPES):
            y = ytop - (i + 1) * h
            cellule(t, x0, y, l0, h, e, fond="otNavy!8", police=TETE)
            for k, f in enumerate(EQUIPES):
                if e == f:
                    cellule(t, x0 + l0 + k * lc, y, lc, h, fond="otMuted!25")
                else:
                    v = d[e][f]
                    cellule(t, x0 + l0 + k * lc, y, lc, h, rt(v), police=TAB, coul=couleur(v))
            cellule(t, x0 + l0 + 4 * lc, y, lc, h, rt(tot[e]), fond="otNavy!8", police=GRAS, coul=couleur(tot[e]))
        etiq(t, x0 + (l0 + 5 * lc) / 2, ytop - 4 * h - 0.15, "dans chaque case : différence de buts de l’équipe", ancre="north", coul="otMuted", police=PETIT)
        etiq(t, x0 + (l0 + 5 * lc) / 2, ytop - 4 * h - 0.55, "de la ligne contre l’équipe de la colonne", ancre="north", coul="otMuted", police=PETIT)
    elif q == 3:
        u, y = 0.7, 1.55
        X = droite(t, 0.5, y, u, -6, 5, couls={F(v): couleur(v) for v in tot.values()})
        hauteurs = {"Lynx": 0.17, "Aigles": 0.17, "Faucons": 0.72, "Loups": 0.17}
        for e in EQUIPES:
            v = tot[e]
            point(t, X(v), y, couleur(v), r=0.09)
            hy = hauteurs[e]
            if hy > 0.3:
                t.append(rf"\draw[{couleur(v)}, line width=0.5pt] ({f2(X(v))},{f2(y + 0.1)}) -- ({f2(X(v))},{f2(y + hy)});")
            etiq(t, X(v), y + hy, e, ancre="south", coul=couleur(v), police=GRAS)
        ordre = sorted(EQUIPES, key=lambda e: -tot[e])
        t.append(rf"\draw[otMuted, line width=1pt, {FLECHE}] ({f2(X(4.5))},{f2(y - 0.75)}) -- ({f2(X(-5.5))},{f2(y - 0.75)});")
        etiq(t, X(-0.5), y - 0.8, "ordre décroissant, de droite à gauche", ancre="north", coul="otMuted", police=PETIT)
        etiq(t, X(-0.5), y - 1.3, "$" + " > ".join(rm(tot[e]) for e in ordre) + "$", ancre="north", police=TXT)
        etiq(t, X(-0.5), y - 1.85, r" \quad ".join(f"{k}. {e}" for k, e in enumerate(ordre, 1)), ancre="north", coul=NAVY, police=PETIT)
    else:
        u, y = 0.7, 2.6
        vmax, vmin = max(tot.values()), min(tot.values())
        X = droite(t, 0.5, y, u, -6, 5, couls={F(vmax): VERT, F(vmin): ORANGE, 0: NAVY})
        point(t, X(vmax), y, VERT, r=0.09)
        point(t, X(vmin), y, ORANGE, r=0.09)
        accolade_haut(t, X(vmin), X(vmax), y + 0.2, rf"écart : ${pm(vmax)} - {pm(vmin)} = {vmax - vmin}$", coul=NAVY, police=TXT)
        # bandes : les différences positives compensent exactement les négatives
        yb, h = 1.35, 0.4
        x = X(0)
        for e in sorted(EQUIPES, key=lambda e: -tot[e]):
            v = tot[e]
            if v > 0:
                t.append(rf"\filldraw[fill=otGreen!45, draw=otInk!55, line width=0.5pt] ({f2(x)},{f2(yb)}) rectangle ({f2(x + v * u)},{f2(yb + h)});")
                etiq(t, x + v * u / 2, yb - 0.06, f"{e} {rt(v)}", ancre="north", coul=VERT, police=PETIT)
                x += v * u
        for e in EQUIPES:
            v = tot[e]
            if v < 0:
                t.append(rf"\filldraw[fill=otRed!30, draw=otInk!55, line width=0.5pt] ({f2(X(v))},{f2(yb)}) rectangle ({f2(X(0))},{f2(yb + h)});")
                etiq(t, (X(v) + X(0)) / 2, yb - 0.06, f"{e} {rt(v)}", ancre="north", coul=ORANGE, police=PETIT)
        t.append(rf"\draw[{NAVY}, line width=0.8pt, dashed] ({f2(X(0))},{f2(yb + h)}) -- ({f2(X(0))},{f2(y - 0.55)});")
        somme = " + ".join(pm(tot[e]) if tot[e] else "0" for e in EQUIPES)
        etiq(t, X(-0.5), yb - 0.55, f"${somme} = {sum(tot.values())}$", ancre="north", police=TXT)
    return fin(t)


# ---------------------------------------------------------------------------
# Carte d'aperçu
# ---------------------------------------------------------------------------
def carte():
    t = debut()
    t.append(r"\draw[otNavy, line width=1.2pt, rounded corners=6pt] (0,0) rectangle (8.9,5.6);")
    t.append(r"\node[anchor=base west, text=otNavy, inner sep=0pt, font=\otRegular\bfseries\fontsize{15.5}{18}\selectfont] at (0.45,4.75) {Nombres relatifs};")
    t.append(r"\node[anchor=base west, text=otMuted, inner sep=0pt, font=\otRegular\fontsize{10}{12}\selectfont] at (0.45,4.15) {Exercices corrigés · 5e};")
    t.append(r"\draw[otGreenDark, line width=2.4pt] (0.45,3.75) -- (2.2,3.75);")
    themes = ["Repérer et comparer", "Additionner, soustraire", "Se repérer dans le plan", "Synthèse : un championnat"]
    for k, th in enumerate(themes):
        y = 3.0 - 0.66 * k
        t.append(rf"\fill[otGreen] (0.55,{y + 0.1:.2f}) circle (0.07);")
        t.append(rf"\node[anchor=base west, text=otInk, inner sep=0pt, font=\otRegular\fontsize{{10.5}}{{13}}\selectfont] at (0.8,{y:.2f}) {{{th}}};")
    jeton(t, 6.35, 4.35, 1)
    jeton(t, 7.05, 4.35, -1)
    t.append(r"\draw[otInk, line width=0.9pt, -{Stealth[length=2mm]}] (5.75,3.35) -- (8.55,3.35);")
    for k, v in enumerate(range(-2, 3)):
        x = 5.95 + 0.6 * k
        t.append(rf"\draw[otInk, line width=0.8pt] ({x:.2f},3.23) -- ({x:.2f},3.47);")
        t.append(rf"\node[anchor=north, text={couleur(v) if v else NAVY}, font=\otRegular\fontsize{{8.5}}{{10}}\selectfont, inner sep=1pt] at ({x:.2f},3.15) {{{rt(v, False)}}};")
    return fin(t)


FIGURES = {
    "mini-golf-ecarts-de-cinq-joueurs-et-droite-graduee": ex1_enonce(),
    "points-n-i-s-l-g-places-sur-la-droite-graduee": ex1_corrige(1),
    "classement-de-la-partie-de-mini-golf": ex1_corrige(2),
    "ecarts-opposes-moins-4-et-plus-4-de-nora-et-jade": ex1_corrige(3),
    "neuf-coups-entre-nora-et-louna": ex1_corrige(4),
    "jetons-verts-et-rouges-somme-moins-8-plus-3": ex2_enonce(),
    "paires-de-jetons-nulles-et-somme-de-deux-negatifs": ex2_corrige(1),
    "trois-soustractions-ajouter-l-oppose": ex2_corrige(2),
    "sauts-sur-la-droite-graduee-a-egal-moins-6": ex2_corrige(3),
    "nombres-manquants-moins-7-plus-4-et-moins-5": ex2_corrige(4),
    "plan-du-parc-animalier-dans-un-repere": ex3_enonce(),
    "coordonnees-de-g-l-m-et-a-lues-sur-le-plan": ex3_corrige(1),
    "pandas-p-et-entree-e-placees-dans-le-repere": ex3_corrige(2),
    "distance-ml-10-unites-soit-500-m": ex3_corrige(3),
    "voliere-v-symetrique-de-g-par-rapport-a-o": ex3_corrige(4),
    "scores-des-six-matchs-du-championnat": ex4_enonce(),
    "aigles-moins-3-et-loups-plus-3-differences-opposees": ex4_corrige(1),
    "tableau-des-differences-de-buts-par-equipe": ex4_corrige(2),
    "differences-de-buts-rangees-loups-premiers": ex4_corrige(3),
    "ecart-de-9-et-somme-nulle-des-differences": ex4_corrige(4),
    "carte-exercices-nombres-relatifs-5e": carte(),
}
