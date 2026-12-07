# -*- coding: utf-8 -*-
r"""Figures du quiz « Repérage et grandeurs en fonction d'une autre » (5e, notion 272).

Compilation : python outils/figures_livre.py <dossier_notion>/quiz [nom …]
Reprend l'outil du cours (figures/figures.py : repère quadrillé G(), lectures \lirev / \pv en vert foncé, feuille
de tableur tableur()) ; ajoute des tableaux à cases, un schéma « en fonction de », trois petits graphiques et
le graphique de la fusée à eau (épreuve : la fusée à eau du club sciences).
Énoncés et contexte sans vert et sans réponse ; réponses en vert foncé ; erreurs en orange ; aucun texte posé sur
un trait ; nom de l'axe horizontal sous les graduations (largeur ≤ 730 px). Valeurs dessinées calculées ici
(VALEURS), relues par verif_quiz.py.
"""
import importlib.util
from fractions import Fraction as Fr
from pathlib import Path

_spec = importlib.util.spec_from_file_location("fig272_cours", Path(__file__).resolve().parents[2] / "figures" / "figures.py")
_c = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_c)

PREAMBULE_EXTRA = _c.PREAMBULE_EXTRA
G, poly, nuage, lst, tableur, tikz = _c.G, _c.poly, _c.nuage, _c.lst, _c.tableur, _c.tikz
FIGURES = {}
VALEURS = {}
VD, NAVY, OR, INK = "otGreenDark", "otNavy", "otOrange!85!black", "otInk"
FT = r"\otMedium\fontsize{8}{10}\selectfont"
XB = (r", every axis x label/.style={at={(axis description cs:1,0)},anchor=north east,yshift=-15pt,"
      r"font=\otRegular\fontsize{9}{10}\selectfont,text=otMuted}")


def f(v):
    return ("%.4f" % float(v)).rstrip("0").rstrip(".")


def pic(*L):
    out = []
    for x in L:
        if isinstance(x, list):
            out += x
        elif x:
            out.append(x)
    return "\n".join([r"\begin{tikzpicture}[line cap=round]"] + out + [r"\end{tikzpicture}"])


def T(x, y, s, anc="center", c=INK):
    return r"\node[anchor=%s,text=%s,inner sep=1.5pt,align=center] at (%s,%s) {%s};" % (anc, c, f(x), f(y), s)


def dessous(*lignes, depart=31):
    """Lignes de texte sous le repère (sous le nom de l'axe horizontal) : (texte, couleur)."""
    out = []
    for k, (texte, coul) in enumerate(lignes):
        out.append(r"\node[note,text=%s,anchor=north west,align=left,yshift=-%gpt] at (axis description cs:0,0) {%s};"
                   % (coul, depart + 12.5 * k, texte))
    return "\n".join(out)


def point(x, y, c=VD, r=2.3):
    return r"\fill[%s] (axis cs:%s,%s) circle (%gpt);" % (c, f(x), f(y), r)


def gtab(entetes, lignes, larg, h=0.62, verts=(), oranges=()):
    X = [0]
    for w in larg:
        X.append(X[-1] + w)
    n = len(lignes) + 1
    L = [r"\fill[otSky] (0,0) rectangle (%s,%s);" % (f(X[-1]), f(-h))]
    for (i, j) in verts:
        L.append(r"\fill[otGreen!20] (%s,%s) rectangle (%s,%s);" % (f(X[j]), f(-(i + 1) * h), f(X[j + 1]), f(-(i + 2) * h)))
    for (i, j) in oranges:
        L.append(r"\fill[otOrange!14] (%s,%s) rectangle (%s,%s);" % (f(X[j]), f(-(i + 1) * h), f(X[j + 1]), f(-(i + 2) * h)))
    for k in range(n + 1):
        L.append(r"\draw[otMuted!55,line width=.5pt] (0,%s) -- (%s,%s);" % (f(-k * h), f(X[-1]), f(-k * h)))
    for x in X:
        L.append(r"\draw[otMuted!55,line width=.5pt] (%s,0) -- (%s,%s);" % (f(x), f(x), f(-n * h)))
    for j, e in enumerate(entetes):
        L.append(r"\node[text=otNavy,font=%s] at (%s,%s) {%s};" % (FT, f((X[j] + X[j + 1]) / 2), f(-h / 2), e))
    for i, ligne in enumerate(lignes):
        for j, v in enumerate(ligne):
            c = VD if (i, j) in verts else (OR if (i, j) in oranges else INK)
            L.append(r"\node[text=%s,font=%s] at (%s,%s) {%s};" % (c, FT, f((X[j] + X[j + 1]) / 2), f(-(i + 1.5) * h), v))
    return "\n".join(L), X[-1], -n * h


def interp(pts, x):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1:
            return Fr(y0) + (Fr(y1) - Fr(y0)) * (Fr(x) - Fr(x0)) / (Fr(x1) - Fr(x0))
    raise ValueError(x)


def instants(pts, y):
    """Abscisses où la ligne brisée prend la valeur y (paliers exclus)."""
    out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if y0 != y1 and min(y0, y1) <= y <= max(y0, y1):
            t = Fr(x0) + (Fr(y) - Fr(y0)) * (Fr(x1) - Fr(x0)) / (Fr(y1) - Fr(y0))
            if t not in out:
                out.append(t)
    return out


# ================================================================ quiz 1
# a1 : « le prix en fonction de la masse » : schéma
FIGURES["a1_corrige"] = pic(
    T(3.15, 1.15, r"« le prix payé \textbf{en fonction de} la masse »", "south", INK),
    r"\filldraw[fill=otGreen!12,draw=otGreenDark,line width=.9pt,rounded corners=3pt] (0,0) rectangle (2.9,.9);",
    T(1.45, .45, r"masse (kg)", "center", VD),
    r"\draw[otMuted,line width=1pt,-{Stealth[length=2.2mm]}] (3.0,.45) -- (3.8,.45);",
    r"\filldraw[fill=otSky,draw=otNavy,line width=.9pt,rounded corners=3pt] (3.9,0) rectangle (6.3,.9);",
    T(5.1, .45, r"prix (€)", "center", NAVY),
    T(1.45, -.15, r"grandeur de départ\\axe horizontal", "north", VD),
    T(5.1, -.15, r"dépend de la masse\\axe vertical", "north", NAVY))

# a2 : P = 40 + 35t
A2 = (40, 35, 3, 145)
VALEURS["a2"] = A2
_t2, _w2, _b2 = gtab([r"durée $t$ (h)", "$1$", "$2$", "$3$"],
                     [[r"prix $P$ (€)"] + ["$%d$" % (A2[0] + A2[1] * t) for t in (1, 2, 3)]], [2.3, 1.0, 1.0, 1.0], verts={(0, 3)})
FIGURES["a2_corrige"] = pic(_t2,
                            T(0, _b2 - .25, r"$40 + 35 \times 3 = 40 + 105 = 145$", "north west", VD),
                            T(0, _b2 - .85, r"$(40 + 35) \times 3 = 225$ : faux", "north west", OR))

# a3 et a4 : fréquence cardiaque d'Elsa
CARDIO = [(0, 70), (5, 130), (10, 150), (20, 150), (25, 110), (30, 90)]
VALEURS["cardio"] = CARDIO
P_CA = ("width=5.7cm, height=4.7cm, xmin=0, xmax=32.5, ymin=0, ymax=172, xtick=" + lst(5, 30, 5)
        + ", ytick=" + lst(20, 160, 20) + ", minor y tick num=1" + XB)
B_CA = poly(CARDIO, points=False)
_lab = ("temps (min)", "battements par minute")
FIGURES["a3_enonce"] = G(P_CA, B_CA, *_lab)
FIGURES["a3_corrige"] = G(P_CA, B_CA + r"\lirev{5}{130} \pv{5}{130}" + "\n"
                          + dessous((r"à $5$ min : $130$ battements par minute", VD)), *_lab)
_i110 = instants(CARDIO, 110)
FIGURES["a4_corrige"] = G(P_CA, B_CA + r"""
  \draw[otGreenDark,line width=2.6pt] (axis cs:10,150) -- (axis cs:20,150);
  \pv{0}{70}
  \draw[prolong] (axis cs:0,110) -- (axis cs:27,110);
""" + "\n".join(point(t, 110, OR) for t in _i110) + "\n"
    + dessous((r"monte, puis constante de $10$ à $20$ min", VD),
              (r"maximum : $150$ ; minimum : $70$ (départ)", VD),
              (r"$110$ : atteint à deux instants", OR)), *_lab)

# a5 : montgolfière
MONTGOLFIERE = [(0, 0), (10, 300), (25, 300), (35, 500), (50, 500), (75, 0)]
VALEURS["montgolfiere"] = MONTGOLFIERE
P_MO = ("width=5.9cm, height=4.7cm, xmin=0, xmax=82, ymin=0, ymax=570, xtick=" + lst(10, 80, 10)
        + ", minor x tick num=1, ytick=" + lst(100, 500, 100) + ", minor y tick num=1" + XB)
B_MO = poly(MONTGOLFIERE, points=False)
_lm = ("temps (min)", "altitude (m)")
FIGURES["a5_enonce"] = G(P_MO, B_MO, *_lm)
_i400 = instants(MONTGOLFIERE, 400)
FIGURES["a5_corrige"] = G(P_MO, B_MO + r"""
  \lirev{5}{150} \pv{5}{150}
  \draw[niveau] (axis cs:0,400) -- (axis cs:%s,400);
  \lirex{%s}{400} \lirex{%s}{400} \pv{%s}{400} \pv{%s}{400}
  \draw[otGreenDark,line width=2.6pt] (axis cs:35,500) -- (axis cs:50,500);
  \pv{75}{0}
""" % (f(_i400[1]), f(_i400[0]), f(_i400[1]), f(_i400[0]), f(_i400[1]))
    + dessous((r"$5$ min : $150$ m ; maximum : $500$ m", VD),
              (r"$400$ m : à $30$ min et à $55$ min", VD),
              (r"posée à $75$ min", VD)), *_lm)

# ================================================================ quiz 2
# b1 : places de cinéma à 8 €
B1 = (8, 3)
VALEURS["b1"] = B1
P_CI = ("width=5.2cm, height=4.8cm, xmin=0, xmax=5.4, ymin=0, ymax=44, xtick={1,2,3,4,5}, ytick={8,16,24,32,40}" + XB)
FIGURES["b1_corrige"] = G(P_CI, nuage([(n, B1[0] * n) for n in (1, 2, 4, 5)], NAVY, 2.2)
                          + r"\lirev{3}{24} \pv{3}{24}" + "\n"
                          + dessous((r"point $(3\ ;\ 24)$ : $3$ places, $3 \times 8 = 24$ €", VD),
                                    (r"$(24\ ;\ 3)$ : coordonnées inversées", OR)),
                          "places", "prix (€)")

# b2 : recopie de =2*A2+7 (A2 à A6 : 1 à 5)
B2 = (2, 7, [1, 2, 3, 4, 5])
VALEURS["b2"] = B2
_l2 = [["Nombre", "Résultat"]] + [["$%d$" % n, "$%d$" % (2 * n + 7)] for n in B2[2]]
_s2 = tableur(["A", "B"], _l2, [2.1, 2.1], active=(6, 1), barre=("B6", "=2*A6+7"), vert={(6, 1), "barre"}, surligne=6)
FIGURES["b2_corrige"] = tikz(_s2 + [T(0, -3.85, r"B6 contient =2*A6+7 : $2 \times 5 + 7 = 17$", "north west", VD),
                                    T(0, -4.45, r"=2*A2+7 afficherait $9$ dans toute la colonne", "north west", OR)])

# b3 : salle d'escalade, =15+6*A2
B3 = (15, 6, [1, 2, 3, 4, 5, 6], 5)
VALEURS["b3"] = B3
_e3 = [["Séances", "Prix (€)"]] + [["$%d$" % n, ""] for n in B3[2]]
FIGURES["b3_enonce"] = tikz(tableur(["A", "B"], _e3, [2.1, 2.1], active=(2, 1), barre=("B2", "=15+6*A2")))
_c3 = [["Séances", "Prix (€)"]] + [["$%d$" % n, "$%d$" % (B3[0] + B3[1] * n)] for n in B3[2]]
FIGURES["b3_corrige"] = tikz(tableur(["A", "B"], _c3, [2.1, 2.1], active=(5, 1), barre=("B5", "=15+6*A5"),
                                     vert={(r, 1) for r in range(2, 8)} | {"barre"}, surligne=5)
                             + [T(0, -4.4, r"A5 contient $4$ : $15 + 6 \times 4 = 15 + 24 = 39$", "north west", VD)])

# b4 : imprimante 3D
IMPR = [(0, 0), (10, 8), (20, 16), (30, 24)]
VALEURS["b4"] = IMPR
_t4, _w4, _b4 = gtab([r"temps (min)"] + ["$%d$" % t for t, _ in IMPR], [[r"hauteur (mm)"] + ["$%d$" % h for _, h in IMPR]],
                     [2.4, 1.0, 1.0, 1.0, 1.0])
FIGURES["b4_enonce"] = pic(_t4)
P_IM = ("width=5.4cm, height=4.8cm, xmin=0, xmax=34, ymin=0, ymax=27.5, xtick={10,20,30}, minor x tick num=1, "
        "ytick={4,8,12,16,20,24}" + XB)
FIGURES["b4_corrige"] = G(P_IM, r"\draw[ligne] (axis cs:0,0) -- (axis cs:30,24);" + "\n" + nuage(IMPR, VD, 2.6)
                          + r"\lirev{25}{20} \pv{25}{20}" + "\n"
                          + dessous((r"axes gradués, points placés, puis reliés", VD),
                                    (r"au bout de $25$ min : $20$ mm", VD)),
                          "temps (min)", "hauteur (mm)")


# b5 : trois petits graphiques
def cerises(m):
    return 6 * Fr(m)


def bowling(n):
    return 3 + 4 * Fr(n)


def freinage(v):
    return Fr(v) ** 2 / 180


VALEURS["b5"] = (cerises, bowling, freinage)


def mini(x0, y0, titre, opts, corps, xl, yl, verdict=None):
    s = (r"\begin{axis}[gr, at={(%gcm,%gcm)}, scale only axis, width=2.6cm, height=2.3cm, " % (x0, y0) + opts
         + r", title={%s}, title style={font=\otMedium\fontsize{9}{10}\selectfont,text=otNavy,yshift=7pt,text depth=0pt}" % titre
         + r", xlabel={%s}, ylabel={%s}" % (xl, yl)
         + r", every axis x label/.style={at={(axis description cs:1,0)},anchor=north east,yshift=-13pt,"
           r"font=\otRegular\fontsize{8.5}{10}\selectfont,text=otMuted}]" + "\n" + corps + "\n" + r"\zero" + "\n")
    if verdict:
        texte, coul = verdict
        s += (r"\node[note,text=%s,anchor=north,align=center,yshift=-27pt] at (axis description cs:0.5,0) {%s};" % (coul, texte)
              + "\n")
    return s + r"\end{axis}" + "\n"


_MC = r"xmin=0, xmax=4.7, ymin=0, ymax=29, xtick={1,2,3,4}, ytick={6,12,18,24}"
_MB = r"xmin=0, xmax=4.7, ymin=0, ymax=23, xtick={1,2,3,4}, ytick={5,10,15,20}"
_MF = r"xmin=0, xmax=102, ymin=0, ymax=52, xtick={30,60,90}, ytick={10,20,30,40,50}, minor y tick num=1"
_CC = r"\addplot[courbe, domain=0:4.4] {6*x};" + "\n" + nuage([(m, cerises(m)) for m in (1, 2, 3, 4)], NAVY, 2.0)
_CB = nuage([(n, bowling(n)) for n in (1, 2, 3, 4)], NAVY, 2.0)
_CF = r"\addplot[courbe, domain=0:96, samples=100] {x^2/180};" + "\n" + nuage([(v, freinage(v)) for v in (30, 60, 90)], NAVY, 2.0)


def trois(corrige=False):
    v = (lambda t, c: (t, c)) if corrige else (lambda t, c: None)
    lc = (r"\lirev{1}{6} \lirev{2}{12} \pv{1}{6} \pv{2}{12}" if corrige else "")
    lf = (r"\lirev{30}{5} \lirev{60}{20} \pv{30}{5} \pv{60}{20}" if corrige else "")
    return (r"\begin{tikzpicture}" + "\n"
            + mini(0, 5.6, "Cerises", _MC, _CC + lc, "kg", "€",
                   v(r"droite par l'origine :\\proportionnel", VD))
            + mini(3.6, 5.6, "Bowling", _MB, _CB, "parties", "€",
                   v(r"alignés, pas avec\\l'origine : non", OR))
            + mini(1.8, 0, "Freinage", _MF, _CF + lf, "km/h", "m",
                   v(r"courbe : non ; $20 = 4 \times 5$", OR))
            + r"\end{tikzpicture}")


FIGURES["b5_enonce"] = trois()
FIGURES["b5_corrige"] = trois(True)

# ================================================================ épreuve : la fusée à eau du club sciences
def fusee(t):
    return 20 * Fr(t) - 5 * Fr(t) ** 2


VALEURS["fusee"] = fusee
P_FU = ("width=5.6cm, height=4.8cm, xmin=0, xmax=4.4, ymin=0, ymax=24, xtick={1,2,3,4}, minor x tick num=1, "
        "ytick={5,10,15,20}" + XB)
B_FU = r"\addplot[courbe, domain=0:4, samples=120] {20*x-5*x^2};"
_lf = ("temps (s)", "altitude (m)")
FIGURES["x_contexte"] = G(P_FU, B_FU, *_lf)

X1 = (120, 10, 35)
VALEURS["x1"] = X1
_t1, _w1, _b1 = gtab([r"eau $v$ (cL)", "$0$", "$10$", "$35$"],
                     [[r"masse $M$ (g)"] + ["$%d$" % (X1[0] + X1[1] * v) for v in (0, 10, 35)]], [2.3, 1.0, 1.0, 1.0], verts={(0, 3)})
FIGURES["x1_corrige"] = pic(_t1,
                            T(0, _b1 - .25, r"$120 + 10 \times 35 = 120 + 350 = 470$", "north west", VD),
                            T(0, _b1 - .85, r"$(120 + 10) \times 35 = 4\,550$ : addition faite trop tôt", "north west", OR))
FIGURES["x2_corrige"] = G(P_FU, B_FU + r"\lirev{1}{15} \pv{1}{15}" + "\n"
                          + dessous((r"au bout de $1$ s : $15$ m", VD)), *_lf)
FIGURES["x3_corrige"] = G(P_FU, B_FU + r"\lirev{2}{20} \pv{2}{20}" + "\n"
                          + dessous((r"point le plus haut : à $2$ s", VD), (r"maximum : $20$ m", VD)), *_lf)
FIGURES["x4_corrige"] = G(P_FU, B_FU + r"""
  \draw[niveau] (axis cs:0,15) -- (axis cs:3,15);
  \lirex{1}{15} \lirex{3}{15} \pv{1}{15} \pv{3}{15}
""" + dessous((r"$15$ m : à $1$ s (montée) et à $3$ s (descente)", VD)), *_lf)

# x5 : porte-clés à 3 €
PRIX_PC, MATERIEL = 3, 20
VALEURS["porte_cles"] = (PRIX_PC, MATERIEL)
P_PC = ("width=5.5cm, height=4.8cm, xmin=0, xmax=44, ymin=0, ymax=132, xtick={10,20,30,40}, "
        "ytick={20,40,60,80,100,120}, minor y tick num=1" + XB)
FIGURES["x5_corrige"] = G(P_PC, nuage([(n, PRIX_PC * n) for n in (10, 20, 30)], VD, 2.6) + "\n"
                          + dessous((r"on ne relie pas : on vend un nombre", VD), (r"entier de porte-clés", VD),
                                    (r"$15{,}5$ porte-clés n’a pas de sens", OR)),
                          "porte-clés vendus", "recette (€)")

# x6 : tableur du bénéfice =3*A2-20
X6 = [10, 15, 20, 25, 30]
VALEURS["x6"] = X6
_e6 = [["Porte-clés", "Bénéfice (€)"]] + [["$%d$" % n, ""] for n in X6]
FIGURES["x6_enonce"] = tikz(tableur(["A", "B"], _e6, [2.2, 2.4], active=(2, 1), barre=("B2", "=3*A2-20")))
_c6 = [["Porte-clés", "Bénéfice (€)"]] + [["$%d$" % n, "$%d$" % (PRIX_PC * n - MATERIEL)] for n in X6]
FIGURES["x6_corrige"] = tikz(tableur(["A", "B"], _c6, [2.2, 2.4], active=(5, 1), barre=("B5", "=3*A5-20"),
                                     vert={(r, 1) for r in range(2, 7)} | {"barre"}, surligne=5)
                             + [T(0, -3.85, r"A5 contient $25$ : $3 \times 25 - 20 = 75 - 20 = 55$", "north west", VD),
                                T(0, -4.45, r"et non $3 \times 5 - 20$ : $5$ est le numéro de la ligne", "north west", OR)])

# x7 : recette et bénéfice
X7 = [10, 20, 30, 40]
VALEURS["x7"] = X7
_R7 = nuage([(n, PRIX_PC * n) for n in X7], NAVY, 2.4)
_B7 = nuage([(n, PRIX_PC * n - MATERIEL) for n in X7], OR, 2.4)
FIGURES["x7_enonce"] = G(P_PC, _R7 + _B7 + dessous((r"points bleus : recette", NAVY), (r"points orange : bénéfice", OR)),
                         "porte-clés vendus", "montant (€)")
_z7 = Fr(MATERIEL, PRIX_PC)
FIGURES["x7_corrige"] = G(P_PC, r"""
  \draw[otNavy,line width=.8pt,dash pattern=on 4pt off 2.5pt] (axis cs:0,0) -- (axis cs:42,126);
  \draw[prolong] (axis cs:%s,0) -- (axis cs:42,106);
""" % f(_z7) + _R7 + _B7 + point(0, 0, VD, 2.6) + "\n"
    + dessous((r"recette : passe par l'origine", VD),
              (r"bénéfice : ne passe pas par l'origine", OR),
              (r"$120 = 2 \times 60$, mais $100 \neq 2 \times 40$", VD)),
    "porte-clés vendus", "montant (€)")

# x8 : l'altitude n'est pas proportionnelle au temps
FIGURES["x8_corrige"] = G(P_FU, B_FU + r"""
  \draw[prolong] (axis cs:0,0) -- (axis cs:1.6,24);
  \pv{1}{15} \pv{2}{20}
""" + dessous((r"pointillés : si c'était proportionnel", OR),
              (r"à $2$ s : $20$ m, et non $2 \times 15 = 30$ m", VD),
              (r"courbe : pas de proportionnalité", VD)), *_lf)
