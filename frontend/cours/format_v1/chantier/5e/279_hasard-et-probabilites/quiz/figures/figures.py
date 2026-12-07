# -*- coding: utf-8 -*-
r"""Figures du quiz « Hasard et probabilités » (5e, notion 279).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend l'outil du cours (figures/figures.py : boules, bocal, urnes, roues).
DONNEES et les constantes gardent les données réelles que verif_quiz.py recalcule (issues, probabilités,
fréquences).
Énoncés et contexte : données en bleu marine, sans vert et sans réponse ; corrigés : réponses en vert foncé,
erreurs en orange ; aucun texte posé sur un trait ; largeur ≤ 730 px.
Épreuve : le jeu de billes du club de maths (40 billes, 200 tirages notés).
"""
import importlib.util
import math
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig279_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA + r"""
\tikzset{
  txt/.style={font=\otMedium\fontsize{9}{11}\selectfont,inner sep=1pt,text=otInk},
  petit/.style={font=\otRegular\fontsize{8.5}{10}\selectfont,inner sep=1pt,text=otMuted},
  axeS/.style={otMuted,line width=.7pt},
  cellule/.style={font=\otRegular\fontsize{9}{11}\selectfont,text=otNavy},
}
"""
urne, roue, bocal, boule, positions_grille, FOND = _c.urne, _c.roue, _c.bocal, _c.boule, _c.positions_grille, _c.FOND
VE = "otGreenDark"
OR = "otOrange!85!black"
FIGURES = {}
DONNEES = {}


def f(v):
    return ("%.3f" % v).rstrip("0").rstrip(".")


def num(x):
    """Nombre au format français dans une formule : 0{,}45."""
    if isinstance(x, float) and x == int(x):
        x = int(x)
    s = "%s" % x
    if "." in s:
        e, d = s.split(".")
        return e + "{,}" + d
    return s


def suf(corr):
    return "corrige" if corr else "enonce"


def figure(lignes):
    return "\n".join([r"\begin{tikzpicture}[line cap=round]"] + lignes + [r"\end{tikzpicture}"])


def fin(nom, lignes, **donnees):
    FIGURES[nom] = figure(lignes)
    DONNEES[nom] = donnees
    return FIGURES[nom]


def note(x, y, texte, coul=VE, ancre="north west"):
    return r"\node[txt,anchor=%s,text=%s] at (%s,%s) {%s};" % (ancre, coul, f(x), f(y), texte)


def notes(x, y, *lignes, pas=0.42):
    """Lignes de texte ancrées en haut à gauche, de haut en bas ; une ligne = (texte, couleur, décalage en plus)."""
    L, yy = [], y
    for ligne in lignes:
        t_, c_ = ligne[0], ligne[1]
        yy -= ligne[2] if len(ligne) > 2 else 0
        L.append(note(x, yy, t_, c_))
        yy -= pas
    return L


def tableau(entetes, lignes, largeurs, coul=None, h=0.5, x0=0.0, y0=0.0):
    """Tableau : en-tête bleu ciel, lignes de texte ; coul[(r, k)] = couleur d'une case (r = 0 : 1re ligne)."""
    coul = coul or {}
    xs = [x0]
    for w in largeurs:
        xs.append(xs[-1] + w)
    R = len(lignes) + 1
    L = [r"\fill[otSky] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(xs[-1]), f(y0 - h))]
    for k, e in enumerate(entetes):
        L.append(r"\node[cellule] at (%s,%s) {%s};" % (f((xs[k] + xs[k + 1]) / 2), f(y0 - h / 2), e))
    for r, ligne in enumerate(lignes):
        y = y0 - (r + 1) * h - h / 2
        for k, v in enumerate(ligne):
            c = coul.get((r, k), "otInk")
            if k == 0:
                L.append(r"\node[txt,anchor=west,text=%s] at (%s,%s) {%s};" % (c, f(xs[0] + 0.15), f(y), v))
            else:
                L.append(r"\node[txt,text=%s] at (%s,%s) {%s};" % (c, f((xs[k] + xs[k + 1]) / 2), f(y), v))
    for r in range(R + 1):
        lw = ".8pt" if r in (0, 1, R) else ".45pt"
        L.append(r"\draw[otMuted!70,line width=%s] (%s,%s) -- (%s,%s);" % (lw, f(x0), f(y0 - r * h), f(xs[-1]), f(y0 - r * h)))
    for x in xs:
        L.append(r"\draw[otMuted!70,line width=.45pt] (%s,%s) -- (%s,%s);" % (f(x), f(y0), f(x), f(y0 - R * h)))
    return L


def bande(n, verts, x0=0.0, y0=0.0, L=6.0, h=0.42, clairs=0):
    """Bande de n cases égales : les « verts » premières en vert, les « clairs » suivantes en vert clair."""
    w = L / n
    S = []
    for i in range(n):
        fill = "otGreen!55" if i < verts else ("otGreen!22" if i < verts + clairs else "white")
        S.append(r"\filldraw[fill=%s,draw=otMuted!60,line width=.35pt] (%s,%s) rectangle (%s,%s);"
                 % (fill, f(x0 + i * w), f(y0), f(x0 + (i + 1) * w), f(y0 + h)))
    S.append(r"\draw[otNavy,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (f(x0), f(y0), f(x0 + L), f(y0 + h)))
    return S


# ================================================================ quiz 1 : expériences aléatoires
# a1 : quatre expériences ; seule la tombola est aléatoire
A1 = [("tombola", "tirer un ticket", True), ("balance", "peser son cartable", False),
      ("fenetres", "compter les fenêtres", False), ("calcul", "faire un calcul", False)]


def icone(nom, cx, cy):
    L = []
    if nom == "tombola":
        L += [r"\draw[fill=white,draw=otNavy,line width=.6pt,rotate around={-15:(%s,%s)}] (%s,%s) rectangle (%s,%s);"
              % (f(cx - .1), f(cy + .5), f(cx - .34), f(cy + .36), f(cx + .1), f(cy + .6)),
              r"\draw[fill=white,draw=otNavy,line width=.6pt,rotate around={12:(%s,%s)}] (%s,%s) rectangle (%s,%s);"
              % (f(cx + .25), f(cy + .55), f(cx + .05), f(cy + .44), f(cx + .45), f(cy + .66)),
              r"\draw[fill=otSky,draw=otNavy,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (f(cx - .6), f(cy - .5), f(cx + .6), f(cy + .25)),
              r"\draw[otNavy,line width=2pt] (%s,%s) -- (%s,%s);" % (f(cx - .28), f(cy + .25), f(cx + .28), f(cy + .25)),
              r"\node[cellule,font=\otMedium\fontsize{12}{14}\selectfont] at (%s,%s) {?};" % (f(cx), f(cy - .13))]
    elif nom == "balance":
        L += [r"\draw[fill=otMuted!30,draw=otNavy,line width=.8pt,rounded corners=2pt] (%s,%s) rectangle (%s,%s);"
              % (f(cx - .65), f(cy - .5), f(cx + .65), f(cy - .22)),
              r"\draw[fill=white,draw=otNavy,line width=.5pt] (%s,%s) rectangle (%s,%s);" % (f(cx - .22), f(cy - .45), f(cx + .22), f(cy - .27)),
              r"\draw[fill=otBlue!45,draw=otNavy,line width=.8pt,rounded corners=3pt] (%s,%s) rectangle (%s,%s);"
              % (f(cx - .45), f(cy - .22), f(cx + .45), f(cy + .4)),
              r"\draw[otNavy,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(cx - .45), f(cy + .15), f(cx + .45), f(cy + .15)),
              r"\draw[otNavy,line width=1.2pt] (%s,%s) to[out=90,in=90] (%s,%s);" % (f(cx - .18), f(cy + .4), f(cx + .18), f(cy + .4))]
    elif nom == "fenetres":
        L.append(r"\draw[fill=otSky!60,draw=otNavy,line width=.8pt] (%s,%s) rectangle (%s,%s);" % (f(cx - .75), f(cy - .5), f(cx + .75), f(cy + .55)))
        for i in range(3):
            for j in range(2):
                x, y = cx - .61 + i * .48, cy - .36 + j * .47
                L.append(r"\draw[fill=white,draw=otNavy,line width=.6pt] (%s,%s) rectangle (%s,%s);" % (f(x), f(y), f(x + .3), f(y + .32)))
    else:
        L.append(r"\node[text=otNavy,font=\LARGE] at (%s,%s) {$7 \times 8$};" % (f(cx), f(cy)))
    return L


def a1(corr):
    W, H, g = 3.2, 2.0, 0.22
    L = []
    for i, (nom, leg, alea) in enumerate(A1):
        r_, k = divmod(i, 2)
        x0, y0 = k * (W + g), -r_ * (H + g)
        if corr:
            cadre = "draw=%s,line width=1.6pt" % VE if alea else "draw=otMuted!50,line width=.6pt"
            cl = VE if alea else "otMuted"
        else:
            cadre, cl = "draw=otMuted!70,line width=.6pt", "otInk"
        L.append(r"\draw[fill=white,%s,rounded corners=3pt] (%s,%s) rectangle (%s,%s);" % (cadre, f(x0), f(y0), f(x0 + W), f(y0 - H)))
        L += icone(nom, x0 + W / 2, y0 - 0.85)
        L.append(r"\node[txt,font=\otRegular\fontsize{8.5}{10}\selectfont,text=%s] at (%s,%s) {%s};" % (cl, f(x0 + W / 2), f(y0 - H + 0.3), leg))
    if corr:
        L += notes(0, -2 * H - g - 0.2, (r"ticket : on ne peut pas prévoir son numéro", VE),
                   (r"les trois autres : un seul résultat possible", "otMuted"))
    return fin("a1_" + suf(corr), L, experiences=[list(t) for t in A1])


# a2 : les 26 cartes de l'alphabet ; voyelles A, E, I, O, U, Y
ALPHABET = [chr(65 + i) for i in range(26)]
VOYELLES = "AEIOUY"


def a2(corr):
    w, h, pas = 0.44, 0.6, 0.5
    L = []
    for i, l_ in enumerate(ALPHABET):
        r_, k = divmod(i, 13)
        x, y = k * pas, -r_ * (h + 0.14)
        v = corr and l_ in VOYELLES
        if v:
            st, tc = "fill=otGreen!30,draw=%s,line width=1.2pt" % VE, VE
        elif corr:
            st, tc = "fill=white,draw=otNavy!35,line width=.6pt", "otMuted"
        else:
            st, tc = "fill=white,draw=otNavy,line width=.6pt", "otNavy"
        L.append(r"\draw[%s,rounded corners=2pt] (%s,%s) rectangle (%s,%s);" % (st, f(x), f(y), f(x + w), f(y - h)))
        L.append(r"\node[font=\otMedium\fontsize{10}{12}\selectfont,text=%s] at (%s,%s) {%s};" % (tc, f(x + w / 2), f(y - h / 2), l_))
    if corr:
        L += notes(0, -2 * h - 0.35, (r"voyelles : A, E, I, O, U et Y", VE),
                   (r"$6$ issues favorables sur $26$", VE))
    return fin("a2_" + suf(corr), L, cartes=list(ALPHABET), voyelles=list(VOYELLES))


# a3 : roue de 9 secteurs égaux numérotés de 1 à 9
A3_N = 9


def a3(corr):
    R = 1.45
    sect, verts = [], []
    for k in range(1, A3_N + 1):
        pair = k % 2 == 0
        sect.append({"angle": 360 / A3_N, "fond": "white", "txt": "$%d$" % k, "col": VE if corr and pair else "otNavy"})
        if pair:
            verts.append(k)
    L = [roue(sect, R=R, contour_vert=tuple(verts) if corr else (), envelopper=False)]
    if corr:
        L += notes(-R - 0.3, -R - 0.25, (r"pairs : $2$, $4$, $6$ et $8$", VE),
                   (r"$4$ issues favorables sur $9$", VE))
    return fin("a3_" + suf(corr), L, numeros=list(range(1, A3_N + 1)))


# a4 : sac de 4 jetons jaunes et 3 jetons bleus
A4 = [("jaune", 4), ("bleu", 3)]


def a4(corr):
    L = [urne(A4, nom="jeton", cols=4, favorables=("jaune", "bleu") if corr else ())]
    if corr:
        L += notes(-1.34, -1.35, (r"jaune ou bleu : les $7$ jetons : certain", VE),
                   (r"rouge : aucun jeton : impossible", VE),
                   (r"bleu : $3$ jetons sur $7$ : possible", VE),
                   (r"plus probable ne veut pas dire certain", OR))
    return fin("a4_" + suf(corr), L, jetons=dict(A4))


# a5 : 16 boules numérotées de 1 à 16
A5_N = 16


def a5(corr):
    cols, s, r = 4, 0.56, 0.22
    pos, rows = positions_grille(A5_N, cols, s=s, r=r)
    W = cols * s / 2 + 0.22
    H = 0.1 + rows * s + 0.45
    L = [bocal(W, H)]
    for k, (x, y) in enumerate(pos, start=1):
        if corr and k % 2 == 0:
            st, tc = "fill=otGreen!35,draw=%s,line width=1pt" % VE, VE
        else:
            st, tc = "fill=white,draw=otNavy!70,line width=.6pt", "otNavy"
        L.append(r"\filldraw[%s] (%s,%s) circle (%s);" % (st, f(x), f(y), f(r)))
        L.append(r"\node[font=\otMedium\fontsize{8}{9}\selectfont,text=%s,inner sep=0pt] at (%s,%s) {%d};" % (tc, f(x), f(y), k))
        if corr and k % 5 == 0:
            L.append(r"\draw[otNavy,line width=1.3pt] (%s,%s) circle (%s);" % (f(x), f(y), f(r + 0.07)))
    if corr:
        L += notes(-W, -0.3, (r"en vert : les $8$ nombres pairs", VE),
                   (r"cerclés : $5$, $10$ et $15$, multiples de $5$", VE),
                   (r"plus de $16$ : aucune boule", VE),
                   (r"au plus $16$ : les $16$ boules", VE))
    return fin("a5_" + suf(corr), L, numeros=list(range(1, A5_N + 1)))


# ================================================================ quiz 2 : probabilité, fréquence
# b1 : sac de 25 jetons, 7 rouges et 18 bleus
B1 = [("rouge", 7), ("bleu", 18)]


def b1(corr):
    L = [urne(B1, nom="jeton", cols=5, favorables=("rouge",) if corr else ())]
    if corr:
        L += notes(-1.62, -1.35, (r"$7$ jetons rouges sur $25$ jetons", VE),
                   (r"$\dfrac{7}{25} = 0{,}28$", VE, 0.05))
    return fin("b1_" + suf(corr), L, jetons=dict(B1))


# b2 : roue 1 (10 secteurs, 4 jaunes) et roue 2 (5 secteurs, 2 jaunes)
B2 = {"roue 1": ["jaune", "bleu", "blanc", "jaune", "bleu", "jaune", "blanc", "bleu", "jaune", "blanc"],
      "roue 2": ["jaune", "bleu", "jaune", "blanc", "bleu"]}


def b2(corr):
    R, L = 1.2, []
    for i, (nom, cs) in enumerate(B2.items()):
        cx = i * 3.2
        sect = [{"angle": 360 / len(cs), "fond": FOND[c]} for c in cs]
        jaunes = tuple(k for k, c in enumerate(cs, start=1) if c == "jaune")
        autres = tuple(k for k, c in enumerate(cs, start=1) if c != "jaune")
        L.append(roue(sect, R=R, contour_vert=jaunes if corr else (), pales=autres if corr else (), cx=cx, envelopper=False))
        L.append(r"\node[txt] at (%s,%s) {%s};" % (f(cx), f(-R - 0.3), nom))
    if corr:
        L += notes(-R, -R - 0.75, (r"roue 1 : $\dfrac{4}{10} = 0{,}4$", VE),
                   (r"roue 2 : $\dfrac{2}{5} = 0{,}4$", VE, 0.48),
                   (r"plus de secteurs jaunes, même chance", OR, 0.48))
    return fin("b2_" + suf(corr), L, roues={k: list(v) for k, v in B2.items()})


# b3 : roue bleu 225°, rouge 90°, jaune 45°
B3 = [("bleu", 225), ("rouge", 90), ("jaune", 45)]


def b3(corr):
    R = 1.45
    sect, a = [], 90
    for c, ang in B3:
        m = a - ang / 2
        sect.append({"angle": ang, "fond": FOND[c], "txt": r"$%d^\circ$" % ang, "col": "otNavy",
                     "pos": (m, (R + 0.42) / R), "font": r"\normalsize"})
        a -= ang
    part = [45, 0, -45, -90, -180] if corr else None
    L = [roue(sect, R=R, contour_vert=(1,) if corr else (), partage=part, envelopper=False)]
    if corr:
        L += notes(-R - 0.6, -R - 0.3, (r"secteurs de $45^\circ$ : $360 \div 45 = 8$", VE),
                   (r"bleu : $225 \div 45 = 5$ secteurs", VE),
                   (r"$P(\text{bleu}) = \dfrac{5}{8}$", VE, 0.05))
    return fin("b3_" + suf(corr), L, secteurs=[list(t) for t in B3])


# b4 : punaise lancée 50 fois : pointe en haut 18 fois, sur le côté 32 fois
B4 = [("pointe en haut", 18), ("sur le côté", 32)]


def punaise(x, y, rot=0.0):
    """Punaise posée sur le sol en (x, y) : tête rouge, pointe grise ; rot = -118,95 : couchée sur le côté."""
    dy = 0.0 if rot == 0 else 0.271
    return [r"\begin{scope}[shift={(%s,%s)},rotate=%s]" % (f(x), f(y + dy), f(rot)),
            r"\filldraw[fill=otRed!75,draw=otRed!60!black,line width=.5pt,rounded corners=1pt] (-.26,0) rectangle (.26,.09);",
            r"\filldraw[fill=otRed!75,draw=otRed!60!black,line width=.5pt] (-.09,.09) rectangle (.09,.24);",
            r"\draw[otMuted!80!black,line width=1.1pt] (0,.24) -- (0,.56);",
            r"\end{scope}"]


def b4(corr):
    larg = [1.9, 2.6, 2.1]
    coul = {(0, 1): VE} if corr else {}
    L = tableau(["Position"] + [n for n, _ in B4], [["Effectif"] + [str(e) for _, e in B4]], larg, coul)
    sol = 0.32
    L += [r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(1.9 + 0.7), f(sol), f(1.9 + 1.9), f(sol)),
          r"\draw[otMuted,line width=.6pt] (%s,%s) -- (%s,%s);" % (f(4.5 + 0.35), f(sol), f(4.5 + 1.75), f(sol))]
    L += punaise(1.9 + 1.3, sol)
    L += punaise(4.5 + 1.0, sol, -118.95)
    L.append(r"\node[petit,anchor=west] at (0,%s) {$50$ lancers};" % f(sol + 0.25))
    if corr:
        L += bande(50, 18, y0=-1.55)
        L += notes(0, -1.75, (r"pointe en haut : $18$ fois sur $50$", VE),
                   (r"$\dfrac{18}{50} = 0{,}36 = 36\,\%$", VE, 0.05),
                   (r"$18$ est l'effectif, pas la fréquence", OR, 0.48))
    return fin("b4_" + suf(corr), L, lancers=dict(B4))


# b5 : dé équilibré lancé 30 fois
B5 = [4, 6, 3, 5, 4, 8]


def b5(corr):
    if not corr:
        L = tableau(["Face"] + [str(k) for k in range(1, 7)], [["Effectif"] + [str(e) for e in B5]], [1.6] + [0.75] * 6)
        L.append(r"\node[petit,anchor=west] at (0,.3) {$30$ lancers d'un dé équilibré};")
        return fin("b5_enonce", L, effectifs=list(B5))
    un, dx, lg = 0.25, 0.75, 0.24
    L = []
    for k in range(0, 9, 2):
        L += [r"\draw[axeS] (-.08,%s) -- (0,%s);" % (f(k * un), f(k * un)), r"\node[petit,anchor=east] at (-.12,%s) {%d};" % (f(k * un), k)]
    for i, v in enumerate(B5):
        x = (i + .7) * dx
        st = "fill=otGreen!60,draw=%s" % VE if i == 5 else "fill=otNavy!55,draw=otNavy"
        L.append(r"\draw[%s,line width=.6pt] (%s,0) rectangle (%s,%s);" % (st, f(x - lg), f(x + lg), f(v * un)))
        L.append(r"\node[txt,anchor=north] at (%s,-.1) {%d};" % (f(x), i + 1))
    W = 6.3 * dx
    L += [r"\draw[axeS] (0,0) -- (%s,0);" % f(W), r"\draw[axeS,-{Stealth[length=2mm]}] (0,0) -- (0,%s);" % f(8 * un + .35),
          r"\node[petit,anchor=south west] at (.1,%s) {effectif};" % f(8 * un + .3),
          r"\draw[%s,line width=1pt,dash pattern=on 4pt off 2.5pt] (0,%s) -- (%s,%s);" % (VE, f(5 * un), f(W), f(5 * un)),
          r"\node[petit,anchor=north] at (%s,-.5) {face};" % f(W / 2)]
    L += notes(-0.4, -0.95, (r"pointillés : $30 \div 6 = 5$", VE),
               (r"le $6$ : $\dfrac{8}{30} \approx 0{,}27$, et $\dfrac{1}{6} \approx 0{,}17$", VE, 0.05),
               (r"sur $30$ lancers, ces écarts sont normaux", VE, 0.48))
    return fin("b5_corrige", L, effectifs=list(B5))


# ================================================================ épreuve : le jeu de billes du club de maths
ESP = [("bleue", 18), ("jaune", 10), ("rouge", 8), ("blanche", 4)]
GAGNE = ("rouge", "blanche")
TIRAGES = [("bleue", 93), ("jaune", 50), ("rouge", 38), ("blanche", 19)]
TOT = sum(e for _, e in ESP)
WB = 8 * 0.56 / 2 + 0.22


def boite(favorables=()):
    return [urne(ESP, nom="bille", cols=8, favorables=favorables)]


def table_tirages(coul=None, y0=-2.75, x0=-WB, frequences=False):
    ent = ["Couleur"] + [c for c, _ in TIRAGES]
    lignes = [["Tirages"] + [str(e) for _, e in TIRAGES]]
    larg = [1.6, 1.2, 1.2, 1.2, 1.45]
    if frequences:
        lignes = [["Fréquence"] + ["$%s$" % num(e / 200) for _, e in TIRAGES],
                  ["Probabilité"] + ["$%s$" % num(e / TOT) for _, e in ESP]]
        larg = [2.15, 1.1, 1.05, 1.05, 1.4]
    return tableau(ent, lignes, larg, coul, x0=x0, y0=y0)


def x_contexte():
    L = boite()
    L.append(r"\node[petit,anchor=west] at (%s,-2.45) {$200$ tirages notés (bille remise)};" % f(-WB))
    L += table_tirages()
    return fin("x_contexte", L, billes=dict(ESP), tirages=dict(TIRAGES))


def x1():
    L = boite(favorables=tuple(c for c, _ in ESP))
    L += notes(-WB, -2.3, (r"chaque bille est bleue, jaune,", VE),
               (r"rouge ou blanche : les $40$ issues", VE),
               (r"réalisent l'événement : il est certain", VE))
    return fin("x1_corrige", L)


def x2():
    L = boite(favorables=GAGNE)
    L += notes(-WB, -2.3, (r"$8 + 4 = 12$ billes font gagner", VE),
               (r"deux couleurs, mais $12$ issues favorables", VE))
    return fin("x2_corrige", L)


def x3():
    L = boite(favorables=("bleue",))
    L += notes(-WB, -2.3, (r"$\dfrac{18}{40} = 0{,}45 = 45\,\%$", VE),
               (r"pas $25\,\%$ : on compte les billes", OR, 0.48))
    return fin("x3_corrige", L)


def x4():
    L = bande(TOT, 12)
    L.append(r"\node[txt,anchor=south west,text=%s] at (0,.5) {gagnantes : $12$};" % VE)
    L.append(r"\node[txt,anchor=south east,text=otMuted] at (6,.5) {perdantes : $28$};")
    L += notes(0, -0.2, (r"$\dfrac{12}{40} = \dfrac{3}{10} = 0{,}3$", VE),
               (r"pas $\dfrac{12}{28}$ : on divise par le total", OR, 0.48))
    return fin("x4_corrige", L, gagnantes=12)


def x5():
    Lg = 5.6
    L = [r"\draw[otNavy,line width=1pt] (0,0) -- (%s,0);" % f(Lg)]
    for v, t in ((0, "$0$"), (0.5, "$0{,}5$"), (1, "$1$")):
        L += [r"\draw[otNavy,line width=.8pt] (%s,-.1) -- (%s,.1);" % (f(v * Lg), f(v * Lg)),
              r"\node[petit,anchor=north] at (%s,-.15) {%s};" % (f(v * Lg), t)]
    L += [r"\node[petit,anchor=north west] at (-.1,-.55) {impossible};", r"\node[petit,anchor=north east] at (%s,-.55) {certain};" % f(Lg + .1),
          r"\fill[%s] (%s,0) circle (3pt);" % (VE, f(0.3 * Lg)), r"\fill[otNavy] (%s,0) circle (3pt);" % f(0.7 * Lg),
          r"\node[txt,anchor=south,text=%s] at (%s,.2) {gagner : $0{,}3$};" % (VE, f(0.3 * Lg)),
          r"\node[txt,anchor=south,text=otNavy] at (%s,.2) {perdre : $0{,}7$};" % f(0.7 * Lg)]
    L += notes(0, -1.05, (r"$0{,}3 < 0{,}7$ : plus de chances de perdre", VE),
               (r"$12$ gagnantes, $28$ perdantes sur $40$", VE))
    return fin("x5_corrige", L, gagner=0.3, perdre=0.7)


def x6():
    L = [r"\node[txt,anchor=south west] at (0,.5) {avant : $12$ gagnantes sur $40$};"]
    L += bande(TOT, 12)
    L.append(r"\node[txt,anchor=south west] at (0,-.65) {après : $28$ gagnantes sur $56$};")
    L += bande(TOT + 16, 12, y0=-1.15, clairs=16)
    L += notes(0, -1.35, (r"$\dfrac{12 + 16}{40 + 16} = \dfrac{28}{56} = \dfrac{1}{2}$", VE),
               (r"vert clair : les $16$ billes blanches ajoutées", VE, 0.48),
               (r"ajouter $8$ : $\dfrac{20}{48}$, moins de la moitié", OR, 0.05))
    return fin("x6_corrige", L, ajout=16)


def x7():
    L = table_tirages(coul={(0, 3): VE, (0, 4): VE}, y0=0.0)
    L += notes(-WB, -1.2, (r"rouges et blanches : $38 + 19 = 57$", VE),
               (r"$\dfrac{57}{200} = 0{,}285 = 28{,}5\,\%$", VE, 0.05))
    return fin("x7_corrige", L)


def x8():
    L = table_tirages(coul={(0, 2): VE, (1, 2): VE}, y0=0.0, frequences=True)
    L += notes(-WB, -1.7, (r"jaune : $\dfrac{50}{200} = \dfrac{10}{40} = 0{,}25$", VE),
               (r"gagner : $0{,}285$, proche de $0{,}3$", VE, 0.48),
               (r"des écarts normaux : le jeu n'est pas truqué", VE))
    return fin("x8_corrige", L)


for _corr in (False, True):
    a1(_corr)
    a2(_corr)
    a3(_corr)
    a4(_corr)
    a5(_corr)
    b1(_corr)
    b2(_corr)
    b3(_corr)
    b4(_corr)
    b5(_corr)
x_contexte()
x1()
x2()
x3()
x4()
x5()
x6()
x7()
x8()
